# Devirtualized pseudocode — chain driver_140421e13

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140421e13` |
| seed | `0x2008c139b3f5696f` |
| insns_emulated | `4000` |
| expected_insns | `1891` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1418479ae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3543 |
| raw mem_writes | 4100 |
| stmts after lifting | 7643 |
| constant-only writes before fold | 4894 |
| constant-only writes after fold  | 4894 |
| byte-stores coalesced | 430 |
| stmts killed by DCE | 4111 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x3fffffff
   rdx = 0x3ffff
   r12 = 0x3ffff
   r13 = 0x0
   rsp = 0x7fff001fece8
   rip = 0x1418479b1
```

## CSE common sub-expressions

```
    t1 = (v2920 - v2792)
    t2 = (v2933 - v2798)
    t3 = (v2960 + v2952)
    t4 = (v2798 + v2792)
    t5 = (v3002 ^ v3000)
    t6 = (v3004 * v3000)
    t7 = (v3015 >> 0x3c)
    t8 = (v3024 >> 0x20)
    t9 = (v3026 >> (zext<64>(extract<7:0>(v3017)) & 0x3f))
   t10 = (v3033 ^ v3011)
   t11 = (v3048 * v3000)
   t12 = (v3061 ^ v3059)
   t13 = (v3063 * v3059)
   t14 = (v3074 >> 0x3c)
   t15 = (v3083 >> 0x20)
   t16 = (v3085 >> (zext<64>(extract<7:0>(v3076)) & 0x3f))
   t17 = (v3092 ^ v3070)
   t18 = (v3099 * v3059)
   t19 = (v3106 ^ v3055)
   t20 = (v3117 ^ v3110)
   t21 = (v3128 ^ v3126)
   t22 = (v3130 * v3126)
   t23 = (v3141 >> 0x3c)
   t24 = (v3150 >> 0x20)
   t25 = (v3152 >> (zext<64>(extract<7:0>(v3143)) & 0x3f))
   t26 = (v3159 ^ v3137)
   t27 = (v3166 * v3126)
   t28 = (v3173 ^ v3055)
   t29 = (v3225 ^ v3207)
   t30 = (v3227 | v3119)
   t31 = concat(0x0, ((v3246 == 1) ? 0x1 : 0x0))
   t32 = (v3252 ^ v3250)
   t33 = (v3254 * v3250)
   t34 = (v3265 >> 0x3c)
   t35 = (v3274 >> 0x20)
   t36 = (v3276 >> (zext<64>(extract<7:0>(v3267)) & 0x3f))
   t37 = (v3283 ^ v3261)
   t38 = (v3290 * v3250)
   t39 = (v3297 ^ v3055)
   t40 = concat(0x0, ((v3323 == 1) ? 0x1 : 0x0))
   t41 = (v3331 ^ v3329)
   t42 = (v3333 * v3329)
   t43 = (v3344 >> 0x3c)
   t44 = (v3353 >> 0x20)
   t45 = (v3355 >> (zext<64>(extract<7:0>(v3346)) & 0x3f))
   t46 = zext<?>(v3369)
   t47 = (v3362 ^ v3340)
   t48 = (v3388 * v3329)
   t49 = (v3401 ^ v3399)
   t50 = (v3403 * v3399)
   t51 = (v3414 >> 0x3c)
   t52 = (v3423 >> 0x20)
   t53 = (v3425 >> (zext<64>(extract<7:0>(v3416)) & 0x3f))
   t54 = (v3432 ^ v3410)
   t55 = (v3439 * v3399)
   t56 = (v3395 ^ v3446)
   t57 = concat(extract<63:8>(v3446), ((v3476 == 1) ? 0x1 : 0x0))
   t58 = (v3486 ^ v3484)
   t59 = (v3499 * v3484)
   t60 = (v3510 >> 0x3c)
   t61 = (v3519 >> 0x20)
   t62 = (v3521 >> (zext<64>(extract<7:0>(v3512)) & 0x3f))
   t63 = (v3528 ^ v3506)
   t64 = (v3535 * v3484)
   t65 = (v3542 ^ v3466)
   t66 = concat(0x0, ((v3579 == 1) ? 0x1 : 0x0))
   t67 = (v3596 ^ v3594)
   t68 = (v3598 * v3594)
   t69 = (v3609 >> 0x3c)
   t70 = (v3618 >> 0x20)
   t71 = (v3620 >> (zext<64>(extract<7:0>(v3611)) & 0x3f))
   t72 = (v3627 ^ v3605)
   t73 = (v3634 * v3594)
   t74 = concat(extract<63:8>(v3446), (((v3476 == 1) ? 0x1 : 0x0) & ((v3579 == 1) ? 0x1 : 0x0)))
   t75 = concat(extract<63:8>(v3446), 0x0)
   t76 = (v3641 ^ v3466)
   t77 = concat(0x0, ((v3674 == 1) ? 0x1 : 0x0))
   t78 = (v3783 * v3370)
   t79 = (v3785 + v2390)
   t80 = (v3945 - v3936)
   t81 = (v3955 + v3947)
   t82 = (v3936 + v3971)
   t83 = (v4013 - v3995)
   t84 = (v4023 + v4015)
   t85 = (v3995 + v3971)
   t86 = (v4497 - v4488)
   t87 = (v4507 + v4499)
   t88 = (v4488 + v4521)
   t89 = (v4495 - v4858)
   t90 = (v4873 + v4865)
   t91 = (v4858 + v4521)
   t92 = (v5231 - v5224)
   t93 = (v5241 + v5233)
   t94 = (v5224 + v4521)
   t95 = (v5661 - v5632)
   t96 = (v5663 + v5654)
   t97 = (v5671 - v5679)
   t98 = (v5691 + v5683)
   t99 = -(v5717)
  t100 = (v5709 + v5717)
  t101 = (v6433 ^ v6431)
  t102 = (v6435 * v6431)
  t103 = (v6446 >> 0x3c)
  t104 = (v6455 >> 0x20)
  t105 = (v6457 >> (zext<64>(extract<7:0>(v6448)) & 0x3f))
  t106 = (v6464 ^ v6442)
  t107 = (v6471 * v6431)
  t108 = (v6478 ^ v3055)
  t109 = (v6489 + v6482)
  t110 = (v6491 * v3370)
  t111 = (v6791 - v6774)
  t112 = (v6814 + v6774)
  t113 = (v6926 - v6918)
  t114 = (v6936 + v6928)
  t115 = (v7069 - v6990)
  t116 = (v7365 - v6990)
  t117 = (v7367 - v7092)
  t118 = (v7383 + v7375)
  t119 = (v7393 ^ v7307)
  t120 = (v7395 * v7307)
  t121 = (v7406 >> 0x3c)
  t122 = (v7415 >> 0x20)
  t123 = (v7417 >> (zext<64>(extract<7:0>(v7408)) & 0x3f))
  t124 = (v7424 ^ v7402)
  t125 = (v7431 * v7307)
  t126 = (v7438 ^ v3466)
  t127 = (v7464 + v6990)
  t128 = (v7474 - v6990)
  t129 = (v7476 - v7092)
  t130 = (v7511 - v7466)
  t131 = (v7548 + v7540)
  t132 = (v7466 + v3808)
  t133 = (v7574 + v7566)
  t134 = (v7613 - v7611)
  t135 = (v7673 + v7611)
  t136 = (v7871 * v3847)
  t137 = (v7883 - v7611)
  t138 = zext<?>(v7967)
  t139 = concat(extract<63:8>(v7968), (((v3674 == 1) ? 0x1 : 0x0) & ((v3476 == 1) ? 0x1 : 0x0)))
  t140 = concat(extract<63:8>(v7968), 0x0)
  t141 = (v8161 * v3370)
  t142 = (v8173 + v8163)
  t143 = (v8163 - v8185)
  t144 = (v8197 + v8189)
  t145 = (v8375 + v8367)
  t146 = (v8367 - v8385)
  t147 = (v8397 + v8389)
  t148 = (v8528 - v8535)
  t149 = (v8545 + v8537)
  t150 = (v8757 + v7442)
  t151 = (v8800 + v8792)
  t152 = (v8822 + v8814)
  t153 = (v8185 + v3789)
  t154 = (v8844 + v8385)
  t155 = (v8884 + v8876)
  t156 = (v8886 + v7590)
  t157 = (v8943 + v9001)
  t158 = (v9070 - v9060)
  t159 = (v9080 + v9072)
  t160 = (v9001 - v9174)
  t161 = (v9200 + v9190)
  t162 = (v9447 ^ v9445)
  t163 = (v9449 * v9445)
  t164 = (v9460 >> 0x3c)
  t165 = (v9469 >> 0x20)
  t166 = (v9471 >> (zext<64>(extract<7:0>(v9462)) & 0x3f))
  t167 = (v9478 ^ v9456)
  t168 = (v9494 ^ v9492)
  t169 = (v9496 * v9492)
  t170 = (v9507 >> 0x3c)
  t171 = (v9516 >> 0x20)
  t172 = (v9518 >> (zext<64>(extract<7:0>(v9509)) & 0x3f))
  t173 = (v9485 * v9445)
  t174 = (v9525 ^ v9503)
  t175 = (v9536 * v9492)
  t176 = (v9549 ^ v9547)
  t177 = (v9551 * v9547)
  t178 = (v9562 >> 0x3c)
  t179 = (v9571 >> 0x20)
  t180 = (v9573 >> (zext<64>(extract<7:0>(v9564)) & 0x3f))
  t181 = (v9580 ^ v9558)
  t182 = (v9596 ^ v9594)
  t183 = (v9598 * v9594)
  t184 = (v9609 >> 0x3c)
  t185 = (v9618 >> 0x20)
  t186 = (v9620 >> (zext<64>(extract<7:0>(v9611)) & 0x3f))
  t187 = (v9587 * v9547)
  t188 = (v9627 ^ v9605)
  t189 = (v9638 * v9594)
  t190 = (v9666 - v9649)
  t191 = (v9543 ^ v9532)
  t192 = (v9634 ^ v9532)
  t193 = (v9645 ^ v9532)
  t194 = concat(0x0, ((v9753 == 0) ? 0x1 : 0x0))
  t195 = concat(0x0, ((v9753 == 1) ? 0x1 : 0x0))
  t196 = (v9770 ^ v9717)
  t197 = concat(0x0, ((v9784 == 0) ? 0x1 : 0x0))
  t198 = (v9799 ^ v9710)
  t199 = concat(0x0, ((v9813 == 0) ? 0x1 : 0x0))
  t200 = (v9808 | v9779)
  t201 = concat(0x0, ((v9840 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v9844)
  t203 = (v9865 ^ v9863)
  t204 = (v9867 * v9863)
  t205 = (v9878 >> 0x3c)
  t206 = (v9887 >> 0x20)
  t207 = (v9889 >> (zext<64>(extract<7:0>(v9880)) & 0x3f))
  t208 = (v9905 ^ v9903)
  t209 = (v9907 * v9903)
  t210 = (v9918 >> 0x3c)
  t211 = (v9927 >> 0x20)
  t212 = (v9929 >> (zext<64>(extract<7:0>(v9920)) & 0x3f))
  t213 = (v9896 ^ v9874)
  t214 = (v9943 * v9863)
  t215 = (v9936 ^ v9914)
  t216 = (v9954 * v9903)
  t217 = (v9961 ^ v9950)
  t218 = (v9972 ^ v9965)
  t219 = (v9983 ^ v9981)
  t220 = (v9985 * v9981)
  t221 = (v9996 >> 0x3c)
  t222 = (v10005 >> 0x20)
  t223 = (v10007 >> (zext<64>(extract<7:0>(v9998)) & 0x3f))
  t224 = (v10014 ^ v9992)
  t225 = (v10021 * v9981)
  t226 = (v10028 ^ v9950)
  t227 = (v10050 ^ v10043)
  t228 = (v10052 | v9974)
  t229 = concat(extract<63:8>(v9974), ((v10084 == 1) ? 0x1 : 0x0))
  t230 = (v10101 ^ v10099)
  t231 = (v10103 * v10099)
  t232 = (v10114 >> 0x3c)
  t233 = (v10123 >> 0x20)
  t234 = (v10125 >> (zext<64>(extract<7:0>(v10116)) & 0x3f))
  t235 = (v10132 ^ v10110)
  t236 = (v10139 * v10099)
  t237 = concat(0x0, (0x1 & ((v10084 == 1) ? 0x1 : 0x0)))
  t238 = (v10146 ^ v9950)
  t239 = (v10164 ^ v10157)
  t240 = concat(0x0, ((v10171 == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v10189)
  t242 = zext<?>(v10192)
  t243 = (v10850 + v9174)
  t244 = (v10942 | v10949)
  t245 = (v10965 * v10958)
  t246 = (v10971 + v10967)
  t247 = (v10981 * v10958)
  t248 = (v10987 + v10983)
  t249 = (v10973 * v2050)
  t250 = (v10989 * v7897)
  t251 = (v11081 * v11100)
  t252 = (v11102 + v4466)
  t253 = (v11146 ^ v11144)
  t254 = (v11148 * v11144)
  t255 = (v11159 >> 0x3c)
  t256 = (v11168 >> 0x20)
  t257 = (v11170 >> (zext<64>(extract<7:0>(v11161)) & 0x3f))
  t258 = (v11177 ^ v11155)
  t259 = (v11184 * v11144)
  t260 = (v11191 ^ v9532)
  t261 = (v11202 + v11195)
  t262 = (v9443 ^ v11212)
  t263 = (v11214 * v11212)
  t264 = (v11225 >> 0x3c)
  t265 = (v11234 >> 0x20)
  t266 = (v11236 >> (zext<64>(extract<7:0>(v11227)) & 0x3f))
  t267 = (v11243 ^ v11221)
  t268 = (v11250 * v11212)
  t269 = (v11257 ^ v9950)
  t270 = (v11204 * v11268)
  t271 = (v11274 - v11270)
  t272 = (v11284 + v11270)
  t273 = (v11296 - v11288)
  t274 = (v11306 + v11298)
  t275 = (v11308 * v10949)
  t276 = (v11316 + v11288)
  t277 = (v11397 - v11360)
  t278 = (v11411 - v11360)
  t279 = (v11429 + v11421)
  t280 = (v11509 - v11360)
  t281 = (v11535 - v11501)
  t282 = (v11557 + v11549)
  t283 = (v11501 + v11029)
  t284 = (v11583 + v11575)
  t285 = (v11607 * v11609)
  t286 = (v11619 * v11615)
  t287 = (v11611 + v11621)
  t288 = (v11625 * v11268)
  t289 = (v11621 - v11633)
  t290 = (v11637 + v11609)
  t291 = (v11661 * v11617)
  t292 = (v11633 + v11663)
  t293 = (v11675 | v10061)
  t294 = (v11645 * v11677)
  t295 = (v11667 + v11684)
  t296 = (v11653 - v11684)
  t297 = concat(extract<63:8>(v11268), 0x0)
  t298 = (v11754 | v10079)
  t299 = concat(extract<63:8>(v11787), ((v11761 == 0) ? 0x1 : 0x0))
  t300 = concat(extract<63:8>(v11787), (((v11761 == 0) ? 0x1 : 0x0) & 0x8e))
  t301 = zext<?>(v11817)
  t302 = (v11827 * v11820)
  t303 = (v11833 + v11829)
  t304 = (v11858 | v9755)
  t305 = (v11867 | v11860)
  t306 = (v11869 | v11677)
  t307 = (v11677 * v11617)
  t308 = (v11887 * v11883)
  t309 = (v11889 + v11663)
  t310 = (v11901 * v11617)
  t311 = (v11912 * v11883)
  t312 = (v11914 + v11908)
  t313 = (v11876 * v11108)
  t314 = (v12086 * v12093)
  t315 = (v12095 - v12080)
  t316 = (v12113 * v12093)
  t317 = (v12119 * v12093)
  t318 = (v12115 + v12080)
  t319 = (v12121 - v12080)
  t320 = (v12180 + v12182)
  t321 = (v11261 + v12182)
  t322 = (v12222 + v12182)
  t323 = (v12248 + v12240)
  t324 = (v12240 + v11488)
  t325 = (v12280 + v12272)
  t326 = (v12366 - v12214)
  t327 = (v12376 + v12214)
  t328 = (v12224 + v11379)
  t329 = (v12428 * v12430)
  t330 = (v12436 * v12430)
  t331 = (v12442 + v12438)
  t332 = (v12438 - v12452)
  t333 = (v12464 + v12456)
  t334 = (v12466 * v10193)
  t335 = (v12456 - v12474)
  t336 = (v12486 + v12478)
  t337 = (v12508 + v12500)
  t338 = (v12530 + v12522)
  t339 = (v12552 + v12544)
  t340 = (v12432 + v9389)
  t341 = (v12566 + v12452)
  t342 = (v12574 + v12474)
  t343 = (v12622 + v12614)
  t344 = (v12624 + v11599)
  t345 = (v13539 - v13563)
  t346 = (v13565 + v13556)
  t347 = (v13581 + v13573)
  t348 = (v14037 - v13960)
  t349 = (v13960 + v14035)
  t350 = (v15178 - v15216)
  t351 = (v15228 + v15218)
  t352 = (v14996 - v15216)
  t353 = (v15228 + v15242)
  t354 = (v15250 - v15238)
  t355 = (v15209 + v15216)
  t356 = (v15266 + v15238)
  t357 = (v15476 + v15218)
  t358 = (v15476 + v15242)
  t359 = (v15467 + v15506)
  t360 = (v15218 + v15558)
  t361 = (v15558 + v15242)
  t362 = (v15549 + v15506)
  t363 = (v17591 ^ v17587)
  t364 = (v17593 * v17587)
  t365 = (v17604 >> 0x3c)
  t366 = (v17613 >> 0x20)
  t367 = (v17615 >> (zext<64>(extract<7:0>(v17606)) & 0x3f))
  t368 = (v17622 ^ v17600)
  t369 = (v17646 * v17587)
  t370 = (v17659 ^ v17657)
  t371 = (v17661 * v17657)
  t372 = (v17672 >> 0x3c)
  t373 = (v17681 >> 0x20)
  t374 = (v17683 >> (zext<64>(extract<7:0>(v17674)) & 0x3f))
  t375 = (v17690 ^ v17668)
  t376 = (v17697 * v17657)
  t377 = (v17704 ^ v17653)
  t378 = (v17715 ^ v17708)
  t379 = (v17726 ^ v17724)
  t380 = (v17728 * v17724)
  t381 = (v17739 >> 0x3c)
  t382 = (v17748 >> 0x20)
  t383 = (v17750 >> (zext<64>(extract<7:0>(v17741)) & 0x3f))
  t384 = (v17757 ^ v17735)
  t385 = (v17764 * v17724)
  t386 = (v17771 ^ v17653)
  t387 = (v17782 ^ v17775)
  t388 = (v17589 ^ v17791)
  t389 = (v17793 * v17791)
  t390 = (v17804 >> 0x3c)
  t391 = (v17813 >> 0x20)
  t392 = (v17815 >> (zext<64>(extract<7:0>(v17806)) & 0x3f))
  t393 = (v17784 | v17717)
  t394 = (v17822 ^ v17800)
  t395 = (v17836 * v17791)
  t396 = (v17843 ^ v17653)
  t397 = (v17854 ^ v17847)
  t398 = (v17856 | v17829)
  t399 = concat(extract<63:8>(v17829), ((v17868 == 0) ? 0x1 : 0x0))
  t400 = -(v18136)
  t401 = (v18150 - v18146)
  t402 = (v18136 + v18170)
  t403 = -(v18170)
  t404 = (v18385 - v18377)
  t405 = (v18406 + v18387)
  t406 = (v18848 - v18846)
  t407 = -(v18846)
  t408 = (v18864 - v18858)
  t409 = (v18846 + v18884)
  t410 = -(v18884)
  t411 = (v20496 - v20107)
  t412 = (v20489 + v20509)
  t413 = (v20578 + v20528)
  t414 = (v20815 * v20828)
  t415 = (v20845 + v20830)
  t416 = (v20866 + v20796)
  t417 = (v21014 + v21007)
  t418 = -(v21016)
  t419 = (v21024 + v20036)
  t420 = (v21032 + 0xfffffffffffffeb8)
  t421 = (v21048 + v21040)
  t422 = (v21007 + v20509)
  t423 = (v21536 + v21528)
  t424 = (v21753 + v20496)
  t425 = (v21755 + v21767)
  t426 = (v22003 >> 0x27)
  t427 = (v23395 * v23397)
  t428 = (v23405 * v23397)
  t429 = (v23420 + v20830)
  t430 = (v23457 - v23516)
  t431 = (v23528 + v23520)
  t432 = (v23441 + v23516)
  t433 = (v23538 + v23567)
  t434 = -(v23567)
  t435 = (v23634 & v21774)
  t436 = (v23649 - v23642)
  t437 = (v23692 - v23642)
  t438 = (v23699 - v23686)
  t439 = (v23715 + v23707)
  t440 = (v23642 + v23686)
  t441 = (v23725 + v23743)
  t442 = -(v23743)
  t443 = zext<?>(v23801)
  t444 = zext<?>(v23809)
  t445 = (v23870 * v23872)
  t446 = (v23872 * v23889)
  t447 = zext<?>(v23906)
  t448 = zext<?>(v23914)
  t449 = zext<?>(v24029)
  t450 = zext<?>(v24040)
  t451 = (v24056 << 0x1e)
  t452 = (v23915 | v24066)
  t453 = zext<?>(v24080)
  t454 = extract<63:56>(v2048)
  t455 = extract<55:48>(v2048)
  t456 = extract<47:40>(v2048)
  t457 = extract<39:32>(v2048)
  t458 = extract<31:24>(v2048)
  t459 = extract<23:16>(v2048)
  t460 = extract<15:8>(v2048)
  t461 = extract<63:56>(v2050)
  t462 = extract<55:48>(v2050)
  t463 = extract<47:40>(v2050)
  t464 = extract<39:32>(v2050)
  t465 = extract<31:24>(v2050)
  t466 = extract<23:16>(v2050)
  t467 = extract<15:8>(v2050)
  t468 = extract<63:56>(v2054)
  t469 = extract<55:48>(v2054)
  t470 = extract<47:40>(v2054)
  t471 = extract<39:32>(v2054)
  t472 = extract<31:24>(v2054)
  t473 = extract<23:16>(v2054)
  t474 = extract<15:8>(v2054)
  t475 = extract<63:56>(v2058)
  t476 = extract<55:48>(v2058)
  t477 = extract<47:40>(v2058)
  t478 = extract<39:32>(v2058)
  t479 = extract<31:24>(v2058)
  t480 = extract<23:16>(v2058)
  t481 = extract<15:8>(v2058)
  t482 = extract<63:56>(v2056)
  t483 = extract<55:48>(v2056)
  t484 = extract<47:40>(v2056)
  t485 = extract<39:32>(v2056)
  t486 = extract<31:24>(v2056)
  t487 = extract<23:16>(v2056)
  t488 = extract<15:8>(v2056)
  t489 = extract<63:56>(v2051)
  t490 = extract<55:48>(v2051)
  t491 = extract<47:40>(v2051)
  t492 = extract<39:32>(v2051)
  t493 = extract<31:24>(v2051)
  t494 = extract<23:16>(v2051)
  t495 = extract<15:8>(v2051)
  t496 = extract<63:56>(v2053)
  t497 = extract<55:48>(v2053)
  t498 = extract<47:40>(v2053)
  t499 = extract<39:32>(v2053)
  t500 = extract<31:24>(v2053)
  t501 = extract<23:16>(v2053)
  t502 = extract<15:8>(v2053)
  t503 = extract<63:56>(v2055)
  t504 = extract<55:48>(v2055)
  t505 = extract<47:40>(v2055)
  t506 = extract<39:32>(v2055)
  t507 = extract<31:24>(v2055)
  t508 = extract<23:16>(v2055)
  t509 = extract<15:8>(v2055)
  t510 = extract<63:56>(v2057)
  t511 = extract<55:48>(v2057)
  t512 = extract<47:40>(v2057)
  t513 = extract<39:32>(v2057)
  t514 = extract<31:24>(v2057)
  t515 = extract<23:16>(v2057)
  t516 = extract<15:8>(v2057)
  t517 = extract<63:56>(v2403)
  t518 = extract<55:48>(v2403)
  t519 = extract<47:40>(v2403)
  t520 = extract<39:32>(v2403)
  t521 = extract<31:24>(v2403)
  t522 = extract<23:16>(v2403)
  t523 = extract<15:8>(v2403)
  t524 = extract<63:56>(v2059)
  t525 = extract<55:48>(v2059)
  t526 = extract<47:40>(v2059)
  t527 = extract<39:32>(v2059)
  t528 = extract<31:24>(v2059)
  t529 = extract<23:16>(v2059)
  t530 = extract<15:8>(v2059)
  t531 = extract<63:56>(v2049)
  t532 = extract<55:48>(v2049)
  t533 = extract<47:40>(v2049)
  t534 = extract<39:32>(v2049)
  t535 = extract<31:24>(v2049)
  t536 = extract<23:16>(v2049)
  t537 = extract<15:8>(v2049)
  t538 = extract<63:56>(v2792)
  t539 = extract<55:48>(v2792)
  t540 = extract<47:40>(v2792)
  t541 = extract<39:32>(v2792)
  t542 = extract<31:24>(v2792)
  t543 = extract<23:16>(v2792)
  t544 = extract<15:8>(v2792)
  t545 = extract<63:56>(v2933)
  t546 = extract<55:48>(v2933)
  t547 = extract<47:40>(v2933)
  t548 = extract<39:32>(v2933)
  t549 = extract<31:24>(v2933)
  t550 = extract<23:16>(v2933)
  t551 = extract<15:8>(v2933)
  t552 = extract<63:56>(v3055)
  t553 = extract<55:48>(v3055)
  t554 = extract<47:40>(v3055)
  t555 = extract<39:32>(v3055)
  t556 = extract<31:24>(v3055)
  t557 = extract<23:16>(v3055)
  t558 = extract<15:8>(v3055)
  t559 = (v3301 - v3308)
  t560 = (extract<31:0>(v3327) & extract<31:0>(v3248))
  t561 = extract<63:56>(v3370)
  t562 = extract<55:48>(v3370)
  t563 = extract<47:40>(v3370)
  t564 = extract<39:32>(v3370)
  t565 = extract<31:24>(v3369)
  t566 = extract<23:16>(v3369)
  t567 = extract<15:8>(v3369)
  t568 = (v3459 - v3468)
  t569 = ((v3476 == 1) ? 0x1 : 0x0)
  t570 = extract<63:56>(v2886)
  t571 = extract<55:48>(v2886)
  t572 = extract<47:40>(v2886)
  t573 = extract<39:32>(v2886)
  t574 = extract<31:24>(v2886)
  t575 = extract<23:16>(v2886)
  t576 = extract<15:8>(v2886)
  t577 = extract<63:56>(v3466)
  t578 = extract<55:48>(v3466)
  t579 = extract<47:40>(v3466)
  t580 = extract<39:32>(v3466)
  t581 = extract<31:24>(v3466)
  t582 = extract<23:16>(v3466)
  t583 = extract<15:8>(v3466)
  t584 = (v3546 - v3564)
  t585 = (v3659 - v3666)
  t586 = ((v3674 == 1) ? 0x1 : 0x0)
  t587 = extract<31:0>(v3678)
  t588 = extract<63:56>(v3768)
  t589 = extract<55:48>(v3768)
  t590 = extract<47:40>(v3768)
  t591 = extract<39:32>(v3768)
  t592 = extract<31:24>(v3768)
  t593 = extract<23:16>(v3768)
  t594 = extract<15:8>(v3768)
  t595 = extract<63:56>(v3789)
  t596 = extract<55:48>(v3789)
  t597 = extract<47:40>(v3789)
  t598 = extract<39:32>(v3789)
  t599 = extract<31:24>(v3789)
  t600 = extract<23:16>(v3789)
  t601 = extract<15:8>(v3789)
  t602 = extract<63:56>(v3821)
  t603 = extract<55:48>(v3821)
  t604 = extract<47:40>(v3821)
  t605 = extract<39:32>(v3821)
  t606 = extract<31:24>(v3821)
  t607 = extract<23:16>(v3821)
  t608 = extract<15:8>(v3821)
  t609 = extract<63:56>(v3847)
  t610 = extract<55:48>(v3847)
  t611 = extract<47:40>(v3847)
  t612 = extract<39:32>(v3847)
  t613 = extract<31:24>(v3847)
  t614 = extract<23:16>(v3847)
  t615 = extract<15:8>(v3847)
  t616 = extract<63:56>(v3860)
  t617 = extract<55:48>(v3860)
  t618 = extract<47:40>(v3860)
  t619 = extract<39:32>(v3860)
  t620 = extract<31:24>(v3860)
  t621 = extract<23:16>(v3860)
  t622 = extract<15:8>(v3860)
  t623 = extract<63:56>(v3912)
  t624 = extract<55:48>(v3912)
  t625 = extract<47:40>(v3912)
  t626 = extract<39:32>(v3912)
  t627 = extract<31:24>(v3912)
  t628 = extract<23:16>(v3912)
  t629 = extract<15:8>(v3912)
  t630 = extract<63:56>(v4895)
  t631 = extract<55:48>(v4895)
  t632 = extract<47:40>(v4895)
  t633 = extract<39:32>(v4895)
  t634 = extract<31:24>(v4895)
  t635 = extract<23:16>(v4895)
  t636 = extract<15:8>(v4895)
  t637 = extract<63:56>(v5265)
  t638 = extract<55:48>(v5265)
  t639 = extract<47:40>(v5265)
  t640 = extract<39:32>(v5265)
  t641 = extract<31:24>(v5265)
  t642 = extract<23:16>(v5265)
  t643 = extract<15:8>(v5265)
  t644 = extract<63:56>(v5741)
  t645 = extract<55:48>(v5741)
  t646 = extract<47:40>(v5741)
  t647 = extract<39:32>(v5741)
  t648 = extract<31:24>(v5741)
  t649 = extract<23:16>(v5741)
  t650 = extract<15:8>(v5741)
  t651 = extract<63:56>(v7442)
  t652 = extract<55:48>(v7442)
  t653 = extract<47:40>(v7442)
  t654 = extract<39:32>(v7442)
  t655 = extract<31:24>(v7442)
  t656 = extract<23:16>(v7442)
  t657 = extract<15:8>(v7442)
  t658 = extract<63:56>(v7590)
  t659 = extract<55:48>(v7590)
  t660 = extract<47:40>(v7590)
  t661 = extract<39:32>(v7590)
  t662 = extract<31:24>(v7590)
  t663 = extract<23:16>(v7590)
  t664 = extract<15:8>(v7590)
  t665 = extract<63:56>(v7598)
  t666 = extract<55:48>(v7598)
  t667 = extract<47:40>(v7598)
  t668 = extract<39:32>(v7598)
  t669 = extract<31:24>(v7598)
  t670 = extract<23:16>(v7598)
  t671 = extract<15:8>(v7598)
  t672 = extract<63:56>(v7690)
  t673 = extract<55:48>(v7690)
  t674 = extract<47:40>(v7690)
  t675 = extract<39:32>(v7690)
  t676 = extract<31:24>(v7690)
  t677 = extract<23:16>(v7690)
  t678 = extract<15:8>(v7690)
  t679 = extract<63:56>(v7879)
  t680 = extract<55:48>(v7879)
  t681 = extract<47:40>(v7879)
  t682 = extract<39:32>(v7879)
  t683 = extract<31:24>(v7879)
  t684 = extract<23:16>(v7879)
  t685 = extract<15:8>(v7879)
  t686 = extract<63:56>(v7897)
  t687 = extract<55:48>(v7897)
  t688 = extract<47:40>(v7897)
  t689 = extract<39:32>(v7897)
  t690 = extract<31:24>(v7897)
  t691 = extract<23:16>(v7897)
  t692 = extract<15:8>(v7897)
  t693 = extract<63:56>(v8513)
  t694 = extract<55:48>(v8513)
  t695 = extract<47:40>(v8513)
  t696 = extract<39:32>(v8513)
  t697 = extract<31:24>(v8513)
  t698 = extract<23:16>(v8513)
  t699 = extract<15:8>(v8513)
  t700 = extract<63:56>(v8559)
  t701 = extract<55:48>(v8559)
  t702 = extract<47:40>(v8559)
  t703 = extract<39:32>(v8559)
  t704 = extract<31:24>(v8559)
  t705 = extract<23:16>(v8559)
  t706 = extract<15:8>(v8559)
  t707 = extract<63:56>(v8910)
  t708 = extract<55:48>(v8910)
  t709 = extract<47:40>(v8910)
  t710 = extract<39:32>(v8910)
  t711 = extract<31:24>(v8910)
  t712 = extract<23:16>(v8910)
  t713 = extract<15:8>(v8910)
  t714 = extract<63:56>(v9094)
  t715 = extract<55:48>(v9094)
  t716 = extract<47:40>(v9094)
  t717 = extract<39:32>(v9094)
  t718 = extract<31:24>(v9094)
  t719 = extract<23:16>(v9094)
  t720 = extract<15:8>(v9094)
  t721 = extract<63:56>(v9649)
  t722 = extract<55:48>(v9649)
  t723 = extract<47:40>(v9649)
  t724 = extract<39:32>(v9649)
  t725 = extract<31:24>(v9649)
  t726 = extract<23:16>(v9649)
  t727 = extract<15:8>(v9649)
  t728 = extract<63:56>(v9532)
  t729 = extract<55:48>(v9532)
  t730 = extract<47:40>(v9532)
  t731 = extract<39:32>(v9532)
  t732 = extract<31:24>(v9532)
  t733 = extract<23:16>(v9532)
  t734 = extract<15:8>(v9532)
  t735 = (v9724 - v9731)
  t736 = (extract<31:0>(v9768) & extract<31:0>(v9842))
  t737 = extract<63:56>(v9845)
  t738 = extract<55:48>(v9845)
  t739 = extract<47:40>(v9845)
  t740 = extract<39:32>(v9845)
  t741 = extract<31:24>(v9844)
  t742 = extract<23:16>(v9844)
  t743 = extract<15:8>(v9844)
  t744 = extract<63:56>(v9950)
  t745 = extract<55:48>(v9950)
  t746 = extract<47:40>(v9950)
  t747 = extract<39:32>(v9950)
  t748 = extract<31:24>(v9950)
  t749 = extract<23:16>(v9950)
  t750 = extract<15:8>(v9950)
  t751 = extract<63:56>(v10079)
  t752 = extract<55:48>(v10079)
  t753 = extract<47:40>(v10079)
  t754 = extract<39:32>(v10079)
  t755 = extract<31:24>(v10079)
  t756 = extract<23:16>(v10079)
  t757 = extract<15:8>(v10079)
  t758 = extract<63:56>(v10166)
  t759 = extract<55:48>(v10166)
  t760 = extract<47:40>(v10166)
  t761 = extract<39:32>(v10166)
  t762 = extract<31:24>(v10166)
  t763 = extract<23:16>(v10166)
  t764 = extract<15:8>(v10166)
  t765 = (0x1 & ((v10084 == 1) ? 0x1 : 0x0))
  t766 = zext<?>(v10188)
  t767 = (extract<31:0>(v10186) & v10189)
  t768 = extract<63:56>(v10193)
  t769 = extract<55:48>(v10193)
  t770 = extract<47:40>(v10193)
  t771 = extract<39:32>(v10193)
  t772 = extract<31:24>(v10192)
  t773 = extract<23:16>(v10192)
  t774 = extract<15:8>(v10192)
  t775 = extract<63:56>(v10999)
  t776 = extract<55:48>(v10999)
  t777 = extract<47:40>(v10999)
  t778 = extract<39:32>(v10999)
  t779 = extract<31:24>(v10999)
  t780 = extract<23:16>(v10999)
  t781 = extract<15:8>(v10999)
  t782 = extract<63:56>(v11014)
  t783 = extract<55:48>(v11014)
  t784 = extract<47:40>(v11014)
  t785 = extract<39:32>(v11014)
  t786 = extract<31:24>(v11014)
  t787 = extract<23:16>(v11014)
  t788 = extract<15:8>(v11014)
  t789 = extract<63:56>(v11029)
  t790 = extract<55:48>(v11029)
  t791 = extract<47:40>(v11029)
  t792 = extract<39:32>(v11029)
  t793 = extract<31:24>(v11029)
  t794 = extract<23:16>(v11029)
  t795 = extract<15:8>(v11029)
  t796 = extract<63:56>(v11042)
  t797 = extract<55:48>(v11042)
  t798 = extract<47:40>(v11042)
  t799 = extract<39:32>(v11042)
  t800 = extract<31:24>(v11042)
  t801 = extract<23:16>(v11042)
  t802 = extract<15:8>(v11042)
  t803 = extract<63:56>(v11055)
  t804 = extract<55:48>(v11055)
  t805 = extract<47:40>(v11055)
  t806 = extract<39:32>(v11055)
  t807 = extract<31:24>(v11055)
  t808 = extract<23:16>(v11055)
  t809 = extract<15:8>(v11055)
  t810 = extract<63:56>(v11081)
  t811 = extract<55:48>(v11081)
  t812 = extract<47:40>(v11081)
  t813 = extract<39:32>(v11081)
  t814 = extract<31:24>(v11081)
  t815 = extract<23:16>(v11081)
  t816 = extract<15:8>(v11081)
  t817 = extract<63:56>(v11108)
  t818 = extract<55:48>(v11108)
  t819 = extract<47:40>(v11108)
  t820 = extract<39:32>(v11108)
  t821 = extract<31:24>(v11108)
  t822 = extract<23:16>(v11108)
  t823 = extract<15:8>(v11108)
  t824 = extract<63:56>(v11599)
  t825 = extract<55:48>(v11599)
  t826 = extract<47:40>(v11599)
  t827 = extract<39:32>(v11599)
  t828 = extract<31:24>(v11599)
  t829 = extract<23:16>(v11599)
  t830 = extract<15:8>(v11599)
  t831 = extract<63:56>(v11717)
  t832 = extract<55:48>(v11717)
  t833 = extract<47:40>(v11717)
  t834 = extract<39:32>(v11717)
  t835 = extract<31:24>(v11717)
  t836 = extract<23:16>(v11717)
  t837 = extract<15:8>(v11717)
  t838 = extract<63:56>(v11787)
  t839 = extract<55:48>(v11787)
  t840 = extract<47:40>(v11787)
  t841 = extract<39:32>(v11787)
  t842 = extract<31:24>(v11787)
  t843 = extract<23:16>(v11787)
  t844 = extract<15:8>(v11787)
  t845 = (((v11761 == 0) ? 0x1 : 0x0) & 0x8e)
  t846 = zext<?>(v11816)
  t847 = extract<63:56>(v11930)
  t848 = extract<55:48>(v11930)
  t849 = extract<47:40>(v11930)
  t850 = extract<39:32>(v11930)
  t851 = extract<31:24>(v11930)
  t852 = extract<23:16>(v11930)
  t853 = extract<15:8>(v11930)
  t854 = extract<63:56>(v11949)
  t855 = extract<55:48>(v11949)
  t856 = extract<47:40>(v11949)
  t857 = extract<39:32>(v11949)
  t858 = extract<31:24>(v11949)
  t859 = extract<23:16>(v11949)
  t860 = extract<15:8>(v11949)
  t861 = extract<63:56>(v12161)
  t862 = extract<55:48>(v12161)
  t863 = extract<47:40>(v12161)
  t864 = extract<39:32>(v12161)
  t865 = extract<31:24>(v12161)
  t866 = extract<23:16>(v12161)
  t867 = extract<15:8>(v12161)
  t868 = extract<63:56>(v12390)
  t869 = extract<55:48>(v12390)
  t870 = extract<47:40>(v12390)
  t871 = extract<31:24>(v12390)
  t872 = extract<23:16>(v12390)
  t873 = extract<15:8>(v12390)
  t874 = extract<63:56>(v12409)
  t875 = extract<55:48>(v12409)
  t876 = extract<47:40>(v12409)
  t877 = extract<39:32>(v12409)
  t878 = extract<31:24>(v12409)
  t879 = extract<23:16>(v12409)
  t880 = extract<15:8>(v12409)
  t881 = extract<63:56>(v12666)
  t882 = extract<55:48>(v12666)
  t883 = extract<47:40>(v12666)
  t884 = extract<39:32>(v12666)
  t885 = extract<31:24>(v12666)
  t886 = extract<23:16>(v12666)
  t887 = extract<15:8>(v12666)
  t888 = extract<63:56>(v12672)
  t889 = extract<55:48>(v12672)
  t890 = extract<47:40>(v12672)
  t891 = extract<39:32>(v12672)
  t892 = extract<31:24>(v12672)
  t893 = extract<23:16>(v12672)
  t894 = extract<15:8>(v12672)
  t895 = extract<63:56>(v12678)
  t896 = extract<55:48>(v12678)
  t897 = extract<47:40>(v12678)
  t898 = extract<39:32>(v12678)
  t899 = extract<31:24>(v12678)
  t900 = extract<23:16>(v12678)
  t901 = extract<15:8>(v12678)
  t902 = extract<63:56>(v12686)
  t903 = extract<55:48>(v12686)
  t904 = extract<47:40>(v12686)
  t905 = extract<39:32>(v12686)
  t906 = extract<31:24>(v12686)
  t907 = extract<23:16>(v12686)
  t908 = extract<15:8>(v12686)
  t909 = extract<63:56>(v12716)
  t910 = extract<55:48>(v12716)
  t911 = extract<47:40>(v12716)
  t912 = extract<39:32>(v12716)
  t913 = extract<31:24>(v12716)
  t914 = extract<23:16>(v12716)
  t915 = extract<15:8>(v12716)
  t916 = extract<63:56>(v12696)
  t917 = extract<55:48>(v12696)
  t918 = extract<47:40>(v12696)
  t919 = extract<39:32>(v12696)
  t920 = extract<31:24>(v12696)
  t921 = extract<23:16>(v12696)
  t922 = extract<15:8>(v12696)
  t923 = extract<63:56>(v12700)
  t924 = extract<55:48>(v12700)
  t925 = extract<47:40>(v12700)
  t926 = extract<39:32>(v12700)
  t927 = extract<31:24>(v12700)
  t928 = extract<23:16>(v12700)
  t929 = extract<15:8>(v12700)
  t930 = extract<63:56>(v12702)
  t931 = extract<55:48>(v12702)
  t932 = extract<47:40>(v12702)
  t933 = extract<39:32>(v12702)
  t934 = extract<31:24>(v12702)
  t935 = extract<23:16>(v12702)
  t936 = extract<15:8>(v12702)
  t937 = extract<63:56>(v12708)
  t938 = extract<55:48>(v12708)
  t939 = extract<47:40>(v12708)
  t940 = extract<39:32>(v12708)
  t941 = extract<31:24>(v12708)
  t942 = extract<23:16>(v12708)
  t943 = extract<15:8>(v12708)
  t944 = extract<63:56>(v13104)
  t945 = extract<55:48>(v13104)
  t946 = extract<47:40>(v13104)
  t947 = extract<39:32>(v13104)
  t948 = extract<31:24>(v13104)
  t949 = extract<23:16>(v13104)
  t950 = extract<15:8>(v13104)
  t951 = extract<63:56>(v12718)
  t952 = extract<55:48>(v12718)
  t953 = extract<47:40>(v12718)
  t954 = extract<39:32>(v12718)
  t955 = extract<31:24>(v12718)
  t956 = extract<23:16>(v12718)
  t957 = extract<15:8>(v12718)
  t958 = extract<63:56>(v12722)
  t959 = extract<55:48>(v12722)
  t960 = extract<47:40>(v12722)
  t961 = extract<39:32>(v12722)
  t962 = extract<31:24>(v12722)
  t963 = extract<23:16>(v12722)
  t964 = extract<15:8>(v12722)
  t965 = extract<63:56>(v13539)
  t966 = extract<55:48>(v13539)
  t967 = extract<47:40>(v13539)
  t968 = extract<39:32>(v13539)
  t969 = extract<31:24>(v13539)
  t970 = extract<23:16>(v13539)
  t971 = extract<15:8>(v13539)
  t972 = extract<63:56>(v14186)
  t973 = extract<55:48>(v14186)
  t974 = extract<47:40>(v14186)
  t975 = extract<39:32>(v14186)
  t976 = extract<31:24>(v14186)
  t977 = extract<23:16>(v14186)
  t978 = extract<15:8>(v14186)
  t979 = extract<63:56>(v14199)
  t980 = extract<55:48>(v14199)
  t981 = extract<47:40>(v14199)
  t982 = extract<39:32>(v14199)
  t983 = extract<31:24>(v14199)
  t984 = extract<23:16>(v14199)
  t985 = extract<15:8>(v14199)
  t986 = extract<63:56>(v14214)
  t987 = extract<55:48>(v14214)
  t988 = extract<47:40>(v14214)
  t989 = extract<39:32>(v14214)
  t990 = extract<31:24>(v14214)
  t991 = extract<23:16>(v14214)
  t992 = extract<15:8>(v14214)
  t993 = extract<63:56>(v14227)
  t994 = extract<55:48>(v14227)
  t995 = extract<47:40>(v14227)
  t996 = extract<39:32>(v14227)
  t997 = extract<31:24>(v14227)
  t998 = extract<23:16>(v14227)
  t999 = extract<15:8>(v14227)
  t1000 = extract<63:56>(v14240)
  t1001 = extract<55:48>(v14240)
  t1002 = extract<47:40>(v14240)
  t1003 = extract<39:32>(v14240)
  t1004 = extract<31:24>(v14240)
  t1005 = extract<23:16>(v14240)
  t1006 = extract<15:8>(v14240)
  t1007 = extract<63:56>(v15286)
  t1008 = extract<55:48>(v15286)
  t1009 = extract<47:40>(v15286)
  t1010 = extract<39:32>(v15286)
  t1011 = extract<31:24>(v15286)
  t1012 = extract<23:16>(v15286)
  t1013 = extract<15:8>(v15286)
  t1014 = extract<63:56>(v15528)
  t1015 = extract<55:48>(v15528)
  t1016 = extract<47:40>(v15528)
  t1017 = extract<39:32>(v15528)
  t1018 = extract<31:24>(v15528)
  t1019 = extract<23:16>(v15528)
  t1020 = extract<15:8>(v15528)
  t1021 = extract<63:56>(v15616)
  t1022 = extract<55:48>(v15616)
  t1023 = extract<47:40>(v15616)
  t1024 = extract<39:32>(v15616)
  t1025 = extract<31:24>(v15616)
  t1026 = extract<23:16>(v15616)
  t1027 = extract<15:8>(v15616)
  t1028 = extract<63:56>(v18238)
  t1029 = extract<55:48>(v18238)
  t1030 = extract<47:40>(v18238)
  t1031 = extract<39:32>(v18238)
  t1032 = extract<31:24>(v18238)
  t1033 = extract<23:16>(v18238)
  t1034 = extract<15:8>(v18238)
  t1035 = extract<63:56>(v18478)
  t1036 = extract<55:48>(v18478)
  t1037 = extract<47:40>(v18478)
  t1038 = extract<39:32>(v18478)
  t1039 = extract<31:24>(v18478)
  t1040 = extract<23:16>(v18478)
  t1041 = extract<15:8>(v18478)
  t1042 = extract<63:56>(v18570)
  t1043 = extract<55:48>(v18570)
  t1044 = extract<47:40>(v18570)
  t1045 = extract<39:32>(v18570)
  t1046 = extract<31:24>(v18570)
  t1047 = extract<23:16>(v18570)
  t1048 = extract<15:8>(v18570)
  t1049 = extract<63:56>(v18912)
  t1050 = extract<55:48>(v18912)
  t1051 = extract<47:40>(v18912)
  t1052 = extract<39:32>(v18912)
  t1053 = extract<31:24>(v18912)
  t1054 = extract<23:16>(v18912)
  t1055 = extract<15:8>(v18912)
  t1056 = extract<63:56>(v19219)
  t1057 = extract<55:48>(v19219)
  t1058 = extract<47:40>(v19219)
  t1059 = extract<39:32>(v19219)
  t1060 = extract<31:24>(v19219)
  t1061 = extract<23:16>(v19219)
  t1062 = extract<15:8>(v19219)
  t1063 = extract<63:56>(v19225)
  t1064 = extract<55:48>(v19225)
  t1065 = extract<47:40>(v19225)
  t1066 = extract<39:32>(v19225)
  t1067 = extract<31:24>(v19225)
  t1068 = extract<23:16>(v19225)
  t1069 = extract<15:8>(v19225)
  t1070 = extract<63:56>(v19231)
  t1071 = extract<55:48>(v19231)
  t1072 = extract<47:40>(v19231)
  t1073 = extract<39:32>(v19231)
  t1074 = extract<31:24>(v19231)
  t1075 = extract<23:16>(v19231)
  t1076 = extract<15:8>(v19231)
  t1077 = extract<63:56>(v19239)
  t1078 = extract<55:48>(v19239)
  t1079 = extract<47:40>(v19239)
  t1080 = extract<39:32>(v19239)
  t1081 = extract<31:24>(v19239)
  t1082 = extract<23:16>(v19239)
  t1083 = extract<15:8>(v19239)
  t1084 = extract<63:56>(v19269)
  t1085 = extract<55:48>(v19269)
  t1086 = extract<47:40>(v19269)
  t1087 = extract<39:32>(v19269)
  t1088 = extract<31:24>(v19269)
  t1089 = extract<23:16>(v19269)
  t1090 = extract<15:8>(v19269)
  t1091 = extract<63:56>(v19249)
  t1092 = extract<55:48>(v19249)
  t1093 = extract<47:40>(v19249)
  t1094 = extract<39:32>(v19249)
  t1095 = extract<31:24>(v19249)
  t1096 = extract<23:16>(v19249)
  t1097 = extract<15:8>(v19249)
  t1098 = extract<63:56>(v19253)
  t1099 = extract<55:48>(v19253)
  t1100 = extract<47:40>(v19253)
  t1101 = extract<39:32>(v19253)
  t1102 = extract<31:24>(v19253)
  t1103 = extract<23:16>(v19253)
  t1104 = extract<15:8>(v19253)
  t1105 = extract<63:56>(v19255)
  t1106 = extract<55:48>(v19255)
  t1107 = extract<47:40>(v19255)
  t1108 = extract<39:32>(v19255)
  t1109 = extract<31:24>(v19255)
  t1110 = extract<23:16>(v19255)
  t1111 = extract<15:8>(v19255)
  t1112 = extract<63:56>(v19261)
  t1113 = extract<55:48>(v19261)
  t1114 = extract<47:40>(v19261)
  t1115 = extract<39:32>(v19261)
  t1116 = extract<31:24>(v19261)
  t1117 = extract<23:16>(v19261)
  t1118 = extract<15:8>(v19261)
  t1119 = extract<63:56>(v19657)
  t1120 = extract<55:48>(v19657)
  t1121 = extract<47:40>(v19657)
  t1122 = extract<39:32>(v19657)
  t1123 = extract<31:24>(v19657)
  t1124 = extract<23:16>(v19657)
  t1125 = extract<15:8>(v19657)
  t1126 = extract<63:56>(v19271)
  t1127 = extract<55:48>(v19271)
  t1128 = extract<47:40>(v19271)
  t1129 = extract<39:32>(v19271)
  t1130 = extract<31:24>(v19271)
  t1131 = extract<23:16>(v19271)
  t1132 = extract<15:8>(v19271)
  t1133 = extract<63:56>(v19275)
  t1134 = extract<55:48>(v19275)
  t1135 = extract<47:40>(v19275)
  t1136 = extract<39:32>(v19275)
  t1137 = extract<31:24>(v19275)
  t1138 = extract<23:16>(v19275)
  t1139 = extract<15:8>(v19275)
  t1140 = extract<63:56>(v20496)
  t1141 = extract<55:48>(v20496)
  t1142 = extract<47:40>(v20496)
  t1143 = extract<39:32>(v20496)
  t1144 = extract<31:24>(v20496)
  t1145 = extract<23:16>(v20496)
  t1146 = extract<15:8>(v20496)
  t1147 = extract<63:56>(v20509)
  t1148 = extract<55:48>(v20509)
  t1149 = extract<47:40>(v20509)
  t1150 = extract<39:32>(v20509)
  t1151 = extract<31:24>(v20509)
  t1152 = extract<23:16>(v20509)
  t1153 = extract<15:8>(v20509)
  t1154 = extract<63:56>(v20815)
  t1155 = extract<55:48>(v20815)
  t1156 = extract<47:40>(v20815)
  t1157 = extract<39:32>(v20815)
  t1158 = extract<31:24>(v20815)
  t1159 = extract<23:16>(v20815)
  t1160 = extract<15:8>(v20815)
  t1161 = extract<63:56>(v20830)
  t1162 = extract<55:48>(v20830)
  t1163 = extract<47:40>(v20830)
  t1164 = extract<39:32>(v20830)
  t1165 = extract<31:24>(v20830)
  t1166 = extract<23:16>(v20830)
  t1167 = extract<15:8>(v20830)
  t1168 = extract<63:56>(v20847)
  t1169 = extract<55:48>(v20847)
  t1170 = extract<47:40>(v20847)
  t1171 = extract<39:32>(v20847)
  t1172 = extract<31:24>(v20847)
  t1173 = extract<23:16>(v20847)
  t1174 = extract<15:8>(v20847)
  t1175 = extract<63:56>(v20868)
  t1176 = extract<55:48>(v20868)
  t1177 = extract<47:40>(v20868)
  t1178 = extract<39:32>(v20868)
  t1179 = extract<31:24>(v20868)
  t1180 = extract<23:16>(v20868)
  t1181 = extract<15:8>(v20868)
  t1182 = extract<63:56>(v21082)
  t1183 = extract<55:48>(v21082)
  t1184 = extract<47:40>(v21082)
  t1185 = extract<39:32>(v21082)
  t1186 = extract<31:24>(v21082)
  t1187 = extract<23:16>(v21082)
  t1188 = extract<15:8>(v21082)
  t1189 = extract<63:56>(v21121)
  t1190 = extract<55:48>(v21121)
  t1191 = extract<47:40>(v21121)
  t1192 = extract<39:32>(v21121)
  t1193 = extract<31:24>(v21121)
  t1194 = extract<23:16>(v21121)
  t1195 = extract<15:8>(v21121)
  t1196 = extract<63:56>(v21134)
  t1197 = extract<55:48>(v21134)
  t1198 = extract<47:40>(v21134)
  t1199 = extract<39:32>(v21134)
  t1200 = extract<31:24>(v21134)
  t1201 = extract<23:16>(v21134)
  t1202 = extract<15:8>(v21134)
  t1203 = extract<63:56>(v21147)
  t1204 = extract<55:48>(v21147)
  t1205 = extract<47:40>(v21147)
  t1206 = extract<39:32>(v21147)
  t1207 = extract<31:24>(v21147)
  t1208 = extract<23:16>(v21147)
  t1209 = extract<15:8>(v21147)
  t1210 = extract<63:56>(v21160)
  t1211 = extract<55:48>(v21160)
  t1212 = extract<47:40>(v21160)
  t1213 = extract<39:32>(v21160)
  t1214 = extract<31:24>(v21160)
  t1215 = extract<23:16>(v21160)
  t1216 = extract<15:8>(v21160)
  t1217 = extract<63:56>(v21774)
  t1218 = extract<55:48>(v21774)
  t1219 = extract<47:40>(v21774)
  t1220 = extract<39:32>(v21774)
  t1221 = extract<31:24>(v21774)
  t1222 = extract<23:16>(v21774)
  t1223 = extract<15:8>(v21774)
  t1224 = extract<63:56>(v22005)
  t1225 = extract<55:48>(v22005)
  t1226 = extract<47:40>(v22005)
  t1227 = extract<39:32>(v22005)
  t1228 = extract<31:24>(v22005)
  t1229 = extract<23:16>(v22005)
  t1230 = extract<15:8>(v22005)
  t1231 = extract<63:56>(v23602)
  t1232 = extract<55:48>(v23602)
  t1233 = extract<47:40>(v23602)
  t1234 = extract<39:32>(v23602)
  t1235 = extract<31:24>(v23602)
  t1236 = extract<23:16>(v23602)
  t1237 = extract<15:8>(v23602)
  t1238 = extract<63:56>(v23767)
  t1239 = extract<55:48>(v23767)
  t1240 = extract<47:40>(v23767)
  t1241 = extract<39:32>(v23767)
  t1242 = extract<31:24>(v23767)
  t1243 = extract<23:16>(v23767)
  t1244 = extract<15:8>(v23767)
  t1245 = (extract<31:0>(v23799) >> 0x9)
  t1246 = (v23801 & 0xff8)
  t1247 = extract<63:56>(v23874)
  t1248 = extract<55:48>(v23874)
  t1249 = extract<47:40>(v23874)
  t1250 = extract<39:32>(v23874)
  t1251 = extract<31:24>(v23874)
  t1252 = extract<23:16>(v23874)
  t1253 = extract<15:8>(v23874)
  t1254 = (v23809 & 0x3fffffff)
  t1255 = zext<?>(v24021)
  t1256 = (v24029 & 0x3fffffff)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142904546: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14079d492: mov rbp, rsp
    rbp = v2770;

    // 0x14079d49c: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14079d4a4: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14079d4e0: mov r10, rdi
    r10 = v2841;

    // 0x14079d4fd: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x14079d518: mov r8, rdi
    r8 = v2905;

    // 0x14079d52d: sub rcx, rsi
    rcx = t1;

    // 0x14079d534: sub rcx, r14
    rcx = t2;

    // 0x14079d541: add rax, rcx
    rax = t3;

    // 0x14079d544: or r8, r10
    r8 = v2843;

    // 0x14079d54f: add r14, rsi
    r14 = t4;

    // 0x14079d55c: mov r11, r9
    r11 = v2886;

    // 0x14079d55f: xor r11, r10
    r11 = t5;

    // 0x14079d562: imul r11, r10
    r11 = t6;

    // 0x14079d566: mov rcx, r11
    rcx = v3011;

    // 0x14079d569: shr rcx, 0x3c
    rcx = t7;

    // 0x14079d56d: mov rdx, r11
    rdx = v3011;

    // 0x14079d570: shr rdx, 0x20
    rdx = t8;

    // 0x14079d574: shr rdx, cl
    rdx = t9;

    // 0x14079d577: add r14, rax
    r14 = v2992;

    // 0x14079d57a: xor rdx, r11
    rdx = t10;

    // 0x14079d57d: imul rdx, r10
    rdx = t11;

    // 0x14079d58b: mov r10, r9
    r10 = v2886;

    // 0x14079d58e: xor r10, rax
    r10 = t12;

    // 0x14079d591: imul r10, rax
    r10 = t13;

    // 0x14079d595: mov rcx, r10
    rcx = v3070;

    // 0x14079d598: shr rcx, 0x3c
    rcx = t14;

    // 0x14079d59c: mov r11, r10
    r11 = v3070;

    // 0x14079d59f: shr r11, 0x20
    r11 = t15;

    // 0x14079d5a3: shr r11, cl
    r11 = t16;

    // 0x14079d5a6: xor r11, r10
    r11 = t17;

    // 0x14079d5a9: imul r11, rax
    r11 = t18;

    // 0x14079d5ad: xor r11, rdx
    r11 = t19;

    // 0x14079d5ba: xor r10, r11
    r10 = t20;

    // 0x14079d5c7: mov r11, r9
    r11 = v2886;

    // 0x14079d5ca: xor r11, rax
    r11 = t21;

    // 0x14079d5cd: imul r11, rax
    r11 = t22;

    // 0x14079d5d1: mov rcx, r11
    rcx = v3137;

    // 0x14079d5d4: shr rcx, 0x3c
    rcx = t23;

    // 0x14079d5d8: mov rbx, r11
    rbx = v3137;

    // 0x14079d5db: shr rbx, 0x20
    rbx = t24;

    // 0x14079d5df: shr rbx, cl
    rbx = t25;

    // 0x14079d5e2: xor rbx, r11
    rbx = t26;

    // 0x14079d5e5: imul rbx, rax
    rbx = t27;

    // 0x14079d5f3: mov r8, r15
    r8 = v2794;

    // 0x14079d605: xor rbx, rdx
    rbx = t28;

    // 0x14079d619: xor rcx, rbx
    rcx = t29;

    // 0x14079d61e: or rcx, r10
    rcx = t30;

    // 0x14079d621: sete al
    rax = t31;

    // 0x14079d62e: mov r11, r9
    r11 = v2886;

    // 0x14079d631: xor r11, r10
    r11 = t32;

    // 0x14079d634: imul r11, r10
    r11 = t33;

    // 0x14079d638: mov rcx, r11
    rcx = v3261;

    // 0x14079d63b: shr rcx, 0x3c
    rcx = t34;

    // 0x14079d63f: mov rbx, r11
    rbx = v3261;

    // 0x14079d642: shr rbx, 0x20
    rbx = t35;

    // 0x14079d646: shr rbx, cl
    rbx = t36;

    // 0x14079d649: xor rbx, r11
    rbx = t37;

    // 0x14079d64c: imul rbx, r10
    rbx = t38;

    // 0x14079d650: xor rbx, rdx
    rbx = t39;

    // 0x14079d663: sete r10b
    r10 = t40;

    // 0x14079d667: mov r15, r10
    r15 = v3325;

    // 0x14079d674: mov rbx, r9
    rbx = v2886;

    // 0x14079d677: xor rbx, r11
    rbx = t41;

    // 0x14079d67a: imul rbx, r11
    rbx = t42;

    // 0x14079d67e: mov rcx, rbx
    rcx = v3340;

    // 0x14079d681: shr rcx, 0x3c
    rcx = t43;

    // 0x14079d685: mov r10, rbx
    r10 = v3340;

    // 0x14079d688: shr r10, 0x20
    r10 = t44;

    // 0x14079d68c: shr r10, cl
    r10 = t45;

    // 0x14079d68f: and r15d, eax
    r15 = t46;

    // 0x14079d696: xor r10, rbx
    r10 = t47;

    // 0x14079d699: imul r10, r11
    r10 = t48;

    // 0x14079d6a7: mov r11, r9
    r11 = v2886;

    // 0x14079d6aa: xor r11, rax
    r11 = t49;

    // 0x14079d6ad: imul r11, rax
    r11 = t50;

    // 0x14079d6b1: mov rcx, r11
    rcx = v3410;

    // 0x14079d6b4: shr rcx, 0x3c
    rcx = t51;

    // 0x14079d6b8: mov rsi, r11
    rsi = v3410;

    // 0x14079d6bb: shr rsi, 0x20
    rsi = t52;

    // 0x14079d6bf: shr rsi, cl
    rsi = t53;

    // 0x14079d6c2: xor rsi, r11
    rsi = t54;

    // 0x14079d6c5: imul rsi, rax
    rsi = t55;

    // 0x14079d6d0: xor r10, rsi
    r10 = t56;

    // 0x14079d6d3: mov rax, rsi
    rax = v3446;

    // 0x14079d6e3: sete sil
    rsi = t57;

    // 0x14079d6f5: mov r11, r9
    r11 = v2886;

    // 0x14079d6ff: xor r11, r10
    r11 = t58;

    // 0x14079d702: imul r11, r10
    r11 = t59;

    // 0x14079d706: mov rcx, r11
    rcx = v3506;

    // 0x14079d709: shr rcx, 0x3c
    rcx = t60;

    // 0x14079d70d: mov rbx, r11
    rbx = v3506;

    // 0x14079d710: shr rbx, 0x20
    rbx = t61;

    // 0x14079d714: shr rbx, cl
    rbx = t62;

    // 0x14079d717: xor rbx, r11
    rbx = t63;

    // 0x14079d71a: imul rbx, r10
    rbx = t64;

    // 0x14079d71e: xor rbx, rax
    rbx = t65;

    // 0x14079d738: sete r10b
    r10 = t66;

    // 0x14079d74d: mov r11, r9
    r11 = v2886;

    // 0x14079d750: xor r11, rdx
    r11 = t67;

    // 0x14079d753: imul r11, rdx
    r11 = t68;

    // 0x14079d757: mov rcx, r11
    rcx = v3605;

    // 0x14079d75a: shr rcx, 0x3c
    rcx = t69;

    // 0x14079d75e: mov rbx, r11
    rbx = v3605;

    // 0x14079d761: shr rbx, 0x20
    rbx = t70;

    // 0x14079d765: shr rbx, cl
    rbx = t71;

    // 0x14079d768: xor rbx, r11
    rbx = t72;

    // 0x14079d76b: imul rbx, rdx
    rbx = t73;

    // 0x14079d76f: and sil, r10b
    rsi = t74;

    // 0x14079d772: and sil, byte ptr [rbp - 0x30]
    rsi = t75;

    // 0x14079d776: xor rbx, rax
    rbx = t76;

    // 0x14079d78b: sete al
    rax = t77;

    // 0x14079d7b6: or r13, rax
    r13 = v2822;

    // 0x14079d7b9: or r13, rcx
    r13 = v3738;

    // 0x14079d7c6: imul rax, r13
    rax = v3752;

    // 0x14079d7d7: imul rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14079d7f1: imul rax, r15
    rax = t78;

    // 0x14079d7f5: add rax, qword ptr [r12 + 0xc0]
    rax = t79;

    // 0x14079d804: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14079d80f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14079d827: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14079d833: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14079d860: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14079d86f: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14079d897: mov r14, r8
    r14 = v3179;

    // 0x14079d89d: mov r9, qword ptr [rbp - 0x10]
    r9 = v2933;

    // 0x14079d8a1: mov rcx, r9
    rcx = v3943;

    // 0x14079d8a4: sub rcx, rax
    rcx = t80;

    // 0x14079d8b1: add rdx, rcx
    rdx = t81;

    // 0x14079d8b4: mov r13, qword ptr [rbp - 0x20]
    r13 = v2970;

    // 0x14079d8bc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2792;

    // 0x14079d8c0: add rax, rdi
    rax = t82;

    // 0x14079d8c3: add rax, rdx
    rax = v3973;

    // 0x14079d8e5: mov rcx, r9
    rcx = v3943;

    // 0x14079d8e8: sub rcx, rax
    rcx = t83;

    // 0x14079d8f5: add rdx, rcx
    rdx = t84;

    // 0x14079d8fc: add rax, rdi
    rax = t85;

    // 0x14079d8ff: add rax, rdx
    rax = v4037;

    // 0x14079d933: mov rdi, rsi
    rdi = v3991;

    // 0x14079d93c: mov r15, rdi
    r15 = v4132;

    // 0x14079d951: mov r10, rsi
    r10 = v3991;

    // 0x14079d954: mov r8, rsi
    r8 = v3991;

    // 0x14079d999: mov r11, r8
    r11 = v4174;

    // 0x14079d9a0: mov r12, r11
    r12 = v4292;

    // 0x14079d9a7: mov r11, r8
    r11 = v4174;

    // 0x14079da1e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2933;

    // 0x14079da22: mov rcx, rdi
    rcx = v4495;

    // 0x14079da25: sub rcx, rax
    rcx = t86;

    // 0x14079da32: add rdx, rcx
    rdx = t87;

    // 0x14079da39: mov r9, qword ptr [rbp - 0x50]
    r9 = v2792;

    // 0x14079da3d: add rax, r9
    rax = t88;

    // 0x14079da40: add rax, rdx
    rax = v4523;

    // 0x14079da70: mov r13, qword ptr [rbp - 0x48]
    r13 = v4176;

    // 0x14079da8c: mov r8, qword ptr [rbp - 0x40]
    r8 = v4132;

    // 0x14079daaf: mov r12, qword ptr [rbp - 0x28]
    r12 = v4314;

    // 0x14079dae8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4292;

    // 0x14079db19: sub rdi, r10
    rdi = t89;

    // 0x14079db26: add rsi, rdi
    rsi = t90;

    // 0x14079db2e: add r10, r9
    r10 = t91;

    // 0x14079db31: add r10, rsi
    r10 = v4887;

    // 0x14079db40: mov r10, qword ptr [rbp - 0x80]
    r10 = v4174;

    // 0x14079dbd1: mov r12, qword ptr [rbp - 0x18]
    r12 = v4292;

    // 0x14079dc00: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3179;

    // 0x14079dc07: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2933;

    // 0x14079dc0b: sub rcx, rdx
    rcx = t92;

    // 0x14079dc18: add rax, rcx
    rax = t93;

    // 0x14079dc20: mov r11, r9
    r11 = v4521;

    // 0x14079dc23: add rdx, r9
    rdx = t94;

    // 0x14079dc26: add rdx, rax
    rdx = v5257;

    // 0x14079dc2d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4174;

    // 0x14079dc98: mov rax, qword ptr [rbp - 0x28]
    rax = v4314;

    // 0x14079dd07: mov rdi, rcx
    rdi = v5615;

    // 0x14079dd15: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3188;

    // 0x14079dd36: mov rdx, r11
    rdx = v5255;

    // 0x14079dd39: sub rdx, rsi
    rdx = t95;

    // 0x14079dd3c: add rdx, rcx
    rdx = t96;

    // 0x14079dd3f: imul rdi, rax
    rdi = v5644;

    // 0x14079dd43: sub rdx, rdi
    rdx = t97;

    // 0x14079dd50: add rcx, rdx
    rcx = t98;

    // 0x14079dd59: imul rcx, qword ptr [rbp - 0x68]
    rcx = v5693;

    // 0x14079dd5e: sub rax, rcx
    rax = t99;

    // 0x14079dd61: add rdi, rcx
    rdi = t100;

    // 0x14079dd69: add rdi, rax
    rdi = v5729;

    // 0x14079dd75: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3899;

    // 0x14079dd7c: mov rcx, r11
    rcx = v5762;

    // 0x14079dd82: mov r13, r11
    r13 = v5762;

    // 0x14079dd93: mov r8, rsi
    r8 = v5789;

    // 0x14079dda1: mov rdx, rdi
    rdx = v5802;

    // 0x14079ddaf: add rdx, rbx
    rdx = v5815;

    // 0x14079ddb2: mov r10, rdx
    r10 = v5819;

    // 0x14079ddb5: add rdx, r8
    rdx = v5795;

    // 0x14079ddd5: add rax, rax
    rax = v5855;

    // 0x14079dde2: add rdx, r12
    rdx = v5870;

    // 0x14079dde5: mov r8, rdx
    r8 = v5872;

    // 0x14079dde8: sub rdx, rax
    rdx = v5872;

    // 0x14079de20: mov r11, r9
    r11 = v5846;

    // 0x14079de67: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4174;

    // 0x14079de8c: mov r13, rsi
    r13 = v6104;

    // 0x14079de96: mov r8, qword ptr [rbp - 0x48]
    r8 = v4176;

    // 0x14079deab: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4132;

    // 0x14079debf: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4895;

    // 0x14079decc: mov rdi, rsi
    rdi = v6199;

    // 0x14079dee1: mov r9, qword ptr [rbp - 0x28]
    r9 = v4314;

    // 0x14079df06: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4292;

    // 0x14079df17: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5265;

    // 0x14079df3b: mov rbx, r11
    rbx = v6097;

    // 0x14079df4f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2886;

    // 0x14079df56: xor rsi, rax
    rsi = t101;

    // 0x14079df59: imul rsi, rax
    rsi = t102;

    // 0x14079df5d: mov rcx, rsi
    rcx = v6442;

    // 0x14079df60: shr rcx, 0x3c
    rcx = t103;

    // 0x14079df64: mov rdi, rsi
    rdi = v6442;

    // 0x14079df67: shr rdi, 0x20
    rdi = t104;

    // 0x14079df6b: shr rdi, cl
    rdi = t105;

    // 0x14079df6e: xor rdi, rsi
    rdi = t106;

    // 0x14079df71: imul rdi, rax
    rdi = t107;

    // 0x14079df75: xor rdi, qword ptr [rbp - 0x90]
    rdi = t108;

    // 0x14079df86: add rax, rdi
    rax = t109;

    // 0x14079df93: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3834;

    // 0x14079df9a: mov r8, r12
    r8 = v6501;

    // 0x14079dfa4: mov rcx, r8
    rcx = v6512;

    // 0x14079dfab: mov rdi, r8
    rdi = v6512;

    // 0x14079dfbf: mov r10, r12
    r10 = v6501;

    // 0x14079dfc9: mov rcx, r10
    rcx = v6552;

    // 0x14079dfd0: mov r11, r10
    r11 = v6552;

    // 0x14079e002: mov r9, r12
    r9 = v6501;

    // 0x14079e00c: mov rcx, r9
    rcx = v6630;

    // 0x14079e013: mov r11, r9
    r11 = v6630;

    // 0x14079e03e: mov r9, r12
    r9 = v6501;

    // 0x14079e048: mov rcx, r9
    rcx = v6697;

    // 0x14079e04f: mov r11, r9
    r11 = v6697;

    // 0x14079e073: mov r14, qword ptr [rbp - 0x68]
    r14 = v2873;

    // 0x14079e077: imul rdx, r14
    rdx = v6423;

    // 0x14079e07e: imul rax, qword ptr [rbp - 0x70]
    rax = t110;

    // 0x14079e083: mov r11, qword ptr [rbp - 0x20]
    r11 = v5615;

    // 0x14079e08a: mov r8, qword ptr [rbp - 0x78]
    r8 = v3179;

    // 0x14079e09b: sub r9, rax
    r9 = t111;

    // 0x14079e0a5: imul r9, rsi
    r9 = v6793;

    // 0x14079e0b7: mov rsi, rcx
    rsi = v6829;

    // 0x14079e0c8: mov r11, r12
    r11 = v6501;

    // 0x14079e0d2: mov rcx, r11
    rcx = v6860;

    // 0x14079e0d9: mov rbx, r11
    rbx = v6860;

    // 0x14079e0f1: add r9, rax
    r9 = t112;

    // 0x14079e0f4: mov rax, rbx
    rax = v6900;

    // 0x14079e0f7: sub rax, r9
    rax = t113;

    // 0x14079e104: add r15, rax
    r15 = t114;

    // 0x14079e115: mov rdi, r13
    rdi = v6152;

    // 0x14079e118: xor rdi, rax
    rdi = v6950;

    // 0x14079e11f: mov rcx, rdi
    rcx = v6961;

    // 0x14079e126: mov r10, rdi
    r10 = v6961;

    // 0x14079e130: add r15, r9
    r15 = v6918;

    // 0x14079e144: mov r9, r13
    r9 = v6152;

    // 0x14079e147: xor r9, rax
    r9 = v7009;

    // 0x14079e14e: mov rcx, r9
    rcx = v7020;

    // 0x14079e155: mov rdi, r9
    rdi = v7020;

    // 0x14079e176: sub rax, r15
    rax = t115;

    // 0x14079e180: imul rax, rcx
    rax = v7071;

    // 0x14079e1a5: mov r11, r13
    r11 = v6152;

    // 0x14079e1a8: xor r11, r10
    r11 = v7116;

    // 0x14079e1af: mov rcx, r11
    rcx = v7127;

    // 0x14079e1b6: mov rbx, r11
    rbx = v7127;

    // 0x14079e1bd: shr rbx, cl
    rbx = v7142;

    // 0x14079e1eb: mov r10, r13
    r10 = v6152;

    // 0x14079e1ee: xor r10, r9
    r10 = v7196;

    // 0x14079e1f5: mov rcx, r10
    rcx = v7207;

    // 0x14079e1fc: mov r11, r10
    r11 = v7207;

    // 0x14079e210: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5741;

    // 0x14079e248: mov rbx, rsi
    rbx = v7298;

    // 0x14079e255: mov r11, r13
    r11 = v6152;

    // 0x14079e258: xor r11, r9
    r11 = v7307;

    // 0x14079e25f: mov rcx, r11
    rcx = v7318;

    // 0x14079e266: mov r13, r11
    r13 = v7318;

    // 0x14079e27a: mov rcx, r13
    rcx = v7358;

    // 0x14079e27d: sub rcx, r15
    rcx = t116;

    // 0x14079e280: sub rcx, rax
    rcx = t117;

    // 0x14079e28d: add rdi, rcx
    rdi = t118;

    // 0x14079e290: mov r11, qword ptr [rbp - 0x98]
    r11 = v2886;

    // 0x14079e297: xor r11, r9
    r11 = t119;

    // 0x14079e29a: imul r11, r9
    r11 = t120;

    // 0x14079e29e: mov rcx, r11
    rcx = v7402;

    // 0x14079e2a1: shr rcx, 0x3c
    rcx = t121;

    // 0x14079e2a5: mov rsi, r11
    rsi = v7402;

    // 0x14079e2a8: shr rsi, 0x20
    rsi = t122;

    // 0x14079e2ac: shr rsi, cl
    rsi = t123;

    // 0x14079e2af: xor rsi, r11
    rsi = t124;

    // 0x14079e2b2: imul rsi, r9
    rsi = t125;

    // 0x14079e2b6: xor rsi, qword ptr [rbp - 0xe0]
    rsi = t126;

    // 0x14079e2c5: lea rcx, [rax + rdi]
    rcx = v7092;

    // 0x14079e2c9: add rcx, r15
    rcx = t127;

    // 0x14079e2cc: mov r9, rsi
    r9 = v7442;

    // 0x14079e2cf: sub r9, r15
    r9 = t128;

    // 0x14079e2d2: sub r9, rax
    r9 = t129;

    // 0x14079e2d5: sub r9, rdi
    r9 = v7484;

    // 0x14079e2d8: mov r10, r8
    r10 = v6782;

    // 0x14079e2eb: sub rdi, rcx
    rdi = t130;

    // 0x14079e2f5: mov r11, rax
    r11 = v7521;

    // 0x14079e2fc: sub r9, rdi
    r9 = v7492;

    // 0x14079e309: add rax, r9
    rax = t131;

    // 0x14079e30c: add rcx, qword ptr [rbp - 0xc0]
    rcx = t132;

    // 0x14079e313: add rcx, rdi
    rcx = v7558;

    // 0x14079e320: add rsi, rcx
    rsi = t133;

    // 0x14079e323: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3689;

    // 0x14079e32e: add rsi, rax
    rsi = v7576;

    // 0x14079e331: mov r9, rsi
    r9 = v7590;

    // 0x14079e338: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3860;

    // 0x14079e33f: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3821;

    // 0x14079e346: sub rdi, rsi
    rdi = t134;

    // 0x14079e349: or rdx, r11
    rdx = v7527;

    // 0x14079e34c: mov rax, qword ptr [rbp - 0x10]
    rax = v6801;

    // 0x14079e354: or rax, qword ptr [rbp - 0x28]
    rax = v7632;

    // 0x14079e358: or rax, rdx
    rax = v7639;

    // 0x14079e35b: mov r11, rbx
    r11 = v7305;

    // 0x14079e365: or rax, rbx
    rax = v7646;

    // 0x14079e368: imul rax, rdi
    rax = v7615;

    // 0x14079e36c: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2673;

    // 0x14079e376: add rax, rsi
    rax = t135;

    // 0x14079e38a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3834;

    // 0x14079e3ae: mov r9, qword ptr [rbp - 0x120]
    r9 = v2905;

    // 0x14079e3be: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3707;

    // 0x14079e3c8: mov rbx, r9
    rbx = v7749;

    // 0x14079e3d2: or rdi, rdx
    rdi = v7623;

    // 0x14079e3e6: add rcx, rdi
    rcx = v7794;

    // 0x14079e3ed: mov rax, qword ptr [rbp - 0x100]
    rax = v3720;

    // 0x14079e3f4: or rax, r9
    rax = v7749;

    // 0x14079e3f7: or rax, rdx
    rax = v7623;

    // 0x14079e3fe: or rax, r11
    rax = v7653;

    // 0x14079e401: mov rcx, rax
    rcx = v7854;

    // 0x14079e41c: add r11, rax
    r11 = v7869;

    // 0x14079e41f: imul r11, qword ptr [rbp - 0xf8]
    r11 = t136;

    // 0x14079e427: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3912;

    // 0x14079e42e: sub r8, rsi
    r8 = t137;

    // 0x14079e435: add r8, rsi
    r8 = v7611;

    // 0x14079e442: mov rdx, r10
    rdx = v7500;

    // 0x14079e448: mov rax, qword ptr [rbp - 0x108]
    rax = v3886;

    // 0x14079e45c: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3873;

    // 0x14079e47a: mov eax, dword ptr [rbp - 0x9c]
    rax = t138;

    // 0x14079e480: and al, byte ptr [rbp - 1]
    rax = t139;

    // 0x14079e483: mov r10, qword ptr [rbp - 0x30]
    r10 = v2841;

    // 0x14079e487: and al, r10b
    rax = t140;

    // 0x14079e48d: mov r11, qword ptr [rbp - 0x118]
    r11 = v3581;

    // 0x14079e4a5: mov rax, rbx
    rax = v7776;

    // 0x14079e4b3: or rax, r11
    rax = v8006;

    // 0x14079e4bd: or rdx, rsi
    rdx = v8054;

    // 0x14079e4c0: add rax, rcx
    rax = v7909;

    // 0x14079e4c3: adc rdx, rdi
    rdx = v7926;

    // 0x14079e4f5: mov r12, r15
    r12 = v7677;

    // 0x14079e502: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3808;

    // 0x14079e51a: imul rsi, qword ptr [rbp - 0x70]
    rsi = t141;

    // 0x14079e51f: mov r8, qword ptr [rbp - 0x28]
    r8 = v6829;

    // 0x14079e531: add r10, rsi
    r10 = t142;

    // 0x14079e534: mov rax, qword ptr [rbp - 0x10]
    rax = v6801;

    // 0x14079e538: imul r10, rax
    r10 = v8175;

    // 0x14079e53c: sub rsi, r10
    rsi = t143;

    // 0x14079e549: add rdx, rsi
    rdx = t144;

    // 0x14079e550: mov r9, rdx
    r9 = v8207;

    // 0x14079e557: or r8, rax
    r8 = v8183;

    // 0x14079e57b: sub r11, rcx
    r11 = v8143;

    // 0x14079e58b: mov rax, qword ptr [rbp - 0x20]
    rax = v7079;

    // 0x14079e58f: imul rbx, rax
    rbx = v8280;

    // 0x14079e593: add rcx, rbx
    rcx = v8290;

    // 0x14079e5a7: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7305;

    // 0x14079e5da: sub rsi, r9
    rsi = v8189;

    // 0x14079e5e7: add r13, rsi
    r13 = t145;

    // 0x14079e5ea: imul r13, rax
    r13 = v8377;

    // 0x14079e5ee: sub rsi, r13
    rsi = t146;

    // 0x14079e5fb: add r15, rsi
    r15 = t147;

    // 0x14079e602: or rdi, rax
    rdi = v8288;

    // 0x14079e605: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3899;

    // 0x14079e60c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6097;

    // 0x14079e613: imul r8, r9
    r8 = v8422;

    // 0x14079e617: mov rax, qword ptr [rbp - 0x80]
    rax = v4174;

    // 0x14079e62b: add rcx, rax
    rcx = v8452;

    // 0x14079e62e: sub r9, rax
    r9 = v8464;

    // 0x14079e631: mov rax, qword ptr [rbp - 0x40]
    rax = v7623;

    // 0x14079e639: add r9, rcx
    r9 = v8472;

    // 0x14079e644: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3768;

    // 0x14079e661: mov r9, qword ptr [rbp - 0x98]
    r9 = v2886;

    // 0x14079e668: sub rcx, r9
    rcx = t148;

    // 0x14079e675: add r8, rcx
    r8 = t149;

    // 0x14079e67c: add r8, r9
    r8 = v8535;

    // 0x14079e68a: sub r11, rdx
    r11 = v8578;

    // 0x14079e69a: add rdx, qword ptr [rbp - 0x70]
    rdx = v8294;

    // 0x14079e69e: mov r9, qword ptr [rbp - 0x48]
    r9 = v7521;

    // 0x14079e6a6: add rdx, rcx
    rdx = v8604;

    // 0x14079e6c3: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3689;

    // 0x14079e6ce: add rdi, rcx
    rdi = v8638;

    // 0x14079e6e3: add rax, qword ptr [rbp - 0x18]
    rax = v8671;

    // 0x14079e6f1: add rcx, qword ptr [rbp - 0x10]
    rcx = v8681;

    // 0x14079e6f9: add rcx, rax
    rcx = v8683;

    // 0x14079e70e: sub rax, r14
    rax = v8714;

    // 0x14079e71b: add rcx, r14
    rcx = v8724;

    // 0x14079e722: add rcx, rax
    rcx = v8726;

    // 0x14079e737: add rax, qword ptr [rbp - 0x68]
    rax = t150;

    // 0x14079e73f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8251;

    // 0x14079e743: add rcx, rax
    rcx = v8771;

    // 0x14079e74e: sub rsi, r15
    rsi = v8389;

    // 0x14079e75b: add rax, rsi
    rax = t151;

    // 0x14079e762: sub rsi, rax
    rsi = v8792;

    // 0x14079e76f: add rcx, rsi
    rcx = t152;

    // 0x14079e776: add r10, qword ptr [rbp - 0x130]
    r10 = t153;

    // 0x14079e77d: add r10, qword ptr [rbp - 0x30]
    r10 = v8836;

    // 0x14079e781: add r10, r13
    r10 = t154;

    // 0x14079e784: add r10, r15
    r10 = v8852;

    // 0x14079e787: add r10, rax
    r10 = v8860;

    // 0x14079e78a: add r10, rcx
    r10 = v8868;

    // 0x14079e797: add rax, r10
    rax = t155;

    // 0x14079e79a: add rax, qword ptr [rbp - 0x58]
    rax = t156;

    // 0x14079e7a5: pop rbp
    rbp = v2057;

    // 0x140d54e55: mov rbp, rsp
    rbp = v8915;

    // 0x140d54e5f: mov r15, qword ptr [r12 + 0x48]
    r15 = v7808;

    // 0x140d54e64: mov r10, qword ptr [r12 + 0x198]
    r10 = v8652;

    // 0x140d54ea4: mov rax, rcx
    rax = v8997;

    // 0x140d54ea7: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140d54ed8: mov r14, rax
    r14 = v8999;

    // 0x140d54ee2: add rsi, rdx
    rsi = t157;

    // 0x140d54eec: mov r8, rcx
    r8 = v9068;

    // 0x140d54eef: sub r8, rsi
    r8 = t158;

    // 0x140d54efc: add rbx, r8
    rbx = t159;

    // 0x140d54f03: add rbx, rsi
    rbx = v9060;

    // 0x140d54f18: mov rdi, r15
    rdi = v8937;

    // 0x140d54f34: or r15, r8
    r15 = v9137;

    // 0x140d54f44: sub rdx, r15
    rdx = t160;

    // 0x140d54f54: add rax, rdx
    rax = t161;

    // 0x140d54f81: imul rsi, r11
    rsi = v9244;

    // 0x140d54f8c: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140d54fb1: add rdi, r8
    rdi = v9311;

    // 0x140d54fe9: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140d55008: imul rsi, r11
    rsi = v9370;

    // 0x140d55016: mov r14, qword ptr [r12 + 0x158]
    r14 = v8559;

    // 0x140d55028: mov rdx, r14
    rdx = v9443;

    // 0x140d5502b: xor rdx, r8
    rdx = t162;

    // 0x140d5502e: imul rdx, r8
    rdx = t163;

    // 0x140d55032: mov rcx, rdx
    rcx = v9456;

    // 0x140d55035: shr rcx, 0x3c
    rcx = t164;

    // 0x140d55039: mov rdi, rdx
    rdi = v9456;

    // 0x140d5503c: shr rdi, 0x20
    rdi = t165;

    // 0x140d55040: shr rdi, cl
    rdi = t166;

    // 0x140d55043: xor rdi, rdx
    rdi = t167;

    // 0x140d55050: mov r13, r14
    r13 = v9443;

    // 0x140d55053: xor r13, r9
    r13 = t168;

    // 0x140d55056: imul r13, r9
    r13 = t169;

    // 0x140d5505a: mov rcx, r13
    rcx = v9503;

    // 0x140d5505d: shr rcx, 0x3c
    rcx = t170;

    // 0x140d55061: mov rdx, r13
    rdx = v9503;

    // 0x140d55064: shr rdx, 0x20
    rdx = t171;

    // 0x140d55068: shr rdx, cl
    rdx = t172;

    // 0x140d5506b: imul rdi, r8
    rdi = t173;

    // 0x140d5506f: xor rdx, r13
    rdx = t174;

    // 0x140d55072: imul rdx, r9
    rdx = t175;

    // 0x140d55080: mov r13, r14
    r13 = v9443;

    // 0x140d55083: xor r13, r9
    r13 = t176;

    // 0x140d55086: imul r13, r9
    r13 = t177;

    // 0x140d5508a: mov rcx, r13
    rcx = v9558;

    // 0x140d5508d: shr rcx, 0x3c
    rcx = t178;

    // 0x140d55091: mov r8, r13
    r8 = v9558;

    // 0x140d55094: shr r8, 0x20
    r8 = t179;

    // 0x140d55098: shr r8, cl
    r8 = t180;

    // 0x140d5509b: xor r8, r13
    r8 = t181;

    // 0x140d550a8: mov rbx, r14
    rbx = v9443;

    // 0x140d550ab: xor rbx, r13
    rbx = t182;

    // 0x140d550ae: imul rbx, r13
    rbx = t183;

    // 0x140d550b2: mov rcx, rbx
    rcx = v9605;

    // 0x140d550b5: shr rcx, 0x3c
    rcx = t184;

    // 0x140d550b9: mov rsi, rbx
    rsi = v9605;

    // 0x140d550bc: shr rsi, 0x20
    rsi = t185;

    // 0x140d550c0: shr rsi, cl
    rsi = t186;

    // 0x140d550c3: imul r8, r9
    r8 = t187;

    // 0x140d550c7: xor rsi, rbx
    rsi = t188;

    // 0x140d550ca: imul rsi, r13
    rsi = t189;

    // 0x140d550ce: imul rax, r11
    rax = v9208;

    // 0x140d550d6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9068;

    // 0x140d550dd: sub rcx, rax
    rcx = t190;

    // 0x140d550e0: mov r12, qword ptr [rbp - 0x20]
    r12 = v8999;

    // 0x140d550f3: xor rdx, rdi
    rdx = t191;

    // 0x140d550f6: xor r8, rdi
    r8 = t192;

    // 0x140d550f9: xor rsi, rdi
    rsi = t193;

    // 0x140d5510e: setne r9b
    r9 = t194;

    // 0x140d55119: sete dil
    rdi = t195;

    // 0x140d55129: xor rcx, r8
    rcx = t196;

    // 0x140d5512c: setne sil
    rsi = t197;

    // 0x140d55144: xor rsi, rdx
    rsi = t198;

    // 0x140d55147: setne r8b
    r8 = t199;

    // 0x140d55154: or rsi, rcx
    rsi = t200;

    // 0x140d55157: sete dl
    rdx = t201;

    // 0x140d5515a: and edi, edx
    rdi = t202;

    // 0x140d5516a: mov r9, r14
    r9 = v9443;

    // 0x140d5516d: xor r9, rdx
    r9 = t203;

    // 0x140d55170: imul r9, rdx
    r9 = t204;

    // 0x140d55174: mov rcx, r9
    rcx = v9874;

    // 0x140d55177: shr rcx, 0x3c
    rcx = t205;

    // 0x140d5517b: mov rax, r9
    rax = v9874;

    // 0x140d5517e: shr rax, 0x20
    rax = t206;

    // 0x140d55182: shr rax, cl
    rax = t207;

    // 0x140d5518f: mov rbx, r14
    rbx = v9443;

    // 0x140d55192: xor rbx, rsi
    rbx = t208;

    // 0x140d55195: imul rbx, rsi
    rbx = t209;

    // 0x140d55199: mov rcx, rbx
    rcx = v9914;

    // 0x140d5519c: shr rcx, 0x3c
    rcx = t210;

    // 0x140d551a0: mov r13, rbx
    r13 = v9914;

    // 0x140d551a3: shr r13, 0x20
    r13 = t211;

    // 0x140d551a7: shr r13, cl
    r13 = t212;

    // 0x140d551aa: xor rax, r9
    rax = t213;

    // 0x140d551ad: imul rax, rdx
    rax = t214;

    // 0x140d551b1: xor r13, rbx
    r13 = t215;

    // 0x140d551b4: imul r13, rsi
    r13 = t216;

    // 0x140d551b8: xor r13, rax
    r13 = t217;

    // 0x140d551c5: xor rdx, r13
    rdx = t218;

    // 0x140d551d2: mov r9, r14
    r9 = v9443;

    // 0x140d551d5: xor r9, rsi
    r9 = t219;

    // 0x140d551d8: imul r9, rsi
    r9 = t220;

    // 0x140d551dc: mov rcx, r9
    rcx = v9992;

    // 0x140d551df: shr rcx, 0x3c
    rcx = t221;

    // 0x140d551e3: mov rbx, r9
    rbx = v9992;

    // 0x140d551e6: shr rbx, 0x20
    rbx = t222;

    // 0x140d551ea: shr rbx, cl
    rbx = t223;

    // 0x140d551ed: xor rbx, r9
    rbx = t224;

    // 0x140d551f0: imul rbx, rsi
    rbx = t225;

    // 0x140d551fb: xor rbx, rax
    rbx = t226;

    // 0x140d55208: xor rsi, rbx
    rsi = t227;

    // 0x140d55215: or rsi, rdx
    rsi = t228;

    // 0x140d5521f: sete dl
    rdx = t229;

    // 0x140d5522c: mov r9, r14
    r9 = v9443;

    // 0x140d5522f: xor r9, rsi
    r9 = t230;

    // 0x140d55232: imul r9, rsi
    r9 = t231;

    // 0x140d55236: mov rcx, r9
    rcx = v10110;

    // 0x140d55239: shr rcx, 0x3c
    rcx = t232;

    // 0x140d5523d: mov rbx, r9
    rbx = v10110;

    // 0x140d55240: shr rbx, 0x20
    rbx = t233;

    // 0x140d55244: shr rbx, cl
    rbx = t234;

    // 0x140d55247: xor rbx, r9
    rbx = t235;

    // 0x140d5524a: imul rbx, rsi
    rbx = t236;

    // 0x140d5524e: and r11b, dl
    r11 = t237;

    // 0x140d55251: xor rbx, rax
    rbx = t238;

    // 0x140d5525e: xor rax, rbx
    rax = t239;

    // 0x140d5526d: sete cl
    rcx = t240;

    // 0x140d55270: movzx eax, r11b
    rax = t241;

    // 0x140d55274: and ecx, eax
    rcx = t242;

    // 0x140d5527a: mov rax, qword ptr [rbp - 0x40]
    rax = v8139;

    // 0x140d5527e: mov rax, qword ptr [rax + 0xf0]
    rax = v8494;

    // 0x140d5528f: mov r13, rax
    r13 = v10213;

    // 0x140d55292: mov rdx, rax
    rdx = v10213;

    // 0x140d55295: xor r13, r9
    r13 = v10215;

    // 0x140d5529c: mov rcx, r13
    rcx = v10228;

    // 0x140d552a3: mov rax, r13
    rax = v10228;

    // 0x140d552b7: mov rbx, rdx
    rbx = v10219;

    // 0x140d552ba: xor rbx, rsi
    rbx = v10257;

    // 0x140d552c1: mov rcx, rbx
    rcx = v10268;

    // 0x140d552c8: mov rdi, rbx
    rdi = v10268;

    // 0x140d552fe: mov r9, rdx
    r9 = v10219;

    // 0x140d55301: xor r9, rax
    r9 = v10335;

    // 0x140d55308: mov rcx, r9
    rcx = v10357;

    // 0x140d5530f: mov rbx, r9
    rbx = v10357;

    // 0x140d55349: mov rbx, rdx
    rbx = v10219;

    // 0x140d5534c: xor rbx, rsi
    rbx = v10435;

    // 0x140d55353: mov rcx, rbx
    rcx = v10446;

    // 0x140d5535a: mov r13, rbx
    r13 = v10446;

    // 0x140d553a2: mov r9, r10
    r9 = v8939;

    // 0x140d553ba: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8937;

    // 0x140d553be: mov rsi, rdx
    rsi = v10568;

    // 0x140d553c1: xor rsi, rax
    rsi = v10566;

    // 0x140d553c8: mov rcx, rsi
    rcx = v10579;

    // 0x140d553cf: mov r13, rsi
    r13 = v10579;

    // 0x140d553ea: mov r11, rdx
    r11 = v10568;

    // 0x140d553ed: xor r11, rsi
    r11 = v10619;

    // 0x140d553f4: mov rcx, r11
    rcx = v10630;

    // 0x140d553fb: mov r10, r11
    r10 = v10630;

    // 0x140d55426: mov rbx, rdx
    rbx = v10568;

    // 0x140d55429: xor rbx, rsi
    rbx = v10686;

    // 0x140d55430: mov rcx, rbx
    rcx = v10697;

    // 0x140d55437: mov r13, rbx
    r13 = v10697;

    // 0x140d55455: mov rax, rdx
    rax = v10568;

    // 0x140d55458: xor rax, rsi
    rax = v10744;

    // 0x140d5545f: mov rcx, rax
    rcx = v10755;

    // 0x140d55466: mov rbx, rax
    rbx = v10755;

    // 0x140d554a2: mov rax, qword ptr [rbp - 0x28]
    rax = v9649;

    // 0x140d554a6: lea rcx, [rax + r15]
    rcx = t243;

    // 0x140d554b1: mov r9, r8
    r9 = v10856;

    // 0x140d554bf: or r12, rax
    r12 = v10876;

    // 0x140d554d1: or r12, rax
    r12 = v10907;

    // 0x140d554d8: mov r8, qword ptr [rbp - 0x38]
    r8 = v10061;

    // 0x140d554dc: mov rax, r8
    rax = v10938;

    // 0x140d554df: or rax, r9
    rax = v10940;

    // 0x140d554e2: mov r11, qword ptr [rbp - 0x50]
    r11 = v10193;

    // 0x140d554e6: or rax, r11
    rax = t244;

    // 0x140d554e9: or rax, r12
    rax = v10951;

    // 0x140d554f6: imul rsi, rax
    rsi = t245;

    // 0x140d55504: add r9, rsi
    r9 = t246;

    // 0x140d55511: imul rsi, rax
    rsi = t247;

    // 0x140d5551f: add rax, rsi
    rax = t248;

    // 0x140d55522: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8139;

    // 0x140d55526: imul r9, qword ptr [rsi + 0x30]
    r9 = t249;

    // 0x140d55532: imul rax, qword ptr [rsi + 0x88]
    rax = t250;

    // 0x140d55541: mov rax, qword ptr [rsi]
    rax = v7598;

    // 0x140d55548: mov rax, qword ptr [rsi + 8]
    rax = v7690;

    // 0x140d55550: mov rax, qword ptr [rsi + 0x50]
    rax = v7879;

    // 0x140d55569: mov r9, qword ptr [rsi + 0x170]
    r9 = v2049;

    // 0x140d55581: mov rsi, qword ptr [rbp - 0x30]
    rsi = v9094;

    // 0x140d55593: imul r9, rax
    r9 = t251;

    // 0x140d55597: mov rax, qword ptr [rbp - 0x10]
    rax = v9684;

    // 0x140d5559b: add r9, qword ptr [rax + rcx]
    r9 = t252;

    // 0x140d555ad: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9323;

    // 0x140d555b4: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v9424;

    // 0x140d555c9: mov rsi, r14
    rsi = v9443;

    // 0x140d555cc: xor rsi, rax
    rsi = t253;

    // 0x140d555cf: imul rsi, rax
    rsi = t254;

    // 0x140d555d3: mov rcx, rsi
    rcx = v11155;

    // 0x140d555d6: shr rcx, 0x3c
    rcx = t255;

    // 0x140d555da: mov r15, rsi
    r15 = v11155;

    // 0x140d555dd: shr r15, 0x20
    r15 = t256;

    // 0x140d555e1: shr r15, cl
    r15 = t257;

    // 0x140d555e4: xor r15, rsi
    r15 = t258;

    // 0x140d555e7: imul r15, rax
    r15 = t259;

    // 0x140d555eb: xor r15, qword ptr [rbp - 0xb0]
    r15 = t260;

    // 0x140d555fc: add r9, r15
    r9 = t261;

    // 0x140d55609: xor r14, rax
    r14 = t262;

    // 0x140d5560c: imul r14, rax
    r14 = t263;

    // 0x140d55610: mov rcx, r14
    rcx = v11221;

    // 0x140d55613: shr rcx, 0x3c
    rcx = t264;

    // 0x140d55617: mov rbx, r14
    rbx = v11221;

    // 0x140d5561a: shr rbx, 0x20
    rbx = t265;

    // 0x140d5561e: shr rbx, cl
    rbx = t266;

    // 0x140d55621: xor rbx, r14
    rbx = t267;

    // 0x140d55624: imul rbx, rax
    rbx = t268;

    // 0x140d55628: xor rbx, qword ptr [rbp - 0xa0]
    rbx = t269;

    // 0x140d5562f: mov r13, qword ptr [rbp - 0x70]
    r13 = v9845;

    // 0x140d55633: imul r9, r13
    r9 = t270;

    // 0x140d55641: sub rsi, r9
    rsi = t271;

    // 0x140d55644: imul rsi, r8
    rsi = v11276;

    // 0x140d55648: add rsi, r9
    rsi = t272;

    // 0x140d5564b: mov rax, rbx
    rax = v11261;

    // 0x140d5564e: sub rax, rsi
    rax = t273;

    // 0x140d5565b: add r8, rax
    r8 = t274;

    // 0x140d5565e: imul r8, r11
    r8 = t275;

    // 0x140d5566c: mov r14, qword ptr [rbp - 0x78]
    r14 = v10219;

    // 0x140d55670: xor r14, rax
    r14 = v11320;

    // 0x140d55677: mov rcx, r14
    rcx = v11331;

    // 0x140d5567e: mov r9, r14
    r9 = v11331;

    // 0x140d55688: add r8, rsi
    r8 = t276;

    // 0x140d556a3: sub r14, r8
    r14 = t277;

    // 0x140d556ab: mov rax, r9
    rax = v11379;

    // 0x140d556ae: sub rax, r8
    rax = t278;

    // 0x140d556b1: sub rax, r14
    rax = v11413;

    // 0x140d556be: add r15, rax
    r15 = t279;

    // 0x140d556cb: xor rdx, rax
    rdx = v11439;

    // 0x140d556d2: mov rcx, rdx
    rcx = v11448;

    // 0x140d556d9: mov r9, rdx
    r9 = v11448;

    // 0x140d556f6: add rax, r8
    rax = v11360;

    // 0x140d556f9: mov rcx, r9
    rcx = v11488;

    // 0x140d556fc: sub rcx, r8
    rcx = t280;

    // 0x140d556ff: sub rcx, r14
    rcx = v11511;

    // 0x140d55702: sub rcx, r15
    rcx = v11519;

    // 0x140d5570f: sub rdx, rax
    rdx = t281;

    // 0x140d55717: sub rcx, rdx
    rcx = v11527;

    // 0x140d55724: add rdi, rcx
    rdi = t282;

    // 0x140d55727: add rax, qword ptr [rbp - 0x60]
    rax = t283;

    // 0x140d5572b: add rax, rdx
    rax = v11567;

    // 0x140d55738: add r15, rax
    r15 = t284;

    // 0x140d5573b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10856;

    // 0x140d55743: add r15, rdi
    r15 = v11585;

    // 0x140d55750: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11042;

    // 0x140d55754: imul rcx, rdi
    rcx = t285;

    // 0x140d55762: mov r10, qword ptr [rbp - 0x88]
    r10 = v11055;

    // 0x140d55769: mov rax, r10
    rax = v11617;

    // 0x140d5576c: imul rax, rsi
    rax = t286;

    // 0x140d55770: add rcx, rax
    rcx = t287;

    // 0x140d55773: imul rcx, r13
    rcx = t288;

    // 0x140d55777: sub rax, rcx
    rax = t289;

    // 0x140d5577a: add r12, rax
    r12 = v11637;

    // 0x140d5577d: add rax, rdi
    rax = t290;

    // 0x140d5578a: imul r8, r10
    r8 = t291;

    // 0x140d5578e: add rcx, r8
    rcx = t292;

    // 0x140d55791: mov r14, r11
    r14 = v10949;

    // 0x140d55794: or r14, qword ptr [rbp - 0x38]
    r14 = t293;

    // 0x140d55798: imul r12, r14
    r12 = t294;

    // 0x140d5579c: add rcx, r12
    rcx = t295;

    // 0x140d5579f: sub rax, r12
    rax = t296;

    // 0x140d557a2: mov rdi, rdx
    rdi = v11593;

    // 0x140d557a5: or rdi, qword ptr [rbp - 0x58]
    rdi = v10920;

    // 0x140d557ad: add rax, rcx
    rax = v11688;

    // 0x140d557b0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8939;

    // 0x140d557c2: mov r13b, byte ptr [rbp - 1]
    r13 = t297;

    // 0x140d557c9: mov r11, qword ptr [rbp - 0xd8]
    r11 = v10166;

    // 0x140d557d0: or r11, qword ptr [rbp - 0xe8]
    r11 = t298;

    // 0x140d557d7: mov r12, qword ptr [rbp - 0x40]
    r12 = v8139;

    // 0x140d557e4: mov rax, qword ptr [rbp - 0x90]
    rax = v10999;

    // 0x140d557f0: setne al
    rax = t299;

    // 0x140d557f3: or al, r13b
    rax = t299;

    // 0x140d557f6: and al, cl
    rax = t300;

    // 0x140d557f8: movzx eax, al
    rax = t301;

    // 0x140d557fb: or rax, rdi
    rax = v11818;

    // 0x140d55808: imul rcx, rax
    rcx = t302;

    // 0x140d55816: add rax, rcx
    rax = t303;

    // 0x140d55823: mov rax, qword ptr [rbp - 0xf0]
    rax = v9815;

    // 0x140d5582a: or rax, qword ptr [rbp - 0x100]
    rax = t304;

    // 0x140d55831: mov r13, qword ptr [rbp - 0xf8]
    r13 = v9786;

    // 0x140d55838: or r13, rax
    r13 = t305;

    // 0x140d5583b: or r13, r14
    r13 = t306;

    // 0x140d5583e: imul r14, r10
    r14 = t307;

    // 0x140d5584c: imul rax, r14
    rax = t308;

    // 0x140d55850: add rax, r8
    rax = t309;

    // 0x140d55856: imul rsi, r10
    rsi = t310;

    // 0x140d55864: imul rcx, r14
    rcx = t311;

    // 0x140d55868: add rcx, rsi
    rcx = t312;

    // 0x140d5586f: add rcx, rax
    rcx = v11893;

    // 0x140d55877: mov rax, qword ptr [rbp - 0xa8]
    rax = v11014;

    // 0x140d55886: mov rdi, qword ptr [rbp - 0x108]
    rdi = v8967;

    // 0x140d5588d: or rdi, rdx
    rdi = v11962;

    // 0x140d55890: or rdi, qword ptr [rbp - 0xc8]
    rdi = v11964;

    // 0x140d558a5: mov r8, qword ptr [rbp - 0x78]
    r8 = v10219;

    // 0x140d558bf: add rdx, rcx
    rdx = v11984;

    // 0x140d558d4: add rdi, rcx
    rdi = v12008;

    // 0x140d558d7: mov r11, qword ptr [rbp - 0x48]
    r11 = v10856;

    // 0x140d558df: add rdi, rdx
    rdi = v11998;

    // 0x140d558f4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11068;

    // 0x140d55903: add rax, rcx
    rax = v12051;

    // 0x140d5590e: imul r13, qword ptr [rbp - 0x30]
    r13 = t313;

    // 0x140d55920: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v11081;

    // 0x140d55927: imul rax, rdi
    rax = t314;

    // 0x140d5592b: sub rax, r13
    rax = t315;

    // 0x140d55933: mov rdx, rax
    rdx = v12107;

    // 0x140d55940: imul rax, rdi
    rax = t316;

    // 0x140d5594e: imul rcx, rdi
    rcx = t317;

    // 0x140d55952: add rax, r13
    rax = t318;

    // 0x140d55955: sub rcx, r13
    rcx = t319;

    // 0x140d55958: add rax, rdx
    rax = v12125;

    // 0x140d5595b: sub rcx, rdx
    rcx = v12133;

    // 0x140d55962: add rcx, rax
    rcx = v12141;

    // 0x140d55977: mov rdx, qword ptr [rbp - 0x60]
    rdx = v11029;

    // 0x140d5597b: add rax, rdx
    rax = t320;

    // 0x140d5597e: mov r13, qword ptr [rbp - 0x18]
    r13 = v10907;

    // 0x140d55990: sub rdi, rax
    rdi = v12198;

    // 0x140d55993: mov r10, qword ptr [rbp - 0x20]
    r10 = v10516;

    // 0x140d5599b: add rbx, rdx
    rbx = t321;

    // 0x140d559a8: add rcx, rdx
    rcx = t322;

    // 0x140d559ab: sub rdx, rax
    rdx = v12182;

    // 0x140d559ae: sub rdx, rdi
    rdx = v12232;

    // 0x140d559bb: add r8, rdx
    r8 = t323;

    // 0x140d559be: add rdx, r9
    rdx = t324;

    // 0x140d559c1: mov r14, qword ptr [rbp - 0x28]
    r14 = v10876;

    // 0x140d559c9: sub rdx, r8
    rdx = v12258;

    // 0x140d559d6: add rsi, rdx
    rsi = t325;

    // 0x140d559d9: add rdi, rax
    rdi = v12194;

    // 0x140d559dc: add rdi, r8
    rdi = v12268;

    // 0x140d559e9: add rax, rdi
    rax = v12306;

    // 0x140d559f0: add rax, rsi
    rax = v12308;

    // 0x140d55a13: add rdx, rax
    rdx = v12345;

    // 0x140d55a28: sub rax, rbx
    rax = t326;

    // 0x140d55a35: add rdx, rbx
    rdx = t327;

    // 0x140d55a3c: add rdx, rax
    rdx = v12378;

    // 0x140d55a47: add rcx, qword ptr [rbp - 0x10]
    rcx = t328;

    // 0x140d55a5d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9845;

    // 0x140d55a61: imul rax, rcx
    rax = t329;

    // 0x140d55a6f: imul rdx, rcx
    rdx = t330;

    // 0x140d55a7d: add rcx, rdx
    rcx = t331;

    // 0x140d55a80: imul rcx, qword ptr [rbp - 0x38]
    rcx = v12444;

    // 0x140d55a85: sub rdx, rcx
    rdx = t332;

    // 0x140d55a92: add rsi, rdx
    rsi = t333;

    // 0x140d55a95: imul rsi, qword ptr [rbp - 0x50]
    rsi = t334;

    // 0x140d55a9a: sub rdx, rsi
    rdx = t335;

    // 0x140d55aa7: add rdi, rdx
    rdi = t336;

    // 0x140d55aae: sub rdx, rdi
    rdx = v12478;

    // 0x140d55abb: add r8, rdx
    r8 = t337;

    // 0x140d55ac2: sub rdx, r8
    rdx = v12500;

    // 0x140d55acf: add r9, rdx
    r9 = t338;

    // 0x140d55ad6: sub rdx, r9
    rdx = v12522;

    // 0x140d55ae3: add r10, rdx
    r10 = t339;

    // 0x140d55aea: add rax, qword ptr [rbp - 0x110]
    rax = t340;

    // 0x140d55af1: add rax, rcx
    rax = t341;

    // 0x140d55af4: add rax, rsi
    rax = t342;

    // 0x140d55af7: add rax, rdi
    rax = v12582;

    // 0x140d55afa: add rax, r8
    rax = v12590;

    // 0x140d55afd: add rax, r9
    rax = v12598;

    // 0x140d55b00: add rax, r10
    rax = v12606;

    // 0x140d55b0d: add rcx, rax
    rcx = t343;

    // 0x140d55b10: add rcx, r15
    rcx = t344;

    // 0x140d55b1a: pop rbp
    rbp = v8910;

    // 0x140398509: mov rsp, r12
    rsp = v11763;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11717;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11787;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11843;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11930;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11949;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12030;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8513;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12061;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8559;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12161;

    // 0x14038d0ae: pop rax
    rax = v12752;

    // 0x14038d0c9: pop rax
    rax = v12982;

    // 0x14038d18b: pop rbx
    rbx = v12716;

    // 0x14038d18c: pop rax
    rax = v13029;

    // 0x142a593a5: mov rax, qword ptr [r12]
    rax = v13378;

    // 0x141e5766c: mov rbp, rsp
    rbp = v13504;

    // 0x141e57676: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v13107;

    // 0x141e57685: mov rcx, qword ptr [r12 + 0x120]
    rcx = v12708;

    // 0x141e57694: mov r10, qword ptr [r12 + 0x1ac]
    r10 = v13465;

    // 0x141e576b0: sub rcx, r13
    rcx = t345;

    // 0x141e576b3: add rcx, rax
    rcx = t346;

    // 0x141e576c0: add rsi, rcx
    rsi = t347;

    // 0x141e576d0: mov rdi, rax
    rdi = v13591;

    // 0x141e576d3: mov r9, rax
    r9 = v13591;

    // 0x141e576d6: xor rdi, rdx
    rdi = v13593;

    // 0x141e576dd: mov rcx, rdi
    rcx = v13606;

    // 0x141e576e4: mov rax, rdi
    rax = v13606;

    // 0x141e576fb: mov r8, r9
    r8 = v13597;

    // 0x141e576fe: mov r11, r9
    r11 = v13597;

    // 0x141e57701: xor r8, rdi
    r8 = v13642;

    // 0x141e57708: mov rcx, r8
    rcx = v13655;

    // 0x141e5770f: mov r9, r8
    r9 = v13655;

    // 0x141e57727: mov r8, r9
    r8 = v13695;

    // 0x141e57746: mov rdi, r11
    rdi = v13646;

    // 0x141e57749: mov r14, r11
    r14 = v13646;

    // 0x141e57750: xor rdi, rax
    rdi = v13726;

    // 0x141e57757: mov rcx, rdi
    rcx = v13750;

    // 0x141e5775e: mov r9, rdi
    r9 = v13750;

    // 0x141e57772: mov r15, r8
    r15 = v13706;

    // 0x141e577a3: mov rdx, r14
    rdx = v13730;

    // 0x141e577a6: xor rdx, rax
    rdx = v13839;

    // 0x141e577ad: mov rcx, rdx
    rcx = v13850;

    // 0x141e577b4: mov rdi, rdx
    rdi = v13850;

    // 0x141e577da: mov rdx, rcx
    rdx = v13914;

    // 0x141e577fb: imul rsi, rcx
    rsi = v13583;

    // 0x141e57847: mov r9, r13
    r9 = v13563;

    // 0x141e5784d: sub rax, rsi
    rax = t348;

    // 0x141e5788c: mov r8, qword ptr [r12 + 0xc0]
    r8 = v13091;

    // 0x141e5789b: mov rcx, r13
    rcx = v13563;

    // 0x141e578a1: mov r13, rcx
    r13 = v14144;

    // 0x141e578b1: or r11, rbx
    r11 = v13717;

    // 0x141e578b4: lea rcx, [rsi + r9]
    rcx = t349;

    // 0x141e578b8: mov rsi, qword ptr [r12]
    rsi = v13411;

    // 0x141e578c3: mov rsi, qword ptr [r12 + 8]
    rsi = v12666;

    // 0x141e578cf: mov rsi, qword ptr [r12 + 0x30]
    rsi = v12672;

    // 0x141e578db: mov r15, qword ptr [r12 + 0x48]
    r15 = v12676;

    // 0x141e578e0: mov rsi, qword ptr [r12 + 0x50]
    rsi = v12678;

    // 0x141e578ec: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v12696;

    // 0x141e578fb: mov rsi, qword ptr [r12 + 0x170]
    rsi = v12722;

    // 0x141e57916: mov rsi, qword ptr [r12 + 0x19c]
    rsi = v13437;

    // 0x141e57922: mov rsi, qword ptr [r12 + 0x1a4]
    rsi = v13450;

    // 0x141e579f0: mov rdi, rax
    rdi = v14600;

    // 0x141e579f3: xor rdi, rdx
    rdi = v14602;

    // 0x141e579fa: mov rcx, rdi
    rcx = v14613;

    // 0x141e57a01: mov rsi, rdi
    rsi = v14613;

    // 0x141e57a22: mov rdi, rax
    rdi = v14600;

    // 0x141e57a25: xor rdi, rdx
    rdi = v14662;

    // 0x141e57a2c: mov rcx, rdi
    rcx = v14673;

    // 0x141e57a33: mov r15, rdi
    r15 = v14673;

    // 0x141e57a5e: mov rdi, rax
    rdi = v14600;

    // 0x141e57a61: xor rdi, rsi
    rdi = v14729;

    // 0x141e57a68: mov rcx, rdi
    rcx = v14740;

    // 0x141e57a6f: mov r9, rdi
    r9 = v14740;

    // 0x141e57a9a: xor rax, rdi
    rax = v14796;

    // 0x141e57aa1: mov rcx, rax
    rcx = v14805;

    // 0x141e57aa8: mov r9, rax
    r9 = v14805;

    // 0x141e57ab2: or rsi, rdx
    rsi = v14722;

    // 0x141e57ade: or rax, rsi
    rax = v14834;

    // 0x141e57b0e: imul rax, rcx
    rax = v14988;

    // 0x141e57b12: mov r9, rcx
    r9 = v14975;

    // 0x141e57b1c: mov rbx, r14
    rbx = v14996;

    // 0x141e57b1f: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v14129;

    // 0x141e57b2f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v14111;

    // 0x141e57b39: mov r12, qword ptr [rbp - 0x70]
    r12 = v14092;

    // 0x141e57b41: add rsi, r8
    rsi = v15036;

    // 0x141e57b52: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v13552;

    // 0x141e57b6d: imul rdx, r9
    rdx = v15090;

    // 0x141e57b71: mov r13, r9
    r13 = v14994;

    // 0x141e57b88: add rsi, rax
    rsi = v15133;

    // 0x141e57b9c: mov r15, qword ptr [rbp - 0x48]
    r15 = v14073;

    // 0x141e57baa: mov r8, rax
    r8 = v15176;

    // 0x141e57bc4: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v13539;

    // 0x141e57bcb: sub r8, rsi
    r8 = t350;

    // 0x141e57bdb: lea rdx, [rax + r8]
    rdx = t351;

    // 0x141e57bdf: imul rdx, r13
    rdx = v15236;

    // 0x141e57be3: sub r14, rsi
    r14 = t352;

    // 0x141e57be6: add rax, r14
    rax = t353;

    // 0x141e57be9: sub rax, rdx
    rax = t354;

    // 0x141e57bec: add r10, rsi
    r10 = t355;

    // 0x141e57bef: add r10, rdx
    r10 = t356;

    // 0x141e57bf6: add r10, rax
    r10 = v15274;

    // 0x141e57c17: mov rsi, rcx
    rsi = v15071;

    // 0x141e57c4b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v14152;

    // 0x141e57c5c: mov r10, qword ptr [rbp - 0x50]
    r10 = v13942;

    // 0x141e57c67: sub rax, rdx
    rax = v15384;

    // 0x141e57c6d: mov r11, rdi
    r11 = v15000;

    // 0x141e57c70: add r15, rdx
    r15 = v15422;

    // 0x141e57c77: add r15, rax
    r15 = v15432;

    // 0x141e57c88: mov rdx, rsi
    rdx = v15317;

    // 0x141e57c9b: lea rcx, [rax + r8]
    rcx = t357;

    // 0x141e57ca3: add rax, r14
    rax = t358;

    // 0x141e57ca6: sub rax, rcx
    rax = v15490;

    // 0x141e57ca9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v13539;

    // 0x141e57cb0: add rdi, rsi
    rdi = t359;

    // 0x141e57cb3: add rdi, rcx
    rdi = v15508;

    // 0x141e57cba: add rdi, rax
    rdi = v15516;

    // 0x141e57cde: add r8, rax
    r8 = t360;

    // 0x141e57ce1: add rax, r14
    rax = t361;

    // 0x141e57ce8: sub rax, r8
    rax = v15574;

    // 0x141e57ceb: add rcx, rsi
    rcx = t362;

    // 0x141e57cee: add rcx, r8
    rcx = v15594;

    // 0x141e57cf1: mov rsi, r12
    rsi = v15044;

    // 0x141e57cf8: add rcx, rax
    rcx = v15602;

    // 0x141e57d02: mov rax, qword ptr [rbp - 0x28]
    rax = v15180;

    // 0x141e57d06: mov r12, qword ptr [rbp - 0x18]
    r12 = v14994;

    // 0x141e57d0a: imul r12, rax
    r12 = v15635;

    // 0x141e57d12: mov rcx, r9
    rcx = v15199;

    // 0x141e57d23: sub r9, rax
    r9 = v15199;

    // 0x141e57d38: add rax, r13
    rax = v15307;

    // 0x141e57d4c: mov r12, rdx
    r12 = v15465;

    // 0x141e57d4f: mov r13, qword ptr [rbp - 0x30]
    r13 = v14266;

    // 0x141e57d53: mov rdx, r13
    rdx = v15744;

    // 0x141e57d68: mov rdi, rdx
    rdi = v15755;

    // 0x141e57d72: mov rcx, rdi
    rcx = v15774;

    // 0x141e57d79: mov r8, rdi
    r8 = v15774;

    // 0x141e57da1: mov r14, r8
    r14 = v15839;

    // 0x141e57dae: mov rsi, rdx
    rsi = v15755;

    // 0x141e57db8: mov rcx, rsi
    rcx = v15856;

    // 0x141e57dbf: mov rdi, rsi
    rdi = v15856;

    // 0x141e57dd3: mov r9, rdx
    r9 = v15755;

    // 0x141e57ddd: mov rcx, r9
    rcx = v15896;

    // 0x141e57de4: mov r10, r9
    r10 = v15896;

    // 0x141e57e16: mov r8, rdx
    r8 = v15755;

    // 0x141e57e20: mov rcx, r8
    rcx = v15974;

    // 0x141e57e27: mov r9, r8
    r9 = v15974;

    // 0x141e57e4b: mov r11, r12
    r11 = v15742;

    // 0x141e57e84: mov rcx, rdx
    rcx = v16106;

    // 0x141e57e8b: mov r9, rdx
    r9 = v16106;

    // 0x141e57eb7: mov r14, rcx
    r14 = v16167;

    // 0x141e57ebe: mov r15, qword ptr [rbp - 0x138]
    r15 = v14279;

    // 0x141e57ec5: mov r12, r13
    r12 = v15744;

    // 0x141e57ed7: mov rdi, r12
    rdi = v16191;

    // 0x141e57ee1: mov rcx, rdi
    rcx = v16209;

    // 0x141e57ee8: mov rdx, rdi
    rdx = v16209;

    // 0x141e57efc: mov r9, r12
    r9 = v16191;

    // 0x141e57f06: mov rcx, r9
    rcx = v16249;

    // 0x141e57f0d: mov r10, r9
    r10 = v16249;

    // 0x141e57f3f: mov r8, r12
    r8 = v16191;

    // 0x141e57f49: mov rcx, r8
    rcx = v16327;

    // 0x141e57f50: mov r9, r8
    r9 = v16327;

    // 0x141e57f57: shr r9, cl
    r9 = v16342;

    // 0x141e57f88: mov r8, r12
    r8 = v16191;

    // 0x141e57f92: mov rcx, r8
    rcx = v16414;

    // 0x141e57f99: mov r9, r8
    r9 = v16414;

    // 0x141e57fa0: shr r9, cl
    r9 = v16429;

    // 0x141e57fc4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v15050;

    // 0x141e57fd6: mov rdi, rcx
    rdi = v16481;

    // 0x141e57fea: mov r8, r12
    r8 = v16191;

    // 0x141e57ff4: mov rcx, r8
    rcx = v16512;

    // 0x141e57ffb: mov r10, r8
    r10 = v16512;

    // 0x141e58013: mov rcx, r10
    rcx = v16552;

    // 0x141e58016: sub rcx, rax
    rcx = v16570;

    // 0x141e5802a: add r10, rax
    r10 = v16383;

    // 0x141e58037: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13646;

    // 0x141e5803b: xor rsi, rax
    rsi = v16602;

    // 0x141e58042: mov rcx, rsi
    rcx = v16613;

    // 0x141e58049: mov rdx, rsi
    rdx = v16613;

    // 0x141e58064: mov rdi, qword ptr [rbp - 0x60]
    rdi = v13997;

    // 0x141e58078: sub rcx, r10
    rcx = v16682;

    // 0x141e5807b: imul rcx, rax
    rcx = v16684;

    // 0x141e5807f: sub rdx, r10
    rdx = v16653;

    // 0x141e58085: mov r12, rcx
    r12 = v16692;

    // 0x141e580a6: mov rsi, r9
    rsi = v16475;

    // 0x141e580a9: xor rsi, rdx
    rsi = v16735;

    // 0x141e580b0: mov rcx, rsi
    rcx = v16746;

    // 0x141e580b7: mov rax, rsi
    rax = v16746;

    // 0x141e580ce: mov r8, r9
    r8 = v16475;

    // 0x141e580d1: mov r14, r9
    r14 = v16475;

    // 0x141e580d4: xor r8, rsi
    r8 = v16782;

    // 0x141e580db: mov rcx, r8
    rcx = v16795;

    // 0x141e580e2: mov r9, r8
    r9 = v16795;

    // 0x141e5811a: mov r8, r14
    r8 = v16786;

    // 0x141e58121: xor r8, rsi
    r8 = v16875;

    // 0x141e58128: mov rcx, r8
    rcx = v16897;

    // 0x141e5812f: mov r9, r8
    r9 = v16897;

    // 0x141e5815a: mov r9, r14
    r9 = v16786;

    // 0x141e5815d: xor r9, r8
    r9 = v16953;

    // 0x141e58164: mov rcx, r9
    rcx = v16964;

    // 0x141e5816b: mov r14, r9
    r14 = v16964;

    // 0x141e5819e: mov rcx, rdi
    rcx = v16662;

    // 0x141e581c5: lea rcx, [r12 + r10]
    rcx = v16712;

    // 0x141e581c9: add rcx, rbx
    rcx = v17121;

    // 0x141e581e4: add rcx, r12
    rcx = v17123;

    // 0x141e581f4: mov r9, rax
    r9 = v17168;

    // 0x141e58201: mov r14, r15
    r14 = v16187;

    // 0x141e5820b: mov rcx, r14
    rcx = v17189;

    // 0x141e58212: mov rdx, r14
    rdx = v17189;

    // 0x141e58226: mov rsi, r15
    rsi = v16187;

    // 0x141e58230: mov rcx, rsi
    rcx = v17229;

    // 0x141e58237: mov rdi, rsi
    rdi = v17229;

    // 0x141e5823e: shr rdi, cl
    rdi = v17244;

    // 0x141e5824f: mov rax, qword ptr [rbp - 0x20]
    rax = v14253;

    // 0x141e58285: mov rcx, qword ptr [rbp - 0x108]
    rcx = v15145;

    // 0x141e582a1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v15286;

    // 0x141e582c0: mov rsi, r15
    rsi = v16187;

    // 0x141e582ca: mov rcx, rsi
    rcx = v17388;

    // 0x141e582d1: mov r8, rsi
    r8 = v17388;

    // 0x141e582db: mov rcx, qword ptr [rbp - 0x80]
    rcx = v15336;

    // 0x141e582df: mov rdx, qword ptr [rbp - 0x110]
    rdx = v15657;

    // 0x141e582e6: mov r9, qword ptr [rbp - 0x18]
    r9 = v15695;

    // 0x141e58313: mov rsi, r15
    rsi = v16187;

    // 0x141e5831d: mov rcx, rsi
    rcx = v17477;

    // 0x141e58324: mov r8, rsi
    r8 = v17477;

    // 0x141e58338: mov rdx, qword ptr [rbp - 0x78]
    rdx = v15444;

    // 0x141e58367: mov rcx, qword ptr [rbp - 0x130]
    rcx = v15528;

    // 0x141e5837c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v15616;

    // 0x141e58383: mov rax, qword ptr [rax + rcx]
    rax = v4466;

    // 0x141e5839f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v14214;

    // 0x141e583a6: mov rsi, r9
    rsi = v17589;

    // 0x141e583a9: xor rsi, rax
    rsi = t363;

    // 0x141e583ac: imul rsi, rax
    rsi = t364;

    // 0x141e583b0: mov rcx, rsi
    rcx = v17600;

    // 0x141e583b3: shr rcx, 0x3c
    rcx = t365;

    // 0x141e583b7: mov r11, rsi
    r11 = v17600;

    // 0x141e583ba: shr r11, 0x20
    r11 = t366;

    // 0x141e583be: shr r11, cl
    r11 = t367;

    // 0x141e583c1: mov rcx, qword ptr [rbp - 0x128]
    rcx = v15680;

    // 0x141e583c8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v15714;

    // 0x141e583cc: mov r8, qword ptr [rbp - 0x118]
    r8 = v15813;

    // 0x141e583d7: xor r11, rsi
    r11 = t368;

    // 0x141e583da: imul r11, rax
    r11 = t369;

    // 0x141e583e8: mov r14, r9
    r14 = v17589;

    // 0x141e583eb: xor r14, rax
    r14 = t370;

    // 0x141e583ee: imul r14, rax
    r14 = t371;

    // 0x141e583f2: mov rcx, r14
    rcx = v17668;

    // 0x141e583f5: shr rcx, 0x3c
    rcx = t372;

    // 0x141e583f9: mov rsi, r14
    rsi = v17668;

    // 0x141e583fc: shr rsi, 0x20
    rsi = t373;

    // 0x141e58400: shr rsi, cl
    rsi = t374;

    // 0x141e58403: xor rsi, r14
    rsi = t375;

    // 0x141e58406: imul rsi, rax
    rsi = t376;

    // 0x141e5840a: xor rsi, r11
    rsi = t377;

    // 0x141e58417: xor r14, rsi
    r14 = t378;

    // 0x141e58424: mov rax, r9
    rax = v17589;

    // 0x141e58427: xor rax, rdx
    rax = t379;

    // 0x141e5842a: imul rax, rdx
    rax = t380;

    // 0x141e5842e: mov rcx, rax
    rcx = v17735;

    // 0x141e58431: shr rcx, 0x3c
    rcx = t381;

    // 0x141e58435: mov rsi, rax
    rsi = v17735;

    // 0x141e58438: shr rsi, 0x20
    rsi = t382;

    // 0x141e5843c: shr rsi, cl
    rsi = t383;

    // 0x141e5843f: xor rsi, rax
    rsi = t384;

    // 0x141e58442: imul rsi, rdx
    rsi = t385;

    // 0x141e58446: xor rsi, r11
    rsi = t386;

    // 0x141e58453: xor rax, rsi
    rax = t387;

    // 0x141e58460: xor r9, r8
    r9 = t388;

    // 0x141e58463: imul r9, r8
    r9 = t389;

    // 0x141e58467: mov rcx, r9
    rcx = v17800;

    // 0x141e5846a: shr rcx, 0x3c
    rcx = t390;

    // 0x141e5846e: mov rsi, r9
    rsi = v17800;

    // 0x141e58471: shr rsi, 0x20
    rsi = t391;

    // 0x141e58475: shr rsi, cl
    rsi = t392;

    // 0x141e58478: or rax, r14
    rax = t393;

    // 0x141e5847b: xor rsi, r9
    rsi = t394;

    // 0x141e5847e: imul rsi, r8
    rsi = t395;

    // 0x141e58482: xor rsi, r11
    rsi = t396;

    // 0x141e5848f: xor rcx, rsi
    rcx = t397;

    // 0x141e58492: or rcx, rax
    rcx = t398;

    // 0x141e58495: setne al
    rax = t399;

    // 0x141e584a3: mov r11, qword ptr [rbp - 0x18]
    r11 = v17574;

    // 0x141e584b4: mov rdx, r15
    rdx = v16187;

    // 0x141e584be: mov rcx, rdx
    rcx = v17915;

    // 0x141e584c5: mov rsi, rdx
    rsi = v17915;

    // 0x141e584e0: mov rax, rsi
    rax = v17955;

    // 0x141e584e3: sub rax, r10
    rax = v17973;

    // 0x141e584e6: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v16692;

    // 0x141e584f0: sub rax, r12
    rax = v17985;

    // 0x141e584f3: mov r8, qword ptr [rbp - 0xf0]
    r8 = v17309;

    // 0x141e584fa: sub rax, r8
    rax = v17993;

    // 0x141e584fd: mov rdi, qword ptr [rbp - 0x68]
    rdi = v17095;

    // 0x141e58501: sub rax, rdi
    rax = v18003;

    // 0x141e58511: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v14173;

    // 0x141e58518: add r10, rsi
    r10 = v18031;

    // 0x141e5851e: add r10, r12
    r10 = v18041;

    // 0x141e58521: add r10, rdi
    r10 = v18049;

    // 0x141e58524: add r10, r8
    r10 = v18057;

    // 0x141e58538: add rax, rcx
    rax = v18075;

    // 0x141e5853b: mov r8, rax
    r8 = v18087;

    // 0x141e58542: mov r10, qword ptr [rbp - 0xc0]
    r10 = v13552;

    // 0x141e58552: mov rax, qword ptr [rbp - 0x30]
    rax = v16786;

    // 0x141e58559: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v14186;

    // 0x141e58560: sub r13, rcx
    r13 = t400;

    // 0x141e58563: imul r13, qword ptr [rbp - 0x40]
    r13 = v18138;

    // 0x141e58568: sub rax, rcx
    rax = t400;

    // 0x141e5856b: sub rax, r13
    rax = t401;

    // 0x141e58573: add rax, r13
    rax = v18146;

    // 0x141e58576: add rcx, rax
    rcx = t402;

    // 0x141e58579: mov rdx, qword ptr [rbp - 0x38]
    rdx = v17141;

    // 0x141e5857d: or rdx, qword ptr [rbp - 0x20]
    rdx = v17296;

    // 0x141e58581: mov r9, r11
    r9 = v17897;

    // 0x141e58588: or r9, rdx
    r9 = v18188;

    // 0x141e5858f: neg rax
    rax = t403;

    // 0x141e58596: add rax, rcx
    rax = v18178;

    // 0x141e58599: mov r13, qword ptr [rbp - 0xd8]
    r13 = v13374;

    // 0x141e585a8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v14199;

    // 0x141e585af: mov r12, qword ptr [rbp - 0x88]
    r12 = v17362;

    // 0x141e585b6: sub rcx, r12
    rcx = v18270;

    // 0x141e585c6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v16862;

    // 0x141e585d0: mov rax, qword ptr [rbp - 0x48]
    rax = v16053;

    // 0x141e585d4: mov r8, qword ptr [rbp - 0x70]
    r8 = v16552;

    // 0x141e585e8: mov rbx, qword ptr [rbp - 0x140]
    rbx = v16481;

    // 0x141e585fa: add rax, r9
    rax = v18319;

    // 0x141e58607: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v13539;

    // 0x141e5860e: sub rsi, rax
    rsi = t404;

    // 0x141e5862b: add r9, rsi
    r9 = t405;

    // 0x141e58638: or rdx, qword ptr [rbp - 0xe8]
    rdx = v13914;

    // 0x141e58643: or rdx, r14
    rdx = v18442;

    // 0x141e58646: or rdx, r11
    rdx = v17897;

    // 0x141e58649: or rdx, qword ptr [rbp - 0xe0]
    rdx = v14955;

    // 0x141e58650: or rdx, rdi
    rdx = v18458;

    // 0x141e58653: mov rax, rcx
    rax = v18274;

    // 0x141e58656: imul rax, rdx
    rax = v18472;

    // 0x141e5865a: add rax, r12
    rax = v18474;

    // 0x141e5866b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v16786;

    // 0x141e58687: or rax, rcx
    rax = v18542;

    // 0x141e5868a: mov rcx, qword ptr [rbp - 0x148]
    rcx = v14227;

    // 0x141e58691: sub rcx, rax
    rcx = v18556;

    // 0x141e58694: imul rcx, rdx
    rcx = v18558;

    // 0x141e58698: add rcx, rax
    rcx = v18566;

    // 0x141e586af: mov rax, qword ptr [rbp - 0x158]
    rax = v13526;

    // 0x141e586df: lea r13, [rdx + rax]
    r13 = v18624;

    // 0x141e586e7: sub rdx, r13
    rdx = v18620;

    // 0x141e586f4: add r12, rdx
    r12 = v18640;

    // 0x141e586f7: mov r15, qword ptr [rbp - 0x40]
    r15 = v16664;

    // 0x141e586fb: imul r12, r15
    r12 = v18642;

    // 0x141e5870f: mov r11, qword ptr [rbp - 0x60]
    r11 = v17077;

    // 0x141e58717: sub rdx, rdi
    rdx = v18656;

    // 0x141e58727: mov rbx, qword ptr [rbp - 0x38]
    rbx = v17141;

    // 0x141e5872f: or rbx, qword ptr [rbp - 0xe8]
    rbx = v13914;

    // 0x141e58736: or rbx, r14
    rbx = v18442;

    // 0x141e58739: or rbx, qword ptr [rbp - 0xe0]
    rbx = v14955;

    // 0x141e58740: or rbx, qword ptr [rbp - 0x10]
    rbx = v18718;

    // 0x141e58751: imul rbx, rcx
    rbx = v18610;

    // 0x141e5876e: mov r14, qword ptr [rbp - 0x20]
    r14 = v17296;

    // 0x141e58776: sub rcx, rax
    rcx = v18771;

    // 0x141e58779: add rbx, rax
    rbx = v18779;

    // 0x141e58789: mov rbx, qword ptr [rbp - 0x18]
    rbx = v17897;

    // 0x141e58791: add rax, rcx
    rax = v18821;

    // 0x141e58794: mov r10, qword ptr [rbp - 0xd8]
    r10 = v13374;

    // 0x141e587a2: mov rax, qword ptr [rbp - 0x150]
    rax = v14240;

    // 0x141e587a9: mov r8, qword ptr [rbp - 0x90]
    r8 = v17561;

    // 0x141e587b0: sub r8, rax
    r8 = t406;

    // 0x141e587b3: imul r8, r15
    r8 = v18850;

    // 0x141e587b7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v17345;

    // 0x141e587be: sub rcx, rax
    rcx = t407;

    // 0x141e587c1: sub rcx, r8
    rcx = t408;

    // 0x141e587c8: add rcx, r8
    rcx = v18858;

    // 0x141e587cb: add rax, rcx
    rax = t409;

    // 0x141e587ce: neg rcx
    rcx = t410;

    // 0x141e587d6: add rcx, rax
    rcx = v18892;

    // 0x141e587e0: mov rax, qword ptr [rbp - 0xa0]
    rax = v17955;

    // 0x141e587ee: sub rax, r9
    rax = v18933;

    // 0x141e587f1: mov rcx, rax
    rcx = v18941;

    // 0x141e58801: mov r8, qword ptr [rbp - 0xd0]
    r8 = v14173;

    // 0x141e58808: mov rcx, qword ptr [rbp - 0x48]
    rcx = v16053;

    // 0x141e5880f: add rcx, qword ptr [rbp - 0xb0]
    rcx = v18965;

    // 0x141e58816: add rcx, r9
    rcx = v18973;

    // 0x141e58819: mov r9, rcx
    r9 = v18981;

    // 0x141e5882d: add rcx, rax
    rcx = v18993;

    // 0x141e58837: mov r9, qword ptr [rbp - 0xc8]
    r9 = v14129;

    // 0x141e58855: add rax, rcx
    rax = v19036;

    // 0x141e5886e: sub rdx, rsi
    rdx = v18680;

    // 0x141e58882: sub rdx, rcx
    rdx = v19073;

    // 0x141e58896: add rax, r9
    rax = v19024;

    // 0x141e58899: add rax, r13
    rax = v19117;

    // 0x141e5889f: add rax, rdi
    rax = v19133;

    // 0x141e588a2: add rax, rsi
    rax = v19141;

    // 0x141e588a5: add rax, rcx
    rax = v19149;

    // 0x141e588a8: add rax, rdx
    rax = v19157;

    // 0x141e588bc: mov r12, r10
    r12 = v18833;

    // 0x141e588c6: pop rbp
    rbp = v12708;

    // 0x14049158a: mov rsp, r12
    rsp = v19191;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v18238;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v18478;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12676;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12678;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12686;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v18570;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v18825;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12700;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12702;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v12704;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12708;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12710;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13104;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12718;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v18912;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v19305;

    // 0x14038d0c9: pop rax
    rax = v19535;

    // 0x14038d18b: pop rbx
    rbx = v19269;

    // 0x14038d18c: pop rax
    rax = v19582;

    // 0x142945e0f: mov rax, qword ptr [r12]
    rax = v19931;

    // 0x141846c9d: mov rbp, rsp
    rbp = v20024;

    // 0x141846ca0: sub rsp, 0x148
    rsp = 0x7fff001fece8;

    // 0x141846ca7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v19644;

    // 0x141846cb6: mov r14, qword ptr [r12 + 0x198]
    r14 = v19985;

    // 0x141846ce5: mov r10, qword ptr [r12 + 0xf0]
    r10 = v19660;

    // 0x141846d15: mov rdi, rax
    rdi = v20134;

    // 0x141846d18: mov r9, rax
    r9 = v20134;

    // 0x141846d1b: xor rdi, rsi
    rdi = v20136;

    // 0x141846d22: mov rcx, rdi
    rcx = v20149;

    // 0x141846d29: mov rax, rdi
    rax = v20149;

    // 0x141846d51: mov rsi, r9
    rsi = v20140;

    // 0x141846d54: xor rsi, rdx
    rsi = v20199;

    // 0x141846d5b: mov rcx, rsi
    rcx = v20210;

    // 0x141846d62: mov rdi, rsi
    rdi = v20210;

    // 0x141846d76: mov r11, rdi
    r11 = v20246;

    // 0x141846d83: mov rsi, r9
    rsi = v20140;

    // 0x141846d8a: xor rsi, rdx
    rsi = v20259;

    // 0x141846d91: mov rcx, rsi
    rcx = v20281;

    // 0x141846d98: mov rdi, rsi
    rdi = v20281;

    // 0x141846dd1: mov rax, r13
    rax = v20107;

    // 0x141846dd9: or rsi, rcx
    rsi = v20312;

    // 0x141846de9: mov rdi, r9
    rdi = v20140;

    // 0x141846dec: xor rdi, rsi
    rdi = v20385;

    // 0x141846df3: mov rcx, rdi
    rcx = v20396;

    // 0x141846dfa: mov r9, rdi
    r9 = v20396;

    // 0x141846e29: imul r8, rcx
    r8 = v20180;

    // 0x141846e3d: mov rax, qword ptr [r12 + 0x120]
    rax = v19261;

    // 0x141846e49: sub rax, r13
    rax = t411;

    // 0x141846e50: add rdx, rax
    rdx = t412;

    // 0x141846e5d: mov r9, r10
    r9 = v20105;

    // 0x141846e60: mov rdi, r10
    rdi = v20105;

    // 0x141846e63: xor rdi, rsi
    rdi = v20536;

    // 0x141846e6a: mov rcx, rdi
    rcx = v20549;

    // 0x141846e71: mov rax, rdi
    rax = v20549;

    // 0x141846e85: add rbx, rdx
    rbx = t413;

    // 0x141846e99: mov rsi, r10
    rsi = v20105;

    // 0x141846e9c: xor rsi, rdx
    rsi = v20599;

    // 0x141846ea3: mov rcx, rsi
    rcx = v20610;

    // 0x141846eaa: mov r15, rsi
    r15 = v20610;

    // 0x141846ec8: mov rsi, r10
    rsi = v20105;

    // 0x141846ecb: xor rsi, rdx
    rsi = v20657;

    // 0x141846ed2: mov rcx, rsi
    rcx = v20668;

    // 0x141846ed9: mov rdi, rsi
    rdi = v20668;

    // 0x141846ef0: mov r10, rcx
    r10 = v20699;

    // 0x141846f11: mov rdi, rax
    rdi = v20739;

    // 0x141846f1b: imul r8, qword ptr [rbp - 0x18]
    r8 = v20479;

    // 0x141846f49: mov rax, qword ptr [r12 + 8]
    rax = v19219;

    // 0x141846f5c: imul rax, rsi
    rax = t414;

    // 0x141846f67: mov rdx, qword ptr [r12 + 0x88]
    rdx = v19239;

    // 0x141846f6f: add rdx, rax
    rdx = t415;

    // 0x141846f79: mov rax, qword ptr [r12 + 0x170]
    rax = v19275;

    // 0x141846f81: add rax, rcx
    rax = t416;

    // 0x141846f8d: mov rcx, rdi
    rcx = v20746;

    // 0x141846fa0: mov rsi, r9
    rsi = v20538;

    // 0x141846faa: xor rsi, rdx
    rsi = v20905;

    // 0x141846fb1: mov rcx, rsi
    rcx = v20927;

    // 0x141846fb8: mov r10, rsi
    r10 = v20927;

    // 0x141846ff4: mov rax, qword ptr [rbp - 0x28]
    rax = v20496;

    // 0x141846ff8: add rax, rdx
    rax = t417;

    // 0x141846ffb: neg rax
    rax = t418;

    // 0x141846ffe: add rax, rbp
    rax = t419;

    // 0x141847001: add rax, -0x148
    rax = t420;

    // 0x141847011: add rdi, rax
    rdi = t421;

    // 0x14184701b: mov rax, qword ptr [r12]
    rax = v19964;

    // 0x141847026: mov rax, qword ptr [r12 + 0x30]
    rax = v19225;

    // 0x141847032: mov rax, qword ptr [r12 + 0x48]
    rax = v19229;

    // 0x14184703b: mov rax, qword ptr [r12 + 0xa8]
    rax = v19569;

    // 0x141847047: mov rax, qword ptr [r12 + 0xe8]
    rax = v19249;

    // 0x141847056: mov rax, qword ptr [r12 + 0xf8]
    rax = v19253;

    // 0x141847065: mov rax, qword ptr [r12 + 0x150]
    rax = v19657;

    // 0x141847074: mov rax, qword ptr [r12 + 0x158]
    rax = v19271;

    // 0x141847099: or r14, rax
    r14 = v21175;

    // 0x1418470a6: mov rax, r14
    rax = v21188;

    // 0x1418470a9: xor rax, r12
    rax = v21195;

    // 0x1418470b0: mov rcx, rax
    rcx = v21206;

    // 0x1418470b7: mov rsi, rax
    rsi = v21206;

    // 0x1418470c4: mov r8, rsi
    r8 = v21235;

    // 0x1418470d1: mov r10, r14
    r10 = v21188;

    // 0x1418470d4: xor r10, rsi
    r10 = v21244;

    // 0x1418470db: mov rcx, r10
    rcx = v21255;

    // 0x1418470e2: mov rax, r10
    rax = v21255;

    // 0x141847104: mov r10, r14
    r10 = v21188;

    // 0x141847107: xor r10, rsi
    r10 = v21306;

    // 0x14184710e: mov rcx, r10
    rcx = v21317;

    // 0x141847115: mov r12, r10
    r12 = v21317;

    // 0x14184714a: or rax, rcx
    rax = v21348;

    // 0x14184714d: mov r12, rax
    r12 = v21393;

    // 0x14184715e: mov rsi, r14
    rsi = v21188;

    // 0x141847161: xor rsi, rax
    rsi = v21413;

    // 0x141847168: mov rcx, rsi
    rcx = v21424;

    // 0x14184716f: mov r10, rsi
    r10 = v21424;

    // 0x1418471a1: or rax, r12
    rax = v21400;

    // 0x1418471a8: add rdx, qword ptr [rbp - 0x10]
    rdx = t422;

    // 0x1418471ac: sub rdx, rbx
    rdx = v21520;

    // 0x1418471b9: add rax, rdx
    rax = t423;

    // 0x1418471c0: add rax, rdi
    rax = v21538;

    // 0x1418471c3: lea rdx, [rbx + r13]
    rdx = v20107;

    // 0x1418471c7: mov r12, qword ptr [rbp - 0x18]
    r12 = v20092;

    // 0x1418471cb: imul rax, r12
    rax = v21550;

    // 0x1418471e8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v20059;

    // 0x1418471ef: mov rcx, qword ptr [rbp - 0x38]
    rcx = v21108;

    // 0x14184723d: imul rdi, rsi
    rdi = v21642;

    // 0x14184724a: mov r11, rcx
    r11 = v21597;

    // 0x141847250: imul rax, r12
    rax = v21704;

    // 0x141847268: add rdi, qword ptr [rbp - 0x28]
    rdi = t424;

    // 0x141847276: mov r10, rbx
    r10 = v21588;

    // 0x14184727c: add rdi, rax
    rdi = t425;

    // 0x14184727f: mov r9, rdi
    r9 = v21774;

    // 0x141847289: mov rax, qword ptr [rbp - 0xd0]
    rax = v20796;

    // 0x141847293: imul rax, rsi
    rax = v21797;

    // 0x1418472c2: add rcx, rdi
    rcx = v21840;

    // 0x1418472c5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v20776;

    // 0x1418472d2: mov rbx, rcx
    rbx = v21868;

    // 0x1418472e9: mov rsi, r11
    rsi = v21720;

    // 0x141847310: mov rdi, r10
    rdi = v21765;

    // 0x141847337: mov r10, rsi
    r10 = v21976;

    // 0x141847342: mov rsi, r9
    rsi = v21782;

    // 0x141847345: shr rsi, cl
    rsi = t426;

    // 0x14184734f: imul rax, r12
    rax = v21958;

    // 0x14184735d: mov r11, qword ptr [rbp - 0xb0]
    r11 = v20538;

    // 0x141847364: mov rdi, r11
    rdi = v22029;

    // 0x141847367: xor rdi, rsi
    rdi = v22027;

    // 0x14184736e: mov rcx, rdi
    rcx = v22040;

    // 0x141847375: mov r9, rdi
    r9 = v22040;

    // 0x14184739a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v20987;

    // 0x1418473a9: mov r15, rax
    r15 = v22139;

    // 0x1418473c1: mov rdx, r9
    rdx = v22099;

    // 0x1418473c4: sub rdx, rax
    rdx = v22173;

    // 0x1418473d1: mov r10, r11
    r10 = v22029;

    // 0x1418473d4: xor r10, r9
    r10 = v22183;

    // 0x1418473db: mov rcx, r10
    rcx = v22194;

    // 0x1418473e2: mov rdi, r10
    rdi = v22194;

    // 0x14184740a: mov r10, r11
    r10 = v22029;

    // 0x14184740d: xor r10, r9
    r10 = v22244;

    // 0x141847414: mov rcx, r10
    rcx = v22255;

    // 0x14184741b: mov rdx, r10
    rdx = v22255;

    // 0x141847439: mov r10, r11
    r10 = v22029;

    // 0x14184743c: mov r13, r11
    r13 = v22029;

    // 0x14184743f: xor r10, r9
    r10 = v22302;

    // 0x141847446: mov rcx, r10
    rcx = v22315;

    // 0x14184744d: mov r11, r10
    r11 = v22315;

    // 0x14184747b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v21663;

    // 0x141847486: imul rbx, r12
    rbx = v21876;

    // 0x1418474a8: mov r10, r13
    r10 = v22306;

    // 0x1418474ab: xor r10, r9
    r10 = v22435;

    // 0x1418474b2: mov rcx, r10
    rcx = v22446;

    // 0x1418474b9: mov r11, r10
    r11 = v22446;

    // 0x1418474e4: mov r10, rcx
    r10 = v22507;

    // 0x1418474f5: mov r9, r13
    r9 = v22306;

    // 0x1418474f8: xor r9, rdi
    r9 = v22527;

    // 0x1418474ff: mov rcx, r9
    rcx = v22538;

    // 0x141847506: mov r11, r9
    r11 = v22538;

    // 0x14184750d: shr r11, cl
    r11 = v22553;

    // 0x141847521: add rsi, rax
    rsi = v22169;

    // 0x141847524: mov rax, r11
    rax = v22578;

    // 0x141847527: sub rax, rsi
    rax = v22604;

    // 0x141847541: mov r9, qword ptr [rbp - 0x58]
    r9 = v20140;

    // 0x141847545: xor r9, rax
    r9 = v22624;

    // 0x14184754c: mov rcx, r9
    rcx = v22635;

    // 0x141847553: mov rdi, r9
    rdi = v22635;

    // 0x141847568: mov rcx, rdi
    rcx = v22675;

    // 0x141847576: mov rax, qword ptr [rbp - 0x40]
    rax = v20059;

    // 0x14184757a: mov rdi, r12
    rdi = v21560;

    // 0x141847591: sub r13, rbx
    r13 = v22723;

    // 0x141847594: imul r13, rax
    r13 = v22725;

    // 0x141847598: sub rcx, rsi
    rcx = v22682;

    // 0x14184759b: sub rcx, rdx
    rcx = v22737;

    // 0x1418475ae: mov rcx, qword ptr [rbp - 0x30]
    rcx = v20457;

    // 0x1418475b8: imul rax, rcx
    rax = v22763;

    // 0x1418475d1: xor r14, r9
    r14 = v22812;

    // 0x1418475d8: mov rcx, r14
    rcx = v22821;

    // 0x1418475df: mov r10, r14
    r10 = v22821;

    // 0x1418475ed: mov r15, qword ptr [rbp - 0x60]
    r15 = v21491;

    // 0x141847602: sub r10, rsi
    r10 = v22872;

    // 0x141847605: sub r10, rdx
    r10 = v22879;

    // 0x141847625: mov r12, qword ptr [rbp - 0x78]
    r12 = v21095;

    // 0x141847629: mov r10, r12
    r10 = v22923;

    // 0x14184762c: xor r10, r9
    r10 = v22921;

    // 0x141847633: mov rcx, r10
    rcx = v22934;

    // 0x14184763a: mov r8, r10
    r8 = v22934;

    // 0x141847651: mov r14, r12
    r14 = v22923;

    // 0x141847654: xor r14, r11
    r14 = v22970;

    // 0x14184765b: mov rcx, r14
    rcx = v22981;

    // 0x141847662: mov r10, r14
    r10 = v22981;

    // 0x141847684: mov r11, r12
    r11 = v22923;

    // 0x141847687: xor r11, r9
    r11 = v23032;

    // 0x14184768e: mov rcx, r11
    rcx = v23043;

    // 0x141847695: mov r14, r11
    r14 = v23043;

    // 0x1418476d0: mov r11, r12
    r11 = v22923;

    // 0x1418476d3: xor r11, r10
    r11 = v23115;

    // 0x1418476da: mov rcx, r11
    rcx = v23126;

    // 0x1418476e1: mov r14, r11
    r14 = v23126;

    // 0x141847702: imul rdi, r15
    rdi = v22913;

    // 0x14184771a: mov r11, r12
    r11 = v22923;

    // 0x14184771d: xor r11, r9
    r11 = v23202;

    // 0x141847724: mov rcx, r11
    rcx = v23213;

    // 0x14184772b: mov r12, r11
    r12 = v23213;

    // 0x141847747: mov rcx, r12
    rcx = v23260;

    // 0x14184774a: sub rcx, rsi
    rcx = v23278;

    // 0x14184774d: sub rcx, rdx
    rcx = v23280;

    // 0x141847766: add rbx, qword ptr [rbp - 0xc8]
    rbx = v21069;

    // 0x141847787: add rax, rdx
    rax = v23364;

    // 0x141847798: mov rcx, qword ptr [rbp - 0x80]
    rcx = v20815;

    // 0x14184779c: imul rax, rcx
    rax = t427;

    // 0x1418477ad: imul rdi, rcx
    rdi = t428;

    // 0x1418477bb: mov r8, qword ptr [rbp - 0x40]
    r8 = v20059;

    // 0x1418477c2: add rcx, qword ptr [rbp - 0x88]
    rcx = t429;

    // 0x1418477c9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v20847;

    // 0x1418477d5: add rax, rdx
    rax = v23399;

    // 0x1418477d8: sub rdi, rdx
    rdi = v23412;

    // 0x1418477db: sub rcx, rdx
    rcx = v23427;

    // 0x1418477de: mov r11, qword ptr [rbp - 0x50]
    r11 = v22507;

    // 0x1418477e2: or r11, qword ptr [rbp - 0x58]
    r11 = v22703;

    // 0x1418477e6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v22139;

    // 0x1418477ea: or rsi, qword ptr [rbp - 0x30]
    rsi = v22773;

    // 0x1418477ee: mov rdx, rsi
    rdx = v23476;

    // 0x1418477f1: mov r9, rsi
    r9 = v23476;

    // 0x141847802: imul rdx, rdi
    rdx = v23449;

    // 0x141847806: sub rcx, rdx
    rcx = t430;

    // 0x141847813: add rsi, rcx
    rsi = t431;

    // 0x141847816: add rax, rdx
    rax = t432;

    // 0x141847819: mov rcx, rdi
    rcx = v23449;

    // 0x141847823: imul rsi, r15
    rsi = v23530;

    // 0x141847827: add rax, rsi
    rax = t433;

    // 0x14184782a: sub rcx, rsi
    rcx = t434;

    // 0x141847835: add rcx, rax
    rcx = v23571;

    // 0x141847849: mov rsi, r8
    rsi = v23418;

    // 0x14184785c: and rcx, qword ptr [rbp - 0xf0]
    rcx = t435;

    // 0x141847863: mov r8, qword ptr [rbp - 0xa8]
    r8 = v21082;

    // 0x14184786a: sub r8, rcx
    r8 = t436;

    // 0x14184786d: mov rax, qword ptr [rbp - 0x10]
    rax = v22382;

    // 0x141847871: or rax, r11
    rax = v23659;

    // 0x141847874: or rax, r9
    rax = v23661;

    // 0x14184787b: imul rax, r8
    rax = v23651;

    // 0x14184788c: sub rdx, rcx
    rdx = t437;

    // 0x14184788f: sub rdx, rax
    rdx = t438;

    // 0x14184789c: add rsi, rdx
    rsi = t439;

    // 0x14184789f: add rcx, rax
    rcx = t440;

    // 0x1418478a2: mov rdx, r8
    rdx = v23651;

    // 0x1418478a8: imul rsi, r15
    rsi = v23717;

    // 0x1418478ac: add rcx, rsi
    rcx = t441;

    // 0x1418478af: sub rdx, rsi
    rdx = t442;

    // 0x1418478b6: add rdx, rcx
    rdx = v23747;

    // 0x1418478c5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v21566;

    // 0x1418478cd: mov r13, qword ptr [rbp - 0xc0]
    r13 = v21134;

    // 0x1418478d4: shr r13d, 9
    r13 = t443;

    // 0x1418478d8: and r13d, 0xff8
    r13 = t444;

    // 0x1418478e9: mov rsi, rdx
    rsi = v23788;

    // 0x1418478ec: mov edx, r13d
    rdx = t444;

    // 0x1418478f1: add r13d, ecx
    r13 = t444;

    // 0x1418478f4: mov r10d, r13d
    r10 = t444;

    // 0x1418478f7: sub r13d, edx
    r13 = t444;

    // 0x141847904: mov r11, qword ptr [rbp - 0xb8]
    r11 = v21121;

    // 0x14184790b: imul rdi, r11
    rdi = t445;

    // 0x14184791d: imul r11, rdx
    r11 = t446;

    // 0x141847924: mov ecx, 0x3fffffff
    rcx = 0x3fffffff;

    // 0x141847929: and r15d, ecx
    r15 = 0x0;

    // 0x14184792c: and r10d, ecx
    r10 = t447;

    // 0x14184792f: and r13d, ecx
    r13 = t448;

    // 0x141847932: mov rdi, rsi
    rdi = v23841;

    // 0x141847941: or edx, r8d
    rdx = 0x3ffff;

    // 0x141847952: setb bl
    rbx = 0x0;

    // 0x141847962: seta al
    rax = 0x0;

    // 0x14184796e: adc r8d, r14d
    r8 = t449;

    // 0x141847971: mov esi, r8d
    rsi = t449;

    // 0x141847974: and esi, ecx
    rsi = t450;

    // 0x141847979: sbb r8d, 0
    r8 = t449;

    // 0x14184797d: mov r14d, r8d
    r14 = t449;

    // 0x141847980: shl r8, 0x1e
    r8 = t451;

    // 0x141847984: or r13, r8
    r13 = t452;

    // 0x141847987: and r14d, ecx
    r14 = t453;

    // 0x141847994: and r8d, ecx
    r8 = 0x3ffff;

    // 0x14184799a: setb r10b
    r10 = 0x3ff00;

    // 0x1418479a4: sete dil
    rdi = 0x1;

    // 0x1418479a8: mov r12d, 0x3ffff
    r12 = 0x3ffff;

    // 0x1418479ae: add r9d, r12d
    r9 = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t454;
    *(uint8_t*)0x7fff001fee4e = t455;
    *(uint8_t*)0x7fff001fee4d = t456;
    *(uint8_t*)0x7fff001fee4c = t457;
    *(uint8_t*)0x7fff001fee4b = t458;
    *(uint8_t*)0x7fff001fee4a = t459;
    *(uint8_t*)0x7fff001fee49 = t460;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t461;
    *(uint8_t*)0x7fff001fee76 = t462;
    *(uint8_t*)0x7fff001fee75 = t463;
    *(uint8_t*)0x7fff001fee74 = t464;
    *(uint8_t*)0x7fff001fee73 = t465;
    *(uint8_t*)0x7fff001fee72 = t466;
    *(uint8_t*)0x7fff001fee71 = t467;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t468;
    *(uint8_t*)0x7fff001fee96 = t469;
    *(uint8_t*)0x7fff001fee95 = t470;
    *(uint8_t*)0x7fff001fee94 = t471;
    *(uint8_t*)0x7fff001fee93 = t472;
    *(uint8_t*)0x7fff001fee92 = t473;
    *(uint8_t*)0x7fff001fee91 = t474;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t475;
    *(uint8_t*)0x7fff001feece = t476;
    *(uint8_t*)0x7fff001feecd = t477;
    *(uint8_t*)0x7fff001feecc = t478;
    *(uint8_t*)0x7fff001feecb = t479;
    *(uint8_t*)0x7fff001feeca = t480;
    *(uint8_t*)0x7fff001feec9 = t481;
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
    *(uint8_t*)0x7fff001fee27 = t482;
    *(uint8_t*)0x7fff001fee26 = t483;
    *(uint8_t*)0x7fff001fee25 = t484;
    *(uint8_t*)0x7fff001fee24 = t485;
    *(uint8_t*)0x7fff001fee23 = t486;
    *(uint8_t*)0x7fff001fee22 = t487;
    *(uint8_t*)0x7fff001fee21 = t488;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t489;
    *(uint8_t*)0x7fff001fef2e = t490;
    *(uint8_t*)0x7fff001fef2d = t491;
    *(uint8_t*)0x7fff001fef2c = t492;
    *(uint8_t*)0x7fff001fef2b = t493;
    *(uint8_t*)0x7fff001fef2a = t494;
    *(uint8_t*)0x7fff001fef29 = t495;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t496;
    *(uint8_t*)0x7fff001fef3e = t497;
    *(uint8_t*)0x7fff001fef3d = t498;
    *(uint8_t*)0x7fff001fef3c = t499;
    *(uint8_t*)0x7fff001fef3b = t500;
    *(uint8_t*)0x7fff001fef3a = t501;
    *(uint8_t*)0x7fff001fef39 = t502;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t503;
    *(uint8_t*)0x7fff001fef46 = t504;
    *(uint8_t*)0x7fff001fef45 = t505;
    *(uint8_t*)0x7fff001fef44 = t506;
    *(uint8_t*)0x7fff001fef43 = t507;
    *(uint8_t*)0x7fff001fef42 = t508;
    *(uint8_t*)0x7fff001fef41 = t509;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t510;
    *(uint8_t*)0x7fff001fef66 = t511;
    *(uint8_t*)0x7fff001fef65 = t512;
    *(uint8_t*)0x7fff001fef64 = t513;
    *(uint8_t*)0x7fff001fef63 = t514;
    *(uint8_t*)0x7fff001fef62 = t515;
    *(uint8_t*)0x7fff001fef61 = t516;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t517;
    *(uint8_t*)0x7fff001fef96 = t518;
    *(uint8_t*)0x7fff001fef95 = t519;
    *(uint8_t*)0x7fff001fef94 = t520;
    *(uint8_t*)0x7fff001fef93 = t521;
    *(uint8_t*)0x7fff001fef92 = t522;
    *(uint8_t*)0x7fff001fef91 = t523;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t524;
    *(uint8_t*)0x7fff001fef9e = t525;
    *(uint8_t*)0x7fff001fef9d = t526;
    *(uint8_t*)0x7fff001fef9c = t527;
    *(uint8_t*)0x7fff001fef9b = t528;
    *(uint8_t*)0x7fff001fef9a = t529;
    *(uint8_t*)0x7fff001fef99 = t530;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t531;
    *(uint8_t*)0x7fff001fefb6 = t532;
    *(uint8_t*)0x7fff001fefb5 = t533;
    *(uint8_t*)0x7fff001fefb4 = t534;
    *(uint8_t*)0x7fff001fefb3 = t535;
    *(uint8_t*)0x7fff001fefb2 = t536;
    *(uint8_t*)0x7fff001fefb1 = t537;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140421e2a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142904557: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142904568: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14079d491: push rbp
    *(uint8_t*)0x7fff001fee37 = t510;
    *(uint8_t*)0x7fff001fee36 = t511;
    *(uint8_t*)0x7fff001fee35 = t512;
    *(uint8_t*)0x7fff001fee34 = t513;
    *(uint8_t*)0x7fff001fee33 = t514;
    *(uint8_t*)0x7fff001fee32 = t515;
    *(uint8_t*)0x7fff001fee31 = t516;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14079d4c6: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfec721ed20e0a939;

    // 0x14079d4d9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfec721ed20e0a93a;

    // 0x14079d4e3: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2841;

    // 0x14079d4f3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x21931820e621fea;

    // 0x14079d4f9: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2873;

    // 0x14079d511: cmp r15, rax
    *(bytes<0>*)<sym> = 0x21931820e621fe9;

    // 0x14079d51b: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v2905;

    // 0x14079d529: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t538;
    *(uint8_t*)0x7fff001fede6 = t539;
    *(uint8_t*)0x7fff001fede5 = t540;
    *(uint8_t*)0x7fff001fede4 = t541;
    *(uint8_t*)0x7fff001fede3 = t542;
    *(uint8_t*)0x7fff001fede2 = t543;
    *(uint8_t*)0x7fff001fede1 = t544;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x14079d530: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t545;
    *(uint8_t*)0x7fff001fee26 = t546;
    *(uint8_t*)0x7fff001fee25 = t547;
    *(uint8_t*)0x7fff001fee24 = t548;
    *(uint8_t*)0x7fff001fee23 = t549;
    *(uint8_t*)0x7fff001fee22 = t550;
    *(uint8_t*)0x7fff001fee21 = t551;
    *(uint64_t*)0x7fff001fee20 = v2933;

    // 0x14079d547: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2970;

    // 0x14079d601: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3188;

    // 0x14079d608: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t552;
    *(uint8_t*)0x7fff001feda6 = t553;
    *(uint8_t*)0x7fff001feda5 = t554;
    *(uint8_t*)0x7fff001feda4 = t555;
    *(uint8_t*)0x7fff001feda3 = t556;
    *(uint8_t*)0x7fff001feda2 = t557;
    *(uint8_t*)0x7fff001feda1 = t558;
    *(uint64_t*)0x7fff001feda0 = v3055;

    // 0x14079d660: cmp rbx, rcx
    *(bytes<0>*)<sym> = t559;

    // 0x14079d68f: and r15d, eax
    *(bytes<0>*)<sym> = t560;

    // 0x14079d692: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t561;
    *(uint8_t*)0x7fff001fedc6 = t562;
    *(uint8_t*)0x7fff001fedc5 = t563;
    *(uint8_t*)0x7fff001fedc4 = t564;
    *(uint8_t*)0x7fff001fedc3 = t565;
    *(uint8_t*)0x7fff001fedc2 = t566;
    *(uint8_t*)0x7fff001fedc1 = t567;
    *(uint64_t*)0x7fff001fedc0 = v3370;

    // 0x14079d6e0: cmp r10, rcx
    *(bytes<0>*)<sym> = t568;

    // 0x14079d6e7: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = t569;
    *(uint8_t*)0x7fff001fee2f = t569;

    // 0x14079d6f8: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t570;
    *(uint8_t*)0x7fff001fed9e = t571;
    *(uint8_t*)0x7fff001fed9d = t572;
    *(uint8_t*)0x7fff001fed9c = t573;
    *(uint8_t*)0x7fff001fed9b = t574;
    *(uint8_t*)0x7fff001fed9a = t575;
    *(uint8_t*)0x7fff001fed99 = t576;
    *(uint64_t*)0x7fff001fed98 = v2886;

    // 0x14079d721: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t577;
    *(uint8_t*)0x7fff001fed56 = t578;
    *(uint8_t*)0x7fff001fed55 = t579;
    *(uint8_t*)0x7fff001fed54 = t580;
    *(uint8_t*)0x7fff001fed53 = t581;
    *(uint8_t*)0x7fff001fed52 = t582;
    *(uint8_t*)0x7fff001fed51 = t583;
    *(uint64_t*)0x7fff001fed50 = v3466;

    // 0x14079d735: cmp rbx, rcx
    *(bytes<0>*)<sym> = t584;

    // 0x14079d73c: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v3581;

    // 0x14079d783: cmp rbx, r10
    *(bytes<0>*)<sym> = t585;

    // 0x14079d78e: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed94 = t586;
    *(uint32_t*)0x7fff001fed94 = t587;

    // 0x14079d79a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3689;

    // 0x14079d7a5: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3707;

    // 0x14079d7af: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3720;

    // 0x14079d7e0: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t588;
    *(uint8_t*)0x7fff001fed0e = t589;
    *(uint8_t*)0x7fff001fed0d = t590;
    *(uint8_t*)0x7fff001fed0c = t591;
    *(uint8_t*)0x7fff001fed0b = t592;
    *(uint8_t*)0x7fff001fed0a = t593;
    *(uint8_t*)0x7fff001fed09 = t594;
    *(uint64_t*)0x7fff001fed08 = v3768;

    // 0x14079d7fd: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t595;
    *(uint8_t*)0x7fff001fed06 = t596;
    *(uint8_t*)0x7fff001fed05 = t597;
    *(uint8_t*)0x7fff001fed04 = t598;
    *(uint8_t*)0x7fff001fed03 = t599;
    *(uint8_t*)0x7fff001fed02 = t600;
    *(uint8_t*)0x7fff001fed01 = t601;
    *(uint64_t*)0x7fff001fed00 = v3789;

    // 0x14079d808: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3808;

    // 0x14079d814: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t602;
    *(uint8_t*)0x7fff001fed5e = t603;
    *(uint8_t*)0x7fff001fed5d = t604;
    *(uint8_t*)0x7fff001fed5c = t605;
    *(uint8_t*)0x7fff001fed5b = t606;
    *(uint8_t*)0x7fff001fed5a = t607;
    *(uint8_t*)0x7fff001fed59 = t608;
    *(uint64_t*)0x7fff001fed58 = v3821;

    // 0x14079d820: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3834;

    // 0x14079d82c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t609;
    *(uint8_t*)0x7fff001fed3e = t610;
    *(uint8_t*)0x7fff001fed3d = t611;
    *(uint8_t*)0x7fff001fed3c = t612;
    *(uint8_t*)0x7fff001fed3b = t613;
    *(uint8_t*)0x7fff001fed3a = t614;
    *(uint8_t*)0x7fff001fed39 = t615;
    *(uint64_t*)0x7fff001fed38 = v3847;

    // 0x14079d83b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t616;
    *(uint8_t*)0x7fff001fed66 = t617;
    *(uint8_t*)0x7fff001fed65 = t618;
    *(uint8_t*)0x7fff001fed64 = t619;
    *(uint8_t*)0x7fff001fed63 = t620;
    *(uint8_t*)0x7fff001fed62 = t621;
    *(uint8_t*)0x7fff001fed61 = t622;
    *(uint64_t*)0x7fff001fed60 = v3860;

    // 0x14079d84a: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3873;

    // 0x14079d859: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3886;

    // 0x14079d868: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3899;

    // 0x14079d877: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t623;
    *(uint8_t*)0x7fff001fed46 = t624;
    *(uint8_t*)0x7fff001fed45 = t625;
    *(uint8_t*)0x7fff001fed44 = t626;
    *(uint8_t*)0x7fff001fed43 = t627;
    *(uint8_t*)0x7fff001fed42 = t628;
    *(uint8_t*)0x7fff001fed41 = t629;
    *(uint64_t*)0x7fff001fed40 = v3912;

    // 0x14079d888: mov word ptr [rax + r14], cx
    *(uint8_t*)0x577 = 0x0;
    *(uint8_t*)0x576 = 0x0;
    *(uint16_t*)0x576 = 0x0;

    // 0x14079d8e1: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3179;

    // 0x14079d910: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14079d93f: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4132;

    // 0x14079d94e: mov dword ptr [rbp - 0x58], ebx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x14079d95b: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4176;

    // 0x14079d96a: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079d970: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x2eca32;

    // 0x14079d992: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x14079d9a3: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4292;

    // 0x14079d9ae: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4314;

    // 0x14079d9c3: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079d9d2: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079d9df: cmp edx, edi
    *(bytes<0>*)<sym> = 0x15c8ff;

    // 0x14079da0d: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x5ef = 0x8b;
    *(uint8_t*)0x5ee = 0x94;
    *(uint8_t*)0x5ed = 0x95;
    *(uint8_t*)0x5ec = 0x72;
    *(uint8_t*)0x5eb = 0x3f;
    *(uint8_t*)0x5ea = 0xee;
    *(uint8_t*)0x5e9 = 0xca;
    *(uint64_t*)0x5e8 = v4466;

    // 0x14079da48: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v4174;

    // 0x14079da7f: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079da89: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x1c98a7;

    // 0x14079dac7: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dad6: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dae6: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x1e7d2c;

    // 0x14079db34: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t630;
    *(uint8_t*)0x7fff001fedae = t631;
    *(uint8_t*)0x7fff001fedad = t632;
    *(uint8_t*)0x7fff001fedac = t633;
    *(uint8_t*)0x7fff001fedab = t634;
    *(uint8_t*)0x7fff001fedaa = t635;
    *(uint8_t*)0x7fff001feda9 = t636;
    *(uint64_t*)0x7fff001feda8 = v4895;

    // 0x14079db71: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079db77: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x6dcdb;

    // 0x14079db8d: mov qword ptr [r11 + rax], rcx
    *(uint8_t*)0x5f7 = 0x17;
    *(uint8_t*)0x5f6 = 0xdc;
    *(uint8_t*)0x5f5 = 0x47;
    *(uint8_t*)0x5f4 = 0x9f;
    *(uint8_t*)0x5f3 = 0x4b;
    *(uint8_t*)0x5f2 = 0x1c;
    *(uint8_t*)0x5f1 = 0x98;
    *(uint64_t*)0x5f0 = v4849;

    // 0x14079dbb0: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dbbe: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dbcf: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x3870e2;

    // 0x14079dc29: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t637;
    *(uint8_t*)0x7fff001fee26 = t638;
    *(uint8_t*)0x7fff001fee25 = t639;
    *(uint8_t*)0x7fff001fee24 = t640;
    *(uint8_t*)0x7fff001fee23 = t641;
    *(uint8_t*)0x7fff001fee22 = t642;
    *(uint8_t*)0x7fff001fee21 = t643;
    *(uint64_t*)0x7fff001fee20 = v5265;

    // 0x14079dc60: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dc68: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dca8: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dcaf: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dcc1: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dd01: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x769db1a103e96fa6;

    // 0x14079dd0a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5615;

    // 0x14079dd6c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t644;
    *(uint8_t*)0x7fff001fedfe = t645;
    *(uint8_t*)0x7fff001fedfd = t646;
    *(uint8_t*)0x7fff001fedfc = t647;
    *(uint8_t*)0x7fff001fedfb = t648;
    *(uint8_t*)0x7fff001fedfa = t649;
    *(uint8_t*)0x7fff001fedf9 = t650;
    *(uint64_t*)0x7fff001fedf8 = v5741;

    // 0x14079de29: cmp rbx, r10
    *(bytes<0>*)<sym> = v5815;

    // 0x14079de2f: cmp r9, r10
    *(bytes<0>*)<sym> = v5846;

    // 0x14079de4a: cmp r8, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079de53: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dea3: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dea8: cmp ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x34e444;

    // 0x14079dec6: mov qword ptr [rcx + rdi], r15
    *(uint8_t*)0x59f = 0x1c;
    *(uint8_t*)0x59e = 0xa5;
    *(uint8_t*)0x59d = 0x6e;
    *(uint8_t*)0x59c = 0x1c;
    *(uint8_t*)0x59b = 0x38;
    *(uint8_t*)0x59a = 0x86;
    *(uint8_t*)0x599 = 0xdc;
    *(uint64_t*)0x598 = v5213;

    // 0x14079deee: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079df03: cmp edi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x251bcd;

    // 0x14079df1b: mov qword ptr [rax + rcx], r14
    *(uint8_t*)0x58f = 0xbd;
    *(uint8_t*)0x58e = 0x75;
    *(uint8_t*)0x58d = 0x81;
    *(uint8_t*)0x58c = 0x44;
    *(uint8_t*)0x58b = 0x49;
    *(uint8_t*)0x58a = 0x37;
    *(uint8_t*)0x589 = 0x22;
    *(uint64_t*)0x588 = v5591;

    // 0x14079df3e: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v6097;

    // 0x14079e0a1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6801;

    // 0x14079e0ba: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6829;

    // 0x14079e0ed: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v6900;

    // 0x14079e17c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7079;

    // 0x14079e214: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x587 = 0x3a;
    *(uint8_t*)0x586 = 0xad;
    *(uint8_t*)0x585 = 0x69;
    *(uint8_t*)0x584 = 0x46;
    *(uint8_t*)0x583 = 0xf3;
    *(uint8_t*)0x582 = 0x74;
    *(uint8_t*)0x581 = 0xe4;
    *(uint64_t*)0x580 = v6766;

    // 0x14079e22f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xee16f8cc554ca769;

    // 0x14079e2bd: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t651;
    *(uint8_t*)0x7fff001fedce = t652;
    *(uint8_t*)0x7fff001fedcd = t653;
    *(uint8_t*)0x7fff001fedcc = t654;
    *(uint8_t*)0x7fff001fedcb = t655;
    *(uint8_t*)0x7fff001fedca = t656;
    *(uint8_t*)0x7fff001fedc9 = t657;
    *(uint64_t*)0x7fff001fedc8 = v7442;

    // 0x14079e2f8: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7521;

    // 0x14079e334: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t658;
    *(uint8_t*)0x7fff001fedde = t659;
    *(uint8_t*)0x7fff001feddd = t660;
    *(uint8_t*)0x7fff001feddc = t661;
    *(uint8_t*)0x7fff001feddb = t662;
    *(uint8_t*)0x7fff001fedda = t663;
    *(uint8_t*)0x7fff001fedd9 = t664;
    *(uint64_t*)0x7fff001fedd8 = v7590;

    // 0x14079e35e: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v7305;

    // 0x14079e373: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t665;
    *(uint8_t*)0x7fff001fee46 = t666;
    *(uint8_t*)0x7fff001fee45 = t667;
    *(uint8_t*)0x7fff001fee44 = t668;
    *(uint8_t*)0x7fff001fee43 = t669;
    *(uint8_t*)0x7fff001fee42 = t670;
    *(uint8_t*)0x7fff001fee41 = t671;
    *(uint64_t*)0x7fff001fee40 = v7598;

    // 0x14079e379: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t672;
    *(uint8_t*)0x7fff001fee4e = t673;
    *(uint8_t*)0x7fff001fee4d = t674;
    *(uint8_t*)0x7fff001fee4c = t675;
    *(uint8_t*)0x7fff001fee4b = t676;
    *(uint8_t*)0x7fff001fee4a = t677;
    *(uint8_t*)0x7fff001fee49 = t678;
    *(uint64_t*)0x7fff001fee48 = v7690;

    // 0x14079e3e9: mov qword ptr [r15 + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v7808;

    // 0x14079e3fa: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v7623;

    // 0x14079e476: mov qword ptr [r15 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t679;
    *(uint8_t*)0x7fff001fee96 = t680;
    *(uint8_t*)0x7fff001fee95 = t681;
    *(uint8_t*)0x7fff001fee94 = t682;
    *(uint8_t*)0x7fff001fee93 = t683;
    *(uint8_t*)0x7fff001fee92 = t684;
    *(uint8_t*)0x7fff001fee91 = t685;
    *(uint64_t*)0x7fff001fee90 = v7879;

    // 0x14079e47a: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t587;

    // 0x14079e4c6: mov qword ptr [r15 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t686;
    *(uint8_t*)0x7fff001feece = t687;
    *(uint8_t*)0x7fff001feecd = t688;
    *(uint8_t*)0x7fff001feecc = t689;
    *(uint8_t*)0x7fff001feecb = t690;
    *(uint8_t*)0x7fff001feeca = t691;
    *(uint8_t*)0x7fff001feec9 = t692;
    *(uint64_t*)0x7fff001feec8 = v7897;

    // 0x14079e4e7: mov qword ptr [r15 + 0xe0], rax
    *(uint64_t*)0x7fff001fef20 = v8109;

    // 0x14079e4ee: mov qword ptr [r15 + 0xd8], rcx
    *(uint64_t*)0x7fff001fef18 = v8099;

    // 0x14079e553: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v8207;

    // 0x14079e577: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8251;

    // 0x14079e596: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v8294;

    // 0x14079e5c0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8331;

    // 0x14079e5d2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8348;

    // 0x14079e63c: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v8494;

    // 0x14079e64b: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t693;
    *(uint8_t*)0x7fff001fef46 = t694;
    *(uint8_t*)0x7fff001fef45 = t695;
    *(uint8_t*)0x7fff001fef44 = t696;
    *(uint8_t*)0x7fff001fef43 = t697;
    *(uint8_t*)0x7fff001fef42 = t698;
    *(uint8_t*)0x7fff001fef41 = t699;
    *(uint64_t*)0x7fff001fef40 = v8513;

    // 0x14079e67f: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t700;
    *(uint8_t*)0x7fff001fef9e = t701;
    *(uint8_t*)0x7fff001fef9d = t702;
    *(uint8_t*)0x7fff001fef9c = t703;
    *(uint8_t*)0x7fff001fef9b = t704;
    *(uint8_t*)0x7fff001fef9a = t705;
    *(uint8_t*)0x7fff001fef99 = t706;
    *(uint64_t*)0x7fff001fef98 = v8559;

    // 0x14079e6d1: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v8652;

    // 0x14079e6fc: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8695;

    // 0x14079e725: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8738;

    // 0x14079e746: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v8773;

    // 0x140d54e54: push rbp
    *(uint8_t*)0x7fff001fee37 = t707;
    *(uint8_t*)0x7fff001fee36 = t708;
    *(uint8_t*)0x7fff001fee35 = t709;
    *(uint8_t*)0x7fff001fee34 = t710;
    *(uint8_t*)0x7fff001fee33 = t711;
    *(uint8_t*)0x7fff001fee32 = t712;
    *(uint8_t*)0x7fff001fee31 = t713;
    *(uint64_t*)0x7fff001fee30 = v8910;

    // 0x140d54e85: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfc4d6e134496910b;

    // 0x140d54e8b: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v8967;

    // 0x140d54e9e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfc4d6e134496910c;

    // 0x140d54ebc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2e387402558861e8;

    // 0x140d54ecd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2e387402558861e7;

    // 0x140d54edb: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8999;

    // 0x140d54f06: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t714;
    *(uint8_t*)0x7fff001fee06 = t715;
    *(uint8_t*)0x7fff001fee05 = t716;
    *(uint8_t*)0x7fff001fee04 = t717;
    *(uint8_t*)0x7fff001fee03 = t718;
    *(uint8_t*)0x7fff001fee02 = t719;
    *(uint8_t*)0x7fff001fee01 = t720;
    *(uint64_t*)0x7fff001fee00 = v9094;

    // 0x140d54f14: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v8937;

    // 0x140d54f29: cmp r8, rdi
    *(bytes<0>*)<sym> = v9137;

    // 0x140d54f85: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9068;

    // 0x140d54fb4: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v9323;

    // 0x140d54fe5: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v8139;

    // 0x140d54ff1: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v9389;

    // 0x140d5500f: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v9424;

    // 0x140d550d2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t721;
    *(uint8_t*)0x7fff001fee0e = t722;
    *(uint8_t*)0x7fff001fee0d = t723;
    *(uint8_t*)0x7fff001fee0c = t724;
    *(uint8_t*)0x7fff001fee0b = t725;
    *(uint8_t*)0x7fff001fee0a = t726;
    *(uint8_t*)0x7fff001fee09 = t727;
    *(uint64_t*)0x7fff001fee08 = v9649;

    // 0x140d550e8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9684;

    // 0x140d550ec: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t728;
    *(uint8_t*)0x7fff001fed86 = t729;
    *(uint8_t*)0x7fff001fed85 = t730;
    *(uint8_t*)0x7fff001fed84 = t731;
    *(uint8_t*)0x7fff001fed83 = t732;
    *(uint8_t*)0x7fff001fed82 = t733;
    *(uint8_t*)0x7fff001fed81 = t734;
    *(uint64_t*)0x7fff001fed80 = v9532;

    // 0x140d5510b: cmp rsi, rcx
    *(bytes<0>*)<sym> = t735;

    // 0x140d55112: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v9755;

    // 0x140d55130: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v9786;

    // 0x140d5514b: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v9815;

    // 0x140d5515a: and edi, edx
    *(bytes<0>*)<sym> = t736;

    // 0x140d5515c: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t737;
    *(uint8_t*)0x7fff001fedc6 = t738;
    *(uint8_t*)0x7fff001fedc5 = t739;
    *(uint8_t*)0x7fff001fedc4 = t740;
    *(uint8_t*)0x7fff001fedc3 = t741;
    *(uint8_t*)0x7fff001fedc2 = t742;
    *(uint8_t*)0x7fff001fedc1 = t743;
    *(uint64_t*)0x7fff001fedc0 = v9845;

    // 0x140d551f4: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t744;
    *(uint8_t*)0x7fff001fed96 = t745;
    *(uint8_t*)0x7fff001fed95 = t746;
    *(uint8_t*)0x7fff001fed94 = t747;
    *(uint8_t*)0x7fff001fed93 = t748;
    *(uint8_t*)0x7fff001fed92 = t749;
    *(uint8_t*)0x7fff001fed91 = t750;
    *(uint64_t*)0x7fff001fed90 = v9950;

    // 0x140d55211: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v10061;

    // 0x140d55218: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t751;
    *(uint8_t*)0x7fff001fed4e = t752;
    *(uint8_t*)0x7fff001fed4d = t753;
    *(uint8_t*)0x7fff001fed4c = t754;
    *(uint8_t*)0x7fff001fed4b = t755;
    *(uint8_t*)0x7fff001fed4a = t756;
    *(uint8_t*)0x7fff001fed49 = t757;
    *(uint64_t*)0x7fff001fed48 = v10079;

    // 0x140d55261: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t758;
    *(uint8_t*)0x7fff001fed5e = t759;
    *(uint8_t*)0x7fff001fed5d = t760;
    *(uint8_t*)0x7fff001fed5c = t761;
    *(uint8_t*)0x7fff001fed5b = t762;
    *(uint8_t*)0x7fff001fed5a = t763;
    *(uint8_t*)0x7fff001fed59 = t764;
    *(uint64_t*)0x7fff001fed58 = v10166;

    // 0x140d55270: movzx eax, r11b
    *(bytes<0>*)<sym> = t765;
    *(bytes<0>*)<sym> = t766;

    // 0x140d55274: and ecx, eax
    *(bytes<0>*)<sym> = t767;

    // 0x140d55276: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t768;
    *(uint8_t*)0x7fff001fede6 = t769;
    *(uint8_t*)0x7fff001fede5 = t770;
    *(uint8_t*)0x7fff001fede4 = t771;
    *(uint8_t*)0x7fff001fede3 = t772;
    *(uint8_t*)0x7fff001fede2 = t773;
    *(uint8_t*)0x7fff001fede1 = t774;
    *(uint64_t*)0x7fff001fede0 = v10193;

    // 0x140d552fa: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v10219;

    // 0x140d5537b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd2b8959275004f4a;

    // 0x140d5538e: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v10516;

    // 0x140d5539f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd7d23b9b637dfba2;

    // 0x140d553a5: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v8939;

    // 0x140d554b4: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v10856;

    // 0x140d554bb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10876;

    // 0x140d554c2: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v10889;

    // 0x140d554cd: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10907;

    // 0x140d554d4: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v10920;

    // 0x140d5552b: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t775;
    *(uint8_t*)0x7fff001feda6 = t776;
    *(uint8_t*)0x7fff001feda5 = t777;
    *(uint8_t*)0x7fff001feda4 = t778;
    *(uint8_t*)0x7fff001feda3 = t779;
    *(uint8_t*)0x7fff001feda2 = t780;
    *(uint8_t*)0x7fff001feda1 = t781;
    *(uint64_t*)0x7fff001feda0 = v10999;

    // 0x140d5553a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t782;
    *(uint8_t*)0x7fff001fed8e = t783;
    *(uint8_t*)0x7fff001fed8d = t784;
    *(uint8_t*)0x7fff001fed8c = t785;
    *(uint8_t*)0x7fff001fed8b = t786;
    *(uint8_t*)0x7fff001fed8a = t787;
    *(uint8_t*)0x7fff001fed89 = t788;
    *(uint64_t*)0x7fff001fed88 = v11014;

    // 0x140d55544: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t789;
    *(uint8_t*)0x7fff001fedd6 = t790;
    *(uint8_t*)0x7fff001fedd5 = t791;
    *(uint8_t*)0x7fff001fedd4 = t792;
    *(uint8_t*)0x7fff001fedd3 = t793;
    *(uint8_t*)0x7fff001fedd2 = t794;
    *(uint8_t*)0x7fff001fedd1 = t795;
    *(uint64_t*)0x7fff001fedd0 = v11029;

    // 0x140d5554c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t796;
    *(uint8_t*)0x7fff001fedb6 = t797;
    *(uint8_t*)0x7fff001fedb5 = t798;
    *(uint8_t*)0x7fff001fedb4 = t799;
    *(uint8_t*)0x7fff001fedb3 = t800;
    *(uint8_t*)0x7fff001fedb2 = t801;
    *(uint8_t*)0x7fff001fedb1 = t802;
    *(uint64_t*)0x7fff001fedb0 = v11042;

    // 0x140d55554: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t803;
    *(uint8_t*)0x7fff001fedae = t804;
    *(uint8_t*)0x7fff001fedad = t805;
    *(uint8_t*)0x7fff001fedac = t806;
    *(uint8_t*)0x7fff001fedab = t807;
    *(uint8_t*)0x7fff001fedaa = t808;
    *(uint8_t*)0x7fff001feda9 = t809;
    *(uint64_t*)0x7fff001feda8 = v11055;

    // 0x140d55562: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v11068;

    // 0x140d55570: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t810;
    *(uint8_t*)0x7fff001fed76 = t811;
    *(uint8_t*)0x7fff001fed75 = t812;
    *(uint8_t*)0x7fff001fed74 = t813;
    *(uint8_t*)0x7fff001fed73 = t814;
    *(uint8_t*)0x7fff001fed72 = t815;
    *(uint8_t*)0x7fff001fed71 = t816;
    *(uint64_t*)0x7fff001fed70 = v11081;

    // 0x140d5559f: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t817;
    *(uint8_t*)0x7fff001fee06 = t818;
    *(uint8_t*)0x7fff001fee05 = t819;
    *(uint8_t*)0x7fff001fee04 = t820;
    *(uint8_t*)0x7fff001fee03 = t821;
    *(uint8_t*)0x7fff001fee02 = t822;
    *(uint8_t*)0x7fff001fee01 = t823;
    *(uint64_t*)0x7fff001fee00 = v11108;

    // 0x140d555bb: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001ff008 = v11131;

    // 0x140d55695: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v11379;

    // 0x140d557db: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t824;
    *(uint8_t*)0x7fff001fee46 = t825;
    *(uint8_t*)0x7fff001fee45 = t826;
    *(uint8_t*)0x7fff001fee44 = t827;
    *(uint8_t*)0x7fff001fee43 = t828;
    *(uint8_t*)0x7fff001fee42 = t829;
    *(uint8_t*)0x7fff001fee41 = t830;
    *(uint64_t*)0x7fff001fee40 = v11599;

    // 0x140d557df: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t831;
    *(uint8_t*)0x7fff001fee4e = t832;
    *(uint8_t*)0x7fff001fee4d = t833;
    *(uint8_t*)0x7fff001fee4c = t834;
    *(uint8_t*)0x7fff001fee4b = t835;
    *(uint8_t*)0x7fff001fee4a = t836;
    *(uint8_t*)0x7fff001fee49 = t837;
    *(uint64_t*)0x7fff001fee48 = v11717;

    // 0x140d557eb: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t838;
    *(uint8_t*)0x7fff001fee76 = t839;
    *(uint8_t*)0x7fff001fee75 = t840;
    *(uint8_t*)0x7fff001fee74 = t841;
    *(uint8_t*)0x7fff001fee73 = t842;
    *(uint8_t*)0x7fff001fee72 = t843;
    *(uint8_t*)0x7fff001fee71 = t844;
    *(uint64_t*)0x7fff001fee70 = v11787;

    // 0x140d557f8: movzx eax, al
    *(bytes<0>*)<sym> = t845;
    *(bytes<0>*)<sym> = t846;

    // 0x140d5581e: mov qword ptr [r12 + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v11843;

    // 0x140d55872: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t847;
    *(uint8_t*)0x7fff001fee96 = t848;
    *(uint8_t*)0x7fff001fee95 = t849;
    *(uint8_t*)0x7fff001fee94 = t850;
    *(uint8_t*)0x7fff001fee93 = t851;
    *(uint8_t*)0x7fff001fee92 = t852;
    *(uint8_t*)0x7fff001fee91 = t853;
    *(uint64_t*)0x7fff001fee90 = v11930;

    // 0x140d5587e: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t854;
    *(uint8_t*)0x7fff001feece = t855;
    *(uint8_t*)0x7fff001feecd = t856;
    *(uint8_t*)0x7fff001feecc = t857;
    *(uint8_t*)0x7fff001feecb = t858;
    *(uint8_t*)0x7fff001feeca = t859;
    *(uint8_t*)0x7fff001feec9 = t860;
    *(uint64_t*)0x7fff001feec8 = v11949;

    // 0x140d558e2: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v12030;

    // 0x140d55906: mov qword ptr [r12 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v12061;

    // 0x140d55965: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t861;
    *(uint8_t*)0x7fff001fefb6 = t862;
    *(uint8_t*)0x7fff001fefb5 = t863;
    *(uint8_t*)0x7fff001fefb4 = t864;
    *(uint8_t*)0x7fff001fefb3 = t865;
    *(uint8_t*)0x7fff001fefb2 = t866;
    *(uint8_t*)0x7fff001fefb1 = t867;
    *(uint64_t*)0x7fff001fefb0 = v12161;

    // 0x140d559f3: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12320;

    // 0x140d55a16: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v12347;

    // 0x140d55a3f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t868;
    *(uint8_t*)0x7fff001fefee = t869;
    *(uint8_t*)0x7fff001fefed = t870;
    *(uint8_t*)0x7fff001fefeb = t871;
    *(uint8_t*)0x7fff001fefea = t872;
    *(uint8_t*)0x7fff001fefe9 = t873;
    *(uint64_t*)0x7fff001fefe8 = v12390;

    // 0x140d55a4b: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t874;
    *(uint8_t*)0x7fff001feff6 = t875;
    *(uint8_t*)0x7fff001feff5 = t876;
    *(uint8_t*)0x7fff001feff4 = t877;
    *(uint8_t*)0x7fff001feff3 = t878;
    *(uint8_t*)0x7fff001feff2 = t879;
    *(uint8_t*)0x7fff001feff1 = t880;
    *(uint64_t*)0x7fff001feff0 = v12409;

    // 0x1401c2658: test rcx, rcx
    *(bytes<0>*)<sym> = v12666;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t881;
    *(uint8_t*)0x7fff001fee4e = t882;
    *(uint8_t*)0x7fff001fee4d = t883;
    *(uint8_t*)0x7fff001fee4c = t884;
    *(uint8_t*)0x7fff001fee4b = t885;
    *(uint8_t*)0x7fff001fee4a = t886;
    *(uint8_t*)0x7fff001fee49 = t887;
    *(uint64_t*)0x7fff001fee48 = v12666;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t888;
    *(uint8_t*)0x7fff001fee76 = t889;
    *(uint8_t*)0x7fff001fee75 = t890;
    *(uint8_t*)0x7fff001fee74 = t891;
    *(uint8_t*)0x7fff001fee73 = t892;
    *(uint8_t*)0x7fff001fee72 = t893;
    *(uint8_t*)0x7fff001fee71 = t894;
    *(uint64_t*)0x7fff001fee70 = v12672;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = v12676;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t895;
    *(uint8_t*)0x7fff001fee96 = t896;
    *(uint8_t*)0x7fff001fee95 = t897;
    *(uint8_t*)0x7fff001fee94 = t898;
    *(uint8_t*)0x7fff001fee93 = t899;
    *(uint8_t*)0x7fff001fee92 = t900;
    *(uint8_t*)0x7fff001fee91 = t901;
    *(uint64_t*)0x7fff001fee90 = v12678;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t902;
    *(uint8_t*)0x7fff001feece = t903;
    *(uint8_t*)0x7fff001feecd = t904;
    *(uint8_t*)0x7fff001feecc = t905;
    *(uint8_t*)0x7fff001feecb = t906;
    *(uint8_t*)0x7fff001feeca = t907;
    *(uint8_t*)0x7fff001feec9 = t908;
    *(uint64_t*)0x7fff001feec8 = v12686;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v12752;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v12968;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v12982;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v13016;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v13029;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t909;
    *(uint8_t*)0x7fff001fee26 = t910;
    *(uint8_t*)0x7fff001fee25 = t911;
    *(uint8_t*)0x7fff001fee24 = t912;
    *(uint8_t*)0x7fff001fee23 = t913;
    *(uint8_t*)0x7fff001fee22 = t914;
    *(uint8_t*)0x7fff001fee21 = t915;
    *(uint64_t*)0x7fff001fee20 = v12716;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v13091;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t916;
    *(uint8_t*)0x7fff001fef2e = t917;
    *(uint8_t*)0x7fff001fef2d = t918;
    *(uint8_t*)0x7fff001fef2c = t919;
    *(uint8_t*)0x7fff001fef2b = t920;
    *(uint8_t*)0x7fff001fef2a = t921;
    *(uint8_t*)0x7fff001fef29 = t922;
    *(uint64_t*)0x7fff001fef28 = v12696;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v13107;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t923;
    *(uint8_t*)0x7fff001fef3e = t924;
    *(uint8_t*)0x7fff001fef3d = t925;
    *(uint8_t*)0x7fff001fef3c = t926;
    *(uint8_t*)0x7fff001fef3b = t927;
    *(uint8_t*)0x7fff001fef3a = t928;
    *(uint8_t*)0x7fff001fef39 = t929;
    *(uint64_t*)0x7fff001fef38 = v12700;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t930;
    *(uint8_t*)0x7fff001fef46 = t931;
    *(uint8_t*)0x7fff001fef45 = t932;
    *(uint8_t*)0x7fff001fef44 = t933;
    *(uint8_t*)0x7fff001fef43 = t934;
    *(uint8_t*)0x7fff001fef42 = t935;
    *(uint8_t*)0x7fff001fef41 = t936;
    *(uint64_t*)0x7fff001fef40 = v12702;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v12704;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t937;
    *(uint8_t*)0x7fff001fef66 = t938;
    *(uint8_t*)0x7fff001fef65 = t939;
    *(uint8_t*)0x7fff001fef64 = t940;
    *(uint8_t*)0x7fff001fef63 = t941;
    *(uint8_t*)0x7fff001fef62 = t942;
    *(uint8_t*)0x7fff001fef61 = t943;
    *(uint64_t*)0x7fff001fef60 = v12708;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v12710;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t944;
    *(uint8_t*)0x7fff001fef96 = t945;
    *(uint8_t*)0x7fff001fef95 = t946;
    *(uint8_t*)0x7fff001fef94 = t947;
    *(uint8_t*)0x7fff001fef93 = t948;
    *(uint8_t*)0x7fff001fef92 = t949;
    *(uint8_t*)0x7fff001fef91 = t950;
    *(uint64_t*)0x7fff001fef90 = v13104;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t951;
    *(uint8_t*)0x7fff001fef9e = t952;
    *(uint8_t*)0x7fff001fef9d = t953;
    *(uint8_t*)0x7fff001fef9c = t954;
    *(uint8_t*)0x7fff001fef9b = t955;
    *(uint8_t*)0x7fff001fef9a = t956;
    *(uint8_t*)0x7fff001fef99 = t957;
    *(uint64_t*)0x7fff001fef98 = v12718;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t958;
    *(uint8_t*)0x7fff001fefb6 = t959;
    *(uint8_t*)0x7fff001fefb5 = t960;
    *(uint8_t*)0x7fff001fefb4 = t961;
    *(uint8_t*)0x7fff001fefb3 = t962;
    *(uint8_t*)0x7fff001fefb2 = t963;
    *(uint8_t*)0x7fff001fefb1 = t964;
    *(uint64_t*)0x7fff001fefb0 = v12722;

    // 0x140398534: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v13378;

    // 0x142a593b6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v13411;

    // 0x142a593ba: mov dword ptr [r12 + 0x198], 0x345571e7
    *(uint32_t*)0x7fff001fefd8 = 0x345571e7;

    // 0x142a593d0: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v13437;

    // 0x142a593e2: mov qword ptr [r12 + 0x1a4], rdx
    *(uint8_t*)0x7fff001fefeb = 0xf7;
    *(uint8_t*)0x7fff001fefea = 0x7d;
    *(uint8_t*)0x7fff001fefe9 = 0x2c;
    *(uint64_t*)0x7fff001fefe4 = v13450;

    // 0x142a593f7: mov qword ptr [r12 + 0x1ac], rdx
    *(uint8_t*)0x7fff001feff3 = 0xaa;
    *(uint8_t*)0x7fff001feff2 = 0xf;
    *(uint8_t*)0x7fff001feff1 = 0x86;
    *(uint8_t*)0x7fff001fefef = 0x30;
    *(uint8_t*)0x7fff001fefee = 0x5c;
    *(uint8_t*)0x7fff001fefed = 0x20;
    *(uint64_t*)0x7fff001fefec = v13465;

    // 0x141e5766b: push rbp
    *(uint8_t*)0x7fff001fee37 = t937;
    *(uint8_t*)0x7fff001fee36 = t938;
    *(uint8_t*)0x7fff001fee35 = t939;
    *(uint8_t*)0x7fff001fee34 = t940;
    *(uint8_t*)0x7fff001fee33 = t941;
    *(uint8_t*)0x7fff001fee32 = t942;
    *(uint8_t*)0x7fff001fee31 = t943;
    *(uint64_t*)0x7fff001fee30 = v12708;

    // 0x141e5767e: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v13526;

    // 0x141e5768d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t965;
    *(uint8_t*)0x7fff001fed7e = t966;
    *(uint8_t*)0x7fff001fed7d = t967;
    *(uint8_t*)0x7fff001fed7c = t968;
    *(uint8_t*)0x7fff001fed7b = t969;
    *(uint8_t*)0x7fff001fed7a = t970;
    *(uint8_t*)0x7fff001fed79 = t971;
    *(uint64_t*)0x7fff001fed78 = v13539;

    // 0x141e5774c: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v13646;

    // 0x141e57775: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v13706;

    // 0x141e57796: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x141e577d4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e577dd: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v13914;

    // 0x141e577ec: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x141e577f7: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v13942;

    // 0x141e57809: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfaac41adf5066f2c;

    // 0x141e57820: cmp r10, rax
    *(bytes<0>*)<sym> = 0x10ae245ebe7f9222;

    // 0x141e57826: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v13997;

    // 0x141e57834: cmp r10, rax
    *(bytes<0>*)<sym> = 0x10ae245ebe7f9221;

    // 0x141e5785a: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v13552;

    // 0x141e5786c: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v14073;

    // 0x141e57873: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v14092;

    // 0x141e57888: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v14111;

    // 0x141e57894: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v14129;

    // 0x141e578bc: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v14173;

    // 0x141e578c8: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t972;
    *(uint8_t*)0x7fff001fed8e = t973;
    *(uint8_t*)0x7fff001fed8d = t974;
    *(uint8_t*)0x7fff001fed8c = t975;
    *(uint8_t*)0x7fff001fed8b = t976;
    *(uint8_t*)0x7fff001fed8a = t977;
    *(uint8_t*)0x7fff001fed89 = t978;
    *(uint64_t*)0x7fff001fed88 = v14186;

    // 0x141e578d4: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t979;
    *(uint8_t*)0x7fff001fed86 = t980;
    *(uint8_t*)0x7fff001fed85 = t981;
    *(uint8_t*)0x7fff001fed84 = t982;
    *(uint8_t*)0x7fff001fed83 = t983;
    *(uint8_t*)0x7fff001fed82 = t984;
    *(uint8_t*)0x7fff001fed81 = t985;
    *(uint64_t*)0x7fff001fed80 = v14199;

    // 0x141e578e5: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t986;
    *(uint8_t*)0x7fff001fed96 = t987;
    *(uint8_t*)0x7fff001fed95 = t988;
    *(uint8_t*)0x7fff001fed94 = t989;
    *(uint8_t*)0x7fff001fed93 = t990;
    *(uint8_t*)0x7fff001fed92 = t991;
    *(uint8_t*)0x7fff001fed91 = t992;
    *(uint64_t*)0x7fff001fed90 = v14214;

    // 0x141e578f4: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t993;
    *(uint8_t*)0x7fff001fecee = t994;
    *(uint8_t*)0x7fff001feced = t995;
    *(uint8_t*)0x7fff001fecec = t996;
    *(uint8_t*)0x7fff001feceb = t997;
    *(uint8_t*)0x7fff001fecea = t998;
    *(uint8_t*)0x7fff001fece9 = t999;
    *(uint64_t*)0x7fff001fece8 = v14227;

    // 0x141e57903: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t1000;
    *(uint8_t*)0x7fff001fece6 = t1001;
    *(uint8_t*)0x7fff001fece5 = t1002;
    *(uint8_t*)0x7fff001fece4 = t1003;
    *(uint8_t*)0x7fff001fece3 = t1004;
    *(uint8_t*)0x7fff001fece2 = t1005;
    *(uint8_t*)0x7fff001fece1 = t1006;
    *(uint64_t*)0x7fff001fece0 = v14240;

    // 0x141e57912: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v14253;

    // 0x141e5791e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v14266;

    // 0x141e5792a: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v14279;

    // 0x141e57949: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v13374;

    // 0x141e5797a: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e57994: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e5799b: test dl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e579a6: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e57af9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14955;

    // 0x141e57b06: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v14152;

    // 0x141e57b44: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v15050;

    // 0x141e57b74: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v14994;

    // 0x141e57b8b: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v15145;

    // 0x141e57bb0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v15180;

    // 0x141e57bf9: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t1007;
    *(uint8_t*)0x7fff001fedae = t1008;
    *(uint8_t*)0x7fff001fedad = t1009;
    *(uint8_t*)0x7fff001fedac = t1010;
    *(uint8_t*)0x7fff001fedab = t1011;
    *(uint8_t*)0x7fff001fedaa = t1012;
    *(uint8_t*)0x7fff001feda9 = t1013;
    *(uint64_t*)0x7fff001feda8 = v15286;

    // 0x141e57c2d: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v15336;

    // 0x141e57c59: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141e57c7a: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v15444;

    // 0x141e57cbd: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t1014;
    *(uint8_t*)0x7fff001fed06 = t1015;
    *(uint8_t*)0x7fff001fed05 = t1016;
    *(uint8_t*)0x7fff001fed04 = t1017;
    *(uint8_t*)0x7fff001fed03 = t1018;
    *(uint8_t*)0x7fff001fed02 = t1019;
    *(uint8_t*)0x7fff001fed01 = t1020;
    *(uint64_t*)0x7fff001fed00 = v15528;

    // 0x141e57cfb: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t1021;
    *(uint8_t*)0x7fff001fed16 = t1022;
    *(uint8_t*)0x7fff001fed15 = t1023;
    *(uint8_t*)0x7fff001fed14 = t1024;
    *(uint8_t*)0x7fff001fed13 = t1025;
    *(uint8_t*)0x7fff001fed12 = t1026;
    *(uint8_t*)0x7fff001fed11 = t1027;
    *(uint64_t*)0x7fff001fed10 = v15616;

    // 0x141e57d1c: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v15657;

    // 0x141e57d2a: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v15680;

    // 0x141e57d34: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v15695;

    // 0x141e57d3b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v15714;

    // 0x141e57d93: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v15813;

    // 0x141e57e58: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v16053;

    // 0x141e57ea9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa3ac90a59b18121b;

    // 0x141e57eba: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v16167;

    // 0x141e57fb7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4acfb77e7b17be77;

    // 0x141e57fd9: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v16481;

    // 0x141e5800f: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v16552;

    // 0x141e5806a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v16664;

    // 0x141e58088: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v16692;

    // 0x141e5810c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v16862;

    // 0x141e5811d: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v16786;

    // 0x141e5818f: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v17020;

    // 0x141e581af: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v17077;

    // 0x141e581b7: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v17095;

    // 0x141e581dc: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v17141;

    // 0x141e5825c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v17296;

    // 0x141e58264: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v17309;

    // 0x141e58278: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdf4ab595d2a96621;

    // 0x141e58290: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v17345;

    // 0x141e582ac: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v17362;

    // 0x141e582ea: mov qword ptr [rdx + r9], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x14;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v17417;

    // 0x141e58302: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe2136514574ffdb6;

    // 0x141e58340: mov byte ptr [rcx + rdx], r9b
    *(uint8_t*)0x14032d258 = 0x0;

    // 0x141e5835a: cmp r8, rax
    *(bytes<0>*)<sym> = 0x69b545a7f4465ba1;

    // 0x141e58387: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v17561;

    // 0x141e58391: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v17574;

    // 0x141e583d3: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x26;
    *(uint64_t*)0x7fff001ff008 = v17633;

    // 0x141e584d9: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v17955;

    // 0x141e5853e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v18087;

    // 0x141e58584: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v17897;

    // 0x141e5858b: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v18208;

    // 0x141e585a0: mov qword ptr [r13], r8
    *(uint64_t*)0x7fff001fee40 = v18095;

    // 0x141e585a4: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1028;
    *(uint8_t*)0x7fff001fee4e = t1029;
    *(uint8_t*)0x7fff001fee4d = t1030;
    *(uint8_t*)0x7fff001fee4c = t1031;
    *(uint8_t*)0x7fff001fee4b = t1032;
    *(uint8_t*)0x7fff001fee4a = t1033;
    *(uint8_t*)0x7fff001fee49 = t1034;
    *(uint64_t*)0x7fff001fee48 = v18238;

    // 0x141e585bb: cmp qword ptr [rbp - 0x100], 0
    *(bytes<0>*)<sym> = v17020;

    // 0x141e585cc: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v18301;

    // 0x141e585f3: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v18343;

    // 0x141e585fd: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v18358;

    // 0x141e5865d: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t1035;
    *(uint8_t*)0x7fff001fee76 = t1036;
    *(uint8_t*)0x7fff001fee75 = t1037;
    *(uint8_t*)0x7fff001fee74 = t1038;
    *(uint8_t*)0x7fff001fee73 = t1039;
    *(uint8_t*)0x7fff001fee72 = t1040;
    *(uint8_t*)0x7fff001fee71 = t1041;
    *(uint64_t*)0x7fff001fee70 = v18478;

    // 0x141e5869b: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t1042;
    *(uint8_t*)0x7fff001fef2e = t1043;
    *(uint8_t*)0x7fff001fef2d = t1044;
    *(uint8_t*)0x7fff001fef2c = t1045;
    *(uint8_t*)0x7fff001fef2b = t1046;
    *(uint8_t*)0x7fff001fef2a = t1047;
    *(uint8_t*)0x7fff001fef29 = t1048;
    *(uint64_t*)0x7fff001fef28 = v18570;

    // 0x141e5879b: mov qword ptr [r10 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v18825;

    // 0x141e587d9: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1049;
    *(uint8_t*)0x7fff001fefb6 = t1050;
    *(uint8_t*)0x7fff001fefb5 = t1051;
    *(uint8_t*)0x7fff001fefb4 = t1052;
    *(uint8_t*)0x7fff001fefb3 = t1053;
    *(uint8_t*)0x7fff001fefb2 = t1054;
    *(uint8_t*)0x7fff001fefb1 = t1055;
    *(uint64_t*)0x7fff001fefb0 = v18912;

    // 0x141e58830: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v19005;

    // 0x141e58858: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3e;
    *(uint8_t*)0x7fff001fefe1 = 0x39;
    *(uint64_t*)0x7fff001fefe0 = v19048;

    // 0x14049159a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x14049159e;

    // 0x1401c2658: test rcx, rcx
    *(bytes<0>*)<sym> = v19219;

    // 0x1404915a6: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1404915ab;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t1056;
    *(uint8_t*)0x7fff001fee4e = t1057;
    *(uint8_t*)0x7fff001fee4d = t1058;
    *(uint8_t*)0x7fff001fee4c = t1059;
    *(uint8_t*)0x7fff001fee4b = t1060;
    *(uint8_t*)0x7fff001fee4a = t1061;
    *(uint8_t*)0x7fff001fee49 = t1062;
    *(uint64_t*)0x7fff001fee48 = v19219;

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
    *(uint8_t*)0x7fff001fee77 = t1063;
    *(uint8_t*)0x7fff001fee76 = t1064;
    *(uint8_t*)0x7fff001fee75 = t1065;
    *(uint8_t*)0x7fff001fee74 = t1066;
    *(uint8_t*)0x7fff001fee73 = t1067;
    *(uint8_t*)0x7fff001fee72 = t1068;
    *(uint8_t*)0x7fff001fee71 = t1069;
    *(uint64_t*)0x7fff001fee70 = v19225;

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
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v19229;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t1070;
    *(uint8_t*)0x7fff001fee96 = t1071;
    *(uint8_t*)0x7fff001fee95 = t1072;
    *(uint8_t*)0x7fff001fee94 = t1073;
    *(uint8_t*)0x7fff001fee93 = t1074;
    *(uint8_t*)0x7fff001fee92 = t1075;
    *(uint8_t*)0x7fff001fee91 = t1076;
    *(uint64_t*)0x7fff001fee90 = v19231;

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
    *(uint8_t*)0x7fff001feecf = t1077;
    *(uint8_t*)0x7fff001feece = t1078;
    *(uint8_t*)0x7fff001feecd = t1079;
    *(uint8_t*)0x7fff001feecc = t1080;
    *(uint8_t*)0x7fff001feecb = t1081;
    *(uint8_t*)0x7fff001feeca = t1082;
    *(uint8_t*)0x7fff001feec9 = t1083;
    *(uint64_t*)0x7fff001feec8 = v19239;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v19305;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v19521;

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
    *(uint64_t*)0x7fff001fee30 = v19535;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v19569;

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
    *(uint64_t*)0x7fff001fee28 = v19582;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t1084;
    *(uint8_t*)0x7fff001fee26 = t1085;
    *(uint8_t*)0x7fff001fee25 = t1086;
    *(uint8_t*)0x7fff001fee24 = t1087;
    *(uint8_t*)0x7fff001fee23 = t1088;
    *(uint8_t*)0x7fff001fee22 = t1089;
    *(uint8_t*)0x7fff001fee21 = t1090;
    *(uint64_t*)0x7fff001fee20 = v19269;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v19644;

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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t1091;
    *(uint8_t*)0x7fff001fef2e = t1092;
    *(uint8_t*)0x7fff001fef2d = t1093;
    *(uint8_t*)0x7fff001fef2c = t1094;
    *(uint8_t*)0x7fff001fef2b = t1095;
    *(uint8_t*)0x7fff001fef2a = t1096;
    *(uint8_t*)0x7fff001fef29 = t1097;
    *(uint64_t*)0x7fff001fef28 = v19249;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v19660;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1098;
    *(uint8_t*)0x7fff001fef3e = t1099;
    *(uint8_t*)0x7fff001fef3d = t1100;
    *(uint8_t*)0x7fff001fef3c = t1101;
    *(uint8_t*)0x7fff001fef3b = t1102;
    *(uint8_t*)0x7fff001fef3a = t1103;
    *(uint8_t*)0x7fff001fef39 = t1104;
    *(uint64_t*)0x7fff001fef38 = v19253;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1105;
    *(uint8_t*)0x7fff001fef46 = t1106;
    *(uint8_t*)0x7fff001fef45 = t1107;
    *(uint8_t*)0x7fff001fef44 = t1108;
    *(uint8_t*)0x7fff001fef43 = t1109;
    *(uint8_t*)0x7fff001fef42 = t1110;
    *(uint8_t*)0x7fff001fef41 = t1111;
    *(uint64_t*)0x7fff001fef40 = v19255;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v19257;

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
    *(uint8_t*)0x7fff001fef67 = t1112;
    *(uint8_t*)0x7fff001fef66 = t1113;
    *(uint8_t*)0x7fff001fef65 = t1114;
    *(uint8_t*)0x7fff001fef64 = t1115;
    *(uint8_t*)0x7fff001fef63 = t1116;
    *(uint8_t*)0x7fff001fef62 = t1117;
    *(uint8_t*)0x7fff001fef61 = t1118;
    *(uint64_t*)0x7fff001fef60 = v19261;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v19263;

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
    *(uint8_t*)0x7fff001fef97 = t1119;
    *(uint8_t*)0x7fff001fef96 = t1120;
    *(uint8_t*)0x7fff001fef95 = t1121;
    *(uint8_t*)0x7fff001fef94 = t1122;
    *(uint8_t*)0x7fff001fef93 = t1123;
    *(uint8_t*)0x7fff001fef92 = t1124;
    *(uint8_t*)0x7fff001fef91 = t1125;
    *(uint64_t*)0x7fff001fef90 = v19657;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1126;
    *(uint8_t*)0x7fff001fef9e = t1127;
    *(uint8_t*)0x7fff001fef9d = t1128;
    *(uint8_t*)0x7fff001fef9c = t1129;
    *(uint8_t*)0x7fff001fef9b = t1130;
    *(uint8_t*)0x7fff001fef9a = t1131;
    *(uint8_t*)0x7fff001fef99 = t1132;
    *(uint64_t*)0x7fff001fef98 = v19271;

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
    *(uint8_t*)0x7fff001fefb7 = t1133;
    *(uint8_t*)0x7fff001fefb6 = t1134;
    *(uint8_t*)0x7fff001fefb5 = t1135;
    *(uint8_t*)0x7fff001fefb4 = t1136;
    *(uint8_t*)0x7fff001fefb3 = t1137;
    *(uint8_t*)0x7fff001fefb2 = t1138;
    *(uint8_t*)0x7fff001fefb1 = t1139;
    *(uint64_t*)0x7fff001fefb0 = v19275;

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

    // 0x1404915b5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v19931;

    // 0x142945e20: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x23;
    *(uint8_t*)0x7fff001fee46 = 0x59;
    *(uint8_t*)0x7fff001fee45 = 0x50;
    *(uint8_t*)0x7fff001fee44 = 0xb7;
    *(uint8_t*)0x7fff001fee43 = 0x21;
    *(uint8_t*)0x7fff001fee42 = 0x80;
    *(uint8_t*)0x7fff001fee41 = 0x78;
    *(uint64_t*)0x7fff001fee40 = v19964;

    // 0x142945e31: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x75;
    *(uint8_t*)0x7fff001fefde = 0xb;
    *(uint8_t*)0x7fff001fefdd = 0xf7;
    *(uint8_t*)0x7fff001fefdb = 0x65;
    *(uint8_t*)0x7fff001fefda = 0x7d;
    *(uint8_t*)0x7fff001fefd9 = 0xa;
    *(uint64_t*)0x7fff001fefd8 = v19985;

    // 0x141846c9c: push rbp
    *(uint8_t*)0x7fff001fee37 = t1112;
    *(uint8_t*)0x7fff001fee36 = t1113;
    *(uint8_t*)0x7fff001fee35 = t1114;
    *(uint8_t*)0x7fff001fee34 = t1115;
    *(uint8_t*)0x7fff001fee33 = t1116;
    *(uint8_t*)0x7fff001fee32 = t1117;
    *(uint8_t*)0x7fff001fee31 = t1118;
    *(uint64_t*)0x7fff001fee30 = v19261;

    // 0x141846caf: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v20046;

    // 0x141846cc8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcb5d1739dc5ad;

    // 0x141846ccb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141846cdb: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcb5d1739dc5ae;

    // 0x141846ce1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v20092;

    // 0x141846d86: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v20140;

    // 0x141846db9: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v20257;

    // 0x141846e18: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141846e25: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v20457;

    // 0x141846e45: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t1140;
    *(uint8_t*)0x7fff001fee0e = t1141;
    *(uint8_t*)0x7fff001fee0d = t1142;
    *(uint8_t*)0x7fff001fee0c = t1143;
    *(uint8_t*)0x7fff001fee0b = t1144;
    *(uint8_t*)0x7fff001fee0a = t1145;
    *(uint8_t*)0x7fff001fee09 = t1146;
    *(uint64_t*)0x7fff001fee08 = v20496;

    // 0x141846e4c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1147;
    *(uint8_t*)0x7fff001fee26 = t1148;
    *(uint8_t*)0x7fff001fee25 = t1149;
    *(uint8_t*)0x7fff001fee24 = t1150;
    *(uint8_t*)0x7fff001fee23 = t1151;
    *(uint8_t*)0x7fff001fee22 = t1152;
    *(uint8_t*)0x7fff001fee21 = t1153;
    *(uint64_t*)0x7fff001fee20 = v20509;

    // 0x141846ef3: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v20699;

    // 0x141846f14: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v20739;

    // 0x141846f2a: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x75;
    *(uint8_t*)0x7fff001fedf6 = 0xb;
    *(uint8_t*)0x7fff001fedf5 = 0xf7;
    *(uint8_t*)0x7fff001fedf4 = 0x86;
    *(uint8_t*)0x7fff001fedf3 = 0x65;
    *(uint8_t*)0x7fff001fedf2 = 0x7d;
    *(uint8_t*)0x7fff001fedf1 = 0xa;
    *(uint64_t*)0x7fff001fedf0 = v20059;

    // 0x141846f31: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v20776;

    // 0x141846f42: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xde;
    *(uint8_t*)0x7fff001fed66 = 0x2;
    *(uint8_t*)0x7fff001fed65 = 0x81;
    *(uint8_t*)0x7fff001fed64 = 0x24;
    *(uint8_t*)0x7fff001fed63 = 0x5c;
    *(uint8_t*)0x7fff001fed62 = 0xab;
    *(uint8_t*)0x7fff001fed61 = 0xf;
    *(uint64_t*)0x7fff001fed60 = v20796;

    // 0x141846f4e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t1154;
    *(uint8_t*)0x7fff001fedb6 = t1155;
    *(uint8_t*)0x7fff001fedb5 = t1156;
    *(uint8_t*)0x7fff001fedb4 = t1157;
    *(uint8_t*)0x7fff001fedb3 = t1158;
    *(uint8_t*)0x7fff001fedb2 = t1159;
    *(uint8_t*)0x7fff001fedb1 = t1160;
    *(uint64_t*)0x7fff001fedb0 = v20815;

    // 0x141846f60: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t1161;
    *(uint8_t*)0x7fff001fedae = t1162;
    *(uint8_t*)0x7fff001fedad = t1163;
    *(uint8_t*)0x7fff001fedac = t1164;
    *(uint8_t*)0x7fff001fedab = t1165;
    *(uint8_t*)0x7fff001fedaa = t1166;
    *(uint8_t*)0x7fff001feda9 = t1167;
    *(uint64_t*)0x7fff001feda8 = v20830;

    // 0x141846f72: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t1168;
    *(uint8_t*)0x7fff001feda6 = t1169;
    *(uint8_t*)0x7fff001feda5 = t1170;
    *(uint8_t*)0x7fff001feda4 = t1171;
    *(uint8_t*)0x7fff001feda3 = t1172;
    *(uint8_t*)0x7fff001feda2 = t1173;
    *(uint8_t*)0x7fff001feda1 = t1174;
    *(uint64_t*)0x7fff001feda0 = v20847;

    // 0x141846f84: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t1175;
    *(uint8_t*)0x7fff001fecfe = t1176;
    *(uint8_t*)0x7fff001fecfd = t1177;
    *(uint8_t*)0x7fff001fecfc = t1178;
    *(uint8_t*)0x7fff001fecfb = t1179;
    *(uint8_t*)0x7fff001fecfa = t1180;
    *(uint8_t*)0x7fff001fecf9 = t1181;
    *(uint64_t*)0x7fff001fecf8 = v20868;

    // 0x141846fa3: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v20538;

    // 0x141846fe3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v20987;

    // 0x141847014: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v19927;

    // 0x14184701f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x23;
    *(uint8_t*)0x7fff001fed6e = 0x59;
    *(uint8_t*)0x7fff001fed6d = 0x50;
    *(uint8_t*)0x7fff001fed6c = 0xb7;
    *(uint8_t*)0x7fff001fed6b = 0x21;
    *(uint8_t*)0x7fff001fed6a = 0x80;
    *(uint8_t*)0x7fff001fed69 = 0x78;
    *(uint64_t*)0x7fff001fed68 = v21069;

    // 0x14184702b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1182;
    *(uint8_t*)0x7fff001fed8e = t1183;
    *(uint8_t*)0x7fff001fed8d = t1184;
    *(uint8_t*)0x7fff001fed8c = t1185;
    *(uint8_t*)0x7fff001fed8b = t1186;
    *(uint8_t*)0x7fff001fed8a = t1187;
    *(uint8_t*)0x7fff001fed89 = t1188;
    *(uint64_t*)0x7fff001fed88 = v21082;

    // 0x141847037: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v21095;

    // 0x141847043: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v21108;

    // 0x14184704f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t1189;
    *(uint8_t*)0x7fff001fed7e = t1190;
    *(uint8_t*)0x7fff001fed7d = t1191;
    *(uint8_t*)0x7fff001fed7c = t1192;
    *(uint8_t*)0x7fff001fed7b = t1193;
    *(uint8_t*)0x7fff001fed7a = t1194;
    *(uint8_t*)0x7fff001fed79 = t1195;
    *(uint64_t*)0x7fff001fed78 = v21121;

    // 0x14184705e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t1196;
    *(uint8_t*)0x7fff001fed76 = t1197;
    *(uint8_t*)0x7fff001fed75 = t1198;
    *(uint8_t*)0x7fff001fed74 = t1199;
    *(uint8_t*)0x7fff001fed73 = t1200;
    *(uint8_t*)0x7fff001fed72 = t1201;
    *(uint8_t*)0x7fff001fed71 = t1202;
    *(uint64_t*)0x7fff001fed70 = v21134;

    // 0x14184706d: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t1203;
    *(uint8_t*)0x7fff001fed0e = t1204;
    *(uint8_t*)0x7fff001fed0d = t1205;
    *(uint8_t*)0x7fff001fed0c = t1206;
    *(uint8_t*)0x7fff001fed0b = t1207;
    *(uint8_t*)0x7fff001fed0a = t1208;
    *(uint8_t*)0x7fff001fed09 = t1209;
    *(uint64_t*)0x7fff001fed08 = v21147;

    // 0x14184707c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t1210;
    *(uint8_t*)0x7fff001fed06 = t1211;
    *(uint8_t*)0x7fff001fed05 = t1212;
    *(uint8_t*)0x7fff001fed04 = t1213;
    *(uint8_t*)0x7fff001fed03 = t1214;
    *(uint8_t*)0x7fff001fed02 = t1215;
    *(uint8_t*)0x7fff001fed01 = t1216;
    *(uint64_t*)0x7fff001fed00 = v21160;

    // 0x141847136: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x8b;
    *(uint8_t*)0x7fff001fed4e = 0x44;
    *(uint8_t*)0x7fff001fed4d = 0xa4;
    *(uint8_t*)0x7fff001fed4c = 0x96;
    *(uint8_t*)0x7fff001fed4b = 0xa5;
    *(uint8_t*)0x7fff001fed4a = 0x2c;
    *(uint8_t*)0x7fff001fed49 = 0x37;
    *(uint64_t*)0x7fff001fed48 = v21284;

    // 0x141847150: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v21393;

    // 0x14184719a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v21491;

    // 0x1418471d3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v21566;

    // 0x14184722f: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v21663;

    // 0x141847257: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0xb2;
    *(uint8_t*)0x7fff001fed26 = 0xd6;
    *(uint8_t*)0x7fff001fed25 = 0x15;
    *(uint8_t*)0x7fff001fed24 = 0xb7;
    *(uint8_t*)0x7fff001fed23 = 0xfe;
    *(uint8_t*)0x7fff001fed22 = 0x5c;
    *(uint8_t*)0x7fff001fed21 = 0x19;
    *(uint64_t*)0x7fff001fed20 = v21734;

    // 0x141847282: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t1217;
    *(uint8_t*)0x7fff001fed46 = t1218;
    *(uint8_t*)0x7fff001fed45 = t1219;
    *(uint8_t*)0x7fff001fed44 = t1220;
    *(uint8_t*)0x7fff001fed43 = t1221;
    *(uint8_t*)0x7fff001fed42 = t1222;
    *(uint8_t*)0x7fff001fed41 = t1223;
    *(uint64_t*)0x7fff001fed40 = v21774;

    // 0x1418472e2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x21;
    *(uint8_t*)0x7fff001fed96 = 0xfd;
    *(uint8_t*)0x7fff001fed95 = 0x7e;
    *(uint8_t*)0x7fff001fed94 = 0xdb;
    *(uint8_t*)0x7fff001fed93 = 0xa3;
    *(uint8_t*)0x7fff001fed92 = 0x54;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v21880;

    // 0x1418472f2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xec;
    *(uint64_t*)0x7fff001fedf8 = v21909;

    // 0x141847348: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t1224;
    *(uint8_t*)0x7fff001fed2e = t1225;
    *(uint8_t*)0x7fff001fed2d = t1226;
    *(uint8_t*)0x7fff001fed2c = t1227;
    *(uint8_t*)0x7fff001fed2b = t1228;
    *(uint8_t*)0x7fff001fed2a = t1229;
    *(uint8_t*)0x7fff001fed29 = t1230;
    *(uint64_t*)0x7fff001fed28 = v22005;

    // 0x141847382: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x15;
    *(uint8_t*)0x7fff001fed31 = 0xfb;
    *(uint64_t*)0x7fff001fed30 = v22069;

    // 0x141847393: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x4f;
    *(uint8_t*)0x7fff001fed9e = 0xeb;
    *(uint8_t*)0x7fff001fed9d = 0xa5;
    *(uint8_t*)0x7fff001fed9c = 0x5;
    *(uint8_t*)0x7fff001fed9b = 0x2f;
    *(uint8_t*)0x7fff001fed9a = 0x51;
    *(uint8_t*)0x7fff001fed99 = 0x64;
    *(uint64_t*)0x7fff001fed98 = v22099;

    // 0x1418473a1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22119;

    // 0x1418473ac: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22139;

    // 0x141847482: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v22382;

    // 0x14184748a: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3;
    *(uint64_t*)0x7fff001fed38 = v22400;

    // 0x1418474d7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9c83491d0a7170b0;

    // 0x1418474e7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22507;

    // 0x14184751a: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0xb6;
    *(uint8_t*)0x7fff001fed1e = 0x4e;
    *(uint8_t*)0x7fff001fed1d = 0xb5;
    *(uint8_t*)0x7fff001fed1c = 0x67;
    *(uint8_t*)0x7fff001fed1b = 0xfe;
    *(uint8_t*)0x7fff001fed1a = 0x8d;
    *(uint8_t*)0x7fff001fed19 = 0x30;
    *(uint64_t*)0x7fff001fed18 = v22578;

    // 0x14184756b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x83;
    *(uint8_t*)0x7fff001fed16 = 0x14;
    *(uint8_t*)0x7fff001fed15 = 0xb4;
    *(uint8_t*)0x7fff001fed14 = 0x2c;
    *(uint8_t*)0x7fff001fed13 = 0xee;
    *(uint8_t*)0x7fff001fed12 = 0xf8;
    *(uint8_t*)0x7fff001fed11 = 0x2;
    *(uint64_t*)0x7fff001fed10 = v22675;

    // 0x14184757f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22703;

    // 0x1418475b4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22773;

    // 0x1418475bc: cmp qword ptr [rbp - 0x70], 0
    *(bytes<0>*)<sym> = v21393;

    // 0x141847743: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x7;
    *(uint8_t*)0x7fff001fedbe = 0x8b;
    *(uint8_t*)0x7fff001fedbd = 0x5c;
    *(uint8_t*)0x7fff001fedbc = 0xb5;
    *(uint8_t*)0x7fff001fedbb = 0x1c;
    *(uint8_t*)0x7fff001fedba = 0x58;
    *(uint8_t*)0x7fff001fedb9 = 0xb7;
    *(uint64_t*)0x7fff001fedb8 = v23260;

    // 0x14184778a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x83;
    *(uint8_t*)0x7fff001fedee = 0x1a;
    *(uint8_t*)0x7fff001feded = 0x52;
    *(uint8_t*)0x7fff001fedec = 0x9;
    *(uint8_t*)0x7fff001fedeb = 0xb5;
    *(uint8_t*)0x7fff001fedea = 0xd2;
    *(uint8_t*)0x7fff001fede9 = 0x7e;
    *(uint64_t*)0x7fff001fede8 = v23376;

    // 0x1418477f4: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v23476;

    // 0x1418477fe: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v23467;

    // 0x14184781f: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v22854;

    // 0x141847831: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23242;

    // 0x141847838: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t1231;
    *(uint8_t*)0x7fff001feda6 = t1232;
    *(uint8_t*)0x7fff001feda5 = t1233;
    *(uint8_t*)0x7fff001feda4 = t1234;
    *(uint8_t*)0x7fff001feda3 = t1235;
    *(uint8_t*)0x7fff001feda2 = t1236;
    *(uint8_t*)0x7fff001feda1 = t1237;
    *(uint64_t*)0x7fff001feda0 = v23602;

    // 0x141847877: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23668;

    // 0x1418478b9: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t1238;
    *(uint8_t*)0x7fff001fed8e = t1239;
    *(uint8_t*)0x7fff001fed8d = t1240;
    *(uint8_t*)0x7fff001fed8c = t1241;
    *(uint8_t*)0x7fff001fed8b = t1242;
    *(uint8_t*)0x7fff001fed8a = t1243;
    *(uint8_t*)0x7fff001fed89 = t1244;
    *(uint64_t*)0x7fff001fed88 = v23767;

    // 0x1418478d4: shr r13d, 9
    *(bytes<0>*)<sym> = t1245;

    // 0x1418478d8: and r13d, 0xff8
    *(bytes<0>*)<sym> = t1246;

    // 0x14184790f: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t1247;
    *(uint8_t*)0x7fff001fedb6 = t1248;
    *(uint8_t*)0x7fff001fedb5 = t1249;
    *(uint8_t*)0x7fff001fedb4 = t1250;
    *(uint8_t*)0x7fff001fedb3 = t1251;
    *(uint8_t*)0x7fff001fedb2 = t1252;
    *(uint8_t*)0x7fff001fedb1 = t1253;
    *(uint64_t*)0x7fff001fedb0 = v23874;

    // 0x14184792c: and r10d, ecx
    *(bytes<0>*)<sym> = t1254;

    // 0x14184792f: and r13d, ecx
    *(bytes<0>*)<sym> = t1254;

    // 0x141847950: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184795f: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xc0001000;

    // 0x141847968: cmp r10d, r15d
    *(bytes<0>*)<sym> = v23906;

    // 0x14184796e: adc r8d, r14d
    *(bytes<0>*)<sym> = t1255;

    // 0x141847974: and esi, ecx
    *(bytes<0>*)<sym> = t1256;

    // 0x141847976: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141847987: and r14d, ecx
    *(bytes<0>*)<sym> = t1256;

    // 0x141847997: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14184799e: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;
```
