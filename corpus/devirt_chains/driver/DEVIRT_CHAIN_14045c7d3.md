# Devirtualized pseudocode — chain driver_14045c7d3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045c7d3` |
| seed | `0x45a20b11c3f407fd` |
| insns_emulated | `3775` |
| expected_insns | `1096` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x600000001872` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1028 |
| raw mem_writes | 6443 |
| stmts after lifting | 2319 |
| constant-only writes before fold | 1339 |
| constant-only writes after fold  | 1339 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 735 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x14032dfa8
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x600000001874
```

## CSE common sub-expressions

```
    t1 = (v3790 ^ v3788)
    t2 = (v3792 * v3788)
    t3 = (v3803 >> 0x3c)
    t4 = (v3812 >> 0x20)
    t5 = (v3814 >> (zext<64>(extract<7:0>(v3805)) & 0x3f))
    t6 = (v3821 ^ v3799)
    t7 = (v3828 * v3788)
    t8 = (v3843 ^ v3841)
    t9 = (v3845 * v3841)
   t10 = (v3856 >> 0x3c)
   t11 = (v3865 >> 0x20)
   t12 = (v3867 >> (zext<64>(extract<7:0>(v3858)) & 0x3f))
   t13 = (v3874 ^ v3852)
   t14 = (v3881 * v3841)
   t15 = (v3888 ^ v3839)
   t16 = concat(0x0, ((v3934 == 1) ? 0x1 : 0x0))
   t17 = (v3940 ^ v3938)
   t18 = (v3942 * v3938)
   t19 = (v3953 >> 0x3c)
   t20 = (v3962 >> 0x20)
   t21 = (v3964 >> (zext<64>(extract<7:0>(v3955)) & 0x3f))
   t22 = (v3971 ^ v3949)
   t23 = (v3978 * v3938)
   t24 = (v3985 ^ v3839)
   t25 = concat(extract<63:8>(v3852), ((v4015 == 1) ? 0x1 : 0x0))
   t26 = (v4025 ^ v4023)
   t27 = (v4027 * v4023)
   t28 = (v4038 >> 0x3c)
   t29 = (v4047 >> 0x20)
   t30 = (v4049 >> (zext<64>(extract<7:0>(v4040)) & 0x3f))
   t31 = (v4056 ^ v4034)
   t32 = (v4063 * v4023)
   t33 = zext<?>(v4074)
   t34 = concat(extract<63:8>(v4075), (((v3934 == 1) ? 0x1 : 0x0) & ((v4015 == 1) ? 0x1 : 0x0)))
   t35 = concat(extract<63:8>(v4075), ((((v3934 == 1) ? 0x1 : 0x0) & ((v4015 == 1) ? 0x1 : 0x0)) & 0x1))
   t36 = (v4070 ^ v3839)
   t37 = concat(0x0, ((v4113 == 1) ? 0x1 : 0x0))
   t38 = (v4119 ^ v4117)
   t39 = (v4121 * v4117)
   t40 = (v4132 >> 0x3c)
   t41 = (v4141 >> 0x20)
   t42 = (v4143 >> (zext<64>(extract<7:0>(v4134)) & 0x3f))
   t43 = (v4150 ^ v4128)
   t44 = (v4157 * v4117)
   t45 = (v4170 ^ v4168)
   t46 = (v4172 * v4168)
   t47 = (v4183 >> 0x3c)
   t48 = (v4192 >> 0x20)
   t49 = (v4194 >> (zext<64>(extract<7:0>(v4185)) & 0x3f))
   t50 = (v4201 ^ v4179)
   t51 = (v4208 * v4168)
   t52 = (v4215 ^ v4164)
   t53 = (v4226 ^ v4219)
   t54 = (v4237 ^ v4235)
   t55 = (v4250 * v4235)
   t56 = (v4261 >> 0x3c)
   t57 = (v4270 >> 0x20)
   t58 = (v4272 >> (zext<64>(extract<7:0>(v4263)) & 0x3f))
   t59 = (v4279 ^ v4257)
   t60 = (v4286 * v4235)
   t61 = (v4293 ^ v4164)
   t62 = (v4315 ^ v4297)
   t63 = zext<?>(v4325)
   t64 = zext<?>(v4328)
   t65 = (v4317 | v4228)
   t66 = concat(extract<63:8>(v4228), ((v4363 == 1) ? 0x1 : 0x0))
   t67 = (v3786 ^ v4367)
   t68 = (v4369 * v4367)
   t69 = (v4380 >> 0x3c)
   t70 = (v4389 >> 0x20)
   t71 = (v4391 >> (zext<64>(extract<7:0>(v4382)) & 0x3f))
   t72 = (v4398 ^ v4376)
   t73 = (v4405 * v4367)
   t74 = concat(extract<63:8>(v4228), 0x0)
   t75 = (v4412 ^ v4164)
   t76 = concat(0x0, ((v4445 == 1) ? 0x1 : 0x0))
   t77 = concat(extract<63:8>(v4164), 0xee)
   t78 = concat(extract<63:8>(v4423), 0x0)
   t79 = (v4556 | v4543)
   t80 = (v4665 * v4658)
   t81 = (v4671 + v4667)
   t82 = concat(0x0, (((v4113 == 1) ? 0x1 : 0x0) & ((v4015 == 1) ? 0x1 : 0x0)))
   t83 = concat(0x0, ((((v4113 == 1) ? 0x1 : 0x0) & ((v4015 == 1) ? 0x1 : 0x0)) & 0x1))
   t84 = zext<?>(v4700)
   t85 = zext<?>(v4703)
   t86 = (v4704 | v4726)
   t87 = (v4788 * v4781)
   t88 = (v4796 * v4794)
   t89 = extract<127:64>((zext<?>(v4796) * 0x8c6e4cb547cb2c5c))
   t90 = (v4799 + v4790)
   t91 = (v4681 * v2057)
   t92 = (v4798 + v4843)
   t93 = ((v4866 + v4803) + zext<?>(v4847))
   t94 = (v5064 >> 0x26)
   t95 = (v5161 & v5062)
   t96 = (v6605 ^ v6601)
   t97 = (v6607 * v6601)
   t98 = (v6618 >> 0x3c)
   t99 = (v6627 >> 0x20)
  t100 = (v6629 >> (zext<64>(extract<7:0>(v6620)) & 0x3f))
  t101 = (v6636 ^ v6614)
  t102 = (v6651 * v6601)
  t103 = (v6658 ^ v3839)
  t104 = (v6694 - v6643)
  t105 = (v6696 - v6690)
  t106 = (v6712 + v6704)
  t107 = (v6603 ^ v6722)
  t108 = (v6724 * v6722)
  t109 = (v6735 >> 0x3c)
  t110 = (v6744 >> 0x20)
  t111 = (v6746 >> (zext<64>(extract<7:0>(v6737)) & 0x3f))
  t112 = (v6753 ^ v6731)
  t113 = (v6760 * v6722)
  t114 = (v6767 ^ v4164)
  t115 = (v6714 * v4329)
  t116 = (v6690 + v6778)
  t117 = (v6782 + v6643)
  t118 = (v6771 - v6643)
  t119 = (v6792 - v6690)
  t120 = (v6800 - v6778)
  t121 = (v6816 - v6784)
  t122 = (v6838 + v6830)
  t123 = (v6784 + v5462)
  t124 = (v6864 + v6856)
  t125 = (v6910 ^ v5501)
  t126 = (v6925 - v6918)
  t127 = (v6964 - v6918)
  t128 = (v6972 - v6951)
  t129 = (v6988 + v6980)
  t130 = (v6918 + v6951)
  t131 = (v6990 * v7016)
  t132 = (v6998 + v7018)
  t133 = -(v7018)
  t134 = (v7122 & 0xffffffffffffff00)
  t135 = (v7124 | v7131)
  t136 = (v7140 * v7133)
  t137 = (v7142 - v7120)
  t138 = (v7120 + v7154)
  t139 = (v7133 - v7158)
  t140 = (v7076 - v7158)
  t141 = (v7205 + v7197)
  t142 = (v5953 - v7158)
  t143 = (v7207 * v7016)
  t144 = (v7223 + v7249)
  t145 = (v7231 - v7249)
  t146 = (v7239 + v7249)
  t147 = -(v7291)
  t148 = (v7453 * v7247)
  t149 = -(v7477)
  t150 = (v7548 * v7550)
  t151 = (v7550 - v7556)
  t152 = (v7566 * v7558)
  t153 = (v7552 - v7556)
  t154 = (v7572 - v7568)
  t155 = (v7558 - v7568)
  t156 = (v7568 + v7556)
  t157 = (v7657 + v5062)
  t158 = (v7671 + v7651)
  t159 = (v7892 * v7888)
  t160 = (v7898 * v7888)
  t161 = (v7894 + v7886)
  t162 = (v7912 * v7886)
  t163 = (v7914 + v7900)
  t164 = (v7958 - v7886)
  t165 = (v7950 + v7960)
  t166 = (v7968 * v4558)
  t167 = (v7980 * v7886)
  t168 = (v7932 + v7976)
  t169 = (v7940 - v7976)
  t170 = (v7982 + v7994)
  t171 = (v8093 - v8085)
  t172 = (v8103 + v8095)
  t173 = (v8105 * v8113)
  t174 = (v8115 + v8085)
  t175 = (v8127 - v8119)
  t176 = (v8119 + v5462)
  t177 = (v8145 + v8137)
  t178 = (v8238 * v8113)
  t179 = (v8228 - v8246)
  t180 = (v8258 + v8250)
  t181 = (v8280 + v8272)
  t182 = (v8318 + v8246)
  t183 = (v8350 + v8342)
  t184 = (v8352 + v6878)
  t185 = extract<63:56>(v2048)
  t186 = extract<55:48>(v2048)
  t187 = extract<47:40>(v2048)
  t188 = extract<39:32>(v2048)
  t189 = extract<31:24>(v2048)
  t190 = extract<23:16>(v2048)
  t191 = extract<15:8>(v2048)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2054)
  t200 = extract<55:48>(v2054)
  t201 = extract<47:40>(v2054)
  t202 = extract<39:32>(v2054)
  t203 = extract<31:24>(v2054)
  t204 = extract<23:16>(v2054)
  t205 = extract<15:8>(v2054)
  t206 = extract<63:56>(v2058)
  t207 = extract<55:48>(v2058)
  t208 = extract<47:40>(v2058)
  t209 = extract<39:32>(v2058)
  t210 = extract<31:24>(v2058)
  t211 = extract<23:16>(v2058)
  t212 = extract<15:8>(v2058)
  t213 = extract<63:56>(v2056)
  t214 = extract<55:48>(v2056)
  t215 = extract<47:40>(v2056)
  t216 = extract<39:32>(v2056)
  t217 = extract<31:24>(v2056)
  t218 = extract<23:16>(v2056)
  t219 = extract<15:8>(v2056)
  t220 = extract<63:56>(v2051)
  t221 = extract<55:48>(v2051)
  t222 = extract<47:40>(v2051)
  t223 = extract<39:32>(v2051)
  t224 = extract<31:24>(v2051)
  t225 = extract<23:16>(v2051)
  t226 = extract<15:8>(v2051)
  t227 = extract<63:56>(v2053)
  t228 = extract<55:48>(v2053)
  t229 = extract<47:40>(v2053)
  t230 = extract<39:32>(v2053)
  t231 = extract<31:24>(v2053)
  t232 = extract<23:16>(v2053)
  t233 = extract<15:8>(v2053)
  t234 = extract<63:56>(v2055)
  t235 = extract<55:48>(v2055)
  t236 = extract<47:40>(v2055)
  t237 = extract<39:32>(v2055)
  t238 = extract<31:24>(v2055)
  t239 = extract<23:16>(v2055)
  t240 = extract<15:8>(v2055)
  t241 = extract<63:56>(v2057)
  t242 = extract<55:48>(v2057)
  t243 = extract<47:40>(v2057)
  t244 = extract<39:32>(v2057)
  t245 = extract<31:24>(v2057)
  t246 = extract<23:16>(v2057)
  t247 = extract<15:8>(v2057)
  t248 = extract<63:56>(v2403)
  t249 = extract<55:48>(v2403)
  t250 = extract<47:40>(v2403)
  t251 = extract<39:32>(v2403)
  t252 = extract<31:24>(v2403)
  t253 = extract<23:16>(v2403)
  t254 = extract<15:8>(v2403)
  t255 = extract<63:56>(v2059)
  t256 = extract<55:48>(v2059)
  t257 = extract<47:40>(v2059)
  t258 = extract<39:32>(v2059)
  t259 = extract<31:24>(v2059)
  t260 = extract<23:16>(v2059)
  t261 = extract<15:8>(v2059)
  t262 = extract<63:56>(v2049)
  t263 = extract<55:48>(v2049)
  t264 = extract<47:40>(v2049)
  t265 = extract<39:32>(v2049)
  t266 = extract<31:24>(v2049)
  t267 = extract<23:16>(v2049)
  t268 = extract<15:8>(v2049)
  t269 = (v3912 - v3919)
  t270 = extract<63:56>(v3839)
  t271 = extract<55:48>(v3839)
  t272 = extract<47:40>(v3839)
  t273 = extract<39:32>(v3839)
  t274 = extract<31:24>(v3839)
  t275 = extract<23:16>(v3839)
  t276 = extract<15:8>(v3839)
  t277 = (v3989 - v4007)
  t278 = extract<31:0>(v3936)
  t279 = (v4091 - v4098)
  t280 = extract<63:56>(v3786)
  t281 = extract<55:48>(v3786)
  t282 = extract<47:40>(v3786)
  t283 = extract<39:32>(v3786)
  t284 = extract<31:24>(v3786)
  t285 = extract<23:16>(v3786)
  t286 = extract<15:8>(v3786)
  t287 = extract<63:56>(v4164)
  t288 = extract<55:48>(v4164)
  t289 = extract<47:40>(v4164)
  t290 = extract<39:32>(v4164)
  t291 = extract<31:24>(v4164)
  t292 = extract<23:16>(v4164)
  t293 = extract<15:8>(v4164)
  t294 = ((((v3934 == 1) ? 0x1 : 0x0) & ((v4015 == 1) ? 0x1 : 0x0)) & 0x1)
  t295 = zext<?>(v4324)
  t296 = (v4325 & extract<31:0>(v4115))
  t297 = extract<63:56>(v4329)
  t298 = extract<55:48>(v4329)
  t299 = extract<47:40>(v4329)
  t300 = extract<39:32>(v4329)
  t301 = extract<31:24>(v4328)
  t302 = extract<23:16>(v4328)
  t303 = extract<15:8>(v4328)
  t304 = (v4423 - v4430)
  t305 = extract<63:56>(v4558)
  t306 = extract<55:48>(v4558)
  t307 = extract<47:40>(v4558)
  t308 = extract<39:32>(v4558)
  t309 = extract<31:24>(v4558)
  t310 = extract<23:16>(v4558)
  t311 = extract<15:8>(v4558)
  t312 = extract<63:56>(v4596)
  t313 = extract<55:48>(v4596)
  t314 = extract<47:40>(v4596)
  t315 = extract<39:32>(v4596)
  t316 = extract<31:24>(v4596)
  t317 = extract<23:16>(v4596)
  t318 = extract<15:8>(v4596)
  t319 = ((((v4113 == 1) ? 0x1 : 0x0) & ((v4015 == 1) ? 0x1 : 0x0)) & 0x1)
  t320 = zext<?>(v4699)
  t321 = (extract<31:0>(v3936) & v4700)
  t322 = extract<63:56>(v4813)
  t323 = extract<55:48>(v4813)
  t324 = extract<47:40>(v4813)
  t325 = extract<39:32>(v4813)
  t326 = extract<31:24>(v4813)
  t327 = extract<23:16>(v4813)
  t328 = extract<15:8>(v4813)
  t329 = extract<63:56>(v4828)
  t330 = extract<55:48>(v4828)
  t331 = extract<47:40>(v4828)
  t332 = extract<39:32>(v4828)
  t333 = extract<31:24>(v4828)
  t334 = extract<23:16>(v4828)
  t335 = extract<15:8>(v4828)
  t336 = extract<63:56>(v4845)
  t337 = extract<55:48>(v4845)
  t338 = extract<47:40>(v4845)
  t339 = extract<39:32>(v4845)
  t340 = extract<31:24>(v4845)
  t341 = extract<23:16>(v4845)
  t342 = extract<15:8>(v4845)
  t343 = extract<63:56>(v4868)
  t344 = extract<55:48>(v4868)
  t345 = extract<47:40>(v4868)
  t346 = extract<39:32>(v4868)
  t347 = extract<31:24>(v4868)
  t348 = extract<23:16>(v4868)
  t349 = extract<15:8>(v4868)
  t350 = extract<63:56>(v5062)
  t351 = extract<55:48>(v5062)
  t352 = extract<47:40>(v5062)
  t353 = extract<39:32>(v5062)
  t354 = extract<31:24>(v5062)
  t355 = extract<23:16>(v5062)
  t356 = extract<15:8>(v5062)
  t357 = extract<63:56>(v5475)
  t358 = extract<55:48>(v5475)
  t359 = extract<47:40>(v5475)
  t360 = extract<39:32>(v5475)
  t361 = extract<31:24>(v5475)
  t362 = extract<23:16>(v5475)
  t363 = extract<15:8>(v5475)
  t364 = extract<63:56>(v5488)
  t365 = extract<55:48>(v5488)
  t366 = extract<47:40>(v5488)
  t367 = extract<39:32>(v5488)
  t368 = extract<31:24>(v5488)
  t369 = extract<23:16>(v5488)
  t370 = extract<15:8>(v5488)
  t371 = extract<63:56>(v5501)
  t372 = extract<55:48>(v5501)
  t373 = extract<47:40>(v5501)
  t374 = extract<39:32>(v5501)
  t375 = extract<31:24>(v5501)
  t376 = extract<23:16>(v5501)
  t377 = extract<15:8>(v5501)
  t378 = extract<63:56>(v5553)
  t379 = extract<55:48>(v5553)
  t380 = extract<47:40>(v5553)
  t381 = extract<39:32>(v5553)
  t382 = extract<31:24>(v5553)
  t383 = extract<23:16>(v5553)
  t384 = extract<15:8>(v5553)
  t385 = extract<63:56>(v6662)
  t386 = extract<55:48>(v6662)
  t387 = extract<47:40>(v6662)
  t388 = extract<39:32>(v6662)
  t389 = extract<31:24>(v6662)
  t390 = extract<23:16>(v6662)
  t391 = extract<15:8>(v6662)
  t392 = extract<63:56>(v6878)
  t393 = extract<55:48>(v6878)
  t394 = extract<47:40>(v6878)
  t395 = extract<39:32>(v6878)
  t396 = extract<31:24>(v6878)
  t397 = extract<23:16>(v6878)
  t398 = extract<15:8>(v6878)
  t399 = extract<63:56>(v6886)
  t400 = extract<55:48>(v6886)
  t401 = extract<47:40>(v6886)
  t402 = extract<39:32>(v6886)
  t403 = extract<31:24>(v6886)
  t404 = extract<23:16>(v6886)
  t405 = extract<15:8>(v6886)
  t406 = extract<63:56>(v7042)
  t407 = extract<55:48>(v7042)
  t408 = extract<47:40>(v7042)
  t409 = extract<39:32>(v7042)
  t410 = extract<31:24>(v7042)
  t411 = extract<23:16>(v7042)
  t412 = extract<15:8>(v7042)
  t413 = extract<63:56>(v7313)
  t414 = extract<55:48>(v7313)
  t415 = extract<47:40>(v7313)
  t416 = extract<39:32>(v7313)
  t417 = extract<31:24>(v7313)
  t418 = extract<23:16>(v7313)
  t419 = extract<15:8>(v7313)
  t420 = extract<63:56>(v7332)
  t421 = extract<55:48>(v7332)
  t422 = extract<47:40>(v7332)
  t423 = extract<39:32>(v7332)
  t424 = extract<31:24>(v7332)
  t425 = extract<23:16>(v7332)
  t426 = extract<15:8>(v7332)
  t427 = extract<63:56>(v7529)
  t428 = extract<55:48>(v7529)
  t429 = extract<47:40>(v7529)
  t430 = extract<39:32>(v7529)
  t431 = extract<31:24>(v7529)
  t432 = extract<23:16>(v7529)
  t433 = extract<15:8>(v7529)
  t434 = extract<63:56>(v7628)
  t435 = extract<55:48>(v7628)
  t436 = extract<47:40>(v7628)
  t437 = extract<39:32>(v7628)
  t438 = extract<31:24>(v7628)
  t439 = extract<23:16>(v7628)
  t440 = extract<15:8>(v7628)
  t441 = extract<63:56>(v7675)
  t442 = extract<55:48>(v7675)
  t443 = extract<47:40>(v7675)
  t444 = extract<39:32>(v7675)
  t445 = extract<31:24>(v7675)
  t446 = extract<23:16>(v7675)
  t447 = extract<15:8>(v7675)
  t448 = extract<63:56>(v7739)
  t449 = extract<55:48>(v7739)
  t450 = extract<47:40>(v7739)
  t451 = extract<39:32>(v7739)
  t452 = extract<31:24>(v7739)
  t453 = extract<23:16>(v7739)
  t454 = extract<15:8>(v7739)
  t455 = extract<63:56>(v8036)
  t456 = extract<55:48>(v8036)
  t457 = extract<47:40>(v8036)
  t458 = extract<39:32>(v8036)
  t459 = extract<31:24>(v8036)
  t460 = extract<23:16>(v8036)
  t461 = extract<15:8>(v8036)
  t462 = extract<63:56>(v8159)
  t463 = extract<55:48>(v8159)
  t464 = extract<47:40>(v8159)
  t465 = extract<39:32>(v8159)
  t466 = extract<31:24>(v8159)
  t467 = extract<23:16>(v8159)
  t468 = extract<15:8>(v8159)
  t469 = (vip_ctx_200 + extract<7:0>(v8426))
  t470 = ((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t471 = (((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t472 = ((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t473 = (((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t474 = ((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t475 = (((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t476 = ((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t477 = (((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t478 = ((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t479 = (((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t480 = ((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t481 = (((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t482 = ((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t483 = (((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t484 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t485 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t486 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t487 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t488 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t489 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t490 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t491 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t492 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t493 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t494 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t495 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t496 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t497 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t498 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t499 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t500 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t501 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t502 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t503 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t504 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t505 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t506 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t507 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t508 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t509 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
  t510 = ((((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426)) + extract<7:0>(v8426))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140108e5d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bf942c: mov rbp, rsp
    rbp = v2770;

    // 0x141bf9436: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141bf9445: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141bf944d: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141bf948c: mov rsi, rcx
    rsi = v2860;

    // 0x141bf94ad: imul rcx, rsi
    rcx = v2895;

    // 0x141bf94c0: mov rcx, r8
    rcx = v2805;

    // 0x141bf94c6: mov r10, rcx
    r10 = v2936;

    // 0x141bf94c9: mov r13, rcx
    r13 = v2936;

    // 0x141bf94de: mov rcx, rax
    rcx = v2974;

    // 0x141bf94ec: mov rdx, rsi
    rdx = v2987;

    // 0x141bf94fa: add rdx, rdi
    rdx = v3000;

    // 0x141bf94fd: mov r9, rdx
    r9 = v3004;

    // 0x141bf9500: add rdx, rcx
    rdx = v2980;

    // 0x141bf9510: mov r14, rdx
    r14 = v3014;

    // 0x141bf9527: mov r11, r14
    r11 = v3033;

    // 0x141bf954e: mov r15, r13
    r15 = v2947;

    // 0x141bf95c5: mov r11, qword ptr [rbp - 0x90]
    r11 = v2807;

    // 0x141bf95de: btr rdx, 0x3f
    rdx = v3305;

    // 0x141bf95ff: mov rbx, rdx
    rbx = v3392;

    // 0x141bf9642: mov rsi, rax
    rsi = v3442;

    // 0x141bf9645: mov rdi, rax
    rdi = v3442;

    // 0x141bf9648: xor rsi, rdx
    rsi = v3446;

    // 0x141bf964f: mov rcx, rsi
    rcx = v3459;

    // 0x141bf9656: mov rax, rsi
    rax = v3459;

    // 0x141bf9671: mov rsi, rdi
    rsi = v3450;

    // 0x141bf9674: xor rsi, rdx
    rsi = v3499;

    // 0x141bf967b: mov rcx, rsi
    rcx = v3510;

    // 0x141bf9682: mov r8, rsi
    r8 = v3510;

    // 0x141bf96a2: mov r9, r8
    r9 = v3546;

    // 0x141bf96c4: mov rdx, rdi
    rdx = v3450;

    // 0x141bf96c7: mov r8, rdi
    r8 = v3450;

    // 0x141bf96d1: xor rdx, rax
    rdx = v3596;

    // 0x141bf96d8: mov rcx, rdx
    rcx = v3620;

    // 0x141bf96df: mov rdi, rdx
    rdi = v3620;

    // 0x141bf9716: mov rdx, r8
    rdx = v3600;

    // 0x141bf9719: xor rdx, rax
    rdx = v3702;

    // 0x141bf9720: mov rcx, rdx
    rcx = v3713;

    // 0x141bf9727: mov rdi, rdx
    rdi = v3713;

    // 0x141bf9753: mov rax, qword ptr [rbp - 0x40]
    rax = v2673;

    // 0x141bf9757: mov r12, qword ptr [rax + 0x158]
    r12 = v2059;

    // 0x141bf9768: mov rdx, r12
    rdx = v3786;

    // 0x141bf976b: xor rdx, rax
    rdx = t1;

    // 0x141bf976e: imul rdx, rax
    rdx = t2;

    // 0x141bf9772: mov rcx, rdx
    rcx = v3799;

    // 0x141bf9775: shr rcx, 0x3c
    rcx = t3;

    // 0x141bf9779: mov r8, rdx
    r8 = v3799;

    // 0x141bf977c: shr r8, 0x20
    r8 = t4;

    // 0x141bf9780: shr r8, cl
    r8 = t5;

    // 0x141bf9783: xor r8, rdx
    r8 = t6;

    // 0x141bf9786: imul r8, rax
    r8 = t7;

    // 0x141bf978a: mov r10, r8
    r10 = v3835;

    // 0x141bf9797: mov rdx, r12
    rdx = v3786;

    // 0x141bf979a: xor rdx, rax
    rdx = t8;

    // 0x141bf979d: imul rdx, rax
    rdx = t9;

    // 0x141bf97a1: mov rcx, rdx
    rcx = v3852;

    // 0x141bf97a4: shr rcx, 0x3c
    rcx = t10;

    // 0x141bf97a8: mov r8, rdx
    r8 = v3852;

    // 0x141bf97ab: shr r8, 0x20
    r8 = t11;

    // 0x141bf97af: shr r8, cl
    r8 = t12;

    // 0x141bf97b2: xor r8, rdx
    r8 = t13;

    // 0x141bf97b5: imul r8, rax
    r8 = t14;

    // 0x141bf97c3: xor r8, r10
    r8 = t15;

    // 0x141bf97d5: sete sil
    rsi = t16;

    // 0x141bf97e3: mov r8, r12
    r8 = v3786;

    // 0x141bf97e6: xor r8, rax
    r8 = t17;

    // 0x141bf97e9: imul r8, rax
    r8 = t18;

    // 0x141bf97ed: mov rcx, r8
    rcx = v3949;

    // 0x141bf97f0: shr rcx, 0x3c
    rcx = t19;

    // 0x141bf97f4: mov r9, r8
    r9 = v3949;

    // 0x141bf97f7: shr r9, 0x20
    r9 = t20;

    // 0x141bf97fb: shr r9, cl
    r9 = t21;

    // 0x141bf97fe: xor r9, r8
    r9 = t22;

    // 0x141bf9801: imul r9, rax
    r9 = t23;

    // 0x141bf9805: xor r9, r10
    r9 = t24;

    // 0x141bf981c: sete dl
    rdx = t25;

    // 0x141bf982c: mov r8, r12
    r8 = v3786;

    // 0x141bf982f: xor r8, rax
    r8 = t26;

    // 0x141bf9832: imul r8, rax
    r8 = t27;

    // 0x141bf9836: mov rcx, r8
    rcx = v4034;

    // 0x141bf9839: shr rcx, 0x3c
    rcx = t28;

    // 0x141bf983d: mov r9, r8
    r9 = v4034;

    // 0x141bf9840: shr r9, 0x20
    r9 = t29;

    // 0x141bf9844: shr r9, cl
    r9 = t30;

    // 0x141bf9847: xor r9, r8
    r9 = t31;

    // 0x141bf984a: imul r9, rax
    r9 = t32;

    // 0x141bf984e: mov r8d, esi
    r8 = t33;

    // 0x141bf9851: and r8b, dl
    r8 = t34;

    // 0x141bf9854: and r8b, bl
    r8 = t35;

    // 0x141bf9857: xor r9, r10
    r9 = t36;

    // 0x141bf9869: sete bl
    rbx = t37;

    // 0x141bf9876: mov r10, r12
    r10 = v3786;

    // 0x141bf9879: xor r10, r9
    r10 = t38;

    // 0x141bf987c: imul r10, r9
    r10 = t39;

    // 0x141bf9880: mov rcx, r10
    rcx = v4128;

    // 0x141bf9883: shr rcx, 0x3c
    rcx = t40;

    // 0x141bf9887: mov rdx, r10
    rdx = v4128;

    // 0x141bf988a: shr rdx, 0x20
    rdx = t41;

    // 0x141bf988e: shr rdx, cl
    rdx = t42;

    // 0x141bf9891: xor rdx, r10
    rdx = t43;

    // 0x141bf9894: imul rdx, r9
    rdx = t44;

    // 0x141bf98a2: mov r10, r12
    r10 = v3786;

    // 0x141bf98a5: xor r10, r9
    r10 = t45;

    // 0x141bf98a8: imul r10, r9
    r10 = t46;

    // 0x141bf98ac: mov rcx, r10
    rcx = v4179;

    // 0x141bf98af: shr rcx, 0x3c
    rcx = t47;

    // 0x141bf98b3: mov r14, r10
    r14 = v4179;

    // 0x141bf98b6: shr r14, 0x20
    r14 = t48;

    // 0x141bf98ba: shr r14, cl
    r14 = t49;

    // 0x141bf98bd: xor r14, r10
    r14 = t50;

    // 0x141bf98c0: imul r14, r9
    r14 = t51;

    // 0x141bf98c4: xor r14, rdx
    r14 = t52;

    // 0x141bf98d1: xor r9, r14
    r9 = t53;

    // 0x141bf98de: mov r14, r12
    r14 = v3786;

    // 0x141bf98e8: xor r14, r10
    r14 = t54;

    // 0x141bf98eb: imul r14, r10
    r14 = t55;

    // 0x141bf98ef: mov rcx, r14
    rcx = v4257;

    // 0x141bf98f2: shr rcx, 0x3c
    rcx = t56;

    // 0x141bf98f6: mov r15, r14
    r15 = v4257;

    // 0x141bf98f9: shr r15, 0x20
    r15 = t57;

    // 0x141bf98fd: shr r15, cl
    r15 = t58;

    // 0x141bf9900: xor r15, r14
    r15 = t59;

    // 0x141bf9903: imul r15, r10
    r15 = t60;

    // 0x141bf9907: xor r15, rdx
    r15 = t61;

    // 0x141bf991b: xor rcx, r15
    rcx = t62;

    // 0x141bf991e: movzx edi, r8b
    rdi = t63;

    // 0x141bf9922: and edi, ebx
    rdi = t64;

    // 0x141bf992e: mov rax, qword ptr [rbp - 0x20]
    rax = v3427;

    // 0x141bf9935: or rcx, r9
    rcx = t65;

    // 0x141bf9938: sete r9b
    r9 = t66;

    // 0x141bf9946: xor r12, r10
    r12 = t67;

    // 0x141bf9949: imul r12, r10
    r12 = t68;

    // 0x141bf994d: mov rcx, r12
    rcx = v4376;

    // 0x141bf9950: shr rcx, 0x3c
    rcx = t69;

    // 0x141bf9954: mov r15, r12
    r15 = v4376;

    // 0x141bf9957: shr r15, 0x20
    r15 = t70;

    // 0x141bf995b: shr r15, cl
    r15 = t71;

    // 0x141bf995e: xor r15, r12
    r15 = t72;

    // 0x141bf9961: imul r15, r10
    r15 = t73;

    // 0x141bf9965: and r9b, al
    r9 = t74;

    // 0x141bf9968: xor r15, rdx
    r15 = t75;

    // 0x141bf997b: sete r10b
    r10 = t76;

    // 0x141bf9989: mov dl, byte ptr [rbp - 0x88]
    rdx = t77;

    // 0x141bf9999: or r9, r10
    r9 = v4471;

    // 0x141bf99ad: imul rcx, r9
    rcx = v4496;

    // 0x141bf99be: mov r14, r9
    r14 = v4504;

    // 0x141bf99ce: mov r15b, byte ptr [rbp - 8]
    r15 = t78;

    // 0x141bf99e3: mov r12, rdi
    r12 = v4329;

    // 0x141bf99e6: or r12, rcx
    r12 = t79;

    // 0x141bf99f0: or dl, r15b
    rdx = t77;

    // 0x141bf99fe: or rdi, r12
    rdi = v4558;

    // 0x141bf9a17: or rax, r10
    rax = v4451;

    // 0x141bf9a21: mov rcx, rdi
    rcx = v4596;

    // 0x141bf9a24: or rcx, rax
    rcx = v4656;

    // 0x141bf9a31: imul rdi, rcx
    rdi = t80;

    // 0x141bf9a3f: add rcx, rdi
    rcx = t81;

    // 0x141bf9a42: mov rdi, rcx
    rdi = v4673;

    // 0x141bf9a45: and bl, byte ptr [rbp - 0x78]
    rbx = t82;

    // 0x141bf9a48: mov r13, qword ptr [rbp - 0x30]
    r13 = v3394;

    // 0x141bf9a4c: and bl, r13b
    rbx = t83;

    // 0x141bf9a4f: movzx ecx, bl
    rcx = t84;

    // 0x141bf9a52: and esi, ecx
    rsi = t85;

    // 0x141bf9a54: mov r8, qword ptr [rbp - 0x20]
    r8 = v3427;

    // 0x141bf9a61: mov r9, qword ptr [rbp - 0x90]
    r9 = v2807;

    // 0x141bf9a6b: or rsi, rcx
    rsi = t86;

    // 0x141bf9a7e: or rsi, r10
    rsi = v4733;

    // 0x141bf9a84: or rsi, rcx
    rsi = v4772;

    // 0x141bf9a91: imul rcx, rsi
    rcx = t87;

    // 0x141bf9a9f: mov rax, rsi
    rax = v4781;

    // 0x141bf9aa2: mul rdx
    rax = t88;
    rdx = t89;

    // 0x141bf9aa5: add rdx, rcx
    rdx = t90;

    // 0x141bf9aa8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2673;

    // 0x141bf9aac: imul r14, qword ptr [rbx + 0x88]
    r14 = v2058;

    // 0x141bf9abb: imul rdi, qword ptr [rbx + 0x120]
    rdi = t91;

    // 0x141bf9ad1: add rax, rcx
    rax = t92;

    // 0x141bf9ad4: mov rdi, rax
    rdi = v4845;

    // 0x141bf9ae8: adc rax, rdx
    rax = t93;

    // 0x141bf9af9: mov rsi, r9
    rsi = v4724;

    // 0x141bf9aff: mov r9, qword ptr [rbx + 0xa8]
    r9 = v2315;

    // 0x141bf9b1e: mov rcx, rax
    rcx = v4902;

    // 0x141bf9b31: mov rcx, rax
    rcx = v4944;

    // 0x141bf9b34: imul rcx, qword ptr [rbp - 0x38]
    rcx = v4952;

    // 0x141bf9b46: mov r11, rsi
    r11 = v4889;

    // 0x141bf9b65: imul rsi, r13
    rsi = v4987;

    // 0x141bf9b73: add r10, rax
    r10 = v5031;

    // 0x141bf9b7a: mov rdx, qword ptr [rbx + 0x100]
    rdx = v2055;

    // 0x141bf9b81: mov rax, rdx
    rax = v5062;

    // 0x141bf9b84: shr rax, 0x26
    rax = t94;

    // 0x141bf9b88: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2936;

    // 0x141bf9b90: mov r13, rcx
    r13 = v5073;

    // 0x141bf9ba2: add r13, rax
    r13 = v5075;

    // 0x141bf9be7: and rax, rdx
    rax = t95;

    // 0x141bf9bed: mov r10, r13
    r10 = v5103;

    // 0x141bf9bf8: add r13, rax
    r13 = v5177;

    // 0x141bf9c0e: mov rdx, rsi
    rdx = v5148;

    // 0x141bf9c15: mov rax, r13
    rax = v5198;

    // 0x141bf9c24: mov r11, rsi
    r11 = v5148;

    // 0x141bf9c2b: mov rdi, r13
    rdi = v5198;

    // 0x141bf9c6c: mov r9, r13
    r9 = v5198;

    // 0x141bf9c89: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2673;

    // 0x141bf9c8d: mov r10, qword ptr [rcx]
    r10 = v2710;

    // 0x141bf9c94: mov r10, qword ptr [rcx + 8]
    r10 = v2048;

    // 0x141bf9c9f: mov r10, qword ptr [rcx + 0x30]
    r10 = v2050;

    // 0x141bf9caa: mov r11, qword ptr [rcx + 0xf8]
    r11 = v2053;

    // 0x141bf9cdf: mov r11, qword ptr [rcx + 0x170]
    r11 = v2049;

    // 0x141bf9cf7: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3357;

    // 0x141bf9cfe: mov r10, qword ptr [rbp - 0x58]
    r10 = v2915;

    // 0x141bf9d51: or r14, rsi
    r14 = v5718;

    // 0x141bf9d54: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5130;

    // 0x141bf9d62: mov rax, r14
    rax = v5732;

    // 0x141bf9d68: mov rdx, rcx
    rdx = v5741;

    // 0x141bf9d85: mov r10, qword ptr [rbp - 0x30]
    r10 = v3394;

    // 0x141bf9d89: imul rcx, r10
    rcx = v5763;

    // 0x141bf9d9a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5043;

    // 0x141bf9dac: mov r13, qword ptr [rbp - 0x90]
    r13 = v2807;

    // 0x141bf9db6: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4898;

    // 0x141bf9dbd: mov rcx, r11
    rcx = v5821;

    // 0x141bf9e14: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3427;

    // 0x141bf9e1c: mov rcx, r8
    rcx = v5825;

    // 0x141bf9e1f: mov rdx, qword ptr [rdx + r8]
    rdx = v5568;

    // 0x141bf9e2b: mov rdx, qword ptr [rsi + r8]
    rdx = v5568;

    // 0x141bf9e37: mov r8, rdi
    r8 = v5907;

    // 0x141bf9e56: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4902;

    // 0x141bf9e80: mov rdi, r10
    rdi = v5781;

    // 0x141bf9e8b: imul rdi, rcx
    rdi = v6003;

    // 0x141bf9ea6: add rsi, rcx
    rsi = v6048;

    // 0x141bf9eb3: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2936;

    // 0x141bf9eb7: mov r8, rbx
    r8 = v6066;

    // 0x141bf9eba: xor r8, rax
    r8 = v6064;

    // 0x141bf9ec1: mov rcx, r8
    rcx = v6077;

    // 0x141bf9ec8: mov rdi, r8
    rdi = v6077;

    // 0x141bf9edc: mov r11, rbx
    r11 = v6066;

    // 0x141bf9edf: xor r11, r9
    r11 = v6106;

    // 0x141bf9ee6: mov rcx, r11
    rcx = v6117;

    // 0x141bf9eed: mov r10, r11
    r10 = v6117;

    // 0x141bf9f0f: mov r8, rbx
    r8 = v6066;

    // 0x141bf9f12: xor r8, rax
    r8 = v6168;

    // 0x141bf9f19: mov rcx, r8
    rcx = v6179;

    // 0x141bf9f20: mov r9, r8
    r9 = v6179;

    // 0x141bf9f3e: mov r8, rbx
    r8 = v6066;

    // 0x141bf9f41: mov r15, rbx
    r15 = v6066;

    // 0x141bf9f44: xor r8, rax
    r8 = v6226;

    // 0x141bf9f4b: mov rcx, r8
    rcx = v6239;

    // 0x141bf9f52: mov r11, r8
    r11 = v6239;

    // 0x141bf9fa6: mov r9, r15
    r9 = v6230;

    // 0x141bf9fa9: xor r9, r8
    r9 = v6348;

    // 0x141bf9fb0: mov rcx, r9
    rcx = v6359;

    // 0x141bf9fb7: mov r11, r9
    r11 = v6359;

    // 0x141bf9fe2: mov rdi, rcx
    rdi = v6420;

    // 0x141bf9fe9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3680;

    // 0x141bf9ff8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2860;

    // 0x141bfa008: sub r8, rax
    r8 = v6464;

    // 0x141bfa00b: imul r8, rbx
    r8 = v6466;

    // 0x141bfa020: mov rcx, qword ptr [rcx + rsi]
    rcx = v5568;

    // 0x141bfa03f: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3450;

    // 0x141bfa046: xor r9, rsi
    r9 = v6511;

    // 0x141bfa04d: mov rcx, r9
    rcx = v6522;

    // 0x141bfa054: mov rdi, r9
    rdi = v6522;

    // 0x141bfa069: add r8, rax
    r8 = v6474;

    // 0x141bfa06c: mov rcx, rdi
    rcx = v6562;

    // 0x141bfa08d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3786;

    // 0x141bfa094: mov r15, rsi
    r15 = v6603;

    // 0x141bfa097: xor r15, r9
    r15 = t96;

    // 0x141bfa09a: imul r15, r9
    r15 = t97;

    // 0x141bfa09e: mov rcx, r15
    rcx = v6614;

    // 0x141bfa0a1: shr rcx, 0x3c
    rcx = t98;

    // 0x141bfa0a5: mov r10, r15
    r10 = v6614;

    // 0x141bfa0a8: shr r10, 0x20
    r10 = t99;

    // 0x141bfa0ac: shr r10, cl
    r10 = t100;

    // 0x141bfa0af: add rax, r8
    rax = v6569;

    // 0x141bfa0b2: xor r10, r15
    r10 = t101;

    // 0x141bfa0b5: imul r10, r9
    r10 = t102;

    // 0x141bfa0b9: xor r10, qword ptr [rbp - 0x118]
    r10 = t103;

    // 0x141bfa0d1: imul r8, qword ptr [rbp - 0xb8]
    r8 = v6682;

    // 0x141bfa0d9: mov rcx, r10
    rcx = v6662;

    // 0x141bfa0dc: sub rcx, rax
    rcx = t104;

    // 0x141bfa0df: sub rcx, r8
    rcx = t105;

    // 0x141bfa0ec: add r9, rcx
    r9 = t106;

    // 0x141bfa0f9: xor rsi, r15
    rsi = t107;

    // 0x141bfa0fc: imul rsi, r15
    rsi = t108;

    // 0x141bfa100: mov rcx, rsi
    rcx = v6731;

    // 0x141bfa103: shr rcx, 0x3c
    rcx = t109;

    // 0x141bfa107: mov r12, rsi
    r12 = v6731;

    // 0x141bfa10a: shr r12, 0x20
    r12 = t110;

    // 0x141bfa10e: shr r12, cl
    r12 = t111;

    // 0x141bfa111: xor r12, rsi
    r12 = t112;

    // 0x141bfa114: imul r12, r15
    r12 = t113;

    // 0x141bfa118: xor r12, qword ptr [rbp - 0x108]
    r12 = t114;

    // 0x141bfa11f: imul r9, qword ptr [rbp - 0xb0]
    r9 = t115;

    // 0x141bfa127: lea r15, [r8 + r9]
    r15 = t116;

    // 0x141bfa12b: add r15, rax
    r15 = t117;

    // 0x141bfa12e: sub r12, rax
    r12 = t118;

    // 0x141bfa131: sub r12, r8
    r12 = t119;

    // 0x141bfa134: sub r12, r9
    r12 = t120;

    // 0x141bfa141: sub rax, r15
    rax = t121;

    // 0x141bfa149: sub r12, rax
    r12 = v6808;

    // 0x141bfa156: add r8, r12
    r8 = t122;

    // 0x141bfa159: add r15, qword ptr [rbp - 0x18]
    r15 = t123;

    // 0x141bfa15d: add r15, rax
    r15 = v6848;

    // 0x141bfa16a: add rax, r15
    rax = t124;

    // 0x141bfa175: add rax, r8
    rax = v6866;

    // 0x141bfa178: mov rcx, rax
    rcx = v6878;

    // 0x141bfa199: xor r8, qword ptr [rbp - 0x10]
    r8 = t125;

    // 0x141bfa19d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5475;

    // 0x141bfa1a4: sub rsi, r8
    rsi = t126;

    // 0x141bfa1a7: mov rax, rbx
    rax = v6457;

    // 0x141bfa1aa: or rax, qword ptr [rbp - 8]
    rax = v6935;

    // 0x141bfa1ae: or rax, r11
    rax = v6937;

    // 0x141bfa1b1: imul rax, rsi
    rax = v6927;

    // 0x141bfa1c9: sub r9, r8
    r9 = t127;

    // 0x141bfa1cc: sub r9, rax
    r9 = t128;

    // 0x141bfa1d9: add r15, r9
    r15 = t129;

    // 0x141bfa1dc: add r8, rax
    r8 = t130;

    // 0x141bfa1df: mov r9, rsi
    r9 = v6927;

    // 0x141bfa1e5: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4558;

    // 0x141bfa1ec: imul r15, rsi
    r15 = t131;

    // 0x141bfa1f0: add r8, r15
    r8 = t132;

    // 0x141bfa1f3: sub r9, r15
    r9 = t133;

    // 0x141bfa1fe: add r9, r8
    r9 = v7022;

    // 0x141bfa201: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x141bfa237: mov rax, qword ptr [rbp - 0x100]
    rax = v5488;

    // 0x141bfa23e: mov r9, rax
    r9 = v7120;

    // 0x141bfa241: and r9, 0xffffffffffffff00
    r9 = t134;

    // 0x141bfa24c: or r9, r10
    r9 = t135;

    // 0x141bfa259: imul r10, r9
    r10 = t136;

    // 0x141bfa25d: sub r10, rax
    r10 = t137;

    // 0x141bfa260: imul r10, rbx
    r10 = v7146;

    // 0x141bfa264: add rax, r10
    rax = t138;

    // 0x141bfa267: sub r9, rax
    r9 = t139;

    // 0x141bfa272: sub rcx, rax
    rcx = t140;

    // 0x141bfa275: sub rcx, r9
    rcx = v7189;

    // 0x141bfa282: add r15, rcx
    r15 = t141;

    // 0x141bfa285: sub rdx, rax
    rdx = t142;

    // 0x141bfa288: add rax, r9
    rax = v7158;

    // 0x141bfa28b: sub rdx, r9
    rdx = v7215;

    // 0x141bfa28e: add r9, r10
    r9 = v7154;

    // 0x141bfa291: mov rcx, rsi
    rcx = v7016;

    // 0x141bfa294: imul r15, rsi
    r15 = t143;

    // 0x141bfa298: add rax, r15
    rax = t144;

    // 0x141bfa29b: sub rdx, r15
    rdx = t145;

    // 0x141bfa29e: add r9, r15
    r9 = t146;

    // 0x141bfa2a1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4614;

    // 0x141bfa2a9: add rax, rdx
    rax = v7253;

    // 0x141bfa2ac: add r9, rdx
    r9 = v7269;

    // 0x141bfa2af: neg r9
    r9 = t147;

    // 0x141bfa2b2: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4451;

    // 0x141bfa2bd: add r9, rax
    r9 = v7283;

    // 0x141bfa2c5: mov rax, qword ptr [rbp - 0x160]
    rax = v4813;

    // 0x141bfa2de: mov r9, qword ptr [rbp - 0x48]
    r9 = v2936;

    // 0x141bfa2f4: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3357;

    // 0x141bfa2fe: mov r10, r9
    r10 = v7361;

    // 0x141bfa301: mov r8, qword ptr [rbp - 8]
    r8 = v6420;

    // 0x141bfa309: add r15, r10
    r15 = v7359;

    // 0x141bfa30f: imul rax, rbx
    rax = v7385;

    // 0x141bfa316: add rax, r10
    rax = v7393;

    // 0x141bfa31c: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3450;

    // 0x141bfa323: sub r10, r15
    r10 = v7421;

    // 0x141bfa32a: sub r14, r15
    r14 = v5732;

    // 0x141bfa32d: sub rdx, r15
    rdx = v7355;

    // 0x141bfa334: sub r14, r10
    r14 = v7435;

    // 0x141bfa337: sub rdx, r10
    rdx = v7443;

    // 0x141bfa33a: sub r9, r10
    r9 = v7413;

    // 0x141bfa33d: imul r14, rcx
    r14 = t148;

    // 0x141bfa341: add rax, r14
    rax = v7477;

    // 0x141bfa344: sub rdx, r14
    rdx = t149;

    // 0x141bfa347: sub r9, r14
    r9 = t149;

    // 0x141bfa34e: add rax, rdx
    rax = v7481;

    // 0x141bfa351: sub r9, rdx
    r9 = v7497;

    // 0x141bfa358: add r9, rax
    r9 = v7509;

    // 0x141bfa36d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5501;

    // 0x141bfa371: imul rax, rdx
    rax = t150;

    // 0x141bfa375: mov r10, qword ptr [rbp - 0x70]
    r10 = v6487;

    // 0x141bfa379: sub rdx, r10
    rdx = t151;

    // 0x141bfa37c: mov r9, qword ptr [rbp - 0x88]
    r9 = v4596;

    // 0x141bfa383: imul r9, rdx
    r9 = t152;

    // 0x141bfa387: sub rax, r10
    rax = t153;

    // 0x141bfa38a: sub rax, r9
    rax = t154;

    // 0x141bfa38d: sub rdx, r9
    rdx = t155;

    // 0x141bfa390: add r9, r10
    r9 = t156;

    // 0x141bfa397: add r9, rax
    r9 = v7596;

    // 0x141bfa39a: sub rdx, rax
    rdx = v7588;

    // 0x141bfa3a1: add rdx, r9
    rdx = v7608;

    // 0x141bfa3b6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5915;

    // 0x141bfa3cc: add rdx, qword ptr [rbp - 0x140]
    rdx = t157;

    // 0x141bfa3d3: mov r9, qword ptr [rbp - 0x168]
    r9 = v4478;

    // 0x141bfa3da: imul rdx, r9
    rdx = v7661;

    // 0x141bfa3de: add rdx, rax
    rdx = t158;

    // 0x141bfa3f3: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5932;

    // 0x141bfa409: add rdx, qword ptr [rbp - 0x120]
    rdx = v7704;

    // 0x141bfa410: imul rdx, r9
    rdx = v7708;

    // 0x141bfa41f: mov rax, qword ptr [rbp - 0x78]
    rax = v4828;

    // 0x141bfa447: add rdx, qword ptr [rbp - 0x128]
    rdx = v7760;

    // 0x141bfa44e: imul rdx, r9
    rdx = v7764;

    // 0x141bfa45d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4868;

    // 0x141bfa461: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5540;

    // 0x141bfa46c: mov rax, qword ptr [rbp - 0x150]
    rax = v4845;

    // 0x141bfa476: add rdx, rsi
    rdx = v7799;

    // 0x141bfa479: add rdx, qword ptr [rbp - 0x158]
    rdx = v5113;

    // 0x141bfa49a: mov r14, qword ptr [rbp - 0x20]
    r14 = v6304;

    // 0x141bfa4a1: imul r9, rbx
    r9 = v7852;

    // 0x141bfa4af: mov r11, r8
    r11 = v7371;

    // 0x141bfa4c0: add rcx, rdx
    rcx = v7872;

    // 0x141bfa4c3: imul rcx, rbx
    rcx = v7874;

    // 0x141bfa4c7: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5553;

    // 0x141bfa4ce: imul rbx, rsi
    rbx = v7886;

    // 0x141bfa4dc: imul r10, rbx
    r10 = t159;

    // 0x141bfa4ea: imul r15, rbx
    r15 = t160;

    // 0x141bfa4ee: add r10, rsi
    r10 = t161;

    // 0x141bfa4fb: imul rbx, rsi
    rbx = t162;

    // 0x141bfa4ff: add rbx, r15
    rbx = t163;

    // 0x141bfa502: mov rax, qword ptr [rbp - 0x60]
    rax = v6504;

    // 0x141bfa50a: add r10, rbx
    r10 = v7904;

    // 0x141bfa50d: sub r15, rbx
    r15 = v7900;

    // 0x141bfa51e: mov r8, r15
    r8 = v7940;

    // 0x141bfa521: sub r8, rsi
    r8 = t164;

    // 0x141bfa524: add rbx, r8
    rbx = t165;

    // 0x141bfa527: imul rbx, qword ptr [rbp - 0xa8]
    rbx = t166;

    // 0x141bfa539: imul r8, rsi
    r8 = t167;

    // 0x141bfa53d: add r10, rbx
    r10 = t168;

    // 0x141bfa540: sub r15, rbx
    r15 = t169;

    // 0x141bfa543: add r8, r15
    r8 = t170;

    // 0x141bfa546: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4614;

    // 0x141bfa54e: add r10, r8
    r10 = v7986;

    // 0x141bfa551: sub r15, r8
    r15 = v7994;

    // 0x141bfa558: add r15, r10
    r15 = v8016;

    // 0x141bfa57a: add r8, r9
    r8 = v8055;

    // 0x141bfa57d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6662;

    // 0x141bfa581: sub rsi, r8
    rsi = t171;

    // 0x141bfa58e: add rdi, rsi
    rdi = t172;

    // 0x141bfa591: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4329;

    // 0x141bfa598: imul rdi, r10
    rdi = t173;

    // 0x141bfa59c: add rdi, r8
    rdi = t174;

    // 0x141bfa5a9: sub rsi, rdi
    rsi = t175;

    // 0x141bfa5ac: add rdi, qword ptr [rbp - 0x18]
    rdi = t176;

    // 0x141bfa5ba: add r8, rdi
    r8 = t177;

    // 0x141bfa5c1: add r8, rsi
    r8 = v8147;

    // 0x141bfa5ee: sub rdx, rdi
    rdx = v8184;

    // 0x141bfa5fe: imul r8, qword ptr [rbp - 0xb8]
    r8 = v8216;

    // 0x141bfa616: imul r9, r10
    r9 = t178;

    // 0x141bfa61a: sub rdx, r9
    rdx = t179;

    // 0x141bfa627: add r10, rdx
    r10 = t180;

    // 0x141bfa62e: sub rdx, r10
    rdx = v8250;

    // 0x141bfa63b: add r11, rdx
    r11 = t181;

    // 0x141bfa642: add rsi, qword ptr [rbp - 0x98]
    rsi = v2792;

    // 0x141bfa64c: add rsi, rdi
    rsi = v8302;

    // 0x141bfa652: add rsi, r9
    rsi = t182;

    // 0x141bfa655: add rsi, r10
    rsi = v8326;

    // 0x141bfa658: add rsi, r11
    rsi = v8334;

    // 0x141bfa665: add rax, rsi
    rax = t183;

    // 0x141bfa668: add rax, qword ptr [rbp - 0x30]
    rax = t184;

    // 0x141bfa673: pop rbp
    rbp = v2057;

    // 0x140450f92: mov rsp, r12
    rsp = v7050;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7042;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7313;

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
    rsi = v7332;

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
    rax = v7529;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7628;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7675;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7720;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7739;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7776;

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
    rdx = v8036;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140450fa2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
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
    *(uint8_t*)0x7fff001fee77 = t192;
    *(uint8_t*)0x7fff001fee76 = t193;
    *(uint8_t*)0x7fff001fee75 = t194;
    *(uint8_t*)0x7fff001fee74 = t195;
    *(uint8_t*)0x7fff001fee73 = t196;
    *(uint8_t*)0x7fff001fee72 = t197;
    *(uint8_t*)0x7fff001fee71 = t198;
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
    *(uint8_t*)0x7fff001fee97 = t199;
    *(uint8_t*)0x7fff001fee96 = t200;
    *(uint8_t*)0x7fff001fee95 = t201;
    *(uint8_t*)0x7fff001fee94 = t202;
    *(uint8_t*)0x7fff001fee93 = t203;
    *(uint8_t*)0x7fff001fee92 = t204;
    *(uint8_t*)0x7fff001fee91 = t205;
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
    *(uint8_t*)0x7fff001feecf = t206;
    *(uint8_t*)0x7fff001feece = t207;
    *(uint8_t*)0x7fff001feecd = t208;
    *(uint8_t*)0x7fff001feecc = t209;
    *(uint8_t*)0x7fff001feecb = t210;
    *(uint8_t*)0x7fff001feeca = t211;
    *(uint8_t*)0x7fff001feec9 = t212;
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
    *(uint8_t*)0x7fff001fee27 = t213;
    *(uint8_t*)0x7fff001fee26 = t214;
    *(uint8_t*)0x7fff001fee25 = t215;
    *(uint8_t*)0x7fff001fee24 = t216;
    *(uint8_t*)0x7fff001fee23 = t217;
    *(uint8_t*)0x7fff001fee22 = t218;
    *(uint8_t*)0x7fff001fee21 = t219;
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
    *(uint8_t*)0x7fff001fef2f = t220;
    *(uint8_t*)0x7fff001fef2e = t221;
    *(uint8_t*)0x7fff001fef2d = t222;
    *(uint8_t*)0x7fff001fef2c = t223;
    *(uint8_t*)0x7fff001fef2b = t224;
    *(uint8_t*)0x7fff001fef2a = t225;
    *(uint8_t*)0x7fff001fef29 = t226;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t227;
    *(uint8_t*)0x7fff001fef3e = t228;
    *(uint8_t*)0x7fff001fef3d = t229;
    *(uint8_t*)0x7fff001fef3c = t230;
    *(uint8_t*)0x7fff001fef3b = t231;
    *(uint8_t*)0x7fff001fef3a = t232;
    *(uint8_t*)0x7fff001fef39 = t233;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t234;
    *(uint8_t*)0x7fff001fef46 = t235;
    *(uint8_t*)0x7fff001fef45 = t236;
    *(uint8_t*)0x7fff001fef44 = t237;
    *(uint8_t*)0x7fff001fef43 = t238;
    *(uint8_t*)0x7fff001fef42 = t239;
    *(uint8_t*)0x7fff001fef41 = t240;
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
    *(uint8_t*)0x7fff001fef67 = t241;
    *(uint8_t*)0x7fff001fef66 = t242;
    *(uint8_t*)0x7fff001fef65 = t243;
    *(uint8_t*)0x7fff001fef64 = t244;
    *(uint8_t*)0x7fff001fef63 = t245;
    *(uint8_t*)0x7fff001fef62 = t246;
    *(uint8_t*)0x7fff001fef61 = t247;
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
    *(uint8_t*)0x7fff001fef97 = t248;
    *(uint8_t*)0x7fff001fef96 = t249;
    *(uint8_t*)0x7fff001fef95 = t250;
    *(uint8_t*)0x7fff001fef94 = t251;
    *(uint8_t*)0x7fff001fef93 = t252;
    *(uint8_t*)0x7fff001fef92 = t253;
    *(uint8_t*)0x7fff001fef91 = t254;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t255;
    *(uint8_t*)0x7fff001fef9e = t256;
    *(uint8_t*)0x7fff001fef9d = t257;
    *(uint8_t*)0x7fff001fef9c = t258;
    *(uint8_t*)0x7fff001fef9b = t259;
    *(uint8_t*)0x7fff001fef9a = t260;
    *(uint8_t*)0x7fff001fef99 = t261;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t262;
    *(uint8_t*)0x7fff001fefb6 = t263;
    *(uint8_t*)0x7fff001fefb5 = t264;
    *(uint8_t*)0x7fff001fefb4 = t265;
    *(uint8_t*)0x7fff001fefb3 = t266;
    *(uint8_t*)0x7fff001fefb2 = t267;
    *(uint8_t*)0x7fff001fefb1 = t268;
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

    // 0x14045c7ea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140108e6e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140108e7f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bf942b: push rbp
    *(uint8_t*)0x7fff001fee37 = t241;
    *(uint8_t*)0x7fff001fee36 = t242;
    *(uint8_t*)0x7fff001fee35 = t243;
    *(uint8_t*)0x7fff001fee34 = t244;
    *(uint8_t*)0x7fff001fee33 = t245;
    *(uint8_t*)0x7fff001fee32 = t246;
    *(uint8_t*)0x7fff001fee31 = t247;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bf943e: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141bf9455: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xce;
    *(uint8_t*)0x7fff001feda6 = 0x73;
    *(uint8_t*)0x7fff001feda5 = 0xa8;
    *(uint8_t*)0x7fff001feda4 = 0x42;
    *(uint8_t*)0x7fff001feda3 = 0xe9;
    *(uint8_t*)0x7fff001feda2 = 0x43;
    *(uint8_t*)0x7fff001feda1 = 0x2f;
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x141bf9473: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x55de8e3f2148a701;

    // 0x141bf9486: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x55de8e3f2148a702;

    // 0x141bf948f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2860;

    // 0x141bf94b7: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2915;

    // 0x141bf94cc: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2936;

    // 0x141bf952e: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x63ff1;

    // 0x141bf9555: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x141bf956d: cmp r9, r14
    *(bytes<0>*)<sym> = v3024;

    // 0x141bf9594: cmp r9, rdi
    *(bytes<0>*)<sym> = v3024;

    // 0x141bf95a1: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x1750e3;

    // 0x141bf95cf: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xffe8ac1c;

    // 0x141bf95e6: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xdd;
    *(uint8_t*)0x7fff001fed6e = 0x4f;
    *(uint8_t*)0x7fff001fed6d = 0x92;
    *(uint8_t*)0x7fff001fed6c = 0xea;
    *(uint8_t*)0x7fff001fed6b = 0x1c;
    *(uint8_t*)0x7fff001fed6a = 0x66;
    *(uint8_t*)0x7fff001fed69 = 0x3f;
    *(uint64_t*)0x7fff001fed68 = v3357;

    // 0x141bf95f9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2bb9e53f36ec760;

    // 0x141bf960c: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe2af15ae70490665;

    // 0x141bf961f: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe2af15ae70490666;

    // 0x141bf9625: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3427;

    // 0x141bf96b2: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3574;

    // 0x141bf96ca: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3450;

    // 0x141bf96f3: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3570;

    // 0x141bf9704: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3680;

    // 0x141bf9748: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x83;
    *(uint8_t*)0x7fff001fecfe = 0xb4;
    *(uint8_t*)0x7fff001fecfd = 0x38;
    *(uint8_t*)0x7fff001fecfc = 0xbb;
    *(uint8_t*)0x7fff001fecfb = 0xa0;
    *(uint8_t*)0x7fff001fecfa = 0xc3;
    *(uint8_t*)0x7fff001fecf9 = 0xa7;
    *(uint64_t*)0x7fff001fecf8 = v3762;

    // 0x141bf97bc: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3394;

    // 0x141bf97d2: cmp r8, rcx
    *(bytes<0>*)<sym> = t269;

    // 0x141bf9808: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t270;
    *(uint8_t*)0x7fff001fed1e = t271;
    *(uint8_t*)0x7fff001fed1d = t272;
    *(uint8_t*)0x7fff001fed1c = t273;
    *(uint8_t*)0x7fff001fed1b = t274;
    *(uint8_t*)0x7fff001fed1a = t275;
    *(uint8_t*)0x7fff001fed19 = t276;
    *(uint64_t*)0x7fff001fed18 = v3839;

    // 0x141bf9819: cmp r9, rcx
    *(bytes<0>*)<sym> = t277;

    // 0x141bf984e: mov r8d, esi
    *(bytes<0>*)<sym> = t278;

    // 0x141bf9866: cmp r9, rcx
    *(bytes<0>*)<sym> = t279;

    // 0x141bf98e1: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = t280;
    *(uint8_t*)0x7fff001fed3e = t281;
    *(uint8_t*)0x7fff001fed3d = t282;
    *(uint8_t*)0x7fff001fed3c = t283;
    *(uint8_t*)0x7fff001fed3b = t284;
    *(uint8_t*)0x7fff001fed3a = t285;
    *(uint8_t*)0x7fff001fed39 = t286;
    *(uint64_t*)0x7fff001fed38 = v3786;

    // 0x141bf990a: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t287;
    *(uint8_t*)0x7fff001fed2e = t288;
    *(uint8_t*)0x7fff001fed2d = t289;
    *(uint8_t*)0x7fff001fed2c = t290;
    *(uint8_t*)0x7fff001fed2b = t291;
    *(uint8_t*)0x7fff001fed2a = t292;
    *(uint8_t*)0x7fff001fed29 = t293;
    *(uint64_t*)0x7fff001fed28 = v4164;

    // 0x141bf991e: movzx edi, r8b
    *(bytes<0>*)<sym> = t294;
    *(bytes<0>*)<sym> = t295;

    // 0x141bf9922: and edi, ebx
    *(bytes<0>*)<sym> = t296;

    // 0x141bf9924: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t297;
    *(uint8_t*)0x7fff001fed86 = t298;
    *(uint8_t*)0x7fff001fed85 = t299;
    *(uint8_t*)0x7fff001fed84 = t300;
    *(uint8_t*)0x7fff001fed83 = t301;
    *(uint8_t*)0x7fff001fed82 = t302;
    *(uint8_t*)0x7fff001fed81 = t303;
    *(uint64_t*)0x7fff001fed80 = v4329;

    // 0x141bf9978: cmp r15, rcx
    *(bytes<0>*)<sym> = t304;

    // 0x141bf999c: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4478;

    // 0x141bf99dc: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4543;

    // 0x141bf99e9: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t305;
    *(uint8_t*)0x7fff001fed8e = t306;
    *(uint8_t*)0x7fff001fed8d = t307;
    *(uint8_t*)0x7fff001fed8c = t308;
    *(uint8_t*)0x7fff001fed8b = t309;
    *(uint8_t*)0x7fff001fed8a = t310;
    *(uint8_t*)0x7fff001fed89 = t311;
    *(uint64_t*)0x7fff001fed88 = v4558;

    // 0x141bf9a01: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t312;
    *(uint8_t*)0x7fff001fedae = t313;
    *(uint8_t*)0x7fff001fedad = t314;
    *(uint8_t*)0x7fff001fedac = t315;
    *(uint8_t*)0x7fff001fedab = t316;
    *(uint8_t*)0x7fff001fedaa = t317;
    *(uint8_t*)0x7fff001feda9 = t318;
    *(uint64_t*)0x7fff001feda8 = v4596;

    // 0x141bf9a0c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4614;

    // 0x141bf9a10: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4451;

    // 0x141bf9a1a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4638;

    // 0x141bf9a4f: movzx ecx, bl
    *(bytes<0>*)<sym> = t319;
    *(bytes<0>*)<sym> = t320;

    // 0x141bf9a52: and esi, ecx
    *(bytes<0>*)<sym> = t321;

    // 0x141bf9ab4: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t322;
    *(uint8_t*)0x7fff001fecd6 = t323;
    *(uint8_t*)0x7fff001fecd5 = t324;
    *(uint8_t*)0x7fff001fecd4 = t325;
    *(uint8_t*)0x7fff001fecd3 = t326;
    *(uint8_t*)0x7fff001fecd2 = t327;
    *(uint8_t*)0x7fff001fecd1 = t328;
    *(uint64_t*)0x7fff001fecd0 = v4813;

    // 0x141bf9ac3: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t329;
    *(uint8_t*)0x7fff001fedbe = t330;
    *(uint8_t*)0x7fff001fedbd = t331;
    *(uint8_t*)0x7fff001fedbc = t332;
    *(uint8_t*)0x7fff001fedbb = t333;
    *(uint8_t*)0x7fff001fedba = t334;
    *(uint8_t*)0x7fff001fedb9 = t335;
    *(uint64_t*)0x7fff001fedb8 = v4828;

    // 0x141bf9ad7: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t336;
    *(uint8_t*)0x7fff001fece6 = t337;
    *(uint8_t*)0x7fff001fece5 = t338;
    *(uint8_t*)0x7fff001fece4 = t339;
    *(uint8_t*)0x7fff001fece3 = t340;
    *(uint8_t*)0x7fff001fece2 = t341;
    *(uint8_t*)0x7fff001fece1 = t342;
    *(uint64_t*)0x7fff001fece0 = v4845;

    // 0x141bf9aeb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t343;
    *(uint8_t*)0x7fff001fedb6 = t344;
    *(uint8_t*)0x7fff001fedb5 = t345;
    *(uint8_t*)0x7fff001fedb4 = t346;
    *(uint8_t*)0x7fff001fedb3 = t347;
    *(uint8_t*)0x7fff001fedb2 = t348;
    *(uint8_t*)0x7fff001fedb1 = t349;
    *(uint64_t*)0x7fff001fedb0 = v4868;

    // 0x141bf9b10: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0xff;
    *(uint8_t*)0x7fff001fed4d = 0xff;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xfd;
    *(uint64_t*)0x7fff001fed48 = v4902;

    // 0x141bf9b17: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v4898;

    // 0x141bf9b76: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5043;

    // 0x141bf9b9b: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t350;
    *(uint8_t*)0x7fff001fecf6 = t351;
    *(uint8_t*)0x7fff001fecf5 = t352;
    *(uint8_t*)0x7fff001fecf4 = t353;
    *(uint8_t*)0x7fff001fecf3 = t354;
    *(uint8_t*)0x7fff001fecf2 = t355;
    *(uint8_t*)0x7fff001fecf1 = t356;
    *(uint64_t*)0x7fff001fecf0 = v5062;

    // 0x141bf9bb0: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5113;

    // 0x141bf9bc4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x4c;
    *(uint8_t*)0x7fff001fed5e = 0x6d;
    *(uint8_t*)0x7fff001fed5d = 0xa0;
    *(uint8_t*)0x7fff001fed5c = 0x1e;
    *(uint8_t*)0x7fff001fed5b = 0x5e;
    *(uint8_t*)0x7fff001fed5a = 0x83;
    *(uint8_t*)0x7fff001fed59 = 0x83;
    *(uint64_t*)0x7fff001fed58 = v5130;

    // 0x141bf9c3c: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf9c46: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf9c83: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf9c90: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x62;
    *(uint8_t*)0x7fff001fee1e = 0xce;
    *(uint8_t*)0x7fff001fee1d = 0x70;
    *(uint8_t*)0x7fff001fee1c = 0x8;
    *(uint8_t*)0x7fff001fee1b = 0x6d;
    *(uint8_t*)0x7fff001fee1a = 0x6a;
    *(uint8_t*)0x7fff001fee19 = 0x30;
    *(uint64_t*)0x7fff001fee18 = v5462;

    // 0x141bf9c98: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t357;
    *(uint8_t*)0x7fff001fed46 = t358;
    *(uint8_t*)0x7fff001fed45 = t359;
    *(uint8_t*)0x7fff001fed44 = t360;
    *(uint8_t*)0x7fff001fed43 = t361;
    *(uint8_t*)0x7fff001fed42 = t362;
    *(uint8_t*)0x7fff001fed41 = t363;
    *(uint64_t*)0x7fff001fed40 = v5475;

    // 0x141bf9ca3: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t364;
    *(uint8_t*)0x7fff001fed36 = t365;
    *(uint8_t*)0x7fff001fed35 = t366;
    *(uint8_t*)0x7fff001fed34 = t367;
    *(uint8_t*)0x7fff001fed33 = t368;
    *(uint8_t*)0x7fff001fed32 = t369;
    *(uint8_t*)0x7fff001fed31 = t370;
    *(uint64_t*)0x7fff001fed30 = v5488;

    // 0x141bf9cb1: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t371;
    *(uint8_t*)0x7fff001fee26 = t372;
    *(uint8_t*)0x7fff001fee25 = t373;
    *(uint8_t*)0x7fff001fee24 = t374;
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
    *(uint64_t*)0x7fff001fee20 = v5501;

    // 0x141bf9cbc: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5514;

    // 0x141bf9cca: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5527;

    // 0x141bf9cd8: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5540;

    // 0x141bf9ce6: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t378;
    *(uint8_t*)0x7fff001fecee = t379;
    *(uint8_t*)0x7fff001feced = t380;
    *(uint8_t*)0x7fff001fecec = t381;
    *(uint8_t*)0x7fff001feceb = t382;
    *(uint8_t*)0x7fff001fecea = t383;
    *(uint8_t*)0x7fff001fece9 = t384;
    *(uint64_t*)0x7fff001fece8 = v5553;

    // 0x141bf9d02: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001fed67 = 0xdd;
    *(uint8_t*)0x7fff001fed66 = 0x4f;
    *(uint8_t*)0x7fff001fed65 = 0x92;
    *(uint8_t*)0x7fff001fed64 = 0xea;
    *(uint8_t*)0x7fff001fed63 = 0x1c;
    *(uint8_t*)0x7fff001fed62 = 0x66;
    *(uint8_t*)0x7fff001fed61 = 0x3f;
    *(uint64_t*)0x7fff001fed60 = v5568;

    // 0x141bf9d0b: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf9d1b: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf9d29: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf9d9e: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v5787;

    // 0x141bf9e23: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xdd;
    *(uint8_t*)0x7fff001fede6 = 0x4f;
    *(uint8_t*)0x7fff001fede5 = 0x92;
    *(uint8_t*)0x7fff001fede4 = 0xea;
    *(uint8_t*)0x7fff001fede3 = 0x1c;
    *(uint8_t*)0x7fff001fede2 = 0x66;
    *(uint8_t*)0x7fff001fede1 = 0x3f;
    *(uint64_t*)0x7fff001fede0 = v5915;

    // 0x141bf9e2f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xdd;
    *(uint8_t*)0x7fff001fedde = 0x4f;
    *(uint8_t*)0x7fff001feddd = 0x92;
    *(uint8_t*)0x7fff001feddc = 0xea;
    *(uint8_t*)0x7fff001feddb = 0x1c;
    *(uint8_t*)0x7fff001fedda = 0x66;
    *(uint8_t*)0x7fff001fedd9 = 0x3f;
    *(uint64_t*)0x7fff001fedd8 = v5932;

    // 0x141bf9f83: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x9e;
    *(uint8_t*)0x7fff001fee16 = 0x72;
    *(uint8_t*)0x7fff001fee15 = 0x3b;
    *(uint8_t*)0x7fff001fee14 = 0x60;
    *(uint8_t*)0x7fff001fee13 = 0x8f;
    *(uint8_t*)0x7fff001fee12 = 0xb6;
    *(uint8_t*)0x7fff001fee11 = 0x99;
    *(uint64_t*)0x7fff001fee10 = v6304;

    // 0x141bf9fd5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe459b7f6ceebc908;

    // 0x141bf9fe5: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6420;

    // 0x141bfa024: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xdd;
    *(uint8_t*)0x7fff001fedc6 = 0x4f;
    *(uint8_t*)0x7fff001fedc5 = 0x92;
    *(uint8_t*)0x7fff001fedc4 = 0xea;
    *(uint8_t*)0x7fff001fedc3 = 0x1c;
    *(uint8_t*)0x7fff001fedc2 = 0x66;
    *(uint8_t*)0x7fff001fedc1 = 0x3f;
    *(uint64_t*)0x7fff001fedc0 = v6487;

    // 0x141bfa0c0: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t385;
    *(uint8_t*)0x7fff001fedfe = t386;
    *(uint8_t*)0x7fff001fedfd = t387;
    *(uint8_t*)0x7fff001fedfc = t388;
    *(uint8_t*)0x7fff001fedfb = t389;
    *(uint8_t*)0x7fff001fedfa = t390;
    *(uint8_t*)0x7fff001fedf9 = t391;
    *(uint64_t*)0x7fff001fedf8 = v6662;

    // 0x141bfa17b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t392;
    *(uint8_t*)0x7fff001fee06 = t393;
    *(uint8_t*)0x7fff001fee05 = t394;
    *(uint8_t*)0x7fff001fee04 = t395;
    *(uint8_t*)0x7fff001fee03 = t396;
    *(uint8_t*)0x7fff001fee02 = t397;
    *(uint8_t*)0x7fff001fee01 = t398;
    *(uint64_t*)0x7fff001fee00 = v6878;

    // 0x141bfa205: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t399;
    *(uint8_t*)0x7fff001fee46 = t400;
    *(uint8_t*)0x7fff001fee45 = t401;
    *(uint8_t*)0x7fff001fee44 = t402;
    *(uint8_t*)0x7fff001fee43 = t403;
    *(uint8_t*)0x7fff001fee42 = t404;
    *(uint8_t*)0x7fff001fee41 = t405;
    *(uint64_t*)0x7fff001fee40 = v6886;

    // 0x141bfa209: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
    *(uint64_t*)0x7fff001fee48 = v7042;

    // 0x141bfa228: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xf1;
    *(uint8_t*)0x7fff001fedce = 0x80;
    *(uint8_t*)0x7fff001fedcd = 0xe9;
    *(uint8_t*)0x7fff001fedcc = 0xfe;
    *(uint8_t*)0x7fff001fedcb = 0x4d;
    *(uint8_t*)0x7fff001fedca = 0xf9;
    *(uint8_t*)0x7fff001fedc9 = 0xff;
    *(uint64_t*)0x7fff001fedc8 = v7085;

    // 0x141bfa26a: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6504;

    // 0x141bfa2c0: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
    *(uint64_t*)0x7fff001fee70 = v7313;

    // 0x141bfa2cc: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t420;
    *(uint8_t*)0x7fff001feece = t421;
    *(uint8_t*)0x7fff001feecd = t422;
    *(uint8_t*)0x7fff001feecc = t423;
    *(uint8_t*)0x7fff001feecb = t424;
    *(uint8_t*)0x7fff001feeca = t425;
    *(uint8_t*)0x7fff001feec9 = t426;
    *(uint64_t*)0x7fff001feec8 = v7332;

    // 0x141bfa35b: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t427;
    *(uint8_t*)0x7fff001fef36 = t428;
    *(uint8_t*)0x7fff001fef35 = t429;
    *(uint8_t*)0x7fff001fef34 = t430;
    *(uint8_t*)0x7fff001fef33 = t431;
    *(uint8_t*)0x7fff001fef32 = t432;
    *(uint8_t*)0x7fff001fef31 = t433;
    *(uint64_t*)0x7fff001fef30 = v7529;

    // 0x141bfa3a4: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t434;
    *(uint8_t*)0x7fff001fef3e = t435;
    *(uint8_t*)0x7fff001fef3d = t436;
    *(uint8_t*)0x7fff001fef3c = t437;
    *(uint8_t*)0x7fff001fef3b = t438;
    *(uint8_t*)0x7fff001fef3a = t439;
    *(uint8_t*)0x7fff001fef39 = t440;
    *(uint64_t*)0x7fff001fef38 = v7628;

    // 0x141bfa3e1: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t441;
    *(uint8_t*)0x7fff001fef46 = t442;
    *(uint8_t*)0x7fff001fef45 = t443;
    *(uint8_t*)0x7fff001fef44 = t444;
    *(uint8_t*)0x7fff001fef43 = t445;
    *(uint8_t*)0x7fff001fef42 = t446;
    *(uint8_t*)0x7fff001fef41 = t447;
    *(uint64_t*)0x7fff001fef40 = v7675;

    // 0x141bfa417: mov qword ptr [r12 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7720;

    // 0x141bfa423: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t448;
    *(uint8_t*)0x7fff001fef66 = t449;
    *(uint8_t*)0x7fff001fef65 = t450;
    *(uint8_t*)0x7fff001fef64 = t451;
    *(uint8_t*)0x7fff001fef63 = t452;
    *(uint8_t*)0x7fff001fef62 = t453;
    *(uint8_t*)0x7fff001fef61 = t454;
    *(uint64_t*)0x7fff001fef60 = v7739;

    // 0x141bfa455: mov qword ptr [r12 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7776;

    // 0x141bfa480: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7818;

    // 0x141bfa488: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7805;

    // 0x141bfa55b: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t455;
    *(uint8_t*)0x7fff001fefb6 = t456;
    *(uint8_t*)0x7fff001fefb5 = t457;
    *(uint8_t*)0x7fff001fefb4 = t458;
    *(uint8_t*)0x7fff001fefb3 = t459;
    *(uint8_t*)0x7fff001fefb2 = t460;
    *(uint8_t*)0x7fff001fefb1 = t461;
    *(uint64_t*)0x7fff001fefb0 = v8036;

    // 0x141bfa5c4: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t462;
    *(uint8_t*)0x7fff001fefde = t463;
    *(uint8_t*)0x7fff001fefdd = t464;
    *(uint8_t*)0x7fff001fefdc = t465;
    *(uint8_t*)0x7fff001fefdb = t466;
    *(uint8_t*)0x7fff001fefda = t467;
    *(uint8_t*)0x7fff001fefd9 = t468;
    *(uint64_t*)0x7fff001fefd8 = v8159;

    // 0x140450f95: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x140450f9a;

    // 0x140450fa2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x140450fa6;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t469;
    *(uint8_t*)0x600000000400 = t469;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t470;
    *(uint8_t*)0x600000000400 = t470;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t471;
    *(uint8_t*)0x600000000400 = t471;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t472;
    *(uint8_t*)0x600000000400 = t472;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t473;
    *(uint8_t*)0x600000000400 = t473;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t474;
    *(uint8_t*)0x600000000400 = t474;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t475;
    *(uint8_t*)0x600000000400 = t475;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t476;
    *(uint8_t*)0x600000000400 = t476;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t477;
    *(uint8_t*)0x600000000400 = t477;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t478;
    *(uint8_t*)0x600000000400 = t478;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t479;
    *(uint8_t*)0x600000000400 = t479;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t480;
    *(uint8_t*)0x600000000400 = t480;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t481;
    *(uint8_t*)0x600000000400 = t481;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t482;
    *(uint8_t*)0x600000000400 = t482;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t483;
    *(uint8_t*)0x600000000400 = t483;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t484;
    *(uint8_t*)0x600000000400 = t484;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t485;
    *(uint8_t*)0x600000000400 = t485;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t486;
    *(uint8_t*)0x600000000400 = t486;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t487;
    *(uint8_t*)0x600000000400 = t487;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t488;
    *(uint8_t*)0x600000000400 = t488;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t489;
    *(uint8_t*)0x600000000400 = t489;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t490;
    *(uint8_t*)0x600000000400 = t490;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t491;
    *(uint8_t*)0x600000000400 = t491;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t492;
    *(uint8_t*)0x600000000400 = t492;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t493;
    *(uint8_t*)0x600000000400 = t493;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t494;
    *(uint8_t*)0x600000000400 = t494;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t495;
    *(uint8_t*)0x600000000400 = t495;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t496;
    *(uint8_t*)0x600000000400 = t496;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t497;
    *(uint8_t*)0x600000000400 = t497;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t498;
    *(uint8_t*)0x600000000400 = t498;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t499;
    *(uint8_t*)0x600000000400 = t499;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t500;
    *(uint8_t*)0x600000000400 = t500;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t501;
    *(uint8_t*)0x600000000400 = t501;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t502;
    *(uint8_t*)0x600000000400 = t502;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t503;
    *(uint8_t*)0x600000000400 = t503;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t504;
    *(uint8_t*)0x600000000400 = t504;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t505;
    *(uint8_t*)0x600000000400 = t505;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t506;
    *(uint8_t*)0x600000000400 = t506;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t507;
    *(uint8_t*)0x600000000400 = t507;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t508;
    *(uint8_t*)0x600000000400 = t508;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t509;
    *(uint8_t*)0x600000000400 = t509;

    // 0x600000000452: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t510;
    *(uint8_t*)0x600000000400 = t510;
```
