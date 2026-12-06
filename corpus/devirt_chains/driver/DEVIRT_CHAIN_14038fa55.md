# Devirtualized pseudocode — chain driver_14038fa55

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038fa55` |
| seed | `0x33ced8c1996709d4` |
| insns_emulated | `4743` |
| expected_insns | `2266` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2b2d1eaec7ae2c07` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2112 |
| raw mem_writes | 6959 |
| stmts after lifting | 4389 |
| constant-only writes before fold | 2361 |
| constant-only writes after fold  | 2361 |
| byte-stores coalesced | 212 |
| stmts killed by DCE | 1530 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.82 |

## Final register state (meta.final_regs)

```
   rax = 0x85bc2da3eaaa9fad
   rcx = 0x2b9340c68a4098c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x2b2d1eaec7ae2c09
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = zext<?>(v2896)
    t3 = zext<?>(v2899)
    t4 = (v2929 * v2900)
    t5 = (v2949 - v2931)
    t6 = (v2965 + v2931)
    t7 = zext<?>(v2981)
    t8 = concat(extract<63:8>(v2982), 0x0)
    t9 = (v3024 * v2900)
   t10 = (v3030 - v3026)
   t11 = (v3046 + v3026)
   t12 = (v3350 * v2900)
   t13 = (v3356 - v3352)
   t14 = (v3383 + v3352)
   t15 = (v3434 * v2900)
   t16 = (v3442 - v3450)
   t17 = (v3462 + v3450)
   t18 = (v3269 & v3494)
   t19 = (0x78 + v3496)
   t20 = (v3505 & v3494)
   t21 = (v3514 >> 0x24)
   t22 = zext<?>(v3533)
   t23 = zext<?>(v3536)
   t24 = (v3537 << 0x24)
   t25 = (v3545 | v3507)
   t26 = (v3561 - v3552)
   t27 = (v3563 * v2900)
   t28 = (v3575 - v3552)
   t29 = (v3552 + v3571)
   t30 = (v3577 - v3571)
   t31 = (0x68 + v3516)
   t32 = (v3605 & v3494)
   t33 = zext<?>(v3622)
   t34 = zext<?>(v3625)
   t35 = (v3626 << 0x24)
   t36 = (v3653 | v3607)
   t37 = (v3667 - v3660)
   t38 = (v3669 * v2900)
   t39 = (v3681 - v3660)
   t40 = (v3677 + v3660)
   t41 = (v3683 - v3677)
   t42 = (0x58 + v3516)
   t43 = (v3724 & v3494)
   t44 = zext<?>(v3754)
   t45 = zext<?>(v3757)
   t46 = (v3758 << 0x24)
   t47 = (v3766 | v3728)
   t48 = (v3780 - v3773)
   t49 = (v3782 * v2900)
   t50 = (v3794 - v3773)
   t51 = (v3773 + v3790)
   t52 = (v3796 - v3790)
   t53 = (0x48 + v3516)
   t54 = (v3845 & v3726)
   t55 = zext<?>(v3862)
   t56 = zext<?>(v3865)
   t57 = (v3866 << 0x24)
   t58 = (v3874 | v3847)
   t59 = (v3890 - v3881)
   t60 = (v3892 * v2900)
   t61 = (v3904 - v3881)
   t62 = (v3881 + v3900)
   t63 = (v3906 - v3900)
   t64 = (0x18 + v3516)
   t65 = (v3953 & v3726)
   t66 = zext<?>(v3972)
   t67 = zext<?>(v3975)
   t68 = (v3976 << 0x24)
   t69 = (v3984 | v3955)
   t70 = (v3998 - v3991)
   t71 = (v4000 * v2900)
   t72 = (v4012 - v3991)
   t73 = (v3991 + v4008)
   t74 = (v4014 - v4008)
   t75 = (0x28 + v3516)
   t76 = (v4101 & v3962)
   t77 = zext<?>(v4118)
   t78 = zext<?>(v4121)
   t79 = (v4122 << 0x24)
   t80 = (v4130 | v4103)
   t81 = (v4144 - v4137)
   t82 = (v4146 * v2900)
   t83 = (v4158 - v4137)
   t84 = (v4160 - v4154)
   t85 = (v4154 + v4137)
   t86 = (0x38 + v3516)
   t87 = (v4201 & v3962)
   t88 = zext<?>(v4229)
   t89 = zext<?>(v4243)
   t90 = (v4244 << 0x24)
   t91 = (v4252 | v4214)
   t92 = (v4266 - v4259)
   t93 = (v4268 * v2900)
   t94 = (v4291 - v4259)
   t95 = (v4259 + v4276)
   t96 = (v4293 - v4276)
   t97 = (0x20 + v3516)
   t98 = (v4368 & v3962)
   t99 = zext<?>(v4385)
  t100 = zext<?>(v4388)
  t101 = (v4389 << 0x24)
  t102 = (v4397 | v4370)
  t103 = (v4411 - v4404)
  t104 = (v4413 * v2900)
  t105 = (v4425 - v4404)
  t106 = (v4404 + v4421)
  t107 = (v4427 - v4421)
  t108 = (v4137 + v4508)
  t109 = (v4516 + v4154)
  t110 = (v4687 - v4534)
  t111 = (v4534 + v4498)
  t112 = (0x40 + v4840)
  t113 = (v4842 & v4844)
  t114 = zext<?>(v4863)
  t115 = (v4864 << 0x24)
  t116 = (v4872 | v4846)
  t117 = (v4897 - v4879)
  t118 = (v4899 * v2900)
  t119 = (v4924 - v4879)
  t120 = (v4926 - v4907)
  t121 = (v6724 + v6726)
  t122 = concat(extract<63:8>(v6931), (extract<7:0>(v2899) & 0x1))
  t123 = zext<?>(v6951)
  t124 = (v6942 * v6952)
  t125 = (v6971 - v6965)
  t126 = (v6991 ^ v6987)
  t127 = (v6993 * v6987)
  t128 = (v7004 >> 0x3c)
  t129 = (v7032 >> 0x3a)
  t130 = zext<?>(v7043)
  t131 = (v7036 >> (zext<64>(extract<7:0>(v7006)) & 0x3f))
  t132 = (v7046 ^ v7000)
  t133 = (v7062 ^ v7060)
  t134 = (v7064 * v7060)
  t135 = (v7075 >> 0x3c)
  t136 = (v7084 >> 0x3a)
  t137 = zext<?>(v7095)
  t138 = (v7088 >> (zext<64>(extract<7:0>(v7077)) & 0x3f))
  t139 = (v7053 * v6987)
  t140 = (v7098 ^ v7071)
  t141 = (v7109 * v7060)
  t142 = (v7116 ^ v7105)
  t143 = concat(0x0, ((v7170 == 1) ? 0x1 : 0x0))
  t144 = (v7176 ^ v7174)
  t145 = (v7178 * v7174)
  t146 = (v7189 >> 0x3c)
  t147 = (v7198 >> 0x3a)
  t148 = zext<?>(v7209)
  t149 = (v7202 >> (zext<64>(extract<7:0>(v7191)) & 0x3f))
  t150 = (v7212 ^ v7185)
  t151 = (v7219 * v7174)
  t152 = (v7226 ^ v7105)
  t153 = concat(0x1a9e61168d32cf, ((v7245 == 1) ? 0x1 : 0x0))
  t154 = (v7255 ^ v7253)
  t155 = (v7257 * v7253)
  t156 = (v7268 >> 0x3c)
  t157 = (v7277 >> 0x3a)
  t158 = zext<?>(v7288)
  t159 = (v7281 >> (zext<64>(extract<7:0>(v7270)) & 0x3f))
  t160 = (v7291 ^ v7264)
  t161 = (v7298 * v7253)
  t162 = zext<?>(v7309)
  t163 = concat(extract<63:8>(v7310), (((v7170 == 1) ? 0x1 : 0x0) & ((v7245 == 1) ? 0x1 : 0x0)))
  t164 = concat(extract<63:8>(v7310), 0x0)
  t165 = (v7305 ^ v7105)
  t166 = concat(0x0, ((v7348 == 1) ? 0x1 : 0x0))
  t167 = (v7354 ^ v7352)
  t168 = (v7356 * v7352)
  t169 = (v7367 >> 0x3c)
  t170 = (v7376 >> 0x3a)
  t171 = zext<?>(v7389)
  t172 = (v7382 >> (zext<64>(extract<7:0>(v7369)) & 0x3f))
  t173 = (v7392 ^ v7378)
  t174 = (v7399 * v7352)
  t175 = (v7406 ^ v7105)
  t176 = (v7428 - v6923)
  t177 = (v7430 - v6965)
  t178 = (v7454 + v7446)
  t179 = (v7464 + v6965)
  t180 = (v7488 + v7480)
  t181 = (v7545 & v7541)
  t182 = (v7547 + v7547)
  t183 = (v7543 + v7541)
  t184 = (v7562 - v7554)
  t185 = (v7566 & v7576)
  t186 = (v7568 & v7576)
  t187 = (v7592 >> 0x24)
  t188 = (v7564 >> 0x23)
  t189 = zext<?>(v7608)
  t190 = concat(0x0, (((~(v7625) & ~(v7629)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7633)
  t192 = zext<?>(v7649)
  t193 = zext<?>(v7658)
  t194 = zext<?>(v7667)
  t195 = (v7668 << 0x24)
  t196 = (v7676 | v7585)
  t197 = (v7690 * v7683)
  t198 = (v7692 - v7696)
  t199 = (v7726 + v7696)
  t200 = (v7738 * v7740)
  t201 = (v7740 - v7730)
  t202 = (v7746 * v7754)
  t203 = (v7742 - v7730)
  t204 = (v7760 - v7756)
  t205 = (v7756 + v7730)
  t206 = zext<?>(v7844)
  t207 = concat(0x0, (((v7348 == 1) ? 0x1 : 0x0) & ((v7245 == 1) ? 0x1 : 0x0)))
  t208 = concat(extract<63:8>(v7634), 0x0)
  t209 = -(v8078)
  t210 = -(v8238)
  t211 = (v8271 * v7696)
  t212 = zext<?>(v8291)
  t213 = (v8330 | v7754)
  t214 = (v8322 * v8332)
  t215 = -(v8343)
  t216 = -(v8382)
  t217 = -(v8415)
  t218 = -(v8448)
  t219 = zext<?>(v8485)
  t220 = zext<?>(v8488)
  t221 = zext<?>(v8496)
  t222 = zext<?>(v8505)
  t223 = zext<?>(v8510)
  t224 = zext<?>(v8518)
  t225 = zext<?>(v8527)
  t226 = zext<?>(v8530)
  t227 = zext<?>(v8539)
  t228 = (v8547 >> 0x17)
  t229 = (v8556 >> 0x16)
  t230 = zext<?>(v8565)
  t231 = concat(0x0, ((v8582 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, (((~(v8599) & ~(v8603)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v8607)
  t234 = zext<?>(v8618)
  t235 = zext<?>(v8623)
  t236 = zext<?>(v8631)
  t237 = zext<?>(v8640)
  t238 = zext<?>(v8649)
  t239 = (v8641 << 0x17)
  t240 = (v8540 | v8657)
  t241 = (v8671 >> 0x2e)
  t242 = (v8448 >> 0x2d)
  t243 = zext<?>(v8687)
  t244 = concat(0x0, ((v8707 == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v8711)
  t246 = concat(0x0, ((v8730 == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v8738)
  t248 = zext<?>(v8746)
  t249 = zext<?>(v8754)
  t250 = concat(0x0, ((v8775 == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v8779)
  t252 = concat(0x0, (((~(v8796) & ~(v8800)) == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v9016)
  t254 = zext<?>(v9024)
  t255 = zext<?>(v9032)
  t256 = zext<?>(v9041)
  t257 = (v9050 & v8664)
  t258 = zext<?>(v9059)
  t259 = (v9060 << 0x2e)
  t260 = (v9052 | v9068)
  t261 = (v9089 - v9075)
  t262 = (v9091 * v9082)
  t263 = (v9099 + v9075)
  t264 = (v9209 * v9217)
  t265 = -(v9219)
  t266 = (v9231 + v9223)
  t267 = (v9241 + v9219)
  t268 = (v9356 + v7410)
  t269 = (v9449 * v9217)
  t270 = (v9439 - v9457)
  t271 = (v9469 + v9461)
  t272 = (v9491 + v9457)
  t273 = (v9515 + v9507)
  t274 = (v9517 + v7522)
  t275 = (v10048 ^ v10046)
  t276 = (v10050 * v10046)
  t277 = (v10061 >> 0x3c)
  t278 = (v10087 >> 0x16)
  t279 = zext<?>(v10098)
  t280 = (v10091 >> (zext<64>(extract<7:0>(v10063)) & 0x3f))
  t281 = (v10101 ^ v10057)
  t282 = (v10117 ^ v10115)
  t283 = (v10119 * v10115)
  t284 = (v10130 >> 0x3c)
  t285 = (v10139 >> 0x16)
  t286 = zext<?>(v10150)
  t287 = (v10143 >> (zext<64>(extract<7:0>(v10132)) & 0x3f))
  t288 = (v10108 * v10046)
  t289 = (v10153 ^ v10126)
  t290 = (v10164 * v10115)
  t291 = (v10160 ^ v10171)
  t292 = (v10197 ^ v10182)
  t293 = (v10199 * v10182)
  t294 = (v10210 >> 0x3c)
  t295 = (v10219 >> 0x16)
  t296 = zext<?>(v10230)
  t297 = (v10223 >> (zext<64>(extract<7:0>(v10212)) & 0x3f))
  t298 = (v10240 + v10175)
  t299 = (v10233 ^ v10206)
  t300 = (v10250 * v10182)
  t301 = (v10257 ^ v10171)
  t302 = (v10270 ^ v10268)
  t303 = (v10272 * v10268)
  t304 = (v10283 >> 0x3c)
  t305 = (v10292 >> 0x16)
  t306 = zext<?>(v10303)
  t307 = (v10296 >> (zext<64>(extract<7:0>(v10285)) & 0x3f))
  t308 = (v10313 ^ v10261)
  t309 = (v10306 ^ v10279)
  t310 = (v10322 * v10268)
  t311 = (v10329 ^ v10171)
  t312 = (v10340 ^ v10333)
  t313 = (v10342 | v10315)
  t314 = concat(0x0, ((v10376 == 1) ? 0x1 : 0x0))
  t315 = (v10044 ^ v10380)
  t316 = (v10382 * v10380)
  t317 = (v10393 >> 0x3c)
  t318 = (v10402 >> 0x16)
  t319 = zext<?>(v10413)
  t320 = (v10406 >> (zext<64>(extract<7:0>(v10395)) & 0x3f))
  t321 = (v10416 ^ v10389)
  t322 = (v10423 * v10380)
  t323 = (v10430 ^ v10171)
  t324 = concat(0x0, ((v10456 == 1) ? 0x1 : 0x0))
  t325 = zext<?>(v10460)
  t326 = (v10461 * v10242)
  t327 = (v10725 - v10468)
  t328 = (v10727 + 0x5b3df)
  t329 = (v10743 + v10468)
  t330 = (v10945 - v10937)
  t331 = (v10955 + v10947)
  t332 = (v10971 ^ v10969)
  t333 = (v10973 * v10969)
  t334 = (v10984 >> 0x3c)
  t335 = (v11010 >> 0x2e)
  t336 = zext<?>(v11021)
  t337 = (v11014 >> (zext<64>(extract<7:0>(v10986)) & 0x3f))
  t338 = (v11024 ^ v10980)
  t339 = (v11043 * v10969)
  t340 = (v11056 ^ v11054)
  t341 = (v11058 * v11054)
  t342 = (v11069 >> 0x3c)
  t343 = (v11078 >> 0x2e)
  t344 = zext<?>(v11089)
  t345 = (v11082 >> (zext<64>(extract<7:0>(v11071)) & 0x3f))
  t346 = (v11092 ^ v11065)
  t347 = (v11099 * v11054)
  t348 = (v11050 ^ v11106)
  t349 = (v11117 ^ v11110)
  t350 = (v11141 ^ v11139)
  t351 = (v11143 * v11139)
  t352 = (v11154 >> 0x3c)
  t353 = (v11163 >> 0x2e)
  t354 = zext<?>(v11174)
  t355 = (v11167 >> (zext<64>(extract<7:0>(v11156)) & 0x3f))
  t356 = (v11177 ^ v11150)
  t357 = (v11184 * v11139)
  t358 = (v11191 ^ v11106)
  t359 = (v11202 ^ v11195)
  t360 = (v11235 - v11035)
  t361 = (v11262 | v11204)
  t362 = concat(0x33b3b2d1a4c975, ((v11269 == 1) ? 0x1 : 0x0))
  t363 = (v11275 ^ v11273)
  t364 = (v11277 * v11273)
  t365 = (v11288 >> 0x3c)
  t366 = (v11297 >> 0x2e)
  t367 = zext<?>(v11308)
  t368 = (v11301 >> (zext<64>(extract<7:0>(v11290)) & 0x3f))
  t369 = concat(0x33b3b2d1a4c975, (((v11269 == 1) ? 0x1 : 0x0) & 0x1))
  t370 = (v11311 ^ v11284)
  t371 = (v11325 * v11273)
  t372 = (v11332 ^ v11106)
  t373 = (v11343 ^ v11336)
  t374 = concat(0x0, ((v11350 == 1) ? 0x1 : 0x0))
  t375 = zext<?>(v11368)
  t376 = zext<?>(v11371)
  t377 = (v10967 ^ v11392)
  t378 = (v11394 * v11392)
  t379 = (v11405 >> 0x3c)
  t380 = (v11414 >> 0x2e)
  t381 = zext<?>(v11425)
  t382 = (v11418 >> (zext<64>(extract<7:0>(v11407)) & 0x3f))
  t383 = (v11428 ^ v11401)
  t384 = (v11435 * v11392)
  t385 = (v11442 ^ v11106)
  t386 = (v11464 - v11035)
  t387 = (v11466 - v11258)
  t388 = (v11482 + v11474)
  t389 = (v11484 * v11379)
  t390 = (v11258 + v11721)
  t391 = (v11736 + v11035)
  t392 = (v11746 - v11738)
  t393 = (v11949 - v11035)
  t394 = (v11951 - v11258)
  t395 = (v11959 - v11721)
  t396 = (v11967 - v11769)
  t397 = (v11983 + v11975)
  t398 = (v11738 + v11995)
  t399 = (v12008 + v11769)
  t400 = (v12024 + v12016)
  t401 = (v12258 - v12328)
  t402 = (v12330 + v12321)
  t403 = (v12350 | v11245)
  t404 = zext<?>(v12376)
  t405 = zext<?>(v12379)
  t406 = zext<?>(v12387)
  t407 = zext<?>(v12390)
  t408 = zext<?>(v12398)
  t409 = zext<?>(v12407)
  t410 = zext<?>(v12410)
  t411 = zext<?>(v12418)
  t412 = zext<?>(v12427)
  t413 = zext<?>(v12436)
  t414 = zext<?>(v12445)
  t415 = (v12453 >> 0x1a)
  t416 = zext<?>(v12462)
  t417 = zext<?>(v12465)
  t418 = (v12473 >> 0x19)
  t419 = zext<?>(v12495)
  t420 = concat(0x0, (((~(v12512) & ~(v12516)) == 1) ? 0x1 : 0x0))
  t421 = zext<?>(v12528)
  t422 = zext<?>(v12539)
  t423 = zext<?>(v12548)
  t424 = (v12549 << 0x1a)
  t425 = (v12446 | v12559)
  t426 = zext<?>(v12573)
  t427 = (v12581 >> 0x34)
  t428 = (v12475 >> 0x33)
  t429 = zext<?>(v12597)
  t430 = zext<?>(v12605)
  t431 = zext<?>(v12613)
  t432 = zext<?>(v12622)
  t433 = concat(0x0, ((v12643 == 1) ? 0x1 : 0x0))
  t434 = zext<?>(v12647)
  t435 = concat(0x0, (((~(v12664) & ~(v12668)) == 1) ? 0x1 : 0x0))
  t436 = zext<?>(v12672)
  t437 = zext<?>(v12680)
  t438 = concat(extract<63:16>(v12583), (extract<15:0>(v12583) + zext<?>(v12691)))
  t439 = zext<?>(v12705)
  t440 = zext<?>(v12714)
  t441 = (v12715 << 0x34)
  t442 = (v12566 & v12730)
  t443 = (v12732 - v12328)
  t444 = (v12739 + v12723)
  t445 = (v12755 * v12328)
  t446 = (v12328 + v12346)
  t447 = (v12747 - v12346)
  t448 = (v12757 - v12346)
  t449 = (v12769 * v12359)
  t450 = (v12761 + v12785)
  t451 = (v12777 - v12785)
  t452 = (v12825 + v12789)
  t453 = (v12968 - v12989)
  t454 = (v12989 + v12999)
  t455 = (v13347 - v13003)
  t456 = (v13369 + v13362)
  t457 = (v13377 * v12352)
  t458 = (v13391 - v13003)
  t459 = (v13398 - v13385)
  t460 = (v13414 + v13406)
  t461 = (v13003 + v13385)
  t462 = (v13385 + v12999)
  t463 = (v13424 + v13442)
  t464 = (v13432 + v13442)
  t465 = -(v13454)
  t466 = (v13530 | v11119)
  t467 = (v13548 - v13539)
  t468 = (v13532 | v11204)
  t469 = concat(0x0, ((v13594 == 0) ? 0x1 : 0x0))
  t470 = concat(0x0, (((v13594 == 0) ? 0x1 : 0x0) & 0x1a))
  t471 = zext<?>(v13613)
  t472 = (v13614 | v13616)
  t473 = (v13618 * v13550)
  t474 = (v13625 + v13539)
  t475 = (v13760 - v13762)
  t476 = (v13778 - v13762)
  t477 = (v13762 + v13774)
  t478 = (v13780 - v13774)
  t479 = (v13764 - v13774)
  t480 = (v13796 * v12352)
  t481 = (v13788 + v13812)
  t482 = (v13804 - v13812)
  t483 = (v13832 + v13816)
  t484 = (v13844 - v12947)
  t485 = (v13854 + v13846)
  t486 = (v13707 | v11372)
  t487 = (v13864 * v13856)
  t488 = (v13871 + v12968)
  t489 = (v14022 & v14018)
  t490 = (v14024 + v14024)
  t491 = (v14020 + v14018)
  t492 = (v14039 - v14031)
  t493 = (v14041 & v14051)
  t494 = (v14043 & v14051)
  t495 = (v14067 >> 0x2a)
  t496 = (v14020 >> 0x29)
  t497 = zext<?>(v14083)
  t498 = concat(0x0, (((~(v14100) & ~(v14104)) == 1) ? 0x1 : 0x0))
  t499 = zext<?>(v14108)
  t500 = zext<?>(v14231)
  t501 = zext<?>(v14240)
  t502 = zext<?>(v14249)
  t503 = (v14250 << 0x2a)
  t504 = (v14060 - v13999)
  t505 = (v14265 + v14258)
  t506 = (v13999 + v14281)
  t507 = (v14319 - v14296)
  t508 = (v14326 * v12352)
  t509 = (v14289 - v14296)
  t510 = (v14338 - v14334)
  t511 = (v14354 + v14346)
  t512 = (v14296 + v14334)
  t513 = (v14334 + v14281)
  t514 = (v14364 + v14382)
  t515 = (v14372 + v14382)
  t516 = -(v14394)
  t517 = (v14437 - v14435)
  t518 = (v14447 + v14439)
  t519 = (v14449 * v14457)
  t520 = (v14465 - v14459)
  t521 = (v14483 + v14481)
  t522 = (v14435 + v11995)
  t523 = (v14493 + v14459)
  t524 = (v14509 + v14501)
  t525 = (v14594 * v14457)
  t526 = (v14586 - v14602)
  t527 = (v14614 + v14606)
  t528 = (v14606 - v14624)
  t529 = (v14638 + v14636)
  t530 = (v14668 + v14602)
  t531 = (v14676 + v14624)
  t532 = (v14700 + v14692)
  t533 = (v14702 + v14124)
  t534 = (v14888 * v14886)
  t535 = (v14894 >> 0x20)
  t536 = (v14903 >> 0x3c)
  t537 = (v14896 >> (zext<64>(extract<7:0>(v14905)) & 0x3f))
  t538 = (v14912 ^ v14890)
  t539 = (v14919 * v14886)
  t540 = (v14926 ^ v14884)
  t541 = (v14937 * v14930)
  t542 = (v14943 ^ v14884)
  t543 = (v14945 ^ v14939)
  t544 = (v14959 * v14930)
  t545 = (v14965 ^ v14961)
  t546 = (v14974 * v14930)
  t547 = (v14980 - v14976)
  t548 = extract<63:56>(v2048)
  t549 = extract<55:48>(v2048)
  t550 = extract<47:40>(v2048)
  t551 = extract<39:32>(v2048)
  t552 = extract<31:24>(v2048)
  t553 = extract<23:16>(v2048)
  t554 = extract<15:8>(v2048)
  t555 = extract<63:56>(v2050)
  t556 = extract<55:48>(v2050)
  t557 = extract<47:40>(v2050)
  t558 = extract<39:32>(v2050)
  t559 = extract<31:24>(v2050)
  t560 = extract<23:16>(v2050)
  t561 = extract<15:8>(v2050)
  t562 = extract<63:56>(v2054)
  t563 = extract<55:48>(v2054)
  t564 = extract<47:40>(v2054)
  t565 = extract<39:32>(v2054)
  t566 = extract<31:24>(v2054)
  t567 = extract<23:16>(v2054)
  t568 = extract<15:8>(v2054)
  t569 = extract<63:56>(v2058)
  t570 = extract<55:48>(v2058)
  t571 = extract<47:40>(v2058)
  t572 = extract<39:32>(v2058)
  t573 = extract<31:24>(v2058)
  t574 = extract<23:16>(v2058)
  t575 = extract<15:8>(v2058)
  t576 = extract<63:56>(v2056)
  t577 = extract<55:48>(v2056)
  t578 = extract<47:40>(v2056)
  t579 = extract<39:32>(v2056)
  t580 = extract<31:24>(v2056)
  t581 = extract<23:16>(v2056)
  t582 = extract<15:8>(v2056)
  t583 = extract<63:56>(v2051)
  t584 = extract<55:48>(v2051)
  t585 = extract<47:40>(v2051)
  t586 = extract<39:32>(v2051)
  t587 = extract<31:24>(v2051)
  t588 = extract<23:16>(v2051)
  t589 = extract<15:8>(v2051)
  t590 = extract<63:56>(v2053)
  t591 = extract<55:48>(v2053)
  t592 = extract<47:40>(v2053)
  t593 = extract<39:32>(v2053)
  t594 = extract<31:24>(v2053)
  t595 = extract<23:16>(v2053)
  t596 = extract<15:8>(v2053)
  t597 = extract<63:56>(v2055)
  t598 = extract<55:48>(v2055)
  t599 = extract<47:40>(v2055)
  t600 = extract<39:32>(v2055)
  t601 = extract<31:24>(v2055)
  t602 = extract<23:16>(v2055)
  t603 = extract<15:8>(v2055)
  t604 = extract<63:56>(v2057)
  t605 = extract<55:48>(v2057)
  t606 = extract<47:40>(v2057)
  t607 = extract<39:32>(v2057)
  t608 = extract<31:24>(v2057)
  t609 = extract<23:16>(v2057)
  t610 = extract<15:8>(v2057)
  t611 = extract<63:56>(v2403)
  t612 = extract<55:48>(v2403)
  t613 = extract<47:40>(v2403)
  t614 = extract<39:32>(v2403)
  t615 = extract<31:24>(v2403)
  t616 = extract<23:16>(v2403)
  t617 = extract<15:8>(v2403)
  t618 = extract<63:56>(v2059)
  t619 = extract<55:48>(v2059)
  t620 = extract<47:40>(v2059)
  t621 = extract<39:32>(v2059)
  t622 = extract<31:24>(v2059)
  t623 = extract<23:16>(v2059)
  t624 = extract<15:8>(v2059)
  t625 = extract<63:56>(v2049)
  t626 = extract<55:48>(v2049)
  t627 = extract<47:40>(v2049)
  t628 = extract<39:32>(v2049)
  t629 = extract<31:24>(v2049)
  t630 = extract<23:16>(v2049)
  t631 = extract<15:8>(v2049)
  t632 = extract<63:56>(v2794)
  t633 = extract<55:48>(v2794)
  t634 = extract<47:40>(v2794)
  t635 = extract<39:32>(v2794)
  t636 = extract<31:24>(v2794)
  t637 = extract<23:16>(v2794)
  t638 = extract<15:8>(v2794)
  t639 = extract<31:0>(v2794)
  t640 = (v2896 >> 0x1f)
  t641 = extract<31:0>(v2849)
  t642 = extract<63:56>(v3087)
  t643 = extract<55:48>(v3087)
  t644 = extract<47:40>(v3087)
  t645 = extract<39:32>(v3087)
  t646 = extract<31:24>(v3087)
  t647 = extract<23:16>(v3087)
  t648 = extract<15:8>(v3087)
  t649 = extract<63:56>(v3126)
  t650 = extract<55:48>(v3126)
  t651 = extract<47:40>(v3126)
  t652 = extract<39:32>(v3126)
  t653 = extract<31:24>(v3126)
  t654 = extract<23:16>(v3126)
  t655 = extract<15:8>(v3126)
  t656 = extract<63:56>(v3152)
  t657 = extract<55:48>(v3152)
  t658 = extract<47:40>(v3152)
  t659 = extract<39:32>(v3152)
  t660 = extract<31:24>(v3152)
  t661 = extract<23:16>(v3152)
  t662 = extract<15:8>(v3152)
  t663 = extract<63:56>(v3191)
  t664 = extract<55:48>(v3191)
  t665 = extract<47:40>(v3191)
  t666 = extract<39:32>(v3191)
  t667 = extract<31:24>(v3191)
  t668 = extract<23:16>(v3191)
  t669 = extract<15:8>(v3191)
  t670 = extract<63:56>(v3230)
  t671 = extract<55:48>(v3230)
  t672 = extract<47:40>(v3230)
  t673 = extract<39:32>(v3230)
  t674 = extract<31:24>(v3230)
  t675 = extract<23:16>(v3230)
  t676 = extract<15:8>(v3230)
  t677 = extract<63:56>(v3243)
  t678 = extract<55:48>(v3243)
  t679 = extract<47:40>(v3243)
  t680 = extract<39:32>(v3243)
  t681 = extract<31:24>(v3243)
  t682 = extract<23:16>(v3243)
  t683 = extract<15:8>(v3243)
  t684 = extract<63:56>(v3256)
  t685 = extract<55:48>(v3256)
  t686 = extract<47:40>(v3256)
  t687 = extract<39:32>(v3256)
  t688 = extract<31:24>(v3256)
  t689 = extract<23:16>(v3256)
  t690 = extract<15:8>(v3256)
  t691 = extract<63:56>(v3271)
  t692 = extract<55:48>(v3271)
  t693 = extract<47:40>(v3271)
  t694 = extract<39:32>(v3271)
  t695 = extract<31:24>(v3271)
  t696 = extract<23:16>(v3271)
  t697 = extract<15:8>(v3271)
  t698 = (v3507 - v3498)
  t699 = extract<31:0>(v3518)
  t700 = (v3533 + zext<?>(v3527))
  t701 = (v3607 - 0x68)
  t702 = (v3622 + zext<?>(v3616))
  t703 = extract<63:56>(v3498)
  t704 = extract<55:48>(v3498)
  t705 = extract<47:40>(v3498)
  t706 = extract<39:32>(v3498)
  t707 = extract<31:24>(v3498)
  t708 = extract<23:16>(v3498)
  t709 = extract<15:8>(v3498)
  t710 = (v3728 - v3498)
  t711 = (v3754 + zext<?>(v3748))
  t712 = (v3847 - v3498)
  t713 = (v3862 + zext<?>(v3856))
  t714 = (v3955 - 0x18)
  t715 = (v3972 + zext<?>(v3966))
  t716 = (v4103 - 0x28)
  t717 = (v4118 + zext<?>(v4112))
  t718 = extract<63:56>(v3516)
  t719 = extract<55:48>(v3516)
  t720 = extract<47:40>(v3516)
  t721 = extract<39:32>(v3516)
  t722 = extract<31:24>(v3516)
  t723 = extract<23:16>(v3516)
  t724 = extract<15:8>(v3516)
  t725 = (v4214 - 0x38)
  t726 = extract<63:56>(v3518)
  t727 = extract<55:48>(v3518)
  t728 = extract<47:40>(v3518)
  t729 = extract<39:32>(v3518)
  t730 = extract<31:24>(v3518)
  t731 = extract<23:16>(v3518)
  t732 = extract<15:8>(v3518)
  t733 = (v4229 + zext<?>(v4223))
  t734 = extract<63:56>(v2900)
  t735 = extract<55:48>(v2900)
  t736 = extract<47:40>(v2900)
  t737 = extract<39:32>(v2900)
  t738 = extract<31:24>(v2899)
  t739 = extract<23:16>(v2899)
  t740 = extract<15:8>(v2899)
  t741 = (v4370 - 0x20)
  t742 = (v4385 + zext<?>(v4379))
  t743 = (v4846 - v3498)
  t744 = (extract<31:0>(v4861) + zext<?>(v4855))
  t745 = extract<63:56>(v4879)
  t746 = extract<55:48>(v4879)
  t747 = extract<47:40>(v4879)
  t748 = extract<39:32>(v4879)
  t749 = extract<31:24>(v4879)
  t750 = extract<23:16>(v4879)
  t751 = extract<15:8>(v4879)
  t752 = extract<63:56>(v4907)
  t753 = extract<55:48>(v4907)
  t754 = extract<47:40>(v4907)
  t755 = extract<39:32>(v4907)
  t756 = extract<31:24>(v4907)
  t757 = extract<23:16>(v4907)
  t758 = extract<15:8>(v4907)
  t759 = (extract<7:0>(v2899) & 0x1)
  t760 = zext<?>(v6950)
  t761 = extract<63:56>(v6952)
  t762 = extract<55:48>(v6952)
  t763 = extract<47:40>(v6952)
  t764 = extract<39:32>(v6952)
  t765 = extract<31:24>(v6951)
  t766 = extract<23:16>(v6951)
  t767 = extract<15:8>(v6951)
  t768 = extract<31:0>(v7006)
  t769 = extract<31:0>(v7077)
  t770 = (v7148 - v7155)
  t771 = extract<31:0>(v7191)
  t772 = (v7230 - v7237)
  t773 = ((v7245 == 1) ? 0x1 : 0x0)
  t774 = extract<31:0>(v7270)
  t775 = extract<31:0>(v7172)
  t776 = (v7326 - v7333)
  t777 = extract<31:0>(v7369)
  t778 = extract<63:56>(v7410)
  t779 = extract<55:48>(v7410)
  t780 = extract<47:40>(v7410)
  t781 = extract<39:32>(v7410)
  t782 = extract<31:24>(v7410)
  t783 = extract<23:16>(v7410)
  t784 = extract<15:8>(v7410)
  t785 = extract<63:56>(v7522)
  t786 = extract<55:48>(v7522)
  t787 = extract<47:40>(v7522)
  t788 = extract<39:32>(v7522)
  t789 = extract<31:24>(v7522)
  t790 = extract<23:16>(v7522)
  t791 = extract<15:8>(v7522)
  t792 = (extract<31:0>(v7601) & 0x8e2608e)
  t793 = (v7585 - v7578)
  t794 = (extract<31:0>(v7631) | v7608)
  t795 = (v7578 - v7541)
  t796 = (extract<31:0>(v7594) + zext<?>(v7643))
  t797 = (v7649 - v7633)
  t798 = (v7658 + 0xc713047)
  t799 = extract<63:56>(v7797)
  t800 = extract<55:48>(v7797)
  t801 = extract<47:40>(v7797)
  t802 = extract<39:32>(v7797)
  t803 = extract<31:24>(v7797)
  t804 = extract<23:16>(v7797)
  t805 = extract<15:8>(v7797)
  t806 = (v2899 & 0x1)
  t807 = extract<63:56>(v8092)
  t808 = extract<55:48>(v8092)
  t809 = extract<47:40>(v8092)
  t810 = extract<39:32>(v8092)
  t811 = extract<31:24>(v8092)
  t812 = extract<23:16>(v8092)
  t813 = extract<15:8>(v8092)
  t814 = extract<63:56>(v7938)
  t815 = extract<55:48>(v7938)
  t816 = extract<47:40>(v7938)
  t817 = extract<39:32>(v7938)
  t818 = extract<31:24>(v7844)
  t819 = extract<23:16>(v7844)
  t820 = extract<15:8>(v7844)
  t821 = extract<63:56>(v8252)
  t822 = extract<55:48>(v8252)
  t823 = extract<47:40>(v8252)
  t824 = extract<39:32>(v8252)
  t825 = extract<31:24>(v8252)
  t826 = extract<23:16>(v8252)
  t827 = extract<15:8>(v8252)
  t828 = (extract<31:0>(v8273) * 0x54df6e0d)
  t829 = extract<63:56>(v8363)
  t830 = extract<55:48>(v8363)
  t831 = extract<47:40>(v8363)
  t832 = extract<39:32>(v8363)
  t833 = extract<31:24>(v8363)
  t834 = extract<23:16>(v8363)
  t835 = extract<15:8>(v8363)
  t836 = extract<63:56>(v8396)
  t837 = extract<55:48>(v8396)
  t838 = extract<47:40>(v8396)
  t839 = extract<39:32>(v8396)
  t840 = extract<31:24>(v8396)
  t841 = extract<23:16>(v8396)
  t842 = extract<15:8>(v8396)
  t843 = extract<63:56>(v8429)
  t844 = extract<55:48>(v8429)
  t845 = extract<47:40>(v8429)
  t846 = extract<39:32>(v8429)
  t847 = extract<31:24>(v8429)
  t848 = extract<23:16>(v8429)
  t849 = extract<15:8>(v8429)
  t850 = extract<63:56>(v8464)
  t851 = extract<55:48>(v8464)
  t852 = extract<47:40>(v8464)
  t853 = extract<39:32>(v8464)
  t854 = extract<31:24>(v8464)
  t855 = extract<23:16>(v8464)
  t856 = extract<15:8>(v8464)
  t857 = extract<31:0>(v8448)
  t858 = (v8485 & 0x17db8)
  t859 = (v8488 + v8488)
  t860 = extract<31:0>((v8448 + v8483))
  t861 = (v8505 & 0x7fffff)
  t862 = -(v8496)
  t863 = extract<31:0>((v8448 + v8519))
  t864 = (v8527 + 0x17db8)
  t865 = (v8530 & 0x7fffff)
  t866 = (extract<31:0>(v8558) & 0x6f1594)
  t867 = (v8510 - 0x17db8)
  t868 = (v8539 - v8510)
  t869 = (extract<31:0>(v8549) + extract<31:0>(v8588))
  t870 = extract<31:0>((v8608 + v8616))
  t871 = (v8618 & 0x7fffff)
  t872 = (v8618 - v8565)
  t873 = (v8631 - extract<31:0>(v8605))
  t874 = (0x7fffff & v8640)
  t875 = (extract<31:0>(v8680) & 0xd0ae)
  t876 = (v8607 & 0x7fffff)
  t877 = (extract<31:0>(v8709) & extract<31:0>(v8588))
  t878 = (v8623 - 0x378aca)
  t879 = (extract<31:0>(v8736) | v8711)
  t880 = (v8565 | extract<31:0>(v8605))
  t881 = -(v8746)
  t882 = (v8754 & 0x7fffff)
  t883 = (extract<31:0>(v8777) & extract<31:0>(v8605))
  t884 = (v8649 - v8623)
  t885 = extract<63:56>(v8810)
  t886 = extract<55:48>(v8810)
  t887 = extract<47:40>(v8810)
  t888 = extract<39:32>(v8810)
  t889 = extract<31:24>(v8810)
  t890 = extract<23:16>(v8810)
  t891 = extract<15:8>(v8810)
  t892 = extract<63:56>(v8823)
  t893 = extract<55:48>(v8823)
  t894 = extract<47:40>(v8823)
  t895 = extract<39:32>(v8823)
  t896 = extract<31:24>(v8823)
  t897 = extract<23:16>(v8823)
  t898 = extract<15:8>(v8823)
  t899 = extract<63:56>(v8875)
  t900 = extract<55:48>(v8875)
  t901 = extract<47:40>(v8875)
  t902 = extract<39:32>(v8875)
  t903 = extract<31:24>(v8875)
  t904 = extract<23:16>(v8875)
  t905 = extract<15:8>(v8875)
  t906 = extract<63:56>(v8914)
  t907 = extract<55:48>(v8914)
  t908 = extract<47:40>(v8914)
  t909 = extract<39:32>(v8914)
  t910 = extract<31:24>(v8914)
  t911 = extract<23:16>(v8914)
  t912 = extract<15:8>(v8914)
  t913 = extract<63:56>(v8951)
  t914 = extract<55:48>(v8951)
  t915 = extract<47:40>(v8951)
  t916 = extract<39:32>(v8951)
  t917 = extract<31:24>(v8951)
  t918 = extract<23:16>(v8951)
  t919 = extract<15:8>(v8951)
  t920 = extract<63:56>(v8283)
  t921 = extract<55:48>(v8283)
  t922 = extract<47:40>(v8283)
  t923 = extract<39:32>(v8283)
  t924 = extract<31:24>(v8283)
  t925 = extract<23:16>(v8283)
  t926 = extract<15:8>(v8283)
  t927 = extract<63:56>(v8975)
  t928 = extract<55:48>(v8975)
  t929 = extract<47:40>(v8975)
  t930 = extract<39:32>(v8975)
  t931 = extract<31:24>(v8975)
  t932 = extract<23:16>(v8975)
  t933 = extract<15:8>(v8975)
  t934 = extract<63:56>(v8988)
  t935 = extract<55:48>(v8988)
  t936 = extract<47:40>(v8988)
  t937 = extract<39:32>(v8988)
  t938 = extract<31:24>(v8988)
  t939 = extract<23:16>(v8988)
  t940 = extract<15:8>(v8988)
  t941 = extract<63:56>(v9001)
  t942 = extract<55:48>(v9001)
  t943 = extract<47:40>(v9001)
  t944 = extract<39:32>(v9001)
  t945 = extract<31:24>(v9001)
  t946 = extract<23:16>(v9001)
  t947 = extract<15:8>(v9001)
  t948 = (extract<31:0>(v9014) | v8779)
  t949 = (v9016 | v8687)
  t950 = (v8738 + extract<31:0>(v8673))
  t951 = (v9032 - v9024)
  t952 = (v9041 + 0x6857)
  t953 = extract<63:56>(v9103)
  t954 = extract<55:48>(v9103)
  t955 = extract<47:40>(v9103)
  t956 = extract<39:32>(v9103)
  t957 = extract<31:24>(v9103)
  t958 = extract<23:16>(v9103)
  t959 = extract<15:8>(v9103)
  t960 = extract<63:56>(v9255)
  t961 = extract<55:48>(v9255)
  t962 = extract<47:40>(v9255)
  t963 = extract<39:32>(v9255)
  t964 = extract<31:24>(v9255)
  t965 = extract<23:16>(v9255)
  t966 = extract<15:8>(v9255)
  t967 = extract<63:56>(v9543)
  t968 = extract<55:48>(v9543)
  t969 = extract<47:40>(v9543)
  t970 = extract<39:32>(v9543)
  t971 = extract<31:24>(v9543)
  t972 = extract<23:16>(v9543)
  t973 = extract<15:8>(v9543)
  t974 = extract<31:0>(v10063)
  t975 = extract<31:0>(v10132)
  t976 = extract<31:0>(v10212)
  t977 = extract<31:0>(v10285)
  t978 = extract<31:0>(v10395)
  t979 = (v10434 - v10441)
  t980 = (extract<31:0>(v10458) & extract<31:0>(v10378))
  t981 = extract<31:0>(v10986)
  t982 = extract<31:0>(v11071)
  t983 = extract<63:56>(v11119)
  t984 = extract<55:48>(v11119)
  t985 = extract<47:40>(v11119)
  t986 = extract<39:32>(v11119)
  t987 = extract<31:24>(v11119)
  t988 = extract<23:16>(v11119)
  t989 = extract<15:8>(v11119)
  t990 = extract<31:0>(v11156)
  t991 = extract<63:56>(v11204)
  t992 = extract<55:48>(v11204)
  t993 = extract<47:40>(v11204)
  t994 = extract<39:32>(v11204)
  t995 = extract<31:24>(v11204)
  t996 = extract<23:16>(v11204)
  t997 = extract<15:8>(v11204)
  t998 = extract<31:0>(v11290)
  t999 = extract<63:56>(v11345)
  t1000 = extract<55:48>(v11345)
  t1001 = extract<47:40>(v11345)
  t1002 = extract<39:32>(v11345)
  t1003 = extract<31:24>(v11345)
  t1004 = extract<23:16>(v11345)
  t1005 = extract<15:8>(v11345)
  t1006 = (((v11269 == 1) ? 0x1 : 0x0) & 0x1)
  t1007 = zext<?>(v11367)
  t1008 = (extract<31:0>(v11365) & v11368)
  t1009 = extract<63:56>(v11372)
  t1010 = extract<55:48>(v11372)
  t1011 = extract<47:40>(v11372)
  t1012 = extract<39:32>(v11372)
  t1013 = extract<31:24>(v11371)
  t1014 = extract<23:16>(v11371)
  t1015 = extract<15:8>(v11371)
  t1016 = extract<31:0>(v11407)
  t1017 = extract<63:56>(v11446)
  t1018 = extract<55:48>(v11446)
  t1019 = extract<47:40>(v11446)
  t1020 = extract<39:32>(v11446)
  t1021 = extract<31:24>(v11446)
  t1022 = extract<23:16>(v11446)
  t1023 = extract<15:8>(v11446)
  t1024 = extract<63:56>(v11995)
  t1025 = extract<55:48>(v11995)
  t1026 = extract<47:40>(v11995)
  t1027 = extract<39:32>(v11995)
  t1028 = extract<31:24>(v11995)
  t1029 = extract<23:16>(v11995)
  t1030 = extract<15:8>(v11995)
  t1031 = extract<63:56>(v12051)
  t1032 = extract<55:48>(v12051)
  t1033 = extract<47:40>(v12051)
  t1034 = extract<39:32>(v12051)
  t1035 = extract<31:24>(v12051)
  t1036 = extract<23:16>(v12051)
  t1037 = extract<15:8>(v12051)
  t1038 = extract<63:56>(v12352)
  t1039 = extract<55:48>(v12352)
  t1040 = extract<47:40>(v12352)
  t1041 = extract<39:32>(v12352)
  t1042 = extract<31:24>(v12352)
  t1043 = extract<23:16>(v12352)
  t1044 = extract<15:8>(v12352)
  t1045 = extract<31:0>(v12372)
  t1046 = (v12376 & 0x3ffffff)
  t1047 = (v12387 & 0x2b36b6)
  t1048 = (v12390 + v12390)
  t1049 = extract<31:0>((0x22b36b6 + v12372))
  t1050 = (v12407 & 0x3ffffff)
  t1051 = -(v12398)
  t1052 = (v12418 + extract<31:0>(v12372))
  t1053 = (v12427 + 0x22b36b6)
  t1054 = (v12436 & 0x3ffffff)
  t1055 = extract<31:0>(v12455)
  t1056 = (v12462 & 0x3ffffff)
  t1057 = extract<63:56>(v12372)
  t1058 = extract<55:48>(v12372)
  t1059 = extract<47:40>(v12372)
  t1060 = extract<39:32>(v12372)
  t1061 = extract<31:24>(v12372)
  t1062 = extract<23:16>(v12372)
  t1063 = extract<15:8>(v12372)
  t1064 = (extract<31:0>(v12488) & 0x37b0aaf)
  t1065 = (v12445 - v12410)
  t1066 = (v12410 - v12379)
  t1067 = ((extract<31:0>(v12455) + 0x3bd8557) + zext<?>(v12522))
  t1068 = (v12528 - v12495)
  t1069 = (v12539 - extract<31:0>(v12518))
  t1070 = (v12548 & 0x3ffffff)
  t1071 = (extract<31:0>(v12590) & 0x4cf)
  t1072 = (v12528 & 0x3ffffff)
  t1073 = (v12495 + extract<31:0>(v12518))
  t1074 = -(v12613)
  t1075 = (v12622 & 0x3ffffff)
  t1076 = (extract<31:0>(v12645) & extract<31:0>(v12518))
  t1077 = (v12573 - v12605)
  t1078 = (extract<31:0>(v12670) | v12647)
  t1079 = (v12672 + v12597)
  t1080 = (v12605 - v12465)
  t1081 = (extract<31:0>(v12697) - v12680)
  t1082 = (v12705 + 0x267)
  t1083 = extract<63:56>(v12829)
  t1084 = extract<55:48>(v12829)
  t1085 = extract<47:40>(v12829)
  t1086 = extract<39:32>(v12829)
  t1087 = extract<31:24>(v12829)
  t1088 = extract<23:16>(v12829)
  t1089 = extract<15:8>(v12829)
  t1090 = (((v13594 == 0) ? 0x1 : 0x0) & 0x1a)
  t1091 = zext<?>(v13612)
  t1092 = extract<63:56>(v13629)
  t1093 = extract<55:48>(v13629)
  t1094 = extract<47:40>(v13629)
  t1095 = extract<39:32>(v13629)
  t1096 = extract<31:24>(v13629)
  t1097 = extract<23:16>(v13629)
  t1098 = extract<15:8>(v13629)
  t1099 = (extract<31:0>(v14076) & 0x1f2cde)
  t1100 = (v14060 - v14053)
  t1101 = (extract<31:0>(v14106) | v14083)
  t1102 = (v14053 - v14018)
  t1103 = extract<63:56>(v14124)
  t1104 = extract<55:48>(v14124)
  t1105 = extract<47:40>(v14124)
  t1106 = extract<39:32>(v14124)
  t1107 = extract<31:24>(v14124)
  t1108 = extract<23:16>(v14124)
  t1109 = extract<15:8>(v14124)
  t1110 = extract<63:56>(v14137)
  t1111 = extract<55:48>(v14137)
  t1112 = extract<47:40>(v14137)
  t1113 = extract<39:32>(v14137)
  t1114 = extract<31:24>(v14137)
  t1115 = extract<23:16>(v14137)
  t1116 = extract<15:8>(v14137)
  t1117 = extract<63:56>(v13476)
  t1118 = extract<55:48>(v13476)
  t1119 = extract<47:40>(v13476)
  t1120 = extract<39:32>(v13476)
  t1121 = extract<31:24>(v13476)
  t1122 = extract<23:16>(v13476)
  t1123 = extract<15:8>(v13476)
  t1124 = extract<63:56>(v14161)
  t1125 = extract<55:48>(v14161)
  t1126 = extract<47:40>(v14161)
  t1127 = extract<39:32>(v14161)
  t1128 = extract<31:24>(v14161)
  t1129 = extract<23:16>(v14161)
  t1130 = extract<15:8>(v14161)
  t1131 = extract<63:56>(v13836)
  t1132 = extract<55:48>(v13836)
  t1133 = extract<47:40>(v13836)
  t1134 = extract<39:32>(v13836)
  t1135 = extract<31:24>(v13836)
  t1136 = extract<23:16>(v13836)
  t1137 = extract<15:8>(v13836)
  t1138 = extract<63:56>(v13875)
  t1139 = extract<55:48>(v13875)
  t1140 = extract<47:40>(v13875)
  t1141 = extract<39:32>(v13875)
  t1142 = extract<31:24>(v13875)
  t1143 = extract<23:16>(v13875)
  t1144 = extract<15:8>(v13875)
  t1145 = (extract<31:0>(v14069) + zext<?>(v14118))
  t1146 = (v14231 - v14108)
  t1147 = (v14240 + 0x2f966f)
  t1148 = extract<63:56>(v14416)
  t1149 = extract<55:48>(v14416)
  t1150 = extract<47:40>(v14416)
  t1151 = extract<39:32>(v14416)
  t1152 = extract<31:24>(v14416)
  t1153 = extract<23:16>(v14416)
  t1154 = extract<15:8>(v14416)
  t1155 = extract<63:56>(v14523)
  t1156 = extract<55:48>(v14523)
  t1157 = extract<47:40>(v14523)
  t1158 = extract<39:32>(v14523)
  t1159 = extract<31:24>(v14523)
  t1160 = extract<23:16>(v14523)
  t1161 = extract<15:8>(v14523)
  t1162 = extract<63:56>(v14758)
  t1163 = extract<55:48>(v14758)
  t1164 = extract<47:40>(v14758)
  t1165 = extract<39:32>(v14758)
  t1166 = extract<31:24>(v14758)
  t1167 = extract<23:16>(v14758)
  t1168 = extract<15:8>(v14758)
  t1169 = extract<63:56>(v14766)
  t1170 = extract<55:48>(v14766)
  t1171 = extract<47:40>(v14766)
  t1172 = extract<39:32>(v14766)
  t1173 = extract<31:24>(v14766)
  t1174 = extract<23:16>(v14766)
  t1175 = extract<15:8>(v14766)
  t1176 = extract<63:56>(v14798)
  t1177 = extract<55:48>(v14798)
  t1178 = extract<47:40>(v14798)
  t1179 = extract<39:32>(v14798)
  t1180 = extract<31:24>(v14798)
  t1181 = extract<23:16>(v14798)
  t1182 = extract<15:8>(v14798)
  t1183 = extract<63:56>(v14796)
  t1184 = extract<55:48>(v14796)
  t1185 = extract<47:40>(v14796)
  t1186 = extract<39:32>(v14796)
  t1187 = extract<31:24>(v14796)
  t1188 = extract<23:16>(v14796)
  t1189 = extract<15:8>(v14796)
  t1190 = extract<7:0>(v14976)
  t1191 = (0x2 * extract<7:0>(v14976))
  t1192 = (0x3 * extract<7:0>(v14976))
  t1193 = (0x4 * extract<7:0>(v14976))
  t1194 = (0x5 * extract<7:0>(v14976))
  t1195 = (0x6 * extract<7:0>(v14976))
  t1196 = (0x7 * extract<7:0>(v14976))
  t1197 = (0x8 * extract<7:0>(v14976))
  t1198 = (0x9 * extract<7:0>(v14976))
  t1199 = (0xa * extract<7:0>(v14976))
  t1200 = (0xb * extract<7:0>(v14976))
  t1201 = (0xc * extract<7:0>(v14976))
  t1202 = (0xd * extract<7:0>(v14976))
  t1203 = (0xe * extract<7:0>(v14976))
  t1204 = (0xf * extract<7:0>(v14976))
  t1205 = (0x10 * extract<7:0>(v14976))
  t1206 = (0x11 * extract<7:0>(v14976))
  t1207 = (0x12 * extract<7:0>(v14976))
  t1208 = (0x13 * extract<7:0>(v14976))
  t1209 = (0x14 * extract<7:0>(v14976))
  t1210 = (0x15 * extract<7:0>(v14976))
  t1211 = (0x16 * extract<7:0>(v14976))
  t1212 = (0x17 * extract<7:0>(v14976))
  t1213 = (0x18 * extract<7:0>(v14976))
  t1214 = (0x19 * extract<7:0>(v14976))
  t1215 = (0x1a * extract<7:0>(v14976))
  t1216 = (0x1b * extract<7:0>(v14976))
  t1217 = (0x1c * extract<7:0>(v14976))
  t1218 = (0x1d * extract<7:0>(v14976))
  t1219 = (0x1e * extract<7:0>(v14976))
  t1220 = (0x1f * extract<7:0>(v14976))
  t1221 = (0x20 * extract<7:0>(v14976))
  t1222 = (0x21 * extract<7:0>(v14976))
  t1223 = (0x22 * extract<7:0>(v14976))
  t1224 = (0x23 * extract<7:0>(v14976))
  t1225 = (0x24 * extract<7:0>(v14976))
  t1226 = (0x25 * extract<7:0>(v14976))
  t1227 = (0x26 * extract<7:0>(v14976))
  t1228 = (0x27 * extract<7:0>(v14976))
  t1229 = (0x28 * extract<7:0>(v14976))
  t1230 = (0x29 * extract<7:0>(v14976))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14003e1b9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e83ad7: mov rbp, rsp
    rbp = v2770;

    // 0x140e83ae1: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140e83ae9: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140e83af8: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140e83b23: setb bl
    rbx = t1;

    // 0x140e83b3e: mov r9, rcx
    r9 = v2872;

    // 0x140e83b52: mov r11d, esi
    r11 = t2;

    // 0x140e83b55: shr r11d, 0x1f
    r11 = t3;

    // 0x140e83b60: mov rcx, r8
    rcx = v2792;

    // 0x140e83b77: imul rax, r11
    rax = t4;

    // 0x140e83b82: mov rdi, r8
    rdi = v2935;

    // 0x140e83b85: mov r15, r8
    r15 = v2935;

    // 0x140e83b8e: sub rdx, rax
    rdx = t5;

    // 0x140e83b94: add r14, rax
    r14 = t6;

    // 0x140e83b97: mov eax, ebx
    rax = t7;

    // 0x140e83b99: or al, r9b
    rax = t8;

    // 0x140e83ba3: add r14, rdx
    r14 = v2973;

    // 0x140e83bc4: imul r9, r11
    r9 = t9;

    // 0x140e83bcb: sub rdx, r9
    rdx = t10;

    // 0x140e83bd1: add r8, r9
    r8 = t11;

    // 0x140e83bd8: add r8, rdx
    r8 = v3054;

    // 0x140e83bdb: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140e83be6: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140e83c0a: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140e83c1c: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140e83c40: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140e83c4f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140e83c5e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140e83c6a: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140e83c79: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140e83c88: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140e83c97: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140e83c9f: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140e83cf5: mov rdx, r10
    rdx = v2807;

    // 0x140e83d10: imul r10, r11
    r10 = t12;

    // 0x140e83d17: sub r9, r10
    r9 = t13;

    // 0x140e83d21: add r8, r10
    r8 = t14;

    // 0x140e83d28: add r8, r9
    r8 = v3391;

    // 0x140e83d5b: imul rsi, r11
    rsi = t15;

    // 0x140e83d5f: sub r9, rsi
    r9 = t16;

    // 0x140e83d65: add r8, rsi
    r8 = t17;

    // 0x140e83d6c: add r8, r9
    r8 = v3470;

    // 0x140e83d89: mov r8, rax
    r8 = v3269;

    // 0x140e83d8c: and rax, rcx
    rax = t18;

    // 0x140e83d8f: lea rdi, [r8 + 0x78]
    rdi = t19;

    // 0x140e83d93: and rdi, rcx
    rdi = t20;

    // 0x140e83d96: mov rsi, r8
    rsi = v3496;

    // 0x140e83d99: mov r13, r8
    r13 = v3496;

    // 0x140e83d9c: shr rsi, 0x24
    rsi = t21;

    // 0x140e83da3: mov r8d, esi
    r8 = t22;

    // 0x140e83da6: adc r8d, 0
    r8 = t23;

    // 0x140e83daa: shl r8, 0x24
    r8 = t24;

    // 0x140e83dae: or r8, rdi
    r8 = t25;

    // 0x140e83db8: mov rdi, rdx
    rdi = v3559;

    // 0x140e83dbb: sub rdi, r8
    rdi = t26;

    // 0x140e83dbe: imul rdi, r11
    rdi = t27;

    // 0x140e83dc2: mov r9, r15
    r9 = v2939;

    // 0x140e83dc5: sub r9, r8
    r9 = t28;

    // 0x140e83dc8: add r8, rdi
    r8 = t29;

    // 0x140e83dcb: sub r9, rdi
    r9 = t30;

    // 0x140e83dd2: lea rdi, [r13 + 0x68]
    rdi = t31;

    // 0x140e83dd6: and rdi, rcx
    rdi = t32;

    // 0x140e83ddd: mov r10d, esi
    r10 = t33;

    // 0x140e83de0: adc r10d, 0
    r10 = t34;

    // 0x140e83dea: shl r10, 0x24
    r10 = t35;

    // 0x140e83dee: or r10, rdi
    r10 = t36;

    // 0x140e83df1: mov rdi, rdx
    rdi = v3559;

    // 0x140e83df4: sub rdi, r10
    rdi = t37;

    // 0x140e83df7: imul rdi, r11
    rdi = t38;

    // 0x140e83dfb: mov r8, r15
    r8 = v2939;

    // 0x140e83dfe: sub r8, r10
    r8 = t39;

    // 0x140e83e01: lea r9, [rdi + r10]
    r9 = t40;

    // 0x140e83e05: sub r8, rdi
    r8 = t41;

    // 0x140e83e12: lea rdi, [r13 + 0x58]
    rdi = t42;

    // 0x140e83e16: mov r10, rcx
    r10 = v3494;

    // 0x140e83e19: and rdi, rcx
    rdi = t43;

    // 0x140e83e23: mov r8d, esi
    r8 = t44;

    // 0x140e83e26: adc r8d, 0
    r8 = t45;

    // 0x140e83e2a: shl r8, 0x24
    r8 = t46;

    // 0x140e83e2e: or r8, rdi
    r8 = t47;

    // 0x140e83e31: mov rdi, rdx
    rdi = v3559;

    // 0x140e83e34: sub rdi, r8
    rdi = t48;

    // 0x140e83e37: imul rdi, r11
    rdi = t49;

    // 0x140e83e3b: mov r9, r15
    r9 = v2939;

    // 0x140e83e3e: sub r9, r8
    r9 = t50;

    // 0x140e83e41: add r8, rdi
    r8 = t51;

    // 0x140e83e44: sub r9, rdi
    r9 = t52;

    // 0x140e83e4b: mov rcx, rbx
    rcx = v2991;

    // 0x140e83e54: lea rdi, [r13 + 0x48]
    rdi = t53;

    // 0x140e83e58: and rdi, r10
    rdi = t54;

    // 0x140e83e5e: mov r8d, esi
    r8 = t55;

    // 0x140e83e61: adc r8d, 0
    r8 = t56;

    // 0x140e83e65: shl r8, 0x24
    r8 = t57;

    // 0x140e83e69: or r8, rdi
    r8 = t58;

    // 0x140e83e6c: mov rax, rdx
    rax = v3559;

    // 0x140e83e6f: mov rdi, rdx
    rdi = v3559;

    // 0x140e83e72: sub rdi, r8
    rdi = t59;

    // 0x140e83e75: imul rdi, r11
    rdi = t60;

    // 0x140e83e79: mov r9, r15
    r9 = v2939;

    // 0x140e83e7c: sub r9, r8
    r9 = t61;

    // 0x140e83e7f: add r8, rdi
    r8 = t62;

    // 0x140e83e82: sub r9, rdi
    r9 = t63;

    // 0x140e83e8e: lea rdi, [r13 + 0x18]
    rdi = t64;

    // 0x140e83e92: and rdi, r10
    rdi = t65;

    // 0x140e83e95: mov rdx, r10
    rdx = v3726;

    // 0x140e83e9c: mov r8d, esi
    r8 = t66;

    // 0x140e83e9f: adc r8d, 0
    r8 = t67;

    // 0x140e83ea3: shl r8, 0x24
    r8 = t68;

    // 0x140e83ea7: or r8, rdi
    r8 = t69;

    // 0x140e83eaa: mov rdi, rax
    rdi = v3888;

    // 0x140e83ead: sub rdi, r8
    rdi = t70;

    // 0x140e83eb0: imul rdi, r11
    rdi = t71;

    // 0x140e83eb4: mov r9, r15
    r9 = v2939;

    // 0x140e83eb7: sub r9, r8
    r9 = t72;

    // 0x140e83eba: add r8, rdi
    r8 = t73;

    // 0x140e83ebd: sub r9, rdi
    r9 = t74;

    // 0x140e83efa: lea rdi, [r13 + 0x28]
    rdi = t75;

    // 0x140e83efe: and rdi, rdx
    rdi = t76;

    // 0x140e83f05: mov r8d, esi
    r8 = t77;

    // 0x140e83f08: adc r8d, 0
    r8 = t78;

    // 0x140e83f0c: shl r8, 0x24
    r8 = t79;

    // 0x140e83f10: or r8, rdi
    r8 = t80;

    // 0x140e83f13: mov rdi, rax
    rdi = v3888;

    // 0x140e83f16: sub rdi, r8
    rdi = t81;

    // 0x140e83f19: imul rdi, r11
    rdi = t82;

    // 0x140e83f1d: mov r9, r15
    r9 = v2939;

    // 0x140e83f20: sub r9, r8
    r9 = t83;

    // 0x140e83f23: sub r9, rdi
    r9 = t84;

    // 0x140e83f2a: lea r10, [rdi + r8]
    r10 = t85;

    // 0x140e83f34: lea r9, [r13 + 0x38]
    r9 = t86;

    // 0x140e83f3c: and r9, rdx
    r9 = t87;

    // 0x140e83f43: mov r10d, esi
    r10 = t88;

    // 0x140e83f4a: adc r10d, 0
    r10 = t89;

    // 0x140e83f4e: shl r10, 0x24
    r10 = t90;

    // 0x140e83f52: or r10, r9
    r10 = t91;

    // 0x140e83f55: mov r9, rax
    r9 = v3888;

    // 0x140e83f58: sub r9, r10
    r9 = t92;

    // 0x140e83f5b: imul r9, r11
    r9 = t93;

    // 0x140e83f63: mov rbx, r15
    rbx = v2939;

    // 0x140e83f66: sub rbx, r10
    rbx = t94;

    // 0x140e83f69: add r10, r9
    r10 = t95;

    // 0x140e83f6c: sub rbx, r9
    rbx = t96;

    // 0x140e83f6f: mov rax, rcx
    rax = v3824;

    // 0x140e83f92: lea rcx, [r13 + 0x20]
    rcx = t97;

    // 0x140e83f96: and rcx, rdx
    rcx = t98;

    // 0x140e83f9d: mov edx, esi
    rdx = t99;

    // 0x140e83f9f: adc edx, 0
    rdx = t100;

    // 0x140e83fa2: shl rdx, 0x24
    rdx = t101;

    // 0x140e83fa6: or rdx, rcx
    rdx = t102;

    // 0x140e83fb0: sub rcx, rdx
    rcx = t103;

    // 0x140e83fb3: imul rcx, r11
    rcx = t104;

    // 0x140e83fb7: mov r9, r15
    r9 = v2939;

    // 0x140e83fba: sub r9, rdx
    r9 = t105;

    // 0x140e83fbd: add rdx, rcx
    rdx = t106;

    // 0x140e83fc0: sub r9, rcx
    r9 = t107;

    // 0x140e83fcd: mov r11, qword ptr [rbp - 0x28]
    r11 = v2807;

    // 0x140e83ff6: mov r14, qword ptr [rbp - 0x60]
    r14 = v2909;

    // 0x140e8400a: add r8, r15
    r8 = t108;

    // 0x140e8400d: add r8, rdi
    r8 = t109;

    // 0x140e84010: mov rax, qword ptr [rbp - 0x30]
    rax = v2826;

    // 0x140e84014: imul r8, rax
    r8 = v4524;

    // 0x140e84046: mov rsi, rdx
    rsi = v4542;

    // 0x140e84068: mov r10, rdx
    r10 = v4542;

    // 0x140e84090: sub r12, r8
    r12 = t110;

    // 0x140e84093: add r8, r9
    r8 = t111;

    // 0x140e84096: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2872;

    // 0x140e8409e: add r8, r12
    r8 = v4703;

    // 0x140e840d2: imul r12, rax
    r12 = v4761;

    // 0x140e840e3: mov rcx, r11
    rcx = v4453;

    // 0x140e8410d: add r9, r13
    r9 = v4828;

    // 0x140e84110: mov r11, qword ptr [rbp - 0x68]
    r11 = v3516;

    // 0x140e84114: lea r15, [r11 + 0x40]
    r15 = t112;

    // 0x140e84122: and r15, rax
    r15 = t113;

    // 0x140e84129: mov rax, qword ptr [rbp - 0x18]
    rax = v3518;

    // 0x140e8412d: adc eax, 0
    rax = t114;

    // 0x140e84130: shl rax, 0x24
    rax = t115;

    // 0x140e84134: or rax, r15
    rax = t116;

    // 0x140e84142: sub r15, rax
    r15 = t117;

    // 0x140e84145: imul r15, qword ptr [rbp - 0x38]
    r15 = t118;

    // 0x140e84155: mov r11, rdi
    r11 = v4922;

    // 0x140e84158: sub r11, rax
    r11 = t119;

    // 0x140e8415b: sub r11, r15
    r11 = t120;

    // 0x140e84194: mov r12, rcx
    r12 = v5011;

    // 0x140e841c8: mov r12, qword ptr [rbp - 0x10]
    r12 = v2872;

    // 0x140e84239: mov r9, rax
    r9 = v5263;

    // 0x140e842c4: mov r9, rax
    r9 = v5498;

    // 0x140e84310: mov r9, rax
    r9 = v5620;

    // 0x140e8435c: mov r9, rax
    r9 = v5742;

    // 0x140e84382: mov r15, rdi
    r15 = v4922;

    // 0x140e843a9: mov rax, rsi
    rax = v5866;

    // 0x140e843d5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3217;

    // 0x140e843d9: mov r10, rbx
    r10 = v5937;

    // 0x140e843dc: xor r10, r8
    r10 = v5935;

    // 0x140e843e3: mov rdx, r10
    rdx = v5948;

    // 0x140e843ea: mov r13, qword ptr [rbp - 0x28]
    r13 = v2807;

    // 0x140e843f5: mov r9, r10
    r9 = v5948;

    // 0x140e84408: mov rsi, r14
    rsi = v6008;

    // 0x140e8441c: mov r10, rbx
    r10 = v5937;

    // 0x140e8441f: xor r10, r8
    r10 = v6029;

    // 0x140e84426: mov rdx, r10
    rdx = v6040;

    // 0x140e8442d: mov rdi, r10
    rdi = v6040;

    // 0x140e8445b: mov r10, rbx
    r10 = v5937;

    // 0x140e8445e: mov r14, rbx
    r14 = v5937;

    // 0x140e84461: xor r10, r9
    r10 = v6101;

    // 0x140e84468: mov rdx, r10
    rdx = v6114;

    // 0x140e8446f: mov rbx, r10
    rbx = v6114;

    // 0x140e8449d: mov rbx, r14
    rbx = v6105;

    // 0x140e844a0: mov r15, r14
    r15 = v6105;

    // 0x140e844a3: xor rbx, r10
    rbx = v6174;

    // 0x140e844aa: mov rdx, rbx
    rdx = v6187;

    // 0x140e844b1: mov r14, rbx
    r14 = v6187;

    // 0x140e844f2: mov r10, r15
    r10 = v6178;

    // 0x140e844f5: xor r10, r9
    r10 = v6278;

    // 0x140e844fc: mov rdx, r10
    rdx = v6289;

    // 0x140e84503: mov r14, r10
    r14 = v6289;

    // 0x140e8452c: mov rsi, rcx
    rsi = v6357;

    // 0x140e84539: mov r12, qword ptr [rbp - 0x58]
    r12 = v3139;

    // 0x140e8453d: mov r10, r12
    r10 = v6363;

    // 0x140e84547: mov rdx, r10
    rdx = v6374;

    // 0x140e8454e: mov r11, r13
    r11 = v5961;

    // 0x140e84558: mov r9, r10
    r9 = v6374;

    // 0x140e84578: mov r15, r12
    r15 = v6363;

    // 0x140e84582: mov rdx, r15
    rdx = v6455;

    // 0x140e84589: mov rbx, r15
    rbx = v6455;

    // 0x140e845b1: mov r15, r12
    r15 = v6363;

    // 0x140e845b4: mov r10, r12
    r10 = v6363;

    // 0x140e845be: mov rdx, r10
    rdx = v6530;

    // 0x140e845c5: mov r14, r10
    r14 = v6530;

    // 0x140e845df: mov rdx, rcx
    rdx = v6565;

    // 0x140e84600: mov r10, rcx
    r10 = v6605;

    // 0x140e8460e: mov r12, qword ptr [rbp - 0x30]
    r12 = v2826;

    // 0x140e84622: sub rdi, r8
    rdi = v6640;

    // 0x140e8462c: imul rdi, rcx
    rdi = v6642;

    // 0x140e84630: mov rcx, rdx
    rcx = v6572;

    // 0x140e84643: mov r14, r15
    r14 = v6519;

    // 0x140e84646: mov r13, r15
    r13 = v6519;

    // 0x140e84650: mov rdx, r14
    rdx = v6691;

    // 0x140e84657: mov r15, r14
    r15 = v6691;

    // 0x140e84664: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4879;

    // 0x140e84668: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4907;

    // 0x140e8466c: add rcx, rdx
    rcx = t121;

    // 0x140e84672: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4942;

    // 0x140e846a7: mov r11, rdx
    r11 = v6798;

    // 0x140e846b8: mov r10, r13
    r10 = v6682;

    // 0x140e846c2: mov rdx, r10
    rdx = v6829;

    // 0x140e846c9: mov rbx, r10
    rbx = v6829;

    // 0x140e846e4: add rdi, r8
    rdi = v6663;

    // 0x140e846e7: mov rax, rbx
    rax = v6873;

    // 0x140e846fe: add rsi, rdi
    rsi = v6891;

    // 0x140e84701: mov rax, qword ptr [rbp - 0x38]
    rax = v2900;

    // 0x140e84705: and al, r12b
    rax = t122;

    // 0x140e84715: movzx eax, al
    rax = t123;

    // 0x140e8471c: imul r9, rax
    r9 = t124;

    // 0x140e8472d: sub r10, r9
    r10 = t125;

    // 0x140e8473a: mov r12, qword ptr [rbp - 0x48]
    r12 = v3126;

    // 0x140e8473e: mov r8, r12
    r8 = v6989;

    // 0x140e84741: xor r8, r13
    r8 = t126;

    // 0x140e84744: imul r8, r13
    r8 = t127;

    // 0x140e84748: mov rdx, r8
    rdx = v7000;

    // 0x140e8474b: shr rdx, 0x3c
    rdx = t128;

    // 0x140e8474f: mov r14, qword ptr [rbp - 0x28]
    r14 = v2807;

    // 0x140e8475a: mov r15, r8
    r15 = v7000;

    // 0x140e8475f: shr r15, cl
    r15 = t129;

    // 0x140e84762: mov ecx, edx
    rcx = t130;

    // 0x140e84764: shr r15, cl
    r15 = t131;

    // 0x140e84767: xor r15, r8
    r15 = t132;

    // 0x140e84774: mov r11, r12
    r11 = v6989;

    // 0x140e84777: xor r11, r8
    r11 = t133;

    // 0x140e8477a: imul r11, r8
    r11 = t134;

    // 0x140e8477e: mov rdx, r11
    rdx = v7071;

    // 0x140e84781: shr rdx, 0x3c
    rdx = t135;

    // 0x140e84785: mov rbx, r11
    rbx = v7071;

    // 0x140e8478a: shr rbx, cl
    rbx = t136;

    // 0x140e8478d: mov ecx, edx
    rcx = t137;

    // 0x140e8478f: shr rbx, cl
    rbx = t138;

    // 0x140e84792: imul r15, r13
    r15 = t139;

    // 0x140e84796: xor rbx, r11
    rbx = t140;

    // 0x140e84799: imul rbx, r8
    rbx = t141;

    // 0x140e8479d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2872;

    // 0x140e847b5: xor rbx, r15
    rbx = t142;

    // 0x140e847c8: sete r13b
    r13 = t143;

    // 0x140e847d6: mov rbx, r12
    rbx = v6989;

    // 0x140e847d9: xor rbx, r11
    rbx = t144;

    // 0x140e847dc: imul rbx, r11
    rbx = t145;

    // 0x140e847e0: mov rdx, rbx
    rdx = v7185;

    // 0x140e847e3: shr rdx, 0x3c
    rdx = t146;

    // 0x140e847e7: mov r14, rbx
    r14 = v7185;

    // 0x140e847ec: shr r14, cl
    r14 = t147;

    // 0x140e847ef: mov ecx, edx
    rcx = t148;

    // 0x140e847f1: shr r14, cl
    r14 = t149;

    // 0x140e847f4: xor r14, rbx
    r14 = t150;

    // 0x140e847f7: imul r14, r11
    r14 = t151;

    // 0x140e847fb: xor r14, r15
    r14 = t152;

    // 0x140e8480b: sete dil
    rdi = t153;

    // 0x140e8481d: mov r14, r12
    r14 = v6989;

    // 0x140e84820: xor r14, r11
    r14 = t154;

    // 0x140e84823: imul r14, r11
    r14 = t155;

    // 0x140e84827: mov rdx, r14
    rdx = v7264;

    // 0x140e8482a: shr rdx, 0x3c
    rdx = t156;

    // 0x140e8482e: mov rbx, r14
    rbx = v7264;

    // 0x140e84833: shr rbx, cl
    rbx = t157;

    // 0x140e84836: mov ecx, edx
    rcx = t158;

    // 0x140e84838: shr rbx, cl
    rbx = t159;

    // 0x140e8483b: xor rbx, r14
    rbx = t160;

    // 0x140e8483e: imul rbx, r11
    rbx = t161;

    // 0x140e84842: mov r11d, r13d
    r11 = t162;

    // 0x140e84845: and r11b, dil
    r11 = t163;

    // 0x140e84848: and r11b, r8b
    r11 = t164;

    // 0x140e8484b: xor rbx, r15
    rbx = t165;

    // 0x140e8485e: sete r14b
    r14 = t166;

    // 0x140e8486c: mov rcx, r12
    rcx = v6989;

    // 0x140e8486f: xor rcx, rbx
    rcx = t167;

    // 0x140e84872: imul rcx, rbx
    rcx = t168;

    // 0x140e84876: mov rdx, rcx
    rdx = v7363;

    // 0x140e84879: shr rdx, 0x3c
    rdx = t169;

    // 0x140e8487d: mov r12, rcx
    r12 = v7363;

    // 0x140e84880: mov rdi, rcx
    rdi = v7363;

    // 0x140e84885: shr r12, cl
    r12 = t170;

    // 0x140e84888: mov ecx, edx
    rcx = t171;

    // 0x140e8488a: shr r12, cl
    r12 = t172;

    // 0x140e8488d: xor r12, rdi
    r12 = t173;

    // 0x140e84890: imul r12, rbx
    r12 = t174;

    // 0x140e84894: xor r12, r15
    r12 = t175;

    // 0x140e8489b: mov rax, r12
    rax = v7410;

    // 0x140e8489e: sub rax, rsi
    rax = t176;

    // 0x140e848a1: sub rax, r9
    rax = t177;

    // 0x140e848a4: sub rax, r10
    rax = v7438;

    // 0x140e848b1: add rcx, rax
    rcx = t178;

    // 0x140e848bb: add rsi, r9
    rsi = t179;

    // 0x140e848be: add rsi, r10
    rsi = v7472;

    // 0x140e848cb: add rax, rsi
    rax = t180;

    // 0x140e848e0: add rax, rcx
    rax = v7490;

    // 0x140e848f1: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3191;

    // 0x140e848f8: mov rdx, r10
    rdx = v7543;

    // 0x140e848fb: and rdx, rcx
    rdx = t181;

    // 0x140e848fe: add rdx, rdx
    rdx = t182;

    // 0x140e84901: lea rax, [r10 + rcx]
    rax = t183;

    // 0x140e84905: mov r9, r10
    r9 = v7543;

    // 0x140e84908: mov rsi, rax
    rsi = v7562;

    // 0x140e8490b: sub rax, rdx
    rax = t184;

    // 0x140e84918: and rsi, rdx
    rsi = t185;

    // 0x140e8491b: and rax, rdx
    rax = t186;

    // 0x140e8491e: mov rdx, r10
    rdx = v7543;

    // 0x140e84921: shr rdx, 0x24
    rdx = t187;

    // 0x140e84925: shr r9, 0x23
    r9 = t188;

    // 0x140e84929: and r9d, 0x8e2608e
    r9 = t189;

    // 0x140e84935: seta bl
    rbx = t190;

    // 0x140e84938: or ebx, r9d
    rbx = t191;

    // 0x140e8493e: adc edx, 0
    rdx = t192;

    // 0x140e84941: sub edx, ebx
    rdx = t193;

    // 0x140e84943: add edx, 0xc713047
    rdx = t194;

    // 0x140e84949: shl rdx, 0x24
    rdx = t195;

    // 0x140e8494d: or rdx, rax
    rdx = t196;

    // 0x140e8495a: imul rax, rdx
    rax = t197;

    // 0x140e8495e: mov r12, qword ptr [rbp - 0x168]
    r12 = v3243;

    // 0x140e84965: sub rax, r12
    rax = t198;

    // 0x140e84968: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6650;

    // 0x140e8496c: or rcx, qword ptr [rbp - 0x18]
    rcx = v7706;

    // 0x140e84974: imul rax, rcx
    rax = v7698;

    // 0x140e84978: add rax, r12
    rax = t199;

    // 0x140e84985: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3087;

    // 0x140e8498c: imul rcx, rdx
    rcx = t200;

    // 0x140e84990: sub rdx, rax
    rdx = t201;

    // 0x140e84993: mov r9, qword ptr [rbp - 0x40]
    r9 = v6952;

    // 0x140e84997: imul rdx, r9
    rdx = t202;

    // 0x140e8499b: sub rcx, rax
    rcx = t203;

    // 0x140e8499e: sub rcx, rdx
    rcx = t204;

    // 0x140e849a1: add rdx, rax
    rdx = t205;

    // 0x140e849a4: mov r8, qword ptr [rbp - 0xf8]
    r8 = v7131;

    // 0x140e849ab: or r15, r8
    r15 = v7784;

    // 0x140e849b2: add rdx, rcx
    rdx = v7776;

    // 0x140e849c6: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3113;

    // 0x140e849cd: sub rcx, rdi
    rcx = v7820;

    // 0x140e849d5: mov r11, qword ptr [rbp - 0x178]
    r11 = v3100;

    // 0x140e849dc: sbb r11, rsi
    r11 = v7832;

    // 0x140e849df: mov rax, qword ptr [rbp - 0x38]
    rax = v2900;

    // 0x140e849e3: and eax, dword ptr [rbp - 0x30]
    rax = t206;

    // 0x140e849e6: or rax, r8
    rax = v7845;

    // 0x140e849e9: mov rdx, rax
    rdx = v7852;

    // 0x140e849ec: and r14b, byte ptr [rbp - 1]
    r14 = t207;

    // 0x140e849fb: or r13, rdx
    r13 = v7859;

    // 0x140e849fe: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6774;

    // 0x140e84a0c: mov rax, qword ptr [rbp - 0x28]
    rax = v2807;

    // 0x140e84a12: mov bl, byte ptr [rbp - 0x90]
    rbx = t208;

    // 0x140e84a2b: or rbx, r13
    rbx = v7884;

    // 0x140e84a2e: mov rax, rbx
    rax = v7938;

    // 0x140e84a34: mov rcx, r11
    rcx = v7834;

    // 0x140e84a3b: add rdx, rcx
    rdx = v7954;

    // 0x140e84a3e: add rax, rdi
    rax = v7818;

    // 0x140e84a56: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5094;

    // 0x140e84a5e: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5220;

    // 0x140e84a69: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5342;

    // 0x140e84a74: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5455;

    // 0x140e84a83: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5577;

    // 0x140e84a8e: mov rax, qword ptr [rbp - 0x58]
    rax = v3139;

    // 0x140e84a99: add rcx, rax
    rcx = v8037;

    // 0x140e84aa0: mov rax, qword ptr [rbp - 0x128]
    rax = v5699;

    // 0x140e84aab: mov rax, qword ptr [rbp - 0x120]
    rax = v5834;

    // 0x140e84ab6: mov rax, qword ptr [rbp - 0x98]
    rax = v3152;

    // 0x140e84abd: sub rcx, rax
    rcx = t209;

    // 0x140e84ac4: add rcx, rax
    rcx = v8078;

    // 0x140e84ad8: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3178;

    // 0x140e84adf: sub rdx, rcx
    rdx = v8115;

    // 0x140e84ae7: mov rax, qword ptr [rbp - 0xa8]
    rax = v3165;

    // 0x140e84aee: sbb rax, rsi
    rax = v8127;

    // 0x140e84af9: mov rdi, rax
    rdi = v8148;

    // 0x140e84afc: mov rax, rbx
    rax = v7938;

    // 0x140e84b02: add rdx, rdi
    rdx = v8152;

    // 0x140e84b05: add rax, rcx
    rax = v8113;

    // 0x140e84b19: mov rax, qword ptr [rbp - 0x60]
    rax = v2909;

    // 0x140e84b2f: add rcx, rax
    rcx = v8207;

    // 0x140e84b36: mov rax, qword ptr [rbp - 0xb0]
    rax = v3230;

    // 0x140e84b3d: sub r14, rax
    r14 = t210;

    // 0x140e84b44: add r14, rax
    r14 = v8238;

    // 0x140e84b58: mov rax, r12
    rax = v7696;

    // 0x140e84b5b: imul r14, r12
    r14 = t211;

    // 0x140e84b63: add r14, r12
    r14 = v7696;

    // 0x140e84b66: imul r13d, eax, 0x54df6e0d
    r13 = t212;

    // 0x140e84b6d: mov rax, qword ptr [rbp - 0x50]
    rax = v3217;

    // 0x140e84b71: sub r13, rax
    r13 = v8292;

    // 0x140e84b78: add r13, rax
    r13 = v8296;

    // 0x140e84b7d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2794;

    // 0x140e84b84: sub rcx, rax
    rcx = v8320;

    // 0x140e84b87: mov r12, qword ptr [rbp - 0x20]
    r12 = v7708;

    // 0x140e84b8b: or r12, r9
    r12 = t213;

    // 0x140e84b8e: imul rcx, r12
    rcx = t214;

    // 0x140e84b92: add rcx, rax
    rcx = v8339;

    // 0x140e84b95: sub r8, rcx
    r8 = t215;

    // 0x140e84b9c: add r8, rcx
    r8 = v8343;

    // 0x140e84ba3: mov rax, qword ptr [rbp - 0x180]
    rax = v3256;

    // 0x140e84baa: sub r10, rax
    r10 = t216;

    // 0x140e84bb1: add r10, rax
    r10 = v8382;

    // 0x140e84bbb: mov rax, qword ptr [rbp - 0x68]
    rax = v3516;

    // 0x140e84bbf: sub r11, rax
    r11 = t217;

    // 0x140e84bc6: add r11, rax
    r11 = v8415;

    // 0x140e84bcd: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3191;

    // 0x140e84bd4: mov rax, qword ptr [rbp - 0x10]
    rax = v8020;

    // 0x140e84bd8: sub rax, r10
    rax = t218;

    // 0x140e84bdf: add rax, r10
    rax = v8448;

    // 0x140e84beb: mov eax, r10d
    rax = t219;

    // 0x140e84bee: and eax, ecx
    rax = t220;

    // 0x140e84bf0: add eax, eax
    rax = t221;

    // 0x140e84bf2: lea esi, [r10 + rcx]
    rsi = t222;

    // 0x140e84bfc: and esi, r8d
    rsi = t223;

    // 0x140e84bff: neg eax
    rax = t224;

    // 0x140e84c01: lea r11d, [r10 + rax]
    r11 = t225;

    // 0x140e84c05: add r11d, 0x17db8
    r11 = t226;

    // 0x140e84c0c: and r11d, r8d
    r11 = t227;

    // 0x140e84c0f: mov rax, r10
    rax = v8448;

    // 0x140e84c12: shr rax, 0x17
    rax = t228;

    // 0x140e84c16: mov rdi, r10
    rdi = v8448;

    // 0x140e84c19: shr rdi, 0x16
    rdi = t229;

    // 0x140e84c1d: and edi, 0x6f1594
    rdi = t230;

    // 0x140e84c27: setb dl
    rdx = t231;

    // 0x140e84c2f: seta bl
    rbx = t232;

    // 0x140e84c32: add eax, edx
    rax = t233;

    // 0x140e84c39: lea r9d, [rax + rcx]
    r9 = t234;

    // 0x140e84c3d: mov esi, r9d
    rsi = t234;

    // 0x140e84c40: and esi, r8d
    rsi = t235;

    // 0x140e84c43: sub r9d, edi
    r9 = t236;

    // 0x140e84c46: sub r9d, ebx
    r9 = t237;

    // 0x140e84c49: and r8d, r9d
    r8 = t238;

    // 0x140e84c4c: shl r9, 0x17
    r9 = t239;

    // 0x140e84c50: or r11, r9
    r11 = t240;

    // 0x140e84c53: mov r9, r10
    r9 = v8448;

    // 0x140e84c56: shr r9, 0x2e
    r9 = t241;

    // 0x140e84c5a: shr r10, 0x2d
    r10 = t242;

    // 0x140e84c5e: and r10d, 0xd0ae
    r10 = t243;

    // 0x140e84c6c: sete cl
    rcx = t244;

    // 0x140e84c6f: and ecx, edx
    rcx = t245;

    // 0x140e84c7a: setb al
    rax = t246;

    // 0x140e84c7d: or eax, ecx
    rax = t247;

    // 0x140e84c7f: or edi, ebx
    rdi = t248;

    // 0x140e84c81: neg edi
    rdi = t249;

    // 0x140e84c8b: sete cl
    rcx = t250;

    // 0x140e84c8e: and ecx, ebx
    rcx = t251;

    // 0x140e84c95: mov rsi, qword ptr [rbp - 0x130]
    rsi = v6247;

    // 0x140e84ca7: mov rbx, qword ptr [rbp - 0x160]
    rbx = v2673;

    // 0x140e84cae: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7522;

    // 0x140e84cb5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7797;

    // 0x140e84cc0: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7985;

    // 0x140e84ccb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7966;

    // 0x140e84cd3: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8051;

    // 0x140e84cdb: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8092;

    // 0x140e84ce6: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8188;

    // 0x140e84cf1: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8169;

    // 0x140e84cfc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8464;

    // 0x140e84d07: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8219;

    // 0x140e84d19: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8252;

    // 0x140e84d2e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8363;

    // 0x140e84d39: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8396;

    // 0x140e84d47: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8429;

    // 0x140e84d52: seta dl
    rdx = t252;

    // 0x140e84d55: or edx, ecx
    rdx = t253;

    // 0x140e84d57: or edx, r10d
    rdx = t254;

    // 0x140e84d5a: add eax, r9d
    rax = t255;

    // 0x140e84d5d: sub eax, edx
    rax = t256;

    // 0x140e84d69: and rcx, r11
    rcx = t257;

    // 0x140e84d6c: add eax, 0x6857
    rax = t258;

    // 0x140e84d71: shl rax, 0x2e
    rax = t259;

    // 0x140e84d75: or rcx, rax
    rcx = t260;

    // 0x140e84d78: or r12, r15
    r12 = v8332;

    // 0x140e84d7b: mov rax, qword ptr [rbp - 0x188]
    rax = v3271;

    // 0x140e84d82: sub rax, rcx
    rax = t261;

    // 0x140e84d85: imul rax, r12
    rax = t262;

    // 0x140e84d89: add rax, rcx
    rax = t263;

    // 0x140e84d9d: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3297;

    // 0x140e84da4: sub rdx, rcx
    rdx = v9126;

    // 0x140e84dac: mov r8, qword ptr [rbp - 0x198]
    r8 = v3284;

    // 0x140e84db3: sbb r8, rsi
    r8 = v9138;

    // 0x140e84db6: mov rax, qword ptr [rbp - 0x38]
    rax = v7938;

    // 0x140e84dc1: add rdx, r8
    rdx = v9150;

    // 0x140e84dc4: add rax, rcx
    rax = v9124;

    // 0x140e84de2: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3074;

    // 0x140e84dec: mov r9, qword ptr [rbp - 0x40]
    r9 = v6952;

    // 0x140e84df0: imul rax, r9
    rax = t264;

    // 0x140e84df4: sub rdi, rax
    rdi = t265;

    // 0x140e84e01: add rcx, rdi
    rcx = t266;

    // 0x140e84e0e: add rdx, rax
    rdx = t267;

    // 0x140e84e15: add rdx, rcx
    rdx = v9243;

    // 0x140e84e40: add rax, rsi
    rax = v9207;

    // 0x140e84e64: add rcx, rdx
    rcx = v9325;

    // 0x140e84e78: add rax, qword ptr [rbp - 0x70]
    rax = t268;

    // 0x140e84e84: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3204;

    // 0x140e84e8b: mov rdx, rsi
    rdx = v9207;

    // 0x140e84e9e: add rcx, rax
    rcx = v9384;

    // 0x140e84eb2: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6426;

    // 0x140e84ed5: add rdx, rcx
    rdx = v9425;

    // 0x140e84ed8: imul rdx, qword ptr [rbp - 0x20]
    rdx = v9427;

    // 0x140e84eed: imul rsi, r9
    rsi = t269;

    // 0x140e84ef1: sub rcx, rsi
    rcx = t270;

    // 0x140e84efe: add rdi, rcx
    rdi = t271;

    // 0x140e84f05: add rax, r8
    rax = v9370;

    // 0x140e84f0b: add rax, rsi
    rax = t272;

    // 0x140e84f0e: add rax, rdi
    rax = v9499;

    // 0x140e84f1b: add rcx, rax
    rcx = t273;

    // 0x140e84f1e: add rcx, qword ptr [rbp - 0x48]
    rcx = t274;

    // 0x140e84f22: mov r12, rbx
    r12 = v8808;

    // 0x140e84f2c: pop rbp
    rbp = v2057;

    // 0x1405efdbb: mov rbp, rsp
    rbp = v9548;

    // 0x1405efdc5: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v9337;

    // 0x1405efe1f: mov r10, rdx
    r10 = v9663;

    // 0x1405efe22: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v8927;

    // 0x1405efe40: mov r8, rdx
    r8 = v9697;

    // 0x1405efe59: mov rdi, rdx
    rdi = v9729;

    // 0x1405efe87: imul rax, rdi
    rax = v9773;

    // 0x1405efebe: imul rsi, r8
    rsi = v9812;

    // 0x1405eff09: imul rdx, r8
    rdx = v9922;

    // 0x1405eff2d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1405eff4f: imul rsi, r10
    rsi = v9961;

    // 0x1405eff53: mov r8, r10
    r8 = v9665;

    // 0x1405eff64: mov r9, qword ptr [r12 + 0x120]
    r9 = v8975;

    // 0x1405eff76: mov r10, r9
    r10 = v10044;

    // 0x1405eff79: xor r10, rsi
    r10 = t275;

    // 0x1405eff7c: imul r10, rsi
    r10 = t276;

    // 0x1405eff80: mov rdx, r10
    rdx = v10057;

    // 0x1405eff83: shr rdx, 0x3c
    rdx = t277;

    // 0x1405eff8e: mov r11, r10
    r11 = v10057;

    // 0x1405eff93: shr r11, cl
    r11 = t278;

    // 0x1405eff96: mov ecx, edx
    rcx = t279;

    // 0x1405eff98: shr r11, cl
    r11 = t280;

    // 0x1405eff9b: xor r11, r10
    r11 = t281;

    // 0x1405effa8: mov r15, r9
    r15 = v10044;

    // 0x1405effab: xor r15, rbx
    r15 = t282;

    // 0x1405effae: imul r15, rbx
    r15 = t283;

    // 0x1405effb2: mov rdx, r15
    rdx = v10126;

    // 0x1405effb5: shr rdx, 0x3c
    rdx = t284;

    // 0x1405effb9: mov r10, r15
    r10 = v10126;

    // 0x1405effbe: shr r10, cl
    r10 = t285;

    // 0x1405effc1: mov ecx, edx
    rcx = t286;

    // 0x1405effc3: shr r10, cl
    r10 = t287;

    // 0x1405effc6: imul r11, rsi
    r11 = t288;

    // 0x1405effca: xor r10, r15
    r10 = t289;

    // 0x1405effcd: imul r10, rbx
    r10 = t290;

    // 0x1405effd1: xor r11, r10
    r11 = t291;

    // 0x1405effde: mov r14, r12
    r14 = v9533;

    // 0x1405effe5: mov r12, r9
    r12 = v10044;

    // 0x1405effe8: xor r12, r15
    r12 = t292;

    // 0x1405effeb: imul r12, r15
    r12 = t293;

    // 0x1405effef: mov rdx, r12
    rdx = v10206;

    // 0x1405efff2: shr rdx, 0x3c
    rdx = t294;

    // 0x1405efff6: mov rbx, r12
    rbx = v10206;

    // 0x1405efffb: shr rbx, cl
    rbx = t295;

    // 0x1405efffe: mov ecx, edx
    rcx = t296;

    // 0x1405f0000: shr rbx, cl
    rbx = t297;

    // 0x1405f000d: add rsi, r11
    rsi = t298;

    // 0x1405f0010: xor rbx, r12
    rbx = t299;

    // 0x1405f0013: imul rbx, r15
    rbx = t300;

    // 0x1405f0017: xor rbx, r10
    rbx = t301;

    // 0x1405f0024: mov r15, r9
    r15 = v10044;

    // 0x1405f0027: xor r15, r11
    r15 = t302;

    // 0x1405f002a: imul r15, r11
    r15 = t303;

    // 0x1405f002e: mov rdx, r15
    rdx = v10279;

    // 0x1405f0031: shr rdx, 0x3c
    rdx = t304;

    // 0x1405f0035: mov r12, r15
    r12 = v10279;

    // 0x1405f003a: shr r12, cl
    r12 = t305;

    // 0x1405f003d: mov ecx, edx
    rcx = t306;

    // 0x1405f003f: shr r12, cl
    r12 = t307;

    // 0x1405f004c: xor rcx, rbx
    rcx = t308;

    // 0x1405f004f: xor r12, r15
    r12 = t309;

    // 0x1405f0052: imul r12, r11
    r12 = t310;

    // 0x1405f0056: xor r12, r10
    r12 = t311;

    // 0x1405f0063: xor rdx, r12
    rdx = t312;

    // 0x1405f0066: imul rdi, r8
    rdi = v9886;

    // 0x1405f0073: or rdx, rcx
    rdx = t313;

    // 0x1405f0076: sete bl
    rbx = t314;

    // 0x1405f0083: xor r9, r11
    r9 = t315;

    // 0x1405f0086: imul r9, r11
    r9 = t316;

    // 0x1405f008a: mov rdx, r9
    rdx = v10389;

    // 0x1405f008d: shr rdx, 0x3c
    rdx = t317;

    // 0x1405f0091: mov r15, r9
    r15 = v10389;

    // 0x1405f0096: shr r15, cl
    r15 = t318;

    // 0x1405f0099: mov ecx, edx
    rcx = t319;

    // 0x1405f009b: shr r15, cl
    r15 = t320;

    // 0x1405f009e: xor r15, r9
    r15 = t321;

    // 0x1405f00a1: imul r15, r11
    r15 = t322;

    // 0x1405f00a5: xor r15, r10
    r15 = t323;

    // 0x1405f00b8: sete r9b
    r9 = t324;

    // 0x1405f00bc: and r9d, ebx
    r9 = t325;

    // 0x1405f00bf: imul r9, rsi
    r9 = t326;

    // 0x1405f00c3: mov r10, qword ptr [r14 + 0x48]
    r10 = v8862;

    // 0x1405f00d1: mov r11, r10
    r11 = v10472;

    // 0x1405f00db: mov rdx, r11
    rdx = v10485;

    // 0x1405f00e9: mov rsi, r11
    rsi = v10485;

    // 0x1405f0103: mov r12, r10
    r12 = v10472;

    // 0x1405f010d: mov rdx, r12
    rdx = v10553;

    // 0x1405f0114: mov r11, r12
    r11 = v10553;

    // 0x1405f0139: mov r15, r10
    r15 = v10472;

    // 0x1405f0143: mov rdx, r15
    rdx = v10619;

    // 0x1405f014a: mov r12, r15
    r12 = v10619;

    // 0x1405f017b: mov r14, r13
    r14 = v9570;

    // 0x1405f018a: mov r8, qword ptr [rbp - 0x20]
    r8 = v9729;

    // 0x1405f019f: sub rbx, r9
    rbx = t327;

    // 0x1405f01a2: add rbx, 0x5b3df
    rbx = t328;

    // 0x1405f01a9: imul rbx, rsi
    rbx = v10735;

    // 0x1405f01be: mov r12, r10
    r12 = v10472;

    // 0x1405f01c8: mov rdx, r12
    rdx = v10767;

    // 0x1405f01cf: mov r13, r12
    r13 = v10767;

    // 0x1405f01fb: mov rdi, rdx
    rdi = v10842;

    // 0x1405f0213: mov rdx, r10
    rdx = v10857;

    // 0x1405f021a: mov r15, r10
    r15 = v10857;

    // 0x1405f023e: add rbx, r9
    rbx = t329;

    // 0x1405f0241: mov rax, r15
    rax = v10919;

    // 0x1405f0244: sub rax, rbx
    rax = t330;

    // 0x1405f0251: add r8, rax
    r8 = t331;

    // 0x1405f0254: mov rax, qword ptr [rbp - 0x28]
    rax = v9533;

    // 0x1405f0258: mov r9, qword ptr [rax + 0x50]
    r9 = v8875;

    // 0x1405f0266: mov r11, r9
    r11 = v10967;

    // 0x1405f0269: xor r11, r10
    r11 = t332;

    // 0x1405f026c: imul r11, r10
    r11 = t333;

    // 0x1405f0270: mov rdx, r11
    rdx = v10980;

    // 0x1405f0273: shr rdx, 0x3c
    rdx = t334;

    // 0x1405f027e: mov rsi, r11
    rsi = v10980;

    // 0x1405f0283: shr rsi, cl
    rsi = t335;

    // 0x1405f0286: mov ecx, edx
    rcx = t336;

    // 0x1405f0288: shr rsi, cl
    rsi = t337;

    // 0x1405f028f: add r8, rbx
    r8 = v10937;

    // 0x1405f0292: xor rsi, r11
    rsi = t338;

    // 0x1405f0295: imul rsi, r10
    rsi = t339;

    // 0x1405f02a3: mov rbx, r9
    rbx = v10967;

    // 0x1405f02a6: xor rbx, r11
    rbx = t340;

    // 0x1405f02a9: imul rbx, r11
    rbx = t341;

    // 0x1405f02ad: mov rdx, rbx
    rdx = v11065;

    // 0x1405f02b0: shr rdx, 0x3c
    rdx = t342;

    // 0x1405f02b4: mov r10, rbx
    r10 = v11065;

    // 0x1405f02b9: shr r10, cl
    r10 = t343;

    // 0x1405f02bc: mov ecx, edx
    rcx = t344;

    // 0x1405f02be: shr r10, cl
    r10 = t345;

    // 0x1405f02c1: xor r10, rbx
    r10 = t346;

    // 0x1405f02c4: imul r10, r11
    r10 = t347;

    // 0x1405f02c8: xor rsi, r10
    rsi = t348;

    // 0x1405f02d5: xor rcx, rsi
    rcx = t349;

    // 0x1405f02d8: mov rdi, rcx
    rdi = v11119;

    // 0x1405f02ec: mov r11, r9
    r11 = v10967;

    // 0x1405f02ef: xor r11, rsi
    r11 = t350;

    // 0x1405f02f2: imul r11, rsi
    r11 = t351;

    // 0x1405f02f6: mov rdx, r11
    rdx = v11150;

    // 0x1405f02f9: shr rdx, 0x3c
    rdx = t352;

    // 0x1405f02fd: mov rbx, r11
    rbx = v11150;

    // 0x1405f0302: shr rbx, cl
    rbx = t353;

    // 0x1405f0305: mov ecx, edx
    rcx = t354;

    // 0x1405f0307: shr rbx, cl
    rbx = t355;

    // 0x1405f030a: xor rbx, r11
    rbx = t356;

    // 0x1405f030d: imul rbx, rsi
    rbx = t357;

    // 0x1405f0311: xor rbx, r10
    rbx = t358;

    // 0x1405f031e: xor rdx, rbx
    rdx = t359;

    // 0x1405f032b: mov r13, r14
    r13 = v10688;

    // 0x1405f032e: mov r14, qword ptr [rbp - 0x18]
    r14 = v9697;

    // 0x1405f033f: sub rbx, r8
    rbx = t360;

    // 0x1405f0349: imul rbx, rcx
    rbx = v11237;

    // 0x1405f034d: mov rcx, rdi
    rcx = v11126;

    // 0x1405f0350: or rcx, rdx
    rcx = t361;

    // 0x1405f0353: sete sil
    rsi = t362;

    // 0x1405f0361: mov r15, r9
    r15 = v10967;

    // 0x1405f0364: xor r15, r11
    r15 = t363;

    // 0x1405f0367: imul r15, r11
    r15 = t364;

    // 0x1405f036b: mov rdx, r15
    rdx = v11284;

    // 0x1405f036e: shr rdx, 0x3c
    rdx = t365;

    // 0x1405f0372: mov r12, r15
    r12 = v11284;

    // 0x1405f0377: shr r12, cl
    r12 = t366;

    // 0x1405f037a: mov ecx, edx
    rcx = t367;

    // 0x1405f037c: shr r12, cl
    r12 = t368;

    // 0x1405f037f: and sil, r14b
    rsi = t369;

    // 0x1405f0382: xor r12, r15
    r12 = t370;

    // 0x1405f0385: imul r12, r11
    r12 = t371;

    // 0x1405f0389: xor r12, r10
    r12 = t372;

    // 0x1405f0396: xor rcx, r12
    rcx = t373;

    // 0x1405f03a5: sete dl
    rdx = t374;

    // 0x1405f03a8: movzx ecx, sil
    rcx = t375;

    // 0x1405f03ac: and edx, ecx
    rdx = t376;

    // 0x1405f03ae: mov r14, rdx
    r14 = v11372;

    // 0x1405f03bf: xor r9, rsi
    r9 = t377;

    // 0x1405f03c2: imul r9, rsi
    r9 = t378;

    // 0x1405f03c6: mov rdx, r9
    rdx = v11401;

    // 0x1405f03c9: shr rdx, 0x3c
    rdx = t379;

    // 0x1405f03cd: mov rdi, r9
    rdi = v11401;

    // 0x1405f03d2: shr rdi, cl
    rdi = t380;

    // 0x1405f03d5: mov ecx, edx
    rcx = t381;

    // 0x1405f03d7: shr rdi, cl
    rdi = t382;

    // 0x1405f03da: xor rdi, r9
    rdi = t383;

    // 0x1405f03dd: imul rdi, rsi
    rdi = t384;

    // 0x1405f03e1: xor rdi, r10
    rdi = t385;

    // 0x1405f03eb: mov rax, rdi
    rax = v11446;

    // 0x1405f03ee: sub rax, r8
    rax = t386;

    // 0x1405f03f1: sub rax, rbx
    rax = t387;

    // 0x1405f03fe: add rdi, rax
    rdi = t388;

    // 0x1405f0401: mov rax, qword ptr [rbp - 0x28]
    rax = v9533;

    // 0x1405f0405: mov r10, qword ptr [rax + 0xf0]
    r10 = v8310;

    // 0x1405f0416: mov r11, r10
    r11 = v11494;

    // 0x1405f0419: xor r11, rsi
    r11 = v11496;

    // 0x1405f0420: mov rdx, r11
    rdx = v11507;

    // 0x1405f0432: mov r9, r11
    r9 = v11507;

    // 0x1405f0450: mov r11, r10
    r11 = v11494;

    // 0x1405f0453: xor r11, rsi
    r11 = v11579;

    // 0x1405f045a: mov rdx, r11
    rdx = v11590;

    // 0x1405f0461: mov r12, r11
    r12 = v11590;

    // 0x1405f048f: mov r11, r10
    r11 = v11494;

    // 0x1405f0492: xor r11, rsi
    r11 = v11650;

    // 0x1405f0499: mov rdx, r11
    rdx = v11661;

    // 0x1405f04a0: mov r12, r11
    r12 = v11661;

    // 0x1405f04c4: imul rdi, r14
    rdi = t389;

    // 0x1405f04cb: mov r14, qword ptr [rbp - 0x10]
    r14 = v9665;

    // 0x1405f04d2: lea r11, [rbx + rdi]
    r11 = t390;

    // 0x1405f04d6: add r11, r8
    r11 = t391;

    // 0x1405f04e3: sub rsi, r11
    rsi = t392;

    // 0x1405f04ed: imul rsi, rdx
    rsi = v11748;

    // 0x1405f0505: mov r12, r10
    r12 = v11494;

    // 0x1405f0508: xor r12, r14
    r12 = v11789;

    // 0x1405f050f: mov rdx, r12
    rdx = v11800;

    // 0x1405f0516: mov r13, r12
    r13 = v11800;

    // 0x1405f0548: mov r13, rdx
    r13 = v11867;

    // 0x1405f0555: mov r15, r10
    r15 = v11494;

    // 0x1405f0558: xor r15, r14
    r15 = v11876;

    // 0x1405f055f: mov rdx, r15
    rdx = v11887;

    // 0x1405f0566: mov r12, r15
    r12 = v11887;

    // 0x1405f0584: mov rax, r12
    rax = v11931;

    // 0x1405f0587: sub rax, r8
    rax = t393;

    // 0x1405f058a: sub rax, rbx
    rax = t394;

    // 0x1405f058d: sub rax, rdi
    rax = t395;

    // 0x1405f0590: sub rax, rsi
    rax = t396;

    // 0x1405f059d: add rcx, rax
    rcx = t397;

    // 0x1405f05a0: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9533;

    // 0x1405f05a4: mov rax, qword ptr [rbx]
    rax = v8810;

    // 0x1405f05ae: add r11, rax
    r11 = t398;

    // 0x1405f05b1: add r11, rsi
    r11 = t399;

    // 0x1405f05be: add rax, r11
    rax = t400;

    // 0x1405f05c5: mov r14, r13
    r14 = v11874;

    // 0x1405f05cc: add rax, rcx
    rax = v12026;

    // 0x1405f05d6: mov rsi, r10
    rsi = v11494;

    // 0x1405f05e7: mov rax, rsi
    rax = v12072;

    // 0x1405f05ed: mov rcx, rax
    rcx = v12083;

    // 0x1405f061d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10890;

    // 0x1405f0621: or rdi, qword ptr [rbp - 0x70]
    rdi = v10707;

    // 0x1405f0625: mov r9, rdi
    r9 = v12145;

    // 0x1405f062c: add rax, rcx
    rax = v12088;

    // 0x1405f063b: mov rsi, rax
    rsi = v12165;

    // 0x1405f0641: add rsi, rsi
    rsi = v12185;

    // 0x1405f0644: lea rcx, [rax + rdi]
    rcx = v12181;

    // 0x1405f0648: mov r8, rcx
    r8 = v12200;

    // 0x1405f064b: sub rcx, rsi
    rcx = v12200;

    // 0x1405f0651: mov rsi, rax
    rsi = v12165;

    // 0x1405f068f: mov rax, qword ptr [rbx + 8]
    rax = v8823;

    // 0x1405f0693: sub rcx, rax
    rcx = t401;

    // 0x1405f0696: add rcx, rsi
    rcx = t402;

    // 0x1405f0699: imul rcx, r9
    rcx = v12338;

    // 0x1405f069d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11372;

    // 0x1405f06a1: or rsi, qword ptr [rbp - 0x60]
    rsi = t403;

    // 0x1405f06a5: mov r11, rsi
    r11 = v12352;

    // 0x1405f06ac: mov rbx, qword ptr [rbx + 0x88]
    rbx = v8914;

    // 0x1405f06b9: mov r8d, ebx
    r8 = t404;

    // 0x1405f06bc: and r8d, r13d
    r8 = t405;

    // 0x1405f06bf: mov edx, ebx
    rdx = t406;

    // 0x1405f06c1: and edx, 0x2b36b6
    rdx = t407;

    // 0x1405f06c7: add edx, edx
    rdx = t408;

    // 0x1405f06c9: lea r15d, [rbx + 0x22b36b6]
    r15 = t409;

    // 0x1405f06d0: and r15d, r13d
    r15 = t410;

    // 0x1405f06d3: neg edx
    rdx = t411;

    // 0x1405f06d5: add edx, ebx
    rdx = t412;

    // 0x1405f06d7: add edx, 0x22b36b6
    rdx = t413;

    // 0x1405f06dd: and edx, r13d
    rdx = t414;

    // 0x1405f06e0: mov rsi, rbx
    rsi = v12372;

    // 0x1405f06e3: shr rsi, 0x1a
    rsi = t415;

    // 0x1405f06e7: mov edi, esi
    rdi = t416;

    // 0x1405f06e9: and edi, r13d
    rdi = t417;

    // 0x1405f06ec: mov r9, rbx
    r9 = v12372;

    // 0x1405f06ef: mov r12, rbx
    r12 = v12372;

    // 0x1405f06f9: shr r9, 0x19
    r9 = t418;

    // 0x1405f06fd: and r9d, 0x37b0aaf
    r9 = t419;

    // 0x1405f0709: seta bl
    rbx = t420;

    // 0x1405f070f: adc esi, 0x3bd8557
    rsi = t421;

    // 0x1405f0715: mov r8d, esi
    r8 = t421;

    // 0x1405f0718: sub r8d, r9d
    r8 = t422;

    // 0x1405f071b: sub r8d, ebx
    r8 = t423;

    // 0x1405f071e: mov r15d, r8d
    r15 = t423;

    // 0x1405f0721: shl r8, 0x1a
    r8 = t424;

    // 0x1405f0725: or rdx, r8
    rdx = t425;

    // 0x1405f0728: and r15d, r13d
    r15 = t426;

    // 0x1405f072b: mov r8, r12
    r8 = v12475;

    // 0x1405f072e: shr r8, 0x34
    r8 = t427;

    // 0x1405f0732: shr r12, 0x33
    r12 = t428;

    // 0x1405f0736: and r12d, 0x4cf
    r12 = t429;

    // 0x1405f073d: and esi, r13d
    rsi = t430;

    // 0x1405f0740: add r9d, ebx
    r9 = t431;

    // 0x1405f0743: neg r9d
    r9 = t432;

    // 0x1405f0750: sete r13b
    r13 = t433;

    // 0x1405f0754: and r13d, ebx
    r13 = t434;

    // 0x1405f075c: seta bl
    rbx = t435;

    // 0x1405f075f: or ebx, r13d
    rbx = t436;

    // 0x1405f0762: add ebx, r12d
    rbx = t437;

    // 0x1405f0767: adc r8w, 0
    r8 = t438;

    // 0x1405f076c: sub r8d, ebx
    r8 = t439;

    // 0x1405f076f: add r8d, 0x267
    r8 = t440;

    // 0x1405f0776: shl r8, 0x34
    r8 = t441;

    // 0x1405f0784: and rdx, rsi
    rdx = t442;

    // 0x1405f0787: sub rdx, rax
    rdx = t443;

    // 0x1405f078a: add rdx, r8
    rdx = t444;

    // 0x1405f0797: imul rsi, rax
    rsi = t445;

    // 0x1405f079b: add rax, rcx
    rax = t446;

    // 0x1405f079e: sub rdx, rcx
    rdx = t447;

    // 0x1405f07a1: sub rsi, rcx
    rsi = t448;

    // 0x1405f07a4: imul rdx, r11
    rdx = t449;

    // 0x1405f07a8: add rax, rdx
    rax = t450;

    // 0x1405f07ab: sub rsi, rdx
    rsi = t451;

    // 0x1405f07ae: mov rcx, r14
    rcx = v12038;

    // 0x1405f07b1: or rcx, qword ptr [rbp - 0x58]
    rcx = v11756;

    // 0x1405f07b9: imul rsi, rcx
    rsi = v12797;

    // 0x1405f07bd: add rsi, rax
    rsi = t452;

    // 0x1405f07c7: mov rsi, r10
    rsi = v11494;

    // 0x1405f07d8: mov rax, rsi
    rax = v12850;

    // 0x1405f07de: mov rcx, rax
    rcx = v12861;

    // 0x1405f0810: mov rdi, rax
    rdi = v12919;

    // 0x1405f0813: mov r8, rdx
    r8 = v12920;

    // 0x1405f0823: mov r13, qword ptr [rbp - 0x48]
    r13 = v11224;

    // 0x1405f0849: mov rax, qword ptr [rbp - 0x28]
    rax = v9533;

    // 0x1405f084d: mov r10, qword ptr [rax + 0x30]
    r10 = v2050;

    // 0x1405f0851: sub r11, r10
    r11 = t453;

    // 0x1405f0854: imul r11, qword ptr [rbp - 0x10]
    r11 = v12991;

    // 0x1405f0859: add r10, r11
    r10 = t454;

    // 0x1405f085c: add rdi, rcx
    rdi = v12866;

    // 0x1405f0889: mov rcx, rdi
    rcx = v13011;

    // 0x1405f089c: mov rsi, rdi
    rsi = v13011;

    // 0x1405f08d2: mov rax, rdi
    rax = v13011;

    // 0x1405f0929: sub r12, r10
    r12 = t455;

    // 0x1405f092c: add r12, rax
    r12 = t456;

    // 0x1405f092f: imul r12, qword ptr [rbp - 0x50]
    r12 = t457;

    // 0x1405f0941: sub rax, r10
    rax = t458;

    // 0x1405f0944: sub rax, r12
    rax = t459;

    // 0x1405f0951: add rcx, rax
    rcx = t460;

    // 0x1405f0954: add r10, r12
    r10 = t461;

    // 0x1405f0957: add r12, r11
    r12 = t462;

    // 0x1405f095a: mov r11, qword ptr [rbp - 0x58]
    r11 = v11756;

    // 0x1405f095e: imul rcx, r11
    rcx = v13416;

    // 0x1405f0962: add r10, rcx
    r10 = t463;

    // 0x1405f0965: add r12, rcx
    r12 = t464;

    // 0x1405f0968: neg r12
    r12 = t465;

    // 0x1405f096b: mov r15, qword ptr [rbp - 0x68]
    r15 = v11874;

    // 0x1405f0973: add r12, r10
    r12 = v13446;

    // 0x1405f09ae: mov r10, qword ptr [rbp - 0xb0]
    r10 = v11345;

    // 0x1405f09b5: or r10, qword ptr [rbp - 0xb8]
    r10 = t466;

    // 0x1405f09bf: mov r14, qword ptr [rbp - 0x28]
    r14 = v9533;

    // 0x1405f09c3: mov r8, qword ptr [r14 + 0xe8]
    r8 = v2051;

    // 0x1405f09ca: sub r8, rcx
    r8 = t467;

    // 0x1405f09e1: or r10, qword ptr [rbp - 0xc0]
    r10 = t468;

    // 0x1405f09e8: setne bl
    rbx = t469;

    // 0x1405f09eb: or bl, r9b
    rbx = t469;

    // 0x1405f09ee: and bl, dl
    rbx = t470;

    // 0x1405f09f0: movzx edx, bl
    rdx = t471;

    // 0x1405f09f3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v12807;

    // 0x1405f09f7: or rdx, rsi
    rdx = t472;

    // 0x1405f09fa: imul rdx, r8
    rdx = t473;

    // 0x1405f09fe: add rdx, rcx
    rdx = t474;

    // 0x1405f0a12: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11494;

    // 0x1405f0a26: or rax, r15
    rax = v13470;

    // 0x1405f0a29: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9589;

    // 0x1405f0a2d: or rdx, qword ptr [rbp - 0x60]
    rdx = v11245;

    // 0x1405f0a31: or rdx, r11
    rdx = v13686;

    // 0x1405f0a34: or rdx, qword ptr [rbp - 0x20]
    rdx = v13693;

    // 0x1405f0a38: or rdx, rax
    rdx = v13700;

    // 0x1405f0a3b: mov r8, rax
    r8 = v13677;

    // 0x1405f0a3e: mov rax, qword ptr [rbp - 0xf8]
    rax = v9619;

    // 0x1405f0a45: or r8, rax
    r8 = v13716;

    // 0x1405f0a59: add r9, r8
    r9 = v13731;

    // 0x1405f0a60: mov r13, r14
    r13 = v13546;

    // 0x1405f0a63: mov r10, qword ptr [r14 + 0x100]
    r10 = v8283;

    // 0x1405f0a6a: mov rcx, qword ptr [r14 + 0x198]
    rcx = v9255;

    // 0x1405f0a71: sub r10, rcx
    r10 = t475;

    // 0x1405f0a74: mov r8, qword ptr [rbp - 0x10]
    r8 = v12145;

    // 0x1405f0a78: imul r8, r10
    r8 = v13764;

    // 0x1405f0a7c: mov r9, rdi
    r9 = v13522;

    // 0x1405f0a7f: sub r9, rcx
    r9 = t476;

    // 0x1405f0a82: add rcx, r8
    rcx = t477;

    // 0x1405f0a85: sub r9, r8
    r9 = t478;

    // 0x1405f0a88: sub r10, r8
    r10 = t479;

    // 0x1405f0a8b: imul r9, qword ptr [rbp - 0x50]
    r9 = t480;

    // 0x1405f0a90: add rcx, r9
    rcx = t481;

    // 0x1405f0a93: sub r10, r9
    r10 = t482;

    // 0x1405f0a96: imul r10, rsi
    r10 = v13824;

    // 0x1405f0a9a: add r10, rcx
    r10 = t483;

    // 0x1405f0a9d: mov rcx, qword ptr [r14 + 0x150]
    rcx = v8988;

    // 0x1405f0aa4: sub rcx, qword ptr [rbp - 0x88]
    rcx = t484;

    // 0x1405f0ab5: add r8, rcx
    r8 = t485;

    // 0x1405f0ab8: or rdx, qword ptr [rbp - 0x18]
    rdx = t486;

    // 0x1405f0abc: imul rdx, r8
    rdx = t487;

    // 0x1405f0ac0: add rdx, qword ptr [rbp - 0x90]
    rdx = t488;

    // 0x1405f0b0c: or rsi, r15
    rsi = v13470;

    // 0x1405f0b17: add rsi, rcx
    rsi = v13885;

    // 0x1405f0b1a: adc r9, r11
    r9 = v13904;

    // 0x1405f0b37: mov rsi, qword ptr [r13 + 0x170]
    rsi = v9103;

    // 0x1405f0b3e: mov rax, qword ptr [rbp - 0x100]
    rax = v9849;

    // 0x1405f0b45: mov r9, qword ptr [rbp - 0xf0]
    r9 = v10025;

    // 0x1405f0b4c: mov r11, qword ptr [rbp - 0xe8]
    r11 = v10349;

    // 0x1405f0b61: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v12372;

    // 0x1405f0b68: mov r9, rcx
    r9 = v14020;

    // 0x1405f0b6b: and r9, rbx
    r9 = t489;

    // 0x1405f0b6e: add r9, r9
    r9 = t490;

    // 0x1405f0b71: lea r11, [rcx + rbx]
    r11 = t491;

    // 0x1405f0b75: mov r15, r11
    r15 = v14039;

    // 0x1405f0b78: sub r11, r9
    r11 = t492;

    // 0x1405f0b85: and r15, rax
    r15 = t493;

    // 0x1405f0b88: and r11, rax
    r11 = t494;

    // 0x1405f0b8b: mov r9, rcx
    r9 = v14020;

    // 0x1405f0b8e: shr r9, 0x2a
    r9 = t495;

    // 0x1405f0b92: shr rcx, 0x29
    rcx = t496;

    // 0x1405f0b96: and ecx, 0x1f2cde
    rcx = t497;

    // 0x1405f0ba1: seta al
    rax = t498;

    // 0x1405f0ba4: or eax, ecx
    rax = t499;

    // 0x1405f0ba9: mov r15, qword ptr [rbp - 0xa8]
    r15 = v12051;

    // 0x1405f0bb4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12829;

    // 0x1405f0bc3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13629;

    // 0x1405f0bce: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13739;

    // 0x1405f0bf5: adc r9d, 0
    r9 = t500;

    // 0x1405f0bf9: sub r9d, eax
    r9 = t501;

    // 0x1405f0bfc: add r9d, 0x2f966f
    r9 = t502;

    // 0x1405f0c03: shl r9, 0x2a
    r9 = t503;

    // 0x1405f0c07: sub r11, rsi
    r11 = t504;

    // 0x1405f0c0a: add r11, r9
    r11 = t505;

    // 0x1405f0c0d: imul r11, qword ptr [rbp - 0x10]
    r11 = v14273;

    // 0x1405f0c1c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11224;

    // 0x1405f0c23: add rsi, r11
    rsi = t506;

    // 0x1405f0c2f: sub rdi, rsi
    rdi = t507;

    // 0x1405f0c32: imul rdi, qword ptr [rbp - 0x50]
    rdi = t508;

    // 0x1405f0c37: sub rax, rsi
    rax = t509;

    // 0x1405f0c3a: sub rax, rdi
    rax = t510;

    // 0x1405f0c47: add rcx, rax
    rcx = t511;

    // 0x1405f0c4a: add rsi, rdi
    rsi = t512;

    // 0x1405f0c4d: add rdi, r11
    rdi = t513;

    // 0x1405f0c50: mov r9, qword ptr [rbp - 0x58]
    r9 = v11756;

    // 0x1405f0c54: imul rcx, r9
    rcx = v14356;

    // 0x1405f0c58: add rsi, rcx
    rsi = t514;

    // 0x1405f0c5b: add rdi, rcx
    rdi = t515;

    // 0x1405f0c5e: neg rdi
    rdi = t516;

    // 0x1405f0c61: mov r10, qword ptr [rbp - 0x68]
    r10 = v11874;

    // 0x1405f0c69: add rdi, rsi
    rdi = v14386;

    // 0x1405f0c73: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10919;

    // 0x1405f0c7a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11446;

    // 0x1405f0c81: sub rcx, rdx
    rcx = t517;

    // 0x1405f0c8e: add rax, rcx
    rax = t518;

    // 0x1405f0c91: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11372;

    // 0x1405f0c95: imul rax, rdi
    rax = t519;

    // 0x1405f0c99: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v11931;

    // 0x1405f0ca3: sub rcx, rax
    rcx = t520;

    // 0x1405f0ca6: mov rsi, rcx
    rsi = v14473;

    // 0x1405f0cb3: add rcx, rsi
    rcx = t521;

    // 0x1405f0cb6: add rdx, qword ptr [rbp - 0xc8]
    rdx = t522;

    // 0x1405f0cbd: add rdx, rax
    rdx = t523;

    // 0x1405f0cca: add rax, rdx
    rax = t524;

    // 0x1405f0cd1: add rax, rcx
    rax = v14511;

    // 0x1405f0ce5: mov r8, qword ptr [rbp - 0x70]
    r8 = v10707;

    // 0x1405f0ce9: imul rax, r8
    rax = v14542;

    // 0x1405f0cf7: imul r8, rcx
    r8 = v14550;

    // 0x1405f0d0e: sub r8, rdx
    r8 = v14552;

    // 0x1405f0d1e: imul rsi, qword ptr [rbp - 0x60]
    rsi = v14574;

    // 0x1405f0d29: imul rcx, rdi
    rcx = t525;

    // 0x1405f0d2d: sub r8, rcx
    r8 = t526;

    // 0x1405f0d3a: add rdi, r8
    rdi = t527;

    // 0x1405f0d3d: imul rdi, r9
    rdi = v14616;

    // 0x1405f0d41: sub r8, rdi
    r8 = t528;

    // 0x1405f0d44: mov r9, r8
    r9 = v14628;

    // 0x1405f0d51: add r8, r9
    r8 = t529;

    // 0x1405f0d5f: add rax, rdx
    rax = v14652;

    // 0x1405f0d65: add rax, rcx
    rax = t530;

    // 0x1405f0d68: add rax, rdi
    rax = t531;

    // 0x1405f0d6b: add rax, r8
    rax = v14684;

    // 0x1405f0d78: add rcx, rax
    rcx = t532;

    // 0x1405f0d7b: add rcx, r15
    rcx = t533;

    // 0x1405f0d7e: mov r12, r13
    r12 = v13758;

    // 0x1405f0d88: pop rbp
    rbp = v9543;

    // 0x14042aa4e: mov rsp, r12
    rsp = v14718;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14137;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13476;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8862;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8875;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8914;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14161;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14174;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8951;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13836;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8975;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13875;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9001;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14416;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0cbf: mov rbx, r8
    rbx = v14752;

    // 0x1401b0cc2: mov rsi, rdx
    rsi = v14802;

    // 0x1401b0cc5: mov rdi, rcx
    rdi = v14746;

    // 0x1401b0cd2: mov rdx, rcx
    rdx = v14746;

    // 0x1401b0cd5: imul rdx, rax
    rdx = t534;

    // 0x1401b0cd9: mov r14, rdx
    r14 = v14890;

    // 0x1401b0cdc: shr r14, 0x20
    r14 = t535;

    // 0x1401b0ce0: mov rcx, rdx
    rcx = v14890;

    // 0x1401b0ce3: shr rcx, 0x3c
    rcx = t536;

    // 0x1401b0ce7: shr r14, cl
    r14 = t537;

    // 0x1401b0cea: xor r14, rdx
    r14 = t538;

    // 0x1401b0ced: imul r14, rax
    r14 = t539;

    // 0x1401b0cf1: xor r14, rdi
    r14 = t540;

    // 0x1401b0cfe: imul rax, r14
    rax = t541;

    // 0x1401b0d0c: xor rcx, rdi
    rcx = t542;

    // 0x1401b0d0f: xor rcx, rax
    rcx = t543;

    // 0x1401b0d1c: imul rax, r14
    rax = t544;

    // 0x1401b0d2a: xor r8, rax
    r8 = t545;

    // 0x1401b0d37: imul rax, r14
    rax = t546;

    // 0x1401b0d42: sub r9, rax
    r9 = t547;

    // 0x1401b0d45: xor edx, edx
    rdx = 0x0;

    // 0x1401b0d47: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t548;
    *(uint8_t*)0x7fff001fee4e = t549;
    *(uint8_t*)0x7fff001fee4d = t550;
    *(uint8_t*)0x7fff001fee4c = t551;
    *(uint8_t*)0x7fff001fee4b = t552;
    *(uint8_t*)0x7fff001fee4a = t553;
    *(uint8_t*)0x7fff001fee49 = t554;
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
    *(uint8_t*)0x7fff001fee77 = t555;
    *(uint8_t*)0x7fff001fee76 = t556;
    *(uint8_t*)0x7fff001fee75 = t557;
    *(uint8_t*)0x7fff001fee74 = t558;
    *(uint8_t*)0x7fff001fee73 = t559;
    *(uint8_t*)0x7fff001fee72 = t560;
    *(uint8_t*)0x7fff001fee71 = t561;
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
    *(uint8_t*)0x7fff001fee97 = t562;
    *(uint8_t*)0x7fff001fee96 = t563;
    *(uint8_t*)0x7fff001fee95 = t564;
    *(uint8_t*)0x7fff001fee94 = t565;
    *(uint8_t*)0x7fff001fee93 = t566;
    *(uint8_t*)0x7fff001fee92 = t567;
    *(uint8_t*)0x7fff001fee91 = t568;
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
    *(uint8_t*)0x7fff001feecf = t569;
    *(uint8_t*)0x7fff001feece = t570;
    *(uint8_t*)0x7fff001feecd = t571;
    *(uint8_t*)0x7fff001feecc = t572;
    *(uint8_t*)0x7fff001feecb = t573;
    *(uint8_t*)0x7fff001feeca = t574;
    *(uint8_t*)0x7fff001feec9 = t575;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t576;
    *(uint8_t*)0x7fff001fee26 = t577;
    *(uint8_t*)0x7fff001fee25 = t578;
    *(uint8_t*)0x7fff001fee24 = t579;
    *(uint8_t*)0x7fff001fee23 = t580;
    *(uint8_t*)0x7fff001fee22 = t581;
    *(uint8_t*)0x7fff001fee21 = t582;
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
    *(uint8_t*)0x7fff001fef2f = t583;
    *(uint8_t*)0x7fff001fef2e = t584;
    *(uint8_t*)0x7fff001fef2d = t585;
    *(uint8_t*)0x7fff001fef2c = t586;
    *(uint8_t*)0x7fff001fef2b = t587;
    *(uint8_t*)0x7fff001fef2a = t588;
    *(uint8_t*)0x7fff001fef29 = t589;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t590;
    *(uint8_t*)0x7fff001fef3e = t591;
    *(uint8_t*)0x7fff001fef3d = t592;
    *(uint8_t*)0x7fff001fef3c = t593;
    *(uint8_t*)0x7fff001fef3b = t594;
    *(uint8_t*)0x7fff001fef3a = t595;
    *(uint8_t*)0x7fff001fef39 = t596;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t597;
    *(uint8_t*)0x7fff001fef46 = t598;
    *(uint8_t*)0x7fff001fef45 = t599;
    *(uint8_t*)0x7fff001fef44 = t600;
    *(uint8_t*)0x7fff001fef43 = t601;
    *(uint8_t*)0x7fff001fef42 = t602;
    *(uint8_t*)0x7fff001fef41 = t603;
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
    *(uint8_t*)0x7fff001fef67 = t604;
    *(uint8_t*)0x7fff001fef66 = t605;
    *(uint8_t*)0x7fff001fef65 = t606;
    *(uint8_t*)0x7fff001fef64 = t607;
    *(uint8_t*)0x7fff001fef63 = t608;
    *(uint8_t*)0x7fff001fef62 = t609;
    *(uint8_t*)0x7fff001fef61 = t610;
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
    *(uint8_t*)0x7fff001fef97 = t611;
    *(uint8_t*)0x7fff001fef96 = t612;
    *(uint8_t*)0x7fff001fef95 = t613;
    *(uint8_t*)0x7fff001fef94 = t614;
    *(uint8_t*)0x7fff001fef93 = t615;
    *(uint8_t*)0x7fff001fef92 = t616;
    *(uint8_t*)0x7fff001fef91 = t617;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t618;
    *(uint8_t*)0x7fff001fef9e = t619;
    *(uint8_t*)0x7fff001fef9d = t620;
    *(uint8_t*)0x7fff001fef9c = t621;
    *(uint8_t*)0x7fff001fef9b = t622;
    *(uint8_t*)0x7fff001fef9a = t623;
    *(uint8_t*)0x7fff001fef99 = t624;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t625;
    *(uint8_t*)0x7fff001fefb6 = t626;
    *(uint8_t*)0x7fff001fefb5 = t627;
    *(uint8_t*)0x7fff001fefb4 = t628;
    *(uint8_t*)0x7fff001fefb3 = t629;
    *(uint8_t*)0x7fff001fefb2 = t630;
    *(uint8_t*)0x7fff001fefb1 = t631;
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

    // 0x14038fa6c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14003e1ca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14003e1db: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e83ad6: push rbp
    *(uint8_t*)0x7fff001fee37 = t604;
    *(uint8_t*)0x7fff001fee36 = t605;
    *(uint8_t*)0x7fff001fee35 = t606;
    *(uint8_t*)0x7fff001fee34 = t607;
    *(uint8_t*)0x7fff001fee33 = t608;
    *(uint8_t*)0x7fff001fee32 = t609;
    *(uint8_t*)0x7fff001fee31 = t610;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e83af1: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t632;
    *(uint8_t*)0x7fff001fed7e = t633;
    *(uint8_t*)0x7fff001fed7d = t634;
    *(uint8_t*)0x7fff001fed7c = t635;
    *(uint8_t*)0x7fff001fed7b = t636;
    *(uint8_t*)0x7fff001fed7a = t637;
    *(uint8_t*)0x7fff001fed79 = t638;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x140e83b0c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x40d8363817b7940;

    // 0x140e83b12: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2826;

    // 0x140e83b20: cmp r10, rax
    *(bytes<0>*)<sym> = 0x40d8363817b793f;

    // 0x140e83b38: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe00fb15bfc3008a6;

    // 0x140e83b41: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2872;

    // 0x140e83b52: mov r11d, esi
    *(bytes<0>*)<sym> = t639;

    // 0x140e83b55: shr r11d, 0x1f
    *(bytes<0>*)<sym> = t640;

    // 0x140e83b97: mov eax, ebx
    *(bytes<0>*)<sym> = t641;

    // 0x140e83bdf: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3074;

    // 0x140e83beb: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t642;
    *(uint8_t*)0x7fff001fedae = t643;
    *(uint8_t*)0x7fff001fedad = t644;
    *(uint8_t*)0x7fff001fedac = t645;
    *(uint8_t*)0x7fff001fedab = t646;
    *(uint8_t*)0x7fff001fedaa = t647;
    *(uint8_t*)0x7fff001feda9 = t648;
    *(uint64_t*)0x7fff001feda8 = v3087;

    // 0x140e83bf7: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3100;

    // 0x140e83c03: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3113;

    // 0x140e83c0f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t649;
    *(uint8_t*)0x7fff001fedee = t650;
    *(uint8_t*)0x7fff001feded = t651;
    *(uint8_t*)0x7fff001fedec = t652;
    *(uint8_t*)0x7fff001fedeb = t653;
    *(uint8_t*)0x7fff001fedea = t654;
    *(uint8_t*)0x7fff001fede9 = t655;
    *(uint64_t*)0x7fff001fede8 = v3126;

    // 0x140e83c18: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3139;

    // 0x140e83c21: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t656;
    *(uint8_t*)0x7fff001fed9e = t657;
    *(uint8_t*)0x7fff001fed9d = t658;
    *(uint8_t*)0x7fff001fed9c = t659;
    *(uint8_t*)0x7fff001fed9b = t660;
    *(uint8_t*)0x7fff001fed9a = t661;
    *(uint8_t*)0x7fff001fed99 = t662;
    *(uint64_t*)0x7fff001fed98 = v3152;

    // 0x140e83c2d: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3165;

    // 0x140e83c39: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3178;

    // 0x140e83c48: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t663;
    *(uint8_t*)0x7fff001fed76 = t664;
    *(uint8_t*)0x7fff001fed75 = t665;
    *(uint8_t*)0x7fff001fed74 = t666;
    *(uint8_t*)0x7fff001fed73 = t667;
    *(uint8_t*)0x7fff001fed72 = t668;
    *(uint8_t*)0x7fff001fed71 = t669;
    *(uint64_t*)0x7fff001fed70 = v3191;

    // 0x140e83c57: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3204;

    // 0x140e83c66: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3217;

    // 0x140e83c72: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t670;
    *(uint8_t*)0x7fff001fed86 = t671;
    *(uint8_t*)0x7fff001fed85 = t672;
    *(uint8_t*)0x7fff001fed84 = t673;
    *(uint8_t*)0x7fff001fed83 = t674;
    *(uint8_t*)0x7fff001fed82 = t675;
    *(uint8_t*)0x7fff001fed81 = t676;
    *(uint64_t*)0x7fff001fed80 = v3230;

    // 0x140e83c81: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t677;
    *(uint8_t*)0x7fff001fecce = t678;
    *(uint8_t*)0x7fff001feccd = t679;
    *(uint8_t*)0x7fff001feccc = t680;
    *(uint8_t*)0x7fff001feccb = t681;
    *(uint8_t*)0x7fff001fecca = t682;
    *(uint8_t*)0x7fff001fecc9 = t683;
    *(uint64_t*)0x7fff001fecc8 = v3243;

    // 0x140e83c90: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t684;
    *(uint8_t*)0x7fff001fecb6 = t685;
    *(uint8_t*)0x7fff001fecb5 = t686;
    *(uint8_t*)0x7fff001fecb4 = t687;
    *(uint8_t*)0x7fff001fecb3 = t688;
    *(uint8_t*)0x7fff001fecb2 = t689;
    *(uint8_t*)0x7fff001fecb1 = t690;
    *(uint64_t*)0x7fff001fecb0 = v3256;

    // 0x140e83ca7: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t691;
    *(uint8_t*)0x7fff001fecae = t692;
    *(uint8_t*)0x7fff001fecad = t693;
    *(uint8_t*)0x7fff001fecac = t694;
    *(uint8_t*)0x7fff001fecab = t695;
    *(uint8_t*)0x7fff001fecaa = t696;
    *(uint8_t*)0x7fff001feca9 = t697;
    *(uint64_t*)0x7fff001feca8 = v3271;

    // 0x140e83cb6: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3284;

    // 0x140e83cc5: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3297;

    // 0x140e83cf8: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x140e83d1a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2909;

    // 0x140e83da0: cmp rdi, rax
    *(bytes<0>*)<sym> = t698;

    // 0x140e83da3: mov r8d, esi
    *(bytes<0>*)<sym> = t699;

    // 0x140e83da6: adc r8d, 0
    *(bytes<0>*)<sym> = t700;

    // 0x140e83dd9: cmp rdi, 0x68
    *(bytes<0>*)<sym> = t701;

    // 0x140e83ddd: mov r10d, esi
    *(bytes<0>*)<sym> = t699;

    // 0x140e83de0: adc r10d, 0
    *(bytes<0>*)<sym> = t702;

    // 0x140e83de4: movdqu xmmword ptr [r9 + r8], xmm1
    *(uint8_t*)0x87 = 0x0;
    *(uint8_t*)0x86 = 0x0;
    *(uint8_t*)0x85 = 0x0;
    *(uint8_t*)0x84 = 0x0;
    *(uint8_t*)0x83 = 0x0;
    *(uint8_t*)0x82 = 0x0;
    *(uint8_t*)0x81 = 0x0;
    *(uint8_t*)0x80 = 0x0;
    *(uint8_t*)0x7f = 0x0;
    *(uint8_t*)0x7e = 0x0;
    *(uint8_t*)0x7d = 0x0;
    *(uint8_t*)0x7c = 0x0;
    *(uint8_t*)0x7b = 0x0;
    *(uint8_t*)0x7a = 0x0;
    *(uint8_t*)0x79 = 0x0;
    *(uint128_t*)0x78 = 0x0;

    // 0x140e83e0c: movdqu xmmword ptr [r8 + r9], xmm2
    *(uint8_t*)0x77 = 0x0;
    *(uint8_t*)0x76 = 0x0;
    *(uint8_t*)0x75 = 0x0;
    *(uint8_t*)0x74 = 0x0;
    *(uint8_t*)0x73 = 0x0;
    *(uint8_t*)0x72 = 0x0;
    *(uint8_t*)0x71 = 0x0;
    *(uint8_t*)0x70 = 0x0;
    *(uint8_t*)0x6f = 0x0;
    *(uint8_t*)0x6e = 0x0;
    *(uint8_t*)0x6d = 0x0;
    *(uint8_t*)0x6c = 0x0;
    *(uint8_t*)0x6b = 0x0;
    *(uint8_t*)0x6a = 0x0;
    *(uint8_t*)0x69 = 0x0;
    *(uint128_t*)0x68 = 0x0;

    // 0x140e83e1c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t703;
    *(uint8_t*)0x7fff001fee16 = t704;
    *(uint8_t*)0x7fff001fee15 = t705;
    *(uint8_t*)0x7fff001fee14 = t706;
    *(uint8_t*)0x7fff001fee13 = t707;
    *(uint8_t*)0x7fff001fee12 = t708;
    *(uint8_t*)0x7fff001fee11 = t709;
    *(uint64_t*)0x7fff001fee10 = v3498;

    // 0x140e83e20: cmp rdi, rax
    *(bytes<0>*)<sym> = t710;

    // 0x140e83e23: mov r8d, esi
    *(bytes<0>*)<sym> = t699;

    // 0x140e83e26: adc r8d, 0
    *(bytes<0>*)<sym> = t711;

    // 0x140e83e4e: movdqu xmmword ptr [r9 + r8], xmm0
    *(uint8_t*)0x67 = 0x0;
    *(uint8_t*)0x66 = 0x0;
    *(uint8_t*)0x65 = 0x0;
    *(uint8_t*)0x64 = 0x0;
    *(uint8_t*)0x63 = 0x0;
    *(uint8_t*)0x62 = 0x0;
    *(uint8_t*)0x61 = 0x0;
    *(uint8_t*)0x60 = 0x0;
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint128_t*)0x58 = 0x0;

    // 0x140e83e5b: cmp rdi, rax
    *(bytes<0>*)<sym> = t712;

    // 0x140e83e5e: mov r8d, esi
    *(bytes<0>*)<sym> = t699;

    // 0x140e83e61: adc r8d, 0
    *(bytes<0>*)<sym> = t713;

    // 0x140e83e89: movups xmmword ptr [r9 + r8], xmm3
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint8_t*)0x50 = 0x0;
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint128_t*)0x48 = 0x0;

    // 0x140e83e98: cmp rdi, 0x18
    *(bytes<0>*)<sym> = t714;

    // 0x140e83e9c: mov r8d, esi
    *(bytes<0>*)<sym> = t699;

    // 0x140e83e9f: adc r8d, 0
    *(bytes<0>*)<sym> = t715;

    // 0x140e83ef4: movdqu xmmword ptr [r9 + r8], xmm3
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint128_t*)0x18 = 0x0;

    // 0x140e83f01: cmp rdi, 0x28
    *(bytes<0>*)<sym> = t716;

    // 0x140e83f05: mov r8d, esi
    *(bytes<0>*)<sym> = t699;

    // 0x140e83f08: adc r8d, 0
    *(bytes<0>*)<sym> = t717;

    // 0x140e83f2e: movdqu xmmword ptr [r9 + r10], xmm3
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint128_t*)0x28 = 0x0;

    // 0x140e83f38: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t718;
    *(uint8_t*)0x7fff001fedce = t719;
    *(uint8_t*)0x7fff001fedcd = t720;
    *(uint8_t*)0x7fff001fedcc = t721;
    *(uint8_t*)0x7fff001fedcb = t722;
    *(uint8_t*)0x7fff001fedca = t723;
    *(uint8_t*)0x7fff001fedc9 = t724;
    *(uint64_t*)0x7fff001fedc8 = v3516;

    // 0x140e83f3f: cmp r9, 0x38
    *(bytes<0>*)<sym> = t725;

    // 0x140e83f43: mov r10d, esi
    *(bytes<0>*)<sym> = t699;

    // 0x140e83f46: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t726;
    *(uint8_t*)0x7fff001fee1e = t727;
    *(uint8_t*)0x7fff001fee1d = t728;
    *(uint8_t*)0x7fff001fee1c = t729;
    *(uint8_t*)0x7fff001fee1b = t730;
    *(uint8_t*)0x7fff001fee1a = t731;
    *(uint8_t*)0x7fff001fee19 = t732;
    *(uint64_t*)0x7fff001fee18 = v3518;

    // 0x140e83f4a: adc r10d, 0
    *(bytes<0>*)<sym> = t733;

    // 0x140e83f5f: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t734;
    *(uint8_t*)0x7fff001fedfe = t735;
    *(uint8_t*)0x7fff001fedfd = t736;
    *(uint8_t*)0x7fff001fedfc = t737;
    *(uint8_t*)0x7fff001fedfb = t738;
    *(uint8_t*)0x7fff001fedfa = t739;
    *(uint8_t*)0x7fff001fedf9 = t740;
    *(uint64_t*)0x7fff001fedf8 = v2900;

    // 0x140e83f72: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3824;

    // 0x140e83f7a: movdqu xmmword ptr [rbx + r10], xmm3
    *(uint8_t*)0x47 = 0x0;
    *(uint8_t*)0x46 = 0x0;
    *(uint8_t*)0x45 = 0x0;
    *(uint8_t*)0x44 = 0x0;
    *(uint128_t*)0x38 = 0x0;

    // 0x140e83f8e: mov qword ptr [rbx + r10], rcx
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v4355;

    // 0x140e83f99: cmp rcx, 0x20
    *(bytes<0>*)<sym> = t741;

    // 0x140e83f9d: mov edx, esi
    *(bytes<0>*)<sym> = t699;

    // 0x140e83f9f: adc edx, 0
    *(bytes<0>*)<sym> = t742;

    // 0x140e83fe5: mov qword ptr [r9 + rdx], r10
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0xff;
    *(uint8_t*)0x22 = 0xff;
    *(uint8_t*)0x21 = 0xff;
    *(uint64_t*)0x20 = v4464;

    // 0x140e84035: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x140e84051: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0xe0;

    // 0x140e8406f: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e84125: cmp r15, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t743;

    // 0x140e8412d: adc eax, 0
    *(bytes<0>*)<sym> = t744;

    // 0x140e84137: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t745;
    *(uint8_t*)0x7fff001fee1e = t746;
    *(uint8_t*)0x7fff001fee1d = t747;
    *(uint8_t*)0x7fff001fee1c = t748;
    *(uint8_t*)0x7fff001fee1b = t749;
    *(uint8_t*)0x7fff001fee1a = t750;
    *(uint8_t*)0x7fff001fee19 = t751;
    *(uint64_t*)0x7fff001fee18 = v4879;

    // 0x140e8414a: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t752;
    *(uint8_t*)0x7fff001fedf6 = t753;
    *(uint8_t*)0x7fff001fedf5 = t754;
    *(uint8_t*)0x7fff001fedf4 = t755;
    *(uint8_t*)0x7fff001fedf3 = t756;
    *(uint8_t*)0x7fff001fedf2 = t757;
    *(uint8_t*)0x7fff001fedf1 = t758;
    *(uint64_t*)0x7fff001fedf0 = v4907;

    // 0x140e84163: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v4942;

    // 0x140e84173: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x40002;

    // 0x140e8418a: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xef000;

    // 0x140e841a1: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x13bbd9;

    // 0x140e841d0: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5094;

    // 0x140e841dd: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x120;

    // 0x140e841f2: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e84205: mov qword ptr [r15 + r8], r9
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint64_t*)0x28 = v4832;

    // 0x140e8421a: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5220;

    // 0x140e8422f: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xef000;

    // 0x140e84246: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x13bbd9;

    // 0x140e84266: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5342;

    // 0x140e84276: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x130;

    // 0x140e8428b: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e842a5: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5455;

    // 0x140e842ba: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xef000;

    // 0x140e842d1: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x13bbd9;

    // 0x140e842f1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5577;

    // 0x140e84306: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xef000;

    // 0x140e8431d: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x13bbd9;

    // 0x140e8433d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5699;

    // 0x140e84352: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xef000;

    // 0x140e84369: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x13bbd9;

    // 0x140e84398: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5834;

    // 0x140e843a1: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xef000;

    // 0x140e843b5: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x13bbd9;

    // 0x140e844d9: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6247;

    // 0x140e84526: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd88e6193542f343f;

    // 0x140e84567: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6426;

    // 0x140e845e2: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v6565;

    // 0x140e84603: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x41;
    *(uint8_t*)0x7fff001fed26 = 0x60;
    *(uint8_t*)0x7fff001fed25 = 0xf2;
    *(uint8_t*)0x7fff001fed24 = 0x11;
    *(uint8_t*)0x7fff001fed23 = 0xb4;
    *(uint8_t*)0x7fff001fed22 = 0x97;
    *(uint8_t*)0x7fff001fed21 = 0x44;
    *(uint64_t*)0x7fff001fed20 = v6605;

    // 0x140e84628: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6650;

    // 0x140e84676: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x4;
    *(uint8_t*)0x41 = 0x0;
    *(uint8_t*)0x40 = 0x2;
    *(uint32_t*)0x40 = 0x40002;

    // 0x140e84693: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v6774;

    // 0x140e846aa: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6798;

    // 0x140e846e0: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v6873;

    // 0x140e84715: movzx eax, al
    *(bytes<0>*)<sym> = t759;
    *(bytes<0>*)<sym> = t760;

    // 0x140e84718: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t761;
    *(uint8_t*)0x7fff001fedf6 = t762;
    *(uint8_t*)0x7fff001fedf5 = t763;
    *(uint8_t*)0x7fff001fedf4 = t764;
    *(uint8_t*)0x7fff001fedf3 = t765;
    *(uint8_t*)0x7fff001fedf2 = t766;
    *(uint8_t*)0x7fff001fedf1 = t767;
    *(uint64_t*)0x7fff001fedf0 = v6952;

    // 0x140e84762: mov ecx, edx
    *(bytes<0>*)<sym> = t768;

    // 0x140e8478d: mov ecx, edx
    *(bytes<0>*)<sym> = t769;

    // 0x140e847aa: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v7131;

    // 0x140e847c5: cmp rbx, rcx
    *(bytes<0>*)<sym> = t770;

    // 0x140e847ef: mov ecx, edx
    *(bytes<0>*)<sym> = t771;

    // 0x140e84808: cmp r14, rcx
    *(bytes<0>*)<sym> = t772;

    // 0x140e8480f: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = t773;
    *(uint8_t*)0x7fff001fee2f = t773;

    // 0x140e84836: mov ecx, edx
    *(bytes<0>*)<sym> = t774;

    // 0x140e84842: mov r11d, r13d
    *(bytes<0>*)<sym> = t775;

    // 0x140e8485b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t776;

    // 0x140e84888: mov ecx, edx
    *(bytes<0>*)<sym> = t777;

    // 0x140e84897: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t778;
    *(uint8_t*)0x7fff001fedc6 = t779;
    *(uint8_t*)0x7fff001fedc5 = t780;
    *(uint8_t*)0x7fff001fedc4 = t781;
    *(uint8_t*)0x7fff001fedc3 = t782;
    *(uint8_t*)0x7fff001fedc2 = t783;
    *(uint8_t*)0x7fff001fedc1 = t784;
    *(uint64_t*)0x7fff001fedc0 = v7410;

    // 0x140e848d9: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7500;

    // 0x140e848e3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t785;
    *(uint8_t*)0x7fff001fedee = t786;
    *(uint8_t*)0x7fff001feded = t787;
    *(uint8_t*)0x7fff001fedec = t788;
    *(uint8_t*)0x7fff001fedeb = t789;
    *(uint8_t*)0x7fff001fedea = t790;
    *(uint8_t*)0x7fff001fede9 = t791;
    *(uint64_t*)0x7fff001fede8 = v7522;

    // 0x140e84929: and r9d, 0x8e2608e
    *(bytes<0>*)<sym> = t792;

    // 0x140e84932: cmp rax, rsi
    *(bytes<0>*)<sym> = t793;

    // 0x140e84938: or ebx, r9d
    *(bytes<0>*)<sym> = t794;

    // 0x140e8493b: cmp rsi, rcx
    *(bytes<0>*)<sym> = t795;

    // 0x140e8493e: adc edx, 0
    *(bytes<0>*)<sym> = t796;

    // 0x140e84941: sub edx, ebx
    *(bytes<0>*)<sym> = t797;

    // 0x140e84943: add edx, 0xc713047
    *(bytes<0>*)<sym> = t798;

    // 0x140e84970: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7708;

    // 0x140e849b5: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t799;
    *(uint8_t*)0x7fff001fedae = t800;
    *(uint8_t*)0x7fff001fedad = t801;
    *(uint8_t*)0x7fff001fedac = t802;
    *(uint8_t*)0x7fff001fedab = t803;
    *(uint8_t*)0x7fff001fedaa = t804;
    *(uint8_t*)0x7fff001feda9 = t805;
    *(uint64_t*)0x7fff001feda8 = v7797;

    // 0x140e849e3: and eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t806;

    // 0x140e84a41: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7966;

    // 0x140e84a48: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v7985;

    // 0x140e84a7f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8020;

    // 0x140e84a9c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8051;

    // 0x140e84ac7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t807;
    *(uint8_t*)0x7fff001fed9e = t808;
    *(uint8_t*)0x7fff001fed9d = t809;
    *(uint8_t*)0x7fff001fed9c = t810;
    *(uint8_t*)0x7fff001fed9b = t811;
    *(uint8_t*)0x7fff001fed9a = t812;
    *(uint8_t*)0x7fff001fed99 = t813;
    *(uint64_t*)0x7fff001fed98 = v8092;

    // 0x140e84af1: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t814;
    *(uint8_t*)0x7fff001fedfe = t815;
    *(uint8_t*)0x7fff001fedfd = t816;
    *(uint8_t*)0x7fff001fedfc = t817;
    *(uint8_t*)0x7fff001fedfb = t818;
    *(uint8_t*)0x7fff001fedfa = t819;
    *(uint8_t*)0x7fff001fedf9 = t820;
    *(uint64_t*)0x7fff001fedf8 = v7938;

    // 0x140e84b08: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v8169;

    // 0x140e84b12: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v8188;

    // 0x140e84b32: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8219;

    // 0x140e84b47: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t821;
    *(uint8_t*)0x7fff001fed86 = t822;
    *(uint8_t*)0x7fff001fed85 = t823;
    *(uint8_t*)0x7fff001fed84 = t824;
    *(uint8_t*)0x7fff001fed83 = t825;
    *(uint8_t*)0x7fff001fed82 = t826;
    *(uint8_t*)0x7fff001fed81 = t827;
    *(uint64_t*)0x7fff001fed80 = v8252;

    // 0x140e84b66: imul r13d, eax, 0x54df6e0d
    *(bytes<0>*)<sym> = t828;

    // 0x140e84b9f: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t829;
    *(uint8_t*)0x7fff001fede6 = t830;
    *(uint8_t*)0x7fff001fede5 = t831;
    *(uint8_t*)0x7fff001fede4 = t832;
    *(uint8_t*)0x7fff001fede3 = t833;
    *(uint8_t*)0x7fff001fede2 = t834;
    *(uint8_t*)0x7fff001fede1 = t835;
    *(uint64_t*)0x7fff001fede0 = v8363;

    // 0x140e84bb4: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t836;
    *(uint8_t*)0x7fff001fed7e = t837;
    *(uint8_t*)0x7fff001fed7d = t838;
    *(uint8_t*)0x7fff001fed7c = t839;
    *(uint8_t*)0x7fff001fed7b = t840;
    *(uint8_t*)0x7fff001fed7a = t841;
    *(uint8_t*)0x7fff001fed79 = t842;
    *(uint64_t*)0x7fff001fed78 = v8396;

    // 0x140e84bc9: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t843;
    *(uint8_t*)0x7fff001fedce = t844;
    *(uint8_t*)0x7fff001fedcd = t845;
    *(uint8_t*)0x7fff001fedcc = t846;
    *(uint8_t*)0x7fff001fedcb = t847;
    *(uint8_t*)0x7fff001fedca = t848;
    *(uint8_t*)0x7fff001fedc9 = t849;
    *(uint64_t*)0x7fff001fedc8 = v8429;

    // 0x140e84be2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t850;
    *(uint8_t*)0x7fff001fee26 = t851;
    *(uint8_t*)0x7fff001fee25 = t852;
    *(uint8_t*)0x7fff001fee24 = t853;
    *(uint8_t*)0x7fff001fee23 = t854;
    *(uint8_t*)0x7fff001fee22 = t855;
    *(uint8_t*)0x7fff001fee21 = t856;
    *(uint64_t*)0x7fff001fee20 = v8464;

    // 0x140e84beb: mov eax, r10d
    *(bytes<0>*)<sym> = t857;

    // 0x140e84bee: and eax, ecx
    *(bytes<0>*)<sym> = t858;

    // 0x140e84bf0: add eax, eax
    *(bytes<0>*)<sym> = t859;

    // 0x140e84bf2: lea esi, [r10 + rcx]
    *(bytes<0>*)<sym> = t860;

    // 0x140e84bfc: and esi, r8d
    *(bytes<0>*)<sym> = t861;

    // 0x140e84bff: neg eax
    *(bytes<0>*)<sym> = t862;

    // 0x140e84c01: lea r11d, [r10 + rax]
    *(bytes<0>*)<sym> = t863;

    // 0x140e84c05: add r11d, 0x17db8
    *(bytes<0>*)<sym> = t864;

    // 0x140e84c0c: and r11d, r8d
    *(bytes<0>*)<sym> = t865;

    // 0x140e84c1d: and edi, 0x6f1594
    *(bytes<0>*)<sym> = t866;

    // 0x140e84c25: cmp esi, ecx
    *(bytes<0>*)<sym> = t867;

    // 0x140e84c2c: cmp r11d, esi
    *(bytes<0>*)<sym> = t868;

    // 0x140e84c32: add eax, edx
    *(bytes<0>*)<sym> = t869;

    // 0x140e84c39: lea r9d, [rax + rcx]
    *(bytes<0>*)<sym> = t870;

    // 0x140e84c40: and esi, r8d
    *(bytes<0>*)<sym> = t871;

    // 0x140e84c43: sub r9d, edi
    *(bytes<0>*)<sym> = t872;

    // 0x140e84c46: sub r9d, ebx
    *(bytes<0>*)<sym> = t873;

    // 0x140e84c49: and r8d, r9d
    *(bytes<0>*)<sym> = t874;

    // 0x140e84c5e: and r10d, 0xd0ae
    *(bytes<0>*)<sym> = t875;

    // 0x140e84c67: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t876;

    // 0x140e84c6f: and ecx, edx
    *(bytes<0>*)<sym> = t877;

    // 0x140e84c78: cmp esi, edx
    *(bytes<0>*)<sym> = t878;

    // 0x140e84c7d: or eax, ecx
    *(bytes<0>*)<sym> = t879;

    // 0x140e84c7f: or edi, ebx
    *(bytes<0>*)<sym> = t880;

    // 0x140e84c81: neg edi
    *(bytes<0>*)<sym> = t881;

    // 0x140e84c85: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t882;

    // 0x140e84c8e: and ecx, ebx
    *(bytes<0>*)<sym> = t883;

    // 0x140e84c92: cmp r8d, esi
    *(bytes<0>*)<sym> = t884;

    // 0x140e84cb2: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = t885;
    *(uint8_t*)0x7fff001fee46 = t886;
    *(uint8_t*)0x7fff001fee45 = t887;
    *(uint8_t*)0x7fff001fee44 = t888;
    *(uint8_t*)0x7fff001fee43 = t889;
    *(uint8_t*)0x7fff001fee42 = t890;
    *(uint8_t*)0x7fff001fee41 = t891;
    *(uint64_t*)0x7fff001fee40 = v8810;

    // 0x140e84cbc: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t892;
    *(uint8_t*)0x7fff001fee4e = t893;
    *(uint8_t*)0x7fff001fee4d = t894;
    *(uint8_t*)0x7fff001fee4c = t895;
    *(uint8_t*)0x7fff001fee4b = t896;
    *(uint8_t*)0x7fff001fee4a = t897;
    *(uint8_t*)0x7fff001fee49 = t898;
    *(uint64_t*)0x7fff001fee48 = v8823;

    // 0x140e84cc7: mov qword ptr [rbx + 0x18], rsi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v8836;

    // 0x140e84ccf: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8849;

    // 0x140e84cd7: mov qword ptr [rbx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8862;

    // 0x140e84ce2: mov qword ptr [rbx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t899;
    *(uint8_t*)0x7fff001fee96 = t900;
    *(uint8_t*)0x7fff001fee95 = t901;
    *(uint8_t*)0x7fff001fee94 = t902;
    *(uint8_t*)0x7fff001fee93 = t903;
    *(uint8_t*)0x7fff001fee92 = t904;
    *(uint8_t*)0x7fff001fee91 = t905;
    *(uint64_t*)0x7fff001fee90 = v8875;

    // 0x140e84ced: mov qword ptr [rbx + 0x60], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v8888;

    // 0x140e84cf8: mov qword ptr [rbx + 0x58], rsi
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v8901;

    // 0x140e84d00: mov qword ptr [rbx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t906;
    *(uint8_t*)0x7fff001feece = t907;
    *(uint8_t*)0x7fff001feecd = t908;
    *(uint8_t*)0x7fff001feecc = t909;
    *(uint8_t*)0x7fff001feecb = t910;
    *(uint8_t*)0x7fff001feeca = t911;
    *(uint8_t*)0x7fff001feec9 = t912;
    *(uint64_t*)0x7fff001feec8 = v8914;

    // 0x140e84d0b: mov qword ptr [rbx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8927;

    // 0x140e84d12: mov qword ptr [rbx + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v8310;

    // 0x140e84d20: mov qword ptr [rbx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t913;
    *(uint8_t*)0x7fff001fef3e = t914;
    *(uint8_t*)0x7fff001fef3d = t915;
    *(uint8_t*)0x7fff001fef3c = t916;
    *(uint8_t*)0x7fff001fef3b = t917;
    *(uint8_t*)0x7fff001fef3a = t918;
    *(uint8_t*)0x7fff001fef39 = t919;
    *(uint64_t*)0x7fff001fef38 = v8951;

    // 0x140e84d27: mov qword ptr [rbx + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t920;
    *(uint8_t*)0x7fff001fef46 = t921;
    *(uint8_t*)0x7fff001fef45 = t922;
    *(uint8_t*)0x7fff001fef44 = t923;
    *(uint8_t*)0x7fff001fef43 = t924;
    *(uint8_t*)0x7fff001fef42 = t925;
    *(uint8_t*)0x7fff001fef41 = t926;
    *(uint64_t*)0x7fff001fef40 = v8283;

    // 0x140e84d32: mov qword ptr [rbx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t927;
    *(uint8_t*)0x7fff001fef66 = t928;
    *(uint8_t*)0x7fff001fef65 = t929;
    *(uint8_t*)0x7fff001fef64 = t930;
    *(uint8_t*)0x7fff001fef63 = t931;
    *(uint8_t*)0x7fff001fef62 = t932;
    *(uint8_t*)0x7fff001fef61 = t933;
    *(uint64_t*)0x7fff001fef60 = v8975;

    // 0x140e84d40: mov qword ptr [rbx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t934;
    *(uint8_t*)0x7fff001fef96 = t935;
    *(uint8_t*)0x7fff001fef95 = t936;
    *(uint8_t*)0x7fff001fef94 = t937;
    *(uint8_t*)0x7fff001fef93 = t938;
    *(uint8_t*)0x7fff001fef92 = t939;
    *(uint8_t*)0x7fff001fef91 = t940;
    *(uint64_t*)0x7fff001fef90 = v8988;

    // 0x140e84d4b: mov qword ptr [rbx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t941;
    *(uint8_t*)0x7fff001fef9e = t942;
    *(uint8_t*)0x7fff001fef9d = t943;
    *(uint8_t*)0x7fff001fef9c = t944;
    *(uint8_t*)0x7fff001fef9b = t945;
    *(uint8_t*)0x7fff001fef9a = t946;
    *(uint8_t*)0x7fff001fef99 = t947;
    *(uint64_t*)0x7fff001fef98 = v9001;

    // 0x140e84d55: or edx, ecx
    *(bytes<0>*)<sym> = t948;

    // 0x140e84d57: or edx, r10d
    *(bytes<0>*)<sym> = t949;

    // 0x140e84d5a: add eax, r9d
    *(bytes<0>*)<sym> = t950;

    // 0x140e84d5d: sub eax, edx
    *(bytes<0>*)<sym> = t951;

    // 0x140e84d6c: add eax, 0x6857
    *(bytes<0>*)<sym> = t952;

    // 0x140e84d8c: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t953;
    *(uint8_t*)0x7fff001fefb6 = t954;
    *(uint8_t*)0x7fff001fefb5 = t955;
    *(uint8_t*)0x7fff001fefb4 = t956;
    *(uint8_t*)0x7fff001fefb3 = t957;
    *(uint8_t*)0x7fff001fefb2 = t958;
    *(uint8_t*)0x7fff001fefb1 = t959;
    *(uint64_t*)0x7fff001fefb0 = v9103;

    // 0x140e84dca: mov qword ptr [rbx + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9175;

    // 0x140e84dd1: mov qword ptr [rbx + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9167;

    // 0x140e84e18: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t960;
    *(uint8_t*)0x7fff001fefde = t961;
    *(uint8_t*)0x7fff001fefdd = t962;
    *(uint8_t*)0x7fff001fefdc = t963;
    *(uint8_t*)0x7fff001fefdb = t964;
    *(uint8_t*)0x7fff001fefda = t965;
    *(uint8_t*)0x7fff001fefd9 = t966;
    *(uint64_t*)0x7fff001fefd8 = v9255;

    // 0x140e84e67: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9337;

    // 0x140e84ea1: mov qword ptr [rbx + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9392;

    // 0x1405efdba: push rbp
    *(uint8_t*)0x7fff001fee37 = t967;
    *(uint8_t*)0x7fff001fee36 = t968;
    *(uint8_t*)0x7fff001fee35 = t969;
    *(uint8_t*)0x7fff001fee34 = t970;
    *(uint8_t*)0x7fff001fee33 = t971;
    *(uint8_t*)0x7fff001fee32 = t972;
    *(uint8_t*)0x7fff001fee31 = t973;
    *(uint64_t*)0x7fff001fee30 = v9543;

    // 0x1405efdd9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x97f53649d4d259a7;

    // 0x1405efddf: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v9589;

    // 0x1405efdef: cmp r13, rax
    *(bytes<0>*)<sym> = 0x187482fd733ca95;

    // 0x1405efdf5: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9619;

    // 0x1405efe06: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3158879504c0c397;

    // 0x1405efe09: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1405efe19: cmp r13, rax
    *(bytes<0>*)<sym> = 0x187482fd733ca96;

    // 0x1405efe2a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9667;

    // 0x1405efe3a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3158879504c0c398;

    // 0x1405efe43: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9697;

    // 0x1405efe53: cmp r13, rax
    *(bytes<0>*)<sym> = 0x97f53649d4d259a8;

    // 0x1405efe5c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9729;

    // 0x1405efec5: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0xe5;
    *(uint8_t*)0x7fff001fed36 = 0xb4;
    *(uint8_t*)0x7fff001fed35 = 0xb0;
    *(uint8_t*)0x7fff001fed34 = 0x49;
    *(uint8_t*)0x7fff001fed33 = 0xaf;
    *(uint8_t*)0x7fff001fed32 = 0x60;
    *(uint8_t*)0x7fff001fed31 = 0x2b;
    *(uint64_t*)0x7fff001fed30 = v9849;

    // 0x1405eff35: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v9969;

    // 0x1405eff56: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v9665;

    // 0x1405eff5d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x1b;
    *(uint8_t*)0x7fff001fed41 = 0xc;
    *(uint64_t*)0x7fff001fed40 = v10025;

    // 0x1405eff96: mov ecx, edx
    *(bytes<0>*)<sym> = t974;

    // 0x1405effc1: mov ecx, edx
    *(bytes<0>*)<sym> = t975;

    // 0x1405effe1: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v9533;

    // 0x1405efffe: mov ecx, edx
    *(bytes<0>*)<sym> = t976;

    // 0x1405f003d: mov ecx, edx
    *(bytes<0>*)<sym> = t977;

    // 0x1405f006a: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x1a;
    *(uint8_t*)0x7fff001fed4e = 0x4b;
    *(uint8_t*)0x7fff001fed4d = 0xcf;
    *(uint8_t*)0x7fff001fed4c = 0xb5;
    *(uint8_t*)0x7fff001fed4b = 0x50;
    *(uint8_t*)0x7fff001fed4a = 0xbf;
    *(uint8_t*)0x7fff001fed49 = 0xc4;
    *(uint64_t*)0x7fff001fed48 = v10349;

    // 0x1405f0099: mov ecx, edx
    *(bytes<0>*)<sym> = t978;

    // 0x1405f00b5: cmp r15, rax
    *(bytes<0>*)<sym> = t979;

    // 0x1405f00bc: and r9d, ebx
    *(bytes<0>*)<sym> = t980;

    // 0x1405f0191: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10707;

    // 0x1405f01f5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xea2b5825b8233b3b;

    // 0x1405f0229: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10890;

    // 0x1405f0237: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0xfb;
    *(uint8_t*)0x7fff001fed56 = 0x48;
    *(uint8_t*)0x7fff001fed55 = 0xbe;
    *(uint8_t*)0x7fff001fed54 = 0x31;
    *(uint8_t*)0x7fff001fed53 = 0x57;
    *(uint8_t*)0x7fff001fed52 = 0x41;
    *(uint8_t*)0x7fff001fed51 = 0xed;
    *(uint64_t*)0x7fff001fed50 = v10919;

    // 0x1405f0286: mov ecx, edx
    *(bytes<0>*)<sym> = t981;

    // 0x1405f02bc: mov ecx, edx
    *(bytes<0>*)<sym> = t982;

    // 0x1405f02db: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t983;
    *(uint8_t*)0x7fff001fed7e = t984;
    *(uint8_t*)0x7fff001fed7d = t985;
    *(uint8_t*)0x7fff001fed7c = t986;
    *(uint8_t*)0x7fff001fed7b = t987;
    *(uint8_t*)0x7fff001fed7a = t988;
    *(uint8_t*)0x7fff001fed79 = t989;
    *(uint64_t*)0x7fff001fed78 = v11119;

    // 0x1405f0305: mov ecx, edx
    *(bytes<0>*)<sym> = t990;

    // 0x1405f0321: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t991;
    *(uint8_t*)0x7fff001fed76 = t992;
    *(uint8_t*)0x7fff001fed75 = t993;
    *(uint8_t*)0x7fff001fed74 = t994;
    *(uint8_t*)0x7fff001fed73 = t995;
    *(uint8_t*)0x7fff001fed72 = t996;
    *(uint8_t*)0x7fff001fed71 = t997;
    *(uint64_t*)0x7fff001fed70 = v11204;

    // 0x1405f0345: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11245;

    // 0x1405f037a: mov ecx, edx
    *(bytes<0>*)<sym> = t998;

    // 0x1405f0399: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t999;
    *(uint8_t*)0x7fff001fed86 = t1000;
    *(uint8_t*)0x7fff001fed85 = t1001;
    *(uint8_t*)0x7fff001fed84 = t1002;
    *(uint8_t*)0x7fff001fed83 = t1003;
    *(uint8_t*)0x7fff001fed82 = t1004;
    *(uint8_t*)0x7fff001fed81 = t1005;
    *(uint64_t*)0x7fff001fed80 = v11345;

    // 0x1405f03a8: movzx ecx, sil
    *(bytes<0>*)<sym> = t1006;
    *(bytes<0>*)<sym> = t1007;

    // 0x1405f03ac: and edx, ecx
    *(bytes<0>*)<sym> = t1008;

    // 0x1405f03b1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t1009;
    *(uint8_t*)0x7fff001fee1e = t1010;
    *(uint8_t*)0x7fff001fee1d = t1011;
    *(uint8_t*)0x7fff001fee1c = t1012;
    *(uint8_t*)0x7fff001fee1b = t1013;
    *(uint8_t*)0x7fff001fee1a = t1014;
    *(uint8_t*)0x7fff001fee19 = t1015;
    *(uint64_t*)0x7fff001fee18 = v11372;

    // 0x1405f03d5: mov ecx, edx
    *(bytes<0>*)<sym> = t1016;

    // 0x1405f03e4: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t1017;
    *(uint8_t*)0x7fff001fed5e = t1018;
    *(uint8_t*)0x7fff001fed5d = t1019;
    *(uint8_t*)0x7fff001fed5c = t1020;
    *(uint8_t*)0x7fff001fed5b = t1021;
    *(uint8_t*)0x7fff001fed5a = t1022;
    *(uint8_t*)0x7fff001fed59 = t1023;
    *(uint64_t*)0x7fff001fed58 = v11446;

    // 0x1405f042a: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0xf8;
    *(uint8_t*)0x7fff001fedee = 0xfe;
    *(uint8_t*)0x7fff001feded = 0x46;
    *(uint8_t*)0x7fff001fedec = 0x30;
    *(uint8_t*)0x7fff001fedeb = 0x4f;
    *(uint8_t*)0x7fff001fedea = 0xdd;
    *(uint8_t*)0x7fff001fede9 = 0x92;
    *(uint64_t*)0x7fff001fede8 = v11224;

    // 0x1405f04e9: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11756;

    // 0x1405f0537: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa2670ec7126d48bb;

    // 0x1405f057d: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0xb8;
    *(uint8_t*)0x7fff001fed66 = 0xd3;
    *(uint8_t*)0x7fff001fed65 = 0xdb;
    *(uint8_t*)0x7fff001fed64 = 0x15;
    *(uint8_t*)0x7fff001fed63 = 0x85;
    *(uint8_t*)0x7fff001fed62 = 0x76;
    *(uint8_t*)0x7fff001fed61 = 0x17;
    *(uint64_t*)0x7fff001fed60 = v11931;

    // 0x1405f05a7: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t1024;
    *(uint8_t*)0x7fff001fed6e = t1025;
    *(uint8_t*)0x7fff001fed6d = t1026;
    *(uint8_t*)0x7fff001fed6c = t1027;
    *(uint8_t*)0x7fff001fed6b = t1028;
    *(uint8_t*)0x7fff001fed6a = t1029;
    *(uint8_t*)0x7fff001fed69 = t1030;
    *(uint64_t*)0x7fff001fed68 = v11995;

    // 0x1405f05c8: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11874;

    // 0x1405f05cf: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1031;
    *(uint8_t*)0x7fff001fed8e = t1032;
    *(uint8_t*)0x7fff001fed8d = t1033;
    *(uint8_t*)0x7fff001fed8c = t1034;
    *(uint8_t*)0x7fff001fed8b = t1035;
    *(uint8_t*)0x7fff001fed8a = t1036;
    *(uint8_t*)0x7fff001fed89 = t1037;
    *(uint64_t*)0x7fff001fed88 = v12051;

    // 0x1405f0628: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12145;

    // 0x1405f0675: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f067d: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f06a8: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t1038;
    *(uint8_t*)0x7fff001fede6 = t1039;
    *(uint8_t*)0x7fff001fede5 = t1040;
    *(uint8_t*)0x7fff001fede4 = t1041;
    *(uint8_t*)0x7fff001fede3 = t1042;
    *(uint8_t*)0x7fff001fede2 = t1043;
    *(uint8_t*)0x7fff001fede1 = t1044;
    *(uint64_t*)0x7fff001fede0 = v12352;

    // 0x1405f06b9: mov r8d, ebx
    *(bytes<0>*)<sym> = t1045;

    // 0x1405f06bc: and r8d, r13d
    *(bytes<0>*)<sym> = t1046;

    // 0x1405f06bf: mov edx, ebx
    *(bytes<0>*)<sym> = t1045;

    // 0x1405f06c1: and edx, 0x2b36b6
    *(bytes<0>*)<sym> = t1047;

    // 0x1405f06c7: add edx, edx
    *(bytes<0>*)<sym> = t1048;

    // 0x1405f06c9: lea r15d, [rbx + 0x22b36b6]
    *(bytes<0>*)<sym> = t1049;

    // 0x1405f06d0: and r15d, r13d
    *(bytes<0>*)<sym> = t1050;

    // 0x1405f06d3: neg edx
    *(bytes<0>*)<sym> = t1051;

    // 0x1405f06d5: add edx, ebx
    *(bytes<0>*)<sym> = t1052;

    // 0x1405f06d7: add edx, 0x22b36b6
    *(bytes<0>*)<sym> = t1053;

    // 0x1405f06dd: and edx, r13d
    *(bytes<0>*)<sym> = t1054;

    // 0x1405f06e7: mov edi, esi
    *(bytes<0>*)<sym> = t1055;

    // 0x1405f06e9: and edi, r13d
    *(bytes<0>*)<sym> = t1056;

    // 0x1405f06f2: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t1057;
    *(uint8_t*)0x7fff001fed96 = t1058;
    *(uint8_t*)0x7fff001fed95 = t1059;
    *(uint8_t*)0x7fff001fed94 = t1060;
    *(uint8_t*)0x7fff001fed93 = t1061;
    *(uint8_t*)0x7fff001fed92 = t1062;
    *(uint8_t*)0x7fff001fed91 = t1063;
    *(uint64_t*)0x7fff001fed90 = v12372;

    // 0x1405f06fd: and r9d, 0x37b0aaf
    *(bytes<0>*)<sym> = t1064;

    // 0x1405f0706: cmp edx, r15d
    *(bytes<0>*)<sym> = t1065;

    // 0x1405f070c: cmp r15d, r8d
    *(bytes<0>*)<sym> = t1066;

    // 0x1405f070f: adc esi, 0x3bd8557
    *(bytes<0>*)<sym> = t1067;

    // 0x1405f0718: sub r8d, r9d
    *(bytes<0>*)<sym> = t1068;

    // 0x1405f071b: sub r8d, ebx
    *(bytes<0>*)<sym> = t1069;

    // 0x1405f0728: and r15d, r13d
    *(bytes<0>*)<sym> = t1070;

    // 0x1405f0736: and r12d, 0x4cf
    *(bytes<0>*)<sym> = t1071;

    // 0x1405f073d: and esi, r13d
    *(bytes<0>*)<sym> = t1072;

    // 0x1405f0740: add r9d, ebx
    *(bytes<0>*)<sym> = t1073;

    // 0x1405f0743: neg r9d
    *(bytes<0>*)<sym> = t1074;

    // 0x1405f0749: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t1075;

    // 0x1405f0754: and r13d, ebx
    *(bytes<0>*)<sym> = t1076;

    // 0x1405f0759: cmp r15d, esi
    *(bytes<0>*)<sym> = t1077;

    // 0x1405f075f: or ebx, r13d
    *(bytes<0>*)<sym> = t1078;

    // 0x1405f0762: add ebx, r12d
    *(bytes<0>*)<sym> = t1079;

    // 0x1405f0765: cmp esi, edi
    *(bytes<0>*)<sym> = t1080;

    // 0x1405f076c: sub r8d, ebx
    *(bytes<0>*)<sym> = t1081;

    // 0x1405f076f: add r8d, 0x267
    *(bytes<0>*)<sym> = t1082;

    // 0x1405f07b5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12807;

    // 0x1405f07c0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t1083;
    *(uint8_t*)0x7fff001fed9e = t1084;
    *(uint8_t*)0x7fff001fed9d = t1085;
    *(uint8_t*)0x7fff001fed9c = t1086;
    *(uint8_t*)0x7fff001fed9b = t1087;
    *(uint8_t*)0x7fff001fed9a = t1088;
    *(uint8_t*)0x7fff001fed99 = t1089;
    *(uint64_t*)0x7fff001fed98 = v12829;

    // 0x1405f07f3: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11494;

    // 0x1405f082e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x96;
    *(uint8_t*)0x7fff001fedae = 0x56;
    *(uint8_t*)0x7fff001fedad = 0xa7;
    *(uint8_t*)0x7fff001fedac = 0xd;
    *(uint8_t*)0x7fff001fedab = 0x6a;
    *(uint8_t*)0x7fff001fedaa = 0x89;
    *(uint8_t*)0x7fff001feda9 = 0x2a;
    *(uint64_t*)0x7fff001feda8 = v12947;

    // 0x1405f0842: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x8e;
    *(uint8_t*)0x7fff001feda6 = 0x54;
    *(uint8_t*)0x7fff001feda5 = 0x5;
    *(uint8_t*)0x7fff001feda4 = 0xf7;
    *(uint8_t*)0x7fff001feda3 = 0xda;
    *(uint8_t*)0x7fff001feda2 = 0x1c;
    *(uint8_t*)0x7fff001feda1 = 0x57;
    *(uint64_t*)0x7fff001feda0 = v12968;

    // 0x1405f08ac: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f08b2: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x125d31a;

    // 0x1405f08ee: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f08fa: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f090a: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x3e0b97c;

    // 0x1405f09d1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13558;

    // 0x1405f09f0: movzx edx, bl
    *(bytes<0>*)<sym> = t1090;
    *(bytes<0>*)<sym> = t1091;

    // 0x1405f0a01: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t1092;
    *(uint8_t*)0x7fff001fee06 = t1093;
    *(uint8_t*)0x7fff001fee05 = t1094;
    *(uint8_t*)0x7fff001fee04 = t1095;
    *(uint8_t*)0x7fff001fee03 = t1096;
    *(uint8_t*)0x7fff001fee02 = t1097;
    *(uint8_t*)0x7fff001fee01 = t1098;
    *(uint64_t*)0x7fff001fee00 = v13629;

    // 0x1405f0a5c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0xff;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xff;
    *(uint64_t*)0x7fff001fedf0 = v13739;

    // 0x1405f0b53: mov qword ptr [r11 + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xc;
    *(uint64_t*)0x7fff001ff008 = v14003;

    // 0x1405f0b96: and ecx, 0x1f2cde
    *(bytes<0>*)<sym> = t1099;

    // 0x1405f0b9e: cmp r11, r15
    *(bytes<0>*)<sym> = t1100;

    // 0x1405f0ba4: or eax, ecx
    *(bytes<0>*)<sym> = t1101;

    // 0x1405f0ba6: cmp r15, rbx
    *(bytes<0>*)<sym> = t1102;

    // 0x1405f0bb0: mov qword ptr [r13], r15
    *(uint8_t*)0x7fff001fee47 = t1103;
    *(uint8_t*)0x7fff001fee46 = t1104;
    *(uint8_t*)0x7fff001fee45 = t1105;
    *(uint8_t*)0x7fff001fee44 = t1106;
    *(uint8_t*)0x7fff001fee43 = t1107;
    *(uint8_t*)0x7fff001fee42 = t1108;
    *(uint8_t*)0x7fff001fee41 = t1109;
    *(uint64_t*)0x7fff001fee40 = v14124;

    // 0x1405f0bbb: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1110;
    *(uint8_t*)0x7fff001fee4e = t1111;
    *(uint8_t*)0x7fff001fee4d = t1112;
    *(uint8_t*)0x7fff001fee4c = t1113;
    *(uint8_t*)0x7fff001fee4b = t1114;
    *(uint8_t*)0x7fff001fee4a = t1115;
    *(uint8_t*)0x7fff001fee49 = t1116;
    *(uint64_t*)0x7fff001fee48 = v14137;

    // 0x1405f0bbf: mov qword ptr [r13 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t1117;
    *(uint8_t*)0x7fff001fee76 = t1118;
    *(uint8_t*)0x7fff001fee75 = t1119;
    *(uint8_t*)0x7fff001fee74 = t1120;
    *(uint8_t*)0x7fff001fee73 = t1121;
    *(uint8_t*)0x7fff001fee72 = t1122;
    *(uint8_t*)0x7fff001fee71 = t1123;
    *(uint64_t*)0x7fff001fee70 = v13476;

    // 0x1405f0bc7: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t1124;
    *(uint8_t*)0x7fff001fef2e = t1125;
    *(uint8_t*)0x7fff001fef2d = t1126;
    *(uint8_t*)0x7fff001fef2c = t1127;
    *(uint8_t*)0x7fff001fef2b = t1128;
    *(uint8_t*)0x7fff001fef2a = t1129;
    *(uint8_t*)0x7fff001fef29 = t1130;
    *(uint64_t*)0x7fff001fef28 = v14161;

    // 0x1405f0bd2: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v14174;

    // 0x1405f0bd9: mov qword ptr [r13 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t1131;
    *(uint8_t*)0x7fff001fef46 = t1132;
    *(uint8_t*)0x7fff001fef45 = t1133;
    *(uint8_t*)0x7fff001fef44 = t1134;
    *(uint8_t*)0x7fff001fef43 = t1135;
    *(uint8_t*)0x7fff001fef42 = t1136;
    *(uint8_t*)0x7fff001fef41 = t1137;
    *(uint64_t*)0x7fff001fef40 = v13836;

    // 0x1405f0be0: mov qword ptr [r13 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t1138;
    *(uint8_t*)0x7fff001fef96 = t1139;
    *(uint8_t*)0x7fff001fef95 = t1140;
    *(uint8_t*)0x7fff001fef94 = t1141;
    *(uint8_t*)0x7fff001fef93 = t1142;
    *(uint8_t*)0x7fff001fef92 = t1143;
    *(uint8_t*)0x7fff001fef91 = t1144;
    *(uint64_t*)0x7fff001fef90 = v13875;

    // 0x1405f0be7: mov qword ptr [r13 + 0x160], r14
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v13981;

    // 0x1405f0bee: mov qword ptr [r13 + 0x168], r8
    *(uint64_t*)0x7fff001fefa8 = v13991;

    // 0x1405f0bf5: adc r9d, 0
    *(bytes<0>*)<sym> = t1145;

    // 0x1405f0bf9: sub r9d, eax
    *(bytes<0>*)<sym> = t1146;

    // 0x1405f0bfc: add r9d, 0x2f966f
    *(bytes<0>*)<sym> = t1147;

    // 0x1405f0c6c: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t1148;
    *(uint8_t*)0x7fff001fefb6 = t1149;
    *(uint8_t*)0x7fff001fefb5 = t1150;
    *(uint8_t*)0x7fff001fefb4 = t1151;
    *(uint8_t*)0x7fff001fefb3 = t1152;
    *(uint8_t*)0x7fff001fefb2 = t1153;
    *(uint8_t*)0x7fff001fefb1 = t1154;
    *(uint64_t*)0x7fff001fefb0 = v14416;

    // 0x1405f0cd4: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1155;
    *(uint8_t*)0x7fff001fefde = t1156;
    *(uint8_t*)0x7fff001fefdd = t1157;
    *(uint8_t*)0x7fff001fefdc = t1158;
    *(uint8_t*)0x7fff001fefdb = t1159;
    *(uint8_t*)0x7fff001fefda = t1160;
    *(uint8_t*)0x7fff001fefd9 = t1161;
    *(uint64_t*)0x7fff001fefd8 = v14523;

    // 0x14042aa51: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x14042aa56;

    // 0x14042aa5e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xaa;
    *(uint64_t*)0x7fff001feff8 = 0x14042aa62;

    // 0x1401b0cb6: push r14
    *(uint8_t*)0x7fff001feff7 = t1162;
    *(uint8_t*)0x7fff001feff6 = t1163;
    *(uint8_t*)0x7fff001feff5 = t1164;
    *(uint8_t*)0x7fff001feff4 = t1165;
    *(uint8_t*)0x7fff001feff3 = t1166;
    *(uint8_t*)0x7fff001feff2 = t1167;
    *(uint8_t*)0x7fff001feff1 = t1168;
    *(uint64_t*)0x7fff001feff0 = v14758;

    // 0x1401b0cb8: push rsi
    *(uint8_t*)0x7fff001fefef = t1169;
    *(uint8_t*)0x7fff001fefee = t1170;
    *(uint8_t*)0x7fff001fefed = t1171;
    *(uint8_t*)0x7fff001fefec = t1172;
    *(uint8_t*)0x7fff001fefeb = t1173;
    *(uint8_t*)0x7fff001fefea = t1174;
    *(uint8_t*)0x7fff001fefe9 = t1175;
    *(uint64_t*)0x7fff001fefe8 = v14766;

    // 0x1401b0cb9: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1176;
    *(uint8_t*)0x7fff001fefe6 = t1177;
    *(uint8_t*)0x7fff001fefe5 = t1178;
    *(uint8_t*)0x7fff001fefe4 = t1179;
    *(uint8_t*)0x7fff001fefe3 = t1180;
    *(uint8_t*)0x7fff001fefe2 = t1181;
    *(uint8_t*)0x7fff001fefe1 = t1182;
    *(uint64_t*)0x7fff001fefe0 = v14798;

    // 0x1401b0cba: push rbx
    *(uint8_t*)0x7fff001fefdf = t1183;
    *(uint8_t*)0x7fff001fefde = t1184;
    *(uint8_t*)0x7fff001fefdd = t1185;
    *(uint8_t*)0x7fff001fefdc = t1186;
    *(uint8_t*)0x7fff001fefdb = t1187;
    *(uint8_t*)0x7fff001fefda = t1188;
    *(uint8_t*)0x7fff001fefd9 = t1189;
    *(uint64_t*)0x7fff001fefd8 = v14796;

    // 0x1401b0d47: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xd;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0d4a;

    // 0x2b2d1eaec7ae196d: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1190;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1190;

    // 0x2b2d1eaec7ae196f: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1191;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1191;

    // 0x2b2d1eaec7ae1971: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1192;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1192;

    // 0x2b2d1eaec7ae1973: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1193;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1193;

    // 0x2b2d1eaec7ae1975: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1194;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1194;

    // 0x2b2d1eaec7ae1977: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1195;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1195;

    // 0x2b2d1eaec7ae1979: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1196;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1196;

    // 0x2b2d1eaec7ae197b: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1197;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1197;

    // 0x2b2d1eaec7ae197d: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1198;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1198;

    // 0x2b2d1eaec7ae197f: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1199;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1199;

    // 0x2b2d1eaec7ae1981: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1200;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1200;

    // 0x2b2d1eaec7ae1983: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1201;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1201;

    // 0x2b2d1eaec7ae1985: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1202;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1202;

    // 0x2b2d1eaec7ae1987: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1203;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1203;

    // 0x2b2d1eaec7ae1989: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1204;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1204;

    // 0x2b2d1eaec7ae198b: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1205;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1205;

    // 0x2b2d1eaec7ae198d: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1206;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1206;

    // 0x2b2d1eaec7ae198f: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1207;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1207;

    // 0x2b2d1eaec7ae1991: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1208;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1208;

    // 0x2b2d1eaec7ae1993: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1209;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1209;

    // 0x2b2d1eaec7ae1995: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1210;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1210;

    // 0x2b2d1eaec7ae1997: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1211;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1211;

    // 0x2b2d1eaec7ae1999: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1212;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1212;

    // 0x2b2d1eaec7ae199b: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1213;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1213;

    // 0x2b2d1eaec7ae199d: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1214;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1214;

    // 0x2b2d1eaec7ae199f: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1215;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1215;

    // 0x2b2d1eaec7ae19a1: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1216;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1216;

    // 0x2b2d1eaec7ae19a3: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1217;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1217;

    // 0x2b2d1eaec7ae19a5: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1218;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1218;

    // 0x2b2d1eaec7ae19a7: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1219;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1219;

    // 0x2b2d1eaec7ae19a9: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1220;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1220;

    // 0x2b2d1eaec7ae19ab: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1221;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1221;

    // 0x2b2d1eaec7ae19ad: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1222;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1222;

    // 0x2b2d1eaec7ae19af: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1223;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1223;

    // 0x2b2d1eaec7ae19b1: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1224;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1224;

    // 0x2b2d1eaec7ae19b3: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1225;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1225;

    // 0x2b2d1eaec7ae19b5: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1226;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1226;

    // 0x2b2d1eaec7ae19b7: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1227;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1227;

    // 0x2b2d1eaec7ae19b9: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1228;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1228;

    // 0x2b2d1eaec7ae19bb: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1229;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1229;

    // 0x2b2d1eaec7ae19bd: add byte ptr [rax], al
    *(uint8_t*)0x85bc2da3eaaa9fad = t1230;
    *(uint8_t*)0x85bc2da3eaaa9fad = t1230;
```
