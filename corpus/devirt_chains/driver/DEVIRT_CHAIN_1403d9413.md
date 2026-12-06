# Devirtualized pseudocode — chain driver_1403d9413

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d9413` |
| seed | `0xf5355b507493c9ec` |
| insns_emulated | `3969` |
| expected_insns | `1524` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ced90` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1429 |
| raw mem_writes | 6360 |
| stmts after lifting | 3167 |
| constant-only writes before fold | 1636 |
| constant-only writes after fold  | 1636 |
| byte-stores coalesced | 167 |
| stmts killed by DCE | 982 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ced92
```

## CSE common sub-expressions

```
    t1 = (v2869 - v2844)
    t2 = (v3035 - v3028)
    t3 = (v3045 + v3037)
    t4 = (v3028 + v2844)
    t5 = (v3059 + v3055)
    t6 = (v2871 + v3123)
    t7 = (v3133 + v2844)
    t8 = zext<?>(v3187)
    t9 = zext<?>(v3190)
   t10 = (v3198 >> 0x1b)
   t11 = concat(0x0, ((v3227 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3235)
   t13 = (v3244 << 0x1b)
   t14 = (v3191 | v3246)
   t15 = (v3260 >> 0x36)
   t16 = concat(0x0, ((v3281 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3285)
   t18 = zext<?>(v3293)
   t19 = (v3302 & v3253)
   t20 = (v3323 + v3304)
   t21 = (v3294 << 0x36)
   t22 = (v3331 + v3339)
   t23 = (v3414 - v3354)
   t24 = (v3430 + v3354)
   t25 = zext<?>(v3921)
   t26 = zext<?>(v3924)
   t27 = zext<?>(v3932)
   t28 = zext<?>(v3935)
   t29 = (v3943 >> 0x16)
   t30 = zext<?>(v3952)
   t31 = zext<?>(v3955)
   t32 = zext<?>(v3971)
   t33 = (v3972 << 0x16)
   t34 = (v3936 | v4003)
   t35 = zext<?>(v4017)
   t36 = (v4025 >> 0x2c)
   t37 = zext<?>(v4061)
   t38 = (v4062 << 0x2c)
   t39 = (v4010 & v4077)
   t40 = (v4079 - v3402)
   t41 = (v4086 + v4070)
   t42 = zext<?>(v4158)
   t43 = zext<?>(v4167)
   t44 = zext<?>(v4176)
   t45 = zext<?>(v4184)
   t46 = zext<?>(v4187)
   t47 = concat(extract<63:8>(v4195), (extract<7:0>(v4187) & extract<7:0>(v4176)))
   t48 = zext<?>(v4204)
   t49 = (v4209 ^ v4207)
   t50 = (v4213 * v4207)
   t51 = (v4224 >> 0x3c)
   t52 = (v4233 >> 0x20)
   t53 = (v4235 >> (zext<64>(extract<7:0>(v4226)) & 0x3f))
   t54 = concat(extract<63:8>(v4195), ((extract<7:0>(v4187) & extract<7:0>(v4176)) ^ extract<7:0>(v4176)))
   t55 = (v4242 ^ v4220)
   t56 = (v4256 * v4207)
   t57 = (v4269 ^ v4267)
   t58 = (v4273 * v4267)
   t59 = (v4284 >> 0x3c)
   t60 = (v4293 >> 0x20)
   t61 = (v4295 >> (zext<64>(extract<7:0>(v4286)) & 0x3f))
   t62 = (v4302 ^ v4280)
   t63 = (v4309 * v4267)
   t64 = (v4316 ^ v4263)
   t65 = (v4327 ^ v4320)
   t66 = (v4211 ^ v4336)
   t67 = (v4349 * v4336)
   t68 = (v4360 >> 0x3c)
   t69 = (v4369 >> 0x20)
   t70 = (v4371 >> (zext<64>(extract<7:0>(v4362)) & 0x3f))
   t71 = (v4378 ^ v4356)
   t72 = (v4385 * v4336)
   t73 = (v4392 ^ v4263)
   t74 = (v4405 ^ v4403)
   t75 = (v4407 * v4403)
   t76 = (v4418 >> 0x3c)
   t77 = (v4427 >> 0x20)
   t78 = (v4429 >> (zext<64>(extract<7:0>(v4420)) & 0x3f))
   t79 = (v4443 ^ v4396)
   t80 = (v4445 | v4329)
   t81 = (v4436 ^ v4414)
   t82 = (v4459 * v4403)
   t83 = (v4466 ^ v4263)
   t84 = (v4477 ^ v4470)
   t85 = (v4495 - v4497)
   t86 = (v4499 + v4507)
   t87 = (v4509 - v4488)
   t88 = (v4479 | v4452)
   t89 = concat(extract<63:8>(v4195), ~(((extract<7:0>(v4187) & extract<7:0>(v4176)) ^ extract<7:0>(v4176))))
   t90 = concat(extract<63:8>(v4519), ((v4524 == 0) ? 0x1 : 0x0))
   t91 = concat(extract<63:8>(v4519), (((v4524 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4187) & extract<7:0>(v4176)) ^ extract<7:0>(v4176)))))
   t92 = concat(extract<63:8>(v4188), (extract<7:0>(v4187) & (((v4524 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4187) & extract<7:0>(v4176)) ^ extract<7:0>(v4176))))))
   t93 = concat(extract<63:8>(v4188), ((extract<7:0>(v4187) & (((v4524 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4187) & extract<7:0>(v4176)) ^ extract<7:0>(v4176))))) ^ (((v4524 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4187) & extract<7:0>(v4176)) ^ extract<7:0>(v4176))))))
   t94 = zext<?>(v4552)
   t95 = (v4511 * v4553)
   t96 = (v4499 + v4561)
   t97 = (v4563 - v4488)
   t98 = (v4571 - v4555)
   t99 = (v4555 + v4488)
  t100 = (v4601 - v4587)
  t101 = (v4608 - v4595)
  t102 = (v4624 + v4616)
  t103 = (v4587 + v4497)
  t104 = (v4634 + v4595)
  t105 = (v4895 * v4559)
  t106 = (v4917 - v4903)
  t107 = (v4927 - v4507)
  t108 = (v4929 - v4903)
  t109 = (v4903 + v4507)
  t110 = (v4945 + v4953)
  t111 = (v4937 - v4953)
  t112 = (v5009 * v4559)
  t113 = (v4909 - v5028)
  t114 = (v5028 + v4507)
  t115 = (v5089 * v4559)
  t116 = (v5110 - v5097)
  t117 = (v5126 + v5118)
  t118 = (v4507 + v5097)
  t119 = (v5316 - v5136)
  t120 = (v5323 + v5307)
  t121 = (v5348 - v5097)
  t122 = (v5136 + v5144)
  t123 = (v5331 - v5144)
  t124 = (v5356 - v5144)
  t125 = (v5404 + v5396)
  t126 = concat(extract<63:8>(v5388), 0x1)
  t127 = zext<?>(v5732)
  t128 = concat(v4137, v4138, v4139, v4140, v4141, v4142, v5066, v5067)
  t129 = (v5960 + v6009)
  t130 = (v7013 ^ v7009)
  t131 = (v7015 * v7009)
  t132 = (v7026 >> 0x3c)
  t133 = (v7035 >> 0x20)
  t134 = (v7037 >> (zext<64>(extract<7:0>(v7028)) & 0x3f))
  t135 = (v7044 ^ v7022)
  t136 = (v7051 * v7009)
  t137 = (v7064 ^ v7062)
  t138 = (v7066 * v7062)
  t139 = (v7077 >> 0x3c)
  t140 = (v7086 >> 0x20)
  t141 = (v7088 >> (zext<64>(extract<7:0>(v7079)) & 0x3f))
  t142 = (v7095 ^ v7073)
  t143 = (v7102 * v7062)
  t144 = zext<?>(v7113)
  t145 = (v7136 * v7114)
  t146 = (v7138 + v2792)
  t147 = (v7114 * v7172)
  t148 = (v7178 + v7174)
  t149 = (v7142 + v7188)
  t150 = (v7109 ^ v7058)
  t151 = (v7225 ^ v7223)
  t152 = (v7227 * v7223)
  t153 = (v7238 >> 0x3c)
  t154 = (v7247 >> 0x20)
  t155 = (v7249 >> (zext<64>(extract<7:0>(v7240)) & 0x3f))
  t156 = (v7256 ^ v7234)
  t157 = (v7263 * v7223)
  t158 = (v7270 ^ v7058)
  t159 = concat(0x2b74d88105faae, ((v7289 == 1) ? 0x1 : 0x0))
  t160 = (v7299 ^ v7297)
  t161 = (v7301 * v7297)
  t162 = (v7312 >> 0x3c)
  t163 = (v7321 >> 0x20)
  t164 = (v7323 >> (zext<64>(extract<7:0>(v7314)) & 0x3f))
  t165 = (v7330 ^ v7308)
  t166 = (v7337 * v7297)
  t167 = (v7344 ^ v7058)
  t168 = concat(0xd48ba77dfa253e, ((v7363 == 1) ? 0x1 : 0x0))
  t169 = (v7443 ^ v7441)
  t170 = (v7445 * v7441)
  t171 = (v7456 >> 0x3c)
  t172 = (v7465 >> 0x20)
  t173 = (v7467 >> (zext<64>(extract<7:0>(v7458)) & 0x3f))
  t174 = (v7474 ^ v7452)
  t175 = (v7481 * v7441)
  t176 = (v7488 ^ v7058)
  t177 = (v7174 - v7188)
  t178 = concat(0x2b74d88105faae, (((v7289 == 1) ? 0x1 : 0x0) & ((v7217 == 1) ? 0x1 : 0x0)))
  t179 = concat(0x2b74d88105faae, ((((v7289 == 1) ? 0x1 : 0x0) & ((v7217 == 1) ? 0x1 : 0x0)) & ((v7363 == 1) ? 0x1 : 0x0)))
  t180 = zext<?>(v7533)
  t181 = zext<?>(v7536)
  t182 = (v7555 + v7492)
  t183 = (v7557 + v7510)
  t184 = (v7565 * v7537)
  t185 = (v7579 ^ v7577)
  t186 = (v7581 * v7577)
  t187 = (v7592 >> 0x3c)
  t188 = (v7601 >> 0x20)
  t189 = (v7603 >> (zext<64>(extract<7:0>(v7594)) & 0x3f))
  t190 = (v7200 + v7573)
  t191 = (v7510 - v7573)
  t192 = (v7610 ^ v7588)
  t193 = (v7644 * v7577)
  t194 = (v7657 ^ v7655)
  t195 = (v7659 * v7655)
  t196 = (v7670 >> 0x3c)
  t197 = (v7679 >> 0x20)
  t198 = (v7681 >> (zext<64>(extract<7:0>(v7672)) & 0x3f))
  t199 = (v7688 ^ v7666)
  t200 = (v7695 * v7655)
  t201 = (v7719 + v7636)
  t202 = (v7651 ^ v7702)
  t203 = (v7742 ^ v7735)
  t204 = concat(0xd48ba77dfa253e, ((v7749 == 1) ? 0x1 : 0x0))
  t205 = (v7770 ^ v7768)
  t206 = (v7774 * v7768)
  t207 = (v7785 >> 0x3c)
  t208 = (v7794 >> 0x20)
  t209 = (v7796 >> (zext<64>(extract<7:0>(v7787)) & 0x3f))
  t210 = (v7803 ^ v7781)
  t211 = (v7810 * v7768)
  t212 = (v7817 ^ v7702)
  t213 = (v7828 ^ v7821)
  t214 = concat(0x0, ((v7842 == 1) ? 0x1 : 0x0))
  t215 = (v7872 ^ v7870)
  t216 = (v7885 * v7870)
  t217 = (v7896 >> 0x3c)
  t218 = (v7905 >> 0x20)
  t219 = (v7907 >> (zext<64>(extract<7:0>(v7898)) & 0x3f))
  t220 = (v7914 ^ v7892)
  t221 = (v7921 * v7870)
  t222 = concat(0xd48ba77dfa253e, (((v7749 == 1) ? 0x1 : 0x0) & ((v7842 == 1) ? 0x1 : 0x0)))
  t223 = (v7928 ^ v7702)
  t224 = (v7953 ^ v7946)
  t225 = concat(0x0, ((v7967 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v7982)
  t227 = (v7994 ^ v7992)
  t228 = (v7996 * v7992)
  t229 = (v8007 >> 0x3c)
  t230 = (v8016 >> 0x20)
  t231 = (v8018 >> (zext<64>(extract<7:0>(v8009)) & 0x3f))
  t232 = (v8025 ^ v8003)
  t233 = (v8032 * v7992)
  t234 = (v8039 ^ v7702)
  t235 = (v7636 + v8043)
  t236 = (v8071 + v8063)
  t237 = (v8169 + v8119)
  t238 = (v7636 + v8554)
  t239 = (v8585 + v8602)
  t240 = (v8635 * v8637)
  t241 = (v8643 * v8637)
  t242 = (v8649 * v8637)
  t243 = (v8655 + v8645)
  t244 = (v8657 * v8665)
  t245 = (v8671 | v7154)
  t246 = (v8680 - v8667)
  t247 = (v8682 + v2982)
  t248 = (v8690 * v8673)
  t249 = (v8704 * v2995)
  t250 = (v8667 + v8698)
  t251 = (v8645 - v8715)
  t252 = (v8717 + v8711)
  t253 = (v8667 + v8639)
  t254 = (v8733 + v8698)
  t255 = (v8651 - v8715)
  t256 = -(v8813)
  t257 = concat(extract<63:8>(v8867), ~(v4551))
  t258 = zext<?>(v8872)
  t259 = zext<?>(v8875)
  t260 = (v8901 | v8876)
  t261 = (v8951 - v8953)
  t262 = (v8963 * v8955)
  t263 = (v8970 + v8953)
  t264 = (v8982 | v7837)
  t265 = (v8995 - v8997)
  t266 = (v8984 | v7744)
  t267 = concat(extract<63:8>(v9060), ((v9039 == 0) ? 0x1 : 0x0))
  t268 = concat(extract<63:8>(v9060), (((v9039 == 0) ? 0x1 : 0x0) | 0x1))
  t269 = concat(extract<63:8>(v9060), ((((v9039 == 0) ? 0x1 : 0x0) | 0x1) & 0xf7))
  t270 = zext<?>(v9101)
  t271 = (v9122 * v9104)
  t272 = (v9124 + v8997)
  t273 = (v9147 - v9149)
  t274 = (v9151 * v9104)
  t275 = (v9159 + v9149)
  t276 = (v9182 - v9184)
  t277 = (v9186 * v9104)
  t278 = (v9194 + v9184)
  t279 = (v9227 | v8673)
  t280 = (v9229 * v9221)
  t281 = (v9253 * v9251)
  t282 = (v9255 + v9223)
  t283 = (v9247 * v9217)
  t284 = (v9273 + v9267)
  t285 = (v9309 + v9293)
  t286 = concat(0x0, ((v7217 == 1) ? 0x1 : 0x0))
  t287 = concat(0x0, (((v7217 == 1) ? 0x1 : 0x0) & ((v7363 == 1) ? 0x1 : 0x0)))
  t288 = concat(0x0, ((((v7217 == 1) ? 0x1 : 0x0) & ((v7363 == 1) ? 0x1 : 0x0)) & ((v7289 == 1) ? 0x1 : 0x0)))
  t289 = zext<?>(v9461)
  t290 = zext<?>(v9466)
  t291 = zext<?>(v9481)
  t292 = (v9482 | v8876)
  t293 = (v9505 * v9397)
  t294 = extract<127:64>((zext<?>(v9505) * 0xf03ab3834210f16a))
  t295 = (v9503 * v9405)
  t296 = (v9508 | v9514)
  t297 = zext<?>(v9525)
  t298 = concat(extract<63:8>(v9526), (((v7967 == 1) ? 0x1 : 0x0) & ((v7749 == 1) ? 0x1 : 0x0)))
  t299 = concat(extract<63:8>(v9526), 0x0)
  t300 = (v9355 - v9512)
  t301 = (v9579 - (v9518 + zext<?>(v9573)))
  t302 = extract<63:0>(v5732)
  t303 = (v9571 + v9589)
  t304 = zext<?>(v9599)
  t305 = extract<63:0>(v9599)
  t306 = ((v9581 + v9602) + zext<?>(v9593))
  t307 = (v9591 + v9623)
  t308 = ((v9604 + v9633) + zext<?>(v9627))
  t309 = (v9397 - v9512)
  t310 = (v9405 - (v9518 + zext<?>(v9711)))
  t311 = (v9717 - zext<?>(v9727))
  t312 = (v9749 + v9512)
  t313 = (v9518 + zext<?>(v9753))
  t314 = (v9759 + zext<?>(v9782))
  t315 = (v9788 + zext<?>(v9811))
  t316 = zext<?>(v9860)
  t317 = (v9928 - v9930)
  t318 = (v9932 * v9104)
  t319 = (v9940 + v9930)
  t320 = (v9963 + v9858)
  t321 = (v9965 * v9229)
  t322 = (v9971 - v9967)
  t323 = (v9985 + v9967)
  t324 = (v9995 - v9987)
  t325 = (v10017 + v10015)
  t326 = (v10027 * v9858)
  t327 = (v10029 + v9963)
  t328 = (v10033 - v9967)
  t329 = (v10085 + v10077)
  t330 = (v10120 - v10118)
  t331 = (v10118 * v10136)
  t332 = (v10175 - v10173)
  t333 = (v10187 * v10177)
  t334 = (v10195 - v10173)
  t335 = (v10202 - v10189)
  t336 = (v10218 + v10210)
  t337 = (v10220 * v8673)
  t338 = (v10228 + v10189)
  t339 = (v10240 + v7492)
  t340 = (v10242 * v10250)
  t341 = (v10256 + v10252)
  t342 = (v10260 - v10258)
  t343 = (v10270 + v10262)
  t344 = (v10284 * v10185)
  t345 = (v10185 * v10307)
  t346 = (v10313 + v10309)
  t347 = (v10309 - v10323)
  t348 = (v10335 + v10327)
  t349 = (v10337 * v10250)
  t350 = (v10173 + v10232)
  t351 = (v10177 - v10232)
  t352 = -(v10232)
  t353 = (v10327 - v10345)
  t354 = (v10385 + v10377)
  t355 = (v8554 - v10252)
  t356 = (v10484 + v10492)
  t357 = (v10510 + v10502)
  t358 = (v10573 + v8043)
  t359 = (v10638 + v10630)
  t360 = (v10664 + v10589)
  t361 = (v10666 + v10323)
  t362 = (v10674 + v10345)
  t363 = (v10706 + v8616)
  t364 = (v10599 + v10714)
  t365 = (v10722 + 0x32e38)
  t366 = zext<?>(v10792)
  t367 = (v10893 * v10891)
  t368 = (v10899 >> 0x20)
  t369 = (v10908 >> 0x3c)
  t370 = (v10901 >> (zext<64>(extract<7:0>(v10910)) & 0x3f))
  t371 = (v10917 ^ v10895)
  t372 = (v10924 * v10891)
  t373 = (v10931 ^ v10889)
  t374 = (v10942 * v10935)
  t375 = (v10948 ^ v10889)
  t376 = (v10950 ^ v10944)
  t377 = (v10964 * v10935)
  t378 = (v10970 ^ v10966)
  t379 = (v10979 * v10935)
  t380 = (v10985 - v10981)
  t381 = extract<63:56>(v2048)
  t382 = extract<55:48>(v2048)
  t383 = extract<47:40>(v2048)
  t384 = extract<39:32>(v2048)
  t385 = extract<31:24>(v2048)
  t386 = extract<23:16>(v2048)
  t387 = extract<15:8>(v2048)
  t388 = extract<63:56>(v2050)
  t389 = extract<55:48>(v2050)
  t390 = extract<47:40>(v2050)
  t391 = extract<39:32>(v2050)
  t392 = extract<31:24>(v2050)
  t393 = extract<23:16>(v2050)
  t394 = extract<15:8>(v2050)
  t395 = extract<63:56>(v2054)
  t396 = extract<55:48>(v2054)
  t397 = extract<47:40>(v2054)
  t398 = extract<39:32>(v2054)
  t399 = extract<31:24>(v2054)
  t400 = extract<23:16>(v2054)
  t401 = extract<15:8>(v2054)
  t402 = extract<63:56>(v2058)
  t403 = extract<55:48>(v2058)
  t404 = extract<47:40>(v2058)
  t405 = extract<39:32>(v2058)
  t406 = extract<31:24>(v2058)
  t407 = extract<23:16>(v2058)
  t408 = extract<15:8>(v2058)
  t409 = extract<63:56>(v2056)
  t410 = extract<55:48>(v2056)
  t411 = extract<47:40>(v2056)
  t412 = extract<39:32>(v2056)
  t413 = extract<31:24>(v2056)
  t414 = extract<23:16>(v2056)
  t415 = extract<15:8>(v2056)
  t416 = extract<63:56>(v2051)
  t417 = extract<55:48>(v2051)
  t418 = extract<47:40>(v2051)
  t419 = extract<39:32>(v2051)
  t420 = extract<31:24>(v2051)
  t421 = extract<23:16>(v2051)
  t422 = extract<15:8>(v2051)
  t423 = extract<63:56>(v2053)
  t424 = extract<55:48>(v2053)
  t425 = extract<47:40>(v2053)
  t426 = extract<39:32>(v2053)
  t427 = extract<31:24>(v2053)
  t428 = extract<23:16>(v2053)
  t429 = extract<15:8>(v2053)
  t430 = extract<63:56>(v2055)
  t431 = extract<55:48>(v2055)
  t432 = extract<47:40>(v2055)
  t433 = extract<39:32>(v2055)
  t434 = extract<31:24>(v2055)
  t435 = extract<23:16>(v2055)
  t436 = extract<15:8>(v2055)
  t437 = extract<63:56>(v2057)
  t438 = extract<55:48>(v2057)
  t439 = extract<47:40>(v2057)
  t440 = extract<39:32>(v2057)
  t441 = extract<31:24>(v2057)
  t442 = extract<23:16>(v2057)
  t443 = extract<15:8>(v2057)
  t444 = extract<63:56>(v2403)
  t445 = extract<55:48>(v2403)
  t446 = extract<47:40>(v2403)
  t447 = extract<39:32>(v2403)
  t448 = extract<31:24>(v2403)
  t449 = extract<23:16>(v2403)
  t450 = extract<15:8>(v2403)
  t451 = extract<63:56>(v2059)
  t452 = extract<55:48>(v2059)
  t453 = extract<47:40>(v2059)
  t454 = extract<39:32>(v2059)
  t455 = extract<31:24>(v2059)
  t456 = extract<23:16>(v2059)
  t457 = extract<15:8>(v2059)
  t458 = extract<63:56>(v2049)
  t459 = extract<55:48>(v2049)
  t460 = extract<47:40>(v2049)
  t461 = extract<39:32>(v2049)
  t462 = extract<31:24>(v2049)
  t463 = extract<23:16>(v2049)
  t464 = extract<15:8>(v2049)
  t465 = extract<63:56>(v2805)
  t466 = extract<55:48>(v2805)
  t467 = extract<47:40>(v2805)
  t468 = extract<39:32>(v2805)
  t469 = extract<31:24>(v2805)
  t470 = extract<23:16>(v2805)
  t471 = extract<15:8>(v2805)
  t472 = extract<63:56>(v2818)
  t473 = extract<55:48>(v2818)
  t474 = extract<47:40>(v2818)
  t475 = extract<39:32>(v2818)
  t476 = extract<31:24>(v2818)
  t477 = extract<23:16>(v2818)
  t478 = extract<15:8>(v2818)
  t479 = extract<63:56>(v2956)
  t480 = extract<55:48>(v2956)
  t481 = extract<47:40>(v2956)
  t482 = extract<39:32>(v2956)
  t483 = extract<31:24>(v2956)
  t484 = extract<23:16>(v2956)
  t485 = extract<15:8>(v2956)
  t486 = extract<63:56>(v2969)
  t487 = extract<55:48>(v2969)
  t488 = extract<47:40>(v2969)
  t489 = extract<39:32>(v2969)
  t490 = extract<31:24>(v2969)
  t491 = extract<23:16>(v2969)
  t492 = extract<15:8>(v2969)
  t493 = extract<63:56>(v2982)
  t494 = extract<55:48>(v2982)
  t495 = extract<47:40>(v2982)
  t496 = extract<39:32>(v2982)
  t497 = extract<31:24>(v2982)
  t498 = extract<23:16>(v2982)
  t499 = extract<15:8>(v2982)
  t500 = extract<63:56>(v2995)
  t501 = extract<55:48>(v2995)
  t502 = extract<47:40>(v2995)
  t503 = extract<39:32>(v2995)
  t504 = extract<31:24>(v2995)
  t505 = extract<23:16>(v2995)
  t506 = extract<15:8>(v2995)
  t507 = extract<63:56>(v3008)
  t508 = extract<55:48>(v3008)
  t509 = extract<47:40>(v3008)
  t510 = extract<39:32>(v3008)
  t511 = extract<31:24>(v3008)
  t512 = extract<23:16>(v3008)
  t513 = extract<15:8>(v3008)
  t514 = extract<63:56>(v2844)
  t515 = extract<55:48>(v2844)
  t516 = extract<47:40>(v2844)
  t517 = extract<39:32>(v2844)
  t518 = extract<31:24>(v2844)
  t519 = extract<23:16>(v2844)
  t520 = extract<15:8>(v2844)
  t521 = extract<31:0>((0x18 + v2846))
  t522 = (v3187 & 0x7ffffff)
  t523 = extract<63:56>(v2846)
  t524 = extract<55:48>(v2846)
  t525 = extract<47:40>(v2846)
  t526 = extract<39:32>(v2846)
  t527 = extract<31:24>(v2846)
  t528 = extract<23:16>(v2846)
  t529 = extract<15:8>(v2846)
  t530 = (v3190 - 0x18)
  t531 = (extract<31:0>(v3211) + extract<31:0>(v3233))
  t532 = (v3235 & 0x7ffffff)
  t533 = (extract<31:0>(v3283) & extract<31:0>(v3233))
  t534 = (v3285 + extract<31:0>(v3262))
  t535 = extract<31:0>(v3919)
  t536 = (v3921 & 0x3fffff)
  t537 = extract<31:0>((0x10 + v3919))
  t538 = (v3932 & 0x3fffff)
  t539 = extract<31:0>(v3945)
  t540 = (v3952 & 0x3fffff)
  t541 = (v3935 - v3924)
  t542 = (extract<31:0>(v3945) + zext<?>(v3965))
  t543 = (v3971 & 0x3fffff)
  t544 = (v4017 - v3955)
  t545 = (extract<31:0>(v4027) + zext<?>(v4036))
  t546 = (0xbd7a2318 - extract<31:0>(v4156))
  t547 = (v4158 + 0x8c94d2b3)
  t548 = (v4167 >> 0x1f)
  t549 = extract<31:0>(v4156)
  t550 = (v4184 >> 0x1f)
  t551 = extract<63:56>(v4211)
  t552 = extract<55:48>(v4211)
  t553 = extract<47:40>(v4211)
  t554 = extract<39:32>(v4211)
  t555 = extract<31:24>(v4156)
  t556 = extract<23:16>(v4156)
  t557 = extract<15:8>(v4156)
  t558 = ((extract<7:0>(v4187) & (((v4524 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4187) & extract<7:0>(v4176)) ^ extract<7:0>(v4176))))) ^ (((v4524 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4187) & extract<7:0>(v4176)) ^ extract<7:0>(v4176)))))
  t559 = zext<?>(v4551)
  t560 = extract<63:56>(v4559)
  t561 = extract<55:48>(v4559)
  t562 = extract<47:40>(v4559)
  t563 = extract<39:32>(v4559)
  t564 = extract<31:24>(v4552)
  t565 = extract<23:16>(v4552)
  t566 = extract<15:8>(v4552)
  t567 = extract<15:8>(v5063)
  t568 = extract<15:0>(v5063)
  t569 = concat(v4043, v4044, v4045, v4046, v4047, v4048, v4049, v4050, v4137, v4138, v4139, v4140, v4141, v4142, v5066, v5067)
  t570 = extract<63:56>(v6028)
  t571 = extract<55:48>(v6028)
  t572 = extract<47:40>(v6028)
  t573 = extract<39:32>(v6028)
  t574 = extract<31:24>(v6028)
  t575 = extract<23:16>(v6028)
  t576 = extract<15:8>(v6028)
  t577 = (0x1 & concat(v5022, v5023, v5024, v5025))
  t578 = extract<63:56>(v7114)
  t579 = extract<55:48>(v7114)
  t580 = extract<47:40>(v7114)
  t581 = extract<39:32>(v7114)
  t582 = extract<31:24>(v7113)
  t583 = extract<23:16>(v7113)
  t584 = extract<15:8>(v7113)
  t585 = (v7202 - v7209)
  t586 = ((v7217 == 1) ? 0x1 : 0x0)
  t587 = (v7274 - v7281)
  t588 = ((v7289 == 1) ? 0x1 : 0x0)
  t589 = (v7348 - v7355)
  t590 = extract<63:56>(v7492)
  t591 = extract<55:48>(v7492)
  t592 = extract<47:40>(v7492)
  t593 = extract<39:32>(v7492)
  t594 = extract<31:24>(v7492)
  t595 = extract<23:16>(v7492)
  t596 = extract<15:8>(v7492)
  t597 = ((((v7289 == 1) ? 0x1 : 0x0) & ((v7217 == 1) ? 0x1 : 0x0)) & ((v7363 == 1) ? 0x1 : 0x0))
  t598 = zext<?>(v7532)
  t599 = (v7533 & 0x1)
  t600 = extract<63:56>(v7537)
  t601 = extract<55:48>(v7537)
  t602 = extract<47:40>(v7537)
  t603 = extract<39:32>(v7537)
  t604 = extract<31:24>(v7536)
  t605 = extract<23:16>(v7536)
  t606 = extract<15:8>(v7536)
  t607 = extract<63:56>(v7617)
  t608 = extract<55:48>(v7617)
  t609 = extract<47:40>(v7617)
  t610 = extract<39:32>(v7617)
  t611 = extract<31:24>(v7617)
  t612 = extract<23:16>(v7617)
  t613 = extract<15:8>(v7617)
  t614 = extract<63:56>(v7744)
  t615 = extract<55:48>(v7744)
  t616 = extract<47:40>(v7744)
  t617 = extract<39:32>(v7744)
  t618 = extract<31:24>(v7744)
  t619 = extract<23:16>(v7744)
  t620 = extract<15:8>(v7744)
  t621 = ((v7749 == 1) ? 0x1 : 0x0)
  t622 = extract<63:56>(v7837)
  t623 = extract<55:48>(v7837)
  t624 = extract<47:40>(v7837)
  t625 = extract<39:32>(v7837)
  t626 = extract<31:24>(v7837)
  t627 = extract<23:16>(v7837)
  t628 = extract<15:8>(v7837)
  t629 = extract<63:56>(v7962)
  t630 = extract<55:48>(v7962)
  t631 = extract<47:40>(v7962)
  t632 = extract<39:32>(v7962)
  t633 = extract<31:24>(v7962)
  t634 = extract<23:16>(v7962)
  t635 = extract<15:8>(v7962)
  t636 = extract<31:0>(v7980)
  t637 = ((v7967 == 1) ? 0x1 : 0x0)
  t638 = extract<63:56>(v8043)
  t639 = extract<55:48>(v8043)
  t640 = extract<47:40>(v8043)
  t641 = extract<39:32>(v8043)
  t642 = extract<31:24>(v8043)
  t643 = extract<23:16>(v8043)
  t644 = extract<15:8>(v8043)
  t645 = extract<63:56>(v8271)
  t646 = extract<55:48>(v8271)
  t647 = extract<47:40>(v8271)
  t648 = extract<39:32>(v8271)
  t649 = extract<31:24>(v8271)
  t650 = extract<23:16>(v8271)
  t651 = extract<15:8>(v8271)
  t652 = extract<63:56>(v8616)
  t653 = extract<55:48>(v8616)
  t654 = extract<47:40>(v8616)
  t655 = extract<39:32>(v8616)
  t656 = extract<31:24>(v8616)
  t657 = extract<23:16>(v8616)
  t658 = extract<15:8>(v8616)
  t659 = ~(v4551)
  t660 = zext<?>(v8871)
  t661 = (v8872 & 0x1)
  t662 = extract<63:56>(v8876)
  t663 = extract<55:48>(v8876)
  t664 = extract<47:40>(v8876)
  t665 = extract<39:32>(v8876)
  t666 = extract<31:24>(v8875)
  t667 = extract<23:16>(v8875)
  t668 = extract<15:8>(v8875)
  t669 = extract<63:56>(v8673)
  t670 = extract<55:48>(v8673)
  t671 = extract<47:40>(v8673)
  t672 = extract<39:32>(v8673)
  t673 = extract<31:24>(v8673)
  t674 = extract<23:16>(v8673)
  t675 = extract<15:8>(v8673)
  t676 = extract<63:56>(v9060)
  t677 = extract<55:48>(v9060)
  t678 = extract<47:40>(v9060)
  t679 = extract<39:32>(v9060)
  t680 = extract<31:24>(v9060)
  t681 = extract<23:16>(v9060)
  t682 = extract<15:8>(v9060)
  t683 = extract<63:56>(v8841)
  t684 = extract<55:48>(v8841)
  t685 = extract<47:40>(v8841)
  t686 = extract<39:32>(v8841)
  t687 = extract<31:24>(v8841)
  t688 = extract<23:16>(v8841)
  t689 = extract<15:8>(v8841)
  t690 = ((((v9039 == 0) ? 0x1 : 0x0) | 0x1) & 0xf7)
  t691 = zext<?>(v9100)
  t692 = extract<63:56>(v9104)
  t693 = extract<55:48>(v9104)
  t694 = extract<47:40>(v9104)
  t695 = extract<39:32>(v9104)
  t696 = extract<31:24>(v9101)
  t697 = extract<23:16>(v9101)
  t698 = extract<15:8>(v9101)
  t699 = extract<63:56>(v9128)
  t700 = extract<55:48>(v9128)
  t701 = extract<47:40>(v9128)
  t702 = extract<39:32>(v9128)
  t703 = extract<31:24>(v9128)
  t704 = extract<23:16>(v9128)
  t705 = extract<15:8>(v9128)
  t706 = extract<63:56>(v9163)
  t707 = extract<55:48>(v9163)
  t708 = extract<47:40>(v9163)
  t709 = extract<39:32>(v9163)
  t710 = extract<31:24>(v9163)
  t711 = extract<23:16>(v9163)
  t712 = extract<15:8>(v9163)
  t713 = extract<63:56>(v9198)
  t714 = extract<55:48>(v9198)
  t715 = extract<47:40>(v9198)
  t716 = extract<39:32>(v9198)
  t717 = extract<31:24>(v9198)
  t718 = extract<23:16>(v9198)
  t719 = extract<15:8>(v9198)
  t720 = extract<63:56>(v9229)
  t721 = extract<55:48>(v9229)
  t722 = extract<47:40>(v9229)
  t723 = extract<39:32>(v9229)
  t724 = extract<31:24>(v9229)
  t725 = extract<23:16>(v9229)
  t726 = extract<15:8>(v9229)
  t727 = ((((v7217 == 1) ? 0x1 : 0x0) & ((v7363 == 1) ? 0x1 : 0x0)) & ((v7289 == 1) ? 0x1 : 0x0))
  t728 = zext<?>(v9460)
  t729 = (v9461 & 0x1)
  t730 = (0x1 | v9466)
  t731 = concat(extract<31:0>((v5732 >> 0x60)), extract<31:0>((v5732 >> 0x40)), extract<31:0>((v5732 >> 0x60)), extract<31:0>((v5732 >> 0x40)))
  t732 = extract<63:56>(v8974)
  t733 = extract<55:48>(v8974)
  t734 = extract<47:40>(v8974)
  t735 = extract<39:32>(v8974)
  t736 = extract<31:24>(v8974)
  t737 = extract<23:16>(v8974)
  t738 = extract<15:8>(v8974)
  t739 = extract<63:56>(v9643)
  t740 = extract<55:48>(v9643)
  t741 = extract<47:40>(v9643)
  t742 = extract<39:32>(v9643)
  t743 = extract<31:24>(v9643)
  t744 = extract<23:16>(v9643)
  t745 = extract<15:8>(v9643)
  t746 = extract<63:56>(v9767)
  t747 = extract<55:48>(v9767)
  t748 = extract<47:40>(v9767)
  t749 = extract<39:32>(v9767)
  t750 = extract<31:24>(v9767)
  t751 = extract<23:16>(v9767)
  t752 = extract<15:8>(v9767)
  t753 = extract<63:56>(v9796)
  t754 = extract<55:48>(v9796)
  t755 = extract<47:40>(v9796)
  t756 = extract<39:32>(v9796)
  t757 = extract<31:24>(v9796)
  t758 = extract<23:16>(v9796)
  t759 = extract<15:8>(v9796)
  t760 = extract<63:56>(v9343)
  t761 = extract<55:48>(v9343)
  t762 = extract<47:40>(v9343)
  t763 = extract<39:32>(v9343)
  t764 = extract<31:24>(v9343)
  t765 = extract<23:16>(v9343)
  t766 = extract<15:8>(v9343)
  t767 = extract<63:56>(v9809)
  t768 = extract<55:48>(v9809)
  t769 = extract<47:40>(v9809)
  t770 = extract<39:32>(v9809)
  t771 = extract<31:24>(v9809)
  t772 = extract<23:16>(v9809)
  t773 = extract<15:8>(v9809)
  t774 = extract<63:56>(v9817)
  t775 = extract<55:48>(v9817)
  t776 = extract<47:40>(v9817)
  t777 = extract<39:32>(v9817)
  t778 = extract<31:24>(v9817)
  t779 = extract<23:16>(v9817)
  t780 = extract<15:8>(v9817)
  t781 = (extract<31:0>(v9858) * 0x185337c9)
  t782 = extract<63:56>(v9944)
  t783 = extract<55:48>(v9944)
  t784 = extract<47:40>(v9944)
  t785 = extract<39:32>(v9944)
  t786 = extract<31:24>(v9944)
  t787 = extract<23:16>(v9944)
  t788 = extract<15:8>(v9944)
  t789 = extract<63:56>(v10099)
  t790 = extract<55:48>(v10099)
  t791 = extract<47:40>(v10099)
  t792 = extract<39:32>(v10099)
  t793 = extract<31:24>(v10099)
  t794 = extract<23:16>(v10099)
  t795 = extract<15:8>(v10099)
  t796 = extract<63:56>(v10154)
  t797 = extract<55:48>(v10154)
  t798 = extract<47:40>(v10154)
  t799 = extract<39:32>(v10154)
  t800 = extract<31:24>(v10154)
  t801 = extract<23:16>(v10154)
  t802 = extract<15:8>(v10154)
  t803 = extract<63:56>(v10292)
  t804 = extract<55:48>(v10292)
  t805 = extract<47:40>(v10292)
  t806 = extract<39:32>(v10292)
  t807 = extract<31:24>(v10292)
  t808 = extract<23:16>(v10292)
  t809 = extract<15:8>(v10292)
  t810 = extract<63:56>(v10457)
  t811 = extract<55:48>(v10457)
  t812 = extract<47:40>(v10457)
  t813 = extract<39:32>(v10457)
  t814 = extract<31:24>(v10457)
  t815 = extract<23:16>(v10457)
  t816 = extract<15:8>(v10457)
  t817 = extract<63:56>(v10524)
  t818 = extract<55:48>(v10524)
  t819 = extract<47:40>(v10524)
  t820 = extract<39:32>(v10524)
  t821 = extract<31:24>(v10524)
  t822 = extract<23:16>(v10524)
  t823 = extract<15:8>(v10524)
  t824 = concat(v9848, v9849, v9850, v9851, v9852, v9853, v9854, v9855, v9837, v9838, v9839, v9840, v9841, v9842, v9843, v9844)
  t825 = extract<63:56>(v10784)
  t826 = extract<55:48>(v10784)
  t827 = extract<47:40>(v10784)
  t828 = extract<39:32>(v10784)
  t829 = extract<31:24>(v10784)
  t830 = extract<23:16>(v10784)
  t831 = extract<15:8>(v10784)
  t832 = extract<63:56>(v10817)
  t833 = extract<55:48>(v10817)
  t834 = extract<47:40>(v10817)
  t835 = extract<39:32>(v10817)
  t836 = extract<31:24>(v10817)
  t837 = extract<23:16>(v10817)
  t838 = extract<15:8>(v10817)
  t839 = extract<63:56>(v10815)
  t840 = extract<55:48>(v10815)
  t841 = extract<47:40>(v10815)
  t842 = extract<39:32>(v10815)
  t843 = extract<31:24>(v10815)
  t844 = extract<23:16>(v10815)
  t845 = extract<15:8>(v10815)
  t846 = extract<7:0>(v10981)
  t847 = (0x2 * extract<7:0>(v10981))
  t848 = (0x3 * extract<7:0>(v10981))
  t849 = (0x4 * extract<7:0>(v10981))
  t850 = (0x5 * extract<7:0>(v10981))
  t851 = (0x6 * extract<7:0>(v10981))
  t852 = (0x7 * extract<7:0>(v10981))
  t853 = (0x8 * extract<7:0>(v10981))
  t854 = (0x9 * extract<7:0>(v10981))
  t855 = (0xa * extract<7:0>(v10981))
  t856 = (0xb * extract<7:0>(v10981))
  t857 = (0xc * extract<7:0>(v10981))
  t858 = (0xd * extract<7:0>(v10981))
  t859 = (0xe * extract<7:0>(v10981))
  t860 = (0xf * extract<7:0>(v10981))
  t861 = (0x10 * extract<7:0>(v10981))
  t862 = (0x11 * extract<7:0>(v10981))
  t863 = (0x12 * extract<7:0>(v10981))
  t864 = (0x13 * extract<7:0>(v10981))
  t865 = (0x14 * extract<7:0>(v10981))
  t866 = (0x15 * extract<7:0>(v10981))
  t867 = (0x16 * extract<7:0>(v10981))
  t868 = (0x17 * extract<7:0>(v10981))
  t869 = (0x18 * extract<7:0>(v10981))
  t870 = (0x19 * extract<7:0>(v10981))
  t871 = (0x1a * extract<7:0>(v10981))
  t872 = (0x1b * extract<7:0>(v10981))
  t873 = (0x1c * extract<7:0>(v10981))
  t874 = (0x1d * extract<7:0>(v10981))
  t875 = (0x1e * extract<7:0>(v10981))
  t876 = (0x1f * extract<7:0>(v10981))
  t877 = (0x20 * extract<7:0>(v10981))
  t878 = (0x21 * extract<7:0>(v10981))
  t879 = (0x22 * extract<7:0>(v10981))
  t880 = (0x23 * extract<7:0>(v10981))
  t881 = (0x24 * extract<7:0>(v10981))
  t882 = (0x25 * extract<7:0>(v10981))
  t883 = (0x26 * extract<7:0>(v10981))
  t884 = (0x27 * extract<7:0>(v10981))
  t885 = (0x28 * extract<7:0>(v10981))
  t886 = (0x29 * extract<7:0>(v10981))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423ac407: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142225dc1: mov rbp, rsp
    rbp = v2770;

    // 0x142225dcb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142225dd6: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142225ddf: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142225df7: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x142225dfc: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x142225e04: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142225e27: sub rsi, r8
    rsi = t1;

    // 0x142225e2a: mov rcx, r13
    rcx = v2867;

    // 0x142225e2d: imul rcx, rsi
    rcx = v2871;

    // 0x142225e40: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x142225e48: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142225e75: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142225e84: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x142225e90: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x142225e9f: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x142225eae: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x142225ebd: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142225ede: mov rdx, rsi
    rdx = v2871;

    // 0x142225ee1: sub rdx, rcx
    rdx = t2;

    // 0x142225eee: add rdi, rdx
    rdi = t3;

    // 0x142225ef1: imul rdi, r13
    rdi = v3047;

    // 0x142225ef5: add rcx, r8
    rcx = t4;

    // 0x142225eff: add rcx, rdi
    rcx = t5;

    // 0x142225f45: add rsi, rcx
    rsi = t6;

    // 0x142225f48: imul rsi, r13
    rsi = v3141;

    // 0x142225f55: lea rdi, [rdx + r8]
    rdi = t7;

    // 0x142225f69: mov rax, r9
    rax = v2846;

    // 0x142225f6c: lea esi, [r9 + 0x18]
    rsi = t8;

    // 0x142225f70: and esi, 0x7ffffff
    rsi = t9;

    // 0x142225f76: mov r8, r9
    r8 = v2846;

    // 0x142225f7d: shr r8, 0x1b
    r8 = t10;

    // 0x142225f86: setb bl
    rbx = t11;

    // 0x142225f89: add r8d, ebx
    r8 = t12;

    // 0x142225f8c: mov r9, r8
    r9 = v3236;

    // 0x142225f8f: shl r9, 0x1b
    r9 = t13;

    // 0x142225f93: or rsi, r9
    rsi = t14;

    // 0x142225f96: mov r9, rax
    r9 = v3185;

    // 0x142225f99: shr r9, 0x36
    r9 = t15;

    // 0x142225fa7: sete r10b
    r10 = t16;

    // 0x142225fab: and r10d, ebx
    r10 = t17;

    // 0x142225fae: add r10d, r9d
    r10 = t18;

    // 0x142225fbb: and r11, rsi
    r11 = t19;

    // 0x142225fcb: mov r9, r8
    r9 = v3313;

    // 0x142225fd1: add r9, r11
    r9 = t20;

    // 0x142225fd4: shl r10, 0x36
    r10 = t21;

    // 0x142225fd8: add r9, r10
    r9 = t22;

    // 0x142225fdb: imul r9, r13
    r9 = v3346;

    // 0x142226012: mov rsi, r11
    rsi = v3402;

    // 0x14222601b: sub r8, r9
    r8 = t23;

    // 0x142226021: add rdi, r9
    rdi = t24;

    // 0x142226028: add rdi, r8
    rdi = v3438;

    // 0x142226068: imul rcx, r13
    rcx = v3515;

    // 0x14222608f: mov rdx, rsi
    rdx = v3406;

    // 0x1422260a2: imul rdi, r13
    rdi = v3578;

    // 0x142226115: mov rdx, rsi
    rdx = v3406;

    // 0x142226128: imul rdi, r13
    rdi = v3727;

    // 0x14222614e: mov rdx, rsi
    rdx = v3406;

    // 0x142226161: imul rdi, r13
    rdi = v3797;

    // 0x142226198: mov r9, rsi
    r9 = v3862;

    // 0x1422261a2: imul rdx, r13
    rdx = v3844;

    // 0x1422261c2: mov r15, qword ptr [rbp - 0x20]
    r15 = v2846;

    // 0x1422261c6: mov edi, r15d
    rdi = t25;

    // 0x1422261c9: and edi, r10d
    rdi = t26;

    // 0x1422261cc: lea esi, [r15 + 0x10]
    rsi = t27;

    // 0x1422261d0: and esi, r10d
    rsi = t28;

    // 0x1422261d3: mov r8, r15
    r8 = v3919;

    // 0x1422261d6: shr r8, 0x16
    r8 = t29;

    // 0x1422261da: mov ebx, r8d
    rbx = t30;

    // 0x1422261dd: and ebx, r10d
    rbx = t31;

    // 0x1422261e2: adc r8d, 0
    r8 = t32;

    // 0x1422261f5: mov ecx, r8d
    rcx = t32;

    // 0x1422261f8: shl r8, 0x16
    r8 = t33;

    // 0x1422261fc: or rsi, r8
    rsi = t34;

    // 0x1422261ff: and ecx, r10d
    rcx = t35;

    // 0x142226202: mov rdi, r15
    rdi = v3919;

    // 0x142226205: shr rdi, 0x2c
    rdi = t36;

    // 0x142226211: adc edi, 0
    rdi = t37;

    // 0x142226214: shl rdi, 0x2c
    rdi = t38;

    // 0x142226222: and rsi, rcx
    rsi = t39;

    // 0x142226225: sub rsi, r11
    rsi = t40;

    // 0x142226228: add rsi, rdi
    rsi = t41;

    // 0x14222625d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2969;

    // 0x142226264: sub edi, ecx
    rdi = t42;

    // 0x142226266: add edi, 0x8c94d2b3
    rdi = t43;

    // 0x14222626c: shr edi, 0x1f
    rdi = t44;

    // 0x14222626f: mov esi, ecx
    rsi = t45;

    // 0x142226271: shr esi, 0x1f
    rsi = t46;

    // 0x142226274: mov ebx, esi
    rbx = t46;

    // 0x142226276: and bl, dil
    rbx = t47;

    // 0x142226279: mov ecx, ecx
    rcx = t48;

    // 0x142226285: mov r9, rcx
    r9 = v4205;

    // 0x142226288: mov r10, rcx
    r10 = v4205;

    // 0x14222628b: xor r9, r8
    r9 = t49;

    // 0x14222628e: imul r9, r8
    r9 = t50;

    // 0x142226292: mov rcx, r9
    rcx = v4220;

    // 0x142226295: shr rcx, 0x3c
    rcx = t51;

    // 0x142226299: mov rdx, r9
    rdx = v4220;

    // 0x14222629c: shr rdx, 0x20
    rdx = t52;

    // 0x1422262a0: shr rdx, cl
    rdx = t53;

    // 0x1422262a3: xor bl, dil
    rbx = t54;

    // 0x1422262a6: xor rdx, r9
    rdx = t55;

    // 0x1422262a9: imul rdx, r8
    rdx = t56;

    // 0x1422262b7: mov r8, r10
    r8 = v4211;

    // 0x1422262ba: mov r11, r10
    r11 = v4211;

    // 0x1422262bd: xor r8, rdi
    r8 = t57;

    // 0x1422262c0: imul r8, rdi
    r8 = t58;

    // 0x1422262c4: mov rcx, r8
    rcx = v4280;

    // 0x1422262c7: shr rcx, 0x3c
    rcx = t59;

    // 0x1422262cb: mov r9, r8
    r9 = v4280;

    // 0x1422262ce: shr r9, 0x20
    r9 = t60;

    // 0x1422262d2: shr r9, cl
    r9 = t61;

    // 0x1422262d5: xor r9, r8
    r9 = t62;

    // 0x1422262d8: imul r9, rdi
    r9 = t63;

    // 0x1422262dc: xor r9, rdx
    r9 = t64;

    // 0x1422262e9: xor rdi, r9
    rdi = t65;

    // 0x1422262fd: xor r10, r9
    r10 = t66;

    // 0x142226300: imul r10, r9
    r10 = t67;

    // 0x142226304: mov rcx, r10
    rcx = v4356;

    // 0x142226307: shr rcx, 0x3c
    rcx = t68;

    // 0x14222630b: mov r8, r10
    r8 = v4356;

    // 0x14222630e: shr r8, 0x20
    r8 = t69;

    // 0x142226312: shr r8, cl
    r8 = t70;

    // 0x142226315: xor r8, r10
    r8 = t71;

    // 0x142226318: imul r8, r9
    r8 = t72;

    // 0x14222631c: xor r8, rdx
    r8 = t73;

    // 0x142226329: mov r10, r11
    r10 = v4271;

    // 0x14222632c: xor r10, r9
    r10 = t74;

    // 0x14222632f: imul r10, r9
    r10 = t75;

    // 0x142226333: mov rcx, r10
    rcx = v4414;

    // 0x142226336: shr rcx, 0x3c
    rcx = t76;

    // 0x14222633a: mov r11, r10
    r11 = v4414;

    // 0x14222633d: shr r11, 0x20
    r11 = t77;

    // 0x142226341: shr r11, cl
    r11 = t78;

    // 0x14222634e: xor r15, r8
    r15 = t79;

    // 0x142226351: or r15, rdi
    r15 = t80;

    // 0x142226354: xor r11, r10
    r11 = t81;

    // 0x142226357: imul r11, r9
    r11 = t82;

    // 0x14222635b: xor r11, rdx
    r11 = t83;

    // 0x142226368: xor r9, r11
    r9 = t84;

    // 0x142226382: mov rax, qword ptr [rbp - 0x18]
    rax = v2956;

    // 0x142226386: sub rdi, rax
    rdi = t85;

    // 0x142226390: lea rcx, [rdi + rdx]
    rcx = t86;

    // 0x142226394: sub rcx, r8
    rcx = t87;

    // 0x142226397: or r9, r15
    r9 = t88;

    // 0x14222639a: not bl
    rbx = t89;

    // 0x14222639c: setne r9b
    r9 = t90;

    // 0x1422263a0: and r9b, bl
    r9 = t91;

    // 0x1422263a3: and sil, r9b
    rsi = t92;

    // 0x1422263a6: xor sil, r9b
    rsi = t93;

    // 0x1422263a9: movzx esi, sil
    rsi = t94;

    // 0x1422263ad: imul rcx, rsi
    rcx = t95;

    // 0x1422263b1: mov r11, rsi
    r11 = v4553;

    // 0x1422263bb: add rdi, rsi
    rdi = t96;

    // 0x1422263be: sub rdi, r8
    rdi = t97;

    // 0x1422263c1: sub rdi, rcx
    rdi = t98;

    // 0x1422263c4: add rcx, r8
    rcx = t99;

    // 0x1422263c7: imul rdi, r13
    rdi = v4579;

    // 0x1422263d8: sub rsi, rcx
    rsi = t100;

    // 0x1422263db: sub rsi, rdi
    rsi = t101;

    // 0x1422263e8: add r8, rsi
    r8 = t102;

    // 0x1422263eb: add rcx, rax
    rcx = t103;

    // 0x1422263ee: add rcx, rdi
    rcx = t104;

    // 0x1422263f1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3904;

    // 0x1422263f9: add rcx, r8
    rcx = v4642;

    // 0x142226466: mov r10, rsi
    r10 = v4650;

    // 0x142226472: mov r8, qword ptr [rbp - 0x100]
    r8 = v2902;

    // 0x142226479: mov rax, r8
    rax = v4864;

    // 0x14222649c: imul rsi, r11
    rsi = t105;

    // 0x1422264aa: mov rdi, rcx
    rdi = v4909;

    // 0x1422264ad: sub rdi, rsi
    rdi = t106;

    // 0x1422264b0: mov r9, qword ptr [rbp - 0x20]
    r9 = v2846;

    // 0x1422264b4: sub r9, rdx
    r9 = t107;

    // 0x1422264b7: sub r9, rsi
    r9 = t108;

    // 0x1422264ba: add rsi, rdx
    rsi = t109;

    // 0x1422264bd: imul rdi, r13
    rdi = v4919;

    // 0x1422264c1: add rsi, rdi
    rsi = t110;

    // 0x1422264c4: sub r9, rdi
    r9 = t111;

    // 0x1422264f7: imul rdi, r11
    rdi = t112;

    // 0x1422264fb: sub rcx, rdi
    rcx = t113;

    // 0x1422264fe: add rdi, rdx
    rdi = t114;

    // 0x142226501: imul rcx, r13
    rcx = v5032;

    // 0x14222650c: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2969;

    // 0x142226534: imul rdi, r11
    rdi = t115;

    // 0x142226548: sub rcx, rdi
    rcx = t116;

    // 0x142226555: add r9, rcx
    r9 = t117;

    // 0x142226558: add rdx, rdi
    rdx = t118;

    // 0x14222655b: imul r9, r13
    r9 = v5128;

    // 0x142226586: mov r8, rbx
    r8 = v5150;

    // 0x142226589: mov r13, rbx
    r13 = v5150;

    // 0x1422265b1: mov r10, r12
    r10 = v5249;

    // 0x1422265bb: mov r10, r13
    r10 = v5185;

    // 0x1422265e7: sub r11, rdx
    r11 = t119;

    // 0x1422265ea: add r11, r13
    r11 = t120;

    // 0x1422265fd: sub rbx, rdi
    rbx = t121;

    // 0x142226600: lea rax, [rdx + r9]
    rax = t122;

    // 0x142226604: sub r11, r9
    r11 = t123;

    // 0x142226607: sub rbx, r9
    rbx = t124;

    // 0x14222660a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3389;

    // 0x142226615: add rax, r11
    rax = v5364;

    // 0x142226618: sub rbx, r11
    rbx = v5374;

    // 0x142226625: add rdx, rbx
    rdx = t125;

    // 0x142226652: imul r9, qword ptr [rbp - 0xb8]
    r9 = v5442;

    // 0x14222666b: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2904;

    // 0x142226692: mov r13, r14
    r13 = v2848;

    // 0x1422266a0: sub r11, r12
    r11 = v5515;

    // 0x1422266b6: add rdi, r12
    rdi = v5553;

    // 0x1422266c6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3904;

    // 0x1422266ce: add r11, rbx
    r11 = v5571;

    // 0x1422266d5: mov r12, qword ptr [rbp - 0x48]
    r12 = v5150;

    // 0x142226725: mov al, byte ptr [rbp - 0x68]
    rax = t126;

    // 0x142226728: or al, cl
    rax = t126;

    // 0x142226731: mov rdx, rcx
    rdx = v5714;

    // 0x14222673a: imul rdx, rdi
    rdx = v5718;

    // 0x14222673e: movdqu xmm0, xmmword ptr [rdx + r9]
    zmm0 = t127;

    // 0x142226749: mov r15, r12
    r15 = v5597;

    // 0x142226760: mov r11, rdx
    r11 = v5765;

    // 0x142226787: mov rdx, rcx
    rdx = v5714;

    // 0x14222678a: mov r11, rcx
    r11 = v5714;

    // 0x142226790: imul rdx, rdi
    rdx = v5839;

    // 0x1422267ad: mov r12, r9
    r12 = v5879;

    // 0x1422267d9: mov rdx, qword ptr [rdx + rax]
    rdx = t128;

    // 0x1422267dd: mov rax, r11
    rax = v5837;

    // 0x1422267e3: imul rax, rdi
    rax = v5964;

    // 0x142226813: add rdx, rax
    rdx = t129;

    // 0x142226834: mov r9, rax
    r9 = v6075;

    // 0x142226854: mov rcx, rsi
    rcx = v5689;

    // 0x142226861: mov rax, r11
    rax = v5837;

    // 0x142226867: imul rax, rdi
    rax = v6160;

    // 0x14222687b: mov rsi, r15
    rsi = v5737;

    // 0x14222688c: mov r9, rax
    r9 = v6213;

    // 0x1422268af: mov rdx, rcx
    rdx = v6131;

    // 0x1422268bc: mov rax, r11
    rax = v5837;

    // 0x1422268c2: imul rax, rdi
    rax = v6298;

    // 0x1422268e6: mov r13, rax
    r13 = v6355;

    // 0x14222690c: mov rax, r11
    rax = v5837;

    // 0x142226912: imul rax, rdi
    rax = v6427;

    // 0x142226933: mov r13, rcx
    r13 = v6478;

    // 0x142226960: mov rsi, r11
    rsi = v5837;

    // 0x142226966: imul rsi, rdi
    rsi = v6552;

    // 0x1422269a1: imul r11, rdi
    r11 = v6669;

    // 0x1422269b6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4666;

    // 0x1422269ba: mov rdi, rdx
    rdi = v6694;

    // 0x1422269c4: mov rcx, rdi
    rcx = v6705;

    // 0x1422269cb: mov r10, rdi
    r10 = v6705;

    // 0x1422269e2: mov r13, rdx
    r13 = v6694;

    // 0x1422269ec: mov rcx, r13
    rcx = v6752;

    // 0x1422269f3: mov rdi, r13
    rdi = v6752;

    // 0x142226a2a: mov r10, rdx
    r10 = v6694;

    // 0x142226a34: mov rcx, r10
    rcx = v6839;

    // 0x142226a3b: mov r13, r10
    r13 = v6839;

    // 0x142226a75: mov rax, rdx
    rax = v6694;

    // 0x142226a7f: mov rcx, rax
    rcx = v6933;

    // 0x142226a86: mov r14, rax
    r14 = v6933;

    // 0x142226abf: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2846;

    // 0x142226ac3: mov r10, rsi
    r10 = v7011;

    // 0x142226ac6: xor r10, r8
    r10 = t130;

    // 0x142226ac9: imul r10, r8
    r10 = t131;

    // 0x142226acd: mov rcx, r10
    rcx = v7022;

    // 0x142226ad0: shr rcx, 0x3c
    rcx = t132;

    // 0x142226ad4: mov rdi, r10
    rdi = v7022;

    // 0x142226ad7: shr rdi, 0x20
    rdi = t133;

    // 0x142226adb: shr rdi, cl
    rdi = t134;

    // 0x142226ade: xor rdi, r10
    rdi = t135;

    // 0x142226ae1: imul rdi, r8
    rdi = t136;

    // 0x142226aef: mov r14, rsi
    r14 = v7011;

    // 0x142226af2: xor r14, r8
    r14 = t137;

    // 0x142226af5: imul r14, r8
    r14 = t138;

    // 0x142226af9: mov rcx, r14
    rcx = v7073;

    // 0x142226afc: shr rcx, 0x3c
    rcx = t139;

    // 0x142226b00: mov r10, r14
    r10 = v7073;

    // 0x142226b03: shr r10, 0x20
    r10 = t140;

    // 0x142226b07: shr r10, cl
    r10 = t141;

    // 0x142226b0a: xor r10, r14
    r10 = t142;

    // 0x142226b0d: imul r10, r8
    r10 = t143;

    // 0x142226b11: and r12d, dword ptr [rbp - 0x60]
    r12 = t144;

    // 0x142226b2f: imul rax, r12
    rax = t145;

    // 0x142226b33: add rax, qword ptr [rbp - 0x120]
    rax = t146;

    // 0x142226b3a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2848;

    // 0x142226b3e: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2867;

    // 0x142226b56: imul r12, rdx
    r12 = t147;

    // 0x142226b64: add r8, r12
    r8 = t148;

    // 0x142226b67: imul r8, rcx
    r8 = v7180;

    // 0x142226b6b: add rax, r8
    rax = t149;

    // 0x142226b6e: mov r14, rax
    r14 = v7192;

    // 0x142226b71: xor r10, rdi
    r10 = t150;

    // 0x142226b8f: mov rdx, rsi
    rdx = v7011;

    // 0x142226b92: xor rdx, r10
    rdx = t151;

    // 0x142226b95: imul rdx, r10
    rdx = t152;

    // 0x142226b99: mov rcx, rdx
    rcx = v7234;

    // 0x142226b9c: shr rcx, 0x3c
    rcx = t153;

    // 0x142226ba0: mov rax, rdx
    rax = v7234;

    // 0x142226ba3: shr rax, 0x20
    rax = t154;

    // 0x142226ba7: shr rax, cl
    rax = t155;

    // 0x142226baa: xor rax, rdx
    rax = t156;

    // 0x142226bad: imul rax, r10
    rax = t157;

    // 0x142226bb1: xor rax, rdi
    rax = t158;

    // 0x142226bc1: sete r11b
    r11 = t159;

    // 0x142226bd3: mov rdx, rsi
    rdx = v7011;

    // 0x142226bd6: xor rdx, rax
    rdx = t160;

    // 0x142226bd9: imul rdx, rax
    rdx = t161;

    // 0x142226bdd: mov rcx, rdx
    rcx = v7308;

    // 0x142226be0: shr rcx, 0x3c
    rcx = t162;

    // 0x142226be4: mov r10, rdx
    r10 = v7308;

    // 0x142226be7: shr r10, 0x20
    r10 = t163;

    // 0x142226beb: shr r10, cl
    r10 = t164;

    // 0x142226bee: xor r10, rdx
    r10 = t165;

    // 0x142226bf1: imul r10, rax
    r10 = t166;

    // 0x142226bf5: xor r10, rdi
    r10 = t167;

    // 0x142226c05: mov rax, qword ptr [rbp - 0x10]
    rax = v5942;

    // 0x142226c09: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5972;

    // 0x142226c0d: mov rax, qword ptr [rcx + rax]
    rax = t128;

    // 0x142226c18: mov rax, qword ptr [rbp - 0x40]
    rax = v6140;

    // 0x142226c1c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6168;

    // 0x142226c23: mov rax, qword ptr [rcx + rax]
    rax = t128;

    // 0x142226c2e: mov rax, qword ptr [rbp - 0x90]
    rax = v6278;

    // 0x142226c35: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6306;

    // 0x142226c3c: mov rax, qword ptr [rcx + rax]
    rax = t128;

    // 0x142226c47: mov rax, qword ptr [rbp - 0x80]
    rax = v6435;

    // 0x142226c4b: mov rax, qword ptr [rax + r15]
    rax = t128;

    // 0x142226c53: mov rax, qword ptr [rbp - 0x78]
    rax = v6560;

    // 0x142226c57: mov r9, qword ptr [rax + r9]
    r9 = t128;

    // 0x142226c5b: sete bl
    rbx = t168;

    // 0x142226c6e: mov rdx, rsi
    rdx = v7011;

    // 0x142226c71: xor rdx, rax
    rdx = t169;

    // 0x142226c74: imul rdx, rax
    rdx = t170;

    // 0x142226c78: mov rcx, rdx
    rcx = v7452;

    // 0x142226c7b: shr rcx, 0x3c
    rcx = t171;

    // 0x142226c7f: mov rsi, rdx
    rsi = v7452;

    // 0x142226c82: shr rsi, 0x20
    rsi = t172;

    // 0x142226c86: shr rsi, cl
    rsi = t173;

    // 0x142226c89: xor rsi, rdx
    rsi = t174;

    // 0x142226c8c: imul rsi, rax
    rsi = t175;

    // 0x142226c90: xor rsi, rdi
    rsi = t176;

    // 0x142226c9a: sub r12, r8
    r12 = t177;

    // 0x142226c9d: and r11b, byte ptr [rbp - 1]
    r11 = t178;

    // 0x142226ca1: and r11b, bl
    r11 = t179;

    // 0x142226ca4: movzx eax, r11b
    rax = t180;

    // 0x142226ca8: and eax, r13d
    rax = t181;

    // 0x142226cb9: add rdx, rsi
    rdx = t182;

    // 0x142226cbc: add rdx, r12
    rdx = t183;

    // 0x142226cbf: imul rdx, rax
    rdx = t184;

    // 0x142226ccd: mov rdi, r9
    rdi = v7433;

    // 0x142226cd0: xor rdi, rsi
    rdi = t185;

    // 0x142226cd3: imul rdi, rsi
    rdi = t186;

    // 0x142226cd7: mov rcx, rdi
    rcx = v7588;

    // 0x142226cda: shr rcx, 0x3c
    rcx = t187;

    // 0x142226cde: mov rax, rdi
    rax = v7588;

    // 0x142226ce1: shr rax, 0x20
    rax = t188;

    // 0x142226ce5: shr rax, cl
    rax = t189;

    // 0x142226ce8: add r14, rdx
    r14 = t190;

    // 0x142226cef: sub r12, rdx
    r12 = t191;

    // 0x142226cf2: xor rax, rdi
    rax = t192;

    // 0x142226cf5: imul rax, rsi
    rax = t193;

    // 0x142226d03: mov rdi, r9
    rdi = v7433;

    // 0x142226d06: xor rdi, rdx
    rdi = t194;

    // 0x142226d09: imul rdi, rdx
    rdi = t195;

    // 0x142226d0d: mov rcx, rdi
    rcx = v7666;

    // 0x142226d10: shr rcx, 0x3c
    rcx = t196;

    // 0x142226d14: mov rsi, rdi
    rsi = v7666;

    // 0x142226d17: shr rsi, 0x20
    rsi = t197;

    // 0x142226d1b: shr rsi, cl
    rsi = t198;

    // 0x142226d1e: xor rsi, rdi
    rsi = t199;

    // 0x142226d21: imul rsi, rdx
    rsi = t200;

    // 0x142226d25: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2848;

    // 0x142226d2b: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3389;

    // 0x142226d3f: add r13, r12
    r13 = t201;

    // 0x142226d4a: xor rax, rsi
    rax = t202;

    // 0x142226d57: xor rcx, rax
    rcx = t203;

    // 0x142226d61: sete bl
    rbx = t204;

    // 0x142226d71: mov rdi, r9
    rdi = v7433;

    // 0x142226d74: mov r10, r9
    r10 = v7433;

    // 0x142226d77: xor rdi, rax
    rdi = t205;

    // 0x142226d7a: imul rdi, rax
    rdi = t206;

    // 0x142226d7e: mov rcx, rdi
    rcx = v7781;

    // 0x142226d81: shr rcx, 0x3c
    rcx = t207;

    // 0x142226d85: mov r9, rdi
    r9 = v7781;

    // 0x142226d88: shr r9, 0x20
    r9 = t208;

    // 0x142226d8c: shr r9, cl
    r9 = t209;

    // 0x142226d8f: xor r9, rdi
    r9 = t210;

    // 0x142226d92: imul r9, rax
    r9 = t211;

    // 0x142226d96: xor r9, rsi
    r9 = t212;

    // 0x142226da5: xor rcx, r9
    rcx = t213;

    // 0x142226daf: sete al
    rax = t214;

    // 0x142226db2: mov r11, rax
    r11 = v7855;

    // 0x142226dc3: mov rdi, r10
    rdi = v7772;

    // 0x142226dcd: xor rdi, rax
    rdi = t215;

    // 0x142226dd0: imul rdi, rax
    rdi = t216;

    // 0x142226dd4: mov rcx, rdi
    rcx = v7892;

    // 0x142226dd7: shr rcx, 0x3c
    rcx = t217;

    // 0x142226ddb: mov r9, rdi
    r9 = v7892;

    // 0x142226dde: shr r9, 0x20
    r9 = t218;

    // 0x142226de2: shr r9, cl
    r9 = t219;

    // 0x142226de5: xor r9, rdi
    r9 = t220;

    // 0x142226de8: imul r9, rax
    r9 = t221;

    // 0x142226dec: and bl, r11b
    rbx = t222;

    // 0x142226df2: xor r9, rsi
    r9 = t223;

    // 0x142226e01: xor rcx, r9
    rcx = t224;

    // 0x142226e0b: sete al
    rax = t225;

    // 0x142226e0e: mov r8d, eax
    r8 = t226;

    // 0x142226e21: mov r9, r10
    r9 = v7772;

    // 0x142226e24: xor r9, rdi
    r9 = t227;

    // 0x142226e27: imul r9, rdi
    r9 = t228;

    // 0x142226e2b: mov rcx, r9
    rcx = v8003;

    // 0x142226e2e: shr rcx, 0x3c
    rcx = t229;

    // 0x142226e32: mov rax, r9
    rax = v8003;

    // 0x142226e35: shr rax, 0x20
    rax = t230;

    // 0x142226e39: shr rax, cl
    rax = t231;

    // 0x142226e3c: xor rax, r9
    rax = t232;

    // 0x142226e3f: imul rax, rdi
    rax = t233;

    // 0x142226e43: xor rax, rsi
    rax = t234;

    // 0x142226e4d: lea rcx, [r12 + rax]
    rcx = t235;

    // 0x142226e51: sub rcx, r13
    rcx = v8061;

    // 0x142226e5e: add r14, rcx
    r14 = t236;

    // 0x142226e73: mov r11, qword ptr [rbp - 0x10]
    r11 = v7617;

    // 0x142226e77: add r11, rcx
    r11 = v8107;

    // 0x142226e7a: mov r9, r12
    r9 = v7636;

    // 0x142226e7d: sub r9, rcx
    r9 = v8117;

    // 0x142226e8a: mov rax, qword ptr [rbp - 0xf8]
    rax = v4977;

    // 0x142226e91: mov rbx, rax
    rbx = v8129;

    // 0x142226e9b: mov rcx, rbx
    rcx = v8140;

    // 0x142226ea2: mov rdi, rbx
    rdi = v8140;

    // 0x142226eb6: add rsi, r9
    rsi = t237;

    // 0x142226eca: mov rbx, rax
    rbx = v8129;

    // 0x142226ecd: mov r8, rax
    r8 = v8129;

    // 0x142226ed7: mov rcx, rbx
    rcx = v8203;

    // 0x142226ede: mov r9, rbx
    r9 = v8203;

    // 0x142226ef1: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3904;

    // 0x142226f02: add r11, rsi
    r11 = v8109;

    // 0x142226f31: mov r10, r8
    r10 = v8194;

    // 0x142226f3b: mov rcx, r10
    rcx = v8338;

    // 0x142226f42: mov rbx, r10
    rbx = v8338;

    // 0x142226f73: mov rbx, r8
    rbx = v8194;

    // 0x142226f7d: mov rcx, rbx
    rcx = v8412;

    // 0x142226f84: mov r10, rbx
    r10 = v8412;

    // 0x142226fc5: mov r10, r8
    r10 = v8194;

    // 0x142226fcf: mov rcx, r10
    rcx = v8514;

    // 0x142226fd6: mov rbx, r10
    rbx = v8514;

    // 0x142226fea: add r12, rbx
    r12 = t238;

    // 0x142226fed: sub r12, r13
    r12 = v8561;

    // 0x142226ff0: sub r12, r14
    r12 = v8569;

    // 0x142226ff3: sub r12, rsi
    r12 = v8577;

    // 0x142227007: add r12, rcx
    r12 = t239;

    // 0x14222700e: add r12, qword ptr [rbp - 0x10]
    r12 = v8271;

    // 0x142227020: mov rax, qword ptr [rbp - 0x38]
    rax = v2805;

    // 0x142227024: imul rdx, rax
    rdx = t240;

    // 0x142227032: imul rcx, rax
    rcx = t241;

    // 0x142227040: imul rsi, rax
    rsi = t242;

    // 0x142227044: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3862;

    // 0x14222704b: add r8, rcx
    r8 = t243;

    // 0x14222704e: mov r10, qword ptr [rbp - 0xe8]
    r10 = v7114;

    // 0x142227055: imul r8, r10
    r8 = t244;

    // 0x142227059: mov r14, qword ptr [rbp - 0x50]
    r14 = v7537;

    // 0x14222705d: or r14, qword ptr [rbp - 0x58]
    r14 = t245;

    // 0x142227061: mov r9, rcx
    r9 = v8645;

    // 0x142227064: sub r9, r8
    r9 = t246;

    // 0x142227067: add r9, qword ptr [rbp - 0x110]
    r9 = t247;

    // 0x14222706e: imul r9, r14
    r9 = t248;

    // 0x14222707f: imul rax, qword ptr [rbp - 0x118]
    rax = t249;

    // 0x142227087: lea rdi, [r8 + r9]
    rdi = t250;

    // 0x14222708b: sub rcx, rdi
    rcx = t251;

    // 0x14222708e: add rcx, rax
    rcx = t252;

    // 0x142227091: add r8, rdx
    r8 = t253;

    // 0x142227094: add r8, r9
    r8 = t254;

    // 0x142227097: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8083;

    // 0x14222709b: mov rax, rdx
    rax = v8749;

    // 0x14222709e: or rax, r15
    rax = v7729;

    // 0x1422270a5: sub rsi, rdi
    rsi = t255;

    // 0x1422270ac: sub rcx, rsi
    rcx = v8725;

    // 0x1422270af: add rdi, rsi
    rdi = v8715;

    // 0x1422270b2: add r8, rsi
    r8 = v8741;

    // 0x1422270b5: mov r13, qword ptr [rbp - 0x18]
    r13 = v8254;

    // 0x1422270bd: add rdi, rcx
    rdi = v8791;

    // 0x1422270c0: add r8, rcx
    r8 = v8799;

    // 0x1422270c3: neg rdi
    rdi = t256;

    // 0x1422270ca: add r8, rdi
    r8 = v8821;

    // 0x1422270dc: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4559;

    // 0x1422270e0: not cl
    rcx = t257;

    // 0x1422270e2: movzx ecx, cl
    rcx = t258;

    // 0x1422270e5: and ecx, 1
    rcx = t259;

    // 0x1422270ef: or r15, r13
    r15 = v8807;

    // 0x1422270f2: or r15, r14
    r15 = v8673;

    // 0x1422270fc: or r15, rcx
    r15 = t260;

    // 0x142227103: or r15, r11
    r15 = v8919;

    // 0x142227106: or r15, rax
    r15 = v8937;

    // 0x142227109: mov rax, qword ptr [rbp - 0xb0]
    rax = v2818;

    // 0x142227110: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4211;

    // 0x142227117: sub rax, rcx
    rax = t261;

    // 0x14222711a: or r15, rdx
    r15 = v8944;

    // 0x14222711d: imul r15, rax
    r15 = t262;

    // 0x142227121: add r15, rcx
    r15 = t263;

    // 0x142227124: mov rcx, qword ptr [rbp - 0x140]
    rcx = v7962;

    // 0x14222712b: or rcx, qword ptr [rbp - 0x150]
    rcx = t264;

    // 0x142227132: mov rax, qword ptr [rbp - 0x28]
    rax = v2848;

    // 0x142227138: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2831;

    // 0x14222713f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7418;

    // 0x142227143: sub rsi, rdx
    rsi = t265;

    // 0x142227146: or r11, r13
    r11 = v8807;

    // 0x142227157: or rcx, qword ptr [rbp - 0x160]
    rcx = t266;

    // 0x14222715e: mov rcx, qword ptr [rbp - 0x178]
    rcx = v6651;

    // 0x142227165: mov r9, qword ptr [rbp - 0x170]
    r9 = v6677;

    // 0x14222716c: mov rcx, qword ptr [r9 + rcx]
    rcx = t128;

    // 0x142227174: mov r12, qword ptr [rbp - 0x190]
    r12 = v2673;

    // 0x14222717b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8616;

    // 0x142227188: setne cl
    rcx = t267;

    // 0x14222718b: or cl, dil
    rcx = t268;

    // 0x14222718e: and cl, al
    rcx = t269;

    // 0x142227190: movzx edi, cl
    rdi = t270;

    // 0x142227193: or rdi, r11
    rdi = v9102;

    // 0x14222719a: mov rax, rsi
    rax = v8999;

    // 0x14222719d: imul rax, rdi
    rax = t271;

    // 0x1422271a1: add rax, rdx
    rax = t272;

    // 0x1422271ab: mov rax, qword ptr [rbp - 0xd0]
    rax = v2844;

    // 0x1422271b2: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7772;

    // 0x1422271b9: sub rax, rcx
    rax = t273;

    // 0x1422271bc: imul rax, rdi
    rax = t274;

    // 0x1422271c0: add rax, rcx
    rax = t275;

    // 0x1422271ca: mov rax, qword ptr [rbp - 0x20]
    rax = v2846;

    // 0x1422271ce: mov rcx, qword ptr [rbp - 0x168]
    rcx = v7403;

    // 0x1422271d5: sub rax, rcx
    rax = t276;

    // 0x1422271d8: imul rax, rdi
    rax = t277;

    // 0x1422271dc: add rax, rcx
    rax = t278;

    // 0x1422271f1: mov r11, qword ptr [rbp - 0x100]
    r11 = v2902;

    // 0x1422271fc: mov rax, r10
    rax = v8665;

    // 0x1422271ff: or rax, r14
    rax = t279;

    // 0x142227209: imul rax, r11
    rax = t280;

    // 0x142227217: mov rcx, rax
    rcx = v9247;

    // 0x14222721a: imul rcx, r10
    rcx = t281;

    // 0x14222721e: add rcx, rdi
    rcx = t282;

    // 0x142227221: imul rax, rsi
    rax = t283;

    // 0x142227237: add r9, rax
    r9 = t284;

    // 0x14222723f: sub rax, r9
    rax = v9267;

    // 0x142227242: add r9, rcx
    r9 = v9259;

    // 0x142227245: mov rcx, r11
    rcx = v9277;

    // 0x142227248: add rcx, rax
    rcx = t285;

    // 0x14222724f: sub rax, rcx
    rax = v9293;

    // 0x142227252: add r9, rcx
    r9 = v9301;

    // 0x14222725a: add r9, rax
    r9 = v9331;

    // 0x14222725d: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3619;

    // 0x142227264: mov rsi, rax
    rsi = v9351;

    // 0x14222727d: mov r14, qword ptr [rbp - 0x1d0]
    r14 = v2930;

    // 0x142227287: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v2917;

    // 0x1422272aa: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6902;

    // 0x1422272b3: mov al, byte ptr [rbp - 1]
    rax = t286;

    // 0x1422272b6: and al, byte ptr [rbp - 0x88]
    rax = t287;

    // 0x1422272bc: and al, byte ptr [rbp - 5]
    rax = t288;

    // 0x1422272bf: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2848;

    // 0x1422272c8: movzx eax, al
    rax = t289;

    // 0x1422272cb: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2867;

    // 0x1422272d2: and eax, r10d
    rax = t290;

    // 0x1422272d8: or r10d, eax
    r10 = t291;

    // 0x1422272db: or r10, qword ptr [rbp - 0x138]
    r10 = t292;

    // 0x1422272e2: or r10, rcx
    r10 = v9489;

    // 0x1422272e5: mov rcx, r10
    rcx = v9496;

    // 0x1422272e8: mov rax, r10
    rax = v9496;

    // 0x1422272eb: mul r14
    rax = t293;
    rdx = t294;

    // 0x1422272ee: mov r11, rax
    r11 = v9507;

    // 0x1422272f1: imul rcx, r13
    rcx = t295;

    // 0x1422272f5: or rdx, rcx
    rdx = t296;

    // 0x1422272f8: mov eax, dword ptr [rbp - 0xe0]
    rax = t297;

    // 0x1422272fe: and al, byte ptr [rbp - 4]
    rax = t298;

    // 0x142227301: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3389;

    // 0x142227308: and al, cl
    rax = t299;

    // 0x14222730e: mov rax, qword ptr [rbp - 0x78]
    rax = v7855;

    // 0x14222731e: sub rsi, r11
    rsi = t300;

    // 0x142227321: mov rcx, r8
    rcx = v9367;

    // 0x142227324: sbb rcx, rdx
    rcx = t301;

    // 0x142227327: movq r10, xmm0
    r10 = t302;

    // 0x14222732c: add rsi, r10
    rsi = t303;

    // 0x14222732f: pshufd xmm0, xmm0, 0xee
    zmm0 = t304;

    // 0x142227334: movq r10, xmm0
    r10 = t305;

    // 0x142227339: adc rcx, r10
    rcx = t306;

    // 0x14222734b: add rsi, r8
    rsi = t307;

    // 0x142227358: adc rcx, r8
    rcx = t308;

    // 0x14222735b: mov r8, qword ptr [rbp - 0xd8]
    r8 = v9128;

    // 0x14222736b: mov r10, rcx
    r10 = v9656;

    // 0x14222737b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3904;

    // 0x142227387: mov rax, qword ptr [rbp - 0x158]
    rax = v8314;

    // 0x142227393: sub r14, r11
    r14 = t309;

    // 0x142227396: sbb r13, rdx
    r13 = t310;

    // 0x142227399: sub r14, rsi
    r14 = v9709;

    // 0x14222739c: sbb r13, r10
    r13 = t311;

    // 0x1422273a7: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v3639;

    // 0x1422273ae: add rcx, r11
    rcx = t312;

    // 0x1422273b1: adc rdx, qword ptr [rbp - 0x1c8]
    rdx = t313;

    // 0x1422273b8: mov rax, qword ptr [rbp - 0xd0]
    rax = v9163;

    // 0x1422273c4: add rcx, rsi
    rcx = v9751;

    // 0x1422273c7: adc rdx, r10
    rdx = t314;

    // 0x1422273ca: mov rax, qword ptr [rbp - 0x20]
    rax = v9198;

    // 0x1422273d6: add rcx, r14
    rcx = v9780;

    // 0x1422273d9: adc rdx, r13
    rdx = t315;

    // 0x1422273f4: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2982;

    // 0x1422273fb: imul eax, esi, 0x185337c9
    rax = t316;

    // 0x142227401: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v2943;

    // 0x142227408: sub rax, rdx
    rax = v9861;

    // 0x14222740b: mov r14, qword ptr [rbp - 0x38]
    r14 = v8753;

    // 0x142227421: add rdx, rax
    rdx = v9877;

    // 0x142227424: sub rcx, rax
    rcx = v9883;

    // 0x142227427: mov r10, qword ptr [rbp - 0xb0]
    r10 = v9007;

    // 0x142227432: add rcx, rdx
    rcx = v9887;

    // 0x14222743d: mov rax, qword ptr [rbp - 0xc8]
    rax = v2969;

    // 0x142227444: mov rcx, qword ptr [rbp - 0x180]
    rcx = v7369;

    // 0x14222744b: sub rax, rcx
    rax = t317;

    // 0x14222744e: imul rax, qword ptr [rbp - 0x68]
    rax = t318;

    // 0x142227453: add rax, rcx
    rax = t319;

    // 0x14222745e: mov r9, qword ptr [rbp - 0x198]
    r9 = v6009;

    // 0x142227465: lea rax, [r9 + rsi]
    rax = t320;

    // 0x142227469: imul rax, qword ptr [rbp - 0xa0]
    rax = t321;

    // 0x142227471: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v6028;

    // 0x142227478: sub r8, rax
    r8 = t322;

    // 0x14222747f: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v5989;

    // 0x142227486: add rdx, rax
    rdx = t323;

    // 0x142227489: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4108;

    // 0x142227490: sub rcx, rdx
    rcx = t324;

    // 0x142227493: mov rdi, rdx
    rdi = v9987;

    // 0x142227496: sub rcx, r8
    rcx = v9997;

    // 0x142227499: mov rdx, rcx
    rdx = v10007;

    // 0x1422274a6: add rcx, rdx
    rcx = t325;

    // 0x1422274b3: imul rdx, rsi
    rdx = t326;

    // 0x1422274b7: add rdx, r9
    rdx = t327;

    // 0x1422274ba: sub rdx, rax
    rdx = t328;

    // 0x1422274bd: sub rdx, r8
    rdx = v10041;

    // 0x1422274c0: add rdi, r8
    rdi = v10005;

    // 0x1422274c8: sub rdx, rcx
    rdx = v10049;

    // 0x1422274cb: add rdi, rcx
    rdi = v10057;

    // 0x1422274d8: add rax, rdi
    rax = t329;

    // 0x1422274e0: add rax, rdx
    rax = v10087;

    // 0x1422274eb: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2995;

    // 0x1422274f2: mov rdx, qword ptr [rbp - 0x188]
    rdx = v7386;

    // 0x1422274f9: sub rdx, rcx
    rdx = t330;

    // 0x142227500: lea rax, [rdx + rcx]
    rax = v10118;

    // 0x14222750e: imul rcx, rsi
    rcx = t331;

    // 0x142227512: sub rcx, rdx
    rcx = v10138;

    // 0x142227519: add rcx, rax
    rcx = v10134;

    // 0x142227524: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v3008;

    // 0x14222752b: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4977;

    // 0x142227532: sub r15, r11
    r15 = t332;

    // 0x142227535: mov r13, qword ptr [rbp - 0xe8]
    r13 = v7114;

    // 0x14222753c: mov rcx, r13
    rcx = v10185;

    // 0x14222753f: imul rcx, r15
    rcx = t333;

    // 0x142227551: sub rdx, r11
    rdx = t334;

    // 0x142227554: sub rdx, rcx
    rdx = t335;

    // 0x142227561: add rax, rdx
    rax = t336;

    // 0x142227564: imul rax, qword ptr [rbp - 0xa8]
    rax = t337;

    // 0x14222756c: add rax, rcx
    rax = t338;

    // 0x142227579: add rcx, qword ptr [rbp - 0x98]
    rcx = t339;

    // 0x142227580: mov r9, qword ptr [rbp - 0x50]
    r9 = v7537;

    // 0x142227584: imul rcx, r9
    rcx = t340;

    // 0x142227588: mov r10, qword ptr [rbp - 0x120]
    r10 = v2792;

    // 0x14222758f: lea rdx, [r10 + rcx]
    rdx = t341;

    // 0x142227593: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9045;

    // 0x142227597: sub rdi, rdx
    rdi = t342;

    // 0x1422275a4: add rsi, rdi
    rsi = t343;

    // 0x1422275ba: imul rdi, r13
    rdi = t344;

    // 0x1422275cc: imul r13, rdi
    r13 = t345;

    // 0x1422275da: add rdi, r13
    rdi = t346;

    // 0x1422275dd: imul rdi, qword ptr [rbp - 0x58]
    rdi = v10315;

    // 0x1422275e2: sub r13, rdi
    r13 = t347;

    // 0x1422275ef: add r8, r13
    r8 = t348;

    // 0x1422275f2: imul r8, r9
    r8 = t349;

    // 0x1422275f6: add r11, rax
    r11 = t350;

    // 0x1422275f9: sub r15, rax
    r15 = t351;

    // 0x1422275fc: neg rax
    rax = t352;

    // 0x142227603: sub r13, r8
    r13 = t353;

    // 0x142227610: add r9, r13
    r9 = t354;

    // 0x14222761b: add r11, r14
    r11 = v10349;

    // 0x14222761e: sub r15, r14
    r15 = v10357;

    // 0x142227621: sub rax, r14
    rax = v10365;

    // 0x142227624: mov r14, r15
    r14 = v10411;

    // 0x142227627: mov r15, qword ptr [rbp - 0x18]
    r15 = v8254;

    // 0x14222762f: add r11, r14
    r11 = v10403;

    // 0x142227632: sub rax, r14
    rax = v10419;

    // 0x142227635: mov r14, qword ptr [rbp - 0x30]
    r14 = v8595;

    // 0x14222763d: add rax, r11
    rax = v10435;

    // 0x142227648: sub rbx, rcx
    rbx = t355;

    // 0x14222764b: sub rbx, rsi
    rbx = v10476;

    // 0x142227658: add rbx, rax
    rbx = t356;

    // 0x14222765b: add rsi, rdx
    rsi = v10258;

    // 0x142227668: add rax, rsi
    rax = t357;

    // 0x14222766f: add rax, rbx
    rax = v10512;

    // 0x1422276a7: add rcx, qword ptr [rbp - 0x90]
    rcx = t358;

    // 0x1422276b3: mov rdx, r10
    rdx = v10256;

    // 0x1422276b6: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2904;

    // 0x1422276cd: add rdx, rcx
    rdx = v10601;

    // 0x1422276d8: mov rdx, r13
    rdx = v10377;

    // 0x1422276db: sub rdx, r9
    rdx = v10628;

    // 0x1422276e8: add rcx, rdx
    rcx = t359;

    // 0x1422276ef: sub rdx, rcx
    rdx = v10630;

    // 0x1422276f6: mov r10, qword ptr [rbp - 0x20]
    r10 = v10292;

    // 0x1422276fa: add r10, rsi
    r10 = t360;

    // 0x1422276fd: add r10, rdi
    r10 = t361;

    // 0x142227700: add r10, r8
    r10 = t362;

    // 0x142227703: add r10, r9
    r10 = v10682;

    // 0x142227706: add r10, rcx
    r10 = v10690;

    // 0x142227709: add r10, rdx
    r10 = v10698;

    // 0x14222770c: add r10, qword ptr [rbp - 0x10]
    r10 = t363;

    // 0x142227710: add rax, r10
    rax = t364;

    // 0x142227713: add rax, 0x32e38
    rax = t365;

    // 0x142227720: pop rbp
    rbp = v2057;

    // 0x1403cc5cf: mov rsp, r12
    rsp = v9058;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8841;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8974;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9643;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9767;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9796;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t366;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9909;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9944;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10099;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10154;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10457;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10821;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10764;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10764;

    // 0x1401b0898: imul rdx, rax
    rdx = t367;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10895;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t368;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10895;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t369;

    // 0x1401b08aa: shr rbx, cl
    rbx = t370;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t371;

    // 0x1401b08b0: imul rbx, rax
    rbx = t372;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t373;

    // 0x1401b08c1: imul rax, rbx
    rax = t374;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t375;

    // 0x1401b08d2: xor rcx, rax
    rcx = t376;

    // 0x1401b08df: imul rax, rbx
    rax = t377;

    // 0x1401b08ed: xor r8, rax
    r8 = t378;

    // 0x1401b08fa: imul rax, rbx
    rax = t379;

    // 0x1401b0905: sub r9, rax
    r9 = t380;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t381;
    *(uint8_t*)0x7fff001fee4e = t382;
    *(uint8_t*)0x7fff001fee4d = t383;
    *(uint8_t*)0x7fff001fee4c = t384;
    *(uint8_t*)0x7fff001fee4b = t385;
    *(uint8_t*)0x7fff001fee4a = t386;
    *(uint8_t*)0x7fff001fee49 = t387;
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
    *(uint8_t*)0x7fff001fee77 = t388;
    *(uint8_t*)0x7fff001fee76 = t389;
    *(uint8_t*)0x7fff001fee75 = t390;
    *(uint8_t*)0x7fff001fee74 = t391;
    *(uint8_t*)0x7fff001fee73 = t392;
    *(uint8_t*)0x7fff001fee72 = t393;
    *(uint8_t*)0x7fff001fee71 = t394;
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
    *(uint8_t*)0x7fff001fee97 = t395;
    *(uint8_t*)0x7fff001fee96 = t396;
    *(uint8_t*)0x7fff001fee95 = t397;
    *(uint8_t*)0x7fff001fee94 = t398;
    *(uint8_t*)0x7fff001fee93 = t399;
    *(uint8_t*)0x7fff001fee92 = t400;
    *(uint8_t*)0x7fff001fee91 = t401;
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
    *(uint8_t*)0x7fff001feecf = t402;
    *(uint8_t*)0x7fff001feece = t403;
    *(uint8_t*)0x7fff001feecd = t404;
    *(uint8_t*)0x7fff001feecc = t405;
    *(uint8_t*)0x7fff001feecb = t406;
    *(uint8_t*)0x7fff001feeca = t407;
    *(uint8_t*)0x7fff001feec9 = t408;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t409;
    *(uint8_t*)0x7fff001fee26 = t410;
    *(uint8_t*)0x7fff001fee25 = t411;
    *(uint8_t*)0x7fff001fee24 = t412;
    *(uint8_t*)0x7fff001fee23 = t413;
    *(uint8_t*)0x7fff001fee22 = t414;
    *(uint8_t*)0x7fff001fee21 = t415;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t416;
    *(uint8_t*)0x7fff001fef2e = t417;
    *(uint8_t*)0x7fff001fef2d = t418;
    *(uint8_t*)0x7fff001fef2c = t419;
    *(uint8_t*)0x7fff001fef2b = t420;
    *(uint8_t*)0x7fff001fef2a = t421;
    *(uint8_t*)0x7fff001fef29 = t422;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t423;
    *(uint8_t*)0x7fff001fef3e = t424;
    *(uint8_t*)0x7fff001fef3d = t425;
    *(uint8_t*)0x7fff001fef3c = t426;
    *(uint8_t*)0x7fff001fef3b = t427;
    *(uint8_t*)0x7fff001fef3a = t428;
    *(uint8_t*)0x7fff001fef39 = t429;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t430;
    *(uint8_t*)0x7fff001fef46 = t431;
    *(uint8_t*)0x7fff001fef45 = t432;
    *(uint8_t*)0x7fff001fef44 = t433;
    *(uint8_t*)0x7fff001fef43 = t434;
    *(uint8_t*)0x7fff001fef42 = t435;
    *(uint8_t*)0x7fff001fef41 = t436;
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
    *(uint8_t*)0x7fff001fef67 = t437;
    *(uint8_t*)0x7fff001fef66 = t438;
    *(uint8_t*)0x7fff001fef65 = t439;
    *(uint8_t*)0x7fff001fef64 = t440;
    *(uint8_t*)0x7fff001fef63 = t441;
    *(uint8_t*)0x7fff001fef62 = t442;
    *(uint8_t*)0x7fff001fef61 = t443;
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
    *(uint8_t*)0x7fff001fef97 = t444;
    *(uint8_t*)0x7fff001fef96 = t445;
    *(uint8_t*)0x7fff001fef95 = t446;
    *(uint8_t*)0x7fff001fef94 = t447;
    *(uint8_t*)0x7fff001fef93 = t448;
    *(uint8_t*)0x7fff001fef92 = t449;
    *(uint8_t*)0x7fff001fef91 = t450;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t451;
    *(uint8_t*)0x7fff001fef9e = t452;
    *(uint8_t*)0x7fff001fef9d = t453;
    *(uint8_t*)0x7fff001fef9c = t454;
    *(uint8_t*)0x7fff001fef9b = t455;
    *(uint8_t*)0x7fff001fef9a = t456;
    *(uint8_t*)0x7fff001fef99 = t457;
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
    *(uint8_t*)0x7fff001fefb7 = t458;
    *(uint8_t*)0x7fff001fefb6 = t459;
    *(uint8_t*)0x7fff001fefb5 = t460;
    *(uint8_t*)0x7fff001fefb4 = t461;
    *(uint8_t*)0x7fff001fefb3 = t462;
    *(uint8_t*)0x7fff001fefb2 = t463;
    *(uint8_t*)0x7fff001fefb1 = t464;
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

    // 0x1403d942a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423ac418: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423ac429: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142225dc0: push rbp
    *(uint8_t*)0x7fff001fee37 = t437;
    *(uint8_t*)0x7fff001fee36 = t438;
    *(uint8_t*)0x7fff001fee35 = t439;
    *(uint8_t*)0x7fff001fee34 = t440;
    *(uint8_t*)0x7fff001fee33 = t441;
    *(uint8_t*)0x7fff001fee32 = t442;
    *(uint8_t*)0x7fff001fee31 = t443;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142225dcf: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xfd;
    *(uint8_t*)0x7fff001fed16 = 0x85;
    *(uint8_t*)0x7fff001fed15 = 0x49;
    *(uint8_t*)0x7fff001fed14 = 0xdb;
    *(uint8_t*)0x7fff001fed13 = 0xb6;
    *(uint8_t*)0x7fff001fed12 = 0x5d;
    *(uint8_t*)0x7fff001fed11 = 0xe0;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x142225ddb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t465;
    *(uint8_t*)0x7fff001fedfe = t466;
    *(uint8_t*)0x7fff001fedfd = t467;
    *(uint8_t*)0x7fff001fedfc = t468;
    *(uint8_t*)0x7fff001fedfb = t469;
    *(uint8_t*)0x7fff001fedfa = t470;
    *(uint8_t*)0x7fff001fedf9 = t471;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x142225de4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t472;
    *(uint8_t*)0x7fff001fed86 = t473;
    *(uint8_t*)0x7fff001fed85 = t474;
    *(uint8_t*)0x7fff001fed84 = t475;
    *(uint8_t*)0x7fff001fed83 = t476;
    *(uint8_t*)0x7fff001fed82 = t477;
    *(uint8_t*)0x7fff001fed81 = t478;
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x142225df0: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v2831;

    // 0x142225e19: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5e853c8b6252f58;

    // 0x142225e50: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v2904;

    // 0x142225e5f: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v2917;

    // 0x142225e6e: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v2930;

    // 0x142225e7d: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v2943;

    // 0x142225e8c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t479;
    *(uint8_t*)0x7fff001fee1e = t480;
    *(uint8_t*)0x7fff001fee1d = t481;
    *(uint8_t*)0x7fff001fee1c = t482;
    *(uint8_t*)0x7fff001fee1b = t483;
    *(uint8_t*)0x7fff001fee1a = t484;
    *(uint8_t*)0x7fff001fee19 = t485;
    *(uint64_t*)0x7fff001fee18 = v2956;

    // 0x142225e98: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t486;
    *(uint8_t*)0x7fff001fed6e = t487;
    *(uint8_t*)0x7fff001fed6d = t488;
    *(uint8_t*)0x7fff001fed6c = t489;
    *(uint8_t*)0x7fff001fed6b = t490;
    *(uint8_t*)0x7fff001fed6a = t491;
    *(uint8_t*)0x7fff001fed69 = t492;
    *(uint64_t*)0x7fff001fed68 = v2969;

    // 0x142225ea7: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t493;
    *(uint8_t*)0x7fff001fed26 = t494;
    *(uint8_t*)0x7fff001fed25 = t495;
    *(uint8_t*)0x7fff001fed24 = t496;
    *(uint8_t*)0x7fff001fed23 = t497;
    *(uint8_t*)0x7fff001fed22 = t498;
    *(uint8_t*)0x7fff001fed21 = t499;
    *(uint64_t*)0x7fff001fed20 = v2982;

    // 0x142225eb6: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t500;
    *(uint8_t*)0x7fff001fed1e = t501;
    *(uint8_t*)0x7fff001fed1d = t502;
    *(uint8_t*)0x7fff001fed1c = t503;
    *(uint8_t*)0x7fff001fed1b = t504;
    *(uint8_t*)0x7fff001fed1a = t505;
    *(uint8_t*)0x7fff001fed19 = t506;
    *(uint64_t*)0x7fff001fed18 = v2995;

    // 0x142225ec5: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = t507;
    *(uint8_t*)0x7fff001fec4e = t508;
    *(uint8_t*)0x7fff001fec4d = t509;
    *(uint8_t*)0x7fff001fec4c = t510;
    *(uint8_t*)0x7fff001fec4b = t511;
    *(uint8_t*)0x7fff001fec4a = t512;
    *(uint8_t*)0x7fff001fec49 = t513;
    *(uint64_t*)0x7fff001fec48 = v3008;

    // 0x142225ef8: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t514;
    *(uint8_t*)0x7fff001fed66 = t515;
    *(uint8_t*)0x7fff001fed65 = t516;
    *(uint8_t*)0x7fff001fed64 = t517;
    *(uint8_t*)0x7fff001fed63 = t518;
    *(uint8_t*)0x7fff001fed62 = t519;
    *(uint8_t*)0x7fff001fed61 = t520;
    *(uint64_t*)0x7fff001fed60 = v2844;

    // 0x142225f1b: mov dword ptr [rdi + rcx], edx
    *(uint32_t*)0x7fff001fed00 = 0xe10fa97;

    // 0x142225f6c: lea esi, [r9 + 0x18]
    *(bytes<0>*)<sym> = t521;

    // 0x142225f70: and esi, 0x7ffffff
    *(bytes<0>*)<sym> = t522;

    // 0x142225f79: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t523;
    *(uint8_t*)0x7fff001fee16 = t524;
    *(uint8_t*)0x7fff001fee15 = t525;
    *(uint8_t*)0x7fff001fee14 = t526;
    *(uint8_t*)0x7fff001fee13 = t527;
    *(uint8_t*)0x7fff001fee12 = t528;
    *(uint8_t*)0x7fff001fee11 = t529;
    *(uint64_t*)0x7fff001fee10 = v2846;

    // 0x142225f83: cmp esi, 0x18
    *(bytes<0>*)<sym> = t530;

    // 0x142225f89: add r8d, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x142225fa0: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t532;

    // 0x142225fab: and r10d, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x142225fae: add r10d, r9d
    *(bytes<0>*)<sym> = t534;

    // 0x142225fe9: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xd2269f58469fcec5;

    // 0x142225ffd: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xd2269f58469fcec6;

    // 0x142226004: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3389;

    // 0x142226061: mov dword ptr [r8 + rdi], ebx
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint32_t*)0x18 = 0x0;

    // 0x1422260a9: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2902;

    // 0x1422260c0: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x27;
    *(uint8_t*)0x7fff001fec86 = 0x4;
    *(uint8_t*)0x7fff001fec85 = 0xe2;
    *(uint8_t*)0x7fff001fec84 = 0xa6;
    *(uint8_t*)0x7fff001fec83 = 0x47;
    *(uint8_t*)0x7fff001fec82 = 0x66;
    *(uint8_t*)0x7fff001fec81 = 0xdf;
    *(uint64_t*)0x7fff001fec80 = v3619;

    // 0x1422260d4: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0xf;
    *(uint8_t*)0x7fff001fec76 = 0xc5;
    *(uint8_t*)0x7fff001fec75 = 0x4c;
    *(uint8_t*)0x7fff001fec74 = 0x7c;
    *(uint8_t*)0x7fff001fec73 = 0xbd;
    *(uint8_t*)0x7fff001fec72 = 0xef;
    *(uint8_t*)0x7fff001fec71 = 0xe;
    *(uint64_t*)0x7fff001fec70 = v3639;

    // 0x1422260e4: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3660;

    // 0x14222619b: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3862;

    // 0x1422261b2: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xadc7bd85d10e2948;

    // 0x1422261b8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3904;

    // 0x1422261c6: mov edi, r15d
    *(bytes<0>*)<sym> = t535;

    // 0x1422261c9: and edi, r10d
    *(bytes<0>*)<sym> = t536;

    // 0x1422261cc: lea esi, [r15 + 0x10]
    *(bytes<0>*)<sym> = t537;

    // 0x1422261d0: and esi, r10d
    *(bytes<0>*)<sym> = t538;

    // 0x1422261da: mov ebx, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x1422261dd: and ebx, r10d
    *(bytes<0>*)<sym> = t540;

    // 0x1422261e0: cmp esi, edi
    *(bytes<0>*)<sym> = t541;

    // 0x1422261e2: adc r8d, 0
    *(bytes<0>*)<sym> = t542;

    // 0x1422261ff: and ecx, r10d
    *(bytes<0>*)<sym> = t543;

    // 0x142226209: cmp ecx, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x14222620b: movdqu xmmword ptr [rdx + r9], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0xfc54c7cbdef0e96;

    // 0x142226211: adc edi, 0
    *(bytes<0>*)<sym> = t545;

    // 0x14222623c: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x93;
    *(uint8_t*)0x7fff001fec7e = 0x22;
    *(uint8_t*)0x7fff001fec7d = 0x4;
    *(uint8_t*)0x7fff001fec7c = 0x76;
    *(uint8_t*)0x7fff001fec7b = 0x6b;
    *(uint8_t*)0x7fff001fec7a = 0x27;
    *(uint8_t*)0x7fff001fec79 = 0x1;
    *(uint64_t*)0x7fff001fec78 = v4108;

    // 0x142226250: mov qword ptr [rsi + r11], rcx
    *(uint8_t*)0x7fff001fed07 = 0x7b;
    *(uint8_t*)0x7fff001fed06 = 0x6d;
    *(uint8_t*)0x7fff001fed05 = 0x50;
    *(uint8_t*)0x7fff001fed04 = 0xb;
    *(uint8_t*)0x7fff001fed03 = 0x55;
    *(uint8_t*)0x7fff001fed02 = 0xda;
    *(uint64_t*)0x7fff001fed00 = v4128;

    // 0x142226264: sub edi, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x142226266: add edi, 0x8c94d2b3
    *(bytes<0>*)<sym> = t547;

    // 0x14222626c: shr edi, 0x1f
    *(bytes<0>*)<sym> = t548;

    // 0x14222626f: mov esi, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x142226271: shr esi, 0x1f
    *(bytes<0>*)<sym> = t550;

    // 0x142226279: mov ecx, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x1422262f6: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t551;
    *(uint8_t*)0x7fff001fed96 = t552;
    *(uint8_t*)0x7fff001fed95 = t553;
    *(uint8_t*)0x7fff001fed94 = t554;
    *(uint8_t*)0x7fff001fed93 = t555;
    *(uint8_t*)0x7fff001fed92 = t556;
    *(uint8_t*)0x7fff001fed91 = t557;
    *(uint64_t*)0x7fff001fed90 = v4211;

    // 0x1422263a9: movzx esi, sil
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t559;

    // 0x14222640b: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4666;

    // 0x142226442: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142226449: cmp dil, 2
    *(bytes<0>*)<sym> = 0x5;

    // 0x1422264cf: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x7b;
    *(uint8_t*)0x7fff001fed3e = 0x6d;
    *(uint8_t*)0x7fff001fed3d = 0x50;
    *(uint8_t*)0x7fff001fed3c = 0xb;
    *(uint8_t*)0x7fff001fed3b = 0x55;
    *(uint8_t*)0x7fff001fed3a = 0xda;
    *(uint8_t*)0x7fff001fed39 = 0xca;
    *(uint64_t*)0x7fff001fed38 = v4977;

    // 0x1422264f3: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t560;
    *(uint8_t*)0x7fff001fedd6 = t561;
    *(uint8_t*)0x7fff001fedd5 = t562;
    *(uint8_t*)0x7fff001fedd4 = t563;
    *(uint8_t*)0x7fff001fedd3 = t564;
    *(uint8_t*)0x7fff001fedd2 = t565;
    *(uint8_t*)0x7fff001fedd1 = t566;
    *(uint64_t*)0x7fff001fedd0 = v4559;

    // 0x142226505: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2867;

    // 0x142226513: mov word ptr [rcx + rdi], si
    *(uint8_t*)0x7fff001fed01 = t567;
    *(uint16_t*)0x7fff001fed00 = t568;

    // 0x142226576: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x253000;

    // 0x14222658c: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xd4;
    *(uint8_t*)0x7fff001fedee = 0x8b;
    *(uint8_t*)0x7fff001feded = 0xa7;
    *(uint8_t*)0x7fff001fedec = 0x7d;
    *(uint64_t*)0x7fff001fede8 = v5150;

    // 0x14222659a: mov dword ptr [rbp - 0x58], r15d
    *(uint32_t*)0x7fff001fedd8 = 0x1df7e8;

    // 0x1422265a0: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x253000;

    // 0x1422265a6: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v2673;

    // 0x1422265c5: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = 0x1df7e8;

    // 0x142226695: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x7e;
    *(uint8_t*)0x7fff001fee0e = 0x57;
    *(uint8_t*)0x7fff001fee0d = 0x70;
    *(uint8_t*)0x7fff001fee0c = 0x7a;
    *(uint8_t*)0x7fff001fee0b = 0xf3;
    *(uint8_t*)0x7fff001fee0a = 0x4a;
    *(uint8_t*)0x7fff001fee09 = 0x18;
    *(uint64_t*)0x7fff001fee08 = v2848;

    // 0x1422266e9: cmp r9d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0xe00;

    // 0x142226704: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222670d: mov qword ptr [rdx + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5585;

    // 0x14222673e: movdqu xmm0, xmmword ptr [rdx + r9]
    *(bytes<0>*)<sym> = t569;

    // 0x142226756: cmp eax, edx
    *(bytes<0>*)<sym> = 0x253000;

    // 0x14222676d: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x1df7e8;

    // 0x1422267a3: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x253000;

    // 0x1422267ba: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x1df7e8;

    // 0x1422267d5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5942;

    // 0x1422267e7: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5972;

    // 0x1422267f8: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x68;
    *(uint8_t*)0x7fff001fec8e = 0xad;
    *(uint8_t*)0x7fff001fec8d = 0xbc;
    *(uint8_t*)0x7fff001fec8c = 0xdf;
    *(uint8_t*)0x7fff001fec8b = 0x60;
    *(uint8_t*)0x7fff001fec8a = 0x5f;
    *(uint8_t*)0x7fff001fec89 = 0x45;
    *(uint64_t*)0x7fff001fec88 = v5989;

    // 0x14222680c: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0xef;
    *(uint8_t*)0x7fff001fec9e = 0xe9;
    *(uint8_t*)0x7fff001fec9d = 0xb;
    *(uint8_t*)0x7fff001fec9c = 0x71;
    *(uint8_t*)0x7fff001fec9b = 0x4d;
    *(uint8_t*)0x7fff001fec9a = 0xef;
    *(uint8_t*)0x7fff001fec99 = 0x5;
    *(uint64_t*)0x7fff001fec98 = v6009;

    // 0x142226816: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t570;
    *(uint8_t*)0x7fff001fec96 = t571;
    *(uint8_t*)0x7fff001fec95 = t572;
    *(uint8_t*)0x7fff001fec94 = t573;
    *(uint8_t*)0x7fff001fec93 = t574;
    *(uint8_t*)0x7fff001fec92 = t575;
    *(uint8_t*)0x7fff001fec91 = t576;
    *(uint64_t*)0x7fff001fec90 = v6028;

    // 0x14222682b: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x253000;

    // 0x142226841: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x1df7e8;

    // 0x14222685d: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v6140;

    // 0x14222686b: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6168;

    // 0x142226883: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x253000;

    // 0x142226899: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x1df7e8;

    // 0x1422268b5: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v6278;

    // 0x1422268c6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x2b;
    *(uint8_t*)0x7fff001fedae = 0x74;
    *(uint8_t*)0x7fff001fedad = 0xd8;
    *(uint8_t*)0x7fff001fedac = 0x81;
    *(uint8_t*)0x7fff001fedab = 0x5;
    *(uint8_t*)0x7fff001fedaa = 0xfa;
    *(uint8_t*)0x7fff001feda9 = 0xae;
    *(uint64_t*)0x7fff001feda8 = v6306;

    // 0x1422268db: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x253000;

    // 0x1422268f3: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x1df7e8;

    // 0x142226916: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6435;

    // 0x142226929: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x253000;

    // 0x142226940: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x1df7e8;

    // 0x14222696a: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v6560;

    // 0x142226975: cmp ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0xe40;

    // 0x142226986: cmp esi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142226997: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xd4;
    *(uint8_t*)0x7fff001fecbe = 0x8b;
    *(uint8_t*)0x7fff001fecbd = 0xa7;
    *(uint8_t*)0x7fff001fecbc = 0x7d;
    *(uint8_t*)0x7fff001fecbb = 0xfa;
    *(uint8_t*)0x7fff001fecba = 0x25;
    *(uint8_t*)0x7fff001fecb9 = 0x3e;
    *(uint64_t*)0x7fff001fecb8 = v6651;

    // 0x1422269a5: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x2b;
    *(uint8_t*)0x7fff001fecc6 = 0x74;
    *(uint8_t*)0x7fff001fecc5 = 0xd8;
    *(uint8_t*)0x7fff001fecc4 = 0x81;
    *(uint8_t*)0x7fff001fecc3 = 0x5;
    *(uint8_t*)0x7fff001fecc2 = 0xfa;
    *(uint8_t*)0x7fff001fecc1 = 0xae;
    *(uint64_t*)0x7fff001fecc0 = v6677;

    // 0x142226a1d: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142226a61: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6902;

    // 0x142226aa7: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142226b11: and r12d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t577;

    // 0x142226b15: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t578;
    *(uint8_t*)0x7fff001fed4e = t579;
    *(uint8_t*)0x7fff001fed4d = t580;
    *(uint8_t*)0x7fff001fed4c = t581;
    *(uint8_t*)0x7fff001fed4b = t582;
    *(uint8_t*)0x7fff001fed4a = t583;
    *(uint8_t*)0x7fff001fed49 = t584;
    *(uint64_t*)0x7fff001fed48 = v7114;

    // 0x142226b48: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7154;

    // 0x142226b7e: cmp r10, rcx
    *(bytes<0>*)<sym> = t585;

    // 0x142226b81: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t586;
    *(uint8_t*)0x7fff001fee2f = t586;

    // 0x142226bbe: cmp rax, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x142226bc5: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = t588;
    *(uint8_t*)0x7fff001fee2b = t588;

    // 0x142226c02: cmp r10, rax
    *(bytes<0>*)<sym> = t589;

    // 0x142226c11: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = v4137;
    *(uint8_t*)0x7fff001fecb6 = v4138;
    *(uint8_t*)0x7fff001fecb5 = v4139;
    *(uint8_t*)0x7fff001fecb4 = v4140;
    *(uint8_t*)0x7fff001fecb3 = v4141;
    *(uint8_t*)0x7fff001fecb2 = v4142;
    *(uint8_t*)0x7fff001fecb1 = v5066;
    *(uint64_t*)0x7fff001fecb0 = v7369;

    // 0x142226c27: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = v4137;
    *(uint8_t*)0x7fff001fecae = v4138;
    *(uint8_t*)0x7fff001fecad = v4139;
    *(uint8_t*)0x7fff001fecac = v4140;
    *(uint8_t*)0x7fff001fecab = v4141;
    *(uint8_t*)0x7fff001fecaa = v4142;
    *(uint8_t*)0x7fff001feca9 = v5066;
    *(uint64_t*)0x7fff001feca8 = v7386;

    // 0x142226c40: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = v4137;
    *(uint8_t*)0x7fff001fecce = v4138;
    *(uint8_t*)0x7fff001feccd = v4139;
    *(uint8_t*)0x7fff001feccc = v4140;
    *(uint8_t*)0x7fff001feccb = v4141;
    *(uint8_t*)0x7fff001fecca = v4142;
    *(uint8_t*)0x7fff001fecc9 = v5066;
    *(uint64_t*)0x7fff001fecc8 = v7403;

    // 0x142226c4f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = v4137;
    *(uint8_t*)0x7fff001fedb6 = v4138;
    *(uint8_t*)0x7fff001fedb5 = v4139;
    *(uint8_t*)0x7fff001fedb4 = v4140;
    *(uint8_t*)0x7fff001fedb3 = v4141;
    *(uint8_t*)0x7fff001fedb2 = v4142;
    *(uint8_t*)0x7fff001fedb1 = v5066;
    *(uint64_t*)0x7fff001fedb0 = v7418;

    // 0x142226c93: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t590;
    *(uint8_t*)0x7fff001fed9e = t591;
    *(uint8_t*)0x7fff001fed9d = t592;
    *(uint8_t*)0x7fff001fed9c = t593;
    *(uint8_t*)0x7fff001fed9b = t594;
    *(uint8_t*)0x7fff001fed9a = t595;
    *(uint8_t*)0x7fff001fed99 = t596;
    *(uint64_t*)0x7fff001fed98 = v7492;

    // 0x142226ca4: movzx eax, r11b
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x142226ca8: and eax, r13d
    *(bytes<0>*)<sym> = t599;

    // 0x142226cab: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t600;
    *(uint8_t*)0x7fff001fede6 = t601;
    *(uint8_t*)0x7fff001fede5 = t602;
    *(uint8_t*)0x7fff001fede4 = t603;
    *(uint8_t*)0x7fff001fede3 = t604;
    *(uint8_t*)0x7fff001fede2 = t605;
    *(uint8_t*)0x7fff001fede1 = t606;
    *(uint64_t*)0x7fff001fede0 = v7537;

    // 0x142226ceb: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t607;
    *(uint8_t*)0x7fff001fee26 = t608;
    *(uint8_t*)0x7fff001fee25 = t609;
    *(uint8_t*)0x7fff001fee24 = t610;
    *(uint8_t*)0x7fff001fee23 = t611;
    *(uint8_t*)0x7fff001fee22 = t612;
    *(uint8_t*)0x7fff001fee21 = t613;
    *(uint64_t*)0x7fff001fee20 = v7617;

    // 0x142226d5a: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t614;
    *(uint8_t*)0x7fff001fecd6 = t615;
    *(uint8_t*)0x7fff001fecd5 = t616;
    *(uint8_t*)0x7fff001fecd4 = t617;
    *(uint8_t*)0x7fff001fecd3 = t618;
    *(uint8_t*)0x7fff001fecd2 = t619;
    *(uint8_t*)0x7fff001fecd1 = t620;
    *(uint64_t*)0x7fff001fecd0 = v7744;

    // 0x142226d64: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t621;
    *(uint8_t*)0x7fff001fee2c = t621;

    // 0x142226da8: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t622;
    *(uint8_t*)0x7fff001fece6 = t623;
    *(uint8_t*)0x7fff001fece5 = t624;
    *(uint8_t*)0x7fff001fece4 = t625;
    *(uint8_t*)0x7fff001fece3 = t626;
    *(uint8_t*)0x7fff001fece2 = t627;
    *(uint8_t*)0x7fff001fece1 = t628;
    *(uint64_t*)0x7fff001fece0 = v7837;

    // 0x142226db5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7855;

    // 0x142226dc6: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = v4137;
    *(uint8_t*)0x7fff001fecee = v4138;
    *(uint8_t*)0x7fff001feced = v4139;
    *(uint8_t*)0x7fff001fecec = v4140;
    *(uint8_t*)0x7fff001feceb = v4141;
    *(uint8_t*)0x7fff001fecea = v4142;
    *(uint8_t*)0x7fff001fece9 = v5066;
    *(uint64_t*)0x7fff001fece8 = v7772;

    // 0x142226e04: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t629;
    *(uint8_t*)0x7fff001fecf6 = t630;
    *(uint8_t*)0x7fff001fecf5 = t631;
    *(uint8_t*)0x7fff001fecf4 = t632;
    *(uint8_t*)0x7fff001fecf3 = t633;
    *(uint8_t*)0x7fff001fecf2 = t634;
    *(uint8_t*)0x7fff001fecf1 = t635;
    *(uint64_t*)0x7fff001fecf0 = v7962;

    // 0x142226e0e: mov r8d, eax
    *(bytes<0>*)<sym> = t636;

    // 0x142226e11: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t637;
    *(uint32_t*)0x7fff001fed50 = t636;

    // 0x142226e46: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t638;
    *(uint8_t*)0x7fff001feda6 = t639;
    *(uint8_t*)0x7fff001feda5 = t640;
    *(uint8_t*)0x7fff001feda4 = t641;
    *(uint8_t*)0x7fff001feda3 = t642;
    *(uint8_t*)0x7fff001feda2 = t643;
    *(uint8_t*)0x7fff001feda1 = t644;
    *(uint64_t*)0x7fff001feda0 = v8043;

    // 0x142226e67: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8083;

    // 0x142226efa: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8254;

    // 0x142226f05: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t645;
    *(uint8_t*)0x7fff001fee26 = t646;
    *(uint8_t*)0x7fff001fee25 = t647;
    *(uint8_t*)0x7fff001fee24 = t648;
    *(uint8_t*)0x7fff001fee23 = t649;
    *(uint8_t*)0x7fff001fee22 = t650;
    *(uint8_t*)0x7fff001fee21 = t651;
    *(uint64_t*)0x7fff001fee20 = v8271;

    // 0x142226f19: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x148dae276affdc4;

    // 0x142226f20: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8314;

    // 0x142226f60: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb1a6d30d64d64bf3;

    // 0x142226f66: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142226fad: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x32b3c2715343d32;

    // 0x142226fb5: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x142227012: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t652;
    *(uint8_t*)0x7fff001fee26 = t653;
    *(uint8_t*)0x7fff001fee25 = t654;
    *(uint8_t*)0x7fff001fee24 = t655;
    *(uint8_t*)0x7fff001fee23 = t656;
    *(uint8_t*)0x7fff001fee22 = t657;
    *(uint8_t*)0x7fff001fee21 = t658;
    *(uint64_t*)0x7fff001fee20 = v8616;

    // 0x1422270a1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8753;

    // 0x1422270e2: movzx ecx, cl
    *(bytes<0>*)<sym> = t659;
    *(bytes<0>*)<sym> = t660;

    // 0x1422270e5: and ecx, 1
    *(bytes<0>*)<sym> = t661;

    // 0x1422270e8: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t662;
    *(uint8_t*)0x7fff001fecfe = t663;
    *(uint8_t*)0x7fff001fecfd = t664;
    *(uint8_t*)0x7fff001fecfc = t665;
    *(uint8_t*)0x7fff001fecfb = t666;
    *(uint8_t*)0x7fff001fecfa = t667;
    *(uint8_t*)0x7fff001fecf9 = t668;
    *(uint64_t*)0x7fff001fecf8 = v8876;

    // 0x1422270f5: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t669;
    *(uint8_t*)0x7fff001fed8e = t670;
    *(uint8_t*)0x7fff001fed8d = t671;
    *(uint8_t*)0x7fff001fed8c = t672;
    *(uint8_t*)0x7fff001fed8b = t673;
    *(uint8_t*)0x7fff001fed8a = t674;
    *(uint8_t*)0x7fff001fed89 = t675;
    *(uint64_t*)0x7fff001fed88 = v8673;

    // 0x1422270ff: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8595;

    // 0x142227149: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9007;

    // 0x142227170: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = v4137;
    *(uint8_t*)0x7fff001fedd6 = v4138;
    *(uint8_t*)0x7fff001fedd5 = v4139;
    *(uint8_t*)0x7fff001fedd4 = v4140;
    *(uint8_t*)0x7fff001fedd3 = v4141;
    *(uint8_t*)0x7fff001fedd2 = v4142;
    *(uint8_t*)0x7fff001fedd1 = v5066;
    *(uint64_t*)0x7fff001fedd0 = v9045;

    // 0x14222717f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t676;
    *(uint8_t*)0x7fff001fee46 = t677;
    *(uint8_t*)0x7fff001fee45 = t678;
    *(uint8_t*)0x7fff001fee44 = t679;
    *(uint8_t*)0x7fff001fee43 = t680;
    *(uint8_t*)0x7fff001fee42 = t681;
    *(uint8_t*)0x7fff001fee41 = t682;
    *(uint64_t*)0x7fff001fee40 = v9060;

    // 0x142227183: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t683;
    *(uint8_t*)0x7fff001fee4e = t684;
    *(uint8_t*)0x7fff001fee4d = t685;
    *(uint8_t*)0x7fff001fee4c = t686;
    *(uint8_t*)0x7fff001fee4b = t687;
    *(uint8_t*)0x7fff001fee4a = t688;
    *(uint8_t*)0x7fff001fee49 = t689;
    *(uint64_t*)0x7fff001fee48 = v8841;

    // 0x142227190: movzx edi, cl
    *(bytes<0>*)<sym> = t690;
    *(bytes<0>*)<sym> = t691;

    // 0x142227196: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t692;
    *(uint8_t*)0x7fff001fedce = t693;
    *(uint8_t*)0x7fff001fedcd = t694;
    *(uint8_t*)0x7fff001fedcc = t695;
    *(uint8_t*)0x7fff001fedcb = t696;
    *(uint8_t*)0x7fff001fedca = t697;
    *(uint8_t*)0x7fff001fedc9 = t698;
    *(uint64_t*)0x7fff001fedc8 = v9104;

    // 0x1422271a4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t699;
    *(uint8_t*)0x7fff001fed5e = t700;
    *(uint8_t*)0x7fff001fed5d = t701;
    *(uint8_t*)0x7fff001fed5c = t702;
    *(uint8_t*)0x7fff001fed5b = t703;
    *(uint8_t*)0x7fff001fed5a = t704;
    *(uint8_t*)0x7fff001fed59 = t705;
    *(uint64_t*)0x7fff001fed58 = v9128;

    // 0x1422271c3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t706;
    *(uint8_t*)0x7fff001fed66 = t707;
    *(uint8_t*)0x7fff001fed65 = t708;
    *(uint8_t*)0x7fff001fed64 = t709;
    *(uint8_t*)0x7fff001fed63 = t710;
    *(uint8_t*)0x7fff001fed62 = t711;
    *(uint8_t*)0x7fff001fed61 = t712;
    *(uint64_t*)0x7fff001fed60 = v9163;

    // 0x1422271df: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t713;
    *(uint8_t*)0x7fff001fee16 = t714;
    *(uint8_t*)0x7fff001fee15 = t715;
    *(uint8_t*)0x7fff001fee14 = t716;
    *(uint8_t*)0x7fff001fee13 = t717;
    *(uint8_t*)0x7fff001fee12 = t718;
    *(uint8_t*)0x7fff001fee11 = t719;
    *(uint64_t*)0x7fff001fee10 = v9198;

    // 0x142227202: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t720;
    *(uint8_t*)0x7fff001fed96 = t721;
    *(uint8_t*)0x7fff001fed95 = t722;
    *(uint8_t*)0x7fff001fed94 = t723;
    *(uint8_t*)0x7fff001fed93 = t724;
    *(uint8_t*)0x7fff001fed92 = t725;
    *(uint8_t*)0x7fff001fed91 = t726;
    *(uint64_t*)0x7fff001fed90 = v9229;

    // 0x1422272c8: movzx eax, al
    *(bytes<0>*)<sym> = t727;
    *(bytes<0>*)<sym> = t728;

    // 0x1422272d2: and eax, r10d
    *(bytes<0>*)<sym> = t729;

    // 0x1422272d8: or r10d, eax
    *(bytes<0>*)<sym> = t730;

    // 0x1422272f8: mov eax, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t636;

    // 0x14222732f: pshufd xmm0, xmm0, 0xee
    *(bytes<0>*)<sym> = t731;

    // 0x14222733c: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t732;
    *(uint8_t*)0x7fff001fee76 = t733;
    *(uint8_t*)0x7fff001fee75 = t734;
    *(uint8_t*)0x7fff001fee74 = t735;
    *(uint8_t*)0x7fff001fee73 = t736;
    *(uint8_t*)0x7fff001fee72 = t737;
    *(uint8_t*)0x7fff001fee71 = t738;
    *(uint64_t*)0x7fff001fee70 = v8974;

    // 0x142227362: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t739;
    *(uint8_t*)0x7fff001fee8e = t740;
    *(uint8_t*)0x7fff001fee8d = t741;
    *(uint8_t*)0x7fff001fee8c = t742;
    *(uint8_t*)0x7fff001fee8b = t743;
    *(uint8_t*)0x7fff001fee8a = t744;
    *(uint8_t*)0x7fff001fee89 = t745;
    *(uint64_t*)0x7fff001fee88 = v9643;

    // 0x1422273bf: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t746;
    *(uint8_t*)0x7fff001fee96 = t747;
    *(uint8_t*)0x7fff001fee95 = t748;
    *(uint8_t*)0x7fff001fee94 = t749;
    *(uint8_t*)0x7fff001fee93 = t750;
    *(uint8_t*)0x7fff001fee92 = t751;
    *(uint8_t*)0x7fff001fee91 = t752;
    *(uint64_t*)0x7fff001fee90 = v9767;

    // 0x1422273ce: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t753;
    *(uint8_t*)0x7fff001feece = t754;
    *(uint8_t*)0x7fff001feecd = t755;
    *(uint8_t*)0x7fff001feecc = t756;
    *(uint8_t*)0x7fff001feecb = t757;
    *(uint8_t*)0x7fff001feeca = t758;
    *(uint8_t*)0x7fff001feec9 = t759;
    *(uint64_t*)0x7fff001feec8 = v9796;

    // 0x1422273dc: mov qword ptr [r12 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t760;
    *(uint8_t*)0x7fff001feeee = t761;
    *(uint8_t*)0x7fff001feeed = t762;
    *(uint8_t*)0x7fff001feeec = t763;
    *(uint8_t*)0x7fff001feeeb = t764;
    *(uint8_t*)0x7fff001feeea = t765;
    *(uint8_t*)0x7fff001feee9 = t766;
    *(uint64_t*)0x7fff001feee8 = v9343;

    // 0x1422273e4: mov qword ptr [r12 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = t767;
    *(uint8_t*)0x7fff001fef1e = t768;
    *(uint8_t*)0x7fff001fef1d = t769;
    *(uint8_t*)0x7fff001fef1c = t770;
    *(uint8_t*)0x7fff001fef1b = t771;
    *(uint8_t*)0x7fff001fef1a = t772;
    *(uint8_t*)0x7fff001fef19 = t773;
    *(uint64_t*)0x7fff001fef18 = v9809;

    // 0x1422273ec: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = t774;
    *(uint8_t*)0x7fff001fef26 = t775;
    *(uint8_t*)0x7fff001fef25 = t776;
    *(uint8_t*)0x7fff001fef24 = t777;
    *(uint8_t*)0x7fff001fef23 = t778;
    *(uint8_t*)0x7fff001fef22 = t779;
    *(uint8_t*)0x7fff001fef21 = t780;
    *(uint64_t*)0x7fff001fef20 = v9817;

    // 0x1422273fb: imul eax, esi, 0x185337c9
    *(bytes<0>*)<sym> = t781;

    // 0x142227435: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9909;

    // 0x142227456: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t782;
    *(uint8_t*)0x7fff001fef66 = t783;
    *(uint8_t*)0x7fff001fef65 = t784;
    *(uint8_t*)0x7fff001fef64 = t785;
    *(uint8_t*)0x7fff001fef63 = t786;
    *(uint8_t*)0x7fff001fef62 = t787;
    *(uint8_t*)0x7fff001fef61 = t788;
    *(uint64_t*)0x7fff001fef60 = v9944;

    // 0x1422274e3: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t789;
    *(uint8_t*)0x7fff001fef96 = t790;
    *(uint8_t*)0x7fff001fef95 = t791;
    *(uint8_t*)0x7fff001fef94 = t792;
    *(uint8_t*)0x7fff001fef93 = t793;
    *(uint8_t*)0x7fff001fef92 = t794;
    *(uint8_t*)0x7fff001fef91 = t795;
    *(uint64_t*)0x7fff001fef90 = v10099;

    // 0x14222751c: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t796;
    *(uint8_t*)0x7fff001fef9e = t797;
    *(uint8_t*)0x7fff001fef9d = t798;
    *(uint8_t*)0x7fff001fef9c = t799;
    *(uint8_t*)0x7fff001fef9b = t800;
    *(uint8_t*)0x7fff001fef9a = t801;
    *(uint8_t*)0x7fff001fef99 = t802;
    *(uint64_t*)0x7fff001fef98 = v10154;

    // 0x1422275be: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t803;
    *(uint8_t*)0x7fff001fee16 = t804;
    *(uint8_t*)0x7fff001fee15 = t805;
    *(uint8_t*)0x7fff001fee14 = t806;
    *(uint8_t*)0x7fff001fee13 = t807;
    *(uint8_t*)0x7fff001fee12 = t808;
    *(uint8_t*)0x7fff001fee11 = t809;
    *(uint64_t*)0x7fff001fee10 = v10292;

    // 0x142227640: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t810;
    *(uint8_t*)0x7fff001fefb6 = t811;
    *(uint8_t*)0x7fff001fefb5 = t812;
    *(uint8_t*)0x7fff001fefb4 = t813;
    *(uint8_t*)0x7fff001fefb3 = t814;
    *(uint8_t*)0x7fff001fefb2 = t815;
    *(uint8_t*)0x7fff001fefb1 = t816;
    *(uint64_t*)0x7fff001fefb0 = v10457;

    // 0x142227672: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t817;
    *(uint8_t*)0x7fff001fefde = t818;
    *(uint8_t*)0x7fff001fefdd = t819;
    *(uint8_t*)0x7fff001fefdc = t820;
    *(uint8_t*)0x7fff001fefdb = t821;
    *(uint8_t*)0x7fff001fefda = t822;
    *(uint8_t*)0x7fff001fefd9 = t823;
    *(uint64_t*)0x7fff001fefd8 = v10524;

    // 0x142227695: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10554;

    // 0x1422276d0: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10609;

    // 0x1403cc5d2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xc5;
    *(uint64_t*)0x7fff001fee38 = 0x1403cc5d7;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t824;

    // 0x1403cc5df: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xc5;
    *(uint64_t*)0x7fff001feff8 = 0x1403cc5e3;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t825;
    *(uint8_t*)0x7fff001feff6 = t826;
    *(uint8_t*)0x7fff001feff5 = t827;
    *(uint8_t*)0x7fff001feff4 = t828;
    *(uint8_t*)0x7fff001feff3 = t829;
    *(uint8_t*)0x7fff001feff2 = t830;
    *(uint8_t*)0x7fff001feff1 = t831;
    *(uint64_t*)0x7fff001feff0 = v10784;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t832;
    *(uint8_t*)0x7fff001fefee = t833;
    *(uint8_t*)0x7fff001fefed = t834;
    *(uint8_t*)0x7fff001fefec = t835;
    *(uint8_t*)0x7fff001fefeb = t836;
    *(uint8_t*)0x7fff001fefea = t837;
    *(uint8_t*)0x7fff001fefe9 = t838;
    *(uint64_t*)0x7fff001fefe8 = v10817;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t839;
    *(uint8_t*)0x7fff001fefe6 = t840;
    *(uint8_t*)0x7fff001fefe5 = t841;
    *(uint8_t*)0x7fff001fefe4 = t842;
    *(uint8_t*)0x7fff001fefe3 = t843;
    *(uint8_t*)0x7fff001fefe2 = t844;
    *(uint8_t*)0x7fff001fefe1 = t845;
    *(uint64_t*)0x7fff001fefe0 = v10815;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;
```
