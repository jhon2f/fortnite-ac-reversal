# Devirtualized pseudocode — chain driver_14045f886

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045f886` |
| seed | `0xa768bc7ffad17011` |
| insns_emulated | `4000` |
| expected_insns | `1992` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd254fc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1868 |
| raw mem_writes | 5917 |
| stmts after lifting | 7785 |
| constant-only writes before fold | 5968 |
| constant-only writes after fold  | 5968 |
| byte-stores coalesced | 216 |
| stmts killed by DCE | 5287 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd254fe
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2792)
    t2 = (v3305 - v2792)
    t3 = (v3307 - v3191)
    t4 = (v3372 ^ v3370)
    t5 = (v3376 * v3370)
    t6 = (v3387 >> 0x3c)
    t7 = (v3396 >> 0x20)
    t8 = (v3398 >> (zext<64>(extract<7:0>(v3389)) & 0x3f))
    t9 = (v3414 ^ v3412)
   t10 = (v3416 * v3412)
   t11 = (v3427 >> 0x3c)
   t12 = (v3438 >> 0x20)
   t13 = (v3440 >> (zext<64>(extract<7:0>(v3429)) & 0x3f))
   t14 = (v3405 ^ v3383)
   t15 = (v3454 * v3370)
   t16 = (v3447 ^ v3423)
   t17 = (v3465 * v3412)
   t18 = (v3472 ^ v3461)
   t19 = (v3483 ^ v3476)
   t20 = (v3505 ^ v3492)
   t21 = (v3507 * v3492)
   t22 = (v3518 >> 0x3c)
   t23 = (v3527 >> 0x20)
   t24 = (v3529 >> (zext<64>(extract<7:0>(v3520)) & 0x3f))
   t25 = (v3536 ^ v3514)
   t26 = (v3543 * v3492)
   t27 = (v3550 ^ v3461)
   t28 = (v3572 ^ v3565)
   t29 = (v3574 | v3485)
   t30 = concat(extract<63:8>(v3514), ((v3617 == 1) ? 0x1 : 0x0))
   t31 = (v3623 ^ v3621)
   t32 = (v3625 * v3621)
   t33 = (v3636 >> 0x3c)
   t34 = (v3645 >> 0x20)
   t35 = (v3647 >> (zext<64>(extract<7:0>(v3638)) & 0x3f))
   t36 = (v3654 ^ v3632)
   t37 = (v3661 * v3621)
   t38 = (v3668 ^ v3461)
   t39 = concat(0x0, ((v3696 == 1) ? 0x1 : 0x0))
   t40 = (v3726 ^ v3724)
   t41 = (v3728 * v3724)
   t42 = (v3739 >> 0x3c)
   t43 = (v3748 >> 0x20)
   t44 = (v3750 >> (zext<64>(extract<7:0>(v3741)) & 0x3f))
   t45 = (v3766 ^ v3764)
   t46 = (v3768 * v3764)
   t47 = (v3779 >> 0x3c)
   t48 = (v3788 >> 0x20)
   t49 = (v3790 >> (zext<64>(extract<7:0>(v3781)) & 0x3f))
   t50 = (v3757 ^ v3735)
   t51 = (v3804 * v3724)
   t52 = (v3797 ^ v3775)
   t53 = (v3815 * v3764)
   t54 = (v3811 ^ v3822)
   t55 = (v3835 ^ v3826)
   t56 = (v3859 ^ v3844)
   t57 = (v3861 * v3844)
   t58 = (v3872 >> 0x3c)
   t59 = (v3881 >> 0x20)
   t60 = (v3883 >> (zext<64>(extract<7:0>(v3874)) & 0x3f))
   t61 = (v3890 ^ v3868)
   t62 = (v3897 * v3844)
   t63 = (v3904 ^ v3833)
   t64 = (v3928 ^ v3908)
   t65 = (v3939 ^ v3937)
   t66 = (v3941 * v3937)
   t67 = (v3952 >> 0x3c)
   t68 = (v3961 >> 0x20)
   t69 = (v3963 >> (zext<64>(extract<7:0>(v3954)) & 0x3f))
   t70 = (v3930 | v3837)
   t71 = (v3970 ^ v3948)
   t72 = (v3984 * v3937)
   t73 = (v3991 ^ v3915)
   t74 = (v4002 ^ v3995)
   t75 = (v4004 | v3977)
   t76 = concat(0x0, ((v4034 == 1) ? 0x1 : 0x0))
   t77 = (v4148 * v2403)
   t78 = (v4177 & v4173)
   t79 = (0x8 + v4175)
   t80 = (v4186 & v4173)
   t81 = (v4195 >> 0x27)
   t82 = (v4212 + v4175)
   t83 = zext<?>(v4216)
   t84 = (v4217 << 0x27)
   t85 = (v4411 | v4188)
   t86 = (v4427 - v4418)
   t87 = (v4445 - v4418)
   t88 = (v4439 + v4418)
   t89 = (v4447 - v4439)
   t90 = (v5162 & v4318)
   t91 = (v5201 - v5181)
   t92 = (v5216 + v5208)
   t93 = concat(extract<63:8>(v5854), 0x0)
   t94 = (v6054 ^ v6050)
   t95 = (v6056 * v6050)
   t96 = (v6067 >> 0x3c)
   t97 = (v6076 >> 0x20)
   t98 = (v6078 >> (zext<64>(extract<7:0>(v6069)) & 0x3f))
   t99 = (v6094 ^ v6092)
  t100 = (v6098 * v6092)
  t101 = (v6109 >> 0x3c)
  t102 = (v6118 >> 0x20)
  t103 = (v6120 >> (zext<64>(extract<7:0>(v6111)) & 0x3f))
  t104 = (v6085 ^ v6063)
  t105 = (v6134 * v6050)
  t106 = (v6127 ^ v6105)
  t107 = (v6145 * v6092)
  t108 = (v6141 ^ v6152)
  t109 = (v6163 + v6156)
  t110 = (v6175 ^ v6173)
  t111 = (v6177 * v6173)
  t112 = (v6188 >> 0x3c)
  t113 = (v6197 >> 0x20)
  t114 = (v6199 >> (zext<64>(extract<7:0>(v6190)) & 0x3f))
  t115 = (v6206 ^ v6184)
  t116 = (v6213 * v6173)
  t117 = (v6220 ^ v6152)
  t118 = (v6231 ^ v6224)
  t119 = (v6242 ^ v6240)
  t120 = (v6244 * v6240)
  t121 = (v6255 >> 0x3c)
  t122 = (v6264 >> 0x20)
  t123 = (v6266 >> (zext<64>(extract<7:0>(v6257)) & 0x3f))
  t124 = (v6273 ^ v6251)
  t125 = (v6280 * v6240)
  t126 = (v6287 ^ v6152)
  t127 = (v6298 ^ v6291)
  t128 = (v6300 | v6233)
  t129 = concat(0x0, ((v6319 == 1) ? 0x1 : 0x0))
  t130 = (v6325 ^ v6323)
  t131 = (v6327 * v6323)
  t132 = (v6338 >> 0x3c)
  t133 = (v6347 >> 0x20)
  t134 = (v6349 >> (zext<64>(extract<7:0>(v6340)) & 0x3f))
  t135 = (v6356 ^ v6334)
  t136 = (v6363 * v6323)
  t137 = (v6370 ^ v6152)
  t138 = concat(0x0, ((v6396 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v6400)
  t140 = (v6412 ^ v6408)
  t141 = (v6414 * v6408)
  t142 = (v6425 >> 0x3c)
  t143 = (v6434 >> 0x20)
  t144 = (v6436 >> (zext<64>(extract<7:0>(v6427)) & 0x3f))
  t145 = (v6401 * v6165)
  t146 = (v6443 ^ v6421)
  t147 = (v6454 * v6408)
  t148 = (v6467 ^ v6465)
  t149 = (v6469 * v6465)
  t150 = (v6480 >> 0x3c)
  t151 = (v6489 >> 0x20)
  t152 = (v6491 >> (zext<64>(extract<7:0>(v6482)) & 0x3f))
  t153 = (v6498 ^ v6476)
  t154 = (v6505 * v6465)
  t155 = (v6461 ^ v6512)
  t156 = (v6523 ^ v6516)
  t157 = (v6547 ^ v6545)
  t158 = (v6551 * v6545)
  t159 = (v6562 >> 0x3c)
  t160 = (v6571 >> 0x20)
  t161 = (v6573 >> (zext<64>(extract<7:0>(v6564)) & 0x3f))
  t162 = (v6580 ^ v6558)
  t163 = (v6587 * v6545)
  t164 = (v6594 ^ v6512)
  t165 = (v6605 ^ v6598)
  t166 = concat(0x0, ((v6619 == 1) ? 0x1 : 0x0))
  t167 = (v6636 ^ v6634)
  t168 = (v6638 * v6634)
  t169 = (v6649 >> 0x3c)
  t170 = (v6658 >> 0x20)
  t171 = (v6660 >> (zext<64>(extract<7:0>(v6651)) & 0x3f))
  t172 = (v6667 ^ v6645)
  t173 = (v6674 * v6634)
  t174 = (v6681 ^ v6512)
  t175 = (v6692 ^ v6685)
  t176 = (v6614 | v6532)
  t177 = (v6701 | v6694)
  t178 = concat(0x0, ((v6713 == 0) ? 0x1 : 0x0))
  t179 = zext<?>(v6721)
  t180 = (v6831 - v6450)
  t181 = (v6833 + 0xc1fe)
  t182 = (v6841 * v6729)
  t183 = (v6450 + v6853)
  t184 = (v6450 + v6849)
  t185 = (v6876 - v6868)
  t186 = (v6888 ^ v6886)
  t187 = (v6890 * v6886)
  t188 = (v6901 >> 0x3c)
  t189 = (v6910 >> 0x20)
  t190 = (v6914 >> (zext<64>(extract<7:0>(v6903)) & 0x3f))
  t191 = (v6928 + v6878)
  t192 = (v6921 ^ v6912)
  t193 = (v6938 * v6886)
  t194 = (v6945 ^ v3461)
  t195 = (v6868 + v6956)
  t196 = (v6968 - v6960)
  t197 = (v6949 - v6960)
  t198 = (v6998 + v6990)
  t199 = (v7014 - v6960)
  t200 = (v7036 ^ v7032)
  t201 = (v7038 * v7032)
  t202 = (v7049 >> 0x3c)
  t203 = (v7058 >> 0x20)
  t204 = (v7060 >> (zext<64>(extract<7:0>(v7051)) & 0x3f))
  t205 = (v7067 ^ v7045)
  t206 = (v7074 * v7032)
  t207 = (v7081 ^ v3833)
  t208 = (v7085 - v6960)
  t209 = (v7139 + v7131)
  t210 = (v6849 + v6855)
  t211 = (v7149 + v6956)
  t212 = (v7181 + v7173)
  t213 = (v7034 - v7216)
  t214 = (v6694 | v6525)
  t215 = concat(0x0, ((v7240 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v7246)
  t217 = (v7254 * v7256)
  t218 = (v7256 * v7262)
  t219 = (v7295 + v7264)
  t220 = (v7264 - v7307)
  t221 = (v7330 + v7322)
  t222 = (v7376 + v7357)
  t223 = zext<?>(v7408)
  t224 = (v7425 * v7226)
  t225 = (v7427 + v7216)
  t226 = -(v7431)
  t227 = (v7449 * v2792)
  t228 = (v7451 - v7431)
  t229 = (v7487 - v7479)
  t230 = (v7587 * v7595)
  t231 = (v7676 - v7678)
  t232 = (v7680 - v7669)
  t233 = (v7696 + v7688)
  t234 = (v7898 >> 0x28)
  t235 = (v7907 + v7716)
  t236 = (v8007 - v8009)
  t237 = (v8030 * v8011)
  t238 = (v7976 - v8009)
  t239 = (v8047 - v8032)
  t240 = (v8077 + v8069)
  t241 = (v8109 * v8091)
  t242 = (v8167 - v7900)
  t243 = (v8169 * v8177)
  t244 = (v8179 + v7900)
  t245 = (v8267 * v8269)
  t246 = (v8310 * v8177)
  t247 = (v8318 + v5162)
  t248 = (v8341 - v8343)
  t249 = (v8353 + v8345)
  t250 = (v8369 + v8363)
  t251 = -(v8398)
  t252 = (v8400 * v8177)
  t253 = (v8408 + v8398)
  t254 = (v8446 + v8444)
  t255 = (v8456 - v8444)
  t256 = (v8511 + v7085)
  t257 = (v8541 - v8537)
  t258 = (v8559 + v8557)
  t259 = (v8614 + v6855)
  t260 = (v8649 + v8641)
  t261 = (v7258 + v8612)
  t262 = (v8663 + v7307)
  t263 = (v8711 + v8703)
  t264 = (v8713 + v7197)
  t265 = (0x8 + v8816)
  t266 = (v8824 >> 0x27)
  t267 = (v8822 & v8833)
  t268 = zext<?>(v8850)
  t269 = (v8851 << 0x27)
  t270 = (v8859 | v8835)
  t271 = (v8894 - v8866)
  t272 = (v10492 ^ v10490)
  t273 = (v10494 * v10490)
  t274 = (v10505 >> 0x3c)
  t275 = (v10514 >> 0x20)
  t276 = (v10516 >> (zext<64>(extract<7:0>(v10507)) & 0x3f))
  t277 = (v10523 ^ v10501)
  t278 = (v10539 ^ v10537)
  t279 = (v10541 * v10537)
  t280 = (v10552 >> 0x3c)
  t281 = (v10561 >> 0x20)
  t282 = (v10563 >> (zext<64>(extract<7:0>(v10554)) & 0x3f))
  t283 = (v10530 * v10490)
  t284 = (v10570 ^ v10548)
  t285 = (v10581 * v10537)
  t286 = (v10577 ^ v10588)
  t287 = (v10601 ^ v10599)
  t288 = (v10603 * v10599)
  t289 = (v10614 >> 0x3c)
  t290 = (v10623 >> 0x20)
  t291 = (v10625 >> (zext<64>(extract<7:0>(v10616)) & 0x3f))
  t292 = (v10639 ^ v10592)
  t293 = (v10632 ^ v10610)
  t294 = (v10648 * v10599)
  t295 = (v10655 ^ v10588)
  t296 = (v10666 ^ v10659)
  t297 = (v10668 | v10641)
  t298 = (v10684 ^ v10682)
  t299 = (v10686 * v10682)
  t300 = (v10697 >> 0x3c)
  t301 = (v10706 >> 0x20)
  t302 = (v10708 >> (zext<64>(extract<7:0>(v10699)) & 0x3f))
  t303 = (v10715 ^ v10693)
  t304 = (v10722 * v10682)
  t305 = (v10729 ^ v10588)
  t306 = (v10740 ^ v10733)
  t307 = (v10742 | v10675)
  t308 = concat(0x0, ((v10801 == 1) ? 0x1 : 0x0))
  t309 = (v8816 ^ v10822)
  t310 = (v10824 * v10822)
  t311 = (v10835 >> 0x3c)
  t312 = (v10844 >> 0x20)
  t313 = (v10846 >> (zext<64>(extract<7:0>(v10837)) & 0x3f))
  t314 = (v10853 ^ v10831)
  t315 = (v10895 * v10822)
  t316 = (v10902 ^ v10588)
  t317 = (v10984 + v10934)
  t318 = (v11391 + v11416)
  t319 = (v11471 * v11473)
  t320 = (v11866 * v11868)
  t321 = (v11874 * v11868)
  t322 = (v11868 - v11880)
  t323 = (v11870 - v11894)
  t324 = (v12108 - v12089)
  t325 = (v12118 + v12110)
  t326 = (v11876 - v11894)
  t327 = (v12195 * v12197)
  t328 = (v12583 * v12564)
  t329 = (v12581 * v12564)
  t330 = (v12619 * v12564)
  t331 = (v12564 & 0xffffffffffffff00)
  t332 = (v12660 | v12653)
  t333 = (v12669 * v12662)
  t334 = (v12671 + v12611)
  t335 = (v12662 + v12611)
  t336 = (v13171 + v8764)
  t337 = (v13203 + v13201)
  t338 = (v13286 + v11426)
  t339 = (v13470 * v13468)
  t340 = (v13476 >> 0x20)
  t341 = (v13485 >> 0x3c)
  t342 = (v13478 >> (zext<64>(extract<7:0>(v13487)) & 0x3f))
  t343 = (v13494 ^ v13472)
  t344 = (v13503 * v13468)
  t345 = (v13510 ^ v13464)
  t346 = (v13535 * v13514)
  t347 = -(v13537)
  t348 = (v13553 * v13514)
  t349 = (v13559 ^ v13464)
  t350 = (v13561 ^ v13555)
  t351 = (v13575 * v13514)
  t352 = (v13581 - v13577)
  t353 = extract<63:56>(v2048)
  t354 = extract<55:48>(v2048)
  t355 = extract<47:40>(v2048)
  t356 = extract<39:32>(v2048)
  t357 = extract<31:24>(v2048)
  t358 = extract<23:16>(v2048)
  t359 = extract<15:8>(v2048)
  t360 = extract<63:56>(v2050)
  t361 = extract<55:48>(v2050)
  t362 = extract<47:40>(v2050)
  t363 = extract<39:32>(v2050)
  t364 = extract<31:24>(v2050)
  t365 = extract<23:16>(v2050)
  t366 = extract<15:8>(v2050)
  t367 = extract<63:56>(v2054)
  t368 = extract<55:48>(v2054)
  t369 = extract<47:40>(v2054)
  t370 = extract<39:32>(v2054)
  t371 = extract<31:24>(v2054)
  t372 = extract<23:16>(v2054)
  t373 = extract<15:8>(v2054)
  t374 = extract<63:56>(v2058)
  t375 = extract<55:48>(v2058)
  t376 = extract<47:40>(v2058)
  t377 = extract<39:32>(v2058)
  t378 = extract<31:24>(v2058)
  t379 = extract<23:16>(v2058)
  t380 = extract<15:8>(v2058)
  t381 = extract<63:56>(v2056)
  t382 = extract<55:48>(v2056)
  t383 = extract<47:40>(v2056)
  t384 = extract<39:32>(v2056)
  t385 = extract<31:24>(v2056)
  t386 = extract<23:16>(v2056)
  t387 = extract<15:8>(v2056)
  t388 = extract<63:56>(v2051)
  t389 = extract<55:48>(v2051)
  t390 = extract<47:40>(v2051)
  t391 = extract<39:32>(v2051)
  t392 = extract<31:24>(v2051)
  t393 = extract<23:16>(v2051)
  t394 = extract<15:8>(v2051)
  t395 = extract<63:56>(v2053)
  t396 = extract<55:48>(v2053)
  t397 = extract<47:40>(v2053)
  t398 = extract<39:32>(v2053)
  t399 = extract<31:24>(v2053)
  t400 = extract<23:16>(v2053)
  t401 = extract<15:8>(v2053)
  t402 = extract<63:56>(v2055)
  t403 = extract<55:48>(v2055)
  t404 = extract<47:40>(v2055)
  t405 = extract<39:32>(v2055)
  t406 = extract<31:24>(v2055)
  t407 = extract<23:16>(v2055)
  t408 = extract<15:8>(v2055)
  t409 = extract<63:56>(v2057)
  t410 = extract<55:48>(v2057)
  t411 = extract<47:40>(v2057)
  t412 = extract<39:32>(v2057)
  t413 = extract<31:24>(v2057)
  t414 = extract<23:16>(v2057)
  t415 = extract<15:8>(v2057)
  t416 = extract<63:56>(v2403)
  t417 = extract<55:48>(v2403)
  t418 = extract<47:40>(v2403)
  t419 = extract<39:32>(v2403)
  t420 = extract<31:24>(v2403)
  t421 = extract<23:16>(v2403)
  t422 = extract<15:8>(v2403)
  t423 = extract<63:56>(v2059)
  t424 = extract<55:48>(v2059)
  t425 = extract<47:40>(v2059)
  t426 = extract<39:32>(v2059)
  t427 = extract<31:24>(v2059)
  t428 = extract<23:16>(v2059)
  t429 = extract<15:8>(v2059)
  t430 = extract<63:56>(v2049)
  t431 = extract<55:48>(v2049)
  t432 = extract<47:40>(v2049)
  t433 = extract<39:32>(v2049)
  t434 = extract<31:24>(v2049)
  t435 = extract<23:16>(v2049)
  t436 = extract<15:8>(v2049)
  t437 = extract<63:56>(v2792)
  t438 = extract<55:48>(v2792)
  t439 = extract<47:40>(v2792)
  t440 = extract<39:32>(v2792)
  t441 = extract<31:24>(v2792)
  t442 = extract<23:16>(v2792)
  t443 = extract<15:8>(v2792)
  t444 = extract<63:56>(v3191)
  t445 = extract<55:48>(v3191)
  t446 = extract<47:40>(v3191)
  t447 = extract<39:32>(v3191)
  t448 = extract<31:24>(v3191)
  t449 = extract<23:16>(v3191)
  t450 = extract<15:8>(v3191)
  t451 = extract<63:56>(v3374)
  t452 = extract<55:48>(v3374)
  t453 = extract<47:40>(v3374)
  t454 = extract<39:32>(v3374)
  t455 = extract<31:24>(v3374)
  t456 = extract<23:16>(v3374)
  t457 = extract<15:8>(v3374)
  t458 = extract<63:56>(v3461)
  t459 = extract<55:48>(v3461)
  t460 = extract<47:40>(v3461)
  t461 = extract<39:32>(v3461)
  t462 = extract<31:24>(v3461)
  t463 = extract<23:16>(v3461)
  t464 = extract<15:8>(v3461)
  t465 = (v3681 - v3688)
  t466 = extract<63:56>(v3722)
  t467 = extract<55:48>(v3722)
  t468 = extract<47:40>(v3722)
  t469 = extract<39:32>(v3722)
  t470 = extract<31:24>(v3722)
  t471 = extract<23:16>(v3722)
  t472 = extract<15:8>(v3722)
  t473 = extract<63:56>(v3833)
  t474 = extract<55:48>(v3833)
  t475 = extract<47:40>(v3833)
  t476 = extract<39:32>(v3833)
  t477 = extract<31:24>(v3833)
  t478 = extract<23:16>(v3833)
  t479 = extract<15:8>(v3833)
  t480 = extract<63:56>(v4158)
  t481 = extract<55:48>(v4158)
  t482 = extract<47:40>(v4158)
  t483 = extract<39:32>(v4158)
  t484 = extract<31:24>(v4158)
  t485 = extract<23:16>(v4158)
  t486 = extract<15:8>(v4158)
  t487 = (v4188 - v4179)
  t488 = (extract<31:0>(v4197) + zext<?>(v4206))
  t489 = extract<63:56>(v4251)
  t490 = extract<55:48>(v4251)
  t491 = extract<47:40>(v4251)
  t492 = extract<39:32>(v4251)
  t493 = extract<31:24>(v4251)
  t494 = extract<23:16>(v4251)
  t495 = extract<15:8>(v4251)
  t496 = extract<63:56>(v4277)
  t497 = extract<55:48>(v4277)
  t498 = extract<47:40>(v4277)
  t499 = extract<39:32>(v4277)
  t500 = extract<31:24>(v4277)
  t501 = extract<23:16>(v4277)
  t502 = extract<15:8>(v4277)
  t503 = extract<63:56>(v4305)
  t504 = extract<55:48>(v4305)
  t505 = extract<47:40>(v4305)
  t506 = extract<39:32>(v4305)
  t507 = extract<31:24>(v4305)
  t508 = extract<23:16>(v4305)
  t509 = extract<15:8>(v4305)
  t510 = extract<63:56>(v4318)
  t511 = extract<55:48>(v4318)
  t512 = extract<47:40>(v4318)
  t513 = extract<39:32>(v4318)
  t514 = extract<31:24>(v4318)
  t515 = extract<23:16>(v4318)
  t516 = extract<15:8>(v4318)
  t517 = extract<63:56>(v4331)
  t518 = extract<55:48>(v4331)
  t519 = extract<47:40>(v4331)
  t520 = extract<39:32>(v4331)
  t521 = extract<31:24>(v4331)
  t522 = extract<23:16>(v4331)
  t523 = extract<15:8>(v4331)
  t524 = extract<63:56>(v4357)
  t525 = extract<55:48>(v4357)
  t526 = extract<47:40>(v4357)
  t527 = extract<39:32>(v4357)
  t528 = extract<31:24>(v4357)
  t529 = extract<23:16>(v4357)
  t530 = extract<15:8>(v4357)
  t531 = extract<63:56>(v4383)
  t532 = extract<55:48>(v4383)
  t533 = extract<47:40>(v4383)
  t534 = extract<39:32>(v4383)
  t535 = extract<31:24>(v4383)
  t536 = extract<23:16>(v4383)
  t537 = extract<15:8>(v4383)
  t538 = extract<63:56>(v5181)
  t539 = extract<55:48>(v5181)
  t540 = extract<47:40>(v5181)
  t541 = extract<39:32>(v5181)
  t542 = extract<31:24>(v5181)
  t543 = extract<23:16>(v5181)
  t544 = extract<15:8>(v5181)
  t545 = extract<63:56>(v5230)
  t546 = extract<55:48>(v5230)
  t547 = extract<47:40>(v5230)
  t548 = extract<39:32>(v5230)
  t549 = extract<31:24>(v5230)
  t550 = extract<23:16>(v5230)
  t551 = extract<15:8>(v5230)
  t552 = extract<63:56>(v5854)
  t553 = extract<55:48>(v5854)
  t554 = extract<47:40>(v5854)
  t555 = extract<39:32>(v5854)
  t556 = extract<31:24>(v5854)
  t557 = extract<23:16>(v5854)
  t558 = extract<15:8>(v5854)
  t559 = (v6374 - v6381)
  t560 = (extract<31:0>(v6398) & extract<31:0>(v6321))
  t561 = extract<63:56>(v6525)
  t562 = extract<55:48>(v6525)
  t563 = extract<47:40>(v6525)
  t564 = extract<39:32>(v6525)
  t565 = extract<31:24>(v6525)
  t566 = extract<23:16>(v6525)
  t567 = extract<15:8>(v6525)
  t568 = (extract<31:0>(v6717) & 0x1)
  t569 = extract<63:56>(v6722)
  t570 = extract<55:48>(v6722)
  t571 = extract<47:40>(v6722)
  t572 = extract<39:32>(v6722)
  t573 = extract<31:24>(v6721)
  t574 = extract<23:16>(v6721)
  t575 = extract<15:8>(v6721)
  t576 = extract<63:56>(v6855)
  t577 = extract<55:48>(v6855)
  t578 = extract<47:40>(v6855)
  t579 = extract<39:32>(v6855)
  t580 = extract<31:24>(v6855)
  t581 = extract<23:16>(v6855)
  t582 = extract<15:8>(v6855)
  t583 = extract<63:56>(v7085)
  t584 = extract<55:48>(v7085)
  t585 = extract<47:40>(v7085)
  t586 = extract<39:32>(v7085)
  t587 = extract<31:24>(v7085)
  t588 = extract<23:16>(v7085)
  t589 = extract<15:8>(v7085)
  t590 = extract<63:56>(v7197)
  t591 = extract<55:48>(v7197)
  t592 = extract<47:40>(v7197)
  t593 = extract<39:32>(v7197)
  t594 = extract<31:24>(v7197)
  t595 = extract<23:16>(v7197)
  t596 = extract<15:8>(v7197)
  t597 = (extract<31:0>(v7244) & extract<31:0>(v7242))
  t598 = extract<63:56>(v7307)
  t599 = extract<55:48>(v7307)
  t600 = extract<47:40>(v7307)
  t601 = extract<39:32>(v7307)
  t602 = extract<31:24>(v7307)
  t603 = extract<23:16>(v7307)
  t604 = extract<15:8>(v7307)
  t605 = extract<63:56>(v7357)
  t606 = extract<55:48>(v7357)
  t607 = extract<47:40>(v7357)
  t608 = extract<39:32>(v7357)
  t609 = extract<31:24>(v7357)
  t610 = extract<23:16>(v7357)
  t611 = extract<15:8>(v7357)
  t612 = (v7246 | 0x1)
  t613 = extract<63:56>(v7533)
  t614 = extract<55:48>(v7533)
  t615 = extract<47:40>(v7533)
  t616 = extract<39:32>(v7533)
  t617 = extract<31:24>(v7533)
  t618 = extract<23:16>(v7533)
  t619 = extract<15:8>(v7533)
  t620 = extract<63:56>(v7523)
  t621 = extract<55:48>(v7523)
  t622 = extract<47:40>(v7523)
  t623 = extract<39:32>(v7523)
  t624 = extract<31:24>(v7523)
  t625 = extract<23:16>(v7523)
  t626 = extract<15:8>(v7523)
  t627 = extract<63:56>(v7595)
  t628 = extract<55:48>(v7595)
  t629 = extract<47:40>(v7595)
  t630 = extract<39:32>(v7595)
  t631 = extract<31:24>(v7408)
  t632 = extract<23:16>(v7408)
  t633 = extract<15:8>(v7408)
  t634 = extract<63:56>(v7617)
  t635 = extract<55:48>(v7617)
  t636 = extract<47:40>(v7617)
  t637 = extract<39:32>(v7617)
  t638 = extract<31:24>(v7617)
  t639 = extract<23:16>(v7617)
  t640 = extract<15:8>(v7617)
  t641 = extract<63:56>(v8011)
  t642 = extract<55:48>(v8011)
  t643 = extract<47:40>(v8011)
  t644 = extract<39:32>(v8011)
  t645 = extract<31:24>(v8011)
  t646 = extract<23:16>(v8011)
  t647 = extract<15:8>(v8011)
  t648 = extract<63:56>(v8032)
  t649 = extract<55:48>(v8032)
  t650 = extract<47:40>(v8032)
  t651 = extract<39:32>(v8032)
  t652 = extract<31:24>(v8032)
  t653 = extract<23:16>(v8032)
  t654 = extract<15:8>(v8032)
  t655 = extract<63:56>(v8135)
  t656 = extract<55:48>(v8135)
  t657 = extract<47:40>(v8135)
  t658 = extract<39:32>(v8135)
  t659 = extract<31:24>(v8135)
  t660 = extract<23:16>(v8135)
  t661 = extract<15:8>(v8135)
  t662 = extract<63:56>(v7911)
  t663 = extract<55:48>(v7911)
  t664 = extract<47:40>(v7911)
  t665 = extract<39:32>(v7911)
  t666 = extract<31:24>(v7911)
  t667 = extract<23:16>(v7911)
  t668 = extract<15:8>(v7911)
  t669 = extract<63:56>(v8183)
  t670 = extract<55:48>(v8183)
  t671 = extract<47:40>(v8183)
  t672 = extract<39:32>(v8183)
  t673 = extract<31:24>(v8183)
  t674 = extract<23:16>(v8183)
  t675 = extract<15:8>(v8183)
  t676 = extract<63:56>(v8279)
  t677 = extract<55:48>(v8279)
  t678 = extract<47:40>(v8279)
  t679 = extract<39:32>(v8279)
  t680 = extract<31:24>(v8279)
  t681 = extract<23:16>(v8279)
  t682 = extract<15:8>(v8279)
  t683 = extract<63:56>(v8322)
  t684 = extract<55:48>(v8322)
  t685 = extract<47:40>(v8322)
  t686 = extract<39:32>(v8322)
  t687 = extract<31:24>(v8322)
  t688 = extract<23:16>(v8322)
  t689 = extract<15:8>(v8322)
  t690 = extract<63:56>(v8377)
  t691 = extract<55:48>(v8377)
  t692 = extract<47:40>(v8377)
  t693 = extract<39:32>(v8377)
  t694 = extract<31:24>(v8377)
  t695 = extract<23:16>(v8377)
  t696 = extract<15:8>(v8377)
  t697 = extract<63:56>(v8412)
  t698 = extract<55:48>(v8412)
  t699 = extract<47:40>(v8412)
  t700 = extract<39:32>(v8412)
  t701 = extract<31:24>(v8412)
  t702 = extract<23:16>(v8412)
  t703 = extract<15:8>(v8412)
  t704 = extract<63:56>(v8431)
  t705 = extract<55:48>(v8431)
  t706 = extract<47:40>(v8431)
  t707 = extract<39:32>(v8431)
  t708 = extract<31:24>(v8431)
  t709 = extract<23:16>(v8431)
  t710 = extract<15:8>(v8431)
  t711 = extract<63:56>(v8486)
  t712 = extract<55:48>(v8486)
  t713 = extract<47:40>(v8486)
  t714 = extract<39:32>(v8486)
  t715 = extract<31:24>(v8486)
  t716 = extract<23:16>(v8486)
  t717 = extract<15:8>(v8486)
  t718 = extract<63:56>(v8622)
  t719 = extract<55:48>(v8622)
  t720 = extract<47:40>(v8622)
  t721 = extract<39:32>(v8622)
  t722 = extract<31:24>(v8622)
  t723 = extract<23:16>(v8622)
  t724 = extract<15:8>(v8622)
  t725 = extract<63:56>(v8737)
  t726 = extract<55:48>(v8737)
  t727 = extract<47:40>(v8737)
  t728 = extract<39:32>(v8737)
  t729 = extract<31:24>(v8737)
  t730 = extract<23:16>(v8737)
  t731 = extract<15:8>(v8737)
  t732 = extract<63:56>(v8764)
  t733 = extract<55:48>(v8764)
  t734 = extract<47:40>(v8764)
  t735 = extract<39:32>(v8764)
  t736 = extract<31:24>(v8764)
  t737 = extract<23:16>(v8764)
  t738 = extract<15:8>(v8764)
  t739 = extract<63:56>(v8777)
  t740 = extract<55:48>(v8777)
  t741 = extract<47:40>(v8777)
  t742 = extract<39:32>(v8777)
  t743 = extract<31:24>(v8777)
  t744 = extract<23:16>(v8777)
  t745 = extract<15:8>(v8777)
  t746 = extract<63:56>(v8790)
  t747 = extract<55:48>(v8790)
  t748 = extract<47:40>(v8790)
  t749 = extract<39:32>(v8790)
  t750 = extract<31:24>(v8790)
  t751 = extract<23:16>(v8790)
  t752 = extract<15:8>(v8790)
  t753 = (v8835 - 0x8)
  t754 = (extract<31:0>(v8826) + zext<?>(v8844))
  t755 = extract<63:56>(v8910)
  t756 = extract<55:48>(v8910)
  t757 = extract<47:40>(v8910)
  t758 = extract<39:32>(v8910)
  t759 = extract<31:24>(v8910)
  t760 = extract<23:16>(v8910)
  t761 = extract<15:8>(v8910)
  t762 = extract<63:56>(v8936)
  t763 = extract<55:48>(v8936)
  t764 = extract<47:40>(v8936)
  t765 = extract<39:32>(v8936)
  t766 = extract<31:24>(v8936)
  t767 = extract<23:16>(v8936)
  t768 = extract<15:8>(v8936)
  t769 = extract<63:56>(v8949)
  t770 = extract<55:48>(v8949)
  t771 = extract<47:40>(v8949)
  t772 = extract<39:32>(v8949)
  t773 = extract<31:24>(v8949)
  t774 = extract<23:16>(v8949)
  t775 = extract<15:8>(v8949)
  t776 = extract<63:56>(v8962)
  t777 = extract<55:48>(v8962)
  t778 = extract<47:40>(v8962)
  t779 = extract<39:32>(v8962)
  t780 = extract<31:24>(v8962)
  t781 = extract<23:16>(v8962)
  t782 = extract<15:8>(v8962)
  t783 = extract<63:56>(v8975)
  t784 = extract<55:48>(v8975)
  t785 = extract<47:40>(v8975)
  t786 = extract<39:32>(v8975)
  t787 = extract<31:24>(v8975)
  t788 = extract<23:16>(v8975)
  t789 = extract<15:8>(v8975)
  t790 = extract<63:56>(v8988)
  t791 = extract<55:48>(v8988)
  t792 = extract<47:40>(v8988)
  t793 = extract<39:32>(v8988)
  t794 = extract<31:24>(v8988)
  t795 = extract<23:16>(v8988)
  t796 = extract<15:8>(v8988)
  t797 = extract<63:56>(v10906)
  t798 = extract<55:48>(v10906)
  t799 = extract<47:40>(v10906)
  t800 = extract<39:32>(v10906)
  t801 = extract<31:24>(v10906)
  t802 = extract<23:16>(v10906)
  t803 = extract<15:8>(v10906)
  t804 = extract<63:56>(v11426)
  t805 = extract<55:48>(v11426)
  t806 = extract<47:40>(v11426)
  t807 = extract<39:32>(v11426)
  t808 = extract<31:24>(v11426)
  t809 = extract<23:16>(v11426)
  t810 = extract<15:8>(v11426)
  t811 = extract<63:56>(v11547)
  t812 = extract<55:48>(v11547)
  t813 = extract<47:40>(v11547)
  t814 = extract<39:32>(v11547)
  t815 = extract<31:24>(v11547)
  t816 = extract<23:16>(v11547)
  t817 = extract<15:8>(v11547)
  t818 = extract<63:56>(v11894)
  t819 = extract<55:48>(v11894)
  t820 = extract<47:40>(v11894)
  t821 = extract<39:32>(v11894)
  t822 = extract<31:24>(v11894)
  t823 = extract<23:16>(v11894)
  t824 = extract<15:8>(v11894)
  t825 = extract<63:56>(v12433)
  t826 = extract<55:48>(v12433)
  t827 = extract<47:40>(v12433)
  t828 = extract<39:32>(v12433)
  t829 = extract<31:24>(v12433)
  t830 = extract<23:16>(v12433)
  t831 = extract<15:8>(v12433)
  t832 = extract<63:56>(v12475)
  t833 = extract<55:48>(v12475)
  t834 = extract<47:40>(v12475)
  t835 = extract<39:32>(v12475)
  t836 = extract<31:24>(v12475)
  t837 = extract<23:16>(v12475)
  t838 = extract<15:8>(v12475)
  t839 = extract<63:56>(v12511)
  t840 = extract<55:48>(v12511)
  t841 = extract<47:40>(v12511)
  t842 = extract<39:32>(v12511)
  t843 = extract<31:24>(v12511)
  t844 = extract<23:16>(v12511)
  t845 = extract<15:8>(v12511)
  t846 = extract<63:56>(v12621)
  t847 = extract<55:48>(v12621)
  t848 = extract<47:40>(v12621)
  t849 = extract<39:32>(v12621)
  t850 = extract<31:24>(v12621)
  t851 = extract<23:16>(v12621)
  t852 = extract<15:8>(v12621)
  t853 = extract<63:56>(v12787)
  t854 = extract<55:48>(v12787)
  t855 = extract<47:40>(v12787)
  t856 = extract<39:32>(v12787)
  t857 = extract<31:24>(v12787)
  t858 = extract<23:16>(v12787)
  t859 = extract<15:8>(v12787)
  t860 = extract<63:56>(v12859)
  t861 = extract<55:48>(v12859)
  t862 = extract<47:40>(v12859)
  t863 = extract<39:32>(v12859)
  t864 = extract<31:24>(v12859)
  t865 = extract<23:16>(v12859)
  t866 = extract<15:8>(v12859)
  t867 = extract<63:56>(v13087)
  t868 = extract<55:48>(v13087)
  t869 = extract<47:40>(v13087)
  t870 = extract<39:32>(v13087)
  t871 = extract<31:24>(v13087)
  t872 = extract<23:16>(v13087)
  t873 = extract<15:8>(v13087)
  t874 = extract<63:56>(v13213)
  t875 = extract<55:48>(v13213)
  t876 = extract<47:40>(v13213)
  t877 = extract<39:32>(v13213)
  t878 = extract<31:24>(v13213)
  t879 = extract<23:16>(v13213)
  t880 = extract<15:8>(v13213)
  t881 = extract<63:56>(v13342)
  t882 = extract<55:48>(v13342)
  t883 = extract<47:40>(v13342)
  t884 = extract<39:32>(v13342)
  t885 = extract<31:24>(v13342)
  t886 = extract<23:16>(v13342)
  t887 = extract<15:8>(v13342)
  t888 = extract<63:56>(v13350)
  t889 = extract<55:48>(v13350)
  t890 = extract<47:40>(v13350)
  t891 = extract<39:32>(v13350)
  t892 = extract<31:24>(v13350)
  t893 = extract<23:16>(v13350)
  t894 = extract<15:8>(v13350)
  t895 = extract<63:56>(v13382)
  t896 = extract<55:48>(v13382)
  t897 = extract<47:40>(v13382)
  t898 = extract<39:32>(v13382)
  t899 = extract<31:24>(v13382)
  t900 = extract<23:16>(v13382)
  t901 = extract<15:8>(v13382)
  t902 = extract<63:56>(v13380)
  t903 = extract<55:48>(v13380)
  t904 = extract<47:40>(v13380)
  t905 = extract<39:32>(v13380)
  t906 = extract<31:24>(v13380)
  t907 = extract<23:16>(v13380)
  t908 = extract<15:8>(v13380)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427f3c40: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a18099: mov rbp, rsp
    rbp = v2770;

    // 0x140a180a3: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x140a180a8: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140a180bb: sub r14, r11
    r14 = t1;

    // 0x140a180cf: mov rdx, rcx
    rdx = v2828;

    // 0x140a180d2: mov r8, rcx
    r8 = v2828;

    // 0x140a180d5: xor rdx, rax
    rdx = v2830;

    // 0x140a180dc: mov rcx, rdx
    rcx = v2843;

    // 0x140a180e3: mov rsi, rdx
    rsi = v2843;

    // 0x140a180f0: mov rdi, rsi
    rdi = v2872;

    // 0x140a180fd: mov rsi, r8
    rsi = v2834;

    // 0x140a18100: mov r10, r8
    r10 = v2834;

    // 0x140a18103: xor rsi, rdx
    rsi = v2881;

    // 0x140a1810a: mov rcx, rsi
    rcx = v2894;

    // 0x140a18111: mov r8, rsi
    r8 = v2894;

    // 0x140a18118: shr r8, cl
    r8 = v2909;

    // 0x140a18149: mov rdx, r10
    rdx = v2885;

    // 0x140a18153: xor rdx, rax
    rdx = v2974;

    // 0x140a1815a: mov rcx, rdx
    rcx = v2996;

    // 0x140a18161: mov r8, rdx
    r8 = v2996;

    // 0x140a18175: mov rax, rdi
    rax = v2923;

    // 0x140a18194: or rcx, rsi
    rcx = v2954;

    // 0x140a181a4: mov r8, r10
    r8 = v2885;

    // 0x140a181a7: xor r8, rsi
    r8 = v3090;

    // 0x140a181ae: mov rcx, r8
    rcx = v3101;

    // 0x140a181b5: mov r10, r8
    r10 = v3101;

    // 0x140a181d9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140a181f3: imul r14, rax
    r14 = v2809;

    // 0x140a1820d: mov rdx, rax
    rdx = v3223;

    // 0x140a1823e: or r8, rdx
    r8 = v3225;

    // 0x140a1824c: sub rax, r11
    rax = t2;

    // 0x140a1824f: sub rax, r14
    rax = t3;

    // 0x140a18270: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140a18282: mov r11, rax
    r11 = v3368;

    // 0x140a18285: mov r8, rax
    r8 = v3368;

    // 0x140a18288: xor r11, r10
    r11 = t4;

    // 0x140a1828b: imul r11, r10
    r11 = t5;

    // 0x140a1828f: mov rcx, r11
    rcx = v3383;

    // 0x140a18292: shr rcx, 0x3c
    rcx = t6;

    // 0x140a18296: mov rax, r11
    rax = v3383;

    // 0x140a18299: shr rax, 0x20
    rax = t7;

    // 0x140a1829d: shr rax, cl
    rax = t8;

    // 0x140a182aa: mov r15, r8
    r15 = v3374;

    // 0x140a182ad: xor r15, rbx
    r15 = t9;

    // 0x140a182b0: imul r15, rbx
    r15 = t10;

    // 0x140a182b4: mov rcx, r15
    rcx = v3423;

    // 0x140a182b7: shr rcx, 0x3c
    rcx = t11;

    // 0x140a182bb: mov rsi, r12
    rsi = v2673;

    // 0x140a182be: mov r12, r15
    r12 = v3423;

    // 0x140a182c1: shr r12, 0x20
    r12 = t12;

    // 0x140a182c5: shr r12, cl
    r12 = t13;

    // 0x140a182c8: xor rax, r11
    rax = t14;

    // 0x140a182cb: imul rax, r10
    rax = t15;

    // 0x140a182cf: xor r12, r15
    r12 = t16;

    // 0x140a182d2: imul r12, rbx
    r12 = t17;

    // 0x140a182d6: xor r12, rax
    r12 = t18;

    // 0x140a182e3: xor r10, r12
    r10 = t19;

    // 0x140a182f4: mov rbx, r8
    rbx = v3374;

    // 0x140a182f7: xor rbx, r11
    rbx = t20;

    // 0x140a182fa: imul rbx, r11
    rbx = t21;

    // 0x140a182fe: mov rcx, rbx
    rcx = v3514;

    // 0x140a18301: shr rcx, 0x3c
    rcx = t22;

    // 0x140a18305: mov r15, rbx
    r15 = v3514;

    // 0x140a18308: shr r15, 0x20
    r15 = t23;

    // 0x140a1830c: shr r15, cl
    r15 = t24;

    // 0x140a1830f: xor r15, rbx
    r15 = t25;

    // 0x140a18312: imul r15, r11
    r15 = t26;

    // 0x140a1831a: xor r15, rax
    r15 = t27;

    // 0x140a18327: xor rcx, r15
    rcx = t28;

    // 0x140a1833b: or rcx, r10
    rcx = t29;

    // 0x140a1833e: sete bl
    rbx = t30;

    // 0x140a1834b: mov r11, r8
    r11 = v3374;

    // 0x140a1834e: xor r11, r10
    r11 = t31;

    // 0x140a18351: imul r11, r10
    r11 = t32;

    // 0x140a18355: mov rcx, r11
    rcx = v3632;

    // 0x140a18358: shr rcx, 0x3c
    rcx = t33;

    // 0x140a1835c: mov r15, r11
    r15 = v3632;

    // 0x140a1835f: shr r15, 0x20
    r15 = t34;

    // 0x140a18363: shr r15, cl
    r15 = t35;

    // 0x140a18366: xor r15, r11
    r15 = t36;

    // 0x140a18369: imul r15, r10
    r15 = t37;

    // 0x140a18371: xor r15, rax
    r15 = t38;

    // 0x140a18387: sete r8b
    r8 = t39;

    // 0x140a18398: mov rdx, qword ptr [rsi + 8]
    rdx = v2048;

    // 0x140a183a6: mov r15, rdx
    r15 = v3722;

    // 0x140a183a9: xor r15, r11
    r15 = t40;

    // 0x140a183ac: imul r15, r11
    r15 = t41;

    // 0x140a183b0: mov rcx, r15
    rcx = v3735;

    // 0x140a183b3: shr rcx, 0x3c
    rcx = t42;

    // 0x140a183b7: mov r10, r15
    r10 = v3735;

    // 0x140a183ba: shr r10, 0x20
    r10 = t43;

    // 0x140a183be: shr r10, cl
    r10 = t44;

    // 0x140a183cb: mov r12, rdx
    r12 = v3722;

    // 0x140a183ce: xor r12, rbx
    r12 = t45;

    // 0x140a183d1: imul r12, rbx
    r12 = t46;

    // 0x140a183d5: mov rcx, r12
    rcx = v3775;

    // 0x140a183d8: shr rcx, 0x3c
    rcx = t47;

    // 0x140a183dc: mov rax, r12
    rax = v3775;

    // 0x140a183df: shr rax, 0x20
    rax = t48;

    // 0x140a183e3: shr rax, cl
    rax = t49;

    // 0x140a183e6: xor r10, r15
    r10 = t50;

    // 0x140a183e9: imul r10, r11
    r10 = t51;

    // 0x140a183ed: xor rax, r12
    rax = t52;

    // 0x140a183f0: imul rax, rbx
    rax = t53;

    // 0x140a183f4: xor r10, rax
    r10 = t54;

    // 0x140a183f7: mov r12, rax
    r12 = v3822;

    // 0x140a18404: xor r11, r10
    r11 = t55;

    // 0x140a18411: mov rax, rdx
    rax = v3722;

    // 0x140a1841b: mov rbx, rdx
    rbx = v3722;

    // 0x140a1841e: xor rbx, r10
    rbx = t56;

    // 0x140a18421: imul rbx, r10
    rbx = t57;

    // 0x140a18425: mov rcx, rbx
    rcx = v3868;

    // 0x140a18428: shr rcx, 0x3c
    rcx = t58;

    // 0x140a1842c: mov r15, rbx
    r15 = v3868;

    // 0x140a1842f: shr r15, 0x20
    r15 = t59;

    // 0x140a18433: shr r15, cl
    r15 = t60;

    // 0x140a18436: xor r15, rbx
    r15 = t61;

    // 0x140a18439: imul r15, r10
    r15 = t62;

    // 0x140a1843d: xor r15, r12
    r15 = t63;

    // 0x140a18440: mov rdx, r12
    rdx = v3833;

    // 0x140a18454: xor r10, r15
    r10 = t64;

    // 0x140a18461: mov r15, rax
    r15 = v3846;

    // 0x140a18464: xor r15, rbx
    r15 = t65;

    // 0x140a18467: imul r15, rbx
    r15 = t66;

    // 0x140a1846b: mov rcx, r15
    rcx = v3948;

    // 0x140a1846e: shr rcx, 0x3c
    rcx = t67;

    // 0x140a18472: mov r12, r15
    r12 = v3948;

    // 0x140a18475: shr r12, 0x20
    r12 = t68;

    // 0x140a18479: shr r12, cl
    r12 = t69;

    // 0x140a1847c: or r10, r11
    r10 = t70;

    // 0x140a1847f: xor r12, r15
    r12 = t71;

    // 0x140a18482: imul r12, rbx
    r12 = t72;

    // 0x140a18486: xor r12, rdx
    r12 = t73;

    // 0x140a18493: xor rcx, r12
    rcx = t74;

    // 0x140a18496: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3355;

    // 0x140a184a2: or rcx, r10
    rcx = t75;

    // 0x140a184a5: sete r11b
    r11 = t76;

    // 0x140a184a9: or r14, qword ptr [rbp - 0x68]
    r14 = v3274;

    // 0x140a184be: or r14, rax
    r14 = v4056;

    // 0x140a184c8: or rdi, r14
    rdi = v4069;

    // 0x140a184cb: or rdi, qword ptr [rbp - 0x28]
    rdi = v2961;

    // 0x140a184d9: or rdi, r11
    rdi = v4101;

    // 0x140a184dc: or r9, r8
    r9 = v3704;

    // 0x140a184df: or r9, rdi
    r9 = v4119;

    // 0x140a184fa: add rcx, rax
    rcx = v4146;

    // 0x140a184fd: mov rdi, rsi
    rdi = v3436;

    // 0x140a18500: imul rcx, qword ptr [rsi + 0x150]
    rcx = t77;

    // 0x140a18519: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2792;

    // 0x140a1851d: mov rsi, rdx
    rsi = v4175;

    // 0x140a18520: and rsi, rax
    rsi = t78;

    // 0x140a18523: lea r10, [rdx + 8]
    r10 = t79;

    // 0x140a18527: and r10, rax
    r10 = t80;

    // 0x140a1852a: mov rax, rdx
    rax = v4175;

    // 0x140a1852d: shr rax, 0x27
    rax = t81;

    // 0x140a18534: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3191;

    // 0x140a18538: lea rsi, [rsi + rdx]
    rsi = t82;

    // 0x140a1853c: adc eax, 0
    rax = t83;

    // 0x140a1853f: mov r14, rdi
    r14 = v4156;

    // 0x140a18549: mov rdi, qword ptr [rdi]
    rdi = v2710;

    // 0x140a18553: mov rdi, qword ptr [r14 + 0x30]
    rdi = v2050;

    // 0x140a18569: mov rdi, qword ptr [r14 + 0x88]
    rdi = v2058;

    // 0x140a18577: mov r11, qword ptr [r14 + 0xa8]
    r11 = v2315;

    // 0x140a1857e: mov r9, qword ptr [r14 + 0xc0]
    r9 = v2390;

    // 0x140a18589: mov rdi, qword ptr [r14 + 0xe8]
    rdi = v2051;

    // 0x140a18597: mov rdx, qword ptr [r14 + 0xf8]
    rdx = v2053;

    // 0x140a185a5: mov rdi, qword ptr [r14 + 0x100]
    rdi = v2055;

    // 0x140a185c1: mov rdx, qword ptr [r14 + 0x120]
    rdx = v2057;

    // 0x140a185dd: mov rdx, qword ptr [r14 + 0x170]
    rdx = v2049;

    // 0x140a185e8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3323;

    // 0x140a185f4: shl rax, 0x27
    rax = t84;

    // 0x140a185f8: or rax, r10
    rax = t85;

    // 0x140a18602: mov rdx, r12
    rdx = v4425;

    // 0x140a18605: sub rdx, rax
    rdx = t86;

    // 0x140a18608: mov r14, qword ptr [rbp - 0x38]
    r14 = v3173;

    // 0x140a1860c: imul rdx, r14
    rdx = v4429;

    // 0x140a18617: mov rsi, r15
    rsi = v4443;

    // 0x140a1861a: sub rsi, rax
    rsi = t87;

    // 0x140a1861d: lea r9, [rdx + rax]
    r9 = t88;

    // 0x140a18621: sub rsi, rdx
    rsi = t89;

    // 0x140a18631: mov rdi, r11
    rdi = v4290;

    // 0x140a1864c: imul r11, r14
    r11 = v4505;

    // 0x140a18650: mov rax, r15
    rax = v4443;

    // 0x140a18662: mov r8, qword ptr [rbp - 0x40]
    r8 = v3287;

    // 0x140a1866a: add rdx, r10
    rdx = v4545;

    // 0x140a1867a: mov rbx, r10
    rbx = v4571;

    // 0x140a1867d: or rbx, r11
    rbx = v4573;

    // 0x140a18680: add r11, r10
    r11 = v4573;

    // 0x140a18690: add r10, rbx
    r10 = v4592;

    // 0x140a186bd: or r10, r15
    r10 = v4662;

    // 0x140a186ec: imul r9, r14
    r9 = v4717;

    // 0x140a186f6: mov r15, qword ptr [rbp - 0x48]
    r15 = v4290;

    // 0x140a18700: mov rbx, r8
    rbx = v4553;

    // 0x140a18707: add rdx, rsi
    rdx = v4749;

    // 0x140a18712: mov r10, rsi
    r10 = v4771;

    // 0x140a18715: or r10, r9
    r10 = v4773;

    // 0x140a18718: add r9, rsi
    r9 = v4773;

    // 0x140a18728: add rsi, r10
    rsi = v4792;

    // 0x140a18740: or rsi, r11
    rsi = v4856;

    // 0x140a1876f: mov r8, r14
    r8 = v4437;

    // 0x140a18772: imul rsi, r14
    rsi = v4902;

    // 0x140a18786: add rdx, rcx
    rdx = v4934;

    // 0x140a18792: mov r14, qword ptr [rbp - 0x20]
    r14 = v4398;

    // 0x140a187c9: imul rcx, r8
    rcx = v5023;

    // 0x140a187cd: mov r10, r8
    r10 = v4904;

    // 0x140a187da: mov r14, rbx
    r14 = v4757;

    // 0x140a18801: sub rsi, rdx
    rsi = v5084;

    // 0x140a18814: add rcx, rdx
    rcx = v5110;

    // 0x140a18817: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3355;

    // 0x140a1881f: add rcx, r9
    rcx = v5118;

    // 0x140a1884a: and r8, qword ptr [rbp - 0xd8]
    r8 = t90;

    // 0x140a18865: sub rdx, r8
    rdx = t91;

    // 0x140a18872: add rsi, rdx
    rsi = t92;

    // 0x140a18879: add rsi, r8
    rsi = v5181;

    // 0x140a188ab: imul rdx, r10
    rdx = v5270;

    // 0x140a188b6: mov rax, r15
    rax = v4739;

    // 0x140a188bf: add r9, rcx
    r9 = v5306;

    // 0x140a188f9: imul rdx, r10
    rdx = v5341;

    // 0x140a1891a: imul rdi, qword ptr [rbp - 0x30]
    rdi = v5381;

    // 0x140a18941: sub rcx, rdx
    rcx = v5448;

    // 0x140a18951: mov r10, rax
    r10 = v5470;

    // 0x140a18957: add rdi, rdx
    rdi = v5480;

    // 0x140a1895a: mov r8, qword ptr [rbp - 0x60]
    r8 = v2794;

    // 0x140a1895e: mov rcx, r8
    rcx = v5496;

    // 0x140a1896f: mov rax, rcx
    rax = v5500;

    // 0x140a18975: mov rsi, rax
    rsi = v5511;

    // 0x140a189aa: mov r8, rdx
    r8 = v5556;

    // 0x140a189ad: mov r10, rax
    r10 = v5555;

    // 0x140a189b0: add r10, rsi
    r10 = v5516;

    // 0x140a189e6: mov r11, r10
    r11 = v5564;

    // 0x140a189ed: mov r13, r10
    r13 = v5564;

    // 0x140a18a33: mov rax, r10
    rax = v5564;

    // 0x140a18a71: mov rcx, qword ptr [rcx + r9]
    rcx = v5230;

    // 0x140a18a7d: seta cl
    rcx = t93;

    // 0x140a18a80: or cl, r12b
    rcx = t93;

    // 0x140a18ab1: mov rax, qword ptr [rbp - 0x50]
    rax = v4292;

    // 0x140a18ae1: sub rcx, rdx
    rcx = v5981;

    // 0x140a18af6: add rdx, rax
    rdx = v5942;

    // 0x140a18b06: add rax, rsi
    rax = v6021;

    // 0x140a18b09: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5520;

    // 0x140a18b1b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4383;

    // 0x140a18b1f: mov rdi, rsi
    rdi = v6052;

    // 0x140a18b22: xor rdi, rdx
    rdi = t94;

    // 0x140a18b25: imul rdi, rdx
    rdi = t95;

    // 0x140a18b29: mov rcx, rdi
    rcx = v6063;

    // 0x140a18b2c: shr rcx, 0x3c
    rcx = t96;

    // 0x140a18b30: mov rax, rdi
    rax = v6063;

    // 0x140a18b33: shr rax, 0x20
    rax = t97;

    // 0x140a18b37: shr rax, cl
    rax = t98;

    // 0x140a18b44: mov r9, rsi
    r9 = v6052;

    // 0x140a18b47: mov r10, rsi
    r10 = v6052;

    // 0x140a18b4a: xor r9, r8
    r9 = t99;

    // 0x140a18b4d: imul r9, r8
    r9 = t100;

    // 0x140a18b51: mov rcx, r9
    rcx = v6105;

    // 0x140a18b54: shr rcx, 0x3c
    rcx = t101;

    // 0x140a18b58: mov rsi, r9
    rsi = v6105;

    // 0x140a18b5b: shr rsi, 0x20
    rsi = t102;

    // 0x140a18b5f: shr rsi, cl
    rsi = t103;

    // 0x140a18b62: xor rax, rdi
    rax = t104;

    // 0x140a18b65: imul rax, rdx
    rax = t105;

    // 0x140a18b69: xor rsi, r9
    rsi = t106;

    // 0x140a18b6c: imul rsi, r8
    rsi = t107;

    // 0x140a18b70: xor rax, rsi
    rax = t108;

    // 0x140a18b7d: add rdx, rax
    rdx = t109;

    // 0x140a18b8a: mov rdi, r10
    rdi = v6096;

    // 0x140a18b8d: xor rdi, rax
    rdi = t110;

    // 0x140a18b90: imul rdi, rax
    rdi = t111;

    // 0x140a18b94: mov rcx, rdi
    rcx = v6184;

    // 0x140a18b97: shr rcx, 0x3c
    rcx = t112;

    // 0x140a18b9b: mov r8, rdi
    r8 = v6184;

    // 0x140a18b9e: shr r8, 0x20
    r8 = t113;

    // 0x140a18ba2: shr r8, cl
    r8 = t114;

    // 0x140a18ba5: xor r8, rdi
    r8 = t115;

    // 0x140a18ba8: imul r8, rax
    r8 = t116;

    // 0x140a18bac: xor r8, rsi
    r8 = t117;

    // 0x140a18bb9: xor rdi, r8
    rdi = t118;

    // 0x140a18bc6: mov r8, r10
    r8 = v6096;

    // 0x140a18bc9: xor r8, rax
    r8 = t119;

    // 0x140a18bcc: imul r8, rax
    r8 = t120;

    // 0x140a18bd0: mov rcx, r8
    rcx = v6251;

    // 0x140a18bd3: shr rcx, 0x3c
    rcx = t121;

    // 0x140a18bd7: mov r9, r8
    r9 = v6251;

    // 0x140a18bda: shr r9, 0x20
    r9 = t122;

    // 0x140a18bde: shr r9, cl
    r9 = t123;

    // 0x140a18be1: xor r9, r8
    r9 = t124;

    // 0x140a18be4: imul r9, rax
    r9 = t125;

    // 0x140a18be8: xor r9, rsi
    r9 = t126;

    // 0x140a18bf5: xor rcx, r9
    rcx = t127;

    // 0x140a18bfa: or rcx, rdi
    rcx = t128;

    // 0x140a18bfd: sete al
    rax = t129;

    // 0x140a18c0a: mov r8, r10
    r8 = v6096;

    // 0x140a18c0d: xor r8, rdi
    r8 = t130;

    // 0x140a18c10: imul r8, rdi
    r8 = t131;

    // 0x140a18c14: mov rcx, r8
    rcx = v6334;

    // 0x140a18c17: shr rcx, 0x3c
    rcx = t132;

    // 0x140a18c1b: mov r9, r8
    r9 = v6334;

    // 0x140a18c1e: shr r9, 0x20
    r9 = t133;

    // 0x140a18c22: shr r9, cl
    r9 = t134;

    // 0x140a18c25: xor r9, r8
    r9 = t135;

    // 0x140a18c28: imul r9, rdi
    r9 = t136;

    // 0x140a18c2c: xor r9, rsi
    r9 = t137;

    // 0x140a18c3f: sete r8b
    r8 = t138;

    // 0x140a18c43: and r8d, eax
    r8 = t139;

    // 0x140a18c50: mov r9, qword ptr [rbp - 0x58]
    r9 = v2792;

    // 0x140a18c54: mov rdi, r9
    rdi = v6410;

    // 0x140a18c57: xor rdi, rsi
    rdi = t140;

    // 0x140a18c5a: imul rdi, rsi
    rdi = t141;

    // 0x140a18c5e: mov rcx, rdi
    rcx = v6421;

    // 0x140a18c61: shr rcx, 0x3c
    rcx = t142;

    // 0x140a18c65: mov rax, rdi
    rax = v6421;

    // 0x140a18c68: shr rax, 0x20
    rax = t143;

    // 0x140a18c6c: shr rax, cl
    rax = t144;

    // 0x140a18c6f: imul r8, rdx
    r8 = t145;

    // 0x140a18c73: xor rax, rdi
    rax = t146;

    // 0x140a18c76: imul rax, rsi
    rax = t147;

    // 0x140a18c84: mov rdi, r9
    rdi = v6410;

    // 0x140a18c87: xor rdi, rdx
    rdi = t148;

    // 0x140a18c8a: imul rdi, rdx
    rdi = t149;

    // 0x140a18c8e: mov rcx, rdi
    rcx = v6476;

    // 0x140a18c91: shr rcx, 0x3c
    rcx = t150;

    // 0x140a18c95: mov rsi, rdi
    rsi = v6476;

    // 0x140a18c98: shr rsi, 0x20
    rsi = t151;

    // 0x140a18c9c: shr rsi, cl
    rsi = t152;

    // 0x140a18c9f: xor rsi, rdi
    rsi = t153;

    // 0x140a18ca2: imul rsi, rdx
    rsi = t154;

    // 0x140a18ca6: xor rax, rsi
    rax = t155;

    // 0x140a18cb3: xor rcx, rax
    rcx = t156;

    // 0x140a18cb6: mov r11, rcx
    r11 = v6525;

    // 0x140a18cca: mov rdi, r9
    rdi = v6410;

    // 0x140a18ccd: mov rdx, r9
    rdx = v6410;

    // 0x140a18cd0: xor rdi, rax
    rdi = t157;

    // 0x140a18cd3: imul rdi, rax
    rdi = t158;

    // 0x140a18cd7: mov rcx, rdi
    rcx = v6558;

    // 0x140a18cda: shr rcx, 0x3c
    rcx = t159;

    // 0x140a18cde: mov r9, rdi
    r9 = v6558;

    // 0x140a18ce1: shr r9, 0x20
    r9 = t160;

    // 0x140a18ce5: shr r9, cl
    r9 = t161;

    // 0x140a18ce8: xor r9, rdi
    r9 = t162;

    // 0x140a18ceb: imul r9, rax
    r9 = t163;

    // 0x140a18cef: xor r9, rsi
    r9 = t164;

    // 0x140a18cfe: xor rax, r9
    rax = t165;

    // 0x140a18d01: sete cl
    rcx = t166;

    // 0x140a18d12: mov r9, rdx
    r9 = v6549;

    // 0x140a18d15: xor r9, rdi
    r9 = t167;

    // 0x140a18d18: imul r9, rdi
    r9 = t168;

    // 0x140a18d1c: mov rcx, r9
    rcx = v6645;

    // 0x140a18d1f: shr rcx, 0x3c
    rcx = t169;

    // 0x140a18d23: mov r10, r9
    r10 = v6645;

    // 0x140a18d26: shr r10, 0x20
    r10 = t170;

    // 0x140a18d2a: shr r10, cl
    r10 = t171;

    // 0x140a18d2d: xor r10, r9
    r10 = t172;

    // 0x140a18d30: imul r10, rdi
    r10 = t173;

    // 0x140a18d34: xor r10, rsi
    r10 = t174;

    // 0x140a18d41: xor rsi, r10
    rsi = t175;

    // 0x140a18d44: or rax, r11
    rax = t176;

    // 0x140a18d47: or rax, rsi
    rax = t177;

    // 0x140a18d4f: setne al
    rax = t178;

    // 0x140a18d52: mov r9, qword ptr [rbp - 0x30]
    r9 = v3244;

    // 0x140a18d56: and eax, r9d
    rax = t179;

    // 0x140a18d59: mov rdx, rax
    rdx = v6722;

    // 0x140a18d6a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2885;

    // 0x140a18d71: xor rdi, rax
    rdi = v6742;

    // 0x140a18d78: mov rcx, rdi
    rcx = v6753;

    // 0x140a18d7f: mov r10, rdi
    r10 = v6753;

    // 0x140a18d89: mov r14, qword ptr [rbp - 0x38]
    r14 = v3173;

    // 0x140a18db3: sub rdi, r8
    rdi = t180;

    // 0x140a18db6: add rdi, 0xc1fe
    rdi = t181;

    // 0x140a18dbd: imul rdi, rdx
    rdi = t182;

    // 0x140a18dc1: mov rax, qword ptr [rbp - 0xe8]
    rax = v4238;

    // 0x140a18dc8: lea r13, [r8 + rax]
    r13 = t183;

    // 0x140a18dd0: add r8, rdi
    r8 = t184;

    // 0x140a18dd3: mov rax, r10
    rax = v6813;

    // 0x140a18dd6: sub rax, r8
    rax = t185;

    // 0x140a18de3: mov r9, qword ptr [rbp - 0x80]
    r9 = v3374;

    // 0x140a18de7: xor r9, r10
    r9 = t186;

    // 0x140a18dea: imul r9, r10
    r9 = t187;

    // 0x140a18dee: mov rcx, r9
    rcx = v6897;

    // 0x140a18df1: shr rcx, 0x3c
    rcx = t188;

    // 0x140a18df5: mov r11, r9
    r11 = v6897;

    // 0x140a18df8: mov rbx, r9
    rbx = v6897;

    // 0x140a18dfb: shr r11, 0x20
    r11 = t189;

    // 0x140a18dff: shr r11, cl
    r11 = t190;

    // 0x140a18e0c: add r9, rax
    r9 = t191;

    // 0x140a18e0f: xor r11, rbx
    r11 = t192;

    // 0x140a18e12: imul r11, r10
    r11 = t193;

    // 0x140a18e16: xor r11, qword ptr [rbp - 0x78]
    r11 = t194;

    // 0x140a18e1a: imul r9, r14
    r9 = v6930;

    // 0x140a18e1e: add r8, r9
    r8 = t195;

    // 0x140a18e2b: sub rdx, r8
    rdx = t196;

    // 0x140a18e36: sub r11, r8
    r11 = t197;

    // 0x140a18e39: sub r11, rdx
    r11 = v6982;

    // 0x140a18e46: add r10, r11
    r10 = t198;

    // 0x140a18e5f: sub r15, r8
    r15 = t199;

    // 0x140a18e62: sub r15, rbx
    r15 = v7016;

    // 0x140a18e6f: mov r14, qword ptr [rbp - 0x118]
    r14 = v3722;

    // 0x140a18e76: mov rax, r14
    rax = v7034;

    // 0x140a18e79: xor rax, r11
    rax = t200;

    // 0x140a18e7c: imul rax, r11
    rax = t201;

    // 0x140a18e80: mov rcx, rax
    rcx = v7045;

    // 0x140a18e83: shr rcx, 0x3c
    rcx = t202;

    // 0x140a18e87: mov r12, rax
    r12 = v7045;

    // 0x140a18e8a: shr r12, 0x20
    r12 = t203;

    // 0x140a18e8e: shr r12, cl
    r12 = t204;

    // 0x140a18e91: xor r12, rax
    r12 = t205;

    // 0x140a18e94: imul r12, r11
    r12 = t206;

    // 0x140a18e98: xor r12, qword ptr [rbp - 0x110]
    r12 = t207;

    // 0x140a18ea6: sub r12, r8
    r12 = t208;

    // 0x140a18ea9: sub r12, rdx
    r12 = v7103;

    // 0x140a18eac: sub r12, r10
    r12 = v7111;

    // 0x140a18eb7: sub r12, r15
    r12 = v7119;

    // 0x140a18ec4: add rax, r12
    rax = t209;

    // 0x140a18ec7: add rdi, r13
    rdi = t210;

    // 0x140a18eca: add rdi, r9
    rdi = t211;

    // 0x140a18ecd: add rdi, rbx
    rdi = v7157;

    // 0x140a18ed0: add rdi, r15
    rdi = v7165;

    // 0x140a18edd: add rcx, rdi
    rcx = t212;

    // 0x140a18ee0: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4101;

    // 0x140a18eeb: add rcx, rax
    rcx = v7183;

    // 0x140a18ef2: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4357;

    // 0x140a18ef9: sub r14, rdi
    r14 = t213;

    // 0x140a18efc: mov r10, r14
    r10 = v7218;

    // 0x140a18f01: or rsi, qword ptr [rbp - 0xf8]
    rsi = t214;

    // 0x140a18f08: sete al
    rax = t215;

    // 0x140a18f0b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6621;

    // 0x140a18f0f: and ebx, eax
    rbx = t216;

    // 0x140a18f1b: mov r8, qword ptr [rbp - 0x18]
    r8 = v6722;

    // 0x140a18f1f: imul r14, r8
    r14 = t217;

    // 0x140a18f2d: imul r8, rax
    r8 = t218;

    // 0x140a18f31: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4069;

    // 0x140a18f38: or r12, r11
    r12 = v7191;

    // 0x140a18f3b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3704;

    // 0x140a18f42: or r12, rdx
    r12 = v7277;

    // 0x140a18f45: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4038;

    // 0x140a18f4c: or r15, rdx
    r15 = v7277;

    // 0x140a18f59: add rcx, r8
    rcx = t219;

    // 0x140a18f5c: mov rax, qword ptr [rbp - 0x38]
    rax = v6784;

    // 0x140a18f60: imul rcx, rax
    rcx = v7297;

    // 0x140a18f68: sub r8, rcx
    r8 = t220;

    // 0x140a18f75: add rsi, r8
    rsi = t221;

    // 0x140a18f78: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3594;

    // 0x140a18f87: sub r8, rsi
    r8 = v7322;

    // 0x140a18f98: add rsi, r8
    rsi = t222;

    // 0x140a18fa3: or rdx, rcx
    rdx = v7340;

    // 0x140a18fa6: or ebx, eax
    rbx = t223;

    // 0x140a18fa8: mov r8, qword ptr [rbp - 0x68]
    r8 = v3274;

    // 0x140a18fac: or r8, rbx
    r8 = v7409;

    // 0x140a18faf: mov rax, r8
    rax = v7418;

    // 0x140a18fb2: imul rax, r10
    rax = t224;

    // 0x140a18fb6: lea rcx, [rax + rdi]
    rcx = t225;

    // 0x140a18fba: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5564;

    // 0x140a18fc1: sub rdi, rcx
    rdi = t226;

    // 0x140a18fd6: imul rsi, qword ptr [rbp - 0x58]
    rsi = t227;

    // 0x140a18fdb: sub rsi, rcx
    rsi = t228;

    // 0x140a18fde: add rcx, rdi
    rcx = v7431;

    // 0x140a18fe1: sub rsi, rdi
    rsi = v7455;

    // 0x140a18fe4: add rdi, rax
    rdi = v7427;

    // 0x140a18fe7: mov rax, r10
    rax = v7226;

    // 0x140a18fea: sub rax, rdi
    rax = t229;

    // 0x140a18ff5: add rcx, rsi
    rcx = v7463;

    // 0x140a18ff8: sub rax, rsi
    rax = v7489;

    // 0x140a18ffb: mov rsi, r11
    rsi = v7191;

    // 0x140a19002: add rax, rcx
    rax = v7501;

    // 0x140a19005: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4156;

    // 0x140a1900c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7197;

    // 0x140a19018: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3165;

    // 0x140a19028: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4649;

    // 0x140a19032: mov rax, qword ptr [rbp - 0x140]
    rax = v4251;

    // 0x140a19039: sub rax, rdi
    rax = v7585;

    // 0x140a1903c: or r12, rbx
    r12 = v7409;

    // 0x140a19046: imul rax, r12
    rax = t230;

    // 0x140a1904a: add rax, rdi
    rax = v7613;

    // 0x140a1905b: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4264;

    // 0x140a1906a: add rax, rcx
    rax = v7638;

    // 0x140a1907e: mov rax, qword ptr [rbp - 0x150]
    rax = v4277;

    // 0x140a19085: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4290;

    // 0x140a19089: sub rax, rdi
    rax = t231;

    // 0x140a1908c: sub rax, rcx
    rax = t232;

    // 0x140a19099: add rsi, rax
    rsi = t233;

    // 0x140a190ac: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2794;

    // 0x140a190b0: mov r10, qword ptr [rbp - 0x20]
    r10 = v4973;

    // 0x140a190b4: sub rcx, r10
    rcx = v7724;

    // 0x140a190c3: add r10, r8
    r10 = v7747;

    // 0x140a190c6: mov r12, qword ptr [rbp - 0x108]
    r12 = v5922;

    // 0x140a190cd: sub r12, r10
    r12 = v7770;

    // 0x140a190d4: or r15, rbx
    r15 = v7409;

    // 0x140a1912e: or r8, qword ptr [rbp - 0xa0]
    r8 = v7869;

    // 0x140a1913b: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4318;

    // 0x140a19142: shr r13, cl
    r13 = t234;

    // 0x140a19145: imul rsi, r8
    rsi = v7698;

    // 0x140a19149: add rsi, rax
    rsi = t235;

    // 0x140a19177: mov rcx, rax
    rcx = v7928;

    // 0x140a1917a: sub rcx, r10
    rcx = v7983;

    // 0x140a1917d: sub rcx, r12
    rcx = v7985;

    // 0x140a19180: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4056;

    // 0x140a1918b: mov rax, qword ptr [rbp - 0x28]
    rax = v4383;

    // 0x140a1918f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5854;

    // 0x140a19193: sub rax, rdi
    rax = t236;

    // 0x140a1919a: mov rbx, r15
    rbx = v7784;

    // 0x140a1919d: imul rbx, rax
    rbx = t237;

    // 0x140a191a8: sub r11, rdi
    r11 = t238;

    // 0x140a191ab: sub r11, rbx
    r11 = t239;

    // 0x140a191b2: mov r15, qword ptr [rbp - 0x18]
    r15 = v7357;

    // 0x140a191b6: sub r15, qword ptr [rbp - 0x10]
    r15 = v8067;

    // 0x140a191c4: add rax, r15
    rax = t240;

    // 0x140a191cb: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2792;

    // 0x140a191d7: add r9, rbx
    r9 = v8091;

    // 0x140a191e4: imul rdi, rbx
    rdi = t241;

    // 0x140a191f6: add rbx, rdi
    rbx = v8111;

    // 0x140a191f9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4101;

    // 0x140a19204: add rbx, r9
    rbx = v8101;

    // 0x140a19207: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4156;

    // 0x140a19219: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4305;

    // 0x140a19220: sub rdx, r13
    rdx = t242;

    // 0x140a19223: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v7595;

    // 0x140a1922a: imul rdx, rbx
    rdx = t243;

    // 0x140a1922e: add rdx, r13
    rdx = t244;

    // 0x140a19238: add r10, r12
    r10 = v7780;

    // 0x140a1923b: add r12, qword ptr [rbp - 0x68]
    r12 = v7747;

    // 0x140a1923f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7728;

    // 0x140a19243: sub rdx, r12
    rdx = v8218;

    // 0x140a19246: add r10, rcx
    r10 = v8003;

    // 0x140a19249: sub rdx, rcx
    rdx = v8220;

    // 0x140a19250: add rdx, r10
    rdx = v8228;

    // 0x140a19264: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4331;

    // 0x140a1926b: imul rcx, rdx
    rcx = t245;

    // 0x140a19273: add rcx, rdx
    rcx = v8269;

    // 0x140a1927d: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4344;

    // 0x140a19298: imul rcx, rbx
    rcx = t246;

    // 0x140a1929c: add rcx, qword ptr [rbp - 0x138]
    rcx = t247;

    // 0x140a192aa: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4357;

    // 0x140a192b1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7823;

    // 0x140a192b5: sub rdx, rsi
    rdx = t248;

    // 0x140a192c2: add rcx, rdx
    rcx = t249;

    // 0x140a192c5: imul rcx, r8
    rcx = v8355;

    // 0x140a192d6: add rdx, rcx
    rdx = t250;

    // 0x140a192e0: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4370;

    // 0x140a192e7: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5181;

    // 0x140a192ee: sub rcx, rdx
    rcx = t251;

    // 0x140a192f1: imul rcx, rbx
    rcx = t252;

    // 0x140a192f5: add rcx, rdx
    rcx = t253;

    // 0x140a192ff: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4158;

    // 0x140a1930d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8032;

    // 0x140a19314: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5854;

    // 0x140a19318: add rcx, rsi
    rcx = t254;

    // 0x140a1931b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8011;

    // 0x140a1931f: sub rdx, rsi
    rdx = t255;

    // 0x140a19322: add rcx, r11
    rcx = v8448;

    // 0x140a19325: sub rdx, r11
    rdx = v8458;

    // 0x140a1932c: add rdx, rcx
    rdx = v8466;

    // 0x140a19336: mov r12, r9
    r12 = v8143;

    // 0x140a19339: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4238;

    // 0x140a19340: mov r8, qword ptr [rbp - 0x20]
    r8 = v7843;

    // 0x140a1935b: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8529;

    // 0x140a19360: add rdx, qword ptr [rbp - 0x88]
    rdx = t256;

    // 0x140a19367: sub rdx, rcx
    rdx = t257;

    // 0x140a1936a: mov rsi, rdx
    rsi = v8549;

    // 0x140a19377: add rdx, rsi
    rdx = t258;

    // 0x140a1938e: add rsi, rdx
    rsi = v8579;

    // 0x140a193a2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4292;

    // 0x140a193a9: add rcx, qword ptr [rbp - 0x70]
    rcx = t259;

    // 0x140a193b4: sub r15, rax
    r15 = v8069;

    // 0x140a193c1: add rcx, r15
    rcx = t260;

    // 0x140a193c8: add r14, rdx
    r14 = t261;

    // 0x140a193cb: add r14, qword ptr [rbp - 0x80]
    r14 = t262;

    // 0x140a193cf: add r14, qword ptr [rbp - 0x78]
    r14 = v8671;

    // 0x140a193d3: add r14, qword ptr [rbp - 0x10]
    r14 = v8679;

    // 0x140a193d7: add r14, rax
    r14 = v8687;

    // 0x140a193da: add r14, rcx
    r14 = v8695;

    // 0x140a193e7: add rax, r14
    rax = t263;

    // 0x140a193ea: add rax, qword ptr [rbp - 0x30]
    rax = t264;

    // 0x140a193f5: pop rbp
    rbp = v2057;

    // 0x141a71ad6: mov rbp, rsp
    rbp = v8742;

    // 0x141a71ae0: mov rax, qword ptr [r12]
    rax = v7533;

    // 0x141a71aeb: mov rax, qword ptr [r12 + 8]
    rax = v7523;

    // 0x141a71af4: mov rax, qword ptr [r12 + 0x30]
    rax = v7617;

    // 0x141a71afd: mov rax, qword ptr [r12 + 0x48]
    rax = v7648;

    // 0x141a71b06: mov r9, qword ptr [r12 + 0x50]
    r9 = v8135;

    // 0x141a71b0b: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141a71b13: mov r15, qword ptr [r12 + 0x198]
    r15 = v8591;

    // 0x141a71b1b: lea rdx, [r9 + 8]
    rdx = t265;

    // 0x141a71b1f: mov rcx, r9
    rcx = v8816;

    // 0x141a71b22: shr rcx, 0x27
    rcx = t266;

    // 0x141a71b30: and rdx, rsi
    rdx = t267;

    // 0x141a71b37: adc ecx, 0
    rcx = t268;

    // 0x141a71b3a: shl rcx, 0x27
    rcx = t269;

    // 0x141a71b3e: or rcx, rdx
    rcx = t270;

    // 0x141a71b5c: mov rsi, rdx
    rsi = v8892;

    // 0x141a71b5f: sub rsi, rcx
    rsi = t271;

    // 0x141a71b66: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141a71b6e: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v8183;

    // 0x141a71b7d: mov rax, qword ptr [r12 + 0xf0]
    rax = v8248;

    // 0x141a71b89: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x141a71b98: mov rdi, qword ptr [r12 + 0x100]
    rdi = v8279;

    // 0x141a71ba7: mov rdi, qword ptr [r12 + 0x120]
    rdi = v8377;

    // 0x141a71bb6: mov rdi, qword ptr [r12 + 0x150]
    rdi = v8431;

    // 0x141a71bc5: mov rdi, qword ptr [r12 + 0x170]
    rdi = v8486;

    // 0x141a71bec: mov rsi, rdx
    rsi = v8892;

    // 0x141a71bf2: mov rdi, rsi
    rdi = v9025;

    // 0x141a71c0c: add rcx, r11
    rcx = v9057;

    // 0x141a71c19: mov r11, r15
    r11 = v8820;

    // 0x141a71c36: mov r15, rbx
    r15 = v8908;

    // 0x141a71c40: add rax, rdi
    rax = v9106;

    // 0x141a71c54: mov r13, r11
    r13 = v9075;

    // 0x141a71c6a: mov rdx, rsi
    rdx = v9175;

    // 0x141a71c95: sub r11, rdx
    r11 = v9217;

    // 0x141a71cdf: sub rsi, rdx
    rsi = v9175;

    // 0x141a71ce2: add rdi, rdx
    rdi = v9314;

    // 0x141a71ce5: sub rsi, rbx
    rsi = v9322;

    // 0x141a71ce8: add rdi, rbx
    rdi = v9330;

    // 0x141a71cef: add rdi, rsi
    rdi = v9346;

    // 0x141a71cf2: mov r11, qword ptr [rbp - 8]
    r11 = v8923;

    // 0x141a71cf6: mov rcx, r11
    rcx = v9366;

    // 0x141a71d07: mov rax, rcx
    rax = v9370;

    // 0x141a71d0d: mov rsi, rax
    rsi = v9381;

    // 0x141a71d3f: add rax, rsi
    rax = v9386;

    // 0x141a71d58: add rsi, rax
    rsi = v9455;

    // 0x141a71d5b: add r11, r11
    r11 = v9448;

    // 0x141a71d5e: mov rbx, rsi
    rbx = v9457;

    // 0x141a71d61: sub rsi, r11
    rsi = v9457;

    // 0x141a71d67: mov r13, rax
    r13 = v9430;

    // 0x141a71d7b: mov r11, rax
    r11 = v9430;

    // 0x141a71db2: mov rax, r13
    rax = v9592;

    // 0x141a71dd6: add rax, rdx
    rax = v9640;

    // 0x141a71de7: mov rax, qword ptr [rbp - 0x40]
    rax = v9301;

    // 0x141a71deb: mov r11, rax
    r11 = v9673;

    // 0x141a71dee: xor r11, rdx
    r11 = v9671;

    // 0x141a71df5: mov rcx, r11
    rcx = v9684;

    // 0x141a71dfc: mov rsi, r11
    rsi = v9684;

    // 0x141a71e10: mov r15, rax
    r15 = v9673;

    // 0x141a71e13: xor r15, rbx
    r15 = v9713;

    // 0x141a71e1a: mov rcx, r15
    rcx = v9724;

    // 0x141a71e21: mov r13, r15
    r13 = v9724;

    // 0x141a71e43: mov rbx, rax
    rbx = v9673;

    // 0x141a71e46: xor rbx, r11
    rbx = v9775;

    // 0x141a71e4d: mov rcx, rbx
    rcx = v9786;

    // 0x141a71e54: mov rdx, rbx
    rdx = v9786;

    // 0x141a71e72: mov rbx, rax
    rbx = v9673;

    // 0x141a71e75: xor rbx, r11
    rbx = v9833;

    // 0x141a71e7c: mov rcx, rbx
    rcx = v9844;

    // 0x141a71e83: mov r15, rbx
    r15 = v9844;

    // 0x141a71ed7: xor rax, r11
    rax = v9953;

    // 0x141a71ede: mov rcx, rax
    rcx = v9962;

    // 0x141a71eec: mov r12, rax
    r12 = v9962;

    // 0x141a71f1c: mov r10, qword ptr [rbp - 0x10]
    r10 = v8803;

    // 0x141a71f20: mov r15, r10
    r15 = v10041;

    // 0x141a71f2a: mov rcx, r15
    rcx = v10052;

    // 0x141a71f31: mov rsi, r15
    rsi = v10052;

    // 0x141a71f52: mov rbx, r10
    rbx = v10041;

    // 0x141a71f5c: mov rcx, rbx
    rcx = v10121;

    // 0x141a71f63: mov r15, rbx
    r15 = v10121;

    // 0x141a71f8e: mov r12, r10
    r12 = v10041;

    // 0x141a71f98: mov rcx, r12
    rcx = v10188;

    // 0x141a71f9f: mov rbx, r12
    rbx = v10188;

    // 0x141a71fbd: mov r12, r10
    r12 = v10041;

    // 0x141a71fc0: mov r8, r10
    r8 = v10041;

    // 0x141a71fca: mov rcx, r12
    rcx = v10248;

    // 0x141a71fd1: mov r13, r12
    r13 = v10248;

    // 0x141a72006: mov r10, qword ptr [rbp - 0xb0]
    r10 = v9155;

    // 0x141a72024: sub r11, rdx
    r11 = v10346;

    // 0x141a7203d: mov r15, r8
    r15 = v10239;

    // 0x141a72047: mov rcx, r15
    rcx = v10387;

    // 0x141a7204e: mov r12, r15
    r12 = v10387;

    // 0x141a72069: add r11, rdx
    r11 = v10320;

    // 0x141a7206c: sub r12, r11
    r12 = v10445;

    // 0x141a72080: add r13, r11
    r13 = v10452;

    // 0x141a7208d: mov r8, r9
    r8 = v8816;

    // 0x141a72090: xor r8, r11
    r8 = t272;

    // 0x141a72093: imul r8, r11
    r8 = t273;

    // 0x141a72097: mov rcx, r8
    rcx = v10501;

    // 0x141a7209a: shr rcx, 0x3c
    rcx = t274;

    // 0x141a7209e: mov rsi, r8
    rsi = v10501;

    // 0x141a720a1: shr rsi, 0x20
    rsi = t275;

    // 0x141a720a5: shr rsi, cl
    rsi = t276;

    // 0x141a720a8: xor rsi, r8
    rsi = t277;

    // 0x141a720b5: mov r15, r9
    r15 = v8816;

    // 0x141a720b8: xor r15, rbx
    r15 = t278;

    // 0x141a720bb: imul r15, rbx
    r15 = t279;

    // 0x141a720bf: mov rcx, r15
    rcx = v10548;

    // 0x141a720c2: shr rcx, 0x3c
    rcx = t280;

    // 0x141a720c6: mov r8, r15
    r8 = v10548;

    // 0x141a720c9: shr r8, 0x20
    r8 = t281;

    // 0x141a720cd: shr r8, cl
    r8 = t282;

    // 0x141a720d0: imul rsi, r11
    rsi = t283;

    // 0x141a720d4: xor r8, r15
    r8 = t284;

    // 0x141a720d7: imul r8, rbx
    r8 = t285;

    // 0x141a720db: xor rsi, r8
    rsi = t286;

    // 0x141a720e8: mov rbx, r9
    rbx = v8816;

    // 0x141a720eb: xor rbx, r11
    rbx = t287;

    // 0x141a720ee: imul rbx, r11
    rbx = t288;

    // 0x141a720f2: mov rcx, rbx
    rcx = v10610;

    // 0x141a720f5: shr rcx, 0x3c
    rcx = t289;

    // 0x141a720f9: mov r15, rbx
    r15 = v10610;

    // 0x141a720fc: shr r15, 0x20
    r15 = t290;

    // 0x141a72100: shr r15, cl
    r15 = t291;

    // 0x141a7210d: xor rcx, rsi
    rcx = t292;

    // 0x141a72110: xor r15, rbx
    r15 = t293;

    // 0x141a72113: imul r15, r11
    r15 = t294;

    // 0x141a72117: xor r15, r8
    r15 = t295;

    // 0x141a72124: xor r11, r15
    r11 = t296;

    // 0x141a72127: or r11, rcx
    r11 = t297;

    // 0x141a72134: mov rbx, r9
    rbx = v8816;

    // 0x141a72137: xor rbx, rsi
    rbx = t298;

    // 0x141a7213a: imul rbx, rsi
    rbx = t299;

    // 0x141a7213e: mov rcx, rbx
    rcx = v10693;

    // 0x141a72141: shr rcx, 0x3c
    rcx = t300;

    // 0x141a72145: mov r15, rbx
    r15 = v10693;

    // 0x141a72148: shr r15, 0x20
    r15 = t301;

    // 0x141a7214c: shr r15, cl
    r15 = t302;

    // 0x141a7214f: xor r15, rbx
    r15 = t303;

    // 0x141a72152: imul r15, rsi
    r15 = t304;

    // 0x141a72156: xor r15, r8
    r15 = t305;

    // 0x141a72163: xor rcx, r15
    rcx = t306;

    // 0x141a72166: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9206;

    // 0x141a7216f: mov r14, r10
    r14 = v10324;

    // 0x141a7217c: sub r15, r13
    r15 = v10762;

    // 0x141a7218c: or rcx, r11
    rcx = t307;

    // 0x141a72199: mov rax, qword ptr [rbp - 0x30]
    rax = v9127;

    // 0x141a721a8: sete bl
    rbx = t308;

    // 0x141a721b5: xor r9, r11
    r9 = t309;

    // 0x141a721b8: imul r9, r11
    r9 = t310;

    // 0x141a721bc: mov rcx, r9
    rcx = v10831;

    // 0x141a721bf: shr rcx, 0x3c
    rcx = t311;

    // 0x141a721c3: mov rax, r9
    rax = v10831;

    // 0x141a721c6: shr rax, 0x20
    rax = t312;

    // 0x141a721ca: shr rax, cl
    rax = t313;

    // 0x141a721d7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9652;

    // 0x141a721e1: mov r10, rbx
    r10 = v10875;

    // 0x141a721e8: xor rax, r9
    rax = t314;

    // 0x141a721eb: imul rax, r11
    rax = t315;

    // 0x141a721ef: xor rax, r8
    rax = t316;

    // 0x141a721f6: mov r8, rax
    r8 = v10906;

    // 0x141a721f9: sub r8, r13
    r8 = v10924;

    // 0x141a721fc: sub r8, r15
    r8 = v10926;

    // 0x141a72209: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8803;

    // 0x141a7220d: mov r11, rdx
    r11 = v10944;

    // 0x141a72217: mov rcx, r11
    rcx = v10955;

    // 0x141a7221e: mov rdi, r11
    rdi = v10955;

    // 0x141a72232: add rsi, r8
    rsi = t317;

    // 0x141a72246: mov r11, rdx
    r11 = v10944;

    // 0x141a72250: mov rcx, r11
    rcx = v11016;

    // 0x141a72257: mov r8, r11
    r8 = v11016;

    // 0x141a72275: mov r11, rdx
    r11 = v10944;

    // 0x141a7227f: mov rcx, r11
    rcx = v11074;

    // 0x141a72286: mov rbx, r11
    rbx = v11074;

    // 0x141a722c1: mov r11, rdx
    r11 = v10944;

    // 0x141a722cb: mov rcx, r11
    rcx = v11157;

    // 0x141a722d2: mov rbx, r11
    rbx = v11157;

    // 0x141a722f7: mov r11, qword ptr [rbp - 0x20]
    r11 = v9286;

    // 0x141a72305: add r12, r13
    r12 = v10482;

    // 0x141a72312: sub r8, r12
    r8 = v11238;

    // 0x141a72341: mov rax, rdx
    rax = v11292;

    // 0x141a72348: mov r11, rdx
    r11 = v11292;

    // 0x141a7235e: sub r11, r13
    r11 = v11334;

    // 0x141a72361: sub r11, r15
    r11 = v11341;

    // 0x141a72364: sub r11, rsi
    r11 = v11349;

    // 0x141a72367: sub r11, r8
    r11 = v11357;

    // 0x141a72377: add r12, qword ptr [rbp - 0xc8]
    r12 = v8764;

    // 0x141a7237e: add r12, r8
    r12 = v11383;

    // 0x141a72385: mov r8, r10
    r8 = v11276;

    // 0x141a72399: add r12, rcx
    r12 = t318;

    // 0x141a7239c: add r12, rax
    r12 = v11418;

    // 0x141a723ac: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9301;

    // 0x141a723bd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8777;

    // 0x141a723c1: imul rbx, rcx
    rbx = t319;

    // 0x141a723c5: sub rcx, rdx
    rcx = v11473;

    // 0x141a723c8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10081;

    // 0x141a723cc: mov rax, rsi
    rax = v11487;

    // 0x141a723d3: add rdx, rax
    rdx = v11491;

    // 0x141a723dd: sub rbx, rdx
    rbx = v11475;

    // 0x141a723e0: mov r9, qword ptr [rbp - 0xb8]
    r9 = v10328;

    // 0x141a723ef: add rax, rbx
    rax = v11524;

    // 0x141a723f2: sub rcx, rax
    rcx = v11479;

    // 0x141a72407: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10416;

    // 0x141a7240b: mov rdi, rdx
    rdi = v11572;

    // 0x141a7240e: or rdi, r9
    rdi = v11522;

    // 0x141a72411: mov r12, rdi
    r12 = v11576;

    // 0x141a72414: mov r11, qword ptr [rbp - 0x38]
    r11 = v10772;

    // 0x141a72418: or r12, r11
    r12 = v11585;

    // 0x141a7241b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11248;

    // 0x141a7241f: or rcx, qword ptr [rbp - 0x48]
    rcx = v10875;

    // 0x141a7242d: add r13, rbx
    r13 = v11603;

    // 0x141a7243b: sub rbx, r13
    rbx = v11568;

    // 0x141a72448: lea r13, [rbx + r10]
    r13 = v11636;

    // 0x141a72457: sub rbx, r13
    rbx = v11628;

    // 0x141a72464: add rdx, rbx
    rdx = v11663;

    // 0x141a72472: sub rbx, rdx
    rbx = v11655;

    // 0x141a72483: add rdx, rbx
    rdx = v11707;

    // 0x141a72491: or rcx, r8
    rcx = v11403;

    // 0x141a72494: or rcx, r12
    rcx = v11587;

    // 0x141a72497: mov rdx, rcx
    rdx = v11739;

    // 0x141a7249a: or r12, rsi
    r12 = v11487;

    // 0x141a724b4: mov rcx, qword ptr [rbp - 8]
    rcx = v8923;

    // 0x141a724d4: or rdx, rsi
    rdx = v11487;

    // 0x141a724de: or rdi, rsi
    rdi = v11487;

    // 0x141a7250b: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8790;

    // 0x141a7250f: imul rdx, rbx
    rdx = t320;

    // 0x141a7251d: imul r11, rbx
    r11 = t321;

    // 0x141a72521: mov r10, qword ptr [rbp - 0x90]
    r10 = v8949;

    // 0x141a72528: sub rbx, r10
    rbx = t322;

    // 0x141a7252f: add r10, rsi
    r10 = v11880;

    // 0x141a72532: sub rdx, r10
    rdx = t323;

    // 0x141a72540: mov r14, r9
    r14 = v11522;

    // 0x141a72543: add rsi, rdx
    rsi = v11921;

    // 0x141a72546: sub rbx, rsi
    rbx = v11882;

    // 0x141a72549: mov r9, qword ptr [rbp - 0x40]
    r9 = v9301;

    // 0x141a7254d: mov rsi, r9
    rsi = v11943;

    // 0x141a72564: mov rdi, r9
    rdi = v11943;

    // 0x141a72578: or rdi, rsi
    rdi = v11992;

    // 0x141a7257b: mov r9, rdi
    r9 = v11999;

    // 0x141a7257e: add rax, rcx
    rax = v11757;

    // 0x141a7258b: add rcx, r13
    rcx = v12032;

    // 0x141a7258e: mov rsi, qword ptr [rbp - 8]
    rsi = v11772;

    // 0x141a72592: sub rsi, rcx
    rsi = v12044;

    // 0x141a72599: add r13, rax
    r13 = v12008;

    // 0x141a725a6: mov rax, qword ptr [rbp - 0x70]
    rax = v9909;

    // 0x141a725b1: add rcx, rax
    rcx = v12075;

    // 0x141a725b8: mov rax, qword ptr [rbp - 0x68]
    rax = v10906;

    // 0x141a725bc: sub rax, rcx
    rax = t324;

    // 0x141a725c9: add rcx, rax
    rcx = t325;

    // 0x141a725cc: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10416;

    // 0x141a725d0: mov rax, rdi
    rax = v12128;

    // 0x141a725d3: or rax, qword ptr [rbp - 0x38]
    rax = v10772;

    // 0x141a725df: sub r11, r10
    r11 = t326;

    // 0x141a725e2: sub r11, rdx
    r11 = v12154;

    // 0x141a725e5: sub r11, rax
    r11 = v12162;

    // 0x141a725e8: mov r14, qword ptr [rbp - 0x48]
    r14 = v10875;

    // 0x141a72601: mov r8, qword ptr [rbp - 0x88]
    r8 = v8910;

    // 0x141a72608: imul r11, r8
    r11 = t327;

    // 0x141a72610: sub r8, r9
    r8 = v12197;

    // 0x141a7261b: sub r11, r9
    r11 = v12199;

    // 0x141a7261e: sub r11, r12
    r11 = v12237;

    // 0x141a72631: sub r15, rax
    r15 = v11791;

    // 0x141a7263e: mov rax, qword ptr [rbp - 0x78]
    rax = v9592;

    // 0x141a7264d: mov rax, qword ptr [rbp - 0x38]
    rax = v10772;

    // 0x141a7265f: sub rsi, r9
    rsi = v12325;

    // 0x141a72671: or r14, rax
    r14 = v12300;

    // 0x141a72674: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8962;

    // 0x141a7267b: mov rax, qword ptr [rbp - 0x108]
    rax = v11495;

    // 0x141a72682: sub rcx, rax
    rcx = v12367;

    // 0x141a72685: mov r10, qword ptr [rbp - 0x28]
    r10 = v11524;

    // 0x141a72689: sub rcx, r10
    rcx = v12371;

    // 0x141a7268c: add r10, rax
    r10 = v12369;

    // 0x141a7268f: mov r9, qword ptr [rbp - 0x10]
    r9 = v11547;

    // 0x141a72693: mov rax, r9
    rax = v12397;

    // 0x141a7269a: sub rcx, rax
    rcx = v12381;

    // 0x141a7269d: sub r9, rax
    r9 = v12397;

    // 0x141a726a0: add r10, rax
    r10 = v12401;

    // 0x141a726a7: sub r9, rcx
    r9 = v12413;

    // 0x141a726ae: add r10, rcx
    r10 = v12429;

    // 0x141a726b5: mov rax, qword ptr [rbp - 0x98]
    rax = v8988;

    // 0x141a726bc: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10807;

    // 0x141a726c3: sub rax, rcx
    rax = v12471;

    // 0x141a726cd: mov r9, qword ptr [rbp - 0x18]
    r9 = v11823;

    // 0x141a726d9: mov rax, qword ptr [rbp - 0xa0]
    rax = v8936;

    // 0x141a726e4: sub rax, rcx
    rax = v12511;

    // 0x141a726e7: sub rax, r9
    rax = v12524;

    // 0x141a726f5: or r14, rdi
    r14 = v12128;

    // 0x141a726f8: mov r12, qword ptr [rbp - 0xb8]
    r12 = v10328;

    // 0x141a726ff: mov r9, qword ptr [rbp - 0x128]
    r9 = v8975;

    // 0x141a7271c: imul rax, r9
    rax = t328;

    // 0x141a7272e: add rax, rcx
    rax = v12585;

    // 0x141a72735: imul rdi, r9
    rdi = t329;

    // 0x141a72739: add rdi, rcx
    rdi = v12607;

    // 0x141a72746: imul rax, r9
    rax = t330;

    // 0x141a7274e: mov rax, qword ptr [rbp - 0xb0]
    rax = v9155;

    // 0x141a72759: and r9, 0xffffffffffffff00
    r9 = t331;

    // 0x141a72763: or rax, r9
    rax = t332;

    // 0x141a72770: imul r10, rax
    r10 = t333;

    // 0x141a72774: add r10, rdi
    r10 = t334;

    // 0x141a72777: add rax, rdi
    rax = t335;

    // 0x141a7277a: mov r12, qword ptr [rbp - 0x20]
    r12 = v11688;

    // 0x141a7277e: sub r12, qword ptr [rbp - 0xa8]
    r12 = v12691;

    // 0x141a7278f: add r12, rdi
    r12 = v12701;

    // 0x141a72792: sub r10, r14
    r10 = v12675;

    // 0x141a72795: mov r9, qword ptr [rbp - 0x30]
    r9 = v11248;

    // 0x141a7279d: sub rax, r14
    rax = v12683;

    // 0x141a727a0: sub rax, r10
    rax = v12725;

    // 0x141a727a3: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v11276;

    // 0x141a727b6: or rdi, r9
    rdi = v12719;

    // 0x141a727b9: mov r9, qword ptr [rbp - 0x10]
    r9 = v12433;

    // 0x141a727c1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12452;

    // 0x141a727c5: add rcx, r9
    rcx = v12771;

    // 0x141a727c8: mov r9, qword ptr [rbp - 0x110]
    r9 = v8505;

    // 0x141a727cf: mov r12, qword ptr [rbp - 0x50]
    r12 = v11426;

    // 0x141a727da: add rdx, qword ptr [rbp - 0x90]
    rdx = v11894;

    // 0x141a727e1: mov r12, qword ptr [rbp - 0x68]
    r12 = v12139;

    // 0x141a727e5: sub rbx, r12
    rbx = v11935;

    // 0x141a727e8: add rdx, r12
    rdx = v12811;

    // 0x141a727eb: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v12180;

    // 0x141a727f2: sub rbx, rcx
    rbx = v12821;

    // 0x141a727f5: add rdx, rcx
    rdx = v12829;

    // 0x141a727fc: add rdx, rbx
    rdx = v12847;

    // 0x141a72803: mov rbx, qword ptr [rbp - 0x60]
    rbx = v12222;

    // 0x141a72807: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12006;

    // 0x141a7280b: add rdx, rbx
    rdx = v12878;

    // 0x141a7280e: sub r8, rbx
    r8 = v12214;

    // 0x141a72811: add rdx, r11
    rdx = v12253;

    // 0x141a72814: sub r8, r11
    r8 = v12890;

    // 0x141a7281b: add r8, rdx
    r8 = v12898;

    // 0x141a72829: add r13, qword ptr [rbp - 0x70]
    r13 = v12065;

    // 0x141a7282d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v12302;

    // 0x141a72831: sub r15, rdx
    r15 = v12937;

    // 0x141a72834: add r13, rdx
    r13 = v12945;

    // 0x141a72837: sub r15, rsi
    r15 = v12955;

    // 0x141a7283a: add r13, rsi
    r13 = v12963;

    // 0x141a7284e: add rdx, r15
    rdx = v12989;

    // 0x141a72858: mov rdx, qword ptr [rbp - 0x130]
    rdx = v9001;

    // 0x141a7285f: mov r8, qword ptr [rbp - 0x38]
    r8 = v12511;

    // 0x141a72863: sub r8, rdx
    r8 = v13022;

    // 0x141a72866: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v11805;

    // 0x141a72871: add rsi, rdx
    rsi = v13020;

    // 0x141a7288a: add rdx, qword ptr [rbp - 0x48]
    rdx = v12621;

    // 0x141a7288e: add rdx, r14
    rdx = v13063;

    // 0x141a72891: add rdx, r10
    rdx = v13071;

    // 0x141a72894: add rax, rdx
    rax = v13079;

    // 0x141a7289e: mov rax, qword ptr [rbp - 0xc0]
    rax = v10807;

    // 0x141a728a5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12496;

    // 0x141a728a9: add rax, rdx
    rax = v13108;

    // 0x141a728ac: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12475;

    // 0x141a728b3: sub rcx, rdx
    rcx = v13118;

    // 0x141a728b6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v12540;

    // 0x141a728bd: add rax, rdx
    rax = v13128;

    // 0x141a728c0: sub rcx, rdx
    rcx = v13120;

    // 0x141a728c7: add rcx, rax
    rcx = v13130;

    // 0x141a728d1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v12345;

    // 0x141a728d8: add rcx, qword ptr [rbp - 0x80]
    rcx = v12089;

    // 0x141a728ee: add rcx, qword ptr [rbp - 0xc8]
    rcx = t336;

    // 0x141a728f5: mov rdx, rcx
    rdx = v13193;

    // 0x141a72902: add rcx, rdx
    rcx = t337;

    // 0x141a72905: add rcx, rax
    rcx = v13205;

    // 0x141a7290f: mov rax, qword ptr [rbp - 0xe8]
    rax = v11851;

    // 0x141a72916: add rax, qword ptr [rbp - 0x118]
    rax = v8908;

    // 0x141a7291d: add rax, qword ptr [rbp - 0x100]
    rax = v13234;

    // 0x141a72924: add rax, qword ptr [rbp - 0xf8]
    rax = v13242;

    // 0x141a7292b: add rax, qword ptr [rbp - 0xf0]
    rax = v13250;

    // 0x141a72932: add rax, qword ptr [rbp - 0xa8]
    rax = v13258;

    // 0x141a72939: add rax, qword ptr [rbp - 0x20]
    rax = v13266;

    // 0x141a7293d: mov rcx, rax
    rcx = v13274;

    // 0x141a7294d: add rax, qword ptr [rbp - 0x50]
    rax = t338;

    // 0x141a72951: mov r12, r9
    r12 = v12785;

    // 0x141a7295b: pop rbp
    rbp = v8737;

    // 0x14042122b: mov rsp, r12
    rsp = v13302;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12777;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12859;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7648;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8135;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7911;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12918;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13001;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13038;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8279;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8322;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8377;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8412;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13087;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13150;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13336;

    // 0x14014ff7b: mov rax, rcx
    rax = v13330;

    // 0x14014ff88: mov r10, rsi
    r10 = v13464;

    // 0x14014ff8b: imul r10, r8
    r10 = t339;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13472;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t340;

    // 0x14014ff96: mov rcx, r10
    rcx = v13472;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t341;

    // 0x14014ff9d: shr rbx, cl
    rbx = t342;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13386;

    // 0x14014ffa3: xor rbx, r10
    rbx = t343;

    // 0x14014ffa6: imul rbx, r8
    rbx = t344;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t345;

    // 0x14014ffb1: or rax, r9
    rax = v13360;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t346;

    // 0x14014ffc9: neg rcx
    rcx = t347;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t348;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t349;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t350;

    // 0x14014fff8: imul rdx, rbx
    rdx = t351;

    // 0x140150003: sub r9, rdx
    r9 = t352;

    // 0x140150006: mov rdx, rax
    rdx = v13528;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t353;
    *(uint8_t*)0x7fff001fee4e = t354;
    *(uint8_t*)0x7fff001fee4d = t355;
    *(uint8_t*)0x7fff001fee4c = t356;
    *(uint8_t*)0x7fff001fee4b = t357;
    *(uint8_t*)0x7fff001fee4a = t358;
    *(uint8_t*)0x7fff001fee49 = t359;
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
    *(uint8_t*)0x7fff001fee77 = t360;
    *(uint8_t*)0x7fff001fee76 = t361;
    *(uint8_t*)0x7fff001fee75 = t362;
    *(uint8_t*)0x7fff001fee74 = t363;
    *(uint8_t*)0x7fff001fee73 = t364;
    *(uint8_t*)0x7fff001fee72 = t365;
    *(uint8_t*)0x7fff001fee71 = t366;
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
    *(uint8_t*)0x7fff001fee97 = t367;
    *(uint8_t*)0x7fff001fee96 = t368;
    *(uint8_t*)0x7fff001fee95 = t369;
    *(uint8_t*)0x7fff001fee94 = t370;
    *(uint8_t*)0x7fff001fee93 = t371;
    *(uint8_t*)0x7fff001fee92 = t372;
    *(uint8_t*)0x7fff001fee91 = t373;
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
    *(uint8_t*)0x7fff001feecf = t374;
    *(uint8_t*)0x7fff001feece = t375;
    *(uint8_t*)0x7fff001feecd = t376;
    *(uint8_t*)0x7fff001feecc = t377;
    *(uint8_t*)0x7fff001feecb = t378;
    *(uint8_t*)0x7fff001feeca = t379;
    *(uint8_t*)0x7fff001feec9 = t380;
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
    *(uint8_t*)0x7fff001fee27 = t381;
    *(uint8_t*)0x7fff001fee26 = t382;
    *(uint8_t*)0x7fff001fee25 = t383;
    *(uint8_t*)0x7fff001fee24 = t384;
    *(uint8_t*)0x7fff001fee23 = t385;
    *(uint8_t*)0x7fff001fee22 = t386;
    *(uint8_t*)0x7fff001fee21 = t387;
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
    *(uint8_t*)0x7fff001fef2f = t388;
    *(uint8_t*)0x7fff001fef2e = t389;
    *(uint8_t*)0x7fff001fef2d = t390;
    *(uint8_t*)0x7fff001fef2c = t391;
    *(uint8_t*)0x7fff001fef2b = t392;
    *(uint8_t*)0x7fff001fef2a = t393;
    *(uint8_t*)0x7fff001fef29 = t394;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t395;
    *(uint8_t*)0x7fff001fef3e = t396;
    *(uint8_t*)0x7fff001fef3d = t397;
    *(uint8_t*)0x7fff001fef3c = t398;
    *(uint8_t*)0x7fff001fef3b = t399;
    *(uint8_t*)0x7fff001fef3a = t400;
    *(uint8_t*)0x7fff001fef39 = t401;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t402;
    *(uint8_t*)0x7fff001fef46 = t403;
    *(uint8_t*)0x7fff001fef45 = t404;
    *(uint8_t*)0x7fff001fef44 = t405;
    *(uint8_t*)0x7fff001fef43 = t406;
    *(uint8_t*)0x7fff001fef42 = t407;
    *(uint8_t*)0x7fff001fef41 = t408;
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
    *(uint8_t*)0x7fff001fef67 = t409;
    *(uint8_t*)0x7fff001fef66 = t410;
    *(uint8_t*)0x7fff001fef65 = t411;
    *(uint8_t*)0x7fff001fef64 = t412;
    *(uint8_t*)0x7fff001fef63 = t413;
    *(uint8_t*)0x7fff001fef62 = t414;
    *(uint8_t*)0x7fff001fef61 = t415;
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
    *(uint8_t*)0x7fff001fef97 = t416;
    *(uint8_t*)0x7fff001fef96 = t417;
    *(uint8_t*)0x7fff001fef95 = t418;
    *(uint8_t*)0x7fff001fef94 = t419;
    *(uint8_t*)0x7fff001fef93 = t420;
    *(uint8_t*)0x7fff001fef92 = t421;
    *(uint8_t*)0x7fff001fef91 = t422;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t423;
    *(uint8_t*)0x7fff001fef9e = t424;
    *(uint8_t*)0x7fff001fef9d = t425;
    *(uint8_t*)0x7fff001fef9c = t426;
    *(uint8_t*)0x7fff001fef9b = t427;
    *(uint8_t*)0x7fff001fef9a = t428;
    *(uint8_t*)0x7fff001fef99 = t429;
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
    *(uint8_t*)0x7fff001fefb7 = t430;
    *(uint8_t*)0x7fff001fefb6 = t431;
    *(uint8_t*)0x7fff001fefb5 = t432;
    *(uint8_t*)0x7fff001fefb4 = t433;
    *(uint8_t*)0x7fff001fefb3 = t434;
    *(uint8_t*)0x7fff001fefb2 = t435;
    *(uint8_t*)0x7fff001fefb1 = t436;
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

    // 0x14045f89d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427f3c51: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427f3c62: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a18098: push rbp
    *(uint8_t*)0x7fff001fee37 = t409;
    *(uint8_t*)0x7fff001fee36 = t410;
    *(uint8_t*)0x7fff001fee35 = t411;
    *(uint8_t*)0x7fff001fee34 = t412;
    *(uint8_t*)0x7fff001fee33 = t413;
    *(uint8_t*)0x7fff001fee32 = t414;
    *(uint8_t*)0x7fff001fee31 = t415;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a180b0: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x140a180be: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t437;
    *(uint8_t*)0x7fff001fedde = t438;
    *(uint8_t*)0x7fff001feddd = t439;
    *(uint8_t*)0x7fff001feddc = t440;
    *(uint8_t*)0x7fff001feddb = t441;
    *(uint8_t*)0x7fff001fedda = t442;
    *(uint8_t*)0x7fff001fedd9 = t443;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x140a1813b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2961;

    // 0x140a1814c: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v2885;

    // 0x140a18178: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2923;

    // 0x140a181d6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a181ef: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3173;

    // 0x140a181f7: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t444;
    *(uint8_t*)0x7fff001fede6 = t445;
    *(uint8_t*)0x7fff001fede5 = t446;
    *(uint8_t*)0x7fff001fede4 = t447;
    *(uint8_t*)0x7fff001fede3 = t448;
    *(uint8_t*)0x7fff001fede2 = t449;
    *(uint8_t*)0x7fff001fede1 = t450;
    *(uint64_t*)0x7fff001fede0 = v3191;

    // 0x140a18207: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb6a8611b6fa8fdec;

    // 0x140a1821c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5942c89744e681a;

    // 0x140a18222: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3244;

    // 0x140a18233: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5942c89744e6819;

    // 0x140a1823a: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3274;

    // 0x140a18241: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3287;

    // 0x140a18256: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3323;

    // 0x140a18266: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4e7b8ba9b683e396;

    // 0x140a1826c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3355;

    // 0x140a182f0: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t451;
    *(uint8_t*)0x7fff001fedb6 = t452;
    *(uint8_t*)0x7fff001fedb5 = t453;
    *(uint8_t*)0x7fff001fedb4 = t454;
    *(uint8_t*)0x7fff001fedb3 = t455;
    *(uint8_t*)0x7fff001fedb2 = t456;
    *(uint8_t*)0x7fff001fedb1 = t457;
    *(uint64_t*)0x7fff001fedb0 = v3374;

    // 0x140a18316: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t458;
    *(uint8_t*)0x7fff001fedbe = t459;
    *(uint8_t*)0x7fff001fedbd = t460;
    *(uint8_t*)0x7fff001fedbc = t461;
    *(uint8_t*)0x7fff001fedbb = t462;
    *(uint8_t*)0x7fff001fedba = t463;
    *(uint8_t*)0x7fff001fedb9 = t464;
    *(uint64_t*)0x7fff001fedb8 = v3461;

    // 0x140a1832d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3225;

    // 0x140a18334: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v3594;

    // 0x140a1837e: cmp r15, r10
    *(bytes<0>*)<sym> = t465;

    // 0x140a18391: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v3704;

    // 0x140a18414: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t466;
    *(uint8_t*)0x7fff001fed1e = t467;
    *(uint8_t*)0x7fff001fed1d = t468;
    *(uint8_t*)0x7fff001fed1c = t469;
    *(uint8_t*)0x7fff001fed1b = t470;
    *(uint8_t*)0x7fff001fed1a = t471;
    *(uint8_t*)0x7fff001fed19 = t472;
    *(uint64_t*)0x7fff001fed18 = v3722;

    // 0x140a18443: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t473;
    *(uint8_t*)0x7fff001fed26 = t474;
    *(uint8_t*)0x7fff001fed25 = t475;
    *(uint8_t*)0x7fff001fed24 = t476;
    *(uint8_t*)0x7fff001fed23 = t477;
    *(uint8_t*)0x7fff001fed22 = t478;
    *(uint8_t*)0x7fff001fed21 = t479;
    *(uint64_t*)0x7fff001fed20 = v3833;

    // 0x140a184ad: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v4038;

    // 0x140a184b7: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4056;

    // 0x140a184c1: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v4069;

    // 0x140a184d2: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4101;

    // 0x140a18508: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t480;
    *(uint8_t*)0x7fff001fecbe = t481;
    *(uint8_t*)0x7fff001fecbd = t482;
    *(uint8_t*)0x7fff001fecbc = t483;
    *(uint8_t*)0x7fff001fecbb = t484;
    *(uint8_t*)0x7fff001fecba = t485;
    *(uint8_t*)0x7fff001fecb9 = t486;
    *(uint64_t*)0x7fff001fecb8 = v4158;

    // 0x140a18531: cmp r10, rsi
    *(bytes<0>*)<sym> = t487;

    // 0x140a1853c: adc eax, 0
    *(bytes<0>*)<sym> = t488;

    // 0x140a18542: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v4156;

    // 0x140a1854c: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v4238;

    // 0x140a18557: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t489;
    *(uint8_t*)0x7fff001fecf6 = t490;
    *(uint8_t*)0x7fff001fecf5 = t491;
    *(uint8_t*)0x7fff001fecf4 = t492;
    *(uint8_t*)0x7fff001fecf3 = t493;
    *(uint8_t*)0x7fff001fecf2 = t494;
    *(uint8_t*)0x7fff001fecf1 = t495;
    *(uint64_t*)0x7fff001fecf0 = v4251;

    // 0x140a18562: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v4264;

    // 0x140a18570: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t496;
    *(uint8_t*)0x7fff001fece6 = t497;
    *(uint8_t*)0x7fff001fece5 = t498;
    *(uint8_t*)0x7fff001fece4 = t499;
    *(uint8_t*)0x7fff001fece3 = t500;
    *(uint8_t*)0x7fff001fece2 = t501;
    *(uint8_t*)0x7fff001fece1 = t502;
    *(uint64_t*)0x7fff001fece0 = v4277;

    // 0x140a18585: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4292;

    // 0x140a18590: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t503;
    *(uint8_t*)0x7fff001fecde = t504;
    *(uint8_t*)0x7fff001fecdd = t505;
    *(uint8_t*)0x7fff001fecdc = t506;
    *(uint8_t*)0x7fff001fecdb = t507;
    *(uint8_t*)0x7fff001fecda = t508;
    *(uint8_t*)0x7fff001fecd9 = t509;
    *(uint64_t*)0x7fff001fecd8 = v4305;

    // 0x140a1859e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t510;
    *(uint8_t*)0x7fff001fed5e = t511;
    *(uint8_t*)0x7fff001fed5d = t512;
    *(uint8_t*)0x7fff001fed5c = t513;
    *(uint8_t*)0x7fff001fed5b = t514;
    *(uint8_t*)0x7fff001fed5a = t515;
    *(uint8_t*)0x7fff001fed59 = t516;
    *(uint64_t*)0x7fff001fed58 = v4318;

    // 0x140a185ac: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t517;
    *(uint8_t*)0x7fff001fecd6 = t518;
    *(uint8_t*)0x7fff001fecd5 = t519;
    *(uint8_t*)0x7fff001fecd4 = t520;
    *(uint8_t*)0x7fff001fecd3 = t521;
    *(uint8_t*)0x7fff001fecd2 = t522;
    *(uint8_t*)0x7fff001fecd1 = t523;
    *(uint64_t*)0x7fff001fecd0 = v4331;

    // 0x140a185ba: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4344;

    // 0x140a185c8: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t524;
    *(uint8_t*)0x7fff001fed6e = t525;
    *(uint8_t*)0x7fff001fed6d = t526;
    *(uint8_t*)0x7fff001fed6c = t527;
    *(uint8_t*)0x7fff001fed6b = t528;
    *(uint8_t*)0x7fff001fed6a = t529;
    *(uint8_t*)0x7fff001fed69 = t530;
    *(uint64_t*)0x7fff001fed68 = v4357;

    // 0x140a185d6: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4370;

    // 0x140a185e4: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t531;
    *(uint8_t*)0x7fff001fee0e = t532;
    *(uint8_t*)0x7fff001fee0d = t533;
    *(uint8_t*)0x7fff001fee0c = t534;
    *(uint8_t*)0x7fff001fee0b = t535;
    *(uint8_t*)0x7fff001fee0a = t536;
    *(uint8_t*)0x7fff001fee09 = t537;
    *(uint64_t*)0x7fff001fee08 = v4383;

    // 0x140a185f0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4398;

    // 0x140a18634: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4290;

    // 0x140a18689: cmp r10, r11
    *(bytes<0>*)<sym> = 0xfffffffffffffc01;

    // 0x140a1869a: cmp r11, r10
    *(bytes<0>*)<sym> = v4584;

    // 0x140a186a5: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v4649;

    // 0x140a186ca: mov qword ptr [rsi + rdx], r10
    *(uint64_t*)0x7fff001fecb0 = v4678;

    // 0x140a18721: cmp rsi, r9
    *(bytes<0>*)<sym> = 0xffffffffe0000001;

    // 0x140a18732: cmp r9, rsi
    *(bytes<0>*)<sym> = v4784;

    // 0x140a1874d: mov qword ptr [rcx + rdx], rsi
    *(uint64_t*)0x7fff001fecb0 = v4863;

    // 0x140a18799: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v4973;

    // 0x140a187a7: mov qword ptr [rcx + rdx], r14
    *(uint64_t*)0x7fff001fecb0 = v4973;

    // 0x140a187e7: cmp r13, r9
    *(bytes<0>*)<sym> = 0x4e7b8ba9b683e395;

    // 0x140a1882f: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v5142;

    // 0x140a18843: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v5162;

    // 0x140a18851: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t538;
    *(uint8_t*)0x7fff001fed16 = t539;
    *(uint8_t*)0x7fff001fed15 = t540;
    *(uint8_t*)0x7fff001fed14 = t541;
    *(uint8_t*)0x7fff001fed13 = t542;
    *(uint8_t*)0x7fff001fed12 = t543;
    *(uint8_t*)0x7fff001fed11 = t544;
    *(uint64_t*)0x7fff001fed10 = v5181;

    // 0x140a18886: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fecb7 = t545;
    *(uint8_t*)0x7fff001fecb6 = t546;
    *(uint8_t*)0x7fff001fecb5 = t547;
    *(uint8_t*)0x7fff001fecb4 = t548;
    *(uint8_t*)0x7fff001fecb3 = t549;
    *(uint8_t*)0x7fff001fecb2 = t550;
    *(uint8_t*)0x7fff001fecb1 = t551;
    *(uint64_t*)0x7fff001fecb0 = v5230;

    // 0x140a18932: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v3165;

    // 0x140a1897f: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v5520;

    // 0x140a189fd: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a18a05: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a18a2c: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v5564;

    // 0x140a18a3a: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a18a48: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a18a57: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a18a64: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a18a75: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t552;
    *(uint8_t*)0x7fff001fedf6 = t553;
    *(uint8_t*)0x7fff001fedf5 = t554;
    *(uint8_t*)0x7fff001fedf4 = t555;
    *(uint8_t*)0x7fff001fedf3 = t556;
    *(uint8_t*)0x7fff001fedf2 = t557;
    *(uint8_t*)0x7fff001fedf1 = t558;
    *(uint64_t*)0x7fff001fedf0 = v5854;

    // 0x140a18aaa: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5922;

    // 0x140a18b0d: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0xa;
    *(uint8_t*)0x7fff001fecb1 = 0x50;
    *(uint64_t*)0x7fff001fecb0 = v6029;

    // 0x140a18c3c: cmp r9, rcx
    *(bytes<0>*)<sym> = t559;

    // 0x140a18c43: and r8d, eax
    *(bytes<0>*)<sym> = t560;

    // 0x140a18cb9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t561;
    *(uint8_t*)0x7fff001fed3e = t562;
    *(uint8_t*)0x7fff001fed3d = t563;
    *(uint8_t*)0x7fff001fed3c = t564;
    *(uint8_t*)0x7fff001fed3b = t565;
    *(uint8_t*)0x7fff001fed3a = t566;
    *(uint8_t*)0x7fff001fed39 = t567;
    *(uint64_t*)0x7fff001fed38 = v6525;

    // 0x140a18d04: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6621;

    // 0x140a18d56: and eax, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x140a18d5c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t569;
    *(uint8_t*)0x7fff001fee1e = t570;
    *(uint8_t*)0x7fff001fee1d = t571;
    *(uint8_t*)0x7fff001fee1c = t572;
    *(uint8_t*)0x7fff001fee1b = t573;
    *(uint8_t*)0x7fff001fee1a = t574;
    *(uint8_t*)0x7fff001fee19 = t575;
    *(uint64_t*)0x7fff001fee18 = v6722;

    // 0x140a18d90: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v6784;

    // 0x140a18da2: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v6813;

    // 0x140a18dcc: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t576;
    *(uint8_t*)0x7fff001fedc6 = t577;
    *(uint8_t*)0x7fff001fedc5 = t578;
    *(uint8_t*)0x7fff001fedc4 = t579;
    *(uint8_t*)0x7fff001fedc3 = t580;
    *(uint8_t*)0x7fff001fedc2 = t581;
    *(uint8_t*)0x7fff001fedc1 = t582;
    *(uint64_t*)0x7fff001fedc0 = v6855;

    // 0x140a18e9f: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t583;
    *(uint8_t*)0x7fff001fedae = t584;
    *(uint8_t*)0x7fff001fedad = t585;
    *(uint8_t*)0x7fff001fedac = t586;
    *(uint8_t*)0x7fff001fedab = t587;
    *(uint8_t*)0x7fff001fedaa = t588;
    *(uint8_t*)0x7fff001feda9 = t589;
    *(uint64_t*)0x7fff001feda8 = v7085;

    // 0x140a18eee: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t590;
    *(uint8_t*)0x7fff001fee06 = t591;
    *(uint8_t*)0x7fff001fee05 = t592;
    *(uint8_t*)0x7fff001fee04 = t593;
    *(uint8_t*)0x7fff001fee03 = t594;
    *(uint8_t*)0x7fff001fee02 = t595;
    *(uint8_t*)0x7fff001fee01 = t596;
    *(uint64_t*)0x7fff001fee00 = v7197;

    // 0x140a18f0f: and ebx, eax
    *(bytes<0>*)<sym> = t597;

    // 0x140a18f64: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t598;
    *(uint8_t*)0x7fff001fedb6 = t599;
    *(uint8_t*)0x7fff001fedb5 = t600;
    *(uint8_t*)0x7fff001fedb4 = t601;
    *(uint8_t*)0x7fff001fedb3 = t602;
    *(uint8_t*)0x7fff001fedb2 = t603;
    *(uint8_t*)0x7fff001fedb1 = t604;
    *(uint64_t*)0x7fff001fedb0 = v7307;

    // 0x140a18f83: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v7342;

    // 0x140a18f8a: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t605;
    *(uint8_t*)0x7fff001fee1e = t606;
    *(uint8_t*)0x7fff001fee1d = t607;
    *(uint8_t*)0x7fff001fee1c = t608;
    *(uint8_t*)0x7fff001fee1b = t609;
    *(uint8_t*)0x7fff001fee1a = t610;
    *(uint8_t*)0x7fff001fee19 = t611;
    *(uint64_t*)0x7fff001fee18 = v7357;

    // 0x140a18f9f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7386;

    // 0x140a18fa6: or ebx, eax
    *(bytes<0>*)<sym> = t612;

    // 0x140a19010: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t613;
    *(uint8_t*)0x7fff001fee46 = t614;
    *(uint8_t*)0x7fff001fee45 = t615;
    *(uint8_t*)0x7fff001fee44 = t616;
    *(uint8_t*)0x7fff001fee43 = t617;
    *(uint8_t*)0x7fff001fee42 = t618;
    *(uint8_t*)0x7fff001fee41 = t619;
    *(uint64_t*)0x7fff001fee40 = v7533;

    // 0x140a19014: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t620;
    *(uint8_t*)0x7fff001fee4e = t621;
    *(uint8_t*)0x7fff001fee4d = t622;
    *(uint8_t*)0x7fff001fee4c = t623;
    *(uint8_t*)0x7fff001fee4b = t624;
    *(uint8_t*)0x7fff001fee4a = t625;
    *(uint8_t*)0x7fff001fee49 = t626;
    *(uint64_t*)0x7fff001fee48 = v7523;

    // 0x140a1903f: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t627;
    *(uint8_t*)0x7fff001fed8e = t628;
    *(uint8_t*)0x7fff001fed8d = t629;
    *(uint8_t*)0x7fff001fed8c = t630;
    *(uint8_t*)0x7fff001fed8b = t631;
    *(uint8_t*)0x7fff001fed8a = t632;
    *(uint8_t*)0x7fff001fed89 = t633;
    *(uint64_t*)0x7fff001fed88 = v7595;

    // 0x140a1904d: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t634;
    *(uint8_t*)0x7fff001fee76 = t635;
    *(uint8_t*)0x7fff001fee75 = t636;
    *(uint8_t*)0x7fff001fee74 = t637;
    *(uint8_t*)0x7fff001fee73 = t638;
    *(uint8_t*)0x7fff001fee72 = t639;
    *(uint8_t*)0x7fff001fee71 = t640;
    *(uint64_t*)0x7fff001fee70 = v7617;

    // 0x140a1906d: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7648;

    // 0x140a190b7: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7728;

    // 0x140a190bf: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v7747;

    // 0x140a19108: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7823;

    // 0x140a19119: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7843;

    // 0x140a19196: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t641;
    *(uint8_t*)0x7fff001fee0e = t642;
    *(uint8_t*)0x7fff001fee0d = t643;
    *(uint8_t*)0x7fff001fee0c = t644;
    *(uint8_t*)0x7fff001fee0b = t645;
    *(uint8_t*)0x7fff001fee0a = t646;
    *(uint8_t*)0x7fff001fee09 = t647;
    *(uint64_t*)0x7fff001fee08 = v8011;

    // 0x140a191a1: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t648;
    *(uint8_t*)0x7fff001fed86 = t649;
    *(uint8_t*)0x7fff001fed85 = t650;
    *(uint8_t*)0x7fff001fed84 = t651;
    *(uint8_t*)0x7fff001fed83 = t652;
    *(uint8_t*)0x7fff001fed82 = t653;
    *(uint8_t*)0x7fff001fed81 = t654;
    *(uint64_t*)0x7fff001fed80 = v8032;

    // 0x140a1920e: mov qword ptr [r9 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t655;
    *(uint8_t*)0x7fff001fee96 = t656;
    *(uint8_t*)0x7fff001fee95 = t657;
    *(uint8_t*)0x7fff001fee94 = t658;
    *(uint8_t*)0x7fff001fee93 = t659;
    *(uint8_t*)0x7fff001fee92 = t660;
    *(uint8_t*)0x7fff001fee91 = t661;
    *(uint64_t*)0x7fff001fee90 = v8135;

    // 0x140a19212: mov qword ptr [r9 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t662;
    *(uint8_t*)0x7fff001feece = t663;
    *(uint8_t*)0x7fff001feecd = t664;
    *(uint8_t*)0x7fff001feecc = t665;
    *(uint8_t*)0x7fff001feecb = t666;
    *(uint8_t*)0x7fff001feeca = t667;
    *(uint8_t*)0x7fff001feec9 = t668;
    *(uint64_t*)0x7fff001feec8 = v7911;

    // 0x140a19231: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t669;
    *(uint8_t*)0x7fff001fef2e = t670;
    *(uint8_t*)0x7fff001fef2d = t671;
    *(uint8_t*)0x7fff001fef2c = t672;
    *(uint8_t*)0x7fff001fef2b = t673;
    *(uint8_t*)0x7fff001fef2a = t674;
    *(uint8_t*)0x7fff001fef29 = t675;
    *(uint64_t*)0x7fff001fef28 = v8183;

    // 0x140a19253: mov qword ptr [r9 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v8248;

    // 0x140a19276: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t676;
    *(uint8_t*)0x7fff001fef46 = t677;
    *(uint8_t*)0x7fff001fef45 = t678;
    *(uint8_t*)0x7fff001fef44 = t679;
    *(uint8_t*)0x7fff001fef43 = t680;
    *(uint8_t*)0x7fff001fef42 = t681;
    *(uint8_t*)0x7fff001fef41 = t682;
    *(uint64_t*)0x7fff001fef40 = v8279;

    // 0x140a192a3: mov qword ptr [r9 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = t683;
    *(uint8_t*)0x7fff001fef4e = t684;
    *(uint8_t*)0x7fff001fef4d = t685;
    *(uint8_t*)0x7fff001fef4c = t686;
    *(uint8_t*)0x7fff001fef4b = t687;
    *(uint8_t*)0x7fff001fef4a = t688;
    *(uint8_t*)0x7fff001fef49 = t689;
    *(uint64_t*)0x7fff001fef48 = v8322;

    // 0x140a192d9: mov qword ptr [r9 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t690;
    *(uint8_t*)0x7fff001fef66 = t691;
    *(uint8_t*)0x7fff001fef65 = t692;
    *(uint8_t*)0x7fff001fef64 = t693;
    *(uint8_t*)0x7fff001fef63 = t694;
    *(uint8_t*)0x7fff001fef62 = t695;
    *(uint8_t*)0x7fff001fef61 = t696;
    *(uint64_t*)0x7fff001fef60 = v8377;

    // 0x140a192f8: mov qword ptr [r9 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = t697;
    *(uint8_t*)0x7fff001fef6e = t698;
    *(uint8_t*)0x7fff001fef6d = t699;
    *(uint8_t*)0x7fff001fef6c = t700;
    *(uint8_t*)0x7fff001fef6b = t701;
    *(uint8_t*)0x7fff001fef6a = t702;
    *(uint8_t*)0x7fff001fef69 = t703;
    *(uint64_t*)0x7fff001fef68 = v8412;

    // 0x140a19306: mov qword ptr [r9 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t704;
    *(uint8_t*)0x7fff001fef96 = t705;
    *(uint8_t*)0x7fff001fef95 = t706;
    *(uint8_t*)0x7fff001fef94 = t707;
    *(uint8_t*)0x7fff001fef93 = t708;
    *(uint8_t*)0x7fff001fef92 = t709;
    *(uint8_t*)0x7fff001fef91 = t710;
    *(uint64_t*)0x7fff001fef90 = v8431;

    // 0x140a1932f: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t711;
    *(uint8_t*)0x7fff001fefb6 = t712;
    *(uint8_t*)0x7fff001fefb5 = t713;
    *(uint8_t*)0x7fff001fefb4 = t714;
    *(uint8_t*)0x7fff001fefb3 = t715;
    *(uint8_t*)0x7fff001fefb2 = t716;
    *(uint8_t*)0x7fff001fefb1 = t717;
    *(uint64_t*)0x7fff001fefb0 = v8486;

    // 0x140a19391: mov qword ptr [r9 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8591;

    // 0x140a193ad: mov qword ptr [r9 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t718;
    *(uint8_t*)0x7fff001fefe6 = t719;
    *(uint8_t*)0x7fff001fefe5 = t720;
    *(uint8_t*)0x7fff001fefe4 = t721;
    *(uint8_t*)0x7fff001fefe3 = t722;
    *(uint8_t*)0x7fff001fefe2 = t723;
    *(uint8_t*)0x7fff001fefe1 = t724;
    *(uint64_t*)0x7fff001fefe0 = v8622;

    // 0x141a71ad5: push rbp
    *(uint8_t*)0x7fff001fee37 = t725;
    *(uint8_t*)0x7fff001fee36 = t726;
    *(uint8_t*)0x7fff001fee35 = t727;
    *(uint8_t*)0x7fff001fee34 = t728;
    *(uint8_t*)0x7fff001fee33 = t729;
    *(uint8_t*)0x7fff001fee32 = t730;
    *(uint8_t*)0x7fff001fee31 = t731;
    *(uint64_t*)0x7fff001fee30 = v8737;

    // 0x141a71ae4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t732;
    *(uint8_t*)0x7fff001fed6e = t733;
    *(uint8_t*)0x7fff001fed6d = t734;
    *(uint8_t*)0x7fff001fed6c = t735;
    *(uint8_t*)0x7fff001fed6b = t736;
    *(uint8_t*)0x7fff001fed6a = t737;
    *(uint8_t*)0x7fff001fed69 = t738;
    *(uint64_t*)0x7fff001fed68 = v8764;

    // 0x141a71af0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t739;
    *(uint8_t*)0x7fff001fee0e = t740;
    *(uint8_t*)0x7fff001fee0d = t741;
    *(uint8_t*)0x7fff001fee0c = t742;
    *(uint8_t*)0x7fff001fee0b = t743;
    *(uint8_t*)0x7fff001fee0a = t744;
    *(uint8_t*)0x7fff001fee09 = t745;
    *(uint64_t*)0x7fff001fee08 = v8777;

    // 0x141a71af9: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t746;
    *(uint8_t*)0x7fff001fedb6 = t747;
    *(uint8_t*)0x7fff001fedb5 = t748;
    *(uint8_t*)0x7fff001fedb4 = t749;
    *(uint8_t*)0x7fff001fedb3 = t750;
    *(uint8_t*)0x7fff001fedb2 = t751;
    *(uint8_t*)0x7fff001fedb1 = t752;
    *(uint64_t*)0x7fff001fedb0 = v8790;

    // 0x141a71b02: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8803;

    // 0x141a71b33: cmp rdx, 8
    *(bytes<0>*)<sym> = t753;

    // 0x141a71b37: adc ecx, 0
    *(bytes<0>*)<sym> = t754;

    // 0x141a71b4e: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfaadc4dfd250e92a;

    // 0x141a71b76: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t755;
    *(uint8_t*)0x7fff001fedae = t756;
    *(uint8_t*)0x7fff001fedad = t757;
    *(uint8_t*)0x7fff001fedac = t758;
    *(uint8_t*)0x7fff001fedab = t759;
    *(uint8_t*)0x7fff001fedaa = t760;
    *(uint8_t*)0x7fff001feda9 = t761;
    *(uint64_t*)0x7fff001feda8 = v8910;

    // 0x141a71b85: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8923;

    // 0x141a71b91: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t762;
    *(uint8_t*)0x7fff001fed96 = t763;
    *(uint8_t*)0x7fff001fed95 = t764;
    *(uint8_t*)0x7fff001fed94 = t765;
    *(uint8_t*)0x7fff001fed93 = t766;
    *(uint8_t*)0x7fff001fed92 = t767;
    *(uint8_t*)0x7fff001fed91 = t768;
    *(uint64_t*)0x7fff001fed90 = v8936;

    // 0x141a71ba0: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t769;
    *(uint8_t*)0x7fff001feda6 = t770;
    *(uint8_t*)0x7fff001feda5 = t771;
    *(uint8_t*)0x7fff001feda4 = t772;
    *(uint8_t*)0x7fff001feda3 = t773;
    *(uint8_t*)0x7fff001feda2 = t774;
    *(uint8_t*)0x7fff001feda1 = t775;
    *(uint64_t*)0x7fff001feda0 = v8949;

    // 0x141a71baf: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t776;
    *(uint8_t*)0x7fff001fed16 = t777;
    *(uint8_t*)0x7fff001fed15 = t778;
    *(uint8_t*)0x7fff001fed14 = t779;
    *(uint8_t*)0x7fff001fed13 = t780;
    *(uint8_t*)0x7fff001fed12 = t781;
    *(uint8_t*)0x7fff001fed11 = t782;
    *(uint64_t*)0x7fff001fed10 = v8962;

    // 0x141a71bbe: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t783;
    *(uint8_t*)0x7fff001fed0e = t784;
    *(uint8_t*)0x7fff001fed0d = t785;
    *(uint8_t*)0x7fff001fed0c = t786;
    *(uint8_t*)0x7fff001fed0b = t787;
    *(uint8_t*)0x7fff001fed0a = t788;
    *(uint8_t*)0x7fff001fed09 = t789;
    *(uint64_t*)0x7fff001fed08 = v8975;

    // 0x141a71bcd: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t790;
    *(uint8_t*)0x7fff001fed9e = t791;
    *(uint8_t*)0x7fff001fed9d = t792;
    *(uint8_t*)0x7fff001fed9c = t793;
    *(uint8_t*)0x7fff001fed9b = t794;
    *(uint8_t*)0x7fff001fed9a = t795;
    *(uint8_t*)0x7fff001fed99 = t796;
    *(uint64_t*)0x7fff001fed98 = v8988;

    // 0x141a71bd8: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9001;

    // 0x141a71c39: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v8908;

    // 0x141a71c43: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9127;

    // 0x141a71c7e: cmp r13, r11
    *(bytes<0>*)<sym> = 0xe25ebed53577bca0;

    // 0x141a71ca9: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v9206;

    // 0x141a71cb9: cmp r13, r11
    *(bytes<0>*)<sym> = 0xc5753152ac54842a;

    // 0x141a71cbc: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0xaa;
    *(uint8_t*)0x7fff001fed86 = 0x89;
    *(uint8_t*)0x7fff001fed85 = 0x8b;
    *(uint8_t*)0x7fff001fed84 = 0x2;
    *(uint8_t*)0x7fff001fed83 = 0x67;
    *(uint8_t*)0x7fff001fed82 = 0x3e;
    *(uint8_t*)0x7fff001fed81 = 0xa7;
    *(uint64_t*)0x7fff001fed80 = v9155;

    // 0x141a71cc6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9286;

    // 0x141a71cd8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9301;

    // 0x141a71d8d: cmp rbx, r11
    *(bytes<0>*)<sym> = v9517;

    // 0x141a71d97: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a71dab: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v9592;

    // 0x141a71dd9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9652;

    // 0x141a71eb4: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v9909;

    // 0x141a71ee5: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v8505;

    // 0x141a71f0c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x92bdbe4f487723f1;

    // 0x141a71f3d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10081;

    // 0x141a72013: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10328;

    // 0x141a7205b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10416;

    // 0x141a72182: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10772;

    // 0x141a721a1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10807;

    // 0x141a721db: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10862;

    // 0x141a721e4: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v10875;

    // 0x141a721f2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t797;
    *(uint8_t*)0x7fff001fedce = t798;
    *(uint8_t*)0x7fff001fedcd = t799;
    *(uint8_t*)0x7fff001fedcc = t800;
    *(uint8_t*)0x7fff001fedcb = t801;
    *(uint8_t*)0x7fff001fedca = t802;
    *(uint8_t*)0x7fff001fedc9 = t803;
    *(uint64_t*)0x7fff001fedc8 = v10906;

    // 0x141a72318: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11248;

    // 0x141a72388: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11276;

    // 0x141a7239f: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t804;
    *(uint8_t*)0x7fff001fede6 = t805;
    *(uint8_t*)0x7fff001fede5 = t806;
    *(uint8_t*)0x7fff001fede4 = t807;
    *(uint8_t*)0x7fff001fede3 = t808;
    *(uint8_t*)0x7fff001fede2 = t809;
    *(uint8_t*)0x7fff001fede1 = t810;
    *(uint64_t*)0x7fff001fede0 = v11426;

    // 0x141a723d6: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11495;

    // 0x141a723eb: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v11524;

    // 0x141a723f5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t811;
    *(uint8_t*)0x7fff001fee26 = t812;
    *(uint8_t*)0x7fff001fee25 = t813;
    *(uint8_t*)0x7fff001fee24 = t814;
    *(uint8_t*)0x7fff001fee23 = t815;
    *(uint8_t*)0x7fff001fee22 = t816;
    *(uint8_t*)0x7fff001fee21 = t817;
    *(uint64_t*)0x7fff001fee20 = v11547;

    // 0x141a72434: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11613;

    // 0x141a72450: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11640;

    // 0x141a7246b: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11673;

    // 0x141a72475: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v11688;

    // 0x141a7248a: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11717;

    // 0x141a724bf: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v11772;

    // 0x141a724d7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11805;

    // 0x141a724e1: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v11823;

    // 0x141a724fa: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11851;

    // 0x141a72535: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t818;
    *(uint8_t*)0x7fff001feda6 = t819;
    *(uint8_t*)0x7fff001feda5 = t820;
    *(uint8_t*)0x7fff001feda4 = t821;
    *(uint8_t*)0x7fff001feda3 = t822;
    *(uint8_t*)0x7fff001feda2 = t823;
    *(uint8_t*)0x7fff001feda1 = t824;
    *(uint64_t*)0x7fff001feda0 = v11894;

    // 0x141a72595: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x3d;
    *(uint8_t*)0x7fff001fee2e = 0x3e;
    *(uint8_t*)0x7fff001fee2d = 0x93;
    *(uint8_t*)0x7fff001fee2c = 0xd5;
    *(uint8_t*)0x7fff001fee2b = 0xc4;
    *(uint8_t*)0x7fff001fee2a = 0x90;
    *(uint8_t*)0x7fff001fee29 = 0x3c;
    *(uint64_t*)0x7fff001fee28 = v12046;

    // 0x141a725b4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xb9;
    *(uint8_t*)0x7fff001fedb6 = 0xe5;
    *(uint8_t*)0x7fff001fedb5 = 0xe9;
    *(uint8_t*)0x7fff001fedb4 = 0xad;
    *(uint8_t*)0x7fff001fedb3 = 0xc7;
    *(uint8_t*)0x7fff001fedb2 = 0xe8;
    *(uint8_t*)0x7fff001fedb1 = 0xe2;
    *(uint64_t*)0x7fff001fedb0 = v12089;

    // 0x141a725db: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12139;

    // 0x141a725f0: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12180;

    // 0x141a7260c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12006;

    // 0x141a72617: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12222;

    // 0x141a7262d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12259;

    // 0x141a72655: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12302;

    // 0x141a7266a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12345;

    // 0x141a726aa: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t825;
    *(uint8_t*)0x7fff001fee26 = t826;
    *(uint8_t*)0x7fff001fee25 = t827;
    *(uint8_t*)0x7fff001fee24 = t828;
    *(uint8_t*)0x7fff001fee23 = t829;
    *(uint8_t*)0x7fff001fee22 = t830;
    *(uint8_t*)0x7fff001fee21 = t831;
    *(uint64_t*)0x7fff001fee20 = v12433;

    // 0x141a726b1: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12452;

    // 0x141a726c6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t832;
    *(uint8_t*)0x7fff001fed9e = t833;
    *(uint8_t*)0x7fff001fed9d = t834;
    *(uint8_t*)0x7fff001fed9c = t835;
    *(uint8_t*)0x7fff001fed9b = t836;
    *(uint8_t*)0x7fff001fed9a = t837;
    *(uint8_t*)0x7fff001fed99 = t838;
    *(uint64_t*)0x7fff001fed98 = v12475;

    // 0x141a726d5: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12496;

    // 0x141a726e0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t839;
    *(uint8_t*)0x7fff001fedfe = t840;
    *(uint8_t*)0x7fff001fedfd = t841;
    *(uint8_t*)0x7fff001fedfc = t842;
    *(uint8_t*)0x7fff001fedfb = t843;
    *(uint8_t*)0x7fff001fedfa = t844;
    *(uint8_t*)0x7fff001fedf9 = t845;
    *(uint64_t*)0x7fff001fedf8 = v12511;

    // 0x141a726ee: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12540;

    // 0x141a7270a: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12566;

    // 0x141a7274a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t846;
    *(uint8_t*)0x7fff001fedee = t847;
    *(uint8_t*)0x7fff001feded = t848;
    *(uint8_t*)0x7fff001fedec = t849;
    *(uint8_t*)0x7fff001fedeb = t850;
    *(uint8_t*)0x7fff001fedea = t851;
    *(uint8_t*)0x7fff001fede9 = t852;
    *(uint64_t*)0x7fff001fede8 = v12621;

    // 0x141a727b2: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12747;

    // 0x141a727d3: mov qword ptr [r9], r12
    *(uint8_t*)0x7fff001fee47 = t853;
    *(uint8_t*)0x7fff001fee46 = t854;
    *(uint8_t*)0x7fff001fee45 = t855;
    *(uint8_t*)0x7fff001fee44 = t856;
    *(uint8_t*)0x7fff001fee43 = t857;
    *(uint8_t*)0x7fff001fee42 = t858;
    *(uint8_t*)0x7fff001fee41 = t859;
    *(uint64_t*)0x7fff001fee40 = v12787;

    // 0x141a727d6: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12777;

    // 0x141a727ff: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t860;
    *(uint8_t*)0x7fff001fee76 = t861;
    *(uint8_t*)0x7fff001fee75 = t862;
    *(uint8_t*)0x7fff001fee74 = t863;
    *(uint8_t*)0x7fff001fee73 = t864;
    *(uint8_t*)0x7fff001fee72 = t865;
    *(uint8_t*)0x7fff001fee71 = t866;
    *(uint64_t*)0x7fff001fee70 = v12859;

    // 0x141a7281e: mov qword ptr [r9 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v12918;

    // 0x141a72851: mov qword ptr [r9 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v13001;

    // 0x141a72874: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v13038;

    // 0x141a72897: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t867;
    *(uint8_t*)0x7fff001fef96 = t868;
    *(uint8_t*)0x7fff001fef95 = t869;
    *(uint8_t*)0x7fff001fef94 = t870;
    *(uint8_t*)0x7fff001fef93 = t871;
    *(uint8_t*)0x7fff001fef92 = t872;
    *(uint8_t*)0x7fff001fef91 = t873;
    *(uint64_t*)0x7fff001fef90 = v13087;

    // 0x141a728ca: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13150;

    // 0x141a72908: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t874;
    *(uint8_t*)0x7fff001fefde = t875;
    *(uint8_t*)0x7fff001fefdd = t876;
    *(uint8_t*)0x7fff001fefdc = t877;
    *(uint8_t*)0x7fff001fefdb = t878;
    *(uint8_t*)0x7fff001fefda = t879;
    *(uint8_t*)0x7fff001fefd9 = t880;
    *(uint64_t*)0x7fff001fefd8 = v13213;

    // 0x14042122e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = 0x140421233;

    // 0x14042123b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x12;
    *(uint64_t*)0x7fff001feff8 = 0x14042123f;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t881;
    *(uint8_t*)0x7fff001feff6 = t882;
    *(uint8_t*)0x7fff001feff5 = t883;
    *(uint8_t*)0x7fff001feff4 = t884;
    *(uint8_t*)0x7fff001feff3 = t885;
    *(uint8_t*)0x7fff001feff2 = t886;
    *(uint8_t*)0x7fff001feff1 = t887;
    *(uint64_t*)0x7fff001feff0 = v13342;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t888;
    *(uint8_t*)0x7fff001fefee = t889;
    *(uint8_t*)0x7fff001fefed = t890;
    *(uint8_t*)0x7fff001fefec = t891;
    *(uint8_t*)0x7fff001fefeb = t892;
    *(uint8_t*)0x7fff001fefea = t893;
    *(uint8_t*)0x7fff001fefe9 = t894;
    *(uint64_t*)0x7fff001fefe8 = v13350;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t895;
    *(uint8_t*)0x7fff001fefe6 = t896;
    *(uint8_t*)0x7fff001fefe5 = t897;
    *(uint8_t*)0x7fff001fefe4 = t898;
    *(uint8_t*)0x7fff001fefe3 = t899;
    *(uint8_t*)0x7fff001fefe2 = t900;
    *(uint8_t*)0x7fff001fefe1 = t901;
    *(uint64_t*)0x7fff001fefe0 = v13382;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t902;
    *(uint8_t*)0x7fff001fefde = t903;
    *(uint8_t*)0x7fff001fefdd = t904;
    *(uint8_t*)0x7fff001fefdc = t905;
    *(uint8_t*)0x7fff001fefdb = t906;
    *(uint8_t*)0x7fff001fefda = t907;
    *(uint8_t*)0x7fff001fefd9 = t908;
    *(uint64_t*)0x7fff001fefd8 = v13380;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd254fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
