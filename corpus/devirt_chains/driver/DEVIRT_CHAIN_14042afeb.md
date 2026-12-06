# Devirtualized pseudocode — chain driver_14042afeb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042afeb` |
| seed | `0xde33ddab308a3544` |
| insns_emulated | `3765` |
| expected_insns | `1074` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x540a93c084095ee2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1035 |
| raw mem_writes | 6466 |
| stmts after lifting | 2393 |
| constant-only writes before fold | 1207 |
| constant-only writes after fold  | 1207 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 586 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x540a93c084094a9a
   rcx = 0x86bfd8adfb17d631
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x540a93c084095ee4
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v3080 + v3027)
    t4 = (v3106 - v3087)
    t5 = (v3066 + v3108)
    t6 = (v3068 + v3108)
    t7 = (v3165 - v2863)
    t8 = (v3223 - v2863)
    t9 = (v3225 + v3216)
   t10 = (v3233 - v3261)
   t11 = (v3273 + v3265)
   t12 = (v3261 + v2863)
   t13 = (v2863 - v3027)
   t14 = (v3328 - v3310)
   t15 = (v3344 + v3336)
   t16 = (v3310 + v3027)
   t17 = (v3358 + v3354)
   t18 = (v4041 ^ v4039)
   t19 = (v4043 * v4039)
   t20 = (v4054 >> 0x3c)
   t21 = (v4063 >> 0x20)
   t22 = (v4065 >> (zext<64>(extract<7:0>(v4056)) & 0x3f))
   t23 = (v4081 ^ v4079)
   t24 = (v4083 * v4079)
   t25 = (v4094 >> 0x3c)
   t26 = (v4103 >> 0x20)
   t27 = (v4105 >> (zext<64>(extract<7:0>(v4096)) & 0x3f))
   t28 = (v4072 ^ v4050)
   t29 = (v4119 * v4039)
   t30 = (v4112 ^ v4090)
   t31 = (v4130 * v4079)
   t32 = (v4126 ^ v4137)
   t33 = (v4148 ^ v4141)
   t34 = (v4159 ^ v4157)
   t35 = (v4161 * v4157)
   t36 = (v4172 >> 0x3c)
   t37 = (v4181 >> 0x20)
   t38 = (v4183 >> (zext<64>(extract<7:0>(v4174)) & 0x3f))
   t39 = (v4190 ^ v4168)
   t40 = (v4197 * v4157)
   t41 = (v4204 ^ v4137)
   t42 = (v4215 ^ v4208)
   t43 = (v4226 ^ v4224)
   t44 = (v4239 * v4224)
   t45 = (v4250 >> 0x3c)
   t46 = (v4259 >> 0x20)
   t47 = (v4261 >> (zext<64>(extract<7:0>(v4252)) & 0x3f))
   t48 = (v4217 | v4150)
   t49 = (v4268 ^ v4246)
   t50 = (v4282 * v4224)
   t51 = (v4289 ^ v4137)
   t52 = (v4300 ^ v4293)
   t53 = (v4302 | v4275)
   t54 = concat(0x0, ((v4361 == 1) ? 0x1 : 0x0))
   t55 = (v3167 ^ v4365)
   t56 = (v4367 * v4365)
   t57 = (v4378 >> 0x3c)
   t58 = (v4387 >> 0x20)
   t59 = (v4389 >> (zext<64>(extract<7:0>(v4380)) & 0x3f))
   t60 = zext<?>(v4403)
   t61 = (v4396 ^ v4374)
   t62 = (v4422 * v4365)
   t63 = (v4429 ^ v4137)
   t64 = (v4433 - v4440)
   t65 = (v4456 + v4448)
   t66 = (v4470 ^ v4466)
   t67 = (v4472 * v4466)
   t68 = (v4483 >> 0x3c)
   t69 = (v4492 >> 0x20)
   t70 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t71 = (v4458 * v4404)
   t72 = (v4508 + v4440)
   t73 = (v4501 ^ v4479)
   t74 = (v4520 * v4466)
   t75 = (v4533 ^ v4531)
   t76 = (v4535 * v4531)
   t77 = (v4546 >> 0x3c)
   t78 = (v4555 >> 0x20)
   t79 = (v4557 >> (zext<64>(extract<7:0>(v4548)) & 0x3f))
   t80 = (v4564 ^ v4542)
   t81 = (v4571 * v4531)
   t82 = (v4578 ^ v4527)
   t83 = (v4591 ^ v4589)
   t84 = (v4595 * v4589)
   t85 = (v4606 >> 0x3c)
   t86 = (v4615 >> 0x20)
   t87 = (v4617 >> (zext<64>(extract<7:0>(v4608)) & 0x3f))
   t88 = (v4631 ^ v4582)
   t89 = (v4624 ^ v4602)
   t90 = (v4640 * v4589)
   t91 = (v4647 ^ v4527)
   t92 = (v4658 ^ v4651)
   t93 = (v4680 - v4512)
   t94 = (v4660 | v4633)
   t95 = concat(0x0, ((v4712 == 1) ? 0x1 : 0x0))
   t96 = concat(0x0, (((v4712 == 1) ? 0x1 : 0x0) & 0x1))
   t97 = (v4725 ^ v4723)
   t98 = (v4727 * v4723)
   t99 = (v4738 >> 0x3c)
  t100 = (v4747 >> 0x20)
  t101 = (v4749 >> (zext<64>(extract<7:0>(v4740)) & 0x3f))
  t102 = (v4756 ^ v4734)
  t103 = (v4763 * v4723)
  t104 = (v4770 ^ v4527)
  t105 = concat(0x0, ((v4789 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v4796)
  t107 = zext<?>(v4799)
  t108 = (v4820 ^ v4818)
  t109 = (v4822 * v4818)
  t110 = (v4833 >> 0x3c)
  t111 = (v4842 >> 0x20)
  t112 = (v4844 >> (zext<64>(extract<7:0>(v4835)) & 0x3f))
  t113 = (v4851 ^ v4829)
  t114 = (v4858 * v4818)
  t115 = (v4865 ^ v4527)
  t116 = (v4869 - v4512)
  t117 = (v4876 - v4703)
  t118 = (v4892 + v4884)
  t119 = (v4894 * v4800)
  t120 = (v4703 + v5089)
  t121 = (v5102 + v4512)
  t122 = (v5112 - v5104)
  t123 = (v5302 - v4512)
  t124 = (v5309 - v4703)
  t125 = (v5317 - v5089)
  t126 = (v5325 - v5135)
  t127 = (v5341 + v5333)
  t128 = (v5104 + v2792)
  t129 = (v5351 + v5135)
  t130 = (v5367 + v5359)
  t131 = (v5440 - v5442)
  t132 = (v5976 - v5994)
  t133 = (v6040 - v6019)
  t134 = (v6059 - v5994)
  t135 = (v6061 + v6052)
  t136 = (v6077 * v4404)
  t137 = (v6069 - v6079)
  t138 = (v6083 - v6027)
  t139 = (v6112 + v6104)
  t140 = (v6042 - v6091)
  t141 = (v6137 - v6122)
  t142 = (v6153 * v4800)
  t143 = (v6669 + v6671)
  t144 = (v6673 + v6675)
  t145 = (v6677 + v6685)
  t146 = (v6695 - v6687)
  t147 = (v6705 + v6675)
  t148 = (v6707 + v6669)
  t149 = (v6697 - v6723)
  t150 = (v6715 + v6723)
  t151 = (v6733 + v6685)
  t152 = (v6741 + v6751)
  t153 = (v6796 * v6814)
  t154 = (v6822 - v6829)
  t155 = (v6831 - v6816)
  t156 = (v6847 + v6839)
  t157 = (v6857 + v3167)
  t158 = (v6867 + v6829)
  t159 = (v6894 - v6816)
  t160 = (v6896 - v6890)
  t161 = (v6859 - v6816)
  t162 = (v6912 - v6890)
  t163 = (v6816 + v6869)
  t164 = (v6928 + v6890)
  t165 = (v6904 * v4800)
  t166 = (v6920 - v6944)
  t167 = (v6936 + v6944)
  t168 = (v6956 + v6964)
  t169 = zext<?>(v6990)
  t170 = zext<?>(v7009)
  t171 = zext<?>(v7019)
  t172 = zext<?>(v7028)
  t173 = zext<?>(v7033)
  t174 = zext<?>(v7041)
  t175 = zext<?>(v7049)
  t176 = (v7057 >> 0x18)
  t177 = zext<?>(v7066)
  t178 = zext<?>(v7069)
  t179 = concat(0x0, (((~(v7088) & ~(v7092)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v7115)
  t181 = zext<?>(v7124)
  t182 = concat(0x0, (((~(v7150) & ~(v7154)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v7160)
  t184 = zext<?>(v7170)
  t185 = zext<?>(v7181)
  t186 = zext<?>(v7190)
  t187 = (v7191 << 0x18)
  t188 = (v7050 | v7201)
  t189 = zext<?>(v7215)
  t190 = zext<?>(v7223)
  t191 = (v6986 >> 0x30)
  t192 = concat(0x0, (((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v7257)
  t194 = zext<?>(v7266)
  t195 = concat(0x0, ((v7289 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7293)
  t197 = zext<?>(v7301)
  t198 = zext<?>(v7309)
  t199 = zext<?>(v7312)
  t200 = zext<?>(v7322)
  t201 = zext<?>(v7331)
  t202 = concat(0x0, ((v7354 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v7358)
  t204 = concat(0x0, (((~(v7375) & ~(v7379)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v7389)
  t206 = zext<?>(v7398)
  t207 = zext<?>(v7407)
  t208 = zext<?>(v7415)
  t209 = zext<?>(v7424)
  t210 = zext<?>(v7441)
  t211 = (v7208 & v7450)
  t212 = (v7442 << 0x30)
  t213 = (v7452 | v7459)
  t214 = (v7473 - v7466)
  t215 = (v7483 * v6796)
  t216 = (v7487 + v7466)
  t217 = (v7493 - v7500)
  t218 = (v7510 + v7502)
  t219 = (v7487 + v7520)
  t220 = (v7485 - v7524)
  t221 = (v7532 * v7606)
  t222 = (v7500 + v7520)
  t223 = (v7612 + v7608)
  t224 = (v7689 - v7500)
  t225 = (v7727 - v7520)
  t226 = (v7735 - v7608)
  t227 = (v7753 + v7614)
  t228 = (v7778 | v7606)
  t229 = (v7780 | v7789)
  t230 = (v7802 * v7791)
  t231 = (v7814 - v7810)
  t232 = (v7830 + v7810)
  t233 = (v7834 + v7800)
  t234 = (v7791 | v7861)
  t235 = (v7879 * v7872)
  t236 = (v7881 + v6869)
  t237 = (v7904 - v7466)
  t238 = (v7906 * v7872)
  t239 = (v7914 + v7466)
  t240 = (v7948 - v7946)
  t241 = (v7958 * v7950)
  t242 = (v7946 + v7960)
  t243 = (v7939 - v7964)
  t244 = (v7982 + v7972)
  t245 = (v7960 + v7992)
  t246 = (v7950 - v7996)
  t247 = (v8004 * v7787)
  t248 = -(v7980)
  t249 = (v8018 - v7992)
  t250 = (v8026 - v8012)
  t251 = (v7992 + v7980)
  t252 = (v8046 + v8012)
  t253 = (v8054 + v8042)
  t254 = (v8161 * v4404)
  t255 = (v8151 - v8169)
  t256 = (v8181 + v8173)
  t257 = (v8173 - v8191)
  t258 = (v8203 + v8195)
  t259 = (v8205 * v7787)
  t260 = (v8195 - v8213)
  t261 = (v8225 + v8217)
  t262 = (v8217 - v8235)
  t263 = (v8247 + v8239)
  t264 = (v8269 + v8169)
  t265 = (v8277 + v8191)
  t266 = (v8285 + v8213)
  t267 = (v8293 + v8235)
  t268 = (v8317 + v8309)
  t269 = (v8319 + v5381)
  t270 = (v8501 * v8499)
  t271 = (v8507 >> 0x20)
  t272 = (v8516 >> 0x3c)
  t273 = (v8509 >> (zext<64>(extract<7:0>(v8518)) & 0x3f))
  t274 = (v8525 ^ v8503)
  t275 = (v8534 * v8499)
  t276 = (v8541 ^ v8417)
  t277 = (v8497 << 0x1a)
  t278 = (v8552 | v8391)
  t279 = (v8579 * v8545)
  t280 = (v8585 ^ v8417)
  t281 = (v8587 ^ v8581)
  t282 = (v8545 * v8532)
  t283 = (v8605 - v8601)
  t284 = extract<63:56>(v2048)
  t285 = extract<55:48>(v2048)
  t286 = extract<47:40>(v2048)
  t287 = extract<39:32>(v2048)
  t288 = extract<31:24>(v2048)
  t289 = extract<23:16>(v2048)
  t290 = extract<15:8>(v2048)
  t291 = extract<63:56>(v2050)
  t292 = extract<55:48>(v2050)
  t293 = extract<47:40>(v2050)
  t294 = extract<39:32>(v2050)
  t295 = extract<31:24>(v2050)
  t296 = extract<23:16>(v2050)
  t297 = extract<15:8>(v2050)
  t298 = extract<63:56>(v2054)
  t299 = extract<55:48>(v2054)
  t300 = extract<47:40>(v2054)
  t301 = extract<39:32>(v2054)
  t302 = extract<31:24>(v2054)
  t303 = extract<23:16>(v2054)
  t304 = extract<15:8>(v2054)
  t305 = extract<63:56>(v2058)
  t306 = extract<55:48>(v2058)
  t307 = extract<47:40>(v2058)
  t308 = extract<39:32>(v2058)
  t309 = extract<31:24>(v2058)
  t310 = extract<23:16>(v2058)
  t311 = extract<15:8>(v2058)
  t312 = extract<63:56>(v2056)
  t313 = extract<55:48>(v2056)
  t314 = extract<47:40>(v2056)
  t315 = extract<39:32>(v2056)
  t316 = extract<31:24>(v2056)
  t317 = extract<23:16>(v2056)
  t318 = extract<15:8>(v2056)
  t319 = extract<63:56>(v2051)
  t320 = extract<55:48>(v2051)
  t321 = extract<47:40>(v2051)
  t322 = extract<39:32>(v2051)
  t323 = extract<31:24>(v2051)
  t324 = extract<23:16>(v2051)
  t325 = extract<15:8>(v2051)
  t326 = extract<63:56>(v2053)
  t327 = extract<55:48>(v2053)
  t328 = extract<47:40>(v2053)
  t329 = extract<39:32>(v2053)
  t330 = extract<31:24>(v2053)
  t331 = extract<23:16>(v2053)
  t332 = extract<15:8>(v2053)
  t333 = extract<63:56>(v2055)
  t334 = extract<55:48>(v2055)
  t335 = extract<47:40>(v2055)
  t336 = extract<39:32>(v2055)
  t337 = extract<31:24>(v2055)
  t338 = extract<23:16>(v2055)
  t339 = extract<15:8>(v2055)
  t340 = extract<63:56>(v2057)
  t341 = extract<55:48>(v2057)
  t342 = extract<47:40>(v2057)
  t343 = extract<39:32>(v2057)
  t344 = extract<31:24>(v2057)
  t345 = extract<23:16>(v2057)
  t346 = extract<15:8>(v2057)
  t347 = extract<63:56>(v2403)
  t348 = extract<55:48>(v2403)
  t349 = extract<47:40>(v2403)
  t350 = extract<39:32>(v2403)
  t351 = extract<31:24>(v2403)
  t352 = extract<23:16>(v2403)
  t353 = extract<15:8>(v2403)
  t354 = extract<63:56>(v2059)
  t355 = extract<55:48>(v2059)
  t356 = extract<47:40>(v2059)
  t357 = extract<39:32>(v2059)
  t358 = extract<31:24>(v2059)
  t359 = extract<23:16>(v2059)
  t360 = extract<15:8>(v2059)
  t361 = extract<63:56>(v2049)
  t362 = extract<55:48>(v2049)
  t363 = extract<47:40>(v2049)
  t364 = extract<39:32>(v2049)
  t365 = extract<31:24>(v2049)
  t366 = extract<23:16>(v2049)
  t367 = extract<15:8>(v2049)
  t368 = extract<63:56>(v2805)
  t369 = extract<55:48>(v2805)
  t370 = extract<47:40>(v2805)
  t371 = extract<39:32>(v2805)
  t372 = extract<31:24>(v2805)
  t373 = extract<23:16>(v2805)
  t374 = extract<15:8>(v2805)
  t375 = extract<63:56>(v2988)
  t376 = extract<55:48>(v2988)
  t377 = extract<47:40>(v2988)
  t378 = extract<39:32>(v2988)
  t379 = extract<31:24>(v2988)
  t380 = extract<23:16>(v2988)
  t381 = extract<15:8>(v2988)
  t382 = extract<63:56>(v3014)
  t383 = extract<55:48>(v3014)
  t384 = extract<47:40>(v3014)
  t385 = extract<39:32>(v3014)
  t386 = extract<31:24>(v3014)
  t387 = extract<23:16>(v3014)
  t388 = extract<15:8>(v3014)
  t389 = extract<63:56>(v3029)
  t390 = extract<55:48>(v3029)
  t391 = extract<47:40>(v3029)
  t392 = extract<39:32>(v3029)
  t393 = extract<31:24>(v3029)
  t394 = extract<23:16>(v3029)
  t395 = extract<15:8>(v3029)
  t396 = extract<63:56>(v3042)
  t397 = extract<55:48>(v3042)
  t398 = extract<47:40>(v3042)
  t399 = extract<39:32>(v3042)
  t400 = extract<31:24>(v3042)
  t401 = extract<23:16>(v3042)
  t402 = extract<15:8>(v3042)
  t403 = extract<63:56>(v3087)
  t404 = extract<55:48>(v3087)
  t405 = extract<47:40>(v3087)
  t406 = extract<39:32>(v3087)
  t407 = extract<31:24>(v3087)
  t408 = extract<23:16>(v3087)
  t409 = extract<15:8>(v3087)
  t410 = extract<63:56>(v3108)
  t411 = extract<55:48>(v3108)
  t412 = extract<47:40>(v3108)
  t413 = extract<39:32>(v3108)
  t414 = extract<31:24>(v3108)
  t415 = extract<23:16>(v3108)
  t416 = extract<15:8>(v3108)
  t417 = extract<63:56>(v3127)
  t418 = extract<55:48>(v3127)
  t419 = extract<47:40>(v3127)
  t420 = extract<39:32>(v3127)
  t421 = extract<31:24>(v3127)
  t422 = extract<23:16>(v3127)
  t423 = extract<15:8>(v3127)
  t424 = extract<63:56>(v3146)
  t425 = extract<55:48>(v3146)
  t426 = extract<47:40>(v3146)
  t427 = extract<39:32>(v3146)
  t428 = extract<31:24>(v3146)
  t429 = extract<23:16>(v3146)
  t430 = extract<15:8>(v3146)
  t431 = extract<63:56>(v3027)
  t432 = extract<55:48>(v3027)
  t433 = extract<47:40>(v3027)
  t434 = extract<39:32>(v3027)
  t435 = extract<31:24>(v3027)
  t436 = extract<23:16>(v3027)
  t437 = extract<15:8>(v3027)
  t438 = extract<63:56>(v3366)
  t439 = extract<55:48>(v3366)
  t440 = extract<47:40>(v3366)
  t441 = extract<39:32>(v3366)
  t442 = extract<31:24>(v3366)
  t443 = extract<23:16>(v3366)
  t444 = extract<15:8>(v3366)
  t445 = extract<63:56>(v3167)
  t446 = extract<55:48>(v3167)
  t447 = extract<47:40>(v3167)
  t448 = extract<39:32>(v3167)
  t449 = extract<31:24>(v3167)
  t450 = extract<23:16>(v3167)
  t451 = extract<15:8>(v3167)
  t452 = (extract<31:0>(v4363) & 0x1)
  t453 = extract<63:56>(v4404)
  t454 = extract<55:48>(v4404)
  t455 = extract<47:40>(v4404)
  t456 = extract<39:32>(v4404)
  t457 = extract<31:24>(v4403)
  t458 = extract<23:16>(v4403)
  t459 = extract<15:8>(v4403)
  t460 = (v4774 - v4781)
  t461 = (((v4712 == 1) ? 0x1 : 0x0) & 0x1)
  t462 = zext<?>(v4795)
  t463 = (extract<31:0>(v4793) & v4796)
  t464 = extract<63:56>(v4800)
  t465 = extract<55:48>(v4800)
  t466 = extract<47:40>(v4800)
  t467 = extract<39:32>(v4800)
  t468 = extract<31:24>(v4799)
  t469 = extract<23:16>(v4799)
  t470 = extract<15:8>(v4799)
  t471 = extract<63:56>(v5381)
  t472 = extract<55:48>(v5381)
  t473 = extract<47:40>(v5381)
  t474 = extract<39:32>(v5381)
  t475 = extract<31:24>(v5381)
  t476 = extract<23:16>(v5381)
  t477 = extract<15:8>(v5381)
  t478 = extract<63:56>(v5444)
  t479 = extract<55:48>(v5444)
  t480 = extract<47:40>(v5444)
  t481 = extract<39:32>(v5444)
  t482 = extract<31:24>(v5444)
  t483 = extract<23:16>(v5444)
  t484 = extract<15:8>(v5444)
  t485 = extract<63:56>(v5994)
  t486 = extract<55:48>(v5994)
  t487 = extract<47:40>(v5994)
  t488 = extract<39:32>(v5994)
  t489 = extract<31:24>(v5994)
  t490 = extract<23:16>(v5994)
  t491 = extract<15:8>(v5994)
  t492 = extract<63:56>(v6015)
  t493 = extract<55:48>(v6015)
  t494 = extract<47:40>(v6015)
  t495 = extract<39:32>(v6015)
  t496 = extract<31:24>(v6015)
  t497 = extract<23:16>(v6015)
  t498 = extract<15:8>(v6015)
  t499 = extract<63:56>(v6079)
  t500 = extract<55:48>(v6079)
  t501 = extract<47:40>(v6079)
  t502 = extract<39:32>(v6079)
  t503 = extract<31:24>(v6079)
  t504 = extract<23:16>(v6079)
  t505 = extract<15:8>(v6079)
  t506 = extract<63:56>(v6122)
  t507 = extract<55:48>(v6122)
  t508 = extract<47:40>(v6122)
  t509 = extract<39:32>(v6122)
  t510 = extract<31:24>(v6122)
  t511 = extract<23:16>(v6122)
  t512 = extract<15:8>(v6122)
  t513 = extract<63:56>(v6309)
  t514 = extract<55:48>(v6309)
  t515 = extract<47:40>(v6309)
  t516 = extract<39:32>(v6309)
  t517 = extract<31:24>(v6309)
  t518 = extract<23:16>(v6309)
  t519 = extract<15:8>(v6309)
  t520 = extract<63:56>(v6432)
  t521 = extract<55:48>(v6432)
  t522 = extract<47:40>(v6432)
  t523 = extract<39:32>(v6432)
  t524 = extract<31:24>(v6432)
  t525 = extract<23:16>(v6432)
  t526 = extract<15:8>(v6432)
  t527 = extract<63:56>(v6755)
  t528 = extract<55:48>(v6755)
  t529 = extract<47:40>(v6755)
  t530 = extract<39:32>(v6755)
  t531 = extract<31:24>(v6755)
  t532 = extract<23:16>(v6755)
  t533 = extract<15:8>(v6755)
  t534 = extract<63:56>(v6796)
  t535 = extract<55:48>(v6796)
  t536 = extract<47:40>(v6796)
  t537 = extract<39:32>(v6796)
  t538 = extract<63:56>(v6869)
  t539 = extract<55:48>(v6869)
  t540 = extract<47:40>(v6869)
  t541 = extract<39:32>(v6869)
  t542 = extract<31:24>(v6869)
  t543 = extract<23:16>(v6869)
  t544 = extract<15:8>(v6869)
  t545 = (0xff8c87a2 + extract<31:0>(v6986))
  t546 = (0xff8c87a2 | extract<31:0>(v6986))
  t547 = (v6990 - v7009)
  t548 = extract<31:0>(v6986)
  t549 = (v7028 & 0xffffff)
  t550 = (v6990 & 0xffffff)
  t551 = (v7019 & 0xffffff)
  t552 = extract<31:0>(v7059)
  t553 = (v7066 & 0xffffff)
  t554 = (v7033 - v7041)
  t555 = (v7115 + extract<31:0>(v7094))
  t556 = (v7049 - v7041)
  t557 = (0xffbc8397 | extract<31:0>(v7059))
  t558 = (v7124 + 0xffbc8397)
  t559 = (v7170 - extract<31:0>(v7156))
  t560 = (v7181 - v7160)
  t561 = (v7170 & 0xffffff)
  t562 = (v7190 & 0xffffff)
  t563 = (v7069 - v7215)
  t564 = extract<31:0>(v7094)
  t565 = (v7257 & 0xffffff)
  t566 = (v7266 - 0x437c69)
  t567 = (extract<31:0>(v7291) & extract<31:0>(v7094))
  t568 = (v7293 | extract<31:0>(v7253))
  t569 = extract<31:0>(v7231)
  t570 = (v7309 | 0x7e01)
  t571 = (v7160 + extract<31:0>(v7156))
  t572 = -(v7322)
  t573 = (v7331 & 0xffffff)
  t574 = (extract<31:0>(v7356) & extract<31:0>(v7156))
  t575 = (v7223 - v7215)
  t576 = (v7389 + 0x7e01)
  t577 = (extract<31:0>(v7387) | v7358)
  t578 = (v7407 + v7312)
  t579 = (v7398 + v7301)
  t580 = (v7424 - v7415)
  t581 = extract<63:56>(v7648)
  t582 = extract<55:48>(v7648)
  t583 = extract<47:40>(v7648)
  t584 = extract<39:32>(v7648)
  t585 = extract<31:24>(v7648)
  t586 = extract<23:16>(v7648)
  t587 = extract<15:8>(v7648)
  t588 = extract<63:56>(v7663)
  t589 = extract<55:48>(v7663)
  t590 = extract<47:40>(v7663)
  t591 = extract<39:32>(v7663)
  t592 = extract<31:24>(v7663)
  t593 = extract<23:16>(v7663)
  t594 = extract<15:8>(v7663)
  t595 = extract<63:56>(v6968)
  t596 = extract<55:48>(v6968)
  t597 = extract<47:40>(v6968)
  t598 = extract<39:32>(v6968)
  t599 = extract<31:24>(v6968)
  t600 = extract<23:16>(v6968)
  t601 = extract<15:8>(v6968)
  t602 = extract<63:56>(v7757)
  t603 = extract<55:48>(v7757)
  t604 = extract<47:40>(v7757)
  t605 = extract<39:32>(v7757)
  t606 = extract<31:24>(v7757)
  t607 = extract<23:16>(v7757)
  t608 = extract<15:8>(v7757)
  t609 = extract<63:56>(v7842)
  t610 = extract<55:48>(v7842)
  t611 = extract<47:40>(v7842)
  t612 = extract<39:32>(v7842)
  t613 = extract<31:24>(v7842)
  t614 = extract<23:16>(v7842)
  t615 = extract<15:8>(v7842)
  t616 = extract<63:56>(v7885)
  t617 = extract<55:48>(v7885)
  t618 = extract<47:40>(v7885)
  t619 = extract<39:32>(v7885)
  t620 = extract<31:24>(v7885)
  t621 = extract<23:16>(v7885)
  t622 = extract<15:8>(v7885)
  t623 = extract<63:56>(v7918)
  t624 = extract<55:48>(v7918)
  t625 = extract<47:40>(v7918)
  t626 = extract<39:32>(v7918)
  t627 = extract<31:24>(v7918)
  t628 = extract<23:16>(v7918)
  t629 = extract<15:8>(v7918)
  t630 = extract<63:56>(v8062)
  t631 = extract<55:48>(v8062)
  t632 = extract<47:40>(v8062)
  t633 = extract<39:32>(v8062)
  t634 = extract<31:24>(v8062)
  t635 = extract<23:16>(v8062)
  t636 = extract<15:8>(v8062)
  t637 = extract<63:56>(v8373)
  t638 = extract<55:48>(v8373)
  t639 = extract<47:40>(v8373)
  t640 = extract<39:32>(v8373)
  t641 = extract<31:24>(v8373)
  t642 = extract<23:16>(v8373)
  t643 = extract<15:8>(v8373)
  t644 = extract<63:56>(v8381)
  t645 = extract<55:48>(v8381)
  t646 = extract<47:40>(v8381)
  t647 = extract<39:32>(v8381)
  t648 = extract<31:24>(v8381)
  t649 = extract<23:16>(v8381)
  t650 = extract<15:8>(v8381)
  t651 = extract<63:56>(v8413)
  t652 = extract<55:48>(v8413)
  t653 = extract<47:40>(v8413)
  t654 = extract<39:32>(v8413)
  t655 = extract<31:24>(v8413)
  t656 = extract<23:16>(v8413)
  t657 = extract<15:8>(v8413)
  t658 = extract<63:56>(v8411)
  t659 = extract<55:48>(v8411)
  t660 = extract<47:40>(v8411)
  t661 = extract<39:32>(v8411)
  t662 = extract<31:24>(v8411)
  t663 = extract<23:16>(v8411)
  t664 = extract<15:8>(v8411)
  t665 = extract<63:56>(v8559)
  t666 = extract<55:48>(v8559)
  t667 = extract<47:40>(v8559)
  t668 = extract<39:32>(v8559)
  t669 = extract<31:24>(v8559)
  t670 = extract<23:16>(v8559)
  t671 = extract<15:8>(v8559)
  t672 = extract<7:0>(v8607)
  t673 = (0x2 * extract<7:0>(v8607))
  t674 = (0x3 * extract<7:0>(v8607))
  t675 = (0x4 * extract<7:0>(v8607))
  t676 = (0x5 * extract<7:0>(v8607))
  t677 = (0x6 * extract<7:0>(v8607))
  t678 = (0x7 * extract<7:0>(v8607))
  t679 = (0x8 * extract<7:0>(v8607))
  t680 = (0x9 * extract<7:0>(v8607))
  t681 = (0xa * extract<7:0>(v8607))
  t682 = (0xb * extract<7:0>(v8607))
  t683 = (0xc * extract<7:0>(v8607))
  t684 = (0xd * extract<7:0>(v8607))
  t685 = (0xe * extract<7:0>(v8607))
  t686 = (0xf * extract<7:0>(v8607))
  t687 = (0x10 * extract<7:0>(v8607))
  t688 = (0x11 * extract<7:0>(v8607))
  t689 = (0x12 * extract<7:0>(v8607))
  t690 = (0x13 * extract<7:0>(v8607))
  t691 = (0x14 * extract<7:0>(v8607))
  t692 = (0x15 * extract<7:0>(v8607))
  t693 = (0x16 * extract<7:0>(v8607))
  t694 = (0x17 * extract<7:0>(v8607))
  t695 = (0x18 * extract<7:0>(v8607))
  t696 = (0x19 * extract<7:0>(v8607))
  t697 = (0x1a * extract<7:0>(v8607))
  t698 = (0x1b * extract<7:0>(v8607))
  t699 = (0x1c * extract<7:0>(v8607))
  t700 = (0x1d * extract<7:0>(v8607))
  t701 = (0x1e * extract<7:0>(v8607))
  t702 = (0x1f * extract<7:0>(v8607))
  t703 = (0x20 * extract<7:0>(v8607))
  t704 = (0x21 * extract<7:0>(v8607))
  t705 = (0x22 * extract<7:0>(v8607))
  t706 = (0x23 * extract<7:0>(v8607))
  t707 = (0x24 * extract<7:0>(v8607))
  t708 = (0x25 * extract<7:0>(v8607))
  t709 = (0x26 * extract<7:0>(v8607))
  t710 = (0x27 * extract<7:0>(v8607))
  t711 = (0x28 * extract<7:0>(v8607))
  t712 = (0x29 * extract<7:0>(v8607))
  t713 = (0x2a * extract<7:0>(v8607))
  t714 = (0x2b * extract<7:0>(v8607))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f5f884: mov rax, qword ptr [r12]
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
    rbx = t2;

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
    rsi = t3;

    // 0x14060c761: sub rax, rsi
    rax = t4;

    // 0x14060c76b: add rcx, rax
    rcx = t5;

    // 0x14060c775: add r15, rax
    r15 = t6;

    // 0x14060c77f: mov r10, rdi
    r10 = v2923;

    // 0x14060c782: mov r12, rdi
    r12 = v2923;

    // 0x14060c785: sub r10, r8
    r10 = t7;

    // 0x14060c7a8: mov r15, r11
    r15 = v3078;

    // 0x14060c7be: mov r11, rdx
    r11 = v3027;

    // 0x14060c7c1: sub r11, r8
    r11 = t8;

    // 0x14060c7c4: add r11, r9
    r11 = t9;

    // 0x14060c7d2: imul r10, r9
    r10 = v3169;

    // 0x14060c7d6: sub r11, r10
    r11 = t10;

    // 0x14060c7e3: add rbx, r11
    rbx = t11;

    // 0x14060c7e6: add r10, r8
    r10 = t12;

    // 0x14060c7e9: imul rbx, r13
    rbx = v3275;

    // 0x14060c809: sub r8, rdx
    r8 = t13;

    // 0x14060c80c: sub r8, rax
    r8 = t14;

    // 0x14060c819: add r10, r8
    r10 = t15;

    // 0x14060c81c: imul r10, r9
    r10 = v3346;

    // 0x14060c820: add rax, rdx
    rax = t16;

    // 0x14060c823: add rax, r10
    rax = t17;

    // 0x14060c857: imul rax, rsi
    rax = v3413;

    // 0x14060c87b: imul r10, r14
    r10 = v3452;

    // 0x14060c8a6: imul r11, r13
    r11 = v3491;

    // 0x14060c8c1: mov r8, rbx
    r8 = v3295;

    // 0x14060c8c4: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2950;

    // 0x14060c8de: imul r10, r9
    r10 = v3569;

    // 0x14060c8ef: mov rdi, r15
    rdi = v3206;

    // 0x14060c918: imul r9, r13
    r9 = v3610;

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
    rbx = t18;

    // 0x14060ca76: imul rbx, r10
    rbx = t19;

    // 0x14060ca7a: mov rcx, rbx
    rcx = v4050;

    // 0x14060ca7d: shr rcx, 0x3c
    rcx = t20;

    // 0x14060ca81: mov r11, rbx
    r11 = v4050;

    // 0x14060ca84: shr r11, 0x20
    r11 = t21;

    // 0x14060ca88: shr r11, cl
    r11 = t22;

    // 0x14060ca95: mov r15, r12
    r15 = v3167;

    // 0x14060ca98: xor r15, r14
    r15 = t23;

    // 0x14060ca9b: imul r15, r14
    r15 = t24;

    // 0x14060ca9f: mov rcx, r15
    rcx = v4090;

    // 0x14060caa2: shr rcx, 0x3c
    rcx = t25;

    // 0x14060caa6: mov r9, r15
    r9 = v4090;

    // 0x14060caa9: shr r9, 0x20
    r9 = t26;

    // 0x14060caad: shr r9, cl
    r9 = t27;

    // 0x14060cab0: xor r11, rbx
    r11 = t28;

    // 0x14060cab3: imul r11, r10
    r11 = t29;

    // 0x14060cab7: xor r9, r15
    r9 = t30;

    // 0x14060caba: imul r9, r14
    r9 = t31;

    // 0x14060cabe: xor r11, r9
    r11 = t32;

    // 0x14060cacb: xor r10, r11
    r10 = t33;

    // 0x14060cad8: mov rbx, r12
    rbx = v3167;

    // 0x14060cadb: xor rbx, r11
    rbx = t34;

    // 0x14060cade: imul rbx, r11
    rbx = t35;

    // 0x14060cae2: mov rcx, rbx
    rcx = v4168;

    // 0x14060cae5: shr rcx, 0x3c
    rcx = t36;

    // 0x14060cae9: mov r14, rbx
    r14 = v4168;

    // 0x14060caec: shr r14, 0x20
    r14 = t37;

    // 0x14060caf0: shr r14, cl
    r14 = t38;

    // 0x14060caf3: xor r14, rbx
    r14 = t39;

    // 0x14060caf6: imul r14, r11
    r14 = t40;

    // 0x14060cafa: xor r14, r9
    r14 = t41;

    // 0x14060cb07: xor r11, r14
    r11 = t42;

    // 0x14060cb14: mov r14, r12
    r14 = v3167;

    // 0x14060cb1e: xor r14, rbx
    r14 = t43;

    // 0x14060cb21: imul r14, rbx
    r14 = t44;

    // 0x14060cb25: mov rcx, r14
    rcx = v4246;

    // 0x14060cb28: shr rcx, 0x3c
    rcx = t45;

    // 0x14060cb2c: mov r15, r14
    r15 = v4246;

    // 0x14060cb2f: shr r15, 0x20
    r15 = t46;

    // 0x14060cb33: shr r15, cl
    r15 = t47;

    // 0x14060cb36: or r11, r10
    r11 = t48;

    // 0x14060cb39: xor r15, r14
    r15 = t49;

    // 0x14060cb3c: imul r15, rbx
    r15 = t50;

    // 0x14060cb40: xor r15, r9
    r15 = t51;

    // 0x14060cb4d: xor rcx, r15
    rcx = t52;

    // 0x14060cb63: sub r10, r8
    r10 = v4322;

    // 0x14060cb70: imul r10, rax
    r10 = v4324;

    // 0x14060cb76: or rcx, r11
    rcx = t53;

    // 0x14060cb79: sete al
    rax = t54;

    // 0x14060cb86: xor r12, r11
    r12 = t55;

    // 0x14060cb89: imul r12, r11
    r12 = t56;

    // 0x14060cb8d: mov rcx, r12
    rcx = v4374;

    // 0x14060cb90: shr rcx, 0x3c
    rcx = t57;

    // 0x14060cb94: mov r14, r12
    r14 = v4374;

    // 0x14060cb97: shr r14, 0x20
    r14 = t58;

    // 0x14060cb9b: shr r14, cl
    r14 = t59;

    // 0x14060cb9e: and eax, esi
    rax = t60;

    // 0x14060cba4: xor r14, r12
    r14 = t61;

    // 0x14060cba7: imul r14, r11
    r14 = t62;

    // 0x14060cbab: xor r14, r9
    r14 = t63;

    // 0x14060cbae: add r10, r8
    r10 = v4345;

    // 0x14060cbb1: sub r14, r10
    r14 = t64;

    // 0x14060cbbe: add rsi, r14
    rsi = t65;

    // 0x14060cbcb: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3029;

    // 0x14060cbcf: mov r11, rbx
    r11 = v4468;

    // 0x14060cbd2: xor r11, r8
    r11 = t66;

    // 0x14060cbd5: imul r11, r8
    r11 = t67;

    // 0x14060cbd9: mov rcx, r11
    rcx = v4479;

    // 0x14060cbdc: shr rcx, 0x3c
    rcx = t68;

    // 0x14060cbe0: mov r9, r11
    r9 = v4479;

    // 0x14060cbe3: shr r9, 0x20
    r9 = t69;

    // 0x14060cbe7: shr r9, cl
    r9 = t70;

    // 0x14060cbea: imul rsi, rax
    rsi = t71;

    // 0x14060cbee: add rsi, r10
    rsi = t72;

    // 0x14060cbf1: xor r9, r11
    r9 = t73;

    // 0x14060cbf4: imul r9, r8
    r9 = t74;

    // 0x14060cc02: mov r11, rbx
    r11 = v4468;

    // 0x14060cc05: xor r11, r10
    r11 = t75;

    // 0x14060cc08: imul r11, r10
    r11 = t76;

    // 0x14060cc0c: mov rcx, r11
    rcx = v4542;

    // 0x14060cc0f: shr rcx, 0x3c
    rcx = t77;

    // 0x14060cc13: mov r8, r11
    r8 = v4542;

    // 0x14060cc16: shr r8, 0x20
    r8 = t78;

    // 0x14060cc1a: shr r8, cl
    r8 = t79;

    // 0x14060cc1d: xor r8, r11
    r8 = t80;

    // 0x14060cc20: imul r8, r10
    r8 = t81;

    // 0x14060cc24: xor r8, r9
    r8 = t82;

    // 0x14060cc31: mov r11, rbx
    r11 = v4468;

    // 0x14060cc34: mov rdx, rbx
    rdx = v4468;

    // 0x14060cc37: xor r11, r10
    r11 = t83;

    // 0x14060cc3a: imul r11, r10
    r11 = t84;

    // 0x14060cc3e: mov rcx, r11
    rcx = v4602;

    // 0x14060cc41: shr rcx, 0x3c
    rcx = t85;

    // 0x14060cc45: mov rbx, r11
    rbx = v4602;

    // 0x14060cc48: shr rbx, 0x20
    rbx = t86;

    // 0x14060cc4c: shr rbx, cl
    rbx = t87;

    // 0x14060cc59: xor rcx, r8
    rcx = t88;

    // 0x14060cc5c: xor rbx, r11
    rbx = t89;

    // 0x14060cc5f: imul rbx, r10
    rbx = t90;

    // 0x14060cc63: xor rbx, r9
    rbx = t91;

    // 0x14060cc70: xor r10, rbx
    r10 = t92;

    // 0x14060cc73: mov r11, qword ptr [rbp - 0x20]
    r11 = v2921;

    // 0x14060cc7d: mov r12, rdi
    r12 = v3590;

    // 0x14060cc8a: sub r8, rsi
    r8 = t93;

    // 0x14060cc94: imul r8, rax
    r8 = v4682;

    // 0x14060cc98: or r10, rcx
    r10 = t94;

    // 0x14060cc9b: sete bl
    rbx = t95;

    // 0x14060cc9e: and bl, r11b
    rbx = t96;

    // 0x14060ccab: mov r10, rdx
    r10 = v4593;

    // 0x14060ccae: xor r10, rdi
    r10 = t97;

    // 0x14060ccb1: imul r10, rdi
    r10 = t98;

    // 0x14060ccb5: mov rcx, r10
    rcx = v4734;

    // 0x14060ccb8: shr rcx, 0x3c
    rcx = t99;

    // 0x14060ccbc: mov r11, r10
    r11 = v4734;

    // 0x14060ccbf: shr r11, 0x20
    r11 = t100;

    // 0x14060ccc3: shr r11, cl
    r11 = t101;

    // 0x14060ccc6: xor r11, r10
    r11 = t102;

    // 0x14060ccc9: imul r11, rdi
    r11 = t103;

    // 0x14060cccd: xor r11, r9
    r11 = t104;

    // 0x14060cce2: sete al
    rax = t105;

    // 0x14060cce5: movzx ecx, bl
    rcx = t106;

    // 0x14060cce8: and eax, ecx
    rax = t107;

    // 0x14060ccf8: mov r10, rdx
    r10 = v4593;

    // 0x14060ccfb: xor r10, rdi
    r10 = t108;

    // 0x14060ccfe: imul r10, rdi
    r10 = t109;

    // 0x14060cd02: mov rcx, r10
    rcx = v4829;

    // 0x14060cd05: shr rcx, 0x3c
    rcx = t110;

    // 0x14060cd09: mov r11, r10
    r11 = v4829;

    // 0x14060cd0c: shr r11, 0x20
    r11 = t111;

    // 0x14060cd10: shr r11, cl
    r11 = t112;

    // 0x14060cd13: xor r11, r10
    r11 = t113;

    // 0x14060cd16: imul r11, rdi
    r11 = t114;

    // 0x14060cd1a: xor r11, r9
    r11 = t115;

    // 0x14060cd1d: sub r11, rsi
    r11 = t116;

    // 0x14060cd20: sub r11, r8
    r11 = t117;

    // 0x14060cd2d: add rdi, r11
    rdi = t118;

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
    rdi = t119;

    // 0x14060cde5: lea r10, [r8 + rdi]
    r10 = t120;

    // 0x14060cde9: add r10, rsi
    r10 = t121;

    // 0x14060cdf6: sub r11, r10
    r11 = t122;

    // 0x14060ce04: imul r11, rax
    r11 = v5114;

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
    r14 = t123;

    // 0x14060ce96: sub r14, r8
    r14 = t124;

    // 0x14060ce99: sub r14, rdi
    r14 = t125;

    // 0x14060ce9c: sub r14, r11
    r14 = t126;

    // 0x14060cea9: add rcx, r14
    rcx = t127;

    // 0x14060ceac: add r10, qword ptr [rbp - 0xb0]
    r10 = t128;

    // 0x14060ceb3: add r10, r11
    r10 = t129;

    // 0x14060cec0: add rax, r10
    rax = t130;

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
    rax = t131;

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
    rax = t132;

    // 0x14060d085: imul rax, qword ptr [rbp - 0xa0]
    rax = v5996;

    // 0x14060d08d: add rsi, rax
    rsi = v6015;

    // 0x14060d090: mov r8, rax
    r8 = v6015;

    // 0x14060d09a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5444;

    // 0x14060d09e: sub rdx, rsi
    rdx = t133;

    // 0x14060d0af: mov rax, qword ptr [rbp - 0x18]
    rax = v3027;

    // 0x14060d0b3: sub rax, rdi
    rax = t134;

    // 0x14060d0b6: add rax, rcx
    rax = t135;

    // 0x14060d0b9: mov rcx, rdx
    rcx = v6042;

    // 0x14060d0bc: imul rcx, qword ptr [rbp - 0x28]
    rcx = t136;

    // 0x14060d0c1: sub rax, rcx
    rax = t137;

    // 0x14060d0c4: mov rsi, rcx
    rsi = v6079;

    // 0x14060d0cb: sub rax, r8
    rax = t138;

    // 0x14060d0d8: add rcx, rax
    rcx = t139;

    // 0x14060d0db: imul rcx, qword ptr [rbp - 0x50]
    rcx = v6114;

    // 0x14060d0e7: sub rdx, rsi
    rdx = t140;

    // 0x14060d0ea: sub rdx, rcx
    rdx = t141;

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
    r13 = t142;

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
    rax = t143;

    // 0x14060d276: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5994;

    // 0x14060d27d: add rax, rdx
    rax = t144;

    // 0x14060d280: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6309;

    // 0x14060d284: add rax, rdi
    rax = t145;

    // 0x14060d287: mov rcx, r9
    rcx = v6662;

    // 0x14060d28a: sub rcx, rax
    rcx = t146;

    // 0x14060d28d: mov rax, r8
    rax = v6671;

    // 0x14060d290: add rax, rdx
    rax = t147;

    // 0x14060d293: add rax, rsi
    rax = t148;

    // 0x14060d296: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6122;

    // 0x14060d29d: sub rcx, rdx
    rcx = t149;

    // 0x14060d2a0: add rax, rdx
    rax = t150;

    // 0x14060d2a3: add rax, rdi
    rax = t151;

    // 0x14060d2a6: mov r11, qword ptr [rbp - 0x70]
    r11 = v6326;

    // 0x14060d2aa: imul rcx, r11
    rcx = v6725;

    // 0x14060d2ae: add rax, rcx
    rax = t152;

    // 0x14060d2b5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4678;

    // 0x14060d2c6: or rcx, qword ptr [rbp - 0x28]
    rcx = v4404;

    // 0x14060d2ce: mov r8, qword ptr [rbp - 0x150]
    r8 = v3127;

    // 0x14060d2d5: imul rcx, r8
    rcx = t153;

    // 0x14060d2e6: mov r10, qword ptr [rbp - 0x158]
    r10 = v3087;

    // 0x14060d2ed: sub rsi, r10
    rsi = t154;

    // 0x14060d2f0: sub rsi, rcx
    rsi = t155;

    // 0x14060d2fd: add rdx, rsi
    rdx = t156;

    // 0x14060d300: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3108;

    // 0x14060d307: add rdi, qword ptr [rbp - 0x130]
    rdi = t157;

    // 0x14060d318: add rbx, r10
    rbx = t158;

    // 0x14060d31f: mov r14, qword ptr [rbp - 0x50]
    r14 = v4690;

    // 0x14060d323: imul rdx, r14
    rdx = v6849;

    // 0x14060d327: mov rsi, r8
    rsi = v6814;

    // 0x14060d32a: sub rsi, rcx
    rsi = t159;

    // 0x14060d32d: sub rsi, rdx
    rsi = t160;

    // 0x14060d330: sub rdi, rcx
    rdi = t161;

    // 0x14060d333: sub rdi, rdx
    rdi = t162;

    // 0x14060d336: add rcx, rbx
    rcx = t163;

    // 0x14060d339: add rcx, rdx
    rcx = t164;

    // 0x14060d33c: imul rsi, qword ptr [rbp - 0x20]
    rsi = t165;

    // 0x14060d341: sub rdi, rsi
    rdi = t166;

    // 0x14060d344: add rcx, rsi
    rcx = t167;

    // 0x14060d347: imul rdi, r11
    rdi = v6948;

    // 0x14060d34b: add rcx, rdi
    rcx = t168;

    // 0x14060d34e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5579;

    // 0x14060d358: mov rax, qword ptr [rbp - 0x48]
    rax = v3029;

    // 0x14060d362: add r13d, eax
    r13 = t169;

    // 0x14060d365: add r13d, edx
    r13 = t169;

    // 0x14060d36b: or edx, eax
    rdx = t170;

    // 0x14060d36d: mov edi, r13d
    rdi = t169;

    // 0x14060d370: sub r13d, edx
    r13 = t171;

    // 0x14060d373: mov edx, eax
    rdx = t172;

    // 0x14060d37a: and edx, esi
    rdx = t173;

    // 0x14060d37c: and edi, esi
    rdi = t174;

    // 0x14060d37e: and r13d, esi
    r13 = t175;

    // 0x14060d381: mov r8, rax
    r8 = v6986;

    // 0x14060d384: shr r8, 0x18
    r8 = t176;

    // 0x14060d388: mov ebx, r8d
    rbx = t177;

    // 0x14060d38b: and ebx, esi
    rbx = t178;

    // 0x14060d397: seta sil
    rsi = t179;

    // 0x14060d3a5: mov r10, qword ptr [rbp - 0x148]
    r10 = v3519;

    // 0x14060d3ac: mov r11, qword ptr [rbp - 0x140]
    r11 = v3648;

    // 0x14060d3b7: mov r11, qword ptr [rbp - 0x110]
    r11 = v5622;

    // 0x14060d3be: add r11d, r8d
    r11 = t180;

    // 0x14060d3c1: add r11d, esi
    r11 = t181;

    // 0x14060d3c4: sub r11d, dword ptr [rbp - 0x58]
    r11 = t181;

    // 0x14060d3cd: seta dl
    rdx = t182;

    // 0x14060d3d0: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5681;

    // 0x14060d3d7: or r12d, r8d
    r12 = t183;

    // 0x14060d3df: add r11d, edi
    r11 = t184;

    // 0x14060d3e2: mov edi, r11d
    rdi = t184;

    // 0x14060d3e5: sub r11d, edx
    r11 = t185;

    // 0x14060d3e8: sub r11d, r12d
    r11 = t186;

    // 0x14060d3eb: mov r10d, r11d
    r10 = t186;

    // 0x14060d3ee: shl r11, 0x18
    r11 = t187;

    // 0x14060d3f2: or r13, r11
    r13 = t188;

    // 0x14060d3f5: and edi, r15d
    rdi = t189;

    // 0x14060d3f8: and r10d, r15d
    r10 = t190;

    // 0x14060d3fb: shr rax, 0x30
    rax = t191;

    // 0x14060d404: seta r11b
    r11 = t192;

    // 0x14060d408: mov rbx, qword ptr [rbp - 0x118]
    rbx = v5660;

    // 0x14060d40f: add ebx, esi
    rbx = t193;

    // 0x14060d411: and ebx, r15d
    rbx = t194;

    // 0x14060d414: mov r15, rbx
    r15 = v7267;

    // 0x14060d420: sete bl
    rbx = t195;

    // 0x14060d423: and ebx, esi
    rbx = t196;

    // 0x14060d425: or ebx, r11d
    rbx = t197;

    // 0x14060d428: mov esi, eax
    rsi = t198;

    // 0x14060d42a: or esi, dword ptr [rbp - 0xf0]
    rsi = t199;

    // 0x14060d430: mov r11, r12
    r11 = v7161;

    // 0x14060d433: add r11d, edx
    r11 = t200;

    // 0x14060d436: neg r11d
    r11 = t201;

    // 0x14060d439: mov r15, r11
    r15 = v7332;

    // 0x14060d446: sete r11b
    r11 = t202;

    // 0x14060d44a: and r11d, edx
    r11 = t203;

    // 0x14060d452: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5804;

    // 0x14060d459: mov r10, qword ptr [rbp - 0x100]
    r10 = v5901;

    // 0x14060d464: seta dl
    rdx = t204;

    // 0x14060d467: add edi, eax
    rdi = t205;

    // 0x14060d469: add edi, 0x7e01
    rdi = t206;

    // 0x14060d46f: or edx, r11d
    rdx = t207;

    // 0x14060d472: add edx, esi
    rdx = t208;

    // 0x14060d474: add edi, ebx
    rdi = t209;

    // 0x14060d476: sub edi, dword ptr [rbp - 0x64]
    rdi = t209;

    // 0x14060d479: sub edi, edx
    rdi = t210;

    // 0x14060d485: and r13, rdx
    r13 = t211;

    // 0x14060d488: shl rdi, 0x30
    rdi = t212;

    // 0x14060d48c: or r13, rdi
    r13 = t213;

    // 0x14060d48f: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2988;

    // 0x14060d496: sub rdx, r13
    rdx = t214;

    // 0x14060d499: mov rdi, rdx
    rdi = v7475;

    // 0x14060d49c: mov r15, rdx
    r15 = v7475;

    // 0x14060d49f: imul rdi, qword ptr [rbp - 0x10]
    rdi = t215;

    // 0x14060d4b2: lea rsi, [rdi + r13]
    rsi = t216;

    // 0x14060d4b6: sub r8, rsi
    r8 = t217;

    // 0x14060d4c3: add rdx, r8
    rdx = t218;

    // 0x14060d4c6: imul rdx, r14
    rdx = v7512;

    // 0x14060d4ca: add rdi, rdx
    rdi = t219;

    // 0x14060d4cd: sub r15, rdi
    r15 = t220;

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
    r15 = t221;

    // 0x14060d511: lea r8, [rsi + rdx]
    r8 = t222;

    // 0x14060d515: add r8, r15
    r8 = t223;

    // 0x14060d518: mov rbx, r10
    rbx = v7569;

    // 0x14060d52e: mov r10, qword ptr [rbp - 0x80]
    r10 = v5381;

    // 0x14060d532: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x14060d53d: mov r10, qword ptr [rbp - 0x18]
    r10 = v6755;

    // 0x14060d559: sub rdi, rsi
    rdi = t224;

    // 0x14060d560: add rdi, r14
    rdi = v7712;

    // 0x14060d563: sub rdi, rdx
    rdi = t225;

    // 0x14060d566: sub rdi, r15
    rdi = t226;

    // 0x14060d569: mov r14, qword ptr [rbp - 0x70]
    r14 = v6326;

    // 0x14060d56d: imul rdi, r14
    rdi = v7743;

    // 0x14060d571: add rdi, r8
    rdi = t227;

    // 0x14060d57c: mov r8, qword ptr [rbp - 0x50]
    r8 = v4690;

    // 0x14060d580: mov rcx, r8
    rcx = v7776;

    // 0x14060d583: or rcx, rax
    rcx = t228;

    // 0x14060d586: mov r10, rax
    r10 = v7606;

    // 0x14060d589: mov r15, qword ptr [rbp - 0x10]
    r15 = v6796;

    // 0x14060d58d: or rcx, r15
    rcx = t229;

    // 0x14060d590: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3001;

    // 0x14060d594: mov rax, qword ptr [rbp - 0x128]
    rax = v5976;

    // 0x14060d59e: imul rsi, rcx
    rsi = t230;

    // 0x14060d5a5: sub r9, rsi
    r9 = t231;

    // 0x14060d5a8: imul r9, r14
    r9 = v7822;

    // 0x14060d5ac: add r9, rsi
    r9 = t232;

    // 0x14060d5af: add r9, rax
    r9 = t233;

    // 0x14060d5ba: mov r11, qword ptr [rbp - 0x88]
    r11 = v5122;

    // 0x14060d5c1: or rcx, r11
    rcx = t234;

    // 0x14060d5c4: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5231;

    // 0x14060d5c8: or rcx, rbx
    rcx = v7863;

    // 0x14060d5cb: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3146;

    // 0x14060d5d2: imul rdx, rcx
    rdx = t235;

    // 0x14060d5d6: add rdx, qword ptr [rbp - 0x40]
    rdx = t236;

    // 0x14060d5e2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3029;

    // 0x14060d5e6: sub rdx, r13
    rdx = t237;

    // 0x14060d5e9: imul rdx, rcx
    rdx = t238;

    // 0x14060d5ed: add rdx, r13
    rdx = t239;

    // 0x14060d606: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3014;

    // 0x14060d60d: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3042;

    // 0x14060d614: sub rdi, rdx
    rdi = t240;

    // 0x14060d617: mov rax, r15
    rax = v7789;

    // 0x14060d61a: imul rax, rdi
    rax = t241;

    // 0x14060d61e: add rdx, rax
    rdx = t242;

    // 0x14060d621: sub rcx, rdx
    rcx = t243;

    // 0x14060d624: mov rsi, rdx
    rsi = v7964;

    // 0x14060d631: add rdx, rcx
    rdx = t244;

    // 0x14060d634: imul rdx, r8
    rdx = v7984;

    // 0x14060d638: add rax, rdx
    rax = t245;

    // 0x14060d63b: sub rdi, rax
    rdi = t246;

    // 0x14060d63e: imul rdi, r10
    rdi = t247;

    // 0x14060d642: mov rax, qword ptr [rbp - 0x90]
    rax = v3295;

    // 0x14060d649: sub rax, rsi
    rax = t248;

    // 0x14060d64c: sub rax, rdx
    rax = t249;

    // 0x14060d64f: sub rax, rdi
    rax = t250;

    // 0x14060d652: imul rax, r14
    rax = v8034;

    // 0x14060d656: add rdx, rsi
    rdx = t251;

    // 0x14060d659: add rdx, rdi
    rdx = t252;

    // 0x14060d65c: add rdx, rax
    rdx = t253;

    // 0x14060d6a3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4021;

    // 0x14060d6c6: add rcx, rdx
    rcx = v8137;

    // 0x14060d6c9: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v8139;

    // 0x14060d6e1: imul rsi, qword ptr [rbp - 0x28]
    rsi = t254;

    // 0x14060d6e6: sub rdx, rsi
    rdx = t255;

    // 0x14060d6f3: add rdi, rdx
    rdi = t256;

    // 0x14060d6f6: imul rdi, r8
    rdi = v8183;

    // 0x14060d6fa: sub rdx, rdi
    rdx = t257;

    // 0x14060d707: add r8, rdx
    r8 = t258;

    // 0x14060d70a: imul r8, r10
    r8 = t259;

    // 0x14060d70e: sub rdx, r8
    rdx = t260;

    // 0x14060d71b: add r9, rdx
    r9 = t261;

    // 0x14060d71e: imul r9, r11
    r9 = v8227;

    // 0x14060d722: sub rdx, r9
    rdx = t262;

    // 0x14060d72f: add r10, rdx
    r10 = t263;

    // 0x14060d736: add rax, qword ptr [rbp - 0xa8]
    rax = v2950;

    // 0x14060d740: add rax, rsi
    rax = t264;

    // 0x14060d743: add rax, rdi
    rax = t265;

    // 0x14060d746: add rax, r8
    rax = t266;

    // 0x14060d749: add rax, r9
    rax = t267;

    // 0x14060d74c: add rax, r10
    rax = v8301;

    // 0x14060d759: add rcx, rax
    rcx = t268;

    // 0x14060d75c: add rcx, qword ptr [rbp - 0x80]
    rcx = t269;

    // 0x14060d767: pop rbp
    rbp = v2057;

    // 0x140454c79: mov rsp, r12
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

    // 0x14000b5b3: mov rsi, r8
    rsi = v8367;

    // 0x14000b5b6: mov rax, rcx
    rax = v8361;

    // 0x14000b5b9: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b5c3: mov r10, rdx
    r10 = v8417;

    // 0x14000b5c6: imul r10, r8
    r10 = t270;

    // 0x14000b5ca: mov rbx, r10
    rbx = v8503;

    // 0x14000b5cd: shr rbx, 0x20
    rbx = t271;

    // 0x14000b5d1: mov rcx, r10
    rcx = v8503;

    // 0x14000b5d4: shr rcx, 0x3c
    rcx = t272;

    // 0x14000b5d8: shr rbx, cl
    rbx = t273;

    // 0x14000b5e5: xor rbx, r10
    rbx = t274;

    // 0x14000b5e8: imul rbx, r8
    rbx = t275;

    // 0x14000b5ec: xor rbx, rdx
    rbx = t276;

    // 0x14000b5ef: shl rax, 0x1a
    rax = t277;

    // 0x14000b5f3: or rax, r9
    rax = t278;

    // 0x14000b5f9: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000b60c: imul rax, rbx
    rax = t279;

    // 0x14000b61a: xor rdi, rdx
    rdi = t280;

    // 0x14000b61d: xor rdi, rax
    rdi = t281;

    // 0x14000b620: imul rbx, rcx
    rbx = t282;

    // 0x14000b62b: sub rax, rbx
    rax = t283;

    // 0x14000b62e: mov rcx, rdi
    rcx = v8594;

    // 0x14000b631: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t284;
    *(uint8_t*)0x7fff001fee4e = t285;
    *(uint8_t*)0x7fff001fee4d = t286;
    *(uint8_t*)0x7fff001fee4c = t287;
    *(uint8_t*)0x7fff001fee4b = t288;
    *(uint8_t*)0x7fff001fee4a = t289;
    *(uint8_t*)0x7fff001fee49 = t290;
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
    *(uint8_t*)0x7fff001fee77 = t291;
    *(uint8_t*)0x7fff001fee76 = t292;
    *(uint8_t*)0x7fff001fee75 = t293;
    *(uint8_t*)0x7fff001fee74 = t294;
    *(uint8_t*)0x7fff001fee73 = t295;
    *(uint8_t*)0x7fff001fee72 = t296;
    *(uint8_t*)0x7fff001fee71 = t297;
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
    *(uint8_t*)0x7fff001fee97 = t298;
    *(uint8_t*)0x7fff001fee96 = t299;
    *(uint8_t*)0x7fff001fee95 = t300;
    *(uint8_t*)0x7fff001fee94 = t301;
    *(uint8_t*)0x7fff001fee93 = t302;
    *(uint8_t*)0x7fff001fee92 = t303;
    *(uint8_t*)0x7fff001fee91 = t304;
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
    *(uint8_t*)0x7fff001feecf = t305;
    *(uint8_t*)0x7fff001feece = t306;
    *(uint8_t*)0x7fff001feecd = t307;
    *(uint8_t*)0x7fff001feecc = t308;
    *(uint8_t*)0x7fff001feecb = t309;
    *(uint8_t*)0x7fff001feeca = t310;
    *(uint8_t*)0x7fff001feec9 = t311;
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
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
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
    *(uint8_t*)0x7fff001fef2f = t319;
    *(uint8_t*)0x7fff001fef2e = t320;
    *(uint8_t*)0x7fff001fef2d = t321;
    *(uint8_t*)0x7fff001fef2c = t322;
    *(uint8_t*)0x7fff001fef2b = t323;
    *(uint8_t*)0x7fff001fef2a = t324;
    *(uint8_t*)0x7fff001fef29 = t325;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t326;
    *(uint8_t*)0x7fff001fef3e = t327;
    *(uint8_t*)0x7fff001fef3d = t328;
    *(uint8_t*)0x7fff001fef3c = t329;
    *(uint8_t*)0x7fff001fef3b = t330;
    *(uint8_t*)0x7fff001fef3a = t331;
    *(uint8_t*)0x7fff001fef39 = t332;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t333;
    *(uint8_t*)0x7fff001fef46 = t334;
    *(uint8_t*)0x7fff001fef45 = t335;
    *(uint8_t*)0x7fff001fef44 = t336;
    *(uint8_t*)0x7fff001fef43 = t337;
    *(uint8_t*)0x7fff001fef42 = t338;
    *(uint8_t*)0x7fff001fef41 = t339;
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
    *(uint8_t*)0x7fff001fef67 = t340;
    *(uint8_t*)0x7fff001fef66 = t341;
    *(uint8_t*)0x7fff001fef65 = t342;
    *(uint8_t*)0x7fff001fef64 = t343;
    *(uint8_t*)0x7fff001fef63 = t344;
    *(uint8_t*)0x7fff001fef62 = t345;
    *(uint8_t*)0x7fff001fef61 = t346;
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
    *(uint8_t*)0x7fff001fef97 = t347;
    *(uint8_t*)0x7fff001fef96 = t348;
    *(uint8_t*)0x7fff001fef95 = t349;
    *(uint8_t*)0x7fff001fef94 = t350;
    *(uint8_t*)0x7fff001fef93 = t351;
    *(uint8_t*)0x7fff001fef92 = t352;
    *(uint8_t*)0x7fff001fef91 = t353;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t354;
    *(uint8_t*)0x7fff001fef9e = t355;
    *(uint8_t*)0x7fff001fef9d = t356;
    *(uint8_t*)0x7fff001fef9c = t357;
    *(uint8_t*)0x7fff001fef9b = t358;
    *(uint8_t*)0x7fff001fef9a = t359;
    *(uint8_t*)0x7fff001fef99 = t360;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t361;
    *(uint8_t*)0x7fff001fefb6 = t362;
    *(uint8_t*)0x7fff001fefb5 = t363;
    *(uint8_t*)0x7fff001fefb4 = t364;
    *(uint8_t*)0x7fff001fefb3 = t365;
    *(uint8_t*)0x7fff001fefb2 = t366;
    *(uint8_t*)0x7fff001fefb1 = t367;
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

    // 0x14042b002: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f5f895: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f5f8a6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14060c606: push rbp
    *(uint8_t*)0x7fff001fee37 = t340;
    *(uint8_t*)0x7fff001fee36 = t341;
    *(uint8_t*)0x7fff001fee35 = t342;
    *(uint8_t*)0x7fff001fee34 = t343;
    *(uint8_t*)0x7fff001fee33 = t344;
    *(uint8_t*)0x7fff001fee32 = t345;
    *(uint8_t*)0x7fff001fee31 = t346;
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
    *(uint8_t*)0x7fff001fee27 = t368;
    *(uint8_t*)0x7fff001fee26 = t369;
    *(uint8_t*)0x7fff001fee25 = t370;
    *(uint8_t*)0x7fff001fee24 = t371;
    *(uint8_t*)0x7fff001fee23 = t372;
    *(uint8_t*)0x7fff001fee22 = t373;
    *(uint8_t*)0x7fff001fee21 = t374;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x14060c62a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x14060c636: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x14060c679: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x1d85ab441a30bc;

    // 0x14060c68d: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x58bafa4c036cd388;

    // 0x14060c6a3: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x58bafa4c036cd387;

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
    *(uint8_t*)0x7fff001fecc7 = t375;
    *(uint8_t*)0x7fff001fecc6 = t376;
    *(uint8_t*)0x7fff001fecc5 = t377;
    *(uint8_t*)0x7fff001fecc4 = t378;
    *(uint8_t*)0x7fff001fecc3 = t379;
    *(uint8_t*)0x7fff001fecc2 = t380;
    *(uint8_t*)0x7fff001fecc1 = t381;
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
    *(uint8_t*)0x7fff001fed7f = t382;
    *(uint8_t*)0x7fff001fed7e = t383;
    *(uint8_t*)0x7fff001fed7d = t384;
    *(uint8_t*)0x7fff001fed7c = t385;
    *(uint8_t*)0x7fff001fed7b = t386;
    *(uint8_t*)0x7fff001fed7a = t387;
    *(uint8_t*)0x7fff001fed79 = t388;
    *(uint64_t*)0x7fff001fed78 = v3014;

    // 0x14060c708: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t389;
    *(uint8_t*)0x7fff001fedee = t390;
    *(uint8_t*)0x7fff001feded = t391;
    *(uint8_t*)0x7fff001fedec = t392;
    *(uint8_t*)0x7fff001fedeb = t393;
    *(uint8_t*)0x7fff001fedea = t394;
    *(uint8_t*)0x7fff001fede9 = t395;
    *(uint64_t*)0x7fff001fede8 = v3029;

    // 0x14060c714: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t396;
    *(uint8_t*)0x7fff001fecb6 = t397;
    *(uint8_t*)0x7fff001fecb5 = t398;
    *(uint8_t*)0x7fff001fecb4 = t399;
    *(uint8_t*)0x7fff001fecb3 = t400;
    *(uint8_t*)0x7fff001fecb2 = t401;
    *(uint8_t*)0x7fff001fecb1 = t402;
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
    *(uint8_t*)0x7fff001fecdf = t403;
    *(uint8_t*)0x7fff001fecde = t404;
    *(uint8_t*)0x7fff001fecdd = t405;
    *(uint8_t*)0x7fff001fecdc = t406;
    *(uint8_t*)0x7fff001fecdb = t407;
    *(uint8_t*)0x7fff001fecda = t408;
    *(uint8_t*)0x7fff001fecd9 = t409;
    *(uint64_t*)0x7fff001fecd8 = v3087;

    // 0x14060c764: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t410;
    *(uint8_t*)0x7fff001fecd6 = t411;
    *(uint8_t*)0x7fff001fecd5 = t412;
    *(uint8_t*)0x7fff001fecd4 = t413;
    *(uint8_t*)0x7fff001fecd3 = t414;
    *(uint8_t*)0x7fff001fecd2 = t415;
    *(uint8_t*)0x7fff001fecd1 = t416;
    *(uint64_t*)0x7fff001fecd0 = v3108;

    // 0x14060c76e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t417;
    *(uint8_t*)0x7fff001fece6 = t418;
    *(uint8_t*)0x7fff001fece5 = t419;
    *(uint8_t*)0x7fff001fece4 = t420;
    *(uint8_t*)0x7fff001fece3 = t421;
    *(uint8_t*)0x7fff001fece2 = t422;
    *(uint8_t*)0x7fff001fece1 = t423;
    *(uint64_t*)0x7fff001fece0 = v3127;

    // 0x14060c778: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = t424;
    *(uint8_t*)0x7fff001fecbe = t425;
    *(uint8_t*)0x7fff001fecbd = t426;
    *(uint8_t*)0x7fff001fecbc = t427;
    *(uint8_t*)0x7fff001fecbb = t428;
    *(uint8_t*)0x7fff001fecba = t429;
    *(uint8_t*)0x7fff001fecb9 = t430;
    *(uint64_t*)0x7fff001fecb8 = v3146;

    // 0x14060c794: cmp r11, r9
    *(bytes<0>*)<sym> = 0x7ec89791dbba546a;

    // 0x14060c7a5: cmp r11, r9
    *(bytes<0>*)<sym> = 0x7ec89791dbba5469;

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
    *(uint8_t*)0x7fff001fee1f = t431;
    *(uint8_t*)0x7fff001fee1e = t432;
    *(uint8_t*)0x7fff001fee1d = t433;
    *(uint8_t*)0x7fff001fee1c = t434;
    *(uint8_t*)0x7fff001fee1b = t435;
    *(uint8_t*)0x7fff001fee1a = t436;
    *(uint8_t*)0x7fff001fee19 = t437;
    *(uint64_t*)0x7fff001fee18 = v3027;

    // 0x14060c826: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t438;
    *(uint8_t*)0x7fff001fecfe = t439;
    *(uint8_t*)0x7fff001fecfd = t440;
    *(uint8_t*)0x7fff001fecfc = t441;
    *(uint8_t*)0x7fff001fecfb = t442;
    *(uint8_t*)0x7fff001fecfa = t443;
    *(uint8_t*)0x7fff001fecf9 = t444;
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
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0xb5;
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
    *(uint8_t*)0x7fff001fed07 = t445;
    *(uint8_t*)0x7fff001fed06 = t446;
    *(uint8_t*)0x7fff001fed05 = t447;
    *(uint8_t*)0x7fff001fed04 = t448;
    *(uint8_t*)0x7fff001fed03 = t449;
    *(uint8_t*)0x7fff001fed02 = t450;
    *(uint8_t*)0x7fff001fed01 = t451;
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
    *(bytes<0>*)<sym> = t452;

    // 0x14060cba0: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t453;
    *(uint8_t*)0x7fff001fee0e = t454;
    *(uint8_t*)0x7fff001fee0d = t455;
    *(uint8_t*)0x7fff001fee0c = t456;
    *(uint8_t*)0x7fff001fee0b = t457;
    *(uint8_t*)0x7fff001fee0a = t458;
    *(uint8_t*)0x7fff001fee09 = t459;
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
    *(bytes<0>*)<sym> = t460;

    // 0x14060cce5: movzx ecx, bl
    *(bytes<0>*)<sym> = t461;
    *(bytes<0>*)<sym> = t462;

    // 0x14060cce8: and eax, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x14060ccea: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t464;
    *(uint8_t*)0x7fff001fee16 = t465;
    *(uint8_t*)0x7fff001fee15 = t466;
    *(uint8_t*)0x7fff001fee14 = t467;
    *(uint8_t*)0x7fff001fee13 = t468;
    *(uint8_t*)0x7fff001fee12 = t469;
    *(uint8_t*)0x7fff001fee11 = t470;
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
    *(uint8_t*)0x7fff001fedb7 = t471;
    *(uint8_t*)0x7fff001fedb6 = t472;
    *(uint8_t*)0x7fff001fedb5 = t473;
    *(uint8_t*)0x7fff001fedb4 = t474;
    *(uint8_t*)0x7fff001fedb3 = t475;
    *(uint8_t*)0x7fff001fedb2 = t476;
    *(uint8_t*)0x7fff001fedb1 = t477;
    *(uint64_t*)0x7fff001fedb0 = v5381;

    // 0x14060cf10: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t478;
    *(uint8_t*)0x7fff001fee26 = t479;
    *(uint8_t*)0x7fff001fee25 = t480;
    *(uint8_t*)0x7fff001fee24 = t481;
    *(uint8_t*)0x7fff001fee23 = t482;
    *(uint8_t*)0x7fff001fee22 = t483;
    *(uint8_t*)0x7fff001fee21 = t484;
    *(uint64_t*)0x7fff001fee20 = v5444;

    // 0x14060cf1f: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0xe0;
    *(uint8_t*)0x7fff001fee06 = 0x66;
    *(uint8_t*)0x7fff001fee05 = 0xf7;
    *(uint8_t*)0x7fff001fee04 = 0x17;
    *(uint8_t*)0x7fff001fee03 = 0xaf;
    *(uint8_t*)0x7fff001fee02 = 0xbf;
    *(uint8_t*)0x7fff001fee01 = 0xd4;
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
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x1f;
    *(uint64_t*)0x7fff001fed08 = v5976;

    // 0x14060d07e: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t485;
    *(uint8_t*)0x7fff001fed5e = t486;
    *(uint8_t*)0x7fff001fed5d = t487;
    *(uint8_t*)0x7fff001fed5c = t488;
    *(uint8_t*)0x7fff001fed5b = t489;
    *(uint8_t*)0x7fff001fed5a = t490;
    *(uint8_t*)0x7fff001fed59 = t491;
    *(uint64_t*)0x7fff001fed58 = v5994;

    // 0x14060d093: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t492;
    *(uint8_t*)0x7fff001fed6e = t493;
    *(uint8_t*)0x7fff001fed6d = t494;
    *(uint8_t*)0x7fff001fed6c = t495;
    *(uint8_t*)0x7fff001fed6b = t496;
    *(uint8_t*)0x7fff001fed6a = t497;
    *(uint8_t*)0x7fff001fed69 = t498;
    *(uint64_t*)0x7fff001fed68 = v6015;

    // 0x14060d0c7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t499;
    *(uint8_t*)0x7fff001fee1e = t500;
    *(uint8_t*)0x7fff001fee1d = t501;
    *(uint8_t*)0x7fff001fee1c = t502;
    *(uint8_t*)0x7fff001fee1b = t503;
    *(uint8_t*)0x7fff001fee1a = t504;
    *(uint8_t*)0x7fff001fee19 = t505;
    *(uint64_t*)0x7fff001fee18 = v6079;

    // 0x14060d0e0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t506;
    *(uint8_t*)0x7fff001fed66 = t507;
    *(uint8_t*)0x7fff001fed65 = t508;
    *(uint8_t*)0x7fff001fed64 = t509;
    *(uint8_t*)0x7fff001fed63 = t510;
    *(uint8_t*)0x7fff001fed62 = t511;
    *(uint8_t*)0x7fff001fed61 = t512;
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
    *(uint8_t*)0x7fff001fee27 = t513;
    *(uint8_t*)0x7fff001fee26 = t514;
    *(uint8_t*)0x7fff001fee25 = t515;
    *(uint8_t*)0x7fff001fee24 = t516;
    *(uint8_t*)0x7fff001fee23 = t517;
    *(uint8_t*)0x7fff001fee22 = t518;
    *(uint8_t*)0x7fff001fee21 = t519;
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
    *(uint8_t*)0x7fff001fecaf = t520;
    *(uint8_t*)0x7fff001fecae = t521;
    *(uint8_t*)0x7fff001fecad = t522;
    *(uint8_t*)0x7fff001fecac = t523;
    *(uint8_t*)0x7fff001fecab = t524;
    *(uint8_t*)0x7fff001fecaa = t525;
    *(uint8_t*)0x7fff001feca9 = t526;
    *(uint64_t*)0x7fff001feca8 = v6432;

    // 0x14060d20c: cmp r11, r8
    *(bytes<0>*)<sym> = v6209;

    // 0x14060d21d: cmp rsi, r8
    *(bytes<0>*)<sym> = v6372;

    // 0x14060d247: cmp qword ptr [rbp - 0xc0], rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14060d2b1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t527;
    *(uint8_t*)0x7fff001fee1e = t528;
    *(uint8_t*)0x7fff001fee1d = t529;
    *(uint8_t*)0x7fff001fee1c = t530;
    *(uint8_t*)0x7fff001fee1b = t531;
    *(uint8_t*)0x7fff001fee1a = t532;
    *(uint8_t*)0x7fff001fee19 = t533;
    *(uint64_t*)0x7fff001fee18 = v6755;

    // 0x14060d2ca: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t534;
    *(uint8_t*)0x7fff001fee26 = t535;
    *(uint8_t*)0x7fff001fee25 = t536;
    *(uint8_t*)0x7fff001fee24 = t537;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
    *(uint64_t*)0x7fff001fee20 = v6796;

    // 0x14060d31b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t538;
    *(uint8_t*)0x7fff001fedf6 = t539;
    *(uint8_t*)0x7fff001fedf5 = t540;
    *(uint8_t*)0x7fff001fedf4 = t541;
    *(uint8_t*)0x7fff001fedf3 = t542;
    *(uint8_t*)0x7fff001fedf2 = t543;
    *(uint8_t*)0x7fff001fedf1 = t544;
    *(uint64_t*)0x7fff001fedf0 = v6869;

    // 0x14060d362: add r13d, eax
    *(bytes<0>*)<sym> = t545;

    // 0x14060d36b: or edx, eax
    *(bytes<0>*)<sym> = t546;

    // 0x14060d370: sub r13d, edx
    *(bytes<0>*)<sym> = t547;

    // 0x14060d373: mov edx, eax
    *(bytes<0>*)<sym> = t548;

    // 0x14060d37a: and edx, esi
    *(bytes<0>*)<sym> = t549;

    // 0x14060d37c: and edi, esi
    *(bytes<0>*)<sym> = t550;

    // 0x14060d37e: and r13d, esi
    *(bytes<0>*)<sym> = t551;

    // 0x14060d388: mov ebx, r8d
    *(bytes<0>*)<sym> = t552;

    // 0x14060d38b: and ebx, esi
    *(bytes<0>*)<sym> = t553;

    // 0x14060d395: cmp edx, edi
    *(bytes<0>*)<sym> = t554;

    // 0x14060d3b3: mov qword ptr [rdx + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v7100;

    // 0x14060d3be: add r11d, r8d
    *(bytes<0>*)<sym> = t552;

    // 0x14060d3c1: add r11d, esi
    *(bytes<0>*)<sym> = t555;

    // 0x14060d3ca: cmp r13d, edi
    *(bytes<0>*)<sym> = t556;

    // 0x14060d3d7: or r12d, r8d
    *(bytes<0>*)<sym> = t557;

    // 0x14060d3df: add r11d, edi
    *(bytes<0>*)<sym> = t558;

    // 0x14060d3e5: sub r11d, edx
    *(bytes<0>*)<sym> = t559;

    // 0x14060d3e8: sub r11d, r12d
    *(bytes<0>*)<sym> = t560;

    // 0x14060d3f5: and edi, r15d
    *(bytes<0>*)<sym> = t561;

    // 0x14060d3f8: and r10d, r15d
    *(bytes<0>*)<sym> = t562;

    // 0x14060d402: cmp ebx, edi
    *(bytes<0>*)<sym> = t563;

    // 0x14060d40f: add ebx, esi
    *(bytes<0>*)<sym> = t564;

    // 0x14060d411: and ebx, r15d
    *(bytes<0>*)<sym> = t565;

    // 0x14060d419: cmp r15d, 0x437c69
    *(bytes<0>*)<sym> = t566;

    // 0x14060d423: and ebx, esi
    *(bytes<0>*)<sym> = t567;

    // 0x14060d425: or ebx, r11d
    *(bytes<0>*)<sym> = t568;

    // 0x14060d428: mov esi, eax
    *(bytes<0>*)<sym> = t569;

    // 0x14060d42a: or esi, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t570;

    // 0x14060d433: add r11d, edx
    *(bytes<0>*)<sym> = t571;

    // 0x14060d436: neg r11d
    *(bytes<0>*)<sym> = t572;

    // 0x14060d43f: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t573;

    // 0x14060d44a: and r11d, edx
    *(bytes<0>*)<sym> = t574;

    // 0x14060d44f: cmp r10d, edi
    *(bytes<0>*)<sym> = t575;

    // 0x14060d467: add edi, eax
    *(bytes<0>*)<sym> = t569;

    // 0x14060d469: add edi, 0x7e01
    *(bytes<0>*)<sym> = t576;

    // 0x14060d46f: or edx, r11d
    *(bytes<0>*)<sym> = t577;

    // 0x14060d472: add edx, esi
    *(bytes<0>*)<sym> = t578;

    // 0x14060d474: add edi, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x14060d479: sub edi, edx
    *(bytes<0>*)<sym> = t580;

    // 0x14060d52b: cmp r10, r12
    *(bytes<0>*)<sym> = 0x978c87a2;

    // 0x14060d539: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t581;
    *(uint8_t*)0x7fff001fee46 = t582;
    *(uint8_t*)0x7fff001fee45 = t583;
    *(uint8_t*)0x7fff001fee44 = t584;
    *(uint8_t*)0x7fff001fee43 = t585;
    *(uint8_t*)0x7fff001fee42 = t586;
    *(uint8_t*)0x7fff001fee41 = t587;
    *(uint64_t*)0x7fff001fee40 = v7648;

    // 0x14060d541: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t588;
    *(uint8_t*)0x7fff001fee4e = t589;
    *(uint8_t*)0x7fff001fee4d = t590;
    *(uint8_t*)0x7fff001fee4c = t591;
    *(uint8_t*)0x7fff001fee4b = t592;
    *(uint8_t*)0x7fff001fee4a = t593;
    *(uint8_t*)0x7fff001fee49 = t594;
    *(uint64_t*)0x7fff001fee48 = v7663;

    // 0x14060d546: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t595;
    *(uint8_t*)0x7fff001fee76 = t596;
    *(uint8_t*)0x7fff001fee75 = t597;
    *(uint8_t*)0x7fff001fee74 = t598;
    *(uint8_t*)0x7fff001fee73 = t599;
    *(uint8_t*)0x7fff001fee72 = t600;
    *(uint8_t*)0x7fff001fee71 = t601;
    *(uint64_t*)0x7fff001fee70 = v6968;

    // 0x14060d552: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x97ffffff;

    // 0x14060d574: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t602;
    *(uint8_t*)0x7fff001fef2e = t603;
    *(uint8_t*)0x7fff001fef2d = t604;
    *(uint8_t*)0x7fff001fef2c = t605;
    *(uint8_t*)0x7fff001fef2b = t606;
    *(uint8_t*)0x7fff001fef2a = t607;
    *(uint8_t*)0x7fff001fef29 = t608;
    *(uint64_t*)0x7fff001fef28 = v7757;

    // 0x14060d5b2: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t609;
    *(uint8_t*)0x7fff001fef36 = t610;
    *(uint8_t*)0x7fff001fef35 = t611;
    *(uint8_t*)0x7fff001fef34 = t612;
    *(uint8_t*)0x7fff001fef33 = t613;
    *(uint8_t*)0x7fff001fef32 = t614;
    *(uint8_t*)0x7fff001fef31 = t615;
    *(uint64_t*)0x7fff001fef30 = v7842;

    // 0x14060d5da: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t616;
    *(uint8_t*)0x7fff001fef46 = t617;
    *(uint8_t*)0x7fff001fef45 = t618;
    *(uint8_t*)0x7fff001fef44 = t619;
    *(uint8_t*)0x7fff001fef43 = t620;
    *(uint8_t*)0x7fff001fef42 = t621;
    *(uint8_t*)0x7fff001fef41 = t622;
    *(uint64_t*)0x7fff001fef40 = v7885;

    // 0x14060d5f0: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t623;
    *(uint8_t*)0x7fff001fef9e = t624;
    *(uint8_t*)0x7fff001fef9d = t625;
    *(uint8_t*)0x7fff001fef9c = t626;
    *(uint8_t*)0x7fff001fef9b = t627;
    *(uint8_t*)0x7fff001fef9a = t628;
    *(uint8_t*)0x7fff001fef99 = t629;
    *(uint64_t*)0x7fff001fef98 = v7918;

    // 0x14060d65f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t630;
    *(uint8_t*)0x7fff001fefb6 = t631;
    *(uint8_t*)0x7fff001fefb5 = t632;
    *(uint8_t*)0x7fff001fefb4 = t633;
    *(uint8_t*)0x7fff001fefb3 = t634;
    *(uint8_t*)0x7fff001fefb2 = t635;
    *(uint8_t*)0x7fff001fefb1 = t636;
    *(uint64_t*)0x7fff001fefb0 = v8062;

    // 0x14060d671: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8081;

    // 0x14060d691: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8104;

    // 0x140454c7c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x4c;
    *(uint64_t*)0x7fff001fee38 = 0x140454c81;

    // 0x140454c89: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x4c;
    *(uint64_t*)0x7fff001feff8 = 0x140454c8d;

    // 0x14000b5aa: push r14
    *(uint8_t*)0x7fff001feff7 = t637;
    *(uint8_t*)0x7fff001feff6 = t638;
    *(uint8_t*)0x7fff001feff5 = t639;
    *(uint8_t*)0x7fff001feff4 = t640;
    *(uint8_t*)0x7fff001feff3 = t641;
    *(uint8_t*)0x7fff001feff2 = t642;
    *(uint8_t*)0x7fff001feff1 = t643;
    *(uint64_t*)0x7fff001feff0 = v8373;

    // 0x14000b5ac: push rsi
    *(uint8_t*)0x7fff001fefef = t644;
    *(uint8_t*)0x7fff001fefee = t645;
    *(uint8_t*)0x7fff001fefed = t646;
    *(uint8_t*)0x7fff001fefec = t647;
    *(uint8_t*)0x7fff001fefeb = t648;
    *(uint8_t*)0x7fff001fefea = t649;
    *(uint8_t*)0x7fff001fefe9 = t650;
    *(uint64_t*)0x7fff001fefe8 = v8381;

    // 0x14000b5ad: push rdi
    *(uint8_t*)0x7fff001fefe7 = t651;
    *(uint8_t*)0x7fff001fefe6 = t652;
    *(uint8_t*)0x7fff001fefe5 = t653;
    *(uint8_t*)0x7fff001fefe4 = t654;
    *(uint8_t*)0x7fff001fefe3 = t655;
    *(uint8_t*)0x7fff001fefe2 = t656;
    *(uint8_t*)0x7fff001fefe1 = t657;
    *(uint64_t*)0x7fff001fefe0 = v8413;

    // 0x14000b5ae: push rbx
    *(uint8_t*)0x7fff001fefdf = t658;
    *(uint8_t*)0x7fff001fefde = t659;
    *(uint8_t*)0x7fff001fefdd = t660;
    *(uint8_t*)0x7fff001fefdc = t661;
    *(uint8_t*)0x7fff001fefdb = t662;
    *(uint8_t*)0x7fff001fefda = t663;
    *(uint8_t*)0x7fff001fefd9 = t664;
    *(uint64_t*)0x7fff001fefd8 = v8411;

    // 0x14000b5f6: mov qword ptr [rsi], rax
    *(uint8_t*)0x7 = t665;
    *(uint8_t*)0x6 = t666;
    *(uint8_t*)0x5 = t667;
    *(uint8_t*)0x4 = t668;
    *(uint8_t*)0x3 = t669;
    *(uint8_t*)0x2 = t670;
    *(uint8_t*)0x1 = t671;
    *(uint64_t*)0x0 = v8559;

    // 0x14000b631: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xb6;
    *(uint64_t*)0x7fff001fefa8 = 0x14000b633;

    // 0x540a93c084094a9a: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t672;
    *(uint8_t*)0x540a93c084094a9a = t672;

    // 0x540a93c084094a9c: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t673;
    *(uint8_t*)0x540a93c084094a9a = t673;

    // 0x540a93c084094a9e: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t674;
    *(uint8_t*)0x540a93c084094a9a = t674;

    // 0x540a93c084094aa0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t675;
    *(uint8_t*)0x540a93c084094a9a = t675;

    // 0x540a93c084094aa2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t676;
    *(uint8_t*)0x540a93c084094a9a = t676;

    // 0x540a93c084094aa4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t677;
    *(uint8_t*)0x540a93c084094a9a = t677;

    // 0x540a93c084094aa6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t678;
    *(uint8_t*)0x540a93c084094a9a = t678;

    // 0x540a93c084094aa8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t679;
    *(uint8_t*)0x540a93c084094a9a = t679;

    // 0x540a93c084094aaa: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t680;
    *(uint8_t*)0x540a93c084094a9a = t680;

    // 0x540a93c084094aac: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t681;
    *(uint8_t*)0x540a93c084094a9a = t681;

    // 0x540a93c084094aae: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t682;
    *(uint8_t*)0x540a93c084094a9a = t682;

    // 0x540a93c084094ab0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t683;
    *(uint8_t*)0x540a93c084094a9a = t683;

    // 0x540a93c084094ab2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t684;
    *(uint8_t*)0x540a93c084094a9a = t684;

    // 0x540a93c084094ab4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t685;
    *(uint8_t*)0x540a93c084094a9a = t685;

    // 0x540a93c084094ab6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t686;
    *(uint8_t*)0x540a93c084094a9a = t686;

    // 0x540a93c084094ab8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t687;
    *(uint8_t*)0x540a93c084094a9a = t687;

    // 0x540a93c084094aba: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t688;
    *(uint8_t*)0x540a93c084094a9a = t688;

    // 0x540a93c084094abc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t689;
    *(uint8_t*)0x540a93c084094a9a = t689;

    // 0x540a93c084094abe: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t690;
    *(uint8_t*)0x540a93c084094a9a = t690;

    // 0x540a93c084094ac0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t691;
    *(uint8_t*)0x540a93c084094a9a = t691;

    // 0x540a93c084094ac2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t692;
    *(uint8_t*)0x540a93c084094a9a = t692;

    // 0x540a93c084094ac4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t693;
    *(uint8_t*)0x540a93c084094a9a = t693;

    // 0x540a93c084094ac6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t694;
    *(uint8_t*)0x540a93c084094a9a = t694;

    // 0x540a93c084094ac8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t695;
    *(uint8_t*)0x540a93c084094a9a = t695;

    // 0x540a93c084094aca: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t696;
    *(uint8_t*)0x540a93c084094a9a = t696;

    // 0x540a93c084094acc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t697;
    *(uint8_t*)0x540a93c084094a9a = t697;

    // 0x540a93c084094ace: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t698;
    *(uint8_t*)0x540a93c084094a9a = t698;

    // 0x540a93c084094ad0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t699;
    *(uint8_t*)0x540a93c084094a9a = t699;

    // 0x540a93c084094ad2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t700;
    *(uint8_t*)0x540a93c084094a9a = t700;

    // 0x540a93c084094ad4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t701;
    *(uint8_t*)0x540a93c084094a9a = t701;

    // 0x540a93c084094ad6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t702;
    *(uint8_t*)0x540a93c084094a9a = t702;

    // 0x540a93c084094ad8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t703;
    *(uint8_t*)0x540a93c084094a9a = t703;

    // 0x540a93c084094ada: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t704;
    *(uint8_t*)0x540a93c084094a9a = t704;

    // 0x540a93c084094adc: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t705;
    *(uint8_t*)0x540a93c084094a9a = t705;

    // 0x540a93c084094ade: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t706;
    *(uint8_t*)0x540a93c084094a9a = t706;

    // 0x540a93c084094ae0: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t707;
    *(uint8_t*)0x540a93c084094a9a = t707;

    // 0x540a93c084094ae2: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t708;
    *(uint8_t*)0x540a93c084094a9a = t708;

    // 0x540a93c084094ae4: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t709;
    *(uint8_t*)0x540a93c084094a9a = t709;

    // 0x540a93c084094ae6: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t710;
    *(uint8_t*)0x540a93c084094a9a = t710;

    // 0x540a93c084094ae8: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t711;
    *(uint8_t*)0x540a93c084094a9a = t711;

    // 0x540a93c084094aea: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t712;
    *(uint8_t*)0x540a93c084094a9a = t712;

    // 0x540a93c084094aec: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t713;
    *(uint8_t*)0x540a93c084094a9a = t713;

    // 0x540a93c084094aee: add byte ptr [rax], al
    *(uint8_t*)0x540a93c084094a9a = t714;
    *(uint8_t*)0x540a93c084094a9a = t714;
```
