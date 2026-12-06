# Devirtualized pseudocode — chain bdll_1803a7042

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a7042` |
| seed | `0x25b2fc6ee3c8db13` |
| insns_emulated | `1241` |
| expected_insns | `1180` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803fdfe6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1073 |
| raw mem_writes | 1564 |
| stmts after lifting | 2637 |
| constant-only writes before fold | 1498 |
| constant-only writes after fold  | 1498 |
| byte-stores coalesced | 167 |
| stmts killed by DCE | 1007 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3367 ^ v3365)
    t2 = (v3369 * v3365)
    t3 = (v3380 >> 0x3c)
    t4 = (v3389 >> 0x20)
    t5 = (v3391 >> (zext<64>(extract<7:0>(v3382)) & 0x3f))
    t6 = (v3398 ^ v3376)
    t7 = (v3414 ^ v3412)
    t8 = (v3416 * v3412)
    t9 = (v3427 >> 0x3c)
   t10 = (v3436 >> 0x20)
   t11 = (v3438 >> (zext<64>(extract<7:0>(v3429)) & 0x3f))
   t12 = (v3405 * v3365)
   t13 = (v3445 ^ v3423)
   t14 = (v3456 * v3412)
   t15 = (v3452 ^ v3463)
   t16 = (v3476 ^ v3474)
   t17 = (v3478 * v3474)
   t18 = (v3489 >> 0x3c)
   t19 = (v3498 >> 0x20)
   t20 = (v3500 >> (zext<64>(extract<7:0>(v3491)) & 0x3f))
   t21 = (v3514 ^ v3467)
   t22 = (v3507 ^ v3485)
   t23 = (v3523 * v3474)
   t24 = (v3530 ^ v3463)
   t25 = (v3541 ^ v3534)
   t26 = (v3543 | v3516)
   t27 = concat(0x0, ((v3610 == 1) ? 0x1 : 0x0))
   t28 = (v3616 ^ v3614)
   t29 = (v3618 * v3614)
   t30 = (v3629 >> 0x3c)
   t31 = (v3638 >> 0x20)
   t32 = (v3640 >> (zext<64>(extract<7:0>(v3631)) & 0x3f))
   t33 = (v3647 ^ v3625)
   t34 = (v3654 * v3614)
   t35 = (v3661 ^ v3463)
   t36 = concat(0x0, ((v3694 == 1) ? 0x1 : 0x0))
   t37 = (v3262 ^ v3700)
   t38 = (v3702 * v3700)
   t39 = (v3713 >> 0x3c)
   t40 = (v3722 >> 0x20)
   t41 = (v3724 >> (zext<64>(extract<7:0>(v3715)) & 0x3f))
   t42 = (v3731 ^ v3709)
   t43 = (v3758 * v3700)
   t44 = (v3765 ^ v3463)
   t45 = (v3786 + v3778)
   t46 = (v3827 ^ v3825)
   t47 = (v3829 * v3825)
   t48 = (v3840 >> 0x3c)
   t49 = (v3849 >> 0x20)
   t50 = (v3851 >> (zext<64>(extract<7:0>(v3842)) & 0x3f))
   t51 = (v3858 ^ v3836)
   t52 = (v3874 ^ v3872)
   t53 = (v3876 * v3872)
   t54 = (v3887 >> 0x3c)
   t55 = (v3896 >> 0x20)
   t56 = (v3898 >> (zext<64>(extract<7:0>(v3889)) & 0x3f))
   t57 = (v3865 * v3825)
   t58 = (v3905 ^ v3883)
   t59 = (v3916 * v3872)
   t60 = (v3923 ^ v3912)
   t61 = (v3936 ^ v3934)
   t62 = (v3938 * v3934)
   t63 = (v3949 >> 0x3c)
   t64 = (v3958 >> 0x20)
   t65 = (v3960 >> (zext<64>(extract<7:0>(v3951)) & 0x3f))
   t66 = (v3974 ^ v3927)
   t67 = (v3967 ^ v3945)
   t68 = (v3983 * v3934)
   t69 = (v3990 ^ v3912)
   t70 = (v4001 ^ v3994)
   t71 = (v4003 | v3976)
   t72 = concat(extract<63:8>(v4078), ((v4083 == 1) ? 0x1 : 0x0))
   t73 = (v4089 ^ v4087)
   t74 = (v4091 * v4087)
   t75 = (v4102 >> 0x3c)
   t76 = (v4113 >> 0x20)
   t77 = (v4115 >> (zext<64>(extract<7:0>(v4104)) & 0x3f))
   t78 = (v4122 ^ v4098)
   t79 = (v4196 * v4087)
   t80 = concat(extract<63:8>(v4078), 0x0)
   t81 = (v4203 ^ v3912)
   t82 = concat(0x0, ((v4229 == 1) ? 0x1 : 0x0))
   t83 = (v4259 ^ v4257)
   t84 = (v4261 * v4257)
   t85 = (v4272 >> 0x3c)
   t86 = (v4281 >> 0x20)
   t87 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t88 = (v4290 ^ v4268)
   t89 = (v4297 * v4257)
   t90 = (v4304 ^ v3912)
   t91 = (v4355 ^ v4351)
   t92 = (v4357 * v4351)
   t93 = (v4368 >> 0x3c)
   t94 = (v4377 >> 0x20)
   t95 = (v4379 >> (zext<64>(extract<7:0>(v4370)) & 0x3f))
   t96 = (v4393 + v4343)
   t97 = (v4386 ^ v4364)
   t98 = (v4438 * v4351)
   t99 = (v4451 ^ v4449)
  t100 = (v4453 * v4449)
  t101 = (v4464 >> 0x3c)
  t102 = (v4473 >> 0x20)
  t103 = (v4475 >> (zext<64>(extract<7:0>(v4466)) & 0x3f))
  t104 = (v4482 ^ v4460)
  t105 = (v4489 * v4449)
  t106 = (v4496 ^ v4445)
  t107 = (v4509 ^ v4507)
  t108 = (v4511 * v4507)
  t109 = (v4522 >> 0x3c)
  t110 = (v4531 >> 0x20)
  t111 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
  t112 = (v4547 ^ v4500)
  t113 = (v4540 ^ v4518)
  t114 = (v4556 * v4507)
  t115 = (v4563 ^ v4445)
  t116 = (v4574 ^ v4567)
  t117 = (v4576 | v4549)
  t118 = concat(0x0, ((v4618 == 1) ? 0x1 : 0x0))
  t119 = (v4353 ^ v4622)
  t120 = (v4624 * v4622)
  t121 = (v4635 >> 0x3c)
  t122 = (v4644 >> 0x20)
  t123 = (v4646 >> (zext<64>(extract<7:0>(v4637)) & 0x3f))
  t124 = (v4653 ^ v4631)
  t125 = (v4684 * v4622)
  t126 = (v4691 ^ v4445)
  t127 = concat(0x0, ((v4717 == 1) ? 0x1 : 0x0))
  t128 = (v4734 ^ v4730)
  t129 = (v4736 * v4730)
  t130 = (v4747 >> 0x3c)
  t131 = (v4756 >> 0x20)
  t132 = (v4758 >> (zext<64>(extract<7:0>(v4749)) & 0x3f))
  t133 = (v4765 ^ v4743)
  t134 = (v4772 * v4730)
  t135 = (v4779 ^ v4445)
  t136 = (v4822 + v4814)
  t137 = (v4884 - v4891)
  t138 = (v4901 + v4893)
  t139 = zext<?>(v4956)
  t140 = (v4957 - v3823)
  t141 = (v4990 - v4732)
  t142 = (v5116 + v5108)
  t143 = zext<?>(v5420)
  t144 = zext<?>(v5541)
  t145 = zext<?>(v5572)
  t146 = zext<?>(v5663)
  t147 = zext<?>(v5754)
  t148 = zext<?>(v5785)
  t149 = zext<?>(v5816)
  t150 = zext<?>(v5877)
  t151 = zext<?>(v5908)
  t152 = zext<?>(v6029)
  t153 = zext<?>(v6120)
  t154 = (v6832 ^ v6830)
  t155 = (v6834 * v6830)
  t156 = (v6845 >> 0x3c)
  t157 = (v6854 >> 0x20)
  t158 = (v6856 >> (zext<64>(extract<7:0>(v6847)) & 0x3f))
  t159 = (v6863 ^ v6841)
  t160 = (v6879 ^ v6877)
  t161 = (v6881 * v6877)
  t162 = (v6892 >> 0x3c)
  t163 = (v6901 >> 0x20)
  t164 = (v6903 >> (zext<64>(extract<7:0>(v6894)) & 0x3f))
  t165 = (v6870 * v6830)
  t166 = (v6910 ^ v6888)
  t167 = (v6921 * v6877)
  t168 = (v6917 ^ v6928)
  t169 = (v6941 ^ v6939)
  t170 = (v6943 * v6939)
  t171 = (v6954 >> 0x3c)
  t172 = (v6963 >> 0x20)
  t173 = (v6965 >> (zext<64>(extract<7:0>(v6956)) & 0x3f))
  t174 = (v6979 ^ v6932)
  t175 = (v6972 ^ v6950)
  t176 = (v6988 * v6939)
  t177 = (v6995 ^ v6928)
  t178 = (v7006 ^ v6999)
  t179 = (v7008 | v6981)
  t180 = concat(0x0, ((v7075 == 1) ? 0x1 : 0x0))
  t181 = (v7081 ^ v7079)
  t182 = (v7083 * v7079)
  t183 = (v7094 >> 0x3c)
  t184 = (v7103 >> 0x20)
  t185 = (v7105 >> (zext<64>(extract<7:0>(v7096)) & 0x3f))
  t186 = (v7112 ^ v7090)
  t187 = (v7119 * v7079)
  t188 = concat(0x0, (0x1 & ((v7075 == 1) ? 0x1 : 0x0)))
  t189 = (v7126 ^ v6928)
  t190 = concat(0x0, ((v7159 == 1) ? 0x1 : 0x0))
  t191 = (v6727 ^ v7165)
  t192 = (v7167 * v7165)
  t193 = (v7178 >> 0x3c)
  t194 = (v7187 >> 0x20)
  t195 = (v7189 >> (zext<64>(extract<7:0>(v7180)) & 0x3f))
  t196 = zext<?>(v7204)
  t197 = zext<?>(v7207)
  t198 = (v7196 ^ v7174)
  t199 = (v7226 * v7165)
  t200 = (v7233 ^ v6928)
  t201 = (v7237 - v7244)
  t202 = (v7254 + v7246)
  t203 = (v7256 * v7208)
  t204 = (v7295 ^ v7293)
  t205 = (v7297 * v7293)
  t206 = (v7308 >> 0x3c)
  t207 = (v7317 >> 0x20)
  t208 = (v7319 >> (zext<64>(extract<7:0>(v7310)) & 0x3f))
  t209 = (v7326 ^ v7304)
  t210 = (v7342 ^ v7340)
  t211 = (v7344 * v7340)
  t212 = (v7355 >> 0x3c)
  t213 = (v7364 >> 0x20)
  t214 = (v7366 >> (zext<64>(extract<7:0>(v7357)) & 0x3f))
  t215 = (v7333 * v7293)
  t216 = (v7373 ^ v7351)
  t217 = (v7384 * v7340)
  t218 = (v7391 ^ v7380)
  t219 = (v7404 ^ v7402)
  t220 = (v7406 * v7402)
  t221 = (v7417 >> 0x3c)
  t222 = (v7426 >> 0x20)
  t223 = (v7428 >> (zext<64>(extract<7:0>(v7419)) & 0x3f))
  t224 = (v7442 ^ v7395)
  t225 = (v7435 ^ v7413)
  t226 = (v7451 * v7402)
  t227 = (v7458 ^ v7380)
  t228 = (v7469 ^ v7462)
  t229 = (v7487 + v7264)
  t230 = (v7497 - v7489)
  t231 = (v7471 | v7444)
  t232 = concat(extract<63:8>(v7546), ((v7551 == 1) ? 0x1 : 0x0))
  t233 = (v7557 ^ v7555)
  t234 = (v7559 * v7555)
  t235 = (v7570 >> 0x3c)
  t236 = (v7581 >> 0x20)
  t237 = (v7583 >> (zext<64>(extract<7:0>(v7572)) & 0x3f))
  t238 = (v7590 ^ v7566)
  t239 = (v7664 * v7555)
  t240 = concat(extract<63:8>(v7546), 0x0)
  t241 = (v7671 ^ v7380)
  t242 = concat(0x0, ((v7697 == 1) ? 0x1 : 0x0))
  t243 = (v7727 ^ v7725)
  t244 = (v7729 * v7725)
  t245 = (v7740 >> 0x3c)
  t246 = (v7749 >> 0x20)
  t247 = (v7751 >> (zext<64>(extract<7:0>(v7742)) & 0x3f))
  t248 = (v7758 ^ v7736)
  t249 = (v7765 * v7725)
  t250 = (v7772 ^ v7380)
  t251 = (v7264 + v7066)
  t252 = (v7799 - v7783)
  t253 = (v7823 ^ v7819)
  t254 = (v7825 * v7819)
  t255 = (v7836 >> 0x3c)
  t256 = (v7845 >> 0x20)
  t257 = (v7847 >> (zext<64>(extract<7:0>(v7838)) & 0x3f))
  t258 = (v7861 + v7811)
  t259 = (v7896 - v7888)
  t260 = (v7854 ^ v7832)
  t261 = (v7906 * v7819)
  t262 = (v7919 ^ v7917)
  t263 = (v7921 * v7917)
  t264 = (v7932 >> 0x3c)
  t265 = (v7941 >> 0x20)
  t266 = (v7943 >> (zext<64>(extract<7:0>(v7934)) & 0x3f))
  t267 = (v7950 ^ v7928)
  t268 = (v7957 * v7917)
  t269 = (v7964 ^ v7913)
  t270 = (v7977 ^ v7975)
  t271 = (v7979 * v7975)
  t272 = (v7990 >> 0x3c)
  t273 = (v7999 >> 0x20)
  t274 = (v8001 >> (zext<64>(extract<7:0>(v7992)) & 0x3f))
  t275 = (v8015 ^ v7968)
  t276 = (v8008 ^ v7986)
  t277 = (v8024 * v7975)
  t278 = (v8031 ^ v7913)
  t279 = (v8042 ^ v8035)
  t280 = (v8044 | v8017)
  t281 = concat(0x0, ((v8086 == 1) ? 0x1 : 0x0))
  t282 = (v7821 ^ v8090)
  t283 = (v8092 * v8090)
  t284 = (v8103 >> 0x3c)
  t285 = (v8112 >> 0x20)
  t286 = (v8114 >> (zext<64>(extract<7:0>(v8105)) & 0x3f))
  t287 = (v8121 ^ v8099)
  t288 = (v8152 * v8090)
  t289 = (v8159 ^ v7913)
  t290 = concat(0x0, ((v8185 == 1) ? 0x1 : 0x0))
  t291 = (v8202 ^ v8198)
  t292 = (v8204 * v8198)
  t293 = (v8215 >> 0x3c)
  t294 = (v8224 >> 0x20)
  t295 = (v8226 >> (zext<64>(extract<7:0>(v8217)) & 0x3f))
  t296 = (v8233 ^ v8211)
  t297 = (v8240 * v8198)
  t298 = (v8247 ^ v7913)
  t299 = (v8251 - v7489)
  t300 = (v8290 + v8282)
  t301 = (v7783 + v8300)
  t302 = (v8326 + v8318)
  t303 = (v8352 - v8359)
  t304 = (v8369 + v8361)
  t305 = zext<?>(v8424)
  t306 = (v8425 - v7291)
  t307 = (v8458 - v8200)
  t308 = (v8584 + v8576)
  t309 = (v8691 | v7017)
  t310 = (v8700 * v8693)
  t311 = (v8693 * v8706)
  t312 = (v8712 + v8708)
  t313 = (v8734 + v8726)
  t314 = (v8702 + v8642)
  t315 = (v8772 + v8764)
  t316 = (v8774 + v8340)
  t317 = extract<63:56>(v2059)
  t318 = extract<55:48>(v2059)
  t319 = extract<47:40>(v2059)
  t320 = extract<39:32>(v2059)
  t321 = extract<31:24>(v2059)
  t322 = extract<23:16>(v2059)
  t323 = extract<15:8>(v2059)
  t324 = extract<63:56>(v2050)
  t325 = extract<55:48>(v2050)
  t326 = extract<47:40>(v2050)
  t327 = extract<39:32>(v2050)
  t328 = extract<31:24>(v2050)
  t329 = extract<23:16>(v2050)
  t330 = extract<15:8>(v2050)
  t331 = extract<63:56>(v2056)
  t332 = extract<55:48>(v2056)
  t333 = extract<47:40>(v2056)
  t334 = extract<39:32>(v2056)
  t335 = extract<31:24>(v2056)
  t336 = extract<23:16>(v2056)
  t337 = extract<15:8>(v2056)
  t338 = extract<63:56>(v2048)
  t339 = extract<55:48>(v2048)
  t340 = extract<47:40>(v2048)
  t341 = extract<39:32>(v2048)
  t342 = extract<31:24>(v2048)
  t343 = extract<23:16>(v2048)
  t344 = extract<15:8>(v2048)
  t345 = extract<63:56>(v2049)
  t346 = extract<55:48>(v2049)
  t347 = extract<47:40>(v2049)
  t348 = extract<39:32>(v2049)
  t349 = extract<31:24>(v2049)
  t350 = extract<23:16>(v2049)
  t351 = extract<15:8>(v2049)
  t352 = extract<63:56>(v2055)
  t353 = extract<55:48>(v2055)
  t354 = extract<47:40>(v2055)
  t355 = extract<39:32>(v2055)
  t356 = extract<31:24>(v2055)
  t357 = extract<23:16>(v2055)
  t358 = extract<15:8>(v2055)
  t359 = extract<63:56>(v2054)
  t360 = extract<55:48>(v2054)
  t361 = extract<47:40>(v2054)
  t362 = extract<39:32>(v2054)
  t363 = extract<31:24>(v2054)
  t364 = extract<23:16>(v2054)
  t365 = extract<15:8>(v2054)
  t366 = extract<63:56>(v2051)
  t367 = extract<55:48>(v2051)
  t368 = extract<47:40>(v2051)
  t369 = extract<39:32>(v2051)
  t370 = extract<31:24>(v2051)
  t371 = extract<23:16>(v2051)
  t372 = extract<15:8>(v2051)
  t373 = extract<63:56>(v2247)
  t374 = extract<55:48>(v2247)
  t375 = extract<47:40>(v2247)
  t376 = extract<39:32>(v2247)
  t377 = extract<31:24>(v2247)
  t378 = extract<23:16>(v2247)
  t379 = extract<15:8>(v2247)
  t380 = extract<63:56>(v2058)
  t381 = extract<55:48>(v2058)
  t382 = extract<47:40>(v2058)
  t383 = extract<39:32>(v2058)
  t384 = extract<31:24>(v2058)
  t385 = extract<23:16>(v2058)
  t386 = extract<15:8>(v2058)
  t387 = extract<63:56>(v2053)
  t388 = extract<55:48>(v2053)
  t389 = extract<47:40>(v2053)
  t390 = extract<39:32>(v2053)
  t391 = extract<31:24>(v2053)
  t392 = extract<23:16>(v2053)
  t393 = extract<15:8>(v2053)
  t394 = extract<63:56>(v2057)
  t395 = extract<55:48>(v2057)
  t396 = extract<47:40>(v2057)
  t397 = extract<39:32>(v2057)
  t398 = extract<31:24>(v2057)
  t399 = extract<23:16>(v2057)
  t400 = extract<15:8>(v2057)
  t401 = (v3672 - v3679)
  t402 = extract<63:56>(v4140)
  t403 = extract<55:48>(v4140)
  t404 = extract<47:40>(v4140)
  t405 = extract<39:32>(v4140)
  t406 = extract<31:24>(v4140)
  t407 = extract<23:16>(v4140)
  t408 = extract<15:8>(v4140)
  t409 = extract<63:56>(v4166)
  t410 = extract<55:48>(v4166)
  t411 = extract<47:40>(v4166)
  t412 = extract<39:32>(v4166)
  t413 = extract<31:24>(v4166)
  t414 = extract<23:16>(v4166)
  t415 = extract<15:8>(v4166)
  t416 = (v4214 - v4221)
  t417 = extract<63:56>(v4664)
  t418 = extract<55:48>(v4664)
  t419 = extract<47:40>(v4664)
  t420 = extract<39:32>(v4664)
  t421 = extract<31:24>(v4664)
  t422 = extract<23:16>(v4664)
  t423 = extract<15:8>(v4664)
  t424 = (v4695 - v4702)
  t425 = extract<63:56>(v4922)
  t426 = extract<55:48>(v4922)
  t427 = extract<47:40>(v4922)
  t428 = extract<39:32>(v4922)
  t429 = extract<31:24>(v4922)
  t430 = extract<23:16>(v4922)
  t431 = extract<15:8>(v4922)
  t432 = extract<31:0>(v4954)
  t433 = extract<63:56>(v4971)
  t434 = extract<55:48>(v4971)
  t435 = extract<47:40>(v4971)
  t436 = extract<39:32>(v4971)
  t437 = extract<31:24>(v4971)
  t438 = extract<23:16>(v4971)
  t439 = extract<15:8>(v4971)
  t440 = extract<63:56>(v5004)
  t441 = extract<55:48>(v5004)
  t442 = extract<47:40>(v5004)
  t443 = extract<39:32>(v5004)
  t444 = extract<31:24>(v5004)
  t445 = extract<23:16>(v5004)
  t446 = extract<15:8>(v5004)
  t447 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v5046, v5047, v5048, v5049, v5050, v5051, v5052, v5053)
  t448 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t449 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t450 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t451 = concat(v5013, v5014, v5015, v5016, v5017, v5018, v5019, v5020, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t452 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t453 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t454 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v4980, v4981, v4982, v4983, v4984, v4985, v4986, v4987)
  t455 = concat(v2294, v2295, v2296, v2297, v2298, v2299, v2300, v2301, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t456 = concat(v4944, v4945, v4946, v4947, v4948, v4949, v4950, v4951, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t457 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v4933, v4934, v4935, v4936, v4937, v4938, v4939, v4940)
  t458 = extract<63:56>(v5330)
  t459 = extract<55:48>(v5330)
  t460 = extract<47:40>(v5330)
  t461 = extract<39:32>(v5330)
  t462 = extract<31:24>(v5330)
  t463 = extract<23:16>(v5330)
  t464 = extract<15:8>(v5330)
  t465 = (v7137 - v7144)
  t466 = (0x1 & ((v7075 == 1) ? 0x1 : 0x0))
  t467 = zext<?>(v7203)
  t468 = (extract<31:0>(v7163) & v7204)
  t469 = extract<63:56>(v7208)
  t470 = extract<55:48>(v7208)
  t471 = extract<47:40>(v7208)
  t472 = extract<39:32>(v7208)
  t473 = extract<31:24>(v7207)
  t474 = extract<23:16>(v7207)
  t475 = extract<15:8>(v7207)
  t476 = extract<63:56>(v7489)
  t477 = extract<55:48>(v7489)
  t478 = extract<47:40>(v7489)
  t479 = extract<39:32>(v7489)
  t480 = extract<31:24>(v7489)
  t481 = extract<23:16>(v7489)
  t482 = extract<15:8>(v7489)
  t483 = extract<63:56>(v7608)
  t484 = extract<55:48>(v7608)
  t485 = extract<47:40>(v7608)
  t486 = extract<39:32>(v7608)
  t487 = extract<31:24>(v7608)
  t488 = extract<23:16>(v7608)
  t489 = extract<15:8>(v7608)
  t490 = extract<63:56>(v7634)
  t491 = extract<55:48>(v7634)
  t492 = extract<47:40>(v7634)
  t493 = extract<39:32>(v7634)
  t494 = extract<31:24>(v7634)
  t495 = extract<23:16>(v7634)
  t496 = extract<15:8>(v7634)
  t497 = (v7682 - v7689)
  t498 = extract<63:56>(v8132)
  t499 = extract<55:48>(v8132)
  t500 = extract<47:40>(v8132)
  t501 = extract<39:32>(v8132)
  t502 = extract<31:24>(v8132)
  t503 = extract<23:16>(v8132)
  t504 = extract<15:8>(v8132)
  t505 = (v8163 - v8170)
  t506 = extract<63:56>(v8340)
  t507 = extract<55:48>(v8340)
  t508 = extract<47:40>(v8340)
  t509 = extract<39:32>(v8340)
  t510 = extract<31:24>(v8340)
  t511 = extract<23:16>(v8340)
  t512 = extract<15:8>(v8340)
  t513 = extract<63:56>(v8390)
  t514 = extract<55:48>(v8390)
  t515 = extract<47:40>(v8390)
  t516 = extract<39:32>(v8390)
  t517 = extract<31:24>(v8390)
  t518 = extract<23:16>(v8390)
  t519 = extract<15:8>(v8390)
  t520 = extract<31:0>(v8422)
  t521 = extract<63:56>(v8439)
  t522 = extract<55:48>(v8439)
  t523 = extract<47:40>(v8439)
  t524 = extract<39:32>(v8439)
  t525 = extract<31:24>(v8439)
  t526 = extract<23:16>(v8439)
  t527 = extract<15:8>(v8439)
  t528 = extract<63:56>(v8472)
  t529 = extract<55:48>(v8472)
  t530 = extract<47:40>(v8472)
  t531 = extract<39:32>(v8472)
  t532 = extract<31:24>(v8472)
  t533 = extract<23:16>(v8472)
  t534 = extract<15:8>(v8472)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180cf5526: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807ac4ef: mov rbp, rsp
    rbp = v2770;

    // 0x1807ac4f9: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1807ac501: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x1807ac509: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1807ac524: mov r15, rsi
    r15 = v2815;

    // 0x1807ac573: mov rdi, r10
    rdi = v2794;

    // 0x1807ac576: xor rdi, rsi
    rdi = v2886;

    // 0x1807ac57d: mov rcx, rdi
    rcx = v2897;

    // 0x1807ac584: mov rax, rdi
    rax = v2897;

    // 0x1807ac58b: shr rax, cl
    rax = v2912;

    // 0x1807ac59b: mov r9, r10
    r9 = v2794;

    // 0x1807ac59e: xor r9, r8
    r9 = v2933;

    // 0x1807ac5a5: mov rcx, r9
    rcx = v2944;

    // 0x1807ac5ac: mov rdi, r9
    rdi = v2944;

    // 0x1807ac5ce: mov r9, r10
    r9 = v2794;

    // 0x1807ac5d1: mov rbx, r10
    rbx = v2794;

    // 0x1807ac5d4: xor r9, r8
    r9 = v2995;

    // 0x1807ac5db: mov rcx, r9
    rcx = v3008;

    // 0x1807ac5e2: mov r10, r9
    r10 = v3008;

    // 0x1807ac61a: mov r9, rbx
    r9 = v2999;

    // 0x1807ac624: xor r9, rdi
    r9 = v3074;

    // 0x1807ac62b: mov rcx, r9
    rcx = v3096;

    // 0x1807ac632: mov r10, r9
    r10 = v3096;

    // 0x1807ac672: mov r9, rbx
    r9 = v2999;

    // 0x1807ac675: xor r9, r8
    r9 = v3194;

    // 0x1807ac67c: mov rcx, r9
    rcx = v3205;

    // 0x1807ac683: mov r10, r9
    r10 = v3205;

    // 0x1807ac6a4: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1807ac6bd: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1807ac6c1: add rcx, r8
    rcx = v3279;

    // 0x1807ac6cb: mov rbx, r8
    rbx = v3275;

    // 0x1807ac702: mov r15, r11
    r15 = v2796;

    // 0x1807ac712: mov rsi, rax
    rsi = v3262;

    // 0x1807ac715: xor rsi, r8
    rsi = t1;

    // 0x1807ac718: imul rsi, r8
    rsi = t2;

    // 0x1807ac71c: mov rcx, rsi
    rcx = v3376;

    // 0x1807ac71f: shr rcx, 0x3c
    rcx = t3;

    // 0x1807ac723: mov rdi, rsi
    rdi = v3376;

    // 0x1807ac726: shr rdi, 0x20
    rdi = t4;

    // 0x1807ac72a: shr rdi, cl
    rdi = t5;

    // 0x1807ac72d: xor rdi, rsi
    rdi = t6;

    // 0x1807ac73a: mov r10, rax
    r10 = v3262;

    // 0x1807ac73d: xor r10, r9
    r10 = t7;

    // 0x1807ac740: imul r10, r9
    r10 = t8;

    // 0x1807ac744: mov rcx, r10
    rcx = v3423;

    // 0x1807ac747: shr rcx, 0x3c
    rcx = t9;

    // 0x1807ac74b: mov rsi, r10
    rsi = v3423;

    // 0x1807ac74e: shr rsi, 0x20
    rsi = t10;

    // 0x1807ac752: shr rsi, cl
    rsi = t11;

    // 0x1807ac755: imul rdi, r8
    rdi = t12;

    // 0x1807ac759: xor rsi, r10
    rsi = t13;

    // 0x1807ac75c: imul rsi, r9
    rsi = t14;

    // 0x1807ac760: xor rdi, rsi
    rdi = t15;

    // 0x1807ac76d: mov r9, rax
    r9 = v3262;

    // 0x1807ac770: xor r9, r8
    r9 = t16;

    // 0x1807ac773: imul r9, r8
    r9 = t17;

    // 0x1807ac777: mov rcx, r9
    rcx = v3485;

    // 0x1807ac77a: shr rcx, 0x3c
    rcx = t18;

    // 0x1807ac77e: mov r10, r9
    r10 = v3485;

    // 0x1807ac781: shr r10, 0x20
    r10 = t19;

    // 0x1807ac785: shr r10, cl
    r10 = t20;

    // 0x1807ac792: xor rcx, rdi
    rcx = t21;

    // 0x1807ac795: xor r10, r9
    r10 = t22;

    // 0x1807ac798: imul r10, r8
    r10 = t23;

    // 0x1807ac79c: xor r10, rsi
    r10 = t24;

    // 0x1807ac7a9: xor r8, r10
    r8 = t25;

    // 0x1807ac7c3: mov r11, rbx
    r11 = v3300;

    // 0x1807ac7ca: sub rdi, rbx
    rdi = v3570;

    // 0x1807ac7d8: or r8, rcx
    r8 = t26;

    // 0x1807ac7db: sete bl
    rbx = t27;

    // 0x1807ac7e8: mov r9, rax
    r9 = v3262;

    // 0x1807ac7eb: xor r9, r8
    r9 = t28;

    // 0x1807ac7ee: imul r9, r8
    r9 = t29;

    // 0x1807ac7f2: mov rcx, r9
    rcx = v3625;

    // 0x1807ac7f5: shr rcx, 0x3c
    rcx = t30;

    // 0x1807ac7f9: mov r10, r9
    r10 = v3625;

    // 0x1807ac7fc: shr r10, 0x20
    r10 = t31;

    // 0x1807ac800: shr r10, cl
    r10 = t32;

    // 0x1807ac803: xor r10, r9
    r10 = t33;

    // 0x1807ac806: imul r10, r8
    r10 = t34;

    // 0x1807ac80c: xor r10, rsi
    r10 = t35;

    // 0x1807ac81f: sete r8b
    r8 = t36;

    // 0x1807ac823: mov r10, r8
    r10 = v3696;

    // 0x1807ac830: xor rax, r8
    rax = t37;

    // 0x1807ac833: imul rax, r8
    rax = t38;

    // 0x1807ac837: mov rcx, rax
    rcx = v3709;

    // 0x1807ac83a: shr rcx, 0x3c
    rcx = t39;

    // 0x1807ac83e: mov r9, rax
    r9 = v3709;

    // 0x1807ac841: shr r9, 0x20
    r9 = t40;

    // 0x1807ac845: shr r9, cl
    r9 = t41;

    // 0x1807ac852: xor r9, rax
    r9 = t42;

    // 0x1807ac855: imul r9, r8
    r9 = t43;

    // 0x1807ac859: xor r9, rsi
    r9 = t44;

    // 0x1807ac860: sub r9, r14
    r9 = v3769;

    // 0x1807ac86d: add r8, r9
    r8 = t45;

    // 0x1807ac888: mov r13, qword ptr [r12 + 0x80]
    r13 = v2049;

    // 0x1807ac89a: mov r9, r13
    r9 = v3823;

    // 0x1807ac89d: xor r9, rdx
    r9 = t46;

    // 0x1807ac8a0: imul r9, rdx
    r9 = t47;

    // 0x1807ac8a4: mov rcx, r9
    rcx = v3836;

    // 0x1807ac8a7: shr rcx, 0x3c
    rcx = t48;

    // 0x1807ac8ab: mov rsi, r9
    rsi = v3836;

    // 0x1807ac8ae: shr rsi, 0x20
    rsi = t49;

    // 0x1807ac8b2: shr rsi, cl
    rsi = t50;

    // 0x1807ac8b5: xor rsi, r9
    rsi = t51;

    // 0x1807ac8c2: mov rbx, r13
    rbx = v3823;

    // 0x1807ac8c5: xor rbx, r11
    rbx = t52;

    // 0x1807ac8c8: imul rbx, r11
    rbx = t53;

    // 0x1807ac8cc: mov rcx, rbx
    rcx = v3883;

    // 0x1807ac8cf: shr rcx, 0x3c
    rcx = t54;

    // 0x1807ac8d3: mov r9, rbx
    r9 = v3883;

    // 0x1807ac8d6: shr r9, 0x20
    r9 = t55;

    // 0x1807ac8da: shr r9, cl
    r9 = t56;

    // 0x1807ac8dd: imul rsi, rdx
    rsi = t57;

    // 0x1807ac8e1: xor r9, rbx
    r9 = t58;

    // 0x1807ac8e4: imul r9, r11
    r9 = t59;

    // 0x1807ac8e8: xor r9, rsi
    r9 = t60;

    // 0x1807ac8f5: mov r11, r13
    r11 = v3823;

    // 0x1807ac8f8: xor r11, rdx
    r11 = t61;

    // 0x1807ac8fb: imul r11, rdx
    r11 = t62;

    // 0x1807ac8ff: mov rcx, r11
    rcx = v3945;

    // 0x1807ac902: shr rcx, 0x3c
    rcx = t63;

    // 0x1807ac906: mov rbx, r11
    rbx = v3945;

    // 0x1807ac909: shr rbx, 0x20
    rbx = t64;

    // 0x1807ac90d: shr rbx, cl
    rbx = t65;

    // 0x1807ac91a: xor rcx, r9
    rcx = t66;

    // 0x1807ac91d: xor rbx, r11
    rbx = t67;

    // 0x1807ac920: imul rbx, rdx
    rbx = t68;

    // 0x1807ac924: xor rbx, rsi
    rbx = t69;

    // 0x1807ac931: xor rdx, rbx
    rdx = t70;

    // 0x1807ac93a: mov r15, r14
    r15 = v3776;

    // 0x1807ac93d: add r15, r8
    r15 = v3796;

    // 0x1807ac94a: sub r10, r15
    r10 = v4029;

    // 0x1807ac961: or rdx, rcx
    rdx = t71;

    // 0x1807ac964: sete dl
    rdx = t72;

    // 0x1807ac971: mov r10, r13
    r10 = v3823;

    // 0x1807ac974: xor r10, r9
    r10 = t73;

    // 0x1807ac977: imul r10, r9
    r10 = t74;

    // 0x1807ac97b: mov rcx, r10
    rcx = v4098;

    // 0x1807ac97e: shr rcx, 0x3c
    rcx = t75;

    // 0x1807ac982: mov r11, r12
    r11 = v2673;

    // 0x1807ac985: mov r12, r10
    r12 = v4098;

    // 0x1807ac988: shr r12, 0x20
    r12 = t76;

    // 0x1807ac98c: shr r12, cl
    r12 = t77;

    // 0x1807ac993: mov rcx, qword ptr [r11 + 0x38]
    rcx = v2050;

    // 0x1807ac99b: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2234;

    // 0x1807ac9a3: mov rcx, qword ptr [r11 + 0xc8]
    rcx = v2051;

    // 0x1807ac9b2: mov r11, qword ptr [rbp - 0x10]
    r11 = v2867;

    // 0x1807ac9b6: mov rbx, qword ptr [rbp - 8]
    rbx = v3132;

    // 0x1807ac9be: xor r12, r10
    r12 = t78;

    // 0x1807ac9c1: imul r12, r9
    r12 = t79;

    // 0x1807ac9c5: and dl, al
    rdx = t80;

    // 0x1807ac9c7: xor r12, rsi
    r12 = t81;

    // 0x1807ac9dc: sete cl
    rcx = t82;

    // 0x1807ac9e4: mov rdx, rcx
    rdx = v4237;

    // 0x1807ac9f5: mov r9, r13
    r9 = v3823;

    // 0x1807ac9f8: xor r9, rax
    r9 = t83;

    // 0x1807ac9fb: imul r9, rax
    r9 = t84;

    // 0x1807ac9ff: mov rcx, r9
    rcx = v4268;

    // 0x1807aca02: shr rcx, 0x3c
    rcx = t85;

    // 0x1807aca06: mov r14, r9
    r14 = v4268;

    // 0x1807aca09: shr r14, 0x20
    r14 = t86;

    // 0x1807aca0d: shr r14, cl
    r14 = t87;

    // 0x1807aca10: xor r14, r9
    r14 = t88;

    // 0x1807aca13: imul r14, rax
    r14 = t89;

    // 0x1807aca17: xor r14, rsi
    r14 = t90;

    // 0x1807aca1a: add r8, rdi
    r8 = v3601;

    // 0x1807aca1d: sub r14, qword ptr [rbp - 0x38]
    r14 = v4308;

    // 0x1807aca21: mov rdi, r14
    rdi = v4323;

    // 0x1807aca24: sub rdi, r8
    rdi = v4331;

    // 0x1807aca27: mov r9, qword ptr [rbp - 0x20]
    r9 = v4063;

    // 0x1807aca2b: sub rdi, r9
    rdi = v4333;

    // 0x1807aca38: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4166;

    // 0x1807aca3c: mov r12, rbx
    r12 = v4353;

    // 0x1807aca3f: xor r12, r10
    r12 = t91;

    // 0x1807aca42: imul r12, r10
    r12 = t92;

    // 0x1807aca46: mov rcx, r12
    rcx = v4364;

    // 0x1807aca49: shr rcx, 0x3c
    rcx = t93;

    // 0x1807aca4d: mov rax, r12
    rax = v4364;

    // 0x1807aca50: shr rax, 0x20
    rax = t94;

    // 0x1807aca54: shr rax, cl
    rax = t95;

    // 0x1807aca61: add rsi, rdi
    rsi = t96;

    // 0x1807aca70: add rcx, r15
    rcx = v4021;

    // 0x1807aca7d: sub r9, rcx
    r9 = v4428;

    // 0x1807aca80: xor rax, r12
    rax = t97;

    // 0x1807aca83: imul rax, r10
    rax = t98;

    // 0x1807aca91: mov r12, rbx
    r12 = v4353;

    // 0x1807aca94: xor r12, r10
    r12 = t99;

    // 0x1807aca97: imul r12, r10
    r12 = t100;

    // 0x1807aca9b: mov rcx, r12
    rcx = v4460;

    // 0x1807aca9e: shr rcx, 0x3c
    rcx = t101;

    // 0x1807acaa2: mov rdi, r12
    rdi = v4460;

    // 0x1807acaa5: shr rdi, 0x20
    rdi = t102;

    // 0x1807acaa9: shr rdi, cl
    rdi = t103;

    // 0x1807acaac: xor rdi, r12
    rdi = t104;

    // 0x1807acaaf: imul rdi, r10
    rdi = t105;

    // 0x1807acab3: xor rdi, rax
    rdi = t106;

    // 0x1807acac0: mov r11, rbx
    r11 = v4353;

    // 0x1807acac3: xor r11, r10
    r11 = t107;

    // 0x1807acac6: imul r11, r10
    r11 = t108;

    // 0x1807acaca: mov rcx, r11
    rcx = v4518;

    // 0x1807acacd: shr rcx, 0x3c
    rcx = t109;

    // 0x1807acad1: mov r12, r11
    r12 = v4518;

    // 0x1807acad4: shr r12, 0x20
    r12 = t110;

    // 0x1807acad8: shr r12, cl
    r12 = t111;

    // 0x1807acae5: xor rcx, rdi
    rcx = t112;

    // 0x1807acae8: xor r12, r11
    r12 = t113;

    // 0x1807acaeb: imul r12, r10
    r12 = t114;

    // 0x1807acaef: xor r12, rax
    r12 = t115;

    // 0x1807acafc: xor rdi, r12
    rdi = t116;

    // 0x1807acaff: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3361;

    // 0x1807acb06: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2817;

    // 0x1807acb19: or rdi, rcx
    rdi = t117;

    // 0x1807acb1c: sete r10b
    r10 = t118;

    // 0x1807acb2a: xor rbx, rdi
    rbx = t119;

    // 0x1807acb2d: imul rbx, rdi
    rbx = t120;

    // 0x1807acb31: mov rcx, rbx
    rcx = v4631;

    // 0x1807acb34: shr rcx, 0x3c
    rcx = t121;

    // 0x1807acb38: mov r11, rbx
    r11 = v4631;

    // 0x1807acb3b: shr r11, 0x20
    r11 = t122;

    // 0x1807acb3f: shr r11, cl
    r11 = t123;

    // 0x1807acb42: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3329;

    // 0x1807acb4a: mov r15, qword ptr [rbp - 0x28]
    r15 = v4140;

    // 0x1807acb55: xor r11, rbx
    r11 = t124;

    // 0x1807acb58: imul r11, rdi
    r11 = t125;

    // 0x1807acb5c: xor r11, rax
    r11 = t126;

    // 0x1807acb6e: sete dil
    rdi = t127;

    // 0x1807acb82: mov r15, qword ptr [rbp - 0x18]
    r15 = v4166;

    // 0x1807acb86: mov r11, r15
    r11 = v4732;

    // 0x1807acb89: xor r11, r10
    r11 = t128;

    // 0x1807acb8c: imul r11, r10
    r11 = t129;

    // 0x1807acb90: mov rcx, r11
    rcx = v4743;

    // 0x1807acb93: shr rcx, 0x3c
    rcx = t130;

    // 0x1807acb97: mov rbx, r11
    rbx = v4743;

    // 0x1807acb9a: shr rbx, 0x20
    rbx = t131;

    // 0x1807acb9e: shr rbx, cl
    rbx = t132;

    // 0x1807acba1: xor rbx, r11
    rbx = t133;

    // 0x1807acba4: imul rbx, r10
    rbx = t134;

    // 0x1807acba8: xor rbx, rax
    rbx = t135;

    // 0x1807acbab: sub rbx, qword ptr [rbp - 0x50]
    rbx = v4783;

    // 0x1807acbaf: sub rbx, qword ptr [rbp - 0x20]
    rbx = v4790;

    // 0x1807acbb3: sub rbx, rsi
    rbx = v4798;

    // 0x1807acbb6: sub rbx, r9
    rbx = v4806;

    // 0x1807acbc3: add rax, rbx
    rax = t136;

    // 0x1807acbc6: mov r11, qword ptr [rbp - 0x88]
    r11 = v3281;

    // 0x1807acbcd: add r8, r11
    r8 = v4832;

    // 0x1807acbd0: add r8, qword ptr [rbp - 8]
    r8 = v4834;

    // 0x1807acbd4: add r8, r9
    r8 = v4842;

    // 0x1807acbe8: add rcx, rax
    rcx = v4860;

    // 0x1807acbf5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3361;

    // 0x1807acbfc: mov r8, qword ptr [rbp - 0x28]
    r8 = v4140;

    // 0x1807acc00: sub rax, r8
    rax = t137;

    // 0x1807acc0d: add rsi, rax
    rsi = t138;

    // 0x1807acc10: or rdi, qword ptr [rbp - 0x48]
    rdi = v4596;

    // 0x1807acc18: add rsi, r8
    rsi = v4891;

    // 0x1807acc1b: mov r12, qword ptr [rbp - 0x58]
    r12 = v4111;

    // 0x1807acc28: mov rsi, r15
    rsi = v4732;

    // 0x1807acc2b: mov eax, esi
    rax = t139;

    // 0x1807acc2d: sub rax, r13
    rax = t140;

    // 0x1807acc34: add rax, r13
    rax = v3823;

    // 0x1807acc3f: mov rax, r13
    rax = v3823;

    // 0x1807acc42: sub rax, r15
    rax = t141;

    // 0x1807acc49: add rax, r15
    rax = v4732;

    // 0x1807acc54: mov rax, qword ptr [rbp - 0x98]
    rax = v2999;

    // 0x1807acc5b: sub r13, rax
    r13 = v3823;

    // 0x1807acc62: add r13, rax
    r13 = v5023;

    // 0x1807acc9e: sub r8, qword ptr [rbp - 0x38]
    r8 = v5092;

    // 0x1807acca2: mov r10, qword ptr [rbp - 0x68]
    r10 = v4050;

    // 0x1807accaa: sub r14, r8
    r14 = v4323;

    // 0x1807accb7: add r9, r14
    r9 = t142;

    // 0x1807accba: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4237;

    // 0x1807accc2: or rdx, r10
    rdx = v5102;

    // 0x1807accd6: add r10, rsi
    r10 = v5141;

    // 0x1807acce1: mov rax, r11
    rax = v4832;

    // 0x1807acce4: mov r10, qword ptr [rbp - 0x60]
    r10 = v4153;

    // 0x1807acceb: add rax, r8
    rax = v5176;

    // 0x1807accee: mov rsi, rax
    rsi = v5184;

    // 0x1807accfe: add rax, r9
    rax = v5196;

    // 0x1807acd09: mov r8, qword ptr [rbp - 0x78]
    r8 = v3740;

    // 0x1807acd0d: or r8, qword ptr [rbp - 0x90]
    r8 = v3552;

    // 0x1807acd3a: add rsi, r8
    rsi = v5244;

    // 0x1807acd41: sub r8, rsi
    r8 = v5240;

    // 0x1807acd4e: add rdx, r8
    rdx = v5266;

    // 0x1807acd55: add rax, r10
    rax = v5174;

    // 0x1807acd58: add rax, rsi
    rax = v5280;

    // 0x1807acd5b: add rax, rdx
    rax = v5288;

    // 0x1807acd75: pop rbp
    rbp = v2057;

    // 0x180390588: mov rax, qword ptr [r12 + 0x198]
    rax = v5153;

    // 0x180390590: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5204;

    // 0x18039059f: mov rsp, r12
    rsp = v4930;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;
    zmm0 = t147;
    zmm0 = t148;
    zmm0 = t149;
    zmm0 = t150;
    zmm0 = t151;
    zmm0 = t152;
    zmm0 = t153;

    // 0x1803905d6: mov r12, rsp
    r12 = v6143;

    // 0x1807ac4ef: mov rbp, rsp
    rbp = v6235;

    // 0x1807ac509: mov r11, qword ptr [r12 + 0x198]
    r11 = v6196;

    // 0x1807ac524: mov r15, rsi
    r15 = v6280;

    // 0x1807ac573: mov rdi, r10
    rdi = v6259;

    // 0x1807ac576: xor rdi, rsi
    rdi = v6351;

    // 0x1807ac57d: mov rcx, rdi
    rcx = v6362;

    // 0x1807ac584: mov rax, rdi
    rax = v6362;

    // 0x1807ac58b: shr rax, cl
    rax = v6377;

    // 0x1807ac59b: mov r9, r10
    r9 = v6259;

    // 0x1807ac59e: xor r9, r8
    r9 = v6398;

    // 0x1807ac5a5: mov rcx, r9
    rcx = v6409;

    // 0x1807ac5ac: mov rdi, r9
    rdi = v6409;

    // 0x1807ac5ce: mov r9, r10
    r9 = v6259;

    // 0x1807ac5d1: mov rbx, r10
    rbx = v6259;

    // 0x1807ac5d4: xor r9, r8
    r9 = v6460;

    // 0x1807ac5db: mov rcx, r9
    rcx = v6473;

    // 0x1807ac5e2: mov r10, r9
    r10 = v6473;

    // 0x1807ac61a: mov r9, rbx
    r9 = v6464;

    // 0x1807ac624: xor r9, rdi
    r9 = v6539;

    // 0x1807ac62b: mov rcx, r9
    rcx = v6561;

    // 0x1807ac632: mov r10, r9
    r10 = v6561;

    // 0x1807ac672: mov r9, rbx
    r9 = v6464;

    // 0x1807ac675: xor r9, r8
    r9 = v6659;

    // 0x1807ac67c: mov rcx, r9
    rcx = v6670;

    // 0x1807ac683: mov r10, r9
    r10 = v6670;

    // 0x1807ac6a4: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1807ac6bd: mov rcx, qword ptr [r12]
    rcx = v6175;

    // 0x1807ac6c1: add rcx, r8
    rcx = v6744;

    // 0x1807ac6cb: mov rbx, r8
    rbx = v6740;

    // 0x1807ac702: mov r15, r11
    r15 = v6261;

    // 0x1807ac712: mov rsi, rax
    rsi = v6727;

    // 0x1807ac715: xor rsi, r8
    rsi = t154;

    // 0x1807ac718: imul rsi, r8
    rsi = t155;

    // 0x1807ac71c: mov rcx, rsi
    rcx = v6841;

    // 0x1807ac71f: shr rcx, 0x3c
    rcx = t156;

    // 0x1807ac723: mov rdi, rsi
    rdi = v6841;

    // 0x1807ac726: shr rdi, 0x20
    rdi = t157;

    // 0x1807ac72a: shr rdi, cl
    rdi = t158;

    // 0x1807ac72d: xor rdi, rsi
    rdi = t159;

    // 0x1807ac73a: mov r10, rax
    r10 = v6727;

    // 0x1807ac73d: xor r10, r9
    r10 = t160;

    // 0x1807ac740: imul r10, r9
    r10 = t161;

    // 0x1807ac744: mov rcx, r10
    rcx = v6888;

    // 0x1807ac747: shr rcx, 0x3c
    rcx = t162;

    // 0x1807ac74b: mov rsi, r10
    rsi = v6888;

    // 0x1807ac74e: shr rsi, 0x20
    rsi = t163;

    // 0x1807ac752: shr rsi, cl
    rsi = t164;

    // 0x1807ac755: imul rdi, r8
    rdi = t165;

    // 0x1807ac759: xor rsi, r10
    rsi = t166;

    // 0x1807ac75c: imul rsi, r9
    rsi = t167;

    // 0x1807ac760: xor rdi, rsi
    rdi = t168;

    // 0x1807ac76d: mov r9, rax
    r9 = v6727;

    // 0x1807ac770: xor r9, r8
    r9 = t169;

    // 0x1807ac773: imul r9, r8
    r9 = t170;

    // 0x1807ac777: mov rcx, r9
    rcx = v6950;

    // 0x1807ac77a: shr rcx, 0x3c
    rcx = t171;

    // 0x1807ac77e: mov r10, r9
    r10 = v6950;

    // 0x1807ac781: shr r10, 0x20
    r10 = t172;

    // 0x1807ac785: shr r10, cl
    r10 = t173;

    // 0x1807ac792: xor rcx, rdi
    rcx = t174;

    // 0x1807ac795: xor r10, r9
    r10 = t175;

    // 0x1807ac798: imul r10, r8
    r10 = t176;

    // 0x1807ac79c: xor r10, rsi
    r10 = t177;

    // 0x1807ac7a9: xor r8, r10
    r8 = t178;

    // 0x1807ac7c3: mov r11, rbx
    r11 = v6765;

    // 0x1807ac7ca: sub rdi, rbx
    rdi = v7035;

    // 0x1807ac7d4: imul rdi, r9
    rdi = v7058;

    // 0x1807ac7d8: or r8, rcx
    r8 = t179;

    // 0x1807ac7db: sete bl
    rbx = t180;

    // 0x1807ac7e8: mov r9, rax
    r9 = v6727;

    // 0x1807ac7eb: xor r9, r8
    r9 = t181;

    // 0x1807ac7ee: imul r9, r8
    r9 = t182;

    // 0x1807ac7f2: mov rcx, r9
    rcx = v7090;

    // 0x1807ac7f5: shr rcx, 0x3c
    rcx = t183;

    // 0x1807ac7f9: mov r10, r9
    r10 = v7090;

    // 0x1807ac7fc: shr r10, 0x20
    r10 = t184;

    // 0x1807ac800: shr r10, cl
    r10 = t185;

    // 0x1807ac803: xor r10, r9
    r10 = t186;

    // 0x1807ac806: imul r10, r8
    r10 = t187;

    // 0x1807ac80a: and dl, bl
    rdx = t188;

    // 0x1807ac80c: xor r10, rsi
    r10 = t189;

    // 0x1807ac81f: sete r8b
    r8 = t190;

    // 0x1807ac823: mov r10, r8
    r10 = v7161;

    // 0x1807ac830: xor rax, r8
    rax = t191;

    // 0x1807ac833: imul rax, r8
    rax = t192;

    // 0x1807ac837: mov rcx, rax
    rcx = v7174;

    // 0x1807ac83a: shr rcx, 0x3c
    rcx = t193;

    // 0x1807ac83e: mov r9, rax
    r9 = v7174;

    // 0x1807ac841: shr r9, 0x20
    r9 = t194;

    // 0x1807ac845: shr r9, cl
    r9 = t195;

    // 0x1807ac848: movzx ecx, dl
    rcx = t196;

    // 0x1807ac84b: and r10d, ecx
    r10 = t197;

    // 0x1807ac852: xor r9, rax
    r9 = t198;

    // 0x1807ac855: imul r9, r8
    r9 = t199;

    // 0x1807ac859: xor r9, rsi
    r9 = t200;

    // 0x1807ac85c: lea r14, [r11 + rdi]
    r14 = v7066;

    // 0x1807ac860: sub r9, r14
    r9 = t201;

    // 0x1807ac86d: add r8, r9
    r8 = t202;

    // 0x1807ac870: imul r8, r10
    r8 = t203;

    // 0x1807ac888: mov r13, qword ptr [r12 + 0x80]
    r13 = v4971;

    // 0x1807ac89a: mov r9, r13
    r9 = v7291;

    // 0x1807ac89d: xor r9, rdx
    r9 = t204;

    // 0x1807ac8a0: imul r9, rdx
    r9 = t205;

    // 0x1807ac8a4: mov rcx, r9
    rcx = v7304;

    // 0x1807ac8a7: shr rcx, 0x3c
    rcx = t206;

    // 0x1807ac8ab: mov rsi, r9
    rsi = v7304;

    // 0x1807ac8ae: shr rsi, 0x20
    rsi = t207;

    // 0x1807ac8b2: shr rsi, cl
    rsi = t208;

    // 0x1807ac8b5: xor rsi, r9
    rsi = t209;

    // 0x1807ac8c2: mov rbx, r13
    rbx = v7291;

    // 0x1807ac8c5: xor rbx, r11
    rbx = t210;

    // 0x1807ac8c8: imul rbx, r11
    rbx = t211;

    // 0x1807ac8cc: mov rcx, rbx
    rcx = v7351;

    // 0x1807ac8cf: shr rcx, 0x3c
    rcx = t212;

    // 0x1807ac8d3: mov r9, rbx
    r9 = v7351;

    // 0x1807ac8d6: shr r9, 0x20
    r9 = t213;

    // 0x1807ac8da: shr r9, cl
    r9 = t214;

    // 0x1807ac8dd: imul rsi, rdx
    rsi = t215;

    // 0x1807ac8e1: xor r9, rbx
    r9 = t216;

    // 0x1807ac8e4: imul r9, r11
    r9 = t217;

    // 0x1807ac8e8: xor r9, rsi
    r9 = t218;

    // 0x1807ac8f5: mov r11, r13
    r11 = v7291;

    // 0x1807ac8f8: xor r11, rdx
    r11 = t219;

    // 0x1807ac8fb: imul r11, rdx
    r11 = t220;

    // 0x1807ac8ff: mov rcx, r11
    rcx = v7413;

    // 0x1807ac902: shr rcx, 0x3c
    rcx = t221;

    // 0x1807ac906: mov rbx, r11
    rbx = v7413;

    // 0x1807ac909: shr rbx, 0x20
    rbx = t222;

    // 0x1807ac90d: shr rbx, cl
    rbx = t223;

    // 0x1807ac91a: xor rcx, r9
    rcx = t224;

    // 0x1807ac91d: xor rbx, r11
    rbx = t225;

    // 0x1807ac920: imul rbx, rdx
    rbx = t226;

    // 0x1807ac924: xor rbx, rsi
    rbx = t227;

    // 0x1807ac931: xor rdx, rbx
    rdx = t228;

    // 0x1807ac93a: mov r15, r14
    r15 = v7244;

    // 0x1807ac93d: add r15, r8
    r15 = t229;

    // 0x1807ac94a: sub r10, r15
    r10 = t230;

    // 0x1807ac961: or rdx, rcx
    rdx = t231;

    // 0x1807ac964: sete dl
    rdx = t232;

    // 0x1807ac971: mov r10, r13
    r10 = v7291;

    // 0x1807ac974: xor r10, r9
    r10 = t233;

    // 0x1807ac977: imul r10, r9
    r10 = t234;

    // 0x1807ac97b: mov rcx, r10
    rcx = v7566;

    // 0x1807ac97e: shr rcx, 0x3c
    rcx = t235;

    // 0x1807ac982: mov r11, r12
    r11 = v6152;

    // 0x1807ac985: mov r12, r10
    r12 = v7566;

    // 0x1807ac988: shr r12, 0x20
    r12 = t236;

    // 0x1807ac98c: shr r12, cl
    r12 = t237;

    // 0x1807ac993: mov rcx, qword ptr [r11 + 0x38]
    rcx = v4922;

    // 0x1807ac9a3: mov rcx, qword ptr [r11 + 0xc8]
    rcx = v5004;

    // 0x1807ac9b2: mov r11, qword ptr [rbp - 0x10]
    r11 = v6332;

    // 0x1807ac9b6: mov rbx, qword ptr [rbp - 8]
    rbx = v6597;

    // 0x1807ac9be: xor r12, r10
    r12 = t238;

    // 0x1807ac9c1: imul r12, r9
    r12 = t239;

    // 0x1807ac9c5: and dl, al
    rdx = t240;

    // 0x1807ac9c7: xor r12, rsi
    r12 = t241;

    // 0x1807ac9dc: sete cl
    rcx = t242;

    // 0x1807ac9e4: mov rdx, rcx
    rdx = v7705;

    // 0x1807ac9f5: mov r9, r13
    r9 = v7291;

    // 0x1807ac9f8: xor r9, rax
    r9 = t243;

    // 0x1807ac9fb: imul r9, rax
    r9 = t244;

    // 0x1807ac9ff: mov rcx, r9
    rcx = v7736;

    // 0x1807aca02: shr rcx, 0x3c
    rcx = t245;

    // 0x1807aca06: mov r14, r9
    r14 = v7736;

    // 0x1807aca09: shr r14, 0x20
    r14 = t246;

    // 0x1807aca0d: shr r14, cl
    r14 = t247;

    // 0x1807aca10: xor r14, r9
    r14 = t248;

    // 0x1807aca13: imul r14, rax
    r14 = t249;

    // 0x1807aca17: xor r14, rsi
    r14 = t250;

    // 0x1807aca1a: add r8, rdi
    r8 = t251;

    // 0x1807aca1d: sub r14, qword ptr [rbp - 0x38]
    r14 = v7776;

    // 0x1807aca21: mov rdi, r14
    rdi = v7791;

    // 0x1807aca24: sub rdi, r8
    rdi = t252;

    // 0x1807aca27: mov r9, qword ptr [rbp - 0x20]
    r9 = v7531;

    // 0x1807aca2b: sub rdi, r9
    rdi = v7801;

    // 0x1807aca38: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7634;

    // 0x1807aca3c: mov r12, rbx
    r12 = v7821;

    // 0x1807aca3f: xor r12, r10
    r12 = t253;

    // 0x1807aca42: imul r12, r10
    r12 = t254;

    // 0x1807aca46: mov rcx, r12
    rcx = v7832;

    // 0x1807aca49: shr rcx, 0x3c
    rcx = t255;

    // 0x1807aca4d: mov rax, r12
    rax = v7832;

    // 0x1807aca50: shr rax, 0x20
    rax = t256;

    // 0x1807aca54: shr rax, cl
    rax = t257;

    // 0x1807aca61: add rsi, rdi
    rsi = t258;

    // 0x1807aca70: add rcx, r15
    rcx = v7489;

    // 0x1807aca7d: sub r9, rcx
    r9 = t259;

    // 0x1807aca80: xor rax, r12
    rax = t260;

    // 0x1807aca83: imul rax, r10
    rax = t261;

    // 0x1807aca91: mov r12, rbx
    r12 = v7821;

    // 0x1807aca94: xor r12, r10
    r12 = t262;

    // 0x1807aca97: imul r12, r10
    r12 = t263;

    // 0x1807aca9b: mov rcx, r12
    rcx = v7928;

    // 0x1807aca9e: shr rcx, 0x3c
    rcx = t264;

    // 0x1807acaa2: mov rdi, r12
    rdi = v7928;

    // 0x1807acaa5: shr rdi, 0x20
    rdi = t265;

    // 0x1807acaa9: shr rdi, cl
    rdi = t266;

    // 0x1807acaac: xor rdi, r12
    rdi = t267;

    // 0x1807acaaf: imul rdi, r10
    rdi = t268;

    // 0x1807acab3: xor rdi, rax
    rdi = t269;

    // 0x1807acac0: mov r11, rbx
    r11 = v7821;

    // 0x1807acac3: xor r11, r10
    r11 = t270;

    // 0x1807acac6: imul r11, r10
    r11 = t271;

    // 0x1807acaca: mov rcx, r11
    rcx = v7986;

    // 0x1807acacd: shr rcx, 0x3c
    rcx = t272;

    // 0x1807acad1: mov r12, r11
    r12 = v7986;

    // 0x1807acad4: shr r12, 0x20
    r12 = t273;

    // 0x1807acad8: shr r12, cl
    r12 = t274;

    // 0x1807acae5: xor rcx, rdi
    rcx = t275;

    // 0x1807acae8: xor r12, r11
    r12 = t276;

    // 0x1807acaeb: imul r12, r10
    r12 = t277;

    // 0x1807acaef: xor r12, rax
    r12 = t278;

    // 0x1807acafc: xor rdi, r12
    rdi = t279;

    // 0x1807acaff: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6826;

    // 0x1807acb06: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6282;

    // 0x1807acb19: or rdi, rcx
    rdi = t280;

    // 0x1807acb1c: sete r10b
    r10 = t281;

    // 0x1807acb2a: xor rbx, rdi
    rbx = t282;

    // 0x1807acb2d: imul rbx, rdi
    rbx = t283;

    // 0x1807acb31: mov rcx, rbx
    rcx = v8099;

    // 0x1807acb34: shr rcx, 0x3c
    rcx = t284;

    // 0x1807acb38: mov r11, rbx
    r11 = v8099;

    // 0x1807acb3b: shr r11, 0x20
    r11 = t285;

    // 0x1807acb3f: shr r11, cl
    r11 = t286;

    // 0x1807acb42: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6794;

    // 0x1807acb4a: mov r15, qword ptr [rbp - 0x28]
    r15 = v7608;

    // 0x1807acb55: xor r11, rbx
    r11 = t287;

    // 0x1807acb58: imul r11, rdi
    r11 = t288;

    // 0x1807acb5c: xor r11, rax
    r11 = t289;

    // 0x1807acb6e: sete dil
    rdi = t290;

    // 0x1807acb82: mov r15, qword ptr [rbp - 0x18]
    r15 = v7634;

    // 0x1807acb86: mov r11, r15
    r11 = v8200;

    // 0x1807acb89: xor r11, r10
    r11 = t291;

    // 0x1807acb8c: imul r11, r10
    r11 = t292;

    // 0x1807acb90: mov rcx, r11
    rcx = v8211;

    // 0x1807acb93: shr rcx, 0x3c
    rcx = t293;

    // 0x1807acb97: mov rbx, r11
    rbx = v8211;

    // 0x1807acb9a: shr rbx, 0x20
    rbx = t294;

    // 0x1807acb9e: shr rbx, cl
    rbx = t295;

    // 0x1807acba1: xor rbx, r11
    rbx = t296;

    // 0x1807acba4: imul rbx, r10
    rbx = t297;

    // 0x1807acba8: xor rbx, rax
    rbx = t298;

    // 0x1807acbab: sub rbx, qword ptr [rbp - 0x50]
    rbx = t299;

    // 0x1807acbaf: sub rbx, qword ptr [rbp - 0x20]
    rbx = v8258;

    // 0x1807acbb3: sub rbx, rsi
    rbx = v8266;

    // 0x1807acbb6: sub rbx, r9
    rbx = v8274;

    // 0x1807acbc3: add rax, rbx
    rax = t300;

    // 0x1807acbc6: mov r11, qword ptr [rbp - 0x88]
    r11 = v6746;

    // 0x1807acbcd: add r8, r11
    r8 = t301;

    // 0x1807acbd0: add r8, qword ptr [rbp - 8]
    r8 = v8302;

    // 0x1807acbd4: add r8, r9
    r8 = v8310;

    // 0x1807acbe1: add rcx, r8
    rcx = t302;

    // 0x1807acbe8: add rcx, rax
    rcx = v8328;

    // 0x1807acbf5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6826;

    // 0x1807acbfc: mov r8, qword ptr [rbp - 0x28]
    r8 = v7608;

    // 0x1807acc00: sub rax, r8
    rax = t303;

    // 0x1807acc0d: add rsi, rax
    rsi = t304;

    // 0x1807acc10: or rdi, qword ptr [rbp - 0x48]
    rdi = v8064;

    // 0x1807acc18: add rsi, r8
    rsi = v8359;

    // 0x1807acc1b: mov r12, qword ptr [rbp - 0x58]
    r12 = v7579;

    // 0x1807acc28: mov rsi, r15
    rsi = v8200;

    // 0x1807acc2b: mov eax, esi
    rax = t305;

    // 0x1807acc2d: sub rax, r13
    rax = t306;

    // 0x1807acc34: add rax, r13
    rax = v7291;

    // 0x1807acc3f: mov rax, r13
    rax = v7291;

    // 0x1807acc42: sub rax, r15
    rax = t307;

    // 0x1807acc49: add rax, r15
    rax = v8200;

    // 0x1807acc54: mov rax, qword ptr [rbp - 0x98]
    rax = v6464;

    // 0x1807acc5b: sub r13, rax
    r13 = v7291;

    // 0x1807acc62: add r13, rax
    r13 = v8491;

    // 0x1807acc9e: sub r8, qword ptr [rbp - 0x38]
    r8 = v8560;

    // 0x1807acca2: mov r10, qword ptr [rbp - 0x68]
    r10 = v7518;

    // 0x1807accaa: sub r14, r8
    r14 = v7791;

    // 0x1807accb7: add r9, r14
    r9 = t308;

    // 0x1807accba: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7705;

    // 0x1807accc2: or rdx, r10
    rdx = v8570;

    // 0x1807accd6: add r10, rsi
    r10 = v8609;

    // 0x1807acce1: mov rax, r11
    rax = v8300;

    // 0x1807acce4: mov r10, qword ptr [rbp - 0x60]
    r10 = v7621;

    // 0x1807acceb: add rax, r8
    rax = v8644;

    // 0x1807accee: mov rsi, rax
    rsi = v8652;

    // 0x1807accfe: add rax, r9
    rax = v8664;

    // 0x1807acd09: mov r8, qword ptr [rbp - 0x78]
    r8 = v7208;

    // 0x1807acd0d: or r8, qword ptr [rbp - 0x90]
    r8 = t309;

    // 0x1807acd1e: imul rax, r8
    rax = t310;

    // 0x1807acd2c: imul r8, rsi
    r8 = t311;

    // 0x1807acd3a: add rsi, r8
    rsi = t312;

    // 0x1807acd41: sub r8, rsi
    r8 = v8708;

    // 0x1807acd4e: add rdx, r8
    rdx = t313;

    // 0x1807acd55: add rax, r10
    rax = t314;

    // 0x1807acd58: add rax, rsi
    rax = v8748;

    // 0x1807acd5b: add rax, rdx
    rax = v8756;

    // 0x1807acd68: add rdx, rax
    rdx = t315;

    // 0x1807acd6b: add rdx, rcx
    rdx = t316;

    // 0x1807acd75: pop rbp
    rbp = v5330;

    // 0x1803fdfd6: mov rsp, r12
    rsp = v8398;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8390;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v2048;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8439;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8472;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8505;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803fdfe6: ret
    rsp = 0x7fff001ff040;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t317;
    *(uint8_t*)0x7fff001fee4e = t318;
    *(uint8_t*)0x7fff001fee4d = t319;
    *(uint8_t*)0x7fff001fee4c = t320;
    *(uint8_t*)0x7fff001fee4b = t321;
    *(uint8_t*)0x7fff001fee4a = t322;
    *(uint8_t*)0x7fff001fee49 = t323;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t324;
    *(uint8_t*)0x7fff001fee7e = t325;
    *(uint8_t*)0x7fff001fee7d = t326;
    *(uint8_t*)0x7fff001fee7c = t327;
    *(uint8_t*)0x7fff001fee7b = t328;
    *(uint8_t*)0x7fff001fee7a = t329;
    *(uint8_t*)0x7fff001fee79 = t330;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t338;
    *(uint8_t*)0x7fff001feebe = t339;
    *(uint8_t*)0x7fff001feebd = t340;
    *(uint8_t*)0x7fff001feebc = t341;
    *(uint8_t*)0x7fff001feebb = t342;
    *(uint8_t*)0x7fff001feeba = t343;
    *(uint8_t*)0x7fff001feeb9 = t344;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t345;
    *(uint8_t*)0x7fff001feec6 = t346;
    *(uint8_t*)0x7fff001feec5 = t347;
    *(uint8_t*)0x7fff001feec4 = t348;
    *(uint8_t*)0x7fff001feec3 = t349;
    *(uint8_t*)0x7fff001feec2 = t350;
    *(uint8_t*)0x7fff001feec1 = t351;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t352;
    *(uint8_t*)0x7fff001feee6 = t353;
    *(uint8_t*)0x7fff001feee5 = t354;
    *(uint8_t*)0x7fff001feee4 = t355;
    *(uint8_t*)0x7fff001feee3 = t356;
    *(uint8_t*)0x7fff001feee2 = t357;
    *(uint8_t*)0x7fff001feee1 = t358;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t359;
    *(uint8_t*)0x7fff001feefe = t360;
    *(uint8_t*)0x7fff001feefd = t361;
    *(uint8_t*)0x7fff001feefc = t362;
    *(uint8_t*)0x7fff001feefb = t363;
    *(uint8_t*)0x7fff001feefa = t364;
    *(uint8_t*)0x7fff001feef9 = t365;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t366;
    *(uint8_t*)0x7fff001fef0e = t367;
    *(uint8_t*)0x7fff001fef0d = t368;
    *(uint8_t*)0x7fff001fef0c = t369;
    *(uint8_t*)0x7fff001fef0b = t370;
    *(uint8_t*)0x7fff001fef0a = t371;
    *(uint8_t*)0x7fff001fef09 = t372;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t373;
    *(uint8_t*)0x7fff001fef36 = t374;
    *(uint8_t*)0x7fff001fef35 = t375;
    *(uint8_t*)0x7fff001fef34 = t376;
    *(uint8_t*)0x7fff001fef33 = t377;
    *(uint8_t*)0x7fff001fef32 = t378;
    *(uint8_t*)0x7fff001fef31 = t379;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t380;
    *(uint8_t*)0x7fff001fef66 = t381;
    *(uint8_t*)0x7fff001fef65 = t382;
    *(uint8_t*)0x7fff001fef64 = t383;
    *(uint8_t*)0x7fff001fef63 = t384;
    *(uint8_t*)0x7fff001fef62 = t385;
    *(uint8_t*)0x7fff001fef61 = t386;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t387;
    *(uint8_t*)0x7fff001fef7e = t388;
    *(uint8_t*)0x7fff001fef7d = t389;
    *(uint8_t*)0x7fff001fef7c = t390;
    *(uint8_t*)0x7fff001fef7b = t391;
    *(uint8_t*)0x7fff001fef7a = t392;
    *(uint8_t*)0x7fff001fef79 = t393;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t394;
    *(uint8_t*)0x7fff001fefbe = t395;
    *(uint8_t*)0x7fff001fefbd = t396;
    *(uint8_t*)0x7fff001fefbc = t397;
    *(uint8_t*)0x7fff001fefbb = t398;
    *(uint8_t*)0x7fff001fefba = t399;
    *(uint8_t*)0x7fff001fefb9 = t400;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803a7059: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180cf5537: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180cf5548: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807ac4ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t394;
    *(uint8_t*)0x7fff001fee36 = t395;
    *(uint8_t*)0x7fff001fee35 = t396;
    *(uint8_t*)0x7fff001fee34 = t397;
    *(uint8_t*)0x7fff001fee33 = t398;
    *(uint8_t*)0x7fff001fee32 = t399;
    *(uint8_t*)0x7fff001fee31 = t400;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807ac51d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x33cc2adcf221af08;

    // 0x1807ac565: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x1807ac61d: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2999;

    // 0x1807ac643: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3132;

    // 0x1807ac647: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2817;

    // 0x1807ac6a1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4991bbdc63ed3e60;

    // 0x1807ac6c4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x92;
    *(uint8_t*)0x7fff001fedae = 0x60;
    *(uint8_t*)0x7fff001fedad = 0x66;
    *(uint8_t*)0x7fff001fedac = 0x86;
    *(uint8_t*)0x7fff001fedab = 0x2a;
    *(uint8_t*)0x7fff001fedaa = 0xda;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3281;

    // 0x1807ac6ef: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3329;

    // 0x1807ac6ff: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfea4f80c5c6bd17a;

    // 0x1807ac7b2: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3552;

    // 0x1807ac7c6: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3300;

    // 0x1807ac81c: cmp r10, rcx
    *(bytes<0>*)<sym> = t401;

    // 0x1807ac84e: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3740;

    // 0x1807ac87e: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3361;

    // 0x1807ac882: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7571aaae1b4133c6;

    // 0x1807ac94d: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4021;

    // 0x1807ac955: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4050;

    // 0x1807ac95d: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v4063;

    // 0x1807ac98f: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4111;

    // 0x1807ac997: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t402;
    *(uint8_t*)0x7fff001fee0e = t403;
    *(uint8_t*)0x7fff001fee0d = t404;
    *(uint8_t*)0x7fff001fee0c = t405;
    *(uint8_t*)0x7fff001fee0b = t406;
    *(uint8_t*)0x7fff001fee0a = t407;
    *(uint8_t*)0x7fff001fee09 = t408;
    *(uint64_t*)0x7fff001fee08 = v4140;

    // 0x1807ac99f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4153;

    // 0x1807ac9aa: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t409;
    *(uint8_t*)0x7fff001fee1e = t410;
    *(uint8_t*)0x7fff001fee1d = t411;
    *(uint8_t*)0x7fff001fee1c = t412;
    *(uint8_t*)0x7fff001fee1b = t413;
    *(uint8_t*)0x7fff001fee1a = t414;
    *(uint8_t*)0x7fff001fee19 = t415;
    *(uint64_t*)0x7fff001fee18 = v4166;

    // 0x1807ac9ba: mov qword ptr [rbx + rcx], r11
    *(uint64_t*)0x7fff001fedf0 = v4181;

    // 0x1807ac9d4: cmp r12, rax
    *(bytes<0>*)<sym> = t416;

    // 0x1807ac9e7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4237;

    // 0x1807aca6c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4407;

    // 0x1807acb11: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4596;

    // 0x1807acb4e: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001fedf7 = t417;
    *(uint8_t*)0x7fff001fedf6 = t418;
    *(uint8_t*)0x7fff001fedf5 = t419;
    *(uint8_t*)0x7fff001fedf4 = t420;
    *(uint8_t*)0x7fff001fedf3 = t421;
    *(uint8_t*)0x7fff001fedf2 = t422;
    *(uint8_t*)0x7fff001fedf1 = t423;
    *(uint64_t*)0x7fff001fedf0 = v4664;

    // 0x1807acb6b: cmp r11, rcx
    *(bytes<0>*)<sym> = t424;

    // 0x1807acc1f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v4872;

    // 0x1807acc23: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t425;
    *(uint8_t*)0x7fff001fee7e = t426;
    *(uint8_t*)0x7fff001fee7d = t427;
    *(uint8_t*)0x7fff001fee7c = t428;
    *(uint8_t*)0x7fff001fee7b = t429;
    *(uint8_t*)0x7fff001fee7a = t430;
    *(uint8_t*)0x7fff001fee79 = t431;
    *(uint64_t*)0x7fff001fee78 = v4922;

    // 0x1807acc2b: mov eax, esi
    *(bytes<0>*)<sym> = t432;

    // 0x1807acc37: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t433;
    *(uint8_t*)0x7fff001feec6 = t434;
    *(uint8_t*)0x7fff001feec5 = t435;
    *(uint8_t*)0x7fff001feec4 = t436;
    *(uint8_t*)0x7fff001feec3 = t437;
    *(uint8_t*)0x7fff001feec2 = t438;
    *(uint8_t*)0x7fff001feec1 = t439;
    *(uint64_t*)0x7fff001feec0 = v4971;

    // 0x1807acc4c: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t440;
    *(uint8_t*)0x7fff001fef0e = t441;
    *(uint8_t*)0x7fff001fef0d = t442;
    *(uint8_t*)0x7fff001fef0c = t443;
    *(uint8_t*)0x7fff001fef0b = t444;
    *(uint8_t*)0x7fff001fef0a = t445;
    *(uint8_t*)0x7fff001fef09 = t446;
    *(uint64_t*)0x7fff001fef08 = v5004;

    // 0x1807acc65: mov qword ptr [r12 + 0x170], r13
    *(uint64_t*)0x7fff001fefb0 = v5037;

    // 0x1807accd9: mov qword ptr [r12 + 0x198], r10
    *(uint64_t*)0x7fff001fefd8 = v5153;

    // 0x1807acd01: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5204;

    // 0x1803905a6: test rax, rax
    *(bytes<0>*)<sym> = v5334;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x380000000000000000;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t447;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2633;
    *(uint8_t*)0x7fff001feff6 = v2634;
    *(uint8_t*)0x7fff001feff5 = v2635;
    *(uint8_t*)0x7fff001feff4 = v2636;
    *(uint8_t*)0x7fff001feff3 = v2637;
    *(uint8_t*)0x7fff001feff2 = v2638;
    *(uint8_t*)0x7fff001feff1 = v2639;
    *(uint8_t*)0x7fff001feff0 = v2640;
    *(uint8_t*)0x7fff001fefef = v5046;
    *(uint8_t*)0x7fff001fefee = v5047;
    *(uint8_t*)0x7fff001fefed = v5048;
    *(uint8_t*)0x7fff001fefec = v5049;
    *(uint8_t*)0x7fff001fefeb = v5050;
    *(uint8_t*)0x7fff001fefea = v5051;
    *(uint8_t*)0x7fff001fefe9 = v5052;
    *(uint128_t*)0x7fff001fefe8 = v5420;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t448;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2554;
    *(uint8_t*)0x7fff001fefb6 = v2555;
    *(uint8_t*)0x7fff001fefb5 = v2556;
    *(uint8_t*)0x7fff001fefb4 = v2557;
    *(uint8_t*)0x7fff001fefb3 = v2558;
    *(uint8_t*)0x7fff001fefb2 = v2559;
    *(uint8_t*)0x7fff001fefb1 = v2560;
    *(uint8_t*)0x7fff001fefaf = v2535;
    *(uint8_t*)0x7fff001fefae = v2536;
    *(uint8_t*)0x7fff001fefad = v2537;
    *(uint8_t*)0x7fff001fefac = v2538;
    *(uint8_t*)0x7fff001fefab = v2539;
    *(uint8_t*)0x7fff001fefaa = v2540;
    *(uint8_t*)0x7fff001fefa9 = v2541;
    *(uint128_t*)0x7fff001fefa8 = v5541;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t449;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2543;
    *(uint8_t*)0x7fff001fefa6 = v2544;
    *(uint8_t*)0x7fff001fefa5 = v2545;
    *(uint8_t*)0x7fff001fefa4 = v2546;
    *(uint8_t*)0x7fff001fefa3 = v2547;
    *(uint8_t*)0x7fff001fefa2 = v2548;
    *(uint8_t*)0x7fff001fefa1 = v2549;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v5572;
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
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t450;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2475;
    *(uint8_t*)0x7fff001fef76 = v2476;
    *(uint8_t*)0x7fff001fef75 = v2477;
    *(uint8_t*)0x7fff001fef74 = v2478;
    *(uint8_t*)0x7fff001fef73 = v2479;
    *(uint8_t*)0x7fff001fef72 = v2480;
    *(uint8_t*)0x7fff001fef71 = v2481;
    *(uint8_t*)0x7fff001fef70 = v2482;
    *(uint8_t*)0x7fff001fef6f = v2464;
    *(uint8_t*)0x7fff001fef6e = v2465;
    *(uint8_t*)0x7fff001fef6d = v2466;
    *(uint8_t*)0x7fff001fef6c = v2467;
    *(uint8_t*)0x7fff001fef6b = v2468;
    *(uint8_t*)0x7fff001fef6a = v2469;
    *(uint8_t*)0x7fff001fef69 = v2470;
    *(uint128_t*)0x7fff001fef68 = v5663;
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
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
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

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t451;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v5013;
    *(uint8_t*)0x7fff001fef46 = v5014;
    *(uint8_t*)0x7fff001fef45 = v5015;
    *(uint8_t*)0x7fff001fef44 = v5016;
    *(uint8_t*)0x7fff001fef43 = v5017;
    *(uint8_t*)0x7fff001fef42 = v5018;
    *(uint8_t*)0x7fff001fef41 = v5019;
    *(uint8_t*)0x7fff001fef3f = v2401;
    *(uint8_t*)0x7fff001fef3e = v2402;
    *(uint8_t*)0x7fff001fef3d = v2403;
    *(uint8_t*)0x7fff001fef3c = v2404;
    *(uint8_t*)0x7fff001fef3b = v2405;
    *(uint8_t*)0x7fff001fef3a = v2406;
    *(uint8_t*)0x7fff001fef39 = v2407;
    *(uint128_t*)0x7fff001fef38 = v5754;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t452;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2376;
    *(uint8_t*)0x7fff001fef36 = v2377;
    *(uint8_t*)0x7fff001fef35 = v2378;
    *(uint8_t*)0x7fff001fef34 = v2379;
    *(uint8_t*)0x7fff001fef33 = v2380;
    *(uint8_t*)0x7fff001fef32 = v2381;
    *(uint8_t*)0x7fff001fef31 = v2382;
    *(uint8_t*)0x7fff001fef2f = v2357;
    *(uint8_t*)0x7fff001fef2e = v2358;
    *(uint8_t*)0x7fff001fef2d = v2359;
    *(uint8_t*)0x7fff001fef2c = v2360;
    *(uint8_t*)0x7fff001fef2b = v2361;
    *(uint8_t*)0x7fff001fef2a = v2362;
    *(uint8_t*)0x7fff001fef29 = v2363;
    *(uint128_t*)0x7fff001fef28 = v5785;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t453;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2365;
    *(uint8_t*)0x7fff001fef26 = v2366;
    *(uint8_t*)0x7fff001fef25 = v2367;
    *(uint8_t*)0x7fff001fef24 = v2368;
    *(uint8_t*)0x7fff001fef23 = v2369;
    *(uint8_t*)0x7fff001fef22 = v2370;
    *(uint8_t*)0x7fff001fef21 = v2371;
    *(uint8_t*)0x7fff001fef1f = v2346;
    *(uint8_t*)0x7fff001fef1e = v2347;
    *(uint8_t*)0x7fff001fef1d = v2348;
    *(uint8_t*)0x7fff001fef1c = v2349;
    *(uint8_t*)0x7fff001fef1b = v2350;
    *(uint8_t*)0x7fff001fef1a = v2351;
    *(uint8_t*)0x7fff001fef19 = v2352;
    *(uint128_t*)0x7fff001fef18 = v5816;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t454;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2316;
    *(uint8_t*)0x7fff001fef06 = v2317;
    *(uint8_t*)0x7fff001fef05 = v2318;
    *(uint8_t*)0x7fff001fef04 = v2319;
    *(uint8_t*)0x7fff001fef03 = v2320;
    *(uint8_t*)0x7fff001fef02 = v2321;
    *(uint8_t*)0x7fff001fef01 = v2322;
    *(uint8_t*)0x7fff001feeff = v4980;
    *(uint8_t*)0x7fff001feefe = v4981;
    *(uint8_t*)0x7fff001feefd = v4982;
    *(uint8_t*)0x7fff001feefc = v4983;
    *(uint8_t*)0x7fff001feefb = v4984;
    *(uint8_t*)0x7fff001feefa = v4985;
    *(uint8_t*)0x7fff001feef9 = v4986;
    *(uint128_t*)0x7fff001feef8 = v5877;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t455;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2294;
    *(uint8_t*)0x7fff001feef6 = v2295;
    *(uint8_t*)0x7fff001feef5 = v2296;
    *(uint8_t*)0x7fff001feef4 = v2297;
    *(uint8_t*)0x7fff001feef3 = v2298;
    *(uint8_t*)0x7fff001feef2 = v2299;
    *(uint8_t*)0x7fff001feef1 = v2300;
    *(uint8_t*)0x7fff001feef0 = v2301;
    *(uint8_t*)0x7fff001feeef = v2275;
    *(uint8_t*)0x7fff001feeee = v2276;
    *(uint8_t*)0x7fff001feeed = v2277;
    *(uint8_t*)0x7fff001feeec = v2278;
    *(uint8_t*)0x7fff001feeeb = v2279;
    *(uint8_t*)0x7fff001feeea = v2280;
    *(uint8_t*)0x7fff001feee9 = v2281;
    *(uint128_t*)0x7fff001feee8 = v5908;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;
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
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x7f;
    *(uint8_t*)0x7fff001feeca = 0xff;
    *(uint8_t*)0x7fff001feec9 = 0xb6;
    *(uint128_t*)0x7fff001feec8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t456;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v4944;
    *(uint8_t*)0x7fff001feeb6 = v4945;
    *(uint8_t*)0x7fff001feeb5 = v4946;
    *(uint8_t*)0x7fff001feeb4 = v4947;
    *(uint8_t*)0x7fff001feeb3 = v4948;
    *(uint8_t*)0x7fff001feeb2 = v4949;
    *(uint8_t*)0x7fff001feeb1 = v4950;
    *(uint8_t*)0x7fff001feeaf = v2146;
    *(uint8_t*)0x7fff001feeae = v2147;
    *(uint8_t*)0x7fff001feead = v2148;
    *(uint8_t*)0x7fff001feeac = v2149;
    *(uint8_t*)0x7fff001feeab = v2150;
    *(uint8_t*)0x7fff001feeaa = v2151;
    *(uint8_t*)0x7fff001feea9 = v2152;
    *(uint128_t*)0x7fff001feea8 = v6029;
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
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x2;

    // 0x1803905af: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t457;

    // 0x1803905b4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee7f = v4933;
    *(uint8_t*)0x7fff001fee7e = v4934;
    *(uint8_t*)0x7fff001fee7d = v4935;
    *(uint8_t*)0x7fff001fee7c = v4936;
    *(uint8_t*)0x7fff001fee7b = v4937;
    *(uint8_t*)0x7fff001fee7a = v4938;
    *(uint8_t*)0x7fff001fee79 = v4939;
    *(uint128_t*)0x7fff001fee78 = v6120;

    // 0x180a9bd2a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee78 = v6175;

    // 0x180a9bd3b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff010 = v6196;

    // 0x1807ac4ee: push rbp
    *(uint8_t*)0x7fff001fee67 = t458;
    *(uint8_t*)0x7fff001fee66 = t459;
    *(uint8_t*)0x7fff001fee65 = t460;
    *(uint8_t*)0x7fff001fee64 = t461;
    *(uint8_t*)0x7fff001fee63 = t462;
    *(uint8_t*)0x7fff001fee62 = t463;
    *(uint8_t*)0x7fff001fee61 = t464;
    *(uint64_t*)0x7fff001fee60 = v5330;

    // 0x1807ac51d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8876470b392611dc;

    // 0x1807ac565: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee50 = v6332;

    // 0x1807ac61d: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6464;

    // 0x1807ac643: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee58 = v6597;

    // 0x1807ac647: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6282;

    // 0x1807ac6a1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4991bbdc63ed3e60;

    // 0x1807ac6c4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001feddf = 0x92;
    *(uint8_t*)0x7fff001fedde = 0x60;
    *(uint8_t*)0x7fff001feddd = 0x66;
    *(uint8_t*)0x7fff001feddc = 0x86;
    *(uint8_t*)0x7fff001feddb = 0x2a;
    *(uint8_t*)0x7fff001fedda = 0xda;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6746;

    // 0x1807ac6ef: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6794;

    // 0x1807ac6ff: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x534f143aa370344e;

    // 0x1807ac7b2: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7017;

    // 0x1807ac7c6: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6765;

    // 0x1807ac81c: cmp r10, rcx
    *(bytes<0>*)<sym> = t465;

    // 0x1807ac848: movzx ecx, dl
    *(bytes<0>*)<sym> = t466;
    *(bytes<0>*)<sym> = t467;

    // 0x1807ac84b: and r10d, ecx
    *(bytes<0>*)<sym> = t468;

    // 0x1807ac84e: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedef = t469;
    *(uint8_t*)0x7fff001fedee = t470;
    *(uint8_t*)0x7fff001feded = t471;
    *(uint8_t*)0x7fff001fedec = t472;
    *(uint8_t*)0x7fff001fedeb = t473;
    *(uint8_t*)0x7fff001fedea = t474;
    *(uint8_t*)0x7fff001fede9 = t475;
    *(uint64_t*)0x7fff001fede8 = v7208;

    // 0x1807ac87e: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee37 = 0x7d;
    *(uint8_t*)0x7fff001fee36 = 0xf7;
    *(uint8_t*)0x7fff001fee35 = 0xd8;
    *(uint8_t*)0x7fff001fee34 = 0xb8;
    *(uint8_t*)0x7fff001fee33 = 0x8;
    *(uint8_t*)0x7fff001fee32 = 0x1d;
    *(uint8_t*)0x7fff001fee31 = 0x37;
    *(uint64_t*)0x7fff001fee30 = v6826;

    // 0x1807ac882: cmp r15, rax
    *(bytes<0>*)<sym> = 0xca1bc6dc6245969a;

    // 0x1807ac94d: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fee17 = t476;
    *(uint8_t*)0x7fff001fee16 = t477;
    *(uint8_t*)0x7fff001fee15 = t478;
    *(uint8_t*)0x7fff001fee14 = t479;
    *(uint8_t*)0x7fff001fee13 = t480;
    *(uint8_t*)0x7fff001fee12 = t481;
    *(uint8_t*)0x7fff001fee11 = t482;
    *(uint64_t*)0x7fff001fee10 = v7489;

    // 0x1807ac955: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7518;

    // 0x1807ac95d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v7531;

    // 0x1807ac98f: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v7579;

    // 0x1807ac997: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee3f = t483;
    *(uint8_t*)0x7fff001fee3e = t484;
    *(uint8_t*)0x7fff001fee3d = t485;
    *(uint8_t*)0x7fff001fee3c = t486;
    *(uint8_t*)0x7fff001fee3b = t487;
    *(uint8_t*)0x7fff001fee3a = t488;
    *(uint8_t*)0x7fff001fee39 = t489;
    *(uint64_t*)0x7fff001fee38 = v7608;

    // 0x1807ac99f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x7f;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xb6;
    *(uint64_t*)0x7fff001fee00 = v7621;

    // 0x1807ac9aa: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee4f = t490;
    *(uint8_t*)0x7fff001fee4e = t491;
    *(uint8_t*)0x7fff001fee4d = t492;
    *(uint8_t*)0x7fff001fee4c = t493;
    *(uint8_t*)0x7fff001fee4b = t494;
    *(uint8_t*)0x7fff001fee4a = t495;
    *(uint8_t*)0x7fff001fee49 = t496;
    *(uint64_t*)0x7fff001fee48 = v7634;

    // 0x1807ac9ba: mov qword ptr [rbx + rcx], r11
    *(uint64_t*)0x7fff001fee20 = v7649;

    // 0x1807ac9d4: cmp r12, rax
    *(bytes<0>*)<sym> = t497;

    // 0x1807ac9e7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7705;

    // 0x1807aca6c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7875;

    // 0x1807acb11: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8064;

    // 0x1807acb4e: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001fee27 = t498;
    *(uint8_t*)0x7fff001fee26 = t499;
    *(uint8_t*)0x7fff001fee25 = t500;
    *(uint8_t*)0x7fff001fee24 = t501;
    *(uint8_t*)0x7fff001fee23 = t502;
    *(uint8_t*)0x7fff001fee22 = t503;
    *(uint8_t*)0x7fff001fee21 = t504;
    *(uint64_t*)0x7fff001fee20 = v8132;

    // 0x1807acb6b: cmp r11, rcx
    *(bytes<0>*)<sym> = t505;

    // 0x1807acc1f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t506;
    *(uint8_t*)0x7fff001fee7e = t507;
    *(uint8_t*)0x7fff001fee7d = t508;
    *(uint8_t*)0x7fff001fee7c = t509;
    *(uint8_t*)0x7fff001fee7b = t510;
    *(uint8_t*)0x7fff001fee7a = t511;
    *(uint8_t*)0x7fff001fee79 = t512;
    *(uint64_t*)0x7fff001fee78 = v8340;

    // 0x1807acc23: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001feeb7 = t513;
    *(uint8_t*)0x7fff001feeb6 = t514;
    *(uint8_t*)0x7fff001feeb5 = t515;
    *(uint8_t*)0x7fff001feeb4 = t516;
    *(uint8_t*)0x7fff001feeb3 = t517;
    *(uint8_t*)0x7fff001feeb2 = t518;
    *(uint8_t*)0x7fff001feeb1 = t519;
    *(uint64_t*)0x7fff001feeb0 = v8390;

    // 0x1807acc2b: mov eax, esi
    *(bytes<0>*)<sym> = t520;

    // 0x1807acc37: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feeff = t521;
    *(uint8_t*)0x7fff001feefe = t522;
    *(uint8_t*)0x7fff001feefd = t523;
    *(uint8_t*)0x7fff001feefc = t524;
    *(uint8_t*)0x7fff001feefb = t525;
    *(uint8_t*)0x7fff001feefa = t526;
    *(uint8_t*)0x7fff001feef9 = t527;
    *(uint64_t*)0x7fff001feef8 = v8439;

    // 0x1807acc4c: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef47 = t528;
    *(uint8_t*)0x7fff001fef46 = t529;
    *(uint8_t*)0x7fff001fef45 = t530;
    *(uint8_t*)0x7fff001fef44 = t531;
    *(uint8_t*)0x7fff001fef43 = t532;
    *(uint8_t*)0x7fff001fef42 = t533;
    *(uint8_t*)0x7fff001fef41 = t534;
    *(uint64_t*)0x7fff001fef40 = v8472;

    // 0x1807acc65: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v8505;

    // 0x1807accd9: mov qword ptr [r12 + 0x198], r10
    *(uint8_t*)0x7fff001ff017 = 0xcb;
    *(uint8_t*)0x7fff001ff016 = 0x75;
    *(uint8_t*)0x7fff001ff015 = 0x9b;
    *(uint8_t*)0x7fff001ff014 = 0xce;
    *(uint8_t*)0x7fff001ff013 = 0xb8;
    *(uint8_t*)0x7fff001ff012 = 0xfc;
    *(uint8_t*)0x7fff001ff011 = 0x1f;
    *(uint64_t*)0x7fff001ff010 = v8621;

    // 0x1807acd01: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x1;
    *(uint8_t*)0x7fff001ff01b = 0x80;
    *(uint8_t*)0x7fff001ff01a = 0x3b;
    *(uint8_t*)0x7fff001ff019 = 0xb3;
    *(uint64_t*)0x7fff001ff018 = v8672;

    // 0x1803fdfd9: call 0x180390039
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x80;
    *(uint8_t*)0x7fff001fee72 = 0x3f;
    *(uint8_t*)0x7fff001fee71 = 0xdf;
    *(uint64_t*)0x7fff001fee70 = 0x1803fdfde;
```
