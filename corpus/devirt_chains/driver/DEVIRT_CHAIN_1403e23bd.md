# Devirtualized pseudocode — chain driver_1403e23bd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e23bd` |
| seed | `0x20c706aeb90f7a4b` |
| insns_emulated | `1439` |
| expected_insns | `1378` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404139be` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1244 |
| raw mem_writes | 1795 |
| stmts after lifting | 3039 |
| constant-only writes before fold | 1381 |
| constant-only writes after fold  | 1381 |
| byte-stores coalesced | 186 |
| stmts killed by DCE | 969 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2990 - v2833)
    t2 = (v3205 + v3184)
    t3 = (v3238 - v3215)
    t4 = (v3254 + v3215)
    t5 = (v3475 ^ v3471)
    t6 = (v3477 * v3471)
    t7 = (v3488 >> 0x3c)
    t8 = (v3497 >> 0x20)
    t9 = (v3499 >> (zext<64>(extract<7:0>(v3490)) & 0x3f))
   t10 = (v3506 ^ v3484)
   t11 = (v3522 ^ v3520)
   t12 = (v3524 * v3520)
   t13 = (v3535 >> 0x3c)
   t14 = (v3544 >> 0x20)
   t15 = (v3546 >> (zext<64>(extract<7:0>(v3537)) & 0x3f))
   t16 = (v3513 * v3471)
   t17 = (v3553 ^ v3531)
   t18 = (v3564 * v3520)
   t19 = (v3571 ^ v3560)
   t20 = (v3584 ^ v3582)
   t21 = (v3586 * v3582)
   t22 = (v3597 >> 0x3c)
   t23 = (v3606 >> 0x20)
   t24 = (v3608 >> (zext<64>(extract<7:0>(v3599)) & 0x3f))
   t25 = (v3622 + v3575)
   t26 = (v3615 ^ v3593)
   t27 = (v3632 * v3582)
   t28 = (v3639 ^ v3560)
   t29 = (v3650 ^ v3643)
   t30 = (v3661 ^ v3659)
   t31 = (v3663 * v3659)
   t32 = (v3674 >> 0x3c)
   t33 = (v3683 >> 0x20)
   t34 = (v3685 >> (zext<64>(extract<7:0>(v3676)) & 0x3f))
   t35 = (v3692 ^ v3670)
   t36 = (v3699 * v3659)
   t37 = (v3706 ^ v3560)
   t38 = (v3717 ^ v3710)
   t39 = (v3719 | v3652)
   t40 = concat(0x0, ((v3738 == 1) ? 0x1 : 0x0))
   t41 = (v3744 ^ v3742)
   t42 = (v3746 * v3742)
   t43 = (v3757 >> 0x3c)
   t44 = (v3766 >> 0x20)
   t45 = (v3768 >> (zext<64>(extract<7:0>(v3759)) & 0x3f))
   t46 = (v3775 ^ v3753)
   t47 = (v3782 * v3742)
   t48 = (v3789 ^ v3560)
   t49 = concat(0x0, ((v3815 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3819)
   t51 = (v3820 * v3624)
   t52 = (v3833 ^ v3831)
   t53 = (v3835 * v3831)
   t54 = (v3846 >> 0x3c)
   t55 = (v3855 >> 0x20)
   t56 = (v3857 >> (zext<64>(extract<7:0>(v3848)) & 0x3f))
   t57 = (v3873 ^ v3871)
   t58 = (v3875 * v3871)
   t59 = (v3886 >> 0x3c)
   t60 = (v3895 >> 0x20)
   t61 = (v3897 >> (zext<64>(extract<7:0>(v3888)) & 0x3f))
   t62 = (v3864 ^ v3842)
   t63 = (v3911 * v3831)
   t64 = (v3904 ^ v3882)
   t65 = (v3922 * v3871)
   t66 = (v3929 ^ v3918)
   t67 = (v3940 ^ v3933)
   t68 = (v3951 ^ v3949)
   t69 = (v3953 * v3949)
   t70 = (v3964 >> 0x3c)
   t71 = (v3973 >> 0x20)
   t72 = (v3975 >> (zext<64>(extract<7:0>(v3966)) & 0x3f))
   t73 = (v3982 ^ v3960)
   t74 = (v3989 * v3949)
   t75 = (v3996 ^ v3918)
   t76 = (v4007 ^ v4000)
   t77 = (v4036 - v3827)
   t78 = (v4009 | v3942)
   t79 = concat(extract<63:8>(v4000), ((v4055 == 1) ? 0x1 : 0x0))
   t80 = (v4061 ^ v4059)
   t81 = (v4063 * v4059)
   t82 = (v4074 >> 0x3c)
   t83 = (v4083 >> 0x20)
   t84 = (v4085 >> (zext<64>(extract<7:0>(v4076)) & 0x3f))
   t85 = (v4092 ^ v4070)
   t86 = (v4099 * v4059)
   t87 = concat(0x0, (0x1 & ((v4055 == 1) ? 0x1 : 0x0)))
   t88 = (v4106 ^ v3918)
   t89 = concat(0x0, ((v4139 == 1) ? 0x1 : 0x0))
   t90 = (v3007 ^ v4145)
   t91 = (v4147 * v4145)
   t92 = (v4158 >> 0x3c)
   t93 = (v4167 >> 0x20)
   t94 = (v4169 >> (zext<64>(extract<7:0>(v4160)) & 0x3f))
   t95 = zext<?>(v4184)
   t96 = zext<?>(v4187)
   t97 = (v4176 ^ v4154)
   t98 = (v4206 * v4145)
   t99 = (v4213 ^ v3918)
  t100 = (v4046 + v3827)
  t101 = (v4243 - v4235)
  t102 = (v4253 + v4245)
  t103 = (v4255 * v4188)
  t104 = (v4263 + v4235)
  t105 = (v4279 ^ v4277)
  t106 = (v4281 * v4277)
  t107 = (v4292 >> 0x3c)
  t108 = (v4301 >> 0x20)
  t109 = (v4303 >> (zext<64>(extract<7:0>(v4294)) & 0x3f))
  t110 = (v4319 ^ v4317)
  t111 = (v4321 * v4317)
  t112 = (v4332 >> 0x3c)
  t113 = (v4341 >> 0x20)
  t114 = (v4343 >> (zext<64>(extract<7:0>(v4334)) & 0x3f))
  t115 = (v4310 ^ v4288)
  t116 = (v4357 * v4277)
  t117 = (v4350 ^ v4328)
  t118 = (v4368 * v4317)
  t119 = (v4364 ^ v4375)
  t120 = (v4386 ^ v4379)
  t121 = (v4397 ^ v4395)
  t122 = (v4399 * v4395)
  t123 = (v4410 >> 0x3c)
  t124 = (v4419 >> 0x20)
  t125 = (v4421 >> (zext<64>(extract<7:0>(v4412)) & 0x3f))
  t126 = (v4428 ^ v4406)
  t127 = (v4435 * v4395)
  t128 = (v4442 ^ v4375)
  t129 = (v4453 ^ v4446)
  t130 = (v4484 - v4275)
  t131 = (v4455 | v4388)
  t132 = concat(0x0, ((v4518 == 1) ? 0x1 : 0x0))
  t133 = (v4524 ^ v4522)
  t134 = (v4526 * v4522)
  t135 = (v4537 >> 0x3c)
  t136 = (v4546 >> 0x20)
  t137 = (v4548 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
  t138 = (v4555 ^ v4533)
  t139 = (v4586 * v4522)
  t140 = (v4593 ^ v4375)
  t141 = concat(0x0, ((v4612 == 1) ? 0x1 : 0x0))
  t142 = (v3473 ^ v4638)
  t143 = (v4640 * v4638)
  t144 = (v4651 >> 0x3c)
  t145 = (v4660 >> 0x20)
  t146 = (v4662 >> (zext<64>(extract<7:0>(v4653)) & 0x3f))
  t147 = (v4669 ^ v4647)
  t148 = (v4676 * v4638)
  t149 = (v4683 ^ v4375)
  t150 = (v4694 - v4275)
  t151 = (v4738 + v4717)
  t152 = (v5002 - v4994)
  t153 = (v5216 - v4275)
  t154 = (v5255 + v5247)
  t155 = (v4994 + v5265)
  t156 = (v5283 + v5275)
  t157 = (v5327 - v5320)
  t158 = (v5337 + v5329)
  t159 = (v5374 + v4687)
  t160 = (v5414 + v5406)
  t161 = (v5484 | v5460)
  t162 = (v5339 * v5491)
  t163 = (v5448 + v5498)
  t164 = (v5536 + v2940)
  t165 = (v5460 | v5482)
  t166 = (v5546 * v5538)
  t167 = (v5557 - v5553)
  t168 = (v5553 + v3032)
  t169 = (v5631 * v5491)
  t170 = (v5653 + v5639)
  t171 = (v5769 + v4217)
  t172 = (v5771 * v5482)
  t173 = (v5366 + v5781)
  t174 = (v5779 | v5458)
  t175 = (v5811 * v5804)
  t176 = (v5819 * v5804)
  t177 = (v5831 + v5827)
  t178 = (v5855 + v5853)
  t179 = (v5813 + v2992)
  t180 = (v5893 + v5885)
  t181 = (v5895 + v5297)
  t182 = zext<?>(v6009)
  t183 = zext<?>(v6070)
  t184 = zext<?>(v6161)
  t185 = zext<?>(v6222)
  t186 = zext<?>(v6253)
  t187 = zext<?>(v6284)
  t188 = zext<?>(v6465)
  t189 = zext<?>(v6556)
  t190 = zext<?>(v6617)
  t191 = zext<?>(v6708)
  t192 = (v6761 + v6759)
  t193 = (v6782 + v6759)
  t194 = (v6763 + 0x140003dc3)
  t195 = (v6811 + v6803)
  t196 = (v6877 ^ v6875)
  t197 = concat(extract<63:8>(v6803), ((v6890 == 1) ? 0x1 : 0x0))
  t198 = concat(0x0, (((~(v6909) & ~(v6913)) == 1) ? 0x1 : 0x0))
  t199 = (v6929 - v6879)
  t200 = (v6939 + v6931)
  t201 = (v6941 * v6915)
  t202 = (v6879 + v6873)
  t203 = (v6953 + v6949)
  t204 = (v6969 ^ v6875)
  t205 = (v6978 - v6971)
  t206 = (v6988 - v6873)
  t207 = (v7064 + v6971)
  t208 = (v7091 ^ v6875)
  t209 = (v7100 + v7093)
  t210 = (v7121 ^ v6875)
  t211 = (v7130 - v7123)
  t212 = (v7146 + v7138)
  t213 = (v7148 * v6915)
  t214 = (v7123 + v7032)
  t215 = (v7160 + v7156)
  t216 = (v6990 + v6921)
  t217 = (v7198 * v6915)
  t218 = (v7215 ^ v6875)
  t219 = (v7030 - v6873)
  t220 = (v7243 - v7217)
  t221 = (v7245 + v7224)
  t222 = (v7253 * v6915)
  t223 = concat(0x0, (((~(v7270) & ~(v7274)) == 1) ? 0x1 : 0x0))
  t224 = (v7245 + v6921)
  t225 = (v7278 - v7255)
  t226 = (v7217 + v6873)
  t227 = (v7294 + v7255)
  t228 = (v7286 * v7276)
  t229 = (v7313 + v7321)
  t230 = (v7357 ^ v6875)
  t231 = (v7366 ^ v6875)
  t232 = (v7368 - v7032)
  t233 = (v7375 - v7359)
  t234 = (v7391 + v7383)
  t235 = (v7359 + v7032)
  t236 = (v7409 + v7401)
  t237 = (v7393 * v6915)
  t238 = (v7411 + v7419)
  t239 = (v7442 ^ v6875)
  t240 = (v6921 - v7444)
  t241 = (v7461 + v7453)
  t242 = concat(extract<63:8>(v6803), (((v6890 == 1) ? 0x1 : 0x0) | (((~(v7270) & ~(v7274)) == 1) ? 0x1 : 0x0)))
  t243 = zext<?>(v7479)
  t244 = (v7480 * v7463)
  t245 = (v7444 + v6873)
  t246 = (v7486 + v7482)
  t247 = (v7517 ^ v7513)
  t248 = (v7519 * v7513)
  t249 = (v7530 >> 0x3c)
  t250 = (v7539 >> 0x20)
  t251 = (v7541 >> (zext<64>(extract<7:0>(v7532)) & 0x3f))
  t252 = (v7548 ^ v7526)
  t253 = (v7564 ^ v7562)
  t254 = (v7566 * v7562)
  t255 = (v7577 >> 0x3c)
  t256 = (v7586 >> 0x20)
  t257 = (v7588 >> (zext<64>(extract<7:0>(v7579)) & 0x3f))
  t258 = (v7555 * v7513)
  t259 = (v7595 ^ v7573)
  t260 = (v7606 * v7562)
  t261 = (v7613 ^ v7602)
  t262 = (v7626 ^ v7624)
  t263 = (v7628 * v7624)
  t264 = (v7639 >> 0x3c)
  t265 = (v7648 >> 0x20)
  t266 = (v7650 >> (zext<64>(extract<7:0>(v7641)) & 0x3f))
  t267 = (v7664 + v7617)
  t268 = (v7657 ^ v7635)
  t269 = (v7674 * v7624)
  t270 = (v7681 ^ v7602)
  t271 = (v7692 ^ v7685)
  t272 = (v7703 ^ v7701)
  t273 = (v7705 * v7701)
  t274 = (v7716 >> 0x3c)
  t275 = (v7725 >> 0x20)
  t276 = (v7727 >> (zext<64>(extract<7:0>(v7718)) & 0x3f))
  t277 = (v7734 ^ v7712)
  t278 = (v7741 * v7701)
  t279 = (v7748 ^ v7602)
  t280 = (v7759 ^ v7752)
  t281 = (v7761 | v7694)
  t282 = concat(0x0, ((v7780 == 1) ? 0x1 : 0x0))
  t283 = (v7786 ^ v7784)
  t284 = (v7788 * v7784)
  t285 = (v7799 >> 0x3c)
  t286 = (v7808 >> 0x20)
  t287 = (v7810 >> (zext<64>(extract<7:0>(v7801)) & 0x3f))
  t288 = (v7817 ^ v7795)
  t289 = (v7824 * v7784)
  t290 = (v7831 ^ v7602)
  t291 = concat(0x0, ((v7857 == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v7861)
  t293 = (v7862 * v7666)
  t294 = (v7875 ^ v7873)
  t295 = (v7877 * v7873)
  t296 = (v7888 >> 0x3c)
  t297 = (v7897 >> 0x20)
  t298 = (v7899 >> (zext<64>(extract<7:0>(v7890)) & 0x3f))
  t299 = (v7915 ^ v7913)
  t300 = (v7917 * v7913)
  t301 = (v7928 >> 0x3c)
  t302 = (v7937 >> 0x20)
  t303 = (v7939 >> (zext<64>(extract<7:0>(v7930)) & 0x3f))
  t304 = (v7906 ^ v7884)
  t305 = (v7953 * v7873)
  t306 = (v7946 ^ v7924)
  t307 = (v7964 * v7913)
  t308 = (v7971 ^ v7960)
  t309 = (v7982 ^ v7975)
  t310 = (v7993 ^ v7991)
  t311 = (v7995 * v7991)
  t312 = (v8006 >> 0x3c)
  t313 = (v8015 >> 0x20)
  t314 = (v8017 >> (zext<64>(extract<7:0>(v8008)) & 0x3f))
  t315 = (v8024 ^ v8002)
  t316 = (v8031 * v7991)
  t317 = (v8038 ^ v7960)
  t318 = (v8049 ^ v8042)
  t319 = zext<?>(v8058)
  t320 = zext<?>(v8061)
  t321 = (v8080 - v7869)
  t322 = (v8082 * v8062)
  t323 = (v8051 | v7984)
  t324 = concat(extract<63:8>(v8042), ((v8099 == 1) ? 0x1 : 0x0))
  t325 = (v8105 ^ v8103)
  t326 = (v8107 * v8103)
  t327 = (v8118 >> 0x3c)
  t328 = (v8127 >> 0x20)
  t329 = (v8129 >> (zext<64>(extract<7:0>(v8120)) & 0x3f))
  t330 = (v8136 ^ v8114)
  t331 = (v8143 * v8103)
  t332 = concat(0x0, ((((~(v6909) & ~(v6913)) == 1) ? 0x1 : 0x0) & ((v8099 == 1) ? 0x1 : 0x0)))
  t333 = (v8150 ^ v7960)
  t334 = concat(0x0, ((v8183 == 1) ? 0x1 : 0x0))
  t335 = (v7047 ^ v8189)
  t336 = (v8191 * v8189)
  t337 = (v8202 >> 0x3c)
  t338 = (v8211 >> 0x20)
  t339 = (v8213 >> (zext<64>(extract<7:0>(v8204)) & 0x3f))
  t340 = zext<?>(v8228)
  t341 = zext<?>(v8231)
  t342 = (v8220 ^ v8198)
  t343 = (v8250 * v8189)
  t344 = (v8257 ^ v7960)
  t345 = (v8090 + v7869)
  t346 = (v8287 - v8279)
  t347 = (v8297 + v8289)
  t348 = (v8299 * v8232)
  t349 = (v8307 + v8279)
  t350 = (v8323 ^ v8321)
  t351 = (v8325 * v8321)
  t352 = (v8336 >> 0x3c)
  t353 = (v8345 >> 0x20)
  t354 = (v8347 >> (zext<64>(extract<7:0>(v8338)) & 0x3f))
  t355 = (v8363 ^ v8361)
  t356 = (v8365 * v8361)
  t357 = (v8376 >> 0x3c)
  t358 = (v8385 >> 0x20)
  t359 = (v8387 >> (zext<64>(extract<7:0>(v8378)) & 0x3f))
  t360 = (v8354 ^ v8332)
  t361 = (v8401 * v8321)
  t362 = (v8394 ^ v8372)
  t363 = (v8412 * v8361)
  t364 = (v8408 ^ v8419)
  t365 = (v8430 ^ v8423)
  t366 = (v8441 ^ v8439)
  t367 = (v8443 * v8439)
  t368 = (v8454 >> 0x3c)
  t369 = (v8463 >> 0x20)
  t370 = (v8465 >> (zext<64>(extract<7:0>(v8456)) & 0x3f))
  t371 = (v8472 ^ v8450)
  t372 = (v8479 * v8439)
  t373 = (v8486 ^ v8419)
  t374 = (v8497 ^ v8490)
  t375 = zext<?>(v8506)
  t376 = concat(extract<63:8>(v8507), (extract<7:0>(v7451) & (((~(v7270) & ~(v7274)) == 1) ? 0x1 : 0x0)))
  t377 = (v8529 - v8319)
  t378 = zext<?>(v8540)
  t379 = (v8531 * v8541)
  t380 = (v8499 | v8432)
  t381 = concat(extract<63:8>(v8541), ((v8565 == 1) ? 0x1 : 0x0))
  t382 = (v8571 ^ v8569)
  t383 = (v8573 * v8569)
  t384 = (v8584 >> 0x3c)
  t385 = (v8593 >> 0x20)
  t386 = (v8595 >> (zext<64>(extract<7:0>(v8586)) & 0x3f))
  t387 = concat(extract<63:8>(v8541), (((v8565 == 1) ? 0x1 : 0x0) & (((~(v7270) & ~(v7274)) == 1) ? 0x1 : 0x0)))
  t388 = (v8602 ^ v8580)
  t389 = (v8633 * v8569)
  t390 = (v8640 ^ v8419)
  t391 = concat(0x0, ((v8659 == 1) ? 0x1 : 0x0))
  t392 = zext<?>(v8666)
  t393 = zext<?>(v8669)
  t394 = (v7515 ^ v8688)
  t395 = (v8690 * v8688)
  t396 = (v8701 >> 0x3c)
  t397 = (v8710 >> 0x20)
  t398 = (v8712 >> (zext<64>(extract<7:0>(v8703)) & 0x3f))
  t399 = (v8719 ^ v8697)
  t400 = (v8726 * v8688)
  t401 = (v8733 ^ v8419)
  t402 = (v8744 - v8319)
  t403 = (v8759 - v8558)
  t404 = (v8788 + v8767)
  t405 = (v8790 * v8670)
  t406 = (v8831 ^ v8827)
  t407 = (v8833 * v8827)
  t408 = (v8844 >> 0x3c)
  t409 = (v8853 >> 0x20)
  t410 = (v8855 >> (zext<64>(extract<7:0>(v8846)) & 0x3f))
  t411 = (v8862 ^ v8840)
  t412 = (v8884 * v8827)
  t413 = (v8897 ^ v8895)
  t414 = (v8901 * v8895)
  t415 = (v8912 >> 0x3c)
  t416 = (v8921 >> 0x20)
  t417 = (v8923 >> (zext<64>(extract<7:0>(v8914)) & 0x3f))
  t418 = (v8930 ^ v8908)
  t419 = (v8937 * v8895)
  t420 = (v8891 ^ v8944)
  t421 = (v8957 ^ v8955)
  t422 = (v8959 * v8955)
  t423 = (v8970 >> 0x3c)
  t424 = (v8979 >> 0x20)
  t425 = (v8981 >> (zext<64>(extract<7:0>(v8972)) & 0x3f))
  t426 = (v8995 ^ v8948)
  t427 = (v8988 ^ v8966)
  t428 = (v9004 * v8955)
  t429 = (v9011 ^ v8944)
  t430 = (v9022 ^ v9015)
  t431 = zext<?>(v9031)
  t432 = concat(extract<63:8>(v8871), (((~(v8806) & ~(v8810)) == 1) ? 0x1 : 0x0))
  t433 = concat(extract<63:8>(v9032), (extract<7:0>(v7451) & (((~(v8806) & ~(v8810)) == 1) ? 0x1 : 0x0)))
  t434 = (v8775 + v8798)
  t435 = (v9043 + v8746)
  t436 = (v9053 - v9045)
  t437 = zext<?>(v9064)
  t438 = (v9055 * v9065)
  t439 = (v9024 | v8997)
  t440 = concat(extract<63:8>(v9082), ((v9087 == 1) ? 0x1 : 0x0))
  t441 = (v9093 ^ v9091)
  t442 = (v9097 * v9091)
  t443 = (v9108 >> 0x3c)
  t444 = (v9117 >> 0x20)
  t445 = (v9119 >> (zext<64>(extract<7:0>(v9110)) & 0x3f))
  t446 = (v9126 ^ v9104)
  t447 = (v9150 * v9091)
  t448 = concat(extract<63:8>(v9082), (((v9087 == 1) ? 0x1 : 0x0) & (((~(v8806) & ~(v8810)) == 1) ? 0x1 : 0x0)))
  t449 = (v9157 ^ v8944)
  t450 = concat(0x0, ((v9190 == 1) ? 0x1 : 0x0))
  t451 = (v9095 ^ v9211)
  t452 = (v9213 * v9211)
  t453 = (v9224 >> 0x3c)
  t454 = (v9233 >> 0x20)
  t455 = (v9235 >> (zext<64>(extract<7:0>(v9226)) & 0x3f))
  t456 = zext<?>(v9250)
  t457 = zext<?>(v9253)
  t458 = (v9242 ^ v9220)
  t459 = (v9261 * v9211)
  t460 = (v9268 ^ v8944)
  t461 = (v9272 - v8319)
  t462 = (v9279 - v8558)
  t463 = (v9287 - v8798)
  t464 = (v9295 - v9078)
  t465 = (v9311 + v9303)
  t466 = (v9045 + v9321)
  t467 = (v9323 + v9078)
  t468 = (v9339 + v9331)
  t469 = (v9313 * v9254)
  t470 = (v9341 + v9349)
  t471 = (v9372 ^ v9374)
  t472 = (v9383 - v9376)
  t473 = (v9393 + v9385)
  t474 = (v9403 ^ v9374)
  t475 = (v9321 + v7032)
  t476 = (v9420 + v9412)
  t477 = (v9412 - v9405)
  t478 = (v9438 + v9430)
  t479 = (v9430 + v8737)
  t480 = (v9440 * v9456)
  t481 = (v9448 - v9458)
  t482 = (v9470 + v9462)
  t483 = (v9472 * v9480)
  t484 = (v9480 | v9456)
  t485 = (v9493 | v9254)
  t486 = (v9502 + v9376)
  t487 = (v9512 | v9514)
  t488 = (v9523 | v9538)
  t489 = (v9540 | v9516)
  t490 = (v9395 * v9547)
  t491 = (v9504 + v9554)
  t492 = (v9592 + v6980)
  t493 = (v9516 | v9538)
  t494 = (v9602 * v9594)
  t495 = (v9613 - v9609)
  t496 = (v9609 + v7072)
  t497 = (v9615 * v9525)
  t498 = (v9623 + v9631)
  t499 = (v9654 ^ v9374)
  t500 = (v9665 - v9663)
  t501 = (v9667 - v9656)
  t502 = (v9685 + v9683)
  t503 = (v9687 * v9547)
  t504 = (v9656 + v9663)
  t505 = (v9707 + v9699)
  t506 = (v9709 + v9695)
  t507 = (v9736 ^ v9374)
  t508 = (v9738 - v9745)
  t509 = (v9755 + v9747)
  t510 = (v9757 * v9486)
  t511 = (v9765 + v9745)
  t512 = (v9458 + v9405)
  t513 = (v9796 + v9788)
  t514 = (v9798 + v9482)
  t515 = (v9825 + v8261)
  t516 = (v9827 * v9538)
  t517 = (v9422 + v9837)
  t518 = (v9835 | v9514)
  t519 = (v9867 * v9860)
  t520 = (v9875 * v9860)
  t521 = (v9887 + v9883)
  t522 = (v9889 * v9486)
  t523 = (v9883 - v9897)
  t524 = (v9911 + v9909)
  t525 = (v9913 * v9495)
  t526 = (v9869 + v7032)
  t527 = (v9925 + v9897)
  t528 = (v9933 + v9921)
  t529 = (v9949 + v9941)
  t530 = (v9951 + v9353)
  t531 = extract<63:56>(v2048)
  t532 = extract<55:48>(v2048)
  t533 = extract<47:40>(v2048)
  t534 = extract<39:32>(v2048)
  t535 = extract<31:24>(v2048)
  t536 = extract<23:16>(v2048)
  t537 = extract<15:8>(v2048)
  t538 = extract<63:56>(v2050)
  t539 = extract<55:48>(v2050)
  t540 = extract<47:40>(v2050)
  t541 = extract<39:32>(v2050)
  t542 = extract<31:24>(v2050)
  t543 = extract<23:16>(v2050)
  t544 = extract<15:8>(v2050)
  t545 = extract<63:56>(v2054)
  t546 = extract<55:48>(v2054)
  t547 = extract<47:40>(v2054)
  t548 = extract<39:32>(v2054)
  t549 = extract<31:24>(v2054)
  t550 = extract<23:16>(v2054)
  t551 = extract<15:8>(v2054)
  t552 = extract<63:56>(v2058)
  t553 = extract<55:48>(v2058)
  t554 = extract<47:40>(v2058)
  t555 = extract<39:32>(v2058)
  t556 = extract<31:24>(v2058)
  t557 = extract<23:16>(v2058)
  t558 = extract<15:8>(v2058)
  t559 = extract<63:56>(v2056)
  t560 = extract<55:48>(v2056)
  t561 = extract<47:40>(v2056)
  t562 = extract<39:32>(v2056)
  t563 = extract<31:24>(v2056)
  t564 = extract<23:16>(v2056)
  t565 = extract<15:8>(v2056)
  t566 = extract<63:56>(v2051)
  t567 = extract<55:48>(v2051)
  t568 = extract<47:40>(v2051)
  t569 = extract<39:32>(v2051)
  t570 = extract<31:24>(v2051)
  t571 = extract<23:16>(v2051)
  t572 = extract<15:8>(v2051)
  t573 = extract<63:56>(v2053)
  t574 = extract<55:48>(v2053)
  t575 = extract<47:40>(v2053)
  t576 = extract<39:32>(v2053)
  t577 = extract<31:24>(v2053)
  t578 = extract<23:16>(v2053)
  t579 = extract<15:8>(v2053)
  t580 = extract<63:56>(v2055)
  t581 = extract<55:48>(v2055)
  t582 = extract<47:40>(v2055)
  t583 = extract<39:32>(v2055)
  t584 = extract<31:24>(v2055)
  t585 = extract<23:16>(v2055)
  t586 = extract<15:8>(v2055)
  t587 = extract<63:56>(v2057)
  t588 = extract<55:48>(v2057)
  t589 = extract<47:40>(v2057)
  t590 = extract<39:32>(v2057)
  t591 = extract<31:24>(v2057)
  t592 = extract<23:16>(v2057)
  t593 = extract<15:8>(v2057)
  t594 = extract<63:56>(v2403)
  t595 = extract<55:48>(v2403)
  t596 = extract<47:40>(v2403)
  t597 = extract<39:32>(v2403)
  t598 = extract<31:24>(v2403)
  t599 = extract<23:16>(v2403)
  t600 = extract<15:8>(v2403)
  t601 = extract<63:56>(v2059)
  t602 = extract<55:48>(v2059)
  t603 = extract<47:40>(v2059)
  t604 = extract<39:32>(v2059)
  t605 = extract<31:24>(v2059)
  t606 = extract<23:16>(v2059)
  t607 = extract<15:8>(v2059)
  t608 = extract<63:56>(v2049)
  t609 = extract<55:48>(v2049)
  t610 = extract<47:40>(v2049)
  t611 = extract<39:32>(v2049)
  t612 = extract<31:24>(v2049)
  t613 = extract<23:16>(v2049)
  t614 = extract<15:8>(v2049)
  t615 = extract<63:56>(v2820)
  t616 = extract<55:48>(v2820)
  t617 = extract<47:40>(v2820)
  t618 = extract<39:32>(v2820)
  t619 = extract<31:24>(v2820)
  t620 = extract<23:16>(v2820)
  t621 = extract<15:8>(v2820)
  t622 = extract<63:56>(v2990)
  t623 = extract<55:48>(v2990)
  t624 = extract<47:40>(v2990)
  t625 = extract<39:32>(v2990)
  t626 = extract<31:24>(v2990)
  t627 = extract<23:16>(v2990)
  t628 = extract<15:8>(v2990)
  t629 = extract<63:56>(v3184)
  t630 = extract<55:48>(v3184)
  t631 = extract<47:40>(v3184)
  t632 = extract<39:32>(v3184)
  t633 = extract<31:24>(v3184)
  t634 = extract<23:16>(v3184)
  t635 = extract<15:8>(v3184)
  t636 = extract<63:56>(v3298)
  t637 = extract<55:48>(v3298)
  t638 = extract<47:40>(v3298)
  t639 = extract<39:32>(v3298)
  t640 = extract<31:24>(v3298)
  t641 = extract<23:16>(v3298)
  t642 = extract<15:8>(v3298)
  t643 = (v3793 - v3800)
  t644 = (extract<31:0>(v3817) & extract<31:0>(v3740))
  t645 = (v4117 - v4124)
  t646 = (0x1 & ((v4055 == 1) ? 0x1 : 0x0))
  t647 = zext<?>(v4183)
  t648 = (extract<31:0>(v4143) & v4184)
  t649 = extract<63:56>(v4188)
  t650 = extract<55:48>(v4188)
  t651 = extract<47:40>(v4188)
  t652 = extract<39:32>(v4188)
  t653 = extract<31:24>(v4187)
  t654 = extract<23:16>(v4187)
  t655 = extract<15:8>(v4187)
  t656 = extract<63:56>(v4217)
  t657 = extract<55:48>(v4217)
  t658 = extract<47:40>(v4217)
  t659 = extract<39:32>(v4217)
  t660 = extract<31:24>(v4217)
  t661 = extract<23:16>(v4217)
  t662 = extract<15:8>(v4217)
  t663 = (v4597 - v4604)
  t664 = extract<63:56>(v4275)
  t665 = extract<55:48>(v4275)
  t666 = extract<47:40>(v4275)
  t667 = extract<39:32>(v4275)
  t668 = extract<31:24>(v4275)
  t669 = extract<23:16>(v4275)
  t670 = extract<15:8>(v4275)
  t671 = extract<63:56>(v5297)
  t672 = extract<55:48>(v5297)
  t673 = extract<47:40>(v5297)
  t674 = extract<39:32>(v5297)
  t675 = extract<31:24>(v5297)
  t676 = extract<23:16>(v5297)
  t677 = extract<15:8>(v5297)
  t678 = extract<63:56>(v5512)
  t679 = extract<55:48>(v5512)
  t680 = extract<47:40>(v5512)
  t681 = extract<39:32>(v5512)
  t682 = extract<31:24>(v5512)
  t683 = extract<23:16>(v5512)
  t684 = extract<15:8>(v5512)
  t685 = extract<63:56>(v5502)
  t686 = extract<55:48>(v5502)
  t687 = extract<47:40>(v5502)
  t688 = extract<39:32>(v5502)
  t689 = extract<31:24>(v5502)
  t690 = extract<23:16>(v5502)
  t691 = extract<15:8>(v5502)
  t692 = extract<63:56>(v5579)
  t693 = extract<55:48>(v5579)
  t694 = extract<47:40>(v5579)
  t695 = extract<39:32>(v5579)
  t696 = extract<31:24>(v5579)
  t697 = extract<23:16>(v5579)
  t698 = extract<15:8>(v5579)
  t699 = extract<63:56>(v5661)
  t700 = extract<55:48>(v5661)
  t701 = extract<47:40>(v5661)
  t702 = extract<39:32>(v5661)
  t703 = extract<31:24>(v5661)
  t704 = extract<23:16>(v5661)
  t705 = extract<15:8>(v5661)
  t706 = extract<63:56>(v5785)
  t707 = extract<55:48>(v5785)
  t708 = extract<47:40>(v5785)
  t709 = extract<39:32>(v5785)
  t710 = extract<31:24>(v5785)
  t711 = extract<23:16>(v5785)
  t712 = extract<15:8>(v5785)
  t713 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t714 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t715 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t716 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t717 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5670, v5671, v5672, v5673, v5674, v5675, v5676, v5677)
  t718 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t719 = concat(v5588, v5589, v5590, v5591, v5592, v5593, v5594, v5595, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t720 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t721 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t722 = concat(v5526, v5527, v5528, v5529, v5530, v5531, v5532, v5533, v5515, v5516, v5517, v5518, v5519, v5520, v5521, v5522)
  t723 = extract<63:56>(v6763)
  t724 = extract<55:48>(v6763)
  t725 = extract<47:40>(v6763)
  t726 = extract<39:32>(v6763)
  t727 = extract<31:24>(v6763)
  t728 = extract<23:16>(v6763)
  t729 = extract<15:8>(v6763)
  t730 = extract<63:56>(v6784)
  t731 = extract<55:48>(v6784)
  t732 = extract<47:40>(v6784)
  t733 = extract<39:32>(v6784)
  t734 = extract<31:24>(v6784)
  t735 = extract<23:16>(v6784)
  t736 = extract<15:8>(v6784)
  t737 = extract<63:56>(v5919)
  t738 = extract<55:48>(v5919)
  t739 = extract<47:40>(v5919)
  t740 = extract<39:32>(v5919)
  t741 = extract<31:24>(v5919)
  t742 = extract<23:16>(v5919)
  t743 = extract<15:8>(v5919)
  t744 = extract<63:56>(v6847)
  t745 = extract<55:48>(v6847)
  t746 = extract<47:40>(v6847)
  t747 = extract<39:32>(v6847)
  t748 = extract<31:24>(v6847)
  t749 = extract<23:16>(v6847)
  t750 = extract<15:8>(v6847)
  t751 = extract<63:56>(v6860)
  t752 = extract<55:48>(v6860)
  t753 = extract<47:40>(v6860)
  t754 = extract<39:32>(v6860)
  t755 = extract<31:24>(v6860)
  t756 = extract<23:16>(v6860)
  t757 = extract<15:8>(v6860)
  t758 = (v6875 - v6886)
  t759 = (v6875 - v6898)
  t760 = extract<63:56>(v6980)
  t761 = extract<55:48>(v6980)
  t762 = extract<47:40>(v6980)
  t763 = extract<39:32>(v6980)
  t764 = extract<31:24>(v6980)
  t765 = extract<23:16>(v6980)
  t766 = extract<15:8>(v6980)
  t767 = extract<63:56>(v7011)
  t768 = extract<55:48>(v7011)
  t769 = extract<47:40>(v7011)
  t770 = extract<39:32>(v7011)
  t771 = extract<31:24>(v7011)
  t772 = extract<23:16>(v7011)
  t773 = extract<15:8>(v7011)
  t774 = extract<63:56>(v7034)
  t775 = extract<55:48>(v7034)
  t776 = extract<47:40>(v7034)
  t777 = extract<39:32>(v7034)
  t778 = extract<31:24>(v7034)
  t779 = extract<23:16>(v7034)
  t780 = extract<15:8>(v7034)
  t781 = extract<63:56>(v7030)
  t782 = extract<55:48>(v7030)
  t783 = extract<47:40>(v7030)
  t784 = extract<39:32>(v7030)
  t785 = extract<31:24>(v7030)
  t786 = extract<23:16>(v7030)
  t787 = extract<15:8>(v7030)
  t788 = extract<63:56>(v7072)
  t789 = extract<55:48>(v7072)
  t790 = extract<47:40>(v7072)
  t791 = extract<39:32>(v7072)
  t792 = extract<31:24>(v7072)
  t793 = extract<23:16>(v7072)
  t794 = extract<15:8>(v7072)
  t795 = extract<63:56>(v7102)
  t796 = extract<55:48>(v7102)
  t797 = extract<47:40>(v7102)
  t798 = extract<39:32>(v7102)
  t799 = extract<31:24>(v7102)
  t800 = extract<23:16>(v7102)
  t801 = extract<15:8>(v7102)
  t802 = extract<63:56>(v7179)
  t803 = extract<55:48>(v7179)
  t804 = extract<47:40>(v7179)
  t805 = extract<39:32>(v7179)
  t806 = extract<31:24>(v7179)
  t807 = extract<23:16>(v7179)
  t808 = extract<15:8>(v7179)
  t809 = extract<63:56>(v7200)
  t810 = extract<55:48>(v7200)
  t811 = extract<47:40>(v7200)
  t812 = extract<39:32>(v7200)
  t813 = extract<31:24>(v7200)
  t814 = extract<23:16>(v7200)
  t815 = extract<15:8>(v7200)
  t816 = extract<63:56>(v7224)
  t817 = extract<55:48>(v7224)
  t818 = extract<47:40>(v7224)
  t819 = extract<39:32>(v7224)
  t820 = extract<31:24>(v7224)
  t821 = extract<23:16>(v7224)
  t822 = extract<15:8>(v7224)
  t823 = (v6875 - v7259)
  t824 = extract<63:56>(v7338)
  t825 = extract<55:48>(v7338)
  t826 = extract<47:40>(v7338)
  t827 = extract<39:32>(v7338)
  t828 = extract<31:24>(v7338)
  t829 = extract<23:16>(v7338)
  t830 = extract<15:8>(v7338)
  t831 = extract<63:56>(v7423)
  t832 = extract<55:48>(v7423)
  t833 = extract<47:40>(v7423)
  t834 = extract<39:32>(v7423)
  t835 = extract<31:24>(v7423)
  t836 = extract<23:16>(v7423)
  t837 = extract<15:8>(v7423)
  t838 = (((v6890 == 1) ? 0x1 : 0x0) | (((~(v7270) & ~(v7274)) == 1) ? 0x1 : 0x0))
  t839 = zext<?>(v7478)
  t840 = extract<63:56>(v7494)
  t841 = extract<55:48>(v7494)
  t842 = extract<47:40>(v7494)
  t843 = extract<39:32>(v7494)
  t844 = extract<31:24>(v7494)
  t845 = extract<23:16>(v7494)
  t846 = extract<15:8>(v7494)
  t847 = (v7835 - v7842)
  t848 = (extract<31:0>(v7859) & extract<31:0>(v7782))
  t849 = extract<31:0>(v7451)
  t850 = (v8058 & extract<31:0>(v6915))
  t851 = extract<63:56>(v8062)
  t852 = extract<55:48>(v8062)
  t853 = extract<47:40>(v8062)
  t854 = extract<39:32>(v8062)
  t855 = extract<31:24>(v8061)
  t856 = extract<23:16>(v8061)
  t857 = extract<15:8>(v8061)
  t858 = (v8161 - v8168)
  t859 = ((((~(v6909) & ~(v6913)) == 1) ? 0x1 : 0x0) & ((v8099 == 1) ? 0x1 : 0x0))
  t860 = zext<?>(v8227)
  t861 = (extract<31:0>(v8187) & v8228)
  t862 = extract<63:56>(v8232)
  t863 = extract<55:48>(v8232)
  t864 = extract<47:40>(v8232)
  t865 = extract<39:32>(v8232)
  t866 = extract<31:24>(v8231)
  t867 = extract<23:16>(v8231)
  t868 = extract<15:8>(v8231)
  t869 = extract<63:56>(v8261)
  t870 = extract<55:48>(v8261)
  t871 = extract<47:40>(v8261)
  t872 = extract<39:32>(v8261)
  t873 = extract<31:24>(v8261)
  t874 = extract<23:16>(v8261)
  t875 = extract<15:8>(v8261)
  t876 = (extract<7:0>(v7451) & (((~(v7270) & ~(v7274)) == 1) ? 0x1 : 0x0))
  t877 = zext<?>(v8539)
  t878 = extract<63:56>(v8541)
  t879 = extract<55:48>(v8541)
  t880 = extract<47:40>(v8541)
  t881 = extract<39:32>(v8541)
  t882 = extract<31:24>(v8540)
  t883 = extract<23:16>(v8540)
  t884 = extract<15:8>(v8540)
  t885 = extract<63:56>(v8611)
  t886 = extract<55:48>(v8611)
  t887 = extract<47:40>(v8611)
  t888 = extract<39:32>(v8611)
  t889 = extract<31:24>(v8611)
  t890 = extract<23:16>(v8611)
  t891 = extract<15:8>(v8611)
  t892 = (v8644 - v8651)
  t893 = (((v8565 == 1) ? 0x1 : 0x0) & (((~(v7270) & ~(v7274)) == 1) ? 0x1 : 0x0))
  t894 = zext<?>(v8665)
  t895 = (extract<31:0>(v8663) & v8666)
  t896 = extract<63:56>(v8670)
  t897 = extract<55:48>(v8670)
  t898 = extract<47:40>(v8670)
  t899 = extract<39:32>(v8670)
  t900 = extract<31:24>(v8669)
  t901 = extract<23:16>(v8669)
  t902 = extract<15:8>(v8669)
  t903 = extract<63:56>(v8319)
  t904 = extract<55:48>(v8319)
  t905 = extract<47:40>(v8319)
  t906 = extract<39:32>(v8319)
  t907 = extract<31:24>(v8319)
  t908 = extract<23:16>(v8319)
  t909 = extract<15:8>(v8319)
  t910 = extract<63:56>(v8558)
  t911 = extract<55:48>(v8558)
  t912 = extract<47:40>(v8558)
  t913 = extract<39:32>(v8558)
  t914 = extract<31:24>(v8558)
  t915 = extract<23:16>(v8558)
  t916 = extract<15:8>(v8558)
  t917 = (v7451 - v8802)
  t918 = extract<63:56>(v7451)
  t919 = extract<55:48>(v7451)
  t920 = extract<47:40>(v7451)
  t921 = extract<39:32>(v7451)
  t922 = extract<31:24>(v7451)
  t923 = extract<23:16>(v7451)
  t924 = extract<15:8>(v7451)
  t925 = extract<63:56>(v8609)
  t926 = extract<55:48>(v8609)
  t927 = extract<47:40>(v8609)
  t928 = extract<39:32>(v8609)
  t929 = extract<31:24>(v8609)
  t930 = extract<23:16>(v8609)
  t931 = extract<15:8>(v8609)
  t932 = (extract<7:0>(v7451) & (((~(v8806) & ~(v8810)) == 1) ? 0x1 : 0x0))
  t933 = zext<?>(v9063)
  t934 = extract<63:56>(v9065)
  t935 = extract<55:48>(v9065)
  t936 = extract<47:40>(v9065)
  t937 = extract<39:32>(v9065)
  t938 = extract<31:24>(v9064)
  t939 = extract<23:16>(v9064)
  t940 = extract<15:8>(v9064)
  t941 = extract<63:56>(v9137)
  t942 = extract<55:48>(v9137)
  t943 = extract<47:40>(v9137)
  t944 = extract<39:32>(v9137)
  t945 = extract<31:24>(v9137)
  t946 = extract<23:16>(v9137)
  t947 = extract<15:8>(v9137)
  t948 = (v9168 - v9175)
  t949 = extract<63:56>(v9196)
  t950 = extract<55:48>(v9196)
  t951 = extract<47:40>(v9196)
  t952 = extract<39:32>(v9196)
  t953 = extract<31:24>(v9196)
  t954 = extract<23:16>(v9196)
  t955 = extract<15:8>(v9196)
  t956 = (((v9087 == 1) ? 0x1 : 0x0) & (((~(v8806) & ~(v8810)) == 1) ? 0x1 : 0x0))
  t957 = zext<?>(v9249)
  t958 = (extract<31:0>(v9209) & v9250)
  t959 = extract<63:56>(v9353)
  t960 = extract<55:48>(v9353)
  t961 = extract<47:40>(v9353)
  t962 = extract<39:32>(v9353)
  t963 = extract<31:24>(v9353)
  t964 = extract<23:16>(v9353)
  t965 = extract<15:8>(v9353)
  t966 = extract<63:56>(v9495)
  t967 = extract<55:48>(v9495)
  t968 = extract<47:40>(v9495)
  t969 = extract<39:32>(v9495)
  t970 = extract<31:24>(v9495)
  t971 = extract<23:16>(v9495)
  t972 = extract<15:8>(v9495)
  t973 = extract<63:56>(v9568)
  t974 = extract<55:48>(v9568)
  t975 = extract<47:40>(v9568)
  t976 = extract<39:32>(v9568)
  t977 = extract<31:24>(v9568)
  t978 = extract<23:16>(v9568)
  t979 = extract<15:8>(v9568)
  t980 = extract<63:56>(v9558)
  t981 = extract<55:48>(v9558)
  t982 = extract<47:40>(v9558)
  t983 = extract<39:32>(v9558)
  t984 = extract<31:24>(v9558)
  t985 = extract<23:16>(v9558)
  t986 = extract<15:8>(v9558)
  t987 = extract<63:56>(v9635)
  t988 = extract<55:48>(v9635)
  t989 = extract<47:40>(v9635)
  t990 = extract<39:32>(v9635)
  t991 = extract<31:24>(v9635)
  t992 = extract<23:16>(v9635)
  t993 = extract<15:8>(v9635)
  t994 = extract<63:56>(v9717)
  t995 = extract<55:48>(v9717)
  t996 = extract<47:40>(v9717)
  t997 = extract<39:32>(v9717)
  t998 = extract<31:24>(v9717)
  t999 = extract<23:16>(v9717)
  t1000 = extract<15:8>(v9717)
  t1001 = extract<63:56>(v9769)
  t1002 = extract<55:48>(v9769)
  t1003 = extract<47:40>(v9769)
  t1004 = extract<39:32>(v9769)
  t1005 = extract<31:24>(v9769)
  t1006 = extract<23:16>(v9769)
  t1007 = extract<15:8>(v9769)
  t1008 = extract<63:56>(v9806)
  t1009 = extract<55:48>(v9806)
  t1010 = extract<47:40>(v9806)
  t1011 = extract<39:32>(v9806)
  t1012 = extract<31:24>(v9806)
  t1013 = extract<23:16>(v9806)
  t1014 = extract<15:8>(v9806)
  t1015 = extract<63:56>(v9841)
  t1016 = extract<55:48>(v9841)
  t1017 = extract<47:40>(v9841)
  t1018 = extract<39:32>(v9841)
  t1019 = extract<31:24>(v9841)
  t1020 = extract<23:16>(v9841)
  t1021 = extract<15:8>(v9841)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14121040c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428f49ad: mov rbp, rsp
    rbp = v2783;

    // 0x1428f49b7: mov r13, r12
    r13 = v2673;

    // 0x1428f49ba: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1428f49c5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1428f49ce: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1428f49d6: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1428f4a16: mov rsi, rdi
    rsi = v2877;

    // 0x1428f4a1c: mov rdx, rsi
    rdx = v2881;

    // 0x1428f4a2f: imul r9, r12
    r9 = v2901;

    // 0x1428f4a53: mov r11, rdx
    r11 = v2940;

    // 0x1428f4a56: mov r15, rdx
    r15 = v2940;

    // 0x1428f4a71: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x1428f4a78: mov r11, qword ptr [r13 + 0xc0]
    r11 = v2390;

    // 0x1428f4a7f: mov rdx, qword ptr [r13 + 0xf0]
    rdx = v2406;

    // 0x1428f4a8a: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x1428f4af1: imul r8, r12
    r8 = v3108;

    // 0x1428f4b07: imul rdi, r12
    rdi = v3158;

    // 0x1428f4b1c: sub rax, r14
    rax = t1;

    // 0x1428f4b33: lea r8, [rdi + rax]
    r8 = t2;

    // 0x1428f4b37: imul r8, r12
    r8 = v3213;

    // 0x1428f4b50: sub rdi, r8
    rdi = t3;

    // 0x1428f4b5d: add r15, r8
    r15 = t4;

    // 0x1428f4b64: mov r10, rax
    r10 = v3236;

    // 0x1428f4b6b: add r15, rdi
    r15 = v3273;

    // 0x1428f4baf: imul r9, r12
    r9 = v3353;

    // 0x1428f4bc7: mov r15, rbx
    r15 = v2835;

    // 0x1428f4be7: add rax, rcx
    rax = v3444;

    // 0x1428f4bfb: mov r10, qword ptr [rbp - 0x30]
    r10 = v2820;

    // 0x1428f4bff: mov r8, r10
    r8 = v3473;

    // 0x1428f4c02: xor r8, rdi
    r8 = t5;

    // 0x1428f4c05: imul r8, rdi
    r8 = t6;

    // 0x1428f4c09: mov rcx, r8
    rcx = v3484;

    // 0x1428f4c0c: shr rcx, 0x3c
    rcx = t7;

    // 0x1428f4c10: mov rsi, r8
    rsi = v3484;

    // 0x1428f4c13: shr rsi, 0x20
    rsi = t8;

    // 0x1428f4c17: shr rsi, cl
    rsi = t9;

    // 0x1428f4c1a: xor rsi, r8
    rsi = t10;

    // 0x1428f4c27: mov r11, r10
    r11 = v3473;

    // 0x1428f4c2a: xor r11, r9
    r11 = t11;

    // 0x1428f4c2d: imul r11, r9
    r11 = t12;

    // 0x1428f4c31: mov rcx, r11
    rcx = v3531;

    // 0x1428f4c34: shr rcx, 0x3c
    rcx = t13;

    // 0x1428f4c38: mov r8, r11
    r8 = v3531;

    // 0x1428f4c3b: shr r8, 0x20
    r8 = t14;

    // 0x1428f4c3f: shr r8, cl
    r8 = t15;

    // 0x1428f4c42: imul rsi, rdi
    rsi = t16;

    // 0x1428f4c46: xor r8, r11
    r8 = t17;

    // 0x1428f4c49: imul r8, r9
    r8 = t18;

    // 0x1428f4c4d: xor r8, rsi
    r8 = t19;

    // 0x1428f4c5a: mov r11, r10
    r11 = v3473;

    // 0x1428f4c5d: xor r11, r9
    r11 = t20;

    // 0x1428f4c60: imul r11, r9
    r11 = t21;

    // 0x1428f4c64: mov rcx, r11
    rcx = v3593;

    // 0x1428f4c67: shr rcx, 0x3c
    rcx = t22;

    // 0x1428f4c6b: mov rbx, r11
    rbx = v3593;

    // 0x1428f4c6e: shr rbx, 0x20
    rbx = t23;

    // 0x1428f4c72: shr rbx, cl
    rbx = t24;

    // 0x1428f4c7f: add rdi, r8
    rdi = t25;

    // 0x1428f4c82: xor rbx, r11
    rbx = t26;

    // 0x1428f4c85: imul rbx, r9
    rbx = t27;

    // 0x1428f4c89: xor rbx, rsi
    rbx = t28;

    // 0x1428f4c96: xor r8, rbx
    r8 = t29;

    // 0x1428f4ca3: mov r11, r10
    r11 = v3473;

    // 0x1428f4ca6: xor r11, r9
    r11 = t30;

    // 0x1428f4ca9: imul r11, r9
    r11 = t31;

    // 0x1428f4cad: mov rcx, r11
    rcx = v3670;

    // 0x1428f4cb0: shr rcx, 0x3c
    rcx = t32;

    // 0x1428f4cb4: mov rbx, r11
    rbx = v3670;

    // 0x1428f4cb7: shr rbx, 0x20
    rbx = t33;

    // 0x1428f4cbb: shr rbx, cl
    rbx = t34;

    // 0x1428f4cbe: xor rbx, r11
    rbx = t35;

    // 0x1428f4cc1: imul rbx, r9
    rbx = t36;

    // 0x1428f4cc5: xor rbx, rsi
    rbx = t37;

    // 0x1428f4cd2: xor rcx, rbx
    rcx = t38;

    // 0x1428f4cd7: or rcx, r8
    rcx = t39;

    // 0x1428f4cda: sete bl
    rbx = t40;

    // 0x1428f4ce7: mov r9, r10
    r9 = v3473;

    // 0x1428f4cea: xor r9, r8
    r9 = t41;

    // 0x1428f4ced: imul r9, r8
    r9 = t42;

    // 0x1428f4cf1: mov rcx, r9
    rcx = v3753;

    // 0x1428f4cf4: shr rcx, 0x3c
    rcx = t43;

    // 0x1428f4cf8: mov r11, r9
    r11 = v3753;

    // 0x1428f4cfb: shr r11, 0x20
    r11 = t44;

    // 0x1428f4cff: shr r11, cl
    r11 = t45;

    // 0x1428f4d02: xor r11, r9
    r11 = t46;

    // 0x1428f4d05: imul r11, r8
    r11 = t47;

    // 0x1428f4d09: xor r11, rsi
    r11 = t48;

    // 0x1428f4d1b: sete sil
    rsi = t49;

    // 0x1428f4d1f: and esi, ebx
    rsi = t50;

    // 0x1428f4d21: imul rsi, rdi
    rsi = t51;

    // 0x1428f4d2f: mov r8, rdx
    r8 = v3007;

    // 0x1428f4d32: xor r8, rdi
    r8 = t52;

    // 0x1428f4d35: imul r8, rdi
    r8 = t53;

    // 0x1428f4d39: mov rcx, r8
    rcx = v3842;

    // 0x1428f4d3c: shr rcx, 0x3c
    rcx = t54;

    // 0x1428f4d40: mov r11, r8
    r11 = v3842;

    // 0x1428f4d43: shr r11, 0x20
    r11 = t55;

    // 0x1428f4d47: shr r11, cl
    r11 = t56;

    // 0x1428f4d54: mov rbx, rdx
    rbx = v3007;

    // 0x1428f4d57: xor rbx, r9
    rbx = t57;

    // 0x1428f4d5a: imul rbx, r9
    rbx = t58;

    // 0x1428f4d5e: mov rcx, rbx
    rcx = v3882;

    // 0x1428f4d61: shr rcx, 0x3c
    rcx = t59;

    // 0x1428f4d65: mov r14, rbx
    r14 = v3882;

    // 0x1428f4d68: shr r14, 0x20
    r14 = t60;

    // 0x1428f4d6c: shr r14, cl
    r14 = t61;

    // 0x1428f4d6f: xor r11, r8
    r11 = t62;

    // 0x1428f4d72: imul r11, rdi
    r11 = t63;

    // 0x1428f4d76: xor r14, rbx
    r14 = t64;

    // 0x1428f4d79: imul r14, r9
    r14 = t65;

    // 0x1428f4d7d: xor r14, r11
    r14 = t66;

    // 0x1428f4d8a: xor rdi, r14
    rdi = t67;

    // 0x1428f4d97: mov r9, rdx
    r9 = v3007;

    // 0x1428f4d9a: xor r9, r8
    r9 = t68;

    // 0x1428f4d9d: imul r9, r8
    r9 = t69;

    // 0x1428f4da1: mov rcx, r9
    rcx = v3960;

    // 0x1428f4da4: shr rcx, 0x3c
    rcx = t70;

    // 0x1428f4da8: mov rbx, r9
    rbx = v3960;

    // 0x1428f4dab: shr rbx, 0x20
    rbx = t71;

    // 0x1428f4daf: shr rbx, cl
    rbx = t72;

    // 0x1428f4db2: xor rbx, r9
    rbx = t73;

    // 0x1428f4db5: imul rbx, r8
    rbx = t74;

    // 0x1428f4db9: xor rbx, r11
    rbx = t75;

    // 0x1428f4dc6: xor rcx, rbx
    rcx = t76;

    // 0x1428f4de0: sub r8, rsi
    r8 = t77;

    // 0x1428f4de3: imul r8, rax
    r8 = v4038;

    // 0x1428f4de7: or rcx, rdi
    rcx = t78;

    // 0x1428f4dea: sete bl
    rbx = t79;

    // 0x1428f4df7: mov r9, rdx
    r9 = v3007;

    // 0x1428f4dfa: xor r9, rdi
    r9 = t80;

    // 0x1428f4dfd: imul r9, rdi
    r9 = t81;

    // 0x1428f4e01: mov rcx, r9
    rcx = v4070;

    // 0x1428f4e04: shr rcx, 0x3c
    rcx = t82;

    // 0x1428f4e08: mov r14, r9
    r14 = v4070;

    // 0x1428f4e0b: shr r14, 0x20
    r14 = t83;

    // 0x1428f4e0f: shr r14, cl
    r14 = t84;

    // 0x1428f4e12: xor r14, r9
    r14 = t85;

    // 0x1428f4e15: imul r14, rdi
    r14 = t86;

    // 0x1428f4e19: and r12b, bl
    r12 = t87;

    // 0x1428f4e1c: xor r14, r11
    r14 = t88;

    // 0x1428f4e2e: sete al
    rax = t89;

    // 0x1428f4e31: mov rbx, rax
    rbx = v4141;

    // 0x1428f4e3e: xor rdx, rdi
    rdx = t90;

    // 0x1428f4e41: imul rdx, rdi
    rdx = t91;

    // 0x1428f4e45: mov rcx, rdx
    rcx = v4154;

    // 0x1428f4e48: shr rcx, 0x3c
    rcx = t92;

    // 0x1428f4e4c: mov r9, rdx
    r9 = v4154;

    // 0x1428f4e4f: shr r9, 0x20
    r9 = t93;

    // 0x1428f4e53: shr r9, cl
    r9 = t94;

    // 0x1428f4e56: movzx eax, r12b
    rax = t95;

    // 0x1428f4e5a: and ebx, eax
    rbx = t96;

    // 0x1428f4e60: xor r9, rdx
    r9 = t97;

    // 0x1428f4e63: imul r9, rdi
    r9 = t98;

    // 0x1428f4e67: xor r9, r11
    r9 = t99;

    // 0x1428f4e71: add r8, rsi
    r8 = t100;

    // 0x1428f4e74: mov rax, r9
    rax = v4217;

    // 0x1428f4e77: sub rax, r8
    rax = t101;

    // 0x1428f4e84: add rcx, rax
    rcx = t102;

    // 0x1428f4e87: imul rcx, rbx
    rcx = t103;

    // 0x1428f4e8b: add rcx, r8
    rcx = t104;

    // 0x1428f4e8e: mov r12, rcx
    r12 = v4267;

    // 0x1428f4e9b: mov r8, r10
    r8 = v3473;

    // 0x1428f4e9e: xor r8, rsi
    r8 = t105;

    // 0x1428f4ea1: imul r8, rsi
    r8 = t106;

    // 0x1428f4ea5: mov rcx, r8
    rcx = v4288;

    // 0x1428f4ea8: shr rcx, 0x3c
    rcx = t107;

    // 0x1428f4eac: mov rdx, r8
    rdx = v4288;

    // 0x1428f4eaf: shr rdx, 0x20
    rdx = t108;

    // 0x1428f4eb3: shr rdx, cl
    rdx = t109;

    // 0x1428f4ec0: mov rbx, r10
    rbx = v3473;

    // 0x1428f4ec3: xor rbx, r11
    rbx = t110;

    // 0x1428f4ec6: imul rbx, r11
    rbx = t111;

    // 0x1428f4eca: mov rcx, rbx
    rcx = v4328;

    // 0x1428f4ecd: shr rcx, 0x3c
    rcx = t112;

    // 0x1428f4ed1: mov rax, rbx
    rax = v4328;

    // 0x1428f4ed4: shr rax, 0x20
    rax = t113;

    // 0x1428f4ed8: shr rax, cl
    rax = t114;

    // 0x1428f4edb: xor rdx, r8
    rdx = t115;

    // 0x1428f4ede: imul rdx, rsi
    rdx = t116;

    // 0x1428f4ee2: xor rax, rbx
    rax = t117;

    // 0x1428f4ee5: imul rax, r11
    rax = t118;

    // 0x1428f4ee9: xor rdx, rax
    rdx = t119;

    // 0x1428f4ef6: xor rsi, rdx
    rsi = t120;

    // 0x1428f4f03: mov r8, r10
    r8 = v3473;

    // 0x1428f4f06: xor r8, rdx
    r8 = t121;

    // 0x1428f4f09: imul r8, rdx
    r8 = t122;

    // 0x1428f4f0d: mov rcx, r8
    rcx = v4406;

    // 0x1428f4f10: shr rcx, 0x3c
    rcx = t123;

    // 0x1428f4f14: mov r11, r8
    r11 = v4406;

    // 0x1428f4f17: shr r11, 0x20
    r11 = t124;

    // 0x1428f4f1b: shr r11, cl
    r11 = t125;

    // 0x1428f4f1e: xor r11, r8
    r11 = t126;

    // 0x1428f4f21: imul r11, rdx
    r11 = t127;

    // 0x1428f4f25: xor r11, rax
    r11 = t128;

    // 0x1428f4f32: xor rcx, r11
    rcx = t129;

    // 0x1428f4f38: mov r9, qword ptr [rbp - 0x70]
    r9 = v3236;

    // 0x1428f4f4d: sub r8, r12
    r8 = t130;

    // 0x1428f4f5b: mov r13, r8
    r13 = v4507;

    // 0x1428f4f5e: or rcx, rsi
    rcx = t131;

    // 0x1428f4f61: sete dl
    rdx = t132;

    // 0x1428f4f6e: mov r11, r10
    r11 = v3473;

    // 0x1428f4f71: xor r11, rsi
    r11 = t133;

    // 0x1428f4f74: imul r11, rsi
    r11 = t134;

    // 0x1428f4f78: mov rcx, r11
    rcx = v4533;

    // 0x1428f4f7b: shr rcx, 0x3c
    rcx = t135;

    // 0x1428f4f7f: mov rbx, r11
    rbx = v4533;

    // 0x1428f4f82: shr rbx, 0x20
    rbx = t136;

    // 0x1428f4f86: shr rbx, cl
    rbx = t137;

    // 0x1428f4f89: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3032;

    // 0x1428f4f8d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3062;

    // 0x1428f4f91: mov r8, qword ptr [rbp - 0x18]
    r8 = v3160;

    // 0x1428f4f9c: xor rbx, r11
    rbx = t138;

    // 0x1428f4f9f: imul rbx, rsi
    rbx = t139;

    // 0x1428f4fa3: xor rbx, rax
    rbx = t140;

    // 0x1428f4fb8: sete sil
    rsi = t141;

    // 0x1428f4fcf: xor r10, rdx
    r10 = t142;

    // 0x1428f4fd2: imul r10, rdx
    r10 = t143;

    // 0x1428f4fd6: mov rcx, r10
    rcx = v4647;

    // 0x1428f4fd9: shr rcx, 0x3c
    rcx = t144;

    // 0x1428f4fdd: mov r14, r10
    r14 = v4647;

    // 0x1428f4fe0: shr r14, 0x20
    r14 = t145;

    // 0x1428f4fe4: shr r14, cl
    r14 = t146;

    // 0x1428f4fe7: xor r14, r10
    r14 = t147;

    // 0x1428f4fea: imul r14, rdx
    r14 = t148;

    // 0x1428f4fee: xor r14, rax
    r14 = t149;

    // 0x1428f4ff1: mov rax, r14
    rax = v4687;

    // 0x1428f4ff4: mov r10, r12
    r10 = v4275;

    // 0x1428f4ffb: sub rax, r12
    rax = t150;

    // 0x1428f4ffe: sub rax, r13
    rax = v4709;

    // 0x1428f5001: mov r9, r13
    r9 = v4511;

    // 0x1428f5012: add r12, rax
    r12 = t151;

    // 0x1428f5038: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2994;

    // 0x1428f503c: mov r11, rsi
    r11 = v4779;

    // 0x1428f503f: xor r11, rax
    r11 = v4777;

    // 0x1428f5046: mov rcx, r11
    rcx = v4790;

    // 0x1428f504d: mov rdx, r11
    rdx = v4790;

    // 0x1428f5061: mov r8, qword ptr [rbp - 8]
    r8 = v3139;

    // 0x1428f507a: mov rbx, rsi
    rbx = v4779;

    // 0x1428f507d: mov rax, rsi
    rax = v4779;

    // 0x1428f5080: xor rbx, r11
    rbx = v4845;

    // 0x1428f5087: mov rcx, rbx
    rcx = v4858;

    // 0x1428f508e: mov rsi, rbx
    rsi = v4858;

    // 0x1428f50ac: mov rbx, rax
    rbx = v4849;

    // 0x1428f50af: xor rbx, r11
    rbx = v4905;

    // 0x1428f50b6: mov rcx, rbx
    rcx = v4916;

    // 0x1428f50bd: mov r13, rbx
    r13 = v4916;

    // 0x1428f50f9: add r13, r10
    r13 = v4696;

    // 0x1428f5106: sub rdi, r13
    rdi = t152;

    // 0x1428f5125: mov rdx, rax
    rdx = v4849;

    // 0x1428f5128: mov r9, rax
    r9 = v4849;

    // 0x1428f512b: xor rdx, r10
    rdx = v5038;

    // 0x1428f5132: mov rcx, rdx
    rcx = v5051;

    // 0x1428f5139: mov rax, rdx
    rax = v5051;

    // 0x1428f514d: mov r15, qword ptr [rbp - 0x10]
    r15 = v3298;

    // 0x1428f5151: mov r11, qword ptr [rbp - 0x28]
    r11 = v3383;

    // 0x1428f5180: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3452;

    // 0x1428f519d: xor r9, rax
    r9 = v5158;

    // 0x1428f51a4: mov rcx, r9
    rcx = v5167;

    // 0x1428f51ab: mov r8, r9
    r8 = v5167;

    // 0x1428f51c5: sub r8, qword ptr [rbp - 0x50]
    r8 = t153;

    // 0x1428f51c9: sub r8, qword ptr [rbp - 0x58]
    r8 = v5223;

    // 0x1428f51cd: sub r8, r12
    r8 = v5231;

    // 0x1428f51d0: sub r8, rdi
    r8 = v5239;

    // 0x1428f51dd: add rcx, r8
    rcx = t154;

    // 0x1428f51e0: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2807;

    // 0x1428f51e7: add r13, r9
    r13 = t155;

    // 0x1428f51ea: add r13, rdi
    r13 = v5267;

    // 0x1428f51f7: add rax, r13
    rax = t156;

    // 0x1428f51fe: add rax, rcx
    rax = v5285;

    // 0x1428f520f: mov rax, qword ptr [rbp - 0x60]
    rax = v3411;

    // 0x1428f5216: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2820;

    // 0x1428f521a: sub rsi, rdx
    rsi = t157;

    // 0x1428f5227: add rcx, rsi
    rcx = t158;

    // 0x1428f5258: add r9, r14
    r9 = t159;

    // 0x1428f525b: mov r11, qword ptr [rbp - 0x68]
    r11 = v4494;

    // 0x1428f5263: sub r9, r8
    r9 = v5392;

    // 0x1428f5270: add r10, r9
    r10 = t160;

    // 0x1428f5273: mov r14, qword ptr [rbp - 0x20]
    r14 = v4620;

    // 0x1428f527b: or r14, r11
    r14 = v5400;

    // 0x1428f527e: mov r11, qword ptr [rbp - 8]
    r11 = v5012;

    // 0x1428f5282: or r11, r15
    r11 = v5198;

    // 0x1428f5292: mov rdx, r14
    rdx = v5430;

    // 0x1428f5295: mov r13, qword ptr [rbp - 0x90]
    r13 = v4018;

    // 0x1428f529c: or rdx, r13
    rdx = v5458;

    // 0x1428f529f: mov rbx, r11
    rbx = v5439;

    // 0x1428f52a2: mov r15, r11
    r15 = v5439;

    // 0x1428f52a9: mov r11, qword ptr [rbp - 0x80]
    r11 = v4188;

    // 0x1428f52ad: or rbx, r11
    rbx = v5482;

    // 0x1428f52b0: or rbx, rdx
    rbx = t161;

    // 0x1428f52b3: imul rcx, rbx
    rcx = t162;

    // 0x1428f52b7: add r9, rcx
    r9 = t163;

    // 0x1428f52ba: mov r12, qword ptr [rbp - 0x78]
    r12 = v2805;

    // 0x1428f52be: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5297;

    // 0x1428f52cb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3184;

    // 0x1428f52d2: add rcx, qword ptr [rbp - 0xb8]
    rcx = t164;

    // 0x1428f52d9: or rdx, r11
    rdx = t165;

    // 0x1428f52dc: imul rdx, rcx
    rdx = t166;

    // 0x1428f52e0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2971;

    // 0x1428f52e7: sub rcx, rdx
    rcx = t167;

    // 0x1428f52ea: add rdx, qword ptr [rbp - 0x38]
    rdx = t168;

    // 0x1428f52f2: add rdx, rcx
    rdx = v5567;

    // 0x1428f530a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2833;

    // 0x1428f5311: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2994;

    // 0x1428f531b: mov r15, rdx
    r15 = v5619;

    // 0x1428f532b: imul rdx, rbx
    rdx = t169;

    // 0x1428f533f: add r9, rdx
    r9 = t170;

    // 0x1428f5357: mov rax, qword ptr [rbp - 0x28]
    rax = v5143;

    // 0x1428f535b: sub rcx, rax
    rcx = v5682;

    // 0x1428f536f: add rdx, rax
    rdx = v5689;

    // 0x1428f537a: add r8, rsi
    r8 = v5349;

    // 0x1428f538a: add rcx, r10
    rcx = v5742;

    // 0x1428f539f: add rcx, qword ptr [rbp - 0x88]
    rcx = t171;

    // 0x1428f53a6: mov rdx, r11
    rdx = v5482;

    // 0x1428f53a9: imul rcx, r11
    rcx = t172;

    // 0x1428f53ad: add rdi, rcx
    rdi = t173;

    // 0x1428f53b8: or rdx, r13
    rdx = t174;

    // 0x1428f53c5: imul rcx, rdx
    rcx = t175;

    // 0x1428f53da: imul rsi, rdx
    rsi = t176;

    // 0x1428f53e8: add rdx, rsi
    rdx = t177;

    // 0x1428f53ef: sub rsi, rdx
    rsi = v5827;

    // 0x1428f53f2: mov rdi, rsi
    rdi = v5845;

    // 0x1428f53ff: add rsi, rdi
    rsi = t178;

    // 0x1428f5407: add rcx, qword ptr [rbp - 0x48]
    rcx = t179;

    // 0x1428f540b: add rcx, rdx
    rcx = v5869;

    // 0x1428f540e: add rcx, rsi
    rcx = v5877;

    // 0x1428f541b: add rdx, rcx
    rdx = t180;

    // 0x1428f541e: add rdx, qword ptr [rbp - 0x10]
    rdx = t181;

    // 0x1428f5429: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5750;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5785;

    // 0x14038d65a: mov rsp, r12
    rsp = v5510;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t182;
    zmm0 = t183;
    zmm0 = t184;
    zmm0 = t185;
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;

    // 0x14038d691: mov r12, rsp
    r12 = v6731;

    // 0x1401bd969: mov rax, qword ptr [r12]
    rax = v5512;

    // 0x1401bd977: add rcx, rax
    rcx = t192;

    // 0x1401bd988: add rdx, rax
    rdx = t193;

    // 0x1401bd993: add rcx, qword ptr [r12 + 0xc0]
    rcx = t194;

    // 0x1401bd9a5: add rax, rcx
    rax = t195;

    // 0x1428f49ad: mov rbp, rsp
    rbp = v6823;

    // 0x1428f49b7: mov r13, r12
    r13 = v6740;

    // 0x1428f49ba: mov rax, qword ptr [r12]
    rax = v6763;

    // 0x1428f49c5: mov rax, qword ptr [r12 + 8]
    rax = v5502;

    // 0x1428f49d6: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v6784;

    // 0x1428f49e8: xor r8, rbx
    r8 = t196;

    // 0x1428f49f8: setb cl
    rcx = t197;

    // 0x1428f4a0b: seta r12b
    r12 = t198;

    // 0x1428f4a16: mov rsi, rdi
    rsi = v6917;

    // 0x1428f4a1c: mov rdx, rsi
    rdx = v6921;

    // 0x1428f4a1f: sub rdx, r8
    rdx = t199;

    // 0x1428f4a2c: add r9, rdx
    r9 = t200;

    // 0x1428f4a2f: imul r9, r12
    r9 = t201;

    // 0x1428f4a33: add r8, r14
    r8 = t202;

    // 0x1428f4a36: add r8, r9
    r8 = t203;

    // 0x1428f4a43: xor r9, rbx
    r9 = t204;

    // 0x1428f4a50: sub rdx, r9
    rdx = t205;

    // 0x1428f4a53: mov r11, rdx
    r11 = v6980;

    // 0x1428f4a56: mov r15, rdx
    r15 = v6980;

    // 0x1428f4a60: sub r11, r14
    r11 = t206;

    // 0x1428f4a63: add r11, qword ptr [r13 + 0x198]
    r11 = v7003;

    // 0x1428f4a71: mov rax, qword ptr [r13 + 0x88]
    rax = v5579;

    // 0x1428f4a7f: mov rdx, qword ptr [r13 + 0xf0]
    rdx = v5661;

    // 0x1428f4a8a: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x1428f4aac: add r8, r9
    r8 = t207;

    // 0x1428f4abd: xor r8, rbx
    r8 = t208;

    // 0x1428f4aca: add r9, r8
    r9 = t209;

    // 0x1428f4adb: xor r9, rbx
    r9 = t210;

    // 0x1428f4ae1: sub rdi, r9
    rdi = t211;

    // 0x1428f4aee: add r8, rdi
    r8 = t212;

    // 0x1428f4af1: imul r8, r12
    r8 = t213;

    // 0x1428f4af5: add r9, r11
    r9 = t214;

    // 0x1428f4afc: add r9, r8
    r9 = t215;

    // 0x1428f4b03: lea rdi, [r15 + rsi]
    rdi = t216;

    // 0x1428f4b07: imul rdi, r12
    rdi = t217;

    // 0x1428f4b19: xor r15, rbx
    r15 = t218;

    // 0x1428f4b1c: sub rax, r14
    rax = t219;

    // 0x1428f4b30: sub rdi, r15
    rdi = t220;

    // 0x1428f4b33: lea r8, [rdi + rax]
    r8 = t221;

    // 0x1428f4b37: imul r8, r12
    r8 = t222;

    // 0x1428f4b4a: seta al
    rax = t223;

    // 0x1428f4b4d: add rdi, rsi
    rdi = t224;

    // 0x1428f4b50: sub rdi, r8
    rdi = t225;

    // 0x1428f4b53: add r15, r14
    r15 = t226;

    // 0x1428f4b5d: add r15, r8
    r15 = t227;

    // 0x1428f4b60: imul rdi, rax
    rdi = t228;

    // 0x1428f4b64: mov r10, rax
    r10 = v7276;

    // 0x1428f4b6b: add r15, rdi
    r15 = t229;

    // 0x1428f4b7c: xor rdi, rbx
    rdi = t230;

    // 0x1428f4b89: xor r8, rbx
    r8 = t231;

    // 0x1428f4b8c: sub r8, r11
    r8 = t232;

    // 0x1428f4b8f: sub r8, rdi
    r8 = t233;

    // 0x1428f4b9c: add r9, r8
    r9 = t234;

    // 0x1428f4b9f: add rdi, r11
    rdi = t235;

    // 0x1428f4bac: add rax, rdi
    rax = t236;

    // 0x1428f4baf: imul r9, r12
    r9 = t237;

    // 0x1428f4bb3: add rax, r9
    rax = t238;

    // 0x1428f4bc4: xor rax, rbx
    rax = t239;

    // 0x1428f4bc7: mov r15, rbx
    r15 = v6875;

    // 0x1428f4bca: sub rsi, rax
    rsi = t240;

    // 0x1428f4bd7: add rdi, rsi
    rdi = t241;

    // 0x1428f4bda: or cl, r10b
    rcx = t242;

    // 0x1428f4bdd: movzx ecx, cl
    rcx = t243;

    // 0x1428f4be0: imul rcx, rdi
    rcx = t244;

    // 0x1428f4be4: add rax, r14
    rax = t245;

    // 0x1428f4be7: add rax, rcx
    rax = t246;

    // 0x1428f4bfb: mov r10, qword ptr [rbp - 0x30]
    r10 = v6860;

    // 0x1428f4bff: mov r8, r10
    r8 = v7515;

    // 0x1428f4c02: xor r8, rdi
    r8 = t247;

    // 0x1428f4c05: imul r8, rdi
    r8 = t248;

    // 0x1428f4c09: mov rcx, r8
    rcx = v7526;

    // 0x1428f4c0c: shr rcx, 0x3c
    rcx = t249;

    // 0x1428f4c10: mov rsi, r8
    rsi = v7526;

    // 0x1428f4c13: shr rsi, 0x20
    rsi = t250;

    // 0x1428f4c17: shr rsi, cl
    rsi = t251;

    // 0x1428f4c1a: xor rsi, r8
    rsi = t252;

    // 0x1428f4c27: mov r11, r10
    r11 = v7515;

    // 0x1428f4c2a: xor r11, r9
    r11 = t253;

    // 0x1428f4c2d: imul r11, r9
    r11 = t254;

    // 0x1428f4c31: mov rcx, r11
    rcx = v7573;

    // 0x1428f4c34: shr rcx, 0x3c
    rcx = t255;

    // 0x1428f4c38: mov r8, r11
    r8 = v7573;

    // 0x1428f4c3b: shr r8, 0x20
    r8 = t256;

    // 0x1428f4c3f: shr r8, cl
    r8 = t257;

    // 0x1428f4c42: imul rsi, rdi
    rsi = t258;

    // 0x1428f4c46: xor r8, r11
    r8 = t259;

    // 0x1428f4c49: imul r8, r9
    r8 = t260;

    // 0x1428f4c4d: xor r8, rsi
    r8 = t261;

    // 0x1428f4c5a: mov r11, r10
    r11 = v7515;

    // 0x1428f4c5d: xor r11, r9
    r11 = t262;

    // 0x1428f4c60: imul r11, r9
    r11 = t263;

    // 0x1428f4c64: mov rcx, r11
    rcx = v7635;

    // 0x1428f4c67: shr rcx, 0x3c
    rcx = t264;

    // 0x1428f4c6b: mov rbx, r11
    rbx = v7635;

    // 0x1428f4c6e: shr rbx, 0x20
    rbx = t265;

    // 0x1428f4c72: shr rbx, cl
    rbx = t266;

    // 0x1428f4c7f: add rdi, r8
    rdi = t267;

    // 0x1428f4c82: xor rbx, r11
    rbx = t268;

    // 0x1428f4c85: imul rbx, r9
    rbx = t269;

    // 0x1428f4c89: xor rbx, rsi
    rbx = t270;

    // 0x1428f4c96: xor r8, rbx
    r8 = t271;

    // 0x1428f4ca3: mov r11, r10
    r11 = v7515;

    // 0x1428f4ca6: xor r11, r9
    r11 = t272;

    // 0x1428f4ca9: imul r11, r9
    r11 = t273;

    // 0x1428f4cad: mov rcx, r11
    rcx = v7712;

    // 0x1428f4cb0: shr rcx, 0x3c
    rcx = t274;

    // 0x1428f4cb4: mov rbx, r11
    rbx = v7712;

    // 0x1428f4cb7: shr rbx, 0x20
    rbx = t275;

    // 0x1428f4cbb: shr rbx, cl
    rbx = t276;

    // 0x1428f4cbe: xor rbx, r11
    rbx = t277;

    // 0x1428f4cc1: imul rbx, r9
    rbx = t278;

    // 0x1428f4cc5: xor rbx, rsi
    rbx = t279;

    // 0x1428f4cd2: xor rcx, rbx
    rcx = t280;

    // 0x1428f4cd7: or rcx, r8
    rcx = t281;

    // 0x1428f4cda: sete bl
    rbx = t282;

    // 0x1428f4ce7: mov r9, r10
    r9 = v7515;

    // 0x1428f4cea: xor r9, r8
    r9 = t283;

    // 0x1428f4ced: imul r9, r8
    r9 = t284;

    // 0x1428f4cf1: mov rcx, r9
    rcx = v7795;

    // 0x1428f4cf4: shr rcx, 0x3c
    rcx = t285;

    // 0x1428f4cf8: mov r11, r9
    r11 = v7795;

    // 0x1428f4cfb: shr r11, 0x20
    r11 = t286;

    // 0x1428f4cff: shr r11, cl
    r11 = t287;

    // 0x1428f4d02: xor r11, r9
    r11 = t288;

    // 0x1428f4d05: imul r11, r8
    r11 = t289;

    // 0x1428f4d09: xor r11, rsi
    r11 = t290;

    // 0x1428f4d1b: sete sil
    rsi = t291;

    // 0x1428f4d1f: and esi, ebx
    rsi = t292;

    // 0x1428f4d21: imul rsi, rdi
    rsi = t293;

    // 0x1428f4d2f: mov r8, rdx
    r8 = v7047;

    // 0x1428f4d32: xor r8, rdi
    r8 = t294;

    // 0x1428f4d35: imul r8, rdi
    r8 = t295;

    // 0x1428f4d39: mov rcx, r8
    rcx = v7884;

    // 0x1428f4d3c: shr rcx, 0x3c
    rcx = t296;

    // 0x1428f4d40: mov r11, r8
    r11 = v7884;

    // 0x1428f4d43: shr r11, 0x20
    r11 = t297;

    // 0x1428f4d47: shr r11, cl
    r11 = t298;

    // 0x1428f4d54: mov rbx, rdx
    rbx = v7047;

    // 0x1428f4d57: xor rbx, r9
    rbx = t299;

    // 0x1428f4d5a: imul rbx, r9
    rbx = t300;

    // 0x1428f4d5e: mov rcx, rbx
    rcx = v7924;

    // 0x1428f4d61: shr rcx, 0x3c
    rcx = t301;

    // 0x1428f4d65: mov r14, rbx
    r14 = v7924;

    // 0x1428f4d68: shr r14, 0x20
    r14 = t302;

    // 0x1428f4d6c: shr r14, cl
    r14 = t303;

    // 0x1428f4d6f: xor r11, r8
    r11 = t304;

    // 0x1428f4d72: imul r11, rdi
    r11 = t305;

    // 0x1428f4d76: xor r14, rbx
    r14 = t306;

    // 0x1428f4d79: imul r14, r9
    r14 = t307;

    // 0x1428f4d7d: xor r14, r11
    r14 = t308;

    // 0x1428f4d8a: xor rdi, r14
    rdi = t309;

    // 0x1428f4d97: mov r9, rdx
    r9 = v7047;

    // 0x1428f4d9a: xor r9, r8
    r9 = t310;

    // 0x1428f4d9d: imul r9, r8
    r9 = t311;

    // 0x1428f4da1: mov rcx, r9
    rcx = v8002;

    // 0x1428f4da4: shr rcx, 0x3c
    rcx = t312;

    // 0x1428f4da8: mov rbx, r9
    rbx = v8002;

    // 0x1428f4dab: shr rbx, 0x20
    rbx = t313;

    // 0x1428f4daf: shr rbx, cl
    rbx = t314;

    // 0x1428f4db2: xor rbx, r9
    rbx = t315;

    // 0x1428f4db5: imul rbx, r8
    rbx = t316;

    // 0x1428f4db9: xor rbx, r11
    rbx = t317;

    // 0x1428f4dc6: xor rcx, rbx
    rcx = t318;

    // 0x1428f4dc9: mov eax, r15d
    rax = t319;

    // 0x1428f4dcc: and eax, r12d
    rax = t320;

    // 0x1428f4de0: sub r8, rsi
    r8 = t321;

    // 0x1428f4de3: imul r8, rax
    r8 = t322;

    // 0x1428f4de7: or rcx, rdi
    rcx = t323;

    // 0x1428f4dea: sete bl
    rbx = t324;

    // 0x1428f4df7: mov r9, rdx
    r9 = v7047;

    // 0x1428f4dfa: xor r9, rdi
    r9 = t325;

    // 0x1428f4dfd: imul r9, rdi
    r9 = t326;

    // 0x1428f4e01: mov rcx, r9
    rcx = v8114;

    // 0x1428f4e04: shr rcx, 0x3c
    rcx = t327;

    // 0x1428f4e08: mov r14, r9
    r14 = v8114;

    // 0x1428f4e0b: shr r14, 0x20
    r14 = t328;

    // 0x1428f4e0f: shr r14, cl
    r14 = t329;

    // 0x1428f4e12: xor r14, r9
    r14 = t330;

    // 0x1428f4e15: imul r14, rdi
    r14 = t331;

    // 0x1428f4e19: and r12b, bl
    r12 = t332;

    // 0x1428f4e1c: xor r14, r11
    r14 = t333;

    // 0x1428f4e2e: sete al
    rax = t334;

    // 0x1428f4e31: mov rbx, rax
    rbx = v8185;

    // 0x1428f4e3e: xor rdx, rdi
    rdx = t335;

    // 0x1428f4e41: imul rdx, rdi
    rdx = t336;

    // 0x1428f4e45: mov rcx, rdx
    rcx = v8198;

    // 0x1428f4e48: shr rcx, 0x3c
    rcx = t337;

    // 0x1428f4e4c: mov r9, rdx
    r9 = v8198;

    // 0x1428f4e4f: shr r9, 0x20
    r9 = t338;

    // 0x1428f4e53: shr r9, cl
    r9 = t339;

    // 0x1428f4e56: movzx eax, r12b
    rax = t340;

    // 0x1428f4e5a: and ebx, eax
    rbx = t341;

    // 0x1428f4e60: xor r9, rdx
    r9 = t342;

    // 0x1428f4e63: imul r9, rdi
    r9 = t343;

    // 0x1428f4e67: xor r9, r11
    r9 = t344;

    // 0x1428f4e71: add r8, rsi
    r8 = t345;

    // 0x1428f4e74: mov rax, r9
    rax = v8261;

    // 0x1428f4e77: sub rax, r8
    rax = t346;

    // 0x1428f4e84: add rcx, rax
    rcx = t347;

    // 0x1428f4e87: imul rcx, rbx
    rcx = t348;

    // 0x1428f4e8b: add rcx, r8
    rcx = t349;

    // 0x1428f4e8e: mov r12, rcx
    r12 = v8311;

    // 0x1428f4e9b: mov r8, r10
    r8 = v7515;

    // 0x1428f4e9e: xor r8, rsi
    r8 = t350;

    // 0x1428f4ea1: imul r8, rsi
    r8 = t351;

    // 0x1428f4ea5: mov rcx, r8
    rcx = v8332;

    // 0x1428f4ea8: shr rcx, 0x3c
    rcx = t352;

    // 0x1428f4eac: mov rdx, r8
    rdx = v8332;

    // 0x1428f4eaf: shr rdx, 0x20
    rdx = t353;

    // 0x1428f4eb3: shr rdx, cl
    rdx = t354;

    // 0x1428f4ec0: mov rbx, r10
    rbx = v7515;

    // 0x1428f4ec3: xor rbx, r11
    rbx = t355;

    // 0x1428f4ec6: imul rbx, r11
    rbx = t356;

    // 0x1428f4eca: mov rcx, rbx
    rcx = v8372;

    // 0x1428f4ecd: shr rcx, 0x3c
    rcx = t357;

    // 0x1428f4ed1: mov rax, rbx
    rax = v8372;

    // 0x1428f4ed4: shr rax, 0x20
    rax = t358;

    // 0x1428f4ed8: shr rax, cl
    rax = t359;

    // 0x1428f4edb: xor rdx, r8
    rdx = t360;

    // 0x1428f4ede: imul rdx, rsi
    rdx = t361;

    // 0x1428f4ee2: xor rax, rbx
    rax = t362;

    // 0x1428f4ee5: imul rax, r11
    rax = t363;

    // 0x1428f4ee9: xor rdx, rax
    rdx = t364;

    // 0x1428f4ef6: xor rsi, rdx
    rsi = t365;

    // 0x1428f4f03: mov r8, r10
    r8 = v7515;

    // 0x1428f4f06: xor r8, rdx
    r8 = t366;

    // 0x1428f4f09: imul r8, rdx
    r8 = t367;

    // 0x1428f4f0d: mov rcx, r8
    rcx = v8450;

    // 0x1428f4f10: shr rcx, 0x3c
    rcx = t368;

    // 0x1428f4f14: mov r11, r8
    r11 = v8450;

    // 0x1428f4f17: shr r11, 0x20
    r11 = t369;

    // 0x1428f4f1b: shr r11, cl
    r11 = t370;

    // 0x1428f4f1e: xor r11, r8
    r11 = t371;

    // 0x1428f4f21: imul r11, rdx
    r11 = t372;

    // 0x1428f4f25: xor r11, rax
    r11 = t373;

    // 0x1428f4f32: xor rcx, r11
    rcx = t374;

    // 0x1428f4f35: mov edx, r15d
    rdx = t375;

    // 0x1428f4f38: mov r9, qword ptr [rbp - 0x70]
    r9 = v7276;

    // 0x1428f4f3c: and dl, r9b
    rdx = t376;

    // 0x1428f4f4d: sub r8, r12
    r8 = t377;

    // 0x1428f4f50: movzx edx, dl
    rdx = t378;

    // 0x1428f4f57: imul r8, rdx
    r8 = t379;

    // 0x1428f4f5b: mov r13, r8
    r13 = v8554;

    // 0x1428f4f5e: or rcx, rsi
    rcx = t380;

    // 0x1428f4f61: sete dl
    rdx = t381;

    // 0x1428f4f6e: mov r11, r10
    r11 = v7515;

    // 0x1428f4f71: xor r11, rsi
    r11 = t382;

    // 0x1428f4f74: imul r11, rsi
    r11 = t383;

    // 0x1428f4f78: mov rcx, r11
    rcx = v8580;

    // 0x1428f4f7b: shr rcx, 0x3c
    rcx = t384;

    // 0x1428f4f7f: mov rbx, r11
    rbx = v8580;

    // 0x1428f4f82: shr rbx, 0x20
    rbx = t385;

    // 0x1428f4f86: shr rbx, cl
    rbx = t386;

    // 0x1428f4f89: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7072;

    // 0x1428f4f8d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7102;

    // 0x1428f4f91: mov r8, qword ptr [rbp - 0x18]
    r8 = v7200;

    // 0x1428f4f99: and dl, r9b
    rdx = t387;

    // 0x1428f4f9c: xor rbx, r11
    rbx = t388;

    // 0x1428f4f9f: imul rbx, rsi
    rbx = t389;

    // 0x1428f4fa3: xor rbx, rax
    rbx = t390;

    // 0x1428f4fb8: sete sil
    rsi = t391;

    // 0x1428f4fbc: movzx ecx, dl
    rcx = t392;

    // 0x1428f4fbf: and esi, ecx
    rsi = t393;

    // 0x1428f4fcf: xor r10, rdx
    r10 = t394;

    // 0x1428f4fd2: imul r10, rdx
    r10 = t395;

    // 0x1428f4fd6: mov rcx, r10
    rcx = v8697;

    // 0x1428f4fd9: shr rcx, 0x3c
    rcx = t396;

    // 0x1428f4fdd: mov r14, r10
    r14 = v8697;

    // 0x1428f4fe0: shr r14, 0x20
    r14 = t397;

    // 0x1428f4fe4: shr r14, cl
    r14 = t398;

    // 0x1428f4fe7: xor r14, r10
    r14 = t399;

    // 0x1428f4fea: imul r14, rdx
    r14 = t400;

    // 0x1428f4fee: xor r14, rax
    r14 = t401;

    // 0x1428f4ff1: mov rax, r14
    rax = v8737;

    // 0x1428f4ff4: mov r10, r12
    r10 = v8319;

    // 0x1428f4ffb: sub rax, r12
    rax = t402;

    // 0x1428f4ffe: sub rax, r13
    rax = t403;

    // 0x1428f5001: mov r9, r13
    r9 = v8558;

    // 0x1428f5012: add r12, rax
    r12 = t404;

    // 0x1428f5015: imul r12, rsi
    r12 = t405;

    // 0x1428f5038: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7034;

    // 0x1428f503c: mov r11, rsi
    r11 = v8829;

    // 0x1428f503f: xor r11, rax
    r11 = t406;

    // 0x1428f5042: imul r11, rax
    r11 = t407;

    // 0x1428f5046: mov rcx, r11
    rcx = v8840;

    // 0x1428f5049: shr rcx, 0x3c
    rcx = t408;

    // 0x1428f504d: mov rdx, r11
    rdx = v8840;

    // 0x1428f5050: shr rdx, 0x20
    rdx = t409;

    // 0x1428f5054: shr rdx, cl
    rdx = t410;

    // 0x1428f5061: mov r8, qword ptr [rbp - 8]
    r8 = v7179;

    // 0x1428f5069: xor rdx, r11
    rdx = t411;

    // 0x1428f506c: imul rdx, rax
    rdx = t412;

    // 0x1428f507a: mov rbx, rsi
    rbx = v8829;

    // 0x1428f507d: mov rax, rsi
    rax = v8829;

    // 0x1428f5080: xor rbx, r11
    rbx = t413;

    // 0x1428f5083: imul rbx, r11
    rbx = t414;

    // 0x1428f5087: mov rcx, rbx
    rcx = v8908;

    // 0x1428f508a: shr rcx, 0x3c
    rcx = t415;

    // 0x1428f508e: mov rsi, rbx
    rsi = v8908;

    // 0x1428f5091: shr rsi, 0x20
    rsi = t416;

    // 0x1428f5095: shr rsi, cl
    rsi = t417;

    // 0x1428f5098: xor rsi, rbx
    rsi = t418;

    // 0x1428f509b: imul rsi, r11
    rsi = t419;

    // 0x1428f509f: xor rdx, rsi
    rdx = t420;

    // 0x1428f50ac: mov rbx, rax
    rbx = v8899;

    // 0x1428f50af: xor rbx, r11
    rbx = t421;

    // 0x1428f50b2: imul rbx, r11
    rbx = t422;

    // 0x1428f50b6: mov rcx, rbx
    rcx = v8966;

    // 0x1428f50b9: shr rcx, 0x3c
    rcx = t423;

    // 0x1428f50bd: mov r13, rbx
    r13 = v8966;

    // 0x1428f50c0: shr r13, 0x20
    r13 = t424;

    // 0x1428f50c4: shr r13, cl
    r13 = t425;

    // 0x1428f50d1: xor rcx, rdx
    rcx = t426;

    // 0x1428f50d4: xor r13, rbx
    r13 = t427;

    // 0x1428f50d7: imul r13, r11
    r13 = t428;

    // 0x1428f50db: xor r13, rsi
    r13 = t429;

    // 0x1428f50e8: xor rbx, r13
    rbx = t430;

    // 0x1428f50eb: mov r11d, r15d
    r11 = t431;

    // 0x1428f50ee: mov r8b, byte ptr [rbp - 0x18]
    r8 = t432;

    // 0x1428f50f2: and r11b, r8b
    r11 = t433;

    // 0x1428f50f5: lea r13, [r9 + r12]
    r13 = t434;

    // 0x1428f50f9: add r13, r10
    r13 = t435;

    // 0x1428f5106: sub rdi, r13
    rdi = t436;

    // 0x1428f5109: movzx edx, r11b
    rdx = t437;

    // 0x1428f5111: imul rdi, rdx
    rdi = t438;

    // 0x1428f5115: or rbx, rcx
    rbx = t439;

    // 0x1428f5118: sete bl
    rbx = t440;

    // 0x1428f5125: mov rdx, rax
    rdx = v8899;

    // 0x1428f5128: mov r9, rax
    r9 = v8899;

    // 0x1428f512b: xor rdx, r10
    rdx = t441;

    // 0x1428f512e: imul rdx, r10
    rdx = t442;

    // 0x1428f5132: mov rcx, rdx
    rcx = v9104;

    // 0x1428f5135: shr rcx, 0x3c
    rcx = t443;

    // 0x1428f5139: mov rax, rdx
    rax = v9104;

    // 0x1428f513c: shr rax, 0x20
    rax = t444;

    // 0x1428f5140: shr rax, cl
    rax = t445;

    // 0x1428f514d: mov r15, qword ptr [rbp - 0x10]
    r15 = v7338;

    // 0x1428f5151: mov r11, qword ptr [rbp - 0x28]
    r11 = v7423;

    // 0x1428f5159: xor rax, rdx
    rax = t446;

    // 0x1428f515c: imul rax, r10
    rax = t447;

    // 0x1428f5160: and bl, r8b
    rbx = t448;

    // 0x1428f5163: xor rax, rsi
    rax = t449;

    // 0x1428f5180: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7494;

    // 0x1428f5187: mov rax, qword ptr [rax + rcx]
    rax = v9137;

    // 0x1428f518f: sete r15b
    r15 = t450;

    // 0x1428f519d: xor r9, rax
    r9 = t451;

    // 0x1428f51a0: imul r9, rax
    r9 = t452;

    // 0x1428f51a4: mov rcx, r9
    rcx = v9220;

    // 0x1428f51a7: shr rcx, 0x3c
    rcx = t453;

    // 0x1428f51ab: mov r8, r9
    r8 = v9220;

    // 0x1428f51ae: shr r8, 0x20
    r8 = t454;

    // 0x1428f51b2: shr r8, cl
    r8 = t455;

    // 0x1428f51b5: movzx ecx, bl
    rcx = t456;

    // 0x1428f51b8: and r15d, ecx
    r15 = t457;

    // 0x1428f51bb: xor r8, r9
    r8 = t458;

    // 0x1428f51be: imul r8, rax
    r8 = t459;

    // 0x1428f51c2: xor r8, rsi
    r8 = t460;

    // 0x1428f51c5: sub r8, qword ptr [rbp - 0x50]
    r8 = t461;

    // 0x1428f51c9: sub r8, qword ptr [rbp - 0x58]
    r8 = t462;

    // 0x1428f51cd: sub r8, r12
    r8 = t463;

    // 0x1428f51d0: sub r8, rdi
    r8 = t464;

    // 0x1428f51dd: add rcx, r8
    rcx = t465;

    // 0x1428f51e0: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6847;

    // 0x1428f51e7: add r13, r9
    r13 = t466;

    // 0x1428f51ea: add r13, rdi
    r13 = t467;

    // 0x1428f51f7: add rax, r13
    rax = t468;

    // 0x1428f51fa: imul rcx, r15
    rcx = t469;

    // 0x1428f51fe: add rax, rcx
    rax = t470;

    // 0x1428f520f: mov rax, qword ptr [rbp - 0x60]
    rax = v7451;

    // 0x1428f5213: xor rdx, rax
    rdx = t471;

    // 0x1428f5216: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6860;

    // 0x1428f521a: sub rsi, rdx
    rsi = t472;

    // 0x1428f5227: add rcx, rsi
    rcx = t473;

    // 0x1428f5234: xor rsi, rax
    rsi = t474;

    // 0x1428f5237: add r9, qword ptr [rbp - 0x48]
    r9 = t475;

    // 0x1428f5245: add rdi, r9
    rdi = t476;

    // 0x1428f5248: sub r9, rsi
    r9 = t477;

    // 0x1428f5255: add r8, r9
    r8 = t478;

    // 0x1428f5258: add r9, r14
    r9 = t479;

    // 0x1428f525b: mov r11, qword ptr [rbp - 0x68]
    r11 = v8541;

    // 0x1428f525f: imul r8, r11
    r8 = t480;

    // 0x1428f5263: sub r9, r8
    r9 = t481;

    // 0x1428f5270: add r10, r9
    r10 = t482;

    // 0x1428f5273: mov r14, qword ptr [rbp - 0x20]
    r14 = v8670;

    // 0x1428f5277: imul r10, r14
    r10 = t483;

    // 0x1428f527b: or r14, r11
    r14 = t484;

    // 0x1428f527e: mov r11, qword ptr [rbp - 8]
    r11 = v9065;

    // 0x1428f5282: or r11, r15
    r11 = t485;

    // 0x1428f528f: add r9, rdx
    r9 = t486;

    // 0x1428f5292: mov rdx, r14
    rdx = v9486;

    // 0x1428f5295: mov r13, qword ptr [rbp - 0x90]
    r13 = v8062;

    // 0x1428f529c: or rdx, r13
    rdx = t487;

    // 0x1428f529f: mov rbx, r11
    rbx = v9495;

    // 0x1428f52a2: mov r15, r11
    r15 = v9495;

    // 0x1428f52a9: mov r11, qword ptr [rbp - 0x80]
    r11 = v8232;

    // 0x1428f52ad: or rbx, r11
    rbx = t488;

    // 0x1428f52b0: or rbx, rdx
    rbx = t489;

    // 0x1428f52b3: imul rcx, rbx
    rcx = t490;

    // 0x1428f52b7: add r9, rcx
    r9 = t491;

    // 0x1428f52ba: mov r12, qword ptr [rbp - 0x78]
    r12 = v6845;

    // 0x1428f52be: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9353;

    // 0x1428f52cb: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7224;

    // 0x1428f52d2: add rcx, qword ptr [rbp - 0xb8]
    rcx = t492;

    // 0x1428f52d9: or rdx, r11
    rdx = t493;

    // 0x1428f52dc: imul rdx, rcx
    rdx = t494;

    // 0x1428f52e0: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7011;

    // 0x1428f52e7: sub rcx, rdx
    rcx = t495;

    // 0x1428f52ea: add rdx, qword ptr [rbp - 0x38]
    rdx = t496;

    // 0x1428f52ee: imul rcx, r15
    rcx = t497;

    // 0x1428f52f2: add rdx, rcx
    rdx = t498;

    // 0x1428f5307: xor rcx, rax
    rcx = t499;

    // 0x1428f530a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6873;

    // 0x1428f5311: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7034;

    // 0x1428f5315: sub rdx, r9
    rdx = t500;

    // 0x1428f5318: sub rdx, rcx
    rdx = t501;

    // 0x1428f531b: mov r15, rdx
    r15 = v9675;

    // 0x1428f5328: add rdx, r15
    rdx = t502;

    // 0x1428f532b: imul rdx, rbx
    rdx = t503;

    // 0x1428f532f: add rcx, r9
    rcx = t504;

    // 0x1428f533c: add r9, rcx
    r9 = t505;

    // 0x1428f533f: add r9, rdx
    r9 = t506;

    // 0x1428f5354: xor rcx, rax
    rcx = t507;

    // 0x1428f5357: mov rax, qword ptr [rbp - 0x28]
    rax = v9196;

    // 0x1428f535b: sub rcx, rax
    rcx = t508;

    // 0x1428f5368: add rdx, rcx
    rdx = t509;

    // 0x1428f536b: imul rdx, r14
    rdx = t510;

    // 0x1428f536f: add rdx, rax
    rdx = t511;

    // 0x1428f537a: add r8, rsi
    r8 = t512;

    // 0x1428f5387: add rcx, r8
    rcx = t513;

    // 0x1428f538a: add rcx, r10
    rcx = t514;

    // 0x1428f539f: add rcx, qword ptr [rbp - 0x88]
    rcx = t515;

    // 0x1428f53a6: mov rdx, r11
    rdx = v9538;

    // 0x1428f53a9: imul rcx, r11
    rcx = t516;

    // 0x1428f53ad: add rdi, rcx
    rdi = t517;

    // 0x1428f53b8: or rdx, r13
    rdx = t518;

    // 0x1428f53c5: imul rcx, rdx
    rcx = t519;

    // 0x1428f53da: imul rsi, rdx
    rsi = t520;

    // 0x1428f53e8: add rdx, rsi
    rdx = t521;

    // 0x1428f53eb: imul rdx, r14
    rdx = t522;

    // 0x1428f53ef: sub rsi, rdx
    rsi = t523;

    // 0x1428f53f2: mov rdi, rsi
    rdi = v9901;

    // 0x1428f53ff: add rsi, rdi
    rsi = t524;

    // 0x1428f5402: imul rsi, qword ptr [rbp - 8]
    rsi = t525;

    // 0x1428f5407: add rcx, qword ptr [rbp - 0x48]
    rcx = t526;

    // 0x1428f540b: add rcx, rdx
    rcx = t527;

    // 0x1428f540e: add rcx, rsi
    rcx = t528;

    // 0x1428f541b: add rdx, rcx
    rdx = t529;

    // 0x1428f541e: add rdx, qword ptr [rbp - 0x10]
    rdx = t530;

    // 0x1428f5429: pop rbp
    rbp = v5919;

    // 0x1404139ae: mov rsp, r12
    rsp = v9566;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9558;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v9635;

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
    rax = v9717;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404139be: ret
    rsp = 0x7fff001ff060;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t531;
    *(uint8_t*)0x7fff001fee4e = t532;
    *(uint8_t*)0x7fff001fee4d = t533;
    *(uint8_t*)0x7fff001fee4c = t534;
    *(uint8_t*)0x7fff001fee4b = t535;
    *(uint8_t*)0x7fff001fee4a = t536;
    *(uint8_t*)0x7fff001fee49 = t537;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t538;
    *(uint8_t*)0x7fff001fee76 = t539;
    *(uint8_t*)0x7fff001fee75 = t540;
    *(uint8_t*)0x7fff001fee74 = t541;
    *(uint8_t*)0x7fff001fee73 = t542;
    *(uint8_t*)0x7fff001fee72 = t543;
    *(uint8_t*)0x7fff001fee71 = t544;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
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
    *(uint8_t*)0x7fff001fee97 = t545;
    *(uint8_t*)0x7fff001fee96 = t546;
    *(uint8_t*)0x7fff001fee95 = t547;
    *(uint8_t*)0x7fff001fee94 = t548;
    *(uint8_t*)0x7fff001fee93 = t549;
    *(uint8_t*)0x7fff001fee92 = t550;
    *(uint8_t*)0x7fff001fee91 = t551;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t552;
    *(uint8_t*)0x7fff001feece = t553;
    *(uint8_t*)0x7fff001feecd = t554;
    *(uint8_t*)0x7fff001feecc = t555;
    *(uint8_t*)0x7fff001feecb = t556;
    *(uint8_t*)0x7fff001feeca = t557;
    *(uint8_t*)0x7fff001feec9 = t558;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t559;
    *(uint8_t*)0x7fff001fee26 = t560;
    *(uint8_t*)0x7fff001fee25 = t561;
    *(uint8_t*)0x7fff001fee24 = t562;
    *(uint8_t*)0x7fff001fee23 = t563;
    *(uint8_t*)0x7fff001fee22 = t564;
    *(uint8_t*)0x7fff001fee21 = t565;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t566;
    *(uint8_t*)0x7fff001fef2e = t567;
    *(uint8_t*)0x7fff001fef2d = t568;
    *(uint8_t*)0x7fff001fef2c = t569;
    *(uint8_t*)0x7fff001fef2b = t570;
    *(uint8_t*)0x7fff001fef2a = t571;
    *(uint8_t*)0x7fff001fef29 = t572;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t573;
    *(uint8_t*)0x7fff001fef3e = t574;
    *(uint8_t*)0x7fff001fef3d = t575;
    *(uint8_t*)0x7fff001fef3c = t576;
    *(uint8_t*)0x7fff001fef3b = t577;
    *(uint8_t*)0x7fff001fef3a = t578;
    *(uint8_t*)0x7fff001fef39 = t579;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t580;
    *(uint8_t*)0x7fff001fef46 = t581;
    *(uint8_t*)0x7fff001fef45 = t582;
    *(uint8_t*)0x7fff001fef44 = t583;
    *(uint8_t*)0x7fff001fef43 = t584;
    *(uint8_t*)0x7fff001fef42 = t585;
    *(uint8_t*)0x7fff001fef41 = t586;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t587;
    *(uint8_t*)0x7fff001fef66 = t588;
    *(uint8_t*)0x7fff001fef65 = t589;
    *(uint8_t*)0x7fff001fef64 = t590;
    *(uint8_t*)0x7fff001fef63 = t591;
    *(uint8_t*)0x7fff001fef62 = t592;
    *(uint8_t*)0x7fff001fef61 = t593;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t594;
    *(uint8_t*)0x7fff001fef96 = t595;
    *(uint8_t*)0x7fff001fef95 = t596;
    *(uint8_t*)0x7fff001fef94 = t597;
    *(uint8_t*)0x7fff001fef93 = t598;
    *(uint8_t*)0x7fff001fef92 = t599;
    *(uint8_t*)0x7fff001fef91 = t600;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t601;
    *(uint8_t*)0x7fff001fef9e = t602;
    *(uint8_t*)0x7fff001fef9d = t603;
    *(uint8_t*)0x7fff001fef9c = t604;
    *(uint8_t*)0x7fff001fef9b = t605;
    *(uint8_t*)0x7fff001fef9a = t606;
    *(uint8_t*)0x7fff001fef99 = t607;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t608;
    *(uint8_t*)0x7fff001fefb6 = t609;
    *(uint8_t*)0x7fff001fefb5 = t610;
    *(uint8_t*)0x7fff001fefb4 = t611;
    *(uint8_t*)0x7fff001fefb3 = t612;
    *(uint8_t*)0x7fff001fefb2 = t613;
    *(uint8_t*)0x7fff001fefb1 = t614;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403e23d4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14121041d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14121042b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141210440: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1428f49ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t587;
    *(uint8_t*)0x7fff001fee36 = t588;
    *(uint8_t*)0x7fff001fee35 = t589;
    *(uint8_t*)0x7fff001fee34 = t590;
    *(uint8_t*)0x7fff001fee33 = t591;
    *(uint8_t*)0x7fff001fee32 = t592;
    *(uint8_t*)0x7fff001fee31 = t593;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428f49be: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x88;
    *(uint8_t*)0x7fff001fed8e = 0x5e;
    *(uint8_t*)0x7fff001fed8d = 0x4e;
    *(uint8_t*)0x7fff001fed8c = 0xa4;
    *(uint8_t*)0x7fff001fed8b = 0x4b;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0x90;
    *(uint64_t*)0x7fff001fed88 = v2807;

    // 0x1428f49ca: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t615;
    *(uint8_t*)0x7fff001fee06 = t616;
    *(uint8_t*)0x7fff001fee05 = t617;
    *(uint8_t*)0x7fff001fee04 = t618;
    *(uint8_t*)0x7fff001fee03 = t619;
    *(uint8_t*)0x7fff001fee02 = t620;
    *(uint8_t*)0x7fff001fee01 = t621;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x1428f49f5: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1119de2a0dd749e5;

    // 0x1428f4a08: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x1119de2a0dd749e6;

    // 0x1428f4a59: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xe5;
    *(uint8_t*)0x7fff001fed7e = 0x1e;
    *(uint8_t*)0x7fff001fed7d = 0x81;
    *(uint8_t*)0x7fff001fed7c = 0x78;
    *(uint8_t*)0x7fff001fed7b = 0xaf;
    *(uint8_t*)0x7fff001fed7a = 0xce;
    *(uint8_t*)0x7fff001fed79 = 0xb8;
    *(uint64_t*)0x7fff001fed78 = v2940;

    // 0x1428f4a6a: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x83;
    *(uint8_t*)0x7fff001fed76 = 0xa1;
    *(uint8_t*)0x7fff001fed75 = 0xd6;
    *(uint8_t*)0x7fff001fed74 = 0xb3;
    *(uint8_t*)0x7fff001fed73 = 0x2;
    *(uint8_t*)0x7fff001fed72 = 0xd9;
    *(uint8_t*)0x7fff001fed71 = 0xb0;
    *(uint64_t*)0x7fff001fed70 = v2971;

    // 0x1428f4a86: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2994;

    // 0x1428f4a9b: mov qword ptr [r10 + r8], rax
    *(uint8_t*)0x7fff001fed6f = t622;
    *(uint8_t*)0x7fff001fed6e = t623;
    *(uint8_t*)0x7fff001fed6d = t624;
    *(uint8_t*)0x7fff001fed6c = t625;
    *(uint8_t*)0x7fff001fed6b = t626;
    *(uint8_t*)0x7fff001fed6a = t627;
    *(uint8_t*)0x7fff001fed69 = t628;
    *(uint64_t*)0x7fff001fed68 = v2990;

    // 0x1428f4aaf: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3032;

    // 0x1428f4acd: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3062;

    // 0x1428f4af8: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2992;

    // 0x1428f4aff: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3139;

    // 0x1428f4b0b: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3160;

    // 0x1428f4b1f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t629;
    *(uint8_t*)0x7fff001fed86 = t630;
    *(uint8_t*)0x7fff001fed85 = t631;
    *(uint8_t*)0x7fff001fed84 = t632;
    *(uint8_t*)0x7fff001fed83 = t633;
    *(uint8_t*)0x7fff001fed82 = t634;
    *(uint8_t*)0x7fff001fed81 = t635;
    *(uint64_t*)0x7fff001fed80 = v3184;

    // 0x1428f4b47: cmp rbx, r9
    *(bytes<0>*)<sym> = 0xd9b016aac2711b7e;

    // 0x1428f4b56: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2833;

    // 0x1428f4b67: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3236;

    // 0x1428f4b6e: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t636;
    *(uint8_t*)0x7fff001fee26 = t637;
    *(uint8_t*)0x7fff001fee25 = t638;
    *(uint8_t*)0x7fff001fee24 = t639;
    *(uint8_t*)0x7fff001fee23 = t640;
    *(uint8_t*)0x7fff001fee22 = t641;
    *(uint8_t*)0x7fff001fee21 = t642;
    *(uint64_t*)0x7fff001fee20 = v3298;

    // 0x1428f4bb6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3383;

    // 0x1428f4bea: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x37;
    *(uint8_t*)0x7fff001fed9e = 0x52;
    *(uint8_t*)0x7fff001fed9d = 0x2f;
    *(uint8_t*)0x7fff001fed9c = 0x6a;
    *(uint8_t*)0x7fff001fed9b = 0xd1;
    *(uint8_t*)0x7fff001fed9a = 0x98;
    *(uint8_t*)0x7fff001fed99 = 0x52;
    *(uint64_t*)0x7fff001fed98 = v3452;

    // 0x1428f4d18: cmp r11, rcx
    *(bytes<0>*)<sym> = t643;

    // 0x1428f4d1f: and esi, ebx
    *(bytes<0>*)<sym> = t644;

    // 0x1428f4dcf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4018;

    // 0x1428f4e2b: cmp r14, rcx
    *(bytes<0>*)<sym> = t645;

    // 0x1428f4e56: movzx eax, r12b
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x1428f4e5a: and ebx, eax
    *(bytes<0>*)<sym> = t648;

    // 0x1428f4e5c: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t649;
    *(uint8_t*)0x7fff001fedb6 = t650;
    *(uint8_t*)0x7fff001fedb5 = t651;
    *(uint8_t*)0x7fff001fedb4 = t652;
    *(uint8_t*)0x7fff001fedb3 = t653;
    *(uint8_t*)0x7fff001fedb2 = t654;
    *(uint8_t*)0x7fff001fedb1 = t655;
    *(uint64_t*)0x7fff001fedb0 = v4188;

    // 0x1428f4e6a: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t656;
    *(uint8_t*)0x7fff001fedae = t657;
    *(uint8_t*)0x7fff001fedad = t658;
    *(uint8_t*)0x7fff001fedac = t659;
    *(uint8_t*)0x7fff001fedab = t660;
    *(uint8_t*)0x7fff001fedaa = t661;
    *(uint8_t*)0x7fff001feda9 = t662;
    *(uint64_t*)0x7fff001feda8 = v4217;

    // 0x1428f4f3f: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1428f4f53: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4494;

    // 0x1428f4f95: mov qword ptr [r8 + rdi], rcx
    *(uint64_t*)0x7fff001fed68 = v4564;

    // 0x1428f4fb0: cmp rbx, rcx
    *(bytes<0>*)<sym> = t663;

    // 0x1428f4fc1: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4620;

    // 0x1428f4ff7: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t664;
    *(uint8_t*)0x7fff001fede6 = t665;
    *(uint8_t*)0x7fff001fede5 = t666;
    *(uint8_t*)0x7fff001fede4 = t667;
    *(uint8_t*)0x7fff001fede3 = t668;
    *(uint8_t*)0x7fff001fede2 = t669;
    *(uint8_t*)0x7fff001fede1 = t670;
    *(uint64_t*)0x7fff001fede0 = v4275;

    // 0x1428f5004: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v4511;

    // 0x1428f5023: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9f7f23bba890d7f2;

    // 0x1428f5026: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3411;

    // 0x1428f5065: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x1a;
    *(uint8_t*)0x7fff001fed6e = 0xe1;
    *(uint8_t*)0x7fff001fed6d = 0xfe;
    *(uint8_t*)0x7fff001fed6c = 0x86;
    *(uint8_t*)0x7fff001fed6b = 0x50;
    *(uint8_t*)0x7fff001fed6a = 0x51;
    *(uint8_t*)0x7fff001fed69 = 0x37;
    *(uint64_t*)0x7fff001fed68 = v4562;

    // 0x1428f510d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5012;

    // 0x1428f5155: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v5084;

    // 0x1428f5173: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc55ea337c739a4e4;

    // 0x1428f518b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5143;

    // 0x1428f5201: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t671;
    *(uint8_t*)0x7fff001fee26 = t672;
    *(uint8_t*)0x7fff001fee25 = t673;
    *(uint8_t*)0x7fff001fee24 = t674;
    *(uint8_t*)0x7fff001fee23 = t675;
    *(uint8_t*)0x7fff001fee22 = t676;
    *(uint8_t*)0x7fff001fee21 = t677;
    *(uint64_t*)0x7fff001fee20 = v5297;

    // 0x1428f52a5: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v5439;

    // 0x1428f52c2: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t678;
    *(uint8_t*)0x7fff001fee46 = t679;
    *(uint8_t*)0x7fff001fee45 = t680;
    *(uint8_t*)0x7fff001fee44 = t681;
    *(uint8_t*)0x7fff001fee43 = t682;
    *(uint8_t*)0x7fff001fee42 = t683;
    *(uint8_t*)0x7fff001fee41 = t684;
    *(uint64_t*)0x7fff001fee40 = v5512;

    // 0x1428f52c6: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t685;
    *(uint8_t*)0x7fff001fee4e = t686;
    *(uint8_t*)0x7fff001fee4d = t687;
    *(uint8_t*)0x7fff001fee4c = t688;
    *(uint8_t*)0x7fff001fee4b = t689;
    *(uint8_t*)0x7fff001fee4a = t690;
    *(uint8_t*)0x7fff001fee49 = t691;
    *(uint64_t*)0x7fff001fee48 = v5502;

    // 0x1428f52f5: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t692;
    *(uint8_t*)0x7fff001feece = t693;
    *(uint8_t*)0x7fff001feecd = t694;
    *(uint8_t*)0x7fff001feecc = t695;
    *(uint8_t*)0x7fff001feecb = t696;
    *(uint8_t*)0x7fff001feeca = t697;
    *(uint8_t*)0x7fff001feec9 = t698;
    *(uint64_t*)0x7fff001feec8 = v5579;

    // 0x1428f5342: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t699;
    *(uint8_t*)0x7fff001fef36 = t700;
    *(uint8_t*)0x7fff001fef35 = t701;
    *(uint8_t*)0x7fff001fef34 = t702;
    *(uint8_t*)0x7fff001fef33 = t703;
    *(uint8_t*)0x7fff001fef32 = t704;
    *(uint8_t*)0x7fff001fef31 = t705;
    *(uint64_t*)0x7fff001fef30 = v5661;

    // 0x1428f5372: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v5713;

    // 0x1428f538d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5750;

    // 0x1428f53b0: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001fefef = t706;
    *(uint8_t*)0x7fff001fefee = t707;
    *(uint8_t*)0x7fff001fefed = t708;
    *(uint8_t*)0x7fff001fefec = t709;
    *(uint8_t*)0x7fff001fefeb = t710;
    *(uint8_t*)0x7fff001fefea = t711;
    *(uint8_t*)0x7fff001fefe9 = t712;
    *(uint64_t*)0x7fff001fefe8 = v5785;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v5923;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t713;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2644;
    *(uint8_t*)0x7fff001ff016 = v2645;
    *(uint8_t*)0x7fff001ff015 = v2646;
    *(uint8_t*)0x7fff001ff014 = v2647;
    *(uint8_t*)0x7fff001ff013 = v2648;
    *(uint8_t*)0x7fff001ff012 = v2649;
    *(uint8_t*)0x7fff001ff011 = v2650;
    *(uint8_t*)0x7fff001ff010 = v2651;
    *(uint8_t*)0x7fff001ff00f = v2625;
    *(uint8_t*)0x7fff001ff00e = v2626;
    *(uint8_t*)0x7fff001ff00d = v2627;
    *(uint8_t*)0x7fff001ff00c = v2628;
    *(uint8_t*)0x7fff001ff00b = v2629;
    *(uint8_t*)0x7fff001ff00a = v2630;
    *(uint8_t*)0x7fff001ff009 = v2631;
    *(uint128_t*)0x7fff001ff008 = v6009;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t714;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2595;
    *(uint8_t*)0x7fff001feff6 = v2596;
    *(uint8_t*)0x7fff001feff5 = v2597;
    *(uint8_t*)0x7fff001feff4 = v2598;
    *(uint8_t*)0x7fff001feff3 = v2599;
    *(uint8_t*)0x7fff001feff2 = v2600;
    *(uint8_t*)0x7fff001feff1 = v2601;
    *(uint8_t*)0x7fff001feff0 = v2602;
    *(uint8_t*)0x7fff001fefef = v2584;
    *(uint8_t*)0x7fff001fefee = v2585;
    *(uint8_t*)0x7fff001fefed = v2586;
    *(uint8_t*)0x7fff001fefec = v2587;
    *(uint8_t*)0x7fff001fefeb = v2588;
    *(uint8_t*)0x7fff001fefea = v2589;
    *(uint8_t*)0x7fff001fefe9 = v2590;
    *(uint128_t*)0x7fff001fefe8 = v6070;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t715;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2535;
    *(uint8_t*)0x7fff001fefc6 = v2536;
    *(uint8_t*)0x7fff001fefc5 = v2537;
    *(uint8_t*)0x7fff001fefc4 = v2538;
    *(uint8_t*)0x7fff001fefc3 = v2539;
    *(uint8_t*)0x7fff001fefc2 = v2540;
    *(uint8_t*)0x7fff001fefc1 = v2541;
    *(uint8_t*)0x7fff001fefc0 = v2542;
    *(uint8_t*)0x7fff001fefbf = v2524;
    *(uint8_t*)0x7fff001fefbe = v2525;
    *(uint8_t*)0x7fff001fefbd = v2526;
    *(uint8_t*)0x7fff001fefbc = v2527;
    *(uint8_t*)0x7fff001fefbb = v2528;
    *(uint8_t*)0x7fff001fefba = v2529;
    *(uint8_t*)0x7fff001fefb9 = v2530;
    *(uint128_t*)0x7fff001fefb8 = v6161;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t716;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2494;
    *(uint8_t*)0x7fff001fefa6 = v2495;
    *(uint8_t*)0x7fff001fefa5 = v2496;
    *(uint8_t*)0x7fff001fefa4 = v2497;
    *(uint8_t*)0x7fff001fefa3 = v2498;
    *(uint8_t*)0x7fff001fefa2 = v2499;
    *(uint8_t*)0x7fff001fefa1 = v2500;
    *(uint8_t*)0x7fff001fef9f = v2483;
    *(uint8_t*)0x7fff001fef9e = v2484;
    *(uint8_t*)0x7fff001fef9d = v2485;
    *(uint8_t*)0x7fff001fef9c = v2486;
    *(uint8_t*)0x7fff001fef9b = v2487;
    *(uint8_t*)0x7fff001fef9a = v2488;
    *(uint8_t*)0x7fff001fef99 = v2489;
    *(uint128_t*)0x7fff001fef98 = v6222;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t717;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2472;
    *(uint8_t*)0x7fff001fef96 = v2473;
    *(uint8_t*)0x7fff001fef95 = v2474;
    *(uint8_t*)0x7fff001fef94 = v2475;
    *(uint8_t*)0x7fff001fef93 = v2476;
    *(uint8_t*)0x7fff001fef92 = v2477;
    *(uint8_t*)0x7fff001fef91 = v2478;
    *(uint8_t*)0x7fff001fef8f = v5670;
    *(uint8_t*)0x7fff001fef8e = v5671;
    *(uint8_t*)0x7fff001fef8d = v5672;
    *(uint8_t*)0x7fff001fef8c = v5673;
    *(uint8_t*)0x7fff001fef8b = v5674;
    *(uint8_t*)0x7fff001fef8a = v5675;
    *(uint8_t*)0x7fff001fef89 = v5676;
    *(uint128_t*)0x7fff001fef88 = v6253;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t718;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2450;
    *(uint8_t*)0x7fff001fef86 = v2451;
    *(uint8_t*)0x7fff001fef85 = v2452;
    *(uint8_t*)0x7fff001fef84 = v2453;
    *(uint8_t*)0x7fff001fef83 = v2454;
    *(uint8_t*)0x7fff001fef82 = v2455;
    *(uint8_t*)0x7fff001fef81 = v2456;
    *(uint8_t*)0x7fff001fef7f = v2431;
    *(uint8_t*)0x7fff001fef7e = v2432;
    *(uint8_t*)0x7fff001fef7d = v2433;
    *(uint8_t*)0x7fff001fef7c = v2434;
    *(uint8_t*)0x7fff001fef7b = v2435;
    *(uint8_t*)0x7fff001fef7a = v2436;
    *(uint8_t*)0x7fff001fef79 = v2437;
    *(uint128_t*)0x7fff001fef78 = v6284;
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
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint128_t*)0x7fff001fef58 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef28 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t719;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5588;
    *(uint8_t*)0x7fff001fef26 = v5589;
    *(uint8_t*)0x7fff001fef25 = v5590;
    *(uint8_t*)0x7fff001fef24 = v5591;
    *(uint8_t*)0x7fff001fef23 = v5592;
    *(uint8_t*)0x7fff001fef22 = v5593;
    *(uint8_t*)0x7fff001fef21 = v5594;
    *(uint8_t*)0x7fff001fef1f = v2214;
    *(uint8_t*)0x7fff001fef1e = v2215;
    *(uint8_t*)0x7fff001fef1d = v2216;
    *(uint8_t*)0x7fff001fef1c = v2217;
    *(uint8_t*)0x7fff001fef1b = v2218;
    *(uint8_t*)0x7fff001fef1a = v2219;
    *(uint8_t*)0x7fff001fef19 = v2220;
    *(uint128_t*)0x7fff001fef18 = v6465;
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
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t720;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2184;
    *(uint8_t*)0x7fff001feef6 = v2185;
    *(uint8_t*)0x7fff001feef5 = v2186;
    *(uint8_t*)0x7fff001feef4 = v2187;
    *(uint8_t*)0x7fff001feef3 = v2188;
    *(uint8_t*)0x7fff001feef2 = v2189;
    *(uint8_t*)0x7fff001feef1 = v2190;
    *(uint8_t*)0x7fff001feeef = v2165;
    *(uint8_t*)0x7fff001feeee = v2166;
    *(uint8_t*)0x7fff001feeed = v2167;
    *(uint8_t*)0x7fff001feeec = v2168;
    *(uint8_t*)0x7fff001feeeb = v2169;
    *(uint8_t*)0x7fff001feeea = v2170;
    *(uint8_t*)0x7fff001feee9 = v2171;
    *(uint128_t*)0x7fff001feee8 = v6556;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x60;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x4;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t721;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2143;
    *(uint8_t*)0x7fff001feed6 = v2144;
    *(uint8_t*)0x7fff001feed5 = v2145;
    *(uint8_t*)0x7fff001feed4 = v2146;
    *(uint8_t*)0x7fff001feed3 = v2147;
    *(uint8_t*)0x7fff001feed2 = v2148;
    *(uint8_t*)0x7fff001feed1 = v2149;
    *(uint8_t*)0x7fff001feecf = v2124;
    *(uint8_t*)0x7fff001feece = v2125;
    *(uint8_t*)0x7fff001feecd = v2126;
    *(uint8_t*)0x7fff001feecc = v2127;
    *(uint8_t*)0x7fff001feecb = v2128;
    *(uint8_t*)0x7fff001feeca = v2129;
    *(uint8_t*)0x7fff001feec9 = v2130;
    *(uint128_t*)0x7fff001feec8 = v6617;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t722;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v5526;
    *(uint8_t*)0x7fff001feea6 = v5527;
    *(uint8_t*)0x7fff001feea5 = v5528;
    *(uint8_t*)0x7fff001feea4 = v5529;
    *(uint8_t*)0x7fff001feea3 = v5530;
    *(uint8_t*)0x7fff001feea2 = v5531;
    *(uint8_t*)0x7fff001feea1 = v5532;
    *(uint8_t*)0x7fff001fee9f = v5515;
    *(uint8_t*)0x7fff001fee9e = v5516;
    *(uint8_t*)0x7fff001fee9d = v5517;
    *(uint8_t*)0x7fff001fee9c = v5518;
    *(uint8_t*)0x7fff001fee9b = v5519;
    *(uint8_t*)0x7fff001fee9a = v5520;
    *(uint8_t*)0x7fff001fee99 = v5521;
    *(uint128_t*)0x7fff001fee98 = v6708;

    // 0x1401bd97a: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t723;
    *(uint8_t*)0x7fff001fee9e = t724;
    *(uint8_t*)0x7fff001fee9d = t725;
    *(uint8_t*)0x7fff001fee9c = t726;
    *(uint8_t*)0x7fff001fee9b = t727;
    *(uint8_t*)0x7fff001fee9a = t728;
    *(uint8_t*)0x7fff001fee99 = t729;
    *(uint64_t*)0x7fff001fee98 = v6763;

    // 0x1401bd98b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t730;
    *(uint8_t*)0x7fff001ff03e = t731;
    *(uint8_t*)0x7fff001ff03d = t732;
    *(uint8_t*)0x7fff001ff03c = t733;
    *(uint8_t*)0x7fff001ff03b = t734;
    *(uint8_t*)0x7fff001ff03a = t735;
    *(uint8_t*)0x7fff001ff039 = t736;
    *(uint64_t*)0x7fff001ff038 = v6784;

    // 0x1428f49ac: push rbp
    *(uint8_t*)0x7fff001fee87 = t737;
    *(uint8_t*)0x7fff001fee86 = t738;
    *(uint8_t*)0x7fff001fee85 = t739;
    *(uint8_t*)0x7fff001fee84 = t740;
    *(uint8_t*)0x7fff001fee83 = t741;
    *(uint8_t*)0x7fff001fee82 = t742;
    *(uint8_t*)0x7fff001fee81 = t743;
    *(uint64_t*)0x7fff001fee80 = v5919;

    // 0x1428f49be: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001feddf = t744;
    *(uint8_t*)0x7fff001fedde = t745;
    *(uint8_t*)0x7fff001feddd = t746;
    *(uint8_t*)0x7fff001feddc = t747;
    *(uint8_t*)0x7fff001feddb = t748;
    *(uint8_t*)0x7fff001fedda = t749;
    *(uint8_t*)0x7fff001fedd9 = t750;
    *(uint64_t*)0x7fff001fedd8 = v6847;

    // 0x1428f49ca: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee57 = t751;
    *(uint8_t*)0x7fff001fee56 = t752;
    *(uint8_t*)0x7fff001fee55 = t753;
    *(uint8_t*)0x7fff001fee54 = t754;
    *(uint8_t*)0x7fff001fee53 = t755;
    *(uint8_t*)0x7fff001fee52 = t756;
    *(uint8_t*)0x7fff001fee51 = t757;
    *(uint64_t*)0x7fff001fee50 = v6860;

    // 0x1428f49f5: cmp rbx, rax
    *(bytes<0>*)<sym> = t758;

    // 0x1428f4a08: cmp rbx, rdx
    *(bytes<0>*)<sym> = t759;

    // 0x1428f4a59: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fedcf = t760;
    *(uint8_t*)0x7fff001fedce = t761;
    *(uint8_t*)0x7fff001fedcd = t762;
    *(uint8_t*)0x7fff001fedcc = t763;
    *(uint8_t*)0x7fff001fedcb = t764;
    *(uint8_t*)0x7fff001fedca = t765;
    *(uint8_t*)0x7fff001fedc9 = t766;
    *(uint64_t*)0x7fff001fedc8 = v6980;

    // 0x1428f4a6a: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fedc7 = t767;
    *(uint8_t*)0x7fff001fedc6 = t768;
    *(uint8_t*)0x7fff001fedc5 = t769;
    *(uint8_t*)0x7fff001fedc4 = t770;
    *(uint8_t*)0x7fff001fedc3 = t771;
    *(uint8_t*)0x7fff001fedc2 = t772;
    *(uint8_t*)0x7fff001fedc1 = t773;
    *(uint64_t*)0x7fff001fedc0 = v7011;

    // 0x1428f4a86: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fee47 = t774;
    *(uint8_t*)0x7fff001fee46 = t775;
    *(uint8_t*)0x7fff001fee45 = t776;
    *(uint8_t*)0x7fff001fee44 = t777;
    *(uint8_t*)0x7fff001fee43 = t778;
    *(uint8_t*)0x7fff001fee42 = t779;
    *(uint8_t*)0x7fff001fee41 = t780;
    *(uint64_t*)0x7fff001fee40 = v7034;

    // 0x1428f4a9b: mov qword ptr [r10 + r8], rax
    *(uint8_t*)0x7fff001fedbf = t781;
    *(uint8_t*)0x7fff001fedbe = t782;
    *(uint8_t*)0x7fff001fedbd = t783;
    *(uint8_t*)0x7fff001fedbc = t784;
    *(uint8_t*)0x7fff001fedbb = t785;
    *(uint8_t*)0x7fff001fedba = t786;
    *(uint8_t*)0x7fff001fedb9 = t787;
    *(uint64_t*)0x7fff001fedb8 = v7030;

    // 0x1428f4aaf: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fee4f = t788;
    *(uint8_t*)0x7fff001fee4e = t789;
    *(uint8_t*)0x7fff001fee4d = t790;
    *(uint8_t*)0x7fff001fee4c = t791;
    *(uint8_t*)0x7fff001fee4b = t792;
    *(uint8_t*)0x7fff001fee4a = t793;
    *(uint8_t*)0x7fff001fee49 = t794;
    *(uint64_t*)0x7fff001fee48 = v7072;

    // 0x1428f4acd: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee67 = t795;
    *(uint8_t*)0x7fff001fee66 = t796;
    *(uint8_t*)0x7fff001fee65 = t797;
    *(uint8_t*)0x7fff001fee64 = t798;
    *(uint8_t*)0x7fff001fee63 = t799;
    *(uint8_t*)0x7fff001fee62 = t800;
    *(uint8_t*)0x7fff001fee61 = t801;
    *(uint64_t*)0x7fff001fee60 = v7102;

    // 0x1428f4af8: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x3d;
    *(uint64_t*)0x7fff001fee38 = v7032;

    // 0x1428f4aff: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee7f = t802;
    *(uint8_t*)0x7fff001fee7e = t803;
    *(uint8_t*)0x7fff001fee7d = t804;
    *(uint8_t*)0x7fff001fee7c = t805;
    *(uint8_t*)0x7fff001fee7b = t806;
    *(uint8_t*)0x7fff001fee7a = t807;
    *(uint8_t*)0x7fff001fee79 = t808;
    *(uint64_t*)0x7fff001fee78 = v7179;

    // 0x1428f4b0b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee6f = t809;
    *(uint8_t*)0x7fff001fee6e = t810;
    *(uint8_t*)0x7fff001fee6d = t811;
    *(uint8_t*)0x7fff001fee6c = t812;
    *(uint8_t*)0x7fff001fee6b = t813;
    *(uint8_t*)0x7fff001fee6a = t814;
    *(uint8_t*)0x7fff001fee69 = t815;
    *(uint64_t*)0x7fff001fee68 = v7200;

    // 0x1428f4b1f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fedd7 = t816;
    *(uint8_t*)0x7fff001fedd6 = t817;
    *(uint8_t*)0x7fff001fedd5 = t818;
    *(uint8_t*)0x7fff001fedd4 = t819;
    *(uint8_t*)0x7fff001fedd3 = t820;
    *(uint8_t*)0x7fff001fedd2 = t821;
    *(uint8_t*)0x7fff001fedd1 = t822;
    *(uint64_t*)0x7fff001fedd0 = v7224;

    // 0x1428f4b47: cmp rbx, r9
    *(bytes<0>*)<sym> = t823;

    // 0x1428f4b56: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v6873;

    // 0x1428f4b67: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7276;

    // 0x1428f4b6e: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee77 = t824;
    *(uint8_t*)0x7fff001fee76 = t825;
    *(uint8_t*)0x7fff001fee75 = t826;
    *(uint8_t*)0x7fff001fee74 = t827;
    *(uint8_t*)0x7fff001fee73 = t828;
    *(uint8_t*)0x7fff001fee72 = t829;
    *(uint8_t*)0x7fff001fee71 = t830;
    *(uint64_t*)0x7fff001fee70 = v7338;

    // 0x1428f4bb6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = t831;
    *(uint8_t*)0x7fff001fee5e = t832;
    *(uint8_t*)0x7fff001fee5d = t833;
    *(uint8_t*)0x7fff001fee5c = t834;
    *(uint8_t*)0x7fff001fee5b = t835;
    *(uint8_t*)0x7fff001fee5a = t836;
    *(uint8_t*)0x7fff001fee59 = t837;
    *(uint64_t*)0x7fff001fee58 = v7423;

    // 0x1428f4bdd: movzx ecx, cl
    *(bytes<0>*)<sym> = t838;
    *(bytes<0>*)<sym> = t839;

    // 0x1428f4bea: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fedef = t840;
    *(uint8_t*)0x7fff001fedee = t841;
    *(uint8_t*)0x7fff001feded = t842;
    *(uint8_t*)0x7fff001fedec = t843;
    *(uint8_t*)0x7fff001fedeb = t844;
    *(uint8_t*)0x7fff001fedea = t845;
    *(uint8_t*)0x7fff001fede9 = t846;
    *(uint64_t*)0x7fff001fede8 = v7494;

    // 0x1428f4d18: cmp r11, rcx
    *(bytes<0>*)<sym> = t847;

    // 0x1428f4d1f: and esi, ebx
    *(bytes<0>*)<sym> = t848;

    // 0x1428f4dc9: mov eax, r15d
    *(bytes<0>*)<sym> = t849;

    // 0x1428f4dcc: and eax, r12d
    *(bytes<0>*)<sym> = t850;

    // 0x1428f4dcf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fedf7 = t851;
    *(uint8_t*)0x7fff001fedf6 = t852;
    *(uint8_t*)0x7fff001fedf5 = t853;
    *(uint8_t*)0x7fff001fedf4 = t854;
    *(uint8_t*)0x7fff001fedf3 = t855;
    *(uint8_t*)0x7fff001fedf2 = t856;
    *(uint8_t*)0x7fff001fedf1 = t857;
    *(uint64_t*)0x7fff001fedf0 = v8062;

    // 0x1428f4e2b: cmp r14, rcx
    *(bytes<0>*)<sym> = t858;

    // 0x1428f4e56: movzx eax, r12b
    *(bytes<0>*)<sym> = t859;
    *(bytes<0>*)<sym> = t860;

    // 0x1428f4e5a: and ebx, eax
    *(bytes<0>*)<sym> = t861;

    // 0x1428f4e5c: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fee07 = t862;
    *(uint8_t*)0x7fff001fee06 = t863;
    *(uint8_t*)0x7fff001fee05 = t864;
    *(uint8_t*)0x7fff001fee04 = t865;
    *(uint8_t*)0x7fff001fee03 = t866;
    *(uint8_t*)0x7fff001fee02 = t867;
    *(uint8_t*)0x7fff001fee01 = t868;
    *(uint64_t*)0x7fff001fee00 = v8232;

    // 0x1428f4e6a: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedff = t869;
    *(uint8_t*)0x7fff001fedfe = t870;
    *(uint8_t*)0x7fff001fedfd = t871;
    *(uint8_t*)0x7fff001fedfc = t872;
    *(uint8_t*)0x7fff001fedfb = t873;
    *(uint8_t*)0x7fff001fedfa = t874;
    *(uint8_t*)0x7fff001fedf9 = t875;
    *(uint64_t*)0x7fff001fedf8 = v8261;

    // 0x1428f4f35: mov edx, r15d
    *(bytes<0>*)<sym> = t849;

    // 0x1428f4f3f: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v6845;

    // 0x1428f4f50: movzx edx, dl
    *(bytes<0>*)<sym> = t876;
    *(bytes<0>*)<sym> = t877;

    // 0x1428f4f53: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fee1f = t878;
    *(uint8_t*)0x7fff001fee1e = t879;
    *(uint8_t*)0x7fff001fee1d = t880;
    *(uint8_t*)0x7fff001fee1c = t881;
    *(uint8_t*)0x7fff001fee1b = t882;
    *(uint8_t*)0x7fff001fee1a = t883;
    *(uint8_t*)0x7fff001fee19 = t884;
    *(uint64_t*)0x7fff001fee18 = v8541;

    // 0x1428f4f95: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001fedbf = t885;
    *(uint8_t*)0x7fff001fedbe = t886;
    *(uint8_t*)0x7fff001fedbd = t887;
    *(uint8_t*)0x7fff001fedbc = t888;
    *(uint8_t*)0x7fff001fedbb = t889;
    *(uint8_t*)0x7fff001fedba = t890;
    *(uint8_t*)0x7fff001fedb9 = t891;
    *(uint64_t*)0x7fff001fedb8 = v8611;

    // 0x1428f4fb0: cmp rbx, rcx
    *(bytes<0>*)<sym> = t892;

    // 0x1428f4fbc: movzx ecx, dl
    *(bytes<0>*)<sym> = t893;
    *(bytes<0>*)<sym> = t894;

    // 0x1428f4fbf: and esi, ecx
    *(bytes<0>*)<sym> = t895;

    // 0x1428f4fc1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee67 = t896;
    *(uint8_t*)0x7fff001fee66 = t897;
    *(uint8_t*)0x7fff001fee65 = t898;
    *(uint8_t*)0x7fff001fee64 = t899;
    *(uint8_t*)0x7fff001fee63 = t900;
    *(uint8_t*)0x7fff001fee62 = t901;
    *(uint8_t*)0x7fff001fee61 = t902;
    *(uint64_t*)0x7fff001fee60 = v8670;

    // 0x1428f4ff7: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fee37 = t903;
    *(uint8_t*)0x7fff001fee36 = t904;
    *(uint8_t*)0x7fff001fee35 = t905;
    *(uint8_t*)0x7fff001fee34 = t906;
    *(uint8_t*)0x7fff001fee33 = t907;
    *(uint8_t*)0x7fff001fee32 = t908;
    *(uint8_t*)0x7fff001fee31 = t909;
    *(uint64_t*)0x7fff001fee30 = v8319;

    // 0x1428f5004: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001fee2f = t910;
    *(uint8_t*)0x7fff001fee2e = t911;
    *(uint8_t*)0x7fff001fee2d = t912;
    *(uint8_t*)0x7fff001fee2c = t913;
    *(uint8_t*)0x7fff001fee2b = t914;
    *(uint8_t*)0x7fff001fee2a = t915;
    *(uint8_t*)0x7fff001fee29 = t916;
    *(uint64_t*)0x7fff001fee28 = v8558;

    // 0x1428f5023: cmp r15, rax
    *(bytes<0>*)<sym> = t917;

    // 0x1428f5026: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fee27 = t918;
    *(uint8_t*)0x7fff001fee26 = t919;
    *(uint8_t*)0x7fff001fee25 = t920;
    *(uint8_t*)0x7fff001fee24 = t921;
    *(uint8_t*)0x7fff001fee23 = t922;
    *(uint8_t*)0x7fff001fee22 = t923;
    *(uint8_t*)0x7fff001fee21 = t924;
    *(uint64_t*)0x7fff001fee20 = v7451;

    // 0x1428f5065: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001fedbf = t925;
    *(uint8_t*)0x7fff001fedbe = t926;
    *(uint8_t*)0x7fff001fedbd = t927;
    *(uint8_t*)0x7fff001fedbc = t928;
    *(uint8_t*)0x7fff001fedbb = t929;
    *(uint8_t*)0x7fff001fedba = t930;
    *(uint8_t*)0x7fff001fedb9 = t931;
    *(uint64_t*)0x7fff001fedb8 = v8609;

    // 0x1428f50eb: mov r11d, r15d
    *(bytes<0>*)<sym> = t849;

    // 0x1428f5109: movzx edx, r11b
    *(bytes<0>*)<sym> = t932;
    *(bytes<0>*)<sym> = t933;

    // 0x1428f510d: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee7f = t934;
    *(uint8_t*)0x7fff001fee7e = t935;
    *(uint8_t*)0x7fff001fee7d = t936;
    *(uint8_t*)0x7fff001fee7c = t937;
    *(uint8_t*)0x7fff001fee7b = t938;
    *(uint8_t*)0x7fff001fee7a = t939;
    *(uint8_t*)0x7fff001fee79 = t940;
    *(uint64_t*)0x7fff001fee78 = v9065;

    // 0x1428f5155: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001fedbf = t941;
    *(uint8_t*)0x7fff001fedbe = t942;
    *(uint8_t*)0x7fff001fedbd = t943;
    *(uint8_t*)0x7fff001fedbc = t944;
    *(uint8_t*)0x7fff001fedbb = t945;
    *(uint8_t*)0x7fff001fedba = t946;
    *(uint8_t*)0x7fff001fedb9 = t947;
    *(uint64_t*)0x7fff001fedb8 = v9137;

    // 0x1428f5173: cmp rax, rcx
    *(bytes<0>*)<sym> = t948;

    // 0x1428f518b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee5f = t949;
    *(uint8_t*)0x7fff001fee5e = t950;
    *(uint8_t*)0x7fff001fee5d = t951;
    *(uint8_t*)0x7fff001fee5c = t952;
    *(uint8_t*)0x7fff001fee5b = t953;
    *(uint8_t*)0x7fff001fee5a = t954;
    *(uint8_t*)0x7fff001fee59 = t955;
    *(uint64_t*)0x7fff001fee58 = v9196;

    // 0x1428f51b5: movzx ecx, bl
    *(bytes<0>*)<sym> = t956;
    *(bytes<0>*)<sym> = t957;

    // 0x1428f51b8: and r15d, ecx
    *(bytes<0>*)<sym> = t958;

    // 0x1428f5201: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee77 = t959;
    *(uint8_t*)0x7fff001fee76 = t960;
    *(uint8_t*)0x7fff001fee75 = t961;
    *(uint8_t*)0x7fff001fee74 = t962;
    *(uint8_t*)0x7fff001fee73 = t963;
    *(uint8_t*)0x7fff001fee72 = t964;
    *(uint8_t*)0x7fff001fee71 = t965;
    *(uint64_t*)0x7fff001fee70 = v9353;

    // 0x1428f52a5: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee7f = t966;
    *(uint8_t*)0x7fff001fee7e = t967;
    *(uint8_t*)0x7fff001fee7d = t968;
    *(uint8_t*)0x7fff001fee7c = t969;
    *(uint8_t*)0x7fff001fee7b = t970;
    *(uint8_t*)0x7fff001fee7a = t971;
    *(uint8_t*)0x7fff001fee79 = t972;
    *(uint64_t*)0x7fff001fee78 = v9495;

    // 0x1428f52c2: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t973;
    *(uint8_t*)0x7fff001fee9e = t974;
    *(uint8_t*)0x7fff001fee9d = t975;
    *(uint8_t*)0x7fff001fee9c = t976;
    *(uint8_t*)0x7fff001fee9b = t977;
    *(uint8_t*)0x7fff001fee9a = t978;
    *(uint8_t*)0x7fff001fee99 = t979;
    *(uint64_t*)0x7fff001fee98 = v9568;

    // 0x1428f52c6: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001feea7 = t980;
    *(uint8_t*)0x7fff001feea6 = t981;
    *(uint8_t*)0x7fff001feea5 = t982;
    *(uint8_t*)0x7fff001feea4 = t983;
    *(uint8_t*)0x7fff001feea3 = t984;
    *(uint8_t*)0x7fff001feea2 = t985;
    *(uint8_t*)0x7fff001feea1 = t986;
    *(uint64_t*)0x7fff001feea0 = v9558;

    // 0x1428f52f5: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001fef27 = t987;
    *(uint8_t*)0x7fff001fef26 = t988;
    *(uint8_t*)0x7fff001fef25 = t989;
    *(uint8_t*)0x7fff001fef24 = t990;
    *(uint8_t*)0x7fff001fef23 = t991;
    *(uint8_t*)0x7fff001fef22 = t992;
    *(uint8_t*)0x7fff001fef21 = t993;
    *(uint64_t*)0x7fff001fef20 = v9635;

    // 0x1428f5342: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef8f = t994;
    *(uint8_t*)0x7fff001fef8e = t995;
    *(uint8_t*)0x7fff001fef8d = t996;
    *(uint8_t*)0x7fff001fef8c = t997;
    *(uint8_t*)0x7fff001fef8b = t998;
    *(uint8_t*)0x7fff001fef8a = t999;
    *(uint8_t*)0x7fff001fef89 = t1000;
    *(uint64_t*)0x7fff001fef88 = v9717;

    // 0x1428f5372: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff037 = t1001;
    *(uint8_t*)0x7fff001ff036 = t1002;
    *(uint8_t*)0x7fff001ff035 = t1003;
    *(uint8_t*)0x7fff001ff034 = t1004;
    *(uint8_t*)0x7fff001ff033 = t1005;
    *(uint8_t*)0x7fff001ff032 = t1006;
    *(uint8_t*)0x7fff001ff031 = t1007;
    *(uint64_t*)0x7fff001ff030 = v9769;

    // 0x1428f538d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff03f = t1008;
    *(uint8_t*)0x7fff001ff03e = t1009;
    *(uint8_t*)0x7fff001ff03d = t1010;
    *(uint8_t*)0x7fff001ff03c = t1011;
    *(uint8_t*)0x7fff001ff03b = t1012;
    *(uint8_t*)0x7fff001ff03a = t1013;
    *(uint8_t*)0x7fff001ff039 = t1014;
    *(uint64_t*)0x7fff001ff038 = v9806;

    // 0x1428f53b0: mov qword ptr [r12 + 0x1a8], rdi
    *(uint8_t*)0x7fff001ff047 = t1015;
    *(uint8_t*)0x7fff001ff046 = t1016;
    *(uint8_t*)0x7fff001ff045 = t1017;
    *(uint8_t*)0x7fff001ff044 = t1018;
    *(uint8_t*)0x7fff001ff043 = t1019;
    *(uint8_t*)0x7fff001ff042 = t1020;
    *(uint8_t*)0x7fff001ff041 = t1021;
    *(uint64_t*)0x7fff001ff040 = v9841;

    // 0x1404139b1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x40;
    *(uint8_t*)0x7fff001fee92 = 0x41;
    *(uint8_t*)0x7fff001fee91 = 0x39;
    *(uint64_t*)0x7fff001fee90 = 0x1404139b6;
```
