# Devirtualized pseudocode — chain adll_18221bd5e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221bd5e` |
| seed | `0x91f8c64d034b9e55` |
| insns_emulated | `1411` |
| expected_insns | `1350` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1822231db` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1229 |
| raw mem_writes | 1696 |
| stmts after lifting | 2925 |
| constant-only writes before fold | 1382 |
| constant-only writes after fold  | 1382 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 972 |
| CSE duplicate RHS avoided | 42 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff050
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2665), 0x1)
    t2 = (v3770 ^ v3766)
    t3 = (v3772 * v3766)
    t4 = (v3783 >> 0x3c)
    t5 = (v3792 >> 0x20)
    t6 = (v3794 >> (zext<64>(extract<7:0>(v3785)) & 0x3f))
    t7 = (v3801 ^ v3779)
    t8 = (v3817 ^ v3815)
    t9 = (v3819 * v3815)
   t10 = (v3830 >> 0x3c)
   t11 = (v3839 >> 0x20)
   t12 = (v3841 >> (zext<64>(extract<7:0>(v3832)) & 0x3f))
   t13 = (v3808 * v3766)
   t14 = (v3848 ^ v3826)
   t15 = (v3859 * v3815)
   t16 = (v3866 ^ v3855)
   t17 = (v3879 ^ v3877)
   t18 = (v3881 * v3877)
   t19 = (v3892 >> 0x3c)
   t20 = (v3901 >> 0x20)
   t21 = (v3903 >> (zext<64>(extract<7:0>(v3894)) & 0x3f))
   t22 = (v3917 ^ v3870)
   t23 = (v3910 ^ v3888)
   t24 = (v3926 * v3877)
   t25 = (v3933 ^ v3855)
   t26 = (v3944 ^ v3937)
   t27 = (v3946 | v3919)
   t28 = concat(extract<63:8>(v3937), ((v3992 == 1) ? 0x1 : 0x0))
   t29 = (v3998 ^ v3996)
   t30 = (v4011 * v3996)
   t31 = (v4022 >> 0x3c)
   t32 = (v4031 >> 0x20)
   t33 = (v4033 >> (zext<64>(extract<7:0>(v4024)) & 0x3f))
   t34 = (v4040 ^ v4018)
   t35 = (v4060 * v3996)
   t36 = concat(0x0, (0x1 & ((v3992 == 1) ? 0x1 : 0x0)))
   t37 = (v4067 ^ v3855)
   t38 = concat(0x0, ((v4093 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4100)
   t40 = zext<?>(v4103)
   t41 = (v3768 ^ v4124)
   t42 = (v4126 * v4124)
   t43 = (v4137 >> 0x3c)
   t44 = (v4146 >> 0x20)
   t45 = (v4148 >> (zext<64>(extract<7:0>(v4139)) & 0x3f))
   t46 = (v4155 ^ v4133)
   t47 = (v4162 * v4124)
   t48 = (v4169 ^ v3855)
   t49 = (v4188 - v4180)
   t50 = (v4198 + v4190)
   t51 = (v4200 * v4111)
   t52 = (v4216 ^ v4212)
   t53 = (v4218 * v4212)
   t54 = (v4229 >> 0x3c)
   t55 = (v4238 >> 0x20)
   t56 = (v4240 >> (zext<64>(extract<7:0>(v4231)) & 0x3f))
   t57 = (v4208 + v4180)
   t58 = (v4247 ^ v4225)
   t59 = (v4262 * v4212)
   t60 = (v4275 ^ v4273)
   t61 = (v4279 * v4273)
   t62 = (v4290 >> 0x3c)
   t63 = (v4299 >> 0x20)
   t64 = (v4301 >> (zext<64>(extract<7:0>(v4292)) & 0x3f))
   t65 = (v4308 ^ v4286)
   t66 = (v4315 * v4273)
   t67 = (v4322 ^ v4269)
   t68 = (v4333 ^ v4326)
   t69 = (v4344 ^ v4342)
   t70 = (v4346 * v4342)
   t71 = (v4357 >> 0x3c)
   t72 = (v4366 >> 0x20)
   t73 = (v4368 >> (zext<64>(extract<7:0>(v4359)) & 0x3f))
   t74 = (v4375 ^ v4353)
   t75 = (v4382 * v4342)
   t76 = (v4389 ^ v4269)
   t77 = (v4402 ^ v4400)
   t78 = (v4406 * v4400)
   t79 = (v4417 >> 0x3c)
   t80 = (v4426 >> 0x20)
   t81 = (v4428 >> (zext<64>(extract<7:0>(v4419)) & 0x3f))
   t82 = (v4442 ^ v4393)
   t83 = (v4444 | v4335)
   t84 = (v4435 ^ v4413)
   t85 = (v4458 * v4400)
   t86 = (v4465 ^ v4269)
   t87 = (v4476 ^ v4469)
   t88 = (v4498 - v4254)
   t89 = (v4478 | v4451)
   t90 = concat(0x0, ((v4537 == 1) ? 0x1 : 0x0))
   t91 = (v4543 ^ v4541)
   t92 = (v4545 * v4541)
   t93 = (v4556 >> 0x3c)
   t94 = (v4565 >> 0x20)
   t95 = (v4567 >> (zext<64>(extract<7:0>(v4558)) & 0x3f))
   t96 = zext<?>(v4581)
   t97 = (v4574 ^ v4552)
   t98 = (v4600 * v4541)
   t99 = (v4607 ^ v4269)
  t100 = (v4611 - v4254)
  t101 = (v4618 - v4521)
  t102 = (v4634 + v4626)
  t103 = (v4636 * v4582)
  t104 = concat(extract<63:8>(v4582), 0x1)
  t105 = (v4521 + v4842)
  t106 = (v4859 + v4254)
  t107 = (v4869 - v4861)
  t108 = (v5054 - v4254)
  t109 = (v5056 - v4521)
  t110 = (v5064 - v4842)
  t111 = (v5072 - v4892)
  t112 = (v5088 + v5080)
  t113 = (v4861 + v2792)
  t114 = (v5098 + v4892)
  t115 = (v5114 + v5106)
  t116 = (v5214 + v4173)
  t117 = (v5216 * v4104)
  t118 = (v5228 - v5224)
  t119 = (v5047 - v5224)
  t120 = (v5244 - v5240)
  t121 = (v5260 + v5252)
  t122 = (v5283 | v5276)
  t123 = (v5299 - v5297)
  t124 = (v5301 * v5290)
  t125 = (v5309 + v5297)
  t126 = -(v5297)
  t127 = (v5323 * v5290)
  t128 = (v5331 + v5297)
  t129 = (v5345 * v5290)
  t130 = (v5448 * v5290)
  t131 = (v5466 + v5474)
  t132 = (v5508 - v5510)
  t133 = (v5520 + v5512)
  t134 = (v5522 * v5290)
  t135 = (v5536 + v5530)
  t136 = (v5629 + v5224)
  t137 = (v5637 + v5240)
  t138 = (v5655 + v5653)
  t139 = (v5684 | v3955)
  t140 = (v5693 | v4508)
  t141 = (v5702 * v5686)
  t142 = (v5712 * v5708)
  t143 = (v5724 + v5720)
  t144 = (v5726 * v5695)
  t145 = (v5720 - v5734)
  t146 = (v5746 + v5738)
  t147 = (v5704 + v5627)
  t148 = (v5760 + v5734)
  t149 = (v5768 + v5756)
  t150 = (v5784 + v5776)
  t151 = (v5786 + v5128)
  t152 = zext<?>(v5872)
  t153 = zext<?>(v5933)
  t154 = zext<?>(v6024)
  t155 = zext<?>(v6085)
  t156 = zext<?>(v6206)
  t157 = zext<?>(v6417)
  t158 = zext<?>(v6448)
  t159 = zext<?>(v6509)
  t160 = zext<?>(v6540)
  t161 = zext<?>(v6601)
  t162 = (v6654 + v6652)
  t163 = (v6675 + v6652)
  t164 = (v6656 + 0x17fffbd3d)
  t165 = (v6704 + v6696)
  t166 = (v6781 ^ v6779)
  t167 = (v6800 - v6783)
  t168 = (v6810 + v6802)
  t169 = concat(extract<63:8>(v5818), (((~(v6824) & ~(v6828)) == 1) ? 0x1 : 0x0))
  t170 = concat(0x0, (((~(v6847) & ~(v6851)) == 1) ? 0x1 : 0x0))
  t171 = concat(0x0, ((v6877 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v6896)
  t173 = concat(extract<63:8>(v6897), (((v6877 == 1) ? 0x1 : 0x0) | (((~(v6824) & ~(v6828)) == 1) ? 0x1 : 0x0)))
  t174 = zext<?>(v6907)
  t175 = (v6812 * v6908)
  t176 = (v6783 + v6777)
  t177 = (v6914 + v6910)
  t178 = (v6988 ^ v6779)
  t179 = (v6997 - v6990)
  t180 = (v7007 + v6999)
  t181 = (v7009 * v6908)
  t182 = (v6990 + v6777)
  t183 = (v7021 + v7017)
  t184 = (v7052 ^ v6779)
  t185 = (v7061 - v7054)
  t186 = (v7071 + v7063)
  t187 = (v7073 * v6908)
  t188 = (v7054 + v6777)
  t189 = (v7085 + v7081)
  t190 = (v7101 ^ v6779)
  t191 = (v7110 + v7103)
  t192 = (v7133 ^ v6779)
  t193 = (v7142 - v7135)
  t194 = (v7152 + v7144)
  t195 = (v7154 * v6908)
  t196 = (v7135 + v6777)
  t197 = (v7166 + v7162)
  t198 = (v7195 ^ v6779)
  t199 = (v7204 - v7197)
  t200 = (v7214 + v7206)
  t201 = (v7216 * v6908)
  t202 = (v7197 + v6777)
  t203 = (v7239 + v7224)
  t204 = (v7255 ^ v6779)
  t205 = (v6792 - v7257)
  t206 = (v7272 + v7264)
  t207 = (v7274 * v6908)
  t208 = (v7257 + v6777)
  t209 = (v7286 + v7282)
  t210 = (v7304 ^ v7302)
  t211 = (v7306 * v7302)
  t212 = (v7317 >> 0x3c)
  t213 = (v7326 >> 0x20)
  t214 = (v7328 >> (zext<64>(extract<7:0>(v7319)) & 0x3f))
  t215 = (v7335 ^ v7313)
  t216 = (v7351 ^ v7349)
  t217 = (v7353 * v7349)
  t218 = (v7364 >> 0x3c)
  t219 = (v7373 >> 0x20)
  t220 = (v7375 >> (zext<64>(extract<7:0>(v7366)) & 0x3f))
  t221 = (v7342 * v7302)
  t222 = (v7382 ^ v7360)
  t223 = (v7393 * v7349)
  t224 = (v7389 ^ v7400)
  t225 = (v7413 ^ v7411)
  t226 = (v7417 * v7411)
  t227 = (v7428 >> 0x3c)
  t228 = (v7437 >> 0x20)
  t229 = (v7439 >> (zext<64>(extract<7:0>(v7430)) & 0x3f))
  t230 = (v7453 + v7404)
  t231 = (v7446 ^ v7424)
  t232 = (v7463 * v7411)
  t233 = (v7470 ^ v7400)
  t234 = (v7481 ^ v7474)
  t235 = (v7492 ^ v7490)
  t236 = (v7505 * v7490)
  t237 = (v7516 >> 0x3c)
  t238 = (v7525 >> 0x20)
  t239 = (v7527 >> (zext<64>(extract<7:0>(v7518)) & 0x3f))
  t240 = (v7534 ^ v7512)
  t241 = (v7541 * v7490)
  t242 = (v7548 ^ v7400)
  t243 = (v7559 ^ v7552)
  t244 = (v7561 | v7483)
  t245 = concat(0x0, ((v7580 == 1) ? 0x1 : 0x0))
  t246 = (v7586 ^ v7584)
  t247 = (v7588 * v7584)
  t248 = (v7599 >> 0x3c)
  t249 = (v7608 >> 0x20)
  t250 = (v7610 >> (zext<64>(extract<7:0>(v7601)) & 0x3f))
  t251 = (v7617 ^ v7595)
  t252 = (v7637 * v7584)
  t253 = (v7644 ^ v7400)
  t254 = concat(0x0, ((v7670 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v7674)
  t256 = (v7675 * v7455)
  t257 = concat(0x0, (((~(v7708) & ~(v7712)) == 1) ? 0x1 : 0x0))
  t258 = (v7720 ^ v7716)
  t259 = (v7722 * v7716)
  t260 = (v7733 >> 0x3c)
  t261 = (v7742 >> 0x20)
  t262 = (v7744 >> (zext<64>(extract<7:0>(v7735)) & 0x3f))
  t263 = (v7751 ^ v7729)
  t264 = (v7767 ^ v7765)
  t265 = (v7769 * v7765)
  t266 = (v7780 >> 0x3c)
  t267 = (v7789 >> 0x20)
  t268 = (v7791 >> (zext<64>(extract<7:0>(v7782)) & 0x3f))
  t269 = (v7758 * v7716)
  t270 = (v7798 ^ v7776)
  t271 = (v7809 * v7765)
  t272 = (v7816 ^ v7805)
  t273 = (v7829 ^ v7827)
  t274 = (v7831 * v7827)
  t275 = (v7842 >> 0x3c)
  t276 = (v7851 >> 0x20)
  t277 = (v7853 >> (zext<64>(extract<7:0>(v7844)) & 0x3f))
  t278 = (v7867 ^ v7820)
  t279 = (v7860 ^ v7838)
  t280 = (v7876 * v7827)
  t281 = (v7883 ^ v7805)
  t282 = (v7894 ^ v7887)
  t283 = zext<?>(v7903)
  t284 = zext<?>(v7906)
  t285 = (v7925 - v7682)
  t286 = (v7927 * v7907)
  t287 = (v7896 | v7869)
  t288 = concat(extract<63:8>(v7887), ((v7944 == 1) ? 0x1 : 0x0))
  t289 = (v7950 ^ v7948)
  t290 = (v7963 * v7948)
  t291 = (v7974 >> 0x3c)
  t292 = (v7983 >> 0x20)
  t293 = (v7985 >> (zext<64>(extract<7:0>(v7976)) & 0x3f))
  t294 = (v7992 ^ v7970)
  t295 = (v8012 * v7948)
  t296 = concat(0x0, ((((~(v7708) & ~(v7712)) == 1) ? 0x1 : 0x0) & ((v7944 == 1) ? 0x1 : 0x0)))
  t297 = (v8019 ^ v7805)
  t298 = concat(0x0, ((v8045 == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v8052)
  t300 = zext<?>(v8055)
  t301 = (v7718 ^ v8076)
  t302 = (v8078 * v8076)
  t303 = (v8089 >> 0x3c)
  t304 = (v8098 >> 0x20)
  t305 = (v8100 >> (zext<64>(extract<7:0>(v8091)) & 0x3f))
  t306 = (v8107 ^ v8085)
  t307 = (v8114 * v8076)
  t308 = (v8121 ^ v7805)
  t309 = (v7935 + v7682)
  t310 = (v8140 - v8132)
  t311 = (v8150 + v8142)
  t312 = (v8152 * v8063)
  t313 = (v8168 ^ v8164)
  t314 = (v8170 * v8164)
  t315 = (v8181 >> 0x3c)
  t316 = (v8190 >> 0x20)
  t317 = (v8192 >> (zext<64>(extract<7:0>(v8183)) & 0x3f))
  t318 = (v8160 + v8132)
  t319 = (v8199 ^ v8177)
  t320 = (v8214 * v8164)
  t321 = (v8227 ^ v8225)
  t322 = (v8231 * v8225)
  t323 = (v8242 >> 0x3c)
  t324 = (v8251 >> 0x20)
  t325 = (v8253 >> (zext<64>(extract<7:0>(v8244)) & 0x3f))
  t326 = (v8260 ^ v8238)
  t327 = (v8267 * v8225)
  t328 = (v8274 ^ v8221)
  t329 = (v8285 ^ v8278)
  t330 = (v8296 ^ v8294)
  t331 = (v8298 * v8294)
  t332 = (v8309 >> 0x3c)
  t333 = (v8318 >> 0x20)
  t334 = (v8320 >> (zext<64>(extract<7:0>(v8311)) & 0x3f))
  t335 = (v8327 ^ v8305)
  t336 = (v8334 * v8294)
  t337 = (v8341 ^ v8221)
  t338 = (v8354 ^ v8352)
  t339 = (v8358 * v8352)
  t340 = (v8369 >> 0x3c)
  t341 = (v8378 >> 0x20)
  t342 = (v8380 >> (zext<64>(extract<7:0>(v8371)) & 0x3f))
  t343 = (v8394 ^ v8345)
  t344 = (v8396 | v8287)
  t345 = (v8387 ^ v8365)
  t346 = (v8410 * v8352)
  t347 = (v8417 ^ v8221)
  t348 = (v8428 ^ v8421)
  t349 = zext<?>(v8439)
  t350 = concat(extract<63:8>(v8440), (extract<7:0>(v8437) & (((~(v6847) & ~(v6851)) == 1) ? 0x1 : 0x0)))
  t351 = (v8451 - v8206)
  t352 = zext<?>(v8462)
  t353 = (v8453 * v8463)
  t354 = (v8430 | v8403)
  t355 = concat(0x0, ((v8492 == 1) ? 0x1 : 0x0))
  t356 = (v8498 ^ v8496)
  t357 = (v8500 * v8496)
  t358 = (v8511 >> 0x3c)
  t359 = (v8520 >> 0x20)
  t360 = (v8522 >> (zext<64>(extract<7:0>(v8513)) & 0x3f))
  t361 = zext<?>(v8536)
  t362 = (v8529 ^ v8507)
  t363 = (v8555 * v8496)
  t364 = (v8562 ^ v8221)
  t365 = (v8566 - v8206)
  t366 = (v8573 - v8476)
  t367 = (v8589 + v8581)
  t368 = (v8603 ^ v8599)
  t369 = (v8605 * v8599)
  t370 = (v8616 >> 0x3c)
  t371 = (v8625 >> 0x20)
  t372 = (v8627 >> (zext<64>(extract<7:0>(v8618)) & 0x3f))
  t373 = (v8643 ^ v8641)
  t374 = (v8645 * v8641)
  t375 = (v8656 >> 0x3c)
  t376 = (v8676 >> 0x20)
  t377 = (v8678 >> (zext<64>(extract<7:0>(v8658)) & 0x3f))
  t378 = (v8634 ^ v8612)
  t379 = (v8692 * v8599)
  t380 = (v8685 ^ v8652)
  t381 = (v8703 * v8641)
  t382 = (v8710 ^ v8699)
  t383 = (v8721 ^ v8714)
  t384 = (v8732 ^ v8730)
  t385 = (v8734 * v8730)
  t386 = (v8745 >> 0x3c)
  t387 = (v8754 >> 0x20)
  t388 = (v8756 >> (zext<64>(extract<7:0>(v8747)) & 0x3f))
  t389 = (v8763 ^ v8741)
  t390 = (v8770 * v8730)
  t391 = (v8777 ^ v8699)
  t392 = (v8788 ^ v8781)
  t393 = (v8591 * v8537)
  t394 = zext<?>(v8803)
  t395 = concat(extract<63:8>(v8537), (((~(v6824) & ~(v6828)) == 1) ? 0x1 : 0x0))
  t396 = concat(extract<63:8>(v8804), (extract<7:0>(v8801) & (((~(v6824) & ~(v6828)) == 1) ? 0x1 : 0x0)))
  t397 = (v8476 + v8797)
  t398 = (v8815 + v8206)
  t399 = (v8825 - v8817)
  t400 = zext<?>(v8836)
  t401 = (v8827 * v8837)
  t402 = (v8790 | v8723)
  t403 = concat(extract<63:8>(v8804), ((v8859 == 1) ? 0x1 : 0x0))
  t404 = (v8601 ^ v8863)
  t405 = (v8867 * v8863)
  t406 = (v8878 >> 0x3c)
  t407 = (v8887 >> 0x20)
  t408 = (v8889 >> (zext<64>(extract<7:0>(v8880)) & 0x3f))
  t409 = (v8896 ^ v8874)
  t410 = (v8903 * v8863)
  t411 = concat(extract<63:8>(v8804), (((v8859 == 1) ? 0x1 : 0x0) & (((~(v6824) & ~(v6828)) == 1) ? 0x1 : 0x0)))
  t412 = (v8910 ^ v8699)
  t413 = concat(0x0, ((v8943 == 1) ? 0x1 : 0x0))
  t414 = (v8865 ^ v8947)
  t415 = (v8949 * v8947)
  t416 = (v8960 >> 0x3c)
  t417 = (v8969 >> 0x20)
  t418 = (v8971 >> (zext<64>(extract<7:0>(v8962)) & 0x3f))
  t419 = zext<?>(v8986)
  t420 = zext<?>(v8989)
  t421 = (v8978 ^ v8956)
  t422 = (v8997 * v8947)
  t423 = (v9004 ^ v8699)
  t424 = (v9015 - v8206)
  t425 = (v9017 - v8476)
  t426 = (v9025 - v8797)
  t427 = (v9033 - v8850)
  t428 = (v9049 + v9041)
  t429 = (v8817 + v6738)
  t430 = (v9059 + v8850)
  t431 = (v9075 + v9067)
  t432 = (v9051 * v8990)
  t433 = (v9077 + v9085)
  t434 = (v9108 ^ v9110)
  t435 = (v9119 ^ v9110)
  t436 = (v9139 ^ v9110)
  t437 = (v9148 ^ v9110)
  t438 = concat(extract<63:8>(v9110), ~(extract<7:0>(v9110)))
  t439 = zext<?>(v9160)
  t440 = zext<?>(v9163)
  t441 = (v9164 | v6883)
  t442 = (v9178 + v8125)
  t443 = (v9180 * v8056)
  t444 = (v9192 - v9188)
  t445 = (v9194 * v9202)
  t446 = (v9008 - v9188)
  t447 = (v9208 - v9204)
  t448 = (v9224 + v9216)
  t449 = (v9226 * v8990)
  t450 = (v9238 | v9202)
  t451 = (v9171 | v8537)
  t452 = (v9247 | v9240)
  t453 = (v9263 - v9261)
  t454 = (v9265 * v9254)
  t455 = (v9273 + v9261)
  t456 = (v9285 - v9261)
  t457 = (v9287 * v9254)
  t458 = (v9295 + v9261)
  t459 = (v9261 - v9307)
  t460 = (v9309 * v9254)
  t461 = (v9317 + v9307)
  t462 = (v9359 * v9254)
  t463 = (v9367 + v9357)
  t464 = (v9392 - v9390)
  t465 = (v9394 - v9112)
  t466 = (v9410 + v9402)
  t467 = (v9112 + v9390)
  t468 = (v9428 + v9420)
  t469 = (v9412 * v9254)
  t470 = (v9430 + v9438)
  t471 = (v9472 - v9474)
  t472 = (v9484 + v9476)
  t473 = (v9486 * v9254)
  t474 = (v9498 + v9474)
  t475 = (v9500 + v9494)
  t476 = (v9150 - v9141)
  t477 = (v9546 + v9538)
  t478 = (v9556 + v9141)
  t479 = (v9548 * v9240)
  t480 = (v9558 + v9566)
  t481 = (v9589 + v9591)
  t482 = (v9593 + v9188)
  t483 = (v9601 + v9204)
  t484 = (v9619 + v9617)
  t485 = (v9621 + v9234)
  t486 = (v9648 | v7907)
  t487 = (v9657 | v8463)
  t488 = (v9666 * v9650)
  t489 = (v9676 * v9672)
  t490 = (v9688 + v9684)
  t491 = (v9690 * v9659)
  t492 = (v9684 - v9698)
  t493 = (v9710 + v9702)
  t494 = (v9712 * v9240)
  t495 = (v9668 + v9591)
  t496 = (v9724 + v9698)
  t497 = (v9732 + v9720)
  t498 = (v9748 + v9740)
  t499 = (v9750 + v9089)
  t500 = extract<63:56>(v2056)
  t501 = extract<55:48>(v2056)
  t502 = extract<47:40>(v2056)
  t503 = extract<39:32>(v2056)
  t504 = extract<31:24>(v2056)
  t505 = extract<23:16>(v2056)
  t506 = extract<15:8>(v2056)
  t507 = extract<63:56>(v2055)
  t508 = extract<55:48>(v2055)
  t509 = extract<47:40>(v2055)
  t510 = extract<39:32>(v2055)
  t511 = extract<31:24>(v2055)
  t512 = extract<23:16>(v2055)
  t513 = extract<15:8>(v2055)
  t514 = extract<63:56>(v2049)
  t515 = extract<55:48>(v2049)
  t516 = extract<47:40>(v2049)
  t517 = extract<39:32>(v2049)
  t518 = extract<31:24>(v2049)
  t519 = extract<23:16>(v2049)
  t520 = extract<15:8>(v2049)
  t521 = extract<63:56>(v2053)
  t522 = extract<55:48>(v2053)
  t523 = extract<47:40>(v2053)
  t524 = extract<39:32>(v2053)
  t525 = extract<31:24>(v2053)
  t526 = extract<23:16>(v2053)
  t527 = extract<15:8>(v2053)
  t528 = extract<63:56>(v2054)
  t529 = extract<55:48>(v2054)
  t530 = extract<47:40>(v2054)
  t531 = extract<39:32>(v2054)
  t532 = extract<31:24>(v2054)
  t533 = extract<23:16>(v2054)
  t534 = extract<15:8>(v2054)
  t535 = extract<63:56>(v2050)
  t536 = extract<55:48>(v2050)
  t537 = extract<47:40>(v2050)
  t538 = extract<39:32>(v2050)
  t539 = extract<31:24>(v2050)
  t540 = extract<23:16>(v2050)
  t541 = extract<15:8>(v2050)
  t542 = extract<63:56>(v2059)
  t543 = extract<55:48>(v2059)
  t544 = extract<47:40>(v2059)
  t545 = extract<39:32>(v2059)
  t546 = extract<31:24>(v2059)
  t547 = extract<23:16>(v2059)
  t548 = extract<15:8>(v2059)
  t549 = extract<63:56>(v2058)
  t550 = extract<55:48>(v2058)
  t551 = extract<47:40>(v2058)
  t552 = extract<39:32>(v2058)
  t553 = extract<31:24>(v2058)
  t554 = extract<23:16>(v2058)
  t555 = extract<15:8>(v2058)
  t556 = extract<63:56>(v2057)
  t557 = extract<55:48>(v2057)
  t558 = extract<47:40>(v2057)
  t559 = extract<39:32>(v2057)
  t560 = extract<31:24>(v2057)
  t561 = extract<23:16>(v2057)
  t562 = extract<15:8>(v2057)
  t563 = extract<63:56>(v2048)
  t564 = extract<55:48>(v2048)
  t565 = extract<47:40>(v2048)
  t566 = extract<39:32>(v2048)
  t567 = extract<31:24>(v2048)
  t568 = extract<23:16>(v2048)
  t569 = extract<15:8>(v2048)
  t570 = extract<63:56>(v2051)
  t571 = extract<55:48>(v2051)
  t572 = extract<47:40>(v2051)
  t573 = extract<39:32>(v2051)
  t574 = extract<31:24>(v2051)
  t575 = extract<23:16>(v2051)
  t576 = extract<15:8>(v2051)
  t577 = extract<63:56>(v2805)
  t578 = extract<55:48>(v2805)
  t579 = extract<47:40>(v2805)
  t580 = extract<39:32>(v2805)
  t581 = extract<31:24>(v2805)
  t582 = extract<23:16>(v2805)
  t583 = extract<15:8>(v2805)
  t584 = extract<63:56>(v2996)
  t585 = extract<55:48>(v2996)
  t586 = extract<47:40>(v2996)
  t587 = extract<39:32>(v2996)
  t588 = extract<31:24>(v2996)
  t589 = extract<23:16>(v2996)
  t590 = extract<15:8>(v2996)
  t591 = extract<63:56>(v2994)
  t592 = extract<55:48>(v2994)
  t593 = extract<47:40>(v2994)
  t594 = extract<39:32>(v2994)
  t595 = extract<31:24>(v2994)
  t596 = extract<23:16>(v2994)
  t597 = extract<15:8>(v2994)
  t598 = (v4078 - v4085)
  t599 = (0x1 & ((v3992 == 1) ? 0x1 : 0x0))
  t600 = zext<?>(v4099)
  t601 = (extract<31:0>(v4097) & v4100)
  t602 = extract<63:56>(v4104)
  t603 = extract<55:48>(v4104)
  t604 = extract<47:40>(v4104)
  t605 = extract<39:32>(v4104)
  t606 = extract<31:24>(v4103)
  t607 = extract<23:16>(v4103)
  t608 = extract<15:8>(v4103)
  t609 = (0x1 & extract<31:0>(v4539))
  t610 = extract<63:56>(v4582)
  t611 = extract<55:48>(v4582)
  t612 = extract<47:40>(v4582)
  t613 = extract<39:32>(v4582)
  t614 = extract<31:24>(v4581)
  t615 = extract<23:16>(v4581)
  t616 = extract<15:8>(v4581)
  t617 = extract<63:56>(v5128)
  t618 = extract<55:48>(v5128)
  t619 = extract<47:40>(v5128)
  t620 = extract<39:32>(v5128)
  t621 = extract<31:24>(v5128)
  t622 = extract<23:16>(v5128)
  t623 = extract<15:8>(v5128)
  t624 = extract<63:56>(v5367)
  t625 = extract<55:48>(v5367)
  t626 = extract<47:40>(v5367)
  t627 = extract<39:32>(v5367)
  t628 = extract<31:24>(v5367)
  t629 = extract<23:16>(v5367)
  t630 = extract<15:8>(v5367)
  t631 = extract<63:56>(v5357)
  t632 = extract<55:48>(v5357)
  t633 = extract<47:40>(v5357)
  t634 = extract<39:32>(v5357)
  t635 = extract<31:24>(v5357)
  t636 = extract<23:16>(v5357)
  t637 = extract<15:8>(v5357)
  t638 = extract<63:56>(v5478)
  t639 = extract<55:48>(v5478)
  t640 = extract<47:40>(v5478)
  t641 = extract<39:32>(v5478)
  t642 = extract<31:24>(v5478)
  t643 = extract<23:16>(v5478)
  t644 = extract<15:8>(v5478)
  t645 = extract<63:56>(v5313)
  t646 = extract<55:48>(v5313)
  t647 = extract<47:40>(v5313)
  t648 = extract<39:32>(v5313)
  t649 = extract<31:24>(v5313)
  t650 = extract<23:16>(v5313)
  t651 = extract<15:8>(v5313)
  t652 = extract<63:56>(v5544)
  t653 = extract<55:48>(v5544)
  t654 = extract<47:40>(v5544)
  t655 = extract<39:32>(v5544)
  t656 = extract<31:24>(v5544)
  t657 = extract<23:16>(v5544)
  t658 = extract<15:8>(v5544)
  t659 = extract<63:56>(v5335)
  t660 = extract<55:48>(v5335)
  t661 = extract<47:40>(v5335)
  t662 = extract<39:32>(v5335)
  t663 = extract<31:24>(v5335)
  t664 = extract<23:16>(v5335)
  t665 = extract<15:8>(v5335)
  t666 = extract<63:56>(v5665)
  t667 = extract<55:48>(v5665)
  t668 = extract<47:40>(v5665)
  t669 = extract<39:32>(v5665)
  t670 = extract<31:24>(v5665)
  t671 = extract<23:16>(v5665)
  t672 = extract<15:8>(v5665)
  t673 = concat(v5564, v5565, v5566, v5567, v5568, v5569, v5570, v5571, v2588, v2589, v2590, v2591, v2592, v2593, v2594, v2595)
  t674 = concat(v5553, v5554, v5555, v5556, v5557, v5558, v5559, v5560, v5498, v5499, v5500, v5501, v5502, v5503, v5504, v5505)
  t675 = concat(v2462, v2463, v2464, v2465, v2466, v2467, v2468, v2469, v2443, v2444, v2445, v2446, v2447, v2448, v2449, v2450)
  t676 = concat(v2413, v2414, v2415, v2416, v2417, v2418, v2419, v2420, v5487, v5488, v5489, v5490, v5491, v5492, v5493, v5494)
  t677 = concat(v2334, v2335, v2336, v2337, v2338, v2339, v2340, v2341, v2315, v2316, v2317, v2318, v2319, v2320, v2321, v2322)
  t678 = concat(v5381, v5382, v5383, v5384, v5385, v5386, v5387, v5388, v2179, v2180, v2181, v2182, v2183, v2184, v2185, v2186)
  t679 = concat(v2187, v2188, v2189, v2190, v2191, v2192, v2193, v2194, v2168, v2169, v2170, v2171, v2172, v2173, v2174, v2175)
  t680 = concat(v2138, v2139, v2140, v2141, v2142, v2143, v2144, v2145, v2127, v2128, v2129, v2130, v2131, v2132, v2133, v2134)
  t681 = concat(v2116, v2117, v2118, v2119, v2120, v2121, v2122, v2123, v2097, v2098, v2099, v2100, v2101, v2102, v2103, v2104)
  t682 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5370, v5371, v5372, v5373, v5374, v5375, v5376, v5377)
  t683 = extract<63:56>(v6656)
  t684 = extract<55:48>(v6656)
  t685 = extract<47:40>(v6656)
  t686 = extract<39:32>(v6656)
  t687 = extract<31:24>(v6656)
  t688 = extract<23:16>(v6656)
  t689 = extract<15:8>(v6656)
  t690 = extract<63:56>(v6677)
  t691 = extract<55:48>(v6677)
  t692 = extract<47:40>(v6677)
  t693 = extract<39:32>(v6677)
  t694 = extract<31:24>(v6677)
  t695 = extract<23:16>(v6677)
  t696 = extract<15:8>(v6677)
  t697 = extract<63:56>(v5812)
  t698 = extract<55:48>(v5812)
  t699 = extract<47:40>(v5812)
  t700 = extract<39:32>(v5812)
  t701 = extract<31:24>(v5812)
  t702 = extract<23:16>(v5812)
  t703 = extract<15:8>(v5812)
  t704 = extract<63:56>(v6738)
  t705 = extract<55:48>(v6738)
  t706 = extract<47:40>(v6738)
  t707 = extract<39:32>(v6738)
  t708 = extract<31:24>(v6738)
  t709 = extract<23:16>(v6738)
  t710 = extract<15:8>(v6738)
  t711 = extract<63:56>(v6751)
  t712 = extract<55:48>(v6751)
  t713 = extract<47:40>(v6751)
  t714 = extract<39:32>(v6751)
  t715 = extract<31:24>(v6751)
  t716 = extract<23:16>(v6751)
  t717 = extract<15:8>(v6751)
  t718 = (v6779 - v6820)
  t719 = (v6779 - v6836)
  t720 = (v6779 - v6866)
  t721 = extract<31:0>(v6883)
  t722 = (((v6877 == 1) ? 0x1 : 0x0) | (((~(v6824) & ~(v6828)) == 1) ? 0x1 : 0x0))
  t723 = zext<?>(v6906)
  t724 = extract<63:56>(v6930)
  t725 = extract<55:48>(v6930)
  t726 = extract<47:40>(v6930)
  t727 = extract<39:32>(v6930)
  t728 = extract<31:24>(v6930)
  t729 = extract<23:16>(v6930)
  t730 = extract<15:8>(v6930)
  t731 = extract<63:56>(v6945)
  t732 = extract<55:48>(v6945)
  t733 = extract<47:40>(v6945)
  t734 = extract<39:32>(v6945)
  t735 = extract<31:24>(v6945)
  t736 = extract<23:16>(v6945)
  t737 = extract<15:8>(v6945)
  t738 = extract<63:56>(v7112)
  t739 = extract<55:48>(v7112)
  t740 = extract<47:40>(v7112)
  t741 = extract<39:32>(v7112)
  t742 = extract<31:24>(v7112)
  t743 = extract<23:16>(v7112)
  t744 = extract<15:8>(v7112)
  t745 = extract<63:56>(v7415)
  t746 = extract<55:48>(v7415)
  t747 = extract<47:40>(v7415)
  t748 = extract<39:32>(v7415)
  t749 = extract<31:24>(v7415)
  t750 = extract<23:16>(v7415)
  t751 = extract<15:8>(v7415)
  t752 = extract<63:56>(v6943)
  t753 = extract<55:48>(v6943)
  t754 = extract<47:40>(v6943)
  t755 = extract<39:32>(v6943)
  t756 = extract<31:24>(v6943)
  t757 = extract<23:16>(v6943)
  t758 = extract<15:8>(v6943)
  t759 = (v7648 - v7655)
  t760 = (extract<31:0>(v7672) & extract<31:0>(v7582))
  t761 = extract<63:56>(v6779)
  t762 = extract<55:48>(v6779)
  t763 = extract<47:40>(v6779)
  t764 = extract<39:32>(v6779)
  t765 = extract<31:24>(v6779)
  t766 = extract<23:16>(v6779)
  t767 = extract<15:8>(v6779)
  t768 = (v6779 - v7686)
  t769 = extract<31:0>(v6779)
  t770 = (v7903 & extract<31:0>(v7714))
  t771 = extract<63:56>(v7907)
  t772 = extract<55:48>(v7907)
  t773 = extract<47:40>(v7907)
  t774 = extract<39:32>(v7907)
  t775 = extract<31:24>(v7906)
  t776 = extract<23:16>(v7906)
  t777 = extract<15:8>(v7906)
  t778 = (v8030 - v8037)
  t779 = ((((~(v7708) & ~(v7712)) == 1) ? 0x1 : 0x0) & ((v7944 == 1) ? 0x1 : 0x0))
  t780 = zext<?>(v8051)
  t781 = (extract<31:0>(v8049) & v8052)
  t782 = extract<63:56>(v8056)
  t783 = extract<55:48>(v8056)
  t784 = extract<47:40>(v8056)
  t785 = extract<39:32>(v8056)
  t786 = extract<31:24>(v8055)
  t787 = extract<23:16>(v8055)
  t788 = extract<15:8>(v8055)
  t789 = extract<31:0>(v8437)
  t790 = (extract<7:0>(v8437) & (((~(v6847) & ~(v6851)) == 1) ? 0x1 : 0x0))
  t791 = zext<?>(v8461)
  t792 = extract<63:56>(v8463)
  t793 = extract<55:48>(v8463)
  t794 = extract<47:40>(v8463)
  t795 = extract<39:32>(v8463)
  t796 = extract<31:24>(v8462)
  t797 = extract<23:16>(v8462)
  t798 = extract<15:8>(v8462)
  t799 = (extract<31:0>(v8442) & extract<31:0>(v8494))
  t800 = extract<63:56>(v8537)
  t801 = extract<55:48>(v8537)
  t802 = extract<47:40>(v8537)
  t803 = extract<39:32>(v8537)
  t804 = extract<31:24>(v8536)
  t805 = extract<23:16>(v8536)
  t806 = extract<15:8>(v8536)
  t807 = extract<31:0>(v8801)
  t808 = (extract<7:0>(v8801) & (((~(v6824) & ~(v6828)) == 1) ? 0x1 : 0x0))
  t809 = zext<?>(v8835)
  t810 = extract<63:56>(v8837)
  t811 = extract<55:48>(v8837)
  t812 = extract<47:40>(v8837)
  t813 = extract<39:32>(v8837)
  t814 = extract<31:24>(v8836)
  t815 = extract<23:16>(v8836)
  t816 = extract<15:8>(v8836)
  t817 = (v8921 - v8928)
  t818 = (((v8859 == 1) ? 0x1 : 0x0) & (((~(v6824) & ~(v6828)) == 1) ? 0x1 : 0x0))
  t819 = zext<?>(v8985)
  t820 = (extract<31:0>(v8945) & v8986)
  t821 = extract<63:56>(v9089)
  t822 = extract<55:48>(v9089)
  t823 = extract<47:40>(v9089)
  t824 = extract<39:32>(v9089)
  t825 = extract<31:24>(v9089)
  t826 = extract<23:16>(v9089)
  t827 = extract<15:8>(v9089)
  t828 = extract<63:56>(v9121)
  t829 = extract<55:48>(v9121)
  t830 = extract<47:40>(v9121)
  t831 = extract<39:32>(v9121)
  t832 = extract<31:24>(v9121)
  t833 = extract<23:16>(v9121)
  t834 = extract<15:8>(v9121)
  t835 = ~(extract<7:0>(v9110))
  t836 = zext<?>(v9159)
  t837 = (v9160 & 0x1)
  t838 = extract<63:56>(v9331)
  t839 = extract<55:48>(v9331)
  t840 = extract<47:40>(v9331)
  t841 = extract<39:32>(v9331)
  t842 = extract<31:24>(v9331)
  t843 = extract<23:16>(v9331)
  t844 = extract<15:8>(v9331)
  t845 = extract<63:56>(v9321)
  t846 = extract<55:48>(v9321)
  t847 = extract<47:40>(v9321)
  t848 = extract<39:32>(v9321)
  t849 = extract<31:24>(v9321)
  t850 = extract<23:16>(v9321)
  t851 = extract<15:8>(v9321)
  t852 = extract<63:56>(v9371)
  t853 = extract<55:48>(v9371)
  t854 = extract<47:40>(v9371)
  t855 = extract<39:32>(v9371)
  t856 = extract<31:24>(v9371)
  t857 = extract<23:16>(v9371)
  t858 = extract<15:8>(v9371)
  t859 = extract<63:56>(v9442)
  t860 = extract<55:48>(v9442)
  t861 = extract<47:40>(v9442)
  t862 = extract<39:32>(v9442)
  t863 = extract<31:24>(v9442)
  t864 = extract<23:16>(v9442)
  t865 = extract<15:8>(v9442)
  t866 = extract<63:56>(v9277)
  t867 = extract<55:48>(v9277)
  t868 = extract<47:40>(v9277)
  t869 = extract<39:32>(v9277)
  t870 = extract<31:24>(v9277)
  t871 = extract<23:16>(v9277)
  t872 = extract<15:8>(v9277)
  t873 = extract<63:56>(v9508)
  t874 = extract<55:48>(v9508)
  t875 = extract<47:40>(v9508)
  t876 = extract<39:32>(v9508)
  t877 = extract<31:24>(v9508)
  t878 = extract<23:16>(v9508)
  t879 = extract<15:8>(v9508)
  t880 = extract<63:56>(v9299)
  t881 = extract<55:48>(v9299)
  t882 = extract<47:40>(v9299)
  t883 = extract<39:32>(v9299)
  t884 = extract<31:24>(v9299)
  t885 = extract<23:16>(v9299)
  t886 = extract<15:8>(v9299)
  t887 = extract<63:56>(v9570)
  t888 = extract<55:48>(v9570)
  t889 = extract<47:40>(v9570)
  t890 = extract<39:32>(v9570)
  t891 = extract<31:24>(v9570)
  t892 = extract<23:16>(v9570)
  t893 = extract<15:8>(v9570)
  t894 = extract<63:56>(v9629)
  t895 = extract<55:48>(v9629)
  t896 = extract<47:40>(v9629)
  t897 = extract<39:32>(v9629)
  t898 = extract<31:24>(v9629)
  t899 = extract<23:16>(v9629)
  t900 = extract<15:8>(v9629)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18227c68f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822d5f48: mov rbp, rsp
    rbp = v2770;

    // 0x1822d5f52: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822d5f5a: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x1822d5f72: mov r8, qword ptr [r12 + 0x148]
    r8 = v2484;

    // 0x1822d5f7a: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1822d5f99: mov rdx, rcx
    rdx = v2846;

    // 0x1822d5fb9: seta bl
    rbx = t1;

    // 0x1822d5ff7: imul rdi, rsi
    rdi = v2866;

    // 0x1822d6010: mov r15, qword ptr [r12 + 0x160]
    r15 = v2048;

    // 0x1822d6018: mov r11, qword ptr [r12 + 0x168]
    r11 = v2051;

    // 0x1822d6024: mov rbx, qword ptr [r12 + 0x188]
    rbx = v2598;

    // 0x1822d602c: mov rdx, qword ptr [r12 + 0x190]
    rdx = v2652;

    // 0x1822d605d: mov rdx, rcx
    rdx = v2846;

    // 0x1822d6070: imul rdi, rsi
    rdi = v3060;

    // 0x1822d6099: mov rdx, rcx
    rdx = v2846;

    // 0x1822d60ac: imul rdi, rsi
    rdi = v3124;

    // 0x1822d60eb: mov rdx, rcx
    rdx = v2846;

    // 0x1822d60fe: imul rdi, rsi
    rdi = v3205;

    // 0x1822d6123: mov rax, rcx
    rax = v2846;

    // 0x1822d6136: imul rdi, rsi
    rdi = v3267;

    // 0x1822d6161: imul rdi, rsi
    rdi = v3325;

    // 0x1822d6175: mov rsi, rbx
    rsi = v3009;

    // 0x1822d6178: xor rsi, rdi
    rsi = v3353;

    // 0x1822d617f: mov rcx, rsi
    rcx = v3364;

    // 0x1822d6186: mov r8, rsi
    r8 = v3364;

    // 0x1822d619d: mov r10, rbx
    r10 = v3009;

    // 0x1822d61a0: xor r10, r9
    r10 = v3400;

    // 0x1822d61a7: mov rcx, r10
    rcx = v3411;

    // 0x1822d61ae: mov rsi, r10
    rsi = v3411;

    // 0x1822d61d0: mov r10, rbx
    r10 = v3009;

    // 0x1822d61d3: mov r14, rbx
    r14 = v3009;

    // 0x1822d61d6: xor r10, r9
    r10 = v3462;

    // 0x1822d61dd: mov rcx, r10
    rcx = v3475;

    // 0x1822d61e4: mov rbx, r10
    rbx = v3475;

    // 0x1822d621c: mov r10, r14
    r10 = v3466;

    // 0x1822d6223: xor r10, r9
    r10 = v3541;

    // 0x1822d622a: mov rcx, r10
    rcx = v3563;

    // 0x1822d6231: mov rbx, r10
    rbx = v3563;

    // 0x1822d6264: mov r9, r14
    r9 = v3466;

    // 0x1822d6267: xor r9, r8
    r9 = v3635;

    // 0x1822d626e: mov rcx, r9
    rcx = v3646;

    // 0x1822d6275: mov r10, r9
    r10 = v3646;

    // 0x1822d62d3: mov rdx, r15
    rdx = v2994;

    // 0x1822d62d6: mov r9, r15
    r9 = v2994;

    // 0x1822d62d9: xor r9, r8
    r9 = t2;

    // 0x1822d62dc: imul r9, r8
    r9 = t3;

    // 0x1822d62e0: mov rcx, r9
    rcx = v3779;

    // 0x1822d62e3: shr rcx, 0x3c
    rcx = t4;

    // 0x1822d62e7: mov rdi, r9
    rdi = v3779;

    // 0x1822d62ea: shr rdi, 0x20
    rdi = t5;

    // 0x1822d62ee: shr rdi, cl
    rdi = t6;

    // 0x1822d62f1: xor rdi, r9
    rdi = t7;

    // 0x1822d62fe: mov rbx, r15
    rbx = v2994;

    // 0x1822d6301: xor rbx, r10
    rbx = t8;

    // 0x1822d6304: imul rbx, r10
    rbx = t9;

    // 0x1822d6308: mov rcx, rbx
    rcx = v3826;

    // 0x1822d630b: shr rcx, 0x3c
    rcx = t10;

    // 0x1822d630f: mov r9, rbx
    r9 = v3826;

    // 0x1822d6312: shr r9, 0x20
    r9 = t11;

    // 0x1822d6316: shr r9, cl
    r9 = t12;

    // 0x1822d6319: imul rdi, r8
    rdi = t13;

    // 0x1822d631d: xor r9, rbx
    r9 = t14;

    // 0x1822d6320: imul r9, r10
    r9 = t15;

    // 0x1822d6324: xor r9, rdi
    r9 = t16;

    // 0x1822d6331: mov r10, r15
    r10 = v2994;

    // 0x1822d6334: xor r10, r8
    r10 = t17;

    // 0x1822d6337: imul r10, r8
    r10 = t18;

    // 0x1822d633b: mov rcx, r10
    rcx = v3888;

    // 0x1822d633e: shr rcx, 0x3c
    rcx = t19;

    // 0x1822d6342: mov rbx, r10
    rbx = v3888;

    // 0x1822d6345: shr rbx, 0x20
    rbx = t20;

    // 0x1822d6349: shr rbx, cl
    rbx = t21;

    // 0x1822d6356: xor rcx, r9
    rcx = t22;

    // 0x1822d6359: xor rbx, r10
    rbx = t23;

    // 0x1822d635c: imul rbx, r8
    rbx = t24;

    // 0x1822d6360: xor rbx, rdi
    rbx = t25;

    // 0x1822d636d: xor r9, rbx
    r9 = t26;

    // 0x1822d6384: sub r8, r14
    r8 = v3973;

    // 0x1822d6387: imul r8, r10
    r8 = v3975;

    // 0x1822d638b: or r9, rcx
    r9 = t27;

    // 0x1822d638e: sete bl
    rbx = t28;

    // 0x1822d639b: mov r10, r15
    r10 = v2994;

    // 0x1822d63a2: xor r10, r9
    r10 = t29;

    // 0x1822d63a5: imul r10, r9
    r10 = t30;

    // 0x1822d63a9: mov rcx, r10
    rcx = v4018;

    // 0x1822d63ac: shr rcx, 0x3c
    rcx = t31;

    // 0x1822d63b0: mov r15, r10
    r15 = v4018;

    // 0x1822d63b3: shr r15, 0x20
    r15 = t32;

    // 0x1822d63b7: shr r15, cl
    r15 = t33;

    // 0x1822d63c8: xor r15, r10
    r15 = t34;

    // 0x1822d63cb: imul r15, r9
    r15 = t35;

    // 0x1822d63cf: and sil, bl
    rsi = t36;

    // 0x1822d63d2: xor r15, rdi
    r15 = t37;

    // 0x1822d63e7: sete cl
    rcx = t38;

    // 0x1822d63ea: movzx eax, sil
    rax = t39;

    // 0x1822d63ee: and ecx, eax
    rcx = t40;

    // 0x1822d63f0: mov r11, rcx
    r11 = v4104;

    // 0x1822d6401: xor rdx, rax
    rdx = t41;

    // 0x1822d6404: imul rdx, rax
    rdx = t42;

    // 0x1822d6408: mov rcx, rdx
    rcx = v4133;

    // 0x1822d640b: shr rcx, 0x3c
    rcx = t43;

    // 0x1822d640f: mov r13, rdx
    r13 = v4133;

    // 0x1822d6412: shr r13, 0x20
    r13 = t44;

    // 0x1822d6416: shr r13, cl
    r13 = t45;

    // 0x1822d6419: xor r13, rdx
    r13 = t46;

    // 0x1822d641c: imul r13, rax
    r13 = t47;

    // 0x1822d6420: xor r13, rdi
    r13 = t48;

    // 0x1822d6423: add r8, r14
    r8 = v3983;

    // 0x1822d6426: mov rax, r13
    rax = v4173;

    // 0x1822d6429: sub rax, r8
    rax = t49;

    // 0x1822d6436: add r10, rax
    r10 = t50;

    // 0x1822d6439: imul r10, r11
    r10 = t51;

    // 0x1822d6447: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2805;

    // 0x1822d644b: mov rsi, rdi
    rsi = v4214;

    // 0x1822d644e: xor rsi, rdx
    rsi = t52;

    // 0x1822d6451: imul rsi, rdx
    rsi = t53;

    // 0x1822d6455: mov rcx, rsi
    rcx = v4225;

    // 0x1822d6458: shr rcx, 0x3c
    rcx = t54;

    // 0x1822d645c: mov rax, rsi
    rax = v4225;

    // 0x1822d645f: shr rax, 0x20
    rax = t55;

    // 0x1822d6463: shr rax, cl
    rax = t56;

    // 0x1822d6466: add r10, r8
    r10 = t57;

    // 0x1822d6469: xor rax, rsi
    rax = t58;

    // 0x1822d646c: imul rax, rdx
    rax = t59;

    // 0x1822d647a: mov rsi, rdi
    rsi = v4214;

    // 0x1822d647d: mov r11, rdi
    r11 = v4214;

    // 0x1822d6480: xor rsi, rdx
    rsi = t60;

    // 0x1822d6483: imul rsi, rdx
    rsi = t61;

    // 0x1822d6487: mov rcx, rsi
    rcx = v4286;

    // 0x1822d648a: shr rcx, 0x3c
    rcx = t62;

    // 0x1822d648e: mov rdi, rsi
    rdi = v4286;

    // 0x1822d6491: shr rdi, 0x20
    rdi = t63;

    // 0x1822d6495: shr rdi, cl
    rdi = t64;

    // 0x1822d6498: xor rdi, rsi
    rdi = t65;

    // 0x1822d649b: imul rdi, rdx
    rdi = t66;

    // 0x1822d649f: xor rdi, rax
    rdi = t67;

    // 0x1822d64ac: xor rdx, rdi
    rdx = t68;

    // 0x1822d64b9: mov r8, r11
    r8 = v4277;

    // 0x1822d64bc: xor r8, rdi
    r8 = t69;

    // 0x1822d64bf: imul r8, rdi
    r8 = t70;

    // 0x1822d64c3: mov rcx, r8
    rcx = v4353;

    // 0x1822d64c6: shr rcx, 0x3c
    rcx = t71;

    // 0x1822d64ca: mov rsi, r8
    rsi = v4353;

    // 0x1822d64cd: shr rsi, 0x20
    rsi = t72;

    // 0x1822d64d1: shr rsi, cl
    rsi = t73;

    // 0x1822d64d4: xor rsi, r8
    rsi = t74;

    // 0x1822d64d7: imul rsi, rdi
    rsi = t75;

    // 0x1822d64db: xor rsi, rax
    rsi = t76;

    // 0x1822d64e8: mov r8, r11
    r8 = v4277;

    // 0x1822d64eb: mov r14, r11
    r14 = v4277;

    // 0x1822d64ee: xor r8, rdi
    r8 = t77;

    // 0x1822d64f1: imul r8, rdi
    r8 = t78;

    // 0x1822d64f5: mov rcx, r8
    rcx = v4413;

    // 0x1822d64f8: shr rcx, 0x3c
    rcx = t79;

    // 0x1822d64fc: mov rbx, r8
    rbx = v4413;

    // 0x1822d64ff: shr rbx, 0x20
    rbx = t80;

    // 0x1822d6503: shr rbx, cl
    rbx = t81;

    // 0x1822d6510: xor rcx, rsi
    rcx = t82;

    // 0x1822d6513: or rcx, rdx
    rcx = t83;

    // 0x1822d6516: xor rbx, r8
    rbx = t84;

    // 0x1822d6519: imul rbx, rdi
    rbx = t85;

    // 0x1822d651d: xor rbx, rax
    rbx = t86;

    // 0x1822d652a: xor rdx, rbx
    rdx = t87;

    // 0x1822d652d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2833;

    // 0x1822d6533: mov r11, qword ptr [rbp - 0x10]
    r11 = v2907;

    // 0x1822d6544: sub r9, r10
    r9 = t88;

    // 0x1822d654e: imul r9, rsi
    r9 = v4500;

    // 0x1822d6554: or rdx, rcx
    rdx = t89;

    // 0x1822d6557: sete sil
    rsi = t90;

    // 0x1822d6565: mov rdi, r14
    rdi = v4404;

    // 0x1822d6568: xor rdi, rdx
    rdi = t91;

    // 0x1822d656b: imul rdi, rdx
    rdi = t92;

    // 0x1822d656f: mov rcx, rdi
    rcx = v4552;

    // 0x1822d6572: shr rcx, 0x3c
    rcx = t93;

    // 0x1822d6576: mov rbx, rdi
    rbx = v4552;

    // 0x1822d6579: shr rbx, 0x20
    rbx = t94;

    // 0x1822d657d: shr rbx, cl
    rbx = t95;

    // 0x1822d6580: and r11d, esi
    r11 = t96;

    // 0x1822d6587: xor rbx, rdi
    rbx = t97;

    // 0x1822d658a: imul rbx, rdx
    rbx = t98;

    // 0x1822d658e: xor rbx, rax
    rbx = t99;

    // 0x1822d6591: sub rbx, r10
    rbx = t100;

    // 0x1822d6594: sub rbx, r9
    rbx = t101;

    // 0x1822d65a1: add r8, rbx
    r8 = t102;

    // 0x1822d65ae: mov r14, qword ptr [rbp - 0x20]
    r14 = v3466;

    // 0x1822d65b2: mov rsi, r14
    rsi = v4646;

    // 0x1822d65b5: xor rsi, rax
    rsi = v4644;

    // 0x1822d65bc: mov rcx, rsi
    rcx = v4657;

    // 0x1822d65c3: mov rdx, rsi
    rdx = v4657;

    // 0x1822d65d7: mov r15, r14
    r15 = v4646;

    // 0x1822d65da: xor r15, rbx
    r15 = v4686;

    // 0x1822d65e1: mov rcx, r15
    rcx = v4697;

    // 0x1822d65ec: mov r12, r15
    r12 = v4697;

    // 0x1822d65f3: shr r12, cl
    r12 = v4723;

    // 0x1822d661e: mov rbx, r14
    rbx = v4646;

    // 0x1822d6621: xor rbx, r12
    rbx = v4775;

    // 0x1822d6628: mov rcx, rbx
    rcx = v4786;

    // 0x1822d662f: mov r15, rbx
    r15 = v4786;

    // 0x1822d6650: imul r8, r11
    r8 = t103;

    // 0x1822d6654: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2833;

    // 0x1822d665a: mov r11b, byte ptr [rbp - 8]
    r11 = t104;

    // 0x1822d6661: lea r12, [r9 + r8]
    r12 = t105;

    // 0x1822d6665: add r12, r10
    r12 = t106;

    // 0x1822d6672: sub r15, r12
    r15 = t107;

    // 0x1822d667c: imul r15, rdi
    r15 = v4871;

    // 0x1822d6690: mov rdi, r14
    rdi = v4646;

    // 0x1822d6693: xor r14, rax
    r14 = v4905;

    // 0x1822d669a: mov rcx, r14
    rcx = v4916;

    // 0x1822d66a1: mov rsi, r14
    rsi = v4916;

    // 0x1822d66d6: xor rdi, rsi
    rdi = v4989;

    // 0x1822d66dd: mov rcx, rdi
    rcx = v4998;

    // 0x1822d66e4: mov r11, rdi
    r11 = v4998;

    // 0x1822d66eb: shr r11, cl
    r11 = v5013;

    // 0x1822d66fe: mov rax, r11
    rax = v5047;

    // 0x1822d6701: sub rax, r10
    rax = t108;

    // 0x1822d6704: sub rax, r9
    rax = t109;

    // 0x1822d6707: sub rax, r8
    rax = t110;

    // 0x1822d670a: sub rax, r15
    rax = t111;

    // 0x1822d6717: add rdx, rax
    rdx = t112;

    // 0x1822d671a: add r12, qword ptr [rbp - 0x38]
    r12 = t113;

    // 0x1822d671e: add r12, r15
    r12 = t114;

    // 0x1822d672b: add rax, r12
    rax = t115;

    // 0x1822d6732: add rax, rdx
    rax = v5116;

    // 0x1822d6743: mov rax, qword ptr [rbp - 0x18]
    rax = v2833;

    // 0x1822d677f: or r12, qword ptr [rbp - 0x88]
    r12 = v2937;

    // 0x1822d6790: add r15, r13
    r15 = t116;

    // 0x1822d6793: imul r15, qword ptr [rbp - 0x30]
    r15 = t117;

    // 0x1822d679e: sub r10, r15
    r10 = t118;

    // 0x1822d67a1: mov rax, qword ptr [rbp - 0x48]
    rax = v4879;

    // 0x1822d67a5: imul r10, rax
    r10 = v5230;

    // 0x1822d67a9: sub r11, r15
    r11 = t119;

    // 0x1822d67ac: sub r11, r10
    r11 = t120;

    // 0x1822d67b9: add r13, r11
    r13 = t121;

    // 0x1822d67c0: mov r8, r14
    r8 = v5029;

    // 0x1822d67c3: or r8, rax
    r8 = v5238;

    // 0x1822d67c6: or r12, qword ptr [rbp - 0x10]
    r12 = v4582;

    // 0x1822d67ca: or r12, r8
    r12 = t122;

    // 0x1822d67cd: mov rax, qword ptr [rbp - 0x28]
    rax = v2805;

    // 0x1822d67d1: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2994;

    // 0x1822d67d5: sub rbx, rax
    rbx = t123;

    // 0x1822d67d8: imul rbx, r12
    rbx = t124;

    // 0x1822d67dc: add rbx, rax
    rbx = t125;

    // 0x1822d67df: mov r14, qword ptr [rbp - 0x20]
    r14 = v3466;

    // 0x1822d67e3: sub r14, rax
    r14 = t126;

    // 0x1822d67e6: imul r14, r12
    r14 = t127;

    // 0x1822d67ea: add r14, rax
    r14 = t128;

    // 0x1822d67ed: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3026;

    // 0x1822d67f4: sub rax, rcx
    rax = v5297;

    // 0x1822d67f7: imul rax, r12
    rax = t129;

    // 0x1822d67fb: add rax, rcx
    rax = v5353;

    // 0x1822d67fe: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2673;

    // 0x1822d6802: mov rcx, qword ptr [rbp - 8]
    rcx = v5128;

    // 0x1822d680d: mov rax, qword ptr [rbp - 0xa8]
    rax = v2818;

    // 0x1822d6814: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3090;

    // 0x1822d6818: sub rax, rcx
    rax = v5391;

    // 0x1822d681f: add rax, rcx
    rax = v5393;

    // 0x1822d6829: mov r11, qword ptr [rbp - 0x78]
    r11 = v2831;

    // 0x1822d682d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2981;

    // 0x1822d6857: imul rax, r12
    rax = t130;

    // 0x1822d685b: add r11, rax
    r11 = t131;

    // 0x1822d686c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2996;

    // 0x1822d6870: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5160;

    // 0x1822d6874: sub rdx, rcx
    rdx = t132;

    // 0x1822d6881: add rax, rdx
    rax = t133;

    // 0x1822d6884: imul rax, r12
    rax = t134;

    // 0x1822d6895: add rdx, rax
    rdx = t135;

    // 0x1822d68c3: imul rax, r8
    rax = v5584;

    // 0x1822d68d1: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x1822d68d5: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3011;

    // 0x1822d68df: add rax, r15
    rax = t136;

    // 0x1822d68e2: add rax, r10
    rax = t137;

    // 0x1822d68e5: mov rdx, rax
    rdx = v5645;

    // 0x1822d68f2: add rax, rdx
    rax = t138;

    // 0x1822d68f5: add rax, r13
    rax = v5657;

    // 0x1822d68ff: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4104;

    // 0x1822d6903: or rcx, qword ptr [rbp - 0x70]
    rcx = t139;

    // 0x1822d6907: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4582;

    // 0x1822d690b: or rdi, qword ptr [rbp - 0x58]
    rdi = t140;

    // 0x1822d6919: imul rax, rcx
    rax = t141;

    // 0x1822d691d: mov rdx, rcx
    rdx = v5686;

    // 0x1822d6931: imul rcx, rdx
    rcx = t142;

    // 0x1822d693f: add rdx, rcx
    rdx = t143;

    // 0x1822d6942: imul rdx, rdi
    rdx = t144;

    // 0x1822d6946: sub rcx, rdx
    rcx = t145;

    // 0x1822d6953: add rdi, rcx
    rdi = t146;

    // 0x1822d6956: imul rdi, r8
    rdi = v5748;

    // 0x1822d695a: add rax, r9
    rax = t147;

    // 0x1822d695d: add rax, rdx
    rax = t148;

    // 0x1822d6960: add rax, rdi
    rax = t149;

    // 0x1822d696d: add rdx, rax
    rdx = t150;

    // 0x1822d6970: add rdx, qword ptr [rbp - 8]
    rdx = t151;

    // 0x1822d6974: mov r12, rsi
    r12 = v5365;

    // 0x1822d697e: pop rbp
    rbp = v2057;

    // 0x18221a1a8: mov rax, qword ptr [r12 + 0x198]
    rax = v5606;

    // 0x18221a1b0: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5665;

    // 0x18221a1bf: mov rsp, r12
    rsp = v5802;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t152;
    zmm0 = t153;
    zmm0 = t154;
    zmm0 = t155;
    zmm0 = t156;
    zmm0 = t157;
    zmm0 = t158;
    zmm0 = t159;
    zmm0 = t160;
    zmm0 = t161;

    // 0x18221a1f6: mov r12, rsp
    r12 = v6624;

    // 0x1822f8780: mov rax, qword ptr [r12]
    rax = v5367;

    // 0x1822f878e: add rcx, rax
    rcx = t162;

    // 0x1822f879f: add rdx, rax
    rdx = t163;

    // 0x1822f87aa: add rcx, qword ptr [r12 + 0x190]
    rcx = t164;

    // 0x1822f87bc: add rax, rcx
    rax = t165;

    // 0x1822d5f48: mov rbp, rsp
    rbp = v6716;

    // 0x1822d5f52: mov rax, qword ptr [r12]
    rax = v6656;

    // 0x1822d5f5a: mov rax, qword ptr [r12 + 0x68]
    rax = v5357;

    // 0x1822d5f7a: mov r13, qword ptr [r12 + 0x198]
    r13 = v6677;

    // 0x1822d5f8c: xor rax, r13
    rax = t166;

    // 0x1822d5f99: mov rdx, rcx
    rdx = v6792;

    // 0x1822d5f9c: sub rdx, rax
    rdx = t167;

    // 0x1822d5fa9: add rdi, rdx
    rdi = t168;

    // 0x1822d5fb9: seta bl
    rbx = t169;

    // 0x1822d5fce: seta sil
    rsi = t170;

    // 0x1822d5fe5: setb sil
    rsi = t171;

    // 0x1822d5ff0: mov edx, esi
    rdx = t172;

    // 0x1822d5ff2: or dl, bl
    rdx = t173;

    // 0x1822d5ff4: movzx esi, dl
    rsi = t174;

    // 0x1822d5ff7: imul rdi, rsi
    rdi = t175;

    // 0x1822d5ffb: add rax, r8
    rax = t176;

    // 0x1822d5ffe: add rax, rdi
    rax = t177;

    // 0x1822d6001: mov rdx, qword ptr [r12 + 0x110]
    rdx = v5478;

    // 0x1822d6010: mov r15, qword ptr [r12 + 0x160]
    r15 = v5313;

    // 0x1822d6018: mov r11, qword ptr [r12 + 0x168]
    r11 = v5544;

    // 0x1822d6024: mov rbx, qword ptr [r12 + 0x188]
    rbx = v5335;

    // 0x1822d6045: mov rax, qword ptr [rdx + rax]
    rax = v3955;

    // 0x1822d605a: xor rax, r13
    rax = t178;

    // 0x1822d605d: mov rdx, rcx
    rdx = v6792;

    // 0x1822d6060: sub rdx, rax
    rdx = t179;

    // 0x1822d606d: add rdi, rdx
    rdi = t180;

    // 0x1822d6070: imul rdi, rsi
    rdi = t181;

    // 0x1822d6074: add rax, r8
    rax = t182;

    // 0x1822d6077: add rax, rdi
    rax = t183;

    // 0x1822d6084: mov r9, qword ptr [rdx + rax]
    r9 = v3955;

    // 0x1822d6096: xor rax, r13
    rax = t184;

    // 0x1822d6099: mov rdx, rcx
    rdx = v6792;

    // 0x1822d609c: sub rdx, rax
    rdx = t185;

    // 0x1822d60a9: add rdi, rdx
    rdi = t186;

    // 0x1822d60ac: imul rdi, rsi
    rdi = t187;

    // 0x1822d60b0: add rax, r8
    rax = t188;

    // 0x1822d60b3: add rax, rdi
    rax = t189;

    // 0x1822d60c0: xor rdx, r13
    rdx = t190;

    // 0x1822d60cd: add rdi, rdx
    rdi = t191;

    // 0x1822d60e8: xor rax, r13
    rax = t192;

    // 0x1822d60eb: mov rdx, rcx
    rdx = v6792;

    // 0x1822d60ee: sub rdx, rax
    rdx = t193;

    // 0x1822d60fb: add rdi, rdx
    rdi = t194;

    // 0x1822d60fe: imul rdi, rsi
    rdi = t195;

    // 0x1822d6102: add rax, r8
    rax = t196;

    // 0x1822d6105: add rax, rdi
    rax = t197;

    // 0x1822d6120: xor rdx, r13
    rdx = t198;

    // 0x1822d6123: mov rax, rcx
    rax = v6792;

    // 0x1822d6126: sub rax, rdx
    rax = t199;

    // 0x1822d6133: add rdi, rax
    rdi = t200;

    // 0x1822d6136: imul rdi, rsi
    rdi = t201;

    // 0x1822d613e: add rdx, r8
    rdx = t202;

    // 0x1822d6141: add rdx, rdi
    rdx = t203;

    // 0x1822d614e: xor rax, r13
    rax = t204;

    // 0x1822d6151: sub rcx, rax
    rcx = t205;

    // 0x1822d615e: add rdi, rcx
    rdi = t206;

    // 0x1822d6161: imul rdi, rsi
    rdi = t207;

    // 0x1822d6165: add rax, r8
    rax = t208;

    // 0x1822d6168: add rax, rdi
    rax = t209;

    // 0x1822d6175: mov rsi, rbx
    rsi = v6958;

    // 0x1822d6178: xor rsi, rdi
    rsi = t210;

    // 0x1822d617b: imul rsi, rdi
    rsi = t211;

    // 0x1822d617f: mov rcx, rsi
    rcx = v7313;

    // 0x1822d6182: shr rcx, 0x3c
    rcx = t212;

    // 0x1822d6186: mov r8, rsi
    r8 = v7313;

    // 0x1822d6189: shr r8, 0x20
    r8 = t213;

    // 0x1822d618d: shr r8, cl
    r8 = t214;

    // 0x1822d6190: xor r8, rsi
    r8 = t215;

    // 0x1822d619d: mov r10, rbx
    r10 = v6958;

    // 0x1822d61a0: xor r10, r9
    r10 = t216;

    // 0x1822d61a3: imul r10, r9
    r10 = t217;

    // 0x1822d61a7: mov rcx, r10
    rcx = v7360;

    // 0x1822d61aa: shr rcx, 0x3c
    rcx = t218;

    // 0x1822d61ae: mov rsi, r10
    rsi = v7360;

    // 0x1822d61b1: shr rsi, 0x20
    rsi = t219;

    // 0x1822d61b5: shr rsi, cl
    rsi = t220;

    // 0x1822d61b8: imul r8, rdi
    r8 = t221;

    // 0x1822d61bc: xor rsi, r10
    rsi = t222;

    // 0x1822d61bf: imul rsi, r9
    rsi = t223;

    // 0x1822d61c3: xor r8, rsi
    r8 = t224;

    // 0x1822d61d0: mov r10, rbx
    r10 = v6958;

    // 0x1822d61d3: mov r14, rbx
    r14 = v6958;

    // 0x1822d61d6: xor r10, r9
    r10 = t225;

    // 0x1822d61d9: imul r10, r9
    r10 = t226;

    // 0x1822d61dd: mov rcx, r10
    rcx = v7424;

    // 0x1822d61e0: shr rcx, 0x3c
    rcx = t227;

    // 0x1822d61e4: mov rbx, r10
    rbx = v7424;

    // 0x1822d61e7: shr rbx, 0x20
    rbx = t228;

    // 0x1822d61eb: shr rbx, cl
    rbx = t229;

    // 0x1822d61f8: add rdi, r8
    rdi = t230;

    // 0x1822d61fb: xor rbx, r10
    rbx = t231;

    // 0x1822d61fe: imul rbx, r9
    rbx = t232;

    // 0x1822d6202: xor rbx, rsi
    rbx = t233;

    // 0x1822d620f: xor r8, rbx
    r8 = t234;

    // 0x1822d621c: mov r10, r14
    r10 = v7415;

    // 0x1822d6223: xor r10, r9
    r10 = t235;

    // 0x1822d6226: imul r10, r9
    r10 = t236;

    // 0x1822d622a: mov rcx, r10
    rcx = v7512;

    // 0x1822d622d: shr rcx, 0x3c
    rcx = t237;

    // 0x1822d6231: mov rbx, r10
    rbx = v7512;

    // 0x1822d6234: shr rbx, 0x20
    rbx = t238;

    // 0x1822d6238: shr rbx, cl
    rbx = t239;

    // 0x1822d623b: xor rbx, r10
    rbx = t240;

    // 0x1822d623e: imul rbx, r9
    rbx = t241;

    // 0x1822d6242: xor rbx, rsi
    rbx = t242;

    // 0x1822d624f: xor rcx, rbx
    rcx = t243;

    // 0x1822d6254: or rcx, r8
    rcx = t244;

    // 0x1822d6257: sete bl
    rbx = t245;

    // 0x1822d6264: mov r9, r14
    r9 = v7415;

    // 0x1822d6267: xor r9, r8
    r9 = t246;

    // 0x1822d626a: imul r9, r8
    r9 = t247;

    // 0x1822d626e: mov rcx, r9
    rcx = v7595;

    // 0x1822d6271: shr rcx, 0x3c
    rcx = t248;

    // 0x1822d6275: mov r10, r9
    r10 = v7595;

    // 0x1822d6278: shr r10, 0x20
    r10 = t249;

    // 0x1822d627c: shr r10, cl
    r10 = t250;

    // 0x1822d628d: xor r10, r9
    r10 = t251;

    // 0x1822d6290: imul r10, r8
    r10 = t252;

    // 0x1822d6294: xor r10, rsi
    r10 = t253;

    // 0x1822d62a7: sete r14b
    r14 = t254;

    // 0x1822d62ab: and r14d, ebx
    r14 = t255;

    // 0x1822d62ae: imul r14, rdi
    r14 = t256;

    // 0x1822d62c5: seta sil
    rsi = t257;

    // 0x1822d62d3: mov rdx, r15
    rdx = v6943;

    // 0x1822d62d6: mov r9, r15
    r9 = v6943;

    // 0x1822d62d9: xor r9, r8
    r9 = t258;

    // 0x1822d62dc: imul r9, r8
    r9 = t259;

    // 0x1822d62e0: mov rcx, r9
    rcx = v7729;

    // 0x1822d62e3: shr rcx, 0x3c
    rcx = t260;

    // 0x1822d62e7: mov rdi, r9
    rdi = v7729;

    // 0x1822d62ea: shr rdi, 0x20
    rdi = t261;

    // 0x1822d62ee: shr rdi, cl
    rdi = t262;

    // 0x1822d62f1: xor rdi, r9
    rdi = t263;

    // 0x1822d62fe: mov rbx, r15
    rbx = v6943;

    // 0x1822d6301: xor rbx, r10
    rbx = t264;

    // 0x1822d6304: imul rbx, r10
    rbx = t265;

    // 0x1822d6308: mov rcx, rbx
    rcx = v7776;

    // 0x1822d630b: shr rcx, 0x3c
    rcx = t266;

    // 0x1822d630f: mov r9, rbx
    r9 = v7776;

    // 0x1822d6312: shr r9, 0x20
    r9 = t267;

    // 0x1822d6316: shr r9, cl
    r9 = t268;

    // 0x1822d6319: imul rdi, r8
    rdi = t269;

    // 0x1822d631d: xor r9, rbx
    r9 = t270;

    // 0x1822d6320: imul r9, r10
    r9 = t271;

    // 0x1822d6324: xor r9, rdi
    r9 = t272;

    // 0x1822d6331: mov r10, r15
    r10 = v6943;

    // 0x1822d6334: xor r10, r8
    r10 = t273;

    // 0x1822d6337: imul r10, r8
    r10 = t274;

    // 0x1822d633b: mov rcx, r10
    rcx = v7838;

    // 0x1822d633e: shr rcx, 0x3c
    rcx = t275;

    // 0x1822d6342: mov rbx, r10
    rbx = v7838;

    // 0x1822d6345: shr rbx, 0x20
    rbx = t276;

    // 0x1822d6349: shr rbx, cl
    rbx = t277;

    // 0x1822d6356: xor rcx, r9
    rcx = t278;

    // 0x1822d6359: xor rbx, r10
    rbx = t279;

    // 0x1822d635c: imul rbx, r8
    rbx = t280;

    // 0x1822d6360: xor rbx, rdi
    rbx = t281;

    // 0x1822d636d: xor r9, rbx
    r9 = t282;

    // 0x1822d6370: mov r10d, r13d
    r10 = t283;

    // 0x1822d6373: and r10d, esi
    r10 = t284;

    // 0x1822d6384: sub r8, r14
    r8 = t285;

    // 0x1822d6387: imul r8, r10
    r8 = t286;

    // 0x1822d638b: or r9, rcx
    r9 = t287;

    // 0x1822d638e: sete bl
    rbx = t288;

    // 0x1822d639b: mov r10, r15
    r10 = v6943;

    // 0x1822d63a2: xor r10, r9
    r10 = t289;

    // 0x1822d63a5: imul r10, r9
    r10 = t290;

    // 0x1822d63a9: mov rcx, r10
    rcx = v7970;

    // 0x1822d63ac: shr rcx, 0x3c
    rcx = t291;

    // 0x1822d63b0: mov r15, r10
    r15 = v7970;

    // 0x1822d63b3: shr r15, 0x20
    r15 = t292;

    // 0x1822d63b7: shr r15, cl
    r15 = t293;

    // 0x1822d63c8: xor r15, r10
    r15 = t294;

    // 0x1822d63cb: imul r15, r9
    r15 = t295;

    // 0x1822d63cf: and sil, bl
    rsi = t296;

    // 0x1822d63d2: xor r15, rdi
    r15 = t297;

    // 0x1822d63e7: sete cl
    rcx = t298;

    // 0x1822d63ea: movzx eax, sil
    rax = t299;

    // 0x1822d63ee: and ecx, eax
    rcx = t300;

    // 0x1822d63f0: mov r11, rcx
    r11 = v8056;

    // 0x1822d6401: xor rdx, rax
    rdx = t301;

    // 0x1822d6404: imul rdx, rax
    rdx = t302;

    // 0x1822d6408: mov rcx, rdx
    rcx = v8085;

    // 0x1822d640b: shr rcx, 0x3c
    rcx = t303;

    // 0x1822d640f: mov r13, rdx
    r13 = v8085;

    // 0x1822d6412: shr r13, 0x20
    r13 = t304;

    // 0x1822d6416: shr r13, cl
    r13 = t305;

    // 0x1822d6419: xor r13, rdx
    r13 = t306;

    // 0x1822d641c: imul r13, rax
    r13 = t307;

    // 0x1822d6420: xor r13, rdi
    r13 = t308;

    // 0x1822d6423: add r8, r14
    r8 = t309;

    // 0x1822d6426: mov rax, r13
    rax = v8125;

    // 0x1822d6429: sub rax, r8
    rax = t310;

    // 0x1822d6436: add r10, rax
    r10 = t311;

    // 0x1822d6439: imul r10, r11
    r10 = t312;

    // 0x1822d6447: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6751;

    // 0x1822d644b: mov rsi, rdi
    rsi = v8166;

    // 0x1822d644e: xor rsi, rdx
    rsi = t313;

    // 0x1822d6451: imul rsi, rdx
    rsi = t314;

    // 0x1822d6455: mov rcx, rsi
    rcx = v8177;

    // 0x1822d6458: shr rcx, 0x3c
    rcx = t315;

    // 0x1822d645c: mov rax, rsi
    rax = v8177;

    // 0x1822d645f: shr rax, 0x20
    rax = t316;

    // 0x1822d6463: shr rax, cl
    rax = t317;

    // 0x1822d6466: add r10, r8
    r10 = t318;

    // 0x1822d6469: xor rax, rsi
    rax = t319;

    // 0x1822d646c: imul rax, rdx
    rax = t320;

    // 0x1822d647a: mov rsi, rdi
    rsi = v8166;

    // 0x1822d647d: mov r11, rdi
    r11 = v8166;

    // 0x1822d6480: xor rsi, rdx
    rsi = t321;

    // 0x1822d6483: imul rsi, rdx
    rsi = t322;

    // 0x1822d6487: mov rcx, rsi
    rcx = v8238;

    // 0x1822d648a: shr rcx, 0x3c
    rcx = t323;

    // 0x1822d648e: mov rdi, rsi
    rdi = v8238;

    // 0x1822d6491: shr rdi, 0x20
    rdi = t324;

    // 0x1822d6495: shr rdi, cl
    rdi = t325;

    // 0x1822d6498: xor rdi, rsi
    rdi = t326;

    // 0x1822d649b: imul rdi, rdx
    rdi = t327;

    // 0x1822d649f: xor rdi, rax
    rdi = t328;

    // 0x1822d64ac: xor rdx, rdi
    rdx = t329;

    // 0x1822d64b9: mov r8, r11
    r8 = v8229;

    // 0x1822d64bc: xor r8, rdi
    r8 = t330;

    // 0x1822d64bf: imul r8, rdi
    r8 = t331;

    // 0x1822d64c3: mov rcx, r8
    rcx = v8305;

    // 0x1822d64c6: shr rcx, 0x3c
    rcx = t332;

    // 0x1822d64ca: mov rsi, r8
    rsi = v8305;

    // 0x1822d64cd: shr rsi, 0x20
    rsi = t333;

    // 0x1822d64d1: shr rsi, cl
    rsi = t334;

    // 0x1822d64d4: xor rsi, r8
    rsi = t335;

    // 0x1822d64d7: imul rsi, rdi
    rsi = t336;

    // 0x1822d64db: xor rsi, rax
    rsi = t337;

    // 0x1822d64e8: mov r8, r11
    r8 = v8229;

    // 0x1822d64eb: mov r14, r11
    r14 = v8229;

    // 0x1822d64ee: xor r8, rdi
    r8 = t338;

    // 0x1822d64f1: imul r8, rdi
    r8 = t339;

    // 0x1822d64f5: mov rcx, r8
    rcx = v8365;

    // 0x1822d64f8: shr rcx, 0x3c
    rcx = t340;

    // 0x1822d64fc: mov rbx, r8
    rbx = v8365;

    // 0x1822d64ff: shr rbx, 0x20
    rbx = t341;

    // 0x1822d6503: shr rbx, cl
    rbx = t342;

    // 0x1822d6510: xor rcx, rsi
    rcx = t343;

    // 0x1822d6513: or rcx, rdx
    rcx = t344;

    // 0x1822d6516: xor rbx, r8
    rbx = t345;

    // 0x1822d6519: imul rbx, rdi
    rbx = t346;

    // 0x1822d651d: xor rbx, rax
    rbx = t347;

    // 0x1822d652a: xor rdx, rbx
    rdx = t348;

    // 0x1822d652d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6779;

    // 0x1822d6531: mov ebx, esi
    rbx = t349;

    // 0x1822d6533: mov r11, qword ptr [rbp - 0x10]
    r11 = v6853;

    // 0x1822d6537: and bl, r11b
    rbx = t350;

    // 0x1822d6544: sub r9, r10
    r9 = t351;

    // 0x1822d6547: movzx esi, bl
    rsi = t352;

    // 0x1822d654e: imul r9, rsi
    r9 = t353;

    // 0x1822d6554: or rdx, rcx
    rdx = t354;

    // 0x1822d6557: sete sil
    rsi = t355;

    // 0x1822d6565: mov rdi, r14
    rdi = v8356;

    // 0x1822d6568: xor rdi, rdx
    rdi = t356;

    // 0x1822d656b: imul rdi, rdx
    rdi = t357;

    // 0x1822d656f: mov rcx, rdi
    rcx = v8507;

    // 0x1822d6572: shr rcx, 0x3c
    rcx = t358;

    // 0x1822d6576: mov rbx, rdi
    rbx = v8507;

    // 0x1822d6579: shr rbx, 0x20
    rbx = t359;

    // 0x1822d657d: shr rbx, cl
    rbx = t360;

    // 0x1822d6580: and r11d, esi
    r11 = t361;

    // 0x1822d6587: xor rbx, rdi
    rbx = t362;

    // 0x1822d658a: imul rbx, rdx
    rbx = t363;

    // 0x1822d658e: xor rbx, rax
    rbx = t364;

    // 0x1822d6591: sub rbx, r10
    rbx = t365;

    // 0x1822d6594: sub rbx, r9
    rbx = t366;

    // 0x1822d65a1: add r8, rbx
    r8 = t367;

    // 0x1822d65ae: mov r14, qword ptr [rbp - 0x20]
    r14 = v7415;

    // 0x1822d65b2: mov rsi, r14
    rsi = v8601;

    // 0x1822d65b5: xor rsi, rax
    rsi = t368;

    // 0x1822d65b8: imul rsi, rax
    rsi = t369;

    // 0x1822d65bc: mov rcx, rsi
    rcx = v8612;

    // 0x1822d65bf: shr rcx, 0x3c
    rcx = t370;

    // 0x1822d65c3: mov rdx, rsi
    rdx = v8612;

    // 0x1822d65c6: shr rdx, 0x20
    rdx = t371;

    // 0x1822d65ca: shr rdx, cl
    rdx = t372;

    // 0x1822d65d7: mov r15, r14
    r15 = v8601;

    // 0x1822d65da: xor r15, rbx
    r15 = t373;

    // 0x1822d65dd: imul r15, rbx
    r15 = t374;

    // 0x1822d65e1: mov rcx, r15
    rcx = v8652;

    // 0x1822d65e4: shr rcx, 0x3c
    rcx = t375;

    // 0x1822d65ec: mov r12, r15
    r12 = v8652;

    // 0x1822d65ef: shr r12, 0x20
    r12 = t376;

    // 0x1822d65f3: shr r12, cl
    r12 = t377;

    // 0x1822d65f6: xor rdx, rsi
    rdx = t378;

    // 0x1822d65f9: imul rdx, rax
    rdx = t379;

    // 0x1822d65fd: xor r12, r15
    r12 = t380;

    // 0x1822d6600: imul r12, rbx
    r12 = t381;

    // 0x1822d6604: xor r12, rdx
    r12 = t382;

    // 0x1822d6611: xor rax, r12
    rax = t383;

    // 0x1822d661e: mov rbx, r14
    rbx = v8601;

    // 0x1822d6621: xor rbx, r12
    rbx = t384;

    // 0x1822d6624: imul rbx, r12
    rbx = t385;

    // 0x1822d6628: mov rcx, rbx
    rcx = v8741;

    // 0x1822d662b: shr rcx, 0x3c
    rcx = t386;

    // 0x1822d662f: mov r15, rbx
    r15 = v8741;

    // 0x1822d6632: shr r15, 0x20
    r15 = t387;

    // 0x1822d6636: shr r15, cl
    r15 = t388;

    // 0x1822d6639: xor r15, rbx
    r15 = t389;

    // 0x1822d663c: imul r15, r12
    r15 = t390;

    // 0x1822d6640: xor r15, rdx
    r15 = t391;

    // 0x1822d664d: xor rcx, r15
    rcx = t392;

    // 0x1822d6650: imul r8, r11
    r8 = t393;

    // 0x1822d6654: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6779;

    // 0x1822d6658: mov ebx, edi
    rbx = t394;

    // 0x1822d665a: mov r11b, byte ptr [rbp - 8]
    r11 = t395;

    // 0x1822d665e: and bl, r11b
    rbx = t396;

    // 0x1822d6661: lea r12, [r9 + r8]
    r12 = t397;

    // 0x1822d6665: add r12, r10
    r12 = t398;

    // 0x1822d6672: sub r15, r12
    r15 = t399;

    // 0x1822d6675: movzx edi, bl
    rdi = t400;

    // 0x1822d667c: imul r15, rdi
    r15 = t401;

    // 0x1822d6680: or rcx, rax
    rcx = t402;

    // 0x1822d6683: sete bl
    rbx = t403;

    // 0x1822d6690: mov rdi, r14
    rdi = v8601;

    // 0x1822d6693: xor r14, rax
    r14 = t404;

    // 0x1822d6696: imul r14, rax
    r14 = t405;

    // 0x1822d669a: mov rcx, r14
    rcx = v8874;

    // 0x1822d669d: shr rcx, 0x3c
    rcx = t406;

    // 0x1822d66a1: mov rsi, r14
    rsi = v8874;

    // 0x1822d66a4: shr rsi, 0x20
    rsi = t407;

    // 0x1822d66a8: shr rsi, cl
    rsi = t408;

    // 0x1822d66ab: xor rsi, r14
    rsi = t409;

    // 0x1822d66ae: imul rsi, rax
    rsi = t410;

    // 0x1822d66b2: and bl, r11b
    rbx = t411;

    // 0x1822d66b5: xor rsi, rdx
    rsi = t412;

    // 0x1822d66c8: sete r14b
    r14 = t413;

    // 0x1822d66d6: xor rdi, rsi
    rdi = t414;

    // 0x1822d66d9: imul rdi, rsi
    rdi = t415;

    // 0x1822d66dd: mov rcx, rdi
    rcx = v8956;

    // 0x1822d66e0: shr rcx, 0x3c
    rcx = t416;

    // 0x1822d66e4: mov r11, rdi
    r11 = v8956;

    // 0x1822d66e7: shr r11, 0x20
    r11 = t417;

    // 0x1822d66eb: shr r11, cl
    r11 = t418;

    // 0x1822d66ee: movzx ecx, bl
    rcx = t419;

    // 0x1822d66f1: and r14d, ecx
    r14 = t420;

    // 0x1822d66f4: xor r11, rdi
    r11 = t421;

    // 0x1822d66f7: imul r11, rsi
    r11 = t422;

    // 0x1822d66fb: xor r11, rdx
    r11 = t423;

    // 0x1822d66fe: mov rax, r11
    rax = v9008;

    // 0x1822d6701: sub rax, r10
    rax = t424;

    // 0x1822d6704: sub rax, r9
    rax = t425;

    // 0x1822d6707: sub rax, r8
    rax = t426;

    // 0x1822d670a: sub rax, r15
    rax = t427;

    // 0x1822d6717: add rdx, rax
    rdx = t428;

    // 0x1822d671a: add r12, qword ptr [rbp - 0x38]
    r12 = t429;

    // 0x1822d671e: add r12, r15
    r12 = t430;

    // 0x1822d672b: add rax, r12
    rax = t431;

    // 0x1822d672e: imul rdx, r14
    rdx = t432;

    // 0x1822d6732: add rax, rdx
    rax = t433;

    // 0x1822d6743: mov rax, qword ptr [rbp - 0x18]
    rax = v6779;

    // 0x1822d6747: xor rdx, rax
    rdx = t434;

    // 0x1822d6754: xor rcx, rax
    rcx = t435;

    // 0x1822d6765: xor rdi, rax
    rdi = t436;

    // 0x1822d6772: xor r9, rax
    r9 = t437;

    // 0x1822d6775: not al
    rax = t438;

    // 0x1822d6777: movzx r12d, al
    r12 = t439;

    // 0x1822d677b: and r12d, 1
    r12 = t440;

    // 0x1822d677f: or r12, qword ptr [rbp - 0x88]
    r12 = t441;

    // 0x1822d6790: add r15, r13
    r15 = t442;

    // 0x1822d6793: imul r15, qword ptr [rbp - 0x30]
    r15 = t443;

    // 0x1822d679e: sub r10, r15
    r10 = t444;

    // 0x1822d67a1: mov rax, qword ptr [rbp - 0x48]
    rax = v8837;

    // 0x1822d67a5: imul r10, rax
    r10 = t445;

    // 0x1822d67a9: sub r11, r15
    r11 = t446;

    // 0x1822d67ac: sub r11, r10
    r11 = t447;

    // 0x1822d67b9: add r13, r11
    r13 = t448;

    // 0x1822d67bc: imul r13, r14
    r13 = t449;

    // 0x1822d67c0: mov r8, r14
    r8 = v8990;

    // 0x1822d67c3: or r8, rax
    r8 = t450;

    // 0x1822d67c6: or r12, qword ptr [rbp - 0x10]
    r12 = t451;

    // 0x1822d67ca: or r12, r8
    r12 = t452;

    // 0x1822d67cd: mov rax, qword ptr [rbp - 0x28]
    rax = v6751;

    // 0x1822d67d1: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6943;

    // 0x1822d67d5: sub rbx, rax
    rbx = t453;

    // 0x1822d67d8: imul rbx, r12
    rbx = t454;

    // 0x1822d67dc: add rbx, rax
    rbx = t455;

    // 0x1822d67df: mov r14, qword ptr [rbp - 0x20]
    r14 = v7415;

    // 0x1822d67e3: sub r14, rax
    r14 = t456;

    // 0x1822d67e6: imul r14, r12
    r14 = t457;

    // 0x1822d67ea: add r14, rax
    r14 = t458;

    // 0x1822d67ed: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6975;

    // 0x1822d67f4: sub rax, rcx
    rax = t459;

    // 0x1822d67f7: imul rax, r12
    rax = t460;

    // 0x1822d67fb: add rax, rcx
    rax = t461;

    // 0x1822d67fe: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6633;

    // 0x1822d6802: mov rcx, qword ptr [rbp - 8]
    rcx = v9089;

    // 0x1822d680d: mov rax, qword ptr [rbp - 0xa8]
    rax = v6764;

    // 0x1822d6814: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7039;

    // 0x1822d681b: imul rax, r12
    rax = t462;

    // 0x1822d681f: add rax, rcx
    rax = t463;

    // 0x1822d6829: mov r11, qword ptr [rbp - 0x78]
    r11 = v6777;

    // 0x1822d682d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6930;

    // 0x1822d6834: sub rcx, r11
    rcx = t464;

    // 0x1822d6837: sub rcx, rdx
    rcx = t465;

    // 0x1822d6844: add rax, rcx
    rax = t466;

    // 0x1822d6847: add rdx, r11
    rdx = t467;

    // 0x1822d6854: add r11, rdx
    r11 = t468;

    // 0x1822d6857: imul rax, r12
    rax = t469;

    // 0x1822d685b: add r11, rax
    r11 = t470;

    // 0x1822d686c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6945;

    // 0x1822d6870: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9121;

    // 0x1822d6874: sub rdx, rcx
    rdx = t471;

    // 0x1822d6881: add rax, rdx
    rax = t472;

    // 0x1822d6884: imul rax, r12
    rax = t473;

    // 0x1822d6892: add rdx, rcx
    rdx = t474;

    // 0x1822d6895: add rdx, rax
    rdx = t475;

    // 0x1822d68a6: sub r9, rdi
    r9 = t476;

    // 0x1822d68b3: add rax, r9
    rax = t477;

    // 0x1822d68c0: add rdx, rdi
    rdx = t478;

    // 0x1822d68c3: imul rax, r8
    rax = t479;

    // 0x1822d68c7: add rdx, rax
    rdx = t480;

    // 0x1822d68d1: mov rax, qword ptr [rbp - 0x38]
    rax = v6738;

    // 0x1822d68d5: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6960;

    // 0x1822d68dc: add rax, r9
    rax = t481;

    // 0x1822d68df: add rax, r15
    rax = t482;

    // 0x1822d68e2: add rax, r10
    rax = t483;

    // 0x1822d68e5: mov rdx, rax
    rdx = v9609;

    // 0x1822d68f2: add rax, rdx
    rax = t484;

    // 0x1822d68f5: add rax, r13
    rax = t485;

    // 0x1822d68ff: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8056;

    // 0x1822d6903: or rcx, qword ptr [rbp - 0x70]
    rcx = t486;

    // 0x1822d6907: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8537;

    // 0x1822d690b: or rdi, qword ptr [rbp - 0x58]
    rdi = t487;

    // 0x1822d6919: imul rax, rcx
    rax = t488;

    // 0x1822d691d: mov rdx, rcx
    rdx = v9650;

    // 0x1822d6931: imul rcx, rdx
    rcx = t489;

    // 0x1822d693f: add rdx, rcx
    rdx = t490;

    // 0x1822d6942: imul rdx, rdi
    rdx = t491;

    // 0x1822d6946: sub rcx, rdx
    rcx = t492;

    // 0x1822d6953: add rdi, rcx
    rdi = t493;

    // 0x1822d6956: imul rdi, r8
    rdi = t494;

    // 0x1822d695a: add rax, r9
    rax = t495;

    // 0x1822d695d: add rax, rdx
    rax = t496;

    // 0x1822d6960: add rax, rdi
    rax = t497;

    // 0x1822d696d: add rdx, rax
    rdx = t498;

    // 0x1822d6970: add rdx, qword ptr [rbp - 8]
    rdx = t499;

    // 0x1822d6974: mov r12, rsi
    r12 = v9329;

    // 0x1822d697e: pop rbp
    rbp = v5812;

    // 0x1822231cb: mov rsp, r12
    rsp = v9766;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v2049;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v9321;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a24e: mov r10, qword ptr [rsp + 0x98]
    r10 = v9371;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a29b: mov r11, qword ptr [rsp + 0x118]
    r11 = v9442;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v9277;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v9508;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v9299;

    // 0x1822231db: ret
    rsp = 0x7fff001ff050;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t500;
    *(uint8_t*)0x7fff001fee4e = t501;
    *(uint8_t*)0x7fff001fee4d = t502;
    *(uint8_t*)0x7fff001fee4c = t503;
    *(uint8_t*)0x7fff001fee4b = t504;
    *(uint8_t*)0x7fff001fee4a = t505;
    *(uint8_t*)0x7fff001fee49 = t506;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t507;
    *(uint8_t*)0x7fff001fee6e = t508;
    *(uint8_t*)0x7fff001fee6d = t509;
    *(uint8_t*)0x7fff001fee6c = t510;
    *(uint8_t*)0x7fff001fee6b = t511;
    *(uint8_t*)0x7fff001fee6a = t512;
    *(uint8_t*)0x7fff001fee69 = t513;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t514;
    *(uint8_t*)0x7fff001fee76 = t515;
    *(uint8_t*)0x7fff001fee75 = t516;
    *(uint8_t*)0x7fff001fee74 = t517;
    *(uint8_t*)0x7fff001fee73 = t518;
    *(uint8_t*)0x7fff001fee72 = t519;
    *(uint8_t*)0x7fff001fee71 = t520;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t521;
    *(uint8_t*)0x7fff001fee7e = t522;
    *(uint8_t*)0x7fff001fee7d = t523;
    *(uint8_t*)0x7fff001fee7c = t524;
    *(uint8_t*)0x7fff001fee7b = t525;
    *(uint8_t*)0x7fff001fee7a = t526;
    *(uint8_t*)0x7fff001fee79 = t527;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t528;
    *(uint8_t*)0x7fff001fee96 = t529;
    *(uint8_t*)0x7fff001fee95 = t530;
    *(uint8_t*)0x7fff001fee94 = t531;
    *(uint8_t*)0x7fff001fee93 = t532;
    *(uint8_t*)0x7fff001fee92 = t533;
    *(uint8_t*)0x7fff001fee91 = t534;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t535;
    *(uint8_t*)0x7fff001feeae = t536;
    *(uint8_t*)0x7fff001feead = t537;
    *(uint8_t*)0x7fff001feeac = t538;
    *(uint8_t*)0x7fff001feeab = t539;
    *(uint8_t*)0x7fff001feeaa = t540;
    *(uint8_t*)0x7fff001feea9 = t541;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t542;
    *(uint8_t*)0x7fff001fef1e = t543;
    *(uint8_t*)0x7fff001fef1d = t544;
    *(uint8_t*)0x7fff001fef1c = t545;
    *(uint8_t*)0x7fff001fef1b = t546;
    *(uint8_t*)0x7fff001fef1a = t547;
    *(uint8_t*)0x7fff001fef19 = t548;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t549;
    *(uint8_t*)0x7fff001fef5e = t550;
    *(uint8_t*)0x7fff001fef5d = t551;
    *(uint8_t*)0x7fff001fef5c = t552;
    *(uint8_t*)0x7fff001fef5b = t553;
    *(uint8_t*)0x7fff001fef5a = t554;
    *(uint8_t*)0x7fff001fef59 = t555;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t556;
    *(uint8_t*)0x7fff001fef76 = t557;
    *(uint8_t*)0x7fff001fef75 = t558;
    *(uint8_t*)0x7fff001fef74 = t559;
    *(uint8_t*)0x7fff001fef73 = t560;
    *(uint8_t*)0x7fff001fef72 = t561;
    *(uint8_t*)0x7fff001fef71 = t562;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t563;
    *(uint8_t*)0x7fff001fefa6 = t564;
    *(uint8_t*)0x7fff001fefa5 = t565;
    *(uint8_t*)0x7fff001fefa4 = t566;
    *(uint8_t*)0x7fff001fefa3 = t567;
    *(uint8_t*)0x7fff001fefa2 = t568;
    *(uint8_t*)0x7fff001fefa1 = t569;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t570;
    *(uint8_t*)0x7fff001fefae = t571;
    *(uint8_t*)0x7fff001fefad = t572;
    *(uint8_t*)0x7fff001fefac = t573;
    *(uint8_t*)0x7fff001fefab = t574;
    *(uint8_t*)0x7fff001fefaa = t575;
    *(uint8_t*)0x7fff001fefa9 = t576;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t500;
    *(uint8_t*)0x7fff001fee26 = t501;
    *(uint8_t*)0x7fff001fee25 = t502;
    *(uint8_t*)0x7fff001fee24 = t503;
    *(uint8_t*)0x7fff001fee23 = t504;
    *(uint8_t*)0x7fff001fee22 = t505;
    *(uint8_t*)0x7fff001fee21 = t506;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221bd75: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18227c6a0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18227c6b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822d5f47: push rbp
    *(uint8_t*)0x7fff001fee37 = t556;
    *(uint8_t*)0x7fff001fee36 = t557;
    *(uint8_t*)0x7fff001fee35 = t558;
    *(uint8_t*)0x7fff001fee34 = t559;
    *(uint8_t*)0x7fff001fee33 = t560;
    *(uint8_t*)0x7fff001fee32 = t561;
    *(uint8_t*)0x7fff001fee31 = t562;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822d5f56: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x1822d5f5f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t577;
    *(uint8_t*)0x7fff001fee0e = t578;
    *(uint8_t*)0x7fff001fee0d = t579;
    *(uint8_t*)0x7fff001fee0c = t580;
    *(uint8_t*)0x7fff001fee0b = t581;
    *(uint8_t*)0x7fff001fee0a = t582;
    *(uint8_t*)0x7fff001fee09 = t583;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x1822d5f6b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x1822d5fb6: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x3c694c160cde12c;

    // 0x1822d5fcb: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x3e417e3d388e94e2;

    // 0x1822d5fd2: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2907;

    // 0x1822d5fe2: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x3e417e3d388e94e1;

    // 0x1822d5fe9: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2937;

    // 0x1822d6009: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2981;

    // 0x1822d6020: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t584;
    *(uint8_t*)0x7fff001fedce = t585;
    *(uint8_t*)0x7fff001fedcd = t586;
    *(uint8_t*)0x7fff001fedcc = t587;
    *(uint8_t*)0x7fff001fedcb = t588;
    *(uint8_t*)0x7fff001fedca = t589;
    *(uint8_t*)0x7fff001fedc9 = t590;
    *(uint64_t*)0x7fff001fedc8 = v2996;

    // 0x1822d6034: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xbd;
    *(uint64_t*)0x7fff001fed90 = v3011;

    // 0x1822d6049: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3026;

    // 0x1822d6088: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3090;

    // 0x1822d60da: mov qword ptr [rdx + rax], rdi
    *(uint64_t*)0x7fff001fed80 = v3163;

    // 0x1822d6112: mov qword ptr [rdx + rax], r9
    *(uint64_t*)0x7fff001fed80 = v3090;

    // 0x1822d613a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x1822d621f: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3466;

    // 0x1822d6289: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001fed87 = t591;
    *(uint8_t*)0x7fff001fed86 = t592;
    *(uint8_t*)0x7fff001fed85 = t593;
    *(uint8_t*)0x7fff001fed84 = t594;
    *(uint8_t*)0x7fff001fed83 = t595;
    *(uint8_t*)0x7fff001fed82 = t596;
    *(uint8_t*)0x7fff001fed81 = t597;
    *(uint64_t*)0x7fff001fed80 = v2994;

    // 0x1822d62a4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe9545cda0f243306;

    // 0x1822d62be: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2833;

    // 0x1822d62c2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbca1654804396224;

    // 0x1822d6376: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3955;

    // 0x1822d639e: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t591;
    *(uint8_t*)0x7fff001fedd6 = t592;
    *(uint8_t*)0x7fff001fedd5 = t593;
    *(uint8_t*)0x7fff001fedd4 = t594;
    *(uint8_t*)0x7fff001fedd3 = t595;
    *(uint8_t*)0x7fff001fedd2 = t596;
    *(uint8_t*)0x7fff001fedd1 = t597;
    *(uint64_t*)0x7fff001fedd0 = v2994;

    // 0x1822d63c4: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001fed87 = t584;
    *(uint8_t*)0x7fff001fed86 = t585;
    *(uint8_t*)0x7fff001fed85 = t586;
    *(uint8_t*)0x7fff001fed84 = t587;
    *(uint8_t*)0x7fff001fed83 = t588;
    *(uint8_t*)0x7fff001fed82 = t589;
    *(uint8_t*)0x7fff001fed81 = t590;
    *(uint64_t*)0x7fff001fed80 = v2996;

    // 0x1822d63df: cmp r15, rax
    *(bytes<0>*)<sym> = t598;

    // 0x1822d63ea: movzx eax, sil
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x1822d63ee: and ecx, eax
    *(bytes<0>*)<sym> = t601;

    // 0x1822d63f3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t602;
    *(uint8_t*)0x7fff001fee06 = t603;
    *(uint8_t*)0x7fff001fee05 = t604;
    *(uint8_t*)0x7fff001fee04 = t605;
    *(uint8_t*)0x7fff001fee03 = t606;
    *(uint8_t*)0x7fff001fee02 = t607;
    *(uint8_t*)0x7fff001fee01 = t608;
    *(uint64_t*)0x7fff001fee00 = v4104;

    // 0x1822d654a: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4508;

    // 0x1822d6580: and r11d, esi
    *(bytes<0>*)<sym> = t609;

    // 0x1822d6583: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t610;
    *(uint8_t*)0x7fff001fee26 = t611;
    *(uint8_t*)0x7fff001fee25 = t612;
    *(uint8_t*)0x7fff001fee24 = t613;
    *(uint8_t*)0x7fff001fee23 = t614;
    *(uint8_t*)0x7fff001fee22 = t615;
    *(uint8_t*)0x7fff001fee21 = t616;
    *(uint64_t*)0x7fff001fee20 = v4582;

    // 0x1822d65e8: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1822d6678: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4879;

    // 0x1822d66c5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x208fee8b55576a38;

    // 0x1822d6735: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t617;
    *(uint8_t*)0x7fff001fee2e = t618;
    *(uint8_t*)0x7fff001fee2d = t619;
    *(uint8_t*)0x7fff001fee2c = t620;
    *(uint8_t*)0x7fff001fee2b = t621;
    *(uint8_t*)0x7fff001fee2a = t622;
    *(uint8_t*)0x7fff001fee29 = t623;
    *(uint64_t*)0x7fff001fee28 = v5128;

    // 0x1822d6757: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5160;

    // 0x1822d6806: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = t624;
    *(uint8_t*)0x7fff001fee46 = t625;
    *(uint8_t*)0x7fff001fee45 = t626;
    *(uint8_t*)0x7fff001fee44 = t627;
    *(uint8_t*)0x7fff001fee43 = t628;
    *(uint8_t*)0x7fff001fee42 = t629;
    *(uint8_t*)0x7fff001fee41 = t630;
    *(uint64_t*)0x7fff001fee40 = v5367;

    // 0x1822d6809: mov qword ptr [rsi + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = t631;
    *(uint8_t*)0x7fff001feeae = t632;
    *(uint8_t*)0x7fff001feead = t633;
    *(uint8_t*)0x7fff001feeac = t634;
    *(uint8_t*)0x7fff001feeab = t635;
    *(uint8_t*)0x7fff001feeaa = t636;
    *(uint8_t*)0x7fff001feea9 = t637;
    *(uint64_t*)0x7fff001feea8 = v5357;

    // 0x1822d6822: mov qword ptr [rsi + 0x90], rax
    *(uint64_t*)0x7fff001feed0 = v5407;

    // 0x1822d685e: mov qword ptr [rsi + 0x110], r11
    *(uint8_t*)0x7fff001fef57 = t638;
    *(uint8_t*)0x7fff001fef56 = t639;
    *(uint8_t*)0x7fff001fef55 = t640;
    *(uint8_t*)0x7fff001fef54 = t641;
    *(uint8_t*)0x7fff001fef53 = t642;
    *(uint8_t*)0x7fff001fef52 = t643;
    *(uint8_t*)0x7fff001fef51 = t644;
    *(uint64_t*)0x7fff001fef50 = v5478;

    // 0x1822d6865: mov qword ptr [rsi + 0x160], rbx
    *(uint8_t*)0x7fff001fefa7 = t645;
    *(uint8_t*)0x7fff001fefa6 = t646;
    *(uint8_t*)0x7fff001fefa5 = t647;
    *(uint8_t*)0x7fff001fefa4 = t648;
    *(uint8_t*)0x7fff001fefa3 = t649;
    *(uint8_t*)0x7fff001fefa2 = t650;
    *(uint8_t*)0x7fff001fefa1 = t651;
    *(uint64_t*)0x7fff001fefa0 = v5313;

    // 0x1822d6898: mov qword ptr [rsi + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t652;
    *(uint8_t*)0x7fff001fefae = t653;
    *(uint8_t*)0x7fff001fefad = t654;
    *(uint8_t*)0x7fff001fefac = t655;
    *(uint8_t*)0x7fff001fefab = t656;
    *(uint8_t*)0x7fff001fefaa = t657;
    *(uint8_t*)0x7fff001fefa9 = t658;
    *(uint64_t*)0x7fff001fefa8 = v5544;

    // 0x1822d689f: mov qword ptr [rsi + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = t659;
    *(uint8_t*)0x7fff001fefce = t660;
    *(uint8_t*)0x7fff001fefcd = t661;
    *(uint8_t*)0x7fff001fefcc = t662;
    *(uint8_t*)0x7fff001fefcb = t663;
    *(uint8_t*)0x7fff001fefca = t664;
    *(uint8_t*)0x7fff001fefc9 = t665;
    *(uint64_t*)0x7fff001fefc8 = v5335;

    // 0x1822d68ca: mov qword ptr [rsi + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5606;

    // 0x1822d68f8: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t666;
    *(uint8_t*)0x7fff001fefe6 = t667;
    *(uint8_t*)0x7fff001fefe5 = t668;
    *(uint8_t*)0x7fff001fefe4 = t669;
    *(uint8_t*)0x7fff001fefe3 = t670;
    *(uint8_t*)0x7fff001fefe2 = t671;
    *(uint8_t*)0x7fff001fefe1 = t672;
    *(uint64_t*)0x7fff001fefe0 = v5665;

    // 0x18221a1c6: test rax, rax
    *(bytes<0>*)<sym> = v5816;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x1;
    *(uint8_t*)0x7fff001ff01b = 0x7f;
    *(uint8_t*)0x7fff001ff01a = 0xff;
    *(uint8_t*)0x7fff001ff019 = 0xbd;
    *(uint128_t*)0x7fff001ff018 = 0x48000000017fffbd3d;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t673;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v5564;
    *(uint8_t*)0x7fff001ff016 = v5565;
    *(uint8_t*)0x7fff001ff015 = v5566;
    *(uint8_t*)0x7fff001ff014 = v5567;
    *(uint8_t*)0x7fff001ff013 = v5568;
    *(uint8_t*)0x7fff001ff012 = v5569;
    *(uint8_t*)0x7fff001ff011 = v5570;
    *(uint8_t*)0x7fff001ff00f = v2588;
    *(uint8_t*)0x7fff001ff00e = v2589;
    *(uint8_t*)0x7fff001ff00d = v2590;
    *(uint8_t*)0x7fff001ff00c = v2591;
    *(uint8_t*)0x7fff001ff00b = v2592;
    *(uint8_t*)0x7fff001ff00a = v2593;
    *(uint8_t*)0x7fff001ff009 = v2594;
    *(uint128_t*)0x7fff001ff008 = v5872;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t674;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v5553;
    *(uint8_t*)0x7fff001feff6 = v5554;
    *(uint8_t*)0x7fff001feff5 = v5555;
    *(uint8_t*)0x7fff001feff4 = v5556;
    *(uint8_t*)0x7fff001feff3 = v5557;
    *(uint8_t*)0x7fff001feff2 = v5558;
    *(uint8_t*)0x7fff001feff1 = v5559;
    *(uint8_t*)0x7fff001fefef = v5498;
    *(uint8_t*)0x7fff001fefee = v5499;
    *(uint8_t*)0x7fff001fefed = v5500;
    *(uint8_t*)0x7fff001fefec = v5501;
    *(uint8_t*)0x7fff001fefeb = v5502;
    *(uint8_t*)0x7fff001fefea = v5503;
    *(uint8_t*)0x7fff001fefe9 = v5504;
    *(uint128_t*)0x7fff001fefe8 = v5933;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x7f;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x1f;
    *(uint8_t*)0x7fff001fefd1 = 0xf0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x7fff001ff0000000000000000000;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t675;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2462;
    *(uint8_t*)0x7fff001fefc6 = v2463;
    *(uint8_t*)0x7fff001fefc5 = v2464;
    *(uint8_t*)0x7fff001fefc4 = v2465;
    *(uint8_t*)0x7fff001fefc3 = v2466;
    *(uint8_t*)0x7fff001fefc2 = v2467;
    *(uint8_t*)0x7fff001fefc1 = v2468;
    *(uint8_t*)0x7fff001fefbf = v2443;
    *(uint8_t*)0x7fff001fefbe = v2444;
    *(uint8_t*)0x7fff001fefbd = v2445;
    *(uint8_t*)0x7fff001fefbc = v2446;
    *(uint8_t*)0x7fff001fefbb = v2447;
    *(uint8_t*)0x7fff001fefba = v2448;
    *(uint8_t*)0x7fff001fefb9 = v2449;
    *(uint128_t*)0x7fff001fefb8 = v6024;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t676;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2413;
    *(uint8_t*)0x7fff001fefa6 = v2414;
    *(uint8_t*)0x7fff001fefa5 = v2415;
    *(uint8_t*)0x7fff001fefa4 = v2416;
    *(uint8_t*)0x7fff001fefa3 = v2417;
    *(uint8_t*)0x7fff001fefa2 = v2418;
    *(uint8_t*)0x7fff001fefa1 = v2419;
    *(uint8_t*)0x7fff001fef9f = v5487;
    *(uint8_t*)0x7fff001fef9e = v5488;
    *(uint8_t*)0x7fff001fef9d = v5489;
    *(uint8_t*)0x7fff001fef9c = v5490;
    *(uint8_t*)0x7fff001fef9b = v5491;
    *(uint8_t*)0x7fff001fef9a = v5492;
    *(uint8_t*)0x7fff001fef99 = v5493;
    *(uint128_t*)0x7fff001fef98 = v6085;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t677;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2334;
    *(uint8_t*)0x7fff001fef66 = v2335;
    *(uint8_t*)0x7fff001fef65 = v2336;
    *(uint8_t*)0x7fff001fef64 = v2337;
    *(uint8_t*)0x7fff001fef63 = v2338;
    *(uint8_t*)0x7fff001fef62 = v2339;
    *(uint8_t*)0x7fff001fef61 = v2340;
    *(uint8_t*)0x7fff001fef5f = v2315;
    *(uint8_t*)0x7fff001fef5e = v2316;
    *(uint8_t*)0x7fff001fef5d = v2317;
    *(uint8_t*)0x7fff001fef5c = v2318;
    *(uint8_t*)0x7fff001fef5b = v2319;
    *(uint8_t*)0x7fff001fef5a = v2320;
    *(uint8_t*)0x7fff001fef59 = v2321;
    *(uint128_t*)0x7fff001fef58 = v6206;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t678;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v5381;
    *(uint8_t*)0x7fff001feef6 = v5382;
    *(uint8_t*)0x7fff001feef5 = v5383;
    *(uint8_t*)0x7fff001feef4 = v5384;
    *(uint8_t*)0x7fff001feef3 = v5385;
    *(uint8_t*)0x7fff001feef2 = v5386;
    *(uint8_t*)0x7fff001feef1 = v5387;
    *(uint8_t*)0x7fff001feeef = v2179;
    *(uint8_t*)0x7fff001feeee = v2180;
    *(uint8_t*)0x7fff001feeed = v2181;
    *(uint8_t*)0x7fff001feeec = v2182;
    *(uint8_t*)0x7fff001feeeb = v2183;
    *(uint8_t*)0x7fff001feeea = v2184;
    *(uint8_t*)0x7fff001feee9 = v2185;
    *(uint128_t*)0x7fff001feee8 = v6417;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t679;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2187;
    *(uint8_t*)0x7fff001feee6 = v2188;
    *(uint8_t*)0x7fff001feee5 = v2189;
    *(uint8_t*)0x7fff001feee4 = v2190;
    *(uint8_t*)0x7fff001feee3 = v2191;
    *(uint8_t*)0x7fff001feee2 = v2192;
    *(uint8_t*)0x7fff001feee1 = v2193;
    *(uint8_t*)0x7fff001feee0 = v2194;
    *(uint8_t*)0x7fff001feedf = v2168;
    *(uint8_t*)0x7fff001feede = v2169;
    *(uint8_t*)0x7fff001feedd = v2170;
    *(uint8_t*)0x7fff001feedc = v2171;
    *(uint8_t*)0x7fff001feedb = v2172;
    *(uint8_t*)0x7fff001feeda = v2173;
    *(uint8_t*)0x7fff001feed9 = v2174;
    *(uint128_t*)0x7fff001feed8 = v6448;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t680;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v2138;
    *(uint8_t*)0x7fff001feec6 = v2139;
    *(uint8_t*)0x7fff001feec5 = v2140;
    *(uint8_t*)0x7fff001feec4 = v2141;
    *(uint8_t*)0x7fff001feec3 = v2142;
    *(uint8_t*)0x7fff001feec2 = v2143;
    *(uint8_t*)0x7fff001feec1 = v2144;
    *(uint8_t*)0x7fff001feebf = v2127;
    *(uint8_t*)0x7fff001feebe = v2128;
    *(uint8_t*)0x7fff001feebd = v2129;
    *(uint8_t*)0x7fff001feebc = v2130;
    *(uint8_t*)0x7fff001feebb = v2131;
    *(uint8_t*)0x7fff001feeba = v2132;
    *(uint8_t*)0x7fff001feeb9 = v2133;
    *(uint128_t*)0x7fff001feeb8 = v6509;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t681;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2116;
    *(uint8_t*)0x7fff001feeb6 = v2117;
    *(uint8_t*)0x7fff001feeb5 = v2118;
    *(uint8_t*)0x7fff001feeb4 = v2119;
    *(uint8_t*)0x7fff001feeb3 = v2120;
    *(uint8_t*)0x7fff001feeb2 = v2121;
    *(uint8_t*)0x7fff001feeb1 = v2122;
    *(uint8_t*)0x7fff001feeaf = v2097;
    *(uint8_t*)0x7fff001feeae = v2098;
    *(uint8_t*)0x7fff001feead = v2099;
    *(uint8_t*)0x7fff001feeac = v2100;
    *(uint8_t*)0x7fff001feeab = v2101;
    *(uint8_t*)0x7fff001feeaa = v2102;
    *(uint8_t*)0x7fff001feea9 = v2103;
    *(uint128_t*)0x7fff001feea8 = v6540;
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
    *(uint8_t*)0x7fff001fee9d = 0x60;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x4;
    *(uint128_t*)0x7fff001fee98 = 0x600000000400;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t682;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee97 = v2075;
    *(uint8_t*)0x7fff001fee96 = v2076;
    *(uint8_t*)0x7fff001fee95 = v2077;
    *(uint8_t*)0x7fff001fee94 = v2078;
    *(uint8_t*)0x7fff001fee93 = v2079;
    *(uint8_t*)0x7fff001fee92 = v2080;
    *(uint8_t*)0x7fff001fee91 = v2081;
    *(uint8_t*)0x7fff001fee8f = v5370;
    *(uint8_t*)0x7fff001fee8e = v5371;
    *(uint8_t*)0x7fff001fee8d = v5372;
    *(uint8_t*)0x7fff001fee8c = v5373;
    *(uint8_t*)0x7fff001fee8b = v5374;
    *(uint8_t*)0x7fff001fee8a = v5375;
    *(uint8_t*)0x7fff001fee89 = v5376;
    *(uint128_t*)0x7fff001fee88 = v6601;

    // 0x1822f8791: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee8f = t683;
    *(uint8_t*)0x7fff001fee8e = t684;
    *(uint8_t*)0x7fff001fee8d = t685;
    *(uint8_t*)0x7fff001fee8c = t686;
    *(uint8_t*)0x7fff001fee8b = t687;
    *(uint8_t*)0x7fff001fee8a = t688;
    *(uint8_t*)0x7fff001fee89 = t689;
    *(uint64_t*)0x7fff001fee88 = v6656;

    // 0x1822f87a2: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff027 = t690;
    *(uint8_t*)0x7fff001ff026 = t691;
    *(uint8_t*)0x7fff001ff025 = t692;
    *(uint8_t*)0x7fff001ff024 = t693;
    *(uint8_t*)0x7fff001ff023 = t694;
    *(uint8_t*)0x7fff001ff022 = t695;
    *(uint8_t*)0x7fff001ff021 = t696;
    *(uint64_t*)0x7fff001ff020 = v6677;

    // 0x1822d5f47: push rbp
    *(uint8_t*)0x7fff001fee77 = t697;
    *(uint8_t*)0x7fff001fee76 = t698;
    *(uint8_t*)0x7fff001fee75 = t699;
    *(uint8_t*)0x7fff001fee74 = t700;
    *(uint8_t*)0x7fff001fee73 = t701;
    *(uint8_t*)0x7fff001fee72 = t702;
    *(uint8_t*)0x7fff001fee71 = t703;
    *(uint64_t*)0x7fff001fee70 = v5812;

    // 0x1822d5f56: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee3f = t704;
    *(uint8_t*)0x7fff001fee3e = t705;
    *(uint8_t*)0x7fff001fee3d = t706;
    *(uint8_t*)0x7fff001fee3c = t707;
    *(uint8_t*)0x7fff001fee3b = t708;
    *(uint8_t*)0x7fff001fee3a = t709;
    *(uint8_t*)0x7fff001fee39 = t710;
    *(uint64_t*)0x7fff001fee38 = v6738;

    // 0x1822d5f5f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee4f = t711;
    *(uint8_t*)0x7fff001fee4e = t712;
    *(uint8_t*)0x7fff001fee4d = t713;
    *(uint8_t*)0x7fff001fee4c = t714;
    *(uint8_t*)0x7fff001fee4b = t715;
    *(uint8_t*)0x7fff001fee4a = t716;
    *(uint8_t*)0x7fff001fee49 = t717;
    *(uint64_t*)0x7fff001fee48 = v6751;

    // 0x1822d5f6b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6764;

    // 0x1822d5fb6: cmp r13, rdx
    *(bytes<0>*)<sym> = t718;

    // 0x1822d5fcb: cmp r13, rdx
    *(bytes<0>*)<sym> = t719;

    // 0x1822d5fd2: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee60 = v6853;

    // 0x1822d5fe2: cmp r13, rdx
    *(bytes<0>*)<sym> = t720;

    // 0x1822d5fe9: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6883;

    // 0x1822d5ff0: mov edx, esi
    *(bytes<0>*)<sym> = t721;

    // 0x1822d5ff4: movzx esi, dl
    *(bytes<0>*)<sym> = t722;
    *(bytes<0>*)<sym> = t723;

    // 0x1822d6009: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001feddf = t724;
    *(uint8_t*)0x7fff001fedde = t725;
    *(uint8_t*)0x7fff001feddd = t726;
    *(uint8_t*)0x7fff001feddc = t727;
    *(uint8_t*)0x7fff001feddb = t728;
    *(uint8_t*)0x7fff001fedda = t729;
    *(uint8_t*)0x7fff001fedd9 = t730;
    *(uint64_t*)0x7fff001fedd8 = v6930;

    // 0x1822d6020: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fee0f = t731;
    *(uint8_t*)0x7fff001fee0e = t732;
    *(uint8_t*)0x7fff001fee0d = t733;
    *(uint8_t*)0x7fff001fee0c = t734;
    *(uint8_t*)0x7fff001fee0b = t735;
    *(uint8_t*)0x7fff001fee0a = t736;
    *(uint8_t*)0x7fff001fee09 = t737;
    *(uint64_t*)0x7fff001fee08 = v6945;

    // 0x1822d6034: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x7f;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xbd;
    *(uint64_t*)0x7fff001fedd0 = v6960;

    // 0x1822d6049: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6975;

    // 0x1822d6088: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7039;

    // 0x1822d60da: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001fedc7 = t738;
    *(uint8_t*)0x7fff001fedc6 = t739;
    *(uint8_t*)0x7fff001fedc5 = t740;
    *(uint8_t*)0x7fff001fedc4 = t741;
    *(uint8_t*)0x7fff001fedc3 = t742;
    *(uint8_t*)0x7fff001fedc2 = t743;
    *(uint8_t*)0x7fff001fedc1 = t744;
    *(uint64_t*)0x7fff001fedc0 = v7112;

    // 0x1822d6112: mov qword ptr [rdx + rax], r9
    *(uint64_t*)0x7fff001fedc0 = v7039;

    // 0x1822d613a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v6777;

    // 0x1822d621f: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee57 = t745;
    *(uint8_t*)0x7fff001fee56 = t746;
    *(uint8_t*)0x7fff001fee55 = t747;
    *(uint8_t*)0x7fff001fee54 = t748;
    *(uint8_t*)0x7fff001fee53 = t749;
    *(uint8_t*)0x7fff001fee52 = t750;
    *(uint8_t*)0x7fff001fee51 = t751;
    *(uint64_t*)0x7fff001fee50 = v7415;

    // 0x1822d6289: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001fedc7 = t752;
    *(uint8_t*)0x7fff001fedc6 = t753;
    *(uint8_t*)0x7fff001fedc5 = t754;
    *(uint8_t*)0x7fff001fedc4 = t755;
    *(uint8_t*)0x7fff001fedc3 = t756;
    *(uint8_t*)0x7fff001fedc2 = t757;
    *(uint8_t*)0x7fff001fedc1 = t758;
    *(uint64_t*)0x7fff001fedc0 = v6943;

    // 0x1822d62a4: cmp r10, rcx
    *(bytes<0>*)<sym> = t759;

    // 0x1822d62ab: and r14d, ebx
    *(bytes<0>*)<sym> = t760;

    // 0x1822d62be: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee5f = t761;
    *(uint8_t*)0x7fff001fee5e = t762;
    *(uint8_t*)0x7fff001fee5d = t763;
    *(uint8_t*)0x7fff001fee5c = t764;
    *(uint8_t*)0x7fff001fee5b = t765;
    *(uint8_t*)0x7fff001fee5a = t766;
    *(uint8_t*)0x7fff001fee59 = t767;
    *(uint64_t*)0x7fff001fee58 = v6779;

    // 0x1822d62c2: cmp r13, rcx
    *(bytes<0>*)<sym> = t768;

    // 0x1822d6370: mov r10d, r13d
    *(bytes<0>*)<sym> = t769;

    // 0x1822d6373: and r10d, esi
    *(bytes<0>*)<sym> = t770;

    // 0x1822d6376: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fee07 = t771;
    *(uint8_t*)0x7fff001fee06 = t772;
    *(uint8_t*)0x7fff001fee05 = t773;
    *(uint8_t*)0x7fff001fee04 = t774;
    *(uint8_t*)0x7fff001fee03 = t775;
    *(uint8_t*)0x7fff001fee02 = t776;
    *(uint8_t*)0x7fff001fee01 = t777;
    *(uint64_t*)0x7fff001fee00 = v7907;

    // 0x1822d639e: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fee17 = t752;
    *(uint8_t*)0x7fff001fee16 = t753;
    *(uint8_t*)0x7fff001fee15 = t754;
    *(uint8_t*)0x7fff001fee14 = t755;
    *(uint8_t*)0x7fff001fee13 = t756;
    *(uint8_t*)0x7fff001fee12 = t757;
    *(uint8_t*)0x7fff001fee11 = t758;
    *(uint64_t*)0x7fff001fee10 = v6943;

    // 0x1822d63c4: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001fedc7 = t731;
    *(uint8_t*)0x7fff001fedc6 = t732;
    *(uint8_t*)0x7fff001fedc5 = t733;
    *(uint8_t*)0x7fff001fedc4 = t734;
    *(uint8_t*)0x7fff001fedc3 = t735;
    *(uint8_t*)0x7fff001fedc2 = t736;
    *(uint8_t*)0x7fff001fedc1 = t737;
    *(uint64_t*)0x7fff001fedc0 = v6945;

    // 0x1822d63df: cmp r15, rax
    *(bytes<0>*)<sym> = t778;

    // 0x1822d63ea: movzx eax, sil
    *(bytes<0>*)<sym> = t779;
    *(bytes<0>*)<sym> = t780;

    // 0x1822d63ee: and ecx, eax
    *(bytes<0>*)<sym> = t781;

    // 0x1822d63f3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee47 = t782;
    *(uint8_t*)0x7fff001fee46 = t783;
    *(uint8_t*)0x7fff001fee45 = t784;
    *(uint8_t*)0x7fff001fee44 = t785;
    *(uint8_t*)0x7fff001fee43 = t786;
    *(uint8_t*)0x7fff001fee42 = t787;
    *(uint8_t*)0x7fff001fee41 = t788;
    *(uint64_t*)0x7fff001fee40 = v8056;

    // 0x1822d6531: mov ebx, esi
    *(bytes<0>*)<sym> = t789;

    // 0x1822d6547: movzx esi, bl
    *(bytes<0>*)<sym> = t790;
    *(bytes<0>*)<sym> = t791;

    // 0x1822d654a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001fee1f = t792;
    *(uint8_t*)0x7fff001fee1e = t793;
    *(uint8_t*)0x7fff001fee1d = t794;
    *(uint8_t*)0x7fff001fee1c = t795;
    *(uint8_t*)0x7fff001fee1b = t796;
    *(uint8_t*)0x7fff001fee1a = t797;
    *(uint8_t*)0x7fff001fee19 = t798;
    *(uint64_t*)0x7fff001fee18 = v8463;

    // 0x1822d6580: and r11d, esi
    *(bytes<0>*)<sym> = t799;

    // 0x1822d6583: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee67 = t800;
    *(uint8_t*)0x7fff001fee66 = t801;
    *(uint8_t*)0x7fff001fee65 = t802;
    *(uint8_t*)0x7fff001fee64 = t803;
    *(uint8_t*)0x7fff001fee63 = t804;
    *(uint8_t*)0x7fff001fee62 = t805;
    *(uint8_t*)0x7fff001fee61 = t806;
    *(uint64_t*)0x7fff001fee60 = v8537;

    // 0x1822d65e8: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xee;
    *(uint64_t*)0x7fff001fee20 = v6633;

    // 0x1822d6658: mov ebx, edi
    *(bytes<0>*)<sym> = t807;

    // 0x1822d6675: movzx edi, bl
    *(bytes<0>*)<sym> = t808;
    *(bytes<0>*)<sym> = t809;

    // 0x1822d6678: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fee2f = t810;
    *(uint8_t*)0x7fff001fee2e = t811;
    *(uint8_t*)0x7fff001fee2d = t812;
    *(uint8_t*)0x7fff001fee2c = t813;
    *(uint8_t*)0x7fff001fee2b = t814;
    *(uint8_t*)0x7fff001fee2a = t815;
    *(uint8_t*)0x7fff001fee29 = t816;
    *(uint64_t*)0x7fff001fee28 = v8837;

    // 0x1822d66c5: cmp rsi, rax
    *(bytes<0>*)<sym> = t817;

    // 0x1822d66ee: movzx ecx, bl
    *(bytes<0>*)<sym> = t818;
    *(bytes<0>*)<sym> = t819;

    // 0x1822d66f1: and r14d, ecx
    *(bytes<0>*)<sym> = t820;

    // 0x1822d6735: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee6f = t821;
    *(uint8_t*)0x7fff001fee6e = t822;
    *(uint8_t*)0x7fff001fee6d = t823;
    *(uint8_t*)0x7fff001fee6c = t824;
    *(uint8_t*)0x7fff001fee6b = t825;
    *(uint8_t*)0x7fff001fee6a = t826;
    *(uint8_t*)0x7fff001fee69 = t827;
    *(uint64_t*)0x7fff001fee68 = v9089;

    // 0x1822d6757: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee37 = t828;
    *(uint8_t*)0x7fff001fee36 = t829;
    *(uint8_t*)0x7fff001fee35 = t830;
    *(uint8_t*)0x7fff001fee34 = t831;
    *(uint8_t*)0x7fff001fee33 = t832;
    *(uint8_t*)0x7fff001fee32 = t833;
    *(uint8_t*)0x7fff001fee31 = t834;
    *(uint64_t*)0x7fff001fee30 = v9121;

    // 0x1822d6777: movzx r12d, al
    *(bytes<0>*)<sym> = t835;
    *(bytes<0>*)<sym> = t836;

    // 0x1822d677b: and r12d, 1
    *(bytes<0>*)<sym> = t837;

    // 0x1822d6806: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee8f = t838;
    *(uint8_t*)0x7fff001fee8e = t839;
    *(uint8_t*)0x7fff001fee8d = t840;
    *(uint8_t*)0x7fff001fee8c = t841;
    *(uint8_t*)0x7fff001fee8b = t842;
    *(uint8_t*)0x7fff001fee8a = t843;
    *(uint8_t*)0x7fff001fee89 = t844;
    *(uint64_t*)0x7fff001fee88 = v9331;

    // 0x1822d6809: mov qword ptr [rsi + 0x68], rax
    *(uint8_t*)0x7fff001feef7 = t845;
    *(uint8_t*)0x7fff001feef6 = t846;
    *(uint8_t*)0x7fff001feef5 = t847;
    *(uint8_t*)0x7fff001feef4 = t848;
    *(uint8_t*)0x7fff001feef3 = t849;
    *(uint8_t*)0x7fff001feef2 = t850;
    *(uint8_t*)0x7fff001feef1 = t851;
    *(uint64_t*)0x7fff001feef0 = v9321;

    // 0x1822d6822: mov qword ptr [rsi + 0x90], rax
    *(uint8_t*)0x7fff001fef1f = t852;
    *(uint8_t*)0x7fff001fef1e = t853;
    *(uint8_t*)0x7fff001fef1d = t854;
    *(uint8_t*)0x7fff001fef1c = t855;
    *(uint8_t*)0x7fff001fef1b = t856;
    *(uint8_t*)0x7fff001fef1a = t857;
    *(uint8_t*)0x7fff001fef19 = t858;
    *(uint64_t*)0x7fff001fef18 = v9371;

    // 0x1822d685e: mov qword ptr [rsi + 0x110], r11
    *(uint8_t*)0x7fff001fef9f = t859;
    *(uint8_t*)0x7fff001fef9e = t860;
    *(uint8_t*)0x7fff001fef9d = t861;
    *(uint8_t*)0x7fff001fef9c = t862;
    *(uint8_t*)0x7fff001fef9b = t863;
    *(uint8_t*)0x7fff001fef9a = t864;
    *(uint8_t*)0x7fff001fef99 = t865;
    *(uint64_t*)0x7fff001fef98 = v9442;

    // 0x1822d6865: mov qword ptr [rsi + 0x160], rbx
    *(uint8_t*)0x7fff001fefef = t866;
    *(uint8_t*)0x7fff001fefee = t867;
    *(uint8_t*)0x7fff001fefed = t868;
    *(uint8_t*)0x7fff001fefec = t869;
    *(uint8_t*)0x7fff001fefeb = t870;
    *(uint8_t*)0x7fff001fefea = t871;
    *(uint8_t*)0x7fff001fefe9 = t872;
    *(uint64_t*)0x7fff001fefe8 = v9277;

    // 0x1822d6898: mov qword ptr [rsi + 0x168], rdx
    *(uint8_t*)0x7fff001feff7 = t873;
    *(uint8_t*)0x7fff001feff6 = t874;
    *(uint8_t*)0x7fff001feff5 = t875;
    *(uint8_t*)0x7fff001feff4 = t876;
    *(uint8_t*)0x7fff001feff3 = t877;
    *(uint8_t*)0x7fff001feff2 = t878;
    *(uint8_t*)0x7fff001feff1 = t879;
    *(uint64_t*)0x7fff001feff0 = v9508;

    // 0x1822d689f: mov qword ptr [rsi + 0x188], r14
    *(uint8_t*)0x7fff001ff017 = t880;
    *(uint8_t*)0x7fff001ff016 = t881;
    *(uint8_t*)0x7fff001ff015 = t882;
    *(uint8_t*)0x7fff001ff014 = t883;
    *(uint8_t*)0x7fff001ff013 = t884;
    *(uint8_t*)0x7fff001ff012 = t885;
    *(uint8_t*)0x7fff001ff011 = t886;
    *(uint64_t*)0x7fff001ff010 = v9299;

    // 0x1822d68ca: mov qword ptr [rsi + 0x198], rdx
    *(uint8_t*)0x7fff001ff027 = t887;
    *(uint8_t*)0x7fff001ff026 = t888;
    *(uint8_t*)0x7fff001ff025 = t889;
    *(uint8_t*)0x7fff001ff024 = t890;
    *(uint8_t*)0x7fff001ff023 = t891;
    *(uint8_t*)0x7fff001ff022 = t892;
    *(uint8_t*)0x7fff001ff021 = t893;
    *(uint64_t*)0x7fff001ff020 = v9570;

    // 0x1822d68f8: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001ff02f = t894;
    *(uint8_t*)0x7fff001ff02e = t895;
    *(uint8_t*)0x7fff001ff02d = t896;
    *(uint8_t*)0x7fff001ff02c = t897;
    *(uint8_t*)0x7fff001ff02b = t898;
    *(uint8_t*)0x7fff001ff02a = t899;
    *(uint8_t*)0x7fff001ff029 = t900;
    *(uint64_t*)0x7fff001ff028 = v9629;

    // 0x1822231ce: call 0x18221a20d
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x82;
    *(uint8_t*)0x7fff001fee82 = 0x22;
    *(uint8_t*)0x7fff001fee81 = 0x31;
    *(uint64_t*)0x7fff001fee80 = 0x1822231d3;
```
