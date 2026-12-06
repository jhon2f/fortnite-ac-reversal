# Devirtualized pseudocode — chain driver_1403d7242

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d7242` |
| seed | `0x839c4e2de3c4f87b` |
| insns_emulated | `1877` |
| expected_insns | `1746` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1704 |
| raw mem_writes | 1740 |
| stmts after lifting | 3444 |
| constant-only writes before fold | 1594 |
| constant-only writes after fold  | 1594 |
| byte-stores coalesced | 173 |
| stmts killed by DCE | 1061 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2973 + v2857)
    t2 = (v3017 + v2936)
    t3 = (v3526 ^ v3524)
    t4 = (v3528 * v3524)
    t5 = (v3539 >> 0x3c)
    t6 = (v3565 >> 0x20)
    t7 = zext<?>(v3576)
    t8 = (v3569 >> (zext<64>(extract<7:0>(v3541)) & 0x3f))
    t9 = (v3579 ^ v3535)
   t10 = (v3586 * v3524)
   t11 = (v3601 ^ v3599)
   t12 = (v3603 * v3599)
   t13 = (v3614 >> 0x3c)
   t14 = (v3623 >> 0x20)
   t15 = zext<?>(v3634)
   t16 = (v3627 >> (zext<64>(extract<7:0>(v3616)) & 0x3f))
   t17 = (v3637 ^ v3610)
   t18 = (v3653 ^ v3651)
   t19 = (v3655 * v3651)
   t20 = (v3666 >> 0x3c)
   t21 = (v3675 >> 0x20)
   t22 = zext<?>(v3686)
   t23 = (v3679 >> (zext<64>(extract<7:0>(v3668)) & 0x3f))
   t24 = (v3644 * v3599)
   t25 = (v3689 ^ v3662)
   t26 = (v3700 * v3651)
   t27 = (v3707 ^ v3696)
   t28 = (v3720 ^ v3718)
   t29 = (v3722 * v3718)
   t30 = (v3733 >> 0x3c)
   t31 = (v3742 >> 0x20)
   t32 = zext<?>(v3753)
   t33 = (v3746 >> (zext<64>(extract<7:0>(v3735)) & 0x3f))
   t34 = (v3763 ^ v3711)
   t35 = (v3756 ^ v3729)
   t36 = (v3772 * v3718)
   t37 = (v3779 ^ v3696)
   t38 = (v3790 ^ v3783)
   t39 = (v3597 ^ v3696)
   t40 = (v3832 + v3814)
   t41 = (v3792 | v3765)
   t42 = concat(0x0, ((v3854 == 1) ? 0x1 : 0x0))
   t43 = (v3031 ^ v3858)
   t44 = (v3860 * v3858)
   t45 = (v3871 >> 0x3c)
   t46 = (v3880 >> 0x20)
   t47 = zext<?>(v3891)
   t48 = (v3884 >> (zext<64>(extract<7:0>(v3873)) & 0x3f))
   t49 = (v3894 ^ v3867)
   t50 = (v3901 * v3858)
   t51 = (v3908 ^ v3696)
   t52 = concat(0x0, ((v3927 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3933)
   t54 = (v3834 * v3934)
   t55 = (v4251 - v3952)
   t56 = (v4474 - v4466)
   t57 = (v4484 + v4476)
   t58 = (v4498 ^ v4494)
   t59 = (v4500 * v4494)
   t60 = (v4511 >> 0x3c)
   t61 = (v4520 >> 0x20)
   t62 = zext<?>(v4531)
   t63 = (v4524 >> (zext<64>(extract<7:0>(v4513)) & 0x3f))
   t64 = (v4534 ^ v4507)
   t65 = (v4541 * v4494)
   t66 = (v4554 ^ v4552)
   t67 = (v4558 * v4552)
   t68 = (v4569 >> 0x3c)
   t69 = (v4578 >> 0x20)
   t70 = zext<?>(v4589)
   t71 = (v4582 >> (zext<64>(extract<7:0>(v4571)) & 0x3f))
   t72 = (v4592 ^ v4565)
   t73 = (v4599 * v4552)
   t74 = (v4548 ^ v4606)
   t75 = (v4617 ^ v4610)
   t76 = (v4628 ^ v4626)
   t77 = (v4630 * v4626)
   t78 = (v4641 >> 0x3c)
   t79 = (v4650 >> 0x20)
   t80 = zext<?>(v4661)
   t81 = (v4654 >> (zext<64>(extract<7:0>(v4643)) & 0x3f))
   t82 = (v4664 ^ v4637)
   t83 = (v4671 * v4626)
   t84 = (v4678 ^ v4606)
   t85 = (v4689 ^ v4682)
   t86 = (v4691 | v4619)
   t87 = concat(extract<63:8>(v4702), ((v4707 == 1) ? 0x1 : 0x0))
   t88 = concat(extract<63:8>(v4702), 0x0)
   t89 = (v4731 ^ v4729)
   t90 = (v4733 * v4729)
   t91 = (v4744 >> 0x3c)
   t92 = (v4753 >> 0x20)
   t93 = zext<?>(v4764)
   t94 = (v4757 >> (zext<64>(extract<7:0>(v4746)) & 0x3f))
   t95 = (v4767 ^ v4740)
   t96 = (v4774 * v4729)
   t97 = (v4781 ^ v4606)
   t98 = (v4792 ^ v4785)
   t99 = concat(0x0, ((v4799 == 1) ? 0x1 : 0x0))
  t100 = (v4840 ^ v4838)
  t101 = (v4842 * v4838)
  t102 = (v4853 >> 0x3c)
  t103 = (v4862 >> 0x20)
  t104 = zext<?>(v4873)
  t105 = (v4866 >> (zext<64>(extract<7:0>(v4855)) & 0x3f))
  t106 = (v4876 ^ v4849)
  t107 = (v4883 * v4838)
  t108 = (v4890 ^ v4606)
  t109 = (v4909 + v4894)
  t110 = concat(extract<63:8>(v4556), 0xd6)
  t111 = zext<?>(v4968)
  t112 = zext<?>(v5024)
  t113 = zext<?>(v5098)
  t114 = (v5144 - v4901)
  t115 = (v5182 - v5169)
  t116 = zext<?>(v5255)
  t117 = zext<?>(v5363)
  t118 = (v5402 - v4901)
  t119 = zext<?>(v5459)
  t120 = (v5478 + v5425)
  t121 = (v5515 - v4901)
  t122 = (v5564 + v5556)
  t123 = (v5574 + v2818)
  t124 = (v5638 - v5631)
  t125 = (v5648 + v5640)
  t126 = (v5680 + v5704)
  t127 = (v5716 + v5625)
  t128 = (v5718 + 0x35d9d)
  t129 = (v5625 + v5716)
  t130 = (v5754 | v4702)
  t131 = concat(extract<63:8>(v5756), ((v5761 == 0) ? 0x1 : 0x0))
  t132 = concat(extract<63:8>(v5756), (((v5761 == 0) ? 0x1 : 0x0) | 0x1))
  t133 = zext<?>(v5795)
  t134 = zext<?>(v5798)
  t135 = (v5813 * v5806)
  t136 = (v5819 + v5815)
  t137 = (v5821 * v2844)
  t138 = concat(extract<63:8>(v5708), 0x1)
  t139 = (v5979 * v5806)
  t140 = (v5985 + v5981)
  t141 = (v5987 * v2857)
  t142 = (v6045 * v5778)
  t143 = (v6051 + v6047)
  t144 = (v6089 + v6081)
  t145 = (v6099 * v5778)
  t146 = (v6123 + v6115)
  t147 = (v6158 * v6105)
  t148 = (v6164 + v6160)
  t149 = (v6200 + v6192)
  t150 = (v6210 * v6105)
  t151 = (v6232 + v6224)
  t152 = (v6269 + v3814)
  t153 = (v6277 * v6105)
  t154 = (v6291 - v6285)
  t155 = (v6309 + v6307)
  t156 = -(v6331)
  t157 = (v6355 + v6347)
  t158 = (v6373 + v6365)
  t159 = (v6473 * v6105)
  t160 = (v6479 * v6105)
  t161 = (v6485 + v6481)
  t162 = (v5716 + v6499)
  t163 = (v6543 + v6533)
  t164 = (v6565 + v6557)
  t165 = (v6587 + v6579)
  t166 = (v6601 + v6603)
  t167 = (v6605 + 0x35d9d)
  t168 = (v6669 + v6661)
  t169 = (v6671 + v6613)
  t170 = (v6741 & v6739)
  t171 = (0x30 + v6722)
  t172 = (v6750 & v6739)
  t173 = (v6759 >> 0x25)
  t174 = zext<?>(v6776)
  t175 = zext<?>(v6779)
  t176 = (v6780 << 0x25)
  t177 = (v6788 | v6752)
  t178 = concat(extract<63:8>(v6752), 0x0)
  t179 = (v6859 - v6795)
  t180 = (v6901 * v6724)
  t181 = (v6918 >> 0x25)
  t182 = (v6903 + 0x14)
  t183 = (v6927 & v6739)
  t184 = zext<?>(v6950)
  t185 = (v6951 << 0x25)
  t186 = (v6959 | v6935)
  t187 = (v6973 - v6966)
  t188 = (v6722 + 0x38)
  t189 = (v6998 & v6739)
  t190 = zext<?>(v7021)
  t191 = (v7022 << 0x25)
  t192 = (v7030 | v7006)
  t193 = (v7185 - v7037)
  t194 = (v7223 * v7210)
  t195 = (v7240 >> 0x25)
  t196 = (0x8 + v7225)
  t197 = (v7249 & v6739)
  t198 = zext<?>(v7266)
  t199 = (v7267 << 0x25)
  t200 = (v7275 | v7251)
  t201 = (v6857 - v7282)
  t202 = (v7370 ^ v7357)
  t203 = (v7372 * v7357)
  t204 = (v7383 >> 0x3c)
  t205 = (v7409 >> 0x6)
  t206 = zext<?>(v7420)
  t207 = (v7413 >> (zext<64>(extract<7:0>(v7385)) & 0x3f))
  t208 = (v7451 ^ v7449)
  t209 = (v7453 * v7449)
  t210 = (v7464 >> 0x3c)
  t211 = (v7473 >> 0x6)
  t212 = zext<?>(v7484)
  t213 = (v7477 >> (zext<64>(extract<7:0>(v7466)) & 0x3f))
  t214 = (v7423 ^ v7379)
  t215 = (v7494 * v7357)
  t216 = (v7487 ^ v7460)
  t217 = (v7505 * v7449)
  t218 = (v7518 ^ v7516)
  t219 = (v7520 * v7516)
  t220 = (v7531 >> 0x3c)
  t221 = (v7540 >> 0x6)
  t222 = zext<?>(v7551)
  t223 = (v7544 >> (zext<64>(extract<7:0>(v7533)) & 0x3f))
  t224 = (v7554 ^ v7527)
  t225 = (v7561 * v7516)
  t226 = (v7512 ^ v7501)
  t227 = (v7590 + v7572)
  t228 = (v7568 ^ v7501)
  t229 = (v7618 ^ v7611)
  t230 = concat(0x0, ((v7632 == 0) ? 0x1 : 0x0))
  t231 = (v7649 ^ v7647)
  t232 = (v7651 * v7647)
  t233 = (v7662 >> 0x3c)
  t234 = (v7671 >> 0x6)
  t235 = zext<?>(v7682)
  t236 = (v7675 >> (zext<64>(extract<7:0>(v7664)) & 0x3f))
  t237 = (v7685 ^ v7658)
  t238 = (v7796 * v7647)
  t239 = (v7803 ^ v7501)
  t240 = (v7814 ^ v7807)
  t241 = concat(0x0, ((v7828 == 0) ? 0x1 : 0x0))
  t242 = (v7823 | v7627)
  t243 = (v7355 ^ v7850)
  t244 = (v7852 * v7850)
  t245 = (v7863 >> 0x3c)
  t246 = (v7872 >> 0x6)
  t247 = zext<?>(v7883)
  t248 = (v7876 >> (zext<64>(extract<7:0>(v7865)) & 0x3f))
  t249 = (v7886 ^ v7859)
  t250 = (v7893 * v7850)
  t251 = (v7900 ^ v7501)
  t252 = (v7911 ^ v7904)
  t253 = concat(0x0, ((v7925 == 0) ? 0x1 : 0x0))
  t254 = (v7920 | v7843)
  t255 = concat(0x0, ((v7952 == 1) ? 0x1 : 0x0))
  t256 = (v7960 ^ v7956)
  t257 = (v7962 * v7956)
  t258 = (v7973 >> 0x3c)
  t259 = (v7982 >> 0x6)
  t260 = zext<?>(v7993)
  t261 = (v7986 >> (zext<64>(extract<7:0>(v7975)) & 0x3f))
  t262 = (v8020 ^ v8018)
  t263 = (v8024 * v8018)
  t264 = (v8035 >> 0x3c)
  t265 = (v8044 >> 0x6)
  t266 = zext<?>(v8055)
  t267 = (v8048 >> (zext<64>(extract<7:0>(v8037)) & 0x3f))
  t268 = (v7996 ^ v7969)
  t269 = (v8065 * v7956)
  t270 = (v8058 ^ v8031)
  t271 = (v8076 * v8018)
  t272 = (v8072 ^ v8083)
  t273 = (v8096 ^ v8094)
  t274 = (v8098 * v8094)
  t275 = (v8109 >> 0x3c)
  t276 = (v8118 >> 0x6)
  t277 = zext<?>(v8129)
  t278 = (v8122 >> (zext<64>(extract<7:0>(v8111)) & 0x3f))
  t279 = (v8139 ^ v8087)
  t280 = (v8132 ^ v8105)
  t281 = (v8161 * v8094)
  t282 = (v8168 ^ v8083)
  t283 = (v8179 ^ v8172)
  t284 = concat(0x0, ((v8193 == 1) ? 0x1 : 0x0))
  t285 = (v8210 ^ v8208)
  t286 = (v8212 * v8208)
  t287 = (v8223 >> 0x3c)
  t288 = (v8232 >> 0x6)
  t289 = zext<?>(v8243)
  t290 = (v8236 >> (zext<64>(extract<7:0>(v8225)) & 0x3f))
  t291 = (v8246 ^ v8219)
  t292 = (v8253 * v8208)
  t293 = (v8260 ^ v8083)
  t294 = (v8271 ^ v8264)
  t295 = (v8188 | v8148)
  t296 = (v8291 | v8273)
  t297 = concat(0x0, ((v8310 == 0) ? 0x1 : 0x0))
  t298 = zext<?>(v8314)
  t299 = (v8333 * v8315)
  t300 = (v8613 - v8335)
  t301 = (v8625 + v8615)
  t302 = (v8831 - v8823)
  t303 = (v8841 + v8833)
  t304 = (v8861 ^ v8857)
  t305 = (v8863 * v8857)
  t306 = (v8874 >> 0x3c)
  t307 = (v8900 >> 0x20)
  t308 = zext<?>(v8911)
  t309 = (v8904 >> (zext<64>(extract<7:0>(v8876)) & 0x3f))
  t310 = (v8933 ^ v8931)
  t311 = (v8935 * v8931)
  t312 = (v8946 >> 0x3c)
  t313 = (v8955 >> 0x20)
  t314 = zext<?>(v8966)
  t315 = (v8959 >> (zext<64>(extract<7:0>(v8948)) & 0x3f))
  t316 = (v8914 ^ v8870)
  t317 = (v8976 * v8857)
  t318 = (v8969 ^ v8942)
  t319 = (v8987 * v8931)
  t320 = (v8983 ^ v8994)
  t321 = (v9007 ^ v9005)
  t322 = (v9009 * v9005)
  t323 = (v9020 >> 0x3c)
  t324 = (v9029 >> 0x20)
  t325 = zext<?>(v9040)
  t326 = (v9033 >> (zext<64>(extract<7:0>(v9022)) & 0x3f))
  t327 = (v9050 ^ v8998)
  t328 = (v9043 ^ v9016)
  t329 = (v9059 * v9005)
  t330 = (v9066 ^ v8994)
  t331 = (v9077 ^ v9070)
  t332 = concat(extract<63:8>(v9070), 0x1)
  t333 = (v9114 - v8929)
  t334 = (v9086 | v9052)
  t335 = concat(extract<63:8>(v8942), ((v9161 == 1) ? 0x1 : 0x0))
  t336 = (v9178 ^ v9176)
  t337 = (v9180 * v9176)
  t338 = (v9191 >> 0x3c)
  t339 = (v9200 >> 0x20)
  t340 = zext<?>(v9211)
  t341 = (v9204 >> (zext<64>(extract<7:0>(v9193)) & 0x3f))
  t342 = (v9214 ^ v9187)
  t343 = (v9221 * v9176)
  t344 = concat(extract<63:8>(v8942), (((v9161 == 1) ? 0x1 : 0x0) & 0x1))
  t345 = (v9228 ^ v8994)
  t346 = (v9246 ^ v9239)
  t347 = concat(0x0, ((v9260 == 1) ? 0x1 : 0x0))
  t348 = (v9279 ^ v9277)
  t349 = (v9281 * v9277)
  t350 = (v9292 >> 0x3c)
  t351 = (v9301 >> 0x20)
  t352 = zext<?>(v9312)
  t353 = (v9305 >> (zext<64>(extract<7:0>(v9294)) & 0x3f))
  t354 = zext<?>(v9323)
  t355 = zext<?>(v9326)
  t356 = (v9315 ^ v9288)
  t357 = (v9347 * v9277)
  t358 = (v9354 ^ v8994)
  t359 = (v9376 - v9124)
  t360 = (v9378 - v9143)
  t361 = (v9407 + v9399)
  t362 = (v9421 ^ v9417)
  t363 = (v9423 * v9417)
  t364 = (v9434 >> 0x3c)
  t365 = (v9462 >> 0x6)
  t366 = zext<?>(v9473)
  t367 = (v9466 >> (zext<64>(extract<7:0>(v9436)) & 0x3f))
  t368 = (v9476 ^ v9430)
  t369 = (v9483 * v9417)
  t370 = (v9496 ^ v9494)
  t371 = (v9498 * v9494)
  t372 = (v9509 >> 0x3c)
  t373 = (v9518 >> 0x6)
  t374 = zext<?>(v9529)
  t375 = (v9522 >> (zext<64>(extract<7:0>(v9511)) & 0x3f))
  t376 = (v9532 ^ v9505)
  t377 = (v9539 * v9494)
  t378 = (v9490 ^ v9546)
  t379 = (v9557 ^ v9550)
  t380 = (v9568 ^ v9566)
  t381 = (v9570 * v9566)
  t382 = (v9581 >> 0x3c)
  t383 = (v9590 >> 0x6)
  t384 = zext<?>(v9601)
  t385 = (v9594 >> (zext<64>(extract<7:0>(v9583)) & 0x3f))
  t386 = (v9604 ^ v9577)
  t387 = (v9611 * v9566)
  t388 = (v9618 ^ v9546)
  t389 = (v9629 ^ v9622)
  t390 = (v9409 * v9334)
  t391 = concat(extract<63:8>(v9334), 0x0)
  t392 = zext<?>(v9644)
  t393 = concat(extract<63:8>(v9645), 0x0)
  t394 = (v9654 + v9638)
  t395 = (v9656 + v9386)
  t396 = (v9672 - v9664)
  t397 = (v9631 | v9559)
  t398 = concat(extract<63:8>(v9622), ((v9704 == 1) ? 0x1 : 0x0))
  t399 = (v8022 ^ v9708)
  t400 = (v9721 * v9708)
  t401 = (v9732 >> 0x3c)
  t402 = (v9741 >> 0x6)
  t403 = zext<?>(v9752)
  t404 = (v9745 >> (zext<64>(extract<7:0>(v9734)) & 0x3f))
  t405 = (v9755 ^ v9728)
  t406 = (v9762 * v9708)
  t407 = concat(extract<63:8>(v9622), 0x0)
  t408 = (v9769 ^ v9546)
  t409 = concat(0x0, ((v9802 == 1) ? 0x1 : 0x0))
  t410 = (v9419 ^ v9812)
  t411 = (v9814 * v9812)
  t412 = (v9825 >> 0x3c)
  t413 = (v9834 >> 0x6)
  t414 = zext<?>(v9845)
  t415 = (v9838 >> (zext<64>(extract<7:0>(v9827)) & 0x3f))
  t416 = (v9848 ^ v9821)
  t417 = (v9864 * v9812)
  t418 = (v9871 ^ v9546)
  t419 = (v9882 - v9124)
  t420 = (v9884 - v9139)
  t421 = (v9892 - v9638)
  t422 = (v9916 + v9908)
  t423 = (v9664 + v7694)
  t424 = (v9942 + v9934)
  t425 = concat(extract<63:8>(v9622), 0x5a)
  t426 = zext<?>(v10044)
  t427 = (v10014 * v10074)
  t428 = (v10104 - v9979)
  t429 = (v10114 + v10106)
  t430 = (v10116 * v10074)
  t431 = (v10126 + v10134)
  t432 = (v10153 | v9156)
  t433 = concat(extract<63:8>(v9622), ((v10160 == 0) ? 0x1 : 0x0))
  t434 = concat(extract<63:8>(v9622), (((v10160 == 0) ? 0x1 : 0x0) & 0x5a))
  t435 = zext<?>(v10179)
  t436 = (v10189 * v7210)
  t437 = (v10191 * v10182)
  t438 = (v10195 + v7225)
  t439 = (v10268 * v10074)
  t440 = (v10299 * v10301)
  t441 = (v10301 * v10307)
  t442 = (v10330 | v8141)
  t443 = concat(0x0, ((v10337 == 1) ? 0x1 : 0x0))
  t444 = zext<?>(v10349)
  t445 = (v10357 | v7927)
  t446 = (v10359 | v7634)
  t447 = (v10366 | v10350)
  t448 = (v10373 | v10382)
  t449 = (v10400 * v10315)
  t450 = (v10303 - v10409)
  t451 = (v10407 - v10409)
  t452 = (v10435 - v10431)
  t453 = (v10443 * v10453)
  t454 = (v10307 * v10464)
  t455 = (v10466 + v10413)
  t456 = (v10409 + v10309)
  t457 = (v10470 - v10431)
  t458 = (v10478 + v10431)
  t459 = (v10486 - v10460)
  t460 = (v10494 + v10460)
  t461 = (v10530 * v6724)
  t462 = (v10532 * v10182)
  t463 = (v10536 + v6903)
  t464 = (v10550 * v10074)
  t465 = zext<?>(v10572)
  t466 = zext<?>(v10575)
  t467 = zext<?>(v10583)
  t468 = zext<?>(v10586)
  t469 = (v10594 >> 0x1a)
  t470 = zext<?>(v10605)
  t471 = zext<?>(v10608)
  t472 = zext<?>(v10624)
  t473 = zext<?>(v10650)
  t474 = (v10625 << 0x1a)
  t475 = (v10587 | v10658)
  t476 = (v10596 >> 0x34)
  t477 = concat(extract<63:16>(v10672), (extract<15:0>(v10672) + zext<?>(v10681)))
  t478 = (v10791 & v10665)
  t479 = zext<?>(v10801)
  t480 = (v10802 << 0x34)
  t481 = (v10793 | v10804)
  t482 = (v10820 - v10811)
  t483 = (v10822 * v10830)
  t484 = (v10832 + v10811)
  t485 = (v10846 - v10836)
  t486 = (v10848 + v9358)
  t487 = (v10864 - v10836)
  t488 = (v10836 + v10876)
  t489 = (v10856 - v10876)
  t490 = (v10896 + v10888)
  t491 = (v10898 * v10906)
  t492 = (v10908 + v10880)
  t493 = (v10818 - v10912)
  t494 = (v10844 + v10953)
  t495 = (v10961 - v10955)
  t496 = (v10963 * v10830)
  t497 = (v10971 + v10955)
  t498 = (v10983 - v10975)
  t499 = (v10993 + v10975)
  t500 = (v10959 - v10997)
  t501 = (v11013 + v10997)
  t502 = (v11046 + v10957)
  t503 = (v10957 + v11056)
  t504 = (v9875 - v11056)
  t505 = (v11068 - v11058)
  t506 = (v11060 - v11078)
  t507 = (v11090 + v11082)
  t508 = (v11078 + v11058)
  t509 = (v11108 + v11100)
  t510 = (v11174 * v10830)
  t511 = (v11180 + v11176)
  t512 = (v11176 - v11190)
  t513 = (v11202 + v11194)
  t514 = (v11194 - v11212)
  t515 = (v11224 + v11216)
  t516 = (v11226 * v10906)
  t517 = (v11216 - v11234)
  t518 = (v11246 + v11238)
  t519 = (v10830 * v11260)
  t520 = (v11266 + v11260)
  t521 = (v11262 + v10953)
  t522 = (v11286 + v11190)
  t523 = (v11294 + v11212)
  t524 = (v11302 + v11234)
  t525 = (v11334 + v11326)
  t526 = (v11336 + v10689)
  t527 = (v11520 * v11518)
  t528 = (v11526 >> 0x20)
  t529 = (v11535 >> 0x3c)
  t530 = (v11528 >> (zext<64>(extract<7:0>(v11537)) & 0x3f))
  t531 = (v11544 ^ v11522)
  t532 = (v11553 * v11518)
  t533 = (v11560 ^ v11514)
  t534 = (v11516 << 0x30)
  t535 = (v11571 | v11410)
  t536 = (v11585 * v11564)
  t537 = -(v11587)
  t538 = (v11603 * v11564)
  t539 = (v11609 ^ v11514)
  t540 = (v11611 ^ v11605)
  t541 = (v11625 * v11564)
  t542 = (v11631 - v11627)
  t543 = (v11697 * v11695)
  t544 = (v11703 >> 0x20)
  t545 = (v11712 >> 0x3c)
  t546 = (v11705 >> (zext<64>(extract<7:0>(v11714)) & 0x3f))
  t547 = (v11721 ^ v11699)
  t548 = (v11728 * v11695)
  t549 = (v11735 ^ v11693)
  t550 = (v11746 * v11739)
  t551 = (v11752 ^ v11748)
  t552 = (v11761 * v11739)
  t553 = (v11767 ^ v11763)
  t554 = (v11776 * v11739)
  t555 = (v11782 ^ v11778)
  t556 = (v11801 * v11691)
  t557 = extract<127:64>((zext<?>(v11801) * zext<?>(v11691)))
  t558 = extract<63:0>(bvudiv(concat(v11804, v11803), 0x0))
  t559 = extract<63:0>(bvurem(concat(v11804, v11803), 0x0))
  t560 = extract<63:56>(v2048)
  t561 = extract<55:48>(v2048)
  t562 = extract<47:40>(v2048)
  t563 = extract<39:32>(v2048)
  t564 = extract<31:24>(v2048)
  t565 = extract<23:16>(v2048)
  t566 = extract<15:8>(v2048)
  t567 = extract<63:56>(v2050)
  t568 = extract<55:48>(v2050)
  t569 = extract<47:40>(v2050)
  t570 = extract<39:32>(v2050)
  t571 = extract<31:24>(v2050)
  t572 = extract<23:16>(v2050)
  t573 = extract<15:8>(v2050)
  t574 = extract<63:56>(v2054)
  t575 = extract<55:48>(v2054)
  t576 = extract<47:40>(v2054)
  t577 = extract<39:32>(v2054)
  t578 = extract<31:24>(v2054)
  t579 = extract<23:16>(v2054)
  t580 = extract<15:8>(v2054)
  t581 = extract<63:56>(v2058)
  t582 = extract<55:48>(v2058)
  t583 = extract<47:40>(v2058)
  t584 = extract<39:32>(v2058)
  t585 = extract<31:24>(v2058)
  t586 = extract<23:16>(v2058)
  t587 = extract<15:8>(v2058)
  t588 = extract<63:56>(v2056)
  t589 = extract<55:48>(v2056)
  t590 = extract<47:40>(v2056)
  t591 = extract<39:32>(v2056)
  t592 = extract<31:24>(v2056)
  t593 = extract<23:16>(v2056)
  t594 = extract<15:8>(v2056)
  t595 = extract<63:56>(v2051)
  t596 = extract<55:48>(v2051)
  t597 = extract<47:40>(v2051)
  t598 = extract<39:32>(v2051)
  t599 = extract<31:24>(v2051)
  t600 = extract<23:16>(v2051)
  t601 = extract<15:8>(v2051)
  t602 = extract<63:56>(v2053)
  t603 = extract<55:48>(v2053)
  t604 = extract<47:40>(v2053)
  t605 = extract<39:32>(v2053)
  t606 = extract<31:24>(v2053)
  t607 = extract<23:16>(v2053)
  t608 = extract<15:8>(v2053)
  t609 = extract<63:56>(v2055)
  t610 = extract<55:48>(v2055)
  t611 = extract<47:40>(v2055)
  t612 = extract<39:32>(v2055)
  t613 = extract<31:24>(v2055)
  t614 = extract<23:16>(v2055)
  t615 = extract<15:8>(v2055)
  t616 = extract<63:56>(v2057)
  t617 = extract<55:48>(v2057)
  t618 = extract<47:40>(v2057)
  t619 = extract<39:32>(v2057)
  t620 = extract<31:24>(v2057)
  t621 = extract<23:16>(v2057)
  t622 = extract<15:8>(v2057)
  t623 = extract<63:56>(v2403)
  t624 = extract<55:48>(v2403)
  t625 = extract<47:40>(v2403)
  t626 = extract<39:32>(v2403)
  t627 = extract<31:24>(v2403)
  t628 = extract<23:16>(v2403)
  t629 = extract<15:8>(v2403)
  t630 = extract<63:56>(v2059)
  t631 = extract<55:48>(v2059)
  t632 = extract<47:40>(v2059)
  t633 = extract<39:32>(v2059)
  t634 = extract<31:24>(v2059)
  t635 = extract<23:16>(v2059)
  t636 = extract<15:8>(v2059)
  t637 = extract<63:56>(v2049)
  t638 = extract<55:48>(v2049)
  t639 = extract<47:40>(v2049)
  t640 = extract<39:32>(v2049)
  t641 = extract<31:24>(v2049)
  t642 = extract<23:16>(v2049)
  t643 = extract<15:8>(v2049)
  t644 = extract<63:56>(v2831)
  t645 = extract<55:48>(v2831)
  t646 = extract<47:40>(v2831)
  t647 = extract<39:32>(v2831)
  t648 = extract<31:24>(v2831)
  t649 = extract<23:16>(v2831)
  t650 = extract<15:8>(v2831)
  t651 = extract<63:56>(v2857)
  t652 = extract<55:48>(v2857)
  t653 = extract<47:40>(v2857)
  t654 = extract<39:32>(v2857)
  t655 = extract<31:24>(v2857)
  t656 = extract<23:16>(v2857)
  t657 = extract<15:8>(v2857)
  t658 = extract<63:56>(v3059)
  t659 = extract<55:48>(v3059)
  t660 = extract<47:40>(v3059)
  t661 = extract<39:32>(v3059)
  t662 = extract<31:24>(v3059)
  t663 = extract<23:16>(v3059)
  t664 = extract<15:8>(v3059)
  t665 = extract<31:0>(v3541)
  t666 = extract<31:0>(v3616)
  t667 = extract<31:0>(v3668)
  t668 = extract<31:0>(v3735)
  t669 = extract<63:56>(v3814)
  t670 = extract<55:48>(v3814)
  t671 = extract<47:40>(v3814)
  t672 = extract<39:32>(v3814)
  t673 = extract<31:24>(v3814)
  t674 = extract<23:16>(v3814)
  t675 = extract<15:8>(v3814)
  t676 = extract<31:0>(v3873)
  t677 = (v3912 - v3919)
  t678 = (extract<31:0>(v3931) & extract<31:0>(v3856))
  t679 = extract<63:56>(v3934)
  t680 = extract<55:48>(v3934)
  t681 = extract<47:40>(v3934)
  t682 = extract<39:32>(v3934)
  t683 = extract<31:24>(v3933)
  t684 = extract<23:16>(v3933)
  t685 = extract<15:8>(v3933)
  t686 = extract<31:0>(v4513)
  t687 = extract<31:0>(v4571)
  t688 = extract<31:0>(v4643)
  t689 = extract<63:56>(v4702)
  t690 = extract<55:48>(v4702)
  t691 = extract<47:40>(v4702)
  t692 = extract<39:32>(v4702)
  t693 = extract<31:24>(v4702)
  t694 = extract<23:16>(v4702)
  t695 = extract<15:8>(v4702)
  t696 = extract<31:0>(v4746)
  t697 = extract<63:56>(v4794)
  t698 = extract<55:48>(v4794)
  t699 = extract<47:40>(v4794)
  t700 = extract<39:32>(v4794)
  t701 = extract<31:24>(v4794)
  t702 = extract<23:16>(v4794)
  t703 = extract<15:8>(v4794)
  t704 = extract<31:0>(v4855)
  t705 = extract<63:56>(v4911)
  t706 = extract<55:48>(v4911)
  t707 = extract<47:40>(v4911)
  t708 = extract<39:32>(v4911)
  t709 = extract<31:24>(v4911)
  t710 = extract<23:16>(v4911)
  t711 = extract<15:8>(v4911)
  t712 = extract<31:0>(v4966)
  t713 = extract<63:56>(v5169)
  t714 = extract<55:48>(v5169)
  t715 = extract<47:40>(v5169)
  t716 = extract<39:32>(v5169)
  t717 = extract<31:24>(v5169)
  t718 = extract<23:16>(v5169)
  t719 = extract<15:8>(v5169)
  t720 = extract<63:56>(v5728)
  t721 = extract<55:48>(v5728)
  t722 = extract<47:40>(v5728)
  t723 = extract<39:32>(v5728)
  t724 = extract<31:24>(v5728)
  t725 = extract<23:16>(v5728)
  t726 = extract<15:8>(v5728)
  t727 = (((v5761 == 0) ? 0x1 : 0x0) | 0x1)
  t728 = zext<?>(v5794)
  t729 = (v5795 & v3933)
  t730 = extract<63:56>(v5720)
  t731 = extract<55:48>(v5720)
  t732 = extract<47:40>(v5720)
  t733 = extract<39:32>(v5720)
  t734 = extract<31:24>(v5720)
  t735 = extract<23:16>(v5720)
  t736 = extract<15:8>(v5720)
  t737 = extract<63:56>(v5708)
  t738 = extract<55:48>(v5708)
  t739 = extract<47:40>(v5708)
  t740 = extract<39:32>(v5708)
  t741 = extract<31:24>(v5708)
  t742 = extract<23:16>(v5708)
  t743 = extract<15:8>(v5708)
  t744 = extract<63:56>(v5829)
  t745 = extract<55:48>(v5829)
  t746 = extract<47:40>(v5829)
  t747 = extract<39:32>(v5829)
  t748 = extract<31:24>(v5829)
  t749 = extract<23:16>(v5829)
  t750 = extract<15:8>(v5829)
  t751 = extract<63:56>(v5995)
  t752 = extract<55:48>(v5995)
  t753 = extract<47:40>(v5995)
  t754 = extract<39:32>(v5995)
  t755 = extract<31:24>(v5995)
  t756 = extract<23:16>(v5995)
  t757 = extract<15:8>(v5995)
  t758 = extract<63:56>(v6026)
  t759 = extract<55:48>(v6026)
  t760 = extract<47:40>(v6026)
  t761 = extract<39:32>(v6026)
  t762 = extract<31:24>(v6026)
  t763 = extract<23:16>(v6026)
  t764 = extract<15:8>(v6026)
  t765 = extract<63:56>(v6139)
  t766 = extract<55:48>(v6139)
  t767 = extract<47:40>(v6139)
  t768 = extract<39:32>(v6139)
  t769 = extract<31:24>(v6139)
  t770 = extract<23:16>(v6139)
  t771 = extract<15:8>(v6139)
  t772 = extract<63:56>(v6246)
  t773 = extract<55:48>(v6246)
  t774 = extract<47:40>(v6246)
  t775 = extract<39:32>(v6246)
  t776 = extract<31:24>(v6246)
  t777 = extract<23:16>(v6246)
  t778 = extract<15:8>(v6246)
  t779 = extract<63:56>(v6387)
  t780 = extract<55:48>(v6387)
  t781 = extract<47:40>(v6387)
  t782 = extract<39:32>(v6387)
  t783 = extract<31:24>(v6387)
  t784 = extract<23:16>(v6387)
  t785 = extract<15:8>(v6387)
  t786 = extract<63:56>(v6695)
  t787 = extract<55:48>(v6695)
  t788 = extract<47:40>(v6695)
  t789 = extract<39:32>(v6695)
  t790 = extract<31:24>(v6695)
  t791 = extract<23:16>(v6695)
  t792 = extract<15:8>(v6695)
  t793 = extract<63:56>(v6724)
  t794 = extract<55:48>(v6724)
  t795 = extract<47:40>(v6724)
  t796 = extract<39:32>(v6724)
  t797 = extract<31:24>(v6724)
  t798 = extract<23:16>(v6724)
  t799 = extract<15:8>(v6724)
  t800 = (v6752 - v6743)
  t801 = extract<31:0>(v6761)
  t802 = (v6776 + zext<?>(v6770))
  t803 = extract<63:56>(v6903)
  t804 = extract<55:48>(v6903)
  t805 = extract<47:40>(v6903)
  t806 = extract<39:32>(v6903)
  t807 = extract<31:24>(v6903)
  t808 = extract<23:16>(v6903)
  t809 = extract<15:8>(v6903)
  t810 = (v6935 - 0x14)
  t811 = (extract<31:0>(v6920) + zext<?>(v6944))
  t812 = (v7006 - 0x38)
  t813 = (extract<31:0>(v6761) + zext<?>(v7015))
  t814 = extract<63:56>(v7210)
  t815 = extract<55:48>(v7210)
  t816 = extract<47:40>(v7210)
  t817 = extract<39:32>(v7210)
  t818 = extract<31:24>(v7210)
  t819 = extract<23:16>(v7210)
  t820 = extract<15:8>(v7210)
  t821 = extract<63:56>(v7225)
  t822 = extract<55:48>(v7225)
  t823 = extract<47:40>(v7225)
  t824 = extract<39:32>(v7225)
  t825 = extract<31:24>(v7225)
  t826 = extract<23:16>(v7225)
  t827 = extract<15:8>(v7225)
  t828 = (v7251 - 0x8)
  t829 = (extract<31:0>(v7242) + zext<?>(v7260))
  t830 = extract<63:56>(v7282)
  t831 = extract<55:48>(v7282)
  t832 = extract<47:40>(v7282)
  t833 = extract<39:32>(v7282)
  t834 = extract<31:24>(v7282)
  t835 = extract<23:16>(v7282)
  t836 = extract<15:8>(v7282)
  t837 = extract<31:0>(v7385)
  t838 = extract<31:0>(v7466)
  t839 = extract<31:0>(v7533)
  t840 = extract<63:56>(v7572)
  t841 = extract<55:48>(v7572)
  t842 = extract<47:40>(v7572)
  t843 = extract<39:32>(v7572)
  t844 = extract<31:24>(v7572)
  t845 = extract<23:16>(v7572)
  t846 = extract<15:8>(v7572)
  t847 = extract<63:56>(v7592)
  t848 = extract<55:48>(v7592)
  t849 = extract<47:40>(v7592)
  t850 = extract<39:32>(v7592)
  t851 = extract<31:24>(v7592)
  t852 = extract<23:16>(v7592)
  t853 = extract<15:8>(v7592)
  t854 = extract<31:0>(v7664)
  t855 = extract<63:56>(v7694)
  t856 = extract<55:48>(v7694)
  t857 = extract<47:40>(v7694)
  t858 = extract<39:32>(v7694)
  t859 = extract<31:24>(v7694)
  t860 = extract<23:16>(v7694)
  t861 = extract<15:8>(v7694)
  t862 = extract<63:56>(v7707)
  t863 = extract<55:48>(v7707)
  t864 = extract<47:40>(v7707)
  t865 = extract<39:32>(v7707)
  t866 = extract<31:24>(v7707)
  t867 = extract<23:16>(v7707)
  t868 = extract<15:8>(v7707)
  t869 = extract<63:56>(v7720)
  t870 = extract<55:48>(v7720)
  t871 = extract<47:40>(v7720)
  t872 = extract<39:32>(v7720)
  t873 = extract<31:24>(v7720)
  t874 = extract<23:16>(v7720)
  t875 = extract<15:8>(v7720)
  t876 = extract<63:56>(v7733)
  t877 = extract<55:48>(v7733)
  t878 = extract<47:40>(v7733)
  t879 = extract<39:32>(v7733)
  t880 = extract<31:24>(v7733)
  t881 = extract<23:16>(v7733)
  t882 = extract<15:8>(v7733)
  t883 = extract<63:56>(v7759)
  t884 = extract<55:48>(v7759)
  t885 = extract<47:40>(v7759)
  t886 = extract<39:32>(v7759)
  t887 = extract<31:24>(v7759)
  t888 = extract<23:16>(v7759)
  t889 = extract<15:8>(v7759)
  t890 = extract<63:56>(v7772)
  t891 = extract<55:48>(v7772)
  t892 = extract<47:40>(v7772)
  t893 = extract<39:32>(v7772)
  t894 = extract<31:24>(v7772)
  t895 = extract<23:16>(v7772)
  t896 = extract<15:8>(v7772)
  t897 = extract<31:0>(v7865)
  t898 = extract<31:0>(v7975)
  t899 = extract<31:0>(v8037)
  t900 = extract<31:0>(v8111)
  t901 = extract<63:56>(v8141)
  t902 = extract<55:48>(v8141)
  t903 = extract<47:40>(v8141)
  t904 = extract<39:32>(v8141)
  t905 = extract<31:24>(v8141)
  t906 = extract<23:16>(v8141)
  t907 = extract<15:8>(v8141)
  t908 = extract<31:0>(v8225)
  t909 = extract<63:56>(v8273)
  t910 = extract<55:48>(v8273)
  t911 = extract<47:40>(v8273)
  t912 = extract<39:32>(v8273)
  t913 = extract<31:24>(v8273)
  t914 = extract<23:16>(v8273)
  t915 = extract<15:8>(v8273)
  t916 = (extract<31:0>(v7954) & extract<31:0>(v8312))
  t917 = extract<63:56>(v8315)
  t918 = extract<55:48>(v8315)
  t919 = extract<47:40>(v8315)
  t920 = extract<39:32>(v8315)
  t921 = extract<31:24>(v8314)
  t922 = extract<23:16>(v8314)
  t923 = extract<15:8>(v8314)
  t924 = extract<31:0>(v8876)
  t925 = extract<31:0>(v8948)
  t926 = extract<31:0>(v9022)
  t927 = extract<63:56>(v9139)
  t928 = extract<55:48>(v9139)
  t929 = extract<47:40>(v9139)
  t930 = extract<39:32>(v9139)
  t931 = extract<31:24>(v9139)
  t932 = extract<23:16>(v9139)
  t933 = extract<15:8>(v9139)
  t934 = extract<63:56>(v9156)
  t935 = extract<55:48>(v9156)
  t936 = extract<47:40>(v9156)
  t937 = extract<39:32>(v9156)
  t938 = extract<31:24>(v9156)
  t939 = extract<23:16>(v9156)
  t940 = extract<15:8>(v9156)
  t941 = extract<31:0>(v9193)
  t942 = extract<63:56>(v9255)
  t943 = extract<55:48>(v9255)
  t944 = extract<47:40>(v9255)
  t945 = extract<39:32>(v9255)
  t946 = extract<31:24>(v9255)
  t947 = extract<23:16>(v9255)
  t948 = extract<15:8>(v9255)
  t949 = extract<31:0>(v9294)
  t950 = (((v9161 == 1) ? 0x1 : 0x0) & 0x1)
  t951 = zext<?>(v9322)
  t952 = (extract<31:0>(v9275) & v9323)
  t953 = extract<63:56>(v9327)
  t954 = extract<55:48>(v9327)
  t955 = extract<47:40>(v9327)
  t956 = extract<39:32>(v9327)
  t957 = extract<31:24>(v9326)
  t958 = extract<23:16>(v9326)
  t959 = extract<15:8>(v9326)
  t960 = extract<63:56>(v9358)
  t961 = extract<55:48>(v9358)
  t962 = extract<47:40>(v9358)
  t963 = extract<39:32>(v9358)
  t964 = extract<31:24>(v9358)
  t965 = extract<23:16>(v9358)
  t966 = extract<15:8>(v9358)
  t967 = extract<63:56>(v9124)
  t968 = extract<55:48>(v9124)
  t969 = extract<47:40>(v9124)
  t970 = extract<39:32>(v9124)
  t971 = extract<31:24>(v9124)
  t972 = extract<23:16>(v9124)
  t973 = extract<15:8>(v9124)
  t974 = extract<31:0>(v9436)
  t975 = extract<31:0>(v9511)
  t976 = extract<31:0>(v9583)
  t977 = extract<31:0>(v9642)
  t978 = extract<63:56>(v8022)
  t979 = extract<55:48>(v8022)
  t980 = extract<47:40>(v8022)
  t981 = extract<39:32>(v8022)
  t982 = extract<31:24>(v8022)
  t983 = extract<23:16>(v8022)
  t984 = extract<15:8>(v8022)
  t985 = extract<31:0>(v9734)
  t986 = (v9780 - v9787)
  t987 = extract<31:0>(v9827)
  t988 = extract<63:56>(v9956)
  t989 = extract<55:48>(v9956)
  t990 = extract<47:40>(v9956)
  t991 = extract<39:32>(v9956)
  t992 = extract<31:24>(v9956)
  t993 = extract<23:16>(v9956)
  t994 = extract<15:8>(v9956)
  t995 = extract<31:0>(v10026)
  t996 = extract<63:56>(v10085)
  t997 = extract<55:48>(v10085)
  t998 = extract<47:40>(v10085)
  t999 = extract<39:32>(v10085)
  t1000 = extract<31:24>(v10085)
  t1001 = extract<23:16>(v10085)
  t1002 = extract<15:8>(v10085)
  t1003 = (((v10160 == 0) ? 0x1 : 0x0) & 0x5a)
  t1004 = zext<?>(v10178)
  t1005 = extract<63:56>(v10280)
  t1006 = extract<55:48>(v10280)
  t1007 = extract<47:40>(v10280)
  t1008 = extract<39:32>(v10280)
  t1009 = extract<31:24>(v10280)
  t1010 = extract<23:16>(v10280)
  t1011 = extract<15:8>(v10280)
  t1012 = (extract<31:0>(v10347) & extract<31:0>(v10345))
  t1013 = extract<31:0>(v10464)
  t1014 = (v10572 & 0x3ffffff)
  t1015 = extract<31:0>((0x10 + v10464))
  t1016 = (v10583 & 0x3ffffff)
  t1017 = extract<31:0>(v10598)
  t1018 = (v10605 & 0x3ffffff)
  t1019 = (v10586 - v10575)
  t1020 = (extract<31:0>(v10598) + zext<?>(v10618))
  t1021 = (0x3ffffff & v10624)
  t1022 = (v10650 - v10608)
  t1023 = extract<63:56>(v10689)
  t1024 = extract<55:48>(v10689)
  t1025 = extract<47:40>(v10689)
  t1026 = extract<39:32>(v10689)
  t1027 = extract<31:24>(v10689)
  t1028 = extract<23:16>(v10689)
  t1029 = extract<15:8>(v10689)
  t1030 = extract<63:56>(v10702)
  t1031 = extract<55:48>(v10702)
  t1032 = extract<47:40>(v10702)
  t1033 = extract<39:32>(v10702)
  t1034 = extract<31:24>(v10702)
  t1035 = extract<23:16>(v10702)
  t1036 = extract<15:8>(v10702)
  t1037 = extract<63:56>(v10138)
  t1038 = extract<55:48>(v10138)
  t1039 = extract<47:40>(v10138)
  t1040 = extract<39:32>(v10138)
  t1041 = extract<31:24>(v10138)
  t1042 = extract<23:16>(v10138)
  t1043 = extract<15:8>(v10138)
  t1044 = extract<63:56>(v10199)
  t1045 = extract<55:48>(v10199)
  t1046 = extract<47:40>(v10199)
  t1047 = extract<39:32>(v10199)
  t1048 = extract<31:24>(v10199)
  t1049 = extract<23:16>(v10199)
  t1050 = extract<15:8>(v10199)
  t1051 = extract<63:56>(v10737)
  t1052 = extract<55:48>(v10737)
  t1053 = extract<47:40>(v10737)
  t1054 = extract<39:32>(v10737)
  t1055 = extract<31:24>(v10737)
  t1056 = extract<23:16>(v10737)
  t1057 = extract<15:8>(v10737)
  t1058 = extract<63:56>(v10522)
  t1059 = extract<55:48>(v10522)
  t1060 = extract<47:40>(v10522)
  t1061 = extract<39:32>(v10522)
  t1062 = extract<31:24>(v10522)
  t1063 = extract<23:16>(v10522)
  t1064 = extract<15:8>(v10522)
  t1065 = extract<63:56>(v10540)
  t1066 = extract<55:48>(v10540)
  t1067 = extract<47:40>(v10540)
  t1068 = extract<39:32>(v10540)
  t1069 = extract<31:24>(v10540)
  t1070 = extract<23:16>(v10540)
  t1071 = extract<15:8>(v10540)
  t1072 = extract<63:56>(v10562)
  t1073 = extract<55:48>(v10562)
  t1074 = extract<47:40>(v10562)
  t1075 = extract<39:32>(v10562)
  t1076 = extract<31:24>(v10562)
  t1077 = extract<23:16>(v10562)
  t1078 = extract<15:8>(v10562)
  t1079 = (extract<15:0>(v10672) + zext<?>(v10681))
  t1080 = zext<?>(v10800)
  t1081 = extract<63:56>(v10934)
  t1082 = extract<55:48>(v10934)
  t1083 = extract<47:40>(v10934)
  t1084 = extract<39:32>(v10934)
  t1085 = extract<31:24>(v10934)
  t1086 = extract<23:16>(v10934)
  t1087 = extract<15:8>(v10934)
  t1088 = extract<63:56>(v11027)
  t1089 = extract<55:48>(v11027)
  t1090 = extract<47:40>(v11027)
  t1091 = extract<39:32>(v11027)
  t1092 = extract<31:24>(v11027)
  t1093 = extract<23:16>(v11027)
  t1094 = extract<15:8>(v11027)
  t1095 = extract<63:56>(v11122)
  t1096 = extract<55:48>(v11122)
  t1097 = extract<47:40>(v11122)
  t1098 = extract<39:32>(v11122)
  t1099 = extract<31:24>(v11122)
  t1100 = extract<23:16>(v11122)
  t1101 = extract<15:8>(v11122)
  t1102 = extract<63:56>(v11155)
  t1103 = extract<55:48>(v11155)
  t1104 = extract<47:40>(v11155)
  t1105 = extract<39:32>(v11155)
  t1106 = extract<31:24>(v11155)
  t1107 = extract<23:16>(v11155)
  t1108 = extract<15:8>(v11155)
  t1109 = extract<63:56>(v11392)
  t1110 = extract<55:48>(v11392)
  t1111 = extract<47:40>(v11392)
  t1112 = extract<39:32>(v11392)
  t1113 = extract<31:24>(v11392)
  t1114 = extract<23:16>(v11392)
  t1115 = extract<15:8>(v11392)
  t1116 = extract<63:56>(v11400)
  t1117 = extract<55:48>(v11400)
  t1118 = extract<47:40>(v11400)
  t1119 = extract<39:32>(v11400)
  t1120 = extract<31:24>(v11400)
  t1121 = extract<23:16>(v11400)
  t1122 = extract<15:8>(v11400)
  t1123 = extract<63:56>(v11432)
  t1124 = extract<55:48>(v11432)
  t1125 = extract<47:40>(v11432)
  t1126 = extract<39:32>(v11432)
  t1127 = extract<31:24>(v11432)
  t1128 = extract<23:16>(v11432)
  t1129 = extract<15:8>(v11432)
  t1130 = extract<63:56>(v11430)
  t1131 = extract<55:48>(v11430)
  t1132 = extract<47:40>(v11430)
  t1133 = extract<39:32>(v11430)
  t1134 = extract<31:24>(v11430)
  t1135 = extract<23:16>(v11430)
  t1136 = extract<15:8>(v11430)
  t1137 = extract<63:56>(v11514)
  t1138 = extract<55:48>(v11514)
  t1139 = extract<47:40>(v11514)
  t1140 = extract<39:32>(v11514)
  t1141 = extract<31:24>(v11514)
  t1142 = extract<23:16>(v11514)
  t1143 = extract<15:8>(v11514)
  t1144 = extract<63:56>(v11551)
  t1145 = extract<55:48>(v11551)
  t1146 = extract<47:40>(v11551)
  t1147 = extract<39:32>(v11551)
  t1148 = extract<31:24>(v11551)
  t1149 = extract<23:16>(v11551)
  t1150 = extract<15:8>(v11551)
  t1151 = extract<63:56>(v11564)
  t1152 = extract<55:48>(v11564)
  t1153 = extract<47:40>(v11564)
  t1154 = extract<39:32>(v11564)
  t1155 = extract<31:24>(v11564)
  t1156 = extract<23:16>(v11564)
  t1157 = extract<15:8>(v11564)
  t1158 = (v11769 & v11754)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417507a1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410e6852: mov rbp, rsp
    rbp = v2796;

    // 0x1410e685c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1410e6864: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1410e686d: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1410e6879: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1410e6888: mov r8, qword ptr [r12 + 0x1a8]
    r8 = v2757;

    // 0x1410e68bd: mov rdi, rsi
    rdi = v2919;

    // 0x1410e68d1: mov rsi, r8
    rsi = v2870;

    // 0x1410e68df: mov r9, r12
    r9 = v2673;

    // 0x1410e6913: lea rax, [r14 + rcx]
    rax = t1;

    // 0x1410e6917: add rax, r13
    rax = t2;

    // 0x1410e691e: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x1410e6926: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2390;

    // 0x1410e6931: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2406;

    // 0x1410e693c: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x1410e694a: mov rcx, qword ptr [r9 + 0x198]
    rcx = v2729;

    // 0x1410e6958: mov rcx, qword ptr [r9 + 0x1a0]
    rcx = v2742;

    // 0x1410e6971: mov r9, rcx
    r9 = v3098;

    // 0x1410e6974: mov r15, rcx
    r15 = v3098;

    // 0x1410e6977: xor r9, r10
    r9 = v3100;

    // 0x1410e697e: mov rdx, r9
    rdx = v3113;

    // 0x1410e698b: mov r11, r9
    r11 = v3113;

    // 0x1410e69a5: mov rbx, r15
    rbx = v3104;

    // 0x1410e69a8: xor rbx, rsi
    rbx = v3170;

    // 0x1410e69af: mov rdx, rbx
    rdx = v3181;

    // 0x1410e69b6: mov r9, rbx
    r9 = v3181;

    // 0x1410e69d1: mov r10, r11
    r10 = v3214;

    // 0x1410e69de: mov r11, r15
    r11 = v3104;

    // 0x1410e69e5: xor r11, rdi
    r11 = v3238;

    // 0x1410e69ec: mov rdx, r11
    rdx = v3260;

    // 0x1410e69f3: mov rbx, r11
    rbx = v3260;

    // 0x1410e6a42: mov r11, r15
    r11 = v3104;

    // 0x1410e6a45: xor r11, r9
    r11 = v3362;

    // 0x1410e6a4c: mov rdx, r11
    rdx = v3373;

    // 0x1410e6a53: mov rbx, r11
    rbx = v3373;

    // 0x1410e6a90: add r14, r8
    r14 = v3464;

    // 0x1410e6a9d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2870;

    // 0x1410e6ac3: mov r8, r12
    r8 = v3031;

    // 0x1410e6ac6: xor r8, rax
    r8 = t3;

    // 0x1410e6ac9: imul r8, rax
    r8 = t4;

    // 0x1410e6acd: mov rsi, r8
    rsi = v3535;

    // 0x1410e6ad0: shr rsi, 0x3c
    rsi = t5;

    // 0x1410e6adc: mov r9, r8
    r9 = v3535;

    // 0x1410e6ae1: shr r9, cl
    r9 = t6;

    // 0x1410e6ae4: mov ecx, esi
    rcx = t7;

    // 0x1410e6ae6: shr r9, cl
    r9 = t8;

    // 0x1410e6ae9: xor r9, r8
    r9 = t9;

    // 0x1410e6aec: imul r9, rax
    r9 = t10;

    // 0x1410e6af0: mov r15, r9
    r15 = v3593;

    // 0x1410e6afd: mov r9, r12
    r9 = v3031;

    // 0x1410e6b00: xor r9, rax
    r9 = t11;

    // 0x1410e6b03: imul r9, rax
    r9 = t12;

    // 0x1410e6b07: mov rsi, r9
    rsi = v3610;

    // 0x1410e6b0a: shr rsi, 0x3c
    rsi = t13;

    // 0x1410e6b0e: mov r8, r9
    r8 = v3610;

    // 0x1410e6b13: shr r8, cl
    r8 = t14;

    // 0x1410e6b16: mov ecx, esi
    rcx = t15;

    // 0x1410e6b18: shr r8, cl
    r8 = t16;

    // 0x1410e6b1b: xor r8, r9
    r8 = t17;

    // 0x1410e6b28: mov rbx, r12
    rbx = v3031;

    // 0x1410e6b2b: xor rbx, r11
    rbx = t18;

    // 0x1410e6b2e: imul rbx, r11
    rbx = t19;

    // 0x1410e6b32: mov rsi, rbx
    rsi = v3662;

    // 0x1410e6b35: shr rsi, 0x3c
    rsi = t20;

    // 0x1410e6b39: mov r9, rbx
    r9 = v3662;

    // 0x1410e6b3e: shr r9, cl
    r9 = t21;

    // 0x1410e6b41: mov ecx, esi
    rcx = t22;

    // 0x1410e6b43: shr r9, cl
    r9 = t23;

    // 0x1410e6b46: imul r8, rax
    r8 = t24;

    // 0x1410e6b4a: xor r9, rbx
    r9 = t25;

    // 0x1410e6b4d: imul r9, r11
    r9 = t26;

    // 0x1410e6b51: xor r9, r8
    r9 = t27;

    // 0x1410e6b5e: mov r11, r12
    r11 = v3031;

    // 0x1410e6b61: xor r11, rax
    r11 = t28;

    // 0x1410e6b64: imul r11, rax
    r11 = t29;

    // 0x1410e6b68: mov rsi, r11
    rsi = v3729;

    // 0x1410e6b6b: shr rsi, 0x3c
    rsi = t30;

    // 0x1410e6b6f: mov rbx, r11
    rbx = v3729;

    // 0x1410e6b74: shr rbx, cl
    rbx = t31;

    // 0x1410e6b77: mov ecx, esi
    rcx = t32;

    // 0x1410e6b79: shr rbx, cl
    rbx = t33;

    // 0x1410e6b86: xor rcx, r9
    rcx = t34;

    // 0x1410e6b89: xor rbx, r11
    rbx = t35;

    // 0x1410e6b8c: imul rbx, rax
    rbx = t36;

    // 0x1410e6b90: xor rbx, r8
    rbx = t37;

    // 0x1410e6b9d: xor rsi, rbx
    rsi = t38;

    // 0x1410e6bac: xor r15, r8
    r15 = t39;

    // 0x1410e6bc0: add rbx, r15
    rbx = t40;

    // 0x1410e6bc5: or rsi, rcx
    rsi = t41;

    // 0x1410e6bc8: sete al
    rax = t42;

    // 0x1410e6bd5: xor r12, r9
    r12 = t43;

    // 0x1410e6bd8: imul r12, r9
    r12 = t44;

    // 0x1410e6bdc: mov rsi, r12
    rsi = v3867;

    // 0x1410e6bdf: shr rsi, 0x3c
    rsi = t45;

    // 0x1410e6be3: mov r11, r12
    r11 = v3867;

    // 0x1410e6be8: shr r11, cl
    r11 = t46;

    // 0x1410e6beb: mov ecx, esi
    rcx = t47;

    // 0x1410e6bed: shr r11, cl
    r11 = t48;

    // 0x1410e6bf0: xor r11, r12
    r11 = t49;

    // 0x1410e6bf3: imul r11, r9
    r11 = t50;

    // 0x1410e6bf7: xor r11, r8
    r11 = t51;

    // 0x1410e6c0c: sete cl
    rcx = t52;

    // 0x1410e6c0f: and ecx, eax
    rcx = t53;

    // 0x1410e6c18: imul rbx, rcx
    rbx = t54;

    // 0x1410e6c26: mov r14, rdi
    r14 = v3486;

    // 0x1410e6c4e: mov r15, qword ptr [rbp - 0x10]
    r15 = v3085;

    // 0x1410e6c52: mov rdi, r15
    rdi = v3993;

    // 0x1410e6c5c: mov rsi, rdi
    rsi = v4004;

    // 0x1410e6c6c: mov r13, rdi
    r13 = v4004;

    // 0x1410e6c8a: mov rdi, r15
    rdi = v3993;

    // 0x1410e6c94: mov rsi, rdi
    rsi = v4076;

    // 0x1410e6c9b: mov r8, rdi
    r8 = v4076;

    // 0x1410e6cbf: mov r10, rax
    r10 = v4129;

    // 0x1410e6cd3: mov rdi, r15
    rdi = v3993;

    // 0x1410e6cdd: mov rsi, rdi
    rsi = v4160;

    // 0x1410e6ce4: mov r8, rdi
    r8 = v4160;

    // 0x1410e6d23: sub r14, rbx
    r14 = t55;

    // 0x1410e6d2a: mov rax, r10
    rax = v4136;

    // 0x1410e6d3d: mov r8, r15
    r8 = v3993;

    // 0x1410e6d47: mov rsi, r8
    rsi = v4287;

    // 0x1410e6d4e: mov r11, r8
    r11 = v4287;

    // 0x1410e6d89: mov r12, rcx
    r12 = v4371;

    // 0x1410e6d9a: mov rcx, r15
    rcx = v3993;

    // 0x1410e6da4: mov rsi, rcx
    rsi = v4402;

    // 0x1410e6dab: mov rdi, rcx
    rdi = v4402;

    // 0x1410e6dae: mov r8, rcx
    r8 = v4402;

    // 0x1410e6dcc: add r14, rbx
    r14 = v3952;

    // 0x1410e6dcf: mov rax, rdi
    rax = v4448;

    // 0x1410e6dd2: sub rax, r14
    rax = t56;

    // 0x1410e6ddf: add r8, rax
    r8 = t57;

    // 0x1410e6dec: mov r15, qword ptr [rbp - 0x40]
    r15 = v2831;

    // 0x1410e6df0: mov r10, r15
    r10 = v4496;

    // 0x1410e6df3: xor r10, rdi
    r10 = t58;

    // 0x1410e6df6: imul r10, rdi
    r10 = t59;

    // 0x1410e6dfa: mov rsi, r10
    rsi = v4507;

    // 0x1410e6dfd: shr rsi, 0x3c
    rsi = t60;

    // 0x1410e6e01: mov rax, r10
    rax = v4507;

    // 0x1410e6e06: shr rax, cl
    rax = t61;

    // 0x1410e6e09: mov ecx, esi
    rcx = t62;

    // 0x1410e6e0b: shr rax, cl
    rax = t63;

    // 0x1410e6e0e: xor rax, r10
    rax = t64;

    // 0x1410e6e11: imul rax, rdi
    rax = t65;

    // 0x1410e6e1f: mov r11, r15
    r11 = v4496;

    // 0x1410e6e22: mov rbx, r15
    rbx = v4496;

    // 0x1410e6e25: xor r11, r10
    r11 = t66;

    // 0x1410e6e28: imul r11, r10
    r11 = t67;

    // 0x1410e6e2c: mov rsi, r11
    rsi = v4565;

    // 0x1410e6e2f: shr rsi, 0x3c
    rsi = t68;

    // 0x1410e6e33: mov rdi, r11
    rdi = v4565;

    // 0x1410e6e38: shr rdi, cl
    rdi = t69;

    // 0x1410e6e3b: mov ecx, esi
    rcx = t70;

    // 0x1410e6e3d: shr rdi, cl
    rdi = t71;

    // 0x1410e6e40: xor rdi, r11
    rdi = t72;

    // 0x1410e6e43: imul rdi, r10
    rdi = t73;

    // 0x1410e6e47: xor rax, rdi
    rax = t74;

    // 0x1410e6e54: xor r10, rax
    r10 = t75;

    // 0x1410e6e61: mov r11, r15
    r11 = v4496;

    // 0x1410e6e64: xor r11, rax
    r11 = t76;

    // 0x1410e6e67: imul r11, rax
    r11 = t77;

    // 0x1410e6e6b: mov rsi, r11
    rsi = v4637;

    // 0x1410e6e6e: shr rsi, 0x3c
    rsi = t78;

    // 0x1410e6e72: mov r15, r11
    r15 = v4637;

    // 0x1410e6e77: shr r15, cl
    r15 = t79;

    // 0x1410e6e7a: mov ecx, esi
    rcx = t80;

    // 0x1410e6e7c: shr r15, cl
    r15 = t81;

    // 0x1410e6e7f: xor r15, r11
    r15 = t82;

    // 0x1410e6e82: imul r15, rax
    r15 = t83;

    // 0x1410e6e86: xor r15, rdi
    r15 = t84;

    // 0x1410e6e93: xor rax, r15
    rax = t85;

    // 0x1410e6e9a: or rax, r10
    rax = t86;

    // 0x1410e6ea4: sete al
    rax = t87;

    // 0x1410e6ea7: and al, r9b
    rax = t88;

    // 0x1410e6eb4: mov r10, rbx
    r10 = v4556;

    // 0x1410e6eb7: xor r10, r9
    r10 = t89;

    // 0x1410e6eba: imul r10, r9
    r10 = t90;

    // 0x1410e6ebe: mov rsi, r10
    rsi = v4740;

    // 0x1410e6ec1: shr rsi, 0x3c
    rsi = t91;

    // 0x1410e6ec5: mov r11, r10
    r11 = v4740;

    // 0x1410e6eca: shr r11, cl
    r11 = t92;

    // 0x1410e6ecd: mov ecx, esi
    rcx = t93;

    // 0x1410e6ecf: shr r11, cl
    r11 = t94;

    // 0x1410e6ed2: xor r11, r10
    r11 = t95;

    // 0x1410e6ed5: imul r11, r9
    r11 = t96;

    // 0x1410e6ed9: xor r11, rdi
    r11 = t97;

    // 0x1410e6ee6: xor rcx, r11
    rcx = t98;

    // 0x1410e6ef5: sete cl
    rcx = t99;

    // 0x1410e6efd: mov r11, rcx
    r11 = v4818;

    // 0x1410e6f11: mov r9, rbx
    r9 = v4556;

    // 0x1410e6f14: xor r9, rax
    r9 = t100;

    // 0x1410e6f17: imul r9, rax
    r9 = t101;

    // 0x1410e6f1b: mov rsi, r9
    rsi = v4849;

    // 0x1410e6f1e: shr rsi, 0x3c
    rsi = t102;

    // 0x1410e6f22: mov r15, r9
    r15 = v4849;

    // 0x1410e6f27: shr r15, cl
    r15 = t103;

    // 0x1410e6f2a: mov ecx, esi
    rcx = t104;

    // 0x1410e6f2c: shr r15, cl
    r15 = t105;

    // 0x1410e6f2f: xor r15, r9
    r15 = t106;

    // 0x1410e6f32: imul r15, rax
    r15 = t107;

    // 0x1410e6f36: xor r15, rdi
    r15 = t108;

    // 0x1410e6f39: add r8, r14
    r8 = v4466;

    // 0x1410e6f46: add rax, r15
    rax = t109;

    // 0x1410e6f49: mov r10, rax
    r10 = v4911;

    // 0x1410e6f6c: mov rdi, rcx
    rdi = v4934;

    // 0x1410e6f6f: mov r9, rcx
    r9 = v4934;

    // 0x1410e6f72: xor rdi, rax
    rdi = v4938;

    // 0x1410e6f79: mov rdx, rdi
    rdx = v4951;

    // 0x1410e6f80: mov rsi, rdi
    rsi = v4951;

    // 0x1410e6f83: mov bl, byte ptr [rbp - 1]
    rbx = t110;

    // 0x1410e6f86: mov ecx, ebx
    rcx = t111;

    // 0x1410e6fa1: mov rdi, r9
    rdi = v4942;

    // 0x1410e6fa4: xor rdi, rax
    rdi = v4998;

    // 0x1410e6fab: mov rdx, rdi
    rdx = v5009;

    // 0x1410e6fb2: mov r14, rdi
    r14 = v5009;

    // 0x1410e6fb5: mov ecx, ebx
    rcx = t112;

    // 0x1410e6fe0: mov rdi, r9
    rdi = v4942;

    // 0x1410e6fe3: mov r12, r9
    r12 = v4942;

    // 0x1410e6fe6: xor rdi, rsi
    rdi = v5070;

    // 0x1410e6fed: mov rdx, rdi
    rdx = v5083;

    // 0x1410e6ff4: mov r9, rdi
    r9 = v5083;

    // 0x1410e6ff7: mov ecx, ebx
    rcx = t113;

    // 0x1410e7018: mov rsi, r10
    rsi = v4919;

    // 0x1410e701b: sub rsi, r8
    rsi = t114;

    // 0x1410e7022: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2870;

    // 0x1410e7026: mov r9, qword ptr [rbp - 0x50]
    r9 = v2919;

    // 0x1410e702d: lea rdi, [r8 + rsi]
    rdi = v4901;

    // 0x1410e703f: sub r15, rdi
    r15 = t115;

    // 0x1410e705d: mov r10, r12
    r10 = v5074;

    // 0x1410e7064: xor r10, rdi
    r10 = v5218;

    // 0x1410e706b: mov rdx, r10
    rdx = v5240;

    // 0x1410e7072: mov r13, r10
    r13 = v5240;

    // 0x1410e7075: mov ecx, ebx
    rcx = t116;

    // 0x1410e7086: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3505;

    // 0x1410e708a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3799;

    // 0x1410e70b4: mov r11, rdx
    r11 = v5333;

    // 0x1410e70c1: mov r10, r12
    r10 = v5074;

    // 0x1410e70c4: xor r10, rdi
    r10 = v5337;

    // 0x1410e70cb: mov rdx, r10
    rdx = v5348;

    // 0x1410e70d2: mov r12, r10
    r12 = v5348;

    // 0x1410e70d5: mov ecx, ebx
    rcx = t117;

    // 0x1410e70ef: sub r12, r8
    r12 = t118;

    // 0x1410e70f2: sub r12, rsi
    r12 = v5409;

    // 0x1410e70f5: sub r12, r15
    r12 = v5417;

    // 0x1410e7102: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3104;

    // 0x1410e7106: xor rdi, rax
    rdi = v5433;

    // 0x1410e710d: mov rdx, rdi
    rdx = v5444;

    // 0x1410e7114: mov r14, rdi
    r14 = v5444;

    // 0x1410e7117: mov ecx, ebx
    rcx = t119;

    // 0x1410e711e: shr r14, cl
    r14 = v5462;

    // 0x1410e712b: add rcx, r12
    rcx = t120;

    // 0x1410e712e: mov r10, qword ptr [rbp - 0x28]
    r10 = v3438;

    // 0x1410e7143: mov rax, r14
    rax = v5508;

    // 0x1410e7146: sub rax, r8
    rax = t121;

    // 0x1410e7149: sub rax, rsi
    rax = v5517;

    // 0x1410e7154: sub rax, r15
    rax = v5525;

    // 0x1410e7157: sub rax, rcx
    rax = v5548;

    // 0x1410e7164: add rdx, rax
    rdx = t122;

    // 0x1410e7167: mov rax, qword ptr [rbp - 0x10]
    rax = v5169;

    // 0x1410e716b: add rax, qword ptr [rbp - 0x78]
    rax = t123;

    // 0x1410e716f: add rax, r15
    rax = v5576;

    // 0x1410e7172: add rax, rcx
    rax = v5584;

    // 0x1410e7179: mov r8, r10
    r8 = v5490;

    // 0x1410e7180: add rax, rdx
    rax = v5592;

    // 0x1410e7183: mov r10, rax
    r10 = v5617;

    // 0x1410e7190: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2870;

    // 0x1410e7197: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2831;

    // 0x1410e719b: sub rcx, rdx
    rcx = t124;

    // 0x1410e71a8: add rax, rcx
    rax = t125;

    // 0x1410e71b5: or rdi, qword ptr [rbp - 0xe8]
    rdi = v2889;

    // 0x1410e71c9: mov rdx, r11
    rdx = v5384;

    // 0x1410e71cc: or rdx, r8
    rdx = v5604;

    // 0x1410e71cf: or rdi, rdx
    rdi = v5671;

    // 0x1410e71d2: imul rax, rdi
    rax = v5650;

    // 0x1410e71d6: add rbx, rax
    rbx = t126;

    // 0x1410e71e3: lea r15, [r9 + r10]
    r15 = t127;

    // 0x1410e71e7: add r15, 0x35d9d
    r15 = t128;

    // 0x1410e71ee: add r10, r9
    r10 = t129;

    // 0x1410e71f5: or rdx, qword ptr [rbp - 0x30]
    rdx = v5192;

    // 0x1410e71f9: mov rax, qword ptr [rbp - 0x90]
    rax = v4794;

    // 0x1410e7200: or rax, qword ptr [rbp - 0x98]
    rax = t130;

    // 0x1410e7207: setne al
    rax = t131;

    // 0x1410e720e: or al, r8b
    rax = t132;

    // 0x1410e7211: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4233;

    // 0x1410e7218: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3934;

    // 0x1410e721f: or r10d, r11d
    r10 = t53;

    // 0x1410e7222: or r10d, dword ptr [rbp - 0x38]
    r10 = t53;

    // 0x1410e7226: movzx esi, al
    rsi = t133;

    // 0x1410e7229: and esi, r10d
    rsi = t134;

    // 0x1410e722c: or rsi, rdx
    rsi = v5799;

    // 0x1410e7239: imul rax, rsi
    rax = t135;

    // 0x1410e7247: add r10, rax
    r10 = t136;

    // 0x1410e724a: imul r10, qword ptr [rbp - 0x58]
    r10 = t137;

    // 0x1410e7259: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3072;

    // 0x1410e7272: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4347;

    // 0x1410e7280: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3046;

    // 0x1410e7284: add rcx, rax
    rcx = v5843;

    // 0x1410e728e: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x1410e72a6: setne bl
    rbx = t138;

    // 0x1410e72a9: or bl, r8b
    rbx = t138;

    // 0x1410e72b0: mov r8, qword ptr [rbp - 0x88]
    r8 = v4818;

    // 0x1410e72b7: or r10, r8
    r10 = v5917;

    // 0x1410e72ba: imul r10, rcx
    r10 = v5858;

    // 0x1410e72be: add rax, qword ptr [rbp - 0x80]
    rax = v5843;

    // 0x1410e72cc: add rax, r13
    rax = v5940;

    // 0x1410e72e1: imul rax, rsi
    rax = t139;

    // 0x1410e72ef: add rdx, rax
    rdx = t140;

    // 0x1410e72f2: imul rdx, qword ptr [rbp - 0x108]
    rdx = t141;

    // 0x1410e7302: mov rax, qword ptr [rbp - 0x100]
    rax = v3059;

    // 0x1410e7309: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3104;

    // 0x1410e730d: sub rax, rdx
    rax = v6010;

    // 0x1410e7310: imul rax, rdi
    rax = v6014;

    // 0x1410e7314: add rax, rdx
    rax = v6022;

    // 0x1410e7329: imul rax, r11
    rax = t142;

    // 0x1410e7337: add rcx, rax
    rcx = t143;

    // 0x1410e733a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4371;

    // 0x1410e7342: sub rax, rcx
    rax = v6047;

    // 0x1410e7345: mov rdx, rax
    rdx = v6067;

    // 0x1410e734c: sub rax, rdx
    rax = v6067;

    // 0x1410e7359: add rsi, rax
    rsi = t144;

    // 0x1410e7366: imul rax, r11
    rax = t145;

    // 0x1410e736a: mov rdi, r11
    rdi = v5778;

    // 0x1410e736d: add rcx, rax
    rcx = v6101;

    // 0x1410e7370: add rcx, rdx
    rcx = v6107;

    // 0x1410e737d: add rax, rcx
    rax = t146;

    // 0x1410e7380: mov r11, qword ptr [rbp - 0x28]
    r11 = v5490;

    // 0x1410e7388: add rax, rsi
    rax = v6125;

    // 0x1410e739d: imul rax, rdi
    rax = t147;

    // 0x1410e73ab: add rcx, rax
    rcx = t148;

    // 0x1410e73b2: sub rax, rcx
    rax = v6160;

    // 0x1410e73b5: mov rdx, rax
    rdx = v6178;

    // 0x1410e73bc: sub rax, rdx
    rax = v6178;

    // 0x1410e73c9: add rsi, rax
    rsi = t149;

    // 0x1410e73d6: imul rax, rdi
    rax = t150;

    // 0x1410e73da: add rcx, rax
    rcx = v6212;

    // 0x1410e73dd: add rcx, rdx
    rcx = v6216;

    // 0x1410e73ea: add rax, rcx
    rax = t151;

    // 0x1410e73f1: add rax, rsi
    rax = v6234;

    // 0x1410e7406: mov r10, qword ptr [rbp - 0x78]
    r10 = v2818;

    // 0x1410e740d: add rax, qword ptr [rbp - 0xe0]
    rax = t152;

    // 0x1410e7414: imul rax, rdi
    rax = t153;

    // 0x1410e7418: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4448;

    // 0x1410e7422: sub rcx, rax
    rcx = t154;

    // 0x1410e7425: mov rdx, rcx
    rdx = v6299;

    // 0x1410e7432: add rcx, rdx
    rcx = t155;

    // 0x1410e7439: add rcx, rax
    rcx = v6285;

    // 0x1410e743c: mov rax, rcx
    rax = v6323;

    // 0x1410e743f: neg rax
    rax = t156;

    // 0x1410e7442: mov rdx, rax
    rdx = v6333;

    // 0x1410e7449: sub rax, rdx
    rax = v6333;

    // 0x1410e7456: add rsi, rax
    rsi = t157;

    // 0x1410e7459: add rdx, rcx
    rdx = v6323;

    // 0x1410e7466: add rax, rdx
    rax = t158;

    // 0x1410e746d: add rax, rsi
    rax = v6375;

    // 0x1410e7478: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4911;

    // 0x1410e7483: sub r14, rcx
    r14 = v5508;

    // 0x1410e7493: add rcx, r10
    rcx = v6267;

    // 0x1410e7496: mov rdx, rcx
    rdx = v6430;

    // 0x1410e74aa: add rcx, rax
    rcx = v6442;

    // 0x1410e74bf: imul rdx, rdi
    rdx = t159;

    // 0x1410e74cd: imul rsi, rdi
    rsi = t160;

    // 0x1410e74db: add rcx, rsi
    rcx = t161;

    // 0x1410e74e3: sub rsi, rcx
    rsi = v6481;

    // 0x1410e74e6: add r9, rsi
    r9 = t162;

    // 0x1410e74ed: sub rsi, r9
    rsi = v6499;

    // 0x1410e74f0: mov rax, r8
    rax = v5919;

    // 0x1410e74f7: sub rsi, rax
    rsi = v6519;

    // 0x1410e74fa: mov rdi, rax
    rdi = v6529;

    // 0x1410e7507: add rax, rsi
    rax = t163;

    // 0x1410e750f: sub rsi, rax
    rsi = v6533;

    // 0x1410e751c: add r8, rsi
    r8 = t164;

    // 0x1410e7524: sub rsi, r8
    rsi = v6557;

    // 0x1410e7531: add r10, rsi
    r10 = t165;

    // 0x1410e7538: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3033;

    // 0x1410e753c: mov r11, qword ptr [rbp - 0x10]
    r11 = v5728;

    // 0x1410e7540: add rsi, r11
    rsi = t166;

    // 0x1410e7543: add rsi, 0x35d9d
    rsi = t167;

    // 0x1410e754a: add rcx, rdx
    rcx = v6475;

    // 0x1410e754d: add rcx, r9
    rcx = v6621;

    // 0x1410e7550: add rcx, rdi
    rcx = v6629;

    // 0x1410e7553: add rcx, rax
    rcx = v6637;

    // 0x1410e7556: add rcx, r8
    rcx = v6645;

    // 0x1410e7559: add rcx, r10
    rcx = v6653;

    // 0x1410e7566: add rax, rcx
    rax = t168;

    // 0x1410e7569: add rax, rsi
    rax = t169;

    // 0x1410e7573: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v6700;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v5995;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v6454;

    // 0x1418a23a5: mov rax, rcx
    rax = v6722;

    // 0x1418a23a8: and rax, r10
    rax = t170;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t171;

    // 0x1418a23af: and rdx, r10
    rdx = t172;

    // 0x1418a23b2: mov r13, rcx
    r13 = v6722;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t173;

    // 0x1418a23bc: mov esi, r13d
    rsi = t174;

    // 0x1418a23bf: adc esi, 0
    rsi = t175;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t176;

    // 0x1418a23c6: or rsi, rdx
    rsi = t177;

    // 0x1418a23d6: seta dl
    rdx = t178;

    // 0x1418a240c: mov rdx, r9
    rdx = v6857;

    // 0x1418a240f: sub rdx, rsi
    rdx = t179;

    // 0x1418a2433: imul rdx, rdi
    rdx = t180;

    // 0x1418a243e: mov r11, rdx
    r11 = v6903;

    // 0x1418a2441: shr r11, 0x25
    r11 = t181;

    // 0x1418a2445: add rdx, 0x14
    rdx = t182;

    // 0x1418a2449: and rdx, r10
    rdx = t183;

    // 0x1418a2450: adc r11d, 0
    r11 = t184;

    // 0x1418a2454: shl r11, 0x25
    r11 = t185;

    // 0x1418a2458: or r11, rdx
    r11 = t186;

    // 0x1418a245b: mov rdx, r9
    rdx = v6857;

    // 0x1418a245e: sub rdx, r11
    rdx = t187;

    // 0x1418a2469: add rcx, 0x38
    rcx = t188;

    // 0x1418a246d: and rcx, r10
    rcx = t189;

    // 0x1418a2474: adc r13d, 0
    r13 = t190;

    // 0x1418a2478: shl r13, 0x25
    r13 = t191;

    // 0x1418a247c: or r13, rcx
    r13 = t192;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v6857;

    // 0x1418a249a: mov rdx, rcx
    rdx = v7057;

    // 0x1418a24b4: add r14, r8
    r14 = v7089;

    // 0x1418a24e9: add r8, rdx
    r8 = v7147;

    // 0x1418a24f3: mov rcx, r9
    rcx = v6857;

    // 0x1418a24f6: sub rcx, r13
    rcx = t193;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v5829;

    // 0x1418a251a: imul r8, rcx
    r8 = t194;

    // 0x1418a2525: mov rdx, r8
    rdx = v7225;

    // 0x1418a2528: shr rdx, 0x25
    rdx = t195;

    // 0x1418a252c: lea rcx, [r8 + 8]
    rcx = t196;

    // 0x1418a2530: and rcx, r10
    rcx = t197;

    // 0x1418a2537: adc edx, 0
    rdx = t198;

    // 0x1418a253a: shl rdx, 0x25
    rdx = t199;

    // 0x1418a253e: or rdx, rcx
    rdx = t200;

    // 0x1418a2548: sub r9, rdx
    r9 = t201;

    // 0x1418a2574: mov rdi, rax
    rdi = v7345;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v6387;

    // 0x1418a258d: mov r12, r14
    r12 = v7355;

    // 0x1418a2590: xor r12, r10
    r12 = t202;

    // 0x1418a2593: imul r12, r10
    r12 = t203;

    // 0x1418a2597: mov rdx, r12
    rdx = v7379;

    // 0x1418a259a: shr rdx, 0x3c
    rdx = t204;

    // 0x1418a25a5: mov r15, r12
    r15 = v7379;

    // 0x1418a25aa: shr r15, cl
    r15 = t205;

    // 0x1418a25ad: mov ecx, edx
    rcx = t206;

    // 0x1418a25af: shr r15, cl
    r15 = t207;

    // 0x1418a25c6: mov rdx, r14
    rdx = v7355;

    // 0x1418a25c9: xor rdx, r9
    rdx = t208;

    // 0x1418a25cc: imul rdx, r9
    rdx = t209;

    // 0x1418a25d0: mov r8, rdx
    r8 = v7460;

    // 0x1418a25d3: shr r8, 0x3c
    r8 = t210;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v7460;

    // 0x1418a25dc: shr rdi, cl
    rdi = t211;

    // 0x1418a25df: mov ecx, r8d
    rcx = t212;

    // 0x1418a25e2: shr rdi, cl
    rdi = t213;

    // 0x1418a25e5: xor r15, r12
    r15 = t214;

    // 0x1418a25e8: imul r15, r10
    r15 = t215;

    // 0x1418a25ec: xor rdi, rdx
    rdi = t216;

    // 0x1418a25ef: imul rdi, r9
    rdi = t217;

    // 0x1418a25fd: mov r8, r14
    r8 = v7355;

    // 0x1418a2600: xor r8, r10
    r8 = t218;

    // 0x1418a2603: imul r8, r10
    r8 = t219;

    // 0x1418a2607: mov rdx, r8
    rdx = v7527;

    // 0x1418a260a: shr rdx, 0x3c
    rdx = t220;

    // 0x1418a260e: mov r9, r8
    r9 = v7527;

    // 0x1418a2613: shr r9, cl
    r9 = t221;

    // 0x1418a2616: mov ecx, edx
    rcx = t222;

    // 0x1418a2618: shr r9, cl
    r9 = t223;

    // 0x1418a261b: xor r9, r8
    r9 = t224;

    // 0x1418a261e: imul r9, r10
    r9 = t225;

    // 0x1418a2622: xor rdi, r15
    rdi = t226;

    // 0x1418a2636: add rcx, rdi
    rcx = t227;

    // 0x1418a263d: xor r9, r15
    r9 = t228;

    // 0x1418a264c: xor r12, r9
    r12 = t229;

    // 0x1418a264f: setne cl
    rcx = t230;

    // 0x1418a2663: mov rdx, r14
    rdx = v7355;

    // 0x1418a2666: xor rdx, rdi
    rdx = t231;

    // 0x1418a2669: imul rdx, rdi
    rdx = t232;

    // 0x1418a266d: mov r8, rdx
    r8 = v7658;

    // 0x1418a2670: shr r8, 0x3c
    r8 = t233;

    // 0x1418a2674: mov r9, rdx
    r9 = v7658;

    // 0x1418a2679: shr r9, cl
    r9 = t234;

    // 0x1418a267c: mov ecx, r8d
    rcx = t235;

    // 0x1418a267f: shr r9, cl
    r9 = t236;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5873;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v5720;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v5708;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v2051;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v5960;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v6026;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v6139;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v6246;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6869;

    // 0x1418a26dd: xor r9, rdx
    r9 = t237;

    // 0x1418a26e0: imul r9, rdi
    r9 = t238;

    // 0x1418a26e4: xor r9, r15
    r9 = t239;

    // 0x1418a26f3: xor rsi, r9
    rsi = t240;

    // 0x1418a26f6: setne cl
    rcx = t241;

    // 0x1418a2700: or rsi, r12
    rsi = t242;

    // 0x1418a270d: xor r14, rdi
    r14 = t243;

    // 0x1418a2710: imul r14, rdi
    r14 = t244;

    // 0x1418a2714: mov rdx, r14
    rdx = v7859;

    // 0x1418a2717: shr rdx, 0x3c
    rdx = t245;

    // 0x1418a271b: mov r8, r14
    r8 = v7859;

    // 0x1418a2720: shr r8, cl
    r8 = t246;

    // 0x1418a2723: mov ecx, edx
    rcx = t247;

    // 0x1418a2725: shr r8, cl
    r8 = t248;

    // 0x1418a2728: xor r8, r14
    r8 = t249;

    // 0x1418a272b: imul r8, rdi
    r8 = t250;

    // 0x1418a272f: xor r8, r15
    r8 = t251;

    // 0x1418a273e: xor rcx, r8
    rcx = t252;

    // 0x1418a2741: setne dl
    rdx = t253;

    // 0x1418a274d: or rcx, rsi
    rcx = t254;

    // 0x1418a2750: sete bl
    rbx = t255;

    // 0x1418a275d: mov rsi, r10
    rsi = v7785;

    // 0x1418a2760: mov r15, r10
    r15 = v7785;

    // 0x1418a2763: xor r15, r14
    r15 = t256;

    // 0x1418a2766: imul r15, r14
    r15 = t257;

    // 0x1418a276a: mov rdx, r15
    rdx = v7969;

    // 0x1418a276d: shr rdx, 0x3c
    rdx = t258;

    // 0x1418a2771: mov r10, r15
    r10 = v7969;

    // 0x1418a2776: shr r10, cl
    r10 = t259;

    // 0x1418a2779: mov ecx, edx
    rcx = t260;

    // 0x1418a277b: shr r10, cl
    r10 = t261;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6983;

    // 0x1418a2797: mov r8, rsi
    r8 = v7958;

    // 0x1418a279a: mov r12, rsi
    r12 = v7958;

    // 0x1418a279d: xor r8, rdi
    r8 = t262;

    // 0x1418a27a0: imul r8, rdi
    r8 = t263;

    // 0x1418a27a4: mov rdx, r8
    rdx = v8031;

    // 0x1418a27a7: shr rdx, 0x3c
    rdx = t264;

    // 0x1418a27ab: mov rsi, r8
    rsi = v8031;

    // 0x1418a27b0: shr rsi, cl
    rsi = t265;

    // 0x1418a27b3: mov ecx, edx
    rcx = t266;

    // 0x1418a27b5: shr rsi, cl
    rsi = t267;

    // 0x1418a27b8: xor r10, r15
    r10 = t268;

    // 0x1418a27bb: imul r10, r14
    r10 = t269;

    // 0x1418a27bf: xor rsi, r8
    rsi = t270;

    // 0x1418a27c2: imul rsi, rdi
    rsi = t271;

    // 0x1418a27c6: xor r10, rsi
    r10 = t272;

    // 0x1418a27d3: mov r8, r12
    r8 = v8022;

    // 0x1418a27d6: xor r8, rdi
    r8 = t273;

    // 0x1418a27d9: imul r8, rdi
    r8 = t274;

    // 0x1418a27dd: mov rdx, r8
    rdx = v8105;

    // 0x1418a27e0: shr rdx, 0x3c
    rdx = t275;

    // 0x1418a27e4: mov r9, r8
    r9 = v8105;

    // 0x1418a27e9: shr r9, cl
    r9 = t276;

    // 0x1418a27ec: mov ecx, edx
    rcx = t277;

    // 0x1418a27ee: shr r9, cl
    r9 = t278;

    // 0x1418a27fb: xor rcx, r10
    rcx = t279;

    // 0x1418a27fe: mov r14, rcx
    r14 = v8141;

    // 0x1418a2808: xor r9, r8
    r9 = t280;

    // 0x1418a280b: imul r9, rdi
    r9 = t281;

    // 0x1418a280f: xor r9, rsi
    r9 = t282;

    // 0x1418a281e: xor r10, r9
    r10 = t283;

    // 0x1418a2821: sete cl
    rcx = t284;

    // 0x1418a2835: mov r8, r12
    r8 = v8022;

    // 0x1418a2838: xor r8, rdi
    r8 = t285;

    // 0x1418a283b: imul r8, rdi
    r8 = t286;

    // 0x1418a283f: mov rdx, r8
    rdx = v8219;

    // 0x1418a2842: shr rdx, 0x3c
    rdx = t287;

    // 0x1418a2846: mov r9, r8
    r9 = v8219;

    // 0x1418a284b: shr r9, cl
    r9 = t288;

    // 0x1418a284e: mov ecx, edx
    rcx = t289;

    // 0x1418a2850: shr r9, cl
    r9 = t290;

    // 0x1418a2853: xor r9, r8
    r9 = t291;

    // 0x1418a2856: imul r9, rdi
    r9 = t292;

    // 0x1418a285a: xor r9, rsi
    r9 = t293;

    // 0x1418a2867: xor rcx, r9
    rcx = t294;

    // 0x1418a2871: or r10, r14
    r10 = t295;

    // 0x1418a2876: or r10, rcx
    r10 = t296;

    // 0x1418a2879: setne al
    rax = t297;

    // 0x1418a287c: and ebx, eax
    rbx = t298;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v7592;

    // 0x1418a2889: imul r14, rbx
    r14 = t299;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v6737;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v7195;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v7746;

    // 0x1418a28b9: mov r8, r10
    r8 = v8375;

    // 0x1418a28bc: xor r8, rsi
    r8 = v8373;

    // 0x1418a28c3: mov rdx, r8
    rdx = v8386;

    // 0x1418a28d1: mov rdi, r8
    rdi = v8386;

    // 0x1418a28ef: mov r9, r10
    r9 = v8375;

    // 0x1418a28f2: xor r9, r8
    r9 = v8447;

    // 0x1418a28f9: mov rdx, r9
    rdx = v8458;

    // 0x1418a2900: mov rsi, r9
    rsi = v8458;

    // 0x1418a292e: mov r8, r10
    r8 = v8375;

    // 0x1418a2931: mov r11, r10
    r11 = v8375;

    // 0x1418a2934: xor r8, rdi
    r8 = v8518;

    // 0x1418a293b: mov rdx, r8
    rdx = v8531;

    // 0x1418a2942: mov r10, r8
    r10 = v8531;

    // 0x1418a297c: mov r13, r14
    r13 = v8335;

    // 0x1418a297f: sub rdi, r14
    rdi = t300;

    // 0x1418a2982: imul rdi, rdx
    rdi = v8617;

    // 0x1418a2997: mov r10, r11
    r10 = v8522;

    // 0x1418a299a: mov r14, r11
    r14 = v8522;

    // 0x1418a299d: xor r10, r9
    r10 = v8638;

    // 0x1418a29a4: mov rdx, r10
    rdx = v8651;

    // 0x1418a29ab: mov r11, r10
    r11 = v8651;

    // 0x1418a29d7: mov r10, rdx
    r10 = v8726;

    // 0x1418a29e7: mov r9, r14
    r9 = v8642;

    // 0x1418a29ea: xor r9, r8
    r9 = v8732;

    // 0x1418a29f1: mov rdx, r9
    rdx = v8743;

    // 0x1418a29f8: mov r11, r9
    r11 = v8743;

    // 0x1418a2a1d: add rdi, r13
    rdi = t301;

    // 0x1418a2a20: mov rax, r11
    rax = v8805;

    // 0x1418a2a23: sub rax, rdi
    rax = t302;

    // 0x1418a2a30: add rcx, rax
    rcx = t303;

    // 0x1418a2a37: mov r10, rcx
    r10 = v8851;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v7720;

    // 0x1418a2a48: mov r9, r14
    r9 = v8859;

    // 0x1418a2a4b: xor r9, r8
    r9 = t304;

    // 0x1418a2a4e: imul r9, r8
    r9 = t305;

    // 0x1418a2a52: mov rdx, r9
    rdx = v8870;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t306;

    // 0x1418a2a60: mov rsi, r9
    rsi = v8870;

    // 0x1418a2a65: shr rsi, cl
    rsi = t307;

    // 0x1418a2a68: mov ecx, edx
    rcx = t308;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t309;

    // 0x1418a2a6d: add r10, rdi
    r10 = v8823;

    // 0x1418a2a70: mov r11, r10
    r11 = v8921;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v8859;

    // 0x1418a2a80: xor rbx, r10
    rbx = t310;

    // 0x1418a2a83: imul rbx, r10
    rbx = t311;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v8942;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t312;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v8942;

    // 0x1418a2a93: shr rdi, cl
    rdi = t313;

    // 0x1418a2a96: mov ecx, edx
    rcx = t314;

    // 0x1418a2a98: shr rdi, cl
    rdi = t315;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t316;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t317;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t318;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t319;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t320;

    // 0x1418a2ab6: mov r9, r14
    r9 = v8859;

    // 0x1418a2ab9: xor r9, r8
    r9 = t321;

    // 0x1418a2abc: imul r9, r8
    r9 = t322;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v9016;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t323;

    // 0x1418a2ac7: mov r10, r9
    r10 = v9016;

    // 0x1418a2acc: shr r10, cl
    r10 = t324;

    // 0x1418a2acf: mov ecx, edx
    rcx = t325;

    // 0x1418a2ad1: shr r10, cl
    r10 = t326;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t327;

    // 0x1418a2ae1: xor r10, r9
    r10 = t328;

    // 0x1418a2ae4: imul r10, r8
    r10 = t329;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t330;

    // 0x1418a2af5: xor rdx, r10
    rdx = t331;

    // 0x1418a2af8: mov r8, rdx
    r8 = v9079;

    // 0x1418a2afb: mov rsi, r15
    rsi = v8348;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t332;

    // 0x1418a2b19: sub rsi, r11
    rsi = t333;

    // 0x1418a2b1c: mov r15, r11
    r15 = v8929;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v9116;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v9139;

    // 0x1418a2b31: or r8, rcx
    r8 = t334;

    // 0x1418a2b3b: sete bl
    rbx = t335;

    // 0x1418a2b48: mov r8, r14
    r8 = v8859;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t336;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t337;

    // 0x1418a2b52: mov rdx, r8
    rdx = v9187;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t338;

    // 0x1418a2b59: mov r9, r8
    r9 = v9187;

    // 0x1418a2b5e: shr r9, cl
    r9 = t339;

    // 0x1418a2b61: mov ecx, edx
    rcx = t340;

    // 0x1418a2b63: shr r9, cl
    r9 = t341;

    // 0x1418a2b66: xor r9, r8
    r9 = t342;

    // 0x1418a2b69: imul r9, rsi
    r9 = t343;

    // 0x1418a2b6d: and bl, r10b
    rbx = t344;

    // 0x1418a2b70: xor r9, rdi
    r9 = t345;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t346;

    // 0x1418a2b89: sete cl
    rcx = t347;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v9273;

    // 0x1418a2b99: mov r8, r14
    r8 = v8859;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t348;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t349;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v9288;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t350;

    // 0x1418a2baa: mov r11, r8
    r11 = v9288;

    // 0x1418a2baf: shr r11, cl
    r11 = t351;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t352;

    // 0x1418a2bb4: shr r11, cl
    r11 = t353;

    // 0x1418a2bb7: movzx eax, bl
    rax = t354;

    // 0x1418a2bba: and r9d, eax
    r9 = t355;

    // 0x1418a2bbd: mov r10, r9
    r10 = v9327;

    // 0x1418a2bc4: xor r11, r8
    r11 = t356;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t357;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t358;

    // 0x1418a2bd5: mov rax, r11
    rax = v9358;

    // 0x1418a2bd8: sub rax, r15
    rax = t359;

    // 0x1418a2bdb: mov r14, r15
    r14 = v9124;

    // 0x1418a2be2: sub rax, r13
    rax = t360;

    // 0x1418a2bef: add r13, rax
    r13 = t361;

    // 0x1418a2bfc: mov r11, r12
    r11 = v8022;

    // 0x1418a2bff: mov r8, r12
    r8 = v8022;

    // 0x1418a2c02: xor r8, rdi
    r8 = t362;

    // 0x1418a2c05: imul r8, rdi
    r8 = t363;

    // 0x1418a2c09: mov rdx, r8
    rdx = v9430;

    // 0x1418a2c0c: shr rdx, 0x3c
    rdx = t364;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v6737;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v9430;

    // 0x1418a2c20: shr rsi, cl
    rsi = t365;

    // 0x1418a2c23: mov ecx, edx
    rcx = t366;

    // 0x1418a2c25: shr rsi, cl
    rsi = t367;

    // 0x1418a2c28: xor rsi, r8
    rsi = t368;

    // 0x1418a2c2b: imul rsi, rdi
    rsi = t369;

    // 0x1418a2c39: mov r8, r12
    r8 = v8022;

    // 0x1418a2c3c: xor r8, rdi
    r8 = t370;

    // 0x1418a2c3f: imul r8, rdi
    r8 = t371;

    // 0x1418a2c43: mov rdx, r8
    rdx = v9505;

    // 0x1418a2c46: shr rdx, 0x3c
    rdx = t372;

    // 0x1418a2c4a: mov r9, r8
    r9 = v9505;

    // 0x1418a2c4f: shr r9, cl
    r9 = t373;

    // 0x1418a2c52: mov ecx, edx
    rcx = t374;

    // 0x1418a2c54: shr r9, cl
    r9 = t375;

    // 0x1418a2c57: xor r9, r8
    r9 = t376;

    // 0x1418a2c5a: imul r9, rdi
    r9 = t377;

    // 0x1418a2c5e: xor rsi, r9
    rsi = t378;

    // 0x1418a2c6b: xor r8, rsi
    r8 = t379;

    // 0x1418a2c78: mov rdi, r12
    rdi = v8022;

    // 0x1418a2c7b: xor rdi, rsi
    rdi = t380;

    // 0x1418a2c7e: imul rdi, rsi
    rdi = t381;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v9577;

    // 0x1418a2c85: shr rdx, 0x3c
    rdx = t382;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v9577;

    // 0x1418a2c8e: shr rbx, cl
    rbx = t383;

    // 0x1418a2c91: mov ecx, edx
    rcx = t384;

    // 0x1418a2c93: shr rbx, cl
    rbx = t385;

    // 0x1418a2c96: xor rbx, rdi
    rbx = t386;

    // 0x1418a2c99: imul rbx, rsi
    rbx = t387;

    // 0x1418a2c9d: xor rbx, r9
    rbx = t388;

    // 0x1418a2caa: xor rcx, rbx
    rcx = t389;

    // 0x1418a2cad: imul r13, r10
    r13 = t390;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t391;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t392;

    // 0x1418a2cb8: and dl, r15b
    rdx = t393;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9139;

    // 0x1418a2cbf: add rsi, r13
    rsi = t394;

    // 0x1418a2cc2: add rsi, r14
    rsi = t395;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t396;

    // 0x1418a2cdd: or rcx, r8
    rcx = t397;

    // 0x1418a2ce0: sete bl
    rbx = t398;

    // 0x1418a2cf4: xor r12, r8
    r12 = t399;

    // 0x1418a2cf7: imul r12, r8
    r12 = t400;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v9728;

    // 0x1418a2cfe: shr rdx, 0x3c
    rdx = t401;

    // 0x1418a2d02: mov r15, r12
    r15 = v9728;

    // 0x1418a2d07: shr r15, cl
    r15 = t402;

    // 0x1418a2d0a: mov ecx, edx
    rcx = t403;

    // 0x1418a2d0c: shr r15, cl
    r15 = t404;

    // 0x1418a2d0f: xor r15, r12
    r15 = t405;

    // 0x1418a2d12: imul r15, r8
    r15 = t406;

    // 0x1418a2d16: and bl, r10b
    rbx = t407;

    // 0x1418a2d19: xor r15, r9
    r15 = t408;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7097;

    // 0x1418a2d41: sete r14b
    r14 = t409;

    // 0x1418a2d4f: xor r11, r10
    r11 = t410;

    // 0x1418a2d52: imul r11, r10
    r11 = t411;

    // 0x1418a2d56: mov r8, r11
    r8 = v9821;

    // 0x1418a2d59: shr r8, 0x3c
    r8 = t412;

    // 0x1418a2d5d: mov r12, r11
    r12 = v9821;

    // 0x1418a2d62: shr r12, cl
    r12 = t413;

    // 0x1418a2d65: mov ecx, r8d
    rcx = t414;

    // 0x1418a2d68: shr r12, cl
    r12 = t415;

    // 0x1418a2d71: xor r12, r11
    r12 = t416;

    // 0x1418a2d74: imul r12, r10
    r12 = t417;

    // 0x1418a2d78: xor r12, r9
    r12 = t418;

    // 0x1418a2d7b: mov rax, r12
    rax = v9875;

    // 0x1418a2d7e: sub rax, qword ptr [rbp - 0x80]
    rax = t419;

    // 0x1418a2d82: sub rax, qword ptr [rbp - 0x28]
    rax = t420;

    // 0x1418a2d86: sub rax, r13
    rax = t421;

    // 0x1418a2d89: sub rax, rdi
    rax = v9900;

    // 0x1418a2d96: add rcx, rax
    rcx = t422;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t423;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v9926;

    // 0x1418a2daa: add rax, rsi
    rax = t424;

    // 0x1418a2db1: add rax, rcx
    rax = v9944;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v6737;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v9808;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v7707;

    // 0x1418a2ddb: sub rax, rsi
    rax = v10012;

    // 0x1418a2de2: mov bl, byte ptr [rbp - 1]
    rbx = t425;

    // 0x1418a2de5: or bl, dil
    rbx = t425;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v9682;

    // 0x1418a2df1: mov r10d, ebx
    r10 = t426;

    // 0x1418a2e00: or r9, r14
    r9 = v9857;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v9327;

    // 0x1418a2e07: imul rax, r9
    rax = t427;

    // 0x1418a2e0b: add rax, rsi
    rax = v10081;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v7720;

    // 0x1418a2e16: sub rax, rdx
    rax = t428;

    // 0x1418a2e23: add rsi, rax
    rsi = t429;

    // 0x1418a2e33: imul rsi, r9
    rsi = t430;

    // 0x1418a2e37: add r13, rsi
    r13 = t431;

    // 0x1418a2e3a: or r14, r8
    r14 = v10033;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v9255;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t432;

    // 0x1418a2e4b: setne bl
    rbx = t433;

    // 0x1418a2e4e: or bl, dil
    rbx = t433;

    // 0x1418a2e51: and bl, r10b
    rbx = t434;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t435;

    // 0x1418a2e58: or r8, r14
    r8 = v10180;

    // 0x1418a2e65: imul rdx, qword ptr [rbp - 0x108]
    rdx = t436;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t437;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t438;

    // 0x1418a2e78: mov rsi, r15
    rsi = v9808;

    // 0x1418a2e9d: or r15, rsi
    r15 = v10252;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v7733;

    // 0x1418a2ea4: sub rax, r15
    rax = v10266;

    // 0x1418a2ea7: imul rax, r9
    rax = t439;

    // 0x1418a2eab: add rax, r15
    rax = v10276;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v8022;

    // 0x1418a2ec3: imul r14, r11
    r14 = t440;

    // 0x1418a2ed1: imul r11, rsi
    r11 = t441;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v7746;

    // 0x1418a2ed9: add r15, r14
    r15 = v10303;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v8273;

    // 0x1418a2ee5: or rax, qword ptr [rbp - 0xb0]
    rax = t442;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v7166;

    // 0x1418a2f01: sete bl
    rbx = t443;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v8195;

    // 0x1418a2f0b: and eax, ebx
    rax = t444;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7830;

    // 0x1418a2f14: or rcx, qword ptr [rbp - 0xe0]
    rcx = t445;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = t446;

    // 0x1418a2f22: or rcx, rax
    rcx = t447;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v8600;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = v10380;

    // 0x1418a2f31: or rcx, rax
    rcx = t448;

    // 0x1418a2f34: mov rax, r15
    rax = v10315;

    // 0x1418a2f37: imul rcx, r15
    rcx = t449;

    // 0x1418a2f3b: sub r14, rcx
    r14 = t450;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8005;

    // 0x1418a2f45: add rbx, r14
    rbx = v10413;

    // 0x1418a2f48: imul rbx, qword ptr [rbp - 0x38]
    rbx = v10423;

    // 0x1418a2f4d: sub rax, rcx
    rax = t451;

    // 0x1418a2f50: sub rax, rbx
    rax = t452;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v9327;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v10451;

    // 0x1418a2f5b: imul rax, r10
    rax = t453;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v7772;

    // 0x1418a2f66: imul rsi, r10
    rsi = t454;

    // 0x1418a2f6a: add rsi, r14
    rsi = t455;

    // 0x1418a2f6d: add rcx, r11
    rcx = t456;

    // 0x1418a2f70: sub rsi, rbx
    rsi = t457;

    // 0x1418a2f73: add rcx, rbx
    rcx = t458;

    // 0x1418a2f76: sub rsi, rax
    rsi = t459;

    // 0x1418a2f79: add rcx, rax
    rcx = t460;

    // 0x1418a2f81: add rcx, rsi
    rcx = v10510;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t461;

    // 0x1418a2f96: imul rsi, r8
    rsi = t462;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t463;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v7759;

    // 0x1418a2fa8: sub rax, rdi
    rax = v10548;

    // 0x1418a2fab: imul rax, r9
    rax = t464;

    // 0x1418a2faf: add rax, rdi
    rax = v10558;

    // 0x1418a2fb7: mov r8d, r10d
    r8 = t465;

    // 0x1418a2fba: and r8d, ebx
    r8 = t466;

    // 0x1418a2fbd: lea edi, [r10 + 0x10]
    rdi = t467;

    // 0x1418a2fc1: and edi, ebx
    rdi = t468;

    // 0x1418a2fc3: mov r9, r10
    r9 = v10464;

    // 0x1418a2fc6: mov r15, r10
    r15 = v10464;

    // 0x1418a2fc9: shr r9, 0x1a
    r9 = t469;

    // 0x1418a2fcd: mov r10d, r9d
    r10 = t470;

    // 0x1418a2fd0: and r10d, ebx
    r10 = t471;

    // 0x1418a2fd6: adc r9d, 0
    r9 = t472;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v7282;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v7308;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v7430;

    // 0x1418a2ff3: and ebx, r9d
    rbx = t473;

    // 0x1418a2ff6: shl r9, 0x1a
    r9 = t474;

    // 0x1418a2ffa: or rdi, r9
    rdi = t475;

    // 0x1418a2ffd: shr r15, 0x34
    r15 = t476;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v5873;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v9956;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v10085;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10280;

    // 0x1418a3042: adc r15w, 0
    r15 = t477;

    // 0x1418a3051: and rsi, rdi
    rsi = t478;

    // 0x1418a3054: movzx ecx, r15w
    rcx = t479;

    // 0x1418a3058: shl rcx, 0x34
    rcx = t480;

    // 0x1418a305c: or rsi, rcx
    rsi = t481;

    // 0x1418a3069: mov rdx, rcx
    rdx = v10818;

    // 0x1418a306c: sub rdx, rsi
    rdx = t482;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8315;

    // 0x1418a3076: imul rdx, r10
    rdx = t483;

    // 0x1418a307a: add rdx, rsi
    rdx = t484;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v7694;

    // 0x1418a3081: mov rsi, r8
    rsi = v10844;

    // 0x1418a3084: sub rsi, rdx
    rsi = t485;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t486;

    // 0x1418a3098: sub rdi, rdx
    rdi = t487;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v10382;

    // 0x1418a309f: imul rdi, r9
    rdi = v10866;

    // 0x1418a30a3: add rdx, rdi
    rdx = t488;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t489;

    // 0x1418a30b3: add rdi, rsi
    rdi = t490;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v9327;

    // 0x1418a30ba: imul rdi, rax
    rdi = t491;

    // 0x1418a30be: add rdi, rdx
    rdi = t492;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t493;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v9857;

    // 0x1418a30cc: add rcx, rdi
    rcx = v10912;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v7053;

    // 0x1418a30dd: lea rcx, [r8 + rbx]
    rcx = t494;

    // 0x1418a30e1: mov rdi, r8
    rdi = v10844;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v10959;

    // 0x1418a30f1: sub rsi, rcx
    rsi = t495;

    // 0x1418a30f4: imul rsi, r10
    rsi = t496;

    // 0x1418a30f8: add rsi, rcx
    rsi = t497;

    // 0x1418a3105: sub rcx, rsi
    rcx = t498;

    // 0x1418a3108: imul rcx, r9
    rcx = v10985;

    // 0x1418a310c: add rcx, rsi
    rcx = t499;

    // 0x1418a310f: sub rdx, rcx
    rdx = t500;

    // 0x1418a311c: add rsi, rcx
    rsi = t501;

    // 0x1418a3123: add rsi, rdx
    rsi = v11015;

    // 0x1418a3137: add rcx, rdi
    rcx = t502;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7572;

    // 0x1418a3141: lea rdx, [rdi + rsi]
    rdx = t503;

    // 0x1418a3145: sub r12, rsi
    r12 = t504;

    // 0x1418a3152: sub rsi, rdx
    rsi = t505;

    // 0x1418a3155: imul rsi, r9
    rsi = v11070;

    // 0x1418a3159: sub r12, rsi
    r12 = t506;

    // 0x1418a3166: add rdi, r12
    rdi = t507;

    // 0x1418a3169: add rsi, rdx
    rsi = t508;

    // 0x1418a3176: add rdx, rsi
    rdx = t509;

    // 0x1418a317d: add rdx, rdi
    rdx = v11110;

    // 0x1418a319d: add rcx, rdx
    rcx = v11048;

    // 0x1418a31b1: imul rcx, r10
    rcx = t510;

    // 0x1418a31bf: add rdx, rcx
    rdx = t511;

    // 0x1418a31c2: imul rdx, r9
    rdx = v11182;

    // 0x1418a31c6: sub rcx, rdx
    rcx = t512;

    // 0x1418a31d3: add rsi, rcx
    rsi = t513;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v11204;

    // 0x1418a31db: sub rcx, rsi
    rcx = t514;

    // 0x1418a31e8: add rdi, rcx
    rdi = t515;

    // 0x1418a31eb: imul rdi, rax
    rdi = t516;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t517;

    // 0x1418a31fc: add r8, rcx
    r8 = t518;

    // 0x1418a320e: imul r10, r9
    r10 = t519;

    // 0x1418a3212: sub rcx, r8
    rcx = v11238;

    // 0x1418a3215: add rcx, r9
    rcx = t520;

    // 0x1418a321c: add r10, rbx
    r10 = t521;

    // 0x1418a321f: add r10, rdx
    r10 = t522;

    // 0x1418a3222: add r10, rsi
    r10 = t523;

    // 0x1418a3225: add r10, rdi
    r10 = t524;

    // 0x1418a3228: add r10, r8
    r10 = v11310;

    // 0x1418a322b: add r10, rcx
    r10 = v11318;

    // 0x1418a3238: add rcx, r10
    rcx = t525;

    // 0x1418a323b: add rcx, r14
    rcx = t526;

    // 0x1418a323e: mov r12, r11
    r12 = v10687;

    // 0x1418a3248: pop rbp
    rbp = v6695;

    // 0x1403a06c4: mov rsp, r12
    rsp = v11352;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10702;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10138;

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
    r9 = v10737;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10522;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10540;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10562;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11386;

    // 0x14014ff7b: mov rax, rcx
    rax = v11380;

    // 0x14014ff88: mov r10, rsi
    r10 = v11514;

    // 0x14014ff8b: imul r10, r8
    r10 = t527;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11522;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t528;

    // 0x14014ff96: mov rcx, r10
    rcx = v11522;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t529;

    // 0x14014ff9d: shr rbx, cl
    rbx = t530;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11436;

    // 0x14014ffa3: xor rbx, r10
    rbx = t531;

    // 0x14014ffa6: imul rbx, r8
    rbx = t532;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t533;

    // 0x14014ffad: shl rax, 0x30
    rax = t534;

    // 0x14014ffb1: or rax, r9
    rax = t535;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t536;

    // 0x14014ffc9: neg rcx
    rcx = t537;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t538;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t539;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t540;

    // 0x14014fff8: imul rdx, rbx
    rdx = t541;

    // 0x140150003: sub r9, rdx
    r9 = t542;

    // 0x140150006: mov rdx, rax
    rdx = v11578;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v11641;

    // 0x140097d94: mov rax, rcx
    rax = v11618;

    // 0x140097da1: mov r10, rcx
    r10 = v11618;

    // 0x140097da4: imul r10, rdx
    r10 = t543;

    // 0x140097da8: mov rsi, r10
    rsi = v11699;

    // 0x140097dab: shr rsi, 0x20
    rsi = t544;

    // 0x140097daf: mov rcx, r10
    rcx = v11699;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t545;

    // 0x140097db6: shr rsi, cl
    rsi = t546;

    // 0x140097db9: xor rsi, r10
    rsi = t547;

    // 0x140097dbc: imul rsi, rdx
    rsi = t548;

    // 0x140097dc0: xor rsi, rax
    rsi = t549;

    // 0x140097dcd: imul rax, rsi
    rax = t550;

    // 0x140097ddb: xor rcx, rax
    rcx = t551;

    // 0x140097de8: imul rax, rsi
    rax = t552;

    // 0x140097df6: xor r11, rax
    r11 = t553;

    // 0x140097e03: imul rax, rsi
    rax = t554;

    // 0x140097e11: xor rsi, rax
    rsi = t555;

    // 0x140097e14: mov r10, rcx
    r10 = v11754;

    // 0x140097e1c: mov rax, r10
    rax = v11791;

    // 0x140097e1f: mul r9
    rax = t556;
    rdx = t557;

    // 0x140097e22: div r8
    rax = t558;
    rdx = t559;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t560;
    *(uint8_t*)0x7fff001fee4e = t561;
    *(uint8_t*)0x7fff001fee4d = t562;
    *(uint8_t*)0x7fff001fee4c = t563;
    *(uint8_t*)0x7fff001fee4b = t564;
    *(uint8_t*)0x7fff001fee4a = t565;
    *(uint8_t*)0x7fff001fee49 = t566;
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
    *(uint8_t*)0x7fff001fee77 = t567;
    *(uint8_t*)0x7fff001fee76 = t568;
    *(uint8_t*)0x7fff001fee75 = t569;
    *(uint8_t*)0x7fff001fee74 = t570;
    *(uint8_t*)0x7fff001fee73 = t571;
    *(uint8_t*)0x7fff001fee72 = t572;
    *(uint8_t*)0x7fff001fee71 = t573;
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
    *(uint8_t*)0x7fff001fee97 = t574;
    *(uint8_t*)0x7fff001fee96 = t575;
    *(uint8_t*)0x7fff001fee95 = t576;
    *(uint8_t*)0x7fff001fee94 = t577;
    *(uint8_t*)0x7fff001fee93 = t578;
    *(uint8_t*)0x7fff001fee92 = t579;
    *(uint8_t*)0x7fff001fee91 = t580;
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
    *(uint8_t*)0x7fff001feecf = t581;
    *(uint8_t*)0x7fff001feece = t582;
    *(uint8_t*)0x7fff001feecd = t583;
    *(uint8_t*)0x7fff001feecc = t584;
    *(uint8_t*)0x7fff001feecb = t585;
    *(uint8_t*)0x7fff001feeca = t586;
    *(uint8_t*)0x7fff001feec9 = t587;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t588;
    *(uint8_t*)0x7fff001fee26 = t589;
    *(uint8_t*)0x7fff001fee25 = t590;
    *(uint8_t*)0x7fff001fee24 = t591;
    *(uint8_t*)0x7fff001fee23 = t592;
    *(uint8_t*)0x7fff001fee22 = t593;
    *(uint8_t*)0x7fff001fee21 = t594;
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
    *(uint8_t*)0x7fff001fef2f = t595;
    *(uint8_t*)0x7fff001fef2e = t596;
    *(uint8_t*)0x7fff001fef2d = t597;
    *(uint8_t*)0x7fff001fef2c = t598;
    *(uint8_t*)0x7fff001fef2b = t599;
    *(uint8_t*)0x7fff001fef2a = t600;
    *(uint8_t*)0x7fff001fef29 = t601;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t602;
    *(uint8_t*)0x7fff001fef3e = t603;
    *(uint8_t*)0x7fff001fef3d = t604;
    *(uint8_t*)0x7fff001fef3c = t605;
    *(uint8_t*)0x7fff001fef3b = t606;
    *(uint8_t*)0x7fff001fef3a = t607;
    *(uint8_t*)0x7fff001fef39 = t608;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t609;
    *(uint8_t*)0x7fff001fef46 = t610;
    *(uint8_t*)0x7fff001fef45 = t611;
    *(uint8_t*)0x7fff001fef44 = t612;
    *(uint8_t*)0x7fff001fef43 = t613;
    *(uint8_t*)0x7fff001fef42 = t614;
    *(uint8_t*)0x7fff001fef41 = t615;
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
    *(uint8_t*)0x7fff001fef67 = t616;
    *(uint8_t*)0x7fff001fef66 = t617;
    *(uint8_t*)0x7fff001fef65 = t618;
    *(uint8_t*)0x7fff001fef64 = t619;
    *(uint8_t*)0x7fff001fef63 = t620;
    *(uint8_t*)0x7fff001fef62 = t621;
    *(uint8_t*)0x7fff001fef61 = t622;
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
    *(uint8_t*)0x7fff001fef97 = t623;
    *(uint8_t*)0x7fff001fef96 = t624;
    *(uint8_t*)0x7fff001fef95 = t625;
    *(uint8_t*)0x7fff001fef94 = t626;
    *(uint8_t*)0x7fff001fef93 = t627;
    *(uint8_t*)0x7fff001fef92 = t628;
    *(uint8_t*)0x7fff001fef91 = t629;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t630;
    *(uint8_t*)0x7fff001fef9e = t631;
    *(uint8_t*)0x7fff001fef9d = t632;
    *(uint8_t*)0x7fff001fef9c = t633;
    *(uint8_t*)0x7fff001fef9b = t634;
    *(uint8_t*)0x7fff001fef9a = t635;
    *(uint8_t*)0x7fff001fef99 = t636;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t637;
    *(uint8_t*)0x7fff001fefb6 = t638;
    *(uint8_t*)0x7fff001fefb5 = t639;
    *(uint8_t*)0x7fff001fefb4 = t640;
    *(uint8_t*)0x7fff001fefb3 = t641;
    *(uint8_t*)0x7fff001fefb2 = t642;
    *(uint8_t*)0x7fff001fefb1 = t643;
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

    // 0x1403d7259: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417507b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417507c0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1417507d2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1417507e7: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1410e6851: push rbp
    *(uint8_t*)0x7fff001fee37 = t616;
    *(uint8_t*)0x7fff001fee36 = t617;
    *(uint8_t*)0x7fff001fee35 = t618;
    *(uint8_t*)0x7fff001fee34 = t619;
    *(uint8_t*)0x7fff001fee33 = t620;
    *(uint8_t*)0x7fff001fee32 = t621;
    *(uint8_t*)0x7fff001fee31 = t622;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410e6860: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x1410e6869: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t644;
    *(uint8_t*)0x7fff001fedf6 = t645;
    *(uint8_t*)0x7fff001fedf5 = t646;
    *(uint8_t*)0x7fff001fedf4 = t647;
    *(uint8_t*)0x7fff001fedf3 = t648;
    *(uint8_t*)0x7fff001fedf2 = t649;
    *(uint8_t*)0x7fff001fedf1 = t650;
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x1410e6875: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2844;

    // 0x1410e6881: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t651;
    *(uint8_t*)0x7fff001fed2e = t652;
    *(uint8_t*)0x7fff001fed2d = t653;
    *(uint8_t*)0x7fff001fed2c = t654;
    *(uint8_t*)0x7fff001fed2b = t655;
    *(uint8_t*)0x7fff001fed2a = t656;
    *(uint8_t*)0x7fff001fed29 = t657;
    *(uint64_t*)0x7fff001fed28 = v2857;

    // 0x1410e689c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd72c83f58bd7dd1f;

    // 0x1410e68a3: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v2889;

    // 0x1410e68b6: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd72c83f58bd7dd20;

    // 0x1410e68c0: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2919;

    // 0x1410e68d4: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2870;

    // 0x1410e68e2: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x1410e692d: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3033;

    // 0x1410e6938: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3046;

    // 0x1410e6943: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t658;
    *(uint8_t*)0x7fff001fed36 = t659;
    *(uint8_t*)0x7fff001fed35 = t660;
    *(uint8_t*)0x7fff001fed34 = t661;
    *(uint8_t*)0x7fff001fed33 = t662;
    *(uint8_t*)0x7fff001fed32 = t663;
    *(uint8_t*)0x7fff001fed31 = t664;
    *(uint64_t*)0x7fff001fed30 = v3059;

    // 0x1410e6951: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3072;

    // 0x1410e695f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3085;

    // 0x1410e69e1: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3104;

    // 0x1410e6a1c: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v3236;

    // 0x1410e6a74: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa69fb8952e92e101;

    // 0x1410e6a81: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3438;

    // 0x1410e6ab5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3505;

    // 0x1410e6ae4: mov ecx, esi
    *(bytes<0>*)<sym> = t665;

    // 0x1410e6b16: mov ecx, esi
    *(bytes<0>*)<sym> = t666;

    // 0x1410e6b41: mov ecx, esi
    *(bytes<0>*)<sym> = t667;

    // 0x1410e6b77: mov ecx, esi
    *(bytes<0>*)<sym> = t668;

    // 0x1410e6ba5: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v3799;

    // 0x1410e6baf: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t669;
    *(uint8_t*)0x7fff001fed56 = t670;
    *(uint8_t*)0x7fff001fed55 = t671;
    *(uint8_t*)0x7fff001fed54 = t672;
    *(uint8_t*)0x7fff001fed53 = t673;
    *(uint8_t*)0x7fff001fed52 = t674;
    *(uint8_t*)0x7fff001fed51 = t675;
    *(uint64_t*)0x7fff001fed50 = v3814;

    // 0x1410e6beb: mov ecx, esi
    *(bytes<0>*)<sym> = t676;

    // 0x1410e6c04: cmp r11, rcx
    *(bytes<0>*)<sym> = t677;

    // 0x1410e6c0f: and ecx, eax
    *(bytes<0>*)<sym> = t678;

    // 0x1410e6c11: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t679;
    *(uint8_t*)0x7fff001fed66 = t680;
    *(uint8_t*)0x7fff001fed65 = t681;
    *(uint8_t*)0x7fff001fed64 = t682;
    *(uint8_t*)0x7fff001fed63 = t683;
    *(uint8_t*)0x7fff001fed62 = t684;
    *(uint8_t*)0x7fff001fed61 = t685;
    *(uint64_t*)0x7fff001fed60 = v3934;

    // 0x1410e6c29: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe3e2a183c1eedb47;

    // 0x1410e6c3d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe3e2a183c1eedb48;

    // 0x1410e6cc2: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4129;

    // 0x1410e6d08: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4213;

    // 0x1410e6d15: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4233;

    // 0x1410e6d75: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4347;

    // 0x1410e6d8c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4371;

    // 0x1410e6dc5: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v4448;

    // 0x1410e6e09: mov ecx, esi
    *(bytes<0>*)<sym> = t686;

    // 0x1410e6e3b: mov ecx, esi
    *(bytes<0>*)<sym> = t687;

    // 0x1410e6e7a: mov ecx, esi
    *(bytes<0>*)<sym> = t688;

    // 0x1410e6e9d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t689;
    *(uint8_t*)0x7fff001fed9e = t690;
    *(uint8_t*)0x7fff001fed9d = t691;
    *(uint8_t*)0x7fff001fed9c = t692;
    *(uint8_t*)0x7fff001fed9b = t693;
    *(uint8_t*)0x7fff001fed9a = t694;
    *(uint8_t*)0x7fff001fed99 = t695;
    *(uint64_t*)0x7fff001fed98 = v4702;

    // 0x1410e6ecd: mov ecx, esi
    *(bytes<0>*)<sym> = t696;

    // 0x1410e6ee9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t697;
    *(uint8_t*)0x7fff001feda6 = t698;
    *(uint8_t*)0x7fff001feda5 = t699;
    *(uint8_t*)0x7fff001feda4 = t700;
    *(uint8_t*)0x7fff001feda3 = t701;
    *(uint8_t*)0x7fff001feda2 = t702;
    *(uint8_t*)0x7fff001feda1 = t703;
    *(uint64_t*)0x7fff001feda0 = v4794;

    // 0x1410e6f00: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4818;

    // 0x1410e6f2a: mov ecx, esi
    *(bytes<0>*)<sym> = t704;

    // 0x1410e6f4c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t705;
    *(uint8_t*)0x7fff001fed96 = t706;
    *(uint8_t*)0x7fff001fed95 = t707;
    *(uint8_t*)0x7fff001fed94 = t708;
    *(uint8_t*)0x7fff001fed93 = t709;
    *(uint8_t*)0x7fff001fed92 = t710;
    *(uint8_t*)0x7fff001fed91 = t711;
    *(uint64_t*)0x7fff001fed90 = v4911;

    // 0x1410e6f86: mov ecx, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x1410e6fb5: mov ecx, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x1410e6ff7: mov ecx, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x1410e7031: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t713;
    *(uint8_t*)0x7fff001fee26 = t714;
    *(uint8_t*)0x7fff001fee25 = t715;
    *(uint8_t*)0x7fff001fee24 = t716;
    *(uint8_t*)0x7fff001fee23 = t717;
    *(uint8_t*)0x7fff001fee22 = t718;
    *(uint8_t*)0x7fff001fee21 = t719;
    *(uint64_t*)0x7fff001fee20 = v5169;

    // 0x1410e7045: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5192;

    // 0x1410e7060: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v5074;

    // 0x1410e7075: mov ecx, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x1410e7091: mov qword ptr [r11 + rcx], rdx
    *(uint64_t*)0x7fff001fed20 = v5276;

    // 0x1410e70ae: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb3b355e4fdaf0f7;

    // 0x1410e70d5: mov ecx, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x1410e7117: mov ecx, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x1410e714c: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5384;

    // 0x1410e717c: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v5490;

    // 0x1410e71f1: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t720;
    *(uint8_t*)0x7fff001fee26 = t721;
    *(uint8_t*)0x7fff001fee25 = t722;
    *(uint8_t*)0x7fff001fee24 = t723;
    *(uint8_t*)0x7fff001fee23 = t724;
    *(uint8_t*)0x7fff001fee22 = t725;
    *(uint8_t*)0x7fff001fee21 = t726;
    *(uint64_t*)0x7fff001fee20 = v5728;

    // 0x1410e7226: movzx esi, al
    *(bytes<0>*)<sym> = t727;
    *(bytes<0>*)<sym> = t728;

    // 0x1410e7229: and esi, r10d
    *(bytes<0>*)<sym> = t729;

    // 0x1410e7295: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t730;
    *(uint8_t*)0x7fff001fee46 = t731;
    *(uint8_t*)0x7fff001fee45 = t732;
    *(uint8_t*)0x7fff001fee44 = t733;
    *(uint8_t*)0x7fff001fee43 = t734;
    *(uint8_t*)0x7fff001fee42 = t735;
    *(uint8_t*)0x7fff001fee41 = t736;
    *(uint64_t*)0x7fff001fee40 = v5720;

    // 0x1410e7299: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t737;
    *(uint8_t*)0x7fff001fee4e = t738;
    *(uint8_t*)0x7fff001fee4d = t739;
    *(uint8_t*)0x7fff001fee4c = t740;
    *(uint8_t*)0x7fff001fee4b = t741;
    *(uint8_t*)0x7fff001fee4a = t742;
    *(uint8_t*)0x7fff001fee49 = t743;
    *(uint64_t*)0x7fff001fee48 = v5708;

    // 0x1410e729e: mov qword ptr [r12 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = t744;
    *(uint8_t*)0x7fff001feeee = t745;
    *(uint8_t*)0x7fff001feeed = t746;
    *(uint8_t*)0x7fff001feeec = t747;
    *(uint8_t*)0x7fff001feeeb = t748;
    *(uint8_t*)0x7fff001feeea = t749;
    *(uint8_t*)0x7fff001feee9 = t750;
    *(uint64_t*)0x7fff001feee8 = v5829;

    // 0x1410e72cf: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v5960;

    // 0x1410e72fa: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t751;
    *(uint8_t*)0x7fff001fef66 = t752;
    *(uint8_t*)0x7fff001fef65 = t753;
    *(uint8_t*)0x7fff001fef64 = t754;
    *(uint8_t*)0x7fff001fef63 = t755;
    *(uint8_t*)0x7fff001fef62 = t756;
    *(uint8_t*)0x7fff001fef61 = t757;
    *(uint64_t*)0x7fff001fef60 = v5995;

    // 0x1410e7317: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t758;
    *(uint8_t*)0x7fff001fefb6 = t759;
    *(uint8_t*)0x7fff001fefb5 = t760;
    *(uint8_t*)0x7fff001fefb4 = t761;
    *(uint8_t*)0x7fff001fefb3 = t762;
    *(uint8_t*)0x7fff001fefb2 = t763;
    *(uint8_t*)0x7fff001fefb1 = t764;
    *(uint64_t*)0x7fff001fefb0 = v6026;

    // 0x1410e738b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t765;
    *(uint8_t*)0x7fff001fefde = t766;
    *(uint8_t*)0x7fff001fefdd = t767;
    *(uint8_t*)0x7fff001fefdc = t768;
    *(uint8_t*)0x7fff001fefdb = t769;
    *(uint8_t*)0x7fff001fefda = t770;
    *(uint8_t*)0x7fff001fefd9 = t771;
    *(uint64_t*)0x7fff001fefd8 = v6139;

    // 0x1410e73f4: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t772;
    *(uint8_t*)0x7fff001fefe6 = t773;
    *(uint8_t*)0x7fff001fefe5 = t774;
    *(uint8_t*)0x7fff001fefe4 = t775;
    *(uint8_t*)0x7fff001fefe3 = t776;
    *(uint8_t*)0x7fff001fefe2 = t777;
    *(uint8_t*)0x7fff001fefe1 = t778;
    *(uint64_t*)0x7fff001fefe0 = v6246;

    // 0x1410e7470: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t779;
    *(uint8_t*)0x7fff001fefee = t780;
    *(uint8_t*)0x7fff001fefed = t781;
    *(uint8_t*)0x7fff001fefec = t782;
    *(uint8_t*)0x7fff001fefeb = t783;
    *(uint8_t*)0x7fff001fefea = t784;
    *(uint8_t*)0x7fff001fefe9 = t785;
    *(uint64_t*)0x7fff001fefe8 = v6387;

    // 0x1410e74ad: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v6454;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t786;
    *(uint8_t*)0x7fff001fee36 = t787;
    *(uint8_t*)0x7fff001fee35 = t788;
    *(uint8_t*)0x7fff001fee34 = t789;
    *(uint8_t*)0x7fff001fee33 = t790;
    *(uint8_t*)0x7fff001fee32 = t791;
    *(uint8_t*)0x7fff001fee31 = t792;
    *(uint64_t*)0x7fff001fee30 = v6695;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t793;
    *(uint8_t*)0x7fff001fece6 = t794;
    *(uint8_t*)0x7fff001fece5 = t795;
    *(uint8_t*)0x7fff001fece4 = t796;
    *(uint8_t*)0x7fff001fece3 = t797;
    *(uint8_t*)0x7fff001fece2 = t798;
    *(uint8_t*)0x7fff001fece1 = t799;
    *(uint64_t*)0x7fff001fece0 = v6724;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t800;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t801;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t802;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6869;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t803;
    *(uint8_t*)0x7fff001fecee = t804;
    *(uint8_t*)0x7fff001feced = t805;
    *(uint8_t*)0x7fff001fecec = t806;
    *(uint8_t*)0x7fff001feceb = t807;
    *(uint8_t*)0x7fff001fecea = t808;
    *(uint8_t*)0x7fff001fece9 = t809;
    *(uint64_t*)0x7fff001fece8 = v6903;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t810;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t811;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6983;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t812;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t813;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v7097;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v7053;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v7166;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7195;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t814;
    *(uint8_t*)0x7fff001fed2e = t815;
    *(uint8_t*)0x7fff001fed2d = t816;
    *(uint8_t*)0x7fff001fed2c = t817;
    *(uint8_t*)0x7fff001fed2b = t818;
    *(uint8_t*)0x7fff001fed2a = t819;
    *(uint8_t*)0x7fff001fed29 = t820;
    *(uint64_t*)0x7fff001fed28 = v7210;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t821;
    *(uint8_t*)0x7fff001fed26 = t822;
    *(uint8_t*)0x7fff001fed25 = t823;
    *(uint8_t*)0x7fff001fed24 = t824;
    *(uint8_t*)0x7fff001fed23 = t825;
    *(uint8_t*)0x7fff001fed22 = t826;
    *(uint8_t*)0x7fff001fed21 = t827;
    *(uint64_t*)0x7fff001fed20 = v7225;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = t828;

    // 0x1418a2537: adc edx, 0
    *(bytes<0>*)<sym> = t829;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t830;
    *(uint8_t*)0x7fff001fed06 = t831;
    *(uint8_t*)0x7fff001fed05 = t832;
    *(uint8_t*)0x7fff001fed04 = t833;
    *(uint8_t*)0x7fff001fed03 = t834;
    *(uint8_t*)0x7fff001fed02 = t835;
    *(uint8_t*)0x7fff001fed01 = t836;
    *(uint64_t*)0x7fff001fed00 = v7282;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7308;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v6737;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v5873;

    // 0x1418a25ad: mov ecx, edx
    *(bytes<0>*)<sym> = t837;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v7430;

    // 0x1418a25df: mov ecx, r8d
    *(bytes<0>*)<sym> = t838;

    // 0x1418a2616: mov ecx, edx
    *(bytes<0>*)<sym> = t839;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t840;
    *(uint8_t*)0x7fff001fecfe = t841;
    *(uint8_t*)0x7fff001fecfd = t842;
    *(uint8_t*)0x7fff001fecfc = t843;
    *(uint8_t*)0x7fff001fecfb = t844;
    *(uint8_t*)0x7fff001fecfa = t845;
    *(uint8_t*)0x7fff001fecf9 = t846;
    *(uint64_t*)0x7fff001fecf8 = v7572;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t847;
    *(uint8_t*)0x7fff001fedfe = t848;
    *(uint8_t*)0x7fff001fedfd = t849;
    *(uint8_t*)0x7fff001fedfc = t850;
    *(uint8_t*)0x7fff001fedfb = t851;
    *(uint8_t*)0x7fff001fedfa = t852;
    *(uint8_t*)0x7fff001fedf9 = t853;
    *(uint64_t*)0x7fff001fedf8 = v7592;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7634;

    // 0x1418a267c: mov ecx, r8d
    *(bytes<0>*)<sym> = t854;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t855;
    *(uint8_t*)0x7fff001fedbe = t856;
    *(uint8_t*)0x7fff001fedbd = t857;
    *(uint8_t*)0x7fff001fedbc = t858;
    *(uint8_t*)0x7fff001fedbb = t859;
    *(uint8_t*)0x7fff001fedba = t860;
    *(uint8_t*)0x7fff001fedb9 = t861;
    *(uint64_t*)0x7fff001fedb8 = v7694;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t862;
    *(uint8_t*)0x7fff001fede6 = t863;
    *(uint8_t*)0x7fff001fede5 = t864;
    *(uint8_t*)0x7fff001fede4 = t865;
    *(uint8_t*)0x7fff001fede3 = t866;
    *(uint8_t*)0x7fff001fede2 = t867;
    *(uint8_t*)0x7fff001fede1 = t868;
    *(uint64_t*)0x7fff001fede0 = v7707;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t869;
    *(uint8_t*)0x7fff001fedd6 = t870;
    *(uint8_t*)0x7fff001fedd5 = t871;
    *(uint8_t*)0x7fff001fedd4 = t872;
    *(uint8_t*)0x7fff001fedd3 = t873;
    *(uint8_t*)0x7fff001fedd2 = t874;
    *(uint8_t*)0x7fff001fedd1 = t875;
    *(uint64_t*)0x7fff001fedd0 = v7720;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t876;
    *(uint8_t*)0x7fff001fedde = t877;
    *(uint8_t*)0x7fff001feddd = t878;
    *(uint8_t*)0x7fff001feddc = t879;
    *(uint8_t*)0x7fff001feddb = t880;
    *(uint8_t*)0x7fff001fedda = t881;
    *(uint8_t*)0x7fff001fedd9 = t882;
    *(uint64_t*)0x7fff001fedd8 = v7733;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7746;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t883;
    *(uint8_t*)0x7fff001fed36 = t884;
    *(uint8_t*)0x7fff001fed35 = t885;
    *(uint8_t*)0x7fff001fed34 = t886;
    *(uint8_t*)0x7fff001fed33 = t887;
    *(uint8_t*)0x7fff001fed32 = t888;
    *(uint8_t*)0x7fff001fed31 = t889;
    *(uint64_t*)0x7fff001fed30 = v7759;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t890;
    *(uint8_t*)0x7fff001fed3e = t891;
    *(uint8_t*)0x7fff001fed3d = t892;
    *(uint8_t*)0x7fff001fed3c = t893;
    *(uint8_t*)0x7fff001fed3b = t894;
    *(uint8_t*)0x7fff001fed3a = t895;
    *(uint8_t*)0x7fff001fed39 = t896;
    *(uint64_t*)0x7fff001fed38 = v7772;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7830;

    // 0x1418a2723: mov ecx, edx
    *(bytes<0>*)<sym> = t897;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7927;

    // 0x1418a2779: mov ecx, edx
    *(bytes<0>*)<sym> = t898;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8005;

    // 0x1418a27b3: mov ecx, edx
    *(bytes<0>*)<sym> = t899;

    // 0x1418a27ec: mov ecx, edx
    *(bytes<0>*)<sym> = t900;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t901;
    *(uint8_t*)0x7fff001fed86 = t902;
    *(uint8_t*)0x7fff001fed85 = t903;
    *(uint8_t*)0x7fff001fed84 = t904;
    *(uint8_t*)0x7fff001fed83 = t905;
    *(uint8_t*)0x7fff001fed82 = t906;
    *(uint8_t*)0x7fff001fed81 = t907;
    *(uint64_t*)0x7fff001fed80 = v8141;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8195;

    // 0x1418a284e: mov ecx, edx
    *(bytes<0>*)<sym> = t908;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t909;
    *(uint8_t*)0x7fff001fed8e = t910;
    *(uint8_t*)0x7fff001fed8d = t911;
    *(uint8_t*)0x7fff001fed8c = t912;
    *(uint8_t*)0x7fff001fed8b = t913;
    *(uint8_t*)0x7fff001fed8a = t914;
    *(uint8_t*)0x7fff001fed89 = t915;
    *(uint64_t*)0x7fff001fed88 = v8273;

    // 0x1418a287c: and ebx, eax
    *(bytes<0>*)<sym> = t916;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t917;
    *(uint8_t*)0x7fff001fed66 = t918;
    *(uint8_t*)0x7fff001fed65 = t919;
    *(uint8_t*)0x7fff001fed64 = t920;
    *(uint8_t*)0x7fff001fed63 = t921;
    *(uint8_t*)0x7fff001fed62 = t922;
    *(uint8_t*)0x7fff001fed61 = t923;
    *(uint64_t*)0x7fff001fed60 = v8315;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v8005;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8600;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d921ff4393b5616;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8776;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v8805;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t924;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t925;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t926;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9126;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t927;
    *(uint8_t*)0x7fff001fee0e = t928;
    *(uint8_t*)0x7fff001fee0d = t929;
    *(uint8_t*)0x7fff001fee0c = t930;
    *(uint8_t*)0x7fff001fee0b = t931;
    *(uint8_t*)0x7fff001fee0a = t932;
    *(uint8_t*)0x7fff001fee09 = t933;
    *(uint64_t*)0x7fff001fee08 = v9139;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t934;
    *(uint8_t*)0x7fff001fed9e = t935;
    *(uint8_t*)0x7fff001fed9d = t936;
    *(uint8_t*)0x7fff001fed9c = t937;
    *(uint8_t*)0x7fff001fed9b = t938;
    *(uint8_t*)0x7fff001fed9a = t939;
    *(uint8_t*)0x7fff001fed99 = t940;
    *(uint64_t*)0x7fff001fed98 = v9156;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t941;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t942;
    *(uint8_t*)0x7fff001feda6 = t943;
    *(uint8_t*)0x7fff001feda5 = t944;
    *(uint8_t*)0x7fff001feda4 = t945;
    *(uint8_t*)0x7fff001feda3 = t946;
    *(uint8_t*)0x7fff001feda2 = t947;
    *(uint8_t*)0x7fff001feda1 = t948;
    *(uint64_t*)0x7fff001feda0 = v9255;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t949;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t950;
    *(bytes<0>*)<sym> = t951;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t952;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t953;
    *(uint8_t*)0x7fff001fee1e = t954;
    *(uint8_t*)0x7fff001fee1d = t955;
    *(uint8_t*)0x7fff001fee1c = t956;
    *(uint8_t*)0x7fff001fee1b = t957;
    *(uint8_t*)0x7fff001fee1a = t958;
    *(uint8_t*)0x7fff001fee19 = t959;
    *(uint64_t*)0x7fff001fee18 = v9327;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t960;
    *(uint8_t*)0x7fff001fed96 = t961;
    *(uint8_t*)0x7fff001fed95 = t962;
    *(uint8_t*)0x7fff001fed94 = t963;
    *(uint8_t*)0x7fff001fed93 = t964;
    *(uint8_t*)0x7fff001fed92 = t965;
    *(uint8_t*)0x7fff001fed91 = t966;
    *(uint64_t*)0x7fff001fed90 = v9358;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t967;
    *(uint8_t*)0x7fff001fedb6 = t968;
    *(uint8_t*)0x7fff001fedb5 = t969;
    *(uint8_t*)0x7fff001fedb4 = t970;
    *(uint8_t*)0x7fff001fedb3 = t971;
    *(uint8_t*)0x7fff001fedb2 = t972;
    *(uint8_t*)0x7fff001fedb1 = t973;
    *(uint64_t*)0x7fff001fedb0 = v9124;

    // 0x1418a2c23: mov ecx, edx
    *(bytes<0>*)<sym> = t974;

    // 0x1418a2c52: mov ecx, edx
    *(bytes<0>*)<sym> = t975;

    // 0x1418a2c91: mov ecx, edx
    *(bytes<0>*)<sym> = t976;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t977;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9682;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t978;
    *(uint8_t*)0x7fff001fedae = t979;
    *(uint8_t*)0x7fff001fedad = t980;
    *(uint8_t*)0x7fff001fedac = t981;
    *(uint8_t*)0x7fff001fedab = t982;
    *(uint8_t*)0x7fff001fedaa = t983;
    *(uint8_t*)0x7fff001feda9 = t984;
    *(uint64_t*)0x7fff001feda8 = v8022;

    // 0x1418a2d0a: mov ecx, edx
    *(bytes<0>*)<sym> = t985;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = t986;

    // 0x1418a2d65: mov ecx, r8d
    *(bytes<0>*)<sym> = t987;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t988;
    *(uint8_t*)0x7fff001fee0e = t989;
    *(uint8_t*)0x7fff001fee0d = t990;
    *(uint8_t*)0x7fff001fee0c = t991;
    *(uint8_t*)0x7fff001fee0b = t992;
    *(uint8_t*)0x7fff001fee0a = t993;
    *(uint8_t*)0x7fff001fee09 = t994;
    *(uint64_t*)0x7fff001fee08 = v9956;

    // 0x1418a2df1: mov r10d, ebx
    *(bytes<0>*)<sym> = t995;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9857;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t996;
    *(uint8_t*)0x7fff001fede6 = t997;
    *(uint8_t*)0x7fff001fede5 = t998;
    *(uint8_t*)0x7fff001fede4 = t999;
    *(uint8_t*)0x7fff001fede3 = t1000;
    *(uint8_t*)0x7fff001fede2 = t1001;
    *(uint8_t*)0x7fff001fede1 = t1002;
    *(uint64_t*)0x7fff001fede0 = v10085;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t1003;
    *(bytes<0>*)<sym> = t1004;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t1005;
    *(uint8_t*)0x7fff001fedde = t1006;
    *(uint8_t*)0x7fff001feddd = t1007;
    *(uint8_t*)0x7fff001feddc = t1008;
    *(uint8_t*)0x7fff001feddb = t1009;
    *(uint8_t*)0x7fff001fedda = t1010;
    *(uint8_t*)0x7fff001fedd9 = t1011;
    *(uint64_t*)0x7fff001fedd8 = v10280;

    // 0x1418a2f0b: and eax, ebx
    *(bytes<0>*)<sym> = t1012;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10382;

    // 0x1418a2fb7: mov r8d, r10d
    *(bytes<0>*)<sym> = t1013;

    // 0x1418a2fba: and r8d, ebx
    *(bytes<0>*)<sym> = t1014;

    // 0x1418a2fbd: lea edi, [r10 + 0x10]
    *(bytes<0>*)<sym> = t1015;

    // 0x1418a2fc1: and edi, ebx
    *(bytes<0>*)<sym> = t1016;

    // 0x1418a2fcd: mov r10d, r9d
    *(bytes<0>*)<sym> = t1017;

    // 0x1418a2fd0: and r10d, ebx
    *(bytes<0>*)<sym> = t1018;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = t1019;

    // 0x1418a2fd6: adc r9d, 0
    *(bytes<0>*)<sym> = t1020;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10637;

    // 0x1418a2ff3: and ebx, r9d
    *(bytes<0>*)<sym> = t1021;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = t1022;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t1023;
    *(uint8_t*)0x7fff001fee46 = t1024;
    *(uint8_t*)0x7fff001fee45 = t1025;
    *(uint8_t*)0x7fff001fee44 = t1026;
    *(uint8_t*)0x7fff001fee43 = t1027;
    *(uint8_t*)0x7fff001fee42 = t1028;
    *(uint8_t*)0x7fff001fee41 = t1029;
    *(uint64_t*)0x7fff001fee40 = v10689;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t1030;
    *(uint8_t*)0x7fff001fee4e = t1031;
    *(uint8_t*)0x7fff001fee4d = t1032;
    *(uint8_t*)0x7fff001fee4c = t1033;
    *(uint8_t*)0x7fff001fee4b = t1034;
    *(uint8_t*)0x7fff001fee4a = t1035;
    *(uint8_t*)0x7fff001fee49 = t1036;
    *(uint64_t*)0x7fff001fee48 = v10702;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t1037;
    *(uint8_t*)0x7fff001fee76 = t1038;
    *(uint8_t*)0x7fff001fee75 = t1039;
    *(uint8_t*)0x7fff001fee74 = t1040;
    *(uint8_t*)0x7fff001fee73 = t1041;
    *(uint8_t*)0x7fff001fee72 = t1042;
    *(uint8_t*)0x7fff001fee71 = t1043;
    *(uint64_t*)0x7fff001fee70 = v10138;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t1044;
    *(uint8_t*)0x7fff001feeee = t1045;
    *(uint8_t*)0x7fff001feeed = t1046;
    *(uint8_t*)0x7fff001feeec = t1047;
    *(uint8_t*)0x7fff001feeeb = t1048;
    *(uint8_t*)0x7fff001feeea = t1049;
    *(uint8_t*)0x7fff001feee9 = t1050;
    *(uint64_t*)0x7fff001feee8 = v10199;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t1051;
    *(uint8_t*)0x7fff001fef2e = t1052;
    *(uint8_t*)0x7fff001fef2d = t1053;
    *(uint8_t*)0x7fff001fef2c = t1054;
    *(uint8_t*)0x7fff001fef2b = t1055;
    *(uint8_t*)0x7fff001fef2a = t1056;
    *(uint8_t*)0x7fff001fef29 = t1057;
    *(uint64_t*)0x7fff001fef28 = v10737;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1058;
    *(uint8_t*)0x7fff001fef36 = t1059;
    *(uint8_t*)0x7fff001fef35 = t1060;
    *(uint8_t*)0x7fff001fef34 = t1061;
    *(uint8_t*)0x7fff001fef33 = t1062;
    *(uint8_t*)0x7fff001fef32 = t1063;
    *(uint8_t*)0x7fff001fef31 = t1064;
    *(uint64_t*)0x7fff001fef30 = v10522;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t1065;
    *(uint8_t*)0x7fff001fef66 = t1066;
    *(uint8_t*)0x7fff001fef65 = t1067;
    *(uint8_t*)0x7fff001fef64 = t1068;
    *(uint8_t*)0x7fff001fef63 = t1069;
    *(uint8_t*)0x7fff001fef62 = t1070;
    *(uint8_t*)0x7fff001fef61 = t1071;
    *(uint64_t*)0x7fff001fef60 = v10540;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1072;
    *(uint8_t*)0x7fff001fefb6 = t1073;
    *(uint8_t*)0x7fff001fefb5 = t1074;
    *(uint8_t*)0x7fff001fefb4 = t1075;
    *(uint8_t*)0x7fff001fefb3 = t1076;
    *(uint8_t*)0x7fff001fefb2 = t1077;
    *(uint8_t*)0x7fff001fefb1 = t1078;
    *(uint64_t*)0x7fff001fefb0 = v10562;

    // 0x1418a3054: movzx ecx, r15w
    *(bytes<0>*)<sym> = t1079;
    *(bytes<0>*)<sym> = t1080;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1081;
    *(uint8_t*)0x7fff001fefde = t1082;
    *(uint8_t*)0x7fff001fefdd = t1083;
    *(uint8_t*)0x7fff001fefdc = t1084;
    *(uint8_t*)0x7fff001fefdb = t1085;
    *(uint8_t*)0x7fff001fefda = t1086;
    *(uint8_t*)0x7fff001fefd9 = t1087;
    *(uint64_t*)0x7fff001fefd8 = v10934;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t1088;
    *(uint8_t*)0x7fff001fefe6 = t1089;
    *(uint8_t*)0x7fff001fefe5 = t1090;
    *(uint8_t*)0x7fff001fefe4 = t1091;
    *(uint8_t*)0x7fff001fefe3 = t1092;
    *(uint8_t*)0x7fff001fefe2 = t1093;
    *(uint8_t*)0x7fff001fefe1 = t1094;
    *(uint64_t*)0x7fff001fefe0 = v11027;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t1095;
    *(uint8_t*)0x7fff001fefee = t1096;
    *(uint8_t*)0x7fff001fefed = t1097;
    *(uint8_t*)0x7fff001fefec = t1098;
    *(uint8_t*)0x7fff001fefeb = t1099;
    *(uint8_t*)0x7fff001fefea = t1100;
    *(uint8_t*)0x7fff001fefe9 = t1101;
    *(uint64_t*)0x7fff001fefe8 = v11122;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t1102;
    *(uint8_t*)0x7fff001feff6 = t1103;
    *(uint8_t*)0x7fff001feff5 = t1104;
    *(uint8_t*)0x7fff001feff4 = t1105;
    *(uint8_t*)0x7fff001feff3 = t1106;
    *(uint8_t*)0x7fff001feff2 = t1107;
    *(uint8_t*)0x7fff001feff1 = t1108;
    *(uint64_t*)0x7fff001feff0 = v11155;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1109;
    *(uint8_t*)0x7fff001feff6 = t1110;
    *(uint8_t*)0x7fff001feff5 = t1111;
    *(uint8_t*)0x7fff001feff4 = t1112;
    *(uint8_t*)0x7fff001feff3 = t1113;
    *(uint8_t*)0x7fff001feff2 = t1114;
    *(uint8_t*)0x7fff001feff1 = t1115;
    *(uint64_t*)0x7fff001feff0 = v11392;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1116;
    *(uint8_t*)0x7fff001fefee = t1117;
    *(uint8_t*)0x7fff001fefed = t1118;
    *(uint8_t*)0x7fff001fefec = t1119;
    *(uint8_t*)0x7fff001fefeb = t1120;
    *(uint8_t*)0x7fff001fefea = t1121;
    *(uint8_t*)0x7fff001fefe9 = t1122;
    *(uint64_t*)0x7fff001fefe8 = v11400;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1123;
    *(uint8_t*)0x7fff001fefe6 = t1124;
    *(uint8_t*)0x7fff001fefe5 = t1125;
    *(uint8_t*)0x7fff001fefe4 = t1126;
    *(uint8_t*)0x7fff001fefe3 = t1127;
    *(uint8_t*)0x7fff001fefe2 = t1128;
    *(uint8_t*)0x7fff001fefe1 = t1129;
    *(uint64_t*)0x7fff001fefe0 = v11432;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1130;
    *(uint8_t*)0x7fff001fefde = t1131;
    *(uint8_t*)0x7fff001fefdd = t1132;
    *(uint8_t*)0x7fff001fefdc = t1133;
    *(uint8_t*)0x7fff001fefdb = t1134;
    *(uint8_t*)0x7fff001fefda = t1135;
    *(uint8_t*)0x7fff001fefd9 = t1136;
    *(uint64_t*)0x7fff001fefd8 = v11430;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t1137;
    *(uint8_t*)0x7fff001fefa6 = t1138;
    *(uint8_t*)0x7fff001fefa5 = t1139;
    *(uint8_t*)0x7fff001fefa4 = t1140;
    *(uint8_t*)0x7fff001fefa3 = t1141;
    *(uint8_t*)0x7fff001fefa2 = t1142;
    *(uint8_t*)0x7fff001fefa1 = t1143;
    *(uint64_t*)0x7fff001fefa0 = v11514;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t1144;
    *(uint8_t*)0x7fff001fef9e = t1145;
    *(uint8_t*)0x7fff001fef9d = t1146;
    *(uint8_t*)0x7fff001fef9c = t1147;
    *(uint8_t*)0x7fff001fef9b = t1148;
    *(uint8_t*)0x7fff001fef9a = t1149;
    *(uint8_t*)0x7fff001fef99 = t1150;
    *(uint64_t*)0x7fff001fef98 = v11551;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t1151;
    *(uint8_t*)0x7fff001fef96 = t1152;
    *(uint8_t*)0x7fff001fef95 = t1153;
    *(uint8_t*)0x7fff001fef94 = t1154;
    *(uint8_t*)0x7fff001fef93 = t1155;
    *(uint8_t*)0x7fff001fef92 = t1156;
    *(uint8_t*)0x7fff001fef91 = t1157;
    *(uint64_t*)0x7fff001fef90 = v11564;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1158;
```
