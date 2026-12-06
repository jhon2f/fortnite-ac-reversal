# Devirtualized pseudocode — chain bdll_18039de78

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039de78` |
| seed | `0x22d92bff4c4fcc4` |
| insns_emulated | `1475` |
| expected_insns | `390` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1239 |
| raw mem_writes | 2626 |
| stmts after lifting | 3865 |
| constant-only writes before fold | 1497 |
| constant-only writes after fold  | 1497 |
| byte-stores coalesced | 225 |
| stmts killed by DCE | 1053 |
| CSE duplicate RHS avoided | 544 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xae78141559f50bec
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3248 ^ v3246)
    t2 = (v3250 * v3246)
    t3 = (v3261 >> 0x3c)
    t4 = (v3270 >> 0x20)
    t5 = (v3272 >> (zext<64>(extract<7:0>(v3263)) & 0x3f))
    t6 = (v3288 ^ v3286)
    t7 = (v3290 * v3286)
    t8 = (v3301 >> 0x3c)
    t9 = (v3310 >> 0x20)
   t10 = (v3312 >> (zext<64>(extract<7:0>(v3303)) & 0x3f))
   t11 = (v3279 ^ v3257)
   t12 = (v3326 * v3246)
   t13 = (v3319 ^ v3297)
   t14 = (v3337 * v3286)
   t15 = (v3333 ^ v3344)
   t16 = (v3355 ^ v3348)
   t17 = (v3366 ^ v3364)
   t18 = (v3368 * v3364)
   t19 = (v3379 >> 0x3c)
   t20 = (v3388 >> 0x20)
   t21 = (v3390 >> (zext<64>(extract<7:0>(v3381)) & 0x3f))
   t22 = (v3397 ^ v3375)
   t23 = (v3404 * v3364)
   t24 = (v3411 ^ v3344)
   t25 = (v3422 ^ v3415)
   t26 = (v3424 | v3357)
   t27 = concat(extract<63:8>(v3357), ((v3460 == 1) ? 0x1 : 0x0))
   t28 = (v3466 ^ v3464)
   t29 = (v3468 * v3464)
   t30 = (v3479 >> 0x3c)
   t31 = (v3488 >> 0x20)
   t32 = (v3490 >> (zext<64>(extract<7:0>(v3481)) & 0x3f))
   t33 = (v3497 ^ v3475)
   t34 = (v3504 * v3464)
   t35 = concat(0x0, (0x1 & ((v3460 == 1) ? 0x1 : 0x0)))
   t36 = (v3511 ^ v3344)
   t37 = concat(0x0, ((v3541 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3548)
   t39 = zext<?>(v3551)
   t40 = (v3559 | v3437)
   t41 = (v3579 | v3586)
   t42 = (v3600 * v3593)
   t43 = (v3606 + v3602)
   t44 = (v3616 * v3593)
   t45 = (v3622 + v3618)
   t46 = (v3608 * v2051)
   t47 = (v3624 * v2058)
   t48 = (v3244 ^ v3923)
   t49 = (v3925 * v3923)
   t50 = (v3936 >> 0x3c)
   t51 = (v3945 >> 0x20)
   t52 = (v3947 >> (zext<64>(extract<7:0>(v3938)) & 0x3f))
   t53 = (v3954 ^ v3932)
   t54 = (v3968 * v3923)
   t55 = (v3975 ^ v3344)
   t56 = (v4016 - v4012)
   t57 = (v4032 + v4024)
   t58 = (v4034 * v4070)
   t59 = (v4062 + v4072)
   t60 = (v4114 * v3586)
   t61 = (v4188 - v4158)
   t62 = (v4203 + v4195)
   t63 = (v4213 * v3586)
   t64 = (v4221 + v4176)
   t65 = -(v4246)
   t66 = (v4282 * v3586)
   t67 = (v4290 + v4258)
   t68 = (v4315 - v4328)
   t69 = (v4362 + v4354)
   t70 = (v4372 * v3586)
   t71 = (v4380 + v4346)
   t72 = (v4418 * v3586)
   t73 = (v4426 + v4416)
   t74 = (v4515 * v4070)
   t75 = (v4527 + v4523)
   t76 = (v4535 + v4076)
   t77 = (v4551 + v4543)
   t78 = zext<?>(v4672)
   t79 = (v4675 * v4673)
   t80 = zext<?>(v4681)
   t81 = zext<?>(v4693)
   t82 = (v4723 & 0xf)
   t83 = (v4725 - 0x10)
   t84 = (v4601 - v4732)
   t85 = (v4673 - v4732)
   t86 = (v4593 + v4732)
   t87 = (v4740 + 0x80)
   t88 = (v4756 - 0x80)
   t89 = (v4926 + 0x80)
   t90 = (v4934 - 0x80)
   t91 = (v5103 + 0x80)
   t92 = (v5111 - 0x80)
   t93 = (v5280 + 0x80)
   t94 = (v5288 - 0x80)
   t95 = (0xf + v5465)
   t96 = (v5482 & 0xfffffffffffffff0)
   t97 = (v5491 >> 0x4)
   t98 = (v6296 - v6330)
   t99 = (v6485 + v6478)
  t100 = (v6501 + v6493)
  t101 = (v6629 ^ v6627)
  t102 = (v6631 * v6627)
  t103 = (v6642 >> 0x3c)
  t104 = (v6651 >> 0x20)
  t105 = (v6653 >> (zext<64>(extract<7:0>(v6644)) & 0x3f))
  t106 = (v6660 ^ v6638)
  t107 = (v6677 * v6627)
  t108 = (v6690 ^ v6688)
  t109 = (v6692 * v6688)
  t110 = (v6703 >> 0x3c)
  t111 = (v6712 >> 0x20)
  t112 = (v6714 >> (zext<64>(extract<7:0>(v6705)) & 0x3f))
  t113 = (v6721 ^ v6699)
  t114 = (v6728 * v6688)
  t115 = (v6684 ^ v6735)
  t116 = (v6746 + v6739)
  t117 = (v6769 ^ v6767)
  t118 = (v6771 * v6767)
  t119 = (v6782 >> 0x3c)
  t120 = (v6791 >> 0x20)
  t121 = (v6793 >> (zext<64>(extract<7:0>(v6784)) & 0x3f))
  t122 = (v6800 ^ v6778)
  t123 = (v6807 * v6767)
  t124 = (v6814 ^ v6735)
  t125 = (v6827 ^ v6825)
  t126 = (v6829 * v6825)
  t127 = (v6840 >> 0x3c)
  t128 = (v6849 >> 0x20)
  t129 = (v6851 >> (zext<64>(extract<7:0>(v6842)) & 0x3f))
  t130 = (v6865 ^ v6818)
  t131 = (v6858 ^ v6836)
  t132 = (v6874 * v6825)
  t133 = (v6881 ^ v6735)
  t134 = (v6892 ^ v6885)
  t135 = (v6894 | v6867)
  t136 = concat(0x0, ((v7014 == 1) ? 0x1 : 0x0))
  t137 = (v6625 ^ v7018)
  t138 = (v7020 * v7018)
  t139 = (v7031 >> 0x3c)
  t140 = (v7040 >> 0x20)
  t141 = (v7042 >> (zext<64>(extract<7:0>(v7033)) & 0x3f))
  t142 = (v7049 ^ v7027)
  t143 = (v7056 * v7018)
  t144 = (v7063 ^ v6735)
  t145 = concat(0x0, ((v7102 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v7264)
  t147 = (v7265 * v6748)
  t148 = (v7311 ^ v7309)
  t149 = (v7313 * v7309)
  t150 = (v7324 >> 0x3c)
  t151 = (v7333 >> 0x20)
  t152 = (v7335 >> (zext<64>(extract<7:0>(v7326)) & 0x3f))
  t153 = (v7342 ^ v7320)
  t154 = (v7362 * v7309)
  t155 = (v7375 ^ v7373)
  t156 = (v7377 * v7373)
  t157 = (v7388 >> 0x3c)
  t158 = (v7397 >> 0x20)
  t159 = (v7399 >> (zext<64>(extract<7:0>(v7390)) & 0x3f))
  t160 = (v7406 ^ v7384)
  t161 = (v7413 * v7373)
  t162 = (v7420 ^ v7369)
  t163 = (v7431 ^ v7424)
  t164 = (v7442 ^ v7440)
  t165 = (v7444 * v7440)
  t166 = (v7455 >> 0x3c)
  t167 = (v7464 >> 0x20)
  t168 = (v7466 >> (zext<64>(extract<7:0>(v7457)) & 0x3f))
  t169 = (v7473 ^ v7451)
  t170 = (v7480 * v7440)
  t171 = (v7487 ^ v7369)
  t172 = (v7498 ^ v7491)
  t173 = (v7547 - v7272)
  t174 = (v7549 + 0x56f38)
  t175 = (v7500 | v7433)
  t176 = concat(0x0, ((v7574 == 1) ? 0x1 : 0x0))
  t177 = (v7580 ^ v7578)
  t178 = (v7595 * v7578)
  t179 = (v7606 >> 0x3c)
  t180 = (v7615 >> 0x20)
  t181 = (v7617 >> (zext<64>(extract<7:0>(v7608)) & 0x3f))
  t182 = (v7624 ^ v7602)
  t183 = (v7631 * v7578)
  t184 = concat(0x0, (0x1 & ((v7574 == 1) ? 0x1 : 0x0)))
  t185 = (v7638 ^ v7369)
  t186 = concat(0x0, ((v7671 == 1) ? 0x1 : 0x0))
  t187 = (v7582 ^ v7677)
  t188 = (v7679 * v7677)
  t189 = (v7690 >> 0x3c)
  t190 = (v7699 >> 0x20)
  t191 = (v7701 >> (zext<64>(extract<7:0>(v7692)) & 0x3f))
  t192 = zext<?>(v7716)
  t193 = zext<?>(v7719)
  t194 = (v7708 ^ v7686)
  t195 = (v7738 * v7677)
  t196 = (v7745 ^ v7369)
  t197 = (v7272 + v7104)
  t198 = (v7272 + v7565)
  t199 = (v7788 - v7780)
  t200 = (v7798 + v7790)
  t201 = (v7800 * v7720)
  t202 = (v7871 ^ v7867)
  t203 = (v7873 * v7867)
  t204 = (v7884 >> 0x3c)
  t205 = (v7893 >> 0x20)
  t206 = (v7895 >> (zext<64>(extract<7:0>(v7886)) & 0x3f))
  t207 = (v7911 ^ v7909)
  t208 = (v7915 * v7909)
  t209 = (v7926 >> 0x3c)
  t210 = (v7935 >> 0x20)
  t211 = (v7937 >> (zext<64>(extract<7:0>(v7928)) & 0x3f))
  t212 = (v7902 ^ v7880)
  t213 = (v7951 * v7867)
  t214 = (v7944 ^ v7922)
  t215 = (v7962 * v7909)
  t216 = (v7969 ^ v7958)
  t217 = (v7980 ^ v7973)
  t218 = (v8006 ^ v8002)
  t219 = (v8008 * v8002)
  t220 = (v8019 >> 0x3c)
  t221 = (v8028 >> 0x20)
  t222 = (v8030 >> (zext<64>(extract<7:0>(v8021)) & 0x3f))
  t223 = (v8037 ^ v8015)
  t224 = (v8044 * v8002)
  t225 = (v8051 ^ v7958)
  t226 = (v8062 ^ v8055)
  t227 = (v7780 + v7808)
  t228 = (v8110 - v8102)
  t229 = (v8126 | v8064)
  t230 = concat(extract<63:8>(v8055), ((v8133 == 1) ? 0x1 : 0x0))
  t231 = (v8139 ^ v8137)
  t232 = (v8141 * v8137)
  t233 = (v8152 >> 0x3c)
  t234 = (v8161 >> 0x20)
  t235 = (v8163 >> (zext<64>(extract<7:0>(v8154)) & 0x3f))
  t236 = (v8170 ^ v8148)
  t237 = (v8192 * v8137)
  t238 = concat(0x0, (0x1 & ((v8133 == 1) ? 0x1 : 0x0)))
  t239 = (v8199 ^ v7958)
  t240 = (v8217 ^ v8210)
  t241 = concat(0x0, ((v8224 == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v8242)
  t243 = zext<?>(v8245)
  t244 = (v8268 ^ v8266)
  t245 = (v8270 * v8266)
  t246 = (v8281 >> 0x3c)
  t247 = (v8290 >> 0x20)
  t248 = (v8292 >> (zext<64>(extract<7:0>(v8283)) & 0x3f))
  t249 = (v8299 ^ v8277)
  t250 = (v8306 * v8266)
  t251 = (v8313 ^ v7958)
  t252 = (v8317 - v8102)
  t253 = (v8324 - v8124)
  t254 = (v8353 + v8345)
  t255 = (v8355 * v8253)
  t256 = (v8332 + v8363)
  t257 = (v8380 - v8102)
  t258 = (v8382 - v8367)
  t259 = (v8406 ^ v8404)
  t260 = (v8408 * v8404)
  t261 = (v8419 >> 0x3c)
  t262 = (v8428 >> 0x20)
  t263 = (v8430 >> (zext<64>(extract<7:0>(v8421)) & 0x3f))
  t264 = (v8446 ^ v8444)
  t265 = (v8448 * v8444)
  t266 = (v8459 >> 0x3c)
  t267 = (v8468 >> 0x20)
  t268 = (v8470 >> (zext<64>(extract<7:0>(v8461)) & 0x3f))
  t269 = (v8437 ^ v8415)
  t270 = (v8484 * v8404)
  t271 = (v8477 ^ v8455)
  t272 = (v8495 * v8444)
  t273 = (v8502 ^ v8491)
  t274 = (v8513 ^ v8506)
  t275 = (v8524 ^ v8522)
  t276 = (v8526 * v8522)
  t277 = (v8537 >> 0x3c)
  t278 = (v8546 >> 0x20)
  t279 = (v8548 >> (zext<64>(extract<7:0>(v8539)) & 0x3f))
  t280 = (v8555 ^ v8533)
  t281 = (v8562 * v8522)
  t282 = (v8569 ^ v8491)
  t283 = (v8580 ^ v8573)
  t284 = (v8582 | v8515)
  t285 = concat(0xfd8127, ((v8639 == 1) ? 0x1 : 0x0))
  t286 = (v8645 ^ v8643)
  t287 = (v8647 * v8643)
  t288 = (v8658 >> 0x3c)
  t289 = (v8667 >> 0x20)
  t290 = (v8669 >> (zext<64>(extract<7:0>(v8660)) & 0x3f))
  t291 = concat(0xfd8127, (((v8639 == 1) ? 0x1 : 0x0) & 0x1))
  t292 = (v8676 ^ v8654)
  t293 = (v8690 * v8643)
  t294 = (v8697 ^ v8491)
  t295 = concat(0x0, ((v8723 == 1) ? 0x1 : 0x0))
  t296 = (v8765 ^ v8763)
  t297 = (v8767 * v8763)
  t298 = (v8778 >> 0x3c)
  t299 = (v8787 >> 0x20)
  t300 = (v8789 >> (zext<64>(extract<7:0>(v8780)) & 0x3f))
  t301 = zext<?>(v8804)
  t302 = zext<?>(v8807)
  t303 = (v8796 ^ v8774)
  t304 = (v8815 * v8763)
  t305 = (v8822 ^ v8491)
  t306 = (v8833 - v8102)
  t307 = (v8835 - v8124)
  t308 = (v8843 - v8363)
  t309 = (v8851 - v8630)
  t310 = (v8867 + v8859)
  t311 = (v7565 + v7767)
  t312 = (v8877 + v7808)
  t313 = (v8885 + v8367)
  t314 = (v8893 + v8630)
  t315 = (v8909 + v8901)
  t316 = (v8869 * v8808)
  t317 = (v8911 + v8919)
  t318 = (v8953 ^ v7208)
  t319 = (v8968 - v8970)
  t320 = (v8980 | v8995)
  t321 = (v8972 * v8997)
  t322 = (v9004 + v8970)
  t323 = (v8961 - v9027)
  t324 = (v9029 * v8997)
  t325 = (v9037 + v9027)
  t326 = (v9051 - v9049)
  t327 = concat(extract<63:8>(v9027), 0x0)
  t328 = concat(extract<63:8>(v9027), 0x28)
  t329 = (v9053 * v9079)
  t330 = (v9086 + v9049)
  t331 = (v9098 | v8084)
  t332 = (v9107 - v9090)
  t333 = (v9109 * v9100)
  t334 = -(v9090)
  t335 = (v9090 + v9117)
  t336 = (v9123 - v9117)
  t337 = (v9139 * v8997)
  t338 = (v9147 + v9131)
  t339 = (v9172 - v9170)
  t340 = (v9182 * v9174)
  t341 = (v9170 + v9184)
  t342 = (v9196 - v9188)
  t343 = (v9198 * v9100)
  t344 = -(v9188)
  t345 = (v9188 + v9206)
  t346 = (v9210 - v9206)
  t347 = (v9206 + v9184)
  t348 = (v9242 - v9234)
  t349 = (v9218 + v9252)
  t350 = (v9244 - v9252)
  t351 = (v9264 * v8982)
  t352 = (v9272 + v9256)
  t353 = (v9100 | v9079)
  t354 = zext<?>(v9302)
  t355 = (v9305 - v9303)
  t356 = (v9295 * v9307)
  t357 = (v9321 - v9303)
  t358 = (v9303 + v9315)
  t359 = (v9329 - v9315)
  t360 = (v9345 * v8997)
  t361 = (v9353 + v9337)
  t362 = zext<?>(v9378)
  t363 = zext<?>(v9381)
  t364 = (v9382 + v9382)
  t365 = (v8400 + v9049)
  t366 = (v9397 - v9389)
  t367 = (v9411 & v9409)
  t368 = (v9399 & v9409)
  t369 = (v9429 & v9409)
  t370 = (v9438 & v9409)
  t371 = (v9401 + v9427)
  t372 = (v9447 & v9409)
  t373 = (v8400 >> 0x20)
  t374 = (v9376 >> 0x20)
  t375 = zext<?>(v9482)
  t376 = (v9473 >> 0x21)
  t377 = (v9455 >> 0x21)
  t378 = (v9464 >> 0x21)
  t379 = concat(0x0, (((~(v9520) & ~(v9524)) == 1) ? 0x1 : 0x0))
  t380 = zext<?>(v9528)
  t381 = zext<?>(v9537)
  t382 = zext<?>(v9554)
  t383 = zext<?>(v9571)
  t384 = (v9572 << 0x21)
  t385 = (v9457 - v9587)
  t386 = (v9589 + v9580)
  t387 = (v9597 * v8997)
  t388 = (v9605 + v9587)
  t389 = (v9619 >> 0x8)
  t390 = (v9628 & v9621)
  t391 = zext<?>(v9637)
  t392 = zext<?>(v9645)
  t393 = zext<?>(v9648)
  t394 = zext<?>(v9656)
  t395 = (v9657 | v9638)
  t396 = (v9630 | v9664)
  t397 = (v9664 << 0x28)
  t398 = zext<?>(v9686)
  t399 = (v9687 << 0x20)
  t400 = (v9689 | v9678)
  t401 = (v9696 + v9703)
  t402 = (v9696 & v9703)
  t403 = (v9705 - v9707)
  t404 = (v9726 & v9724)
  t405 = (v9714 & v9724)
  t406 = (v9703 >> 0x29)
  t407 = (v9671 >> 0x1)
  t408 = zext<?>(v9756)
  t409 = zext<?>(v9759)
  t410 = zext<?>(v9775)
  t411 = (v9716 & v9724)
  t412 = zext<?>(v9799)
  t413 = (v9800 << 0x29)
  t414 = (v9808 | v9784)
  t415 = (v9822 & v9815)
  t416 = (v9815 >> 0x28)
  t417 = zext<?>(v9838)
  t418 = (v9831 * v9843)
  t419 = extract<127:64>((zext<?>(v9831) * 0x4bcdd70000000000))
  t420 = zext<?>(v9854)
  t421 = (v9865 * v9863)
  t422 = extract<127:64>((zext<?>(v9865) * 0x16ece65ab34bcdd7))
  t423 = (v9867 + v9850)
  t424 = zext<?>(v9880)
  t425 = (v9891 & v9889)
  t426 = (v9893 + v9893)
  t427 = (v9872 + v9889)
  t428 = (v9908 - v9900)
  t429 = zext<?>(v9920)
  t430 = (v9928 >> 0x29)
  t431 = zext<?>(v9937)
  t432 = (v9910 & v9724)
  t433 = (v9912 & v9724)
  t434 = (v9872 >> 0x28)
  t435 = zext<?>(v9966)
  t436 = concat(0x0, (((~(v9983) & ~(v9987)) == 1) ? 0x1 : 0x0))
  t437 = zext<?>(v9991)
  t438 = zext<?>(v10007)
  t439 = zext<?>(v10016)
  t440 = zext<?>(v10025)
  t441 = (v10026 << 0x29)
  t442 = (v10034 | v9952)
  t443 = (v10048 | v8064)
  t444 = concat(extract<63:8>(v9992), 0x0)
  t445 = concat(extract<63:8>(v9952), 0x28)
  t446 = (v10050 | v7982)
  t447 = concat(extract<63:8>(v10140), ((v10073 == 0) ? 0x1 : 0x0))
  t448 = concat(extract<63:8>(v10140), (((v10073 == 0) ? 0x1 : 0x0) & 0x28))
  t449 = zext<?>(v10181)
  t450 = (v10182 | v8997)
  t451 = (v10191 - v10041)
  t452 = (v10193 * v10184)
  t453 = (v10201 + v10041)
  t454 = -(v10224)
  t455 = (v10228 * v8997)
  t456 = (v10236 + v10224)
  t457 = (v10280 + v7749)
  t458 = (v10288 * v10296)
  t459 = (v10270 - v10298)
  t460 = (v10312 + v10310)
  t461 = (v10314 + v8826)
  t462 = (v10298 + v10261)
  t463 = (v10338 + v10330)
  t464 = (v10322 * v10348)
  t465 = (v10340 + v10350)
  t466 = (v10377 + v7767)
  t467 = (v10420 * v10296)
  t468 = (v10414 - v10428)
  t469 = (v10440 + v10432)
  t470 = (v10432 - v10450)
  t471 = (v10462 + v10454)
  t472 = (v10464 * v8246)
  t473 = (v10454 - v10472)
  t474 = (v10484 + v10476)
  t475 = (v10476 - v10494)
  t476 = (v10508 + v10506)
  t477 = (v10510 * v10348)
  t478 = (v10522 + v10428)
  t479 = (v10530 + v10450)
  t480 = (v10538 + v10472)
  t481 = (v10546 + v10494)
  t482 = (v10554 + v10518)
  t483 = (v10570 + v10562)
  t484 = (v10572 + v10077)
  t485 = (v10736 * v10734)
  t486 = (v10742 >> 0x20)
  t487 = (v10751 >> 0x3c)
  t488 = (v10744 >> (zext<64>(extract<7:0>(v10753)) & 0x3f))
  t489 = (v10760 ^ v10738)
  t490 = (v10767 * v10734)
  t491 = (v10774 ^ v10622)
  t492 = (v10785 * v10778)
  t493 = (v10791 ^ v10787)
  t494 = (v10800 * v10778)
  t495 = (v10806 ^ v10802)
  t496 = (v10815 * v10778)
  t497 = (v10821 ^ v10817)
  t498 = (v10840 * v10732)
  t499 = extract<127:64>((zext<?>(v10840) * zext<?>(v10732)))
  t500 = extract<63:0>(bvudiv(concat(v10843, v10842), zext<?>(v10730)))
  t501 = extract<63:0>(bvurem(concat(v10843, v10842), zext<?>(v10730)))
  t502 = extract<63:56>(v2059)
  t503 = extract<55:48>(v2059)
  t504 = extract<47:40>(v2059)
  t505 = extract<39:32>(v2059)
  t506 = extract<31:24>(v2059)
  t507 = extract<23:16>(v2059)
  t508 = extract<15:8>(v2059)
  t509 = extract<63:56>(v2050)
  t510 = extract<55:48>(v2050)
  t511 = extract<47:40>(v2050)
  t512 = extract<39:32>(v2050)
  t513 = extract<31:24>(v2050)
  t514 = extract<23:16>(v2050)
  t515 = extract<15:8>(v2050)
  t516 = extract<63:56>(v2056)
  t517 = extract<55:48>(v2056)
  t518 = extract<47:40>(v2056)
  t519 = extract<39:32>(v2056)
  t520 = extract<31:24>(v2056)
  t521 = extract<23:16>(v2056)
  t522 = extract<15:8>(v2056)
  t523 = extract<63:56>(v2048)
  t524 = extract<55:48>(v2048)
  t525 = extract<47:40>(v2048)
  t526 = extract<39:32>(v2048)
  t527 = extract<31:24>(v2048)
  t528 = extract<23:16>(v2048)
  t529 = extract<15:8>(v2048)
  t530 = extract<63:56>(v2049)
  t531 = extract<55:48>(v2049)
  t532 = extract<47:40>(v2049)
  t533 = extract<39:32>(v2049)
  t534 = extract<31:24>(v2049)
  t535 = extract<23:16>(v2049)
  t536 = extract<15:8>(v2049)
  t537 = extract<63:56>(v2055)
  t538 = extract<55:48>(v2055)
  t539 = extract<47:40>(v2055)
  t540 = extract<39:32>(v2055)
  t541 = extract<31:24>(v2055)
  t542 = extract<23:16>(v2055)
  t543 = extract<15:8>(v2055)
  t544 = extract<63:56>(v2054)
  t545 = extract<55:48>(v2054)
  t546 = extract<47:40>(v2054)
  t547 = extract<39:32>(v2054)
  t548 = extract<31:24>(v2054)
  t549 = extract<23:16>(v2054)
  t550 = extract<15:8>(v2054)
  t551 = extract<63:56>(v2051)
  t552 = extract<55:48>(v2051)
  t553 = extract<47:40>(v2051)
  t554 = extract<39:32>(v2051)
  t555 = extract<31:24>(v2051)
  t556 = extract<23:16>(v2051)
  t557 = extract<15:8>(v2051)
  t558 = extract<63:56>(v2247)
  t559 = extract<55:48>(v2247)
  t560 = extract<47:40>(v2247)
  t561 = extract<39:32>(v2247)
  t562 = extract<31:24>(v2247)
  t563 = extract<23:16>(v2247)
  t564 = extract<15:8>(v2247)
  t565 = extract<63:56>(v2058)
  t566 = extract<55:48>(v2058)
  t567 = extract<47:40>(v2058)
  t568 = extract<39:32>(v2058)
  t569 = extract<31:24>(v2058)
  t570 = extract<23:16>(v2058)
  t571 = extract<15:8>(v2058)
  t572 = extract<63:56>(v2053)
  t573 = extract<55:48>(v2053)
  t574 = extract<47:40>(v2053)
  t575 = extract<39:32>(v2053)
  t576 = extract<31:24>(v2053)
  t577 = extract<23:16>(v2053)
  t578 = extract<15:8>(v2053)
  t579 = extract<63:56>(v2057)
  t580 = extract<55:48>(v2057)
  t581 = extract<47:40>(v2057)
  t582 = extract<39:32>(v2057)
  t583 = extract<31:24>(v2057)
  t584 = extract<23:16>(v2057)
  t585 = extract<15:8>(v2057)
  t586 = (v3526 - v3533)
  t587 = (0x1 & ((v3460 == 1) ? 0x1 : 0x0))
  t588 = zext<?>(v3547)
  t589 = (extract<31:0>(v3545) & v3548)
  t590 = extract<63:56>(v3552)
  t591 = extract<55:48>(v3552)
  t592 = extract<47:40>(v3552)
  t593 = extract<39:32>(v3552)
  t594 = extract<31:24>(v3551)
  t595 = extract<23:16>(v3551)
  t596 = extract<15:8>(v3551)
  t597 = extract<63:56>(v3632)
  t598 = extract<55:48>(v3632)
  t599 = extract<47:40>(v3632)
  t600 = extract<39:32>(v3632)
  t601 = extract<31:24>(v3632)
  t602 = extract<23:16>(v3632)
  t603 = extract<15:8>(v3632)
  t604 = extract<63:56>(v3647)
  t605 = extract<55:48>(v3647)
  t606 = extract<47:40>(v3647)
  t607 = extract<39:32>(v3647)
  t608 = extract<31:24>(v3647)
  t609 = extract<23:16>(v3647)
  t610 = extract<15:8>(v3647)
  t611 = extract<63:56>(v3704)
  t612 = extract<55:48>(v3704)
  t613 = extract<47:40>(v3704)
  t614 = extract<39:32>(v3704)
  t615 = extract<31:24>(v3704)
  t616 = extract<23:16>(v3704)
  t617 = extract<15:8>(v3704)
  t618 = extract<63:56>(v3717)
  t619 = extract<55:48>(v3717)
  t620 = extract<47:40>(v3717)
  t621 = extract<39:32>(v3717)
  t622 = extract<31:24>(v3717)
  t623 = extract<23:16>(v3717)
  t624 = extract<15:8>(v3717)
  t625 = extract<63:56>(v3730)
  t626 = extract<55:48>(v3730)
  t627 = extract<47:40>(v3730)
  t628 = extract<39:32>(v3730)
  t629 = extract<31:24>(v3730)
  t630 = extract<23:16>(v3730)
  t631 = extract<15:8>(v3730)
  t632 = extract<63:56>(v4076)
  t633 = extract<55:48>(v4076)
  t634 = extract<47:40>(v4076)
  t635 = extract<39:32>(v4076)
  t636 = extract<31:24>(v4076)
  t637 = extract<23:16>(v4076)
  t638 = extract<15:8>(v4076)
  t639 = extract<63:56>(v4126)
  t640 = extract<55:48>(v4126)
  t641 = extract<47:40>(v4126)
  t642 = extract<39:32>(v4126)
  t643 = extract<31:24>(v4126)
  t644 = extract<23:16>(v4126)
  t645 = extract<15:8>(v4126)
  t646 = extract<63:56>(v4225)
  t647 = extract<55:48>(v4225)
  t648 = extract<47:40>(v4225)
  t649 = extract<39:32>(v4225)
  t650 = extract<31:24>(v4225)
  t651 = extract<23:16>(v4225)
  t652 = extract<15:8>(v4225)
  t653 = extract<63:56>(v4294)
  t654 = extract<55:48>(v4294)
  t655 = extract<47:40>(v4294)
  t656 = extract<39:32>(v4294)
  t657 = extract<31:24>(v4294)
  t658 = extract<23:16>(v4294)
  t659 = extract<15:8>(v4294)
  t660 = extract<63:56>(v4384)
  t661 = extract<55:48>(v4384)
  t662 = extract<47:40>(v4384)
  t663 = extract<39:32>(v4384)
  t664 = extract<31:24>(v4384)
  t665 = extract<23:16>(v4384)
  t666 = extract<15:8>(v4384)
  t667 = extract<63:56>(v4403)
  t668 = extract<55:48>(v4403)
  t669 = extract<47:40>(v4403)
  t670 = extract<39:32>(v4403)
  t671 = extract<31:24>(v4403)
  t672 = extract<23:16>(v4403)
  t673 = extract<15:8>(v4403)
  t674 = extract<63:56>(v4430)
  t675 = extract<55:48>(v4430)
  t676 = extract<47:40>(v4430)
  t677 = extract<39:32>(v4430)
  t678 = extract<31:24>(v4430)
  t679 = extract<23:16>(v4430)
  t680 = extract<15:8>(v4430)
  t681 = extract<63:56>(v4449)
  t682 = extract<55:48>(v4449)
  t683 = extract<47:40>(v4449)
  t684 = extract<39:32>(v4449)
  t685 = extract<31:24>(v4449)
  t686 = extract<23:16>(v4449)
  t687 = extract<15:8>(v4449)
  t688 = extract<7:0>(v4603)
  t689 = zext<?>(v4671)
  t690 = zext<?>(v4677)
  t691 = (v4593 - 0xf)
  t692 = concat(v4677, v4677)
  t693 = (v4593 - 0x20)
  t694 = (v4593 - 0x80000)
  t695 = extract<63:56>(v4677)
  t696 = extract<55:48>(v4677)
  t697 = extract<47:40>(v4677)
  t698 = extract<39:32>(v4677)
  t699 = extract<31:24>(v4677)
  t700 = extract<23:16>(v4677)
  t701 = extract<15:8>(v4677)
  t702 = extract<7:0>(v4677)
  t703 = (v5465 - 0x80)
  t704 = extract<63:56>(v4587)
  t705 = extract<55:48>(v4587)
  t706 = extract<47:40>(v4587)
  t707 = extract<39:32>(v4587)
  t708 = extract<31:24>(v4587)
  t709 = extract<23:16>(v4587)
  t710 = extract<15:8>(v4587)
  t711 = extract<63:56>(v4665)
  t712 = extract<55:48>(v4665)
  t713 = extract<47:40>(v4665)
  t714 = extract<39:32>(v4665)
  t715 = extract<31:24>(v4665)
  t716 = extract<23:16>(v4665)
  t717 = extract<15:8>(v4665)
  t718 = extract<63:56>(v5465)
  t719 = extract<55:48>(v5465)
  t720 = extract<47:40>(v5465)
  t721 = extract<39:32>(v5465)
  t722 = extract<31:24>(v5465)
  t723 = extract<23:16>(v5465)
  t724 = extract<15:8>(v5465)
  t725 = extract<63:56>(v5614)
  t726 = extract<55:48>(v5614)
  t727 = extract<47:40>(v5614)
  t728 = extract<39:32>(v5614)
  t729 = extract<31:24>(v5614)
  t730 = extract<23:16>(v5614)
  t731 = extract<15:8>(v5614)
  t732 = extract<63:56>(v4621)
  t733 = extract<55:48>(v4621)
  t734 = extract<47:40>(v4621)
  t735 = extract<39:32>(v4621)
  t736 = extract<31:24>(v4621)
  t737 = extract<23:16>(v4621)
  t738 = extract<15:8>(v4621)
  t739 = extract<63:56>(v5457)
  t740 = extract<55:48>(v5457)
  t741 = extract<47:40>(v5457)
  t742 = extract<39:32>(v5457)
  t743 = extract<31:24>(v5457)
  t744 = extract<23:16>(v5457)
  t745 = extract<15:8>(v5457)
  t746 = extract<63:56>(v4748)
  t747 = extract<55:48>(v4748)
  t748 = extract<47:40>(v4748)
  t749 = extract<39:32>(v4748)
  t750 = extract<31:24>(v4748)
  t751 = extract<23:16>(v4748)
  t752 = extract<15:8>(v4748)
  t753 = extract<63:56>(v4609)
  t754 = extract<55:48>(v4609)
  t755 = extract<47:40>(v4609)
  t756 = extract<39:32>(v4609)
  t757 = extract<31:24>(v4609)
  t758 = extract<23:16>(v4609)
  t759 = extract<15:8>(v4609)
  t760 = extract<63:56>(v4613)
  t761 = extract<55:48>(v4613)
  t762 = extract<47:40>(v4613)
  t763 = extract<39:32>(v4613)
  t764 = extract<31:24>(v4613)
  t765 = extract<23:16>(v4613)
  t766 = extract<15:8>(v4613)
  t767 = extract<63:56>(v5741)
  t768 = extract<55:48>(v5741)
  t769 = extract<47:40>(v5741)
  t770 = extract<39:32>(v5741)
  t771 = extract<31:24>(v5741)
  t772 = extract<23:16>(v5741)
  t773 = extract<15:8>(v5741)
  t774 = extract<63:56>(v5484)
  t775 = extract<55:48>(v5484)
  t776 = extract<47:40>(v5484)
  t777 = extract<39:32>(v5484)
  t778 = extract<31:24>(v5484)
  t779 = extract<23:16>(v5484)
  t780 = extract<15:8>(v5484)
  t781 = extract<63:56>(v5738)
  t782 = extract<55:48>(v5738)
  t783 = extract<47:40>(v5738)
  t784 = extract<39:32>(v5738)
  t785 = extract<31:24>(v5738)
  t786 = extract<23:16>(v5738)
  t787 = extract<15:8>(v5738)
  t788 = extract<63:56>(v4623)
  t789 = extract<55:48>(v4623)
  t790 = extract<47:40>(v4623)
  t791 = extract<39:32>(v4623)
  t792 = extract<31:24>(v4623)
  t793 = extract<23:16>(v4623)
  t794 = extract<15:8>(v4623)
  t795 = extract<63:56>(v4629)
  t796 = extract<55:48>(v4629)
  t797 = extract<47:40>(v4629)
  t798 = extract<39:32>(v4629)
  t799 = extract<31:24>(v4629)
  t800 = extract<23:16>(v4629)
  t801 = extract<15:8>(v4629)
  t802 = extract<63:56>(v4633)
  t803 = extract<55:48>(v4633)
  t804 = extract<47:40>(v4633)
  t805 = extract<39:32>(v4633)
  t806 = extract<31:24>(v4633)
  t807 = extract<23:16>(v4633)
  t808 = extract<15:8>(v4633)
  t809 = extract<63:56>(v5902)
  t810 = extract<55:48>(v5902)
  t811 = extract<47:40>(v5902)
  t812 = extract<39:32>(v5902)
  t813 = extract<31:24>(v5902)
  t814 = extract<23:16>(v5902)
  t815 = extract<15:8>(v5902)
  t816 = extract<63:56>(v4643)
  t817 = extract<55:48>(v4643)
  t818 = extract<47:40>(v4643)
  t819 = extract<39:32>(v4643)
  t820 = extract<31:24>(v4643)
  t821 = extract<23:16>(v4643)
  t822 = extract<15:8>(v4643)
  t823 = extract<63:56>(v6296)
  t824 = extract<55:48>(v6296)
  t825 = extract<47:40>(v6296)
  t826 = extract<39:32>(v6296)
  t827 = extract<31:24>(v6296)
  t828 = extract<23:16>(v6296)
  t829 = extract<15:8>(v6296)
  t830 = extract<63:56>(v6503)
  t831 = extract<55:48>(v6503)
  t832 = extract<47:40>(v6503)
  t833 = extract<39:32>(v6503)
  t834 = extract<31:24>(v6503)
  t835 = extract<23:16>(v6503)
  t836 = extract<15:8>(v6503)
  t837 = extract<63:56>(v6748)
  t838 = extract<55:48>(v6748)
  t839 = extract<47:40>(v6748)
  t840 = extract<39:32>(v6748)
  t841 = extract<31:24>(v6748)
  t842 = extract<23:16>(v6748)
  t843 = extract<15:8>(v6748)
  t844 = extract<63:56>(v6940)
  t845 = extract<55:48>(v6940)
  t846 = extract<47:40>(v6940)
  t847 = extract<39:32>(v6940)
  t848 = extract<31:24>(v6940)
  t849 = extract<23:16>(v6940)
  t850 = extract<15:8>(v6940)
  t851 = (v7067 - v7074)
  t852 = extract<63:56>(v7117)
  t853 = extract<55:48>(v7117)
  t854 = extract<47:40>(v7117)
  t855 = extract<39:32>(v7117)
  t856 = extract<31:24>(v7117)
  t857 = extract<23:16>(v7117)
  t858 = extract<15:8>(v7117)
  t859 = extract<63:56>(v7130)
  t860 = extract<55:48>(v7130)
  t861 = extract<47:40>(v7130)
  t862 = extract<39:32>(v7130)
  t863 = extract<31:24>(v7130)
  t864 = extract<23:16>(v7130)
  t865 = extract<15:8>(v7130)
  t866 = extract<63:56>(v7143)
  t867 = extract<55:48>(v7143)
  t868 = extract<47:40>(v7143)
  t869 = extract<39:32>(v7143)
  t870 = extract<31:24>(v7143)
  t871 = extract<23:16>(v7143)
  t872 = extract<15:8>(v7143)
  t873 = extract<63:56>(v7156)
  t874 = extract<55:48>(v7156)
  t875 = extract<47:40>(v7156)
  t876 = extract<39:32>(v7156)
  t877 = extract<31:24>(v7156)
  t878 = extract<23:16>(v7156)
  t879 = extract<15:8>(v7156)
  t880 = extract<63:56>(v7169)
  t881 = extract<55:48>(v7169)
  t882 = extract<47:40>(v7169)
  t883 = extract<39:32>(v7169)
  t884 = extract<31:24>(v7169)
  t885 = extract<23:16>(v7169)
  t886 = extract<15:8>(v7169)
  t887 = extract<63:56>(v7182)
  t888 = extract<55:48>(v7182)
  t889 = extract<47:40>(v7182)
  t890 = extract<39:32>(v7182)
  t891 = extract<31:24>(v7182)
  t892 = extract<23:16>(v7182)
  t893 = extract<15:8>(v7182)
  t894 = extract<63:56>(v7195)
  t895 = extract<55:48>(v7195)
  t896 = extract<47:40>(v7195)
  t897 = extract<39:32>(v7195)
  t898 = extract<31:24>(v7195)
  t899 = extract<23:16>(v7195)
  t900 = extract<15:8>(v7195)
  t901 = extract<63:56>(v7210)
  t902 = extract<55:48>(v7210)
  t903 = extract<47:40>(v7210)
  t904 = extract<39:32>(v7210)
  t905 = extract<31:24>(v7210)
  t906 = extract<23:16>(v7210)
  t907 = extract<15:8>(v7210)
  t908 = extract<63:56>(v7223)
  t909 = extract<55:48>(v7223)
  t910 = extract<47:40>(v7223)
  t911 = extract<39:32>(v7223)
  t912 = extract<31:24>(v7223)
  t913 = extract<23:16>(v7223)
  t914 = extract<15:8>(v7223)
  t915 = extract<63:56>(v7236)
  t916 = extract<55:48>(v7236)
  t917 = extract<47:40>(v7236)
  t918 = extract<39:32>(v7236)
  t919 = extract<31:24>(v7236)
  t920 = extract<23:16>(v7236)
  t921 = extract<15:8>(v7236)
  t922 = (extract<31:0>(v7262) & extract<31:0>(v7016))
  t923 = extract<63:56>(v7208)
  t924 = extract<55:48>(v7208)
  t925 = extract<47:40>(v7208)
  t926 = extract<39:32>(v7208)
  t927 = extract<31:24>(v7208)
  t928 = extract<23:16>(v7208)
  t929 = extract<15:8>(v7208)
  t930 = (v7649 - v7656)
  t931 = (0x1 & ((v7574 == 1) ? 0x1 : 0x0))
  t932 = zext<?>(v7715)
  t933 = (extract<31:0>(v7675) & v7716)
  t934 = extract<63:56>(v7720)
  t935 = extract<55:48>(v7720)
  t936 = extract<47:40>(v7720)
  t937 = extract<39:32>(v7720)
  t938 = extract<31:24>(v7719)
  t939 = extract<23:16>(v7719)
  t940 = extract<15:8>(v7719)
  t941 = extract<63:56>(v7749)
  t942 = extract<55:48>(v7749)
  t943 = extract<47:40>(v7749)
  t944 = extract<39:32>(v7749)
  t945 = extract<31:24>(v7749)
  t946 = extract<23:16>(v7749)
  t947 = extract<15:8>(v7749)
  t948 = extract<63:56>(v7767)
  t949 = extract<55:48>(v7767)
  t950 = extract<47:40>(v7767)
  t951 = extract<39:32>(v7767)
  t952 = extract<31:24>(v7767)
  t953 = extract<23:16>(v7767)
  t954 = extract<15:8>(v7767)
  t955 = extract<63:56>(v7808)
  t956 = extract<55:48>(v7808)
  t957 = extract<47:40>(v7808)
  t958 = extract<39:32>(v7808)
  t959 = extract<31:24>(v7808)
  t960 = extract<23:16>(v7808)
  t961 = extract<15:8>(v7808)
  t962 = extract<63:56>(v7982)
  t963 = extract<55:48>(v7982)
  t964 = extract<47:40>(v7982)
  t965 = extract<39:32>(v7982)
  t966 = extract<31:24>(v7982)
  t967 = extract<23:16>(v7982)
  t968 = extract<15:8>(v7982)
  t969 = extract<63:56>(v8064)
  t970 = extract<55:48>(v8064)
  t971 = extract<47:40>(v8064)
  t972 = extract<39:32>(v8064)
  t973 = extract<31:24>(v8064)
  t974 = extract<23:16>(v8064)
  t975 = extract<15:8>(v8064)
  t976 = extract<63:56>(v8177)
  t977 = extract<55:48>(v8177)
  t978 = extract<47:40>(v8177)
  t979 = extract<39:32>(v8177)
  t980 = extract<31:24>(v8177)
  t981 = extract<23:16>(v8177)
  t982 = extract<15:8>(v8177)
  t983 = extract<63:56>(v8219)
  t984 = extract<55:48>(v8219)
  t985 = extract<47:40>(v8219)
  t986 = extract<39:32>(v8219)
  t987 = extract<31:24>(v8219)
  t988 = extract<23:16>(v8219)
  t989 = extract<15:8>(v8219)
  t990 = (0x1 & ((v8133 == 1) ? 0x1 : 0x0))
  t991 = zext<?>(v8241)
  t992 = (extract<31:0>(v8239) & v8242)
  t993 = extract<63:56>(v8246)
  t994 = extract<55:48>(v8246)
  t995 = extract<47:40>(v8246)
  t996 = extract<39:32>(v8246)
  t997 = extract<31:24>(v8245)
  t998 = extract<23:16>(v8245)
  t999 = extract<15:8>(v8245)
  t1000 = extract<63:56>(v8124)
  t1001 = extract<55:48>(v8124)
  t1002 = extract<47:40>(v8124)
  t1003 = extract<39:32>(v8124)
  t1004 = extract<31:24>(v8124)
  t1005 = extract<23:16>(v8124)
  t1006 = extract<15:8>(v8124)
  t1007 = extract<63:56>(v8367)
  t1008 = extract<55:48>(v8367)
  t1009 = extract<47:40>(v8367)
  t1010 = extract<39:32>(v8367)
  t1011 = extract<31:24>(v8367)
  t1012 = extract<23:16>(v8367)
  t1013 = extract<15:8>(v8367)
  t1014 = (v8701 - v8708)
  t1015 = (((v8639 == 1) ? 0x1 : 0x0) & 0x1)
  t1016 = zext<?>(v8803)
  t1017 = (extract<31:0>(v8761) & v8804)
  t1018 = extract<63:56>(v8923)
  t1019 = extract<55:48>(v8923)
  t1020 = extract<47:40>(v8923)
  t1021 = extract<39:32>(v8923)
  t1022 = extract<31:24>(v8923)
  t1023 = extract<23:16>(v8923)
  t1024 = extract<15:8>(v8923)
  t1025 = extract<63:56>(v8808)
  t1026 = extract<55:48>(v8808)
  t1027 = extract<47:40>(v8808)
  t1028 = extract<39:32>(v8808)
  t1029 = extract<31:24>(v8807)
  t1030 = extract<23:16>(v8807)
  t1031 = extract<15:8>(v8807)
  t1032 = extract<63:56>(v9008)
  t1033 = extract<55:48>(v9008)
  t1034 = extract<47:40>(v9008)
  t1035 = extract<39:32>(v9008)
  t1036 = extract<31:24>(v9008)
  t1037 = extract<23:16>(v9008)
  t1038 = extract<15:8>(v9008)
  t1039 = extract<63:56>(v9151)
  t1040 = extract<55:48>(v9151)
  t1041 = extract<47:40>(v9151)
  t1042 = extract<39:32>(v9151)
  t1043 = extract<31:24>(v9151)
  t1044 = extract<23:16>(v9151)
  t1045 = extract<15:8>(v9151)
  t1046 = extract<63:56>(v9276)
  t1047 = extract<55:48>(v9276)
  t1048 = extract<47:40>(v9276)
  t1049 = extract<39:32>(v9276)
  t1050 = extract<31:24>(v9276)
  t1051 = extract<23:16>(v9276)
  t1052 = extract<15:8>(v9276)
  t1053 = extract<31:0>(v7223)
  t1054 = extract<63:56>(v9357)
  t1055 = extract<55:48>(v9357)
  t1056 = extract<47:40>(v9357)
  t1057 = extract<39:32>(v9357)
  t1058 = extract<31:24>(v9357)
  t1059 = extract<23:16>(v9357)
  t1060 = extract<15:8>(v9357)
  t1061 = extract<31:0>(v9376)
  t1062 = (v9378 & extract<31:0>(v8400))
  t1063 = (extract<31:0>(v9475) & extract<31:0>(v9466))
  t1064 = (v9413 - v9420)
  t1065 = (extract<31:0>(v9497) + extract<31:0>(v9490))
  t1066 = (v9528 + extract<31:0>(v9504))
  t1067 = (v9457 - v9431)
  t1068 = ((v9537 + extract<31:0>(v9526)) + zext<?>(v9548))
  t1069 = (v9420 - v9440)
  t1070 = (v9554 - (v9482 + zext<?>(v9565)))
  t1071 = (extract<31:0>(v9621) & 0xfffff000)
  t1072 = extract<31:0>(v9617)
  t1073 = (v9645 >> 0x8)
  t1074 = (v9648 & 0xfff)
  t1075 = extract<7:0>(v9617)
  t1076 = zext<?>(v9685)
  t1077 = extract<31:0>(v9749)
  t1078 = (v9756 & extract<31:0>(v9742))
  t1079 = (v9735 - v9728)
  t1080 = ((extract<31:0>(v9749) + extract<31:0>(v9742)) + zext<?>(v9769))
  t1081 = (v9735 - v9784)
  t1082 = (v9775 - (v9759 + zext<?>(v9793)))
  t1083 = (extract<31:0>(v9831) * 0x5ab3)
  t1084 = (extract<95:64>((zext<?>(v9831) * 0x4bcdd70000000000)) + v9838)
  t1085 = ((extract<95:64>((zext<?>(v9865) * 0x16ece65ab34bcdd7)) + v9854) + zext<?>(v9874))
  t1086 = (v9880 << 0x17)
  t1087 = (extract<31:0>(v9930) | v9920)
  t1088 = (extract<31:0>(v9959) & 0x8d09a)
  t1089 = (v9952 - v9945)
  t1090 = (extract<31:0>(v9989) | v9966)
  t1091 = (v9945 - v9889)
  t1092 = (v9937 + zext<?>(v10001))
  t1093 = (v10007 - v9991)
  t1094 = (v10016 + 0x44684d)
  t1095 = extract<63:56>(v10077)
  t1096 = extract<55:48>(v10077)
  t1097 = extract<47:40>(v10077)
  t1098 = extract<39:32>(v10077)
  t1099 = extract<31:24>(v10077)
  t1100 = extract<23:16>(v10077)
  t1101 = extract<15:8>(v10077)
  t1102 = extract<63:56>(v10090)
  t1103 = extract<55:48>(v10090)
  t1104 = extract<47:40>(v10090)
  t1105 = extract<39:32>(v10090)
  t1106 = extract<31:24>(v10090)
  t1107 = extract<23:16>(v10090)
  t1108 = extract<15:8>(v10090)
  t1109 = extract<63:56>(v9041)
  t1110 = extract<55:48>(v9041)
  t1111 = extract<47:40>(v9041)
  t1112 = extract<39:32>(v9041)
  t1113 = extract<31:24>(v9041)
  t1114 = extract<23:16>(v9041)
  t1115 = extract<15:8>(v9041)
  t1116 = extract<63:56>(v10114)
  t1117 = extract<55:48>(v10114)
  t1118 = extract<47:40>(v10114)
  t1119 = extract<39:32>(v10114)
  t1120 = extract<31:24>(v10114)
  t1121 = extract<23:16>(v10114)
  t1122 = extract<15:8>(v10114)
  t1123 = extract<63:56>(v10127)
  t1124 = extract<55:48>(v10127)
  t1125 = extract<47:40>(v10127)
  t1126 = extract<39:32>(v10127)
  t1127 = extract<31:24>(v10127)
  t1128 = extract<23:16>(v10127)
  t1129 = extract<15:8>(v10127)
  t1130 = extract<63:56>(v10140)
  t1131 = extract<55:48>(v10140)
  t1132 = extract<47:40>(v10140)
  t1133 = extract<39:32>(v10140)
  t1134 = extract<31:24>(v10140)
  t1135 = extract<23:16>(v10140)
  t1136 = extract<15:8>(v10140)
  t1137 = extract<63:56>(v9609)
  t1138 = extract<55:48>(v9609)
  t1139 = extract<47:40>(v9609)
  t1140 = extract<39:32>(v9609)
  t1141 = extract<31:24>(v9609)
  t1142 = extract<23:16>(v9609)
  t1143 = extract<15:8>(v9609)
  t1144 = (((v10073 == 0) ? 0x1 : 0x0) & 0x28)
  t1145 = zext<?>(v10180)
  t1146 = extract<63:56>(v10205)
  t1147 = extract<55:48>(v10205)
  t1148 = extract<47:40>(v10205)
  t1149 = extract<39:32>(v10205)
  t1150 = extract<31:24>(v10205)
  t1151 = extract<23:16>(v10205)
  t1152 = extract<15:8>(v10205)
  t1153 = extract<63:56>(v10240)
  t1154 = extract<55:48>(v10240)
  t1155 = extract<47:40>(v10240)
  t1156 = extract<39:32>(v10240)
  t1157 = extract<31:24>(v10240)
  t1158 = extract<23:16>(v10240)
  t1159 = extract<15:8>(v10240)
  t1160 = extract<63:56>(v10354)
  t1161 = extract<55:48>(v10354)
  t1162 = extract<47:40>(v10354)
  t1163 = extract<39:32>(v10354)
  t1164 = extract<31:24>(v10354)
  t1165 = extract<23:16>(v10354)
  t1166 = extract<15:8>(v10354)
  t1167 = extract<63:56>(v10385)
  t1168 = extract<55:48>(v10385)
  t1169 = extract<47:40>(v10385)
  t1170 = extract<39:32>(v10385)
  t1171 = extract<31:24>(v10385)
  t1172 = extract<23:16>(v10385)
  t1173 = extract<15:8>(v10385)
  t1174 = extract<63:56>(v10658)
  t1175 = extract<55:48>(v10658)
  t1176 = extract<47:40>(v10658)
  t1177 = extract<39:32>(v10658)
  t1178 = extract<31:24>(v10658)
  t1179 = extract<23:16>(v10658)
  t1180 = extract<15:8>(v10658)
  t1181 = extract<63:56>(v10616)
  t1182 = extract<55:48>(v10616)
  t1183 = extract<47:40>(v10616)
  t1184 = extract<39:32>(v10616)
  t1185 = extract<31:24>(v10616)
  t1186 = extract<23:16>(v10616)
  t1187 = extract<15:8>(v10616)
  t1188 = extract<63:56>(v10650)
  t1189 = extract<55:48>(v10650)
  t1190 = extract<47:40>(v10650)
  t1191 = extract<39:32>(v10650)
  t1192 = extract<31:24>(v10650)
  t1193 = extract<23:16>(v10650)
  t1194 = extract<15:8>(v10650)
  t1195 = (v10808 & v10793)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808fe11b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180fdbc68: mov rbp, rsp
    rbp = v2770;

    // 0x180fdbc72: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180fdbc7a: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180fdbc82: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x180fdbcd0: imul rcx, rsi
    rcx = v2879;

    // 0x180fdbce2: mov rdx, r11
    rdx = v2794;

    // 0x180fdbce5: xor rdx, rax
    rdx = v2902;

    // 0x180fdbcec: mov rcx, rdx
    rcx = v2913;

    // 0x180fdbcf3: mov rsi, rdx
    rsi = v2913;

    // 0x180fdbcfa: shr rsi, cl
    rsi = v2928;

    // 0x180fdbd00: mov r8, rsi
    r8 = v2942;

    // 0x180fdbd0d: mov rsi, r11
    rsi = v2794;

    // 0x180fdbd10: xor rsi, rdx
    rsi = v2951;

    // 0x180fdbd17: mov rcx, rsi
    rcx = v2962;

    // 0x180fdbd1e: mov rdi, rsi
    rdi = v2962;

    // 0x180fdbd56: mov rdi, r11
    rdi = v2794;

    // 0x180fdbd59: xor rdi, rax
    rdi = v3042;

    // 0x180fdbd60: mov rcx, rdi
    rcx = v3053;

    // 0x180fdbd67: mov r10, rdi
    r10 = v3053;

    // 0x180fdbda3: mov rdi, r11
    rdi = v2794;

    // 0x180fdbda6: xor rdi, rsi
    rdi = v3145;

    // 0x180fdbdad: mov rcx, rdi
    rcx = v3156;

    // 0x180fdbdb4: mov r15, rdi
    r15 = v3156;

    // 0x180fdbdea: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x180fdbdfc: mov r13, r9
    r13 = v3244;

    // 0x180fdbdff: xor r13, r15
    r13 = t1;

    // 0x180fdbe02: imul r13, r15
    r13 = t2;

    // 0x180fdbe06: mov rcx, r13
    rcx = v3257;

    // 0x180fdbe09: shr rcx, 0x3c
    rcx = t3;

    // 0x180fdbe0d: mov rdi, r13
    rdi = v3257;

    // 0x180fdbe10: shr rdi, 0x20
    rdi = t4;

    // 0x180fdbe14: shr rdi, cl
    rdi = t5;

    // 0x180fdbe21: mov rax, r9
    rax = v3244;

    // 0x180fdbe24: xor rax, r8
    rax = t6;

    // 0x180fdbe27: imul rax, r8
    rax = t7;

    // 0x180fdbe2b: mov rcx, rax
    rcx = v3297;

    // 0x180fdbe2e: shr rcx, 0x3c
    rcx = t8;

    // 0x180fdbe32: mov rdx, rax
    rdx = v3297;

    // 0x180fdbe35: shr rdx, 0x20
    rdx = t9;

    // 0x180fdbe39: shr rdx, cl
    rdx = t10;

    // 0x180fdbe3c: xor rdi, r13
    rdi = t11;

    // 0x180fdbe3f: imul rdi, r15
    rdi = t12;

    // 0x180fdbe43: xor rdx, rax
    rdx = t13;

    // 0x180fdbe46: imul rdx, r8
    rdx = t14;

    // 0x180fdbe4a: xor rdi, rdx
    rdi = t15;

    // 0x180fdbe57: xor rax, rdi
    rax = t16;

    // 0x180fdbe64: mov r8, r9
    r8 = v3244;

    // 0x180fdbe67: xor r8, rdi
    r8 = t17;

    // 0x180fdbe6a: imul r8, rdi
    r8 = t18;

    // 0x180fdbe6e: mov rcx, r8
    rcx = v3375;

    // 0x180fdbe71: shr rcx, 0x3c
    rcx = t19;

    // 0x180fdbe75: mov r15, r8
    r15 = v3375;

    // 0x180fdbe78: shr r15, 0x20
    r15 = t20;

    // 0x180fdbe7c: shr r15, cl
    r15 = t21;

    // 0x180fdbe7f: xor r15, r8
    r15 = t22;

    // 0x180fdbe82: imul r15, rdi
    r15 = t23;

    // 0x180fdbe86: xor r15, rdx
    r15 = t24;

    // 0x180fdbe93: xor rcx, r15
    rcx = t25;

    // 0x180fdbe96: mov r10, qword ptr [rbp - 0x10]
    r10 = v2796;

    // 0x180fdbe9d: mov r13, qword ptr [rbp - 0x48]
    r13 = v2826;

    // 0x180fdbea8: or rcx, rax
    rcx = t26;

    // 0x180fdbeab: sete al
    rax = t27;

    // 0x180fdbeb8: mov r8, r9
    r8 = v3244;

    // 0x180fdbebb: xor r8, rdi
    r8 = t28;

    // 0x180fdbebe: imul r8, rdi
    r8 = t29;

    // 0x180fdbec2: mov rcx, r8
    rcx = v3475;

    // 0x180fdbec5: shr rcx, 0x3c
    rcx = t30;

    // 0x180fdbec9: mov r15, r8
    r15 = v3475;

    // 0x180fdbecc: shr r15, 0x20
    r15 = t31;

    // 0x180fdbed0: shr r15, cl
    r15 = t32;

    // 0x180fdbed3: xor r15, r8
    r15 = t33;

    // 0x180fdbed6: imul r15, rdi
    r15 = t34;

    // 0x180fdbedd: mov rdi, r13
    rdi = v3435;

    // 0x180fdbee0: and cl, al
    rcx = t35;

    // 0x180fdbee2: xor r15, rdx
    r15 = t36;

    // 0x180fdbef8: sete r8b
    r8 = t37;

    // 0x180fdbefc: movzx eax, cl
    rax = t38;

    // 0x180fdbeff: and r8d, eax
    r8 = t39;

    // 0x180fdbf02: mov r15, r8
    r15 = v3552;

    // 0x180fdbf09: or rbx, qword ptr [rbp - 8]
    rbx = v3127;

    // 0x180fdbf10: or r15, rsi
    r15 = t40;

    // 0x180fdbf13: or r14, r15
    r14 = t41;

    // 0x180fdbf20: imul rax, r14
    rax = t42;

    // 0x180fdbf2e: add rcx, rax
    rcx = t43;

    // 0x180fdbf3b: imul rax, r14
    rax = t44;

    // 0x180fdbf49: add rsi, rax
    rsi = t45;

    // 0x180fdbf4c: imul rcx, qword ptr [r12 + 0xc8]
    rcx = t46;

    // 0x180fdbf59: imul rsi, qword ptr [r12 + 0x120]
    rsi = t47;

    // 0x180fdbf70: mov r13, qword ptr [rbp - 0x38]
    r13 = v3226;

    // 0x180fdbf78: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180fdbf81: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180fdbf89: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180fdbf8e: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180fdbf97: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180fdbfa3: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180fdbfbb: mov r14, r11
    r14 = v2794;

    // 0x180fdbfc5: mov rax, qword ptr [rbp - 0x78]
    rax = v2887;

    // 0x180fdbfeb: imul rbx, rdi
    rbx = v3792;

    // 0x180fdc006: mov rdi, r14
    rdi = v3756;

    // 0x180fdc017: or rdi, rax
    rdi = v3815;

    // 0x180fdc028: mov r11, r14
    r11 = v3756;

    // 0x180fdc02b: xor r11, rax
    r11 = v3872;

    // 0x180fdc032: mov rcx, r11
    rcx = v3883;

    // 0x180fdc039: mov rbx, r11
    rbx = v3883;

    // 0x180fdc054: xor r9, rax
    r9 = t48;

    // 0x180fdc057: imul r9, rax
    r9 = t49;

    // 0x180fdc05b: mov rcx, r9
    rcx = v3932;

    // 0x180fdc05e: shr rcx, 0x3c
    rcx = t50;

    // 0x180fdc062: mov r11, r9
    r11 = v3932;

    // 0x180fdc065: shr r11, 0x20
    r11 = t51;

    // 0x180fdc069: shr r11, cl
    r11 = t52;

    // 0x180fdc070: xor r11, r9
    r11 = t53;

    // 0x180fdc073: imul r11, rax
    r11 = t54;

    // 0x180fdc077: xor r11, rdx
    r11 = t55;

    // 0x180fdc087: mov r10, r13
    r10 = v3664;

    // 0x180fdc098: sub rax, rcx
    rax = v4002;

    // 0x180fdc09b: imul rax, qword ptr [rbp - 0x18]
    rax = v4004;

    // 0x180fdc0a0: sub r11, rcx
    r11 = v3979;

    // 0x180fdc0a3: sub r11, rax
    r11 = t56;

    // 0x180fdc0b0: add rdx, r11
    rdx = t57;

    // 0x180fdc0b3: mov r11, qword ptr [rbp - 0x20]
    r11 = v3689;

    // 0x180fdc0b7: add rcx, r11
    rcx = v4042;

    // 0x180fdc0ca: mov r13, qword ptr [rbp - 0x30]
    r13 = v3552;

    // 0x180fdc0ce: imul rdx, r13
    rdx = t58;

    // 0x180fdc0d2: add rax, rdx
    rax = t59;

    // 0x180fdc0d8: sub rsi, rcx
    rsi = v3702;

    // 0x180fdc0df: sub rdi, rcx
    rdi = v3854;

    // 0x180fdc0e2: add rcx, rsi
    rcx = v4094;

    // 0x180fdc0e5: sub rdi, rsi
    rdi = v4098;

    // 0x180fdc0e8: imul rdi, r15
    rdi = t60;

    // 0x180fdc0ec: add rdi, rcx
    rdi = v4122;

    // 0x180fdc0f8: mov rcx, r10
    rcx = v3996;

    // 0x180fdc0fb: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3704;

    // 0x180fdc11f: add rdx, rdi
    rdx = v4158;

    // 0x180fdc12c: mov r9, qword ptr [rbp - 0x10]
    r9 = v2796;

    // 0x180fdc133: sub rcx, rdi
    rcx = t61;

    // 0x180fdc140: add rdi, rcx
    rdi = t62;

    // 0x180fdc143: add rdi, rsi
    rdi = v4205;

    // 0x180fdc146: imul rdi, r15
    rdi = t63;

    // 0x180fdc14a: add rdi, rdx
    rdi = t64;

    // 0x180fdc152: mov rcx, r10
    rcx = v3996;

    // 0x180fdc155: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3717;

    // 0x180fdc16b: add rdx, rdi
    rdx = v4246;

    // 0x180fdc16e: mov rsi, r14
    rsi = v3756;

    // 0x180fdc171: sub rsi, rdi
    rsi = t65;

    // 0x180fdc182: add rdi, rsi
    rdi = v4268;

    // 0x180fdc185: imul rdi, r15
    rdi = t66;

    // 0x180fdc189: add rdi, rdx
    rdi = t67;

    // 0x180fdc1ac: mov r8, qword ptr [rbp - 0x50]
    r8 = v3730;

    // 0x180fdc1d0: add rsi, r8
    rsi = v4328;

    // 0x180fdc1d3: sub rcx, r8
    rcx = t68;

    // 0x180fdc1e0: add r8, rcx
    r8 = t69;

    // 0x180fdc1e3: add r8, rdi
    r8 = v4364;

    // 0x180fdc1e6: imul r8, r15
    r8 = t70;

    // 0x180fdc1ea: add r8, rsi
    r8 = t71;

    // 0x180fdc1f5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3632;

    // 0x180fdc201: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3743;

    // 0x180fdc208: imul r14, r15
    r14 = t72;

    // 0x180fdc20c: add r14, rsi
    r14 = t73;

    // 0x180fdc217: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3647;

    // 0x180fdc245: add rcx, rdx
    rcx = v4491;

    // 0x180fdc248: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4493;

    // 0x180fdc25d: imul rsi, r13
    rsi = t74;

    // 0x180fdc265: add rcx, rsi
    rcx = t75;

    // 0x180fdc268: add rcx, rax
    rcx = t76;

    // 0x180fdc275: add rax, rcx
    rax = t77;

    // 0x180fdc27f: pop rbp
    rbp = v2057;

    // 0x1803b515f: mov rsp, r12
    rsp = v2673;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v4126;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4225;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4294;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4384;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v4403;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v4430;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v4449;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1802925d0: mov rax, rcx
    rax = v4601;

    // 0x1802925d3: mov r9, rcx
    r9 = v4601;

    // 0x1802925dd: movzx edx, dl
    rdx = t78;

    // 0x1802925ea: imul r11, rdx
    r11 = t79;

    // 0x1802925ee: movq xmm0, r11
    zmm0 = t80;

    // 0x180292680: punpcklqdq xmm0, xmm0
    zmm0 = t81;

    // 0x180292896: mov r9, rcx
    r9 = v4601;

    // 0x180292899: and r9, 0xf
    r9 = t82;

    // 0x18029289d: sub r9, 0x10
    r9 = t83;

    // 0x1802928a1: sub rcx, r9
    rcx = t84;

    // 0x1802928a4: sub rdx, r9
    rdx = t85;

    // 0x1802928a7: add r8, r9
    r8 = t86;

    // 0x1802928e7: add rcx, 0x80
    rcx = t87;

    // 0x1802928ee: sub r8, 0x80
    r8 = t88;

    // 0x1802928e7: add rcx, 0x80
    rcx = t89;

    // 0x1802928ee: sub r8, 0x80
    r8 = t90;

    // 0x1802928e7: add rcx, 0x80
    rcx = t91;

    // 0x1802928ee: sub r8, 0x80
    r8 = t92;

    // 0x1802928e7: add rcx, 0x80
    rcx = t93;

    // 0x1802928ee: sub r8, 0x80
    r8 = t94;

    // 0x1802928fe: lea r9, [r8 + 0xf]
    r9 = t95;

    // 0x180292902: and r9, 0xfffffffffffffff0
    r9 = t96;

    // 0x180292906: mov r11, r9
    r11 = v5484;

    // 0x180292909: shr r11, 4
    r11 = t97;

    // 0x180390143: pop rax
    rax = v4665;

    // 0x18039025e: pop rbx
    rbx = v4621;

    // 0x18039025f: pop rax
    rax = v5614;

    // 0x1803901b4: pop rax
    rax = v5741;

    // 0x180baa48d: mov rax, qword ptr [r12]
    rax = v6168;

    // 0x180a5ca16: mov rbp, rsp
    rbp = v6261;

    // 0x180a5ca20: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v5889;

    // 0x180a5ca2f: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v5738;

    // 0x180a5ca3e: mov r11, qword ptr [r12 + 0x198]
    r11 = v6222;

    // 0x180a5caef: sub rdi, r8
    rdi = t98;

    // 0x180a5caf2: add rdi, rcx
    rdi = t99;

    // 0x180a5caff: add rax, rdi
    rax = t100;

    // 0x180a5cb06: mov rcx, qword ptr [r12 + 0x50]
    rcx = v5725;

    // 0x180a5cb63: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v5484;

    // 0x180a5cb75: mov r14, rdi
    r14 = v6625;

    // 0x180a5cb78: xor r14, r10
    r14 = t101;

    // 0x180a5cb7b: imul r14, r10
    r14 = t102;

    // 0x180a5cb7f: mov rcx, r14
    rcx = v6638;

    // 0x180a5cb82: shr rcx, 0x3c
    rcx = t103;

    // 0x180a5cb86: mov rbx, r14
    rbx = v6638;

    // 0x180a5cb89: shr rbx, 0x20
    rbx = t104;

    // 0x180a5cb8d: shr rbx, cl
    rbx = t105;

    // 0x180a5cb9d: xor rbx, r14
    rbx = t106;

    // 0x180a5cba0: imul rbx, r10
    rbx = t107;

    // 0x180a5cbae: mov r14, rdi
    r14 = v6625;

    // 0x180a5cbb1: xor r14, r8
    r14 = t108;

    // 0x180a5cbb4: imul r14, r8
    r14 = t109;

    // 0x180a5cbb8: mov rcx, r14
    rcx = v6699;

    // 0x180a5cbbb: shr rcx, 0x3c
    rcx = t110;

    // 0x180a5cbbf: mov r10, r14
    r10 = v6699;

    // 0x180a5cbc2: shr r10, 0x20
    r10 = t111;

    // 0x180a5cbc6: shr r10, cl
    r10 = t112;

    // 0x180a5cbc9: xor r10, r14
    r10 = t113;

    // 0x180a5cbcc: imul r10, r8
    r10 = t114;

    // 0x180a5cbd0: xor rbx, r10
    rbx = t115;

    // 0x180a5cbdd: add rcx, rbx
    rcx = t116;

    // 0x180a5cbee: mov r15, rdi
    r15 = v6625;

    // 0x180a5cbf1: xor r15, r14
    r15 = t117;

    // 0x180a5cbf4: imul r15, r14
    r15 = t118;

    // 0x180a5cbf8: mov rcx, r15
    rcx = v6778;

    // 0x180a5cbfb: shr rcx, 0x3c
    rcx = t119;

    // 0x180a5cbff: mov rbx, r15
    rbx = v6778;

    // 0x180a5cc02: shr rbx, 0x20
    rbx = t120;

    // 0x180a5cc06: shr rbx, cl
    rbx = t121;

    // 0x180a5cc09: xor rbx, r15
    rbx = t122;

    // 0x180a5cc0c: imul rbx, r14
    rbx = t123;

    // 0x180a5cc10: xor rbx, r10
    rbx = t124;

    // 0x180a5cc1d: mov r15, rdi
    r15 = v6625;

    // 0x180a5cc20: xor r15, r14
    r15 = t125;

    // 0x180a5cc23: imul r15, r14
    r15 = t126;

    // 0x180a5cc27: mov rcx, r15
    rcx = v6836;

    // 0x180a5cc2a: shr rcx, 0x3c
    rcx = t127;

    // 0x180a5cc2e: mov r13, r15
    r13 = v6836;

    // 0x180a5cc31: shr r13, 0x20
    r13 = t128;

    // 0x180a5cc35: shr r13, cl
    r13 = t129;

    // 0x180a5cc42: xor rcx, rbx
    rcx = t130;

    // 0x180a5cc45: xor r13, r15
    r13 = t131;

    // 0x180a5cc48: imul r13, r14
    r13 = t132;

    // 0x180a5cc4c: xor r13, r10
    r13 = t133;

    // 0x180a5cc59: xor r14, r13
    r14 = t134;

    // 0x180a5cc63: mov r8, qword ptr [rbp - 0x28]
    r8 = v6359;

    // 0x180a5cc67: imul r8, r9
    r8 = v6912;

    // 0x180a5cc6b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6389;

    // 0x180a5cc72: imul rbx, r9
    rbx = v6920;

    // 0x180a5cc76: mov r13, qword ptr [rbp - 0x20]
    r13 = v6457;

    // 0x180a5cc7a: imul r13, r9
    r13 = v6932;

    // 0x180a5cc7e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6503;

    // 0x180a5cc82: imul rsi, r9
    rsi = v6938;

    // 0x180a5cc8a: imul rax, r9
    rax = v6562;

    // 0x180a5cc92: mov rax, qword ptr [rbp - 0x30]
    rax = v6589;

    // 0x180a5cc96: imul rax, r9
    rax = v6970;

    // 0x180a5cc9e: imul rdx, r9
    rdx = v6669;

    // 0x180a5cca8: or r14, rcx
    r14 = t135;

    // 0x180a5ccab: sete sil
    rsi = t136;

    // 0x180a5ccb9: xor rdi, r14
    rdi = t137;

    // 0x180a5ccbc: imul rdi, r14
    rdi = t138;

    // 0x180a5ccc0: mov rcx, rdi
    rcx = v7027;

    // 0x180a5ccc3: shr rcx, 0x3c
    rcx = t139;

    // 0x180a5ccc7: mov r15, rdi
    r15 = v7027;

    // 0x180a5ccca: shr r15, 0x20
    r15 = t140;

    // 0x180a5ccce: shr r15, cl
    r15 = t141;

    // 0x180a5ccd1: xor r15, rdi
    r15 = t142;

    // 0x180a5ccd4: imul r15, r14
    r15 = t143;

    // 0x180a5ccd8: xor r15, r10
    r15 = t144;

    // 0x180a5cce5: mov rdi, r12
    rdi = v6164;

    // 0x180a5ccf5: mov r15, qword ptr [rdi]
    r15 = v6201;

    // 0x180a5ccff: mov rdx, qword ptr [rdi + 8]
    rdx = v4587;

    // 0x180a5cd07: mov rax, qword ptr [rdi + 0x38]
    rax = v5465;

    // 0x180a5cd12: mov rax, qword ptr [rdi + 0x78]
    rax = v5457;

    // 0x180a5cd1d: mov rax, qword ptr [rdi + 0x80]
    rax = v4748;

    // 0x180a5cd28: mov rcx, qword ptr [rdi + 0xa0]
    rcx = v4609;

    // 0x180a5cd36: mov rax, qword ptr [rdi + 0xb8]
    rax = v4613;

    // 0x180a5cd44: mov rax, qword ptr [rdi + 0xf8]
    rax = v4623;

    // 0x180a5cd52: mov r9, qword ptr [rdi + 0x120]
    r9 = v4629;

    // 0x180a5cd59: mov rcx, qword ptr [rdi + 0x138]
    rcx = v4633;

    // 0x180a5cd67: mov rax, qword ptr [rdi + 0x170]
    rax = v5902;

    // 0x180a5cd72: mov rax, qword ptr [rdi + 0x178]
    rax = v4643;

    // 0x180a5cd88: sete r12b
    r12 = t145;

    // 0x180a5cd8c: and r12d, esi
    r12 = t146;

    // 0x180a5cd8f: imul r12, qword ptr [rbp - 0x38]
    r12 = t147;

    // 0x180a5cdc3: mov r8, r9
    r8 = v7208;

    // 0x180a5cdc6: xor r8, rdx
    r8 = t148;

    // 0x180a5cdc9: imul r8, rdx
    r8 = t149;

    // 0x180a5cdcd: mov rcx, r8
    rcx = v7320;

    // 0x180a5cdd0: shr rcx, 0x3c
    rcx = t150;

    // 0x180a5cdd4: mov rdi, r8
    rdi = v7320;

    // 0x180a5cdd7: shr rdi, 0x20
    rdi = t151;

    // 0x180a5cddb: shr rdi, cl
    rdi = t152;

    // 0x180a5cdde: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6419;

    // 0x180a5cde6: xor rdi, r8
    rdi = t153;

    // 0x180a5cde9: imul rdi, rdx
    rdi = t154;

    // 0x180a5cdf7: mov rdx, r9
    rdx = v7208;

    // 0x180a5cdfa: xor rdx, rax
    rdx = t155;

    // 0x180a5cdfd: imul rdx, rax
    rdx = t156;

    // 0x180a5ce01: mov rcx, rdx
    rcx = v7384;

    // 0x180a5ce04: shr rcx, 0x3c
    rcx = t157;

    // 0x180a5ce08: mov r8, rdx
    r8 = v7384;

    // 0x180a5ce0b: shr r8, 0x20
    r8 = t158;

    // 0x180a5ce0f: shr r8, cl
    r8 = t159;

    // 0x180a5ce12: xor r8, rdx
    r8 = t160;

    // 0x180a5ce15: imul r8, rax
    r8 = t161;

    // 0x180a5ce19: xor r8, rdi
    r8 = t162;

    // 0x180a5ce26: xor rax, r8
    rax = t163;

    // 0x180a5ce33: mov r8, r9
    r8 = v7208;

    // 0x180a5ce36: xor r8, rdx
    r8 = t164;

    // 0x180a5ce39: imul r8, rdx
    r8 = t165;

    // 0x180a5ce3d: mov rcx, r8
    rcx = v7451;

    // 0x180a5ce40: shr rcx, 0x3c
    rcx = t166;

    // 0x180a5ce44: mov rbx, r8
    rbx = v7451;

    // 0x180a5ce47: shr rbx, 0x20
    rbx = t167;

    // 0x180a5ce4b: shr rbx, cl
    rbx = t168;

    // 0x180a5ce4e: xor rbx, r8
    rbx = t169;

    // 0x180a5ce51: imul rbx, rdx
    rbx = t170;

    // 0x180a5ce55: xor rbx, rdi
    rbx = t171;

    // 0x180a5ce62: xor rcx, rbx
    rcx = t172;

    // 0x180a5ce88: sub r8, r12
    r8 = t173;

    // 0x180a5ce8b: add r8, 0x56f38
    r8 = t174;

    // 0x180a5ce92: imul r8, rbx
    r8 = v7557;

    // 0x180a5ce96: or rcx, rax
    rcx = t175;

    // 0x180a5ce99: sete sil
    rsi = t176;

    // 0x180a5cea7: mov rbx, r9
    rbx = v7208;

    // 0x180a5ceaa: mov rax, r9
    rax = v7208;

    // 0x180a5ceb4: xor rbx, rdx
    rbx = t177;

    // 0x180a5ceb7: imul rbx, rdx
    rbx = t178;

    // 0x180a5cebb: mov rcx, rbx
    rcx = v7602;

    // 0x180a5cebe: shr rcx, 0x3c
    rcx = t179;

    // 0x180a5cec2: mov r14, rbx
    r14 = v7602;

    // 0x180a5cec5: shr r14, 0x20
    r14 = t180;

    // 0x180a5cec9: shr r14, cl
    r14 = t181;

    // 0x180a5cecc: xor r14, rbx
    r14 = t182;

    // 0x180a5cecf: imul r14, rdx
    r14 = t183;

    // 0x180a5ced3: and r10b, sil
    r10 = t184;

    // 0x180a5ced6: xor r14, rdi
    r14 = t185;

    // 0x180a5cee8: sete cl
    rcx = t186;

    // 0x180a5ceeb: mov rbx, rcx
    rbx = v7673;

    // 0x180a5cef8: xor rax, rsi
    rax = t187;

    // 0x180a5cefb: imul rax, rsi
    rax = t188;

    // 0x180a5ceff: mov rcx, rax
    rcx = v7686;

    // 0x180a5cf02: shr rcx, 0x3c
    rcx = t189;

    // 0x180a5cf06: mov r14, rax
    r14 = v7686;

    // 0x180a5cf09: shr r14, 0x20
    r14 = t190;

    // 0x180a5cf0d: shr r14, cl
    r14 = t191;

    // 0x180a5cf10: movzx ecx, r10b
    rcx = t192;

    // 0x180a5cf14: and ebx, ecx
    rbx = t193;

    // 0x180a5cf1a: xor r14, rax
    r14 = t194;

    // 0x180a5cf1d: imul r14, rsi
    r14 = t195;

    // 0x180a5cf21: xor r14, rdi
    r14 = t196;

    // 0x180a5cf2b: lea rax, [r12 + r15]
    rax = t197;

    // 0x180a5cf33: add r12, r8
    r12 = t198;

    // 0x180a5cf36: mov rax, r14
    rax = v7749;

    // 0x180a5cf39: sub rax, r12
    rax = t199;

    // 0x180a5cf46: add r9, rax
    r9 = t200;

    // 0x180a5cf49: imul r9, rbx
    r9 = t201;

    // 0x180a5cf85: mov r10, qword ptr [rbp - 0x60]
    r10 = v7223;

    // 0x180a5cf89: mov rdi, r10
    rdi = v7869;

    // 0x180a5cf8c: xor rdi, rsi
    rdi = t202;

    // 0x180a5cf8f: imul rdi, rsi
    rdi = t203;

    // 0x180a5cf93: mov rcx, rdi
    rcx = v7880;

    // 0x180a5cf96: shr rcx, 0x3c
    rcx = t204;

    // 0x180a5cf9a: mov rax, rdi
    rax = v7880;

    // 0x180a5cf9d: shr rax, 0x20
    rax = t205;

    // 0x180a5cfa1: shr rax, cl
    rax = t206;

    // 0x180a5cfae: mov r14, r10
    r14 = v7869;

    // 0x180a5cfb1: mov r11, r10
    r11 = v7869;

    // 0x180a5cfb4: xor r14, rbx
    r14 = t207;

    // 0x180a5cfb7: imul r14, rbx
    r14 = t208;

    // 0x180a5cfbb: mov rcx, r14
    rcx = v7922;

    // 0x180a5cfbe: shr rcx, 0x3c
    rcx = t209;

    // 0x180a5cfc2: mov r15, r14
    r15 = v7922;

    // 0x180a5cfc5: shr r15, 0x20
    r15 = t210;

    // 0x180a5cfc9: shr r15, cl
    r15 = t211;

    // 0x180a5cfcc: xor rax, rdi
    rax = t212;

    // 0x180a5cfcf: imul rax, rsi
    rax = t213;

    // 0x180a5cfd3: xor r15, r14
    r15 = t214;

    // 0x180a5cfd6: imul r15, rbx
    r15 = t215;

    // 0x180a5cfda: xor r15, rax
    r15 = t216;

    // 0x180a5cfe7: xor rcx, r15
    rcx = t217;

    // 0x180a5cfea: mov r10, rcx
    r10 = v7982;

    // 0x180a5cffe: mov r14, r11
    r14 = v7913;

    // 0x180a5d001: mov rdi, r11
    rdi = v7913;

    // 0x180a5d004: xor rdi, rsi
    rdi = t218;

    // 0x180a5d007: imul rdi, rsi
    rdi = t219;

    // 0x180a5d00b: mov rcx, rdi
    rcx = v8015;

    // 0x180a5d00e: shr rcx, 0x3c
    rcx = t220;

    // 0x180a5d012: mov rbx, rdi
    rbx = v8015;

    // 0x180a5d015: shr rbx, 0x20
    rbx = t221;

    // 0x180a5d019: shr rbx, cl
    rbx = t222;

    // 0x180a5d01c: xor rbx, rdi
    rbx = t223;

    // 0x180a5d01f: imul rbx, rsi
    rbx = t224;

    // 0x180a5d023: xor rbx, rax
    rbx = t225;

    // 0x180a5d030: xor rsi, rbx
    rsi = t226;

    // 0x180a5d03a: mov r11, qword ptr [rbp - 0x18]
    r11 = v7509;

    // 0x180a5d045: add r12, r9
    r12 = t227;

    // 0x180a5d052: sub rcx, r12
    rcx = t228;

    // 0x180a5d055: imul rcx, r11
    rcx = v8112;

    // 0x180a5d059: mov r11, rcx
    r11 = v8120;

    // 0x180a5d05c: mov rcx, r10
    rcx = v7989;

    // 0x180a5d05f: or rcx, rsi
    rcx = t229;

    // 0x180a5d062: sete bl
    rbx = t230;

    // 0x180a5d06f: mov rdi, r14
    rdi = v8004;

    // 0x180a5d072: xor rdi, rsi
    rdi = t231;

    // 0x180a5d075: imul rdi, rsi
    rdi = t232;

    // 0x180a5d079: mov rcx, rdi
    rcx = v8148;

    // 0x180a5d07c: shr rcx, 0x3c
    rcx = t233;

    // 0x180a5d080: mov r15, rdi
    r15 = v8148;

    // 0x180a5d083: shr r15, 0x20
    r15 = t234;

    // 0x180a5d087: shr r15, cl
    r15 = t235;

    // 0x180a5d08a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6296;

    // 0x180a5d09d: xor r15, rdi
    r15 = t236;

    // 0x180a5d0a0: imul r15, rsi
    r15 = t237;

    // 0x180a5d0a4: and dl, bl
    rdx = t238;

    // 0x180a5d0a6: xor r15, rax
    r15 = t239;

    // 0x180a5d0b3: xor rcx, r15
    rcx = t240;

    // 0x180a5d0c2: sete sil
    rsi = t241;

    // 0x180a5d0c6: movzx ecx, dl
    rcx = t242;

    // 0x180a5d0c9: and esi, ecx
    rsi = t243;

    // 0x180a5d0cb: mov r9, rsi
    r9 = v8246;

    // 0x180a5d0dc: mov rsi, r14
    rsi = v8004;

    // 0x180a5d0df: xor rsi, rdx
    rsi = t244;

    // 0x180a5d0e2: imul rsi, rdx
    rsi = t245;

    // 0x180a5d0e6: mov rcx, rsi
    rcx = v8277;

    // 0x180a5d0e9: shr rcx, 0x3c
    rcx = t246;

    // 0x180a5d0ed: mov rdi, rsi
    rdi = v8277;

    // 0x180a5d0f0: shr rdi, 0x20
    rdi = t247;

    // 0x180a5d0f4: shr rdi, cl
    rdi = t248;

    // 0x180a5d0f7: xor rdi, rsi
    rdi = t249;

    // 0x180a5d0fa: imul rdi, rdx
    rdi = t250;

    // 0x180a5d0fe: xor rdi, rax
    rdi = t251;

    // 0x180a5d101: sub rdi, r12
    rdi = t252;

    // 0x180a5d104: mov rax, r11
    rax = v8124;

    // 0x180a5d10e: sub rdi, r11
    rdi = t253;

    // 0x180a5d11b: add r11, rdi
    r11 = t254;

    // 0x180a5d11e: imul r11, r9
    r11 = t255;

    // 0x180a5d122: lea rcx, [rax + r11]
    rcx = t256;

    // 0x180a5d137: sub rdi, r12
    rdi = t257;

    // 0x180a5d13a: sub rdi, rcx
    rdi = t258;

    // 0x180a5d13d: mov rax, qword ptr [rbp - 0x10]
    rax = v6940;

    // 0x180a5d141: mov r14, qword ptr [rax + r10]
    r14 = v4677;

    // 0x180a5d145: mov rsi, r10
    rsi = v8179;

    // 0x180a5d152: mov rbx, r14
    rbx = v8400;

    // 0x180a5d155: xor rbx, rdx
    rbx = t259;

    // 0x180a5d158: imul rbx, rdx
    rbx = t260;

    // 0x180a5d15c: mov rcx, rbx
    rcx = v8415;

    // 0x180a5d15f: shr rcx, 0x3c
    rcx = t261;

    // 0x180a5d163: mov rax, rbx
    rax = v8415;

    // 0x180a5d166: shr rax, 0x20
    rax = t262;

    // 0x180a5d16a: shr rax, cl
    rax = t263;

    // 0x180a5d177: mov r10, r14
    r10 = v8400;

    // 0x180a5d17a: xor r10, r15
    r10 = t264;

    // 0x180a5d17d: imul r10, r15
    r10 = t265;

    // 0x180a5d181: mov rcx, r10
    rcx = v8455;

    // 0x180a5d184: shr rcx, 0x3c
    rcx = t266;

    // 0x180a5d188: mov r9, r10
    r9 = v8455;

    // 0x180a5d18b: shr r9, 0x20
    r9 = t267;

    // 0x180a5d18f: shr r9, cl
    r9 = t268;

    // 0x180a5d192: xor rax, rbx
    rax = t269;

    // 0x180a5d195: imul rax, rdx
    rax = t270;

    // 0x180a5d199: xor r9, r10
    r9 = t271;

    // 0x180a5d19c: imul r9, r15
    r9 = t272;

    // 0x180a5d1a0: xor r9, rax
    r9 = t273;

    // 0x180a5d1ad: xor rdx, r9
    rdx = t274;

    // 0x180a5d1ba: mov r10, r14
    r10 = v8400;

    // 0x180a5d1bd: xor r10, r9
    r10 = t275;

    // 0x180a5d1c0: imul r10, r9
    r10 = t276;

    // 0x180a5d1c4: mov rcx, r10
    rcx = v8533;

    // 0x180a5d1c7: shr rcx, 0x3c
    rcx = t277;

    // 0x180a5d1cb: mov rbx, r10
    rbx = v8533;

    // 0x180a5d1ce: shr rbx, 0x20
    rbx = t278;

    // 0x180a5d1d2: shr rbx, cl
    rbx = t279;

    // 0x180a5d1d5: xor rbx, r10
    rbx = t280;

    // 0x180a5d1d8: imul rbx, r9
    rbx = t281;

    // 0x180a5d1dc: xor rbx, rax
    rbx = t282;

    // 0x180a5d1e9: xor rcx, rbx
    rcx = t283;

    // 0x180a5d1ec: mov r9, qword ptr [rbp - 0x70]
    r9 = v6309;

    // 0x180a5d1fc: mov r15, r9
    r15 = v8589;

    // 0x180a5d1ff: mov r13, qword ptr [rbp - 0xc0]
    r13 = v6328;

    // 0x180a5d211: imul rdi, r9
    rdi = v8390;

    // 0x180a5d215: or rcx, rdx
    rcx = t284;

    // 0x180a5d218: sete bl
    rbx = t285;

    // 0x180a5d225: mov r9, r14
    r9 = v8400;

    // 0x180a5d228: xor r9, rdx
    r9 = t286;

    // 0x180a5d22b: imul r9, rdx
    r9 = t287;

    // 0x180a5d22f: mov rcx, r9
    rcx = v8654;

    // 0x180a5d232: shr rcx, 0x3c
    rcx = t288;

    // 0x180a5d236: mov r10, r9
    r10 = v8654;

    // 0x180a5d239: shr r10, 0x20
    r10 = t289;

    // 0x180a5d23d: shr r10, cl
    r10 = t290;

    // 0x180a5d240: and bl, r13b
    rbx = t291;

    // 0x180a5d243: xor r10, r9
    r10 = t292;

    // 0x180a5d246: imul r10, rdx
    r10 = t293;

    // 0x180a5d24a: xor r10, rax
    r10 = t294;

    // 0x180a5d25d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6955;

    // 0x180a5d269: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6972;

    // 0x180a5d275: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6987;

    // 0x180a5d27d: sete r9b
    r9 = t295;

    // 0x180a5d281: mov rsi, r9
    rsi = v8759;

    // 0x180a5d28e: mov r9, r14
    r9 = v8400;

    // 0x180a5d291: xor r9, r10
    r9 = t296;

    // 0x180a5d294: imul r9, r10
    r9 = t297;

    // 0x180a5d298: mov rcx, r9
    rcx = v8774;

    // 0x180a5d29b: shr rcx, 0x3c
    rcx = t298;

    // 0x180a5d29f: mov r13, r9
    r13 = v8774;

    // 0x180a5d2a2: shr r13, 0x20
    r13 = t299;

    // 0x180a5d2a6: shr r13, cl
    r13 = t300;

    // 0x180a5d2a9: movzx ecx, bl
    rcx = t301;

    // 0x180a5d2ac: and esi, ecx
    rsi = t302;

    // 0x180a5d2ae: xor r13, r9
    r13 = t303;

    // 0x180a5d2b1: imul r13, r10
    r13 = t304;

    // 0x180a5d2b5: xor r13, rax
    r13 = t305;

    // 0x180a5d2b8: mov rax, r13
    rax = v8826;

    // 0x180a5d2bb: sub rax, r12
    rax = t306;

    // 0x180a5d2be: sub rax, qword ptr [rbp - 0xa0]
    rax = t307;

    // 0x180a5d2c5: sub rax, r11
    rax = t308;

    // 0x180a5d2c8: sub rax, rdi
    rax = t309;

    // 0x180a5d2d5: add rcx, rax
    rcx = t310;

    // 0x180a5d2d8: add r8, qword ptr [rbp - 0x38]
    r8 = t311;

    // 0x180a5d2dc: add r8, qword ptr [rbp - 0xb0]
    r8 = t312;

    // 0x180a5d2e3: add r8, qword ptr [rbp - 0xa8]
    r8 = t313;

    // 0x180a5d2ea: add r8, rdi
    r8 = t314;

    // 0x180a5d2f7: add rax, r8
    rax = t315;

    // 0x180a5d2fa: imul rcx, rsi
    rcx = t316;

    // 0x180a5d2fe: add rax, rcx
    rax = t317;

    // 0x180a5d31f: xor r15, qword ptr [rbp - 0xb8]
    r15 = t318;

    // 0x180a5d326: mov rcx, r15
    rcx = v8961;

    // 0x180a5d329: mov rax, qword ptr [rbp - 0x58]
    rax = v7117;

    // 0x180a5d32d: sub rcx, rax
    rcx = t319;

    // 0x180a5d330: mov r12, rsi
    r12 = v8808;

    // 0x180a5d333: mov r11, rsi
    r11 = v8808;

    // 0x180a5d33a: mov r9, qword ptr [rbp - 0x68]
    r9 = v8617;

    // 0x180a5d33e: or r12, r9
    r12 = t320;

    // 0x180a5d341: imul rcx, r12
    rcx = t321;

    // 0x180a5d345: add rcx, rax
    rcx = t322;

    // 0x180a5d34c: mov rax, qword ptr [rbp - 0xd0]
    rax = v7130;

    // 0x180a5d353: sub r15, rax
    r15 = t323;

    // 0x180a5d356: imul r15, r12
    r15 = t324;

    // 0x180a5d35a: add r15, rax
    r15 = t325;

    // 0x180a5d35d: mov r8, qword ptr [rbp - 0xd8]
    r8 = v7182;

    // 0x180a5d364: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v7143;

    // 0x180a5d36b: sub rdi, r8
    rdi = t326;

    // 0x180a5d36e: mov al, byte ptr [rbp - 2]
    rax = t327;

    // 0x180a5d371: or al, byte ptr [rbp - 1]
    rax = t328;

    // 0x180a5d37a: or rcx, qword ptr [rbp - 0x80]
    rcx = v7720;

    // 0x180a5d37e: imul rdi, rcx
    rdi = t329;

    // 0x180a5d382: add rdi, r8
    rdi = t330;

    // 0x180a5d385: mov rax, qword ptr [rbp - 0x78]
    rax = v8246;

    // 0x180a5d389: or rax, qword ptr [rbp - 0x18]
    rax = t331;

    // 0x180a5d38d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7236;

    // 0x180a5d391: sub rsi, rdi
    rsi = t332;

    // 0x180a5d394: imul rsi, rax
    rsi = t333;

    // 0x180a5d398: mov r10, qword ptr [rbp - 0x10]
    r10 = v8727;

    // 0x180a5d39c: sub r10, rdi
    r10 = t334;

    // 0x180a5d39f: add rdi, rsi
    rdi = t335;

    // 0x180a5d3a2: sub r10, rsi
    r10 = t336;

    // 0x180a5d3a5: imul r10, r12
    r10 = t337;

    // 0x180a5d3a9: add r10, rdi
    r10 = t338;

    // 0x180a5d3b0: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6296;

    // 0x180a5d3b7: mov r10, qword ptr [rbp - 0x28]
    r10 = v7156;

    // 0x180a5d3bb: sub r10, rdi
    r10 = t339;

    // 0x180a5d3be: mov rsi, rcx
    rsi = v9079;

    // 0x180a5d3c1: imul rsi, r10
    rsi = t340;

    // 0x180a5d3c5: add rdi, rsi
    rdi = t341;

    // 0x180a5d3c8: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v7195;

    // 0x180a5d3cf: sub rbx, rdi
    rbx = t342;

    // 0x180a5d3d2: imul rbx, rax
    rbx = t343;

    // 0x180a5d3d6: sub rdx, rdi
    rdx = t344;

    // 0x180a5d3d9: add rdi, rbx
    rdi = t345;

    // 0x180a5d3dc: sub rdx, rbx
    rdx = t346;

    // 0x180a5d3df: add rbx, rsi
    rbx = t347;

    // 0x180a5d3e2: mov rsi, r10
    rsi = v9174;

    // 0x180a5d3e5: sub rsi, rbx
    rsi = t348;

    // 0x180a5d3e8: imul rdx, r9
    rdx = v9226;

    // 0x180a5d3ec: add rdi, rdx
    rdi = t349;

    // 0x180a5d3ef: sub rsi, rdx
    rsi = t350;

    // 0x180a5d3f2: imul rsi, r11
    rsi = t351;

    // 0x180a5d3f6: add rsi, rdi
    rsi = t352;

    // 0x180a5d3fd: or rax, rcx
    rax = t353;

    // 0x180a5d400: mov ecx, dword ptr [rbp - 0x60]
    rcx = t354;

    // 0x180a5d403: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7169;

    // 0x180a5d40a: sub rdx, rcx
    rdx = t355;

    // 0x180a5d40d: imul rax, rdx
    rax = t356;

    // 0x180a5d411: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6389;

    // 0x180a5d41c: sub rdx, rcx
    rdx = t357;

    // 0x180a5d41f: add rcx, rax
    rcx = t358;

    // 0x180a5d422: sub rdx, rax
    rdx = t359;

    // 0x180a5d425: imul rdx, r12
    rdx = t360;

    // 0x180a5d429: add rdx, rcx
    rdx = t361;

    // 0x180a5d430: mov rax, r8
    rax = v9049;

    // 0x180a5d433: mov ecx, eax
    rcx = t362;

    // 0x180a5d435: and ecx, r14d
    rcx = t363;

    // 0x180a5d438: add rcx, rcx
    rcx = t364;

    // 0x180a5d43b: lea rsi, [r14 + r8]
    rsi = t365;

    // 0x180a5d43f: mov rdx, rsi
    rdx = v9397;

    // 0x180a5d442: sub rsi, rcx
    rsi = t366;

    // 0x180a5d44f: mov rdi, r14
    rdi = v8400;

    // 0x180a5d452: and rdi, r8
    rdi = t367;

    // 0x180a5d455: and rdx, r8
    rdx = t368;

    // 0x180a5d458: mov r9, qword ptr [rbp - 0x20]
    r9 = v7236;

    // 0x180a5d45c: mov rcx, r9
    rcx = v9427;

    // 0x180a5d45f: and rcx, r8
    rcx = t369;

    // 0x180a5d462: mov rbx, rsi
    rbx = v9401;

    // 0x180a5d465: and rbx, r8
    rbx = t370;

    // 0x180a5d468: add rsi, r9
    rsi = t371;

    // 0x180a5d46b: mov r10, r9
    r10 = v9427;

    // 0x180a5d46e: and rsi, r8
    rsi = t372;

    // 0x180a5d471: mov r8, r14
    r8 = v8400;

    // 0x180a5d474: shr r14, 0x20
    r14 = t373;

    // 0x180a5d478: mov r9, rax
    r9 = v9376;

    // 0x180a5d47b: shr rax, 0x20
    rax = t374;

    // 0x180a5d47f: and eax, r14d
    rax = t375;

    // 0x180a5d482: shr r9, 0x21
    r9 = t376;

    // 0x180a5d486: shr r10, 0x21
    r10 = t377;

    // 0x180a5d48a: shr r8, 0x21
    r8 = t378;

    // 0x180a5d494: seta r11b
    r11 = t379;

    // 0x180a5d498: add r10d, r9d
    r10 = t380;

    // 0x180a5d49b: add r10d, r8d
    r10 = t381;

    // 0x180a5d4a1: adc r10d, r11d
    r10 = t382;

    // 0x180a5d4a7: sbb r10d, eax
    r10 = t383;

    // 0x180a5d4aa: shl r10, 0x21
    r10 = t384;

    // 0x180a5d4ae: mov rax, qword ptr [rbp - 0x108]
    rax = v7210;

    // 0x180a5d4b5: sub rsi, rax
    rsi = t385;

    // 0x180a5d4b8: add rsi, r10
    rsi = t386;

    // 0x180a5d4bb: imul rsi, r12
    rsi = t387;

    // 0x180a5d4bf: add rsi, rax
    rsi = t388;

    // 0x180a5d4c2: mov r11, qword ptr [rbp - 0x60]
    r11 = v7223;

    // 0x180a5d4c6: mov rcx, r11
    rcx = v9617;

    // 0x180a5d4c9: shr rcx, 8
    rcx = t389;

    // 0x180a5d4d7: and rax, rcx
    rax = t390;

    // 0x180a5d4da: and ecx, 0xfffff000
    rcx = t391;

    // 0x180a5d4e0: mov edx, r11d
    rdx = t392;

    // 0x180a5d4e3: shr edx, 8
    rdx = t393;

    // 0x180a5d4e6: and edx, 0xfff
    rdx = t394;

    // 0x180a5d4ec: or rdx, rcx
    rdx = t395;

    // 0x180a5d4ef: or rax, rdx
    rax = t396;

    // 0x180a5d4f2: shl rdx, 0x28
    rdx = t397;

    // 0x180a5d4f6: movzx edi, r11b
    rdi = t398;

    // 0x180a5d4fa: shl rdi, 0x20
    rdi = t399;

    // 0x180a5d4fe: or rdi, rdx
    rdi = t400;

    // 0x180a5d501: mov r9, qword ptr [rbp - 0x90]
    r9 = v7169;

    // 0x180a5d508: lea rcx, [rdi + r9]
    rcx = t401;

    // 0x180a5d50c: and rdi, r9
    rdi = t402;

    // 0x180a5d50f: mov rdx, rcx
    rdx = v9705;

    // 0x180a5d512: sub rcx, rdi
    rcx = t403;

    // 0x180a5d51f: mov rdi, r9
    rdi = v9703;

    // 0x180a5d522: and rdi, r10
    rdi = t404;

    // 0x180a5d525: and rdx, r10
    rdx = t405;

    // 0x180a5d528: shr r9, 0x29
    r9 = t406;

    // 0x180a5d52c: shr rax, 1
    rax = t407;

    // 0x180a5d52f: mov r8d, eax
    r8 = t408;

    // 0x180a5d532: and r8d, r9d
    r8 = t409;

    // 0x180a5d538: adc eax, r9d
    rax = t410;

    // 0x180a5d53b: and rcx, r10
    rcx = t411;

    // 0x180a5d541: sbb eax, r8d
    rax = t412;

    // 0x180a5d544: shl rax, 0x29
    rax = t413;

    // 0x180a5d548: or rax, rcx
    rax = t414;

    // 0x180a5d555: and rcx, rax
    rcx = t415;

    // 0x180a5d558: shr rax, 0x28
    rax = t416;

    // 0x180a5d55c: imul r9d, eax, 0x5ab3
    r9 = t417;

    // 0x180a5d56d: mul rdx
    rax = t418;
    rdx = t419;

    // 0x180a5d570: mov r8, rax
    r8 = v9845;

    // 0x180a5d573: mov rdi, rdx
    rdi = v9846;

    // 0x180a5d576: add edi, r9d
    rdi = t420;

    // 0x180a5d583: mov rax, rcx
    rax = v9824;

    // 0x180a5d586: mul rdx
    rax = t421;
    rdx = t422;

    // 0x180a5d589: add rax, r8
    rax = t423;

    // 0x180a5d58c: adc edx, edi
    rdx = t424;

    // 0x180a5d598: mov rcx, rax
    rcx = v9872;

    // 0x180a5d59b: and rcx, r8
    rcx = t425;

    // 0x180a5d59e: add rcx, rcx
    rcx = t426;

    // 0x180a5d5a1: lea rdi, [rax + r8]
    rdi = t427;

    // 0x180a5d5a5: mov r9, rdi
    r9 = v9908;

    // 0x180a5d5a8: sub rdi, rcx
    rdi = t428;

    // 0x180a5d5ab: shl edx, 0x17
    rdx = t429;

    // 0x180a5d5ae: mov rcx, rax
    rcx = v9872;

    // 0x180a5d5b1: shr rcx, 0x29
    rcx = t430;

    // 0x180a5d5b5: or ecx, edx
    rcx = t431;

    // 0x180a5d5b7: and r9, r10
    r9 = t432;

    // 0x180a5d5ba: and rdi, r10
    rdi = t433;

    // 0x180a5d5bd: shr rax, 0x28
    rax = t434;

    // 0x180a5d5c1: and eax, 0x8d09a
    rax = t435;

    // 0x180a5d5cb: seta dl
    rdx = t436;

    // 0x180a5d5ce: or edx, eax
    rdx = t437;

    // 0x180a5d5d3: adc ecx, 0
    rcx = t438;

    // 0x180a5d5d6: sub ecx, edx
    rcx = t439;

    // 0x180a5d5d8: add ecx, 0x44684d
    rcx = t440;

    // 0x180a5d5de: shl rcx, 0x29
    rcx = t441;

    // 0x180a5d5e2: or rcx, rdi
    rcx = t442;

    // 0x180a5d5e5: mov rax, qword ptr [rbp - 0xe8]
    rax = v8219;

    // 0x180a5d5ec: or rax, qword ptr [rbp - 0xf8]
    rax = t443;

    // 0x180a5d5f3: mov dl, byte ptr [rbp - 3]
    rdx = t444;

    // 0x180a5d5f6: mov dil, byte ptr [rbp - 1]
    rdi = t445;

    // 0x180a5d5fa: or dil, dl
    rdi = t445;

    // 0x180a5d5fd: or rax, qword ptr [rbp - 0x100]
    rax = t446;

    // 0x180a5d604: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6164;

    // 0x180a5d60b: mov r14, qword ptr [rbp - 0x50]
    r14 = v8923;

    // 0x180a5d612: mov rax, qword ptr [rbp - 0x58]
    rax = v9008;

    // 0x180a5d61e: mov rax, qword ptr [rbp - 0x10]
    rax = v9151;

    // 0x180a5d626: mov rax, qword ptr [rbp - 0x28]
    rax = v9276;

    // 0x180a5d631: mov rax, qword ptr [rbp - 0x40]
    rax = v9357;

    // 0x180a5d643: setne al
    rax = t447;

    // 0x180a5d646: or al, dl
    rax = t447;

    // 0x180a5d648: and al, dil
    rax = t448;

    // 0x180a5d64b: movzx eax, al
    rax = t449;

    // 0x180a5d64e: or rax, r12
    rax = t450;

    // 0x180a5d651: mov rdx, r11
    rdx = v9617;

    // 0x180a5d654: sub rdx, rcx
    rdx = t451;

    // 0x180a5d657: imul rdx, rax
    rdx = t452;

    // 0x180a5d65b: add rdx, rcx
    rdx = t453;

    // 0x180a5d665: mov rax, qword ptr [rbp - 0x20]
    rax = v7236;

    // 0x180a5d669: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8742;

    // 0x180a5d66d: sub rcx, rax
    rcx = t454;

    // 0x180a5d670: imul rcx, r12
    rcx = t455;

    // 0x180a5d674: add rcx, rax
    rcx = t456;

    // 0x180a5d68c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7104;

    // 0x180a5d6a3: add rcx, qword ptr [rbp - 0x118]
    rcx = t457;

    // 0x180a5d6aa: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7720;

    // 0x180a5d6ae: imul rcx, rdi
    rcx = t458;

    // 0x180a5d6b2: sub rdx, rcx
    rdx = t459;

    // 0x180a5d6b5: mov rsi, rdx
    rsi = v10302;

    // 0x180a5d6c2: add rdx, rsi
    rdx = t460;

    // 0x180a5d6c5: add rdx, r13
    rdx = t461;

    // 0x180a5d6c8: add rcx, rax
    rcx = t462;

    // 0x180a5d6d5: add rax, rcx
    rax = t463;

    // 0x180a5d6d8: mov r11, qword ptr [rbp - 0x48]
    r11 = v8808;

    // 0x180a5d6dc: imul rdx, r11
    rdx = t464;

    // 0x180a5d6e0: add rax, rdx
    rax = t465;

    // 0x180a5d6f4: mov r9, qword ptr [rbp - 0x130]
    r9 = v6522;

    // 0x180a5d6fe: add rax, qword ptr [rbp - 0x38]
    rax = t466;

    // 0x180a5d713: mov r8, qword ptr [rbp - 0x120]
    r8 = v7529;

    // 0x180a5d71a: imul rax, r8
    rax = v10404;

    // 0x180a5d728: imul r8, rcx
    r8 = v10412;

    // 0x180a5d739: imul rcx, rdi
    rcx = t467;

    // 0x180a5d73d: sub r8, rcx
    r8 = t468;

    // 0x180a5d74a: add rdx, r8
    rdx = t469;

    // 0x180a5d74d: imul rdx, qword ptr [rbp - 0x18]
    rdx = v10442;

    // 0x180a5d752: sub r8, rdx
    r8 = t470;

    // 0x180a5d75f: add rsi, r8
    rsi = t471;

    // 0x180a5d762: imul rsi, qword ptr [rbp - 0x78]
    rsi = t472;

    // 0x180a5d767: sub r8, rsi
    r8 = t473;

    // 0x180a5d774: add rdi, r8
    rdi = t474;

    // 0x180a5d777: imul rdi, qword ptr [rbp - 0x68]
    rdi = v10486;

    // 0x180a5d77c: sub r8, rdi
    r8 = t475;

    // 0x180a5d77f: mov r10, r8
    r10 = v10498;

    // 0x180a5d78c: add r8, r10
    r8 = t476;

    // 0x180a5d78f: imul r8, r11
    r8 = t477;

    // 0x180a5d796: add rax, rcx
    rax = t478;

    // 0x180a5d799: add rax, rdx
    rax = t479;

    // 0x180a5d79c: add rax, rsi
    rax = t480;

    // 0x180a5d79f: add rax, rdi
    rax = t481;

    // 0x180a5d7a2: add rax, r8
    rax = t482;

    // 0x180a5d7af: add rcx, rax
    rcx = t483;

    // 0x180a5d7b2: add rcx, r14
    rcx = t484;

    // 0x180a5d7b5: mov r12, rbx
    r12 = v10075;

    // 0x180a5d7bf: pop rbp
    rbp = v4643;

    // 0x1803c6d6b: mov rsp, r12
    rsp = v10588;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10090;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9041;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10114;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10127;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v5502;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10140;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v4613;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5484;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5738;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v4623;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v4629;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9609;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10205;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10240;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t81;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v4669;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v10632;

    // 0x18000fb7c: mov r9, rcx
    r9 = v10630;

    // 0x18000fb89: mov rdx, r8
    rdx = v10622;

    // 0x18000fb8c: imul rdx, rax
    rdx = t485;

    // 0x18000fb90: mov r10, rdx
    r10 = v10738;

    // 0x18000fb93: shr r10, 0x20
    r10 = t486;

    // 0x18000fb97: mov rcx, rdx
    rcx = v10738;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t487;

    // 0x18000fb9e: shr r10, cl
    r10 = t488;

    // 0x18000fba1: xor r10, rdx
    r10 = t489;

    // 0x18000fba4: imul r10, rax
    r10 = t490;

    // 0x18000fba8: xor r10, r8
    r10 = t491;

    // 0x18000fbb5: imul rax, r10
    rax = t492;

    // 0x18000fbc3: xor rcx, rax
    rcx = t493;

    // 0x18000fbd0: imul rax, r10
    rax = t494;

    // 0x18000fbde: xor r8, rax
    r8 = t495;

    // 0x18000fbeb: imul rax, r10
    rax = t496;

    // 0x18000fbf9: xor rsi, rax
    rsi = t497;

    // 0x18000fbfc: mov r10, rcx
    r10 = v10793;

    // 0x18000fc04: mov rax, r10
    rax = v10830;

    // 0x18000fc07: mul r9
    rax = t498;
    rdx = t499;

    // 0x18000fc0a: div r11
    rax = t500;
    rdx = t501;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t502;
    *(uint8_t*)0x7fff001fee4e = t503;
    *(uint8_t*)0x7fff001fee4d = t504;
    *(uint8_t*)0x7fff001fee4c = t505;
    *(uint8_t*)0x7fff001fee4b = t506;
    *(uint8_t*)0x7fff001fee4a = t507;
    *(uint8_t*)0x7fff001fee49 = t508;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t509;
    *(uint8_t*)0x7fff001fee7e = t510;
    *(uint8_t*)0x7fff001fee7d = t511;
    *(uint8_t*)0x7fff001fee7c = t512;
    *(uint8_t*)0x7fff001fee7b = t513;
    *(uint8_t*)0x7fff001fee7a = t514;
    *(uint8_t*)0x7fff001fee79 = t515;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t516;
    *(uint8_t*)0x7fff001fee26 = t517;
    *(uint8_t*)0x7fff001fee25 = t518;
    *(uint8_t*)0x7fff001fee24 = t519;
    *(uint8_t*)0x7fff001fee23 = t520;
    *(uint8_t*)0x7fff001fee22 = t521;
    *(uint8_t*)0x7fff001fee21 = t522;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t523;
    *(uint8_t*)0x7fff001feebe = t524;
    *(uint8_t*)0x7fff001feebd = t525;
    *(uint8_t*)0x7fff001feebc = t526;
    *(uint8_t*)0x7fff001feebb = t527;
    *(uint8_t*)0x7fff001feeba = t528;
    *(uint8_t*)0x7fff001feeb9 = t529;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t530;
    *(uint8_t*)0x7fff001feec6 = t531;
    *(uint8_t*)0x7fff001feec5 = t532;
    *(uint8_t*)0x7fff001feec4 = t533;
    *(uint8_t*)0x7fff001feec3 = t534;
    *(uint8_t*)0x7fff001feec2 = t535;
    *(uint8_t*)0x7fff001feec1 = t536;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t537;
    *(uint8_t*)0x7fff001feee6 = t538;
    *(uint8_t*)0x7fff001feee5 = t539;
    *(uint8_t*)0x7fff001feee4 = t540;
    *(uint8_t*)0x7fff001feee3 = t541;
    *(uint8_t*)0x7fff001feee2 = t542;
    *(uint8_t*)0x7fff001feee1 = t543;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t544;
    *(uint8_t*)0x7fff001feefe = t545;
    *(uint8_t*)0x7fff001feefd = t546;
    *(uint8_t*)0x7fff001feefc = t547;
    *(uint8_t*)0x7fff001feefb = t548;
    *(uint8_t*)0x7fff001feefa = t549;
    *(uint8_t*)0x7fff001feef9 = t550;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t551;
    *(uint8_t*)0x7fff001fef0e = t552;
    *(uint8_t*)0x7fff001fef0d = t553;
    *(uint8_t*)0x7fff001fef0c = t554;
    *(uint8_t*)0x7fff001fef0b = t555;
    *(uint8_t*)0x7fff001fef0a = t556;
    *(uint8_t*)0x7fff001fef09 = t557;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t558;
    *(uint8_t*)0x7fff001fef36 = t559;
    *(uint8_t*)0x7fff001fef35 = t560;
    *(uint8_t*)0x7fff001fef34 = t561;
    *(uint8_t*)0x7fff001fef33 = t562;
    *(uint8_t*)0x7fff001fef32 = t563;
    *(uint8_t*)0x7fff001fef31 = t564;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t565;
    *(uint8_t*)0x7fff001fef66 = t566;
    *(uint8_t*)0x7fff001fef65 = t567;
    *(uint8_t*)0x7fff001fef64 = t568;
    *(uint8_t*)0x7fff001fef63 = t569;
    *(uint8_t*)0x7fff001fef62 = t570;
    *(uint8_t*)0x7fff001fef61 = t571;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t572;
    *(uint8_t*)0x7fff001fef7e = t573;
    *(uint8_t*)0x7fff001fef7d = t574;
    *(uint8_t*)0x7fff001fef7c = t575;
    *(uint8_t*)0x7fff001fef7b = t576;
    *(uint8_t*)0x7fff001fef7a = t577;
    *(uint8_t*)0x7fff001fef79 = t578;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t579;
    *(uint8_t*)0x7fff001fefbe = t580;
    *(uint8_t*)0x7fff001fefbd = t581;
    *(uint8_t*)0x7fff001fefbc = t582;
    *(uint8_t*)0x7fff001fefbb = t583;
    *(uint8_t*)0x7fff001fefba = t584;
    *(uint8_t*)0x7fff001fefb9 = t585;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x18039de8f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808fe12c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808fe13d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180fdbc67: push rbp
    *(uint8_t*)0x7fff001fee37 = t579;
    *(uint8_t*)0x7fff001fee36 = t580;
    *(uint8_t*)0x7fff001fee35 = t581;
    *(uint8_t*)0x7fff001fee34 = t582;
    *(uint8_t*)0x7fff001fee33 = t583;
    *(uint8_t*)0x7fff001fee32 = t584;
    *(uint8_t*)0x7fff001fee31 = t585;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180fdbc8a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2796;

    // 0x180fdbc9a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x3ac53c2ea03b7116;

    // 0x180fdbca1: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2826;

    // 0x180fdbcbc: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2850;

    // 0x180fdbcd4: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2887;

    // 0x180fdbd48: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3029;

    // 0x180fdbd7b: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2991;

    // 0x180fdbdd5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8282d22483000ffe;

    // 0x180fdbde6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3226;

    // 0x180fdbea4: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3437;

    // 0x180fdbeef: cmp r15, rax
    *(bytes<0>*)<sym> = t586;

    // 0x180fdbefc: movzx eax, cl
    *(bytes<0>*)<sym> = t587;
    *(bytes<0>*)<sym> = t588;

    // 0x180fdbeff: and r8d, eax
    *(bytes<0>*)<sym> = t589;

    // 0x180fdbf05: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t590;
    *(uint8_t*)0x7fff001fee06 = t591;
    *(uint8_t*)0x7fff001fee05 = t592;
    *(uint8_t*)0x7fff001fee04 = t593;
    *(uint8_t*)0x7fff001fee03 = t594;
    *(uint8_t*)0x7fff001fee02 = t595;
    *(uint8_t*)0x7fff001fee01 = t596;
    *(uint64_t*)0x7fff001fee00 = v3552;

    // 0x180fdbf55: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t597;
    *(uint8_t*)0x7fff001fedce = t598;
    *(uint8_t*)0x7fff001fedcd = t599;
    *(uint8_t*)0x7fff001fedcc = t600;
    *(uint8_t*)0x7fff001fedcb = t601;
    *(uint8_t*)0x7fff001fedca = t602;
    *(uint8_t*)0x7fff001fedc9 = t603;
    *(uint64_t*)0x7fff001fedc8 = v3632;

    // 0x180fdbf62: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t604;
    *(uint8_t*)0x7fff001fedc6 = t605;
    *(uint8_t*)0x7fff001fedc5 = t606;
    *(uint8_t*)0x7fff001fedc4 = t607;
    *(uint8_t*)0x7fff001fedc3 = t608;
    *(uint8_t*)0x7fff001fedc2 = t609;
    *(uint8_t*)0x7fff001fedc1 = t610;
    *(uint64_t*)0x7fff001fedc0 = v3647;

    // 0x180fdbf7d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3670;

    // 0x180fdbf85: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3689;

    // 0x180fdbf93: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t611;
    *(uint8_t*)0x7fff001fee0e = t612;
    *(uint8_t*)0x7fff001fee0d = t613;
    *(uint8_t*)0x7fff001fee0c = t614;
    *(uint8_t*)0x7fff001fee0b = t615;
    *(uint8_t*)0x7fff001fee0a = t616;
    *(uint8_t*)0x7fff001fee09 = t617;
    *(uint64_t*)0x7fff001fee08 = v3704;

    // 0x180fdbf9f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t618;
    *(uint8_t*)0x7fff001fedf6 = t619;
    *(uint8_t*)0x7fff001fedf5 = t620;
    *(uint8_t*)0x7fff001fedf4 = t621;
    *(uint8_t*)0x7fff001fedf3 = t622;
    *(uint8_t*)0x7fff001fedf2 = t623;
    *(uint8_t*)0x7fff001fedf1 = t624;
    *(uint64_t*)0x7fff001fedf0 = v3717;

    // 0x180fdbfab: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t625;
    *(uint8_t*)0x7fff001fede6 = t626;
    *(uint8_t*)0x7fff001fede5 = t627;
    *(uint8_t*)0x7fff001fede4 = t628;
    *(uint8_t*)0x7fff001fede3 = t629;
    *(uint8_t*)0x7fff001fede2 = t630;
    *(uint8_t*)0x7fff001fede1 = t631;
    *(uint64_t*)0x7fff001fede0 = v3730;

    // 0x180fdbfb7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3743;

    // 0x180fdbfc9: mov qword ptr [rax + r8], r11
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v2794;

    // 0x180fdc00d: cmp rax, r11
    *(bytes<0>*)<sym> = v3815;

    // 0x180fdc01a: mov qword ptr [rbx + r8], rdi
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x2;
    *(uint64_t*)0x7fff001ff058 = v3854;

    // 0x180fdc0ef: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t632;
    *(uint8_t*)0x7fff001fee46 = t633;
    *(uint8_t*)0x7fff001fee45 = t634;
    *(uint8_t*)0x7fff001fee44 = t635;
    *(uint8_t*)0x7fff001fee43 = t636;
    *(uint8_t*)0x7fff001fee42 = t637;
    *(uint8_t*)0x7fff001fee41 = t638;
    *(uint64_t*)0x7fff001fee40 = v4076;

    // 0x180fdc0f3: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t639;
    *(uint8_t*)0x7fff001fee4e = t640;
    *(uint8_t*)0x7fff001fee4d = t641;
    *(uint8_t*)0x7fff001fee4c = t642;
    *(uint8_t*)0x7fff001fee4b = t643;
    *(uint8_t*)0x7fff001fee4a = t644;
    *(uint8_t*)0x7fff001fee49 = t645;
    *(uint64_t*)0x7fff001fee48 = v4126;

    // 0x180fdc14d: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t646;
    *(uint8_t*)0x7fff001fee7e = t647;
    *(uint8_t*)0x7fff001fee7d = t648;
    *(uint8_t*)0x7fff001fee7c = t649;
    *(uint8_t*)0x7fff001fee7b = t650;
    *(uint8_t*)0x7fff001fee7a = t651;
    *(uint8_t*)0x7fff001fee79 = t652;
    *(uint64_t*)0x7fff001fee78 = v4225;

    // 0x180fdc18c: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t653;
    *(uint8_t*)0x7fff001feebe = t654;
    *(uint8_t*)0x7fff001feebd = t655;
    *(uint8_t*)0x7fff001feebc = t656;
    *(uint8_t*)0x7fff001feebb = t657;
    *(uint8_t*)0x7fff001feeba = t658;
    *(uint8_t*)0x7fff001feeb9 = t659;
    *(uint64_t*)0x7fff001feeb8 = v4294;

    // 0x180fdc1ed: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t660;
    *(uint8_t*)0x7fff001feec6 = t661;
    *(uint8_t*)0x7fff001feec5 = t662;
    *(uint8_t*)0x7fff001feec4 = t663;
    *(uint8_t*)0x7fff001feec3 = t664;
    *(uint8_t*)0x7fff001feec2 = t665;
    *(uint8_t*)0x7fff001feec1 = t666;
    *(uint64_t*)0x7fff001feec0 = v4384;

    // 0x180fdc1f9: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t667;
    *(uint8_t*)0x7fff001fef0e = t668;
    *(uint8_t*)0x7fff001fef0d = t669;
    *(uint8_t*)0x7fff001fef0c = t670;
    *(uint8_t*)0x7fff001fef0b = t671;
    *(uint8_t*)0x7fff001fef0a = t672;
    *(uint8_t*)0x7fff001fef09 = t673;
    *(uint64_t*)0x7fff001fef08 = v4403;

    // 0x180fdc20f: mov qword ptr [r12 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t674;
    *(uint8_t*)0x7fff001fef3e = t675;
    *(uint8_t*)0x7fff001fef3d = t676;
    *(uint8_t*)0x7fff001fef3c = t677;
    *(uint8_t*)0x7fff001fef3b = t678;
    *(uint8_t*)0x7fff001fef3a = t679;
    *(uint8_t*)0x7fff001fef39 = t680;
    *(uint64_t*)0x7fff001fef38 = v4430;

    // 0x180fdc21b: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t681;
    *(uint8_t*)0x7fff001fef66 = t682;
    *(uint8_t*)0x7fff001fef65 = t683;
    *(uint8_t*)0x7fff001fef64 = t684;
    *(uint8_t*)0x7fff001fef63 = t685;
    *(uint8_t*)0x7fff001fef62 = t686;
    *(uint8_t*)0x7fff001fef61 = t687;
    *(uint64_t*)0x7fff001fef60 = v4449;

    // 0x180fdc233: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v4472;

    // 0x1802925dd: movzx edx, dl
    *(bytes<0>*)<sym> = t688;
    *(bytes<0>*)<sym> = t689;

    // 0x1802925ee: movq xmm0, r11
    *(bytes<0>*)<sym> = t690;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = t691;

    // 0x180292680: punpcklqdq xmm0, xmm0
    *(bytes<0>*)<sym> = t692;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = t693;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = t694;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = t88;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x1f = t695;
    *(uint8_t*)0x1e = t696;
    *(uint8_t*)0x1d = t697;
    *(uint8_t*)0x1c = t698;
    *(uint8_t*)0x1b = t699;
    *(uint8_t*)0x1a = t700;
    *(uint8_t*)0x19 = t701;
    *(uint8_t*)0x18 = t702;
    *(uint8_t*)0x17 = t695;
    *(uint8_t*)0x16 = t696;
    *(uint8_t*)0x15 = t697;
    *(uint8_t*)0x14 = t698;
    *(uint8_t*)0x13 = t699;
    *(uint8_t*)0x12 = t700;
    *(uint8_t*)0x11 = t701;
    *(uint128_t*)0x10 = v4693;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x2f = t695;
    *(uint8_t*)0x2e = t696;
    *(uint8_t*)0x2d = t697;
    *(uint8_t*)0x2c = t698;
    *(uint8_t*)0x2b = t699;
    *(uint8_t*)0x2a = t700;
    *(uint8_t*)0x29 = t701;
    *(uint8_t*)0x28 = t702;
    *(uint8_t*)0x27 = t695;
    *(uint8_t*)0x26 = t696;
    *(uint8_t*)0x25 = t697;
    *(uint8_t*)0x24 = t698;
    *(uint8_t*)0x23 = t699;
    *(uint8_t*)0x22 = t700;
    *(uint8_t*)0x21 = t701;
    *(uint128_t*)0x20 = v4693;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x3f = t695;
    *(uint8_t*)0x3e = t696;
    *(uint8_t*)0x3d = t697;
    *(uint8_t*)0x3c = t698;
    *(uint8_t*)0x3b = t699;
    *(uint8_t*)0x3a = t700;
    *(uint8_t*)0x39 = t701;
    *(uint8_t*)0x38 = t702;
    *(uint8_t*)0x37 = t695;
    *(uint8_t*)0x36 = t696;
    *(uint8_t*)0x35 = t697;
    *(uint8_t*)0x34 = t698;
    *(uint8_t*)0x33 = t699;
    *(uint8_t*)0x32 = t700;
    *(uint8_t*)0x31 = t701;
    *(uint128_t*)0x30 = v4693;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x4f = t695;
    *(uint8_t*)0x4e = t696;
    *(uint8_t*)0x4d = t697;
    *(uint8_t*)0x4c = t698;
    *(uint8_t*)0x4b = t699;
    *(uint8_t*)0x4a = t700;
    *(uint8_t*)0x49 = t701;
    *(uint8_t*)0x48 = t702;
    *(uint8_t*)0x47 = t695;
    *(uint8_t*)0x46 = t696;
    *(uint8_t*)0x45 = t697;
    *(uint8_t*)0x44 = t698;
    *(uint8_t*)0x43 = t699;
    *(uint8_t*)0x42 = t700;
    *(uint8_t*)0x41 = t701;
    *(uint128_t*)0x40 = v4693;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x5f = t695;
    *(uint8_t*)0x5e = t696;
    *(uint8_t*)0x5d = t697;
    *(uint8_t*)0x5c = t698;
    *(uint8_t*)0x5b = t699;
    *(uint8_t*)0x5a = t700;
    *(uint8_t*)0x59 = t701;
    *(uint8_t*)0x58 = t702;
    *(uint8_t*)0x57 = t695;
    *(uint8_t*)0x56 = t696;
    *(uint8_t*)0x55 = t697;
    *(uint8_t*)0x54 = t698;
    *(uint8_t*)0x53 = t699;
    *(uint8_t*)0x52 = t700;
    *(uint8_t*)0x51 = t701;
    *(uint128_t*)0x50 = v4693;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x6f = t695;
    *(uint8_t*)0x6e = t696;
    *(uint8_t*)0x6d = t697;
    *(uint8_t*)0x6c = t698;
    *(uint8_t*)0x6b = t699;
    *(uint8_t*)0x6a = t700;
    *(uint8_t*)0x69 = t701;
    *(uint8_t*)0x68 = t702;
    *(uint8_t*)0x67 = t695;
    *(uint8_t*)0x66 = t696;
    *(uint8_t*)0x65 = t697;
    *(uint8_t*)0x64 = t698;
    *(uint8_t*)0x63 = t699;
    *(uint8_t*)0x62 = t700;
    *(uint8_t*)0x61 = t701;
    *(uint128_t*)0x60 = v4693;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7f = t695;
    *(uint8_t*)0x7e = t696;
    *(uint8_t*)0x7d = t697;
    *(uint8_t*)0x7c = t698;
    *(uint8_t*)0x7b = t699;
    *(uint8_t*)0x7a = t700;
    *(uint8_t*)0x79 = t701;
    *(uint8_t*)0x78 = t702;
    *(uint8_t*)0x77 = t695;
    *(uint8_t*)0x76 = t696;
    *(uint8_t*)0x75 = t697;
    *(uint8_t*)0x74 = t698;
    *(uint8_t*)0x73 = t699;
    *(uint8_t*)0x72 = t700;
    *(uint8_t*)0x71 = t701;
    *(uint128_t*)0x70 = v4693;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x8f = t695;
    *(uint8_t*)0x8e = t696;
    *(uint8_t*)0x8d = t697;
    *(uint8_t*)0x8c = t698;
    *(uint8_t*)0x8b = t699;
    *(uint8_t*)0x8a = t700;
    *(uint8_t*)0x89 = t701;
    *(uint8_t*)0x88 = t702;
    *(uint8_t*)0x87 = t695;
    *(uint8_t*)0x86 = t696;
    *(uint8_t*)0x85 = t697;
    *(uint8_t*)0x84 = t698;
    *(uint8_t*)0x83 = t699;
    *(uint8_t*)0x82 = t700;
    *(uint8_t*)0x81 = t701;
    *(uint128_t*)0x80 = v4693;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t90;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x9f = t695;
    *(uint8_t*)0x9e = t696;
    *(uint8_t*)0x9d = t697;
    *(uint8_t*)0x9c = t698;
    *(uint8_t*)0x9b = t699;
    *(uint8_t*)0x9a = t700;
    *(uint8_t*)0x99 = t701;
    *(uint8_t*)0x98 = t702;
    *(uint8_t*)0x97 = t695;
    *(uint8_t*)0x96 = t696;
    *(uint8_t*)0x95 = t697;
    *(uint8_t*)0x94 = t698;
    *(uint8_t*)0x93 = t699;
    *(uint8_t*)0x92 = t700;
    *(uint8_t*)0x91 = t701;
    *(uint128_t*)0x90 = v4693;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0xaf = t695;
    *(uint8_t*)0xae = t696;
    *(uint8_t*)0xad = t697;
    *(uint8_t*)0xac = t698;
    *(uint8_t*)0xab = t699;
    *(uint8_t*)0xaa = t700;
    *(uint8_t*)0xa9 = t701;
    *(uint8_t*)0xa8 = t702;
    *(uint8_t*)0xa7 = t695;
    *(uint8_t*)0xa6 = t696;
    *(uint8_t*)0xa5 = t697;
    *(uint8_t*)0xa4 = t698;
    *(uint8_t*)0xa3 = t699;
    *(uint8_t*)0xa2 = t700;
    *(uint8_t*)0xa1 = t701;
    *(uint128_t*)0xa0 = v4693;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0xbf = t695;
    *(uint8_t*)0xbe = t696;
    *(uint8_t*)0xbd = t697;
    *(uint8_t*)0xbc = t698;
    *(uint8_t*)0xbb = t699;
    *(uint8_t*)0xba = t700;
    *(uint8_t*)0xb9 = t701;
    *(uint8_t*)0xb8 = t702;
    *(uint8_t*)0xb7 = t695;
    *(uint8_t*)0xb6 = t696;
    *(uint8_t*)0xb5 = t697;
    *(uint8_t*)0xb4 = t698;
    *(uint8_t*)0xb3 = t699;
    *(uint8_t*)0xb2 = t700;
    *(uint8_t*)0xb1 = t701;
    *(uint128_t*)0xb0 = v4693;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0xcf = t695;
    *(uint8_t*)0xce = t696;
    *(uint8_t*)0xcd = t697;
    *(uint8_t*)0xcc = t698;
    *(uint8_t*)0xcb = t699;
    *(uint8_t*)0xca = t700;
    *(uint8_t*)0xc9 = t701;
    *(uint8_t*)0xc8 = t702;
    *(uint8_t*)0xc7 = t695;
    *(uint8_t*)0xc6 = t696;
    *(uint8_t*)0xc5 = t697;
    *(uint8_t*)0xc4 = t698;
    *(uint8_t*)0xc3 = t699;
    *(uint8_t*)0xc2 = t700;
    *(uint8_t*)0xc1 = t701;
    *(uint128_t*)0xc0 = v4693;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0xdf = t695;
    *(uint8_t*)0xde = t696;
    *(uint8_t*)0xdd = t697;
    *(uint8_t*)0xdc = t698;
    *(uint8_t*)0xdb = t699;
    *(uint8_t*)0xda = t700;
    *(uint8_t*)0xd9 = t701;
    *(uint8_t*)0xd8 = t702;
    *(uint8_t*)0xd7 = t695;
    *(uint8_t*)0xd6 = t696;
    *(uint8_t*)0xd5 = t697;
    *(uint8_t*)0xd4 = t698;
    *(uint8_t*)0xd3 = t699;
    *(uint8_t*)0xd2 = t700;
    *(uint8_t*)0xd1 = t701;
    *(uint128_t*)0xd0 = v4693;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0xef = t695;
    *(uint8_t*)0xee = t696;
    *(uint8_t*)0xed = t697;
    *(uint8_t*)0xec = t698;
    *(uint8_t*)0xeb = t699;
    *(uint8_t*)0xea = t700;
    *(uint8_t*)0xe9 = t701;
    *(uint8_t*)0xe8 = t702;
    *(uint8_t*)0xe7 = t695;
    *(uint8_t*)0xe6 = t696;
    *(uint8_t*)0xe5 = t697;
    *(uint8_t*)0xe4 = t698;
    *(uint8_t*)0xe3 = t699;
    *(uint8_t*)0xe2 = t700;
    *(uint8_t*)0xe1 = t701;
    *(uint128_t*)0xe0 = v4693;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0xff = t695;
    *(uint8_t*)0xfe = t696;
    *(uint8_t*)0xfd = t697;
    *(uint8_t*)0xfc = t698;
    *(uint8_t*)0xfb = t699;
    *(uint8_t*)0xfa = t700;
    *(uint8_t*)0xf9 = t701;
    *(uint8_t*)0xf8 = t702;
    *(uint8_t*)0xf7 = t695;
    *(uint8_t*)0xf6 = t696;
    *(uint8_t*)0xf5 = t697;
    *(uint8_t*)0xf4 = t698;
    *(uint8_t*)0xf3 = t699;
    *(uint8_t*)0xf2 = t700;
    *(uint8_t*)0xf1 = t701;
    *(uint128_t*)0xf0 = v4693;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x10f = t695;
    *(uint8_t*)0x10e = t696;
    *(uint8_t*)0x10d = t697;
    *(uint8_t*)0x10c = t698;
    *(uint8_t*)0x10b = t699;
    *(uint8_t*)0x10a = t700;
    *(uint8_t*)0x109 = t701;
    *(uint8_t*)0x108 = t702;
    *(uint8_t*)0x107 = t695;
    *(uint8_t*)0x106 = t696;
    *(uint8_t*)0x105 = t697;
    *(uint8_t*)0x104 = t698;
    *(uint8_t*)0x103 = t699;
    *(uint8_t*)0x102 = t700;
    *(uint8_t*)0x101 = t701;
    *(uint128_t*)0x100 = v4693;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t92;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x11f = t695;
    *(uint8_t*)0x11e = t696;
    *(uint8_t*)0x11d = t697;
    *(uint8_t*)0x11c = t698;
    *(uint8_t*)0x11b = t699;
    *(uint8_t*)0x11a = t700;
    *(uint8_t*)0x119 = t701;
    *(uint8_t*)0x118 = t702;
    *(uint8_t*)0x117 = t695;
    *(uint8_t*)0x116 = t696;
    *(uint8_t*)0x115 = t697;
    *(uint8_t*)0x114 = t698;
    *(uint8_t*)0x113 = t699;
    *(uint8_t*)0x112 = t700;
    *(uint8_t*)0x111 = t701;
    *(uint128_t*)0x110 = v4693;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x12f = t695;
    *(uint8_t*)0x12e = t696;
    *(uint8_t*)0x12d = t697;
    *(uint8_t*)0x12c = t698;
    *(uint8_t*)0x12b = t699;
    *(uint8_t*)0x12a = t700;
    *(uint8_t*)0x129 = t701;
    *(uint8_t*)0x128 = t702;
    *(uint8_t*)0x127 = t695;
    *(uint8_t*)0x126 = t696;
    *(uint8_t*)0x125 = t697;
    *(uint8_t*)0x124 = t698;
    *(uint8_t*)0x123 = t699;
    *(uint8_t*)0x122 = t700;
    *(uint8_t*)0x121 = t701;
    *(uint128_t*)0x120 = v4693;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x13f = t695;
    *(uint8_t*)0x13e = t696;
    *(uint8_t*)0x13d = t697;
    *(uint8_t*)0x13c = t698;
    *(uint8_t*)0x13b = t699;
    *(uint8_t*)0x13a = t700;
    *(uint8_t*)0x139 = t701;
    *(uint8_t*)0x138 = t702;
    *(uint8_t*)0x137 = t695;
    *(uint8_t*)0x136 = t696;
    *(uint8_t*)0x135 = t697;
    *(uint8_t*)0x134 = t698;
    *(uint8_t*)0x133 = t699;
    *(uint8_t*)0x132 = t700;
    *(uint8_t*)0x131 = t701;
    *(uint128_t*)0x130 = v4693;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x14f = t695;
    *(uint8_t*)0x14e = t696;
    *(uint8_t*)0x14d = t697;
    *(uint8_t*)0x14c = t698;
    *(uint8_t*)0x14b = t699;
    *(uint8_t*)0x14a = t700;
    *(uint8_t*)0x149 = t701;
    *(uint8_t*)0x148 = t702;
    *(uint8_t*)0x147 = t695;
    *(uint8_t*)0x146 = t696;
    *(uint8_t*)0x145 = t697;
    *(uint8_t*)0x144 = t698;
    *(uint8_t*)0x143 = t699;
    *(uint8_t*)0x142 = t700;
    *(uint8_t*)0x141 = t701;
    *(uint128_t*)0x140 = v4693;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x15f = t695;
    *(uint8_t*)0x15e = t696;
    *(uint8_t*)0x15d = t697;
    *(uint8_t*)0x15c = t698;
    *(uint8_t*)0x15b = t699;
    *(uint8_t*)0x15a = t700;
    *(uint8_t*)0x159 = t701;
    *(uint8_t*)0x158 = t702;
    *(uint8_t*)0x157 = t695;
    *(uint8_t*)0x156 = t696;
    *(uint8_t*)0x155 = t697;
    *(uint8_t*)0x154 = t698;
    *(uint8_t*)0x153 = t699;
    *(uint8_t*)0x152 = t700;
    *(uint8_t*)0x151 = t701;
    *(uint128_t*)0x150 = v4693;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x16f = t695;
    *(uint8_t*)0x16e = t696;
    *(uint8_t*)0x16d = t697;
    *(uint8_t*)0x16c = t698;
    *(uint8_t*)0x16b = t699;
    *(uint8_t*)0x16a = t700;
    *(uint8_t*)0x169 = t701;
    *(uint8_t*)0x168 = t702;
    *(uint8_t*)0x167 = t695;
    *(uint8_t*)0x166 = t696;
    *(uint8_t*)0x165 = t697;
    *(uint8_t*)0x164 = t698;
    *(uint8_t*)0x163 = t699;
    *(uint8_t*)0x162 = t700;
    *(uint8_t*)0x161 = t701;
    *(uint128_t*)0x160 = v4693;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x17f = t695;
    *(uint8_t*)0x17e = t696;
    *(uint8_t*)0x17d = t697;
    *(uint8_t*)0x17c = t698;
    *(uint8_t*)0x17b = t699;
    *(uint8_t*)0x17a = t700;
    *(uint8_t*)0x179 = t701;
    *(uint8_t*)0x178 = t702;
    *(uint8_t*)0x177 = t695;
    *(uint8_t*)0x176 = t696;
    *(uint8_t*)0x175 = t697;
    *(uint8_t*)0x174 = t698;
    *(uint8_t*)0x173 = t699;
    *(uint8_t*)0x172 = t700;
    *(uint8_t*)0x171 = t701;
    *(uint128_t*)0x170 = v4693;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x18f = t695;
    *(uint8_t*)0x18e = t696;
    *(uint8_t*)0x18d = t697;
    *(uint8_t*)0x18c = t698;
    *(uint8_t*)0x18b = t699;
    *(uint8_t*)0x18a = t700;
    *(uint8_t*)0x189 = t701;
    *(uint8_t*)0x188 = t702;
    *(uint8_t*)0x187 = t695;
    *(uint8_t*)0x186 = t696;
    *(uint8_t*)0x185 = t697;
    *(uint8_t*)0x184 = t698;
    *(uint8_t*)0x183 = t699;
    *(uint8_t*)0x182 = t700;
    *(uint8_t*)0x181 = t701;
    *(uint128_t*)0x180 = v4693;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t94;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x19f = t695;
    *(uint8_t*)0x19e = t696;
    *(uint8_t*)0x19d = t697;
    *(uint8_t*)0x19c = t698;
    *(uint8_t*)0x19b = t699;
    *(uint8_t*)0x19a = t700;
    *(uint8_t*)0x199 = t701;
    *(uint8_t*)0x198 = t702;
    *(uint8_t*)0x197 = t695;
    *(uint8_t*)0x196 = t696;
    *(uint8_t*)0x195 = t697;
    *(uint8_t*)0x194 = t698;
    *(uint8_t*)0x193 = t699;
    *(uint8_t*)0x192 = t700;
    *(uint8_t*)0x191 = t701;
    *(uint128_t*)0x190 = v4693;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x1af = t695;
    *(uint8_t*)0x1ae = t696;
    *(uint8_t*)0x1ad = t697;
    *(uint8_t*)0x1ac = t698;
    *(uint8_t*)0x1ab = t699;
    *(uint8_t*)0x1aa = t700;
    *(uint8_t*)0x1a9 = t701;
    *(uint8_t*)0x1a8 = t702;
    *(uint8_t*)0x1a7 = t695;
    *(uint8_t*)0x1a6 = t696;
    *(uint8_t*)0x1a5 = t697;
    *(uint8_t*)0x1a4 = t698;
    *(uint8_t*)0x1a3 = t699;
    *(uint8_t*)0x1a2 = t700;
    *(uint8_t*)0x1a1 = t701;
    *(uint128_t*)0x1a0 = v4693;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x1bf = t695;
    *(uint8_t*)0x1be = t696;
    *(uint8_t*)0x1bd = t697;
    *(uint8_t*)0x1bc = t698;
    *(uint8_t*)0x1bb = t699;
    *(uint8_t*)0x1ba = t700;
    *(uint8_t*)0x1b9 = t701;
    *(uint8_t*)0x1b8 = t702;
    *(uint8_t*)0x1b7 = t695;
    *(uint8_t*)0x1b6 = t696;
    *(uint8_t*)0x1b5 = t697;
    *(uint8_t*)0x1b4 = t698;
    *(uint8_t*)0x1b3 = t699;
    *(uint8_t*)0x1b2 = t700;
    *(uint8_t*)0x1b1 = t701;
    *(uint128_t*)0x1b0 = v4693;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x1cf = t695;
    *(uint8_t*)0x1ce = t696;
    *(uint8_t*)0x1cd = t697;
    *(uint8_t*)0x1cc = t698;
    *(uint8_t*)0x1cb = t699;
    *(uint8_t*)0x1ca = t700;
    *(uint8_t*)0x1c9 = t701;
    *(uint8_t*)0x1c8 = t702;
    *(uint8_t*)0x1c7 = t695;
    *(uint8_t*)0x1c6 = t696;
    *(uint8_t*)0x1c5 = t697;
    *(uint8_t*)0x1c4 = t698;
    *(uint8_t*)0x1c3 = t699;
    *(uint8_t*)0x1c2 = t700;
    *(uint8_t*)0x1c1 = t701;
    *(uint128_t*)0x1c0 = v4693;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x1df = t695;
    *(uint8_t*)0x1de = t696;
    *(uint8_t*)0x1dd = t697;
    *(uint8_t*)0x1dc = t698;
    *(uint8_t*)0x1db = t699;
    *(uint8_t*)0x1da = t700;
    *(uint8_t*)0x1d9 = t701;
    *(uint8_t*)0x1d8 = t702;
    *(uint8_t*)0x1d7 = t695;
    *(uint8_t*)0x1d6 = t696;
    *(uint8_t*)0x1d5 = t697;
    *(uint8_t*)0x1d4 = t698;
    *(uint8_t*)0x1d3 = t699;
    *(uint8_t*)0x1d2 = t700;
    *(uint8_t*)0x1d1 = t701;
    *(uint128_t*)0x1d0 = v4693;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x1ef = t695;
    *(uint8_t*)0x1ee = t696;
    *(uint8_t*)0x1ed = t697;
    *(uint8_t*)0x1ec = t698;
    *(uint8_t*)0x1eb = t699;
    *(uint8_t*)0x1ea = t700;
    *(uint8_t*)0x1e9 = t701;
    *(uint8_t*)0x1e8 = t702;
    *(uint8_t*)0x1e7 = t695;
    *(uint8_t*)0x1e6 = t696;
    *(uint8_t*)0x1e5 = t697;
    *(uint8_t*)0x1e4 = t698;
    *(uint8_t*)0x1e3 = t699;
    *(uint8_t*)0x1e2 = t700;
    *(uint8_t*)0x1e1 = t701;
    *(uint128_t*)0x1e0 = v4693;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x1ff = t695;
    *(uint8_t*)0x1fe = t696;
    *(uint8_t*)0x1fd = t697;
    *(uint8_t*)0x1fc = t698;
    *(uint8_t*)0x1fb = t699;
    *(uint8_t*)0x1fa = t700;
    *(uint8_t*)0x1f9 = t701;
    *(uint8_t*)0x1f8 = t702;
    *(uint8_t*)0x1f7 = t695;
    *(uint8_t*)0x1f6 = t696;
    *(uint8_t*)0x1f5 = t697;
    *(uint8_t*)0x1f4 = t698;
    *(uint8_t*)0x1f3 = t699;
    *(uint8_t*)0x1f2 = t700;
    *(uint8_t*)0x1f1 = t701;
    *(uint128_t*)0x1f0 = v4693;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x20f = t695;
    *(uint8_t*)0x20e = t696;
    *(uint8_t*)0x20d = t697;
    *(uint8_t*)0x20c = t698;
    *(uint8_t*)0x20b = t699;
    *(uint8_t*)0x209 = t701;
    *(uint8_t*)0x208 = t702;
    *(uint8_t*)0x207 = t695;
    *(uint8_t*)0x206 = t696;
    *(uint8_t*)0x205 = t697;
    *(uint8_t*)0x204 = t698;
    *(uint8_t*)0x203 = t699;
    *(uint8_t*)0x202 = t700;
    *(uint8_t*)0x201 = t701;
    *(uint128_t*)0x200 = v4693;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t703;

    // 0x18029294c: movdqu xmmword ptr [rcx + r8 - 0x10], xmm0
    *(uint8_t*)0x219 = t695;
    *(uint8_t*)0x218 = t696;
    *(uint8_t*)0x217 = t697;
    *(uint8_t*)0x216 = t698;
    *(uint8_t*)0x215 = t699;
    *(uint8_t*)0x214 = t700;
    *(uint8_t*)0x213 = t701;
    *(uint8_t*)0x212 = t702;
    *(uint8_t*)0x211 = t695;
    *(uint8_t*)0x210 = t696;
    *(uint8_t*)0x20f = t697;
    *(uint8_t*)0x20e = t698;
    *(uint8_t*)0x20d = t699;
    *(uint8_t*)0x20c = t700;
    *(uint8_t*)0x20b = t701;
    *(uint128_t*)0x20a = v4693;

    // 0x180292953: movdqu xmmword ptr [rax], xmm0
    *(uint8_t*)0xf = t695;
    *(uint8_t*)0xe = t696;
    *(uint8_t*)0xd = t697;
    *(uint8_t*)0xc = t698;
    *(uint8_t*)0xb = t699;
    *(uint8_t*)0xa = t700;
    *(uint8_t*)0x9 = t701;
    *(uint8_t*)0x8 = t702;
    *(uint8_t*)0x7 = t695;
    *(uint8_t*)0x6 = t696;
    *(uint8_t*)0x5 = t697;
    *(uint8_t*)0x4 = t698;
    *(uint8_t*)0x3 = t699;
    *(uint8_t*)0x2 = t700;
    *(uint8_t*)0x1 = t701;
    *(uint128_t*)0x0 = v4693;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t704;
    *(uint8_t*)0x7fff001fee4e = t705;
    *(uint8_t*)0x7fff001fee4d = t706;
    *(uint8_t*)0x7fff001fee4c = t707;
    *(uint8_t*)0x7fff001fee4b = t708;
    *(uint8_t*)0x7fff001fee4a = t709;
    *(uint8_t*)0x7fff001fee49 = t710;
    *(uint64_t*)0x7fff001fee48 = v4587;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t711;
    *(uint8_t*)0x7fff001fee36 = t712;
    *(uint8_t*)0x7fff001fee35 = t713;
    *(uint8_t*)0x7fff001fee34 = t714;
    *(uint8_t*)0x7fff001fee33 = t715;
    *(uint8_t*)0x7fff001fee32 = t716;
    *(uint8_t*)0x7fff001fee31 = t717;
    *(uint64_t*)0x7fff001fee30 = v4665;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v5600;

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
    *(uint8_t*)0x7fff001fee7f = t718;
    *(uint8_t*)0x7fff001fee7e = t719;
    *(uint8_t*)0x7fff001fee7d = t720;
    *(uint8_t*)0x7fff001fee7c = t721;
    *(uint8_t*)0x7fff001fee7b = t722;
    *(uint8_t*)0x7fff001fee7a = t723;
    *(uint8_t*)0x7fff001fee79 = t724;
    *(uint64_t*)0x7fff001fee78 = v5465;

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
    *(uint8_t*)0x7fff001fee2f = t725;
    *(uint8_t*)0x7fff001fee2e = t726;
    *(uint8_t*)0x7fff001fee2d = t727;
    *(uint8_t*)0x7fff001fee2c = t728;
    *(uint8_t*)0x7fff001fee2b = t729;
    *(uint8_t*)0x7fff001fee2a = t730;
    *(uint8_t*)0x7fff001fee29 = t731;
    *(uint64_t*)0x7fff001fee28 = v5614;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t732;
    *(uint8_t*)0x7fff001fee26 = t733;
    *(uint8_t*)0x7fff001fee25 = t734;
    *(uint8_t*)0x7fff001fee24 = t735;
    *(uint8_t*)0x7fff001fee23 = t736;
    *(uint8_t*)0x7fff001fee22 = t737;
    *(uint8_t*)0x7fff001fee21 = t738;
    *(uint64_t*)0x7fff001fee20 = v4621;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v5725;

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
    *(uint8_t*)0x7fff001feebf = t739;
    *(uint8_t*)0x7fff001feebe = t740;
    *(uint8_t*)0x7fff001feebd = t741;
    *(uint8_t*)0x7fff001feebc = t742;
    *(uint8_t*)0x7fff001feebb = t743;
    *(uint8_t*)0x7fff001feeba = t744;
    *(uint8_t*)0x7fff001feeb9 = t745;
    *(uint64_t*)0x7fff001feeb8 = v5457;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t746;
    *(uint8_t*)0x7fff001feec6 = t747;
    *(uint8_t*)0x7fff001feec5 = t748;
    *(uint8_t*)0x7fff001feec4 = t749;
    *(uint8_t*)0x7fff001feec3 = t750;
    *(uint8_t*)0x7fff001feec2 = t751;
    *(uint8_t*)0x7fff001feec1 = t752;
    *(uint64_t*)0x7fff001feec0 = v4748;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x80;
    *(uint8_t*)0x7fff001feeca = 0x29;
    *(uint8_t*)0x7fff001feec9 = 0x29;
    *(uint64_t*)0x7fff001feec8 = v5502;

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
    *(uint8_t*)0x7fff001feee7 = t753;
    *(uint8_t*)0x7fff001feee6 = t754;
    *(uint8_t*)0x7fff001feee5 = t755;
    *(uint8_t*)0x7fff001feee4 = t756;
    *(uint8_t*)0x7fff001feee3 = t757;
    *(uint8_t*)0x7fff001feee2 = t758;
    *(uint8_t*)0x7fff001feee1 = t759;
    *(uint64_t*)0x7fff001feee0 = v4609;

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
    *(uint8_t*)0x7fff001feeff = t760;
    *(uint8_t*)0x7fff001feefe = t761;
    *(uint8_t*)0x7fff001feefd = t762;
    *(uint8_t*)0x7fff001feefc = t763;
    *(uint8_t*)0x7fff001feefb = t764;
    *(uint8_t*)0x7fff001feefa = t765;
    *(uint8_t*)0x7fff001feef9 = t766;
    *(uint64_t*)0x7fff001feef8 = v4613;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t767;
    *(uint8_t*)0x7fff001fee36 = t768;
    *(uint8_t*)0x7fff001fee35 = t769;
    *(uint8_t*)0x7fff001fee34 = t770;
    *(uint8_t*)0x7fff001fee33 = t771;
    *(uint8_t*)0x7fff001fee32 = t772;
    *(uint8_t*)0x7fff001fee31 = t773;
    *(uint64_t*)0x7fff001fee30 = v5741;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v5889;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t774;
    *(uint8_t*)0x7fff001fef0e = t775;
    *(uint8_t*)0x7fff001fef0d = t776;
    *(uint8_t*)0x7fff001fef0c = t777;
    *(uint8_t*)0x7fff001fef0b = t778;
    *(uint8_t*)0x7fff001fef0a = t779;
    *(uint8_t*)0x7fff001fef09 = t780;
    *(uint64_t*)0x7fff001fef08 = v5484;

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
    *(uint8_t*)0x7fff001fef37 = t781;
    *(uint8_t*)0x7fff001fef36 = t782;
    *(uint8_t*)0x7fff001fef35 = t783;
    *(uint8_t*)0x7fff001fef34 = t784;
    *(uint8_t*)0x7fff001fef33 = t785;
    *(uint8_t*)0x7fff001fef32 = t786;
    *(uint8_t*)0x7fff001fef31 = t787;
    *(uint64_t*)0x7fff001fef30 = v5738;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = t788;
    *(uint8_t*)0x7fff001fef3e = t789;
    *(uint8_t*)0x7fff001fef3d = t790;
    *(uint8_t*)0x7fff001fef3c = t791;
    *(uint8_t*)0x7fff001fef3b = t792;
    *(uint8_t*)0x7fff001fef3a = t793;
    *(uint8_t*)0x7fff001fef39 = t794;
    *(uint64_t*)0x7fff001fef38 = v4623;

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
    *(uint8_t*)0x7fff001fef67 = t795;
    *(uint8_t*)0x7fff001fef66 = t796;
    *(uint8_t*)0x7fff001fef65 = t797;
    *(uint8_t*)0x7fff001fef64 = t798;
    *(uint8_t*)0x7fff001fef63 = t799;
    *(uint8_t*)0x7fff001fef62 = t800;
    *(uint8_t*)0x7fff001fef61 = t801;
    *(uint64_t*)0x7fff001fef60 = v4629;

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
    *(uint8_t*)0x7fff001fef7f = t802;
    *(uint8_t*)0x7fff001fef7e = t803;
    *(uint8_t*)0x7fff001fef7d = t804;
    *(uint8_t*)0x7fff001fef7c = t805;
    *(uint8_t*)0x7fff001fef7b = t806;
    *(uint8_t*)0x7fff001fef7a = t807;
    *(uint8_t*)0x7fff001fef79 = t808;
    *(uint64_t*)0x7fff001fef78 = v4633;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefb7 = t809;
    *(uint8_t*)0x7fff001fefb6 = t810;
    *(uint8_t*)0x7fff001fefb5 = t811;
    *(uint8_t*)0x7fff001fefb4 = t812;
    *(uint8_t*)0x7fff001fefb3 = t813;
    *(uint8_t*)0x7fff001fefb2 = t814;
    *(uint8_t*)0x7fff001fefb1 = t815;
    *(uint64_t*)0x7fff001fefb0 = v5902;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t816;
    *(uint8_t*)0x7fff001fefbe = t817;
    *(uint8_t*)0x7fff001fefbd = t818;
    *(uint8_t*)0x7fff001fefbc = t819;
    *(uint8_t*)0x7fff001fefbb = t820;
    *(uint8_t*)0x7fff001fefba = t821;
    *(uint8_t*)0x7fff001fefb9 = t822;
    *(uint64_t*)0x7fff001fefb8 = v4643;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = t695;
    *(uint8_t*)0x7fff001fefce = t696;
    *(uint8_t*)0x7fff001fefcd = t697;
    *(uint8_t*)0x7fff001fefcc = t698;
    *(uint8_t*)0x7fff001fefcb = t699;
    *(uint8_t*)0x7fff001fefca = t700;
    *(uint8_t*)0x7fff001fefc9 = t701;
    *(uint8_t*)0x7fff001fefc8 = t702;
    *(uint8_t*)0x7fff001fefc7 = t695;
    *(uint8_t*)0x7fff001fefc6 = t696;
    *(uint8_t*)0x7fff001fefc5 = t697;
    *(uint8_t*)0x7fff001fefc4 = t698;
    *(uint8_t*)0x7fff001fefc3 = t699;
    *(uint8_t*)0x7fff001fefc2 = t700;
    *(uint8_t*)0x7fff001fefc1 = t701;
    *(uint128_t*)0x7fff001fefc0 = v4693;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v4669;

    // 0x1803b518b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6168;

    // 0x180baa49e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6201;

    // 0x180baa4af: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6222;

    // 0x180a5ca15: push rbp
    *(uint8_t*)0x7fff001fee37 = t816;
    *(uint8_t*)0x7fff001fee36 = t817;
    *(uint8_t*)0x7fff001fee35 = t818;
    *(uint8_t*)0x7fff001fee34 = t819;
    *(uint8_t*)0x7fff001fee33 = t820;
    *(uint8_t*)0x7fff001fee32 = t821;
    *(uint8_t*)0x7fff001fee31 = t822;
    *(uint64_t*)0x7fff001fee30 = v4643;

    // 0x180a5ca28: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v6283;

    // 0x180a5ca37: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t823;
    *(uint8_t*)0x7fff001fedae = t824;
    *(uint8_t*)0x7fff001fedad = t825;
    *(uint8_t*)0x7fff001fedac = t826;
    *(uint8_t*)0x7fff001fedab = t827;
    *(uint8_t*)0x7fff001fedaa = t828;
    *(uint8_t*)0x7fff001feda9 = t829;
    *(uint64_t*)0x7fff001feda8 = v6296;

    // 0x180a5ca53: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1a9c7b9b9a5b2730;

    // 0x180a5ca81: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6359;

    // 0x180a5ca9f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6389;

    // 0x180a5cabd: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6419;

    // 0x180a5cade: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6457;

    // 0x180a5cb02: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t830;
    *(uint8_t*)0x7fff001fee26 = t831;
    *(uint8_t*)0x7fff001fee25 = t832;
    *(uint8_t*)0x7fff001fee24 = t833;
    *(uint8_t*)0x7fff001fee23 = t834;
    *(uint8_t*)0x7fff001fee22 = t835;
    *(uint8_t*)0x7fff001fee21 = t836;
    *(uint64_t*)0x7fff001fee20 = v6503;

    // 0x180a5cb0b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v6522;

    // 0x180a5cb4f: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6589;

    // 0x180a5cbe0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t837;
    *(uint8_t*)0x7fff001fedfe = t838;
    *(uint8_t*)0x7fff001fedfd = t839;
    *(uint8_t*)0x7fff001fedfc = t840;
    *(uint8_t*)0x7fff001fedfb = t841;
    *(uint8_t*)0x7fff001fedfa = t842;
    *(uint8_t*)0x7fff001fedf9 = t843;
    *(uint64_t*)0x7fff001fedf8 = v6748;

    // 0x180a5cc5c: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6328;

    // 0x180a5cc86: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t844;
    *(uint8_t*)0x7fff001fee26 = t845;
    *(uint8_t*)0x7fff001fee25 = t846;
    *(uint8_t*)0x7fff001fee24 = t847;
    *(uint8_t*)0x7fff001fee23 = t848;
    *(uint8_t*)0x7fff001fee22 = t849;
    *(uint8_t*)0x7fff001fee21 = t850;
    *(uint64_t*)0x7fff001fee20 = v6940;

    // 0x180a5cc8e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6955;

    // 0x180a5cc9a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6972;

    // 0x180a5cca2: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6987;

    // 0x180a5cce8: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v6164;

    // 0x180a5ccf2: cmp r15, rcx
    *(bytes<0>*)<sym> = t851;

    // 0x180a5ccf8: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0xa5;
    *(uint8_t*)0x7fff001fed26 = 0x8a;
    *(uint8_t*)0x7fff001fed25 = 0x6c;
    *(uint8_t*)0x7fff001fed24 = 0x5a;
    *(uint8_t*)0x7fff001fed23 = 0xbc;
    *(uint8_t*)0x7fff001fed22 = 0x13;
    *(uint8_t*)0x7fff001fed21 = 0x2f;
    *(uint64_t*)0x7fff001fed20 = v7104;

    // 0x180a5cd03: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t852;
    *(uint8_t*)0x7fff001fedde = t853;
    *(uint8_t*)0x7fff001feddd = t854;
    *(uint8_t*)0x7fff001feddc = t855;
    *(uint8_t*)0x7fff001feddb = t856;
    *(uint8_t*)0x7fff001fedda = t857;
    *(uint8_t*)0x7fff001fedd9 = t858;
    *(uint64_t*)0x7fff001fedd8 = v7117;

    // 0x180a5cd0b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t859;
    *(uint8_t*)0x7fff001fed66 = t860;
    *(uint8_t*)0x7fff001fed65 = t861;
    *(uint8_t*)0x7fff001fed64 = t862;
    *(uint8_t*)0x7fff001fed63 = t863;
    *(uint8_t*)0x7fff001fed62 = t864;
    *(uint8_t*)0x7fff001fed61 = t865;
    *(uint64_t*)0x7fff001fed60 = v7130;

    // 0x180a5cd16: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t866;
    *(uint8_t*)0x7fff001fed56 = t867;
    *(uint8_t*)0x7fff001fed55 = t868;
    *(uint8_t*)0x7fff001fed54 = t869;
    *(uint8_t*)0x7fff001fed53 = t870;
    *(uint8_t*)0x7fff001fed52 = t871;
    *(uint8_t*)0x7fff001fed51 = t872;
    *(uint64_t*)0x7fff001fed50 = v7143;

    // 0x180a5cd24: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t873;
    *(uint8_t*)0x7fff001fee0e = t874;
    *(uint8_t*)0x7fff001fee0d = t875;
    *(uint8_t*)0x7fff001fee0c = t876;
    *(uint8_t*)0x7fff001fee0b = t877;
    *(uint8_t*)0x7fff001fee0a = t878;
    *(uint8_t*)0x7fff001fee09 = t879;
    *(uint64_t*)0x7fff001fee08 = v7156;

    // 0x180a5cd2f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t880;
    *(uint8_t*)0x7fff001feda6 = t881;
    *(uint8_t*)0x7fff001feda5 = t882;
    *(uint8_t*)0x7fff001feda4 = t883;
    *(uint8_t*)0x7fff001feda3 = t884;
    *(uint8_t*)0x7fff001feda2 = t885;
    *(uint8_t*)0x7fff001feda1 = t886;
    *(uint64_t*)0x7fff001feda0 = v7169;

    // 0x180a5cd3d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t887;
    *(uint8_t*)0x7fff001fed5e = t888;
    *(uint8_t*)0x7fff001fed5d = t889;
    *(uint8_t*)0x7fff001fed5c = t890;
    *(uint8_t*)0x7fff001fed5b = t891;
    *(uint8_t*)0x7fff001fed5a = t892;
    *(uint8_t*)0x7fff001fed59 = t893;
    *(uint64_t*)0x7fff001fed58 = v7182;

    // 0x180a5cd4b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t894;
    *(uint8_t*)0x7fff001fed46 = t895;
    *(uint8_t*)0x7fff001fed45 = t896;
    *(uint8_t*)0x7fff001fed44 = t897;
    *(uint8_t*)0x7fff001fed43 = t898;
    *(uint8_t*)0x7fff001fed42 = t899;
    *(uint8_t*)0x7fff001fed41 = t900;
    *(uint64_t*)0x7fff001fed40 = v7195;

    // 0x180a5cd60: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t901;
    *(uint8_t*)0x7fff001fed2e = t902;
    *(uint8_t*)0x7fff001fed2d = t903;
    *(uint8_t*)0x7fff001fed2c = t904;
    *(uint8_t*)0x7fff001fed2b = t905;
    *(uint8_t*)0x7fff001fed2a = t906;
    *(uint8_t*)0x7fff001fed29 = t907;
    *(uint64_t*)0x7fff001fed28 = v7210;

    // 0x180a5cd6e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t908;
    *(uint8_t*)0x7fff001fedd6 = t909;
    *(uint8_t*)0x7fff001fedd5 = t910;
    *(uint8_t*)0x7fff001fedd4 = t911;
    *(uint8_t*)0x7fff001fedd3 = t912;
    *(uint8_t*)0x7fff001fedd2 = t913;
    *(uint8_t*)0x7fff001fedd1 = t914;
    *(uint64_t*)0x7fff001fedd0 = v7223;

    // 0x180a5cd79: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t915;
    *(uint8_t*)0x7fff001fee16 = t916;
    *(uint8_t*)0x7fff001fee15 = t917;
    *(uint8_t*)0x7fff001fee14 = t918;
    *(uint8_t*)0x7fff001fee13 = t919;
    *(uint8_t*)0x7fff001fee12 = t920;
    *(uint8_t*)0x7fff001fee11 = t921;
    *(uint64_t*)0x7fff001fee10 = v7236;

    // 0x180a5cd84: mov qword ptr [r8 + rax], rdx
    *(uint8_t*)0x7fff001ff057 = t852;
    *(uint8_t*)0x7fff001ff056 = t853;
    *(uint8_t*)0x7fff001ff055 = t854;
    *(uint8_t*)0x7fff001ff054 = t855;
    *(uint8_t*)0x7fff001ff053 = t856;
    *(uint8_t*)0x7fff001ff052 = t857;
    *(uint8_t*)0x7fff001ff051 = t858;
    *(uint64_t*)0x7fff001ff050 = v7117;

    // 0x180a5cd8c: and r12d, esi
    *(bytes<0>*)<sym> = t922;

    // 0x180a5cd9e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x59089013a534c46b;

    // 0x180a5cda1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180a5cdb2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x59089013a534c46c;

    // 0x180a5cde2: mov qword ptr [rbx + rax], rcx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v7349;

    // 0x180a5ce6e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7509;

    // 0x180a5ce77: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7529;

    // 0x180a5cead: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t923;
    *(uint8_t*)0x7fff001fed7e = t924;
    *(uint8_t*)0x7fff001fed7d = t925;
    *(uint8_t*)0x7fff001fed7c = t926;
    *(uint8_t*)0x7fff001fed7b = t927;
    *(uint8_t*)0x7fff001fed7a = t928;
    *(uint8_t*)0x7fff001fed79 = t929;
    *(uint64_t*)0x7fff001fed78 = v7208;

    // 0x180a5cee5: cmp r14, rdx
    *(bytes<0>*)<sym> = t930;

    // 0x180a5cf10: movzx ecx, r10b
    *(bytes<0>*)<sym> = t931;
    *(bytes<0>*)<sym> = t932;

    // 0x180a5cf14: and ebx, ecx
    *(bytes<0>*)<sym> = t933;

    // 0x180a5cf16: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t934;
    *(uint8_t*)0x7fff001fedb6 = t935;
    *(uint8_t*)0x7fff001fedb5 = t936;
    *(uint8_t*)0x7fff001fedb4 = t937;
    *(uint8_t*)0x7fff001fedb3 = t938;
    *(uint8_t*)0x7fff001fedb2 = t939;
    *(uint8_t*)0x7fff001fedb1 = t940;
    *(uint64_t*)0x7fff001fedb0 = v7720;

    // 0x180a5cf24: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t941;
    *(uint8_t*)0x7fff001fed1e = t942;
    *(uint8_t*)0x7fff001fed1d = t943;
    *(uint8_t*)0x7fff001fed1c = t944;
    *(uint8_t*)0x7fff001fed1b = t945;
    *(uint8_t*)0x7fff001fed1a = t946;
    *(uint8_t*)0x7fff001fed19 = t947;
    *(uint64_t*)0x7fff001fed18 = v7749;

    // 0x180a5cf2f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t948;
    *(uint8_t*)0x7fff001fedfe = t949;
    *(uint8_t*)0x7fff001fedfd = t950;
    *(uint8_t*)0x7fff001fedfc = t951;
    *(uint8_t*)0x7fff001fedfb = t952;
    *(uint8_t*)0x7fff001fedfa = t953;
    *(uint8_t*)0x7fff001fedf9 = t954;
    *(uint64_t*)0x7fff001fedf8 = v7767;

    // 0x180a5cf4d: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t955;
    *(uint8_t*)0x7fff001fed86 = t956;
    *(uint8_t*)0x7fff001fed85 = t957;
    *(uint8_t*)0x7fff001fed84 = t958;
    *(uint8_t*)0x7fff001fed83 = t959;
    *(uint8_t*)0x7fff001fed82 = t960;
    *(uint8_t*)0x7fff001fed81 = t961;
    *(uint64_t*)0x7fff001fed80 = v7808;

    // 0x180a5cf5e: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0xf3;
    *(uint8_t*)0x7fff001fedc6 = 0x59;
    *(uint8_t*)0x7fff001fedc5 = 0xf4;
    *(uint8_t*)0x7fff001fedc4 = 0xbf;
    *(uint8_t*)0x7fff001fedc3 = 0xfd;
    *(uint8_t*)0x7fff001fedc2 = 0x81;
    *(uint8_t*)0x7fff001fedc1 = 0x27;
    *(uint64_t*)0x7fff001fedc0 = v6309;

    // 0x180a5cf62: cmp r11, rax
    *(bytes<0>*)<sym> = 0x254109e1aede2b0b;

    // 0x180a5cf65: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180a5cf75: cmp r11, rax
    *(bytes<0>*)<sym> = 0x254109e1aede2b0c;

    // 0x180a5cfed: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t962;
    *(uint8_t*)0x7fff001fed36 = t963;
    *(uint8_t*)0x7fff001fed35 = t964;
    *(uint8_t*)0x7fff001fed34 = t965;
    *(uint8_t*)0x7fff001fed33 = t966;
    *(uint8_t*)0x7fff001fed32 = t967;
    *(uint8_t*)0x7fff001fed31 = t968;
    *(uint64_t*)0x7fff001fed30 = v7982;

    // 0x180a5d033: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t969;
    *(uint8_t*)0x7fff001fed3e = t970;
    *(uint8_t*)0x7fff001fed3d = t971;
    *(uint8_t*)0x7fff001fed3c = t972;
    *(uint8_t*)0x7fff001fed3b = t973;
    *(uint8_t*)0x7fff001fed3a = t974;
    *(uint8_t*)0x7fff001fed39 = t975;
    *(uint64_t*)0x7fff001fed38 = v8064;

    // 0x180a5d041: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8084;

    // 0x180a5d098: mov qword ptr [r13 + r10], rcx
    *(uint8_t*)0x7fff001ff037 = t976;
    *(uint8_t*)0x7fff001ff036 = t977;
    *(uint8_t*)0x7fff001ff035 = t978;
    *(uint8_t*)0x7fff001ff034 = t979;
    *(uint8_t*)0x7fff001ff033 = t980;
    *(uint8_t*)0x7fff001ff032 = t981;
    *(uint8_t*)0x7fff001ff031 = t982;
    *(uint64_t*)0x7fff001ff030 = v8177;

    // 0x180a5d0b6: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t983;
    *(uint8_t*)0x7fff001fed4e = t984;
    *(uint8_t*)0x7fff001fed4d = t985;
    *(uint8_t*)0x7fff001fed4c = t986;
    *(uint8_t*)0x7fff001fed4b = t987;
    *(uint8_t*)0x7fff001fed4a = t988;
    *(uint8_t*)0x7fff001fed49 = t989;
    *(uint64_t*)0x7fff001fed48 = v8219;

    // 0x180a5d0c6: movzx ecx, dl
    *(bytes<0>*)<sym> = t990;
    *(bytes<0>*)<sym> = t991;

    // 0x180a5d0c9: and esi, ecx
    *(bytes<0>*)<sym> = t992;

    // 0x180a5d0ce: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t993;
    *(uint8_t*)0x7fff001fedbe = t994;
    *(uint8_t*)0x7fff001fedbd = t995;
    *(uint8_t*)0x7fff001fedbc = t996;
    *(uint8_t*)0x7fff001fedbb = t997;
    *(uint8_t*)0x7fff001fedba = t998;
    *(uint8_t*)0x7fff001fedb9 = t999;
    *(uint64_t*)0x7fff001fedb8 = v8246;

    // 0x180a5d107: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t1000;
    *(uint8_t*)0x7fff001fed96 = t1001;
    *(uint8_t*)0x7fff001fed95 = t1002;
    *(uint8_t*)0x7fff001fed94 = t1003;
    *(uint8_t*)0x7fff001fed93 = t1004;
    *(uint8_t*)0x7fff001fed92 = t1005;
    *(uint8_t*)0x7fff001fed91 = t1006;
    *(uint64_t*)0x7fff001fed90 = v8124;

    // 0x180a5d126: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t1007;
    *(uint8_t*)0x7fff001fed8e = t1008;
    *(uint8_t*)0x7fff001fed8d = t1009;
    *(uint8_t*)0x7fff001fed8c = t1010;
    *(uint8_t*)0x7fff001fed8b = t1011;
    *(uint8_t*)0x7fff001fed8a = t1012;
    *(uint8_t*)0x7fff001fed89 = t1013;
    *(uint64_t*)0x7fff001fed88 = v8367;

    // 0x180a5d1f6: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x28;

    // 0x180a5d20d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8617;

    // 0x180a5d25a: cmp r10, rcx
    *(bytes<0>*)<sym> = t1014;

    // 0x180a5d265: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8727;

    // 0x180a5d271: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8742;

    // 0x180a5d2a9: movzx ecx, bl
    *(bytes<0>*)<sym> = t1015;
    *(bytes<0>*)<sym> = t1016;

    // 0x180a5d2ac: and esi, ecx
    *(bytes<0>*)<sym> = t1017;

    // 0x180a5d301: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t1018;
    *(uint8_t*)0x7fff001fede6 = t1019;
    *(uint8_t*)0x7fff001fede5 = t1020;
    *(uint8_t*)0x7fff001fede4 = t1021;
    *(uint8_t*)0x7fff001fede3 = t1022;
    *(uint8_t*)0x7fff001fede2 = t1023;
    *(uint8_t*)0x7fff001fede1 = t1024;
    *(uint64_t*)0x7fff001fede0 = v8923;

    // 0x180a5d336: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t1025;
    *(uint8_t*)0x7fff001fedee = t1026;
    *(uint8_t*)0x7fff001feded = t1027;
    *(uint8_t*)0x7fff001fedec = t1028;
    *(uint8_t*)0x7fff001fedeb = t1029;
    *(uint8_t*)0x7fff001fedea = t1030;
    *(uint8_t*)0x7fff001fede9 = t1031;
    *(uint64_t*)0x7fff001fede8 = v8808;

    // 0x180a5d348: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t1032;
    *(uint8_t*)0x7fff001fedde = t1033;
    *(uint8_t*)0x7fff001feddd = t1034;
    *(uint8_t*)0x7fff001feddc = t1035;
    *(uint8_t*)0x7fff001feddb = t1036;
    *(uint8_t*)0x7fff001fedda = t1037;
    *(uint8_t*)0x7fff001fedd9 = t1038;
    *(uint64_t*)0x7fff001fedd8 = v9008;

    // 0x180a5d3ac: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t1039;
    *(uint8_t*)0x7fff001fee26 = t1040;
    *(uint8_t*)0x7fff001fee25 = t1041;
    *(uint8_t*)0x7fff001fee24 = t1042;
    *(uint8_t*)0x7fff001fee23 = t1043;
    *(uint8_t*)0x7fff001fee22 = t1044;
    *(uint8_t*)0x7fff001fee21 = t1045;
    *(uint64_t*)0x7fff001fee20 = v9151;

    // 0x180a5d3f9: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t1046;
    *(uint8_t*)0x7fff001fee0e = t1047;
    *(uint8_t*)0x7fff001fee0d = t1048;
    *(uint8_t*)0x7fff001fee0c = t1049;
    *(uint8_t*)0x7fff001fee0b = t1050;
    *(uint8_t*)0x7fff001fee0a = t1051;
    *(uint8_t*)0x7fff001fee09 = t1052;
    *(uint64_t*)0x7fff001fee08 = v9276;

    // 0x180a5d400: mov ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t1053;

    // 0x180a5d42c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t1054;
    *(uint8_t*)0x7fff001fedf6 = t1055;
    *(uint8_t*)0x7fff001fedf5 = t1056;
    *(uint8_t*)0x7fff001fedf4 = t1057;
    *(uint8_t*)0x7fff001fedf3 = t1058;
    *(uint8_t*)0x7fff001fedf2 = t1059;
    *(uint8_t*)0x7fff001fedf1 = t1060;
    *(uint64_t*)0x7fff001fedf0 = v9357;

    // 0x180a5d433: mov ecx, eax
    *(bytes<0>*)<sym> = t1061;

    // 0x180a5d435: and ecx, r14d
    *(bytes<0>*)<sym> = t1062;

    // 0x180a5d47f: and eax, r14d
    *(bytes<0>*)<sym> = t1063;

    // 0x180a5d491: cmp rdi, rdx
    *(bytes<0>*)<sym> = t1064;

    // 0x180a5d498: add r10d, r9d
    *(bytes<0>*)<sym> = t1065;

    // 0x180a5d49b: add r10d, r8d
    *(bytes<0>*)<sym> = t1066;

    // 0x180a5d49e: cmp rsi, rcx
    *(bytes<0>*)<sym> = t1067;

    // 0x180a5d4a1: adc r10d, r11d
    *(bytes<0>*)<sym> = t1068;

    // 0x180a5d4a4: cmp rdx, rbx
    *(bytes<0>*)<sym> = t1069;

    // 0x180a5d4a7: sbb r10d, eax
    *(bytes<0>*)<sym> = t1070;

    // 0x180a5d4da: and ecx, 0xfffff000
    *(bytes<0>*)<sym> = t1071;

    // 0x180a5d4e0: mov edx, r11d
    *(bytes<0>*)<sym> = t1072;

    // 0x180a5d4e3: shr edx, 8
    *(bytes<0>*)<sym> = t1073;

    // 0x180a5d4e6: and edx, 0xfff
    *(bytes<0>*)<sym> = t1074;

    // 0x180a5d4f6: movzx edi, r11b
    *(bytes<0>*)<sym> = t1075;
    *(bytes<0>*)<sym> = t1076;

    // 0x180a5d52f: mov r8d, eax
    *(bytes<0>*)<sym> = t1077;

    // 0x180a5d532: and r8d, r9d
    *(bytes<0>*)<sym> = t1078;

    // 0x180a5d535: cmp rdx, rdi
    *(bytes<0>*)<sym> = t1079;

    // 0x180a5d538: adc eax, r9d
    *(bytes<0>*)<sym> = t1080;

    // 0x180a5d53e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t1081;

    // 0x180a5d541: sbb eax, r8d
    *(bytes<0>*)<sym> = t1082;

    // 0x180a5d55c: imul r9d, eax, 0x5ab3
    *(bytes<0>*)<sym> = t1083;

    // 0x180a5d576: add edi, r9d
    *(bytes<0>*)<sym> = t1084;

    // 0x180a5d58c: adc edx, edi
    *(bytes<0>*)<sym> = t1085;

    // 0x180a5d5ab: shl edx, 0x17
    *(bytes<0>*)<sym> = t1086;

    // 0x180a5d5b5: or ecx, edx
    *(bytes<0>*)<sym> = t1087;

    // 0x180a5d5c1: and eax, 0x8d09a
    *(bytes<0>*)<sym> = t1088;

    // 0x180a5d5c8: cmp rdi, r9
    *(bytes<0>*)<sym> = t1089;

    // 0x180a5d5ce: or edx, eax
    *(bytes<0>*)<sym> = t1090;

    // 0x180a5d5d0: cmp r9, r8
    *(bytes<0>*)<sym> = t1091;

    // 0x180a5d5d3: adc ecx, 0
    *(bytes<0>*)<sym> = t1092;

    // 0x180a5d5d6: sub ecx, edx
    *(bytes<0>*)<sym> = t1093;

    // 0x180a5d5d8: add ecx, 0x44684d
    *(bytes<0>*)<sym> = t1094;

    // 0x180a5d60f: mov qword ptr [rbx], r14
    *(uint8_t*)0x7fff001fee47 = t1095;
    *(uint8_t*)0x7fff001fee46 = t1096;
    *(uint8_t*)0x7fff001fee45 = t1097;
    *(uint8_t*)0x7fff001fee44 = t1098;
    *(uint8_t*)0x7fff001fee43 = t1099;
    *(uint8_t*)0x7fff001fee42 = t1100;
    *(uint8_t*)0x7fff001fee41 = t1101;
    *(uint64_t*)0x7fff001fee40 = v10077;

    // 0x180a5d616: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1102;
    *(uint8_t*)0x7fff001fee4e = t1103;
    *(uint8_t*)0x7fff001fee4d = t1104;
    *(uint8_t*)0x7fff001fee4c = t1105;
    *(uint8_t*)0x7fff001fee4b = t1106;
    *(uint8_t*)0x7fff001fee4a = t1107;
    *(uint8_t*)0x7fff001fee49 = t1108;
    *(uint64_t*)0x7fff001fee48 = v10090;

    // 0x180a5d61a: mov qword ptr [rbx + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t1109;
    *(uint8_t*)0x7fff001fee7e = t1110;
    *(uint8_t*)0x7fff001fee7d = t1111;
    *(uint8_t*)0x7fff001fee7c = t1112;
    *(uint8_t*)0x7fff001fee7b = t1113;
    *(uint8_t*)0x7fff001fee7a = t1114;
    *(uint8_t*)0x7fff001fee79 = t1115;
    *(uint64_t*)0x7fff001fee78 = v9041;

    // 0x180a5d622: mov qword ptr [rbx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t1116;
    *(uint8_t*)0x7fff001feebe = t1117;
    *(uint8_t*)0x7fff001feebd = t1118;
    *(uint8_t*)0x7fff001feebc = t1119;
    *(uint8_t*)0x7fff001feebb = t1120;
    *(uint8_t*)0x7fff001feeba = t1121;
    *(uint8_t*)0x7fff001feeb9 = t1122;
    *(uint64_t*)0x7fff001feeb8 = v10114;

    // 0x180a5d62a: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t1123;
    *(uint8_t*)0x7fff001feec6 = t1124;
    *(uint8_t*)0x7fff001feec5 = t1125;
    *(uint8_t*)0x7fff001feec4 = t1126;
    *(uint8_t*)0x7fff001feec3 = t1127;
    *(uint8_t*)0x7fff001feec2 = t1128;
    *(uint8_t*)0x7fff001feec1 = t1129;
    *(uint64_t*)0x7fff001feec0 = v10127;

    // 0x180a5d635: mov qword ptr [rbx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t1130;
    *(uint8_t*)0x7fff001feee6 = t1131;
    *(uint8_t*)0x7fff001feee5 = t1132;
    *(uint8_t*)0x7fff001feee4 = t1133;
    *(uint8_t*)0x7fff001feee3 = t1134;
    *(uint8_t*)0x7fff001feee2 = t1135;
    *(uint8_t*)0x7fff001feee1 = t1136;
    *(uint64_t*)0x7fff001feee0 = v10140;

    // 0x180a5d63c: mov qword ptr [rbx + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t1137;
    *(uint8_t*)0x7fff001fef7e = t1138;
    *(uint8_t*)0x7fff001fef7d = t1139;
    *(uint8_t*)0x7fff001fef7c = t1140;
    *(uint8_t*)0x7fff001fef7b = t1141;
    *(uint8_t*)0x7fff001fef7a = t1142;
    *(uint8_t*)0x7fff001fef79 = t1143;
    *(uint64_t*)0x7fff001fef78 = v9609;

    // 0x180a5d64b: movzx eax, al
    *(bytes<0>*)<sym> = t1144;
    *(bytes<0>*)<sym> = t1145;

    // 0x180a5d65e: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1146;
    *(uint8_t*)0x7fff001fefb6 = t1147;
    *(uint8_t*)0x7fff001fefb5 = t1148;
    *(uint8_t*)0x7fff001fefb4 = t1149;
    *(uint8_t*)0x7fff001fefb3 = t1150;
    *(uint8_t*)0x7fff001fefb2 = t1151;
    *(uint8_t*)0x7fff001fefb1 = t1152;
    *(uint64_t*)0x7fff001fefb0 = v10205;

    // 0x180a5d677: mov qword ptr [rbx + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t1153;
    *(uint8_t*)0x7fff001fefbe = t1154;
    *(uint8_t*)0x7fff001fefbd = t1155;
    *(uint8_t*)0x7fff001fefbc = t1156;
    *(uint8_t*)0x7fff001fefbb = t1157;
    *(uint8_t*)0x7fff001fefba = t1158;
    *(uint8_t*)0x7fff001fefb9 = t1159;
    *(uint64_t*)0x7fff001fefb8 = v10240;

    // 0x180a5d6e3: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1160;
    *(uint8_t*)0x7fff001fefde = t1161;
    *(uint8_t*)0x7fff001fefdd = t1162;
    *(uint8_t*)0x7fff001fefdc = t1163;
    *(uint8_t*)0x7fff001fefdb = t1164;
    *(uint8_t*)0x7fff001fefda = t1165;
    *(uint8_t*)0x7fff001fefd9 = t1166;
    *(uint64_t*)0x7fff001fefd8 = v10354;

    // 0x180a5d702: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1167;
    *(uint8_t*)0x7fff001fefe6 = t1168;
    *(uint8_t*)0x7fff001fefe5 = t1169;
    *(uint8_t*)0x7fff001fefe4 = t1170;
    *(uint8_t*)0x7fff001fefe3 = t1171;
    *(uint8_t*)0x7fff001fefe2 = t1172;
    *(uint8_t*)0x7fff001fefe1 = t1173;
    *(uint64_t*)0x7fff001fefe0 = v10385;

    // 0x1803c6d6e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x6d;
    *(uint64_t*)0x7fff001fee38 = 0x1803c6d73;

    // 0x1803c6d7b: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x6d;
    *(uint64_t*)0x7fff001feff8 = 0x1803c6d80;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t1174;
    *(uint8_t*)0x7fff001feff6 = t1175;
    *(uint8_t*)0x7fff001feff5 = t1176;
    *(uint8_t*)0x7fff001feff4 = t1177;
    *(uint8_t*)0x7fff001feff3 = t1178;
    *(uint8_t*)0x7fff001feff2 = t1179;
    *(uint8_t*)0x7fff001feff1 = t1180;
    *(uint64_t*)0x7fff001feff0 = v10658;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t1181;
    *(uint8_t*)0x7fff001fefee = t1182;
    *(uint8_t*)0x7fff001fefed = t1183;
    *(uint8_t*)0x7fff001fefec = t1184;
    *(uint8_t*)0x7fff001fefeb = t1185;
    *(uint8_t*)0x7fff001fefea = t1186;
    *(uint8_t*)0x7fff001fefe9 = t1187;
    *(uint64_t*)0x7fff001fefe8 = v10616;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t1188;
    *(uint8_t*)0x7fff001fefe6 = t1189;
    *(uint8_t*)0x7fff001fefe5 = t1190;
    *(uint8_t*)0x7fff001fefe4 = t1191;
    *(uint8_t*)0x7fff001fefe3 = t1192;
    *(uint8_t*)0x7fff001fefe2 = t1193;
    *(uint8_t*)0x7fff001fefe1 = t1194;
    *(uint64_t*)0x7fff001fefe0 = v10650;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t1195;
```
