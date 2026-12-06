# Devirtualized pseudocode — chain driver_14044f6d5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044f6d5` |
| seed | `0x8f7b07d9073b5af8` |
| insns_emulated | `1595` |
| expected_insns | `1431` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1423 |
| raw mem_writes | 1614 |
| stmts after lifting | 3037 |
| constant-only writes before fold | 1745 |
| constant-only writes after fold  | 1745 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 1146 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x1
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2865 + v2057)
    t2 = (v3849 ^ v3845)
    t3 = (v3851 * v3845)
    t4 = (v3862 >> 0x3c)
    t5 = (v3871 >> 0x20)
    t6 = (v3873 >> (zext<64>(extract<7:0>(v3864)) & 0x3f))
    t7 = (v3880 ^ v3858)
    t8 = (v3910 * v3845)
    t9 = (v3923 ^ v3921)
   t10 = (v3925 * v3921)
   t11 = (v3936 >> 0x3c)
   t12 = (v3945 >> 0x20)
   t13 = (v3947 >> (zext<64>(extract<7:0>(v3938)) & 0x3f))
   t14 = (v3954 ^ v3932)
   t15 = (v3961 * v3921)
   t16 = (v3917 ^ v3968)
   t17 = (v3981 ^ v3979)
   t18 = (v3983 * v3979)
   t19 = (v3994 >> 0x3c)
   t20 = (v4003 >> 0x20)
   t21 = (v4005 >> (zext<64>(extract<7:0>(v3996)) & 0x3f))
   t22 = (v4019 ^ v3972)
   t23 = (v4012 ^ v3990)
   t24 = (v4028 * v3979)
   t25 = (v4035 ^ v3968)
   t26 = (v4046 ^ v4039)
   t27 = (v4048 | v4021)
   t28 = concat(extract<63:8>(v4181), ((v4186 == 1) ? 0x1 : 0x0))
   t29 = concat(extract<63:8>(v4181), 0x0)
   t30 = (v4199 ^ v4197)
   t31 = (v4201 * v4197)
   t32 = (v4212 >> 0x3c)
   t33 = (v4221 >> 0x20)
   t34 = (v4223 >> (zext<64>(extract<7:0>(v4214)) & 0x3f))
   t35 = (v4230 ^ v4208)
   t36 = (v4237 * v4197)
   t37 = (v4244 ^ v3968)
   t38 = concat(0x0, ((v4263 == 1) ? 0x1 : 0x0))
   t39 = (v4293 ^ v4291)
   t40 = (v4295 * v4291)
   t41 = (v4306 >> 0x3c)
   t42 = (v4315 >> 0x20)
   t43 = (v4317 >> (zext<64>(extract<7:0>(v4308)) & 0x3f))
   t44 = (v4324 ^ v4302)
   t45 = (v4331 * v4291)
   t46 = (v4338 ^ v3968)
   t47 = (v4387 ^ v4383)
   t48 = (v4389 * v4383)
   t49 = (v4400 >> 0x3c)
   t50 = (v4409 >> 0x20)
   t51 = (v4411 >> (zext<64>(extract<7:0>(v4402)) & 0x3f))
   t52 = (v4425 + v4362)
   t53 = (v4418 ^ v4396)
   t54 = (v4435 * v4383)
   t55 = (v4448 ^ v4446)
   t56 = (v4450 * v4446)
   t57 = (v4461 >> 0x3c)
   t58 = (v4470 >> 0x20)
   t59 = (v4472 >> (zext<64>(extract<7:0>(v4463)) & 0x3f))
   t60 = (v4479 ^ v4457)
   t61 = (v4486 * v4446)
   t62 = (v4493 ^ v4442)
   t63 = (v4506 ^ v4504)
   t64 = (v4508 * v4504)
   t65 = (v4519 >> 0x3c)
   t66 = (v4528 >> 0x20)
   t67 = (v4530 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t68 = (v4544 ^ v4497)
   t69 = (v4537 ^ v4515)
   t70 = (v4553 * v4504)
   t71 = (v4560 ^ v4442)
   t72 = (v4571 ^ v4564)
   t73 = (v4573 | v4546)
   t74 = (v4589 ^ v4587)
   t75 = (v4591 * v4587)
   t76 = (v4602 >> 0x3c)
   t77 = (v4611 >> 0x20)
   t78 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
   t79 = (v4620 ^ v4598)
   t80 = (v4627 * v4587)
   t81 = (v4634 ^ v4442)
   t82 = (v4645 ^ v4638)
   t83 = (v4647 | v4580)
   t84 = concat(0x0, ((v4720 == 1) ? 0x1 : 0x0))
   t85 = (v4385 ^ v4724)
   t86 = (v4726 * v4724)
   t87 = (v4737 >> 0x3c)
   t88 = (v4746 >> 0x20)
   t89 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t90 = (v4755 ^ v4733)
   t91 = (v4762 * v4724)
   t92 = (v4769 ^ v4442)
   t93 = (v4812 + v4804)
   t94 = (v5172 ^ v3053)
   t95 = (v5187 - v5180)
   t96 = (v5180 + v5228)
   t97 = (v5308 - v5232)
   t98 = (v5417 + v5410)
   t99 = (v5447 - v5439)
  t100 = (v5497 & 0xffffffffffffff00)
  t101 = (v5506 | v5499)
  t102 = (v5508 * v5532)
  t103 = (v5468 ^ v5554)
  t104 = (v5563 + v5546)
  t105 = (v5584 * v5495)
  t106 = (v5546 + v5495)
  t107 = (v5586 + v5546)
  t108 = (v5546 + v5556)
  t109 = (v5556 - v5232)
  t110 = (v5914 ^ v5554)
  t111 = (v5967 - v5922)
  t112 = (v6000 + v5922)
  t113 = (v6033 * v6031)
  t114 = (v6173 + v6169)
  t115 = (v6449 + v6441)
  t116 = (v6471 - v6487)
  t117 = (v6499 + v6491)
  t118 = (v6463 - v6515)
  t119 = (v5940 - v6513)
  t120 = (v6565 + v6557)
  t121 = (v6713 + v6703)
  t122 = (v7851 ^ v7849)
  t123 = (v7855 * v7849)
  t124 = (v7866 >> 0x3c)
  t125 = (v7875 >> 0x20)
  t126 = (v7877 >> (zext<64>(extract<7:0>(v7868)) & 0x3f))
  t127 = (v7893 ^ v7891)
  t128 = (v7895 * v7891)
  t129 = (v7906 >> 0x3c)
  t130 = (v7915 >> 0x20)
  t131 = (v7917 >> (zext<64>(extract<7:0>(v7908)) & 0x3f))
  t132 = (v7884 ^ v7862)
  t133 = (v7931 * v7849)
  t134 = (v7924 ^ v7902)
  t135 = (v7942 * v7891)
  t136 = (v7938 ^ v7949)
  t137 = (v7960 + v7953)
  t138 = (v7972 ^ v7970)
  t139 = (v7974 * v7970)
  t140 = (v7985 >> 0x3c)
  t141 = (v7994 >> 0x20)
  t142 = (v7996 >> (zext<64>(extract<7:0>(v7987)) & 0x3f))
  t143 = (v8003 ^ v7981)
  t144 = (v8010 * v7970)
  t145 = (v8017 ^ v7949)
  t146 = (v8028 ^ v8021)
  t147 = (v8039 ^ v8037)
  t148 = (v8052 * v8037)
  t149 = (v8063 >> 0x3c)
  t150 = (v8072 >> 0x20)
  t151 = (v8074 >> (zext<64>(extract<7:0>(v8065)) & 0x3f))
  t152 = (v8081 ^ v8059)
  t153 = (v8088 * v8037)
  t154 = (v8095 ^ v7949)
  t155 = (v8106 ^ v8099)
  t156 = (v8108 | v8030)
  t157 = concat(0x0, ((v8127 == 1) ? 0x1 : 0x0))
  t158 = (v8133 ^ v8131)
  t159 = (v8135 * v8131)
  t160 = (v8146 >> 0x3c)
  t161 = (v8155 >> 0x20)
  t162 = (v8157 >> (zext<64>(extract<7:0>(v8148)) & 0x3f))
  t163 = (v8164 ^ v8142)
  t164 = (v8171 * v8131)
  t165 = (v8178 ^ v7949)
  t166 = concat(0x0, ((v8204 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v8269)
  t168 = (v8270 * v7962)
  t169 = (v8488 + v8277)
  t170 = (v8542 ^ v8540)
  t171 = (v8546 * v8540)
  t172 = (v8557 >> 0x3c)
  t173 = (v8566 >> 0x20)
  t174 = (v8568 >> (zext<64>(extract<7:0>(v8559)) & 0x3f))
  t175 = (v8575 ^ v8553)
  t176 = (v8582 * v8540)
  t177 = (v8595 ^ v8593)
  t178 = (v8599 * v8593)
  t179 = (v8610 >> 0x3c)
  t180 = (v8619 >> 0x20)
  t181 = (v8621 >> (zext<64>(extract<7:0>(v8612)) & 0x3f))
  t182 = (v8628 ^ v8606)
  t183 = (v8635 * v8593)
  t184 = (v8589 ^ v8642)
  t185 = (v8653 ^ v8646)
  t186 = (v8544 ^ v8662)
  t187 = (v8675 * v8662)
  t188 = (v8686 >> 0x3c)
  t189 = (v8695 >> 0x20)
  t190 = (v8697 >> (zext<64>(extract<7:0>(v8688)) & 0x3f))
  t191 = (v8704 ^ v8682)
  t192 = (v8711 * v8662)
  t193 = (v8718 ^ v8642)
  t194 = (v8731 ^ v8729)
  t195 = (v8733 * v8729)
  t196 = (v8744 >> 0x3c)
  t197 = (v8753 >> 0x20)
  t198 = (v8755 >> (zext<64>(extract<7:0>(v8746)) & 0x3f))
  t199 = (v8769 ^ v8722)
  t200 = (v8771 | v8655)
  t201 = (v8762 ^ v8740)
  t202 = (v8785 * v8729)
  t203 = (v8792 ^ v8642)
  t204 = (v8803 ^ v8796)
  t205 = (v8805 | v8778)
  t206 = concat(0x0, ((v8830 == 1) ? 0x1 : 0x0))
  t207 = (v8968 * v6307)
  t208 = (v9002 - v8277)
  t209 = (v9004 + 0x79ca6)
  t210 = (v8277 + v9020)
  t211 = (v9115 - v9122)
  t212 = (v9138 + v9130)
  t213 = (v9163 - v9122)
  t214 = (v9183 ^ v9181)
  t215 = (v9185 * v9181)
  t216 = (v9196 >> 0x3c)
  t217 = (v9205 >> 0x20)
  t218 = (v9207 >> (zext<64>(extract<7:0>(v9198)) & 0x3f))
  t219 = (v9214 ^ v9192)
  t220 = (v9221 * v9181)
  t221 = (v9228 ^ v8642)
  t222 = (v9232 - v9122)
  t223 = (v9267 + v9259)
  t224 = (v9020 + v8490)
  t225 = (v9301 + v9293)
  t226 = zext<?>(v9340)
  t227 = zext<?>(v9348)
  t228 = zext<?>(v9357)
  t229 = zext<?>(v9362)
  t230 = (v9371 >> 0x1e)
  t231 = zext<?>(v9389)
  t232 = zext<?>(v9426)
  t233 = zext<?>(v9434)
  t234 = (v9442 >> 0x1f)
  t235 = zext<?>(v9469)
  t236 = concat(0x0, (((~(v9487) & ~(v9491)) == 1) ? 0x1 : 0x0))
  t237 = concat(0x0, (((~(v9504) & ~(v9508)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v9544)
  t239 = zext<?>(v9555)
  t240 = zext<?>(v9563)
  t241 = zext<?>(v9572)
  t242 = zext<?>(v9581)
  t243 = (v9573 << 0x1f)
  t244 = (v9435 | v9589)
  t245 = (v9336 >> 0x3d)
  t246 = (v9603 >> 0x3e)
  t247 = concat(0x347d9c, (((~(v9644) & ~(v9648)) == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v9652)
  t249 = concat(extract<63:8>(v9653), ((v9666 == 1) ? 0x1 : 0x0))
  t250 = concat(0x0, ((((~(v9487) & ~(v9491)) == 1) ? 0x1 : 0x0) & ((v9666 == 1) ? 0x1 : 0x0)))
  t251 = concat(0x0, (((((~(v9487) & ~(v9491)) == 1) ? 0x1 : 0x0) & ((v9666 == 1) ? 0x1 : 0x0)) | (((~(v9644) & ~(v9648)) == 1) ? 0x1 : 0x0)))
  t252 = concat(extract<63:8>(v9582), (((~(v9686) & ~(v9690)) == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v9694)
  t254 = zext<?>(v9703)
  t255 = concat(0x347d9c, ((v9717 == 1) ? 0x1 : 0x0))
  t256 = concat(0x0, ((((~(v9504) & ~(v9508)) == 1) ? 0x1 : 0x0) & ((v9717 == 1) ? 0x1 : 0x0)))
  t257 = concat(0x0, (((((~(v9504) & ~(v9508)) == 1) ? 0x1 : 0x0) & ((v9717 == 1) ? 0x1 : 0x0)) | (((~(v9686) & ~(v9690)) == 1) ? 0x1 : 0x0)))
  t258 = concat(0x0, extract<7:0>(v9628))
  t259 = concat(0x0, (extract<7:0>(v9628) + (((((~(v9487) & ~(v9491)) == 1) ? 0x1 : 0x0) & ((v9666 == 1) ? 0x1 : 0x0)) | (((~(v9644) & ~(v9648)) == 1) ? 0x1 : 0x0))))
  t260 = concat(0x0, ((extract<7:0>(v9628) + (((((~(v9487) & ~(v9491)) == 1) ? 0x1 : 0x0) & ((v9666 == 1) ? 0x1 : 0x0)) | (((~(v9644) & ~(v9648)) == 1) ? 0x1 : 0x0))) - (((((~(v9504) & ~(v9508)) == 1) ? 0x1 : 0x0) & ((v9717 == 1) ? 0x1 : 0x0)) | (((~(v9686) & ~(v9690)) == 1) ? 0x1 : 0x0))))
  t261 = (v9767 & v9596)
  t262 = zext<?>(v9777)
  t263 = (v9778 << 0x3e)
  t264 = (v9769 | v9780)
  t265 = (v9794 - v9787)
  t266 = (v9787 - v9820)
  t267 = (v9834 - v9820)
  t268 = (v9820 + v9830)
  t269 = (v9836 - v9830)
  t270 = (v9525 - v9959)
  t271 = (v10026 + v8490)
  t272 = (v10161 + v9876)
  t273 = (v10353 * v10351)
  t274 = (v10359 >> 0x20)
  t275 = (v10368 >> 0x3c)
  t276 = (v10377 >> (zext<64>(extract<7:0>(v10370)) & 0x3f))
  t277 = (v10379 ^ v10355)
  t278 = (v10394 * v10351)
  t279 = (v10401 ^ v10349)
  t280 = (v10361 >> (zext<64>(extract<7:0>(v10370)) & 0x3f))
  t281 = (v10412 ^ v10355)
  t282 = (v10419 * v10351)
  t283 = (v10426 ^ v10349)
  t284 = (v10437 * v10430)
  t285 = (v10443 ^ v10439)
  t286 = (v10469 * v10405)
  t287 = -(v10471)
  t288 = (v10502 * v10430)
  t289 = (v10508 ^ v10504)
  t290 = (v10517 * v10405)
  t291 = -(v10519)
  t292 = (v10445 + v10259)
  t293 = (v10554 * v10430)
  t294 = (v10560 ^ v10556)
  t295 = concat(extract<63:8>(v10569), 0x0)
  t296 = concat(extract<63:8>(v10569), 0x8)
  t297 = extract<63:56>(v2048)
  t298 = extract<55:48>(v2048)
  t299 = extract<47:40>(v2048)
  t300 = extract<39:32>(v2048)
  t301 = extract<31:24>(v2048)
  t302 = extract<23:16>(v2048)
  t303 = extract<15:8>(v2048)
  t304 = extract<63:56>(v2050)
  t305 = extract<55:48>(v2050)
  t306 = extract<47:40>(v2050)
  t307 = extract<39:32>(v2050)
  t308 = extract<31:24>(v2050)
  t309 = extract<23:16>(v2050)
  t310 = extract<15:8>(v2050)
  t311 = extract<63:56>(v2054)
  t312 = extract<55:48>(v2054)
  t313 = extract<47:40>(v2054)
  t314 = extract<39:32>(v2054)
  t315 = extract<31:24>(v2054)
  t316 = extract<23:16>(v2054)
  t317 = extract<15:8>(v2054)
  t318 = extract<63:56>(v2058)
  t319 = extract<55:48>(v2058)
  t320 = extract<47:40>(v2058)
  t321 = extract<39:32>(v2058)
  t322 = extract<31:24>(v2058)
  t323 = extract<23:16>(v2058)
  t324 = extract<15:8>(v2058)
  t325 = extract<63:56>(v2056)
  t326 = extract<55:48>(v2056)
  t327 = extract<47:40>(v2056)
  t328 = extract<39:32>(v2056)
  t329 = extract<31:24>(v2056)
  t330 = extract<23:16>(v2056)
  t331 = extract<15:8>(v2056)
  t332 = extract<63:56>(v2051)
  t333 = extract<55:48>(v2051)
  t334 = extract<47:40>(v2051)
  t335 = extract<39:32>(v2051)
  t336 = extract<31:24>(v2051)
  t337 = extract<23:16>(v2051)
  t338 = extract<15:8>(v2051)
  t339 = extract<63:56>(v2053)
  t340 = extract<55:48>(v2053)
  t341 = extract<47:40>(v2053)
  t342 = extract<39:32>(v2053)
  t343 = extract<31:24>(v2053)
  t344 = extract<23:16>(v2053)
  t345 = extract<15:8>(v2053)
  t346 = extract<63:56>(v2055)
  t347 = extract<55:48>(v2055)
  t348 = extract<47:40>(v2055)
  t349 = extract<39:32>(v2055)
  t350 = extract<31:24>(v2055)
  t351 = extract<23:16>(v2055)
  t352 = extract<15:8>(v2055)
  t353 = extract<63:56>(v2057)
  t354 = extract<55:48>(v2057)
  t355 = extract<47:40>(v2057)
  t356 = extract<39:32>(v2057)
  t357 = extract<31:24>(v2057)
  t358 = extract<23:16>(v2057)
  t359 = extract<15:8>(v2057)
  t360 = extract<63:56>(v2403)
  t361 = extract<55:48>(v2403)
  t362 = extract<47:40>(v2403)
  t363 = extract<39:32>(v2403)
  t364 = extract<31:24>(v2403)
  t365 = extract<23:16>(v2403)
  t366 = extract<15:8>(v2403)
  t367 = extract<63:56>(v2059)
  t368 = extract<55:48>(v2059)
  t369 = extract<47:40>(v2059)
  t370 = extract<39:32>(v2059)
  t371 = extract<31:24>(v2059)
  t372 = extract<23:16>(v2059)
  t373 = extract<15:8>(v2059)
  t374 = extract<63:56>(v2049)
  t375 = extract<55:48>(v2049)
  t376 = extract<47:40>(v2049)
  t377 = extract<39:32>(v2049)
  t378 = extract<31:24>(v2049)
  t379 = extract<23:16>(v2049)
  t380 = extract<15:8>(v2049)
  t381 = extract<63:56>(v2805)
  t382 = extract<55:48>(v2805)
  t383 = extract<47:40>(v2805)
  t384 = extract<39:32>(v2805)
  t385 = extract<31:24>(v2805)
  t386 = extract<23:16>(v2805)
  t387 = extract<15:8>(v2805)
  t388 = extract<63:56>(v2975)
  t389 = extract<55:48>(v2975)
  t390 = extract<47:40>(v2975)
  t391 = extract<39:32>(v2975)
  t392 = extract<31:24>(v2975)
  t393 = extract<23:16>(v2975)
  t394 = extract<15:8>(v2975)
  t395 = extract<63:56>(v2988)
  t396 = extract<55:48>(v2988)
  t397 = extract<47:40>(v2988)
  t398 = extract<39:32>(v2988)
  t399 = extract<31:24>(v2988)
  t400 = extract<23:16>(v2988)
  t401 = extract<15:8>(v2988)
  t402 = extract<63:56>(v3027)
  t403 = extract<55:48>(v3027)
  t404 = extract<47:40>(v3027)
  t405 = extract<39:32>(v3027)
  t406 = extract<31:24>(v3027)
  t407 = extract<23:16>(v3027)
  t408 = extract<15:8>(v3027)
  t409 = extract<63:56>(v3040)
  t410 = extract<55:48>(v3040)
  t411 = extract<47:40>(v3040)
  t412 = extract<39:32>(v3040)
  t413 = extract<31:24>(v3040)
  t414 = extract<23:16>(v3040)
  t415 = extract<15:8>(v3040)
  t416 = extract<63:56>(v3053)
  t417 = extract<55:48>(v3053)
  t418 = extract<47:40>(v3053)
  t419 = extract<39:32>(v3053)
  t420 = extract<31:24>(v3053)
  t421 = extract<23:16>(v3053)
  t422 = extract<15:8>(v3053)
  t423 = extract<63:56>(v3066)
  t424 = extract<55:48>(v3066)
  t425 = extract<47:40>(v3066)
  t426 = extract<39:32>(v3066)
  t427 = extract<31:24>(v3066)
  t428 = extract<23:16>(v3066)
  t429 = extract<15:8>(v3066)
  t430 = extract<63:56>(v3079)
  t431 = extract<55:48>(v3079)
  t432 = extract<47:40>(v3079)
  t433 = extract<39:32>(v3079)
  t434 = extract<31:24>(v3079)
  t435 = extract<23:16>(v3079)
  t436 = extract<15:8>(v3079)
  t437 = (v4248 - v4255)
  t438 = extract<63:56>(v4342)
  t439 = extract<55:48>(v4342)
  t440 = extract<47:40>(v4342)
  t441 = extract<39:32>(v4342)
  t442 = extract<31:24>(v4342)
  t443 = extract<23:16>(v4342)
  t444 = extract<15:8>(v4342)
  t445 = extract<63:56>(v5189)
  t446 = extract<55:48>(v5189)
  t447 = extract<47:40>(v5189)
  t448 = extract<39:32>(v5189)
  t449 = extract<31:24>(v5189)
  t450 = extract<23:16>(v5189)
  t451 = extract<15:8>(v5189)
  t452 = extract<63:56>(v5508)
  t453 = extract<55:48>(v5508)
  t454 = extract<47:40>(v5508)
  t455 = extract<39:32>(v5508)
  t456 = extract<31:24>(v5508)
  t457 = extract<23:16>(v5508)
  t458 = extract<15:8>(v5508)
  t459 = extract<63:56>(v5565)
  t460 = extract<55:48>(v5565)
  t461 = extract<47:40>(v5565)
  t462 = extract<39:32>(v5565)
  t463 = extract<31:24>(v5565)
  t464 = extract<23:16>(v5565)
  t465 = extract<15:8>(v5565)
  t466 = extract<63:56>(v5590)
  t467 = extract<55:48>(v5590)
  t468 = extract<47:40>(v5590)
  t469 = extract<39:32>(v5590)
  t470 = extract<31:24>(v5590)
  t471 = extract<23:16>(v5590)
  t472 = extract<15:8>(v5590)
  t473 = extract<63:56>(v5865)
  t474 = extract<55:48>(v5865)
  t475 = extract<47:40>(v5865)
  t476 = extract<39:32>(v5865)
  t477 = extract<31:24>(v5865)
  t478 = extract<23:16>(v5865)
  t479 = extract<15:8>(v5865)
  t480 = extract<63:56>(v6004)
  t481 = extract<55:48>(v6004)
  t482 = extract<47:40>(v6004)
  t483 = extract<39:32>(v6004)
  t484 = extract<31:24>(v6004)
  t485 = extract<23:16>(v6004)
  t486 = extract<15:8>(v6004)
  t487 = extract<63:56>(v6307)
  t488 = extract<55:48>(v6307)
  t489 = extract<47:40>(v6307)
  t490 = extract<39:32>(v6307)
  t491 = extract<31:24>(v6307)
  t492 = extract<23:16>(v6307)
  t493 = extract<15:8>(v6307)
  t494 = extract<63:56>(v6676)
  t495 = extract<55:48>(v6676)
  t496 = extract<47:40>(v6676)
  t497 = extract<39:32>(v6676)
  t498 = extract<31:24>(v6676)
  t499 = extract<23:16>(v6676)
  t500 = extract<15:8>(v6676)
  t501 = extract<63:56>(v6890)
  t502 = extract<55:48>(v6890)
  t503 = extract<47:40>(v6890)
  t504 = extract<39:32>(v6890)
  t505 = extract<31:24>(v6890)
  t506 = extract<23:16>(v6890)
  t507 = extract<15:8>(v6890)
  t508 = extract<63:56>(v7853)
  t509 = extract<55:48>(v7853)
  t510 = extract<47:40>(v7853)
  t511 = extract<39:32>(v7853)
  t512 = extract<31:24>(v7853)
  t513 = extract<23:16>(v7853)
  t514 = extract<15:8>(v7853)
  t515 = (v8182 - v8189)
  t516 = (extract<31:0>(v8206) & extract<31:0>(v8129))
  t517 = extract<63:56>(v8490)
  t518 = extract<55:48>(v8490)
  t519 = extract<47:40>(v8490)
  t520 = extract<39:32>(v8490)
  t521 = extract<31:24>(v8490)
  t522 = extract<23:16>(v8490)
  t523 = extract<15:8>(v8490)
  t524 = extract<63:56>(v8544)
  t525 = extract<55:48>(v8544)
  t526 = extract<47:40>(v8544)
  t527 = extract<39:32>(v8544)
  t528 = extract<31:24>(v8544)
  t529 = extract<23:16>(v8544)
  t530 = extract<15:8>(v8544)
  t531 = extract<63:56>(v8976)
  t532 = extract<55:48>(v8976)
  t533 = extract<47:40>(v8976)
  t534 = extract<39:32>(v8976)
  t535 = extract<31:24>(v8976)
  t536 = extract<23:16>(v8976)
  t537 = extract<15:8>(v8976)
  t538 = extract<63:56>(v9315)
  t539 = extract<55:48>(v9315)
  t540 = extract<47:40>(v9315)
  t541 = extract<39:32>(v9315)
  t542 = extract<31:24>(v9315)
  t543 = extract<23:16>(v9315)
  t544 = extract<15:8>(v9315)
  t545 = (0x59f75ad & extract<31:0>(v9336))
  t546 = (v9340 + v9340)
  t547 = extract<31:0>((v9057 + v9336))
  t548 = (v9357 - v9348)
  t549 = (extract<31:0>(v9373) & 0x68fb399c)
  t550 = (v9357 & 0x7fffffff)
  t551 = (v9362 & 0x7fffffff)
  t552 = (0x347d9cce + extract<31:0>(v9444))
  t553 = (0x59f75ad - v9426)
  t554 = (v9434 - v9426)
  t555 = (v9469 + extract<31:0>(v9493))
  t556 = (v9544 & 0x7fffffff)
  t557 = (v9544 - v9389)
  t558 = (v9563 - extract<31:0>(v9510))
  t559 = (0x7fffffff & v9572)
  t560 = (0x347d9cce - v9555)
  t561 = (extract<31:0>(v9444) + extract<31:0>(v9493))
  t562 = (v9652 & 0x7fffffff)
  t563 = (v9581 - v9555)
  t564 = (v9389 + extract<31:0>(v9510))
  t565 = -(v9694)
  t566 = (v9703 & 0x7fffffff)
  t567 = ((extract<7:0>(v9628) + (((((~(v9487) & ~(v9491)) == 1) ? 0x1 : 0x0) & ((v9666 == 1) ? 0x1 : 0x0)) | (((~(v9644) & ~(v9648)) == 1) ? 0x1 : 0x0))) - (((((~(v9504) & ~(v9508)) == 1) ? 0x1 : 0x0) & ((v9717 == 1) ? 0x1 : 0x0)) | (((~(v9686) & ~(v9690)) == 1) ? 0x1 : 0x0)))
  t568 = zext<?>(v9776)
  t569 = extract<63:56>(v9876)
  t570 = extract<55:48>(v9876)
  t571 = extract<47:40>(v9876)
  t572 = extract<39:32>(v9876)
  t573 = extract<31:24>(v9876)
  t574 = extract<23:16>(v9876)
  t575 = extract<15:8>(v9876)
  t576 = extract<63:56>(v9866)
  t577 = extract<55:48>(v9866)
  t578 = extract<47:40>(v9866)
  t579 = extract<39:32>(v9866)
  t580 = extract<31:24>(v9866)
  t581 = extract<23:16>(v9866)
  t582 = extract<15:8>(v9866)
  t583 = extract<63:56>(v9935)
  t584 = extract<55:48>(v9935)
  t585 = extract<47:40>(v9935)
  t586 = extract<39:32>(v9935)
  t587 = extract<31:24>(v9935)
  t588 = extract<23:16>(v9935)
  t589 = extract<15:8>(v9935)
  t590 = extract<63:56>(v9818)
  t591 = extract<55:48>(v9818)
  t592 = extract<47:40>(v9818)
  t593 = extract<39:32>(v9818)
  t594 = extract<31:24>(v9818)
  t595 = extract<23:16>(v9818)
  t596 = extract<15:8>(v9818)
  t597 = extract<63:56>(v10034)
  t598 = extract<55:48>(v10034)
  t599 = extract<47:40>(v10034)
  t600 = extract<39:32>(v10034)
  t601 = extract<31:24>(v10034)
  t602 = extract<23:16>(v10034)
  t603 = extract<15:8>(v10034)
  t604 = extract<63:56>(v10239)
  t605 = extract<55:48>(v10239)
  t606 = extract<47:40>(v10239)
  t607 = extract<39:32>(v10239)
  t608 = extract<31:24>(v10239)
  t609 = extract<23:16>(v10239)
  t610 = extract<15:8>(v10239)
  t611 = extract<63:56>(v10215)
  t612 = extract<55:48>(v10215)
  t613 = extract<47:40>(v10215)
  t614 = extract<39:32>(v10215)
  t615 = extract<31:24>(v10215)
  t616 = extract<23:16>(v10215)
  t617 = extract<15:8>(v10215)
  t618 = extract<63:56>(v10223)
  t619 = extract<55:48>(v10223)
  t620 = extract<47:40>(v10223)
  t621 = extract<39:32>(v10223)
  t622 = extract<31:24>(v10223)
  t623 = extract<23:16>(v10223)
  t624 = extract<15:8>(v10223)
  t625 = extract<63:56>(v10255)
  t626 = extract<55:48>(v10255)
  t627 = extract<47:40>(v10255)
  t628 = extract<39:32>(v10255)
  t629 = extract<31:24>(v10255)
  t630 = extract<23:16>(v10255)
  t631 = extract<15:8>(v10255)
  t632 = extract<63:56>(v10253)
  t633 = extract<55:48>(v10253)
  t634 = extract<47:40>(v10253)
  t635 = extract<39:32>(v10253)
  t636 = extract<31:24>(v10253)
  t637 = extract<23:16>(v10253)
  t638 = extract<15:8>(v10253)
  t639 = extract<63:56>(-(v10510))
  t640 = extract<55:48>(-(v10510))
  t641 = extract<47:40>(-(v10510))
  t642 = extract<39:32>(-(v10510))
  t643 = extract<31:24>(-(v10510))
  t644 = extract<23:16>(-(v10510))
  t645 = extract<15:8>(-(v10510))
  t646 = -(v10510)
  t647 = (v10569 - 0x40)
  t648 = (v10569 - 0x320)
  t649 = extract<63:56>(v10550)
  t650 = extract<55:48>(v10550)
  t651 = extract<47:40>(v10550)
  t652 = extract<39:32>(v10550)
  t653 = extract<31:24>(v10550)
  t654 = extract<23:16>(v10550)
  t655 = extract<15:8>(v10550)
  t656 = extract<63:56>(v10569)
  t657 = extract<55:48>(v10569)
  t658 = extract<47:40>(v10569)
  t659 = extract<39:32>(v10569)
  t660 = extract<31:24>(v10569)
  t661 = extract<23:16>(v10569)
  t662 = extract<15:8>(v10569)
  t663 = extract<63:56>(v10577)
  t664 = extract<55:48>(v10577)
  t665 = extract<47:40>(v10577)
  t666 = extract<39:32>(v10577)
  t667 = extract<31:24>(v10577)
  t668 = extract<23:16>(v10577)
  t669 = extract<15:8>(v10577)
  t670 = extract<63:56>(v10598)
  t671 = extract<55:48>(v10598)
  t672 = extract<47:40>(v10598)
  t673 = extract<39:32>(v10598)
  t674 = extract<31:24>(v10598)
  t675 = extract<23:16>(v10598)
  t676 = extract<15:8>(v10598)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b67b83: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141aef974: mov rbp, rsp
    rbp = v2770;

    // 0x141aef97e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141aef989: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141aef992: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141aef99e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141aef9ce: mov rax, rbx
    rax = v2853;

    // 0x141aef9d4: add rax, qword ptr [r12 + 0x120]
    rax = t1;

    // 0x141aefa19: sub rcx, rax
    rcx = v2947;

    // 0x141aefa1c: add rax, rdi
    rax = v2861;

    // 0x141aefa23: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141aefa2f: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141aefa38: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141aefa47: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141aefa56: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141aefa62: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141aefa71: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141aefa80: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141aefa8c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141aefaa2: mov rax, rdi
    rax = v3094;

    // 0x141aefab2: mov r14, rdx
    r14 = v3092;

    // 0x141aefab5: xor r14, r11
    r14 = v3112;

    // 0x141aefabc: mov rcx, r14
    rcx = v3123;

    // 0x141aefac3: mov r8, r14
    r8 = v3123;

    // 0x141aefaeb: mov r14, rdx
    r14 = v3092;

    // 0x141aefaee: xor r14, r11
    r14 = v3173;

    // 0x141aefaf5: mov rcx, r14
    rcx = v3184;

    // 0x141aefafc: mov rax, r14
    rax = v3184;

    // 0x141aefb1a: mov r14, rdx
    r14 = v3092;

    // 0x141aefb21: xor r14, r11
    r14 = v3231;

    // 0x141aefb28: mov rcx, r14
    rcx = v3253;

    // 0x141aefb2f: mov r15, r14
    r15 = v3253;

    // 0x141aefb36: shr r15, cl
    r15 = v3268;

    // 0x141aefb6b: or r14, rcx
    r14 = v3284;

    // 0x141aefb7c: xor rdx, r14
    rdx = v3354;

    // 0x141aefb83: mov rcx, rdx
    rcx = v3363;

    // 0x141aefb91: mov r12, rdx
    r12 = v3363;

    // 0x141aefbc9: or rcx, rdx
    rcx = v3435;

    // 0x141aefbcc: imul rcx, r10
    rcx = v3154;

    // 0x141aefbf0: mov r10, qword ptr [rbp - 0x10]
    r10 = v2932;

    // 0x141aefc30: add r11, r14
    r11 = v3564;

    // 0x141aefc33: sub r11, r8
    r11 = v3576;

    // 0x141aefc43: mov r12, rdx
    r12 = v3594;

    // 0x141aefc50: add rbx, r8
    rbx = v3612;

    // 0x141aefc92: mov r9, r13
    r9 = v2831;

    // 0x141aefc9f: sub rsi, r8
    rsi = v3701;

    // 0x141aefcb6: add rcx, r8
    rcx = v3727;

    // 0x141aefcd8: mov r11, qword ptr [rbp - 0x80]
    r11 = v3092;

    // 0x141aefcdc: xor r11, r8
    r11 = v3768;

    // 0x141aefce3: mov rcx, r11
    rcx = v3779;

    // 0x141aefcea: mov rsi, r11
    rsi = v3779;

    // 0x141aefcf4: add rdx, rdi
    rdx = v3745;

    // 0x141aefd0f: mov r13, qword ptr [rbp - 0x18]
    r13 = v3066;

    // 0x141aefd13: mov r8, r13
    r8 = v3847;

    // 0x141aefd16: xor r8, rdi
    r8 = t2;

    // 0x141aefd19: imul r8, rdi
    r8 = t3;

    // 0x141aefd1d: mov rcx, r8
    rcx = v3858;

    // 0x141aefd20: shr rcx, 0x3c
    rcx = t4;

    // 0x141aefd24: mov rax, r8
    rax = v3858;

    // 0x141aefd27: shr rax, 0x20
    rax = t5;

    // 0x141aefd2b: shr rax, cl
    rax = t6;

    // 0x141aefd3b: mov rdx, rcx
    rdx = v3889;

    // 0x141aefd45: xor rax, r8
    rax = t7;

    // 0x141aefd48: imul rax, rdi
    rax = t8;

    // 0x141aefd56: mov rdi, r13
    rdi = v3847;

    // 0x141aefd59: xor rdi, rsi
    rdi = t9;

    // 0x141aefd5c: imul rdi, rsi
    rdi = t10;

    // 0x141aefd60: mov rcx, rdi
    rcx = v3932;

    // 0x141aefd63: shr rcx, 0x3c
    rcx = t11;

    // 0x141aefd67: mov r11, rdi
    r11 = v3932;

    // 0x141aefd6a: shr r11, 0x20
    r11 = t12;

    // 0x141aefd6e: shr r11, cl
    r11 = t13;

    // 0x141aefd71: xor r11, rdi
    r11 = t14;

    // 0x141aefd74: imul r11, rsi
    r11 = t15;

    // 0x141aefd78: xor rax, r11
    rax = t16;

    // 0x141aefd85: mov rdi, r13
    rdi = v3847;

    // 0x141aefd88: xor rdi, rsi
    rdi = t17;

    // 0x141aefd8b: imul rdi, rsi
    rdi = t18;

    // 0x141aefd8f: mov rcx, rdi
    rcx = v3990;

    // 0x141aefd92: shr rcx, 0x3c
    rcx = t19;

    // 0x141aefd96: mov r8, rdi
    r8 = v3990;

    // 0x141aefd99: shr r8, 0x20
    r8 = t20;

    // 0x141aefd9d: shr r8, cl
    r8 = t21;

    // 0x141aefdaa: xor rcx, rax
    rcx = t22;

    // 0x141aefdad: xor r8, rdi
    r8 = t23;

    // 0x141aefdb0: imul r8, rsi
    r8 = t24;

    // 0x141aefdb4: xor r8, r11
    r8 = t25;

    // 0x141aefdc1: xor r14, r8
    r14 = t26;

    // 0x141aefdde: mov rax, qword ptr [rbp - 0x30]
    rax = v2835;

    // 0x141aefdf0: mov rdi, rax
    rdi = v4082;

    // 0x141aefdf7: mov r15, qword ptr [rbp - 0x38]
    r15 = v3435;

    // 0x141aefe0e: mov rdx, r10
    rdx = v3512;

    // 0x141aefe17: sub rdi, rax
    rdi = v4092;

    // 0x141aefe24: add r8, rdi
    r8 = v4152;

    // 0x141aefe36: mov r9, r8
    r9 = v4175;

    // 0x141aefe39: or r14, rcx
    r14 = t27;

    // 0x141aefe3c: sete r14b
    r14 = t28;

    // 0x141aefe40: and r14b, dl
    r14 = t29;

    // 0x141aefe4d: mov r15, r13
    r15 = v3847;

    // 0x141aefe50: xor r15, rbx
    r15 = t30;

    // 0x141aefe53: imul r15, rbx
    r15 = t31;

    // 0x141aefe57: mov rcx, r15
    rcx = v4208;

    // 0x141aefe5a: shr rcx, 0x3c
    rcx = t32;

    // 0x141aefe5e: mov r12, r15
    r12 = v4208;

    // 0x141aefe61: shr r12, 0x20
    r12 = t33;

    // 0x141aefe65: shr r12, cl
    r12 = t34;

    // 0x141aefe68: xor r12, r15
    r12 = t35;

    // 0x141aefe6b: imul r12, rbx
    r12 = t36;

    // 0x141aefe6f: xor r12, r11
    r12 = t37;

    // 0x141aefe84: sete al
    rax = t38;

    // 0x141aefe8d: mov rdx, rax
    rdx = v4271;

    // 0x141aefe9e: mov r8, r13
    r8 = v3847;

    // 0x141aefea1: xor r8, rbx
    r8 = t39;

    // 0x141aefea4: imul r8, rbx
    r8 = t40;

    // 0x141aefea8: mov rcx, r8
    rcx = v4302;

    // 0x141aefeab: shr rcx, 0x3c
    rcx = t41;

    // 0x141aefeaf: mov rax, r8
    rax = v4302;

    // 0x141aefeb2: shr rax, 0x20
    rax = t42;

    // 0x141aefeb6: shr rax, cl
    rax = t43;

    // 0x141aefeb9: xor rax, r8
    rax = t44;

    // 0x141aefebc: imul rax, rbx
    rax = t45;

    // 0x141aefec0: xor rax, r11
    rax = t46;

    // 0x141aefeca: lea rbx, [rdi + rax]
    rbx = v4342;

    // 0x141aefece: sub rbx, r9
    rbx = v4360;

    // 0x141aefed1: mov r13, r9
    r13 = v4179;

    // 0x141aefee2: mov r9, qword ptr [rbp - 0x20]
    r9 = v2988;

    // 0x141aefee6: mov r15, r9
    r15 = v4385;

    // 0x141aefee9: xor r15, r14
    r15 = t47;

    // 0x141aefeec: imul r15, r14
    r15 = t48;

    // 0x141aefef0: mov rcx, r15
    rcx = v4396;

    // 0x141aefef3: shr rcx, 0x3c
    rcx = t49;

    // 0x141aefef7: mov r11, r15
    r11 = v4396;

    // 0x141aefefa: shr r11, 0x20
    r11 = t50;

    // 0x141aefefe: shr r11, cl
    r11 = t51;

    // 0x141aeff0b: add r10, rbx
    r10 = t52;

    // 0x141aeff0e: xor r11, r15
    r11 = t53;

    // 0x141aeff11: imul r11, r14
    r11 = t54;

    // 0x141aeff1f: mov r15, r9
    r15 = v4385;

    // 0x141aeff22: xor r15, r14
    r15 = t55;

    // 0x141aeff25: imul r15, r14
    r15 = t56;

    // 0x141aeff29: mov rcx, r15
    rcx = v4457;

    // 0x141aeff2c: shr rcx, 0x3c
    rcx = t57;

    // 0x141aeff30: mov rbx, r15
    rbx = v4457;

    // 0x141aeff33: shr rbx, 0x20
    rbx = t58;

    // 0x141aeff37: shr rbx, cl
    rbx = t59;

    // 0x141aeff3a: xor rbx, r15
    rbx = t60;

    // 0x141aeff3d: imul rbx, r14
    rbx = t61;

    // 0x141aeff41: xor rbx, r11
    rbx = t62;

    // 0x141aeff4e: mov r12, r9
    r12 = v4385;

    // 0x141aeff51: xor r12, r14
    r12 = t63;

    // 0x141aeff54: imul r12, r14
    r12 = t64;

    // 0x141aeff58: mov rcx, r12
    rcx = v4515;

    // 0x141aeff5b: shr rcx, 0x3c
    rcx = t65;

    // 0x141aeff5f: mov r15, r12
    r15 = v4515;

    // 0x141aeff62: shr r15, 0x20
    r15 = t66;

    // 0x141aeff66: shr r15, cl
    r15 = t67;

    // 0x141aeff73: xor rcx, rbx
    rcx = t68;

    // 0x141aeff76: xor r15, r12
    r15 = t69;

    // 0x141aeff79: imul r15, r14
    r15 = t70;

    // 0x141aeff7d: xor r15, r11
    r15 = t71;

    // 0x141aeff8a: xor r12, r15
    r12 = t72;

    // 0x141aeff8d: or r12, rcx
    r12 = t73;

    // 0x141aeff9a: mov r14, r9
    r14 = v4385;

    // 0x141aeff9d: xor r14, rbx
    r14 = t74;

    // 0x141aeffa0: imul r14, rbx
    r14 = t75;

    // 0x141aeffa4: mov rcx, r14
    rcx = v4598;

    // 0x141aeffa7: shr rcx, 0x3c
    rcx = t76;

    // 0x141aeffab: mov r15, r14
    r15 = v4598;

    // 0x141aeffae: shr r15, 0x20
    r15 = t77;

    // 0x141aeffb2: shr r15, cl
    r15 = t78;

    // 0x141aeffb5: xor r15, r14
    r15 = t79;

    // 0x141aeffb8: imul r15, rbx
    r15 = t80;

    // 0x141aeffbc: xor r15, r11
    r15 = t81;

    // 0x141aeffc9: xor rcx, r15
    rcx = t82;

    // 0x141aeffd0: mov r8, qword ptr [rbp - 0x40]
    r8 = v3535;

    // 0x141aeffe1: mov r15, rdi
    r15 = v4144;

    // 0x141aeffe4: sub r15, rbx
    r15 = v4671;

    // 0x141aefff1: add r14, r15
    r14 = v4681;

    // 0x141af0005: or rcx, r12
    rcx = t83;

    // 0x141af0008: sete r13b
    r13 = t84;

    // 0x141af0016: xor r9, rdx
    r9 = t85;

    // 0x141af0019: imul r9, rdx
    r9 = t86;

    // 0x141af001d: mov rcx, r9
    rcx = v4733;

    // 0x141af0020: shr rcx, 0x3c
    rcx = t87;

    // 0x141af0024: mov r12, r9
    r12 = v4733;

    // 0x141af0027: shr r12, 0x20
    r12 = t88;

    // 0x141af002b: shr r12, cl
    r12 = t89;

    // 0x141af002e: xor r12, r9
    r12 = t90;

    // 0x141af0031: imul r12, rdx
    r12 = t91;

    // 0x141af0035: xor r12, r11
    r12 = t92;

    // 0x141af0038: add r12, rdi
    r12 = v4773;

    // 0x141af003b: sub r12, qword ptr [rbp - 0x68]
    r12 = v4780;

    // 0x141af003f: sub r12, r10
    r12 = v4788;

    // 0x141af0042: sub r12, r14
    r12 = v4796;

    // 0x141af004f: add rax, r12
    rax = t93;

    // 0x141af005d: sub r15, r14
    r15 = v4673;

    // 0x141af0060: sub r15, rax
    r15 = v4844;

    // 0x141af006d: add rcx, r15
    rcx = v4860;

    // 0x141af0070: add rsi, qword ptr [rbp - 0xc0]
    rsi = v2792;

    // 0x141af0077: add rsi, qword ptr [rbp - 0x48]
    rsi = v4870;

    // 0x141af007b: add rsi, rbx
    rsi = v4878;

    // 0x141af007e: add rsi, r14
    rsi = v4886;

    // 0x141af0081: add rsi, rax
    rsi = v4894;

    // 0x141af00a1: add rax, rcx
    rax = v4912;

    // 0x141af00ad: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2818;

    // 0x141af00b1: mov rcx, rdx
    rcx = v4965;

    // 0x141af00b7: mov rbx, rdx
    rbx = v4965;

    // 0x141af00ba: mov r14, rdx
    r14 = v4965;

    // 0x141af00d2: mov rdx, rcx
    rdx = v4998;

    // 0x141af00e0: mov rax, r8
    rax = v5011;

    // 0x141af00e7: add rax, r10
    rax = v4994;

    // 0x141af00ea: mov r11, rax
    r11 = v5024;

    // 0x141af00ed: add rax, rdx
    rax = v5004;

    // 0x141af010a: mov r9, rax
    r9 = v5034;

    // 0x141af0110: add r9, r9
    r9 = v5062;

    // 0x141af0113: add rax, rsi
    rax = v5058;

    // 0x141af0116: mov rdi, rax
    rdi = v5077;

    // 0x141af0119: sub rax, r9
    rax = v5077;

    // 0x141af0148: mov r12, qword ptr [rbp - 0x88]
    r12 = v2831;

    // 0x141af0163: xor rcx, qword ptr [rbp - 0xa0]
    rcx = t94;

    // 0x141af016a: mov rsi, qword ptr [rbp - 8]
    rsi = v2805;

    // 0x141af016e: sub rsi, rcx
    rsi = t95;

    // 0x141af0175: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3453;

    // 0x141af0179: or rbx, qword ptr [rbp - 0x38]
    rbx = v5208;

    // 0x141af0181: imul rbx, rsi
    rbx = v5189;

    // 0x141af0185: add rcx, rbx
    rcx = t96;

    // 0x141af0195: mov r14, rdx
    r14 = v5051;

    // 0x141af01a6: mov r10, qword ptr [rbp - 0x60]
    r10 = v3620;

    // 0x141af01aa: mov r13, qword ptr [rbp - 0x58]
    r13 = v3808;

    // 0x141af01ae: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4055;

    // 0x141af0202: sub rax, rcx
    rax = t97;

    // 0x141af0205: add rax, r14
    rax = t98;

    // 0x141af0208: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4162;

    // 0x141af0213: add rbx, rax
    rbx = v5228;

    // 0x141af0216: mov r13, qword ptr [rbp - 8]
    r13 = v5189;

    // 0x141af021a: sub r13, rbx
    r13 = t99;

    // 0x141af023a: mov r9, r12
    r9 = v5150;

    // 0x141af0243: mov r11, qword ptr [rbp - 0x78]
    r11 = v3027;

    // 0x141af0247: mov rsi, r11
    rsi = v5495;

    // 0x141af024a: and rsi, 0xffffffffffffff00
    rsi = t100;

    // 0x141af0255: or r8, rsi
    r8 = t101;

    // 0x141af0258: mov rbx, r8
    rbx = v5508;

    // 0x141af026e: imul r8, rsi
    r8 = t102;

    // 0x141af0284: add r10, r8
    r10 = v5534;

    // 0x141af0287: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3053;

    // 0x141af028e: xor rdx, r8
    rdx = t103;

    // 0x141af029b: add rsi, r10
    rsi = t104;

    // 0x141af02ac: imul r14, r11
    r14 = t105;

    // 0x141af02b0: lea rsi, [r10 + r11]
    rsi = t106;

    // 0x141af02bb: add r14, r10
    r14 = t107;

    // 0x141af02be: add r10, rdx
    r10 = t108;

    // 0x141af02c1: sub rdx, rcx
    rdx = t109;

    // 0x141af02c4: add rcx, rax
    rcx = v5232;

    // 0x141af02c7: sub rdx, rax
    rdx = v5619;

    // 0x141af02ca: mov rsi, r13
    rsi = v5449;

    // 0x141af02cd: mov rax, r13
    rax = v5449;

    // 0x141af02d0: mov r15, qword ptr [rbp - 0x10]
    r15 = v4271;

    // 0x141af02d8: add rcx, rax
    rcx = v5627;

    // 0x141af02db: sub rdx, rax
    rdx = v5635;

    // 0x141af02de: sub rsi, rax
    rsi = v5643;

    // 0x141af02e1: mov r11, qword ptr [rbp - 0x98]
    r11 = v4691;

    // 0x141af02ec: add rcx, rdx
    rcx = v5653;

    // 0x141af02ef: sub rsi, rdx
    rsi = v5669;

    // 0x141af0304: imul rax, qword ptr [rbp - 0x28]
    rax = v5703;

    // 0x141af031e: sub rax, rdx
    rax = v5711;

    // 0x141af0336: sub rax, rdx
    rax = v5740;

    // 0x141af0346: mov rdi, r11
    rdi = v5677;

    // 0x141af0351: sub rax, rdx
    rax = v5773;

    // 0x141af0365: mov r11, qword ptr [rbp - 0x68]
    r11 = v4822;

    // 0x141af0371: or r11, qword ptr [rbp - 0x18]
    r11 = v4927;

    // 0x141af0379: add rsi, rcx
    rsi = v5683;

    // 0x141af037c: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x141af0383: mov rax, qword ptr [rbp - 0x20]
    rax = v4944;

    // 0x141af0390: mov rsi, r12
    rsi = v5873;

    // 0x141af039d: mov rdx, r9
    rdx = v5478;

    // 0x141af03b0: xor rcx, r8
    rcx = t110;

    // 0x141af03d7: or rax, qword ptr [rbp - 0xe8]
    rax = v2902;

    // 0x141af03de: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2975;

    // 0x141af03e5: sub rdx, rcx
    rdx = t111;

    // 0x141af03e8: or rax, rdi
    rax = v5960;

    // 0x141af03eb: mov r12, rdi
    r12 = v5791;

    // 0x141af03ee: or rax, r15
    rax = v5977;

    // 0x141af03f1: or rax, r11
    rax = v5986;

    // 0x141af03f4: imul rax, rdx
    rax = v5969;

    // 0x141af03f8: add rax, rcx
    rax = t112;

    // 0x141af041b: mov rcx, qword ptr [rbp - 8]
    rcx = v5508;

    // 0x141af041f: imul rcx, rax
    rcx = t113;

    // 0x141af0423: add rsi, rcx
    rsi = v6035;

    // 0x141af0430: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3092;

    // 0x141af0434: mov r13, rdx
    r13 = v6049;

    // 0x141af0437: xor r13, rbx
    r13 = v6047;

    // 0x141af043e: mov rcx, r13
    rcx = v6060;

    // 0x141af0445: mov rax, r13
    rax = v6060;

    // 0x141af0452: mov r13, rdx
    r13 = v6049;

    // 0x141af045f: xor r13, rdi
    r13 = v6098;

    // 0x141af0466: mov rcx, r13
    rcx = v6107;

    // 0x141af046d: mov rdx, r13
    rdx = v6107;

    // 0x141af04a0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5565;

    // 0x141af04a4: add rcx, rax
    rcx = t114;

    // 0x141af04a7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4098;

    // 0x141af04af: add rsi, rcx
    rsi = v6039;

    // 0x141af04b2: mov r13, qword ptr [rbp - 0xc8]
    r13 = v5590;

    // 0x141af04b9: sub r13, rcx
    r13 = v6197;

    // 0x141af04bc: sub r14, rcx
    r14 = v5603;

    // 0x141af04bf: sub r10, rcx
    r10 = v5611;

    // 0x141af04c2: mov rax, r13
    rax = v6199;

    // 0x141af04c5: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4162;

    // 0x141af04d0: sub r14, rax
    r14 = v6207;

    // 0x141af04d7: sub r10, rax
    r10 = v6215;

    // 0x141af04da: add rax, r14
    rax = v6239;

    // 0x141af04dd: sub r10, r14
    r10 = v6243;

    // 0x141af04e0: add rsi, rax
    rsi = v6189;

    // 0x141af04e3: sub r13, rax
    r13 = v6199;

    // 0x141af04ea: add rsi, r10
    rsi = v6267;

    // 0x141af04ed: sub r13, r10
    r13 = v6275;

    // 0x141af04f4: add r13, rsi
    r13 = v6287;

    // 0x141af04f7: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x141af0534: sub rcx, rsi
    rcx = v6353;

    // 0x141af054f: mov r15, rdi
    r15 = v6183;

    // 0x141af0552: mov rdx, r8
    rdx = v6375;

    // 0x141af0555: sub rdx, rsi
    rdx = v6389;

    // 0x141af0558: sub rdx, rax
    rdx = v6391;

    // 0x141af0568: add rax, rsi
    rax = v6338;

    // 0x141af056f: mov r13, rbx
    r13 = v6225;

    // 0x141af0572: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3040;

    // 0x141af0579: sub rdx, rax
    rdx = v6431;

    // 0x141af057c: sub rdx, rcx
    rdx = v6433;

    // 0x141af0589: add rdi, rdx
    rdi = t115;

    // 0x141af058c: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3079;

    // 0x141af0593: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3092;

    // 0x141af0597: sub r10, rbx
    r10 = v6459;

    // 0x141af059a: sub r8, rbx
    r8 = v6375;

    // 0x141af05a7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5210;

    // 0x141af05ab: imul r14, rdx
    r14 = v6479;

    // 0x141af05af: imul rdx, r10
    rdx = v6463;

    // 0x141af05b3: sub r8, rdx
    r8 = t116;

    // 0x141af05c0: add rsi, r8
    rsi = t117;

    // 0x141af05c7: lea r8, [rdx + rbx]
    r8 = v6487;

    // 0x141af05cb: add rdx, rsi
    rdx = v6487;

    // 0x141af05ce: sub r10, rdx
    r10 = t118;

    // 0x141af05d1: mov rdx, r10
    rdx = v6523;

    // 0x141af05d4: mov rbx, r10
    rbx = v6523;

    // 0x141af05d7: mov r13, qword ptr [rbp - 0x10]
    r13 = v4271;

    // 0x141af05df: sub r9, r8
    r9 = t119;

    // 0x141af05e2: sub r9, rsi
    r9 = v6541;

    // 0x141af05e5: sub r9, rdx
    r9 = v6549;

    // 0x141af05f2: add r10, r9
    r10 = t120;

    // 0x141af05f5: mov r9, qword ptr [rbp - 0x98]
    r9 = v4691;

    // 0x141af0600: or r9, r13
    r9 = v6535;

    // 0x141af0603: or r9, r11
    r9 = v5854;

    // 0x141af060a: add rax, rcx
    rax = v6425;

    // 0x141af0617: add rcx, rax
    rcx = v6607;

    // 0x141af061a: add rcx, rdi
    rcx = v6609;

    // 0x141af0625: lea rax, [r8 + rsi]
    rax = v6513;

    // 0x141af0629: add rax, rdx
    rax = v6636;

    // 0x141af062c: mov rcx, rbx
    rcx = v6533;

    // 0x141af062f: sub rcx, rdx
    rcx = v6646;

    // 0x141af0632: add rax, r10
    rax = v6638;

    // 0x141af0635: sub rcx, r10
    rcx = v6648;

    // 0x141af063c: add rcx, rax
    rcx = v6656;

    // 0x141af0647: mov rax, qword ptr [rbp - 0xd8]
    rax = v3889;

    // 0x141af0652: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4342;

    // 0x141af0659: sub rdx, rax
    rdx = v6701;

    // 0x141af065c: mov rcx, rax
    rcx = v6697;

    // 0x141af0669: add rax, rdx
    rax = t121;

    // 0x141af0670: add rax, rcx
    rax = v6711;

    // 0x141af067d: sub rcx, rax
    rcx = v6735;

    // 0x141af0680: add rax, qword ptr [rbp - 0xc0]
    rax = v2792;

    // 0x141af0694: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4927;

    // 0x141af069c: add rdx, rcx
    rdx = v6755;

    // 0x141af06a7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5839;

    // 0x141af06ab: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5808;

    // 0x141af06af: sub rcx, rdx
    rcx = v6790;

    // 0x141af06c3: mov rcx, r14
    rcx = v6483;

    // 0x141af06cd: add rcx, qword ptr [rbp - 0x78]
    rcx = v6816;

    // 0x141af06d1: add rcx, qword ptr [rbp - 0x58]
    rcx = v6824;

    // 0x141af06d5: add rcx, qword ptr [rbp - 0x50]
    rcx = v6832;

    // 0x141af06d9: add rcx, rdx
    rcx = v6840;

    // 0x141af06dc: add rcx, rax
    rcx = v6848;

    // 0x141af06f7: pop rbp
    rbp = v2057;

    // 0x141082d81: mov rbp, rsp
    rbp = v6895;

    // 0x141082d8b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141082d93: mov r9, qword ptr [r12 + 0x198]
    r9 = v6769;

    // 0x141082dc3: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141082df2: imul rdx, rsi
    rdx = v6996;

    // 0x141082e13: mov r8, rdi
    r8 = v7044;

    // 0x141082e27: mov r10, r9
    r10 = v6919;

    // 0x141082e41: mov rdi, rax
    rdi = v7099;

    // 0x141082e4d: mov rbx, r13
    rbx = v6965;

    // 0x141082e5a: mov rdx, r9
    rdx = v7131;

    // 0x141082e6f: mov rcx, r14
    rcx = v7158;

    // 0x141082e81: add rcx, rax
    rcx = v7171;

    // 0x141082e84: mov r11, rcx
    r11 = v7186;

    // 0x141082e87: add rcx, rdx
    rcx = v7137;

    // 0x141082ede: mov r8, rdx
    r8 = v7248;

    // 0x141082f5b: mov rax, qword ptr [rbp - 0x40]
    rax = v6965;

    // 0x141082f6f: mov r9, rdx
    r9 = v7248;

    // 0x141082fbc: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6315;

    // 0x141082fc0: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v2390;

    // 0x141082ff7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7221;

    // 0x141082ffe: mov rax, rdx
    rax = v7766;

    // 0x14108301e: mov rdx, qword ptr [rbx + 8]
    rdx = v5865;

    // 0x141083027: add rax, rcx
    rax = v7816;

    // 0x14108303b: mov rdi, rdx
    rdi = v7824;

    // 0x14108303e: mov r10, rdx
    r10 = v7824;

    // 0x141083041: xor rdi, rax
    rdi = t122;

    // 0x141083044: imul rdi, rax
    rdi = t123;

    // 0x141083048: mov rcx, rdi
    rcx = v7862;

    // 0x14108304b: shr rcx, 0x3c
    rcx = t124;

    // 0x14108304f: mov rsi, rdi
    rsi = v7862;

    // 0x141083052: shr rsi, 0x20
    rsi = t125;

    // 0x141083056: shr rsi, cl
    rsi = t126;

    // 0x141083063: mov r9, rdx
    r9 = v7824;

    // 0x141083066: xor r9, r8
    r9 = t127;

    // 0x141083069: imul r9, r8
    r9 = t128;

    // 0x14108306d: mov rcx, r9
    rcx = v7902;

    // 0x141083070: shr rcx, 0x3c
    rcx = t129;

    // 0x141083074: mov rdx, r9
    rdx = v7902;

    // 0x141083077: shr rdx, 0x20
    rdx = t130;

    // 0x14108307b: shr rdx, cl
    rdx = t131;

    // 0x14108307e: xor rsi, rdi
    rsi = t132;

    // 0x141083081: imul rsi, rax
    rsi = t133;

    // 0x141083085: xor rdx, r9
    rdx = t134;

    // 0x141083088: imul rdx, r8
    rdx = t135;

    // 0x14108308c: xor rsi, rdx
    rsi = t136;

    // 0x141083099: add rax, rsi
    rax = t137;

    // 0x1410830a6: mov rdi, r10
    rdi = v7853;

    // 0x1410830a9: xor rdi, rsi
    rdi = t138;

    // 0x1410830ac: imul rdi, rsi
    rdi = t139;

    // 0x1410830b0: mov rcx, rdi
    rcx = v7981;

    // 0x1410830b3: shr rcx, 0x3c
    rcx = t140;

    // 0x1410830b7: mov r8, rdi
    r8 = v7981;

    // 0x1410830ba: shr r8, 0x20
    r8 = t141;

    // 0x1410830be: shr r8, cl
    r8 = t142;

    // 0x1410830c1: xor r8, rdi
    r8 = t143;

    // 0x1410830c4: imul r8, rsi
    r8 = t144;

    // 0x1410830c8: xor r8, rdx
    r8 = t145;

    // 0x1410830d5: xor rsi, r8
    rsi = t146;

    // 0x1410830e2: mov r8, r10
    r8 = v7853;

    // 0x1410830ec: xor r8, rdi
    r8 = t147;

    // 0x1410830ef: imul r8, rdi
    r8 = t148;

    // 0x1410830f3: mov rcx, r8
    rcx = v8059;

    // 0x1410830f6: shr rcx, 0x3c
    rcx = t149;

    // 0x1410830fa: mov r9, r8
    r9 = v8059;

    // 0x1410830fd: shr r9, 0x20
    r9 = t150;

    // 0x141083101: shr r9, cl
    r9 = t151;

    // 0x141083104: xor r9, r8
    r9 = t152;

    // 0x141083107: imul r9, rdi
    r9 = t153;

    // 0x14108310b: xor r9, rdx
    r9 = t154;

    // 0x141083118: xor rcx, r9
    rcx = t155;

    // 0x14108311d: or rcx, rsi
    rcx = t156;

    // 0x141083120: sete dil
    rdi = t157;

    // 0x14108312e: mov r8, r10
    r8 = v7853;

    // 0x141083131: xor r8, rsi
    r8 = t158;

    // 0x141083134: imul r8, rsi
    r8 = t159;

    // 0x141083138: mov rcx, r8
    rcx = v8142;

    // 0x14108313b: shr rcx, 0x3c
    rcx = t160;

    // 0x14108313f: mov r9, r8
    r9 = v8142;

    // 0x141083142: shr r9, 0x20
    r9 = t161;

    // 0x141083146: shr r9, cl
    r9 = t162;

    // 0x141083149: xor r9, r8
    r9 = t163;

    // 0x14108314c: imul r9, rsi
    r9 = t164;

    // 0x141083150: xor r9, rdx
    r9 = t165;

    // 0x141083162: sete sil
    rsi = t166;

    // 0x141083166: mov rcx, qword ptr [rbx + 0x100]
    rcx = v6617;

    // 0x14108318c: mov r9, r8
    r9 = v8223;

    // 0x14108318f: mov r10, r8
    r10 = v8223;

    // 0x141083199: mov rcx, r9
    rcx = v8240;

    // 0x1410831a0: mov r8, r9
    r8 = v8240;

    // 0x1410831aa: and esi, edi
    rsi = t167;

    // 0x1410831ac: imul rsi, rax
    rsi = t168;

    // 0x1410831c1: mov rdi, r10
    rdi = v8231;

    // 0x1410831c4: mov r11, r10
    r11 = v8231;

    // 0x1410831ce: mov rcx, rdi
    rcx = v8305;

    // 0x1410831d5: mov rdx, rdi
    rdx = v8305;

    // 0x1410831fe: mov rcx, r10
    rcx = v8372;

    // 0x141083205: mov rax, r10
    rax = v8372;

    // 0x141083230: mov r10, r11
    r10 = v8296;

    // 0x14108323a: mov rcx, r10
    rcx = v8439;

    // 0x141083241: mov r11, r10
    r11 = v8439;

    // 0x14108325f: mov rcx, qword ptr [rbx]
    rcx = v5875;

    // 0x141083262: add rcx, rsi
    rcx = t169;

    // 0x14108327e: mov r13, rcx
    r13 = v8532;

    // 0x141083281: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x141083285: mov r12, rbx
    r12 = v7709;

    // 0x141083292: mov r10, rcx
    r10 = v8536;

    // 0x141083295: mov r14, rcx
    r14 = v8536;

    // 0x141083298: xor r10, rax
    r10 = t170;

    // 0x14108329b: imul r10, rax
    r10 = t171;

    // 0x14108329f: mov rcx, r10
    rcx = v8553;

    // 0x1410832a2: shr rcx, 0x3c
    rcx = t172;

    // 0x1410832a6: mov r11, r10
    r11 = v8553;

    // 0x1410832a9: shr r11, 0x20
    r11 = t173;

    // 0x1410832ad: shr r11, cl
    r11 = t174;

    // 0x1410832b0: xor r11, r10
    r11 = t175;

    // 0x1410832b3: imul r11, rax
    r11 = t176;

    // 0x1410832c1: mov rbx, r14
    rbx = v8544;

    // 0x1410832c4: mov r15, r14
    r15 = v8544;

    // 0x1410832c7: xor rbx, r10
    rbx = t177;

    // 0x1410832ca: imul rbx, r10
    rbx = t178;

    // 0x1410832ce: mov rcx, rbx
    rcx = v8606;

    // 0x1410832d1: shr rcx, 0x3c
    rcx = t179;

    // 0x1410832d5: mov rax, rbx
    rax = v8606;

    // 0x1410832d8: shr rax, 0x20
    rax = t180;

    // 0x1410832dc: shr rax, cl
    rax = t181;

    // 0x1410832df: xor rax, rbx
    rax = t182;

    // 0x1410832e2: imul rax, r10
    rax = t183;

    // 0x1410832e6: xor r11, rax
    r11 = t184;

    // 0x1410832f3: xor r10, r11
    r10 = t185;

    // 0x141083304: xor r14, rbx
    r14 = t186;

    // 0x141083307: imul r14, rbx
    r14 = t187;

    // 0x14108330b: mov rcx, r14
    rcx = v8682;

    // 0x14108330e: shr rcx, 0x3c
    rcx = t188;

    // 0x141083312: mov r11, r14
    r11 = v8682;

    // 0x141083315: shr r11, 0x20
    r11 = t189;

    // 0x141083319: shr r11, cl
    r11 = t190;

    // 0x14108331c: xor r11, r14
    r11 = t191;

    // 0x14108331f: imul r11, rbx
    r11 = t192;

    // 0x141083323: xor r11, rax
    r11 = t193;

    // 0x141083330: mov r14, r15
    r14 = v8597;

    // 0x141083333: xor r14, rbx
    r14 = t194;

    // 0x141083336: imul r14, rbx
    r14 = t195;

    // 0x14108333a: mov rcx, r14
    rcx = v8740;

    // 0x14108333d: shr rcx, 0x3c
    rcx = t196;

    // 0x141083341: mov r15, r14
    r15 = v8740;

    // 0x141083344: shr r15, 0x20
    r15 = t197;

    // 0x141083348: shr r15, cl
    r15 = t198;

    // 0x141083355: xor rcx, r11
    rcx = t199;

    // 0x141083358: or rcx, r10
    rcx = t200;

    // 0x14108335b: xor r15, r14
    r15 = t201;

    // 0x14108335e: imul r15, rbx
    r15 = t202;

    // 0x141083362: xor r15, rax
    r15 = t203;

    // 0x14108336f: xor r10, r15
    r10 = t204;

    // 0x141083372: mov r14, qword ptr [rbp - 0x10]
    r14 = v7044;

    // 0x141083379: mov r11, qword ptr [rbp - 0x38]
    r11 = v6919;

    // 0x141083380: or r10, rcx
    r10 = t205;

    // 0x141083388: sete cl
    rcx = t206;

    // 0x14108338e: mov r10, rcx
    r10 = v8836;

    // 0x141083397: mov r15, r11
    r15 = v8816;

    // 0x14108339f: mov rbx, r10
    rbx = v8843;

    // 0x1410833a2: mov r11, r10
    r11 = v8843;

    // 0x1410833a9: or rbx, rdi
    rbx = v8858;

    // 0x1410833ac: mov r10, rbx
    r10 = v8875;

    // 0x1410833b3: mov r14, rdi
    r14 = v8858;

    // 0x1410833cf: or rdi, r10
    rdi = v8882;

    // 0x1410833ee: add rdi, rcx
    rdi = v8966;

    // 0x1410833f1: imul rdi, qword ptr [r12 + 0xf8]
    rdi = t207;

    // 0x141083401: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6952;

    // 0x141083411: sub rbx, rsi
    rbx = t208;

    // 0x141083414: add rbx, 0x79ca6
    rbx = t209;

    // 0x14108341b: imul rbx, rcx
    rbx = v9012;

    // 0x14108341f: mov r15, rcx
    r15 = v8995;

    // 0x14108343d: mov r12, qword ptr [rbp - 0x68]
    r12 = v8231;

    // 0x141083441: mov r9, r12
    r9 = v9057;

    // 0x14108344b: mov rcx, r9
    rcx = v9068;

    // 0x141083452: mov r10, r9
    r10 = v9068;

    // 0x141083469: add rsi, rbx
    rsi = t210;

    // 0x14108346c: sub r10, rsi
    r10 = t211;

    // 0x141083479: add rdx, r10
    rdx = t212;

    // 0x14108348e: sub rdi, rsi
    rdi = t213;

    // 0x141083491: sub rdi, rdx
    rdi = v9165;

    // 0x14108349e: mov r9, qword ptr [rbp - 8]
    r9 = v8544;

    // 0x1410834a2: xor r9, r8
    r9 = t214;

    // 0x1410834a5: imul r9, r8
    r9 = t215;

    // 0x1410834a9: mov rcx, r9
    rcx = v9192;

    // 0x1410834ac: shr rcx, 0x3c
    rcx = t216;

    // 0x1410834b0: mov r10, r9
    r10 = v9192;

    // 0x1410834b3: shr r10, 0x20
    r10 = t217;

    // 0x1410834b7: shr r10, cl
    r10 = t218;

    // 0x1410834ba: xor r10, r9
    r10 = t219;

    // 0x1410834bd: imul r10, r8
    r10 = t220;

    // 0x1410834c1: xor r10, rax
    r10 = t221;

    // 0x1410834c4: sub r10, rsi
    r10 = t222;

    // 0x1410834cb: sub r10, rdx
    r10 = v9239;

    // 0x1410834ce: sub r10, rdi
    r10 = v9251;

    // 0x1410834db: add rax, r10
    rax = t223;

    // 0x1410834de: add rbx, qword ptr [rbp - 0x18]
    rbx = t224;

    // 0x1410834e2: add rbx, rdx
    rbx = v9277;

    // 0x1410834e5: add rbx, rdi
    rbx = v9285;

    // 0x1410834f2: add rcx, rbx
    rcx = t225;

    // 0x1410834f9: add rcx, rax
    rcx = v9303;

    // 0x141083500: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6315;

    // 0x141083504: mov r8, qword ptr [rdi + 0x150]
    r8 = v2403;

    // 0x14108350e: and eax, r8d
    rax = t226;

    // 0x141083511: add eax, eax
    rax = t227;

    // 0x141083513: lea r11d, [r12 + r8]
    r11 = t228;

    // 0x141083517: mov r10d, r11d
    r10 = t228;

    // 0x14108351a: sub r11d, eax
    r11 = t229;

    // 0x14108351d: mov r9, r8
    r9 = v9336;

    // 0x141083520: shr r9, 0x1e
    r9 = t230;

    // 0x141083524: mov rax, r12
    rax = v9057;

    // 0x14108352b: and r9d, eax
    r9 = t231;

    // 0x14108352e: or r13, r15
    r13 = v9024;

    // 0x14108353f: and r10d, edx
    r10 = t232;

    // 0x141083542: and r11d, edx
    r11 = t233;

    // 0x141083545: mov rsi, r8
    rsi = v9336;

    // 0x141083548: shr rsi, 0x1f
    rsi = t234;

    // 0x14108354c: mov r14, r12
    r14 = v9057;

    // 0x141083558: add r14d, esi
    r14 = t235;

    // 0x141083560: seta cl
    rcx = t236;

    // 0x141083568: seta al
    rax = t237;

    // 0x141083573: mov r15, qword ptr [rdi + 0x170]
    r15 = v6676;

    // 0x14108357a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7008;

    // 0x141083581: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7204;

    // 0x141083588: mov r13, qword ptr [rbp - 0x90]
    r13 = v7830;

    // 0x141083593: add r14d, ecx
    r14 = t238;

    // 0x141083596: mov edi, r14d
    rdi = t238;

    // 0x141083599: and edi, edx
    rdi = t239;

    // 0x14108359b: sub r14d, r9d
    r14 = t240;

    // 0x14108359e: sub r14d, eax
    r14 = t241;

    // 0x1410835a1: and edx, r14d
    rdx = t242;

    // 0x1410835a4: shl r14, 0x1f
    r14 = t243;

    // 0x1410835a8: or r11, r14
    r11 = t244;

    // 0x1410835ab: mov r10, r8
    r10 = v9336;

    // 0x1410835ae: shr r8, 0x3d
    r8 = t245;

    // 0x1410835b2: mov r14, r12
    r14 = v9057;

    // 0x1410835bc: shr r10, 0x3e
    r10 = t246;

    // 0x1410835c6: seta bl
    rbx = t247;

    // 0x1410835c9: add esi, ecx
    rsi = t248;

    // 0x1410835d1: sete sil
    rsi = t249;

    // 0x1410835d5: and cl, sil
    rcx = t250;

    // 0x1410835d8: or cl, bl
    rcx = t251;

    // 0x1410835dc: seta dl
    rdx = t252;

    // 0x1410835df: add r9d, eax
    r9 = t253;

    // 0x1410835e2: neg r9d
    r9 = t254;

    // 0x1410835ec: sete bl
    rbx = t255;

    // 0x1410835ef: and al, bl
    rax = t256;

    // 0x1410835f1: or al, dl
    rax = t257;

    // 0x1410835f3: add al, r8b
    rax = t257;

    // 0x1410835f6: add r14b, r10b
    r14 = t258;

    // 0x1410835f9: add r14b, cl
    r14 = t259;

    // 0x1410835fc: sub r14b, al
    r14 = t260;

    // 0x141083609: and rax, r11
    rax = t261;

    // 0x14108360c: movzx ecx, r14b
    rcx = t262;

    // 0x141083610: shl rcx, 0x3e
    rcx = t263;

    // 0x141083614: or rax, rcx
    rax = t264;

    // 0x141083617: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8208;

    // 0x14108361e: sub rcx, rax
    rcx = t265;

    // 0x141083621: mov r9, qword ptr [rbp - 0x20]
    r9 = v8942;

    // 0x141083629: add rcx, rax
    rcx = v9787;

    // 0x14108362c: mov rdx, rcx
    rdx = v9810;

    // 0x14108362f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7853;

    // 0x141083636: sub rax, rcx
    rax = t266;

    // 0x141083639: imul rax, qword ptr [rbp - 0x50]
    rax = v9822;

    // 0x14108363e: mov rsi, qword ptr [rbp - 8]
    rsi = v8544;

    // 0x141083642: sub rsi, rcx
    rsi = t267;

    // 0x141083645: add rcx, rax
    rcx = t268;

    // 0x141083648: sub rsi, rax
    rsi = t269;

    // 0x14108364b: mov r8, qword ptr [rbp - 0x80]
    r8 = v8875;

    // 0x141083653: add rsi, rcx
    rsi = v9844;

    // 0x141083656: mov r12, qword ptr [rbp - 0x30]
    r12 = v6315;

    // 0x14108365a: mov r10, qword ptr [rbp - 0x28]
    r10 = v9315;

    // 0x141083667: mov rax, qword ptr [rbp - 0x40]
    rax = v6965;

    // 0x14108366b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7766;

    // 0x141083672: sub rcx, rax
    rcx = v9902;

    // 0x141083679: add rcx, rax
    rcx = v9900;

    // 0x141083684: mov rax, qword ptr [rbp - 0x10]
    rax = v8976;

    // 0x141083698: mov rax, qword ptr [rbp - 0x48]
    rax = v9512;

    // 0x14108369c: sub r15, rax
    r15 = t270;

    // 0x1410836a3: add r15, rax
    r15 = v9959;

    // 0x1410836db: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7711;

    // 0x1410836e5: add rax, qword ptr [rbp - 0x18]
    rax = t271;

    // 0x1410836fb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8995;

    // 0x1410836ff: imul rax, rsi
    rax = v10053;

    // 0x14108370d: imul rsi, rcx
    rsi = v10061;

    // 0x141083723: sub rsi, rcx
    rsi = v10063;

    // 0x141083738: sub rsi, rdx
    rsi = v10081;

    // 0x14108373b: mov r9, rsi
    r9 = v10103;

    // 0x141083753: add rax, rcx
    rax = v10127;

    // 0x141083756: add rax, rdx
    rax = v10135;

    // 0x141083759: add rax, rsi
    rax = v10143;

    // 0x141083769: add rcx, r10
    rcx = t272;

    // 0x141083773: pop rbp
    rbp = v6890;

    // 0x1404071c3: mov rsp, r12
    rsp = v9874;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9866;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6004;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9916;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9935;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9818;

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

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9973;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v10203;

    // 0x1401b0df3: mov r8, rcx
    r8 = v10203;

    // 0x1401b0df6: imul r8, rax
    r8 = t273;

    // 0x1401b0dfa: mov r14, r8
    r14 = v10355;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t274;

    // 0x1401b0e01: mov rcx, r8
    rcx = v10355;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t275;

    // 0x1401b0e08: mov r15, r14
    r15 = v10361;

    // 0x1401b0e0b: shr r15, cl
    r15 = t276;

    // 0x1401b0e17: xor r15, r8
    r15 = t277;

    // 0x1401b0e1a: imul r15, rax
    r15 = t278;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t279;

    // 0x1401b0e21: shr r14, cl
    r14 = t280;

    // 0x1401b0e24: xor r14, r8
    r14 = t281;

    // 0x1401b0e27: imul r14, rax
    r14 = t282;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t283;

    // 0x1401b0e38: imul rcx, r14
    rcx = t284;

    // 0x1401b0e46: xor rax, rcx
    rax = t285;

    // 0x1401b0e51: sub r8, rcx
    r8 = v10454;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t286;

    // 0x1401b0e69: neg rcx
    rcx = t287;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t288;

    // 0x1401b0e89: xor r8, rcx
    r8 = t289;

    // 0x1401b0e96: imul rcx, r15
    rcx = t290;

    // 0x1401b0ea1: neg rcx
    rcx = t291;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t292;

    // 0x1401b0eba: imul rcx, r14
    rcx = t293;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t294;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v10562;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v10550;

    // 0x14027c200: mov rax, rcx
    rax = v10577;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t295;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t296;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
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
    *(uint8_t*)0x7fff001fee77 = t304;
    *(uint8_t*)0x7fff001fee76 = t305;
    *(uint8_t*)0x7fff001fee75 = t306;
    *(uint8_t*)0x7fff001fee74 = t307;
    *(uint8_t*)0x7fff001fee73 = t308;
    *(uint8_t*)0x7fff001fee72 = t309;
    *(uint8_t*)0x7fff001fee71 = t310;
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
    *(uint8_t*)0x7fff001fee97 = t311;
    *(uint8_t*)0x7fff001fee96 = t312;
    *(uint8_t*)0x7fff001fee95 = t313;
    *(uint8_t*)0x7fff001fee94 = t314;
    *(uint8_t*)0x7fff001fee93 = t315;
    *(uint8_t*)0x7fff001fee92 = t316;
    *(uint8_t*)0x7fff001fee91 = t317;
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
    *(uint8_t*)0x7fff001feecf = t318;
    *(uint8_t*)0x7fff001feece = t319;
    *(uint8_t*)0x7fff001feecd = t320;
    *(uint8_t*)0x7fff001feecc = t321;
    *(uint8_t*)0x7fff001feecb = t322;
    *(uint8_t*)0x7fff001feeca = t323;
    *(uint8_t*)0x7fff001feec9 = t324;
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
    *(uint8_t*)0x7fff001fee27 = t325;
    *(uint8_t*)0x7fff001fee26 = t326;
    *(uint8_t*)0x7fff001fee25 = t327;
    *(uint8_t*)0x7fff001fee24 = t328;
    *(uint8_t*)0x7fff001fee23 = t329;
    *(uint8_t*)0x7fff001fee22 = t330;
    *(uint8_t*)0x7fff001fee21 = t331;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t332;
    *(uint8_t*)0x7fff001fef2e = t333;
    *(uint8_t*)0x7fff001fef2d = t334;
    *(uint8_t*)0x7fff001fef2c = t335;
    *(uint8_t*)0x7fff001fef2b = t336;
    *(uint8_t*)0x7fff001fef2a = t337;
    *(uint8_t*)0x7fff001fef29 = t338;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t339;
    *(uint8_t*)0x7fff001fef3e = t340;
    *(uint8_t*)0x7fff001fef3d = t341;
    *(uint8_t*)0x7fff001fef3c = t342;
    *(uint8_t*)0x7fff001fef3b = t343;
    *(uint8_t*)0x7fff001fef3a = t344;
    *(uint8_t*)0x7fff001fef39 = t345;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t346;
    *(uint8_t*)0x7fff001fef46 = t347;
    *(uint8_t*)0x7fff001fef45 = t348;
    *(uint8_t*)0x7fff001fef44 = t349;
    *(uint8_t*)0x7fff001fef43 = t350;
    *(uint8_t*)0x7fff001fef42 = t351;
    *(uint8_t*)0x7fff001fef41 = t352;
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
    *(uint8_t*)0x7fff001fef67 = t353;
    *(uint8_t*)0x7fff001fef66 = t354;
    *(uint8_t*)0x7fff001fef65 = t355;
    *(uint8_t*)0x7fff001fef64 = t356;
    *(uint8_t*)0x7fff001fef63 = t357;
    *(uint8_t*)0x7fff001fef62 = t358;
    *(uint8_t*)0x7fff001fef61 = t359;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t360;
    *(uint8_t*)0x7fff001fef96 = t361;
    *(uint8_t*)0x7fff001fef95 = t362;
    *(uint8_t*)0x7fff001fef94 = t363;
    *(uint8_t*)0x7fff001fef93 = t364;
    *(uint8_t*)0x7fff001fef92 = t365;
    *(uint8_t*)0x7fff001fef91 = t366;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t367;
    *(uint8_t*)0x7fff001fef9e = t368;
    *(uint8_t*)0x7fff001fef9d = t369;
    *(uint8_t*)0x7fff001fef9c = t370;
    *(uint8_t*)0x7fff001fef9b = t371;
    *(uint8_t*)0x7fff001fef9a = t372;
    *(uint8_t*)0x7fff001fef99 = t373;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t374;
    *(uint8_t*)0x7fff001fefb6 = t375;
    *(uint8_t*)0x7fff001fefb5 = t376;
    *(uint8_t*)0x7fff001fefb4 = t377;
    *(uint8_t*)0x7fff001fefb3 = t378;
    *(uint8_t*)0x7fff001fefb2 = t379;
    *(uint8_t*)0x7fff001fefb1 = t380;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14044f6ec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b67b94: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b67ba5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141aef973: push rbp
    *(uint8_t*)0x7fff001fee37 = t353;
    *(uint8_t*)0x7fff001fee36 = t354;
    *(uint8_t*)0x7fff001fee35 = t355;
    *(uint8_t*)0x7fff001fee34 = t356;
    *(uint8_t*)0x7fff001fee33 = t357;
    *(uint8_t*)0x7fff001fee32 = t358;
    *(uint8_t*)0x7fff001fee31 = t359;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141aef982: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x6b;
    *(uint8_t*)0x7fff001fed76 = 0x97;
    *(uint8_t*)0x7fff001fed75 = 0xe7;
    *(uint8_t*)0x7fff001fed74 = 0x88;
    *(uint8_t*)0x7fff001fed73 = 0x74;
    *(uint8_t*)0x7fff001fed72 = 0xb6;
    *(uint8_t*)0x7fff001fed71 = 0xf2;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x141aef98e: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t381;
    *(uint8_t*)0x7fff001fee2e = t382;
    *(uint8_t*)0x7fff001fee2d = t383;
    *(uint8_t*)0x7fff001fee2c = t384;
    *(uint8_t*)0x7fff001fee2b = t385;
    *(uint8_t*)0x7fff001fee2a = t386;
    *(uint8_t*)0x7fff001fee29 = t387;
    *(uint64_t*)0x7fff001fee28 = v2805;

    // 0x141aef99a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x141aef9ec: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf212457417568335;

    // 0x141aef9f2: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2902;

    // 0x141aefa05: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf212457417568336;

    // 0x141aefa0b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2932;

    // 0x141aefa28: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t388;
    *(uint8_t*)0x7fff001fed56 = t389;
    *(uint8_t*)0x7fff001fed55 = t390;
    *(uint8_t*)0x7fff001fed54 = t391;
    *(uint8_t*)0x7fff001fed53 = t392;
    *(uint8_t*)0x7fff001fed52 = t393;
    *(uint8_t*)0x7fff001fed51 = t394;
    *(uint64_t*)0x7fff001fed50 = v2975;

    // 0x141aefa34: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t395;
    *(uint8_t*)0x7fff001fee16 = t396;
    *(uint8_t*)0x7fff001fee15 = t397;
    *(uint8_t*)0x7fff001fee14 = t398;
    *(uint8_t*)0x7fff001fee13 = t399;
    *(uint8_t*)0x7fff001fee12 = t400;
    *(uint8_t*)0x7fff001fee11 = t401;
    *(uint64_t*)0x7fff001fee10 = v2988;

    // 0x141aefa40: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v3001;

    // 0x141aefa4f: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3014;

    // 0x141aefa5e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t402;
    *(uint8_t*)0x7fff001fedbe = t403;
    *(uint8_t*)0x7fff001fedbd = t404;
    *(uint8_t*)0x7fff001fedbc = t405;
    *(uint8_t*)0x7fff001fedbb = t406;
    *(uint8_t*)0x7fff001fedba = t407;
    *(uint8_t*)0x7fff001fedb9 = t408;
    *(uint64_t*)0x7fff001fedb8 = v3027;

    // 0x141aefa6a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t409;
    *(uint8_t*)0x7fff001fed46 = t410;
    *(uint8_t*)0x7fff001fed45 = t411;
    *(uint8_t*)0x7fff001fed44 = t412;
    *(uint8_t*)0x7fff001fed43 = t413;
    *(uint8_t*)0x7fff001fed42 = t414;
    *(uint8_t*)0x7fff001fed41 = t415;
    *(uint64_t*)0x7fff001fed40 = v3040;

    // 0x141aefa79: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t416;
    *(uint8_t*)0x7fff001fed96 = t417;
    *(uint8_t*)0x7fff001fed95 = t418;
    *(uint8_t*)0x7fff001fed94 = t419;
    *(uint8_t*)0x7fff001fed93 = t420;
    *(uint8_t*)0x7fff001fed92 = t421;
    *(uint8_t*)0x7fff001fed91 = t422;
    *(uint64_t*)0x7fff001fed90 = v3053;

    // 0x141aefa88: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t423;
    *(uint8_t*)0x7fff001fee1e = t424;
    *(uint8_t*)0x7fff001fee1d = t425;
    *(uint8_t*)0x7fff001fee1c = t426;
    *(uint8_t*)0x7fff001fee1b = t427;
    *(uint8_t*)0x7fff001fee1a = t428;
    *(uint8_t*)0x7fff001fee19 = t429;
    *(uint64_t*)0x7fff001fee18 = v3066;

    // 0x141aefa94: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t430;
    *(uint8_t*)0x7fff001fed3e = t431;
    *(uint8_t*)0x7fff001fed3d = t432;
    *(uint8_t*)0x7fff001fed3c = t433;
    *(uint8_t*)0x7fff001fed3b = t434;
    *(uint8_t*)0x7fff001fed3a = t435;
    *(uint8_t*)0x7fff001fed39 = t436;
    *(uint64_t*)0x7fff001fed38 = v3079;

    // 0x141aefb1d: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3092;

    // 0x141aefb5d: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2835;

    // 0x141aefb8a: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x141aefbaf: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aefbbd: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3435;

    // 0x141aefbc5: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3453;

    // 0x141aefc05: cmp r13, r11
    *(bytes<0>*)<sym> = 0x8353eda524c73546;

    // 0x141aefc53: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3620;

    // 0x141aefc95: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x141aefcc6: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3535;

    // 0x141aefcf7: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3808;

    // 0x141aefd3e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3889;

    // 0x141aefdc8: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v4055;

    // 0x141aefdfe: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4098;

    // 0x141aefe0a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4118;

    // 0x141aefe2b: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4162;

    // 0x141aefe7c: cmp r12, rcx
    *(bytes<0>*)<sym> = t437;

    // 0x141aefe90: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4271;

    // 0x141aefec3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t438;
    *(uint8_t*)0x7fff001fed66 = t439;
    *(uint8_t*)0x7fff001fed65 = t440;
    *(uint8_t*)0x7fff001fed64 = t441;
    *(uint8_t*)0x7fff001fed63 = t442;
    *(uint8_t*)0x7fff001fed62 = t443;
    *(uint8_t*)0x7fff001fed61 = t444;
    *(uint64_t*)0x7fff001fed60 = v4342;

    // 0x141aefed4: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4179;

    // 0x141aefff7: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4691;

    // 0x141af0055: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v4822;

    // 0x141af0099: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4927;

    // 0x141af00a4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4944;

    // 0x141af0152: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5152;

    // 0x141af0171: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t445;
    *(uint8_t*)0x7fff001fee2e = t446;
    *(uint8_t*)0x7fff001fee2d = t447;
    *(uint8_t*)0x7fff001fee2c = t448;
    *(uint8_t*)0x7fff001fee2b = t449;
    *(uint8_t*)0x7fff001fee2a = t450;
    *(uint8_t*)0x7fff001fee29 = t451;
    *(uint64_t*)0x7fff001fee28 = v5189;

    // 0x141af017d: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v5210;

    // 0x141af019f: cmp r10, r11
    *(bytes<0>*)<sym> = v4994;

    // 0x141af01b2: mov qword ptr [rsi + r10], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x1b;
    *(uint8_t*)0x7fff001fed31 = 0xd;
    *(uint64_t*)0x7fff001fed30 = v5277;

    // 0x141af01b6: cmp rdx, r11
    *(bytes<0>*)<sym> = v5051;

    // 0x141af01c9: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af01ee: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af0260: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t452;
    *(uint8_t*)0x7fff001fee2e = t453;
    *(uint8_t*)0x7fff001fee2d = t454;
    *(uint8_t*)0x7fff001fee2c = t455;
    *(uint8_t*)0x7fff001fee2b = t456;
    *(uint8_t*)0x7fff001fee2a = t457;
    *(uint8_t*)0x7fff001fee29 = t458;
    *(uint64_t*)0x7fff001fee28 = v5508;

    // 0x141af029e: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t459;
    *(uint8_t*)0x7fff001fedd6 = t460;
    *(uint8_t*)0x7fff001fedd5 = t461;
    *(uint8_t*)0x7fff001fedd4 = t462;
    *(uint8_t*)0x7fff001fedd3 = t463;
    *(uint8_t*)0x7fff001fedd2 = t464;
    *(uint8_t*)0x7fff001fedd1 = t465;
    *(uint64_t*)0x7fff001fedd0 = v5565;

    // 0x141af02b4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t466;
    *(uint8_t*)0x7fff001fed6e = t467;
    *(uint8_t*)0x7fff001fed6d = t468;
    *(uint8_t*)0x7fff001fed6c = t469;
    *(uint8_t*)0x7fff001fed6b = t470;
    *(uint8_t*)0x7fff001fed6a = t471;
    *(uint8_t*)0x7fff001fed69 = t472;
    *(uint64_t*)0x7fff001fed68 = v5590;

    // 0x141af031a: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5725;

    // 0x141af0332: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5758;

    // 0x141af034d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5793;

    // 0x141af0354: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5808;

    // 0x141af036d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5839;

    // 0x141af0387: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v5875;

    // 0x141af038b: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
    *(uint64_t*)0x7fff001fee48 = v5865;

    // 0x141af03fb: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t480;
    *(uint8_t*)0x7fff001fee76 = t481;
    *(uint8_t*)0x7fff001fee75 = t482;
    *(uint8_t*)0x7fff001fee74 = t483;
    *(uint8_t*)0x7fff001fee73 = t484;
    *(uint8_t*)0x7fff001fee72 = t485;
    *(uint8_t*)0x7fff001fee71 = t486;
    *(uint64_t*)0x7fff001fee70 = v6004;

    // 0x141af04fe: mov qword ptr [r12 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t487;
    *(uint8_t*)0x7fff001fef3e = t488;
    *(uint8_t*)0x7fff001fef3d = t489;
    *(uint8_t*)0x7fff001fef3c = t490;
    *(uint8_t*)0x7fff001fef3b = t491;
    *(uint8_t*)0x7fff001fef3a = t492;
    *(uint8_t*)0x7fff001fef39 = t493;
    *(uint64_t*)0x7fff001fef38 = v6307;

    // 0x141af061d: mov qword ptr [r12 + 0x100], rcx
    *(uint64_t*)0x7fff001fef40 = v6617;

    // 0x141af063f: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t494;
    *(uint8_t*)0x7fff001fefb6 = t495;
    *(uint8_t*)0x7fff001fefb5 = t496;
    *(uint8_t*)0x7fff001fefb4 = t497;
    *(uint8_t*)0x7fff001fefb3 = t498;
    *(uint8_t*)0x7fff001fefb2 = t499;
    *(uint8_t*)0x7fff001fefb1 = t500;
    *(uint64_t*)0x7fff001fefb0 = v6676;

    // 0x141af069f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6769;

    // 0x141082d80: push rbp
    *(uint8_t*)0x7fff001fee37 = t501;
    *(uint8_t*)0x7fff001fee36 = t502;
    *(uint8_t*)0x7fff001fee35 = t503;
    *(uint8_t*)0x7fff001fee34 = t504;
    *(uint8_t*)0x7fff001fee33 = t505;
    *(uint8_t*)0x7fff001fee32 = t506;
    *(uint8_t*)0x7fff001fee31 = t507;
    *(uint64_t*)0x7fff001fee30 = v6890;

    // 0x141082da5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5d7f68899696ac5d;

    // 0x141082db8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5d7f68899696ac5e;

    // 0x141082dbf: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6952;

    // 0x141082df9: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v7008;

    // 0x141082e0c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcd6e15990b02687e;

    // 0x141082e16: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7044;

    // 0x141082e2a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x92;
    *(uint8_t*)0x7fff001fedfe = 0xae;
    *(uint8_t*)0x7fff001fedfd = 0xbf;
    *(uint8_t*)0x7fff001fedfc = 0xca;
    *(uint8_t*)0x7fff001fedfb = 0x67;
    *(uint8_t*)0x7fff001fedfa = 0x56;
    *(uint8_t*)0x7fff001fedf9 = 0x30;
    *(uint64_t*)0x7fff001fedf8 = v6919;

    // 0x141082e49: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6965;

    // 0x141082e7d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7171;

    // 0x141082e8e: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7204;

    // 0x141082ea2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7221;

    // 0x141082eef: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v6315;

    // 0x141082ef6: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082f00: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082f24: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082f36: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082f78: cmp qword ptr [rbp - 8], r11
    *(bytes<0>*)<sym> = v7171;

    // 0x141082f83: cmp r11, rdx
    *(bytes<0>*)<sym> = v7241;

    // 0x141082fa3: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082faf: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082fc7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v7711;

    // 0x141082ff0: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x37;
    *(uint8_t*)0x7fff001fed96 = 0x4b;
    *(uint8_t*)0x7fff001fed95 = 0x16;
    *(uint8_t*)0x7fff001fed94 = 0xa2;
    *(uint8_t*)0x7fff001fed93 = 0xce;
    *(uint8_t*)0x7fff001fed92 = 0xab;
    *(uint8_t*)0x7fff001fed91 = 0x3f;
    *(uint64_t*)0x7fff001fed90 = v7766;

    // 0x14108302a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x1b;
    *(uint8_t*)0x7fff001feda1 = 0xd;
    *(uint64_t*)0x7fff001feda0 = v7830;

    // 0x1410830e5: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t508;
    *(uint8_t*)0x7fff001fed9e = t509;
    *(uint8_t*)0x7fff001fed9d = t510;
    *(uint8_t*)0x7fff001fed9c = t511;
    *(uint8_t*)0x7fff001fed9b = t512;
    *(uint8_t*)0x7fff001fed9a = t513;
    *(uint8_t*)0x7fff001fed99 = t514;
    *(uint64_t*)0x7fff001fed98 = v7853;

    // 0x14108315f: cmp r9, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x14108316d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x96;
    *(uint8_t*)0x7fff001fedae = 0xd3;
    *(uint8_t*)0x7fff001fedad = 0xb6;
    *(uint8_t*)0x7fff001fedac = 0x52;
    *(uint8_t*)0x7fff001fedab = 0x34;
    *(uint8_t*)0x7fff001fedaa = 0x4;
    *(uint8_t*)0x7fff001feda9 = 0x52;
    *(uint64_t*)0x7fff001feda8 = v8208;

    // 0x1410831aa: and esi, edi
    *(bytes<0>*)<sym> = t516;

    // 0x1410831f3: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x1a;
    *(uint8_t*)0x7fff001fedce = 0x3e;
    *(uint8_t*)0x7fff001fedcd = 0xce;
    *(uint8_t*)0x7fff001fedcc = 0x67;
    *(uint8_t*)0x7fff001fedcb = 0x5;
    *(uint8_t*)0x7fff001fedca = 0x9f;
    *(uint8_t*)0x7fff001fedc9 = 0x75;
    *(uint64_t*)0x7fff001fedc8 = v8231;

    // 0x141083265: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t517;
    *(uint8_t*)0x7fff001fee1e = t518;
    *(uint8_t*)0x7fff001fee1d = t519;
    *(uint8_t*)0x7fff001fee1c = t520;
    *(uint8_t*)0x7fff001fee1b = t521;
    *(uint8_t*)0x7fff001fee1a = t522;
    *(uint8_t*)0x7fff001fee19 = t523;
    *(uint64_t*)0x7fff001fee18 = v8490;

    // 0x141083300: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t524;
    *(uint8_t*)0x7fff001fee2e = t525;
    *(uint8_t*)0x7fff001fee2d = t526;
    *(uint8_t*)0x7fff001fee2c = t527;
    *(uint8_t*)0x7fff001fee2b = t528;
    *(uint8_t*)0x7fff001fee2a = t529;
    *(uint8_t*)0x7fff001fee29 = t530;
    *(uint64_t*)0x7fff001fee28 = v8544;

    // 0x1410833a5: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8843;

    // 0x1410833af: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8875;

    // 0x1410833b6: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8858;

    // 0x1410833d2: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8942;

    // 0x1410833fa: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t531;
    *(uint8_t*)0x7fff001fee26 = t532;
    *(uint8_t*)0x7fff001fee25 = t533;
    *(uint8_t*)0x7fff001fee24 = t534;
    *(uint8_t*)0x7fff001fee23 = t535;
    *(uint8_t*)0x7fff001fee22 = t536;
    *(uint8_t*)0x7fff001fee21 = t537;
    *(uint64_t*)0x7fff001fee20 = v8976;

    // 0x141083422: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8995;

    // 0x141083426: test r9, r9
    *(bytes<0>*)<sym> = v8845;

    // 0x141083480: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9097;

    // 0x1410834fc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t538;
    *(uint8_t*)0x7fff001fee0e = t539;
    *(uint8_t*)0x7fff001fee0d = t540;
    *(uint8_t*)0x7fff001fee0c = t541;
    *(uint8_t*)0x7fff001fee0b = t542;
    *(uint8_t*)0x7fff001fee0a = t543;
    *(uint8_t*)0x7fff001fee09 = t544;
    *(uint64_t*)0x7fff001fee08 = v9315;

    // 0x14108350e: and eax, r8d
    *(bytes<0>*)<sym> = t545;

    // 0x141083511: add eax, eax
    *(bytes<0>*)<sym> = t546;

    // 0x141083513: lea r11d, [r12 + r8]
    *(bytes<0>*)<sym> = t547;

    // 0x14108351a: sub r11d, eax
    *(bytes<0>*)<sym> = t548;

    // 0x14108352b: and r9d, eax
    *(bytes<0>*)<sym> = t549;

    // 0x141083531: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9397;

    // 0x14108353f: and r10d, edx
    *(bytes<0>*)<sym> = t550;

    // 0x141083542: and r11d, edx
    *(bytes<0>*)<sym> = t551;

    // 0x141083558: add r14d, esi
    *(bytes<0>*)<sym> = t552;

    // 0x14108355d: cmp eax, r10d
    *(bytes<0>*)<sym> = t553;

    // 0x141083565: cmp r11d, r10d
    *(bytes<0>*)<sym> = t554;

    // 0x14108356f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v9512;

    // 0x14108358f: mov qword ptr [r10 + rdi], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v9531;

    // 0x141083593: add r14d, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x141083599: and edi, edx
    *(bytes<0>*)<sym> = t556;

    // 0x14108359b: sub r14d, r9d
    *(bytes<0>*)<sym> = t557;

    // 0x14108359e: sub r14d, eax
    *(bytes<0>*)<sym> = t558;

    // 0x1410835a1: and edx, r14d
    *(bytes<0>*)<sym> = t559;

    // 0x1410835c4: cmp ebx, edi
    *(bytes<0>*)<sym> = t560;

    // 0x1410835c9: add esi, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x1410835cb: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t562;

    // 0x1410835da: cmp edx, edi
    *(bytes<0>*)<sym> = t563;

    // 0x1410835df: add r9d, eax
    *(bytes<0>*)<sym> = t564;

    // 0x1410835e2: neg r9d
    *(bytes<0>*)<sym> = t565;

    // 0x1410835e5: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t566;

    // 0x14108360c: movzx ecx, r14b
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x14108365e: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t569;
    *(uint8_t*)0x7fff001fee46 = t570;
    *(uint8_t*)0x7fff001fee45 = t571;
    *(uint8_t*)0x7fff001fee44 = t572;
    *(uint8_t*)0x7fff001fee43 = t573;
    *(uint8_t*)0x7fff001fee42 = t574;
    *(uint8_t*)0x7fff001fee41 = t575;
    *(uint64_t*)0x7fff001fee40 = v9876;

    // 0x141083662: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t576;
    *(uint8_t*)0x7fff001fee4e = t577;
    *(uint8_t*)0x7fff001fee4d = t578;
    *(uint8_t*)0x7fff001fee4c = t579;
    *(uint8_t*)0x7fff001fee4b = t580;
    *(uint8_t*)0x7fff001fee4a = t581;
    *(uint8_t*)0x7fff001fee49 = t582;
    *(uint64_t*)0x7fff001fee48 = v9866;

    // 0x14108367c: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v9916;

    // 0x141083688: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t583;
    *(uint8_t*)0x7fff001fef3e = t584;
    *(uint8_t*)0x7fff001fef3d = t585;
    *(uint8_t*)0x7fff001fef3c = t586;
    *(uint8_t*)0x7fff001fef3b = t587;
    *(uint8_t*)0x7fff001fef3a = t588;
    *(uint8_t*)0x7fff001fef39 = t589;
    *(uint64_t*)0x7fff001fef38 = v9935;

    // 0x141083690: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t590;
    *(uint8_t*)0x7fff001fef46 = t591;
    *(uint8_t*)0x7fff001fef45 = t592;
    *(uint8_t*)0x7fff001fef44 = t593;
    *(uint8_t*)0x7fff001fef43 = t594;
    *(uint8_t*)0x7fff001fef42 = t595;
    *(uint8_t*)0x7fff001fef41 = t596;
    *(uint64_t*)0x7fff001fef40 = v9818;

    // 0x1410836a6: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v9973;

    // 0x1410836c9: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10003;

    // 0x1410836e9: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t597;
    *(uint8_t*)0x7fff001fefe6 = t598;
    *(uint8_t*)0x7fff001fefe5 = t599;
    *(uint8_t*)0x7fff001fefe4 = t600;
    *(uint8_t*)0x7fff001fefe3 = t601;
    *(uint8_t*)0x7fff001fefe2 = t602;
    *(uint8_t*)0x7fff001fefe1 = t603;
    *(uint64_t*)0x7fff001fefe0 = v10034;

    // 0x1404071c6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x71;
    *(uint64_t*)0x7fff001fee38 = 0x1404071cb;

    // 0x1404071d3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x71;
    *(uint64_t*)0x7fff001feff8 = 0x1404071d7;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t604;
    *(uint8_t*)0x7fff001feff6 = t605;
    *(uint8_t*)0x7fff001feff5 = t606;
    *(uint8_t*)0x7fff001feff4 = t607;
    *(uint8_t*)0x7fff001feff3 = t608;
    *(uint8_t*)0x7fff001feff2 = t609;
    *(uint8_t*)0x7fff001feff1 = t610;
    *(uint64_t*)0x7fff001feff0 = v10239;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t611;
    *(uint8_t*)0x7fff001fefee = t612;
    *(uint8_t*)0x7fff001fefed = t613;
    *(uint8_t*)0x7fff001fefec = t614;
    *(uint8_t*)0x7fff001fefeb = t615;
    *(uint8_t*)0x7fff001fefea = t616;
    *(uint8_t*)0x7fff001fefe9 = t617;
    *(uint64_t*)0x7fff001fefe8 = v10215;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t618;
    *(uint8_t*)0x7fff001fefe6 = t619;
    *(uint8_t*)0x7fff001fefe5 = t620;
    *(uint8_t*)0x7fff001fefe4 = t621;
    *(uint8_t*)0x7fff001fefe3 = t622;
    *(uint8_t*)0x7fff001fefe2 = t623;
    *(uint8_t*)0x7fff001fefe1 = t624;
    *(uint64_t*)0x7fff001fefe0 = v10223;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t625;
    *(uint8_t*)0x7fff001fefde = t626;
    *(uint8_t*)0x7fff001fefdd = t627;
    *(uint8_t*)0x7fff001fefdc = t628;
    *(uint8_t*)0x7fff001fefdb = t629;
    *(uint8_t*)0x7fff001fefda = t630;
    *(uint8_t*)0x7fff001fefd9 = t631;
    *(uint64_t*)0x7fff001fefd8 = v10255;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t632;
    *(uint8_t*)0x7fff001fefd6 = t633;
    *(uint8_t*)0x7fff001fefd5 = t634;
    *(uint8_t*)0x7fff001fefd4 = t635;
    *(uint8_t*)0x7fff001fefd3 = t636;
    *(uint8_t*)0x7fff001fefd2 = t637;
    *(uint8_t*)0x7fff001fefd1 = t638;
    *(uint64_t*)0x7fff001fefd0 = v10253;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v10259;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x7d39559b8cfdb1f2 = 0x0;
    *(uint8_t*)0x7d39559b8cfdb1f1 = 0x0;
    *(uint8_t*)0x7d39559b8cfdb1f0 = 0x0;
    *(uint8_t*)0x7d39559b8cfdb1ef = 0x0;
    *(uint8_t*)0x7d39559b8cfdb1ee = 0x0;
    *(uint8_t*)0x7d39559b8cfdb1ed = 0x0;
    *(uint8_t*)0x7d39559b8cfdb1ec = 0x0;
    *(uint64_t*)0x7d39559b8cfdb1eb = v10461;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbdd442e6e3362262 = t639;
    *(uint8_t*)0xbdd442e6e3362261 = t640;
    *(uint8_t*)0xbdd442e6e3362260 = t641;
    *(uint8_t*)0xbdd442e6e336225f = t642;
    *(uint8_t*)0xbdd442e6e336225e = t643;
    *(uint8_t*)0xbdd442e6e336225d = t644;
    *(uint8_t*)0xbdd442e6e336225c = t645;
    *(uint64_t*)0xbdd442e6e336225b = t646;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t647;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t648;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t649;
    *(uint8_t*)0x7fff001fefa6 = t650;
    *(uint8_t*)0x7fff001fefa5 = t651;
    *(uint8_t*)0x7fff001fefa4 = t652;
    *(uint8_t*)0x7fff001fefa3 = t653;
    *(uint8_t*)0x7fff001fefa2 = t654;
    *(uint8_t*)0x7fff001fefa1 = t655;
    *(uint64_t*)0x7fff001fefa0 = v10550;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v10602;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t656;
    *(uint8_t*)0x7fff001fef8e = t657;
    *(uint8_t*)0x7fff001fef8d = t658;
    *(uint8_t*)0x7fff001fef8c = t659;
    *(uint8_t*)0x7fff001fef8b = t660;
    *(uint8_t*)0x7fff001fef8a = t661;
    *(uint8_t*)0x7fff001fef89 = t662;
    *(uint64_t*)0x7fff001fef88 = v10569;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10604;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t663;
    *(uint8_t*)0x7fff001fef7e = t664;
    *(uint8_t*)0x7fff001fef7d = t665;
    *(uint8_t*)0x7fff001fef7c = t666;
    *(uint8_t*)0x7fff001fef7b = t667;
    *(uint8_t*)0x7fff001fef7a = t668;
    *(uint8_t*)0x7fff001fef79 = t669;
    *(uint64_t*)0x7fff001fef78 = v10577;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t670;
    *(uint8_t*)0x7fff001fef76 = t671;
    *(uint8_t*)0x7fff001fef75 = t672;
    *(uint8_t*)0x7fff001fef74 = t673;
    *(uint8_t*)0x7fff001fef73 = t674;
    *(uint8_t*)0x7fff001fef72 = t675;
    *(uint8_t*)0x7fff001fef71 = t676;
    *(uint64_t*)0x7fff001fef70 = v10598;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10552;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
