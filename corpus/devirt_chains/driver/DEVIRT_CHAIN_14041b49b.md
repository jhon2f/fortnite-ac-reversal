# Devirtualized pseudocode — chain driver_14041b49b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041b49b` |
| seed | `0x8a3b0fca20faab08` |
| insns_emulated | `3788` |
| expected_insns | `1102` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a48` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1075 |
| raw mem_writes | 6498 |
| stmts after lifting | 2483 |
| constant-only writes before fold | 1290 |
| constant-only writes after fold  | 1290 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 660 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a4a
```

## CSE common sub-expressions

```
    t1 = (v3209 - v3118)
    t2 = (v3211 + v3202)
    t3 = (v3227 + v3219)
    t4 = (v2805 - v3118)
    t5 = (v3646 + v3241)
    t6 = (v3654 - v3662)
    t7 = (v3672 + v3664)
    t8 = (v3674 + v3689)
    t9 = (v3910 ^ v3908)
   t10 = (v3912 * v3908)
   t11 = (v3923 >> 0x3c)
   t12 = (v3932 >> 0x20)
   t13 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t14 = (v3950 ^ v3948)
   t15 = (v3952 * v3948)
   t16 = (v3963 >> 0x3c)
   t17 = (v3972 >> 0x20)
   t18 = (v3974 >> (zext<64>(extract<7:0>(v3965)) & 0x3f))
   t19 = (v3941 ^ v3919)
   t20 = (v3988 * v3908)
   t21 = (v3981 ^ v3959)
   t22 = (v3999 * v3948)
   t23 = (v4012 ^ v4010)
   t24 = (v4014 * v4010)
   t25 = (v4025 >> 0x3c)
   t26 = (v4034 >> 0x20)
   t27 = (v4036 >> (zext<64>(extract<7:0>(v4027)) & 0x3f))
   t28 = (v4043 ^ v4021)
   t29 = (v4050 * v4010)
   t30 = (v3995 ^ v4006)
   t31 = (v4098 - v4080)
   t32 = (v4119 + v4080)
   t33 = -(v4080)
   t34 = (v4057 ^ v4006)
   t35 = concat(0x0, ((v4188 == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, ((v4188 == 0) ? 0x1 : 0x0))
   t37 = (v4220 ^ v4218)
   t38 = (v4222 * v4218)
   t39 = (v4233 >> 0x3c)
   t40 = (v4242 >> 0x20)
   t41 = (v4244 >> (zext<64>(extract<7:0>(v4235)) & 0x3f))
   t42 = (v4251 ^ v4229)
   t43 = (v4258 * v4218)
   t44 = (v4265 ^ v4006)
   t45 = (v4276 ^ v4269)
   t46 = (v3662 + v3118)
   t47 = concat(0x0, ((v4290 == 0) ? 0x1 : 0x0))
   t48 = (v3118 ^ v4320)
   t49 = (v4322 * v4320)
   t50 = (v4333 >> 0x3c)
   t51 = (v4342 >> 0x20)
   t52 = (v4344 >> (zext<64>(extract<7:0>(v4335)) & 0x3f))
   t53 = (v4351 ^ v4329)
   t54 = (v4360 * v4320)
   t55 = (v4367 ^ v4006)
   t56 = zext<?>(v4378)
   t57 = concat(extract<63:8>(v4379), (((v4290 == 0) ? 0x1 : 0x0) | ((v4188 == 0) ? 0x1 : 0x0)))
   t58 = (v4388 ^ v4371)
   t59 = concat(0x0, ((v4402 == 0) ? 0x1 : 0x0))
   t60 = (v4452 * v4469)
   t61 = (v4475 >> 0x30)
   t62 = zext<?>(v4484)
   t63 = concat(extract<63:8>(v4379), ((((v4290 == 0) ? 0x1 : 0x0) | ((v4188 == 0) ? 0x1 : 0x0)) | ((v4402 == 0) ? 0x1 : 0x0)))
   t64 = (v4520 >> 0x18)
   t65 = zext<?>(v4529)
   t66 = zext<?>(v4549)
   t67 = concat(0x0, (((~(v4566) & ~(v4570)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4574)
   t69 = zext<?>(v4591)
   t70 = concat(0x0, (((~(v4608) & ~(v4612)) == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, ((v4628 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4632)
   t73 = zext<?>(v4640)
   t74 = zext<?>(v4648)
   t75 = concat(0x0, ((v4669 == 0) ? 0x1 : 0x0))
   t76 = zext<?>(v4673)
   t77 = concat(0x0, ((v4695 == 0) ? 0x1 : 0x0))
   t78 = concat(0x0, ((v4695 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v4701)
   t80 = zext<?>(v4709)
   t81 = (v4726 + v4469)
   t82 = (v4728 + v4719)
   t83 = (v4583 << 0x18)
   t84 = (v4550 | v4744)
   t85 = (v4758 & v4751)
   t86 = zext<?>(v4767)
   t87 = zext<?>(v4770)
   t88 = (v4649 << 0x30)
   t89 = (v4760 | v4778)
   t90 = zext<?>(v4793)
   t91 = zext<?>(v4796)
   t92 = (v4736 >> 0x3f)
   t93 = zext<?>(v4820)
   t94 = concat(0x0, extract<7:0>(v4796))
   t95 = (v4839 ^ v4837)
   t96 = (v4841 * v4837)
   t97 = (v4852 >> 0x3c)
   t98 = (v4861 >> 0x20)
   t99 = (v4863 >> (zext<64>(extract<7:0>(v4854)) & 0x3f))
  t100 = concat(0x0, (extract<7:0>(v4796) & extract<7:0>(v4813)))
  t101 = concat(0x0, ((extract<7:0>(v4796) & extract<7:0>(v4813)) ^ extract<7:0>(v4796)))
  t102 = (v4870 ^ v4848)
  t103 = (v4891 * v4837)
  t104 = (v4904 ^ v4902)
  t105 = (v4906 * v4902)
  t106 = (v4917 >> 0x3c)
  t107 = (v4926 >> 0x20)
  t108 = (v4928 >> (zext<64>(extract<7:0>(v4919)) & 0x3f))
  t109 = (v4935 ^ v4913)
  t110 = (v4942 * v4902)
  t111 = (v4949 ^ v4898)
  t112 = (v4962 ^ v4960)
  t113 = (v4964 * v4960)
  t114 = (v4975 >> 0x3c)
  t115 = (v4984 >> 0x20)
  t116 = (v4986 >> (zext<64>(extract<7:0>(v4977)) & 0x3f))
  t117 = (v5000 ^ v4953)
  t118 = (v4993 ^ v4971)
  t119 = (v5009 * v4960)
  t120 = (v5016 ^ v4898)
  t121 = (v4785 ^ v5027)
  t122 = (v5029 * v5027)
  t123 = (v5040 >> 0x3c)
  t124 = (v5049 >> 0x20)
  t125 = (v5051 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
  t126 = (v5065 ^ v5020)
  t127 = (v5067 | v5002)
  t128 = (v5058 ^ v5036)
  t129 = (v5081 * v5027)
  t130 = (v5088 ^ v4898)
  t131 = (v5099 ^ v5092)
  t132 = (v5101 | v5074)
  t133 = concat(0x0, ~(((extract<7:0>(v4796) & extract<7:0>(v4813)) ^ extract<7:0>(v4796))))
  t134 = concat(extract<63:8>(v5002), ((v5113 == 0) ? 0x1 : 0x0))
  t135 = concat(extract<63:8>(v5002), (((v5113 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4796) & extract<7:0>(v4813)) ^ extract<7:0>(v4796)))))
  t136 = concat(0x0, (((v5113 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4796) & extract<7:0>(v4813)) ^ extract<7:0>(v4796)))))
  t137 = concat(0x0, ((((v5113 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4796) & extract<7:0>(v4813)) ^ extract<7:0>(v4796)))) & extract<7:0>(v4813)))
  t138 = concat(0x0, (((((v5113 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4796) & extract<7:0>(v4813)) ^ extract<7:0>(v4796)))) & extract<7:0>(v4813)) ^ (((v5113 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4796) & extract<7:0>(v4813)) ^ extract<7:0>(v4796))))))
  t139 = zext<?>(v5252)
  t140 = concat(extract<63:8>(v5253), (v5251 | ((((v4290 == 0) ? 0x1 : 0x0) | ((v4188 == 0) ? 0x1 : 0x0)) | ((v4402 == 0) ? 0x1 : 0x0))))
  t141 = zext<?>(v5274)
  t142 = (v5288 * v5275)
  t143 = (v5329 - v5290)
  t144 = (v5339 + v5331)
  t145 = (v5331 + v5689)
  t146 = (v5707 - v5349)
  t147 = (v5717 + v5709)
  t148 = (v5744 - v5731)
  t149 = (v5754 + v5746)
  t150 = (v5331 + v5815)
  t151 = (v5861 - v5349)
  t152 = (v5929 + v5879)
  t153 = (v6247 + v5331)
  t154 = (v6254 - v5349)
  t155 = (v6294 + v6286)
  t156 = (v6304 + v4121)
  t157 = (v6306 + v5731)
  t158 = (v6340 + v6338)
  t159 = (v6397 - v6404)
  t160 = (v6414 + v6406)
  t161 = (v6431 | v4285)
  t162 = concat(0x0, ((v6438 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v6444)
  t164 = (v6482 | v6445)
  t165 = (v6484 * v6416)
  t166 = (v6508 + v6504)
  t167 = -(v6510)
  t168 = (v6504 + v6530)
  t169 = -(v6526)
  t170 = (v6544 - v6530)
  t171 = (v6530 + v6526)
  t172 = -(v6534)
  t173 = (v6688 * v6692)
  t174 = (v6698 * v6694)
  t175 = (v6700 + v6692)
  t176 = (v6712 - v6692)
  t177 = (v6722 * v6694)
  t178 = (v6714 + v6724)
  t179 = (v6704 + v6736)
  t180 = (v6724 - v6736)
  t181 = (v6821 * v6817)
  t182 = (v6823 + v6817)
  t183 = (v6827 * v6491)
  t184 = (v6841 * v6839)
  t185 = (v6843 - v6835)
  t186 = (v6847 + v6839)
  t187 = (v6886 * v6884)
  t188 = (v6855 * v6690)
  t189 = (v6900 * v6898)
  t190 = (v6874 & v6906)
  t191 = (v6924 >> 0x22)
  t192 = zext<?>(v6942)
  t193 = zext<?>(v6958)
  t194 = zext<?>(v6982)
  t195 = (v6983 << 0x22)
  t196 = (v7007 * v6819)
  t197 = (v7018 * v6819)
  t198 = (v7005 - v6835)
  t199 = (v6902 + v7024)
  t200 = (v7014 + v7024)
  t201 = (v7020 + v7024)
  t202 = (v6835 + v6888)
  t203 = (v7032 + v6998)
  t204 = (v7064 - v6892)
  t205 = (v7040 - v6892)
  t206 = (v7048 - v6892)
  t207 = (v7056 + v6892)
  t208 = (v7080 - v7106)
  t209 = (v7088 - v7106)
  t210 = (v7096 + v7106)
  t211 = (v7148 + v7156)
  t212 = (v7193 * v7195)
  t213 = (v7201 * v7197)
  t214 = (v7207 * v7197)
  t215 = (v7203 + v7195)
  t216 = (v7221 * v7195)
  t217 = (v7223 + v7209)
  t218 = (v7227 * v6896)
  t219 = (v7209 - v7235)
  t220 = (v7247 - v7195)
  t221 = (v7249 + v6998)
  t222 = (v7235 + v7213)
  t223 = (v7239 - v7273)
  t224 = (v7265 + v7273)
  t225 = (v7428 * v7430)
  t226 = (v7436 * v7432)
  t227 = (v7438 + v7430)
  t228 = -(v7430)
  t229 = (v7460 * v7432)
  t230 = (v7452 + v7462)
  t231 = (v7442 + v7474)
  t232 = (v7462 - v7474)
  t233 = (v7593 | v7586)
  t234 = (v7602 | v4203)
  t235 = (v7604 | v7595)
  t236 = (v7661 | v6896)
  t237 = (v7677 * v7668)
  t238 = (v7683 * v7685)
  t239 = extract<127:64>((zext<?>(v7683) * 0x1bcc116cfee93b58))
  t240 = (v7688 + v7679)
  t241 = (v7687 + v7700)
  t242 = ((v7710 + v7692) + zext<?>(v7704))
  t243 = (v7777 * v7779)
  t244 = (v7785 * v7330)
  t245 = (v7793 * v7330)
  t246 = (v7787 * v7779)
  t247 = (v7805 * v7803)
  t248 = (v7807 + v7781)
  t249 = (v7799 * v7775)
  t250 = (v7823 * v7779)
  t251 = (v7779 * v7803)
  t252 = (v7825 + v7819)
  t253 = (v7819 - v7851)
  t254 = (v7855 + v7829)
  t255 = (v7871 - v7851)
  t256 = (v7851 + v7811)
  t257 = (v7974 * v6445)
  t258 = (v7986 - v7982)
  t259 = (v7988 * v7675)
  t260 = (v7982 + v7996)
  t261 = (v8002 - v8000)
  t262 = (v8012 + v8004)
  t263 = (v8000 + v7972)
  t264 = (v8042 - v8034)
  t265 = (v7982 + v7972)
  t266 = (v8052 + v7996)
  t267 = (v8076 + v8068)
  t268 = (v8111 - v7972)
  t269 = (v8121 + v8113)
  t270 = (v8131 + v4121)
  t271 = (v8208 + v7795)
  t272 = (v7795 - v8218)
  t273 = (v8230 + v8222)
  t274 = (v8252 + v8244)
  t275 = (v8274 + v8266)
  t276 = (v8296 + v8288)
  t277 = (v7789 + v2871)
  t278 = (v8310 + v8218)
  t279 = (v8358 + v8350)
  t280 = (v8360 + v6372)
  t281 = (v8542 * v8540)
  t282 = (v8548 >> 0x20)
  t283 = (v8557 >> 0x3c)
  t284 = (v8550 >> (zext<64>(extract<7:0>(v8559)) & 0x3f))
  t285 = (v8566 ^ v8544)
  t286 = (v8575 * v8540)
  t287 = (v8582 ^ v8536)
  t288 = (v8538 << 0x30)
  t289 = (v8593 | v8432)
  t290 = (v8607 * v8586)
  t291 = -(v8609)
  t292 = (v8625 * v8586)
  t293 = (v8631 ^ v8536)
  t294 = (v8633 ^ v8627)
  t295 = (v8647 * v8586)
  t296 = (v8653 - v8649)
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
  t381 = extract<63:56>(v3028)
  t382 = extract<55:48>(v3028)
  t383 = extract<47:40>(v3028)
  t384 = extract<39:32>(v3028)
  t385 = extract<31:24>(v3028)
  t386 = extract<23:16>(v3028)
  t387 = extract<15:8>(v3028)
  t388 = extract<63:56>(v3053)
  t389 = extract<55:48>(v3053)
  t390 = extract<47:40>(v3053)
  t391 = extract<39:32>(v3053)
  t392 = extract<31:24>(v3053)
  t393 = extract<23:16>(v3053)
  t394 = extract<15:8>(v3053)
  t395 = extract<63:56>(v3079)
  t396 = extract<55:48>(v3079)
  t397 = extract<47:40>(v3079)
  t398 = extract<39:32>(v3079)
  t399 = extract<31:24>(v3079)
  t400 = extract<23:16>(v3079)
  t401 = extract<15:8>(v3079)
  t402 = extract<63:56>(v3092)
  t403 = extract<55:48>(v3092)
  t404 = extract<47:40>(v3092)
  t405 = extract<39:32>(v3092)
  t406 = extract<31:24>(v3092)
  t407 = extract<23:16>(v3092)
  t408 = extract<15:8>(v3092)
  t409 = extract<63:56>(v3120)
  t410 = extract<55:48>(v3120)
  t411 = extract<47:40>(v3120)
  t412 = extract<39:32>(v3120)
  t413 = extract<31:24>(v3120)
  t414 = extract<23:16>(v3120)
  t415 = extract<15:8>(v3120)
  t416 = extract<63:56>(v3146)
  t417 = extract<55:48>(v3146)
  t418 = extract<47:40>(v3146)
  t419 = extract<39:32>(v3146)
  t420 = extract<31:24>(v3146)
  t421 = extract<23:16>(v3146)
  t422 = extract<15:8>(v3146)
  t423 = extract<63:56>(v3185)
  t424 = extract<55:48>(v3185)
  t425 = extract<47:40>(v3185)
  t426 = extract<39:32>(v3185)
  t427 = extract<31:24>(v3185)
  t428 = extract<23:16>(v3185)
  t429 = extract<15:8>(v3185)
  t430 = extract<63:56>(v3393)
  t431 = extract<55:48>(v3393)
  t432 = extract<47:40>(v3393)
  t433 = extract<39:32>(v3393)
  t434 = extract<31:24>(v3393)
  t435 = extract<23:16>(v3393)
  t436 = extract<15:8>(v3393)
  t437 = extract<63:56>(v4100)
  t438 = extract<55:48>(v4100)
  t439 = extract<47:40>(v4100)
  t440 = extract<39:32>(v4100)
  t441 = extract<31:24>(v4100)
  t442 = extract<23:16>(v4100)
  t443 = extract<15:8>(v4100)
  t444 = extract<63:56>(v4121)
  t445 = extract<55:48>(v4121)
  t446 = extract<47:40>(v4121)
  t447 = extract<39:32>(v4121)
  t448 = extract<31:24>(v4121)
  t449 = extract<23:16>(v4121)
  t450 = extract<15:8>(v4121)
  t451 = extract<63:56>(v4140)
  t452 = extract<55:48>(v4140)
  t453 = extract<47:40>(v4140)
  t454 = extract<39:32>(v4140)
  t455 = extract<31:24>(v4140)
  t456 = extract<23:16>(v4140)
  t457 = extract<15:8>(v4140)
  t458 = (v4159 - v4166)
  t459 = extract<63:56>(v4285)
  t460 = extract<55:48>(v4285)
  t461 = extract<47:40>(v4285)
  t462 = extract<39:32>(v4285)
  t463 = extract<31:24>(v4285)
  t464 = extract<23:16>(v4285)
  t465 = extract<15:8>(v4285)
  t466 = extract<31:0>(v4307)
  t467 = extract<63:56>(v4397)
  t468 = extract<55:48>(v4397)
  t469 = extract<47:40>(v4397)
  t470 = extract<39:32>(v4397)
  t471 = extract<31:24>(v4397)
  t472 = extract<23:16>(v4397)
  t473 = extract<15:8>(v4397)
  t474 = extract<31:0>(v4477)
  t475 = extract<31:0>(v4471)
  t476 = (v4529 & 0xffffff)
  t477 = -(v4549)
  t478 = (extract<31:0>(v4522) + extract<31:0>(v4572))
  t479 = (0xffffff & v4574)
  t480 = -(v4591)
  t481 = (v4574 & 0xffffff)
  t482 = (extract<31:0>(v4630) & extract<31:0>(v4572))
  t483 = (v4632 | extract<31:0>(v4614))
  t484 = (v4640 + v4484)
  t485 = extract<31:0>((v4671 + v4583))
  t486 = (v4673 & 0xffffff)
  t487 = (extract<31:0>(v4699) & extract<31:0>(v4671))
  t488 = (v4701 | extract<31:0>(v4697))
  t489 = extract<31:0>((v4710 + v4649))
  t490 = (v4767 - 0x1)
  t491 = extract<15:0>(v4770)
  t492 = zext<?>(v4792)
  t493 = (v4793 >> 0xf)
  t494 = extract<31:0>(v4813)
  t495 = (((((v5113 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4796) & extract<7:0>(v4813)) ^ extract<7:0>(v4796)))) & extract<7:0>(v4813)) ^ (((v5113 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4796) & extract<7:0>(v4813)) ^ extract<7:0>(v4796)))))
  t496 = zext<?>(v5251)
  t497 = extract<63:56>(v5253)
  t498 = extract<55:48>(v5253)
  t499 = extract<47:40>(v5253)
  t500 = extract<39:32>(v5253)
  t501 = extract<31:24>(v5252)
  t502 = extract<23:16>(v5252)
  t503 = extract<15:8>(v5252)
  t504 = (v5251 | ((((v4290 == 0) ? 0x1 : 0x0) | ((v4188 == 0) ? 0x1 : 0x0)) | ((v4402 == 0) ? 0x1 : 0x0)))
  t505 = zext<?>(v5273)
  t506 = extract<63:56>(v5275)
  t507 = extract<55:48>(v5275)
  t508 = extract<47:40>(v5275)
  t509 = extract<39:32>(v5275)
  t510 = extract<31:24>(v5274)
  t511 = extract<23:16>(v5274)
  t512 = extract<15:8>(v5274)
  t513 = extract<63:56>(v5290)
  t514 = extract<55:48>(v5290)
  t515 = extract<47:40>(v5290)
  t516 = extract<39:32>(v5290)
  t517 = extract<31:24>(v5290)
  t518 = extract<23:16>(v5290)
  t519 = extract<15:8>(v5290)
  t520 = extract<63:56>(v5731)
  t521 = extract<55:48>(v5731)
  t522 = extract<47:40>(v5731)
  t523 = extract<39:32>(v5731)
  t524 = extract<31:24>(v5731)
  t525 = extract<23:16>(v5731)
  t526 = extract<15:8>(v5731)
  t527 = extract<63:56>(v6372)
  t528 = extract<55:48>(v6372)
  t529 = extract<47:40>(v6372)
  t530 = extract<39:32>(v6372)
  t531 = extract<31:24>(v6372)
  t532 = extract<23:16>(v6372)
  t533 = extract<15:8>(v6372)
  t534 = (extract<31:0>(v6442) & extract<31:0>(v6440))
  t535 = extract<63:56>(v6445)
  t536 = extract<55:48>(v6445)
  t537 = extract<47:40>(v6445)
  t538 = extract<39:32>(v6445)
  t539 = extract<31:24>(v6444)
  t540 = extract<23:16>(v6444)
  t541 = extract<15:8>(v6444)
  t542 = extract<63:56>(v6380)
  t543 = extract<55:48>(v6380)
  t544 = extract<47:40>(v6380)
  t545 = extract<39:32>(v6380)
  t546 = extract<31:24>(v6380)
  t547 = extract<23:16>(v6380)
  t548 = extract<15:8>(v6380)
  t549 = extract<63:56>(v6656)
  t550 = extract<55:48>(v6656)
  t551 = extract<47:40>(v6656)
  t552 = extract<39:32>(v6656)
  t553 = extract<31:24>(v6656)
  t554 = extract<23:16>(v6656)
  t555 = extract<15:8>(v6656)
  t556 = extract<63:56>(v6798)
  t557 = extract<55:48>(v6798)
  t558 = extract<47:40>(v6798)
  t559 = extract<39:32>(v6798)
  t560 = extract<31:24>(v6798)
  t561 = extract<23:16>(v6798)
  t562 = extract<15:8>(v6798)
  t563 = extract<31:0>(v6926)
  t564 = (extract<31:0>(v6926) + zext<?>(v6952))
  t565 = (v6958 - (v6942 + zext<?>(v6976)))
  t566 = extract<63:56>(v7172)
  t567 = extract<55:48>(v7172)
  t568 = extract<47:40>(v7172)
  t569 = extract<39:32>(v7172)
  t570 = extract<31:24>(v7172)
  t571 = extract<23:16>(v7172)
  t572 = extract<15:8>(v7172)
  t573 = extract<63:56>(v7299)
  t574 = extract<55:48>(v7299)
  t575 = extract<47:40>(v7299)
  t576 = extract<39:32>(v7299)
  t577 = extract<31:24>(v7299)
  t578 = extract<23:16>(v7299)
  t579 = extract<15:8>(v7299)
  t580 = extract<63:56>(v7498)
  t581 = extract<55:48>(v7498)
  t582 = extract<47:40>(v7498)
  t583 = extract<39:32>(v7498)
  t584 = extract<31:24>(v7498)
  t585 = extract<23:16>(v7498)
  t586 = extract<15:8>(v7498)
  t587 = extract<63:56>(v7951)
  t588 = extract<55:48>(v7951)
  t589 = extract<47:40>(v7951)
  t590 = extract<39:32>(v7951)
  t591 = extract<31:24>(v7951)
  t592 = extract<23:16>(v7951)
  t593 = extract<15:8>(v7951)
  t594 = extract<63:56>(v8092)
  t595 = extract<55:48>(v8092)
  t596 = extract<47:40>(v8092)
  t597 = extract<39:32>(v8092)
  t598 = extract<31:24>(v8092)
  t599 = extract<23:16>(v8092)
  t600 = extract<15:8>(v8092)
  t601 = extract<63:56>(v8147)
  t602 = extract<55:48>(v8147)
  t603 = extract<47:40>(v8147)
  t604 = extract<39:32>(v8147)
  t605 = extract<31:24>(v8147)
  t606 = extract<23:16>(v8147)
  t607 = extract<15:8>(v8147)
  t608 = extract<63:56>(v8414)
  t609 = extract<55:48>(v8414)
  t610 = extract<47:40>(v8414)
  t611 = extract<39:32>(v8414)
  t612 = extract<31:24>(v8414)
  t613 = extract<23:16>(v8414)
  t614 = extract<15:8>(v8414)
  t615 = extract<63:56>(v8422)
  t616 = extract<55:48>(v8422)
  t617 = extract<47:40>(v8422)
  t618 = extract<39:32>(v8422)
  t619 = extract<31:24>(v8422)
  t620 = extract<23:16>(v8422)
  t621 = extract<15:8>(v8422)
  t622 = extract<63:56>(v8454)
  t623 = extract<55:48>(v8454)
  t624 = extract<47:40>(v8454)
  t625 = extract<39:32>(v8454)
  t626 = extract<31:24>(v8454)
  t627 = extract<23:16>(v8454)
  t628 = extract<15:8>(v8454)
  t629 = extract<63:56>(v8452)
  t630 = extract<55:48>(v8452)
  t631 = extract<47:40>(v8452)
  t632 = extract<39:32>(v8452)
  t633 = extract<31:24>(v8452)
  t634 = extract<23:16>(v8452)
  t635 = extract<15:8>(v8452)
  t636 = extract<7:0>(v8600)
  t637 = (0x2 * extract<7:0>(v8600))
  t638 = (0x3 * extract<7:0>(v8600))
  t639 = (0x4 * extract<7:0>(v8600))
  t640 = (0x5 * extract<7:0>(v8600))
  t641 = (0x6 * extract<7:0>(v8600))
  t642 = (0x7 * extract<7:0>(v8600))
  t643 = (0x8 * extract<7:0>(v8600))
  t644 = (0x9 * extract<7:0>(v8600))
  t645 = (0xa * extract<7:0>(v8600))
  t646 = (0xb * extract<7:0>(v8600))
  t647 = (0xc * extract<7:0>(v8600))
  t648 = (0xd * extract<7:0>(v8600))
  t649 = (0xe * extract<7:0>(v8600))
  t650 = (0xf * extract<7:0>(v8600))
  t651 = (0x10 * extract<7:0>(v8600))
  t652 = (0x11 * extract<7:0>(v8600))
  t653 = (0x12 * extract<7:0>(v8600))
  t654 = (0x13 * extract<7:0>(v8600))
  t655 = (0x14 * extract<7:0>(v8600))
  t656 = (0x15 * extract<7:0>(v8600))
  t657 = (0x16 * extract<7:0>(v8600))
  t658 = (0x17 * extract<7:0>(v8600))
  t659 = (0x18 * extract<7:0>(v8600))
  t660 = (0x19 * extract<7:0>(v8600))
  t661 = (0x1a * extract<7:0>(v8600))
  t662 = (0x1b * extract<7:0>(v8600))
  t663 = (0x1c * extract<7:0>(v8600))
  t664 = (0x1d * extract<7:0>(v8600))
  t665 = (0x1e * extract<7:0>(v8600))
  t666 = (0x1f * extract<7:0>(v8600))
  t667 = (0x20 * extract<7:0>(v8600))
  t668 = (0x21 * extract<7:0>(v8600))
  t669 = (0x22 * extract<7:0>(v8600))
  t670 = (0x23 * extract<7:0>(v8600))
  t671 = (0x24 * extract<7:0>(v8600))
  t672 = (0x25 * extract<7:0>(v8600))
  t673 = (0x26 * extract<7:0>(v8600))
  t674 = (0x27 * extract<7:0>(v8600))
  t675 = (0x28 * extract<7:0>(v8600))
  t676 = (0x29 * extract<7:0>(v8600))
  t677 = (0x2a * extract<7:0>(v8600))
  t678 = (0x2b * extract<7:0>(v8600))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14240538e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426c9ce5: mov rbp, rsp
    rbp = v2770;

    // 0x1426c9cef: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1426c9cfa: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1426c9d02: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1426c9d35: mov rdi, rdx
    rdi = v2856;

    // 0x1426c9d3c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1426c9d58: mov rdx, rsi
    rdx = v2871;

    // 0x1426c9d5b: mov rax, rsi
    rax = v2871;

    // 0x1426c9d7c: imul rcx, rdi
    rcx = v2928;

    // 0x1426c9d93: mov r10, rsi
    r10 = v2957;

    // 0x1426c9da7: mov rdx, r8
    rdx = v2805;

    // 0x1426c9dc4: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1426c9dd4: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1426c9de6: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1426c9df2: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1426c9e01: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1426c9e10: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x1426c9e18: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1426c9e36: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1426c9e60: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1426c9e80: mov rdi, rax
    rdi = v2886;

    // 0x1426c9e83: sub rdi, rbx
    rdi = t1;

    // 0x1426c9e86: add rdi, rcx
    rdi = t2;

    // 0x1426c9e93: add rax, rdi
    rax = t3;

    // 0x1426c9e96: mov rsi, rax
    rsi = v3229;

    // 0x1426c9eb4: mov r11, rdi
    r11 = v3261;

    // 0x1426c9ec4: mov r15, r9
    r15 = v3198;

    // 0x1426c9ec7: mov rax, r9
    rax = v3198;

    // 0x1426c9eca: xor r15, r14
    r15 = v3279;

    // 0x1426c9ed1: mov rcx, r15
    rcx = v3292;

    // 0x1426c9ed8: mov r10, r15
    r10 = v3292;

    // 0x1426c9f00: mov r15, rax
    r15 = v3283;

    // 0x1426c9f03: xor r15, r11
    r15 = v3342;

    // 0x1426c9f0a: mov rcx, r15
    rcx = v3353;

    // 0x1426c9f11: mov rdx, r15
    rdx = v3353;

    // 0x1426c9f22: imul rsi, qword ptr [rbp - 0x38]
    rsi = v3237;

    // 0x1426c9f2e: mov rsi, rdx
    rsi = v3389;

    // 0x1426c9f59: mov r11, rax
    r11 = v3283;

    // 0x1426c9f60: xor r11, r10
    r11 = v3445;

    // 0x1426c9f67: mov rcx, r11
    rcx = v3467;

    // 0x1426c9f6e: mov r15, r11
    r15 = v3467;

    // 0x1426c9f75: shr r15, cl
    r15 = v3482;

    // 0x1426c9fab: xor rax, rdx
    rax = v3555;

    // 0x1426c9fb2: mov rcx, rax
    rcx = v3564;

    // 0x1426c9fb9: mov r15, rax
    r15 = v3564;

    // 0x1426c9feb: sub r8, rbx
    r8 = t4;

    // 0x1426c9fee: add r8, qword ptr [rbp - 0x10]
    r8 = t5;

    // 0x1426c9ff2: mov r15, qword ptr [rbp - 0x30]
    r15 = v3393;

    // 0x1426c9ff6: sub r8, r15
    r8 = t6;

    // 0x1426ca003: add r10, r8
    r10 = t7;

    // 0x1426ca008: imul r9, rdx
    r9 = v3323;

    // 0x1426ca010: add r10, r9
    r10 = t8;

    // 0x1426ca020: mov rsi, qword ptr [rbp - 8]
    rsi = v2983;

    // 0x1426ca054: imul rcx, qword ptr [rbp - 0x38]
    rcx = v3733;

    // 0x1426ca06d: imul r8, rdx
    r8 = v3760;

    // 0x1426ca074: mov rsi, rcx
    rsi = v3819;

    // 0x1426ca0b5: mov r14, qword ptr [rbp - 0x78]
    r14 = v2957;

    // 0x1426ca0bd: add rcx, rdx
    rcx = v3875;

    // 0x1426ca0ce: mov rdi, rbx
    rdi = v3118;

    // 0x1426ca0d1: xor rdi, rax
    rdi = t9;

    // 0x1426ca0d4: imul rdi, rax
    rdi = t10;

    // 0x1426ca0d8: mov rcx, rdi
    rcx = v3919;

    // 0x1426ca0db: shr rcx, 0x3c
    rcx = t11;

    // 0x1426ca0df: mov r11, rdi
    r11 = v3919;

    // 0x1426ca0e2: shr r11, 0x20
    r11 = t12;

    // 0x1426ca0e6: shr r11, cl
    r11 = t13;

    // 0x1426ca0f3: mov r9, rbx
    r9 = v3118;

    // 0x1426ca0f6: xor r9, r8
    r9 = t14;

    // 0x1426ca0f9: imul r9, r8
    r9 = t15;

    // 0x1426ca0fd: mov rcx, r9
    rcx = v3959;

    // 0x1426ca100: shr rcx, 0x3c
    rcx = t16;

    // 0x1426ca104: mov rdx, r9
    rdx = v3959;

    // 0x1426ca107: shr rdx, 0x20
    rdx = t17;

    // 0x1426ca10b: shr rdx, cl
    rdx = t18;

    // 0x1426ca10e: xor r11, rdi
    r11 = t19;

    // 0x1426ca111: imul r11, rax
    r11 = t20;

    // 0x1426ca115: xor rdx, r9
    rdx = t21;

    // 0x1426ca118: imul rdx, r8
    rdx = t22;

    // 0x1426ca126: mov rdi, rbx
    rdi = v3118;

    // 0x1426ca129: xor rdi, rax
    rdi = t23;

    // 0x1426ca12c: imul rdi, rax
    rdi = t24;

    // 0x1426ca130: mov rcx, rdi
    rcx = v4021;

    // 0x1426ca133: shr rcx, 0x3c
    rcx = t25;

    // 0x1426ca137: mov r8, rdi
    r8 = v4021;

    // 0x1426ca13a: shr r8, 0x20
    r8 = t26;

    // 0x1426ca13e: shr r8, cl
    r8 = t27;

    // 0x1426ca141: xor r8, rdi
    r8 = t28;

    // 0x1426ca144: imul r8, rax
    r8 = t29;

    // 0x1426ca154: xor r11, rdx
    r11 = t30;

    // 0x1426ca168: sub rax, r11
    rax = t31;

    // 0x1426ca16f: mov rax, qword ptr [rbp - 0xc0]
    rax = v2792;

    // 0x1426ca176: add rax, r11
    rax = t32;

    // 0x1426ca180: neg r11
    r11 = t33;

    // 0x1426ca18a: xor r8, rdx
    r8 = t34;

    // 0x1426ca19e: sete cl
    rcx = t35;

    // 0x1426ca1a5: setne dil
    rdi = t36;

    // 0x1426ca1a9: mov r9, rdi
    r9 = v4203;

    // 0x1426ca1bd: mov rdi, rbx
    rdi = v3118;

    // 0x1426ca1c0: xor rdi, rax
    rdi = t37;

    // 0x1426ca1c3: imul rdi, rax
    rdi = t38;

    // 0x1426ca1c7: mov rcx, rdi
    rcx = v4229;

    // 0x1426ca1ca: shr rcx, 0x3c
    rcx = t39;

    // 0x1426ca1ce: mov r8, rdi
    r8 = v4229;

    // 0x1426ca1d1: shr r8, 0x20
    r8 = t40;

    // 0x1426ca1d5: shr r8, cl
    r8 = t41;

    // 0x1426ca1d8: xor r8, rdi
    r8 = t42;

    // 0x1426ca1db: imul r8, rax
    r8 = t43;

    // 0x1426ca1df: xor r8, rdx
    r8 = t44;

    // 0x1426ca1ee: xor rax, r8
    rax = t45;

    // 0x1426ca1f8: lea rax, [r15 + rbx]
    rax = t46;

    // 0x1426ca1fc: setne cl
    rcx = t47;

    // 0x1426ca1ff: mov r8, rcx
    r8 = v4305;

    // 0x1426ca213: xor rbx, rsi
    rbx = t48;

    // 0x1426ca216: imul rbx, rsi
    rbx = t49;

    // 0x1426ca21a: mov rcx, rbx
    rcx = v4329;

    // 0x1426ca21d: shr rcx, 0x3c
    rcx = t50;

    // 0x1426ca221: mov rdi, rbx
    rdi = v4329;

    // 0x1426ca224: shr rdi, 0x20
    rdi = t51;

    // 0x1426ca228: shr rdi, cl
    rdi = t52;

    // 0x1426ca22f: xor rdi, rbx
    rdi = t53;

    // 0x1426ca232: imul rdi, rsi
    rdi = t54;

    // 0x1426ca236: xor rdi, rdx
    rdi = t55;

    // 0x1426ca239: mov r14d, r8d
    r14 = t56;

    // 0x1426ca23c: or r14b, r9b
    r14 = t57;

    // 0x1426ca24b: xor rcx, rdi
    rcx = t58;

    // 0x1426ca255: setne al
    rax = t59;

    // 0x1426ca258: mov rsi, rax
    rsi = v4415;

    // 0x1426ca280: mov rax, r10
    rax = v4358;

    // 0x1426ca287: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3079;

    // 0x1426ca28e: imul rcx, rbx
    rcx = t60;

    // 0x1426ca292: mov rdx, rcx
    rdx = v4471;

    // 0x1426ca295: shr rdx, 0x30
    rdx = t61;

    // 0x1426ca299: add edx, eax
    rdx = t62;

    // 0x1426ca29b: or r14b, sil
    r14 = t63;

    // 0x1426ca29e: mov rsi, r10
    rsi = v4358;

    // 0x1426ca2ae: mov r8, rcx
    r8 = v4471;

    // 0x1426ca2b1: shr r8, 0x18
    r8 = t64;

    // 0x1426ca2b5: add ecx, r10d
    rcx = t65;

    // 0x1426ca2bb: mov r12, r10
    r12 = v4358;

    // 0x1426ca2c1: and ecx, eax
    rcx = t66;

    // 0x1426ca2c9: seta r10b
    r10 = t67;

    // 0x1426ca2cd: add r8d, r10d
    r8 = t68;

    // 0x1426ca2d0: add esi, r8d
    rsi = t68;

    // 0x1426ca2d3: and eax, esi
    rax = t69;

    // 0x1426ca2da: seta r9b
    r9 = t70;

    // 0x1426ca2e7: sete dil
    rdi = t71;

    // 0x1426ca2eb: and edi, r10d
    rdi = t72;

    // 0x1426ca2ee: or edi, r9d
    rdi = t73;

    // 0x1426ca2f1: add edi, edx
    rdi = t74;

    // 0x1426ca2f7: setne al
    rax = t75;

    // 0x1426ca2fa: lea edx, [rax + rsi]
    rdx = t76;

    // 0x1426ca309: setne r8b
    r8 = t77;

    // 0x1426ca30d: sete r10b
    r10 = t78;

    // 0x1426ca311: and r10d, eax
    r10 = t79;

    // 0x1426ca314: or r10d, r8d
    r10 = t80;

    // 0x1426ca32e: add r11, rbx
    r11 = t81;

    // 0x1426ca331: add r11, rax
    r11 = t82;

    // 0x1426ca334: shl rsi, 0x18
    rsi = t83;

    // 0x1426ca338: or rcx, rsi
    rcx = t84;

    // 0x1426ca345: and r9, rcx
    r9 = t85;

    // 0x1426ca348: lea eax, [r10 + rdi]
    rax = t86;

    // 0x1426ca34c: dec eax
    rax = t87;

    // 0x1426ca34e: shl rdi, 0x30
    rdi = t88;

    // 0x1426ca352: or r9, rdi
    r9 = t89;

    // 0x1426ca355: movzx eax, ax
    rax = t90;

    // 0x1426ca358: shr eax, 0xf
    rax = t91;

    // 0x1426ca35b: mov r15, r12
    r15 = v4540;

    // 0x1426ca362: shr r11, 0x3f
    r11 = t92;

    // 0x1426ca366: xor r11d, r15d
    r11 = t93;

    // 0x1426ca36c: xor dil, al
    rdi = t94;

    // 0x1426ca379: mov r8, r9
    r8 = v4785;

    // 0x1426ca37c: xor r8, rdx
    r8 = t95;

    // 0x1426ca37f: imul r8, rdx
    r8 = t96;

    // 0x1426ca383: mov rcx, r8
    rcx = v4848;

    // 0x1426ca386: shr rcx, 0x3c
    rcx = t97;

    // 0x1426ca38a: mov r10, r8
    r10 = v4848;

    // 0x1426ca38d: shr r10, 0x20
    r10 = t98;

    // 0x1426ca391: shr r10, cl
    r10 = t99;

    // 0x1426ca394: and dil, r11b
    rdi = t100;

    // 0x1426ca397: xor dil, al
    rdi = t101;

    // 0x1426ca39a: xor r10, r8
    r10 = t102;

    // 0x1426ca39d: imul r10, rdx
    r10 = t103;

    // 0x1426ca3ab: mov r8, r9
    r8 = v4785;

    // 0x1426ca3ae: xor r8, rdx
    r8 = t104;

    // 0x1426ca3b1: imul r8, rdx
    r8 = t105;

    // 0x1426ca3b5: mov rcx, r8
    rcx = v4913;

    // 0x1426ca3b8: shr rcx, 0x3c
    rcx = t106;

    // 0x1426ca3bc: mov rax, r8
    rax = v4913;

    // 0x1426ca3bf: shr rax, 0x20
    rax = t107;

    // 0x1426ca3c3: shr rax, cl
    rax = t108;

    // 0x1426ca3c6: xor rax, r8
    rax = t109;

    // 0x1426ca3c9: imul rax, rdx
    rax = t110;

    // 0x1426ca3cd: xor rax, r10
    rax = t111;

    // 0x1426ca3da: mov rsi, r9
    rsi = v4785;

    // 0x1426ca3dd: xor rsi, rbx
    rsi = t112;

    // 0x1426ca3e0: imul rsi, rbx
    rsi = t113;

    // 0x1426ca3e4: mov rcx, rsi
    rcx = v4971;

    // 0x1426ca3e7: shr rcx, 0x3c
    rcx = t114;

    // 0x1426ca3eb: mov rdx, rsi
    rdx = v4971;

    // 0x1426ca3ee: shr rdx, 0x20
    rdx = t115;

    // 0x1426ca3f2: shr rdx, cl
    rdx = t116;

    // 0x1426ca3ff: xor r8, rax
    r8 = t117;

    // 0x1426ca402: xor rdx, rsi
    rdx = t118;

    // 0x1426ca405: imul rdx, rbx
    rdx = t119;

    // 0x1426ca409: xor rdx, r10
    rdx = t120;

    // 0x1426ca416: xor r9, rax
    r9 = t121;

    // 0x1426ca419: imul r9, rax
    r9 = t122;

    // 0x1426ca41d: mov rcx, r9
    rcx = v5036;

    // 0x1426ca420: shr rcx, 0x3c
    rcx = t123;

    // 0x1426ca424: mov rsi, r9
    rsi = v5036;

    // 0x1426ca427: shr rsi, 0x20
    rsi = t124;

    // 0x1426ca42b: shr rsi, cl
    rsi = t125;

    // 0x1426ca438: xor rcx, rdx
    rcx = t126;

    // 0x1426ca43b: or rcx, r8
    rcx = t127;

    // 0x1426ca43e: xor rsi, r9
    rsi = t128;

    // 0x1426ca441: imul rsi, rax
    rsi = t129;

    // 0x1426ca445: xor rsi, r10
    rsi = t130;

    // 0x1426ca452: xor rax, rsi
    rax = t131;

    // 0x1426ca455: or rax, rcx
    rax = t132;

    // 0x1426ca458: not dil
    rdi = t133;

    // 0x1426ca45b: setne r8b
    r8 = t134;

    // 0x1426ca45f: and r8b, dil
    r8 = t135;

    // 0x1426ca462: xor r15b, r8b
    r15 = t136;

    // 0x1426ca46f: mov rdx, r12
    rdx = v4540;

    // 0x1426ca472: xor rdx, rax
    rdx = v5133;

    // 0x1426ca479: mov rcx, rdx
    rcx = v5144;

    // 0x1426ca480: mov rdi, rdx
    rdi = v5144;

    // 0x1426ca48a: and r15b, r11b
    r15 = t137;

    // 0x1426ca49e: mov rsi, r12
    rsi = v4540;

    // 0x1426ca4a1: mov r9, r12
    r9 = v4540;

    // 0x1426ca4a4: xor rsi, rax
    rsi = v5191;

    // 0x1426ca4ab: mov rcx, rsi
    rcx = v5204;

    // 0x1426ca4b2: mov rdx, rsi
    rdx = v5204;

    // 0x1426ca4c3: xor r15b, r8b
    r15 = t138;

    // 0x1426ca4c6: movzx eax, r15b
    rax = t139;

    // 0x1426ca4d1: or al, r14b
    rax = t140;

    // 0x1426ca4d4: movzx eax, al
    rax = t141;

    // 0x1426ca4de: mov r13, qword ptr [rbp - 0x20]
    r13 = v4100;

    // 0x1426ca4e2: imul r13, rax
    r13 = t142;

    // 0x1426ca4ea: mov r11, qword ptr [rbp - 0x70]
    r11 = v2807;

    // 0x1426ca4f1: mov r8, qword ptr [rbp - 0x38]
    r8 = v2856;

    // 0x1426ca4ff: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4140;

    // 0x1426ca506: sub r12, r13
    r12 = t143;

    // 0x1426ca513: add rbx, r12
    rbx = t144;

    // 0x1426ca516: imul rbx, rax
    rbx = v5341;

    // 0x1426ca540: mov r10, r9
    r10 = v5195;

    // 0x1426ca543: mov rdi, r9
    rdi = v5195;

    // 0x1426ca546: xor rdi, rsi
    rdi = v5389;

    // 0x1426ca54d: mov rcx, rdi
    rcx = v5402;

    // 0x1426ca554: mov r9, rdi
    r9 = v5402;

    // 0x1426ca592: mov rdi, r10
    rdi = v5391;

    // 0x1426ca599: xor rdi, rsi
    rdi = v5487;

    // 0x1426ca5a0: mov rcx, rdi
    rcx = v5509;

    // 0x1426ca5a7: mov r9, rdi
    r9 = v5509;

    // 0x1426ca5b5: mov r14, qword ptr [rbp - 0x28]
    r14 = v3889;

    // 0x1426ca5b9: mov r15, qword ptr [rbp - 0x50]
    r15 = v4065;

    // 0x1426ca5f8: mov r8, rsi
    r8 = v5618;

    // 0x1426ca609: mov rsi, r10
    rsi = v5391;

    // 0x1426ca60c: xor rsi, rax
    rsi = v5638;

    // 0x1426ca613: mov rcx, rsi
    rcx = v5649;

    // 0x1426ca61a: mov rdi, rsi
    rdi = v5649;

    // 0x1426ca632: lea rax, [r12 + rdi]
    rax = t145;

    // 0x1426ca636: sub rax, rbx
    rax = t146;

    // 0x1426ca643: add rdi, rax
    rdi = t147;

    // 0x1426ca64a: lea rcx, [rbx + rdi]
    rcx = v5349;

    // 0x1426ca655: mov rax, r12
    rax = v5331;

    // 0x1426ca658: sub rax, rcx
    rax = t148;

    // 0x1426ca665: add r8, rax
    r8 = t149;

    // 0x1426ca672: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3283;

    // 0x1426ca676: xor rdx, rax
    rdx = v5764;

    // 0x1426ca67d: mov rcx, rdx
    rcx = v5775;

    // 0x1426ca684: mov rsi, rdx
    rsi = v5775;

    // 0x1426ca69d: mov r13, qword ptr [rbp - 0x78]
    r13 = v2957;

    // 0x1426ca6b2: lea r9, [r12 + rsi]
    r9 = t150;

    // 0x1426ca6b6: sub r9, rbx
    r9 = t151;

    // 0x1426ca6b9: sub r9, rdi
    r9 = v5863;

    // 0x1426ca6bc: sub r9, r8
    r9 = v5871;

    // 0x1426ca6c9: mov r10, qword ptr [rbp - 0x48]
    r10 = v3066;

    // 0x1426ca6cd: mov r14, r10
    r14 = v5889;

    // 0x1426ca6d7: mov rcx, r14
    rcx = v5900;

    // 0x1426ca6de: mov rdx, r14
    rdx = v5900;

    // 0x1426ca6f2: add rsi, r9
    rsi = t152;

    // 0x1426ca706: mov r11, r10
    r11 = v5889;

    // 0x1426ca710: mov rcx, r11
    rcx = v5961;

    // 0x1426ca717: mov r15, r11
    r15 = v5961;

    // 0x1426ca742: mov r15, r10
    r15 = v5889;

    // 0x1426ca74c: mov rcx, r15
    rcx = v6028;

    // 0x1426ca753: mov r9, r15
    r9 = v6028;

    // 0x1426ca771: mov rax, r10
    rax = v5889;

    // 0x1426ca77b: mov rcx, rax
    rcx = v6086;

    // 0x1426ca782: mov r15, rax
    r15 = v6086;

    // 0x1426ca7b3: mov r9, qword ptr [rbp - 0x10]
    r9 = v3682;

    // 0x1426ca7dd: mov rcx, r10
    rcx = v6207;

    // 0x1426ca7e4: mov r9, r10
    r9 = v6207;

    // 0x1426ca7f8: add r9, r12
    r9 = t153;

    // 0x1426ca7fb: sub r9, rbx
    r9 = t154;

    // 0x1426ca7fe: sub r9, rdi
    r9 = v6262;

    // 0x1426ca801: sub r9, r8
    r9 = v6270;

    // 0x1426ca804: sub r9, rsi
    r9 = v6278;

    // 0x1426ca811: add rax, r9
    rax = t155;

    // 0x1426ca814: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5290;

    // 0x1426ca818: add rcx, qword ptr [rbp - 0xb0]
    rcx = t156;

    // 0x1426ca81f: add rcx, qword ptr [rbp - 0xc8]
    rcx = t157;

    // 0x1426ca826: add rcx, r8
    rcx = v6314;

    // 0x1426ca829: add rcx, rsi
    rcx = v6322;

    // 0x1426ca82c: mov rdx, rcx
    rdx = v6330;

    // 0x1426ca839: add rcx, rdx
    rcx = t158;

    // 0x1426ca847: add rcx, rax
    rcx = v6342;

    // 0x1426ca84a: mov r11, rcx
    r11 = v6372;

    // 0x1426ca85b: mov r8, qword ptr [rbp - 0x70]
    r8 = v2807;

    // 0x1426ca862: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3028;

    // 0x1426ca866: sub rax, rdi
    rax = t159;

    // 0x1426ca873: add rdx, rax
    rdx = t160;

    // 0x1426ca878: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4397;

    // 0x1426ca87f: or rcx, qword ptr [rbp - 0xf8]
    rcx = t161;

    // 0x1426ca886: sete al
    rax = t162;

    // 0x1426ca889: mov rsi, qword ptr [rbp - 8]
    rsi = v4190;

    // 0x1426ca88d: and esi, eax
    rsi = t163;

    // 0x1426ca898: mov r8, qword ptr [rbp - 0x80]
    r8 = v3283;

    // 0x1426ca89c: mov rax, r8
    rax = v6469;

    // 0x1426ca8a2: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5253;

    // 0x1426ca8a9: mov rcx, r9
    rcx = v6480;

    // 0x1426ca8ac: or rcx, rsi
    rcx = t164;

    // 0x1426ca8af: mov rbx, rsi
    rbx = v6445;

    // 0x1426ca8b6: imul rcx, rdx
    rcx = t165;

    // 0x1426ca8ba: mov rdx, rdi
    rdx = v6404;

    // 0x1426ca8bd: add rdx, rcx
    rdx = t166;

    // 0x1426ca8c0: sub rax, rdx
    rax = t167;

    // 0x1426ca8c3: mov rsi, rdx
    rsi = v6510;

    // 0x1426ca8c6: mov r14, qword ptr [rbp - 0x90]
    r14 = v5311;

    // 0x1426ca8cd: imul rax, r14
    rax = v6518;

    // 0x1426ca8d1: add rcx, rax
    rcx = t168;

    // 0x1426ca8d4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5391;

    // 0x1426ca8d8: sub rdx, rsi
    rdx = t169;

    // 0x1426ca8db: sub rdx, rax
    rdx = t170;

    // 0x1426ca8de: add rax, rsi
    rax = t171;

    // 0x1426ca8e1: neg rcx
    rcx = t172;

    // 0x1426ca8e4: mov rsi, rcx
    rsi = v6568;

    // 0x1426ca8e7: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5618;

    // 0x1426ca8ef: sub rdx, rsi
    rdx = v6552;

    // 0x1426ca8f2: sub rcx, rsi
    rcx = v6568;

    // 0x1426ca8f5: add rax, rsi
    rax = v6560;

    // 0x1426ca8f8: mov r10, qword ptr [rbp - 0x18]
    r10 = v5844;

    // 0x1426ca900: sub rcx, rdx
    rcx = v6592;

    // 0x1426ca903: add rax, rdx
    rax = v6600;

    // 0x1426ca906: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6160;

    // 0x1426ca90a: or rdx, r15
    rdx = v6350;

    // 0x1426ca911: mov r13, rdx
    r13 = v6632;

    // 0x1426ca918: add rax, rcx
    rax = v6622;

    // 0x1426ca91b: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2673;

    // 0x1426ca929: mov rcx, r9
    rcx = v6480;

    // 0x1426ca92c: mov r11, r9
    r11 = v6480;

    // 0x1426ca92f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3053;

    // 0x1426ca933: imul rcx, rdx
    rcx = t173;

    // 0x1426ca941: imul rax, rcx
    rax = t174;

    // 0x1426ca945: add rax, rdx
    rax = t175;

    // 0x1426ca948: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3146;

    // 0x1426ca94c: sub rsi, rdx
    rsi = t176;

    // 0x1426ca959: imul rdx, rcx
    rdx = t177;

    // 0x1426ca95d: add rsi, rdx
    rsi = t178;

    // 0x1426ca960: imul rsi, r14
    rsi = v6728;

    // 0x1426ca964: add rax, rsi
    rax = t179;

    // 0x1426ca967: sub rdx, rsi
    rdx = t180;

    // 0x1426ca96a: or r13, r10
    r13 = v6608;

    // 0x1426ca971: mov rcx, rdi
    rcx = v6578;

    // 0x1426ca974: or rcx, r13
    rcx = v6756;

    // 0x1426ca97f: add rdx, rax
    rdx = v6740;

    // 0x1426ca990: mov r12, qword ptr [rbp - 0x98]
    r12 = v3079;

    // 0x1426ca997: mov rsi, r12
    rsi = v6819;

    // 0x1426ca99a: imul rsi, rax
    rsi = t181;

    // 0x1426ca99e: add rsi, rax
    rsi = t182;

    // 0x1426ca9a1: imul rsi, rbx
    rsi = t183;

    // 0x1426ca9af: mov r9, r12
    r9 = v6819;

    // 0x1426ca9b2: imul r9, rax
    r9 = t184;

    // 0x1426ca9b6: sub r9, rsi
    r9 = t185;

    // 0x1426ca9b9: add r9, rax
    r9 = t186;

    // 0x1426ca9bc: mov rcx, r8
    rcx = v6469;

    // 0x1426ca9bf: or rcx, r12
    rcx = v6819;

    // 0x1426ca9c2: lea rdx, [r8 + r12]
    rdx = v6819;

    // 0x1426ca9c6: mov rbx, rdx
    rbx = v6872;

    // 0x1426ca9d6: mov r13, r12
    r13 = v6819;

    // 0x1426ca9d9: imul r13, rcx
    r13 = t187;

    // 0x1426ca9dd: imul r9, r11
    r9 = t188;

    // 0x1426ca9e1: mov r10, r11
    r10 = v6690;

    // 0x1426ca9ee: mov rcx, r12
    rcx = v6819;

    // 0x1426ca9f1: imul rcx, r11
    rcx = t189;

    // 0x1426ca9ff: mov r15, r8
    r15 = v6469;

    // 0x1426caa05: and rbx, r14
    rbx = t190;

    // 0x1426caa08: mov rax, r12
    rax = v6819;

    // 0x1426caa0b: shr rax, 0x22
    rax = t191;

    // 0x1426caa16: or edi, eax
    rdi = t192;

    // 0x1426caa1b: adc r8d, eax
    r8 = t193;

    // 0x1426caa24: sbb r8d, edi
    r8 = t194;

    // 0x1426caa27: shl r8, 0x22
    r8 = t195;

    // 0x1426caa2b: or r8, rdx
    r8 = v6991;

    // 0x1426caa2e: mov rdx, r11
    rdx = v6898;

    // 0x1426caa34: imul r11, r12
    r11 = t196;

    // 0x1426caa42: imul rax, r12
    rax = t197;

    // 0x1426caa46: sub rdx, rsi
    rdx = t198;

    // 0x1426caa49: add rcx, rdx
    rcx = t199;

    // 0x1426caa4c: add r11, rdx
    r11 = t200;

    // 0x1426caa4f: add rax, rdx
    rax = t201;

    // 0x1426caa52: add rsi, r13
    rsi = t202;

    // 0x1426caa55: add rcx, r8
    rcx = t203;

    // 0x1426caa58: sub rcx, r9
    rcx = t204;

    // 0x1426caa5b: sub r11, r9
    r11 = t205;

    // 0x1426caa5e: sub rax, r9
    rax = t206;

    // 0x1426caa61: add rsi, r9
    rsi = t207;

    // 0x1426caa64: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5311;

    // 0x1426caa6b: imul rcx, rbx
    rcx = v7072;

    // 0x1426caa6f: sub r11, rcx
    r11 = t208;

    // 0x1426caa72: sub rax, rcx
    rax = t209;

    // 0x1426caa75: add rsi, rcx
    rsi = t210;

    // 0x1426caa78: mov r15, qword ptr [rbp - 0x28]
    r15 = v5618;

    // 0x1426caa80: sub rax, r11
    rax = v7118;

    // 0x1426caa83: add rsi, r11
    rsi = v7126;

    // 0x1426caa90: add rsi, rcx
    rsi = t211;

    // 0x1426caa93: mov r12, qword ptr [rbp - 0x60]
    r12 = v6756;

    // 0x1426caa9b: add rsi, rax
    rsi = v7158;

    // 0x1426caa9e: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2673;

    // 0x1426caaa9: mov rdx, qword ptr [rbp - 8]
    rdx = v6445;

    // 0x1426caaad: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3092;

    // 0x1426caab4: imul rdx, rdi
    rdx = t212;

    // 0x1426caac2: imul rax, rdx
    rax = t213;

    // 0x1426caad0: imul rcx, rdx
    rcx = t214;

    // 0x1426caad4: add rax, rdi
    rax = t215;

    // 0x1426caae1: imul rdx, rdi
    rdx = t216;

    // 0x1426caae5: add rdx, rcx
    rdx = t217;

    // 0x1426caae8: imul rdx, r10
    rdx = t218;

    // 0x1426caaec: sub rcx, rdx
    rcx = t219;

    // 0x1426caaef: mov rsi, rcx
    rsi = v7239;

    // 0x1426caaf2: sub rsi, rdi
    rsi = t220;

    // 0x1426caaf5: add rsi, r8
    rsi = t221;

    // 0x1426caaf8: add rdx, rax
    rdx = t222;

    // 0x1426caafb: imul rsi, rbx
    rsi = v7257;

    // 0x1426caaff: sub rcx, rsi
    rcx = t223;

    // 0x1426cab02: add rdx, rsi
    rdx = t224;

    // 0x1426cab05: mov r14, qword ptr [rbp - 0x68]
    r14 = v6776;

    // 0x1426cab0d: add rdx, rcx
    rdx = v7285;

    // 0x1426cab17: mov r8, r9
    r8 = v7180;

    // 0x1426cab28: mov r11, qword ptr [rbp - 0x30]
    r11 = v5391;

    // 0x1426cab30: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5275;

    // 0x1426cab37: mov rax, r9
    rax = v7330;

    // 0x1426cab50: add rcx, rsi
    rcx = v7326;

    // 0x1426cab5b: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3105;

    // 0x1426cab62: add rdi, rdx
    rdi = v7362;

    // 0x1426cab65: add rax, rdi
    rax = v7364;

    // 0x1426cab68: mov rsi, qword ptr [rbp - 0x148]
    rsi = v2826;

    // 0x1426cab6f: or rsi, r12
    rsi = v7166;

    // 0x1426cab72: or r12, rbx
    r12 = v7104;

    // 0x1426cab75: or r12, r15
    r12 = v7389;

    // 0x1426cab7c: add rax, rcx
    rax = v7346;

    // 0x1426cab7f: mov r12, r8
    r12 = v7318;

    // 0x1426cab89: mov rax, r10
    rax = v6896;

    // 0x1426cab8c: mov r8, qword ptr [rbp - 0x138]
    r8 = v3120;

    // 0x1426cab93: imul rax, r8
    rax = t225;

    // 0x1426caba1: imul rcx, rax
    rcx = t226;

    // 0x1426caba5: add rcx, r8
    rcx = t227;

    // 0x1426caba8: mov rdi, rdx
    rdi = v7362;

    // 0x1426cabab: sub rdi, r8
    rdi = t228;

    // 0x1426cabb8: imul rdx, rax
    rdx = t229;

    // 0x1426cabbc: add rdi, rdx
    rdi = t230;

    // 0x1426cabbf: imul rdi, rbx
    rdi = v7466;

    // 0x1426cabc3: add rcx, rdi
    rcx = t231;

    // 0x1426cabc6: sub rdx, rdi
    rdx = t232;

    // 0x1426cabcd: add rdx, rcx
    rdx = v7478;

    // 0x1426cabd8: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5599;

    // 0x1426cabe6: mov rax, rsi
    rax = v7382;

    // 0x1426cabe9: or rax, qword ptr [rbp - 0x100]
    rax = v5376;

    // 0x1426cabf3: mov rcx, rax
    rcx = v7535;

    // 0x1426cac00: imul rax, rcx
    rax = v7544;

    // 0x1426cac21: mov rax, qword ptr [rbp - 0x38]
    rax = v2856;

    // 0x1426cac25: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2957;

    // 0x1426cac2e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4305;

    // 0x1426cac35: or rdx, rax
    rdx = t233;

    // 0x1426cac38: mov rax, qword ptr [rbp - 0x108]
    rax = v4415;

    // 0x1426cac3f: or rax, qword ptr [rbp - 0x118]
    rax = t234;

    // 0x1426cac46: or rax, rdx
    rax = t235;

    // 0x1426cac49: mov rsi, rax
    rsi = v7611;

    // 0x1426cac54: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3542;

    // 0x1426cac63: mov r14, qword ptr [rbp - 0x48]
    r14 = v6350;

    // 0x1426cac67: or rsi, r14
    rsi = v7618;

    // 0x1426cac6a: or rdx, rsi
    rdx = v7647;

    // 0x1426cac6d: or rdx, r15
    rdx = v7654;

    // 0x1426cac70: or rdx, r10
    rdx = t236;

    // 0x1426cac73: mov r13, r10
    r13 = v6896;

    // 0x1426cac80: imul rcx, rdx
    rcx = t237;

    // 0x1426cac84: mov rax, rdx
    rax = v7668;

    // 0x1426cac91: mul rdx
    rax = t238;
    rdx = t239;

    // 0x1426cac94: add rdx, rcx
    rdx = t240;

    // 0x1426caca1: add rax, rcx
    rax = t241;

    // 0x1426cacae: adc rcx, rdx
    rcx = t242;

    // 0x1426cacb1: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3172;

    // 0x1426cacbc: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3159;

    // 0x1426cacca: add rdx, rsi
    rdx = v7728;

    // 0x1426caccd: add rdx, rcx
    rdx = v7722;

    // 0x1426cacee: mov r10, qword ptr [rbp - 0x160]
    r10 = v3185;

    // 0x1426cacf5: imul rdx, r10
    rdx = t243;

    // 0x1426cad03: mov rcx, r9
    rcx = v7330;

    // 0x1426cad06: imul rsi, r9
    rsi = t244;

    // 0x1426cad14: imul rdi, r9
    rdi = t245;

    // 0x1426cad18: imul rcx, r10
    rcx = t246;

    // 0x1426cad26: mov r9, rcx
    r9 = v7799;

    // 0x1426cad29: imul r9, r8
    r9 = t247;

    // 0x1426cad2d: add r9, rdx
    r9 = t248;

    // 0x1426cad30: imul rcx, rax
    rcx = t249;

    // 0x1426cad38: imul rax, r10
    rax = t250;

    // 0x1426cad3c: imul r10, r8
    r10 = t251;

    // 0x1426cad40: add rax, rcx
    rax = t252;

    // 0x1426cad43: mov r8, r11
    r8 = v7324;

    // 0x1426cad46: add r8, rax
    r8 = v7833;

    // 0x1426cad49: imul r8, rbx
    r8 = v7843;

    // 0x1426cad4d: sub rcx, r8
    rcx = t253;

    // 0x1426cad50: add rcx, r10
    rcx = t254;

    // 0x1426cad53: add rax, qword ptr [rbp - 0x80]
    rax = v7833;

    // 0x1426cad57: mov rdx, rcx
    rdx = v7863;

    // 0x1426cad5e: sub rax, r8
    rax = t255;

    // 0x1426cad61: sub rax, rdx
    rax = v7885;

    // 0x1426cad64: mov r11, qword ptr [rbp - 0x18]
    r11 = v5844;

    // 0x1426cad6c: sub rcx, rdx
    rcx = v7863;

    // 0x1426cad6f: sub rcx, rax
    rcx = v7907;

    // 0x1426cad77: add r8, r9
    r8 = t256;

    // 0x1426cad7a: add r8, rdx
    r8 = v7927;

    // 0x1426cad7d: add r8, rax
    r8 = v7935;

    // 0x1426cad80: add r8, rcx
    r8 = v7943;

    // 0x1426cad95: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2792;

    // 0x1426cad9f: imul rax, qword ptr [rbp - 8]
    rax = t257;

    // 0x1426cadae: sub rcx, rax
    rcx = t258;

    // 0x1426cadb1: imul rcx, r13
    rcx = t259;

    // 0x1426cadb5: lea rdx, [rax + rcx]
    rdx = t260;

    // 0x1426cadb9: mov r9, qword ptr [rbp - 0x50]
    r9 = v5689;

    // 0x1426cadbd: sub r9, rdx
    r9 = t261;

    // 0x1426cadca: add r8, r9
    r8 = t262;

    // 0x1426cadd1: add rdx, r10
    rdx = t263;

    // 0x1426cadd4: add rdx, r8
    rdx = v8026;

    // 0x1426cade1: sub r9, rdx
    r9 = t264;

    // 0x1426cade4: add rax, r10
    rax = t265;

    // 0x1426cade7: add rax, rcx
    rax = t266;

    // 0x1426cadea: add rax, r8
    rax = v8060;

    // 0x1426cadf7: add rcx, rax
    rcx = t267;

    // 0x1426cadfa: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6160;

    // 0x1426cae02: add rcx, r9
    rcx = v8078;

    // 0x1426cae0d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4140;

    // 0x1426cae14: sub rcx, r10
    rcx = t268;

    // 0x1426cae21: add rax, rcx
    rax = t269;

    // 0x1426cae2e: add rcx, qword ptr [rbp - 0xb0]
    rcx = t270;

    // 0x1426cae39: mov r9, rdx
    r9 = v8086;

    // 0x1426cae3c: add rcx, rax
    rcx = v8133;

    // 0x1426cae7c: add rax, rdi
    rax = t271;

    // 0x1426cae7f: imul rax, rbx
    rax = v8210;

    // 0x1426cae83: sub rdi, rax
    rdi = t272;

    // 0x1426cae90: add rcx, rdi
    rcx = t273;

    // 0x1426cae97: sub rdi, rcx
    rdi = v8222;

    // 0x1426caea4: add rdx, rdi
    rdx = t274;

    // 0x1426caeab: sub rdi, rdx
    rdi = v8244;

    // 0x1426caeb8: add r8, rdi
    r8 = t275;

    // 0x1426caebf: sub rdi, r8
    rdi = v8266;

    // 0x1426caecc: add r9, rdi
    r9 = t276;

    // 0x1426caed3: add rsi, qword ptr [rbp - 0xb8]
    rsi = t277;

    // 0x1426caeda: add rsi, rax
    rsi = t278;

    // 0x1426caedd: add rsi, rcx
    rsi = v8318;

    // 0x1426caee0: add rsi, rdx
    rsi = v8326;

    // 0x1426caee3: add rsi, r8
    rsi = v8334;

    // 0x1426caee6: add rsi, r9
    rsi = v8342;

    // 0x1426caef3: add rax, rsi
    rax = t279;

    // 0x1426caef6: add rax, qword ptr [rbp - 0x20]
    rax = t280;

    // 0x1426caf01: pop rbp
    rbp = v2057;

    // 0x14046eb14: mov rsp, r12
    rsp = v7415;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6656;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6798;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7172;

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
    r9 = v7299;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7407;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7498;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7560;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7951;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8408;

    // 0x14014ff7b: mov rax, rcx
    rax = v8402;

    // 0x14014ff88: mov r10, rsi
    r10 = v8536;

    // 0x14014ff8b: imul r10, r8
    r10 = t281;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8544;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t282;

    // 0x14014ff96: mov rcx, r10
    rcx = v8544;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t283;

    // 0x14014ff9d: shr rbx, cl
    rbx = t284;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8458;

    // 0x14014ffa3: xor rbx, r10
    rbx = t285;

    // 0x14014ffa6: imul rbx, r8
    rbx = t286;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t287;

    // 0x14014ffad: shl rax, 0x30
    rax = t288;

    // 0x14014ffb1: or rax, r9
    rax = t289;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t290;

    // 0x14014ffc9: neg rcx
    rcx = t291;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t292;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t293;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t294;

    // 0x14014fff8: imul rdx, rbx
    rdx = t295;

    // 0x140150003: sub r9, rdx
    r9 = t296;

    // 0x140150006: mov rdx, rax
    rdx = v8600;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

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

    // 0x14041b4b2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14240539f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424053b0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426c9ce4: push rbp
    *(uint8_t*)0x7fff001fee37 = t353;
    *(uint8_t*)0x7fff001fee36 = t354;
    *(uint8_t*)0x7fff001fee35 = t355;
    *(uint8_t*)0x7fff001fee34 = t356;
    *(uint8_t*)0x7fff001fee33 = t357;
    *(uint8_t*)0x7fff001fee32 = t358;
    *(uint8_t*)0x7fff001fee31 = t359;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426c9cf3: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x67;
    *(uint8_t*)0x7fff001fed76 = 0xd3;
    *(uint8_t*)0x7fff001fed75 = 0xc7;
    *(uint8_t*)0x7fff001fed74 = 0xba;
    *(uint8_t*)0x7fff001fed73 = 0x92;
    *(uint8_t*)0x7fff001fed72 = 0x5b;
    *(uint8_t*)0x7fff001fed71 = 0x62;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1426c9d16: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa0af2fd50a127b3;

    // 0x1426c9d1c: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2826;

    // 0x1426c9d2f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa0af2fd50a127b4;

    // 0x1426c9d38: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2856;

    // 0x1426c9d5e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v2871;

    // 0x1426c9d68: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2882;

    // 0x1426c9d8c: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xe58de2318751d37c;

    // 0x1426c9d96: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2957;

    // 0x1426c9dad: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2983;

    // 0x1426c9dc9: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t381;
    *(uint8_t*)0x7fff001fedde = t382;
    *(uint8_t*)0x7fff001feddd = t383;
    *(uint8_t*)0x7fff001feddc = t384;
    *(uint8_t*)0x7fff001feddb = t385;
    *(uint8_t*)0x7fff001fedda = t386;
    *(uint8_t*)0x7fff001fedd9 = t387;
    *(uint64_t*)0x7fff001fedd8 = v3028;

    // 0x1426c9dd9: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t388;
    *(uint8_t*)0x7fff001fedce = t389;
    *(uint8_t*)0x7fff001fedcd = t390;
    *(uint8_t*)0x7fff001fedcc = t391;
    *(uint8_t*)0x7fff001fedcb = t392;
    *(uint8_t*)0x7fff001fedca = t393;
    *(uint8_t*)0x7fff001fedc9 = t394;
    *(uint64_t*)0x7fff001fedc8 = v3053;

    // 0x1426c9de2: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3066;

    // 0x1426c9deb: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t395;
    *(uint8_t*)0x7fff001fed9e = t396;
    *(uint8_t*)0x7fff001fed9d = t397;
    *(uint8_t*)0x7fff001fed9c = t398;
    *(uint8_t*)0x7fff001fed9b = t399;
    *(uint8_t*)0x7fff001fed9a = t400;
    *(uint8_t*)0x7fff001fed99 = t401;
    *(uint64_t*)0x7fff001fed98 = v3079;

    // 0x1426c9dfa: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t402;
    *(uint8_t*)0x7fff001fed16 = t403;
    *(uint8_t*)0x7fff001fed15 = t404;
    *(uint8_t*)0x7fff001fed14 = t405;
    *(uint8_t*)0x7fff001fed13 = t406;
    *(uint8_t*)0x7fff001fed12 = t407;
    *(uint8_t*)0x7fff001fed11 = t408;
    *(uint64_t*)0x7fff001fed10 = v3092;

    // 0x1426c9e09: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3105;

    // 0x1426c9e20: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t409;
    *(uint8_t*)0x7fff001fecfe = t410;
    *(uint8_t*)0x7fff001fecfd = t411;
    *(uint8_t*)0x7fff001fecfc = t412;
    *(uint8_t*)0x7fff001fecfb = t413;
    *(uint8_t*)0x7fff001fecfa = t414;
    *(uint8_t*)0x7fff001fecf9 = t415;
    *(uint64_t*)0x7fff001fecf8 = v3120;

    // 0x1426c9e2f: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3133;

    // 0x1426c9e3e: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t416;
    *(uint8_t*)0x7fff001fedd6 = t417;
    *(uint8_t*)0x7fff001fedd5 = t418;
    *(uint8_t*)0x7fff001fedd4 = t419;
    *(uint8_t*)0x7fff001fedd3 = t420;
    *(uint8_t*)0x7fff001fedd2 = t421;
    *(uint8_t*)0x7fff001fedd1 = t422;
    *(uint64_t*)0x7fff001fedd0 = v3146;

    // 0x1426c9e4a: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3159;

    // 0x1426c9e59: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3172;

    // 0x1426c9e68: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t423;
    *(uint8_t*)0x7fff001fecd6 = t424;
    *(uint8_t*)0x7fff001fecd5 = t425;
    *(uint8_t*)0x7fff001fecd4 = t426;
    *(uint8_t*)0x7fff001fecd3 = t427;
    *(uint8_t*)0x7fff001fecd2 = t428;
    *(uint8_t*)0x7fff001fecd1 = t429;
    *(uint64_t*)0x7fff001fecd0 = v3185;

    // 0x1426c9ea6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3241;

    // 0x1426c9f27: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t430;
    *(uint8_t*)0x7fff001fee06 = t431;
    *(uint8_t*)0x7fff001fee05 = t432;
    *(uint8_t*)0x7fff001fee04 = t433;
    *(uint8_t*)0x7fff001fee03 = t434;
    *(uint8_t*)0x7fff001fee02 = t435;
    *(uint8_t*)0x7fff001fee01 = t436;
    *(uint64_t*)0x7fff001fee00 = v3393;

    // 0x1426c9f3e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426c9f48: mov dword ptr [rbp - 0x88], r11d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x1;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x1426c9f5c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3283;

    // 0x1426c9f82: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3389;

    // 0x1426c9f93: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426c9f9a: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3542;

    // 0x1426c9fdf: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426c9fe5: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x1426ca00c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3682;

    // 0x1426ca0c0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3889;

    // 0x1426ca150: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4065;

    // 0x1426ca157: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1426ca16b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t437;
    *(uint8_t*)0x7fff001fee16 = t438;
    *(uint8_t*)0x7fff001fee15 = t439;
    *(uint8_t*)0x7fff001fee14 = t440;
    *(uint8_t*)0x7fff001fee13 = t441;
    *(uint8_t*)0x7fff001fee12 = t442;
    *(uint8_t*)0x7fff001fee11 = t443;
    *(uint64_t*)0x7fff001fee10 = v4100;

    // 0x1426ca179: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t444;
    *(uint8_t*)0x7fff001fed86 = t445;
    *(uint8_t*)0x7fff001fed85 = t446;
    *(uint8_t*)0x7fff001fed84 = t447;
    *(uint8_t*)0x7fff001fed83 = t448;
    *(uint8_t*)0x7fff001fed82 = t449;
    *(uint8_t*)0x7fff001fed81 = t450;
    *(uint64_t*)0x7fff001fed80 = v4121;

    // 0x1426ca183: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t451;
    *(uint8_t*)0x7fff001fed8e = t452;
    *(uint8_t*)0x7fff001fed8d = t453;
    *(uint8_t*)0x7fff001fed8c = t454;
    *(uint8_t*)0x7fff001fed8b = t455;
    *(uint8_t*)0x7fff001fed8a = t456;
    *(uint8_t*)0x7fff001fed89 = t457;
    *(uint64_t*)0x7fff001fed88 = v4140;

    // 0x1426ca19b: cmp r8, rax
    *(bytes<0>*)<sym> = t458;

    // 0x1426ca1a1: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4190;

    // 0x1426ca1ac: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4203;

    // 0x1426ca1f1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t459;
    *(uint8_t*)0x7fff001fed3e = t460;
    *(uint8_t*)0x7fff001fed3d = t461;
    *(uint8_t*)0x7fff001fed3c = t462;
    *(uint8_t*)0x7fff001fed3b = t463;
    *(uint8_t*)0x7fff001fed3a = t464;
    *(uint8_t*)0x7fff001fed39 = t465;
    *(uint64_t*)0x7fff001fed38 = v4285;

    // 0x1426ca202: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4305;

    // 0x1426ca239: mov r14d, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x1426ca24e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t467;
    *(uint8_t*)0x7fff001fed4e = t468;
    *(uint8_t*)0x7fff001fed4d = t469;
    *(uint8_t*)0x7fff001fed4c = t470;
    *(uint8_t*)0x7fff001fed4b = t471;
    *(uint8_t*)0x7fff001fed4a = t472;
    *(uint8_t*)0x7fff001fed49 = t473;
    *(uint64_t*)0x7fff001fed48 = v4397;

    // 0x1426ca25b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4415;

    // 0x1426ca26c: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x8c;
    *(uint8_t*)0x7fff001fedc6 = 0xa0;
    *(uint8_t*)0x7fff001fedc5 = 0x4d;
    *(uint8_t*)0x7fff001fedc4 = 0xde;
    *(uint8_t*)0x7fff001fedc3 = 0xd6;
    *(uint8_t*)0x7fff001fedc2 = 0x16;
    *(uint8_t*)0x7fff001fedc1 = 0x8e;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x1426ca299: add edx, eax
    *(bytes<0>*)<sym> = t474;

    // 0x1426ca2b5: add ecx, r10d
    *(bytes<0>*)<sym> = t475;

    // 0x1426ca2c1: and ecx, eax
    *(bytes<0>*)<sym> = t476;

    // 0x1426ca2c6: cmp r9d, ecx
    *(bytes<0>*)<sym> = t477;

    // 0x1426ca2cd: add r8d, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x1426ca2d3: and eax, esi
    *(bytes<0>*)<sym> = t479;

    // 0x1426ca2d8: cmp edi, eax
    *(bytes<0>*)<sym> = t480;

    // 0x1426ca2e0: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t481;

    // 0x1426ca2eb: and edi, r10d
    *(bytes<0>*)<sym> = t482;

    // 0x1426ca2ee: or edi, r9d
    *(bytes<0>*)<sym> = t483;

    // 0x1426ca2f1: add edi, edx
    *(bytes<0>*)<sym> = t484;

    // 0x1426ca2f5: test ecx, ecx
    *(bytes<0>*)<sym> = v4549;

    // 0x1426ca2fa: lea edx, [rax + rsi]
    *(bytes<0>*)<sym> = t485;

    // 0x1426ca303: test edx, 0xffffff
    *(bytes<0>*)<sym> = t486;

    // 0x1426ca311: and r10d, eax
    *(bytes<0>*)<sym> = t487;

    // 0x1426ca314: or r10d, r8d
    *(bytes<0>*)<sym> = t488;

    // 0x1426ca348: lea eax, [r10 + rdi]
    *(bytes<0>*)<sym> = t489;

    // 0x1426ca34c: dec eax
    *(bytes<0>*)<sym> = t490;

    // 0x1426ca355: movzx eax, ax
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x1426ca358: shr eax, 0xf
    *(bytes<0>*)<sym> = t493;

    // 0x1426ca366: xor r11d, r15d
    *(bytes<0>*)<sym> = t494;

    // 0x1426ca4c6: movzx eax, r15b
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x1426ca4ca: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t497;
    *(uint8_t*)0x7fff001fed66 = t498;
    *(uint8_t*)0x7fff001fed65 = t499;
    *(uint8_t*)0x7fff001fed64 = t500;
    *(uint8_t*)0x7fff001fed63 = t501;
    *(uint8_t*)0x7fff001fed62 = t502;
    *(uint8_t*)0x7fff001fed61 = t503;
    *(uint64_t*)0x7fff001fed60 = v5253;

    // 0x1426ca4d4: movzx eax, al
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x1426ca4d7: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t506;
    *(uint8_t*)0x7fff001fed5e = t507;
    *(uint8_t*)0x7fff001fed5d = t508;
    *(uint8_t*)0x7fff001fed5c = t509;
    *(uint8_t*)0x7fff001fed5b = t510;
    *(uint8_t*)0x7fff001fed5a = t511;
    *(uint8_t*)0x7fff001fed59 = t512;
    *(uint64_t*)0x7fff001fed58 = v5275;

    // 0x1426ca4e6: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t513;
    *(uint8_t*)0x7fff001fee16 = t514;
    *(uint8_t*)0x7fff001fee15 = t515;
    *(uint8_t*)0x7fff001fee14 = t516;
    *(uint8_t*)0x7fff001fee13 = t517;
    *(uint8_t*)0x7fff001fee12 = t518;
    *(uint8_t*)0x7fff001fee11 = t519;
    *(uint64_t*)0x7fff001fee10 = v5290;

    // 0x1426ca4f8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5311;

    // 0x1426ca52f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5376;

    // 0x1426ca57b: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5465;

    // 0x1426ca595: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5391;

    // 0x1426ca5bd: mov qword ptr [r15 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5540;

    // 0x1426ca5dc: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf441fffc7e7c59d1;

    // 0x1426ca5e3: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5599;

    // 0x1426ca5fb: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5618;

    // 0x1426ca62e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x40;
    *(uint8_t*)0x7fff001fede6 = 0x8f;
    *(uint8_t*)0x7fff001fede5 = 0x62;
    *(uint8_t*)0x7fff001fede4 = 0x76;
    *(uint8_t*)0x7fff001fede3 = 0x8f;
    *(uint8_t*)0x7fff001fede2 = 0x7b;
    *(uint8_t*)0x7fff001fede1 = 0xd6;
    *(uint64_t*)0x7fff001fede0 = v5689;

    // 0x1426ca64e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t520;
    *(uint8_t*)0x7fff001fed6e = t521;
    *(uint8_t*)0x7fff001fed6d = t522;
    *(uint8_t*)0x7fff001fed6c = t523;
    *(uint8_t*)0x7fff001fed6b = t524;
    *(uint8_t*)0x7fff001fed6a = t525;
    *(uint8_t*)0x7fff001fed69 = t526;
    *(uint64_t*)0x7fff001fed68 = v5731;

    // 0x1426ca699: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xbf;
    *(uint8_t*)0x7fff001fedf6 = 0xfe;
    *(uint8_t*)0x7fff001fedf5 = 0xa7;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0xd3;
    *(uint8_t*)0x7fff001fedf2 = 0x79;
    *(uint8_t*)0x7fff001fedf1 = 0x73;
    *(uint64_t*)0x7fff001fedf0 = v5815;

    // 0x1426ca6aa: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5844;

    // 0x1426ca7ba: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6160;

    // 0x1426ca843: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6350;

    // 0x1426ca84d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t527;
    *(uint8_t*)0x7fff001fee16 = t528;
    *(uint8_t*)0x7fff001fee15 = t529;
    *(uint8_t*)0x7fff001fee14 = t530;
    *(uint8_t*)0x7fff001fee13 = t531;
    *(uint8_t*)0x7fff001fee12 = t532;
    *(uint8_t*)0x7fff001fee11 = t533;
    *(uint64_t*)0x7fff001fee10 = v6372;

    // 0x1426ca88d: and esi, eax
    *(bytes<0>*)<sym> = t534;

    // 0x1426ca8b2: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t535;
    *(uint8_t*)0x7fff001fee2e = t536;
    *(uint8_t*)0x7fff001fee2d = t537;
    *(uint8_t*)0x7fff001fee2c = t538;
    *(uint8_t*)0x7fff001fee2b = t539;
    *(uint8_t*)0x7fff001fee2a = t540;
    *(uint8_t*)0x7fff001fee29 = t541;
    *(uint64_t*)0x7fff001fee28 = v6445;

    // 0x1426ca914: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6632;

    // 0x1426ca922: mov qword ptr [r15], r11
    *(uint8_t*)0x7fff001fee47 = t542;
    *(uint8_t*)0x7fff001fee46 = t543;
    *(uint8_t*)0x7fff001fee45 = t544;
    *(uint8_t*)0x7fff001fee44 = t545;
    *(uint8_t*)0x7fff001fee43 = t546;
    *(uint8_t*)0x7fff001fee42 = t547;
    *(uint8_t*)0x7fff001fee41 = t548;
    *(uint64_t*)0x7fff001fee40 = v6380;

    // 0x1426ca925: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t549;
    *(uint8_t*)0x7fff001fee4e = t550;
    *(uint8_t*)0x7fff001fee4d = t551;
    *(uint8_t*)0x7fff001fee4c = t552;
    *(uint8_t*)0x7fff001fee4b = t553;
    *(uint8_t*)0x7fff001fee4a = t554;
    *(uint8_t*)0x7fff001fee49 = t555;
    *(uint64_t*)0x7fff001fee48 = v6656;

    // 0x1426ca96d: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6756;

    // 0x1426ca977: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6776;

    // 0x1426ca982: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t556;
    *(uint8_t*)0x7fff001fee76 = t557;
    *(uint8_t*)0x7fff001fee75 = t558;
    *(uint8_t*)0x7fff001fee74 = t559;
    *(uint8_t*)0x7fff001fee73 = t560;
    *(uint8_t*)0x7fff001fee72 = t561;
    *(uint8_t*)0x7fff001fee71 = t562;
    *(uint64_t*)0x7fff001fee70 = v6798;

    // 0x1426caa16: or edi, eax
    *(bytes<0>*)<sym> = t563;

    // 0x1426caa18: cmp rbx, r15
    *(bytes<0>*)<sym> = v6917;

    // 0x1426caa1b: adc r8d, eax
    *(bytes<0>*)<sym> = t564;

    // 0x1426caa21: cmp rbx, rdx
    *(bytes<0>*)<sym> = v6917;

    // 0x1426caa24: sbb r8d, edi
    *(bytes<0>*)<sym> = t565;

    // 0x1426caaa5: mov qword ptr [r9 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t566;
    *(uint8_t*)0x7fff001fee96 = t567;
    *(uint8_t*)0x7fff001fee95 = t568;
    *(uint8_t*)0x7fff001fee94 = t569;
    *(uint8_t*)0x7fff001fee93 = t570;
    *(uint8_t*)0x7fff001fee92 = t571;
    *(uint8_t*)0x7fff001fee91 = t572;
    *(uint64_t*)0x7fff001fee90 = v7172;

    // 0x1426cab10: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t573;
    *(uint8_t*)0x7fff001fef2e = t574;
    *(uint8_t*)0x7fff001fef2d = t575;
    *(uint8_t*)0x7fff001fef2c = t576;
    *(uint8_t*)0x7fff001fef2b = t577;
    *(uint8_t*)0x7fff001fef2a = t578;
    *(uint8_t*)0x7fff001fef29 = t579;
    *(uint64_t*)0x7fff001fef28 = v7299;

    // 0x1426cab82: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7407;

    // 0x1426cabd0: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t580;
    *(uint8_t*)0x7fff001fef46 = t581;
    *(uint8_t*)0x7fff001fef45 = t582;
    *(uint8_t*)0x7fff001fef44 = t583;
    *(uint8_t*)0x7fff001fef43 = t584;
    *(uint8_t*)0x7fff001fef42 = t585;
    *(uint8_t*)0x7fff001fef41 = t586;
    *(uint64_t*)0x7fff001fef40 = v7498;

    // 0x1426cac19: mov qword ptr [r12 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7560;

    // 0x1426cacd0: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7732;

    // 0x1426cacd8: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7745;

    // 0x1426cad83: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t587;
    *(uint8_t*)0x7fff001fefb6 = t588;
    *(uint8_t*)0x7fff001fefb5 = t589;
    *(uint8_t*)0x7fff001fefb4 = t590;
    *(uint8_t*)0x7fff001fefb3 = t591;
    *(uint8_t*)0x7fff001fefb2 = t592;
    *(uint8_t*)0x7fff001fefb1 = t593;
    *(uint64_t*)0x7fff001fefb0 = v7951;

    // 0x1426cae05: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t594;
    *(uint8_t*)0x7fff001fefde = t595;
    *(uint8_t*)0x7fff001fefdd = t596;
    *(uint8_t*)0x7fff001fefdc = t597;
    *(uint8_t*)0x7fff001fefdb = t598;
    *(uint8_t*)0x7fff001fefda = t599;
    *(uint8_t*)0x7fff001fefd9 = t600;
    *(uint64_t*)0x7fff001fefd8 = v8092;

    // 0x1426cae3f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t601;
    *(uint8_t*)0x7fff001fefe6 = t602;
    *(uint8_t*)0x7fff001fefe5 = t603;
    *(uint8_t*)0x7fff001fefe4 = t604;
    *(uint8_t*)0x7fff001fefe3 = t605;
    *(uint8_t*)0x7fff001fefe2 = t606;
    *(uint8_t*)0x7fff001fefe1 = t607;
    *(uint64_t*)0x7fff001fefe0 = v8147;

    // 0x1426cae51: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8166;

    // 0x1426cae6a: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8189;

    // 0x14046eb17: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xeb;
    *(uint64_t*)0x7fff001fee38 = 0x14046eb1c;

    // 0x14046eb24: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xeb;
    *(uint64_t*)0x7fff001feff8 = 0x14046eb28;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t608;
    *(uint8_t*)0x7fff001feff6 = t609;
    *(uint8_t*)0x7fff001feff5 = t610;
    *(uint8_t*)0x7fff001feff4 = t611;
    *(uint8_t*)0x7fff001feff3 = t612;
    *(uint8_t*)0x7fff001feff2 = t613;
    *(uint8_t*)0x7fff001feff1 = t614;
    *(uint64_t*)0x7fff001feff0 = v8414;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t615;
    *(uint8_t*)0x7fff001fefee = t616;
    *(uint8_t*)0x7fff001fefed = t617;
    *(uint8_t*)0x7fff001fefec = t618;
    *(uint8_t*)0x7fff001fefeb = t619;
    *(uint8_t*)0x7fff001fefea = t620;
    *(uint8_t*)0x7fff001fefe9 = t621;
    *(uint64_t*)0x7fff001fefe8 = v8422;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t622;
    *(uint8_t*)0x7fff001fefe6 = t623;
    *(uint8_t*)0x7fff001fefe5 = t624;
    *(uint8_t*)0x7fff001fefe4 = t625;
    *(uint8_t*)0x7fff001fefe3 = t626;
    *(uint8_t*)0x7fff001fefe2 = t627;
    *(uint8_t*)0x7fff001fefe1 = t628;
    *(uint64_t*)0x7fff001fefe0 = v8454;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t629;
    *(uint8_t*)0x7fff001fefde = t630;
    *(uint8_t*)0x7fff001fefdd = t631;
    *(uint8_t*)0x7fff001fefdc = t632;
    *(uint8_t*)0x7fff001fefdb = t633;
    *(uint8_t*)0x7fff001fefda = t634;
    *(uint8_t*)0x7fff001fefd9 = t635;
    *(uint64_t*)0x7fff001fefd8 = v8452;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;
```
