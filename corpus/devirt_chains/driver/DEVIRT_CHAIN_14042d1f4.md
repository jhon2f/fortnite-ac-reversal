# Devirtualized pseudocode — chain driver_14042d1f4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042d1f4` |
| seed | `0x77135094b541aaa6` |
| insns_emulated | `3738` |
| expected_insns | `1074` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1454` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1003 |
| raw mem_writes | 6424 |
| stmts after lifting | 2307 |
| constant-only writes before fold | 1195 |
| constant-only writes after fold  | 1195 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 559 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xb0
   rdx = 0x1f0003
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1456
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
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
   t59 = zext<?>(v4403)
   t60 = (v4396 ^ v4374)
   t61 = (v4422 * v4365)
   t62 = (v4429 ^ v4137)
   t63 = (v4433 - v4440)
   t64 = (v4456 + v4448)
   t65 = (v4470 ^ v4466)
   t66 = (v4472 * v4466)
   t67 = (v4483 >> 0x3c)
   t68 = (v4492 >> 0x20)
   t69 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t70 = (v4458 * v4404)
   t71 = (v4508 + v4440)
   t72 = (v4501 ^ v4479)
   t73 = (v4520 * v4466)
   t74 = (v4533 ^ v4531)
   t75 = (v4535 * v4531)
   t76 = (v4546 >> 0x3c)
   t77 = (v4555 >> 0x20)
   t78 = (v4557 >> (zext<64>(extract<7:0>(v4548)) & 0x3f))
   t79 = (v4564 ^ v4542)
   t80 = (v4571 * v4531)
   t81 = (v4578 ^ v4527)
   t82 = (v4591 ^ v4589)
   t83 = (v4595 * v4589)
   t84 = (v4606 >> 0x3c)
   t85 = (v4615 >> 0x20)
   t86 = (v4617 >> (zext<64>(extract<7:0>(v4608)) & 0x3f))
   t87 = (v4631 ^ v4582)
   t88 = (v4624 ^ v4602)
   t89 = (v4640 * v4589)
   t90 = (v4647 ^ v4527)
   t91 = (v4658 ^ v4651)
   t92 = (v4680 - v4512)
   t93 = (v4660 | v4633)
   t94 = concat(0x0, ((v4712 == 1) ? 0x1 : 0x0))
   t95 = concat(0x0, (((v4712 == 1) ? 0x1 : 0x0) & 0x1))
   t96 = (v4725 ^ v4723)
   t97 = (v4727 * v4723)
   t98 = (v4738 >> 0x3c)
   t99 = (v4747 >> 0x20)
  t100 = (v4749 >> (zext<64>(extract<7:0>(v4740)) & 0x3f))
  t101 = (v4756 ^ v4734)
  t102 = (v4763 * v4723)
  t103 = (v4770 ^ v4527)
  t104 = concat(0x0, ((v4789 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v4796)
  t106 = zext<?>(v4799)
  t107 = (v4820 ^ v4818)
  t108 = (v4822 * v4818)
  t109 = (v4833 >> 0x3c)
  t110 = (v4842 >> 0x20)
  t111 = (v4844 >> (zext<64>(extract<7:0>(v4835)) & 0x3f))
  t112 = (v4851 ^ v4829)
  t113 = (v4858 * v4818)
  t114 = (v4865 ^ v4527)
  t115 = (v4869 - v4512)
  t116 = (v4876 - v4703)
  t117 = (v4892 + v4884)
  t118 = (v4894 * v4800)
  t119 = (v4703 + v5089)
  t120 = (v5102 + v4512)
  t121 = (v5112 - v5104)
  t122 = (v5302 - v4512)
  t123 = (v5309 - v4703)
  t124 = (v5317 - v5089)
  t125 = (v5341 + v5333)
  t126 = (v5104 + v2792)
  t127 = (v5367 + v5359)
  t128 = (v5440 - v5442)
  t129 = (v5976 - v5994)
  t130 = (v6040 - v6019)
  t131 = (v6059 - v5994)
  t132 = (v6061 + v6052)
  t133 = (v6077 * v4404)
  t134 = (v6069 - v6079)
  t135 = (v6083 - v6027)
  t136 = (v6112 + v6104)
  t137 = (v6042 - v6091)
  t138 = (v6137 - v6122)
  t139 = (v6153 * v4800)
  t140 = (v6669 + v6671)
  t141 = (v6673 + v6675)
  t142 = (v6677 + v6685)
  t143 = (v6695 - v6687)
  t144 = (v6705 + v6675)
  t145 = (v6707 + v6669)
  t146 = (v6697 - v6723)
  t147 = (v6715 + v6723)
  t148 = (v6733 + v6685)
  t149 = (v6796 * v6814)
  t150 = (v6822 - v6829)
  t151 = (v6831 - v6816)
  t152 = (v6847 + v6839)
  t153 = (v6857 + v3167)
  t154 = (v6867 + v6829)
  t155 = (v6894 - v6816)
  t156 = (v6896 - v6890)
  t157 = (v6859 - v6816)
  t158 = (v6912 - v6890)
  t159 = (v6816 + v6869)
  t160 = (v6928 + v6890)
  t161 = (v6904 * v4800)
  t162 = (v6920 - v6944)
  t163 = (v6936 + v6944)
  t164 = zext<?>(v6990)
  t165 = zext<?>(v7009)
  t166 = zext<?>(v7019)
  t167 = zext<?>(v7028)
  t168 = zext<?>(v7033)
  t169 = zext<?>(v7041)
  t170 = zext<?>(v7049)
  t171 = (v7057 >> 0x18)
  t172 = zext<?>(v7066)
  t173 = zext<?>(v7069)
  t174 = concat(0x0, (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v7115)
  t176 = zext<?>(v7124)
  t177 = concat(0x0, (((~(v7150) & ~(v7154)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v7160)
  t179 = zext<?>(v7170)
  t180 = zext<?>(v7181)
  t181 = zext<?>(v7190)
  t182 = (v7191 << 0x18)
  t183 = (v7050 | v7201)
  t184 = zext<?>(v7215)
  t185 = zext<?>(v7223)
  t186 = (v6986 >> 0x30)
  t187 = concat(0x0, (((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v7257)
  t189 = zext<?>(v7266)
  t190 = concat(0x0, ((v7289 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7293)
  t192 = zext<?>(v7301)
  t193 = zext<?>(v7309)
  t194 = zext<?>(v7312)
  t195 = zext<?>(v7322)
  t196 = zext<?>(v7331)
  t197 = concat(0x0, ((v7354 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v7358)
  t199 = concat(0x0, (((~(v7375) & ~(v7379)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v7389)
  t201 = zext<?>(v7398)
  t202 = zext<?>(v7407)
  t203 = zext<?>(v7415)
  t204 = zext<?>(v7424)
  t205 = zext<?>(v7441)
  t206 = (v7208 & v7450)
  t207 = (v7442 << 0x30)
  t208 = (v7452 | v7459)
  t209 = (v7473 - v7466)
  t210 = (v7483 * v6796)
  t211 = (v7487 + v7466)
  t212 = (v7493 - v7500)
  t213 = (v7510 + v7502)
  t214 = (v7487 + v7520)
  t215 = (v7485 - v7524)
  t216 = (v7532 * v7606)
  t217 = (v7500 + v7520)
  t218 = (v7612 + v7608)
  t219 = (v7689 - v7500)
  t220 = (v7727 - v7520)
  t221 = (v7735 - v7608)
  t222 = (v7778 | v7606)
  t223 = (v7780 | v7789)
  t224 = (v7802 * v7791)
  t225 = (v7814 - v7810)
  t226 = (v7834 + v7800)
  t227 = (v7879 * v7872)
  t228 = (v7881 + v6869)
  t229 = (v7904 - v7466)
  t230 = (v7906 * v7872)
  t231 = (v7914 + v7466)
  t232 = (v7948 - v7946)
  t233 = (v7958 * v7950)
  t234 = (v7946 + v7960)
  t235 = (v7939 - v7964)
  t236 = (v7982 + v7972)
  t237 = (v7960 + v7992)
  t238 = (v7950 - v7996)
  t239 = (v8004 * v7787)
  t240 = -(v7980)
  t241 = (v8018 - v7992)
  t242 = (v8026 - v8012)
  t243 = (v7992 + v7980)
  t244 = (v8046 + v8012)
  t245 = (v8161 * v4404)
  t246 = (v8151 - v8169)
  t247 = (v8181 + v8173)
  t248 = (v8173 - v8191)
  t249 = (v8203 + v8195)
  t250 = (v8205 * v7787)
  t251 = (v8195 - v8213)
  t252 = (v8225 + v8217)
  t253 = (v8247 + v8239)
  t254 = (v8269 + v8169)
  t255 = (v8277 + v8191)
  t256 = (v8285 + v8213)
  t257 = (v8317 + v8309)
  t258 = (v8319 + v5381)
  t259 = extract<63:56>(v2048)
  t260 = extract<55:48>(v2048)
  t261 = extract<47:40>(v2048)
  t262 = extract<39:32>(v2048)
  t263 = extract<31:24>(v2048)
  t264 = extract<23:16>(v2048)
  t265 = extract<15:8>(v2048)
  t266 = extract<63:56>(v2050)
  t267 = extract<55:48>(v2050)
  t268 = extract<47:40>(v2050)
  t269 = extract<39:32>(v2050)
  t270 = extract<31:24>(v2050)
  t271 = extract<23:16>(v2050)
  t272 = extract<15:8>(v2050)
  t273 = extract<63:56>(v2054)
  t274 = extract<55:48>(v2054)
  t275 = extract<47:40>(v2054)
  t276 = extract<39:32>(v2054)
  t277 = extract<31:24>(v2054)
  t278 = extract<23:16>(v2054)
  t279 = extract<15:8>(v2054)
  t280 = extract<63:56>(v2058)
  t281 = extract<55:48>(v2058)
  t282 = extract<47:40>(v2058)
  t283 = extract<39:32>(v2058)
  t284 = extract<31:24>(v2058)
  t285 = extract<23:16>(v2058)
  t286 = extract<15:8>(v2058)
  t287 = extract<63:56>(v2056)
  t288 = extract<55:48>(v2056)
  t289 = extract<47:40>(v2056)
  t290 = extract<39:32>(v2056)
  t291 = extract<31:24>(v2056)
  t292 = extract<23:16>(v2056)
  t293 = extract<15:8>(v2056)
  t294 = extract<63:56>(v2051)
  t295 = extract<55:48>(v2051)
  t296 = extract<47:40>(v2051)
  t297 = extract<39:32>(v2051)
  t298 = extract<31:24>(v2051)
  t299 = extract<23:16>(v2051)
  t300 = extract<15:8>(v2051)
  t301 = extract<63:56>(v2053)
  t302 = extract<55:48>(v2053)
  t303 = extract<47:40>(v2053)
  t304 = extract<39:32>(v2053)
  t305 = extract<31:24>(v2053)
  t306 = extract<23:16>(v2053)
  t307 = extract<15:8>(v2053)
  t308 = extract<63:56>(v2055)
  t309 = extract<55:48>(v2055)
  t310 = extract<47:40>(v2055)
  t311 = extract<39:32>(v2055)
  t312 = extract<31:24>(v2055)
  t313 = extract<23:16>(v2055)
  t314 = extract<15:8>(v2055)
  t315 = extract<63:56>(v2057)
  t316 = extract<55:48>(v2057)
  t317 = extract<47:40>(v2057)
  t318 = extract<39:32>(v2057)
  t319 = extract<31:24>(v2057)
  t320 = extract<23:16>(v2057)
  t321 = extract<15:8>(v2057)
  t322 = extract<63:56>(v2403)
  t323 = extract<55:48>(v2403)
  t324 = extract<47:40>(v2403)
  t325 = extract<39:32>(v2403)
  t326 = extract<31:24>(v2403)
  t327 = extract<23:16>(v2403)
  t328 = extract<15:8>(v2403)
  t329 = extract<63:56>(v2059)
  t330 = extract<55:48>(v2059)
  t331 = extract<47:40>(v2059)
  t332 = extract<39:32>(v2059)
  t333 = extract<31:24>(v2059)
  t334 = extract<23:16>(v2059)
  t335 = extract<15:8>(v2059)
  t336 = extract<63:56>(v2049)
  t337 = extract<55:48>(v2049)
  t338 = extract<47:40>(v2049)
  t339 = extract<39:32>(v2049)
  t340 = extract<31:24>(v2049)
  t341 = extract<23:16>(v2049)
  t342 = extract<15:8>(v2049)
  t343 = extract<63:56>(v2805)
  t344 = extract<55:48>(v2805)
  t345 = extract<47:40>(v2805)
  t346 = extract<39:32>(v2805)
  t347 = extract<31:24>(v2805)
  t348 = extract<23:16>(v2805)
  t349 = extract<15:8>(v2805)
  t350 = extract<63:56>(v2988)
  t351 = extract<55:48>(v2988)
  t352 = extract<47:40>(v2988)
  t353 = extract<39:32>(v2988)
  t354 = extract<31:24>(v2988)
  t355 = extract<23:16>(v2988)
  t356 = extract<15:8>(v2988)
  t357 = extract<63:56>(v3014)
  t358 = extract<55:48>(v3014)
  t359 = extract<47:40>(v3014)
  t360 = extract<39:32>(v3014)
  t361 = extract<31:24>(v3014)
  t362 = extract<23:16>(v3014)
  t363 = extract<15:8>(v3014)
  t364 = extract<63:56>(v3029)
  t365 = extract<55:48>(v3029)
  t366 = extract<47:40>(v3029)
  t367 = extract<39:32>(v3029)
  t368 = extract<31:24>(v3029)
  t369 = extract<23:16>(v3029)
  t370 = extract<15:8>(v3029)
  t371 = extract<63:56>(v3042)
  t372 = extract<55:48>(v3042)
  t373 = extract<47:40>(v3042)
  t374 = extract<39:32>(v3042)
  t375 = extract<31:24>(v3042)
  t376 = extract<23:16>(v3042)
  t377 = extract<15:8>(v3042)
  t378 = extract<63:56>(v3087)
  t379 = extract<55:48>(v3087)
  t380 = extract<47:40>(v3087)
  t381 = extract<39:32>(v3087)
  t382 = extract<31:24>(v3087)
  t383 = extract<23:16>(v3087)
  t384 = extract<15:8>(v3087)
  t385 = extract<63:56>(v3108)
  t386 = extract<55:48>(v3108)
  t387 = extract<47:40>(v3108)
  t388 = extract<39:32>(v3108)
  t389 = extract<31:24>(v3108)
  t390 = extract<23:16>(v3108)
  t391 = extract<15:8>(v3108)
  t392 = extract<63:56>(v3127)
  t393 = extract<55:48>(v3127)
  t394 = extract<47:40>(v3127)
  t395 = extract<39:32>(v3127)
  t396 = extract<31:24>(v3127)
  t397 = extract<23:16>(v3127)
  t398 = extract<15:8>(v3127)
  t399 = extract<63:56>(v3146)
  t400 = extract<55:48>(v3146)
  t401 = extract<47:40>(v3146)
  t402 = extract<39:32>(v3146)
  t403 = extract<31:24>(v3146)
  t404 = extract<23:16>(v3146)
  t405 = extract<15:8>(v3146)
  t406 = extract<63:56>(v3027)
  t407 = extract<55:48>(v3027)
  t408 = extract<47:40>(v3027)
  t409 = extract<39:32>(v3027)
  t410 = extract<31:24>(v3027)
  t411 = extract<23:16>(v3027)
  t412 = extract<15:8>(v3027)
  t413 = extract<63:56>(v3366)
  t414 = extract<55:48>(v3366)
  t415 = extract<47:40>(v3366)
  t416 = extract<39:32>(v3366)
  t417 = extract<31:24>(v3366)
  t418 = extract<23:16>(v3366)
  t419 = extract<15:8>(v3366)
  t420 = extract<63:56>(v3167)
  t421 = extract<55:48>(v3167)
  t422 = extract<47:40>(v3167)
  t423 = extract<39:32>(v3167)
  t424 = extract<31:24>(v3167)
  t425 = extract<23:16>(v3167)
  t426 = extract<15:8>(v3167)
  t427 = (extract<31:0>(v4363) & 0x1)
  t428 = extract<63:56>(v4404)
  t429 = extract<55:48>(v4404)
  t430 = extract<47:40>(v4404)
  t431 = extract<39:32>(v4404)
  t432 = extract<31:24>(v4403)
  t433 = extract<23:16>(v4403)
  t434 = extract<15:8>(v4403)
  t435 = (v4774 - v4781)
  t436 = (((v4712 == 1) ? 0x1 : 0x0) & 0x1)
  t437 = zext<?>(v4795)
  t438 = (extract<31:0>(v4793) & v4796)
  t439 = extract<63:56>(v4800)
  t440 = extract<55:48>(v4800)
  t441 = extract<47:40>(v4800)
  t442 = extract<39:32>(v4800)
  t443 = extract<31:24>(v4799)
  t444 = extract<23:16>(v4799)
  t445 = extract<15:8>(v4799)
  t446 = extract<63:56>(v5381)
  t447 = extract<55:48>(v5381)
  t448 = extract<47:40>(v5381)
  t449 = extract<39:32>(v5381)
  t450 = extract<31:24>(v5381)
  t451 = extract<23:16>(v5381)
  t452 = extract<15:8>(v5381)
  t453 = extract<63:56>(v5444)
  t454 = extract<55:48>(v5444)
  t455 = extract<47:40>(v5444)
  t456 = extract<39:32>(v5444)
  t457 = extract<31:24>(v5444)
  t458 = extract<23:16>(v5444)
  t459 = extract<15:8>(v5444)
  t460 = extract<63:56>(v5994)
  t461 = extract<55:48>(v5994)
  t462 = extract<47:40>(v5994)
  t463 = extract<39:32>(v5994)
  t464 = extract<31:24>(v5994)
  t465 = extract<23:16>(v5994)
  t466 = extract<15:8>(v5994)
  t467 = extract<63:56>(v6015)
  t468 = extract<55:48>(v6015)
  t469 = extract<47:40>(v6015)
  t470 = extract<39:32>(v6015)
  t471 = extract<31:24>(v6015)
  t472 = extract<23:16>(v6015)
  t473 = extract<15:8>(v6015)
  t474 = extract<63:56>(v6079)
  t475 = extract<55:48>(v6079)
  t476 = extract<47:40>(v6079)
  t477 = extract<39:32>(v6079)
  t478 = extract<31:24>(v6079)
  t479 = extract<23:16>(v6079)
  t480 = extract<15:8>(v6079)
  t481 = extract<63:56>(v6122)
  t482 = extract<55:48>(v6122)
  t483 = extract<47:40>(v6122)
  t484 = extract<39:32>(v6122)
  t485 = extract<31:24>(v6122)
  t486 = extract<23:16>(v6122)
  t487 = extract<15:8>(v6122)
  t488 = extract<63:56>(v6309)
  t489 = extract<55:48>(v6309)
  t490 = extract<47:40>(v6309)
  t491 = extract<39:32>(v6309)
  t492 = extract<31:24>(v6309)
  t493 = extract<23:16>(v6309)
  t494 = extract<15:8>(v6309)
  t495 = extract<63:56>(v6432)
  t496 = extract<55:48>(v6432)
  t497 = extract<47:40>(v6432)
  t498 = extract<39:32>(v6432)
  t499 = extract<31:24>(v6432)
  t500 = extract<23:16>(v6432)
  t501 = extract<15:8>(v6432)
  t502 = extract<63:56>(v6755)
  t503 = extract<55:48>(v6755)
  t504 = extract<47:40>(v6755)
  t505 = extract<39:32>(v6755)
  t506 = extract<31:24>(v6755)
  t507 = extract<23:16>(v6755)
  t508 = extract<15:8>(v6755)
  t509 = extract<63:56>(v6796)
  t510 = extract<55:48>(v6796)
  t511 = extract<47:40>(v6796)
  t512 = extract<39:32>(v6796)
  t513 = extract<63:56>(v6869)
  t514 = extract<55:48>(v6869)
  t515 = extract<47:40>(v6869)
  t516 = extract<39:32>(v6869)
  t517 = extract<31:24>(v6869)
  t518 = extract<23:16>(v6869)
  t519 = extract<15:8>(v6869)
  t520 = (0xff8c87a2 + extract<31:0>(v6986))
  t521 = (0xff8c87a2 | extract<31:0>(v6986))
  t522 = (v6990 - v7009)
  t523 = extract<31:0>(v6986)
  t524 = (v7028 & 0xffffff)
  t525 = (v6990 & 0xffffff)
  t526 = (v7019 & 0xffffff)
  t527 = extract<31:0>(v7059)
  t528 = (v7066 & 0xffffff)
  t529 = (v7033 - v7041)
  t530 = (v7115 + extract<31:0>(v7094))
  t531 = (v7049 - v7041)
  t532 = (0xffbc8397 | extract<31:0>(v7059))
  t533 = (v7124 + 0xffbc8397)
  t534 = (v7170 - extract<31:0>(v7156))
  t535 = (v7181 - v7160)
  t536 = (v7170 & 0xffffff)
  t537 = (v7190 & 0xffffff)
  t538 = (v7069 - v7215)
  t539 = extract<31:0>(v7094)
  t540 = (v7257 & 0xffffff)
  t541 = (v7266 - 0x437c69)
  t542 = (extract<31:0>(v7291) & extract<31:0>(v7094))
  t543 = (v7293 | extract<31:0>(v7253))
  t544 = extract<31:0>(v7231)
  t545 = (v7309 | 0x7e01)
  t546 = (v7160 + extract<31:0>(v7156))
  t547 = -(v7322)
  t548 = (v7331 & 0xffffff)
  t549 = (extract<31:0>(v7356) & extract<31:0>(v7156))
  t550 = (v7223 - v7215)
  t551 = (v7389 + 0x7e01)
  t552 = (extract<31:0>(v7387) | v7358)
  t553 = (v7407 + v7312)
  t554 = (v7398 + v7301)
  t555 = (v7424 - v7415)
  t556 = extract<63:56>(v7648)
  t557 = extract<55:48>(v7648)
  t558 = extract<47:40>(v7648)
  t559 = extract<39:32>(v7648)
  t560 = extract<31:24>(v7648)
  t561 = extract<23:16>(v7648)
  t562 = extract<15:8>(v7648)
  t563 = extract<63:56>(v7663)
  t564 = extract<55:48>(v7663)
  t565 = extract<47:40>(v7663)
  t566 = extract<39:32>(v7663)
  t567 = extract<31:24>(v7663)
  t568 = extract<23:16>(v7663)
  t569 = extract<15:8>(v7663)
  t570 = extract<63:56>(v6968)
  t571 = extract<55:48>(v6968)
  t572 = extract<47:40>(v6968)
  t573 = extract<39:32>(v6968)
  t574 = extract<31:24>(v6968)
  t575 = extract<23:16>(v6968)
  t576 = extract<15:8>(v6968)
  t577 = extract<63:56>(v7757)
  t578 = extract<55:48>(v7757)
  t579 = extract<47:40>(v7757)
  t580 = extract<39:32>(v7757)
  t581 = extract<31:24>(v7757)
  t582 = extract<23:16>(v7757)
  t583 = extract<15:8>(v7757)
  t584 = extract<63:56>(v7842)
  t585 = extract<55:48>(v7842)
  t586 = extract<47:40>(v7842)
  t587 = extract<39:32>(v7842)
  t588 = extract<31:24>(v7842)
  t589 = extract<23:16>(v7842)
  t590 = extract<15:8>(v7842)
  t591 = extract<63:56>(v7885)
  t592 = extract<55:48>(v7885)
  t593 = extract<47:40>(v7885)
  t594 = extract<39:32>(v7885)
  t595 = extract<31:24>(v7885)
  t596 = extract<23:16>(v7885)
  t597 = extract<15:8>(v7885)
  t598 = extract<63:56>(v7918)
  t599 = extract<55:48>(v7918)
  t600 = extract<47:40>(v7918)
  t601 = extract<39:32>(v7918)
  t602 = extract<31:24>(v7918)
  t603 = extract<23:16>(v7918)
  t604 = extract<15:8>(v7918)
  t605 = extract<63:56>(v8062)
  t606 = extract<55:48>(v8062)
  t607 = extract<47:40>(v8062)
  t608 = extract<39:32>(v8062)
  t609 = extract<31:24>(v8062)
  t610 = extract<23:16>(v8062)
  t611 = extract<15:8>(v8062)
  t612 = extract<7:0>(v8393)
  t613 = (0x2 * extract<7:0>(v8393))
  t614 = (0x3 * extract<7:0>(v8393))
  t615 = (0x4 * extract<7:0>(v8393))
  t616 = (0x5 * extract<7:0>(v8393))
  t617 = (0x6 * extract<7:0>(v8393))
  t618 = (0x7 * extract<7:0>(v8393))
  t619 = (0x8 * extract<7:0>(v8393))
  t620 = (0x9 * extract<7:0>(v8393))
  t621 = (0xa * extract<7:0>(v8393))
  t622 = (0xb * extract<7:0>(v8393))
  t623 = (0xc * extract<7:0>(v8393))
  t624 = (0xd * extract<7:0>(v8393))
  t625 = (0xe * extract<7:0>(v8393))
  t626 = (0xf * extract<7:0>(v8393))
  t627 = (0x10 * extract<7:0>(v8393))
  t628 = (0x11 * extract<7:0>(v8393))
  t629 = (0x12 * extract<7:0>(v8393))
  t630 = (0x13 * extract<7:0>(v8393))
  t631 = (0x14 * extract<7:0>(v8393))
  t632 = (0x15 * extract<7:0>(v8393))
  t633 = (0x16 * extract<7:0>(v8393))
  t634 = (0x17 * extract<7:0>(v8393))
  t635 = (0x18 * extract<7:0>(v8393))
  t636 = (0x19 * extract<7:0>(v8393))
  t637 = (0x1a * extract<7:0>(v8393))
  t638 = (0x1b * extract<7:0>(v8393))
  t639 = (0x1c * extract<7:0>(v8393))
  t640 = (0x1d * extract<7:0>(v8393))
  t641 = (0x1e * extract<7:0>(v8393))
  t642 = (0x1f * extract<7:0>(v8393))
  t643 = (0x20 * extract<7:0>(v8393))
  t644 = (0x21 * extract<7:0>(v8393))
  t645 = (0x22 * extract<7:0>(v8393))
  t646 = (0x23 * extract<7:0>(v8393))
  t647 = (0x24 * extract<7:0>(v8393))
  t648 = (0x25 * extract<7:0>(v8393))
  t649 = (0x26 * extract<7:0>(v8393))
  t650 = (0x27 * extract<7:0>(v8393))
  t651 = (0x28 * extract<7:0>(v8393))
  t652 = (0x29 * extract<7:0>(v8393))
  t653 = (0x2a * extract<7:0>(v8393))
  t654 = (0x2b * extract<7:0>(v8393))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141750a1b: mov rax, qword ptr [r12]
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

    // 0x14060c6b3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14060c6c2: add rsi, rax
    rsi = v2855;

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

    // 0x14060c857: imul rax, rsi
    rax = v3413;

    // 0x14060c87b: imul r10, r14
    r10 = v3452;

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

    // 0x14060cb70: imul r10, rax
    r10 = v4324;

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

    // 0x14060cb9e: and eax, esi
    rax = t59;

    // 0x14060cba4: xor r14, r12
    r14 = t60;

    // 0x14060cba7: imul r14, r11
    r14 = t61;

    // 0x14060cbab: xor r14, r9
    r14 = t62;

    // 0x14060cbae: add r10, r8
    r10 = v4345;

    // 0x14060cbb1: sub r14, r10
    r14 = t63;

    // 0x14060cbbe: add rsi, r14
    rsi = t64;

    // 0x14060cbcb: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3029;

    // 0x14060cbcf: mov r11, rbx
    r11 = v4468;

    // 0x14060cbd2: xor r11, r8
    r11 = t65;

    // 0x14060cbd5: imul r11, r8
    r11 = t66;

    // 0x14060cbd9: mov rcx, r11
    rcx = v4479;

    // 0x14060cbdc: shr rcx, 0x3c
    rcx = t67;

    // 0x14060cbe0: mov r9, r11
    r9 = v4479;

    // 0x14060cbe3: shr r9, 0x20
    r9 = t68;

    // 0x14060cbe7: shr r9, cl
    r9 = t69;

    // 0x14060cbea: imul rsi, rax
    rsi = t70;

    // 0x14060cbee: add rsi, r10
    rsi = t71;

    // 0x14060cbf1: xor r9, r11
    r9 = t72;

    // 0x14060cbf4: imul r9, r8
    r9 = t73;

    // 0x14060cc02: mov r11, rbx
    r11 = v4468;

    // 0x14060cc05: xor r11, r10
    r11 = t74;

    // 0x14060cc08: imul r11, r10
    r11 = t75;

    // 0x14060cc0c: mov rcx, r11
    rcx = v4542;

    // 0x14060cc0f: shr rcx, 0x3c
    rcx = t76;

    // 0x14060cc13: mov r8, r11
    r8 = v4542;

    // 0x14060cc16: shr r8, 0x20
    r8 = t77;

    // 0x14060cc1a: shr r8, cl
    r8 = t78;

    // 0x14060cc1d: xor r8, r11
    r8 = t79;

    // 0x14060cc20: imul r8, r10
    r8 = t80;

    // 0x14060cc24: xor r8, r9
    r8 = t81;

    // 0x14060cc31: mov r11, rbx
    r11 = v4468;

    // 0x14060cc34: mov rdx, rbx
    rdx = v4468;

    // 0x14060cc37: xor r11, r10
    r11 = t82;

    // 0x14060cc3a: imul r11, r10
    r11 = t83;

    // 0x14060cc3e: mov rcx, r11
    rcx = v4602;

    // 0x14060cc41: shr rcx, 0x3c
    rcx = t84;

    // 0x14060cc45: mov rbx, r11
    rbx = v4602;

    // 0x14060cc48: shr rbx, 0x20
    rbx = t85;

    // 0x14060cc4c: shr rbx, cl
    rbx = t86;

    // 0x14060cc59: xor rcx, r8
    rcx = t87;

    // 0x14060cc5c: xor rbx, r11
    rbx = t88;

    // 0x14060cc5f: imul rbx, r10
    rbx = t89;

    // 0x14060cc63: xor rbx, r9
    rbx = t90;

    // 0x14060cc70: xor r10, rbx
    r10 = t91;

    // 0x14060cc73: mov r11, qword ptr [rbp - 0x20]
    r11 = v2921;

    // 0x14060cc7d: mov r12, rdi
    r12 = v3590;

    // 0x14060cc8a: sub r8, rsi
    r8 = t92;

    // 0x14060cc94: imul r8, rax
    r8 = v4682;

    // 0x14060cc98: or r10, rcx
    r10 = t93;

    // 0x14060cc9b: sete bl
    rbx = t94;

    // 0x14060cc9e: and bl, r11b
    rbx = t95;

    // 0x14060ccab: mov r10, rdx
    r10 = v4593;

    // 0x14060ccae: xor r10, rdi
    r10 = t96;

    // 0x14060ccb1: imul r10, rdi
    r10 = t97;

    // 0x14060ccb5: mov rcx, r10
    rcx = v4734;

    // 0x14060ccb8: shr rcx, 0x3c
    rcx = t98;

    // 0x14060ccbc: mov r11, r10
    r11 = v4734;

    // 0x14060ccbf: shr r11, 0x20
    r11 = t99;

    // 0x14060ccc3: shr r11, cl
    r11 = t100;

    // 0x14060ccc6: xor r11, r10
    r11 = t101;

    // 0x14060ccc9: imul r11, rdi
    r11 = t102;

    // 0x14060cccd: xor r11, r9
    r11 = t103;

    // 0x14060cce2: sete al
    rax = t104;

    // 0x14060cce5: movzx ecx, bl
    rcx = t105;

    // 0x14060cce8: and eax, ecx
    rax = t106;

    // 0x14060ccf8: mov r10, rdx
    r10 = v4593;

    // 0x14060ccfb: xor r10, rdi
    r10 = t107;

    // 0x14060ccfe: imul r10, rdi
    r10 = t108;

    // 0x14060cd02: mov rcx, r10
    rcx = v4829;

    // 0x14060cd05: shr rcx, 0x3c
    rcx = t109;

    // 0x14060cd09: mov r11, r10
    r11 = v4829;

    // 0x14060cd0c: shr r11, 0x20
    r11 = t110;

    // 0x14060cd10: shr r11, cl
    r11 = t111;

    // 0x14060cd13: xor r11, r10
    r11 = t112;

    // 0x14060cd16: imul r11, rdi
    r11 = t113;

    // 0x14060cd1a: xor r11, r9
    r11 = t114;

    // 0x14060cd1d: sub r11, rsi
    r11 = t115;

    // 0x14060cd20: sub r11, r8
    r11 = t116;

    // 0x14060cd2d: add rdi, r11
    rdi = t117;

    // 0x14060cd3a: mov r15, qword ptr [rbp - 0x90]
    r15 = v3295;

    // 0x14060cd41: mov r11, r15
    r11 = v4904;

    // 0x14060cd44: xor r11, r10
    r11 = v4902;

    // 0x14060cd4b: mov rcx, r11
    rcx = v4915;

    // 0x14060cd52: mov r9, r11
    r9 = v4915;

    // 0x14060cd69: mov r14, r15
    r14 = v4904;

    // 0x14060cd6c: xor r14, rbx
    r14 = v4951;

    // 0x14060cd73: mov rcx, r14
    rcx = v4962;

    // 0x14060cd7a: mov r11, r14
    r11 = v4962;

    // 0x14060cd9c: mov rbx, r15
    rbx = v4904;

    // 0x14060cd9f: xor rbx, r10
    rbx = v5013;

    // 0x14060cda6: mov rcx, rbx
    rcx = v5024;

    // 0x14060cdad: mov r14, rbx
    r14 = v5024;

    // 0x14060cdb4: shr r14, cl
    r14 = v5039;

    // 0x14060cddb: imul rdi, rax
    rdi = t118;

    // 0x14060cde5: lea r10, [r8 + rdi]
    r10 = t119;

    // 0x14060cde9: add r10, rsi
    r10 = t120;

    // 0x14060cdf6: sub r11, r10
    r11 = t121;

    // 0x14060ce1b: mov rax, r15
    rax = v4904;

    // 0x14060ce1e: mov r14, r15
    r14 = v4904;

    // 0x14060ce21: xor r14, rdx
    r14 = v5155;

    // 0x14060ce28: mov rcx, r14
    rcx = v5168;

    // 0x14060ce2f: mov r15, r14
    r15 = v5168;

    // 0x14060ce36: shr r15, cl
    r15 = v5183;

    // 0x14060ce5d: mov r15, rdx
    r15 = v5231;

    // 0x14060ce6e: mov rbx, rax
    rbx = v5157;

    // 0x14060ce71: xor rbx, rdx
    rbx = v5251;

    // 0x14060ce78: mov rcx, rbx
    rcx = v5262;

    // 0x14060ce7f: mov r14, rbx
    r14 = v5262;

    // 0x14060ce93: sub r14, rsi
    r14 = t122;

    // 0x14060ce96: sub r14, r8
    r14 = t123;

    // 0x14060ce99: sub r14, rdi
    r14 = t124;

    // 0x14060ce9c: sub r14, r11
    r14 = v5325;

    // 0x14060cea9: add rcx, r14
    rcx = t125;

    // 0x14060ceac: add r10, qword ptr [rbp - 0xb0]
    r10 = t126;

    // 0x14060ceb3: add r10, r11
    r10 = v5351;

    // 0x14060cec0: add rax, r10
    rax = t127;

    // 0x14060cec7: add rax, rcx
    rax = v5369;

    // 0x14060cece: mov rax, qword ptr [rbp - 0x38]
    rax = v3001;

    // 0x14060ced2: mov rcx, rax
    rcx = v5400;

    // 0x14060cf02: add r9, rdx
    r9 = v5413;

    // 0x14060cf05: mov rax, qword ptr [rbp - 0x10]
    rax = v2805;

    // 0x14060cf09: mov r13, qword ptr [rbp - 0x48]
    r13 = v3029;

    // 0x14060cf0d: sub rax, r13
    rax = t128;

    // 0x14060cf14: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4021;

    // 0x14060cf5b: mov rdi, r9
    rdi = v5432;

    // 0x14060cf62: mov rdx, r9
    rdx = v5432;

    // 0x14060cf65: mov r10, r9
    r10 = v5432;

    // 0x14060cfb9: mov r8, r9
    r8 = v5681;

    // 0x14060cfc6: mov r8, r10
    r8 = v5579;

    // 0x14060cfd0: mov r12, r10
    r12 = v5579;

    // 0x14060d007: mov r11, rax
    r11 = v5804;

    // 0x14060d061: mov rax, rcx
    rax = v5705;

    // 0x14060d077: lea rdi, [rsi + r13]
    rdi = v5442;

    // 0x14060d07b: sub rax, rdi
    rax = t129;

    // 0x14060d085: imul rax, qword ptr [rbp - 0xa0]
    rax = v5996;

    // 0x14060d08d: add rsi, rax
    rsi = v6015;

    // 0x14060d090: mov r8, rax
    r8 = v6015;

    // 0x14060d09a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5444;

    // 0x14060d09e: sub rdx, rsi
    rdx = t130;

    // 0x14060d0af: mov rax, qword ptr [rbp - 0x18]
    rax = v3027;

    // 0x14060d0b3: sub rax, rdi
    rax = t131;

    // 0x14060d0b6: add rax, rcx
    rax = t132;

    // 0x14060d0b9: mov rcx, rdx
    rcx = v6042;

    // 0x14060d0bc: imul rcx, qword ptr [rbp - 0x28]
    rcx = t133;

    // 0x14060d0c1: sub rax, rcx
    rax = t134;

    // 0x14060d0c4: mov rsi, rcx
    rsi = v6079;

    // 0x14060d0cb: sub rax, r8
    rax = t135;

    // 0x14060d0d8: add rcx, rax
    rcx = t136;

    // 0x14060d0db: imul rcx, qword ptr [rbp - 0x50]
    rcx = v6114;

    // 0x14060d0e7: sub rdx, rsi
    rdx = t137;

    // 0x14060d0ea: sub rdx, rcx
    rdx = t138;

    // 0x14060d0ed: mov r13, rdx
    r13 = v6145;

    // 0x14060d0f5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3001;

    // 0x14060d0f9: mov r10, rdx
    r10 = v6157;

    // 0x14060d0ff: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2818;

    // 0x14060d103: mov r9, rcx
    r9 = v6168;

    // 0x14060d117: mov r11, r10
    r11 = v6161;

    // 0x14060d11e: mov rax, rdx
    rax = v6186;

    // 0x14060d125: mov r8, rax
    r8 = v6215;

    // 0x14060d12c: add r8, r11
    r8 = v6209;

    // 0x14060d12f: mov rdi, r10
    rdi = v6161;

    // 0x14060d136: mov rbx, rdi
    rbx = v6238;

    // 0x14060d13d: add rbx, r8
    rbx = v6228;

    // 0x14060d14a: mov rsi, rbx
    rsi = v6251;

    // 0x14060d150: add rsi, rsi
    rsi = v6263;

    // 0x14060d153: add r14, rbx
    r14 = v6259;

    // 0x14060d156: mov r15, rbx
    r15 = v6251;

    // 0x14060d160: mov r12, r14
    r12 = v6278;

    // 0x14060d163: sub r14, rsi
    r14 = v6278;

    // 0x14060d166: imul r13, qword ptr [rbp - 0x20]
    r13 = t139;

    // 0x14060d16f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5231;

    // 0x14060d173: or rsi, qword ptr [rbp - 0x88]
    rsi = v5122;

    // 0x14060d17e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4678;

    // 0x14060d1c9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3014;

    // 0x14060d1d0: mov r15, qword ptr [rbp - 0x138]
    r15 = v3366;

    // 0x14060d1df: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3001;

    // 0x14060d1eb: mov r9, qword ptr [rbp - 0x40]
    r9 = v2818;

    // 0x14060d1f7: mov r12, r9
    r12 = v6473;

    // 0x14060d1fa: mov r9, rsi
    r9 = v6372;

    // 0x14060d267: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6015;

    // 0x14060d26e: mov r8, qword ptr [rbp - 0x18]
    r8 = v6079;

    // 0x14060d272: lea rax, [rsi + r8]
    rax = t140;

    // 0x14060d276: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5994;

    // 0x14060d27d: add rax, rdx
    rax = t141;

    // 0x14060d280: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6309;

    // 0x14060d284: add rax, rdi
    rax = t142;

    // 0x14060d287: mov rcx, r9
    rcx = v6662;

    // 0x14060d28a: sub rcx, rax
    rcx = t143;

    // 0x14060d28d: mov rax, r8
    rax = v6671;

    // 0x14060d290: add rax, rdx
    rax = t144;

    // 0x14060d293: add rax, rsi
    rax = t145;

    // 0x14060d296: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6122;

    // 0x14060d29d: sub rcx, rdx
    rcx = t146;

    // 0x14060d2a0: add rax, rdx
    rax = t147;

    // 0x14060d2a3: add rax, rdi
    rax = t148;

    // 0x14060d2a6: mov r11, qword ptr [rbp - 0x70]
    r11 = v6326;

    // 0x14060d2ae: add rax, rcx
    rax = v6741;

    // 0x14060d2b5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4678;

    // 0x14060d2c6: or rcx, qword ptr [rbp - 0x28]
    rcx = v4404;

    // 0x14060d2ce: mov r8, qword ptr [rbp - 0x150]
    r8 = v3127;

    // 0x14060d2d5: imul rcx, r8
    rcx = t149;

    // 0x14060d2e6: mov r10, qword ptr [rbp - 0x158]
    r10 = v3087;

    // 0x14060d2ed: sub rsi, r10
    rsi = t150;

    // 0x14060d2f0: sub rsi, rcx
    rsi = t151;

    // 0x14060d2fd: add rdx, rsi
    rdx = t152;

    // 0x14060d300: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3108;

    // 0x14060d307: add rdi, qword ptr [rbp - 0x130]
    rdi = t153;

    // 0x14060d318: add rbx, r10
    rbx = t154;

    // 0x14060d31f: mov r14, qword ptr [rbp - 0x50]
    r14 = v4690;

    // 0x14060d323: imul rdx, r14
    rdx = v6849;

    // 0x14060d327: mov rsi, r8
    rsi = v6814;

    // 0x14060d32a: sub rsi, rcx
    rsi = t155;

    // 0x14060d32d: sub rsi, rdx
    rsi = t156;

    // 0x14060d330: sub rdi, rcx
    rdi = t157;

    // 0x14060d333: sub rdi, rdx
    rdi = t158;

    // 0x14060d336: add rcx, rbx
    rcx = t159;

    // 0x14060d339: add rcx, rdx
    rcx = t160;

    // 0x14060d33c: imul rsi, qword ptr [rbp - 0x20]
    rsi = t161;

    // 0x14060d341: sub rdi, rsi
    rdi = t162;

    // 0x14060d344: add rcx, rsi
    rcx = t163;

    // 0x14060d34b: add rcx, rdi
    rcx = v6956;

    // 0x14060d34e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5579;

    // 0x14060d358: mov rax, qword ptr [rbp - 0x48]
    rax = v3029;

    // 0x14060d362: add r13d, eax
    r13 = t164;

    // 0x14060d365: add r13d, edx
    r13 = t164;

    // 0x14060d36b: or edx, eax
    rdx = t165;

    // 0x14060d36d: mov edi, r13d
    rdi = t164;

    // 0x14060d370: sub r13d, edx
    r13 = t166;

    // 0x14060d373: mov edx, eax
    rdx = t167;

    // 0x14060d37a: and edx, esi
    rdx = t168;

    // 0x14060d37c: and edi, esi
    rdi = t169;

    // 0x14060d37e: and r13d, esi
    r13 = t170;

    // 0x14060d381: mov r8, rax
    r8 = v6986;

    // 0x14060d384: shr r8, 0x18
    r8 = t171;

    // 0x14060d388: mov ebx, r8d
    rbx = t172;

    // 0x14060d38b: and ebx, esi
    rbx = t173;

    // 0x14060d397: seta sil
    rsi = t174;

    // 0x14060d3a5: mov r10, qword ptr [rbp - 0x148]
    r10 = v3519;

    // 0x14060d3ac: mov r11, qword ptr [rbp - 0x140]
    r11 = v3648;

    // 0x14060d3b7: mov r11, qword ptr [rbp - 0x110]
    r11 = v5622;

    // 0x14060d3be: add r11d, r8d
    r11 = t175;

    // 0x14060d3c1: add r11d, esi
    r11 = t176;

    // 0x14060d3c4: sub r11d, dword ptr [rbp - 0x58]
    r11 = t176;

    // 0x14060d3cd: seta dl
    rdx = t177;

    // 0x14060d3d0: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5681;

    // 0x14060d3d7: or r12d, r8d
    r12 = t178;

    // 0x14060d3df: add r11d, edi
    r11 = t179;

    // 0x14060d3e2: mov edi, r11d
    rdi = t179;

    // 0x14060d3e5: sub r11d, edx
    r11 = t180;

    // 0x14060d3e8: sub r11d, r12d
    r11 = t181;

    // 0x14060d3eb: mov r10d, r11d
    r10 = t181;

    // 0x14060d3ee: shl r11, 0x18
    r11 = t182;

    // 0x14060d3f2: or r13, r11
    r13 = t183;

    // 0x14060d3f5: and edi, r15d
    rdi = t184;

    // 0x14060d3f8: and r10d, r15d
    r10 = t185;

    // 0x14060d3fb: shr rax, 0x30
    rax = t186;

    // 0x14060d404: seta r11b
    r11 = t187;

    // 0x14060d408: mov rbx, qword ptr [rbp - 0x118]
    rbx = v5660;

    // 0x14060d40f: add ebx, esi
    rbx = t188;

    // 0x14060d411: and ebx, r15d
    rbx = t189;

    // 0x14060d414: mov r15, rbx
    r15 = v7267;

    // 0x14060d420: sete bl
    rbx = t190;

    // 0x14060d423: and ebx, esi
    rbx = t191;

    // 0x14060d425: or ebx, r11d
    rbx = t192;

    // 0x14060d428: mov esi, eax
    rsi = t193;

    // 0x14060d42a: or esi, dword ptr [rbp - 0xf0]
    rsi = t194;

    // 0x14060d430: mov r11, r12
    r11 = v7161;

    // 0x14060d433: add r11d, edx
    r11 = t195;

    // 0x14060d436: neg r11d
    r11 = t196;

    // 0x14060d439: mov r15, r11
    r15 = v7332;

    // 0x14060d446: sete r11b
    r11 = t197;

    // 0x14060d44a: and r11d, edx
    r11 = t198;

    // 0x14060d452: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5804;

    // 0x14060d459: mov r10, qword ptr [rbp - 0x100]
    r10 = v5901;

    // 0x14060d464: seta dl
    rdx = t199;

    // 0x14060d467: add edi, eax
    rdi = t200;

    // 0x14060d469: add edi, 0x7e01
    rdi = t201;

    // 0x14060d46f: or edx, r11d
    rdx = t202;

    // 0x14060d472: add edx, esi
    rdx = t203;

    // 0x14060d474: add edi, ebx
    rdi = t204;

    // 0x14060d476: sub edi, dword ptr [rbp - 0x64]
    rdi = t204;

    // 0x14060d479: sub edi, edx
    rdi = t205;

    // 0x14060d485: and r13, rdx
    r13 = t206;

    // 0x14060d488: shl rdi, 0x30
    rdi = t207;

    // 0x14060d48c: or r13, rdi
    r13 = t208;

    // 0x14060d48f: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2988;

    // 0x14060d496: sub rdx, r13
    rdx = t209;

    // 0x14060d499: mov rdi, rdx
    rdi = v7475;

    // 0x14060d49c: mov r15, rdx
    r15 = v7475;

    // 0x14060d49f: imul rdi, qword ptr [rbp - 0x10]
    rdi = t210;

    // 0x14060d4b2: lea rsi, [rdi + r13]
    rsi = t211;

    // 0x14060d4b6: sub r8, rsi
    r8 = t212;

    // 0x14060d4c3: add rdx, r8
    rdx = t213;

    // 0x14060d4c6: imul rdx, r14
    rdx = v7512;

    // 0x14060d4ca: add rdi, rdx
    rdi = t214;

    // 0x14060d4cd: sub r15, rdi
    r15 = t215;

    // 0x14060d4d0: mov rax, qword ptr [rbp - 0xe0]
    rax = v6251;

    // 0x14060d4de: add rax, rax
    rax = v7544;

    // 0x14060d4e1: sub rdi, rax
    rdi = v7542;

    // 0x14060d4ea: add r10, rdi
    r10 = v7567;

    // 0x14060d503: mov rdi, r10
    rdi = v7569;

    // 0x14060d509: mov rax, qword ptr [rbp - 0x20]
    rax = v4800;

    // 0x14060d50d: imul r15, rax
    r15 = t216;

    // 0x14060d511: lea r8, [rsi + rdx]
    r8 = t217;

    // 0x14060d515: add r8, r15
    r8 = t218;

    // 0x14060d518: mov rbx, r10
    rbx = v7569;

    // 0x14060d52e: mov r10, qword ptr [rbp - 0x80]
    r10 = v5381;

    // 0x14060d532: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x14060d53d: mov r10, qword ptr [rbp - 0x18]
    r10 = v6755;

    // 0x14060d559: sub rdi, rsi
    rdi = t219;

    // 0x14060d560: add rdi, r14
    rdi = v7712;

    // 0x14060d563: sub rdi, rdx
    rdi = t220;

    // 0x14060d566: sub rdi, r15
    rdi = t221;

    // 0x14060d569: mov r14, qword ptr [rbp - 0x70]
    r14 = v6326;

    // 0x14060d571: add rdi, r8
    rdi = v7614;

    // 0x14060d57c: mov r8, qword ptr [rbp - 0x50]
    r8 = v4690;

    // 0x14060d580: mov rcx, r8
    rcx = v7776;

    // 0x14060d583: or rcx, rax
    rcx = t222;

    // 0x14060d586: mov r10, rax
    r10 = v7606;

    // 0x14060d589: mov r15, qword ptr [rbp - 0x10]
    r15 = v6796;

    // 0x14060d58d: or rcx, r15
    rcx = t223;

    // 0x14060d590: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3001;

    // 0x14060d594: mov rax, qword ptr [rbp - 0x128]
    rax = v5976;

    // 0x14060d59e: imul rsi, rcx
    rsi = t224;

    // 0x14060d5a5: sub r9, rsi
    r9 = t225;

    // 0x14060d5ac: add r9, rsi
    r9 = v7810;

    // 0x14060d5af: add r9, rax
    r9 = t226;

    // 0x14060d5ba: mov r11, qword ptr [rbp - 0x88]
    r11 = v5122;

    // 0x14060d5c1: or rcx, r11
    rcx = v7791;

    // 0x14060d5c4: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5231;

    // 0x14060d5c8: or rcx, rbx
    rcx = v7863;

    // 0x14060d5cb: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3146;

    // 0x14060d5d2: imul rdx, rcx
    rdx = t227;

    // 0x14060d5d6: add rdx, qword ptr [rbp - 0x40]
    rdx = t228;

    // 0x14060d5e2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3029;

    // 0x14060d5e6: sub rdx, r13
    rdx = t229;

    // 0x14060d5e9: imul rdx, rcx
    rdx = t230;

    // 0x14060d5ed: add rdx, r13
    rdx = t231;

    // 0x14060d606: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3014;

    // 0x14060d60d: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3042;

    // 0x14060d614: sub rdi, rdx
    rdi = t232;

    // 0x14060d617: mov rax, r15
    rax = v7789;

    // 0x14060d61a: imul rax, rdi
    rax = t233;

    // 0x14060d61e: add rdx, rax
    rdx = t234;

    // 0x14060d621: sub rcx, rdx
    rcx = t235;

    // 0x14060d624: mov rsi, rdx
    rsi = v7964;

    // 0x14060d631: add rdx, rcx
    rdx = t236;

    // 0x14060d634: imul rdx, r8
    rdx = v7984;

    // 0x14060d638: add rax, rdx
    rax = t237;

    // 0x14060d63b: sub rdi, rax
    rdi = t238;

    // 0x14060d63e: imul rdi, r10
    rdi = t239;

    // 0x14060d642: mov rax, qword ptr [rbp - 0x90]
    rax = v3295;

    // 0x14060d649: sub rax, rsi
    rax = t240;

    // 0x14060d64c: sub rax, rdx
    rax = t241;

    // 0x14060d64f: sub rax, rdi
    rax = t242;

    // 0x14060d656: add rdx, rsi
    rdx = t243;

    // 0x14060d659: add rdx, rdi
    rdx = t244;

    // 0x14060d65c: add rdx, rax
    rdx = v8054;

    // 0x14060d6a3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4021;

    // 0x14060d6c6: add rcx, rdx
    rcx = v8137;

    // 0x14060d6c9: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v8139;

    // 0x14060d6e1: imul rsi, qword ptr [rbp - 0x28]
    rsi = t245;

    // 0x14060d6e6: sub rdx, rsi
    rdx = t246;

    // 0x14060d6f3: add rdi, rdx
    rdi = t247;

    // 0x14060d6f6: imul rdi, r8
    rdi = v8183;

    // 0x14060d6fa: sub rdx, rdi
    rdx = t248;

    // 0x14060d707: add r8, rdx
    r8 = t249;

    // 0x14060d70a: imul r8, r10
    r8 = t250;

    // 0x14060d70e: sub rdx, r8
    rdx = t251;

    // 0x14060d71b: add r9, rdx
    r9 = t252;

    // 0x14060d722: sub rdx, r9
    rdx = v8217;

    // 0x14060d72f: add r10, rdx
    r10 = t253;

    // 0x14060d736: add rax, qword ptr [rbp - 0xa8]
    rax = v2950;

    // 0x14060d740: add rax, rsi
    rax = t254;

    // 0x14060d743: add rax, rdi
    rax = t255;

    // 0x14060d746: add rax, r8
    rax = t256;

    // 0x14060d749: add rax, r9
    rax = v8293;

    // 0x14060d74c: add rax, r10
    rax = v8301;

    // 0x14060d759: add rcx, rax
    rcx = t257;

    // 0x14060d75c: add rcx, qword ptr [rbp - 0x80]
    rcx = t258;

    // 0x14060d767: pop rbp
    rbp = v2057;

    // 0x1403b63ef: mov rsp, r12
    rsp = v7650;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7663;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6968;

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
    r9 = v7757;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7842;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7885;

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
    rdi = v7918;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8062;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b63ff: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t259;
    *(uint8_t*)0x7fff001fee4e = t260;
    *(uint8_t*)0x7fff001fee4d = t261;
    *(uint8_t*)0x7fff001fee4c = t262;
    *(uint8_t*)0x7fff001fee4b = t263;
    *(uint8_t*)0x7fff001fee4a = t264;
    *(uint8_t*)0x7fff001fee49 = t265;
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
    *(uint8_t*)0x7fff001fee77 = t266;
    *(uint8_t*)0x7fff001fee76 = t267;
    *(uint8_t*)0x7fff001fee75 = t268;
    *(uint8_t*)0x7fff001fee74 = t269;
    *(uint8_t*)0x7fff001fee73 = t270;
    *(uint8_t*)0x7fff001fee72 = t271;
    *(uint8_t*)0x7fff001fee71 = t272;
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
    *(uint8_t*)0x7fff001fee97 = t273;
    *(uint8_t*)0x7fff001fee96 = t274;
    *(uint8_t*)0x7fff001fee95 = t275;
    *(uint8_t*)0x7fff001fee94 = t276;
    *(uint8_t*)0x7fff001fee93 = t277;
    *(uint8_t*)0x7fff001fee92 = t278;
    *(uint8_t*)0x7fff001fee91 = t279;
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
    *(uint8_t*)0x7fff001feecf = t280;
    *(uint8_t*)0x7fff001feece = t281;
    *(uint8_t*)0x7fff001feecd = t282;
    *(uint8_t*)0x7fff001feecc = t283;
    *(uint8_t*)0x7fff001feecb = t284;
    *(uint8_t*)0x7fff001feeca = t285;
    *(uint8_t*)0x7fff001feec9 = t286;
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
    *(uint8_t*)0x7fff001fee27 = t287;
    *(uint8_t*)0x7fff001fee26 = t288;
    *(uint8_t*)0x7fff001fee25 = t289;
    *(uint8_t*)0x7fff001fee24 = t290;
    *(uint8_t*)0x7fff001fee23 = t291;
    *(uint8_t*)0x7fff001fee22 = t292;
    *(uint8_t*)0x7fff001fee21 = t293;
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
    *(uint8_t*)0x7fff001fef2f = t294;
    *(uint8_t*)0x7fff001fef2e = t295;
    *(uint8_t*)0x7fff001fef2d = t296;
    *(uint8_t*)0x7fff001fef2c = t297;
    *(uint8_t*)0x7fff001fef2b = t298;
    *(uint8_t*)0x7fff001fef2a = t299;
    *(uint8_t*)0x7fff001fef29 = t300;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t301;
    *(uint8_t*)0x7fff001fef3e = t302;
    *(uint8_t*)0x7fff001fef3d = t303;
    *(uint8_t*)0x7fff001fef3c = t304;
    *(uint8_t*)0x7fff001fef3b = t305;
    *(uint8_t*)0x7fff001fef3a = t306;
    *(uint8_t*)0x7fff001fef39 = t307;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t308;
    *(uint8_t*)0x7fff001fef46 = t309;
    *(uint8_t*)0x7fff001fef45 = t310;
    *(uint8_t*)0x7fff001fef44 = t311;
    *(uint8_t*)0x7fff001fef43 = t312;
    *(uint8_t*)0x7fff001fef42 = t313;
    *(uint8_t*)0x7fff001fef41 = t314;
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
    *(uint8_t*)0x7fff001fef67 = t315;
    *(uint8_t*)0x7fff001fef66 = t316;
    *(uint8_t*)0x7fff001fef65 = t317;
    *(uint8_t*)0x7fff001fef64 = t318;
    *(uint8_t*)0x7fff001fef63 = t319;
    *(uint8_t*)0x7fff001fef62 = t320;
    *(uint8_t*)0x7fff001fef61 = t321;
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
    *(uint8_t*)0x7fff001fef97 = t322;
    *(uint8_t*)0x7fff001fef96 = t323;
    *(uint8_t*)0x7fff001fef95 = t324;
    *(uint8_t*)0x7fff001fef94 = t325;
    *(uint8_t*)0x7fff001fef93 = t326;
    *(uint8_t*)0x7fff001fef92 = t327;
    *(uint8_t*)0x7fff001fef91 = t328;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t329;
    *(uint8_t*)0x7fff001fef9e = t330;
    *(uint8_t*)0x7fff001fef9d = t331;
    *(uint8_t*)0x7fff001fef9c = t332;
    *(uint8_t*)0x7fff001fef9b = t333;
    *(uint8_t*)0x7fff001fef9a = t334;
    *(uint8_t*)0x7fff001fef99 = t335;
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
    *(uint8_t*)0x7fff001fefb7 = t336;
    *(uint8_t*)0x7fff001fefb6 = t337;
    *(uint8_t*)0x7fff001fefb5 = t338;
    *(uint8_t*)0x7fff001fefb4 = t339;
    *(uint8_t*)0x7fff001fefb3 = t340;
    *(uint8_t*)0x7fff001fefb2 = t341;
    *(uint8_t*)0x7fff001fefb1 = t342;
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

    // 0x14042d20b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141750a2c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141750a3d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14060c606: push rbp
    *(uint8_t*)0x7fff001fee37 = t315;
    *(uint8_t*)0x7fff001fee36 = t316;
    *(uint8_t*)0x7fff001fee35 = t317;
    *(uint8_t*)0x7fff001fee34 = t318;
    *(uint8_t*)0x7fff001fee33 = t319;
    *(uint8_t*)0x7fff001fee32 = t320;
    *(uint8_t*)0x7fff001fee31 = t321;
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
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x14060c62a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x14060c636: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x14060c679: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xcf70e83053e9f932;

    // 0x14060c68d: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x280e5cd1133c9bfe;

    // 0x14060c6a3: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x280e5cd1133c9bfd;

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
    *(uint8_t*)0x7fff001fecc7 = t350;
    *(uint8_t*)0x7fff001fecc6 = t351;
    *(uint8_t*)0x7fff001fecc5 = t352;
    *(uint8_t*)0x7fff001fecc4 = t353;
    *(uint8_t*)0x7fff001fecc3 = t354;
    *(uint8_t*)0x7fff001fecc2 = t355;
    *(uint8_t*)0x7fff001fecc1 = t356;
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
    *(uint8_t*)0x7fff001fed7f = t357;
    *(uint8_t*)0x7fff001fed7e = t358;
    *(uint8_t*)0x7fff001fed7d = t359;
    *(uint8_t*)0x7fff001fed7c = t360;
    *(uint8_t*)0x7fff001fed7b = t361;
    *(uint8_t*)0x7fff001fed7a = t362;
    *(uint8_t*)0x7fff001fed79 = t363;
    *(uint64_t*)0x7fff001fed78 = v3014;

    // 0x14060c708: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t364;
    *(uint8_t*)0x7fff001fedee = t365;
    *(uint8_t*)0x7fff001feded = t366;
    *(uint8_t*)0x7fff001fedec = t367;
    *(uint8_t*)0x7fff001fedeb = t368;
    *(uint8_t*)0x7fff001fedea = t369;
    *(uint8_t*)0x7fff001fede9 = t370;
    *(uint64_t*)0x7fff001fede8 = v3029;

    // 0x14060c714: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t371;
    *(uint8_t*)0x7fff001fecb6 = t372;
    *(uint8_t*)0x7fff001fecb5 = t373;
    *(uint8_t*)0x7fff001fecb4 = t374;
    *(uint8_t*)0x7fff001fecb3 = t375;
    *(uint8_t*)0x7fff001fecb2 = t376;
    *(uint8_t*)0x7fff001fecb1 = t377;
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

    // 0x14060c739: mov byte ptr [r9 + rsi], bl
    *(uint8_t*)0x7fff001ff020 = 0x0;

    // 0x14060c750: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t378;
    *(uint8_t*)0x7fff001fecde = t379;
    *(uint8_t*)0x7fff001fecdd = t380;
    *(uint8_t*)0x7fff001fecdc = t381;
    *(uint8_t*)0x7fff001fecdb = t382;
    *(uint8_t*)0x7fff001fecda = t383;
    *(uint8_t*)0x7fff001fecd9 = t384;
    *(uint64_t*)0x7fff001fecd8 = v3087;

    // 0x14060c764: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t385;
    *(uint8_t*)0x7fff001fecd6 = t386;
    *(uint8_t*)0x7fff001fecd5 = t387;
    *(uint8_t*)0x7fff001fecd4 = t388;
    *(uint8_t*)0x7fff001fecd3 = t389;
    *(uint8_t*)0x7fff001fecd2 = t390;
    *(uint8_t*)0x7fff001fecd1 = t391;
    *(uint64_t*)0x7fff001fecd0 = v3108;

    // 0x14060c76e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t392;
    *(uint8_t*)0x7fff001fece6 = t393;
    *(uint8_t*)0x7fff001fece5 = t394;
    *(uint8_t*)0x7fff001fece4 = t395;
    *(uint8_t*)0x7fff001fece3 = t396;
    *(uint8_t*)0x7fff001fece2 = t397;
    *(uint8_t*)0x7fff001fece1 = t398;
    *(uint64_t*)0x7fff001fece0 = v3127;

    // 0x14060c778: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = t399;
    *(uint8_t*)0x7fff001fecbe = t400;
    *(uint8_t*)0x7fff001fecbd = t401;
    *(uint8_t*)0x7fff001fecbc = t402;
    *(uint8_t*)0x7fff001fecbb = t403;
    *(uint8_t*)0x7fff001fecba = t404;
    *(uint8_t*)0x7fff001fecb9 = t405;
    *(uint64_t*)0x7fff001fecb8 = v3146;

    // 0x14060c794: cmp r11, r9
    *(bytes<0>*)<sym> = 0x4e1bfa16eb8a1ce0;

    // 0x14060c7a5: cmp r11, r9
    *(bytes<0>*)<sym> = 0x4e1bfa16eb8a1cdf;

    // 0x14060c7ae: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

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
    *(uint8_t*)0x7fff001fee1f = t406;
    *(uint8_t*)0x7fff001fee1e = t407;
    *(uint8_t*)0x7fff001fee1d = t408;
    *(uint8_t*)0x7fff001fee1c = t409;
    *(uint8_t*)0x7fff001fee1b = t410;
    *(uint8_t*)0x7fff001fee1a = t411;
    *(uint8_t*)0x7fff001fee19 = t412;
    *(uint64_t*)0x7fff001fee18 = v3027;

    // 0x14060c826: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t413;
    *(uint8_t*)0x7fff001fecfe = t414;
    *(uint8_t*)0x7fff001fecfd = t415;
    *(uint8_t*)0x7fff001fecfc = t416;
    *(uint8_t*)0x7fff001fecfb = t417;
    *(uint8_t*)0x7fff001fecfa = t418;
    *(uint8_t*)0x7fff001fecf9 = t419;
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
    *(uint8_t*)0x7fff001fed07 = t420;
    *(uint8_t*)0x7fff001fed06 = t421;
    *(uint8_t*)0x7fff001fed05 = t422;
    *(uint8_t*)0x7fff001fed04 = t423;
    *(uint8_t*)0x7fff001fed03 = t424;
    *(uint8_t*)0x7fff001fed02 = t425;
    *(uint8_t*)0x7fff001fed01 = t426;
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

    // 0x14060cb9e: and eax, esi
    *(bytes<0>*)<sym> = t427;

    // 0x14060cba0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t428;
    *(uint8_t*)0x7fff001fee0e = t429;
    *(uint8_t*)0x7fff001fee0d = t430;
    *(uint8_t*)0x7fff001fee0c = t431;
    *(uint8_t*)0x7fff001fee0b = t432;
    *(uint8_t*)0x7fff001fee0a = t433;
    *(uint8_t*)0x7fff001fee09 = t434;
    *(uint64_t*)0x7fff001fee08 = v4404;

    // 0x14060cc90: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4690;

    // 0x14060ccda: cmp r11, rcx
    *(bytes<0>*)<sym> = t435;

    // 0x14060cce5: movzx ecx, bl
    *(bytes<0>*)<sym> = t436;
    *(bytes<0>*)<sym> = t437;

    // 0x14060cce8: and eax, ecx
    *(bytes<0>*)<sym> = t438;

    // 0x14060ccea: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t439;
    *(uint8_t*)0x7fff001fee16 = t440;
    *(uint8_t*)0x7fff001fee15 = t441;
    *(uint8_t*)0x7fff001fee14 = t442;
    *(uint8_t*)0x7fff001fee13 = t443;
    *(uint8_t*)0x7fff001fee12 = t444;
    *(uint8_t*)0x7fff001fee11 = t445;
    *(uint64_t*)0x7fff001fee10 = v4800;

    // 0x14060cdfd: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5122;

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
    *(uint64_t*)0x7fff001fedb8 = v5231;

    // 0x14060ceca: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t446;
    *(uint8_t*)0x7fff001fedb6 = t447;
    *(uint8_t*)0x7fff001fedb5 = t448;
    *(uint8_t*)0x7fff001fedb4 = t449;
    *(uint8_t*)0x7fff001fedb3 = t450;
    *(uint8_t*)0x7fff001fedb2 = t451;
    *(uint8_t*)0x7fff001fedb1 = t452;
    *(uint64_t*)0x7fff001fedb0 = v5381;

    // 0x14060cf10: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
    *(uint64_t*)0x7fff001fee20 = v5444;

    // 0x14060cf1f: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0xaf;
    *(uint8_t*)0x7fff001fee06 = 0xba;
    *(uint8_t*)0x7fff001fee05 = 0x59;
    *(uint8_t*)0x7fff001fee04 = 0x9c;
    *(uint8_t*)0x7fff001fee03 = 0xbf;
    *(uint8_t*)0x7fff001fee02 = 0x8f;
    *(uint8_t*)0x7fff001fee01 = 0x9c;
    *(uint64_t*)0x7fff001fee00 = v4678;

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
    *(uint64_t*)0x7fff001fed20 = v5622;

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
    *(uint64_t*)0x7fff001fed18 = v5660;

    // 0x14060cfad: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xbc;
    *(uint8_t*)0x7fff001fed39 = 0x83;
    *(uint64_t*)0x7fff001fed38 = v5681;

    // 0x14060cfc9: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5579;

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
    *(uint64_t*)0x7fff001fed28 = v5804;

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
    *(uint64_t*)0x7fff001fed30 = v5901;

    // 0x14060d04c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x7e;
    *(uint64_t*)0x7fff001fed40 = v5930;

    // 0x14060d070: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x7;
    *(uint8_t*)0x7fff001fed0b = 0xe0;
    *(uint8_t*)0x7fff001fed0a = 0x1b;
    *(uint8_t*)0x7fff001fed09 = 0xc8;
    *(uint64_t*)0x7fff001fed08 = v5976;

    // 0x14060d07e: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t460;
    *(uint8_t*)0x7fff001fed5e = t461;
    *(uint8_t*)0x7fff001fed5d = t462;
    *(uint8_t*)0x7fff001fed5c = t463;
    *(uint8_t*)0x7fff001fed5b = t464;
    *(uint8_t*)0x7fff001fed5a = t465;
    *(uint8_t*)0x7fff001fed59 = t466;
    *(uint64_t*)0x7fff001fed58 = v5994;

    // 0x14060d093: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t467;
    *(uint8_t*)0x7fff001fed6e = t468;
    *(uint8_t*)0x7fff001fed6d = t469;
    *(uint8_t*)0x7fff001fed6c = t470;
    *(uint8_t*)0x7fff001fed6b = t471;
    *(uint8_t*)0x7fff001fed6a = t472;
    *(uint8_t*)0x7fff001fed69 = t473;
    *(uint64_t*)0x7fff001fed68 = v6015;

    // 0x14060d0c7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t474;
    *(uint8_t*)0x7fff001fee1e = t475;
    *(uint8_t*)0x7fff001fee1d = t476;
    *(uint8_t*)0x7fff001fee1c = t477;
    *(uint8_t*)0x7fff001fee1b = t478;
    *(uint8_t*)0x7fff001fee1a = t479;
    *(uint8_t*)0x7fff001fee19 = t480;
    *(uint64_t*)0x7fff001fee18 = v6079;

    // 0x14060d0e0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t481;
    *(uint8_t*)0x7fff001fed66 = t482;
    *(uint8_t*)0x7fff001fed65 = t483;
    *(uint8_t*)0x7fff001fed64 = t484;
    *(uint8_t*)0x7fff001fed63 = t485;
    *(uint8_t*)0x7fff001fed62 = t486;
    *(uint8_t*)0x7fff001fed61 = t487;
    *(uint64_t*)0x7fff001fed60 = v6122;

    // 0x14060d159: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6251;

    // 0x14060d16b: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t488;
    *(uint8_t*)0x7fff001fee26 = t489;
    *(uint8_t*)0x7fff001fee25 = t490;
    *(uint8_t*)0x7fff001fee24 = t491;
    *(uint8_t*)0x7fff001fee23 = t492;
    *(uint8_t*)0x7fff001fee22 = t493;
    *(uint8_t*)0x7fff001fee21 = t494;
    *(uint64_t*)0x7fff001fee20 = v6309;

    // 0x14060d17a: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6326;

    // 0x14060d1a7: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x3;
    *(uint8_t*)0x7fff001fed73 = 0x97;
    *(uint8_t*)0x7fff001fed72 = 0x8c;
    *(uint8_t*)0x7fff001fed71 = 0x87;
    *(uint64_t*)0x7fff001fed70 = v6381;

    // 0x14060d1b4: cmp r14, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060d1bb: mov dword ptr [rbp - 0x54], r15d
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x14060d1d7: mov qword ptr [r13 + r15], r12
    *(uint8_t*)0x7fff001fecaf = t495;
    *(uint8_t*)0x7fff001fecae = t496;
    *(uint8_t*)0x7fff001fecad = t497;
    *(uint8_t*)0x7fff001fecac = t498;
    *(uint8_t*)0x7fff001fecab = t499;
    *(uint8_t*)0x7fff001fecaa = t500;
    *(uint8_t*)0x7fff001feca9 = t501;
    *(uint64_t*)0x7fff001feca8 = v6432;

    // 0x14060d20c: cmp r11, r8
    *(bytes<0>*)<sym> = v6209;

    // 0x14060d21d: cmp rsi, r8
    *(bytes<0>*)<sym> = v6372;

    // 0x14060d247: cmp qword ptr [rbp - 0xc0], rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060d2b1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t502;
    *(uint8_t*)0x7fff001fee1e = t503;
    *(uint8_t*)0x7fff001fee1d = t504;
    *(uint8_t*)0x7fff001fee1c = t505;
    *(uint8_t*)0x7fff001fee1b = t506;
    *(uint8_t*)0x7fff001fee1a = t507;
    *(uint8_t*)0x7fff001fee19 = t508;
    *(uint64_t*)0x7fff001fee18 = v6755;

    // 0x14060d2ca: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t509;
    *(uint8_t*)0x7fff001fee26 = t510;
    *(uint8_t*)0x7fff001fee25 = t511;
    *(uint8_t*)0x7fff001fee24 = t512;
    *(uint8_t*)0x7fff001fee23 = t432;
    *(uint8_t*)0x7fff001fee22 = t433;
    *(uint8_t*)0x7fff001fee21 = t434;
    *(uint64_t*)0x7fff001fee20 = v6796;

    // 0x14060d31b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t513;
    *(uint8_t*)0x7fff001fedf6 = t514;
    *(uint8_t*)0x7fff001fedf5 = t515;
    *(uint8_t*)0x7fff001fedf4 = t516;
    *(uint8_t*)0x7fff001fedf3 = t517;
    *(uint8_t*)0x7fff001fedf2 = t518;
    *(uint8_t*)0x7fff001fedf1 = t519;
    *(uint64_t*)0x7fff001fedf0 = v6869;

    // 0x14060d362: add r13d, eax
    *(bytes<0>*)<sym> = t520;

    // 0x14060d36b: or edx, eax
    *(bytes<0>*)<sym> = t521;

    // 0x14060d370: sub r13d, edx
    *(bytes<0>*)<sym> = t522;

    // 0x14060d373: mov edx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x14060d37a: and edx, esi
    *(bytes<0>*)<sym> = t524;

    // 0x14060d37c: and edi, esi
    *(bytes<0>*)<sym> = t525;

    // 0x14060d37e: and r13d, esi
    *(bytes<0>*)<sym> = t526;

    // 0x14060d388: mov ebx, r8d
    *(bytes<0>*)<sym> = t527;

    // 0x14060d38b: and ebx, esi
    *(bytes<0>*)<sym> = t528;

    // 0x14060d395: cmp edx, edi
    *(bytes<0>*)<sym> = t529;

    // 0x14060d3b3: mov qword ptr [rdx + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7100;

    // 0x14060d3be: add r11d, r8d
    *(bytes<0>*)<sym> = t527;

    // 0x14060d3c1: add r11d, esi
    *(bytes<0>*)<sym> = t530;

    // 0x14060d3ca: cmp r13d, edi
    *(bytes<0>*)<sym> = t531;

    // 0x14060d3d7: or r12d, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x14060d3df: add r11d, edi
    *(bytes<0>*)<sym> = t533;

    // 0x14060d3e5: sub r11d, edx
    *(bytes<0>*)<sym> = t534;

    // 0x14060d3e8: sub r11d, r12d
    *(bytes<0>*)<sym> = t535;

    // 0x14060d3f5: and edi, r15d
    *(bytes<0>*)<sym> = t536;

    // 0x14060d3f8: and r10d, r15d
    *(bytes<0>*)<sym> = t537;

    // 0x14060d402: cmp ebx, edi
    *(bytes<0>*)<sym> = t538;

    // 0x14060d40f: add ebx, esi
    *(bytes<0>*)<sym> = t539;

    // 0x14060d411: and ebx, r15d
    *(bytes<0>*)<sym> = t540;

    // 0x14060d419: cmp r15d, 0x437c69
    *(bytes<0>*)<sym> = t541;

    // 0x14060d423: and ebx, esi
    *(bytes<0>*)<sym> = t542;

    // 0x14060d425: or ebx, r11d
    *(bytes<0>*)<sym> = t543;

    // 0x14060d428: mov esi, eax
    *(bytes<0>*)<sym> = t544;

    // 0x14060d42a: or esi, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t545;

    // 0x14060d433: add r11d, edx
    *(bytes<0>*)<sym> = t546;

    // 0x14060d436: neg r11d
    *(bytes<0>*)<sym> = t547;

    // 0x14060d43f: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t548;

    // 0x14060d44a: and r11d, edx
    *(bytes<0>*)<sym> = t549;

    // 0x14060d44f: cmp r10d, edi
    *(bytes<0>*)<sym> = t550;

    // 0x14060d467: add edi, eax
    *(bytes<0>*)<sym> = t544;

    // 0x14060d469: add edi, 0x7e01
    *(bytes<0>*)<sym> = t551;

    // 0x14060d46f: or edx, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x14060d472: add edx, esi
    *(bytes<0>*)<sym> = t553;

    // 0x14060d474: add edi, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x14060d479: sub edi, edx
    *(bytes<0>*)<sym> = t555;

    // 0x14060d52b: cmp r10, r12
    *(bytes<0>*)<sym> = 0x978c87a2;

    // 0x14060d539: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t556;
    *(uint8_t*)0x7fff001fee46 = t557;
    *(uint8_t*)0x7fff001fee45 = t558;
    *(uint8_t*)0x7fff001fee44 = t559;
    *(uint8_t*)0x7fff001fee43 = t560;
    *(uint8_t*)0x7fff001fee42 = t561;
    *(uint8_t*)0x7fff001fee41 = t562;
    *(uint64_t*)0x7fff001fee40 = v7648;

    // 0x14060d541: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t563;
    *(uint8_t*)0x7fff001fee4e = t564;
    *(uint8_t*)0x7fff001fee4d = t565;
    *(uint8_t*)0x7fff001fee4c = t566;
    *(uint8_t*)0x7fff001fee4b = t567;
    *(uint8_t*)0x7fff001fee4a = t568;
    *(uint8_t*)0x7fff001fee49 = t569;
    *(uint64_t*)0x7fff001fee48 = v7663;

    // 0x14060d546: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t570;
    *(uint8_t*)0x7fff001fee76 = t571;
    *(uint8_t*)0x7fff001fee75 = t572;
    *(uint8_t*)0x7fff001fee74 = t573;
    *(uint8_t*)0x7fff001fee73 = t574;
    *(uint8_t*)0x7fff001fee72 = t575;
    *(uint8_t*)0x7fff001fee71 = t576;
    *(uint64_t*)0x7fff001fee70 = v6968;

    // 0x14060d552: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x97ffffff;

    // 0x14060d574: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t577;
    *(uint8_t*)0x7fff001fef2e = t578;
    *(uint8_t*)0x7fff001fef2d = t579;
    *(uint8_t*)0x7fff001fef2c = t580;
    *(uint8_t*)0x7fff001fef2b = t581;
    *(uint8_t*)0x7fff001fef2a = t582;
    *(uint8_t*)0x7fff001fef29 = t583;
    *(uint64_t*)0x7fff001fef28 = v7757;

    // 0x14060d5b2: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t584;
    *(uint8_t*)0x7fff001fef36 = t585;
    *(uint8_t*)0x7fff001fef35 = t586;
    *(uint8_t*)0x7fff001fef34 = t587;
    *(uint8_t*)0x7fff001fef33 = t588;
    *(uint8_t*)0x7fff001fef32 = t589;
    *(uint8_t*)0x7fff001fef31 = t590;
    *(uint64_t*)0x7fff001fef30 = v7842;

    // 0x14060d5da: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t591;
    *(uint8_t*)0x7fff001fef46 = t592;
    *(uint8_t*)0x7fff001fef45 = t593;
    *(uint8_t*)0x7fff001fef44 = t594;
    *(uint8_t*)0x7fff001fef43 = t595;
    *(uint8_t*)0x7fff001fef42 = t596;
    *(uint8_t*)0x7fff001fef41 = t597;
    *(uint64_t*)0x7fff001fef40 = v7885;

    // 0x14060d5f0: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t598;
    *(uint8_t*)0x7fff001fef9e = t599;
    *(uint8_t*)0x7fff001fef9d = t600;
    *(uint8_t*)0x7fff001fef9c = t601;
    *(uint8_t*)0x7fff001fef9b = t602;
    *(uint8_t*)0x7fff001fef9a = t603;
    *(uint8_t*)0x7fff001fef99 = t604;
    *(uint64_t*)0x7fff001fef98 = v7918;

    // 0x14060d65f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t605;
    *(uint8_t*)0x7fff001fefb6 = t606;
    *(uint8_t*)0x7fff001fefb5 = t607;
    *(uint8_t*)0x7fff001fefb4 = t608;
    *(uint8_t*)0x7fff001fefb3 = t609;
    *(uint8_t*)0x7fff001fefb2 = t610;
    *(uint8_t*)0x7fff001fefb1 = t611;
    *(uint64_t*)0x7fff001fefb0 = v8062;

    // 0x14060d671: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xa6;
    *(uint8_t*)0x7fff001fefde = 0x87;
    *(uint8_t*)0x7fff001fefdd = 0x65;
    *(uint8_t*)0x7fff001fefdc = 0x4e;
    *(uint8_t*)0x7fff001fefdb = 0x28;
    *(uint8_t*)0x7fff001fefda = 0xbd;
    *(uint8_t*)0x7fff001fefd9 = 0x71;
    *(uint64_t*)0x7fff001fefd8 = v8081;

    // 0x14060d691: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x65;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0xe3;
    *(uint8_t*)0x7fff001fefe4 = 0x74;
    *(uint8_t*)0x7fff001fefe3 = 0x8;
    *(uint8_t*)0x7fff001fefe2 = 0x12;
    *(uint8_t*)0x7fff001fefe1 = 0x8b;
    *(uint64_t*)0x7fff001fefe0 = v8104;

    // 0x1403b63f2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x63;
    *(uint64_t*)0x7fff001fee38 = 0x1403b63f7;

    // 0x1403b63ff: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1403b6403;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;
```
