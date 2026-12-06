# Devirtualized pseudocode — chain driver_1403d397f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d397f` |
| seed | `0x7c78147447c867a1` |
| insns_emulated | `4000` |
| expected_insns | `1074` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1660` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1003 |
| raw mem_writes | 6944 |
| stmts after lifting | 7947 |
| constant-only writes before fold | 7032 |
| constant-only writes after fold  | 7032 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 6332 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1662
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3080 + v3027)
    t3 = (v3106 - v3087)
    t4 = (v3066 + v3108)
    t5 = (v3068 + v3108)
    t6 = (v3165 - v2863)
    t7 = (v3223 - v2863)
    t8 = (v3225 + v3216)
    t9 = (v3233 - v3261)
   t10 = (v3273 + v3265)
   t11 = (v3261 + v2863)
   t12 = (v2863 - v3027)
   t13 = (v3328 - v3310)
   t14 = (v3344 + v3336)
   t15 = (v3310 + v3027)
   t16 = (v3358 + v3354)
   t17 = (v4041 ^ v4039)
   t18 = (v4043 * v4039)
   t19 = (v4054 >> 0x3c)
   t20 = (v4063 >> 0x20)
   t21 = (v4065 >> (zext<64>(extract<7:0>(v4056)) & 0x3f))
   t22 = (v4081 ^ v4079)
   t23 = (v4083 * v4079)
   t24 = (v4094 >> 0x3c)
   t25 = (v4103 >> 0x20)
   t26 = (v4105 >> (zext<64>(extract<7:0>(v4096)) & 0x3f))
   t27 = (v4072 ^ v4050)
   t28 = (v4119 * v4039)
   t29 = (v4112 ^ v4090)
   t30 = (v4130 * v4079)
   t31 = (v4126 ^ v4137)
   t32 = (v4148 ^ v4141)
   t33 = (v4159 ^ v4157)
   t34 = (v4161 * v4157)
   t35 = (v4172 >> 0x3c)
   t36 = (v4181 >> 0x20)
   t37 = (v4183 >> (zext<64>(extract<7:0>(v4174)) & 0x3f))
   t38 = (v4190 ^ v4168)
   t39 = (v4197 * v4157)
   t40 = (v4204 ^ v4137)
   t41 = (v4215 ^ v4208)
   t42 = (v4226 ^ v4224)
   t43 = (v4239 * v4224)
   t44 = (v4250 >> 0x3c)
   t45 = (v4259 >> 0x20)
   t46 = (v4261 >> (zext<64>(extract<7:0>(v4252)) & 0x3f))
   t47 = (v4217 | v4150)
   t48 = (v4268 ^ v4246)
   t49 = (v4282 * v4224)
   t50 = (v4289 ^ v4137)
   t51 = (v4300 ^ v4293)
   t52 = (v4302 | v4275)
   t53 = concat(0x0, ((v4361 == 1) ? 0x1 : 0x0))
   t54 = (v3167 ^ v4365)
   t55 = (v4367 * v4365)
   t56 = (v4378 >> 0x3c)
   t57 = (v4387 >> 0x20)
   t58 = (v4389 >> (zext<64>(extract<7:0>(v4380)) & 0x3f))
   t59 = (v4396 ^ v4374)
   t60 = (v4421 * v4365)
   t61 = (v4428 ^ v4137)
   t62 = (v4455 + v4447)
   t63 = (v4469 ^ v4465)
   t64 = (v4471 * v4465)
   t65 = (v4482 >> 0x3c)
   t66 = (v4491 >> 0x20)
   t67 = (v4493 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
   t68 = (v4500 ^ v4478)
   t69 = (v4519 * v4465)
   t70 = (v4532 ^ v4530)
   t71 = (v4534 * v4530)
   t72 = (v4545 >> 0x3c)
   t73 = (v4554 >> 0x20)
   t74 = (v4556 >> (zext<64>(extract<7:0>(v4547)) & 0x3f))
   t75 = (v4563 ^ v4541)
   t76 = (v4570 * v4530)
   t77 = (v4577 ^ v4526)
   t78 = (v4590 ^ v4588)
   t79 = (v4594 * v4588)
   t80 = (v4605 >> 0x3c)
   t81 = (v4614 >> 0x20)
   t82 = (v4616 >> (zext<64>(extract<7:0>(v4607)) & 0x3f))
   t83 = (v4630 ^ v4581)
   t84 = (v4623 ^ v4601)
   t85 = (v4639 * v4588)
   t86 = (v4646 ^ v4526)
   t87 = (v4657 ^ v4650)
   t88 = (v4659 | v4632)
   t89 = concat(0x0, ((v4711 == 1) ? 0x1 : 0x0))
   t90 = (v4724 ^ v4722)
   t91 = (v4726 * v4722)
   t92 = (v4737 >> 0x3c)
   t93 = (v4746 >> 0x20)
   t94 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t95 = (v4755 ^ v4733)
   t96 = (v4762 * v4722)
   t97 = (v4769 ^ v4526)
   t98 = concat(0x0, ((v4788 == 1) ? 0x1 : 0x0))
   t99 = (v4816 ^ v4814)
  t100 = (v4818 * v4814)
  t101 = (v4829 >> 0x3c)
  t102 = (v4838 >> 0x20)
  t103 = (v4840 >> (zext<64>(extract<7:0>(v4831)) & 0x3f))
  t104 = (v4847 ^ v4825)
  t105 = (v4854 * v4814)
  t106 = (v4861 ^ v4526)
  t107 = (v4888 + v4880)
  t108 = (v5436 - v5438)
  t109 = (v5972 - v5990)
  t110 = (v6055 - v5990)
  t111 = (v6057 + v6048)
  t112 = (v6108 + v6100)
  t113 = (v6691 - v6683)
  t114 = (v6818 - v6825)
  t115 = (v6827 - v6812)
  t116 = (v6843 + v6835)
  t117 = (v6853 + v3167)
  t118 = (v6863 + v6825)
  t119 = (v6855 - v6812)
  t120 = (v6812 + v6865)
  t121 = zext<?>(v6986)
  t122 = zext<?>(v7005)
  t123 = zext<?>(v7015)
  t124 = zext<?>(v7024)
  t125 = zext<?>(v7029)
  t126 = zext<?>(v7037)
  t127 = zext<?>(v7045)
  t128 = (v7053 >> 0x18)
  t129 = zext<?>(v7062)
  t130 = zext<?>(v7065)
  t131 = concat(0x0, (((~(v7084) & ~(v7088)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v7111)
  t133 = zext<?>(v7120)
  t134 = concat(0x0, (((~(v7146) & ~(v7150)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v7156)
  t136 = zext<?>(v7166)
  t137 = zext<?>(v7177)
  t138 = zext<?>(v7186)
  t139 = (v7187 << 0x18)
  t140 = (v7046 | v7197)
  t141 = zext<?>(v7211)
  t142 = zext<?>(v7219)
  t143 = (v6982 >> 0x30)
  t144 = concat(0x0, (((~(v7243) & ~(v7247)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v7253)
  t146 = zext<?>(v7262)
  t147 = concat(0x0, ((v7285 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v7289)
  t149 = zext<?>(v7297)
  t150 = zext<?>(v7305)
  t151 = zext<?>(v7308)
  t152 = zext<?>(v7318)
  t153 = zext<?>(v7327)
  t154 = concat(0x0, ((v7350 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v7354)
  t156 = concat(0x0, (((~(v7371) & ~(v7375)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v7385)
  t158 = zext<?>(v7394)
  t159 = zext<?>(v7403)
  t160 = zext<?>(v7411)
  t161 = zext<?>(v7420)
  t162 = zext<?>(v7437)
  t163 = (v7204 & v7446)
  t164 = (v7438 << 0x30)
  t165 = (v7448 | v7455)
  t166 = (v7469 - v7462)
  t167 = (v7483 + v7462)
  t168 = (v7489 - v7496)
  t169 = (v7506 + v7498)
  t170 = (v7481 - v7520)
  t171 = (v7685 - v7496)
  t172 = (v7877 + v6865)
  t173 = (v7900 - v7462)
  t174 = (v7910 + v7462)
  t175 = (v7944 - v7942)
  t176 = (v7942 + v7956)
  t177 = (v7935 - v7960)
  t178 = (v7978 + v7968)
  t179 = (v7946 - v7992)
  t180 = -(v7976)
  t181 = extract<63:56>(v2048)
  t182 = extract<55:48>(v2048)
  t183 = extract<47:40>(v2048)
  t184 = extract<39:32>(v2048)
  t185 = extract<31:24>(v2048)
  t186 = extract<23:16>(v2048)
  t187 = extract<15:8>(v2048)
  t188 = extract<63:56>(v2050)
  t189 = extract<55:48>(v2050)
  t190 = extract<47:40>(v2050)
  t191 = extract<39:32>(v2050)
  t192 = extract<31:24>(v2050)
  t193 = extract<23:16>(v2050)
  t194 = extract<15:8>(v2050)
  t195 = extract<63:56>(v2054)
  t196 = extract<55:48>(v2054)
  t197 = extract<47:40>(v2054)
  t198 = extract<39:32>(v2054)
  t199 = extract<31:24>(v2054)
  t200 = extract<23:16>(v2054)
  t201 = extract<15:8>(v2054)
  t202 = extract<63:56>(v2058)
  t203 = extract<55:48>(v2058)
  t204 = extract<47:40>(v2058)
  t205 = extract<39:32>(v2058)
  t206 = extract<31:24>(v2058)
  t207 = extract<23:16>(v2058)
  t208 = extract<15:8>(v2058)
  t209 = extract<63:56>(v2056)
  t210 = extract<55:48>(v2056)
  t211 = extract<47:40>(v2056)
  t212 = extract<39:32>(v2056)
  t213 = extract<31:24>(v2056)
  t214 = extract<23:16>(v2056)
  t215 = extract<15:8>(v2056)
  t216 = extract<63:56>(v2051)
  t217 = extract<55:48>(v2051)
  t218 = extract<47:40>(v2051)
  t219 = extract<39:32>(v2051)
  t220 = extract<31:24>(v2051)
  t221 = extract<23:16>(v2051)
  t222 = extract<15:8>(v2051)
  t223 = extract<63:56>(v2053)
  t224 = extract<55:48>(v2053)
  t225 = extract<47:40>(v2053)
  t226 = extract<39:32>(v2053)
  t227 = extract<31:24>(v2053)
  t228 = extract<23:16>(v2053)
  t229 = extract<15:8>(v2053)
  t230 = extract<63:56>(v2055)
  t231 = extract<55:48>(v2055)
  t232 = extract<47:40>(v2055)
  t233 = extract<39:32>(v2055)
  t234 = extract<31:24>(v2055)
  t235 = extract<23:16>(v2055)
  t236 = extract<15:8>(v2055)
  t237 = extract<63:56>(v2057)
  t238 = extract<55:48>(v2057)
  t239 = extract<47:40>(v2057)
  t240 = extract<39:32>(v2057)
  t241 = extract<31:24>(v2057)
  t242 = extract<23:16>(v2057)
  t243 = extract<15:8>(v2057)
  t244 = extract<63:56>(v2403)
  t245 = extract<55:48>(v2403)
  t246 = extract<47:40>(v2403)
  t247 = extract<39:32>(v2403)
  t248 = extract<31:24>(v2403)
  t249 = extract<23:16>(v2403)
  t250 = extract<15:8>(v2403)
  t251 = extract<63:56>(v2059)
  t252 = extract<55:48>(v2059)
  t253 = extract<47:40>(v2059)
  t254 = extract<39:32>(v2059)
  t255 = extract<31:24>(v2059)
  t256 = extract<23:16>(v2059)
  t257 = extract<15:8>(v2059)
  t258 = extract<63:56>(v2049)
  t259 = extract<55:48>(v2049)
  t260 = extract<47:40>(v2049)
  t261 = extract<39:32>(v2049)
  t262 = extract<31:24>(v2049)
  t263 = extract<23:16>(v2049)
  t264 = extract<15:8>(v2049)
  t265 = extract<63:56>(v2805)
  t266 = extract<55:48>(v2805)
  t267 = extract<47:40>(v2805)
  t268 = extract<39:32>(v2805)
  t269 = extract<31:24>(v2805)
  t270 = extract<23:16>(v2805)
  t271 = extract<15:8>(v2805)
  t272 = extract<63:56>(v2988)
  t273 = extract<55:48>(v2988)
  t274 = extract<47:40>(v2988)
  t275 = extract<39:32>(v2988)
  t276 = extract<31:24>(v2988)
  t277 = extract<23:16>(v2988)
  t278 = extract<15:8>(v2988)
  t279 = extract<63:56>(v3014)
  t280 = extract<55:48>(v3014)
  t281 = extract<47:40>(v3014)
  t282 = extract<39:32>(v3014)
  t283 = extract<31:24>(v3014)
  t284 = extract<23:16>(v3014)
  t285 = extract<15:8>(v3014)
  t286 = extract<63:56>(v3029)
  t287 = extract<55:48>(v3029)
  t288 = extract<47:40>(v3029)
  t289 = extract<39:32>(v3029)
  t290 = extract<31:24>(v3029)
  t291 = extract<23:16>(v3029)
  t292 = extract<15:8>(v3029)
  t293 = extract<63:56>(v3042)
  t294 = extract<55:48>(v3042)
  t295 = extract<47:40>(v3042)
  t296 = extract<39:32>(v3042)
  t297 = extract<31:24>(v3042)
  t298 = extract<23:16>(v3042)
  t299 = extract<15:8>(v3042)
  t300 = extract<63:56>(v3087)
  t301 = extract<55:48>(v3087)
  t302 = extract<47:40>(v3087)
  t303 = extract<39:32>(v3087)
  t304 = extract<31:24>(v3087)
  t305 = extract<23:16>(v3087)
  t306 = extract<15:8>(v3087)
  t307 = extract<63:56>(v3108)
  t308 = extract<55:48>(v3108)
  t309 = extract<47:40>(v3108)
  t310 = extract<39:32>(v3108)
  t311 = extract<31:24>(v3108)
  t312 = extract<23:16>(v3108)
  t313 = extract<15:8>(v3108)
  t314 = extract<63:56>(v3127)
  t315 = extract<55:48>(v3127)
  t316 = extract<47:40>(v3127)
  t317 = extract<39:32>(v3127)
  t318 = extract<31:24>(v3127)
  t319 = extract<23:16>(v3127)
  t320 = extract<15:8>(v3127)
  t321 = extract<63:56>(v3146)
  t322 = extract<55:48>(v3146)
  t323 = extract<47:40>(v3146)
  t324 = extract<39:32>(v3146)
  t325 = extract<31:24>(v3146)
  t326 = extract<23:16>(v3146)
  t327 = extract<15:8>(v3146)
  t328 = extract<63:56>(v3027)
  t329 = extract<55:48>(v3027)
  t330 = extract<47:40>(v3027)
  t331 = extract<39:32>(v3027)
  t332 = extract<31:24>(v3027)
  t333 = extract<23:16>(v3027)
  t334 = extract<15:8>(v3027)
  t335 = extract<63:56>(v3366)
  t336 = extract<55:48>(v3366)
  t337 = extract<47:40>(v3366)
  t338 = extract<39:32>(v3366)
  t339 = extract<31:24>(v3366)
  t340 = extract<23:16>(v3366)
  t341 = extract<15:8>(v3366)
  t342 = extract<63:56>(v3167)
  t343 = extract<55:48>(v3167)
  t344 = extract<47:40>(v3167)
  t345 = extract<39:32>(v3167)
  t346 = extract<31:24>(v3167)
  t347 = extract<23:16>(v3167)
  t348 = extract<15:8>(v3167)
  t349 = (v4773 - v4780)
  t350 = extract<63:56>(v5440)
  t351 = extract<55:48>(v5440)
  t352 = extract<47:40>(v5440)
  t353 = extract<39:32>(v5440)
  t354 = extract<31:24>(v5440)
  t355 = extract<23:16>(v5440)
  t356 = extract<15:8>(v5440)
  t357 = extract<63:56>(v5990)
  t358 = extract<55:48>(v5990)
  t359 = extract<47:40>(v5990)
  t360 = extract<39:32>(v5990)
  t361 = extract<31:24>(v5990)
  t362 = extract<23:16>(v5990)
  t363 = extract<15:8>(v5990)
  t364 = extract<63:56>(v6428)
  t365 = extract<55:48>(v6428)
  t366 = extract<47:40>(v6428)
  t367 = extract<39:32>(v6428)
  t368 = extract<31:24>(v6428)
  t369 = extract<23:16>(v6428)
  t370 = extract<15:8>(v6428)
  t371 = extract<63:56>(v6751)
  t372 = extract<55:48>(v6751)
  t373 = extract<47:40>(v6751)
  t374 = extract<39:32>(v6751)
  t375 = extract<31:24>(v6751)
  t376 = extract<23:16>(v6751)
  t377 = extract<15:8>(v6751)
  t378 = extract<63:56>(v6865)
  t379 = extract<55:48>(v6865)
  t380 = extract<47:40>(v6865)
  t381 = extract<39:32>(v6865)
  t382 = extract<31:24>(v6865)
  t383 = extract<23:16>(v6865)
  t384 = extract<15:8>(v6865)
  t385 = (0xff8c87a2 + extract<31:0>(v6982))
  t386 = (0xff8c87a2 | extract<31:0>(v6982))
  t387 = (v6986 - v7005)
  t388 = extract<31:0>(v6982)
  t389 = (v7024 & 0xffffff)
  t390 = (v6986 & 0xffffff)
  t391 = (v7015 & 0xffffff)
  t392 = extract<31:0>(v7055)
  t393 = (v7062 & 0xffffff)
  t394 = (v7029 - v7037)
  t395 = (v7111 + extract<31:0>(v7090))
  t396 = (v7045 - v7037)
  t397 = (0xffbc8397 | extract<31:0>(v7055))
  t398 = (v7120 + 0xffbc8397)
  t399 = (v7166 - extract<31:0>(v7152))
  t400 = (v7177 - v7156)
  t401 = (v7166 & 0xffffff)
  t402 = (v7186 & 0xffffff)
  t403 = (v7065 - v7211)
  t404 = extract<31:0>(v7090)
  t405 = (v7253 & 0xffffff)
  t406 = (v7262 - 0x437c69)
  t407 = (extract<31:0>(v7287) & extract<31:0>(v7090))
  t408 = (v7289 | extract<31:0>(v7249))
  t409 = extract<31:0>(v7227)
  t410 = (v7305 | 0x7e01)
  t411 = (v7156 + extract<31:0>(v7152))
  t412 = -(v7318)
  t413 = (v7327 & 0xffffff)
  t414 = (extract<31:0>(v7352) & extract<31:0>(v7152))
  t415 = (v7219 - v7211)
  t416 = (v7385 + 0x7e01)
  t417 = (extract<31:0>(v7383) | v7354)
  t418 = (v7403 + v7308)
  t419 = (v7394 + v7297)
  t420 = (v7420 - v7411)
  t421 = extract<63:56>(v7659)
  t422 = extract<55:48>(v7659)
  t423 = extract<47:40>(v7659)
  t424 = extract<39:32>(v7659)
  t425 = extract<31:24>(v7659)
  t426 = extract<23:16>(v7659)
  t427 = extract<15:8>(v7659)
  t428 = extract<63:56>(v6964)
  t429 = extract<55:48>(v6964)
  t430 = extract<47:40>(v6964)
  t431 = extract<39:32>(v6964)
  t432 = extract<31:24>(v6964)
  t433 = extract<23:16>(v6964)
  t434 = extract<15:8>(v6964)
  t435 = extract<63:56>(v7753)
  t436 = extract<55:48>(v7753)
  t437 = extract<47:40>(v7753)
  t438 = extract<39:32>(v7753)
  t439 = extract<31:24>(v7753)
  t440 = extract<23:16>(v7753)
  t441 = extract<15:8>(v7753)
  t442 = extract<63:56>(v7881)
  t443 = extract<55:48>(v7881)
  t444 = extract<47:40>(v7881)
  t445 = extract<39:32>(v7881)
  t446 = extract<31:24>(v7881)
  t447 = extract<23:16>(v7881)
  t448 = extract<15:8>(v7881)
  t449 = extract<63:56>(v7914)
  t450 = extract<55:48>(v7914)
  t451 = extract<47:40>(v7914)
  t452 = extract<39:32>(v7914)
  t453 = extract<31:24>(v7914)
  t454 = extract<23:16>(v7914)
  t455 = extract<15:8>(v7914)
  t456 = extract<63:56>(v8058)
  t457 = extract<55:48>(v8058)
  t458 = extract<47:40>(v8058)
  t459 = extract<39:32>(v8058)
  t460 = extract<31:24>(v8058)
  t461 = extract<23:16>(v8058)
  t462 = extract<15:8>(v8058)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140193e27: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14060c607: mov rbp, rsp
    rbp = v2770;

    // 0x14060c611: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14060c61c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14060c62e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14060c63a: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14060c659: mov rdx, r8
    rdx = v2863;

    // 0x14060c694: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x14060c6a6: setb bl
    rbx = t1;

    // 0x14060c6a9: or bl, r13b
    rbx = t1;

    // 0x14060c6af: imul rsi, r9
    rsi = v2877;

    // 0x14060c6b3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14060c6ce: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14060c6dd: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14060c6e9: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14060c6f8: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14060c700: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14060c70c: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14060c722: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14060c727: mov r15, qword ptr [r12 + 0x100]
    r15 = v2055;

    // 0x14060c747: mov r11, r10
    r11 = v2844;

    // 0x14060c74d: add rsi, rdx
    rsi = t2;

    // 0x14060c761: sub rax, rsi
    rax = t3;

    // 0x14060c76b: add rcx, rax
    rcx = t4;

    // 0x14060c775: add r15, rax
    r15 = t5;

    // 0x14060c77f: mov r10, rdi
    r10 = v2923;

    // 0x14060c782: mov r12, rdi
    r12 = v2923;

    // 0x14060c785: sub r10, r8
    r10 = t6;

    // 0x14060c7a8: mov r15, r11
    r15 = v3078;

    // 0x14060c7be: mov r11, rdx
    r11 = v3027;

    // 0x14060c7c1: sub r11, r8
    r11 = t7;

    // 0x14060c7c4: add r11, r9
    r11 = t8;

    // 0x14060c7d2: imul r10, r9
    r10 = v3169;

    // 0x14060c7d6: sub r11, r10
    r11 = t9;

    // 0x14060c7e3: add rbx, r11
    rbx = t10;

    // 0x14060c7e6: add r10, r8
    r10 = t11;

    // 0x14060c809: sub r8, rdx
    r8 = t12;

    // 0x14060c80c: sub r8, rax
    r8 = t13;

    // 0x14060c819: add r10, r8
    r10 = t14;

    // 0x14060c81c: imul r10, r9
    r10 = v3346;

    // 0x14060c820: add rax, rdx
    rax = t15;

    // 0x14060c823: add rax, r10
    rax = t16;

    // 0x14060c85b: add rax, r8
    rax = v3387;

    // 0x14060c88f: sub r8, r10
    r8 = v3473;

    // 0x14060c8a3: add rax, r10
    rax = v3499;

    // 0x14060c8aa: add rax, r11
    rax = v3507;

    // 0x14060c8c1: mov r8, rbx
    r8 = v3295;

    // 0x14060c8c4: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2950;

    // 0x14060c8de: imul r10, r9
    r10 = v3569;

    // 0x14060c8ef: mov rdi, r15
    rdi = v3206;

    // 0x14060c91c: add rax, r9
    rax = v3644;

    // 0x14060c930: mov rax, qword ptr [rbp - 0x38]
    rax = v3001;

    // 0x14060c934: mov r10, rax
    r10 = v3669;

    // 0x14060c937: xor r10, r8
    r10 = v3667;

    // 0x14060c93e: mov rcx, r10
    rcx = v3680;

    // 0x14060c945: mov r9, r10
    r9 = v3680;

    // 0x14060c959: mov rbx, rax
    rbx = v3669;

    // 0x14060c95c: xor rbx, r11
    rbx = v3709;

    // 0x14060c963: mov rcx, rbx
    rcx = v3720;

    // 0x14060c96a: mov r14, rbx
    r14 = v3720;

    // 0x14060c98c: mov r11, rax
    r11 = v3669;

    // 0x14060c98f: xor r11, r10
    r11 = v3771;

    // 0x14060c996: mov rcx, r11
    rcx = v3782;

    // 0x14060c99d: mov r8, r11
    r8 = v3782;

    // 0x14060c9bb: mov r11, rax
    r11 = v3669;

    // 0x14060c9be: xor r11, r10
    r11 = v3829;

    // 0x14060c9c5: mov rcx, r11
    rcx = v3840;

    // 0x14060c9cc: mov rbx, r11
    rbx = v3840;

    // 0x14060ca23: mov r11, rax
    r11 = v3669;

    // 0x14060ca26: xor r11, r10
    r11 = v3949;

    // 0x14060ca2d: mov rcx, r11
    rcx = v3960;

    // 0x14060ca34: mov r14, r11
    r14 = v3960;

    // 0x14060ca70: mov rbx, r12
    rbx = v3167;

    // 0x14060ca73: xor rbx, r10
    rbx = t17;

    // 0x14060ca76: imul rbx, r10
    rbx = t18;

    // 0x14060ca7a: mov rcx, rbx
    rcx = v4050;

    // 0x14060ca7d: shr rcx, 0x3c
    rcx = t19;

    // 0x14060ca81: mov r11, rbx
    r11 = v4050;

    // 0x14060ca84: shr r11, 0x20
    r11 = t20;

    // 0x14060ca88: shr r11, cl
    r11 = t21;

    // 0x14060ca95: mov r15, r12
    r15 = v3167;

    // 0x14060ca98: xor r15, r14
    r15 = t22;

    // 0x14060ca9b: imul r15, r14
    r15 = t23;

    // 0x14060ca9f: mov rcx, r15
    rcx = v4090;

    // 0x14060caa2: shr rcx, 0x3c
    rcx = t24;

    // 0x14060caa6: mov r9, r15
    r9 = v4090;

    // 0x14060caa9: shr r9, 0x20
    r9 = t25;

    // 0x14060caad: shr r9, cl
    r9 = t26;

    // 0x14060cab0: xor r11, rbx
    r11 = t27;

    // 0x14060cab3: imul r11, r10
    r11 = t28;

    // 0x14060cab7: xor r9, r15
    r9 = t29;

    // 0x14060caba: imul r9, r14
    r9 = t30;

    // 0x14060cabe: xor r11, r9
    r11 = t31;

    // 0x14060cacb: xor r10, r11
    r10 = t32;

    // 0x14060cad8: mov rbx, r12
    rbx = v3167;

    // 0x14060cadb: xor rbx, r11
    rbx = t33;

    // 0x14060cade: imul rbx, r11
    rbx = t34;

    // 0x14060cae2: mov rcx, rbx
    rcx = v4168;

    // 0x14060cae5: shr rcx, 0x3c
    rcx = t35;

    // 0x14060cae9: mov r14, rbx
    r14 = v4168;

    // 0x14060caec: shr r14, 0x20
    r14 = t36;

    // 0x14060caf0: shr r14, cl
    r14 = t37;

    // 0x14060caf3: xor r14, rbx
    r14 = t38;

    // 0x14060caf6: imul r14, r11
    r14 = t39;

    // 0x14060cafa: xor r14, r9
    r14 = t40;

    // 0x14060cb07: xor r11, r14
    r11 = t41;

    // 0x14060cb14: mov r14, r12
    r14 = v3167;

    // 0x14060cb1e: xor r14, rbx
    r14 = t42;

    // 0x14060cb21: imul r14, rbx
    r14 = t43;

    // 0x14060cb25: mov rcx, r14
    rcx = v4246;

    // 0x14060cb28: shr rcx, 0x3c
    rcx = t44;

    // 0x14060cb2c: mov r15, r14
    r15 = v4246;

    // 0x14060cb2f: shr r15, 0x20
    r15 = t45;

    // 0x14060cb33: shr r15, cl
    r15 = t46;

    // 0x14060cb36: or r11, r10
    r11 = t47;

    // 0x14060cb39: xor r15, r14
    r15 = t48;

    // 0x14060cb3c: imul r15, rbx
    r15 = t49;

    // 0x14060cb40: xor r15, r9
    r15 = t50;

    // 0x14060cb4d: xor rcx, r15
    rcx = t51;

    // 0x14060cb63: sub r10, r8
    r10 = v4322;

    // 0x14060cb76: or rcx, r11
    rcx = t52;

    // 0x14060cb79: sete al
    rax = t53;

    // 0x14060cb86: xor r12, r11
    r12 = t54;

    // 0x14060cb89: imul r12, r11
    r12 = t55;

    // 0x14060cb8d: mov rcx, r12
    rcx = v4374;

    // 0x14060cb90: shr rcx, 0x3c
    rcx = t56;

    // 0x14060cb94: mov r14, r12
    r14 = v4374;

    // 0x14060cb97: shr r14, 0x20
    r14 = t57;

    // 0x14060cb9b: shr r14, cl
    r14 = t58;

    // 0x14060cba4: xor r14, r12
    r14 = t59;

    // 0x14060cba7: imul r14, r11
    r14 = t60;

    // 0x14060cbab: xor r14, r9
    r14 = t61;

    // 0x14060cbae: add r10, r8
    r10 = v4309;

    // 0x14060cbb1: sub r14, r10
    r14 = v4432;

    // 0x14060cbbe: add rsi, r14
    rsi = t62;

    // 0x14060cbcb: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3029;

    // 0x14060cbcf: mov r11, rbx
    r11 = v4467;

    // 0x14060cbd2: xor r11, r8
    r11 = t63;

    // 0x14060cbd5: imul r11, r8
    r11 = t64;

    // 0x14060cbd9: mov rcx, r11
    rcx = v4478;

    // 0x14060cbdc: shr rcx, 0x3c
    rcx = t65;

    // 0x14060cbe0: mov r9, r11
    r9 = v4478;

    // 0x14060cbe3: shr r9, 0x20
    r9 = t66;

    // 0x14060cbe7: shr r9, cl
    r9 = t67;

    // 0x14060cbee: add rsi, r10
    rsi = v4439;

    // 0x14060cbf1: xor r9, r11
    r9 = t68;

    // 0x14060cbf4: imul r9, r8
    r9 = t69;

    // 0x14060cc02: mov r11, rbx
    r11 = v4467;

    // 0x14060cc05: xor r11, r10
    r11 = t70;

    // 0x14060cc08: imul r11, r10
    r11 = t71;

    // 0x14060cc0c: mov rcx, r11
    rcx = v4541;

    // 0x14060cc0f: shr rcx, 0x3c
    rcx = t72;

    // 0x14060cc13: mov r8, r11
    r8 = v4541;

    // 0x14060cc16: shr r8, 0x20
    r8 = t73;

    // 0x14060cc1a: shr r8, cl
    r8 = t74;

    // 0x14060cc1d: xor r8, r11
    r8 = t75;

    // 0x14060cc20: imul r8, r10
    r8 = t76;

    // 0x14060cc24: xor r8, r9
    r8 = t77;

    // 0x14060cc31: mov r11, rbx
    r11 = v4467;

    // 0x14060cc34: mov rdx, rbx
    rdx = v4467;

    // 0x14060cc37: xor r11, r10
    r11 = t78;

    // 0x14060cc3a: imul r11, r10
    r11 = t79;

    // 0x14060cc3e: mov rcx, r11
    rcx = v4601;

    // 0x14060cc41: shr rcx, 0x3c
    rcx = t80;

    // 0x14060cc45: mov rbx, r11
    rbx = v4601;

    // 0x14060cc48: shr rbx, 0x20
    rbx = t81;

    // 0x14060cc4c: shr rbx, cl
    rbx = t82;

    // 0x14060cc59: xor rcx, r8
    rcx = t83;

    // 0x14060cc5c: xor rbx, r11
    rbx = t84;

    // 0x14060cc5f: imul rbx, r10
    rbx = t85;

    // 0x14060cc63: xor rbx, r9
    rbx = t86;

    // 0x14060cc70: xor r10, rbx
    r10 = t87;

    // 0x14060cc73: mov r11, qword ptr [rbp - 0x20]
    r11 = v2921;

    // 0x14060cc7d: mov r12, rdi
    r12 = v3590;

    // 0x14060cc8a: sub r8, rsi
    r8 = v4679;

    // 0x14060cc98: or r10, rcx
    r10 = t88;

    // 0x14060cc9b: sete bl
    rbx = t89;

    // 0x14060ccab: mov r10, rdx
    r10 = v4592;

    // 0x14060ccae: xor r10, rdi
    r10 = t90;

    // 0x14060ccb1: imul r10, rdi
    r10 = t91;

    // 0x14060ccb5: mov rcx, r10
    rcx = v4733;

    // 0x14060ccb8: shr rcx, 0x3c
    rcx = t92;

    // 0x14060ccbc: mov r11, r10
    r11 = v4733;

    // 0x14060ccbf: shr r11, 0x20
    r11 = t93;

    // 0x14060ccc3: shr r11, cl
    r11 = t94;

    // 0x14060ccc6: xor r11, r10
    r11 = t95;

    // 0x14060ccc9: imul r11, rdi
    r11 = t96;

    // 0x14060cccd: xor r11, r9
    r11 = t97;

    // 0x14060cce2: sete al
    rax = t98;

    // 0x14060ccf8: mov r10, rdx
    r10 = v4592;

    // 0x14060ccfb: xor r10, rdi
    r10 = t99;

    // 0x14060ccfe: imul r10, rdi
    r10 = t100;

    // 0x14060cd02: mov rcx, r10
    rcx = v4825;

    // 0x14060cd05: shr rcx, 0x3c
    rcx = t101;

    // 0x14060cd09: mov r11, r10
    r11 = v4825;

    // 0x14060cd0c: shr r11, 0x20
    r11 = t102;

    // 0x14060cd10: shr r11, cl
    r11 = t103;

    // 0x14060cd13: xor r11, r10
    r11 = t104;

    // 0x14060cd16: imul r11, rdi
    r11 = t105;

    // 0x14060cd1a: xor r11, r9
    r11 = t106;

    // 0x14060cd1d: sub r11, rsi
    r11 = v4865;

    // 0x14060cd20: sub r11, r8
    r11 = v4872;

    // 0x14060cd2d: add rdi, r11
    rdi = t107;

    // 0x14060cd3a: mov r15, qword ptr [rbp - 0x90]
    r15 = v3295;

    // 0x14060cd41: mov r11, r15
    r11 = v4900;

    // 0x14060cd44: xor r11, r10
    r11 = v4898;

    // 0x14060cd4b: mov rcx, r11
    rcx = v4911;

    // 0x14060cd52: mov r9, r11
    r9 = v4911;

    // 0x14060cd69: mov r14, r15
    r14 = v4900;

    // 0x14060cd6c: xor r14, rbx
    r14 = v4947;

    // 0x14060cd73: mov rcx, r14
    rcx = v4958;

    // 0x14060cd7a: mov r11, r14
    r11 = v4958;

    // 0x14060cd9c: mov rbx, r15
    rbx = v4900;

    // 0x14060cd9f: xor rbx, r10
    rbx = v5009;

    // 0x14060cda6: mov rcx, rbx
    rcx = v5020;

    // 0x14060cdad: mov r14, rbx
    r14 = v5020;

    // 0x14060cdb4: shr r14, cl
    r14 = v5035;

    // 0x14060cde9: add r10, rsi
    r10 = v4511;

    // 0x14060cdf6: sub r11, r10
    r11 = v5108;

    // 0x14060ce1b: mov rax, r15
    rax = v4900;

    // 0x14060ce1e: mov r14, r15
    r14 = v4900;

    // 0x14060ce21: xor r14, rdx
    r14 = v5151;

    // 0x14060ce28: mov rcx, r14
    rcx = v5164;

    // 0x14060ce2f: mov r15, r14
    r15 = v5164;

    // 0x14060ce36: shr r15, cl
    r15 = v5179;

    // 0x14060ce5d: mov r15, rdx
    r15 = v5227;

    // 0x14060ce6e: mov rbx, rax
    rbx = v5153;

    // 0x14060ce71: xor rbx, rdx
    rbx = v5247;

    // 0x14060ce78: mov rcx, rbx
    rcx = v5258;

    // 0x14060ce7f: mov r14, rbx
    r14 = v5258;

    // 0x14060ce93: sub r14, rsi
    r14 = v5298;

    // 0x14060ce96: sub r14, r8
    r14 = v5305;

    // 0x14060ce99: sub r14, rdi
    r14 = v5313;

    // 0x14060ce9c: sub r14, r11
    r14 = v5321;

    // 0x14060ceac: add r10, qword ptr [rbp - 0xb0]
    r10 = v2792;

    // 0x14060ceb3: add r10, r11
    r10 = v5347;

    // 0x14060cec7: add rax, rcx
    rax = v5365;

    // 0x14060cece: mov rax, qword ptr [rbp - 0x38]
    rax = v3001;

    // 0x14060ced2: mov rcx, rax
    rcx = v5396;

    // 0x14060cf02: add r9, rdx
    r9 = v5409;

    // 0x14060cf05: mov rax, qword ptr [rbp - 0x10]
    rax = v2805;

    // 0x14060cf09: mov r13, qword ptr [rbp - 0x48]
    r13 = v3029;

    // 0x14060cf0d: sub rax, r13
    rax = t108;

    // 0x14060cf14: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4021;

    // 0x14060cf5b: mov rdi, r9
    rdi = v5428;

    // 0x14060cf62: mov rdx, r9
    rdx = v5428;

    // 0x14060cf65: mov r10, r9
    r10 = v5428;

    // 0x14060cfb9: mov r8, r9
    r8 = v5677;

    // 0x14060cfc6: mov r8, r10
    r8 = v5575;

    // 0x14060cfd0: mov r12, r10
    r12 = v5575;

    // 0x14060d007: mov r11, rax
    r11 = v5800;

    // 0x14060d061: mov rax, rcx
    rax = v5701;

    // 0x14060d077: lea rdi, [rsi + r13]
    rdi = v5438;

    // 0x14060d07b: sub rax, rdi
    rax = t109;

    // 0x14060d08d: add rsi, rax
    rsi = v6011;

    // 0x14060d090: mov r8, rax
    r8 = v6011;

    // 0x14060d09a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5440;

    // 0x14060d09e: sub rdx, rsi
    rdx = v6036;

    // 0x14060d0af: mov rax, qword ptr [rbp - 0x18]
    rax = v3027;

    // 0x14060d0b3: sub rax, rdi
    rax = t110;

    // 0x14060d0b6: add rax, rcx
    rax = t111;

    // 0x14060d0b9: mov rcx, rdx
    rcx = v6038;

    // 0x14060d0c1: sub rax, rcx
    rax = v6065;

    // 0x14060d0c4: mov rsi, rcx
    rsi = v6075;

    // 0x14060d0cb: sub rax, r8
    rax = v6079;

    // 0x14060d0d8: add rcx, rax
    rcx = t112;

    // 0x14060d0e7: sub rdx, rsi
    rdx = v6038;

    // 0x14060d0ea: sub rdx, rcx
    rdx = v6133;

    // 0x14060d0ed: mov r13, rdx
    r13 = v6141;

    // 0x14060d0f5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3001;

    // 0x14060d0f9: mov r10, rdx
    r10 = v6153;

    // 0x14060d0ff: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2818;

    // 0x14060d103: mov r9, rcx
    r9 = v6164;

    // 0x14060d117: mov r11, r10
    r11 = v6157;

    // 0x14060d11e: mov rax, rdx
    rax = v6182;

    // 0x14060d125: mov r8, rax
    r8 = v6211;

    // 0x14060d12c: add r8, r11
    r8 = v6205;

    // 0x14060d12f: mov rdi, r10
    rdi = v6157;

    // 0x14060d136: mov rbx, rdi
    rbx = v6234;

    // 0x14060d13d: add rbx, r8
    rbx = v6224;

    // 0x14060d14a: mov rsi, rbx
    rsi = v6247;

    // 0x14060d150: add rsi, rsi
    rsi = v6259;

    // 0x14060d153: add r14, rbx
    r14 = v6255;

    // 0x14060d156: mov r15, rbx
    r15 = v6247;

    // 0x14060d160: mov r12, r14
    r12 = v6274;

    // 0x14060d163: sub r14, rsi
    r14 = v6274;

    // 0x14060d16f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5227;

    // 0x14060d173: or rsi, qword ptr [rbp - 0x88]
    rsi = v5118;

    // 0x14060d17e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4677;

    // 0x14060d1c9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3014;

    // 0x14060d1d0: mov r15, qword ptr [rbp - 0x138]
    r15 = v3366;

    // 0x14060d1df: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3001;

    // 0x14060d1eb: mov r9, qword ptr [rbp - 0x40]
    r9 = v2818;

    // 0x14060d1f7: mov r12, r9
    r12 = v6469;

    // 0x14060d1fa: mov r9, rsi
    r9 = v6368;

    // 0x14060d267: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6011;

    // 0x14060d26e: mov r8, qword ptr [rbp - 0x18]
    r8 = v6075;

    // 0x14060d276: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5990;

    // 0x14060d27d: add rax, rdx
    rax = v6671;

    // 0x14060d280: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6305;

    // 0x14060d284: add rax, rdi
    rax = v6673;

    // 0x14060d287: mov rcx, r9
    rcx = v6658;

    // 0x14060d28a: sub rcx, rax
    rcx = t113;

    // 0x14060d28d: mov rax, r8
    rax = v6667;

    // 0x14060d290: add rax, rdx
    rax = v6671;

    // 0x14060d293: add rax, rsi
    rax = v6703;

    // 0x14060d296: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6118;

    // 0x14060d29d: sub rcx, rdx
    rcx = v6693;

    // 0x14060d2a0: add rax, rdx
    rax = v6711;

    // 0x14060d2a3: add rax, rdi
    rax = v6729;

    // 0x14060d2a6: mov r11, qword ptr [rbp - 0x70]
    r11 = v6322;

    // 0x14060d2ae: add rax, rcx
    rax = v6737;

    // 0x14060d2b5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4677;

    // 0x14060d2c6: or rcx, qword ptr [rbp - 0x28]
    rcx = v6785;

    // 0x14060d2ce: mov r8, qword ptr [rbp - 0x150]
    r8 = v3127;

    // 0x14060d2d5: imul rcx, r8
    rcx = v6810;

    // 0x14060d2e6: mov r10, qword ptr [rbp - 0x158]
    r10 = v3087;

    // 0x14060d2ed: sub rsi, r10
    rsi = t114;

    // 0x14060d2f0: sub rsi, rcx
    rsi = t115;

    // 0x14060d2fd: add rdx, rsi
    rdx = t116;

    // 0x14060d300: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3108;

    // 0x14060d307: add rdi, qword ptr [rbp - 0x130]
    rdi = t117;

    // 0x14060d318: add rbx, r10
    rbx = t118;

    // 0x14060d31f: mov r14, qword ptr [rbp - 0x50]
    r14 = v4689;

    // 0x14060d327: mov rsi, r8
    rsi = v6810;

    // 0x14060d32d: sub rsi, rdx
    rsi = v6892;

    // 0x14060d330: sub rdi, rcx
    rdi = t119;

    // 0x14060d333: sub rdi, rdx
    rdi = v6908;

    // 0x14060d336: add rcx, rbx
    rcx = t120;

    // 0x14060d339: add rcx, rdx
    rcx = v6924;

    // 0x14060d341: sub rdi, rsi
    rdi = v6916;

    // 0x14060d344: add rcx, rsi
    rcx = v6932;

    // 0x14060d34b: add rcx, rdi
    rcx = v6952;

    // 0x14060d34e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5575;

    // 0x14060d358: mov rax, qword ptr [rbp - 0x48]
    rax = v3029;

    // 0x14060d362: add r13d, eax
    r13 = t121;

    // 0x14060d365: add r13d, edx
    r13 = t121;

    // 0x14060d36b: or edx, eax
    rdx = t122;

    // 0x14060d36d: mov edi, r13d
    rdi = t121;

    // 0x14060d370: sub r13d, edx
    r13 = t123;

    // 0x14060d373: mov edx, eax
    rdx = t124;

    // 0x14060d37a: and edx, esi
    rdx = t125;

    // 0x14060d37c: and edi, esi
    rdi = t126;

    // 0x14060d37e: and r13d, esi
    r13 = t127;

    // 0x14060d381: mov r8, rax
    r8 = v6982;

    // 0x14060d384: shr r8, 0x18
    r8 = t128;

    // 0x14060d388: mov ebx, r8d
    rbx = t129;

    // 0x14060d38b: and ebx, esi
    rbx = t130;

    // 0x14060d397: seta sil
    rsi = t131;

    // 0x14060d3a5: mov r10, qword ptr [rbp - 0x148]
    r10 = v3519;

    // 0x14060d3ac: mov r11, qword ptr [rbp - 0x140]
    r11 = v3648;

    // 0x14060d3b7: mov r11, qword ptr [rbp - 0x110]
    r11 = v5618;

    // 0x14060d3be: add r11d, r8d
    r11 = t132;

    // 0x14060d3c1: add r11d, esi
    r11 = t133;

    // 0x14060d3c4: sub r11d, dword ptr [rbp - 0x58]
    r11 = t133;

    // 0x14060d3cd: seta dl
    rdx = t134;

    // 0x14060d3d0: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5677;

    // 0x14060d3d7: or r12d, r8d
    r12 = t135;

    // 0x14060d3df: add r11d, edi
    r11 = t136;

    // 0x14060d3e2: mov edi, r11d
    rdi = t136;

    // 0x14060d3e5: sub r11d, edx
    r11 = t137;

    // 0x14060d3e8: sub r11d, r12d
    r11 = t138;

    // 0x14060d3eb: mov r10d, r11d
    r10 = t138;

    // 0x14060d3ee: shl r11, 0x18
    r11 = t139;

    // 0x14060d3f2: or r13, r11
    r13 = t140;

    // 0x14060d3f5: and edi, r15d
    rdi = t141;

    // 0x14060d3f8: and r10d, r15d
    r10 = t142;

    // 0x14060d3fb: shr rax, 0x30
    rax = t143;

    // 0x14060d404: seta r11b
    r11 = t144;

    // 0x14060d408: mov rbx, qword ptr [rbp - 0x118]
    rbx = v5656;

    // 0x14060d40f: add ebx, esi
    rbx = t145;

    // 0x14060d411: and ebx, r15d
    rbx = t146;

    // 0x14060d414: mov r15, rbx
    r15 = v7263;

    // 0x14060d420: sete bl
    rbx = t147;

    // 0x14060d423: and ebx, esi
    rbx = t148;

    // 0x14060d425: or ebx, r11d
    rbx = t149;

    // 0x14060d428: mov esi, eax
    rsi = t150;

    // 0x14060d42a: or esi, dword ptr [rbp - 0xf0]
    rsi = t151;

    // 0x14060d430: mov r11, r12
    r11 = v7157;

    // 0x14060d433: add r11d, edx
    r11 = t152;

    // 0x14060d436: neg r11d
    r11 = t153;

    // 0x14060d439: mov r15, r11
    r15 = v7328;

    // 0x14060d446: sete r11b
    r11 = t154;

    // 0x14060d44a: and r11d, edx
    r11 = t155;

    // 0x14060d452: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5800;

    // 0x14060d459: mov r10, qword ptr [rbp - 0x100]
    r10 = v5897;

    // 0x14060d464: seta dl
    rdx = t156;

    // 0x14060d467: add edi, eax
    rdi = t157;

    // 0x14060d469: add edi, 0x7e01
    rdi = t158;

    // 0x14060d46f: or edx, r11d
    rdx = t159;

    // 0x14060d472: add edx, esi
    rdx = t160;

    // 0x14060d474: add edi, ebx
    rdi = t161;

    // 0x14060d476: sub edi, dword ptr [rbp - 0x64]
    rdi = t161;

    // 0x14060d479: sub edi, edx
    rdi = t162;

    // 0x14060d485: and r13, rdx
    r13 = t163;

    // 0x14060d488: shl rdi, 0x30
    rdi = t164;

    // 0x14060d48c: or r13, rdi
    r13 = t165;

    // 0x14060d48f: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2988;

    // 0x14060d496: sub rdx, r13
    rdx = t166;

    // 0x14060d499: mov rdi, rdx
    rdi = v7471;

    // 0x14060d49c: mov r15, rdx
    r15 = v7471;

    // 0x14060d49f: imul rdi, qword ptr [rbp - 0x10]
    rdi = v7479;

    // 0x14060d4b2: lea rsi, [rdi + r13]
    rsi = t167;

    // 0x14060d4b6: sub r8, rsi
    r8 = t168;

    // 0x14060d4c3: add rdx, r8
    rdx = t169;

    // 0x14060d4ca: add rdi, rdx
    rdi = v7483;

    // 0x14060d4cd: sub r15, rdi
    r15 = t170;

    // 0x14060d4d0: mov rax, qword ptr [rbp - 0xe0]
    rax = v6247;

    // 0x14060d4de: add rax, rax
    rax = v7540;

    // 0x14060d4e1: sub rdi, rax
    rdi = v7538;

    // 0x14060d4ea: add r10, rdi
    r10 = v7563;

    // 0x14060d503: mov rdi, r10
    rdi = v7565;

    // 0x14060d509: mov rax, qword ptr [rbp - 0x20]
    rax = v4796;

    // 0x14060d511: lea r8, [rsi + rdx]
    r8 = v7496;

    // 0x14060d515: add r8, r15
    r8 = v7608;

    // 0x14060d518: mov rbx, r10
    rbx = v7565;

    // 0x14060d52e: mov r10, qword ptr [rbp - 0x80]
    r10 = v5377;

    // 0x14060d532: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x14060d53d: mov r10, qword ptr [rbp - 0x18]
    r10 = v6751;

    // 0x14060d559: sub rdi, rsi
    rdi = t171;

    // 0x14060d560: add rdi, r14
    rdi = v7708;

    // 0x14060d563: sub rdi, rdx
    rdi = v7723;

    // 0x14060d566: sub rdi, r15
    rdi = v7731;

    // 0x14060d569: mov r14, qword ptr [rbp - 0x70]
    r14 = v6322;

    // 0x14060d571: add rdi, r8
    rdi = v7610;

    // 0x14060d57c: mov r8, qword ptr [rbp - 0x50]
    r8 = v4689;

    // 0x14060d580: mov rcx, r8
    rcx = v7772;

    // 0x14060d583: or rcx, rax
    rcx = v7602;

    // 0x14060d586: mov r10, rax
    r10 = v7602;

    // 0x14060d589: mov r15, qword ptr [rbp - 0x10]
    r15 = v6792;

    // 0x14060d58d: or rcx, r15
    rcx = v7785;

    // 0x14060d590: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3001;

    // 0x14060d594: mov rax, qword ptr [rbp - 0x128]
    rax = v5972;

    // 0x14060d59e: imul rsi, rcx
    rsi = v7798;

    // 0x14060d5ac: add r9, rsi
    r9 = v7806;

    // 0x14060d5ba: mov r11, qword ptr [rbp - 0x88]
    r11 = v5118;

    // 0x14060d5c1: or rcx, r11
    rcx = v7787;

    // 0x14060d5c4: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5227;

    // 0x14060d5c8: or rcx, rbx
    rcx = v7859;

    // 0x14060d5cb: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3146;

    // 0x14060d5d2: imul rdx, rcx
    rdx = v7875;

    // 0x14060d5d6: add rdx, qword ptr [rbp - 0x40]
    rdx = t172;

    // 0x14060d5e2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3029;

    // 0x14060d5e6: sub rdx, r13
    rdx = t173;

    // 0x14060d5e9: imul rdx, rcx
    rdx = v7902;

    // 0x14060d5ed: add rdx, r13
    rdx = t174;

    // 0x14060d606: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3014;

    // 0x14060d60d: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3042;

    // 0x14060d614: sub rdi, rdx
    rdi = t175;

    // 0x14060d617: mov rax, r15
    rax = v7785;

    // 0x14060d61a: imul rax, rdi
    rax = v7946;

    // 0x14060d61e: add rdx, rax
    rdx = t176;

    // 0x14060d621: sub rcx, rdx
    rcx = t177;

    // 0x14060d624: mov rsi, rdx
    rsi = v7960;

    // 0x14060d631: add rdx, rcx
    rdx = t178;

    // 0x14060d638: add rax, rdx
    rax = v7956;

    // 0x14060d63b: sub rdi, rax
    rdi = t179;

    // 0x14060d642: mov rax, qword ptr [rbp - 0x90]
    rax = v3295;

    // 0x14060d649: sub rax, rsi
    rax = t180;

    // 0x14060d64c: sub rax, rdx
    rax = v8014;

    // 0x14060d64f: sub rax, rdi
    rax = v8022;

    // 0x14060d656: add rdx, rsi
    rdx = v7976;

    // 0x14060d659: add rdx, rdi
    rdx = v8042;

    // 0x14060d65c: add rdx, rax
    rdx = v8050;

    // 0x14060d6a3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4021;

    // 0x14060d6c6: add rcx, rdx
    rcx = v8133;

    // 0x14060d6d1: sub rdx, rcx
    rdx = v8129;

    // 0x14060d6de: add rsi, rdx
    rsi = v8155;

    // 0x14060d6e6: sub rdx, rsi
    rdx = v8147;

    // 0x14060d6f3: add rdi, rdx
    rdi = v8177;

    // 0x14060d6fa: sub rdx, rdi
    rdx = v8169;

    // 0x14060d707: add r8, rdx
    r8 = v8199;

    // 0x14060d70e: sub rdx, r8
    rdx = v8191;

    // 0x14060d71b: add r9, rdx
    r9 = v8221;

    // 0x14060d722: sub rdx, r9
    rdx = v8213;

    // 0x14060d72f: add r10, rdx
    r10 = v8243;

    // 0x14060d736: add rax, qword ptr [rbp - 0xa8]
    rax = v2950;

    // 0x14060d73d: add rax, rcx
    rax = v8257;

    // 0x14060d740: add rax, rsi
    rax = v8265;

    // 0x14060d743: add rax, rdi
    rax = v8273;

    // 0x14060d746: add rax, r8
    rax = v8281;

    // 0x14060d749: add rax, r9
    rax = v8289;

    // 0x14060d74c: add rax, r10
    rax = v8297;

    // 0x14060d767: pop rbp
    rbp = v2057;

    // 0x14040c248: mov rsp, r12
    rsp = v7646;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7659;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6964;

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
    r9 = v7753;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7838;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7881;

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
    rdi = v7914;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8058;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040c258: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t181;
    *(uint8_t*)0x7fff001fee4e = t182;
    *(uint8_t*)0x7fff001fee4d = t183;
    *(uint8_t*)0x7fff001fee4c = t184;
    *(uint8_t*)0x7fff001fee4b = t185;
    *(uint8_t*)0x7fff001fee4a = t186;
    *(uint8_t*)0x7fff001fee49 = t187;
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
    *(uint8_t*)0x7fff001fee77 = t188;
    *(uint8_t*)0x7fff001fee76 = t189;
    *(uint8_t*)0x7fff001fee75 = t190;
    *(uint8_t*)0x7fff001fee74 = t191;
    *(uint8_t*)0x7fff001fee73 = t192;
    *(uint8_t*)0x7fff001fee72 = t193;
    *(uint8_t*)0x7fff001fee71 = t194;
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
    *(uint8_t*)0x7fff001fee97 = t195;
    *(uint8_t*)0x7fff001fee96 = t196;
    *(uint8_t*)0x7fff001fee95 = t197;
    *(uint8_t*)0x7fff001fee94 = t198;
    *(uint8_t*)0x7fff001fee93 = t199;
    *(uint8_t*)0x7fff001fee92 = t200;
    *(uint8_t*)0x7fff001fee91 = t201;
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
    *(uint8_t*)0x7fff001feecf = t202;
    *(uint8_t*)0x7fff001feece = t203;
    *(uint8_t*)0x7fff001feecd = t204;
    *(uint8_t*)0x7fff001feecc = t205;
    *(uint8_t*)0x7fff001feecb = t206;
    *(uint8_t*)0x7fff001feeca = t207;
    *(uint8_t*)0x7fff001feec9 = t208;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t209;
    *(uint8_t*)0x7fff001fee26 = t210;
    *(uint8_t*)0x7fff001fee25 = t211;
    *(uint8_t*)0x7fff001fee24 = t212;
    *(uint8_t*)0x7fff001fee23 = t213;
    *(uint8_t*)0x7fff001fee22 = t214;
    *(uint8_t*)0x7fff001fee21 = t215;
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
    *(uint8_t*)0x7fff001fef2f = t216;
    *(uint8_t*)0x7fff001fef2e = t217;
    *(uint8_t*)0x7fff001fef2d = t218;
    *(uint8_t*)0x7fff001fef2c = t219;
    *(uint8_t*)0x7fff001fef2b = t220;
    *(uint8_t*)0x7fff001fef2a = t221;
    *(uint8_t*)0x7fff001fef29 = t222;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t223;
    *(uint8_t*)0x7fff001fef3e = t224;
    *(uint8_t*)0x7fff001fef3d = t225;
    *(uint8_t*)0x7fff001fef3c = t226;
    *(uint8_t*)0x7fff001fef3b = t227;
    *(uint8_t*)0x7fff001fef3a = t228;
    *(uint8_t*)0x7fff001fef39 = t229;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t230;
    *(uint8_t*)0x7fff001fef46 = t231;
    *(uint8_t*)0x7fff001fef45 = t232;
    *(uint8_t*)0x7fff001fef44 = t233;
    *(uint8_t*)0x7fff001fef43 = t234;
    *(uint8_t*)0x7fff001fef42 = t235;
    *(uint8_t*)0x7fff001fef41 = t236;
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
    *(uint8_t*)0x7fff001fef67 = t237;
    *(uint8_t*)0x7fff001fef66 = t238;
    *(uint8_t*)0x7fff001fef65 = t239;
    *(uint8_t*)0x7fff001fef64 = t240;
    *(uint8_t*)0x7fff001fef63 = t241;
    *(uint8_t*)0x7fff001fef62 = t242;
    *(uint8_t*)0x7fff001fef61 = t243;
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
    *(uint8_t*)0x7fff001fef97 = t244;
    *(uint8_t*)0x7fff001fef96 = t245;
    *(uint8_t*)0x7fff001fef95 = t246;
    *(uint8_t*)0x7fff001fef94 = t247;
    *(uint8_t*)0x7fff001fef93 = t248;
    *(uint8_t*)0x7fff001fef92 = t249;
    *(uint8_t*)0x7fff001fef91 = t250;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t251;
    *(uint8_t*)0x7fff001fef9e = t252;
    *(uint8_t*)0x7fff001fef9d = t253;
    *(uint8_t*)0x7fff001fef9c = t254;
    *(uint8_t*)0x7fff001fef9b = t255;
    *(uint8_t*)0x7fff001fef9a = t256;
    *(uint8_t*)0x7fff001fef99 = t257;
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
    *(uint8_t*)0x7fff001fefb7 = t258;
    *(uint8_t*)0x7fff001fefb6 = t259;
    *(uint8_t*)0x7fff001fefb5 = t260;
    *(uint8_t*)0x7fff001fefb4 = t261;
    *(uint8_t*)0x7fff001fefb3 = t262;
    *(uint8_t*)0x7fff001fefb2 = t263;
    *(uint8_t*)0x7fff001fefb1 = t264;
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

    // 0x1403d3996: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140193e38: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140193e49: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14060c606: push rbp
    *(uint8_t*)0x7fff001fee37 = t237;
    *(uint8_t*)0x7fff001fee36 = t238;
    *(uint8_t*)0x7fff001fee35 = t239;
    *(uint8_t*)0x7fff001fee34 = t240;
    *(uint8_t*)0x7fff001fee33 = t241;
    *(uint8_t*)0x7fff001fee32 = t242;
    *(uint8_t*)0x7fff001fee31 = t243;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14060c615: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x1;
    *(uint8_t*)0x7fff001fed86 = 0xdd;
    *(uint8_t*)0x7fff001fed85 = 0x56;
    *(uint8_t*)0x7fff001fed84 = 0x5d;
    *(uint8_t*)0x7fff001fed83 = 0xef;
    *(uint8_t*)0x7fff001fed82 = 0x9f;
    *(uint8_t*)0x7fff001fed81 = 0xeb;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x14060c621: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t265;
    *(uint8_t*)0x7fff001fee26 = t266;
    *(uint8_t*)0x7fff001fee25 = t267;
    *(uint8_t*)0x7fff001fee24 = t268;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x14060c62a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x14060c636: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x14060c679: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x6b82bfc68085c33a;

    // 0x14060c68d: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xc42034673fd86606;

    // 0x14060c6a3: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xc42034673fd86605;

    // 0x14060c6bb: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2950;

    // 0x14060c6d6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t272;
    *(uint8_t*)0x7fff001fecc6 = t273;
    *(uint8_t*)0x7fff001fecc5 = t274;
    *(uint8_t*)0x7fff001fecc4 = t275;
    *(uint8_t*)0x7fff001fecc3 = t276;
    *(uint8_t*)0x7fff001fecc2 = t277;
    *(uint8_t*)0x7fff001fecc1 = t278;
    *(uint64_t*)0x7fff001fecc0 = v2988;

    // 0x14060c6e5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3001;

    // 0x14060c6f1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t279;
    *(uint8_t*)0x7fff001fed7e = t280;
    *(uint8_t*)0x7fff001fed7d = t281;
    *(uint8_t*)0x7fff001fed7c = t282;
    *(uint8_t*)0x7fff001fed7b = t283;
    *(uint8_t*)0x7fff001fed7a = t284;
    *(uint8_t*)0x7fff001fed79 = t285;
    *(uint64_t*)0x7fff001fed78 = v3014;

    // 0x14060c708: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t286;
    *(uint8_t*)0x7fff001fedee = t287;
    *(uint8_t*)0x7fff001feded = t288;
    *(uint8_t*)0x7fff001fedec = t289;
    *(uint8_t*)0x7fff001fedeb = t290;
    *(uint8_t*)0x7fff001fedea = t291;
    *(uint8_t*)0x7fff001fede9 = t292;
    *(uint64_t*)0x7fff001fede8 = v3029;

    // 0x14060c714: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t293;
    *(uint8_t*)0x7fff001fecb6 = t294;
    *(uint8_t*)0x7fff001fecb5 = t295;
    *(uint8_t*)0x7fff001fecb4 = t296;
    *(uint8_t*)0x7fff001fecb3 = t297;
    *(uint8_t*)0x7fff001fecb2 = t298;
    *(uint8_t*)0x7fff001fecb1 = t299;
    *(uint64_t*)0x7fff001fecb0 = v3042;

    // 0x14060c71b: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x14060c750: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t300;
    *(uint8_t*)0x7fff001fecde = t301;
    *(uint8_t*)0x7fff001fecdd = t302;
    *(uint8_t*)0x7fff001fecdc = t303;
    *(uint8_t*)0x7fff001fecdb = t304;
    *(uint8_t*)0x7fff001fecda = t305;
    *(uint8_t*)0x7fff001fecd9 = t306;
    *(uint64_t*)0x7fff001fecd8 = v3087;

    // 0x14060c764: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t307;
    *(uint8_t*)0x7fff001fecd6 = t308;
    *(uint8_t*)0x7fff001fecd5 = t309;
    *(uint8_t*)0x7fff001fecd4 = t310;
    *(uint8_t*)0x7fff001fecd3 = t311;
    *(uint8_t*)0x7fff001fecd2 = t312;
    *(uint8_t*)0x7fff001fecd1 = t313;
    *(uint64_t*)0x7fff001fecd0 = v3108;

    // 0x14060c76e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t314;
    *(uint8_t*)0x7fff001fece6 = t315;
    *(uint8_t*)0x7fff001fece5 = t316;
    *(uint8_t*)0x7fff001fece4 = t317;
    *(uint8_t*)0x7fff001fece3 = t318;
    *(uint8_t*)0x7fff001fece2 = t319;
    *(uint8_t*)0x7fff001fece1 = t320;
    *(uint64_t*)0x7fff001fece0 = v3127;

    // 0x14060c778: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = t321;
    *(uint8_t*)0x7fff001fecbe = t322;
    *(uint8_t*)0x7fff001fecbd = t323;
    *(uint8_t*)0x7fff001fecbc = t324;
    *(uint8_t*)0x7fff001fecbb = t325;
    *(uint8_t*)0x7fff001fecba = t326;
    *(uint8_t*)0x7fff001fecb9 = t327;
    *(uint64_t*)0x7fff001fecb8 = v3146;

    // 0x14060c794: cmp r11, r9
    *(bytes<0>*)<sym> = 0xea2dd1ad1825e6e8;

    // 0x14060c7a5: cmp r11, r9
    *(bytes<0>*)<sym> = 0xea2dd1ad1825e6e7;

    // 0x14060c7ae: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14060c7c7: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2921;

    // 0x14060c7f1: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3295;

    // 0x14060c805: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t328;
    *(uint8_t*)0x7fff001fee1e = t329;
    *(uint8_t*)0x7fff001fee1d = t330;
    *(uint8_t*)0x7fff001fee1c = t331;
    *(uint8_t*)0x7fff001fee1b = t332;
    *(uint8_t*)0x7fff001fee1a = t333;
    *(uint8_t*)0x7fff001fee19 = t334;
    *(uint64_t*)0x7fff001fee18 = v3027;

    // 0x14060c826: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t335;
    *(uint8_t*)0x7fff001fecfe = t336;
    *(uint8_t*)0x7fff001fecfd = t337;
    *(uint8_t*)0x7fff001fecfc = t338;
    *(uint8_t*)0x7fff001fecfb = t339;
    *(uint8_t*)0x7fff001fecfa = t340;
    *(uint8_t*)0x7fff001fecf9 = t341;
    *(uint64_t*)0x7fff001fecf8 = v3366;

    // 0x14060c8ad: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x30;
    *(uint8_t*)0x7fff001fecee = 0x2f;
    *(uint8_t*)0x7fff001feced = 0x86;
    *(uint8_t*)0x7fff001fecec = 0xbc;
    *(uint8_t*)0x7fff001feceb = 0xfa;
    *(uint8_t*)0x7fff001fecea = 0x48;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3519;

    // 0x14060c91f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3648;

    // 0x14060c9fd: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x3;
    *(uint8_t*)0x7fff001fecce = 0x34;
    *(uint8_t*)0x7fff001feccd = 0x96;
    *(uint8_t*)0x7fff001feccc = 0x12;
    *(uint8_t*)0x7fff001feccb = 0x63;
    *(uint8_t*)0x7fff001fecca = 0xbc;
    *(uint8_t*)0x7fff001fecc9 = 0x5d;
    *(uint64_t*)0x7fff001fecc8 = v3905;

    // 0x14060ca52: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4916884a6aa2b5e4;

    // 0x14060ca5f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4021;

    // 0x14060cb17: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t342;
    *(uint8_t*)0x7fff001fed06 = t343;
    *(uint8_t*)0x7fff001fed05 = t344;
    *(uint8_t*)0x7fff001fed04 = t345;
    *(uint8_t*)0x7fff001fed03 = t346;
    *(uint8_t*)0x7fff001fed02 = t347;
    *(uint8_t*)0x7fff001fed01 = t348;
    *(uint64_t*)0x7fff001fed00 = v3167;

    // 0x14060cb69: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4332;

    // 0x14060cba0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4403;

    // 0x14060cc90: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4689;

    // 0x14060ccda: cmp r11, rcx
    *(bytes<0>*)<sym> = t349;

    // 0x14060ccea: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4796;

    // 0x14060cdfd: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5118;

    // 0x14060ce4d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5142856c9e87f519;

    // 0x14060ce60: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5227;

    // 0x14060ceca: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xf1;
    *(uint8_t*)0x7fff001fedb6 = 0x41;
    *(uint8_t*)0x7fff001fedb5 = 0xc8;
    *(uint8_t*)0x7fff001fedb4 = 0x84;
    *(uint8_t*)0x7fff001fedb3 = 0x88;
    *(uint8_t*)0x7fff001fedb2 = 0x62;
    *(uint8_t*)0x7fff001fedb1 = 0x86;
    *(uint64_t*)0x7fff001fedb0 = v5377;

    // 0x14060cf10: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t350;
    *(uint8_t*)0x7fff001fee26 = t351;
    *(uint8_t*)0x7fff001fee25 = t352;
    *(uint8_t*)0x7fff001fee24 = t353;
    *(uint8_t*)0x7fff001fee23 = t354;
    *(uint8_t*)0x7fff001fee22 = t355;
    *(uint8_t*)0x7fff001fee21 = t356;
    *(uint64_t*)0x7fff001fee20 = v5440;

    // 0x14060cf1f: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x4b;
    *(uint8_t*)0x7fff001fee06 = 0xcc;
    *(uint8_t*)0x7fff001fee05 = 0x31;
    *(uint8_t*)0x7fff001fee04 = 0x32;
    *(uint8_t*)0x7fff001fee03 = 0xec;
    *(uint8_t*)0x7fff001fee02 = 0x2b;
    *(uint8_t*)0x7fff001fee01 = 0x66;
    *(uint64_t*)0x7fff001fee00 = v4677;

    // 0x14060cf3a: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x14060cf53: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0x8c;
    *(uint8_t*)0x7fff001fedd1 = 0x87;
    *(uint8_t*)0x7fff001fedd0 = 0xa2;
    *(uint32_t*)0x7fff001fedd0 = 0xff8c87a2;

    // 0x14060cf74: cmp r8d, 0x8c87a2
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060cf86: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5618;

    // 0x14060cf90: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060cf9d: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5656;

    // 0x14060cfad: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xbc;
    *(uint8_t*)0x7fff001fed39 = 0x83;
    *(uint64_t*)0x7fff001fed38 = v5677;

    // 0x14060cfc9: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5575;

    // 0x14060cfec: cmp r10d, 0xbc8397
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060cff9: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060d00a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5800;

    // 0x14060d011: mov dword ptr [rbp - 0x58], r15d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x14060d01c: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060d02b: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060d033: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x14060d039: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5897;

    // 0x14060d04c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x7e;
    *(uint64_t*)0x7fff001fed40 = v5926;

    // 0x14060d070: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x7;
    *(uint64_t*)0x7fff001fed08 = v5972;

    // 0x14060d07e: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t357;
    *(uint8_t*)0x7fff001fed5e = t358;
    *(uint8_t*)0x7fff001fed5d = t359;
    *(uint8_t*)0x7fff001fed5c = t360;
    *(uint8_t*)0x7fff001fed5b = t361;
    *(uint8_t*)0x7fff001fed5a = t362;
    *(uint8_t*)0x7fff001fed59 = t363;
    *(uint64_t*)0x7fff001fed58 = v5990;

    // 0x14060d093: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6011;

    // 0x14060d0c7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6075;

    // 0x14060d0e0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6118;

    // 0x14060d159: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6247;

    // 0x14060d16b: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v6305;

    // 0x14060d17a: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6322;

    // 0x14060d1a7: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x3;
    *(uint8_t*)0x7fff001fed73 = 0x97;
    *(uint8_t*)0x7fff001fed72 = 0x8c;
    *(uint8_t*)0x7fff001fed71 = 0x87;
    *(uint64_t*)0x7fff001fed70 = v6377;

    // 0x14060d1b4: cmp r14, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060d1bb: mov dword ptr [rbp - 0x54], r15d
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x14060d1d7: mov qword ptr [r13 + r15], r12
    *(uint8_t*)0x7fff001fecaf = t364;
    *(uint8_t*)0x7fff001fecae = t365;
    *(uint8_t*)0x7fff001fecad = t366;
    *(uint8_t*)0x7fff001fecac = t367;
    *(uint8_t*)0x7fff001fecab = t368;
    *(uint8_t*)0x7fff001fecaa = t369;
    *(uint8_t*)0x7fff001feca9 = t370;
    *(uint64_t*)0x7fff001feca8 = v6428;

    // 0x14060d20c: cmp r11, r8
    *(bytes<0>*)<sym> = v6205;

    // 0x14060d21d: cmp rsi, r8
    *(bytes<0>*)<sym> = v6368;

    // 0x14060d247: cmp qword ptr [rbp - 0xc0], rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060d2b1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t371;
    *(uint8_t*)0x7fff001fee1e = t372;
    *(uint8_t*)0x7fff001fee1d = t373;
    *(uint8_t*)0x7fff001fee1c = t374;
    *(uint8_t*)0x7fff001fee1b = t375;
    *(uint8_t*)0x7fff001fee1a = t376;
    *(uint8_t*)0x7fff001fee19 = t377;
    *(uint64_t*)0x7fff001fee18 = v6751;

    // 0x14060d2ca: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6792;

    // 0x14060d31b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t378;
    *(uint8_t*)0x7fff001fedf6 = t379;
    *(uint8_t*)0x7fff001fedf5 = t380;
    *(uint8_t*)0x7fff001fedf4 = t381;
    *(uint8_t*)0x7fff001fedf3 = t382;
    *(uint8_t*)0x7fff001fedf2 = t383;
    *(uint8_t*)0x7fff001fedf1 = t384;
    *(uint64_t*)0x7fff001fedf0 = v6865;

    // 0x14060d362: add r13d, eax
    *(bytes<0>*)<sym> = t385;

    // 0x14060d36b: or edx, eax
    *(bytes<0>*)<sym> = t386;

    // 0x14060d370: sub r13d, edx
    *(bytes<0>*)<sym> = t387;

    // 0x14060d373: mov edx, eax
    *(bytes<0>*)<sym> = t388;

    // 0x14060d37a: and edx, esi
    *(bytes<0>*)<sym> = t389;

    // 0x14060d37c: and edi, esi
    *(bytes<0>*)<sym> = t390;

    // 0x14060d37e: and r13d, esi
    *(bytes<0>*)<sym> = t391;

    // 0x14060d388: mov ebx, r8d
    *(bytes<0>*)<sym> = t392;

    // 0x14060d38b: and ebx, esi
    *(bytes<0>*)<sym> = t393;

    // 0x14060d395: cmp edx, edi
    *(bytes<0>*)<sym> = t394;

    // 0x14060d3b3: mov qword ptr [rdx + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7096;

    // 0x14060d3be: add r11d, r8d
    *(bytes<0>*)<sym> = t392;

    // 0x14060d3c1: add r11d, esi
    *(bytes<0>*)<sym> = t395;

    // 0x14060d3ca: cmp r13d, edi
    *(bytes<0>*)<sym> = t396;

    // 0x14060d3d7: or r12d, r8d
    *(bytes<0>*)<sym> = t397;

    // 0x14060d3df: add r11d, edi
    *(bytes<0>*)<sym> = t398;

    // 0x14060d3e5: sub r11d, edx
    *(bytes<0>*)<sym> = t399;

    // 0x14060d3e8: sub r11d, r12d
    *(bytes<0>*)<sym> = t400;

    // 0x14060d3f5: and edi, r15d
    *(bytes<0>*)<sym> = t401;

    // 0x14060d3f8: and r10d, r15d
    *(bytes<0>*)<sym> = t402;

    // 0x14060d402: cmp ebx, edi
    *(bytes<0>*)<sym> = t403;

    // 0x14060d40f: add ebx, esi
    *(bytes<0>*)<sym> = t404;

    // 0x14060d411: and ebx, r15d
    *(bytes<0>*)<sym> = t405;

    // 0x14060d419: cmp r15d, 0x437c69
    *(bytes<0>*)<sym> = t406;

    // 0x14060d423: and ebx, esi
    *(bytes<0>*)<sym> = t407;

    // 0x14060d425: or ebx, r11d
    *(bytes<0>*)<sym> = t408;

    // 0x14060d428: mov esi, eax
    *(bytes<0>*)<sym> = t409;

    // 0x14060d42a: or esi, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t410;

    // 0x14060d433: add r11d, edx
    *(bytes<0>*)<sym> = t411;

    // 0x14060d436: neg r11d
    *(bytes<0>*)<sym> = t412;

    // 0x14060d43f: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t413;

    // 0x14060d44a: and r11d, edx
    *(bytes<0>*)<sym> = t414;

    // 0x14060d44f: cmp r10d, edi
    *(bytes<0>*)<sym> = t415;

    // 0x14060d467: add edi, eax
    *(bytes<0>*)<sym> = t409;

    // 0x14060d469: add edi, 0x7e01
    *(bytes<0>*)<sym> = t416;

    // 0x14060d46f: or edx, r11d
    *(bytes<0>*)<sym> = t417;

    // 0x14060d472: add edx, esi
    *(bytes<0>*)<sym> = t418;

    // 0x14060d474: add edi, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x14060d479: sub edi, edx
    *(bytes<0>*)<sym> = t420;

    // 0x14060d52b: cmp r10, r12
    *(bytes<0>*)<sym> = 0x978c87a2;

    // 0x14060d539: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0xf1;
    *(uint8_t*)0x7fff001fee46 = 0x41;
    *(uint8_t*)0x7fff001fee45 = 0xc8;
    *(uint8_t*)0x7fff001fee44 = 0x84;
    *(uint8_t*)0x7fff001fee43 = 0x88;
    *(uint8_t*)0x7fff001fee42 = 0x62;
    *(uint8_t*)0x7fff001fee41 = 0x86;
    *(uint64_t*)0x7fff001fee40 = v7644;

    // 0x14060d541: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t421;
    *(uint8_t*)0x7fff001fee4e = t422;
    *(uint8_t*)0x7fff001fee4d = t423;
    *(uint8_t*)0x7fff001fee4c = t424;
    *(uint8_t*)0x7fff001fee4b = t425;
    *(uint8_t*)0x7fff001fee4a = t426;
    *(uint8_t*)0x7fff001fee49 = t427;
    *(uint64_t*)0x7fff001fee48 = v7659;

    // 0x14060d546: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t428;
    *(uint8_t*)0x7fff001fee76 = t429;
    *(uint8_t*)0x7fff001fee75 = t430;
    *(uint8_t*)0x7fff001fee74 = t431;
    *(uint8_t*)0x7fff001fee73 = t432;
    *(uint8_t*)0x7fff001fee72 = t433;
    *(uint8_t*)0x7fff001fee71 = t434;
    *(uint64_t*)0x7fff001fee70 = v6964;

    // 0x14060d552: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x97ffffff;

    // 0x14060d574: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t435;
    *(uint8_t*)0x7fff001fef2e = t436;
    *(uint8_t*)0x7fff001fef2d = t437;
    *(uint8_t*)0x7fff001fef2c = t438;
    *(uint8_t*)0x7fff001fef2b = t439;
    *(uint8_t*)0x7fff001fef2a = t440;
    *(uint8_t*)0x7fff001fef29 = t441;
    *(uint64_t*)0x7fff001fef28 = v7753;

    // 0x14060d5b2: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7838;

    // 0x14060d5da: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t442;
    *(uint8_t*)0x7fff001fef46 = t443;
    *(uint8_t*)0x7fff001fef45 = t444;
    *(uint8_t*)0x7fff001fef44 = t445;
    *(uint8_t*)0x7fff001fef43 = t446;
    *(uint8_t*)0x7fff001fef42 = t447;
    *(uint8_t*)0x7fff001fef41 = t448;
    *(uint64_t*)0x7fff001fef40 = v7881;

    // 0x14060d5f0: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t449;
    *(uint8_t*)0x7fff001fef9e = t450;
    *(uint8_t*)0x7fff001fef9d = t451;
    *(uint8_t*)0x7fff001fef9c = t452;
    *(uint8_t*)0x7fff001fef9b = t453;
    *(uint8_t*)0x7fff001fef9a = t454;
    *(uint8_t*)0x7fff001fef99 = t455;
    *(uint64_t*)0x7fff001fef98 = v7914;

    // 0x14060d65f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t456;
    *(uint8_t*)0x7fff001fefb6 = t457;
    *(uint8_t*)0x7fff001fefb5 = t458;
    *(uint8_t*)0x7fff001fefb4 = t459;
    *(uint8_t*)0x7fff001fefb3 = t460;
    *(uint8_t*)0x7fff001fefb2 = t461;
    *(uint8_t*)0x7fff001fefb1 = t462;
    *(uint64_t*)0x7fff001fefb0 = v8058;

    // 0x14060d671: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xa6;
    *(uint8_t*)0x7fff001fefde = 0x87;
    *(uint8_t*)0x7fff001fefdd = 0x65;
    *(uint8_t*)0x7fff001fefdc = 0x4e;
    *(uint8_t*)0x7fff001fefdb = 0x28;
    *(uint8_t*)0x7fff001fefda = 0xbd;
    *(uint8_t*)0x7fff001fefd9 = 0x71;
    *(uint64_t*)0x7fff001fefd8 = v8077;

    // 0x14060d691: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x65;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0xe3;
    *(uint8_t*)0x7fff001fefe4 = 0x74;
    *(uint8_t*)0x7fff001fefe3 = 0x8;
    *(uint8_t*)0x7fff001fefe2 = 0x12;
    *(uint8_t*)0x7fff001fefe1 = 0x8b;
    *(uint64_t*)0x7fff001fefe0 = v8100;

    // 0x14040c24b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xc2;
    *(uint64_t*)0x7fff001fee38 = 0x14040c250;

    // 0x14040c258: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xc2;
    *(uint64_t*)0x7fff001feff8 = 0x14040c25c;

    // 0x1660: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
