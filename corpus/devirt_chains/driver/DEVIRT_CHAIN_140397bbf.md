# Devirtualized pseudocode — chain driver_140397bbf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140397bbf` |
| seed | `0x5a40252013c4f146` |
| insns_emulated | `3828` |
| expected_insns | `1444` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbf64aef43f9f4d82` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1335 |
| raw mem_writes | 6166 |
| stmts after lifting | 2937 |
| constant-only writes before fold | 1255 |
| constant-only writes after fold  | 1255 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 717 |
| CSE duplicate RHS avoided | 83 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0xbf64aef43f9f3b5e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbf64aef43f9f4d84
```

## CSE common sub-expressions

```
    t1 = (v3017 * v2792)
    t2 = (v3025 ^ v3023)
    t3 = (v3029 * v3023)
    t4 = (v3040 >> 0x3c)
    t5 = (v3068 >> 0x22)
    t6 = zext<?>(v3079)
    t7 = (v3072 >> (zext<64>(extract<7:0>(v3042)) & 0x3f))
    t8 = (v3091 ^ v3089)
    t9 = (v3093 * v3089)
   t10 = (v3104 >> 0x3c)
   t11 = (v3113 >> 0x22)
   t12 = zext<?>(v3124)
   t13 = (v3117 >> (zext<64>(extract<7:0>(v3106)) & 0x3f))
   t14 = (v3082 ^ v3036)
   t15 = (v3134 * v3023)
   t16 = (v3127 ^ v3100)
   t17 = (v3145 * v3089)
   t18 = (v3141 ^ v3152)
   t19 = concat(0x0, ((v3178 == 1) ? 0x1 : 0x0))
   t20 = (v3195 ^ v3182)
   t21 = (v3197 * v3182)
   t22 = (v3208 >> 0x3c)
   t23 = (v3217 >> 0x22)
   t24 = zext<?>(v3228)
   t25 = (v3221 >> (zext<64>(extract<7:0>(v3210)) & 0x3f))
   t26 = (v3231 ^ v3204)
   t27 = (v3238 * v3182)
   t28 = (v3245 ^ v3152)
   t29 = concat(0x0, ((v3282 == 1) ? 0x1 : 0x0))
   t30 = (v3290 ^ v3288)
   t31 = (v3292 * v3288)
   t32 = (v3303 >> 0x3c)
   t33 = (v3312 >> 0x22)
   t34 = zext<?>(v3323)
   t35 = (v3316 >> (zext<64>(extract<7:0>(v3305)) & 0x3f))
   t36 = zext<?>(v3333)
   t37 = (v3326 ^ v3299)
   t38 = (v3352 * v3288)
   t39 = (v3359 ^ v3152)
   t40 = concat(0x0, ((v3385 == 1) ? 0x1 : 0x0))
   t41 = (v3400 ^ v3398)
   t42 = (v3404 * v3398)
   t43 = (v3415 >> 0x3c)
   t44 = (v3441 >> 0x2a)
   t45 = zext<?>(v3452)
   t46 = (v3445 >> (zext<64>(extract<7:0>(v3417)) & 0x3f))
   t47 = (v3455 ^ v3411)
   t48 = (v3462 * v3398)
   t49 = (v3477 ^ v3475)
   t50 = (v3481 * v3475)
   t51 = (v3492 >> 0x3c)
   t52 = (v3501 >> 0x2a)
   t53 = zext<?>(v3512)
   t54 = (v3505 >> (zext<64>(extract<7:0>(v3494)) & 0x3f))
   t55 = (v3515 ^ v3488)
   t56 = (v3522 * v3475)
   t57 = (v3529 ^ v3473)
   t58 = (v3542 ^ v3533)
   t59 = (v3553 ^ v3551)
   t60 = (v3568 * v3551)
   t61 = (v3579 >> 0x3c)
   t62 = (v3588 >> 0x2a)
   t63 = zext<?>(v3603)
   t64 = (v3596 >> (zext<64>(extract<7:0>(v3581)) & 0x3f))
   t65 = (v3606 ^ v3575)
   t66 = (v3613 * v3551)
   t67 = (v3620 ^ v3540)
   t68 = (v3642 ^ v3624)
   t69 = (v3644 | v3544)
   t70 = concat(extract<63:8>(v3544), ((v3687 == 1) ? 0x1 : 0x0))
   t71 = (v3693 ^ v3691)
   t72 = (v3695 * v3691)
   t73 = (v3706 >> 0x3c)
   t74 = (v3715 >> 0x2a)
   t75 = zext<?>(v3726)
   t76 = (v3719 >> (zext<64>(extract<7:0>(v3708)) & 0x3f))
   t77 = (v3729 ^ v3702)
   t78 = (v3736 * v3691)
   t79 = concat(0x0, (0x1 & ((v3687 == 1) ? 0x1 : 0x0)))
   t80 = (v3743 ^ v3540)
   t81 = concat(0x0, ((v3771 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v3778)
   t83 = zext<?>(v3781)
   t84 = (v3806 ^ v3804)
   t85 = (v3808 * v3804)
   t86 = (v3819 >> 0x3c)
   t87 = (v3845 >> 0x20)
   t88 = zext<?>(v3856)
   t89 = (v3849 >> (zext<64>(extract<7:0>(v3821)) & 0x3f))
   t90 = (v3859 ^ v3815)
   t91 = (v3866 * v3804)
   t92 = (v3879 ^ v3877)
   t93 = (v3881 * v3877)
   t94 = (v3892 >> 0x3c)
   t95 = (v3901 >> 0x20)
   t96 = zext<?>(v3912)
   t97 = (v3905 >> (zext<64>(extract<7:0>(v3894)) & 0x3f))
   t98 = (v3915 ^ v3888)
   t99 = (v3922 * v3877)
  t100 = (v3873 ^ v3929)
  t101 = (v3940 ^ v3933)
  t102 = (v3964 ^ v3949)
  t103 = (v3966 * v3949)
  t104 = (v3977 >> 0x3c)
  t105 = (v3986 >> 0x20)
  t106 = zext<?>(v4001)
  t107 = (v3994 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
  t108 = (v4004 ^ v3973)
  t109 = (v4011 * v3949)
  t110 = (v4018 ^ v3929)
  t111 = (v4040 ^ v4033)
  t112 = (v4042 | v3942)
  t113 = concat(extract<63:8>(v3942), ((v4076 == 1) ? 0x1 : 0x0))
  t114 = (v4082 ^ v4080)
  t115 = (v4084 * v4080)
  t116 = (v4095 >> 0x3c)
  t117 = (v4104 >> 0x20)
  t118 = zext<?>(v4115)
  t119 = (v4108 >> (zext<64>(extract<7:0>(v4097)) & 0x3f))
  t120 = (v4118 ^ v4091)
  t121 = (v4125 * v4080)
  t122 = concat(extract<63:8>(v3942), (((v4076 == 1) ? 0x1 : 0x0) & 0x1))
  t123 = (v4132 ^ v3929)
  t124 = concat(0x0, ((v4165 == 1) ? 0x1 : 0x0))
  t125 = (v4175 ^ v4173)
  t126 = (v4179 * v4173)
  t127 = (v4190 >> 0x3c)
  t128 = (v4199 >> 0x22)
  t129 = zext<?>(v4212)
  t130 = (v4205 >> (zext<64>(extract<7:0>(v4192)) & 0x3f))
  t131 = zext<?>(v4223)
  t132 = zext<?>(v4226)
  t133 = (v4215 ^ v4186)
  t134 = (v4245 * v4173)
  t135 = (v4258 ^ v4256)
  t136 = (v4260 * v4256)
  t137 = (v4271 >> 0x3c)
  t138 = (v4280 >> 0x22)
  t139 = zext<?>(v4291)
  t140 = (v4284 >> (zext<64>(extract<7:0>(v4273)) & 0x3f))
  t141 = (v4294 ^ v4267)
  t142 = (v4301 * v4256)
  t143 = (v4252 ^ v4308)
  t144 = (v4319 ^ v4312)
  t145 = (v4330 ^ v4328)
  t146 = (v4345 * v4328)
  t147 = (v4356 >> 0x3c)
  t148 = (v4365 >> 0x22)
  t149 = zext<?>(v4380)
  t150 = (v4373 >> (zext<64>(extract<7:0>(v4358)) & 0x3f))
  t151 = (v4383 ^ v4352)
  t152 = (v4390 * v4328)
  t153 = (v4397 ^ v4308)
  t154 = (v4408 ^ v4401)
  t155 = (v4410 | v4321)
  t156 = (v4426 ^ v4424)
  t157 = (v4428 * v4424)
  t158 = (v4439 >> 0x3c)
  t159 = (v4448 >> 0x22)
  t160 = zext<?>(v4459)
  t161 = (v4452 >> (zext<64>(extract<7:0>(v4441)) & 0x3f))
  t162 = (v4462 ^ v4435)
  t163 = (v4469 * v4424)
  t164 = (v4476 ^ v4308)
  t165 = (v4487 ^ v4480)
  t166 = (v4489 | v4417)
  t167 = concat(0x0, ((v4512 == 0) ? 0x1 : 0x0))
  t168 = (v4596 | v3789)
  t169 = (v4589 | v4598)
  t170 = (v4643 * v4636)
  t171 = (v4649 + v4645)
  t172 = (v4659 * v4636)
  t173 = (v4665 + v4661)
  t174 = (v4718 * v4705)
  t175 = zext<?>(v4830)
  t176 = (v4855 * v4853)
  t177 = (v4802 + v4857)
  t178 = zext<?>(v4902)
  t179 = zext<?>(v4910)
  t180 = zext<?>(v4936)
  t181 = zext<?>(v4950)
  t182 = concat(0x0, (((~(v4984) & ~(v4988)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v5009)
  t184 = zext<?>(v5020)
  t185 = zext<?>(v5044)
  t186 = zext<?>(v5052)
  t187 = zext<?>(v5060)
  t188 = zext<?>(v5075)
  t189 = zext<?>(v5078)
  t190 = concat(0x0, (((~(v5095) & ~(v5099)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v5103)
  t192 = concat(extract<63:8>(v5104), ((v5117 == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, ((((~(v4984) & ~(v4988)) == 1) ? 0x1 : 0x0) & ((v5117 == 1) ? 0x1 : 0x0)))
  t194 = concat(0x0, (((((~(v4984) & ~(v4988)) == 1) ? 0x1 : 0x0) & ((v5117 == 1) ? 0x1 : 0x0)) | (((~(v5095) & ~(v5099)) == 1) ? 0x1 : 0x0)))
  t195 = concat(extract<63:8>(v5021), 0x0)
  t196 = concat(extract<63:8>(v5079), extract<7:0>(v5078))
  t197 = concat(extract<63:8>(v5079), (extract<7:0>(v5078) + (((((~(v4984) & ~(v4988)) == 1) ? 0x1 : 0x0) & ((v5117 == 1) ? 0x1 : 0x0)) | (((~(v5095) & ~(v5099)) == 1) ? 0x1 : 0x0))))
  t198 = zext<?>(v5217)
  t199 = zext<?>(v5220)
  t200 = zext<?>(v5228)
  t201 = zext<?>(v5236)
  t202 = concat(0x0, 0x0, 0x0, 0x0, v5245, v5246, v5247, v5248)
  t203 = (v5473 * v2792)
  t204 = (v5479 & v5475)
  t205 = (v5460 + v5475)
  t206 = (v5488 & v5490)
  t207 = (v5460 >> 0x26)
  t208 = (v5506 >> 0x26)
  t209 = zext<?>(v5523)
  t210 = (v5524 << 0x26)
  t211 = (v5492 - v5272)
  t212 = (v5539 + v5532)
  t213 = (v5678 & v5490)
  t214 = (v5475 + v5665)
  t215 = (v5687 & v5490)
  t216 = (v5665 >> 0x26)
  t217 = zext<?>(v5717)
  t218 = (v5718 << 0x26)
  t219 = (v5695 - v5272)
  t220 = (v5733 + v5726)
  t221 = zext<?>(v5751)
  t222 = zext<?>(v5758)
  t223 = zext<?>(v5766)
  t224 = zext<?>(v5784)
  t225 = zext<?>(v5793)
  t226 = zext<?>(v5810)
  t227 = zext<?>(v5818)
  t228 = zext<?>(v5826)
  t229 = zext<?>(v5836)
  t230 = zext<?>(v5844)
  t231 = zext<?>(v5852)
  t232 = concat(extract<63:16>(v5845), (extract<15:0>(v5844) + zext<?>(v5862)))
  t233 = concat(extract<63:16>(v5837), ((extract<15:0>(v5836) + extract<15:0>(v5826)) + zext<?>(v5878)))
  t234 = zext<?>(v5892)
  t235 = zext<?>(v5901)
  t236 = zext<?>(v5909)
  t237 = zext<?>(v5967)
  t238 = (v5957 * v5968)
  t239 = (v6012 + v6004)
  t240 = (v6185 * v5968)
  t241 = (v6193 + v6156)
  t242 = (v7052 * v7054)
  t243 = (v7056 + v7034)
  t244 = (v7060 - v7046)
  t245 = (v7110 ^ v7106)
  t246 = (v7112 * v7106)
  t247 = (v7123 >> 0x3c)
  t248 = (v7151 >> 0x2e)
  t249 = zext<?>(v7162)
  t250 = (v7155 >> (zext<64>(extract<7:0>(v7125)) & 0x3f))
  t251 = (v7165 ^ v7119)
  t252 = (v7183 ^ v7181)
  t253 = (v7185 * v7181)
  t254 = (v7196 >> 0x3c)
  t255 = (v7205 >> 0x2e)
  t256 = zext<?>(v7216)
  t257 = (v7209 >> (zext<64>(extract<7:0>(v7198)) & 0x3f))
  t258 = (v7179 * v7106)
  t259 = (v7232 ^ v7230)
  t260 = (v7234 * v7230)
  t261 = (v7245 >> 0x3c)
  t262 = (v7254 >> 0x2e)
  t263 = zext<?>(v7265)
  t264 = (v7258 >> (zext<64>(extract<7:0>(v7247)) & 0x3f))
  t265 = (v7219 ^ v7192)
  t266 = (v7275 * v7181)
  t267 = (v7268 ^ v7241)
  t268 = (v7286 * v7230)
  t269 = (v7226 ^ v7282)
  t270 = (v7315 + v7297)
  t271 = (v7293 ^ v7282)
  t272 = (v7332 ^ v7325)
  t273 = concat(0x0, ((v7346 == 0) ? 0x1 : 0x0))
  t274 = (v7363 ^ v7361)
  t275 = (v7365 * v7361)
  t276 = (v7376 >> 0x3c)
  t277 = (v7385 >> 0x2e)
  t278 = zext<?>(v7396)
  t279 = (v7389 >> (zext<64>(extract<7:0>(v7378)) & 0x3f))
  t280 = (v7399 ^ v7372)
  t281 = (v7406 * v7361)
  t282 = (v7413 ^ v7282)
  t283 = (v7424 ^ v7417)
  t284 = concat(0x0, ((v7438 == 0) ? 0x1 : 0x0))
  t285 = (v7433 | v7341)
  t286 = concat(0x0, ((v7465 == 1) ? 0x1 : 0x0))
  t287 = (v7471 ^ v7469)
  t288 = (v7473 * v7469)
  t289 = (v7484 >> 0x3c)
  t290 = (v7493 >> 0x2e)
  t291 = zext<?>(v7504)
  t292 = (v7497 >> (zext<64>(extract<7:0>(v7486)) & 0x3f))
  t293 = (v7507 ^ v7480)
  t294 = (v7529 * v7469)
  t295 = (v7536 ^ v7282)
  t296 = concat(0x0, ((v7562 == 0) ? 0x1 : 0x0))
  t297 = concat(0x0, ((v7562 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v7581)
  t299 = (v7591 ^ v7589)
  t300 = (v7593 * v7589)
  t301 = (v7604 >> 0x3c)
  t302 = (v7613 >> 0x2a)
  t303 = zext<?>(v7624)
  t304 = (v7617 >> (zext<64>(extract<7:0>(v7606)) & 0x3f))
  t305 = (v7627 ^ v7600)
  t306 = (v7634 * v7589)
  t307 = (v7641 ^ v3540)
  t308 = (v7317 * v7582)
  t309 = (v7682 - v7665)
  t310 = (v7694 + v7665)
  t311 = (v7652 - v7698)
  t312 = (v7714 + v7706)
  t313 = (v7716 * v3782)
  t314 = (v7724 + v7698)
  t315 = (v7738 * v7054)
  t316 = (v7736 ^ v7769)
  t317 = (v7771 * v7769)
  t318 = (v7782 >> 0x3c)
  t319 = concat(extract<63:8>(v7698), 0x20)
  t320 = (v7791 >> 0x20)
  t321 = zext<?>(v7802)
  t322 = (v7795 >> (zext<64>(extract<7:0>(v7784)) & 0x3f))
  t323 = (v7805 ^ v7778)
  t324 = (v7812 * v7769)
  t325 = (v7819 ^ v3929)
  t326 = (v7830 - v7728)
  t327 = (v7823 - v7728)
  t328 = (v7846 - v7842)
  t329 = (v7862 + v7854)
  t330 = (v7874 ^ v7872)
  t331 = (v7876 * v7872)
  t332 = (v7887 >> 0x3c)
  t333 = concat(extract<63:8>(v7803), 0x62)
  t334 = (v7896 >> 0x22)
  t335 = zext<?>(v7907)
  t336 = (v7900 >> (zext<64>(extract<7:0>(v7889)) & 0x3f))
  t337 = (v7910 ^ v7883)
  t338 = (v7917 * v7872)
  t339 = (v7924 ^ v3152)
  t340 = (v7864 * v7948)
  t341 = (v7842 + v7950)
  t342 = (v7954 + v7728)
  t343 = (v7935 - v7728)
  t344 = (v7964 - v7842)
  t345 = (v7972 - v7950)
  t346 = (v7988 - v7956)
  t347 = (v8012 + v8004)
  t348 = (v7956 + v4724)
  t349 = (v8052 * v8054)
  t350 = (v8060 * v8054)
  t351 = (v8068 * v8066)
  t352 = (v8070 + v8056)
  t353 = (v8062 * v8050)
  t354 = (v8086 * v8054)
  t355 = (v8054 * v8066)
  t356 = (v8113 >> 0x1e)
  t357 = (v8088 + v8082)
  t358 = (v8115 + v8122)
  t359 = (v8082 - v8138)
  t360 = (v8142 + v8092)
  t361 = (v8158 * v8160)
  t362 = (v8166 | v7840)
  t363 = (v8122 - v8138)
  t364 = (v8175 - v8162)
  t365 = (v8183 + v8191)
  t366 = (v8193 * v8168)
  t367 = (v8162 + v8195)
  t368 = (v8150 - v8210)
  t369 = (v8226 + v8218)
  t370 = (v8183 - v8195)
  t371 = (v8258 + v8250)
  t372 = (v8138 + v8074)
  t373 = (v8268 + v8210)
  t374 = (v8306 + v8042)
  t375 = (v8308 + 0xddd28)
  t376 = (v8353 * v8355)
  t377 = (v8357 + v8363)
  t378 = (v8379 * v8355)
  t379 = (v8386 - v8363)
  t380 = (v8398 * v8390)
  t381 = (v8363 + v8402)
  t382 = (v8414 - v8406)
  t383 = zext<?>(v8426)
  t384 = (v8416 + v8427)
  t385 = (v8429 * v8168)
  t386 = (v8402 + v8437)
  t387 = (v8369 + v8441)
  t388 = (v8390 - v8441)
  t389 = (v8465 * v8355)
  t390 = (v8467 - v8424)
  t391 = (v8471 - v8437)
  t392 = (v8545 | v8547)
  t393 = (v8543 + v8547)
  t394 = (v8556 - v8549)
  t395 = (v8572 * v8568)
  t396 = (v8580 & v8578)
  t397 = (v8558 & v8578)
  t398 = (v8547 >> 0x22)
  t399 = (v8543 >> 0x22)
  t400 = zext<?>(v8610)
  t401 = zext<?>(v8613)
  t402 = zext<?>(v8629)
  t403 = (v8560 & v8578)
  t404 = zext<?>(v8653)
  t405 = (v8654 << 0x22)
  t406 = (v8638 + v8574)
  t407 = (v8669 + v8662)
  t408 = (v8685 * v8570)
  t409 = (v8702 + v8574)
  t410 = (v8696 - v8717)
  t411 = (v8709 - v8717)
  t412 = (v8738 * v8400)
  t413 = (v8757 - v8765)
  t414 = (v8788 + v8780)
  t415 = (v8800 * v8802)
  t416 = (v8804 * v8808)
  t417 = (v8825 * v8802)
  t418 = (v8844 * v8802)
  t419 = (v8846 + v8821)
  t420 = (v8858 + v8850)
  t421 = (v8802 * v8842)
  t422 = (v8821 - v8868)
  t423 = (v8887 + v8883)
  t424 = (v8903 + v7297)
  t425 = (v8905 * v8798)
  t426 = (v8919 - v8915)
  t427 = (v8929 + v8921)
  t428 = (v8895 * v8400)
  t429 = (v8931 * v8400)
  t430 = (v8971 * v8913)
  t431 = (v8977 + v8973)
  t432 = (v8973 - v8987)
  t433 = (v9010 + v9002)
  t434 = (v9012 * v8400)
  t435 = (v8939 | v8367)
  t436 = (v9042 * v8913)
  t437 = (v9165 | v7440)
  t438 = (v9174 | v9167)
  t439 = (v9176 | v4616)
  t440 = (v9226 | v4598)
  t441 = (v8790 * v9240)
  t442 = (v9124 * v9240)
  t443 = (v9261 + v8850)
  t444 = (v9263 - v9271)
  t445 = (v9273 - v8941)
  t446 = (v9281 * v9240)
  t447 = zext<?>(v9323)
  t448 = zext<?>(v9339)
  t449 = zext<?>(v9348)
  t450 = zext<?>(v9377)
  t451 = zext<?>(v9385)
  t452 = zext<?>(v9393)
  t453 = (v9401 * v9394)
  t454 = (v9403 + v8850)
  t455 = (v9359 + v8850)
  t456 = (v9407 - v9271)
  t457 = (v9425 - v9433)
  t458 = (v9435 - v9443)
  t459 = (v9415 - v9423)
  t460 = (v9459 - v9433)
  t461 = (v9467 - v9443)
  t462 = (v9491 + v9483)
  t463 = (v9512 + v8915)
  t464 = (v9533 - v9514)
  t465 = (v9547 - v9514)
  t466 = (v9565 + v9557)
  t467 = (v9002 - v9020)
  t468 = (v9585 + v9577)
  t469 = (v9577 - v9595)
  t470 = (v9607 + v9599)
  t471 = (v9609 * v4227)
  t472 = (v9599 - v9617)
  t473 = (v9629 + v9621)
  t474 = (v9662 + v9654)
  t475 = -(v9257)
  t476 = (v4833 + v8717)
  t477 = (v9772 + v9774)
  t478 = (v9784 - v9774)
  t479 = (v9776 + v9794)
  t480 = (v9786 - v9794)
  t481 = (v9928 * v9183)
  t482 = (v9934 + v9930)
  t483 = (v9936 * v4776)
  t484 = (v9959 - v9961)
  t485 = (v9722 * v9963)
  t486 = (v9971 + v9961)
  t487 = (v9994 * v9996)
  t488 = (v9998 + v8827)
  t489 = (v10010 + v10002)
  t490 = (v10012 + v8941)
  t491 = (v10020 + v9289)
  t492 = (v10063 + v4724)
  t493 = (v10083 + v10081)
  t494 = (v9044 + v4763)
  t495 = (v10112 + v8987)
  t496 = (v10120 + v9020)
  t497 = (v10128 + v9595)
  t498 = (v10136 + v9617)
  t499 = (v10168 + v10160)
  t500 = (v10170 + v8310)
  t501 = extract<63:56>(v2048)
  t502 = extract<55:48>(v2048)
  t503 = extract<47:40>(v2048)
  t504 = extract<39:32>(v2048)
  t505 = extract<31:24>(v2048)
  t506 = extract<23:16>(v2048)
  t507 = extract<15:8>(v2048)
  t508 = extract<63:56>(v2050)
  t509 = extract<55:48>(v2050)
  t510 = extract<47:40>(v2050)
  t511 = extract<39:32>(v2050)
  t512 = extract<31:24>(v2050)
  t513 = extract<23:16>(v2050)
  t514 = extract<15:8>(v2050)
  t515 = extract<63:56>(v2054)
  t516 = extract<55:48>(v2054)
  t517 = extract<47:40>(v2054)
  t518 = extract<39:32>(v2054)
  t519 = extract<31:24>(v2054)
  t520 = extract<23:16>(v2054)
  t521 = extract<15:8>(v2054)
  t522 = extract<63:56>(v2058)
  t523 = extract<55:48>(v2058)
  t524 = extract<47:40>(v2058)
  t525 = extract<39:32>(v2058)
  t526 = extract<31:24>(v2058)
  t527 = extract<23:16>(v2058)
  t528 = extract<15:8>(v2058)
  t529 = extract<63:56>(v2056)
  t530 = extract<55:48>(v2056)
  t531 = extract<47:40>(v2056)
  t532 = extract<39:32>(v2056)
  t533 = extract<31:24>(v2056)
  t534 = extract<23:16>(v2056)
  t535 = extract<15:8>(v2056)
  t536 = extract<63:56>(v2051)
  t537 = extract<55:48>(v2051)
  t538 = extract<47:40>(v2051)
  t539 = extract<39:32>(v2051)
  t540 = extract<31:24>(v2051)
  t541 = extract<23:16>(v2051)
  t542 = extract<15:8>(v2051)
  t543 = extract<63:56>(v2053)
  t544 = extract<55:48>(v2053)
  t545 = extract<47:40>(v2053)
  t546 = extract<39:32>(v2053)
  t547 = extract<31:24>(v2053)
  t548 = extract<23:16>(v2053)
  t549 = extract<15:8>(v2053)
  t550 = extract<63:56>(v2055)
  t551 = extract<55:48>(v2055)
  t552 = extract<47:40>(v2055)
  t553 = extract<39:32>(v2055)
  t554 = extract<31:24>(v2055)
  t555 = extract<23:16>(v2055)
  t556 = extract<15:8>(v2055)
  t557 = extract<63:56>(v2057)
  t558 = extract<55:48>(v2057)
  t559 = extract<47:40>(v2057)
  t560 = extract<39:32>(v2057)
  t561 = extract<31:24>(v2057)
  t562 = extract<23:16>(v2057)
  t563 = extract<15:8>(v2057)
  t564 = extract<63:56>(v2403)
  t565 = extract<55:48>(v2403)
  t566 = extract<47:40>(v2403)
  t567 = extract<39:32>(v2403)
  t568 = extract<31:24>(v2403)
  t569 = extract<23:16>(v2403)
  t570 = extract<15:8>(v2403)
  t571 = extract<63:56>(v2059)
  t572 = extract<55:48>(v2059)
  t573 = extract<47:40>(v2059)
  t574 = extract<39:32>(v2059)
  t575 = extract<31:24>(v2059)
  t576 = extract<23:16>(v2059)
  t577 = extract<15:8>(v2059)
  t578 = extract<63:56>(v2049)
  t579 = extract<55:48>(v2049)
  t580 = extract<47:40>(v2049)
  t581 = extract<39:32>(v2049)
  t582 = extract<31:24>(v2049)
  t583 = extract<23:16>(v2049)
  t584 = extract<15:8>(v2049)
  t585 = extract<63:56>(v2792)
  t586 = extract<55:48>(v2792)
  t587 = extract<47:40>(v2792)
  t588 = extract<39:32>(v2792)
  t589 = extract<31:24>(v2792)
  t590 = extract<23:16>(v2792)
  t591 = extract<15:8>(v2792)
  t592 = extract<31:0>(v3042)
  t593 = extract<31:0>(v3106)
  t594 = (v3156 - v3163)
  t595 = extract<63:56>(v3027)
  t596 = extract<55:48>(v3027)
  t597 = extract<47:40>(v3027)
  t598 = extract<39:32>(v3027)
  t599 = extract<31:24>(v3027)
  t600 = extract<23:16>(v3027)
  t601 = extract<15:8>(v3027)
  t602 = extract<31:0>(v3210)
  t603 = extract<63:56>(v3152)
  t604 = extract<55:48>(v3152)
  t605 = extract<47:40>(v3152)
  t606 = extract<39:32>(v3152)
  t607 = extract<31:24>(v3152)
  t608 = extract<23:16>(v3152)
  t609 = extract<15:8>(v3152)
  t610 = (v3249 - v3267)
  t611 = extract<31:0>(v3305)
  t612 = (extract<31:0>(v3286) & extract<31:0>(v3180))
  t613 = extract<63:56>(v3334)
  t614 = extract<55:48>(v3334)
  t615 = extract<47:40>(v3334)
  t616 = extract<39:32>(v3334)
  t617 = extract<31:24>(v3333)
  t618 = extract<23:16>(v3333)
  t619 = extract<15:8>(v3333)
  t620 = (v3363 - v3370)
  t621 = extract<31:0>(v3387)
  t622 = extract<31:0>(v3417)
  t623 = extract<31:0>(v3494)
  t624 = extract<63:56>(v3479)
  t625 = extract<55:48>(v3479)
  t626 = extract<47:40>(v3479)
  t627 = extract<39:32>(v3479)
  t628 = extract<31:24>(v3479)
  t629 = extract<23:16>(v3479)
  t630 = extract<15:8>(v3479)
  t631 = extract<31:0>(v3581)
  t632 = extract<63:56>(v3540)
  t633 = extract<55:48>(v3540)
  t634 = extract<47:40>(v3540)
  t635 = extract<39:32>(v3540)
  t636 = extract<31:24>(v3540)
  t637 = extract<23:16>(v3540)
  t638 = extract<15:8>(v3540)
  t639 = extract<31:0>(v3708)
  t640 = (v3756 - v3763)
  t641 = (0x1 & ((v3687 == 1) ? 0x1 : 0x0))
  t642 = zext<?>(v3777)
  t643 = (extract<31:0>(v3775) & v3778)
  t644 = extract<63:56>(v3782)
  t645 = extract<55:48>(v3782)
  t646 = extract<47:40>(v3782)
  t647 = extract<39:32>(v3782)
  t648 = extract<31:24>(v3781)
  t649 = extract<23:16>(v3781)
  t650 = extract<15:8>(v3781)
  t651 = extract<31:0>(v3821)
  t652 = extract<31:0>(v3894)
  t653 = extract<63:56>(v3802)
  t654 = extract<55:48>(v3802)
  t655 = extract<47:40>(v3802)
  t656 = extract<39:32>(v3802)
  t657 = extract<31:24>(v3802)
  t658 = extract<23:16>(v3802)
  t659 = extract<15:8>(v3802)
  t660 = extract<31:0>(v3979)
  t661 = extract<63:56>(v3929)
  t662 = extract<55:48>(v3929)
  t663 = extract<47:40>(v3929)
  t664 = extract<39:32>(v3929)
  t665 = extract<31:24>(v3929)
  t666 = extract<23:16>(v3929)
  t667 = extract<15:8>(v3929)
  t668 = extract<31:0>(v4097)
  t669 = (v4143 - v4150)
  t670 = extract<31:0>(v4192)
  t671 = (((v4076 == 1) ? 0x1 : 0x0) & 0x1)
  t672 = zext<?>(v4222)
  t673 = (extract<31:0>(v4169) & v4223)
  t674 = extract<63:56>(v4227)
  t675 = extract<55:48>(v4227)
  t676 = extract<47:40>(v4227)
  t677 = extract<39:32>(v4227)
  t678 = extract<31:24>(v4226)
  t679 = extract<23:16>(v4226)
  t680 = extract<15:8>(v4226)
  t681 = extract<31:0>(v4273)
  t682 = extract<63:56>(v4177)
  t683 = extract<55:48>(v4177)
  t684 = extract<47:40>(v4177)
  t685 = extract<39:32>(v4177)
  t686 = extract<31:24>(v4177)
  t687 = extract<23:16>(v4177)
  t688 = extract<15:8>(v4177)
  t689 = extract<31:0>(v4358)
  t690 = extract<31:0>(v4441)
  t691 = extract<63:56>(v4598)
  t692 = extract<55:48>(v4598)
  t693 = extract<47:40>(v4598)
  t694 = extract<39:32>(v4598)
  t695 = extract<31:24>(v4598)
  t696 = extract<23:16>(v4598)
  t697 = extract<15:8>(v4598)
  t698 = extract<63:56>(v4616)
  t699 = extract<55:48>(v4616)
  t700 = extract<47:40>(v4616)
  t701 = extract<39:32>(v4616)
  t702 = extract<31:24>(v4616)
  t703 = extract<23:16>(v4616)
  t704 = extract<15:8>(v4616)
  t705 = extract<63:56>(v4705)
  t706 = extract<55:48>(v4705)
  t707 = extract<47:40>(v4705)
  t708 = extract<39:32>(v4705)
  t709 = extract<31:24>(v4705)
  t710 = extract<23:16>(v4705)
  t711 = extract<15:8>(v4705)
  t712 = extract<63:56>(v4737)
  t713 = extract<55:48>(v4737)
  t714 = extract<47:40>(v4737)
  t715 = extract<39:32>(v4737)
  t716 = extract<31:24>(v4737)
  t717 = extract<23:16>(v4737)
  t718 = extract<15:8>(v4737)
  t719 = extract<63:56>(v4776)
  t720 = extract<55:48>(v4776)
  t721 = extract<47:40>(v4776)
  t722 = extract<39:32>(v4776)
  t723 = extract<31:24>(v4776)
  t724 = extract<23:16>(v4776)
  t725 = extract<15:8>(v4776)
  t726 = extract<63:56>(v4789)
  t727 = extract<55:48>(v4789)
  t728 = extract<47:40>(v4789)
  t729 = extract<39:32>(v4789)
  t730 = extract<31:24>(v4789)
  t731 = extract<23:16>(v4789)
  t732 = extract<15:8>(v4789)
  t733 = extract<31:0>(v4720)
  t734 = extract<63:56>(v4857)
  t735 = extract<55:48>(v4857)
  t736 = extract<47:40>(v4857)
  t737 = extract<39:32>(v4857)
  t738 = extract<31:24>(v4857)
  t739 = extract<23:16>(v4857)
  t740 = extract<15:8>(v4857)
  t741 = extract<63:56>(v4872)
  t742 = extract<55:48>(v4872)
  t743 = extract<47:40>(v4872)
  t744 = extract<39:32>(v4872)
  t745 = extract<31:24>(v4872)
  t746 = extract<23:16>(v4872)
  t747 = extract<15:8>(v4872)
  t748 = (v4830 & 0x3fff)
  t749 = extract<31:0>(v4833)
  t750 = extract<63:56>(v4833)
  t751 = extract<55:48>(v4833)
  t752 = extract<47:40>(v4833)
  t753 = extract<39:32>(v4833)
  t754 = extract<31:24>(v4833)
  t755 = extract<23:16>(v4833)
  t756 = extract<15:8>(v4833)
  t757 = (v4936 >> 0xe)
  t758 = -(extract<15:0>(v4902))
  t759 = (v4950 + extract<31:0>(v4990))
  t760 = (v5009 & 0x3fff)
  t761 = (0x3fff & v5009)
  t762 = (v5009 << 0xe)
  t763 = (v5052 | v4910)
  t764 = (v5075 >> 0x1c)
  t765 = -(extract<15:0>(v5020))
  t766 = (v5103 & 0x3fff)
  t767 = (extract<7:0>(v5078) + (((((~(v4984) & ~(v4988)) == 1) ? 0x1 : 0x0) & ((v5117 == 1) ? 0x1 : 0x0)) | (((~(v5095) & ~(v5099)) == 1) ? 0x1 : 0x0)))
  t768 = zext<?>(v5216)
  t769 = (v5217 << 0x1c)
  t770 = (v5060 & 0xfffffff)
  t771 = (v5228 | v5220)
  t772 = extract<31:24>(v5236)
  t773 = extract<23:16>(v5236)
  t774 = extract<15:8>(v5236)
  t775 = (v5492 - v5481)
  t776 = ((extract<31:0>(v5499) + extract<31:0>(v5508)) + zext<?>(v5517))
  t777 = (v5695 - v5680)
  t778 = ((extract<31:0>(v5702) + extract<31:0>(v5508)) + zext<?>(v5711))
  t779 = (extract<31:0>(v4789) * 0x89304ac3)
  t780 = (v5236 & v5751)
  t781 = extract<31:0>((v5661 + v5752))
  t782 = extract<63:56>(v5752)
  t783 = extract<55:48>(v5752)
  t784 = extract<47:40>(v5752)
  t785 = extract<39:32>(v5752)
  t786 = extract<31:24>(v5751)
  t787 = extract<23:16>(v5751)
  t788 = extract<15:8>(v5751)
  t789 = (v5766 - v5758)
  t790 = (v5784 - v5758)
  t791 = (v5236 & 0x1fffff)
  t792 = (v5766 & 0x1fffff)
  t793 = (v5236 >> 0x15)
  t794 = (v5751 >> 0x15)
  t795 = (v5758 >> 0x14)
  t796 = (v5793 & 0x1fffff)
  t797 = (v5818 - v5852)
  t798 = (v5818 - v5810)
  t799 = (extract<31:0>(v5884) - extract<31:0>(v5868))
  t800 = (v5892 << 0x15)
  t801 = (v5901 | v5852)
  t802 = extract<31:24>(v5909)
  t803 = extract<23:16>(v5909)
  t804 = extract<15:8>(v5909)
  t805 = (v3333 & extract<31:0>(v3387))
  t806 = extract<31:0>(v7125)
  t807 = extract<31:0>(v7198)
  t808 = extract<31:0>(v7247)
  t809 = extract<63:56>(v7297)
  t810 = extract<55:48>(v7297)
  t811 = extract<47:40>(v7297)
  t812 = extract<39:32>(v7297)
  t813 = extract<31:24>(v7297)
  t814 = extract<23:16>(v7297)
  t815 = extract<15:8>(v7297)
  t816 = extract<31:0>(v7378)
  t817 = extract<31:0>(v7486)
  t818 = (v7540 - v7547)
  t819 = (extract<31:0>(v7579) & extract<31:0>(v7467))
  t820 = extract<31:0>(v7606)
  t821 = extract<63:56>(v7645)
  t822 = extract<55:48>(v7645)
  t823 = extract<47:40>(v7645)
  t824 = extract<39:32>(v7645)
  t825 = extract<31:24>(v7645)
  t826 = extract<23:16>(v7645)
  t827 = extract<15:8>(v7645)
  t828 = extract<63:56>(v7582)
  t829 = extract<55:48>(v7582)
  t830 = extract<47:40>(v7582)
  t831 = extract<39:32>(v7582)
  t832 = extract<31:24>(v7581)
  t833 = extract<23:16>(v7581)
  t834 = extract<15:8>(v7581)
  t835 = extract<63:56>(v7750)
  t836 = extract<55:48>(v7750)
  t837 = extract<47:40>(v7750)
  t838 = extract<39:32>(v7750)
  t839 = extract<31:24>(v7750)
  t840 = extract<23:16>(v7750)
  t841 = extract<15:8>(v7750)
  t842 = extract<31:0>(v7784)
  t843 = extract<31:0>(v7889)
  t844 = extract<63:56>(v7928)
  t845 = extract<55:48>(v7928)
  t846 = extract<47:40>(v7928)
  t847 = extract<39:32>(v7928)
  t848 = extract<31:24>(v7928)
  t849 = extract<23:16>(v7928)
  t850 = extract<15:8>(v7928)
  t851 = extract<63:56>(v8168)
  t852 = extract<55:48>(v8168)
  t853 = extract<47:40>(v8168)
  t854 = extract<39:32>(v8168)
  t855 = extract<31:24>(v8168)
  t856 = extract<23:16>(v8168)
  t857 = extract<15:8>(v8168)
  t858 = extract<63:56>(v8310)
  t859 = extract<55:48>(v8310)
  t860 = extract<47:40>(v8310)
  t861 = extract<39:32>(v8310)
  t862 = extract<31:24>(v8310)
  t863 = extract<23:16>(v8310)
  t864 = extract<15:8>(v8310)
  t865 = extract<63:56>(v8298)
  t866 = extract<55:48>(v8298)
  t867 = extract<47:40>(v8298)
  t868 = extract<39:32>(v8298)
  t869 = extract<31:24>(v8298)
  t870 = extract<23:16>(v8298)
  t871 = extract<15:8>(v8298)
  t872 = extract<31:0>(v4177)
  t873 = extract<63:56>(v8511)
  t874 = extract<55:48>(v8511)
  t875 = extract<47:40>(v8511)
  t876 = extract<39:32>(v8511)
  t877 = extract<31:24>(v8511)
  t878 = extract<23:16>(v8511)
  t879 = extract<15:8>(v8511)
  t880 = extract<63:56>(v8530)
  t881 = extract<55:48>(v8530)
  t882 = extract<47:40>(v8530)
  t883 = extract<39:32>(v8530)
  t884 = extract<31:24>(v8530)
  t885 = extract<23:16>(v8530)
  t886 = extract<15:8>(v8530)
  t887 = extract<31:0>(v8603)
  t888 = (v8610 | extract<31:0>(v8596))
  t889 = (v8589 - v8582)
  t890 = ((extract<31:0>(v8603) + extract<31:0>(v8596)) + zext<?>(v8623))
  t891 = (v8589 - v8638)
  t892 = (v8629 - (v8613 + zext<?>(v8647)))
  t893 = extract<63:56>((v4833 + v8717))
  t894 = extract<55:48>((v4833 + v8717))
  t895 = extract<47:40>((v4833 + v8717))
  t896 = extract<39:32>((v4833 + v8717))
  t897 = extract<31:24>((v4833 + v8717))
  t898 = extract<23:16>((v4833 + v8717))
  t899 = extract<15:8>((v4833 + v8717))
  t900 = extract<63:56>(v8738)
  t901 = extract<55:48>(v8738)
  t902 = extract<47:40>(v8738)
  t903 = extract<39:32>(v8738)
  t904 = extract<31:24>(v8738)
  t905 = extract<23:16>(v8738)
  t906 = extract<15:8>(v8738)
  t907 = extract<63:56>(v8765)
  t908 = extract<55:48>(v8765)
  t909 = extract<47:40>(v8765)
  t910 = extract<39:32>(v8765)
  t911 = extract<31:24>(v8765)
  t912 = extract<23:16>(v8765)
  t913 = extract<15:8>(v8765)
  t914 = extract<63:56>(v8804)
  t915 = extract<55:48>(v8804)
  t916 = extract<47:40>(v8804)
  t917 = extract<39:32>(v8804)
  t918 = extract<31:24>(v8804)
  t919 = extract<23:16>(v8804)
  t920 = extract<15:8>(v8804)
  t921 = extract<63:56>(v8827)
  t922 = extract<55:48>(v8827)
  t923 = extract<47:40>(v8827)
  t924 = extract<39:32>(v8827)
  t925 = extract<31:24>(v8827)
  t926 = extract<23:16>(v8827)
  t927 = extract<15:8>(v8827)
  t928 = extract<63:56>(v8868)
  t929 = extract<55:48>(v8868)
  t930 = extract<47:40>(v8868)
  t931 = extract<39:32>(v8868)
  t932 = extract<31:24>(v8868)
  t933 = extract<23:16>(v8868)
  t934 = extract<15:8>(v8868)
  t935 = extract<63:56>(v8941)
  t936 = extract<55:48>(v8941)
  t937 = extract<47:40>(v8941)
  t938 = extract<39:32>(v8941)
  t939 = extract<31:24>(v8941)
  t940 = extract<23:16>(v8941)
  t941 = extract<15:8>(v8941)
  t942 = extract<63:56>(v8956)
  t943 = extract<55:48>(v8956)
  t944 = extract<47:40>(v8956)
  t945 = extract<39:32>(v8956)
  t946 = extract<31:24>(v8956)
  t947 = extract<23:16>(v8956)
  t948 = extract<15:8>(v8956)
  t949 = extract<63:56>(v8987)
  t950 = extract<55:48>(v8987)
  t951 = extract<47:40>(v8987)
  t952 = extract<39:32>(v8987)
  t953 = extract<31:24>(v8987)
  t954 = extract<23:16>(v8987)
  t955 = extract<15:8>(v8987)
  t956 = extract<63:56>(v9020)
  t957 = extract<55:48>(v9020)
  t958 = extract<47:40>(v9020)
  t959 = extract<39:32>(v9020)
  t960 = extract<31:24>(v9020)
  t961 = extract<23:16>(v9020)
  t962 = extract<15:8>(v9020)
  t963 = extract<63:56>(v9183)
  t964 = extract<55:48>(v9183)
  t965 = extract<47:40>(v9183)
  t966 = extract<39:32>(v9183)
  t967 = extract<31:24>(v9183)
  t968 = extract<23:16>(v9183)
  t969 = extract<15:8>(v9183)
  t970 = extract<63:56>(v9242)
  t971 = extract<55:48>(v9242)
  t972 = extract<47:40>(v9242)
  t973 = extract<39:32>(v9242)
  t974 = extract<31:24>(v9242)
  t975 = extract<23:16>(v9242)
  t976 = extract<15:8>(v9242)
  t977 = extract<63:56>(v9289)
  t978 = extract<55:48>(v9289)
  t979 = extract<47:40>(v9289)
  t980 = extract<39:32>(v9289)
  t981 = extract<31:24>(v9289)
  t982 = extract<23:16>(v9289)
  t983 = extract<15:8>(v9289)
  t984 = (0x429edd97 * v5751)
  t985 = (0xe68575c3 + v9323)
  t986 = (v9339 + 0x19924b1c)
  t987 = (v9348 << 0x1f)
  t988 = (v9348 >> 0x1f)
  t989 = (v9377 | v9385)
  t990 = extract<63:56>(v9493)
  t991 = extract<55:48>(v9493)
  t992 = extract<47:40>(v9493)
  t993 = extract<39:32>(v9493)
  t994 = extract<31:24>(v9493)
  t995 = extract<23:16>(v9493)
  t996 = extract<15:8>(v9493)
  t997 = extract<63:56>(v9514)
  t998 = extract<55:48>(v9514)
  t999 = extract<47:40>(v9514)
  t1000 = extract<39:32>(v9514)
  t1001 = extract<31:24>(v9514)
  t1002 = extract<23:16>(v9514)
  t1003 = extract<15:8>(v9514)
  t1004 = extract<63:56>(v9824)
  t1005 = extract<55:48>(v9824)
  t1006 = extract<47:40>(v9824)
  t1007 = extract<39:32>(v9824)
  t1008 = extract<31:24>(v9824)
  t1009 = extract<23:16>(v9824)
  t1010 = extract<15:8>(v9824)
  t1011 = extract<63:56>(v9883)
  t1012 = extract<55:48>(v9883)
  t1013 = extract<47:40>(v9883)
  t1014 = extract<39:32>(v9883)
  t1015 = extract<31:24>(v9883)
  t1016 = extract<23:16>(v9883)
  t1017 = extract<15:8>(v9883)
  t1018 = extract<63:56>(v9944)
  t1019 = extract<55:48>(v9944)
  t1020 = extract<47:40>(v9944)
  t1021 = extract<39:32>(v9944)
  t1022 = extract<31:24>(v9944)
  t1023 = extract<23:16>(v9944)
  t1024 = extract<15:8>(v9944)
  t1025 = extract<63:56>(v9975)
  t1026 = extract<55:48>(v9975)
  t1027 = extract<47:40>(v9975)
  t1028 = extract<39:32>(v9975)
  t1029 = extract<31:24>(v9975)
  t1030 = extract<23:16>(v9975)
  t1031 = extract<15:8>(v9975)
  t1032 = extract<63:56>(v10044)
  t1033 = extract<55:48>(v10044)
  t1034 = extract<47:40>(v10044)
  t1035 = extract<39:32>(v10044)
  t1036 = extract<31:24>(v10044)
  t1037 = extract<23:16>(v10044)
  t1038 = extract<15:8>(v10044)
  t1039 = extract<63:56>(v10093)
  t1040 = extract<55:48>(v10093)
  t1041 = extract<47:40>(v10093)
  t1042 = extract<39:32>(v10093)
  t1043 = extract<31:24>(v10093)
  t1044 = extract<23:16>(v10093)
  t1045 = extract<15:8>(v10093)
  t1046 = extract<7:0>(v10246)
  t1047 = (0x2 * extract<7:0>(v10246))
  t1048 = (0x3 * extract<7:0>(v10246))
  t1049 = (0x4 * extract<7:0>(v10246))
  t1050 = (0x5 * extract<7:0>(v10246))
  t1051 = (0x6 * extract<7:0>(v10246))
  t1052 = (0x7 * extract<7:0>(v10246))
  t1053 = (0x8 * extract<7:0>(v10246))
  t1054 = (0x9 * extract<7:0>(v10246))
  t1055 = (0xa * extract<7:0>(v10246))
  t1056 = (0xb * extract<7:0>(v10246))
  t1057 = (0xc * extract<7:0>(v10246))
  t1058 = (0xd * extract<7:0>(v10246))
  t1059 = (0xe * extract<7:0>(v10246))
  t1060 = (0xf * extract<7:0>(v10246))
  t1061 = (0x10 * extract<7:0>(v10246))
  t1062 = (0x11 * extract<7:0>(v10246))
  t1063 = (0x12 * extract<7:0>(v10246))
  t1064 = (0x13 * extract<7:0>(v10246))
  t1065 = (0x14 * extract<7:0>(v10246))
  t1066 = (0x15 * extract<7:0>(v10246))
  t1067 = (0x16 * extract<7:0>(v10246))
  t1068 = (0x17 * extract<7:0>(v10246))
  t1069 = (0x18 * extract<7:0>(v10246))
  t1070 = (0x19 * extract<7:0>(v10246))
  t1071 = (0x1a * extract<7:0>(v10246))
  t1072 = (0x1b * extract<7:0>(v10246))
  t1073 = (0x1c * extract<7:0>(v10246))
  t1074 = (0x1d * extract<7:0>(v10246))
  t1075 = (0x1e * extract<7:0>(v10246))
  t1076 = (0x1f * extract<7:0>(v10246))
  t1077 = (0x20 * extract<7:0>(v10246))
  t1078 = (0x21 * extract<7:0>(v10246))
  t1079 = (0x22 * extract<7:0>(v10246))
  t1080 = (0x23 * extract<7:0>(v10246))
  t1081 = (0x24 * extract<7:0>(v10246))
  t1082 = (0x25 * extract<7:0>(v10246))
  t1083 = (0x26 * extract<7:0>(v10246))
  t1084 = (0x27 * extract<7:0>(v10246))
  t1085 = (0x28 * extract<7:0>(v10246))
  t1086 = (0x29 * extract<7:0>(v10246))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14014090e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140984f22: mov rbp, rsp
    rbp = v2770;

    // 0x140984f2c: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140984f35: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140984f44: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140984f6c: or rdi, rax
    rdi = v2831;

    // 0x140984fa5: imul rax, rcx
    rax = v2930;

    // 0x140984fad: mov r11, rcx
    r11 = v2926;

    // 0x140984fd5: mov rdi, rsi
    rdi = v2818;

    // 0x140984fe9: imul rcx, rdx
    rcx = t1;

    // 0x140984ff7: mov rsi, rcx
    rsi = v3019;

    // 0x140984ffa: mov r10, rcx
    r10 = v3019;

    // 0x140984ffd: xor rsi, rax
    rsi = t2;

    // 0x140985000: imul rsi, rax
    rsi = t3;

    // 0x140985004: mov rdx, rsi
    rdx = v3036;

    // 0x140985007: shr rdx, 0x3c
    rdx = t4;

    // 0x14098500e: mov rbx, rdi
    rbx = v3002;

    // 0x140985019: mov rdi, rsi
    rdi = v3036;

    // 0x14098501f: shr rdi, cl
    rdi = t5;

    // 0x140985022: mov ecx, edx
    rcx = t6;

    // 0x140985024: shr rdi, cl
    rdi = t7;

    // 0x140985031: mov r9, r10
    r9 = v3027;

    // 0x140985034: xor r9, r8
    r9 = t8;

    // 0x140985037: imul r9, r8
    r9 = t9;

    // 0x14098503b: mov rdx, r9
    rdx = v3100;

    // 0x14098503e: shr rdx, 0x3c
    rdx = t10;

    // 0x140985042: mov r15, r9
    r15 = v3100;

    // 0x140985048: shr r15, cl
    r15 = t11;

    // 0x14098504b: mov ecx, edx
    rcx = t12;

    // 0x14098504d: shr r15, cl
    r15 = t13;

    // 0x140985050: xor rdi, rsi
    rdi = t14;

    // 0x140985053: imul rdi, rax
    rdi = t15;

    // 0x140985057: xor r15, r9
    r15 = t16;

    // 0x14098505a: imul r15, r8
    r15 = t17;

    // 0x14098505e: xor rdi, r15
    rdi = t18;

    // 0x140985070: sete sil
    rsi = t19;

    // 0x140985085: mov rdi, r10
    rdi = v3027;

    // 0x140985088: xor rdi, rax
    rdi = t20;

    // 0x14098508b: imul rdi, rax
    rdi = t21;

    // 0x14098508f: mov rdx, rdi
    rdx = v3204;

    // 0x140985092: shr rdx, 0x3c
    rdx = t22;

    // 0x140985096: mov r8, rdi
    r8 = v3204;

    // 0x14098509c: shr r8, cl
    r8 = t23;

    // 0x14098509f: mov ecx, edx
    rcx = t24;

    // 0x1409850a1: shr r8, cl
    r8 = t25;

    // 0x1409850a4: xor r8, rdi
    r8 = t26;

    // 0x1409850a7: imul r8, rax
    r8 = t27;

    // 0x1409850ab: xor r8, r15
    r8 = t28;

    // 0x1409850c4: sete cl
    rcx = t29;

    // 0x1409850c7: mov r9, rcx
    r9 = v3284;

    // 0x1409850d4: mov rdi, r10
    rdi = v3027;

    // 0x1409850d7: xor rdi, rax
    rdi = t30;

    // 0x1409850da: imul rdi, rax
    rdi = t31;

    // 0x1409850de: mov rdx, rdi
    rdx = v3299;

    // 0x1409850e1: shr rdx, 0x3c
    rdx = t32;

    // 0x1409850e5: mov r8, rdi
    r8 = v3299;

    // 0x1409850eb: shr r8, cl
    r8 = t33;

    // 0x1409850ee: mov ecx, edx
    rcx = t34;

    // 0x1409850f0: shr r8, cl
    r8 = t35;

    // 0x1409850f3: and r9d, esi
    r9 = t36;

    // 0x1409850fa: xor r8, rdi
    r8 = t37;

    // 0x1409850fd: imul r8, rax
    r8 = t38;

    // 0x140985101: xor r8, r15
    r8 = t39;

    // 0x140985113: sete cl
    rcx = t40;

    // 0x140985119: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140985128: mov rsi, rcx
    rsi = v3396;

    // 0x14098512b: mov rdi, rcx
    rdi = v3396;

    // 0x14098512e: xor rsi, rax
    rsi = t41;

    // 0x140985131: imul rsi, rax
    rsi = t42;

    // 0x140985135: mov rdx, rsi
    rdx = v3411;

    // 0x140985138: shr rdx, 0x3c
    rdx = t43;

    // 0x14098513c: mov r15, rbx
    r15 = v3051;

    // 0x140985145: mov r8, rsi
    r8 = v3411;

    // 0x14098514a: shr r8, cl
    r8 = t44;

    // 0x14098514d: mov ecx, edx
    rcx = t45;

    // 0x14098514f: shr r8, cl
    r8 = t46;

    // 0x140985152: xor r8, rsi
    r8 = t47;

    // 0x140985155: imul r8, rax
    r8 = t48;

    // 0x140985159: mov r9, r8
    r9 = v3469;

    // 0x140985166: mov rsi, rdi
    rsi = v3402;

    // 0x140985169: mov r8, rdi
    r8 = v3402;

    // 0x14098516c: xor rsi, rax
    rsi = t49;

    // 0x14098516f: imul rsi, rax
    rsi = t50;

    // 0x140985173: mov rdx, rsi
    rdx = v3488;

    // 0x140985176: shr rdx, 0x3c
    rdx = t51;

    // 0x14098517a: mov rdi, rsi
    rdi = v3488;

    // 0x14098517f: shr rdi, cl
    rdi = t52;

    // 0x140985182: mov ecx, edx
    rcx = t53;

    // 0x140985184: shr rdi, cl
    rdi = t54;

    // 0x140985187: xor rdi, rsi
    rdi = t55;

    // 0x14098518a: imul rdi, rax
    rdi = t56;

    // 0x14098518e: xor rdi, r9
    rdi = t57;

    // 0x140985191: mov r10, r9
    r10 = v3473;

    // 0x14098519e: xor rax, rdi
    rax = t58;

    // 0x1409851ab: mov rdi, r8
    rdi = v3479;

    // 0x1409851ae: mov r9, r8
    r9 = v3479;

    // 0x1409851b5: xor rdi, rsi
    rdi = t59;

    // 0x1409851b8: imul rdi, rsi
    rdi = t60;

    // 0x1409851bc: mov rdx, rdi
    rdx = v3575;

    // 0x1409851bf: shr rdx, 0x3c
    rdx = t61;

    // 0x1409851c3: mov r8, rdi
    r8 = v3575;

    // 0x1409851ce: shr r8, cl
    r8 = t62;

    // 0x1409851d1: mov ecx, edx
    rcx = t63;

    // 0x1409851d3: shr r8, cl
    r8 = t64;

    // 0x1409851d6: xor r8, rdi
    r8 = t65;

    // 0x1409851d9: imul r8, rsi
    r8 = t66;

    // 0x1409851dd: xor r8, r10
    r8 = t67;

    // 0x1409851f1: xor rcx, r8
    rcx = t68;

    // 0x140985205: or rcx, rax
    rcx = t69;

    // 0x140985208: sete al
    rax = t70;

    // 0x140985215: mov rdi, r9
    rdi = v3555;

    // 0x140985218: xor rdi, rsi
    rdi = t71;

    // 0x14098521b: imul rdi, rsi
    rdi = t72;

    // 0x14098521f: mov rdx, rdi
    rdx = v3702;

    // 0x140985222: shr rdx, 0x3c
    rdx = t73;

    // 0x140985226: mov r8, rdi
    r8 = v3702;

    // 0x14098522b: shr r8, cl
    r8 = t74;

    // 0x14098522e: mov ecx, edx
    rcx = t75;

    // 0x140985230: shr r8, cl
    r8 = t76;

    // 0x140985233: xor r8, rdi
    r8 = t77;

    // 0x140985236: imul r8, rsi
    r8 = t78;

    // 0x14098523d: and cl, al
    rcx = t79;

    // 0x14098523f: xor r8, r10
    r8 = t80;

    // 0x140985254: sete dl
    rdx = t81;

    // 0x140985257: movzx eax, cl
    rax = t82;

    // 0x14098525a: and edx, eax
    rdx = t83;

    // 0x14098525c: mov r13, rdx
    r13 = v3782;

    // 0x140985263: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x140985275: mov rdi, r11
    rdi = v3802;

    // 0x140985278: xor rdi, rdx
    rdi = t84;

    // 0x14098527b: imul rdi, rdx
    rdi = t85;

    // 0x14098527f: mov rsi, rdi
    rsi = v3815;

    // 0x140985282: shr rsi, 0x3c
    rsi = t86;

    // 0x140985291: mov rax, rdi
    rax = v3815;

    // 0x140985297: shr rax, cl
    rax = t87;

    // 0x14098529a: mov ecx, esi
    rcx = t88;

    // 0x14098529c: shr rax, cl
    rax = t89;

    // 0x14098529f: xor rax, rdi
    rax = t90;

    // 0x1409852a2: imul rax, rdx
    rax = t91;

    // 0x1409852b0: mov rdi, r11
    rdi = v3802;

    // 0x1409852b3: xor rdi, rdx
    rdi = t92;

    // 0x1409852b6: imul rdi, rdx
    rdi = t93;

    // 0x1409852ba: mov rsi, rdi
    rsi = v3888;

    // 0x1409852bd: shr rsi, 0x3c
    rsi = t94;

    // 0x1409852c1: mov rbx, rdi
    rbx = v3888;

    // 0x1409852c7: shr rbx, cl
    rbx = t95;

    // 0x1409852ca: mov ecx, esi
    rcx = t96;

    // 0x1409852cc: shr rbx, cl
    rbx = t97;

    // 0x1409852cf: xor rbx, rdi
    rbx = t98;

    // 0x1409852d2: imul rbx, rdx
    rbx = t99;

    // 0x1409852d6: xor rax, rbx
    rax = t100;

    // 0x1409852e3: xor rdx, rax
    rdx = t101;

    // 0x1409852f0: mov r9, r11
    r9 = v3802;

    // 0x1409852fa: mov rdi, r11
    rdi = v3802;

    // 0x1409852fd: xor rdi, rax
    rdi = t102;

    // 0x140985300: imul rdi, rax
    rdi = t103;

    // 0x140985304: mov rsi, rdi
    rsi = v3973;

    // 0x140985307: shr rsi, 0x3c
    rsi = t104;

    // 0x14098530b: mov r8, rdi
    r8 = v3973;

    // 0x140985318: shr r8, cl
    r8 = t105;

    // 0x14098531b: mov ecx, esi
    rcx = t106;

    // 0x14098531d: shr r8, cl
    r8 = t107;

    // 0x140985320: xor r8, rdi
    r8 = t108;

    // 0x140985323: imul r8, rax
    r8 = t109;

    // 0x14098532e: xor r8, rbx
    r8 = t110;

    // 0x14098533b: xor rax, r8
    rax = t111;

    // 0x140985345: mov r11, qword ptr [rbp - 0x10]
    r11 = v2972;

    // 0x14098534c: or rax, rdx
    rax = t112;

    // 0x14098534f: sete dl
    rdx = t113;

    // 0x14098535c: mov rdi, r9
    rdi = v3951;

    // 0x14098535f: xor rdi, rax
    rdi = t114;

    // 0x140985362: imul rdi, rax
    rdi = t115;

    // 0x140985366: mov rsi, rdi
    rsi = v4091;

    // 0x140985369: shr rsi, 0x3c
    rsi = t116;

    // 0x14098536d: mov r9, rdi
    r9 = v4091;

    // 0x140985373: shr r9, cl
    r9 = t117;

    // 0x140985376: mov ecx, esi
    rcx = t118;

    // 0x140985378: shr r9, cl
    r9 = t119;

    // 0x14098537b: xor r9, rdi
    r9 = t120;

    // 0x14098537e: imul r9, rax
    r9 = t121;

    // 0x140985382: and dl, r11b
    rdx = t122;

    // 0x140985385: xor r9, rbx
    r9 = t123;

    // 0x140985397: sete cl
    rcx = t124;

    // 0x14098539a: mov r11, rcx
    r11 = v4167;

    // 0x14098539d: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1409853af: mov r9, rax
    r9 = v4171;

    // 0x1409853b2: mov r10, rax
    r10 = v4171;

    // 0x1409853b5: xor r9, rdi
    r9 = t125;

    // 0x1409853b8: imul r9, rdi
    r9 = t126;

    // 0x1409853bc: mov rsi, r9
    rsi = v4186;

    // 0x1409853bf: shr rsi, 0x3c
    rsi = t127;

    // 0x1409853c3: mov rax, r9
    rax = v4186;

    // 0x1409853cc: shr rax, cl
    rax = t128;

    // 0x1409853cf: mov ecx, esi
    rcx = t129;

    // 0x1409853d1: shr rax, cl
    rax = t130;

    // 0x1409853d4: movzx ecx, dl
    rcx = t131;

    // 0x1409853d7: and r11d, ecx
    r11 = t132;

    // 0x1409853de: xor rax, r9
    rax = t133;

    // 0x1409853e1: imul rax, rdi
    rax = t134;

    // 0x1409853ef: mov r9, r10
    r9 = v4177;

    // 0x1409853f2: xor r9, rdi
    r9 = t135;

    // 0x1409853f5: imul r9, rdi
    r9 = t136;

    // 0x1409853f9: mov rsi, r9
    rsi = v4267;

    // 0x1409853fc: shr rsi, 0x3c
    rsi = t137;

    // 0x140985400: mov rdx, r9
    rdx = v4267;

    // 0x140985406: shr rdx, cl
    rdx = t138;

    // 0x140985409: mov ecx, esi
    rcx = t139;

    // 0x14098540b: shr rdx, cl
    rdx = t140;

    // 0x14098540e: xor rdx, r9
    rdx = t141;

    // 0x140985411: imul rdx, rdi
    rdx = t142;

    // 0x140985415: xor rax, rdx
    rax = t143;

    // 0x140985422: xor rdi, rax
    rdi = t144;

    // 0x14098542f: mov r9, r10
    r9 = v4177;

    // 0x140985432: mov r14, r10
    r14 = v4177;

    // 0x14098543c: xor r9, rax
    r9 = t145;

    // 0x14098543f: imul r9, rax
    r9 = t146;

    // 0x140985443: mov rsi, r9
    rsi = v4352;

    // 0x140985446: shr rsi, 0x3c
    rsi = t147;

    // 0x14098544a: mov r10, r9
    r10 = v4352;

    // 0x140985455: shr r10, cl
    r10 = t148;

    // 0x140985458: mov ecx, esi
    rcx = t149;

    // 0x14098545a: shr r10, cl
    r10 = t150;

    // 0x14098545d: xor r10, r9
    r10 = t151;

    // 0x140985460: imul r10, rax
    r10 = t152;

    // 0x140985464: xor r10, rdx
    r10 = t153;

    // 0x140985471: xor rax, r10
    rax = t154;

    // 0x140985474: or rax, rdi
    rax = t155;

    // 0x140985481: mov r9, r14
    r9 = v4332;

    // 0x140985484: xor r9, rdi
    r9 = t156;

    // 0x140985487: imul r9, rdi
    r9 = t157;

    // 0x14098548b: mov rsi, r9
    rsi = v4435;

    // 0x14098548e: shr rsi, 0x3c
    rsi = t158;

    // 0x140985492: mov r10, r9
    r10 = v4435;

    // 0x140985497: shr r10, cl
    r10 = t159;

    // 0x14098549a: mov ecx, esi
    rcx = t160;

    // 0x14098549c: shr r10, cl
    r10 = t161;

    // 0x14098549f: xor r10, r9
    r10 = t162;

    // 0x1409854a2: imul r10, rdi
    r10 = t163;

    // 0x1409854a6: xor r10, rdx
    r10 = t164;

    // 0x1409854b3: xor rcx, r10
    rcx = t165;

    // 0x1409854b6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3004;

    // 0x1409854bf: or rcx, rax
    rcx = t166;

    // 0x1409854c7: setne cl
    rcx = t167;

    // 0x1409854d4: mov rsi, rcx
    rsi = v4534;

    // 0x1409854f0: mov rdx, rax
    rdx = v4554;

    // 0x1409854f3: or rdx, rcx
    rdx = v4580;

    // 0x1409854fa: mov rax, r11
    rax = v4227;

    // 0x1409854fd: or rax, r13
    rax = t168;

    // 0x140985507: or rdx, rax
    rdx = t169;

    // 0x140985511: mov rax, rdx
    rax = v4616;

    // 0x140985514: or rax, rsi
    rax = v4634;

    // 0x140985521: imul rcx, rax
    rcx = t170;

    // 0x14098552f: add rdx, rcx
    rdx = t171;

    // 0x14098553c: imul rcx, rax
    rcx = t172;

    // 0x14098554a: add rax, rcx
    rax = t173;

    // 0x14098556d: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140985586: imul rcx, rax
    rcx = t174;

    // 0x14098558a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140985595: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1409855a1: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1409855ad: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1409855bc: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1409855cb: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1409855d7: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1409855df: mov r14, qword ptr [rbp - 0x40]
    r14 = v2861;

    // 0x1409855e3: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2938;

    // 0x1409855f6: lea r12d, [rdx + rcx]
    r12 = t175;

    // 0x1409855fa: mov r11, rcx
    r11 = v4720;

    // 0x1409855fd: mov eax, r12d
    rax = t175;

    // 0x140985600: sub r12d, esi
    r12 = t175;

    // 0x140985603: sub r12d, esi
    r12 = t175;

    // 0x140985610: mov rcx, rdi
    rcx = v4737;

    // 0x140985613: imul rcx, r9
    rcx = t176;

    // 0x14098561e: add r8, rcx
    r8 = t177;

    // 0x140985634: and eax, r9d
    rax = t178;

    // 0x140985637: and r12d, r9d
    r12 = t179;

    // 0x140985644: mov r13d, r11d
    r13 = t180;

    // 0x14098564e: shr r13d, 0xe
    r13 = t181;

    // 0x140985652: add edi, r13d
    rdi = t181;

    // 0x140985663: seta r8b
    r8 = t182;

    // 0x140985672: add edi, r8d
    rdi = t183;

    // 0x140985675: mov eax, edi
    rax = t183;

    // 0x140985677: and eax, r9d
    rax = t184;

    // 0x14098567a: sub edi, r15d
    rdi = t183;

    // 0x14098567d: sub edi, r10d
    rdi = t183;

    // 0x140985680: and r9d, edi
    r9 = t185;

    // 0x140985683: shl edi, 0xe
    rdi = t186;

    // 0x140985686: or edi, r12d
    rdi = t187;

    // 0x14098568c: mov r12d, r11d
    r12 = t188;

    // 0x14098568f: shr r12d, 0x1c
    r12 = t189;

    // 0x140985699: seta cl
    rcx = t190;

    // 0x14098569c: add r13d, r8d
    r13 = t191;

    // 0x1409856a6: sete r13b
    r13 = t192;

    // 0x1409856aa: and r8b, r13b
    r8 = t193;

    // 0x1409856ad: or r8b, cl
    r8 = t194;

    // 0x1409856b4: seta al
    rax = t195;

    // 0x1409856d0: add r12b, dl
    r12 = t196;

    // 0x1409856d3: add r12b, r8b
    r12 = t197;

    // 0x1409856d6: sub r12b, r10b
    r12 = t197;

    // 0x1409856d9: movzx eax, r12b
    rax = t198;

    // 0x1409856dd: shl eax, 0x1c
    rax = t199;

    // 0x1409856e0: and edi, 0xfffffff
    rdi = t200;

    // 0x1409856e6: or edi, eax
    rdi = t201;

    // 0x1409856f6: mov r11, qword ptr [rbp - 8]
    r11 = v3424;

    // 0x1409856fd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4750;

    // 0x14098570b: mov rcx, r13
    rcx = v5272;

    // 0x14098571e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2896;

    // 0x140985722: mov r12, qword ptr [rbp - 0x10]
    r12 = v2972;

    // 0x140985726: or rdx, r12
    rdx = v5296;

    // 0x140985729: imul rsi, rdx
    rsi = v5286;

    // 0x14098573a: mov rax, qword ptr [rax + rsi]
    rax = t202;

    // 0x140985752: mov rsi, r13
    rsi = v5272;

    // 0x140985755: mov r15, qword ptr [rbp - 0x100]
    r15 = v4763;

    // 0x14098575f: mov rcx, rsi
    rcx = v5345;

    // 0x140985772: imul r8, rdx
    r8 = v5365;

    // 0x1409857a2: mov r14, qword ptr [rbp - 0x18]
    r14 = v3004;

    // 0x1409857aa: add rax, r9
    rax = v5436;

    // 0x1409857b7: mov rcx, qword ptr [rcx + rax]
    rcx = t202;

    // 0x1409857c9: imul r8, qword ptr [rbp - 0x50]
    r8 = t203;

    // 0x1409857d8: and rax, r8
    rax = t204;

    // 0x1409857db: lea rbx, [rcx + r8]
    rbx = t205;

    // 0x1409857e9: and rbx, r9
    rbx = t206;

    // 0x1409857ec: shr rcx, 0x26
    rcx = t207;

    // 0x1409857f0: mov r10, r8
    r10 = v5475;

    // 0x1409857f3: shr r10, 0x26
    r10 = t208;

    // 0x1409857fa: adc ecx, r10d
    rcx = t209;

    // 0x1409857fd: shl rcx, 0x26
    rcx = t210;

    // 0x140985801: sub rbx, r13
    rbx = t211;

    // 0x140985804: add rbx, rcx
    rbx = t212;

    // 0x140985824: imul rcx, rdx
    rcx = v5574;

    // 0x140985855: add rax, rsi
    rax = v5637;

    // 0x14098585c: mov edx, dword ptr [rbx + r13]
    rdx = t201;

    // 0x14098586a: mov rcx, qword ptr [rcx + rax]
    rcx = t202;

    // 0x140985872: mov rax, rcx
    rax = v5665;

    // 0x140985875: and rax, r9
    rax = t213;

    // 0x140985878: add r8, rcx
    r8 = t214;

    // 0x14098587b: and r8, r9
    r8 = t215;

    // 0x14098587e: shr rcx, 0x26
    rcx = t216;

    // 0x140985885: adc ecx, r10d
    rcx = t217;

    // 0x140985888: shl rcx, 0x26
    rcx = t218;

    // 0x14098588c: sub r8, r13
    r8 = t219;

    // 0x14098588f: mov r10, r13
    r10 = v5272;

    // 0x140985892: add r8, rcx
    r8 = t220;

    // 0x140985895: imul esi, dword ptr [rbp - 0x48], 0x89304ac3
    rsi = t221;

    // 0x14098589c: mov ecx, edx
    rcx = t201;

    // 0x14098589e: and ecx, esi
    rcx = t222;

    // 0x1409858a0: lea eax, [rdx + rsi]
    rax = t223;

    // 0x1409858a3: mov r9, rsi
    r9 = v5752;

    // 0x1409858ad: mov esi, eax
    rsi = t223;

    // 0x1409858af: sub eax, ecx
    rax = t224;

    // 0x1409858b1: sub eax, ecx
    rax = t225;

    // 0x1409858bd: mov edi, edx
    rdi = t201;

    // 0x1409858bf: and edi, r13d
    rdi = t226;

    // 0x1409858c2: and esi, r13d
    rsi = t227;

    // 0x1409858c5: shr edx, 0x15
    rdx = t228;

    // 0x1409858c8: mov ebx, r9d
    rbx = t221;

    // 0x1409858cb: shr ebx, 0x15
    rbx = t229;

    // 0x1409858ce: shr ecx, 0x14
    rcx = t230;

    // 0x1409858d1: and eax, r13d
    rax = t231;

    // 0x1409858d6: adc cx, 0
    rcx = t232;

    // 0x1409858dc: adc bx, dx
    rbx = t233;

    // 0x1409858df: sub ebx, ecx
    rbx = t234;

    // 0x1409858e1: shl ebx, 0x15
    rbx = t235;

    // 0x1409858e4: or ebx, eax
    rbx = t236;

    // 0x1409858f1: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4750;

    // 0x1409858f5: mov rsi, rbx
    rsi = v5926;

    // 0x140985918: mov r9, qword ptr [rbp - 0x20]
    r9 = v3334;

    // 0x14098591c: and r9d, dword ptr [rbp - 0x30]
    r9 = t237;

    // 0x14098593d: mov r8, r10
    r8 = v5741;

    // 0x140985943: imul rcx, r9
    rcx = t238;

    // 0x140985947: add rcx, rdx
    rcx = t239;

    // 0x14098595f: mov rcx, rbx
    rcx = v5926;

    // 0x140985968: mov rdi, rcx
    rdi = v6050;

    // 0x140985978: imul rcx, qword ptr [rbp - 0x98]
    rcx = v6070;

    // 0x1409859a6: imul rdi, r12
    rdi = v6109;

    // 0x1409859c4: mov rcx, r11
    rcx = v5253;

    // 0x1409859d7: imul rsi, r9
    rsi = t240;

    // 0x1409859db: add rsi, rdx
    rsi = t241;

    // 0x1409859de: mov r8, rsi
    r8 = v6197;

    // 0x1409859e6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2805;

    // 0x1409859ed: mov rsi, rdx
    rsi = v6209;

    // 0x140985a01: mov rax, r11
    rax = v6234;

    // 0x140985a0f: mov r9, r12
    r9 = v6247;

    // 0x140985a21: add r9, rdi
    r9 = v6260;

    // 0x140985a24: mov rdi, r9
    rdi = v6275;

    // 0x140985a27: add r9, rax
    r9 = v6240;

    // 0x140985a7c: mov rcx, r10
    rcx = v6337;

    // 0x140985ac4: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2805;

    // 0x140985af7: mov rsi, r10
    rsi = v6337;

    // 0x140985b93: mov rbx, qword ptr [rbp - 8]
    rbx = v3424;

    // 0x140985beb: btr r14, 0x3f
    r14 = v6832;

    // 0x140985bf7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6310;

    // 0x140985c0f: mov rsi, rcx
    rsi = v7024;

    // 0x140985c16: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7044;

    // 0x140985c29: mov r11, qword ptr [rbp - 0x130]
    r11 = v3802;

    // 0x140985c30: imul rdx, r11
    rdx = t242;

    // 0x140985c34: add rdx, rax
    rdx = t243;

    // 0x140985c37: sub rdx, rcx
    rdx = t244;

    // 0x140985c4f: add r9, rdx
    r9 = v7090;

    // 0x140985c5c: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4833;

    // 0x140985c63: mov rax, r8
    rax = v7108;

    // 0x140985c66: xor rax, rbx
    rax = t245;

    // 0x140985c69: imul rax, rbx
    rax = t246;

    // 0x140985c6d: mov rdi, rax
    rdi = v7119;

    // 0x140985c70: shr rdi, 0x3c
    rdi = t247;

    // 0x140985c74: mov rcx, qword ptr [rbp - 8]
    rcx = v3424;

    // 0x140985c82: mov rdx, rax
    rdx = v7119;

    // 0x140985c87: shr rdx, cl
    rdx = t248;

    // 0x140985c8a: mov ecx, edi
    rcx = t249;

    // 0x140985c8c: shr rdx, cl
    rdx = t250;

    // 0x140985c8f: xor rdx, rax
    rdx = t251;

    // 0x140985c92: mov r12, rdx
    r12 = v7172;

    // 0x140985c9f: mov r10, r8
    r10 = v7108;

    // 0x140985ca2: xor r10, rdx
    r10 = t252;

    // 0x140985ca5: imul r10, rdx
    r10 = t253;

    // 0x140985ca9: mov rdi, r10
    rdi = v7192;

    // 0x140985cac: shr rdi, 0x3c
    rdi = t254;

    // 0x140985cb0: mov rax, r10
    rax = v7192;

    // 0x140985cb5: shr rax, cl
    rax = t255;

    // 0x140985cb8: mov ecx, edi
    rcx = t256;

    // 0x140985cba: shr rax, cl
    rax = t257;

    // 0x140985cbd: imul r12, rbx
    r12 = t258;

    // 0x140985ccb: mov r14, r8
    r14 = v7108;

    // 0x140985cce: xor r14, rbx
    r14 = t259;

    // 0x140985cd1: imul r14, rbx
    r14 = t260;

    // 0x140985cd5: mov rdi, r14
    rdi = v7241;

    // 0x140985cd8: shr rdi, 0x3c
    rdi = t261;

    // 0x140985cdc: mov r15, r14
    r15 = v7241;

    // 0x140985ce1: shr r15, cl
    r15 = t262;

    // 0x140985ce4: mov ecx, edi
    rcx = t263;

    // 0x140985ce6: shr r15, cl
    r15 = t264;

    // 0x140985ce9: xor rax, r10
    rax = t265;

    // 0x140985cec: imul rax, rdx
    rax = t266;

    // 0x140985cf0: xor r15, r14
    r15 = t267;

    // 0x140985cf3: imul r15, rbx
    r15 = t268;

    // 0x140985cf7: xor r12, rax
    r12 = t269;

    // 0x140985d08: add r10, r12
    r10 = t270;

    // 0x140985d0b: xor r15, rax
    r15 = t271;

    // 0x140985d1a: xor rbx, r15
    rbx = t272;

    // 0x140985d1d: setne cl
    rcx = t273;

    // 0x140985d2e: mov r14, r8
    r14 = v7108;

    // 0x140985d31: xor r14, rdx
    r14 = t274;

    // 0x140985d34: imul r14, rdx
    r14 = t275;

    // 0x140985d38: mov rdi, r14
    rdi = v7372;

    // 0x140985d3b: shr rdi, 0x3c
    rdi = t276;

    // 0x140985d3f: mov r15, r14
    r15 = v7372;

    // 0x140985d44: shr r15, cl
    r15 = t277;

    // 0x140985d47: mov ecx, edi
    rcx = t278;

    // 0x140985d49: shr r15, cl
    r15 = t279;

    // 0x140985d4c: xor r15, r14
    r15 = t280;

    // 0x140985d4f: imul r15, rdx
    r15 = t281;

    // 0x140985d53: xor r15, rax
    r15 = t282;

    // 0x140985d62: xor rcx, r15
    rcx = t283;

    // 0x140985d65: setne dl
    rdx = t284;

    // 0x140985d71: or rcx, rbx
    rcx = t285;

    // 0x140985d74: sete dl
    rdx = t286;

    // 0x140985d81: mov r14, r8
    r14 = v7108;

    // 0x140985d84: xor r14, rbx
    r14 = t287;

    // 0x140985d87: imul r14, rbx
    r14 = t288;

    // 0x140985d8b: mov rdi, r14
    rdi = v7480;

    // 0x140985d8e: shr rdi, 0x3c
    rdi = t289;

    // 0x140985d92: mov r15, r14
    r15 = v7480;

    // 0x140985d97: shr r15, cl
    r15 = t290;

    // 0x140985d9a: mov ecx, edi
    rcx = t291;

    // 0x140985d9c: shr r15, cl
    r15 = t292;

    // 0x140985d9f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6137;

    // 0x140985da6: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6293;

    // 0x140985db1: xor r15, r14
    r15 = t293;

    // 0x140985db4: imul r15, rbx
    r15 = t294;

    // 0x140985db8: xor r15, rax
    r15 = t295;

    // 0x140985dca: setne cl
    rcx = t296;

    // 0x140985dd6: sete al
    rax = t297;

    // 0x140985dd9: and eax, edx
    rax = t298;

    // 0x140985de5: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3479;

    // 0x140985de9: xor rdi, rdx
    rdi = t299;

    // 0x140985dec: imul rdi, rdx
    rdi = t300;

    // 0x140985df0: mov rsi, rdi
    rsi = v7600;

    // 0x140985df3: shr rsi, 0x3c
    rsi = t301;

    // 0x140985df7: mov r8, rdi
    r8 = v7600;

    // 0x140985e00: shr r8, cl
    r8 = t302;

    // 0x140985e03: mov ecx, esi
    rcx = t303;

    // 0x140985e05: shr r8, cl
    r8 = t304;

    // 0x140985e08: xor r8, rdi
    r8 = t305;

    // 0x140985e0b: imul r8, rdx
    r8 = t306;

    // 0x140985e0f: xor r8, qword ptr [rbp - 0xa0]
    r8 = t307;

    // 0x140985e16: mov rdx, r8
    rdx = v7645;

    // 0x140985e20: imul r10, rax
    r10 = t308;

    // 0x140985e24: mov rbx, rax
    rbx = v7582;

    // 0x140985e38: sub rcx, r10
    rcx = t309;

    // 0x140985e3b: mov r12, qword ptr [rbp - 0x68]
    r12 = v3664;

    // 0x140985e3f: imul rcx, r12
    rcx = v7684;

    // 0x140985e43: add rcx, r10
    rcx = t310;

    // 0x140985e46: sub rdx, rcx
    rdx = t311;

    // 0x140985e53: add r15, rdx
    r15 = t312;

    // 0x140985e56: imul r15, qword ptr [rbp - 0x78]
    r15 = t313;

    // 0x140985e5b: add r15, rcx
    r15 = t314;

    // 0x140985e5e: mov rdx, r11
    rdx = v7054;

    // 0x140985e61: mov rax, r13
    rax = v7050;

    // 0x140985e64: imul rax, r11
    rax = t315;

    // 0x140985e68: mov r13, qword ptr [rbp - 0xf0]
    r13 = v4534;

    // 0x140985e73: add rax, r11
    rax = v7054;

    // 0x140985e87: xor rdx, rdi
    rdx = t316;

    // 0x140985e8a: imul rdx, rdi
    rdx = t317;

    // 0x140985e8e: mov rsi, rdx
    rsi = v7778;

    // 0x140985e91: shr rsi, 0x3c
    rsi = t318;

    // 0x140985e95: mov r9, rdx
    r9 = v7778;

    // 0x140985e98: mov cl, byte ptr [rbp - 0xd0]
    rcx = t319;

    // 0x140985e9e: shr r9, cl
    r9 = t320;

    // 0x140985ea1: mov ecx, esi
    rcx = t321;

    // 0x140985ea3: shr r9, cl
    r9 = t322;

    // 0x140985ea6: xor r9, rdx
    r9 = t323;

    // 0x140985ea9: imul r9, rdi
    r9 = t324;

    // 0x140985ead: xor r9, qword ptr [rbp - 0xc8]
    r9 = t325;

    // 0x140985ebe: sub rsi, r15
    rsi = t326;

    // 0x140985ec1: mov r8, qword ptr [rbp - 0x58]
    r8 = v4554;

    // 0x140985ec5: imul rsi, r8
    rsi = v7832;

    // 0x140985ec9: sub r9, r15
    r9 = t327;

    // 0x140985ecc: sub r9, rsi
    r9 = t328;

    // 0x140985ed9: add rdi, r9
    rdi = t329;

    // 0x140985ee6: mov rax, qword ptr [rbp - 0xe0]
    rax = v3027;

    // 0x140985eed: xor rax, r9
    rax = t330;

    // 0x140985ef0: imul rax, r9
    rax = t331;

    // 0x140985ef4: mov rdx, rax
    rdx = v7883;

    // 0x140985ef7: shr rdx, 0x3c
    rdx = t332;

    // 0x140985efb: mov r10, rax
    r10 = v7883;

    // 0x140985efe: mov cl, byte ptr [rbp - 0xb8]
    rcx = t333;

    // 0x140985f04: shr r10, cl
    r10 = t334;

    // 0x140985f07: mov ecx, edx
    rcx = t335;

    // 0x140985f09: shr r10, cl
    r10 = t336;

    // 0x140985f0c: xor r10, rax
    r10 = t337;

    // 0x140985f0f: imul r10, r9
    r10 = t338;

    // 0x140985f13: xor r10, qword ptr [rbp - 0xd8]
    r10 = t339;

    // 0x140985f1a: mov rcx, r10
    rcx = v7928;

    // 0x140985f24: mov r14, qword ptr [rbp - 0x70]
    r14 = v4227;

    // 0x140985f28: imul rdi, r14
    rdi = t340;

    // 0x140985f2c: lea rdx, [rsi + rdi]
    rdx = t341;

    // 0x140985f30: add rdx, r15
    rdx = t342;

    // 0x140985f33: sub rcx, r15
    rcx = t343;

    // 0x140985f36: sub rcx, rsi
    rcx = t344;

    // 0x140985f39: sub rcx, rdi
    rcx = t345;

    // 0x140985f46: sub rsi, rdx
    rsi = t346;

    // 0x140985f49: mov r11, qword ptr [rbp - 0x108]
    r11 = v4567;

    // 0x140985f54: sub rcx, rsi
    rcx = v7980;

    // 0x140985f61: add rdi, rcx
    rdi = t347;

    // 0x140985f64: add rdx, qword ptr [rbp - 0x118]
    rdx = t348;

    // 0x140985f6b: add rdx, rsi
    rdx = v8022;

    // 0x140985f72: add rdx, rdi
    rdx = v8030;

    // 0x140985f83: mov rax, qword ptr [rbp - 0x50]
    rax = v2792;

    // 0x140985f87: imul rdi, rax
    rdi = t349;

    // 0x140985f8b: mov r9, rbx
    r9 = v7669;

    // 0x140985f8e: imul r9, rax
    r9 = t350;

    // 0x140985f9c: mov rsi, r9
    rsi = v8062;

    // 0x140985f9f: imul rsi, rbx
    rsi = t351;

    // 0x140985fa3: add rsi, rdi
    rsi = t352;

    // 0x140985fa6: imul r9, rcx
    r9 = t353;

    // 0x140985fae: imul r10, rax
    r10 = t354;

    // 0x140985fb2: imul rax, rbx
    rax = t355;

    // 0x140985fb6: mov rcx, qword ptr [rbp - 8]
    rcx = v3424;

    // 0x140985fc0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5460;

    // 0x140985fc4: shr rdi, cl
    rdi = t356;

    // 0x140985fc7: add r10, r9
    r10 = t357;

    // 0x140985fca: add rdi, r10
    rdi = t358;

    // 0x140985fcd: imul rdi, r12
    rdi = v8130;

    // 0x140985fd1: sub r9, rdi
    r9 = t359;

    // 0x140985fd4: add r9, rax
    r9 = t360;

    // 0x140985fd7: mov rbx, r9
    rbx = v8150;

    // 0x140985fda: mov rax, qword ptr [rbp - 0x78]
    rax = v3782;

    // 0x140985fde: imul rbx, rax
    rbx = t361;

    // 0x140985fe2: mov r13, r14
    r13 = v7948;

    // 0x140985fe5: or r13, r8
    r13 = t362;

    // 0x140985fe8: sub r10, rdi
    r10 = t363;

    // 0x140985feb: sub r10, rbx
    r10 = t364;

    // 0x140985fee: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4776;

    // 0x140985ff5: lea r14, [r10 + r8]
    r14 = t365;

    // 0x140985ff9: imul r14, r13
    r14 = t366;

    // 0x140986004: add rbx, r14
    rbx = t367;

    // 0x140986007: sub r9, rbx
    r9 = t368;

    // 0x140986014: add r15, r9
    r15 = t369;

    // 0x140986017: sub r10, r14
    r10 = t370;

    // 0x14098601a: mov r8, r11
    r8 = v7998;

    // 0x140986021: sub r10, r15
    r10 = v8236;

    // 0x14098602e: add r9, r10
    r9 = t371;

    // 0x140986031: add rdi, rsi
    rdi = t372;

    // 0x140986034: add rdi, rbx
    rdi = t373;

    // 0x140986037: add rdi, r15
    rdi = v8276;

    // 0x14098603a: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4534;

    // 0x140986045: add rdi, r9
    rdi = v8284;

    // 0x140986052: lea rsi, [rcx + rdx]
    rsi = t374;

    // 0x140986056: add rsi, 0xddd28
    rsi = t375;

    // 0x140986064: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2673;

    // 0x14098607c: mov r9, qword ptr [rbp - 0x140]
    r9 = v4737;

    // 0x140986083: imul rdx, r9
    rdx = t376;

    // 0x140986087: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4872;

    // 0x14098608e: imul rdi, r12
    rdi = v8361;

    // 0x140986092: mov r14, r12
    r14 = v7692;

    // 0x140986095: add rdx, rdi
    rdx = t377;

    // 0x1409860a5: imul r11, r9
    r11 = t378;

    // 0x1409860a9: sub r11, rdi
    r11 = t379;

    // 0x1409860ac: mov rsi, rax
    rsi = v8160;

    // 0x1409860af: mov r15, rax
    r15 = v8160;

    // 0x1409860b2: imul rsi, r11
    rsi = t380;

    // 0x1409860b6: add rdi, rsi
    rdi = t381;

    // 0x1409860b9: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4857;

    // 0x1409860c0: sub rbx, rdi
    rbx = t382;

    // 0x1409860c3: mov rax, rdi
    rax = v8406;

    // 0x1409860c6: mov edi, dword ptr [rbp - 0x120]
    rdi = t383;

    // 0x1409860cc: add rbx, rdi
    rbx = t384;

    // 0x1409860cf: imul rbx, r13
    rbx = t385;

    // 0x1409860d3: add rsi, rbx
    rsi = t386;

    // 0x1409860d6: add rdx, rsi
    rdx = t387;

    // 0x1409860d9: sub r11, rsi
    r11 = t388;

    // 0x1409860e6: imul rsi, r9
    rsi = t389;

    // 0x1409860ea: sub rsi, rax
    rsi = t390;

    // 0x1409860ed: sub rsi, rbx
    rsi = t391;

    // 0x1409860f4: add rdx, r11
    rdx = v8449;

    // 0x1409860f7: sub rsi, r11
    rsi = v8479;

    // 0x1409860fe: add rsi, rdx
    rsi = v8491;

    // 0x140986105: mov rax, qword ptr [rbp - 0xa0]
    rax = v7750;

    // 0x140986113: mov r11, qword ptr [rbp - 0x38]
    r11 = v5460;

    // 0x140986117: mov rsi, r11
    rsi = v8543;

    // 0x14098611a: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4776;

    // 0x140986121: or rsi, r10
    rsi = t392;

    // 0x140986124: lea rdx, [r11 + r10]
    rdx = t393;

    // 0x140986128: mov rdi, rdx
    rdi = v8556;

    // 0x14098612b: sub rdx, rsi
    rdx = t394;

    // 0x140986138: mov rax, qword ptr [rbp - 0xc0]
    rax = v4705;

    // 0x14098613f: mov rsi, rax
    rsi = v8570;

    // 0x140986142: imul rsi, rcx
    rsi = t395;

    // 0x140986150: mov r9, r11
    r9 = v8543;

    // 0x140986153: and r9, r8
    r9 = t396;

    // 0x140986156: and rdi, r8
    rdi = t397;

    // 0x140986159: shr r10, 0x22
    r10 = t398;

    // 0x14098615d: shr r11, 0x22
    r11 = t399;

    // 0x140986161: mov ebx, r11d
    rbx = t400;

    // 0x140986164: or ebx, r10d
    rbx = t401;

    // 0x14098616a: adc r11d, r10d
    r11 = t402;

    // 0x14098616d: and rdx, r8
    rdx = t403;

    // 0x140986173: sbb r11d, ebx
    r11 = t404;

    // 0x140986176: shl r11, 0x22
    r11 = t405;

    // 0x14098617a: add rdx, rsi
    rdx = t406;

    // 0x14098617d: add rdx, r11
    rdx = t407;

    // 0x140986183: imul rcx, rax
    rcx = t408;

    // 0x140986187: mov rax, rcx
    rax = v8692;

    // 0x140986194: mov rcx, qword ptr [rbp - 8]
    rcx = v3424;

    // 0x14098619b: add rdi, rsi
    rdi = t409;

    // 0x14098619e: imul rdx, r12
    rdx = v8677;

    // 0x1409861a9: sub rax, rdx
    rax = t410;

    // 0x1409861b0: sub rdi, rdx
    rdi = t411;

    // 0x1409861b3: imul rax, r15
    rax = t412;

    // 0x1409861be: sub rdi, rax
    rdi = t413;

    // 0x1409861cb: add r13, rdi
    r13 = t414;

    // 0x1409861ce: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7582;

    // 0x1409861d5: mov rcx, rdi
    rcx = v8798;

    // 0x1409861d8: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4789;

    // 0x1409861dc: imul rcx, rsi
    rcx = t415;

    // 0x1409861f1: imul rcx, rdx
    rcx = t416;

    // 0x1409861f9: imul rax, rsi
    rax = t417;

    // 0x140986212: imul r12, rsi
    r12 = t418;

    // 0x140986216: add r12, rcx
    r12 = t419;

    // 0x140986219: mov rax, qword ptr [rbp - 0x40]
    rax = v5665;

    // 0x14098621d: add rax, r12
    rax = t420;

    // 0x140986220: imul rax, r14
    rax = v8860;

    // 0x140986228: imul rsi, rdx
    rsi = t421;

    // 0x14098622c: sub rcx, rax
    rcx = t422;

    // 0x14098622f: add rcx, rsi
    rcx = t423;

    // 0x14098623c: add r10, qword ptr [rbp - 0x10]
    r10 = t424;

    // 0x140986240: mov rsi, rdi
    rsi = v8798;

    // 0x140986243: imul r10, rdi
    r10 = t425;

    // 0x140986247: mov rax, qword ptr [rbp - 0xa8]
    rax = v7645;

    // 0x14098624e: sub rax, r10
    rax = t426;

    // 0x14098625b: add rdi, rax
    rdi = t427;

    // 0x14098625e: mov rdx, r15
    rdx = v8400;

    // 0x140986261: imul rcx, r15
    rcx = t428;

    // 0x140986269: imul rdi, r15
    rdi = t429;

    // 0x14098627b: imul rax, rsi
    rax = t430;

    // 0x140986289: add rdi, rax
    rdi = t431;

    // 0x14098628c: imul rdi, r14
    rdi = v8979;

    // 0x140986297: sub rax, rdi
    rax = t432;

    // 0x1409862a4: add rdi, rax
    rdi = t433;

    // 0x1409862a7: imul rdi, r15
    rdi = t434;

    // 0x1409862af: or rdx, r14
    rdx = t435;

    // 0x1409862bc: imul r9, rsi
    r9 = t436;

    // 0x1409862c0: mov r14, qword ptr [rbp - 0x88]
    r14 = v2805;

    // 0x1409862eb: add r8, r11
    r8 = v9073;

    // 0x140986300: mov rbx, r14
    rbx = v9048;

    // 0x140986307: sub r11, r8
    r11 = v9073;

    // 0x14098630a: add rbx, r11
    rbx = v9108;

    // 0x14098630d: add rbx, qword ptr [rbp - 0x20]
    rbx = v7004;

    // 0x140986318: add rdi, r11
    rdi = v9108;

    // 0x140986329: add r8, r11
    r8 = v9108;

    // 0x14098632c: mov r11, qword ptr [rbp - 0x28]
    r11 = v7348;

    // 0x140986330: or r11, qword ptr [rbp - 0x98]
    r11 = t437;

    // 0x140986337: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7564;

    // 0x14098633b: or rdx, r11
    rdx = t438;

    // 0x14098633e: or rdx, qword ptr [rbp - 0x158]
    rdx = t439;

    // 0x140986350: or rdx, qword ptr [rbp - 0x80]
    rdx = v2896;

    // 0x140986354: mov r15, qword ptr [rbp - 0x108]
    r15 = v4567;

    // 0x14098635b: or rdx, r15
    rdx = v9217;

    // 0x14098635e: or rdx, qword ptr [rbp - 0x58]
    rdx = v4554;

    // 0x140986362: or rdx, qword ptr [rbp - 0x160]
    rdx = t440;

    // 0x140986369: mov r14, qword ptr [rbp - 0xd0]
    r14 = v8168;

    // 0x140986370: imul r13, r14
    r13 = t441;

    // 0x140986378: imul rbx, r14
    rbx = t442;

    // 0x14098637c: mov r11, qword ptr [rbp - 0x60]
    r11 = v3479;

    // 0x140986380: add r11, r12
    r11 = t443;

    // 0x140986383: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8868;

    // 0x140986387: sub r11, rsi
    r11 = t444;

    // 0x14098638a: sub r11, rcx
    r11 = t445;

    // 0x14098638d: imul r11, r14
    r11 = t446;

    // 0x140986395: mov r14, qword ptr [rbp - 8]
    r14 = v3424;

    // 0x1409863a8: imul ecx, dword ptr [rbp - 0x148]
    rcx = t447;

    // 0x1409863b2: mov r13, r14
    r13 = v9304;

    // 0x1409863bc: add r11d, ecx
    r11 = t448;

    // 0x1409863bf: add r11d, 0x19924b1c
    r11 = t449;

    // 0x1409863d9: mov r13d, r11d
    r13 = t449;

    // 0x1409863dc: shl r11d, cl
    r11 = t450;

    // 0x1409863df: shr r13d, 0x1f
    r13 = t451;

    // 0x1409863e3: or r11d, r13d
    r11 = t452;

    // 0x1409863f0: imul rcx, r11
    rcx = t453;

    // 0x1409863f4: add rcx, r12
    rcx = t454;

    // 0x1409863f7: add r14, r12
    r14 = t455;

    // 0x1409863fa: mov r12, rsi
    r12 = v9271;

    // 0x1409863fd: sub rcx, rsi
    rcx = t456;

    // 0x140986400: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8941;

    // 0x140986404: sub rcx, rsi
    rcx = t457;

    // 0x140986407: mov r11, qword ptr [rbp - 0x60]
    r11 = v9289;

    // 0x14098640b: sub rcx, r11
    rcx = t458;

    // 0x14098640e: mov r13, r15
    r13 = v9217;

    // 0x140986415: sub r14, r12
    r14 = t459;

    // 0x140986418: sub r14, rsi
    r14 = t460;

    // 0x14098641b: sub r14, r11
    r14 = t461;

    // 0x14098641e: sub r14, rcx
    r14 = v9475;

    // 0x14098642b: add rsi, r14
    rsi = t462;

    // 0x140986432: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8956;

    // 0x140986436: add rsi, r10
    rsi = t463;

    // 0x140986447: sub r15, rsi
    r15 = t464;

    // 0x14098644e: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7928;

    // 0x140986455: sub r10, rsi
    r10 = t465;

    // 0x140986458: sub r10, r15
    r10 = v9549;

    // 0x140986465: add rsi, r10
    rsi = t466;

    // 0x140986468: mov r10, rsi
    r10 = v9567;

    // 0x14098646b: sub rax, qword ptr [rbp - 0x50]
    rax = t467;

    // 0x140986479: add r12, rax
    r12 = t468;

    // 0x14098647c: imul r12, qword ptr [rbp - 0x58]
    r12 = v9587;

    // 0x140986481: sub rax, r12
    rax = t469;

    // 0x14098648e: add r11, rax
    r11 = t470;

    // 0x140986491: imul r11, qword ptr [rbp - 0x70]
    r11 = t471;

    // 0x140986496: sub rax, r11
    rax = t472;

    // 0x1409864a3: add rsi, rax
    rsi = t473;

    // 0x1409864ae: sub rax, rsi
    rax = v9621;

    // 0x1409864bb: add r14, rax
    r14 = t474;

    // 0x1409864be: sub rdi, rbx
    rdi = t475;

    // 0x1409864c5: sub r8, rbx
    r8 = t475;

    // 0x1409864c8: sub r8, rdi
    r8 = v9684;

    // 0x1409864cb: mov rax, qword ptr [rbp - 0xf0]
    rax = v4534;

    // 0x1409864da: or rdx, rax
    rdx = v9233;

    // 0x1409864dd: mov rsi, qword ptr [rbp - 8]
    rsi = v9493;

    // 0x1409864f5: or rax, r13
    rax = v9453;

    // 0x1409864f8: mov r13, qword ptr [rbp - 0xe8]
    r13 = t476;

    // 0x1409864ff: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8765;

    // 0x140986506: add r13, rsi
    r13 = t477;

    // 0x140986509: mov r10, qword ptr [rbp - 0x38]
    r10 = v8738;

    // 0x14098650d: sub r10, rsi
    r10 = t478;

    // 0x140986510: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9242;

    // 0x140986514: add r13, rsi
    r13 = t479;

    // 0x140986517: sub r10, rsi
    r10 = t480;

    // 0x14098651e: add r10, r13
    r10 = v9796;

    // 0x140986521: mov rax, r10
    rax = v9816;

    // 0x140986524: mov r10, qword ptr [rbp - 0x110]
    r10 = v2673;

    // 0x140986553: add r13, rax
    r13 = v9841;

    // 0x140986556: add r13, qword ptr [rbp - 0x68]
    r13 = v9085;

    // 0x14098655a: add r13, rbx
    r13 = v9257;

    // 0x14098655d: add r13, rdi
    r13 = v9867;

    // 0x140986560: add r8, r13
    r8 = v9875;

    // 0x14098656a: mov rax, qword ptr [rbp - 0x170]
    rax = v4675;

    // 0x140986578: mov rax, qword ptr [rbp - 0x168]
    rax = v4690;

    // 0x140986590: imul rax, qword ptr [rbp - 0x18]
    rax = t481;

    // 0x14098659f: add rsi, rax
    rsi = t482;

    // 0x1409865a2: imul rsi, qword ptr [rbp - 0xf8]
    rsi = t483;

    // 0x1409865b1: mov rax, qword ptr [rbp - 0x120]
    rax = v4177;

    // 0x1409865b8: mov rsi, qword ptr [rbp - 0x150]
    rsi = v5319;

    // 0x1409865bf: sub rax, rsi
    rax = t484;

    // 0x1409865c2: imul rdx, rax
    rdx = t485;

    // 0x1409865c6: add rdx, rsi
    rdx = t486;

    // 0x1409865d0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8804;

    // 0x1409865e1: imul rsi, rax
    rsi = t487;

    // 0x1409865e5: add rsi, qword ptr [rbp - 0xb8]
    rsi = t488;

    // 0x1409865ec: mov rax, qword ptr [rbp - 0x40]
    rax = v8868;

    // 0x1409865f0: add rax, rsi
    rax = t489;

    // 0x1409865f3: add rax, qword ptr [rbp - 0x48]
    rax = t490;

    // 0x1409865f7: add rax, qword ptr [rbp - 0x60]
    rax = t491;

    // 0x1409865fb: add rax, rcx
    rax = v10028;

    // 0x1409865fe: add rax, qword ptr [rbp - 8]
    rax = v10036;

    // 0x140986609: mov rax, qword ptr [rbp - 0x10]
    rax = v9514;

    // 0x14098660d: add rax, qword ptr [rbp - 0x118]
    rax = t492;

    // 0x140986614: add rax, r15
    rax = v10065;

    // 0x140986617: mov rcx, rax
    rcx = v10073;

    // 0x140986624: add rax, rcx
    rax = t493;

    // 0x140986627: add rax, qword ptr [rbp - 0x70]
    rax = v10085;

    // 0x140986632: add r9, qword ptr [rbp - 0x100]
    r9 = t494;

    // 0x140986639: add r9, qword ptr [rbp - 0xb0]
    r9 = t495;

    // 0x140986640: add r9, qword ptr [rbp - 0x50]
    r9 = t496;

    // 0x140986644: add r9, r12
    r9 = t497;

    // 0x140986647: add r9, r11
    r9 = t498;

    // 0x14098664a: add r9, qword ptr [rbp - 0x58]
    r9 = v10144;

    // 0x14098664e: add r9, r14
    r9 = v10152;

    // 0x14098665b: add rax, r9
    rax = t499;

    // 0x14098665e: add rax, qword ptr [rbp - 0xe0]
    rax = t500;

    // 0x140986665: mov r12, r10
    r12 = v9826;

    // 0x14098666f: pop rbp
    rbp = v2057;

    // 0x14048b69e: mov rsp, r12
    rsp = v10186;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8298;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8511;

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
    rsi = v8530;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9824;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9883;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9902;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9915;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9944;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9975;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10044;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048b6ae: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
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
    *(uint8_t*)0x7fff001fee77 = t508;
    *(uint8_t*)0x7fff001fee76 = t509;
    *(uint8_t*)0x7fff001fee75 = t510;
    *(uint8_t*)0x7fff001fee74 = t511;
    *(uint8_t*)0x7fff001fee73 = t512;
    *(uint8_t*)0x7fff001fee72 = t513;
    *(uint8_t*)0x7fff001fee71 = t514;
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
    *(uint8_t*)0x7fff001fee97 = t515;
    *(uint8_t*)0x7fff001fee96 = t516;
    *(uint8_t*)0x7fff001fee95 = t517;
    *(uint8_t*)0x7fff001fee94 = t518;
    *(uint8_t*)0x7fff001fee93 = t519;
    *(uint8_t*)0x7fff001fee92 = t520;
    *(uint8_t*)0x7fff001fee91 = t521;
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
    *(uint8_t*)0x7fff001feecf = t522;
    *(uint8_t*)0x7fff001feece = t523;
    *(uint8_t*)0x7fff001feecd = t524;
    *(uint8_t*)0x7fff001feecc = t525;
    *(uint8_t*)0x7fff001feecb = t526;
    *(uint8_t*)0x7fff001feeca = t527;
    *(uint8_t*)0x7fff001feec9 = t528;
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
    *(uint8_t*)0x7fff001fee27 = t529;
    *(uint8_t*)0x7fff001fee26 = t530;
    *(uint8_t*)0x7fff001fee25 = t531;
    *(uint8_t*)0x7fff001fee24 = t532;
    *(uint8_t*)0x7fff001fee23 = t533;
    *(uint8_t*)0x7fff001fee22 = t534;
    *(uint8_t*)0x7fff001fee21 = t535;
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
    *(uint8_t*)0x7fff001fef2f = t536;
    *(uint8_t*)0x7fff001fef2e = t537;
    *(uint8_t*)0x7fff001fef2d = t538;
    *(uint8_t*)0x7fff001fef2c = t539;
    *(uint8_t*)0x7fff001fef2b = t540;
    *(uint8_t*)0x7fff001fef2a = t541;
    *(uint8_t*)0x7fff001fef29 = t542;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t543;
    *(uint8_t*)0x7fff001fef3e = t544;
    *(uint8_t*)0x7fff001fef3d = t545;
    *(uint8_t*)0x7fff001fef3c = t546;
    *(uint8_t*)0x7fff001fef3b = t547;
    *(uint8_t*)0x7fff001fef3a = t548;
    *(uint8_t*)0x7fff001fef39 = t549;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t550;
    *(uint8_t*)0x7fff001fef46 = t551;
    *(uint8_t*)0x7fff001fef45 = t552;
    *(uint8_t*)0x7fff001fef44 = t553;
    *(uint8_t*)0x7fff001fef43 = t554;
    *(uint8_t*)0x7fff001fef42 = t555;
    *(uint8_t*)0x7fff001fef41 = t556;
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
    *(uint8_t*)0x7fff001fef67 = t557;
    *(uint8_t*)0x7fff001fef66 = t558;
    *(uint8_t*)0x7fff001fef65 = t559;
    *(uint8_t*)0x7fff001fef64 = t560;
    *(uint8_t*)0x7fff001fef63 = t561;
    *(uint8_t*)0x7fff001fef62 = t562;
    *(uint8_t*)0x7fff001fef61 = t563;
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
    *(uint8_t*)0x7fff001fef97 = t564;
    *(uint8_t*)0x7fff001fef96 = t565;
    *(uint8_t*)0x7fff001fef95 = t566;
    *(uint8_t*)0x7fff001fef94 = t567;
    *(uint8_t*)0x7fff001fef93 = t568;
    *(uint8_t*)0x7fff001fef92 = t569;
    *(uint8_t*)0x7fff001fef91 = t570;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t571;
    *(uint8_t*)0x7fff001fef9e = t572;
    *(uint8_t*)0x7fff001fef9d = t573;
    *(uint8_t*)0x7fff001fef9c = t574;
    *(uint8_t*)0x7fff001fef9b = t575;
    *(uint8_t*)0x7fff001fef9a = t576;
    *(uint8_t*)0x7fff001fef99 = t577;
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
    *(uint8_t*)0x7fff001fefb7 = t578;
    *(uint8_t*)0x7fff001fefb6 = t579;
    *(uint8_t*)0x7fff001fefb5 = t580;
    *(uint8_t*)0x7fff001fefb4 = t581;
    *(uint8_t*)0x7fff001fefb3 = t582;
    *(uint8_t*)0x7fff001fefb2 = t583;
    *(uint8_t*)0x7fff001fefb1 = t584;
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

    // 0x140397bd6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14014091f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140140930: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140984f21: push rbp
    *(uint8_t*)0x7fff001fee37 = t557;
    *(uint8_t*)0x7fff001fee36 = t558;
    *(uint8_t*)0x7fff001fee35 = t559;
    *(uint8_t*)0x7fff001fee34 = t560;
    *(uint8_t*)0x7fff001fee33 = t561;
    *(uint8_t*)0x7fff001fee32 = t562;
    *(uint8_t*)0x7fff001fee31 = t563;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140984f31: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t585;
    *(uint8_t*)0x7fff001fede6 = t586;
    *(uint8_t*)0x7fff001fede5 = t587;
    *(uint8_t*)0x7fff001fede4 = t588;
    *(uint8_t*)0x7fff001fede3 = t589;
    *(uint8_t*)0x7fff001fede2 = t590;
    *(uint8_t*)0x7fff001fede1 = t591;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x140984f3d: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x140984f61: cmp rax, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x140984f6f: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2861;

    // 0x140984f7f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x42cf5d84308cd5a1;

    // 0x140984f85: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2896;

    // 0x140984f95: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x42cf5d84308cd5a2;

    // 0x140984fa9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2938;

    // 0x140984fbc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x18588628fb39cd2e;

    // 0x140984fc2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2972;

    // 0x140984fd2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfe1fccb6d0ac85ca;

    // 0x140984fdb: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3004;

    // 0x140985022: mov ecx, edx
    *(bytes<0>*)<sym> = t592;

    // 0x14098504b: mov ecx, edx
    *(bytes<0>*)<sym> = t593;

    // 0x14098506d: cmp rdi, rax
    *(bytes<0>*)<sym> = t594;

    // 0x14098507e: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t595;
    *(uint8_t*)0x7fff001fed56 = t596;
    *(uint8_t*)0x7fff001fed55 = t597;
    *(uint8_t*)0x7fff001fed54 = t598;
    *(uint8_t*)0x7fff001fed53 = t599;
    *(uint8_t*)0x7fff001fed52 = t600;
    *(uint8_t*)0x7fff001fed51 = t601;
    *(uint64_t*)0x7fff001fed50 = v3027;

    // 0x14098509f: mov ecx, edx
    *(bytes<0>*)<sym> = t602;

    // 0x1409850ae: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t603;
    *(uint8_t*)0x7fff001fed5e = t604;
    *(uint8_t*)0x7fff001fed5d = t605;
    *(uint8_t*)0x7fff001fed5c = t606;
    *(uint8_t*)0x7fff001fed5b = t607;
    *(uint8_t*)0x7fff001fed5a = t608;
    *(uint8_t*)0x7fff001fed59 = t609;
    *(uint64_t*)0x7fff001fed58 = v3152;

    // 0x1409850c1: cmp r8, rax
    *(bytes<0>*)<sym> = t610;

    // 0x1409850ee: mov ecx, edx
    *(bytes<0>*)<sym> = t611;

    // 0x1409850f3: and r9d, esi
    *(bytes<0>*)<sym> = t612;

    // 0x1409850f6: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t613;
    *(uint8_t*)0x7fff001fee16 = t614;
    *(uint8_t*)0x7fff001fee15 = t615;
    *(uint8_t*)0x7fff001fee14 = t616;
    *(uint8_t*)0x7fff001fee13 = t617;
    *(uint8_t*)0x7fff001fee12 = t618;
    *(uint8_t*)0x7fff001fee11 = t619;
    *(uint64_t*)0x7fff001fee10 = v3334;

    // 0x140985110: cmp r8, rax
    *(bytes<0>*)<sym> = t620;

    // 0x140985116: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = t621;

    // 0x14098514d: mov ecx, edx
    *(bytes<0>*)<sym> = t622;

    // 0x140985182: mov ecx, edx
    *(bytes<0>*)<sym> = t623;

    // 0x1409851b1: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t624;
    *(uint8_t*)0x7fff001fedd6 = t625;
    *(uint8_t*)0x7fff001fedd5 = t626;
    *(uint8_t*)0x7fff001fedd4 = t627;
    *(uint8_t*)0x7fff001fedd3 = t628;
    *(uint8_t*)0x7fff001fedd2 = t629;
    *(uint8_t*)0x7fff001fedd1 = t630;
    *(uint64_t*)0x7fff001fedd0 = v3479;

    // 0x1409851d1: mov ecx, edx
    *(bytes<0>*)<sym> = t631;

    // 0x1409851e0: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t632;
    *(uint8_t*)0x7fff001fed96 = t633;
    *(uint8_t*)0x7fff001fed95 = t634;
    *(uint8_t*)0x7fff001fed94 = t635;
    *(uint8_t*)0x7fff001fed93 = t636;
    *(uint8_t*)0x7fff001fed92 = t637;
    *(uint8_t*)0x7fff001fed91 = t638;
    *(uint64_t*)0x7fff001fed90 = v3540;

    // 0x1409851f7: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v2953;

    // 0x140985201: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3664;

    // 0x14098522e: mov ecx, edx
    *(bytes<0>*)<sym> = t639;

    // 0x14098524c: cmp r8, rax
    *(bytes<0>*)<sym> = t640;

    // 0x140985257: movzx eax, cl
    *(bytes<0>*)<sym> = t641;
    *(bytes<0>*)<sym> = t642;

    // 0x14098525a: and edx, eax
    *(bytes<0>*)<sym> = t643;

    // 0x14098525f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t644;
    *(uint8_t*)0x7fff001fedbe = t645;
    *(uint8_t*)0x7fff001fedbd = t646;
    *(uint8_t*)0x7fff001fedbc = t647;
    *(uint8_t*)0x7fff001fedbb = t648;
    *(uint8_t*)0x7fff001fedba = t649;
    *(uint8_t*)0x7fff001fedb9 = t650;
    *(uint64_t*)0x7fff001fedb8 = v3782;

    // 0x14098529a: mov ecx, esi
    *(bytes<0>*)<sym> = t651;

    // 0x1409852ca: mov ecx, esi
    *(bytes<0>*)<sym> = t652;

    // 0x1409852f3: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t653;
    *(uint8_t*)0x7fff001fed06 = t654;
    *(uint8_t*)0x7fff001fed05 = t655;
    *(uint8_t*)0x7fff001fed04 = t656;
    *(uint8_t*)0x7fff001fed03 = t657;
    *(uint8_t*)0x7fff001fed02 = t658;
    *(uint8_t*)0x7fff001fed01 = t659;
    *(uint64_t*)0x7fff001fed00 = v3802;

    // 0x14098531b: mov ecx, esi
    *(bytes<0>*)<sym> = t660;

    // 0x140985327: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t661;
    *(uint8_t*)0x7fff001fed6e = t662;
    *(uint8_t*)0x7fff001fed6d = t663;
    *(uint8_t*)0x7fff001fed6c = t664;
    *(uint8_t*)0x7fff001fed6b = t665;
    *(uint8_t*)0x7fff001fed6a = t666;
    *(uint8_t*)0x7fff001fed69 = t667;
    *(uint64_t*)0x7fff001fed68 = v3929;

    // 0x140985341: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v3424;

    // 0x140985376: mov ecx, esi
    *(bytes<0>*)<sym> = t668;

    // 0x140985394: cmp r9, rax
    *(bytes<0>*)<sym> = t669;

    // 0x1409853cf: mov ecx, esi
    *(bytes<0>*)<sym> = t670;

    // 0x1409853d4: movzx ecx, dl
    *(bytes<0>*)<sym> = t671;
    *(bytes<0>*)<sym> = t672;

    // 0x1409853d7: and r11d, ecx
    *(bytes<0>*)<sym> = t673;

    // 0x1409853da: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t674;
    *(uint8_t*)0x7fff001fedc6 = t675;
    *(uint8_t*)0x7fff001fedc5 = t676;
    *(uint8_t*)0x7fff001fedc4 = t677;
    *(uint8_t*)0x7fff001fedc3 = t678;
    *(uint8_t*)0x7fff001fedc2 = t679;
    *(uint8_t*)0x7fff001fedc1 = t680;
    *(uint64_t*)0x7fff001fedc0 = v4227;

    // 0x140985409: mov ecx, esi
    *(bytes<0>*)<sym> = t681;

    // 0x140985435: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t682;
    *(uint8_t*)0x7fff001fed16 = t683;
    *(uint8_t*)0x7fff001fed15 = t684;
    *(uint8_t*)0x7fff001fed14 = t685;
    *(uint8_t*)0x7fff001fed13 = t686;
    *(uint8_t*)0x7fff001fed12 = t687;
    *(uint8_t*)0x7fff001fed11 = t688;
    *(uint64_t*)0x7fff001fed10 = v4177;

    // 0x140985458: mov ecx, esi
    *(bytes<0>*)<sym> = t689;

    // 0x14098549a: mov ecx, esi
    *(bytes<0>*)<sym> = t690;

    // 0x1409854d7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4534;

    // 0x1409854e2: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4554;

    // 0x1409854e9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4567;

    // 0x140985500: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t691;
    *(uint8_t*)0x7fff001fecd6 = t692;
    *(uint8_t*)0x7fff001fecd5 = t693;
    *(uint8_t*)0x7fff001fecd4 = t694;
    *(uint8_t*)0x7fff001fecd3 = t695;
    *(uint8_t*)0x7fff001fecd2 = t696;
    *(uint8_t*)0x7fff001fecd1 = t697;
    *(uint64_t*)0x7fff001fecd0 = v4598;

    // 0x14098550a: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t698;
    *(uint8_t*)0x7fff001fecde = t699;
    *(uint8_t*)0x7fff001fecdd = t700;
    *(uint8_t*)0x7fff001fecdc = t701;
    *(uint8_t*)0x7fff001fecdb = t702;
    *(uint8_t*)0x7fff001fecda = t703;
    *(uint8_t*)0x7fff001fecd9 = t704;
    *(uint64_t*)0x7fff001fecd8 = v4616;

    // 0x140985556: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4675;

    // 0x140985566: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4690;

    // 0x140985575: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t705;
    *(uint8_t*)0x7fff001fed76 = t706;
    *(uint8_t*)0x7fff001fed75 = t707;
    *(uint8_t*)0x7fff001fed74 = t708;
    *(uint8_t*)0x7fff001fed73 = t709;
    *(uint8_t*)0x7fff001fed72 = t710;
    *(uint8_t*)0x7fff001fed71 = t711;
    *(uint64_t*)0x7fff001fed70 = v4705;

    // 0x14098558e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x67;
    *(uint8_t*)0x7fff001fed1e = 0xf0;
    *(uint8_t*)0x7fff001fed1d = 0xca;
    *(uint8_t*)0x7fff001fed1c = 0x12;
    *(uint8_t*)0x7fff001fed1b = 0x9a;
    *(uint8_t*)0x7fff001fed1a = 0x12;
    *(uint8_t*)0x7fff001fed19 = 0xc8;
    *(uint64_t*)0x7fff001fed18 = v4724;

    // 0x14098559a: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t712;
    *(uint8_t*)0x7fff001fecf6 = t713;
    *(uint8_t*)0x7fff001fecf5 = t714;
    *(uint8_t*)0x7fff001fecf4 = t715;
    *(uint8_t*)0x7fff001fecf3 = t716;
    *(uint8_t*)0x7fff001fecf2 = t717;
    *(uint8_t*)0x7fff001fecf1 = t718;
    *(uint64_t*)0x7fff001fecf0 = v4737;

    // 0x1409855a9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4750;

    // 0x1409855b5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v4763;

    // 0x1409855c4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t719;
    *(uint8_t*)0x7fff001fed3e = t720;
    *(uint8_t*)0x7fff001fed3d = t721;
    *(uint8_t*)0x7fff001fed3c = t722;
    *(uint8_t*)0x7fff001fed3b = t723;
    *(uint8_t*)0x7fff001fed3a = t724;
    *(uint8_t*)0x7fff001fed39 = t725;
    *(uint64_t*)0x7fff001fed38 = v4776;

    // 0x1409855d3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t726;
    *(uint8_t*)0x7fff001fedee = t727;
    *(uint8_t*)0x7fff001feded = t728;
    *(uint8_t*)0x7fff001fedec = t729;
    *(uint8_t*)0x7fff001fedeb = t730;
    *(uint8_t*)0x7fff001fedea = t731;
    *(uint8_t*)0x7fff001fede9 = t732;
    *(uint64_t*)0x7fff001fede8 = v4789;

    // 0x1409855ef: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1409855f6: lea r12d, [rdx + rcx]
    *(bytes<0>*)<sym> = t733;

    // 0x140985617: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t734;
    *(uint8_t*)0x7fff001fed86 = t735;
    *(uint8_t*)0x7fff001fed85 = t736;
    *(uint8_t*)0x7fff001fed84 = t737;
    *(uint8_t*)0x7fff001fed83 = t738;
    *(uint8_t*)0x7fff001fed82 = t739;
    *(uint8_t*)0x7fff001fed81 = t740;
    *(uint64_t*)0x7fff001fed80 = v4857;

    // 0x140985621: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t741;
    *(uint8_t*)0x7fff001fecfe = t742;
    *(uint8_t*)0x7fff001fecfd = t743;
    *(uint8_t*)0x7fff001fecfc = t744;
    *(uint8_t*)0x7fff001fecfb = t745;
    *(uint8_t*)0x7fff001fecfa = t746;
    *(uint8_t*)0x7fff001fecf9 = t747;
    *(uint64_t*)0x7fff001fecf8 = v4872;

    // 0x140985634: and eax, r9d
    *(bytes<0>*)<sym> = t748;

    // 0x140985637: and r12d, r9d
    *(bytes<0>*)<sym> = t748;

    // 0x140985644: mov r13d, r11d
    *(bytes<0>*)<sym> = t749;

    // 0x140985647: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t750;
    *(uint8_t*)0x7fff001fed4e = t751;
    *(uint8_t*)0x7fff001fed4d = t752;
    *(uint8_t*)0x7fff001fed4c = t753;
    *(uint8_t*)0x7fff001fed4b = t754;
    *(uint8_t*)0x7fff001fed4a = t755;
    *(uint8_t*)0x7fff001fed49 = t756;
    *(uint64_t*)0x7fff001fed48 = v4833;

    // 0x14098564e: shr r13d, 0xe
    *(bytes<0>*)<sym> = t757;

    // 0x14098565f: cmp r10w, ax
    *(bytes<0>*)<sym> = t758;

    // 0x14098566a: cmp r12w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140985672: add edi, r8d
    *(bytes<0>*)<sym> = t759;

    // 0x140985677: and eax, r9d
    *(bytes<0>*)<sym> = t760;

    // 0x140985680: and r9d, edi
    *(bytes<0>*)<sym> = t761;

    // 0x140985683: shl edi, 0xe
    *(bytes<0>*)<sym> = t762;

    // 0x140985686: or edi, r12d
    *(bytes<0>*)<sym> = t763;

    // 0x14098568c: mov r12d, r11d
    *(bytes<0>*)<sym> = t749;

    // 0x14098568f: shr r12d, 0x1c
    *(bytes<0>*)<sym> = t764;

    // 0x140985696: cmp cx, ax
    *(bytes<0>*)<sym> = t765;

    // 0x14098569c: add r13d, r8d
    *(bytes<0>*)<sym> = t759;

    // 0x14098569f: test r13d, 0x3fff
    *(bytes<0>*)<sym> = t766;

    // 0x1409856b0: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409856bd: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409856d9: movzx eax, r12b
    *(bytes<0>*)<sym> = t767;
    *(bytes<0>*)<sym> = t768;

    // 0x1409856dd: shl eax, 0x1c
    *(bytes<0>*)<sym> = t769;

    // 0x1409856e0: and edi, 0xfffffff
    *(bytes<0>*)<sym> = t770;

    // 0x1409856e6: or edi, eax
    *(bytes<0>*)<sym> = t771;

    // 0x1409856e8: mov dword ptr [rbx + r14], edi
    *(uint8_t*)0x7fff001fecbb = t772;
    *(uint8_t*)0x7fff001fecba = t773;
    *(uint8_t*)0x7fff001fecb9 = t774;
    *(uint32_t*)0x7fff001fecb8 = v5236;

    // 0x14098573e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = v5245;
    *(uint8_t*)0x7fff001fece2 = v5246;
    *(uint8_t*)0x7fff001fece1 = v5247;
    *(uint64_t*)0x7fff001fece0 = v5319;

    // 0x1409857bb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedfb = v5245;
    *(uint8_t*)0x7fff001fedfa = v5246;
    *(uint8_t*)0x7fff001fedf9 = v5247;
    *(uint64_t*)0x7fff001fedf8 = v5460;

    // 0x1409857f7: cmp rbx, rax
    *(bytes<0>*)<sym> = t775;

    // 0x1409857fa: adc ecx, r10d
    *(bytes<0>*)<sym> = t776;

    // 0x14098586e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf3 = v5245;
    *(uint8_t*)0x7fff001fedf2 = v5246;
    *(uint8_t*)0x7fff001fedf1 = v5247;
    *(uint64_t*)0x7fff001fedf0 = v5665;

    // 0x140985882: cmp r8, rax
    *(bytes<0>*)<sym> = t777;

    // 0x140985885: adc ecx, r10d
    *(bytes<0>*)<sym> = t778;

    // 0x140985895: imul esi, dword ptr [rbp - 0x48], 0x89304ac3
    *(bytes<0>*)<sym> = t779;

    // 0x14098589e: and ecx, esi
    *(bytes<0>*)<sym> = t780;

    // 0x1409858a0: lea eax, [rdx + rsi]
    *(bytes<0>*)<sym> = t781;

    // 0x1409858a6: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t782;
    *(uint8_t*)0x7fff001fecee = t783;
    *(uint8_t*)0x7fff001feced = t784;
    *(uint8_t*)0x7fff001fecec = t785;
    *(uint8_t*)0x7fff001feceb = t786;
    *(uint8_t*)0x7fff001fecea = t787;
    *(uint8_t*)0x7fff001fece9 = t788;
    *(uint64_t*)0x7fff001fece8 = v5752;

    // 0x1409858af: sub eax, ecx
    *(bytes<0>*)<sym> = t789;

    // 0x1409858b1: sub eax, ecx
    *(bytes<0>*)<sym> = t790;

    // 0x1409858bf: and edi, r13d
    *(bytes<0>*)<sym> = t791;

    // 0x1409858c2: and esi, r13d
    *(bytes<0>*)<sym> = t792;

    // 0x1409858c5: shr edx, 0x15
    *(bytes<0>*)<sym> = t793;

    // 0x1409858cb: shr ebx, 0x15
    *(bytes<0>*)<sym> = t794;

    // 0x1409858ce: shr ecx, 0x14
    *(bytes<0>*)<sym> = t795;

    // 0x1409858d1: and eax, r13d
    *(bytes<0>*)<sym> = t796;

    // 0x1409858d4: cmp esi, eax
    *(bytes<0>*)<sym> = t797;

    // 0x1409858da: cmp esi, edi
    *(bytes<0>*)<sym> = t798;

    // 0x1409858df: sub ebx, ecx
    *(bytes<0>*)<sym> = t799;

    // 0x1409858e1: shl ebx, 0x15
    *(bytes<0>*)<sym> = t800;

    // 0x1409858e4: or ebx, eax
    *(bytes<0>*)<sym> = t801;

    // 0x1409858e6: mov dword ptr [r8 + r10], ebx
    *(uint8_t*)0x7fff001fecbb = t802;
    *(uint8_t*)0x7fff001fecba = t803;
    *(uint8_t*)0x7fff001fecb9 = t804;
    *(uint32_t*)0x7fff001fecb8 = v5909;

    // 0x14098591c: and r9d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t805;

    // 0x14098594e: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x7fff001fecbf = 0x1b;
    *(uint8_t*)0x7fff001fecbe = 0xd5;
    *(uint8_t*)0x7fff001fecbd = 0xcf;
    *(uint8_t*)0x7fff001fecbc = 0x3f;
    *(uint8_t*)0x7fff001fecbb = 0x3f;
    *(uint8_t*)0x7fff001fecba = 0x56;
    *(uint8_t*)0x7fff001fecb9 = 0x67;
    *(uint64_t*)0x7fff001fecb8 = v5994;

    // 0x1409859ad: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v6137;

    // 0x140985a1d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6260;

    // 0x140985a2e: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6293;

    // 0x140985a42: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6310;

    // 0x140985a90: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140985a96: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x140985a9c: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140985b01: cmp qword ptr [rbp - 0x30], rdi
    *(bytes<0>*)<sym> = v6260;

    // 0x140985b09: cmp r10, rdi
    *(bytes<0>*)<sym> = v6337;

    // 0x140985b16: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140985b1d: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140985b4a: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140985b5e: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140985ba4: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140985baf: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140985bcb: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140985bd8: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140985bf3: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0xbf;
    *(uint8_t*)0x7fff001fee16 = 0x64;
    *(uint8_t*)0x7fff001fee15 = 0xae;
    *(uint8_t*)0x7fff001fee14 = 0xf4;
    *(uint8_t*)0x7fff001fee13 = 0x3f;
    *(uint8_t*)0x7fff001fee12 = 0x9f;
    *(uint8_t*)0x7fff001fee11 = 0x3b;
    *(uint64_t*)0x7fff001fee10 = v7004;

    // 0x140985c8a: mov ecx, edi
    *(bytes<0>*)<sym> = t806;

    // 0x140985cb8: mov ecx, edi
    *(bytes<0>*)<sym> = t807;

    // 0x140985ce4: mov ecx, edi
    *(bytes<0>*)<sym> = t808;

    // 0x140985cfa: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t809;
    *(uint8_t*)0x7fff001fee26 = t810;
    *(uint8_t*)0x7fff001fee25 = t811;
    *(uint8_t*)0x7fff001fee24 = t812;
    *(uint8_t*)0x7fff001fee23 = t813;
    *(uint8_t*)0x7fff001fee22 = t814;
    *(uint8_t*)0x7fff001fee21 = t815;
    *(uint64_t*)0x7fff001fee20 = v7297;

    // 0x140985d20: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7348;

    // 0x140985d47: mov ecx, edi
    *(bytes<0>*)<sym> = t816;

    // 0x140985d68: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7440;

    // 0x140985d9a: mov ecx, edi
    *(bytes<0>*)<sym> = t817;

    // 0x140985dad: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0xbf;
    *(uint8_t*)0x7fff001ff00e = 0x64;
    *(uint8_t*)0x7fff001ff00d = 0xae;
    *(uint8_t*)0x7fff001ff00c = 0xf4;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0x9f;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v7098;

    // 0x140985dc7: cmp r15, rax
    *(bytes<0>*)<sym> = t818;

    // 0x140985dcd: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7564;

    // 0x140985dd9: and eax, edx
    *(bytes<0>*)<sym> = t819;

    // 0x140985e03: mov ecx, esi
    *(bytes<0>*)<sym> = t820;

    // 0x140985e19: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t821;
    *(uint8_t*)0x7fff001fed8e = t822;
    *(uint8_t*)0x7fff001fed8d = t823;
    *(uint8_t*)0x7fff001fed8c = t824;
    *(uint8_t*)0x7fff001fed8b = t825;
    *(uint8_t*)0x7fff001fed8a = t826;
    *(uint8_t*)0x7fff001fed89 = t827;
    *(uint64_t*)0x7fff001fed88 = v7645;

    // 0x140985e27: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t828;
    *(uint8_t*)0x7fff001feda6 = t829;
    *(uint8_t*)0x7fff001feda5 = t830;
    *(uint8_t*)0x7fff001feda4 = t831;
    *(uint8_t*)0x7fff001feda3 = t832;
    *(uint8_t*)0x7fff001feda2 = t833;
    *(uint8_t*)0x7fff001feda1 = t834;
    *(uint64_t*)0x7fff001feda0 = v7582;

    // 0x140985e76: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t835;
    *(uint8_t*)0x7fff001fed96 = t836;
    *(uint8_t*)0x7fff001fed95 = t837;
    *(uint8_t*)0x7fff001fed94 = t838;
    *(uint8_t*)0x7fff001fed93 = t839;
    *(uint8_t*)0x7fff001fed92 = t840;
    *(uint8_t*)0x7fff001fed91 = t841;
    *(uint64_t*)0x7fff001fed90 = v7750;

    // 0x140985ea1: mov ecx, esi
    *(bytes<0>*)<sym> = t842;

    // 0x140985f07: mov ecx, edx
    *(bytes<0>*)<sym> = t843;

    // 0x140985f1d: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t844;
    *(uint8_t*)0x7fff001fed5e = t845;
    *(uint8_t*)0x7fff001fed5d = t846;
    *(uint8_t*)0x7fff001fed5c = t847;
    *(uint8_t*)0x7fff001fed5b = t848;
    *(uint8_t*)0x7fff001fed5a = t849;
    *(uint8_t*)0x7fff001fed59 = t850;
    *(uint64_t*)0x7fff001fed58 = v7928;

    // 0x140985ffd: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t851;
    *(uint8_t*)0x7fff001fed66 = t852;
    *(uint8_t*)0x7fff001fed65 = t853;
    *(uint8_t*)0x7fff001fed64 = t854;
    *(uint8_t*)0x7fff001fed63 = t855;
    *(uint8_t*)0x7fff001fed62 = t856;
    *(uint8_t*)0x7fff001fed61 = t857;
    *(uint64_t*)0x7fff001fed60 = v8168;

    // 0x14098605d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t858;
    *(uint8_t*)0x7fff001fed56 = t859;
    *(uint8_t*)0x7fff001fed55 = t860;
    *(uint8_t*)0x7fff001fed54 = t861;
    *(uint8_t*)0x7fff001fed53 = t862;
    *(uint8_t*)0x7fff001fed52 = t863;
    *(uint8_t*)0x7fff001fed51 = t864;
    *(uint64_t*)0x7fff001fed50 = v8310;

    // 0x14098606b: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t858;
    *(uint8_t*)0x7fff001fee46 = t859;
    *(uint8_t*)0x7fff001fee45 = t860;
    *(uint8_t*)0x7fff001fee44 = t861;
    *(uint8_t*)0x7fff001fee43 = t862;
    *(uint8_t*)0x7fff001fee42 = t863;
    *(uint8_t*)0x7fff001fee41 = t864;
    *(uint64_t*)0x7fff001fee40 = v8310;

    // 0x14098606e: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t865;
    *(uint8_t*)0x7fff001fee4e = t866;
    *(uint8_t*)0x7fff001fee4d = t867;
    *(uint8_t*)0x7fff001fee4c = t868;
    *(uint8_t*)0x7fff001fee4b = t869;
    *(uint8_t*)0x7fff001fee4a = t870;
    *(uint8_t*)0x7fff001fee49 = t871;
    *(uint64_t*)0x7fff001fee48 = v8298;

    // 0x1409860c6: mov edi, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t872;

    // 0x140986101: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t873;
    *(uint8_t*)0x7fff001fee76 = t874;
    *(uint8_t*)0x7fff001fee75 = t875;
    *(uint8_t*)0x7fff001fee74 = t876;
    *(uint8_t*)0x7fff001fee73 = t877;
    *(uint8_t*)0x7fff001fee72 = t878;
    *(uint8_t*)0x7fff001fee71 = t879;
    *(uint64_t*)0x7fff001fee70 = v8511;

    // 0x14098610c: mov qword ptr [rcx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t880;
    *(uint8_t*)0x7fff001feece = t881;
    *(uint8_t*)0x7fff001feecd = t882;
    *(uint8_t*)0x7fff001feecc = t883;
    *(uint8_t*)0x7fff001feecb = t884;
    *(uint8_t*)0x7fff001feeca = t885;
    *(uint8_t*)0x7fff001feec9 = t886;
    *(uint64_t*)0x7fff001feec8 = v8530;

    // 0x140986161: mov ebx, r11d
    *(bytes<0>*)<sym> = t887;

    // 0x140986164: or ebx, r10d
    *(bytes<0>*)<sym> = t888;

    // 0x140986167: cmp rdi, r9
    *(bytes<0>*)<sym> = t889;

    // 0x14098616a: adc r11d, r10d
    *(bytes<0>*)<sym> = t890;

    // 0x140986170: cmp rdi, rdx
    *(bytes<0>*)<sym> = t891;

    // 0x140986173: sbb r11d, ebx
    *(bytes<0>*)<sym> = t892;

    // 0x1409861a2: add qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t893;
    *(uint8_t*)0x7fff001fed4e = t894;
    *(uint8_t*)0x7fff001fed4d = t895;
    *(uint8_t*)0x7fff001fed4c = t896;
    *(uint8_t*)0x7fff001fed4b = t897;
    *(uint8_t*)0x7fff001fed4a = t898;
    *(uint8_t*)0x7fff001fed49 = t899;
    *(uint64_t*)0x7fff001fed48 = t476;

    // 0x1409861ac: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t900;
    *(uint8_t*)0x7fff001fedfe = t901;
    *(uint8_t*)0x7fff001fedfd = t902;
    *(uint8_t*)0x7fff001fedfc = t903;
    *(uint8_t*)0x7fff001fedfb = t904;
    *(uint8_t*)0x7fff001fedfa = t905;
    *(uint8_t*)0x7fff001fedf9 = t906;
    *(uint64_t*)0x7fff001fedf8 = v8738;

    // 0x1409861b7: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t907;
    *(uint8_t*)0x7fff001fed6e = t908;
    *(uint8_t*)0x7fff001fed6d = t909;
    *(uint8_t*)0x7fff001fed6c = t910;
    *(uint8_t*)0x7fff001fed6b = t911;
    *(uint8_t*)0x7fff001fed6a = t912;
    *(uint8_t*)0x7fff001fed69 = t913;
    *(uint64_t*)0x7fff001fed68 = v8765;

    // 0x1409861ea: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t914;
    *(uint8_t*)0x7fff001fed76 = t915;
    *(uint8_t*)0x7fff001fed75 = t916;
    *(uint8_t*)0x7fff001fed74 = t917;
    *(uint8_t*)0x7fff001fed73 = t918;
    *(uint8_t*)0x7fff001fed72 = t919;
    *(uint8_t*)0x7fff001fed71 = t920;
    *(uint64_t*)0x7fff001fed70 = v8804;

    // 0x1409861fd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t921;
    *(uint8_t*)0x7fff001fed7e = t922;
    *(uint8_t*)0x7fff001fed7d = t923;
    *(uint8_t*)0x7fff001fed7c = t924;
    *(uint8_t*)0x7fff001fed7b = t925;
    *(uint8_t*)0x7fff001fed7a = t926;
    *(uint8_t*)0x7fff001fed79 = t927;
    *(uint64_t*)0x7fff001fed78 = v8827;

    // 0x140986224: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t928;
    *(uint8_t*)0x7fff001fedf6 = t929;
    *(uint8_t*)0x7fff001fedf5 = t930;
    *(uint8_t*)0x7fff001fedf4 = t931;
    *(uint8_t*)0x7fff001fedf3 = t932;
    *(uint8_t*)0x7fff001fedf2 = t933;
    *(uint8_t*)0x7fff001fedf1 = t934;
    *(uint64_t*)0x7fff001fedf0 = v8868;

    // 0x140986265: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t935;
    *(uint8_t*)0x7fff001fedee = t936;
    *(uint8_t*)0x7fff001feded = t937;
    *(uint8_t*)0x7fff001fedec = t938;
    *(uint8_t*)0x7fff001fedeb = t939;
    *(uint8_t*)0x7fff001fedea = t940;
    *(uint8_t*)0x7fff001fede9 = t941;
    *(uint64_t*)0x7fff001fede8 = v8941;

    // 0x14098626d: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t942;
    *(uint8_t*)0x7fff001fee26 = t943;
    *(uint8_t*)0x7fff001fee25 = t944;
    *(uint8_t*)0x7fff001fee24 = t945;
    *(uint8_t*)0x7fff001fee23 = t946;
    *(uint8_t*)0x7fff001fee22 = t947;
    *(uint8_t*)0x7fff001fee21 = t948;
    *(uint64_t*)0x7fff001fee20 = v8956;

    // 0x140986290: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t949;
    *(uint8_t*)0x7fff001fed86 = t950;
    *(uint8_t*)0x7fff001fed85 = t951;
    *(uint8_t*)0x7fff001fed84 = t952;
    *(uint8_t*)0x7fff001fed83 = t953;
    *(uint8_t*)0x7fff001fed82 = t954;
    *(uint8_t*)0x7fff001fed81 = t955;
    *(uint64_t*)0x7fff001fed80 = v8987;

    // 0x1409862ab: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t956;
    *(uint8_t*)0x7fff001fede6 = t957;
    *(uint8_t*)0x7fff001fede5 = t958;
    *(uint8_t*)0x7fff001fede4 = t959;
    *(uint8_t*)0x7fff001fede3 = t960;
    *(uint8_t*)0x7fff001fede2 = t961;
    *(uint8_t*)0x7fff001fede1 = t962;
    *(uint64_t*)0x7fff001fede0 = v9020;

    // 0x1409862cb: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9050;

    // 0x1409862f2: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9085;

    // 0x140986345: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t963;
    *(uint8_t*)0x7fff001fee1e = t964;
    *(uint8_t*)0x7fff001fee1d = t965;
    *(uint8_t*)0x7fff001fee1c = t966;
    *(uint8_t*)0x7fff001fee1b = t967;
    *(uint8_t*)0x7fff001fee1a = t968;
    *(uint8_t*)0x7fff001fee19 = t969;
    *(uint64_t*)0x7fff001fee18 = v9183;

    // 0x140986374: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t970;
    *(uint8_t*)0x7fff001fedb6 = t971;
    *(uint8_t*)0x7fff001fedb5 = t972;
    *(uint8_t*)0x7fff001fedb4 = t973;
    *(uint8_t*)0x7fff001fedb3 = t974;
    *(uint8_t*)0x7fff001fedb2 = t975;
    *(uint8_t*)0x7fff001fedb1 = t976;
    *(uint64_t*)0x7fff001fedb0 = v9242;

    // 0x140986391: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t977;
    *(uint8_t*)0x7fff001fedd6 = t978;
    *(uint8_t*)0x7fff001fedd5 = t979;
    *(uint8_t*)0x7fff001fedd4 = t980;
    *(uint8_t*)0x7fff001fedd3 = t981;
    *(uint8_t*)0x7fff001fedd2 = t982;
    *(uint8_t*)0x7fff001fedd1 = t983;
    *(uint64_t*)0x7fff001fedd0 = v9289;

    // 0x1409863a8: imul ecx, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t984;

    // 0x1409863bc: add r11d, ecx
    *(bytes<0>*)<sym> = t985;

    // 0x1409863bf: add r11d, 0x19924b1c
    *(bytes<0>*)<sym> = t986;

    // 0x1409863dc: shl r11d, cl
    *(bytes<0>*)<sym> = t987;

    // 0x1409863df: shr r13d, 0x1f
    *(bytes<0>*)<sym> = t988;

    // 0x1409863e3: or r11d, r13d
    *(bytes<0>*)<sym> = t989;

    // 0x14098642e: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t990;
    *(uint8_t*)0x7fff001fee2e = t991;
    *(uint8_t*)0x7fff001fee2d = t992;
    *(uint8_t*)0x7fff001fee2c = t993;
    *(uint8_t*)0x7fff001fee2b = t994;
    *(uint8_t*)0x7fff001fee2a = t995;
    *(uint8_t*)0x7fff001fee29 = t996;
    *(uint64_t*)0x7fff001fee28 = v9493;

    // 0x140986439: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t997;
    *(uint8_t*)0x7fff001fee26 = t998;
    *(uint8_t*)0x7fff001fee25 = t999;
    *(uint8_t*)0x7fff001fee24 = t1000;
    *(uint8_t*)0x7fff001fee23 = t1001;
    *(uint8_t*)0x7fff001fee22 = t1002;
    *(uint8_t*)0x7fff001fee21 = t1003;
    *(uint64_t*)0x7fff001fee20 = v9514;

    // 0x1409864aa: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9639;

    // 0x1409864d6: or qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t963;
    *(uint8_t*)0x7fff001fee1e = t964;
    *(uint8_t*)0x7fff001fee1d = t965;
    *(uint8_t*)0x7fff001fee1c = t966;
    *(uint8_t*)0x7fff001fee1b = t967;
    *(uint8_t*)0x7fff001fee1a = t968;
    *(uint8_t*)0x7fff001fee19 = t969;
    *(uint64_t*)0x7fff001fee18 = v9183;

    // 0x1409864e5: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9731;

    // 0x1409864ed: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9746;

    // 0x14098652b: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1004;
    *(uint8_t*)0x7fff001fef2e = t1005;
    *(uint8_t*)0x7fff001fef2d = t1006;
    *(uint8_t*)0x7fff001fef2c = t1007;
    *(uint8_t*)0x7fff001fef2b = t1008;
    *(uint8_t*)0x7fff001fef2a = t1009;
    *(uint8_t*)0x7fff001fef29 = t1010;
    *(uint64_t*)0x7fff001fef28 = v9824;

    // 0x140986563: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t1011;
    *(uint8_t*)0x7fff001fef36 = t1012;
    *(uint8_t*)0x7fff001fef35 = t1013;
    *(uint8_t*)0x7fff001fef34 = t1014;
    *(uint8_t*)0x7fff001fef33 = t1015;
    *(uint8_t*)0x7fff001fef32 = t1016;
    *(uint8_t*)0x7fff001fef31 = t1017;
    *(uint64_t*)0x7fff001fef30 = v9883;

    // 0x140986571: mov qword ptr [r10 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9902;

    // 0x14098657f: mov qword ptr [r10 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9915;

    // 0x1409865aa: mov qword ptr [r10 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t1018;
    *(uint8_t*)0x7fff001fef96 = t1019;
    *(uint8_t*)0x7fff001fef95 = t1020;
    *(uint8_t*)0x7fff001fef94 = t1021;
    *(uint8_t*)0x7fff001fef93 = t1022;
    *(uint8_t*)0x7fff001fef92 = t1023;
    *(uint8_t*)0x7fff001fef91 = t1024;
    *(uint64_t*)0x7fff001fef90 = v9944;

    // 0x1409865c9: mov qword ptr [r10 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t1025;
    *(uint8_t*)0x7fff001fef9e = t1026;
    *(uint8_t*)0x7fff001fef9d = t1027;
    *(uint8_t*)0x7fff001fef9c = t1028;
    *(uint8_t*)0x7fff001fef9b = t1029;
    *(uint8_t*)0x7fff001fef9a = t1030;
    *(uint8_t*)0x7fff001fef99 = t1031;
    *(uint64_t*)0x7fff001fef98 = v9975;

    // 0x140986602: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1032;
    *(uint8_t*)0x7fff001fefb6 = t1033;
    *(uint8_t*)0x7fff001fefb5 = t1034;
    *(uint8_t*)0x7fff001fefb4 = t1035;
    *(uint8_t*)0x7fff001fefb3 = t1036;
    *(uint8_t*)0x7fff001fefb2 = t1037;
    *(uint8_t*)0x7fff001fefb1 = t1038;
    *(uint64_t*)0x7fff001fefb0 = v10044;

    // 0x14098662b: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1039;
    *(uint8_t*)0x7fff001fefde = t1040;
    *(uint8_t*)0x7fff001fefdd = t1041;
    *(uint8_t*)0x7fff001fefdc = t1042;
    *(uint8_t*)0x7fff001fefdb = t1043;
    *(uint8_t*)0x7fff001fefda = t1044;
    *(uint8_t*)0x7fff001fefd9 = t1045;
    *(uint64_t*)0x7fff001fefd8 = v10093;

    // 0x14048b6a1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x14048b6a6;

    // 0x14048b6ae: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x14048b6b2;

    // 0xbf64aef43f9f3b5e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1046;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1046;

    // 0xbf64aef43f9f3b60: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1047;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1047;

    // 0xbf64aef43f9f3b62: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1048;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1048;

    // 0xbf64aef43f9f3b64: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1049;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1049;

    // 0xbf64aef43f9f3b66: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1050;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1050;

    // 0xbf64aef43f9f3b68: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1051;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1051;

    // 0xbf64aef43f9f3b6a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1052;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1052;

    // 0xbf64aef43f9f3b6c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1053;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1053;

    // 0xbf64aef43f9f3b6e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1054;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1054;

    // 0xbf64aef43f9f3b70: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1055;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1055;

    // 0xbf64aef43f9f3b72: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1056;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1056;

    // 0xbf64aef43f9f3b74: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1057;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1057;

    // 0xbf64aef43f9f3b76: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1058;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1058;

    // 0xbf64aef43f9f3b78: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1059;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1059;

    // 0xbf64aef43f9f3b7a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1060;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1060;

    // 0xbf64aef43f9f3b7c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1061;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1061;

    // 0xbf64aef43f9f3b7e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1062;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1062;

    // 0xbf64aef43f9f3b80: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1063;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1063;

    // 0xbf64aef43f9f3b82: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1064;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1064;

    // 0xbf64aef43f9f3b84: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1065;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1065;

    // 0xbf64aef43f9f3b86: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1066;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1066;

    // 0xbf64aef43f9f3b88: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1067;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1067;

    // 0xbf64aef43f9f3b8a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1068;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1068;

    // 0xbf64aef43f9f3b8c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1069;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1069;

    // 0xbf64aef43f9f3b8e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1070;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1070;

    // 0xbf64aef43f9f3b90: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1071;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1071;

    // 0xbf64aef43f9f3b92: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1072;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1072;

    // 0xbf64aef43f9f3b94: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1073;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1073;

    // 0xbf64aef43f9f3b96: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1074;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1074;

    // 0xbf64aef43f9f3b98: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1075;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1075;

    // 0xbf64aef43f9f3b9a: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1076;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1076;

    // 0xbf64aef43f9f3b9c: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1077;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1077;

    // 0xbf64aef43f9f3b9e: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1078;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1078;

    // 0xbf64aef43f9f3ba0: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1079;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1079;

    // 0xbf64aef43f9f3ba2: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1080;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1080;

    // 0xbf64aef43f9f3ba4: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1081;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1081;

    // 0xbf64aef43f9f3ba6: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1082;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1082;

    // 0xbf64aef43f9f3ba8: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1083;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1083;

    // 0xbf64aef43f9f3baa: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1084;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1084;

    // 0xbf64aef43f9f3bac: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1085;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1085;

    // 0xbf64aef43f9f3bae: add byte ptr [rax], al
    *(uint8_t*)0xbf64aef43f9f3b5e = t1086;
    *(uint8_t*)0xbf64aef43f9f3b5e = t1086;
```
