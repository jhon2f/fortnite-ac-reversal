# Devirtualized pseudocode — chain driver_140453e12

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140453e12` |
| seed | `0x4d0aabf127a288c8` |
| insns_emulated | `3658` |
| expected_insns | `944` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a80` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 937 |
| raw mem_writes | 6361 |
| stmts after lifting | 2152 |
| constant-only writes before fold | 1049 |
| constant-only writes after fold  | 1049 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 490 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x7fff001ff060
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a82
```

## CSE common sub-expressions

```
    t1 = (v3856 + v3229)
    t2 = (v3871 - v3863)
    t3 = (v3881 + v3873)
    t4 = concat(extract<63:8>(v3873), 0x0)
    t5 = concat(extract<63:8>(v3873), 0x1)
    t6 = (v3904 + v3863)
    t7 = (v3943 ^ v3939)
    t8 = (v3945 * v3939)
    t9 = (v3956 >> 0x3c)
   t10 = (v3965 >> 0x20)
   t11 = (v3967 >> (zext<64>(extract<7:0>(v3958)) & 0x3f))
   t12 = (v3974 ^ v3952)
   t13 = (v3990 ^ v3988)
   t14 = (v3992 * v3988)
   t15 = (v4003 >> 0x3c)
   t16 = (v4012 >> 0x20)
   t17 = (v4014 >> (zext<64>(extract<7:0>(v4005)) & 0x3f))
   t18 = (v3981 * v3939)
   t19 = (v4021 ^ v3999)
   t20 = (v4032 * v3988)
   t21 = (v4045 ^ v4043)
   t22 = (v4047 * v4043)
   t23 = (v4058 >> 0x3c)
   t24 = (v4067 >> 0x20)
   t25 = (v4069 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t26 = (v4076 ^ v4054)
   t27 = (v4083 * v4043)
   t28 = (v4090 ^ v4039)
   t29 = (v4101 ^ v4094)
   t30 = (v4125 ^ v4123)
   t31 = (v4127 * v4123)
   t32 = (v4138 >> 0x3c)
   t33 = (v4147 >> 0x20)
   t34 = (v4149 >> (zext<64>(extract<7:0>(v4140)) & 0x3f))
   t35 = (v4156 ^ v4134)
   t36 = (v4163 * v4123)
   t37 = (v4170 ^ v4039)
   t38 = (v4181 ^ v4174)
   t39 = (v4028 ^ v4039)
   t40 = (v4219 + v4201)
   t41 = (v4183 | v4110)
   t42 = concat(0x0, ((v4241 == 1) ? 0x1 : 0x0))
   t43 = (v3941 ^ v4245)
   t44 = (v4247 * v4245)
   t45 = (v4258 >> 0x3c)
   t46 = (v4267 >> 0x20)
   t47 = (v4269 >> (zext<64>(extract<7:0>(v4260)) & 0x3f))
   t48 = (v4276 ^ v4254)
   t49 = (v4283 * v4245)
   t50 = (v4290 ^ v4039)
   t51 = (v4301 ^ v4294)
   t52 = concat(0x0, ((v4308 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4325)
   t54 = (v4348 ^ v4346)
   t55 = (v4350 * v4346)
   t56 = (v4361 >> 0x3c)
   t57 = (v4370 >> 0x20)
   t58 = (v4372 >> (zext<64>(extract<7:0>(v4363)) & 0x3f))
   t59 = (v4388 ^ v4386)
   t60 = (v4390 * v4386)
   t61 = (v4401 >> 0x3c)
   t62 = (v4410 >> 0x20)
   t63 = (v4412 >> (zext<64>(extract<7:0>(v4403)) & 0x3f))
   t64 = (v4379 ^ v4357)
   t65 = (v4426 * v4346)
   t66 = (v4419 ^ v4397)
   t67 = (v4437 * v4386)
   t68 = (v4444 ^ v4433)
   t69 = (v4455 ^ v4448)
   t70 = (v4479 ^ v4477)
   t71 = (v4481 * v4477)
   t72 = (v4492 >> 0x3c)
   t73 = (v4501 >> 0x20)
   t74 = (v4503 >> (zext<64>(extract<7:0>(v4494)) & 0x3f))
   t75 = (v4510 ^ v4488)
   t76 = (v4517 * v4477)
   t77 = (v4524 ^ v4433)
   t78 = (v4535 ^ v4528)
   t79 = (v4221 * v4333)
   t80 = (v4592 - v4555)
   t81 = (v4606 | v4537)
   t82 = concat(extract<63:8>(v4537), ((v4613 == 1) ? 0x1 : 0x0))
   t83 = (v4619 ^ v4617)
   t84 = (v4621 * v4617)
   t85 = (v4632 >> 0x3c)
   t86 = (v4641 >> 0x20)
   t87 = (v4643 >> (zext<64>(extract<7:0>(v4634)) & 0x3f))
   t88 = (v4650 ^ v4628)
   t89 = (v4657 * v4617)
   t90 = concat(0x0, (0x1 & ((v4613 == 1) ? 0x1 : 0x0)))
   t91 = (v4664 ^ v4433)
   t92 = (v4682 ^ v4675)
   t93 = concat(0x0, ((v4689 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4707)
   t95 = zext<?>(v4710)
   t96 = (v3096 ^ v4731)
   t97 = (v4733 * v4731)
   t98 = (v4744 >> 0x3c)
   t99 = (v4753 >> 0x20)
  t100 = (v4755 >> (zext<64>(extract<7:0>(v4746)) & 0x3f))
  t101 = (v4762 ^ v4740)
  t102 = (v4769 * v4731)
  t103 = (v4776 ^ v4433)
  t104 = (v4602 + v4555)
  t105 = (v4806 - v4798)
  t106 = (v4816 + v4808)
  t107 = (v4818 * v4718)
  t108 = (v4868 + v4798)
  t109 = (v5038 - v4872)
  t110 = (v5265 - v4872)
  t111 = (v5267 - v5061)
  t112 = (v5283 + v5275)
  t113 = (v5306 * v3229)
  t114 = (v5314 ^ v5312)
  t115 = (v5316 * v5312)
  t116 = (v5327 >> 0x3c)
  t117 = (v5336 >> 0x20)
  t118 = (v5338 >> (zext<64>(extract<7:0>(v5329)) & 0x3f))
  t119 = (v5345 ^ v5323)
  t120 = (v5361 ^ v5359)
  t121 = (v5363 * v5359)
  t122 = (v5374 >> 0x3c)
  t123 = (v5383 >> 0x20)
  t124 = (v5385 >> (zext<64>(extract<7:0>(v5376)) & 0x3f))
  t125 = (v5352 * v5312)
  t126 = (v5392 ^ v5370)
  t127 = (v5403 * v5359)
  t128 = (v5410 ^ v5399)
  t129 = (v5423 ^ v5421)
  t130 = (v5425 * v5421)
  t131 = (v5436 >> 0x3c)
  t132 = (v5445 >> 0x20)
  t133 = (v5447 >> (zext<64>(extract<7:0>(v5438)) & 0x3f))
  t134 = (v5461 ^ v5414)
  t135 = (v5454 ^ v5432)
  t136 = (v5470 * v5421)
  t137 = (v5477 ^ v5399)
  t138 = (v5488 ^ v5481)
  t139 = (v5512 + v4872)
  t140 = (v5522 - v5514)
  t141 = (v5490 | v5463)
  t142 = concat(extract<63:8>(v5549), ((v5554 == 1) ? 0x1 : 0x0))
  t143 = concat(extract<63:8>(v5549), 0x0)
  t144 = (v5567 ^ v5565)
  t145 = (v5569 * v5565)
  t146 = (v5580 >> 0x3c)
  t147 = (v5589 >> 0x20)
  t148 = (v5591 >> (zext<64>(extract<7:0>(v5582)) & 0x3f))
  t149 = (v5598 ^ v5576)
  t150 = (v5605 * v5565)
  t151 = (v5612 ^ v5399)
  t152 = concat(0x0, ((v5631 == 1) ? 0x1 : 0x0))
  t153 = (v5650 ^ v5648)
  t154 = (v5652 * v5648)
  t155 = (v5663 >> 0x3c)
  t156 = (v5672 >> 0x20)
  t157 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
  t158 = (v5681 ^ v5659)
  t159 = (v5688 * v5648)
  t160 = (v5695 ^ v5399)
  t161 = (v5699 - v4872)
  t162 = (v5706 - v5061)
  t163 = (v5738 + v5730)
  t164 = (v5748 + v3136)
  t165 = (v5758 + v5781)
  t166 = (v5847 * v5849)
  t167 = (v5855 * v4326)
  t168 = (v5875 | v4574)
  t169 = (v5851 - v5867)
  t170 = (v5895 * v5877)
  t171 = -(v5867)
  t172 = (v5941 - v5867)
  t173 = (v5867 + v5929)
  t174 = (v5933 - v5929)
  t175 = (v5943 - v5929)
  t176 = (v5951 + v5986)
  t177 = (v5967 - v5986)
  t178 = (v6036 | v4103)
  t179 = (v6047 - v6045)
  t180 = concat(extract<63:8>(v5929), 0x0)
  t181 = (v6038 | v4183)
  t182 = concat(extract<63:8>(v5986), ((v6075 == 0) ? 0x1 : 0x0))
  t183 = (v6079 | v4457)
  t184 = (v6081 | v4537)
  t185 = concat(extract<63:8>(v4872), ((v6093 == 0) ? 0x1 : 0x0))
  t186 = concat(extract<63:8>(v4872), (((v6093 == 0) ? 0x1 : 0x0) & 0x42))
  t187 = zext<?>(v6112)
  t188 = concat(extract<63:8>(v6115), (v6111 & ((v6075 == 0) ? 0x1 : 0x0)))
  t189 = zext<?>(v6125)
  t190 = (v6126 | v5979)
  t191 = (v6128 * v6049)
  t192 = (v6141 - v6045)
  t193 = (v6045 + v6135)
  t194 = (v6148 - v6135)
  t195 = (v6172 + v6164)
  t196 = concat(extract<63:8>(v6188), 0x1)
  t197 = concat(extract<63:8>(v6188), 0x0)
  t198 = (v6113 | v5977)
  t199 = (v6387 * v6380)
  t200 = (v6393 + v6389)
  t201 = (v6395 * v6196)
  t202 = (v6531 | v4326)
  t203 = (v6533 * v6523)
  t204 = (v6577 & v6575)
  t205 = (v6565 & v6575)
  t206 = (v6593 >> 0x28)
  t207 = zext<?>(v6611)
  t208 = zext<?>(v6627)
  t209 = zext<?>(v6651)
  t210 = (v6652 << 0x28)
  t211 = -(v6544)
  t212 = (v6667 + v6660)
  t213 = (v6691 * v6554)
  t214 = (v6693 - v6544)
  t215 = (v6544 + v6685)
  t216 = (v6697 - v6685)
  t217 = (v6824 * v6866)
  t218 = (v6832 - v6868)
  t219 = (v6840 - v6868)
  t220 = (v6850 - v6868)
  t221 = (v6858 - v6868)
  t222 = (v6868 + v6748)
  t223 = (v6880 - v6916)
  t224 = (v6896 - v6916)
  t225 = (v6898 - v6916)
  t226 = (v6906 + v6916)
  t227 = (v6920 * v6952)
  t228 = (v6958 - v6954)
  t229 = (v6936 - v6954)
  t230 = (v6944 + v6954)
  t231 = (v6968 - v6984)
  t232 = (v6976 + v6984)
  t233 = (v7004 + v6996)
  t234 = (v6689 * v6554)
  t235 = (v7070 * v7068)
  t236 = (v7099 * v7101)
  t237 = (v7107 * v7101)
  t238 = (v7115 * v6866)
  t239 = (v7109 - v7127)
  t240 = (v7135 * v7143)
  t241 = (v7123 + v7145)
  t242 = -(v7149)
  t243 = (v5308 - v7127)
  t244 = (v7127 + v7145)
  t245 = (v7169 - v7145)
  t246 = (v7177 + v7165)
  t247 = (v7185 - v7165)
  t248 = (v7232 - v7234)
  t249 = (v7244 + v7234)
  t250 = (v7256 - v7248)
  t251 = (v7266 + v7258)
  t252 = (v7268 * v6952)
  t253 = (v7280 - v7248)
  t254 = (v7282 - v7276)
  t255 = (v7298 + v7290)
  t256 = (v7248 + v3136)
  t257 = (v7308 + v7276)
  t258 = (v7324 + v7316)
  t259 = (v7359 * v6866)
  t260 = (v7371 * v6866)
  t261 = (v7377 + v7373)
  t262 = (v7379 * v7143)
  t263 = (v7373 - v7387)
  t264 = (v7399 + v7391)
  t265 = (v7391 - v7409)
  t266 = (v7421 + v7413)
  t267 = (v7443 + v7435)
  t268 = (v7465 + v7457)
  t269 = (v7367 + v3201)
  t270 = (v7479 + v7387)
  t271 = (v7487 + v7409)
  t272 = (v7527 + v7519)
  t273 = (v7529 + v5791)
  t274 = (v7713 * v7711)
  t275 = (v7719 >> 0x20)
  t276 = (v7728 >> 0x3c)
  t277 = (v7721 >> (zext<64>(extract<7:0>(v7730)) & 0x3f))
  t278 = (v7737 ^ v7715)
  t279 = (v7746 * v7711)
  t280 = (v7753 ^ v7707)
  t281 = (v7709 << 0x30)
  t282 = (v7764 | v7603)
  t283 = (v7778 * v7757)
  t284 = -(v7780)
  t285 = (v7796 * v7757)
  t286 = (v7802 ^ v7707)
  t287 = (v7804 ^ v7798)
  t288 = (v7818 * v7757)
  t289 = (v7824 - v7820)
  t290 = extract<63:56>(v2048)
  t291 = extract<55:48>(v2048)
  t292 = extract<47:40>(v2048)
  t293 = extract<39:32>(v2048)
  t294 = extract<31:24>(v2048)
  t295 = extract<23:16>(v2048)
  t296 = extract<15:8>(v2048)
  t297 = extract<63:56>(v2050)
  t298 = extract<55:48>(v2050)
  t299 = extract<47:40>(v2050)
  t300 = extract<39:32>(v2050)
  t301 = extract<31:24>(v2050)
  t302 = extract<23:16>(v2050)
  t303 = extract<15:8>(v2050)
  t304 = extract<63:56>(v2054)
  t305 = extract<55:48>(v2054)
  t306 = extract<47:40>(v2054)
  t307 = extract<39:32>(v2054)
  t308 = extract<31:24>(v2054)
  t309 = extract<23:16>(v2054)
  t310 = extract<15:8>(v2054)
  t311 = extract<63:56>(v2058)
  t312 = extract<55:48>(v2058)
  t313 = extract<47:40>(v2058)
  t314 = extract<39:32>(v2058)
  t315 = extract<31:24>(v2058)
  t316 = extract<23:16>(v2058)
  t317 = extract<15:8>(v2058)
  t318 = extract<63:56>(v2056)
  t319 = extract<55:48>(v2056)
  t320 = extract<47:40>(v2056)
  t321 = extract<39:32>(v2056)
  t322 = extract<31:24>(v2056)
  t323 = extract<23:16>(v2056)
  t324 = extract<15:8>(v2056)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2053)
  t333 = extract<55:48>(v2053)
  t334 = extract<47:40>(v2053)
  t335 = extract<39:32>(v2053)
  t336 = extract<31:24>(v2053)
  t337 = extract<23:16>(v2053)
  t338 = extract<15:8>(v2053)
  t339 = extract<63:56>(v2055)
  t340 = extract<55:48>(v2055)
  t341 = extract<47:40>(v2055)
  t342 = extract<39:32>(v2055)
  t343 = extract<31:24>(v2055)
  t344 = extract<23:16>(v2055)
  t345 = extract<15:8>(v2055)
  t346 = extract<63:56>(v2057)
  t347 = extract<55:48>(v2057)
  t348 = extract<47:40>(v2057)
  t349 = extract<39:32>(v2057)
  t350 = extract<31:24>(v2057)
  t351 = extract<23:16>(v2057)
  t352 = extract<15:8>(v2057)
  t353 = extract<63:56>(v2403)
  t354 = extract<55:48>(v2403)
  t355 = extract<47:40>(v2403)
  t356 = extract<39:32>(v2403)
  t357 = extract<31:24>(v2403)
  t358 = extract<23:16>(v2403)
  t359 = extract<15:8>(v2403)
  t360 = extract<63:56>(v2059)
  t361 = extract<55:48>(v2059)
  t362 = extract<47:40>(v2059)
  t363 = extract<39:32>(v2059)
  t364 = extract<31:24>(v2059)
  t365 = extract<23:16>(v2059)
  t366 = extract<15:8>(v2059)
  t367 = extract<63:56>(v2049)
  t368 = extract<55:48>(v2049)
  t369 = extract<47:40>(v2049)
  t370 = extract<39:32>(v2049)
  t371 = extract<31:24>(v2049)
  t372 = extract<23:16>(v2049)
  t373 = extract<15:8>(v2049)
  t374 = extract<63:56>(v3149)
  t375 = extract<55:48>(v3149)
  t376 = extract<47:40>(v3149)
  t377 = extract<39:32>(v3149)
  t378 = extract<31:24>(v3149)
  t379 = extract<23:16>(v3149)
  t380 = extract<15:8>(v3149)
  t381 = extract<63:56>(v3162)
  t382 = extract<55:48>(v3162)
  t383 = extract<47:40>(v3162)
  t384 = extract<39:32>(v3162)
  t385 = extract<31:24>(v3162)
  t386 = extract<23:16>(v3162)
  t387 = extract<15:8>(v3162)
  t388 = extract<63:56>(v3188)
  t389 = extract<55:48>(v3188)
  t390 = extract<47:40>(v3188)
  t391 = extract<39:32>(v3188)
  t392 = extract<31:24>(v3188)
  t393 = extract<23:16>(v3188)
  t394 = extract<15:8>(v3188)
  t395 = extract<63:56>(v3203)
  t396 = extract<55:48>(v3203)
  t397 = extract<47:40>(v3203)
  t398 = extract<39:32>(v3203)
  t399 = extract<31:24>(v3203)
  t400 = extract<23:16>(v3203)
  t401 = extract<15:8>(v3203)
  t402 = extract<63:56>(v3216)
  t403 = extract<55:48>(v3216)
  t404 = extract<47:40>(v3216)
  t405 = extract<39:32>(v3216)
  t406 = extract<31:24>(v3216)
  t407 = extract<23:16>(v3216)
  t408 = extract<15:8>(v3216)
  t409 = extract<63:56>(v3229)
  t410 = extract<55:48>(v3229)
  t411 = extract<47:40>(v3229)
  t412 = extract<39:32>(v3229)
  t413 = extract<31:24>(v3229)
  t414 = extract<23:16>(v3229)
  t415 = extract<15:8>(v3229)
  t416 = extract<63:56>(v3242)
  t417 = extract<55:48>(v3242)
  t418 = extract<47:40>(v3242)
  t419 = extract<39:32>(v3242)
  t420 = extract<31:24>(v3242)
  t421 = extract<23:16>(v3242)
  t422 = extract<15:8>(v3242)
  t423 = extract<63:56>(v3255)
  t424 = extract<55:48>(v3255)
  t425 = extract<47:40>(v3255)
  t426 = extract<39:32>(v3255)
  t427 = extract<31:24>(v3255)
  t428 = extract<23:16>(v3255)
  t429 = extract<15:8>(v3255)
  t430 = extract<63:56>(v4103)
  t431 = extract<55:48>(v4103)
  t432 = extract<47:40>(v4103)
  t433 = extract<39:32>(v4103)
  t434 = extract<31:24>(v4103)
  t435 = extract<23:16>(v4103)
  t436 = extract<15:8>(v4103)
  t437 = extract<63:56>(v4183)
  t438 = extract<55:48>(v4183)
  t439 = extract<47:40>(v4183)
  t440 = extract<39:32>(v4183)
  t441 = extract<31:24>(v4183)
  t442 = extract<23:16>(v4183)
  t443 = extract<15:8>(v4183)
  t444 = extract<63:56>(v4201)
  t445 = extract<55:48>(v4201)
  t446 = extract<47:40>(v4201)
  t447 = extract<39:32>(v4201)
  t448 = extract<31:24>(v4201)
  t449 = extract<23:16>(v4201)
  t450 = extract<15:8>(v4201)
  t451 = extract<63:56>(v4303)
  t452 = extract<55:48>(v4303)
  t453 = extract<47:40>(v4303)
  t454 = extract<39:32>(v4303)
  t455 = extract<31:24>(v4303)
  t456 = extract<23:16>(v4303)
  t457 = extract<15:8>(v4303)
  t458 = (extract<31:0>(v4323) & extract<31:0>(v4243))
  t459 = extract<63:56>(v4326)
  t460 = extract<55:48>(v4326)
  t461 = extract<47:40>(v4326)
  t462 = extract<39:32>(v4326)
  t463 = extract<31:24>(v4325)
  t464 = extract<23:16>(v4325)
  t465 = extract<15:8>(v4325)
  t466 = extract<63:56>(v4457)
  t467 = extract<55:48>(v4457)
  t468 = extract<47:40>(v4457)
  t469 = extract<39:32>(v4457)
  t470 = extract<31:24>(v4457)
  t471 = extract<23:16>(v4457)
  t472 = extract<15:8>(v4457)
  t473 = extract<63:56>(v4537)
  t474 = extract<55:48>(v4537)
  t475 = extract<47:40>(v4537)
  t476 = extract<39:32>(v4537)
  t477 = extract<31:24>(v4537)
  t478 = extract<23:16>(v4537)
  t479 = extract<15:8>(v4537)
  t480 = extract<63:56>(v4684)
  t481 = extract<55:48>(v4684)
  t482 = extract<47:40>(v4684)
  t483 = extract<39:32>(v4684)
  t484 = extract<31:24>(v4684)
  t485 = extract<23:16>(v4684)
  t486 = extract<15:8>(v4684)
  t487 = (0x1 & ((v4613 == 1) ? 0x1 : 0x0))
  t488 = zext<?>(v4706)
  t489 = (extract<31:0>(v4704) & v4707)
  t490 = extract<63:56>(v4711)
  t491 = extract<55:48>(v4711)
  t492 = extract<47:40>(v4711)
  t493 = extract<39:32>(v4711)
  t494 = extract<31:24>(v4710)
  t495 = extract<23:16>(v4710)
  t496 = extract<15:8>(v4710)
  t497 = extract<63:56>(v4780)
  t498 = extract<55:48>(v4780)
  t499 = extract<47:40>(v4780)
  t500 = extract<39:32>(v4780)
  t501 = extract<31:24>(v4780)
  t502 = extract<23:16>(v4780)
  t503 = extract<15:8>(v4780)
  t504 = (v5616 - v5623)
  t505 = extract<63:56>(v5791)
  t506 = extract<55:48>(v5791)
  t507 = extract<47:40>(v5791)
  t508 = extract<39:32>(v5791)
  t509 = extract<31:24>(v5791)
  t510 = extract<23:16>(v5791)
  t511 = extract<15:8>(v5791)
  t512 = extract<63:56>(v5877)
  t513 = extract<55:48>(v5877)
  t514 = extract<47:40>(v5877)
  t515 = extract<39:32>(v5877)
  t516 = extract<31:24>(v5877)
  t517 = extract<23:16>(v5877)
  t518 = extract<15:8>(v5877)
  t519 = (((v6093 == 0) ? 0x1 : 0x0) & 0x42)
  t520 = zext<?>(v6111)
  t521 = (v6111 & ((v6075 == 0) ? 0x1 : 0x0))
  t522 = zext<?>(v6124)
  t523 = extract<63:56>(v6250)
  t524 = extract<55:48>(v6250)
  t525 = extract<47:40>(v6250)
  t526 = extract<39:32>(v6250)
  t527 = extract<31:24>(v6250)
  t528 = extract<23:16>(v6250)
  t529 = extract<15:8>(v6250)
  t530 = extract<63:56>(v6028)
  t531 = extract<55:48>(v6028)
  t532 = extract<47:40>(v6028)
  t533 = extract<39:32>(v6028)
  t534 = extract<31:24>(v6028)
  t535 = extract<23:16>(v6028)
  t536 = extract<15:8>(v6028)
  t537 = extract<63:56>(v6188)
  t538 = extract<55:48>(v6188)
  t539 = extract<47:40>(v6188)
  t540 = extract<39:32>(v6188)
  t541 = extract<31:24>(v6188)
  t542 = extract<23:16>(v6188)
  t543 = extract<15:8>(v6188)
  t544 = extract<63:56>(v6403)
  t545 = extract<55:48>(v6403)
  t546 = extract<47:40>(v6403)
  t547 = extract<39:32>(v6403)
  t548 = extract<31:24>(v6403)
  t549 = extract<23:16>(v6403)
  t550 = extract<15:8>(v6403)
  t551 = extract<31:0>(v6595)
  t552 = (v6586 - v6579)
  t553 = (extract<31:0>(v6595) + zext<?>(v6621))
  t554 = (v6627 - (v6611 + zext<?>(v6645)))
  t555 = extract<63:56>(v6725)
  t556 = extract<55:48>(v6725)
  t557 = extract<47:40>(v6725)
  t558 = extract<39:32>(v6725)
  t559 = extract<31:24>(v6725)
  t560 = extract<23:16>(v6725)
  t561 = extract<15:8>(v6725)
  t562 = extract<63:56>(v7020)
  t563 = extract<55:48>(v7020)
  t564 = extract<47:40>(v7020)
  t565 = extract<39:32>(v7020)
  t566 = extract<31:24>(v7020)
  t567 = extract<23:16>(v7020)
  t568 = extract<15:8>(v7020)
  t569 = extract<63:56>(v7049)
  t570 = extract<55:48>(v7049)
  t571 = extract<47:40>(v7049)
  t572 = extract<39:32>(v7049)
  t573 = extract<31:24>(v7049)
  t574 = extract<23:16>(v7049)
  t575 = extract<15:8>(v7049)
  t576 = extract<63:56>(v7080)
  t577 = extract<55:48>(v7080)
  t578 = extract<47:40>(v7080)
  t579 = extract<39:32>(v7080)
  t580 = extract<31:24>(v7080)
  t581 = extract<23:16>(v7080)
  t582 = extract<15:8>(v7080)
  t583 = extract<63:56>(v7213)
  t584 = extract<55:48>(v7213)
  t585 = extract<47:40>(v7213)
  t586 = extract<39:32>(v7213)
  t587 = extract<31:24>(v7213)
  t588 = extract<23:16>(v7213)
  t589 = extract<15:8>(v7213)
  t590 = extract<63:56>(v7340)
  t591 = extract<55:48>(v7340)
  t592 = extract<47:40>(v7340)
  t593 = extract<39:32>(v7340)
  t594 = extract<31:24>(v7340)
  t595 = extract<23:16>(v7340)
  t596 = extract<15:8>(v7340)
  t597 = extract<63:56>(v7585)
  t598 = extract<55:48>(v7585)
  t599 = extract<47:40>(v7585)
  t600 = extract<39:32>(v7585)
  t601 = extract<31:24>(v7585)
  t602 = extract<23:16>(v7585)
  t603 = extract<15:8>(v7585)
  t604 = extract<63:56>(v7593)
  t605 = extract<55:48>(v7593)
  t606 = extract<47:40>(v7593)
  t607 = extract<39:32>(v7593)
  t608 = extract<31:24>(v7593)
  t609 = extract<23:16>(v7593)
  t610 = extract<15:8>(v7593)
  t611 = extract<63:56>(v7625)
  t612 = extract<55:48>(v7625)
  t613 = extract<47:40>(v7625)
  t614 = extract<39:32>(v7625)
  t615 = extract<31:24>(v7625)
  t616 = extract<23:16>(v7625)
  t617 = extract<15:8>(v7625)
  t618 = extract<63:56>(v7623)
  t619 = extract<55:48>(v7623)
  t620 = extract<47:40>(v7623)
  t621 = extract<39:32>(v7623)
  t622 = extract<31:24>(v7623)
  t623 = extract<23:16>(v7623)
  t624 = extract<15:8>(v7623)
  t625 = extract<7:0>(v7771)
  t626 = (0x2 * extract<7:0>(v7771))
  t627 = (0x3 * extract<7:0>(v7771))
  t628 = (0x4 * extract<7:0>(v7771))
  t629 = (0x5 * extract<7:0>(v7771))
  t630 = (0x6 * extract<7:0>(v7771))
  t631 = (0x7 * extract<7:0>(v7771))
  t632 = (0x8 * extract<7:0>(v7771))
  t633 = (0x9 * extract<7:0>(v7771))
  t634 = (0xa * extract<7:0>(v7771))
  t635 = (0xb * extract<7:0>(v7771))
  t636 = (0xc * extract<7:0>(v7771))
  t637 = (0xd * extract<7:0>(v7771))
  t638 = (0xe * extract<7:0>(v7771))
  t639 = (0xf * extract<7:0>(v7771))
  t640 = (0x10 * extract<7:0>(v7771))
  t641 = (0x11 * extract<7:0>(v7771))
  t642 = (0x12 * extract<7:0>(v7771))
  t643 = (0x13 * extract<7:0>(v7771))
  t644 = (0x14 * extract<7:0>(v7771))
  t645 = (0x15 * extract<7:0>(v7771))
  t646 = (0x16 * extract<7:0>(v7771))
  t647 = (0x17 * extract<7:0>(v7771))
  t648 = (0x18 * extract<7:0>(v7771))
  t649 = (0x19 * extract<7:0>(v7771))
  t650 = (0x1a * extract<7:0>(v7771))
  t651 = (0x1b * extract<7:0>(v7771))
  t652 = (0x1c * extract<7:0>(v7771))
  t653 = (0x1d * extract<7:0>(v7771))
  t654 = (0x1e * extract<7:0>(v7771))
  t655 = (0x1f * extract<7:0>(v7771))
  t656 = (0x20 * extract<7:0>(v7771))
  t657 = (0x21 * extract<7:0>(v7771))
  t658 = (0x22 * extract<7:0>(v7771))
  t659 = (0x23 * extract<7:0>(v7771))
  t660 = (0x24 * extract<7:0>(v7771))
  t661 = (0x25 * extract<7:0>(v7771))
  t662 = (0x26 * extract<7:0>(v7771))
  t663 = (0x27 * extract<7:0>(v7771))
  t664 = (0x28 * extract<7:0>(v7771))
  t665 = (0x29 * extract<7:0>(v7771))
  t666 = (0x2a * extract<7:0>(v7771))
  t667 = (0x2b * extract<7:0>(v7771))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141bffacc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b5cfe1: mov rbp, rsp
    rbp = v2770;

    // 0x141b5cfeb: mov r13, r12
    r13 = v2673;

    // 0x141b5cfee: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141b5cff6: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141b5d02f: mov rax, rdi
    rax = v2838;

    // 0x141b5d039: mov rcx, rdi
    rcx = v2842;

    // 0x141b5d03c: mov r15, rdi
    r15 = v2842;

    // 0x141b5d046: mov r8, rcx
    r8 = v2848;

    // 0x141b5d059: imul rdi, rax
    rdi = v2879;

    // 0x141b5d099: mov rsi, rdx
    rsi = v2926;

    // 0x141b5d0ac: imul r8, r11
    r8 = v2964;

    // 0x141b5d0ea: mov rsi, qword ptr [r13 + 0xf0]
    rsi = v2406;

    // 0x141b5d0f9: add rdi, r9
    rdi = v3038;

    // 0x141b5d106: sub r8, rsi
    r8 = v3071;

    // 0x141b5d10d: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x141b5d114: mov r9, rdx
    r9 = v3096;

    // 0x141b5d117: sub r9, rsi
    r9 = v3098;

    // 0x141b5d11a: sub r9, r8
    r9 = v3100;

    // 0x141b5d11d: add r8, rsi
    r8 = v3046;

    // 0x141b5d124: add r9, r8
    r9 = v3116;

    // 0x141b5d127: mov rsi, qword ptr [r13]
    rsi = v2710;

    // 0x141b5d132: mov rsi, qword ptr [r13 + 8]
    rsi = v2048;

    // 0x141b5d13a: mov rsi, qword ptr [r13 + 0x30]
    rsi = v2050;

    // 0x141b5d150: mov rsi, qword ptr [r13 + 0x88]
    rsi = v2058;

    // 0x141b5d15b: mov rsi, qword ptr [r13 + 0xc0]
    rsi = v2390;

    // 0x141b5d162: mov r8, qword ptr [r13 + 0xe8]
    r8 = v2051;

    // 0x141b5d170: mov r8, qword ptr [r13 + 0xf8]
    r8 = v2053;

    // 0x141b5d17e: mov r8, qword ptr [r13 + 0x100]
    r8 = v2055;

    // 0x141b5d189: mov r8, qword ptr [r13 + 0x150]
    r8 = v2403;

    // 0x141b5d197: mov r8, qword ptr [r13 + 0x170]
    r8 = v2049;

    // 0x141b5d1c0: mov rdi, r15
    rdi = v2846;

    // 0x141b5d1c6: mov rbx, rdi
    rbx = v3292;

    // 0x141b5d1d9: mov rbx, r9
    rbx = v3312;

    // 0x141b5d1dc: imul rbx, rax
    rbx = v3320;

    // 0x141b5d209: imul r15, r11
    r15 = v3353;

    // 0x141b5d217: add r8, r9
    r8 = v3397;

    // 0x141b5d249: mov rdi, r9
    rdi = v3451;

    // 0x141b5d24c: imul rdi, rax
    rdi = v3459;

    // 0x141b5d280: imul r15, r11
    r15 = v3492;

    // 0x141b5d28e: add r8, r9
    r8 = v3547;

    // 0x141b5d2c3: imul rdi, rax
    rdi = v3601;

    // 0x141b5d2c7: mov rbx, rax
    rbx = v2840;

    // 0x141b5d2ea: imul r8, r11
    r8 = v3642;

    // 0x141b5d31d: add rdi, r9
    rdi = v3697;

    // 0x141b5d34a: imul r9, r11
    r9 = v3756;

    // 0x141b5d385: add r8, r14
    r8 = v3821;

    // 0x141b5d3a3: add rcx, qword ptr [rbp - 0x38]
    rcx = t1;

    // 0x141b5d3ae: sub rax, rcx
    rax = t2;

    // 0x141b5d3bb: add rdi, rax
    rdi = t3;

    // 0x141b5d3be: mov al, byte ptr [rbp - 1]
    rax = t4;

    // 0x141b5d3c1: or al, r11b
    rax = t5;

    // 0x141b5d3c4: mov r12, r11
    r12 = v2922;

    // 0x141b5d3ca: imul rdi, rax
    rdi = v3883;

    // 0x141b5d3ce: add rdi, rcx
    rdi = t6;

    // 0x141b5d3fe: mov r14, qword ptr [rbp - 0x20]
    r14 = v3188;

    // 0x141b5d402: mov rdi, r14
    rdi = v3941;

    // 0x141b5d405: xor rdi, rax
    rdi = t7;

    // 0x141b5d408: imul rdi, rax
    rdi = t8;

    // 0x141b5d40c: mov rcx, rdi
    rcx = v3952;

    // 0x141b5d40f: shr rcx, 0x3c
    rcx = t9;

    // 0x141b5d413: mov rsi, rdi
    rsi = v3952;

    // 0x141b5d416: shr rsi, 0x20
    rsi = t10;

    // 0x141b5d41a: shr rsi, cl
    rsi = t11;

    // 0x141b5d41d: xor rsi, rdi
    rsi = t12;

    // 0x141b5d42a: mov r9, r14
    r9 = v3941;

    // 0x141b5d42d: xor r9, r8
    r9 = t13;

    // 0x141b5d430: imul r9, r8
    r9 = t14;

    // 0x141b5d434: mov rcx, r9
    rcx = v3999;

    // 0x141b5d437: shr rcx, 0x3c
    rcx = t15;

    // 0x141b5d43b: mov rdi, r9
    rdi = v3999;

    // 0x141b5d43e: shr rdi, 0x20
    rdi = t16;

    // 0x141b5d442: shr rdi, cl
    rdi = t17;

    // 0x141b5d445: imul rsi, rax
    rsi = t18;

    // 0x141b5d449: xor rdi, r9
    rdi = t19;

    // 0x141b5d44c: imul rdi, r8
    rdi = t20;

    // 0x141b5d45a: mov r8, r14
    r8 = v3941;

    // 0x141b5d45d: xor r8, rax
    r8 = t21;

    // 0x141b5d460: imul r8, rax
    r8 = t22;

    // 0x141b5d464: mov rcx, r8
    rcx = v4054;

    // 0x141b5d467: shr rcx, 0x3c
    rcx = t23;

    // 0x141b5d46b: mov r9, r8
    r9 = v4054;

    // 0x141b5d46e: shr r9, 0x20
    r9 = t24;

    // 0x141b5d472: shr r9, cl
    r9 = t25;

    // 0x141b5d475: xor r9, r8
    r9 = t26;

    // 0x141b5d478: imul r9, rax
    r9 = t27;

    // 0x141b5d47c: xor r9, rdi
    r9 = t28;

    // 0x141b5d489: xor rax, r9
    rax = t29;

    // 0x141b5d48c: mov r11, rax
    r11 = v4103;

    // 0x141b5d4a0: mov r8, r14
    r8 = v3941;

    // 0x141b5d4a3: xor r8, rax
    r8 = t30;

    // 0x141b5d4a6: imul r8, rax
    r8 = t31;

    // 0x141b5d4aa: mov rcx, r8
    rcx = v4134;

    // 0x141b5d4ad: shr rcx, 0x3c
    rcx = t32;

    // 0x141b5d4b1: mov r9, r8
    r9 = v4134;

    // 0x141b5d4b4: shr r9, 0x20
    r9 = t33;

    // 0x141b5d4b8: shr r9, cl
    r9 = t34;

    // 0x141b5d4bb: xor r9, r8
    r9 = t35;

    // 0x141b5d4be: imul r9, rax
    r9 = t36;

    // 0x141b5d4c2: xor r9, rdi
    r9 = t37;

    // 0x141b5d4cf: xor rcx, r9
    rcx = t38;

    // 0x141b5d4d9: xor rsi, rdi
    rsi = t39;

    // 0x141b5d4ed: add rax, rsi
    rax = t40;

    // 0x141b5d4f3: or rcx, r11
    rcx = t41;

    // 0x141b5d4f6: sete r8b
    r8 = t42;

    // 0x141b5d504: xor r14, r9
    r14 = t43;

    // 0x141b5d507: imul r14, r9
    r14 = t44;

    // 0x141b5d50b: mov rcx, r14
    rcx = v4254;

    // 0x141b5d50e: shr rcx, 0x3c
    rcx = t45;

    // 0x141b5d512: mov r15, r14
    r15 = v4254;

    // 0x141b5d515: shr r15, 0x20
    r15 = t46;

    // 0x141b5d519: shr r15, cl
    r15 = t47;

    // 0x141b5d51c: xor r15, r14
    r15 = t48;

    // 0x141b5d51f: imul r15, r9
    r15 = t49;

    // 0x141b5d523: xor r15, rdi
    r15 = t50;

    // 0x141b5d530: xor rcx, r15
    rcx = t51;

    // 0x141b5d53f: sete cl
    rcx = t52;

    // 0x141b5d542: and ecx, r8d
    rcx = t53;

    // 0x141b5d545: mov r11, rcx
    r11 = v4326;

    // 0x141b5d556: mov r8, rdx
    r8 = v3096;

    // 0x141b5d559: xor r8, rdi
    r8 = t54;

    // 0x141b5d55c: imul r8, rdi
    r8 = t55;

    // 0x141b5d560: mov rcx, r8
    rcx = v4357;

    // 0x141b5d563: shr rcx, 0x3c
    rcx = t56;

    // 0x141b5d567: mov r9, r8
    r9 = v4357;

    // 0x141b5d56a: shr r9, 0x20
    r9 = t57;

    // 0x141b5d56e: shr r9, cl
    r9 = t58;

    // 0x141b5d57b: mov rsi, rdx
    rsi = v3096;

    // 0x141b5d57e: xor rsi, r14
    rsi = t59;

    // 0x141b5d581: imul rsi, r14
    rsi = t60;

    // 0x141b5d585: mov rcx, rsi
    rcx = v4397;

    // 0x141b5d588: shr rcx, 0x3c
    rcx = t61;

    // 0x141b5d58c: mov r15, rsi
    r15 = v4397;

    // 0x141b5d58f: shr r15, 0x20
    r15 = t62;

    // 0x141b5d593: shr r15, cl
    r15 = t63;

    // 0x141b5d596: xor r9, r8
    r9 = t64;

    // 0x141b5d599: imul r9, rdi
    r9 = t65;

    // 0x141b5d59d: xor r15, rsi
    r15 = t66;

    // 0x141b5d5a0: imul r15, r14
    r15 = t67;

    // 0x141b5d5a4: xor r15, r9
    r15 = t68;

    // 0x141b5d5b1: xor rcx, r15
    rcx = t69;

    // 0x141b5d5b4: mov r14, rcx
    r14 = v4457;

    // 0x141b5d5c8: mov rdi, rdx
    rdi = v3096;

    // 0x141b5d5cb: xor rdi, rsi
    rdi = t70;

    // 0x141b5d5ce: imul rdi, rsi
    rdi = t71;

    // 0x141b5d5d2: mov rcx, rdi
    rcx = v4488;

    // 0x141b5d5d5: shr rcx, 0x3c
    rcx = t72;

    // 0x141b5d5d9: mov r8, rdi
    r8 = v4488;

    // 0x141b5d5dc: shr r8, 0x20
    r8 = t73;

    // 0x141b5d5e0: shr r8, cl
    r8 = t74;

    // 0x141b5d5e3: xor r8, rdi
    r8 = t75;

    // 0x141b5d5e6: imul r8, rsi
    r8 = t76;

    // 0x141b5d5ea: xor r8, r9
    r8 = t77;

    // 0x141b5d5f7: xor rsi, r8
    rsi = t78;

    // 0x141b5d601: imul rax, r11
    rax = t79;

    // 0x141b5d621: sub rdi, rax
    rdi = t80;

    // 0x141b5d624: imul rdi, rcx
    rdi = v4594;

    // 0x141b5d628: mov rcx, r14
    rcx = v4464;

    // 0x141b5d62b: or rcx, rsi
    rcx = t81;

    // 0x141b5d62e: sete sil
    rsi = t82;

    // 0x141b5d63c: mov r14, rdx
    r14 = v3096;

    // 0x141b5d63f: xor r14, r8
    r14 = t83;

    // 0x141b5d642: imul r14, r8
    r14 = t84;

    // 0x141b5d646: mov rcx, r14
    rcx = v4628;

    // 0x141b5d649: shr rcx, 0x3c
    rcx = t85;

    // 0x141b5d64d: mov r15, r14
    r15 = v4628;

    // 0x141b5d650: shr r15, 0x20
    r15 = t86;

    // 0x141b5d654: shr r15, cl
    r15 = t87;

    // 0x141b5d657: xor r15, r14
    r15 = t88;

    // 0x141b5d65a: imul r15, r8
    r15 = t89;

    // 0x141b5d65e: and bl, sil
    rbx = t90;

    // 0x141b5d661: xor r15, r9
    r15 = t91;

    // 0x141b5d66e: xor rsi, r15
    rsi = t92;

    // 0x141b5d67d: sete sil
    rsi = t93;

    // 0x141b5d681: movzx ecx, bl
    rcx = t94;

    // 0x141b5d684: and esi, ecx
    rsi = t95;

    // 0x141b5d686: mov r11, rsi
    r11 = v4711;

    // 0x141b5d697: xor rdx, rsi
    rdx = t96;

    // 0x141b5d69a: imul rdx, rsi
    rdx = t97;

    // 0x141b5d69e: mov rcx, rdx
    rcx = v4740;

    // 0x141b5d6a1: shr rcx, 0x3c
    rcx = t98;

    // 0x141b5d6a5: mov r8, rdx
    r8 = v4740;

    // 0x141b5d6a8: shr r8, 0x20
    r8 = t99;

    // 0x141b5d6ac: shr r8, cl
    r8 = t100;

    // 0x141b5d6af: xor r8, rdx
    r8 = t101;

    // 0x141b5d6b2: imul r8, rsi
    r8 = t102;

    // 0x141b5d6b6: xor r8, r9
    r8 = t103;

    // 0x141b5d6c0: add rdi, rax
    rdi = t104;

    // 0x141b5d6c3: mov rax, r8
    rax = v4780;

    // 0x141b5d6c6: sub rax, rdi
    rax = t105;

    // 0x141b5d6d3: add r8, rax
    r8 = t106;

    // 0x141b5d6e0: mov r9, qword ptr [rbp - 0x58]
    r9 = v3419;

    // 0x141b5d6e4: mov rsi, r9
    rsi = v4828;

    // 0x141b5d6e7: xor rsi, rdx
    rsi = v4826;

    // 0x141b5d6ee: mov rcx, rsi
    rcx = v4839;

    // 0x141b5d6f5: mov rax, rsi
    rax = v4839;

    // 0x141b5d6ff: imul r8, r11
    r8 = t107;

    // 0x141b5d703: add r8, rdi
    r8 = t108;

    // 0x141b5d717: mov rdi, r9
    rdi = v4828;

    // 0x141b5d71a: mov rbx, r9
    rbx = v4828;

    // 0x141b5d71d: xor rdi, rsi
    rdi = v4891;

    // 0x141b5d724: mov rcx, rdi
    rcx = v4904;

    // 0x141b5d72b: mov rdx, rdi
    rdx = v4904;

    // 0x141b5d749: mov rdi, r9
    rdi = v4828;

    // 0x141b5d74c: xor rdi, rsi
    rdi = v4951;

    // 0x141b5d753: mov rcx, rdi
    rcx = v4962;

    // 0x141b5d75a: mov r9, rdi
    r9 = v4962;

    // 0x141b5d78b: mov rsi, r12
    rsi = v3900;

    // 0x141b5d79b: sub rdi, r8
    rdi = t109;

    // 0x141b5d7a5: imul rdi, rdx
    rdi = v5040;

    // 0x141b5d7c3: mov r9, rbx
    r9 = v4895;

    // 0x141b5d7c6: xor r9, rsi
    r9 = v5092;

    // 0x141b5d7cd: mov rcx, r9
    rcx = v5103;

    // 0x141b5d7d4: mov r11, r9
    r11 = v5103;

    // 0x141b5d80a: mov r11, rsi
    r11 = v5176;

    // 0x141b5d81b: mov rsi, rbx
    rsi = v4895;

    // 0x141b5d81e: xor rsi, rdx
    rsi = v5196;

    // 0x141b5d825: mov rcx, rsi
    rcx = v5207;

    // 0x141b5d82c: mov r9, rsi
    r9 = v5207;

    // 0x141b5d847: mov rax, r9
    rax = v5247;

    // 0x141b5d84a: sub rax, r8
    rax = t110;

    // 0x141b5d84d: sub rax, rdi
    rax = t111;

    // 0x141b5d85a: add rsi, rax
    rsi = t112;

    // 0x141b5d86f: imul r12, qword ptr [rbp - 0x38]
    r12 = t113;

    // 0x141b5d87e: mov r14, r12
    r14 = v5308;

    // 0x141b5d881: xor r14, rdx
    r14 = t114;

    // 0x141b5d884: imul r14, rdx
    r14 = t115;

    // 0x141b5d888: mov rcx, r14
    rcx = v5323;

    // 0x141b5d88b: shr rcx, 0x3c
    rcx = t116;

    // 0x141b5d88f: mov rax, r14
    rax = v5323;

    // 0x141b5d892: shr rax, 0x20
    rax = t117;

    // 0x141b5d896: shr rax, cl
    rax = t118;

    // 0x141b5d899: xor rax, r14
    rax = t119;

    // 0x141b5d8a6: mov r9, r12
    r9 = v5308;

    // 0x141b5d8a9: xor r9, r13
    r9 = t120;

    // 0x141b5d8ac: imul r9, r13
    r9 = t121;

    // 0x141b5d8b0: mov rcx, r9
    rcx = v5370;

    // 0x141b5d8b3: shr rcx, 0x3c
    rcx = t122;

    // 0x141b5d8b7: mov r14, r9
    r14 = v5370;

    // 0x141b5d8ba: shr r14, 0x20
    r14 = t123;

    // 0x141b5d8be: shr r14, cl
    r14 = t124;

    // 0x141b5d8c1: imul rax, rdx
    rax = t125;

    // 0x141b5d8c5: xor r14, r9
    r14 = t126;

    // 0x141b5d8c8: imul r14, r13
    r14 = t127;

    // 0x141b5d8cc: xor r14, rax
    r14 = t128;

    // 0x141b5d8d9: mov r9, r12
    r9 = v5308;

    // 0x141b5d8dc: xor r9, rdx
    r9 = t129;

    // 0x141b5d8df: imul r9, rdx
    r9 = t130;

    // 0x141b5d8e3: mov rcx, r9
    rcx = v5432;

    // 0x141b5d8e6: shr rcx, 0x3c
    rcx = t131;

    // 0x141b5d8ea: mov r13, r9
    r13 = v5432;

    // 0x141b5d8ed: shr r13, 0x20
    r13 = t132;

    // 0x141b5d8f1: shr r13, cl
    r13 = t133;

    // 0x141b5d8fe: xor rcx, r14
    rcx = t134;

    // 0x141b5d901: xor r13, r9
    r13 = t135;

    // 0x141b5d904: imul r13, rdx
    r13 = t136;

    // 0x141b5d908: xor r13, rax
    r13 = t137;

    // 0x141b5d915: xor r9, r13
    r9 = t138;

    // 0x141b5d91f: mov r11, qword ptr [rbp - 0x18]
    r11 = v2993;

    // 0x141b5d926: lea r14, [rdi + rsi]
    r14 = v5061;

    // 0x141b5d92a: add r14, r8
    r14 = t139;

    // 0x141b5d937: sub rdx, r14
    rdx = t140;

    // 0x141b5d946: or r9, rcx
    r9 = t141;

    // 0x141b5d949: sete r9b
    r9 = t142;

    // 0x141b5d94d: and r9b, r11b
    r9 = t143;

    // 0x141b5d95a: mov r15, r12
    r15 = v5308;

    // 0x141b5d95d: xor r15, r13
    r15 = t144;

    // 0x141b5d960: imul r15, r13
    r15 = t145;

    // 0x141b5d964: mov rcx, r15
    rcx = v5576;

    // 0x141b5d967: shr rcx, 0x3c
    rcx = t146;

    // 0x141b5d96b: mov r11, r15
    r11 = v5576;

    // 0x141b5d96e: shr r11, 0x20
    r11 = t147;

    // 0x141b5d972: shr r11, cl
    r11 = t148;

    // 0x141b5d975: xor r11, r15
    r11 = t149;

    // 0x141b5d978: imul r11, r13
    r11 = t150;

    // 0x141b5d97c: xor r11, rax
    r11 = t151;

    // 0x141b5d992: sete r11b
    r11 = t152;

    // 0x141b5d99d: mov r13, r11
    r13 = v5639;

    // 0x141b5d9aa: mov r11, r12
    r11 = v5308;

    // 0x141b5d9ad: xor r11, r9
    r11 = t153;

    // 0x141b5d9b0: imul r11, r9
    r11 = t154;

    // 0x141b5d9b4: mov rcx, r11
    rcx = v5659;

    // 0x141b5d9b7: shr rcx, 0x3c
    rcx = t155;

    // 0x141b5d9bb: mov r15, r11
    r15 = v5659;

    // 0x141b5d9be: shr r15, 0x20
    r15 = t156;

    // 0x141b5d9c2: shr r15, cl
    r15 = t157;

    // 0x141b5d9c5: xor r15, r11
    r15 = t158;

    // 0x141b5d9c8: imul r15, r9
    r15 = t159;

    // 0x141b5d9cc: xor r15, rax
    r15 = t160;

    // 0x141b5d9cf: sub r15, r8
    r15 = t161;

    // 0x141b5d9d2: sub r15, rdi
    r15 = t162;

    // 0x141b5d9d5: sub r15, rsi
    r15 = v5714;

    // 0x141b5d9d8: sub r15, rdx
    r15 = v5722;

    // 0x141b5d9e5: add rcx, r15
    rcx = t163;

    // 0x141b5d9e8: mov rax, r14
    rax = v5514;

    // 0x141b5d9eb: add rax, qword ptr [rbp - 0x88]
    rax = t164;

    // 0x141b5d9f2: add rax, rdx
    rax = v5750;

    // 0x141b5da0a: add rax, r14
    rax = t165;

    // 0x141b5da0d: add rax, rcx
    rax = v5783;

    // 0x141b5da21: mov rdi, rbx
    rdi = v4895;

    // 0x141b5da31: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3149;

    // 0x141b5da35: imul rdx, rsi
    rdx = t166;

    // 0x141b5da39: sub rsi, rdi
    rsi = v5849;

    // 0x141b5da3c: imul rsi, qword ptr [rbp - 0x30]
    rsi = t167;

    // 0x141b5da41: add rsi, rdi
    rsi = v5863;

    // 0x141b5da44: mov rax, qword ptr [rbp - 0x68]
    rax = v4711;

    // 0x141b5da48: or rax, qword ptr [rbp - 0x70]
    rax = t168;

    // 0x141b5da50: sub rdx, rsi
    rdx = t169;

    // 0x141b5da5c: mov rdi, rbx
    rdi = v4895;

    // 0x141b5da62: imul rdx, rax
    rdx = t170;

    // 0x141b5da66: sub rdi, rsi
    rdi = t171;

    // 0x141b5da69: mov r15, qword ptr [rbp - 0x20]
    r15 = v3188;

    // 0x141b5da6d: sub r15, rsi
    r15 = t172;

    // 0x141b5da70: add rsi, rdx
    rsi = t173;

    // 0x141b5da73: sub rdi, rdx
    rdi = t174;

    // 0x141b5da76: sub r15, rdx
    r15 = t175;

    // 0x141b5da79: mov r10, qword ptr [rbp - 0x28]
    r10 = v5176;

    // 0x141b5da7d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5048;

    // 0x141b5da81: or r10, rbx
    r10 = v5977;

    // 0x141b5da84: imul rdi, r10
    rdi = v5959;

    // 0x141b5da8c: add rsi, rdi
    rsi = t176;

    // 0x141b5da8f: sub r15, rdi
    r15 = t177;

    // 0x141b5da92: or r13, qword ptr [rbp - 0x60]
    r13 = v5532;

    // 0x141b5da9a: add r15, rsi
    r15 = v6001;

    // 0x141b5da9d: mov rax, qword ptr [rbp - 0xc8]
    rax = v4303;

    // 0x141b5daa4: or rax, qword ptr [rbp - 0xd0]
    rax = t178;

    // 0x141b5daab: mov r9, qword ptr [rbp - 0x100]
    r9 = v3162;

    // 0x141b5dab2: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3242;

    // 0x141b5dab9: sub r11, r9
    r11 = t179;

    // 0x141b5dac1: mov dl, byte ptr [rbp - 1]
    rdx = t180;

    // 0x141b5dac7: or rax, qword ptr [rbp - 0xd8]
    rax = t181;

    // 0x141b5dace: setne dil
    rdi = t182;

    // 0x141b5dad2: mov rax, qword ptr [rbp - 0xb0]
    rax = v4684;

    // 0x141b5dad9: or rax, qword ptr [rbp - 0xb8]
    rax = t183;

    // 0x141b5dae0: or rax, qword ptr [rbp - 0xc0]
    rax = t184;

    // 0x141b5dae7: setne r8b
    r8 = t185;

    // 0x141b5daeb: or r8b, dl
    r8 = t185;

    // 0x141b5daee: and r8b, sil
    r8 = t186;

    // 0x141b5daf1: movzx esi, r8b
    rsi = t187;

    // 0x141b5daf5: mov r8d, esi
    r8 = t187;

    // 0x141b5daf8: and r8b, dil
    r8 = t188;

    // 0x141b5dafb: movzx edi, r8b
    rdi = t189;

    // 0x141b5daff: or rdi, r10
    rdi = t190;

    // 0x141b5db02: imul rdi, r11
    rdi = t191;

    // 0x141b5db14: sub r8, r9
    r8 = t192;

    // 0x141b5db17: add r9, rdi
    r9 = t193;

    // 0x141b5db1a: sub r8, rdi
    r8 = t194;

    // 0x141b5db27: add rdi, r8
    rdi = t195;

    // 0x141b5db2a: mov r10, r13
    r10 = v6017;

    // 0x141b5db31: add rdi, r9
    rdi = v6156;

    // 0x141b5db34: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2794;

    // 0x141b5db38: mov r8, qword ptr [rbp - 0x108]
    r8 = v3175;

    // 0x141b5db42: mov r11, qword ptr [rbp - 0x118]
    r11 = v2926;

    // 0x141b5db4c: mov r9, r8
    r9 = v6210;

    // 0x141b5db63: mov rax, qword ptr [rbp - 0x98]
    rax = v5152;

    // 0x141b5db71: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x141b5db75: mov r13, qword ptr [rbp - 0x18]
    r13 = v5791;

    // 0x141b5db84: setne dil
    rdi = t196;

    // 0x141b5db88: or dil, r9b
    rdi = t196;

    // 0x141b5db8b: and dil, cl
    rdi = t197;

    // 0x141b5db92: or rdi, r10
    rdi = v6182;

    // 0x141b5db99: mov r9, r11
    r9 = v6208;

    // 0x141b5dbac: add r8, rdi
    r8 = v6326;

    // 0x141b5dbb3: mov rcx, rax
    rcx = v6248;

    // 0x141b5dbb6: or rsi, rbx
    rsi = t198;

    // 0x141b5dbb9: or rsi, r10
    rsi = v6355;

    // 0x141b5dbc3: or rsi, qword ptr [rbp - 0x28]
    rsi = v6362;

    // 0x141b5dbd1: imul rdi, rsi
    rdi = t199;

    // 0x141b5dbdf: add rsi, rdi
    rsi = t200;

    // 0x141b5dbe2: imul rsi, rdx
    rsi = t201;

    // 0x141b5dbe6: mov rax, qword ptr [rbp - 0x58]
    rax = v3419;

    // 0x141b5dbea: mov rdi, rax
    rdi = v6407;

    // 0x141b5dc06: and r9, r11
    r9 = v6429;

    // 0x141b5dc26: mov rbx, rcx
    rbx = v6353;

    // 0x141b5dc31: or r15, r11
    r15 = v6463;

    // 0x141b5dc34: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3203;

    // 0x141b5dc3b: sub rdx, r15
    rdx = v6521;

    // 0x141b5dc3e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5877;

    // 0x141b5dc42: or rdi, qword ptr [rbp - 0x30]
    rdi = t202;

    // 0x141b5dc46: imul rdi, rdx
    rdi = t203;

    // 0x141b5dc4a: add rdi, r15
    rdi = v6540;

    // 0x141b5dc4d: mov rsi, rax
    rsi = v6407;

    // 0x141b5dc50: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3216;

    // 0x141b5dc57: or rsi, rdx
    rsi = v6554;

    // 0x141b5dc5a: lea r8, [rax + rdx]
    r8 = v6554;

    // 0x141b5dc5e: mov r9, r8
    r9 = v6563;

    // 0x141b5dc6e: mov r11, rdx
    r11 = v6554;

    // 0x141b5dc71: and r11, rsi
    r11 = t204;

    // 0x141b5dc74: and r9, rsi
    r9 = t205;

    // 0x141b5dc77: mov r15, rdx
    r15 = v6554;

    // 0x141b5dc7a: shr r15, 0x28
    r15 = t206;

    // 0x141b5dc85: or r13d, r15d
    r13 = t207;

    // 0x141b5dc8b: adc eax, r15d
    rax = t208;

    // 0x141b5dc94: sbb eax, r13d
    rax = t209;

    // 0x141b5dc97: shl rax, 0x28
    rax = t210;

    // 0x141b5dc9b: sub r8, rdi
    r8 = t211;

    // 0x141b5dc9e: add r8, rax
    r8 = t212;

    // 0x141b5dca1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5979;

    // 0x141b5dca5: imul r8, rcx
    r8 = v6675;

    // 0x141b5dcb7: imul r9, rdx
    r9 = t213;

    // 0x141b5dcbb: sub r9, rdi
    r9 = t214;

    // 0x141b5dcbe: add rdi, r8
    rdi = t215;

    // 0x141b5dcc1: sub r9, r8
    r9 = t216;

    // 0x141b5dcc8: add r9, rdi
    r9 = v6705;

    // 0x141b5dcdc: mov rax, qword ptr [rbp - 0x40]
    rax = v2796;

    // 0x141b5dce7: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3918;

    // 0x141b5dcf9: or r8, r9
    r8 = v6779;

    // 0x141b5dd14: mov r9, qword ptr [rbp - 0x80]
    r9 = v3046;

    // 0x141b5dd45: add r8, r9
    r8 = v6816;

    // 0x141b5dd4b: add rbx, r9
    rbx = v6816;

    // 0x141b5dd4e: mov r11, qword ptr [rbp - 0x140]
    r11 = v3071;

    // 0x141b5dd55: add r11, r9
    r11 = v6816;

    // 0x141b5dd58: add r13, r9
    r13 = v6816;

    // 0x141b5dd5b: mov r15, qword ptr [rbp - 0x30]
    r15 = v4326;

    // 0x141b5dd5f: imul r8, r15
    r8 = t217;

    // 0x141b5dd63: sub r10, r8
    r10 = t218;

    // 0x141b5dd66: sub rbx, r8
    rbx = t219;

    // 0x141b5dd69: sub r11, r8
    r11 = t220;

    // 0x141b5dd6c: mov r9, r11
    r9 = v6888;

    // 0x141b5dd6f: sub r13, r8
    r13 = t221;

    // 0x141b5dd72: add r8, rdi
    r8 = t222;

    // 0x141b5dd75: mov r11, qword ptr [rbp - 0x70]
    r11 = v4574;

    // 0x141b5dd79: imul r10, r11
    r10 = v6872;

    // 0x141b5dd7d: sub rbx, r10
    rbx = t223;

    // 0x141b5dd80: sub r9, r10
    r9 = t224;

    // 0x141b5dd83: sub r13, r10
    r13 = t225;

    // 0x141b5dd86: add r8, r10
    r8 = t226;

    // 0x141b5dd89: mov r10, qword ptr [rbp - 0x68]
    r10 = v4711;

    // 0x141b5dd8d: imul rbx, r10
    rbx = t227;

    // 0x141b5dd91: mov rdi, r9
    rdi = v6928;

    // 0x141b5dd94: sub rdi, rbx
    rdi = t228;

    // 0x141b5dd97: sub r13, rbx
    r13 = t229;

    // 0x141b5dd9a: add r8, rbx
    r8 = t230;

    // 0x141b5dd9d: imul rdi, rcx
    rdi = v6960;

    // 0x141b5dda1: sub r13, rdi
    r13 = t231;

    // 0x141b5dda4: add r8, rdi
    r8 = t232;

    // 0x141b5ddb1: add rdi, r8
    rdi = t233;

    // 0x141b5ddb4: mov r9, qword ptr [rbp - 0x90]
    r9 = v6182;

    // 0x141b5ddbf: add rdi, r13
    rdi = v7006;

    // 0x141b5ddc2: mov r13, qword ptr [rbp - 0x48]
    r13 = v2792;

    // 0x141b5ddcd: imul rsi, rdx
    rsi = t234;

    // 0x141b5ddd5: add rsi, rdx
    rsi = v6554;

    // 0x141b5dddf: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3229;

    // 0x141b5dded: imul rax, rsi
    rax = t235;

    // 0x141b5ddf5: add rax, rsi
    rax = v7068;

    // 0x141b5de09: mov r8, qword ptr [rbp - 0x148]
    r8 = v3255;

    // 0x141b5de10: imul rsi, r8
    rsi = t236;

    // 0x141b5de1e: imul rdi, r8
    rdi = t237;

    // 0x141b5de22: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3569;

    // 0x141b5de29: sub rsi, rdx
    rsi = v7103;

    // 0x141b5de2c: imul rsi, r15
    rsi = t238;

    // 0x141b5de30: add rdx, rsi
    rdx = v7123;

    // 0x141b5de33: sub rdi, rdx
    rdi = t239;

    // 0x141b5de36: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5877;

    // 0x141b5de3a: imul rdi, rbx
    rdi = t240;

    // 0x141b5de3e: add rsi, rdi
    rsi = t241;

    // 0x141b5de41: neg rsi
    rsi = t242;

    // 0x141b5de44: imul rsi, rcx
    rsi = v7157;

    // 0x141b5de48: sub r12, rdx
    r12 = t243;

    // 0x141b5de4b: add rdx, rdi
    rdx = t244;

    // 0x141b5de4e: sub r12, rdi
    r12 = t245;

    // 0x141b5de51: add rdx, rsi
    rdx = t246;

    // 0x141b5de54: sub r12, rsi
    r12 = t247;

    // 0x141b5de5b: add r12, rdx
    r12 = v7193;

    // 0x141b5de6f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4201;

    // 0x141b5de76: sub rcx, rdx
    rcx = t248;

    // 0x141b5de79: imul rcx, r11
    rcx = v7236;

    // 0x141b5de7d: add rcx, rdx
    rcx = t249;

    // 0x141b5de80: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4780;

    // 0x141b5de87: sub rsi, rcx
    rsi = t250;

    // 0x141b5de94: add rdx, rsi
    rdx = t251;

    // 0x141b5de97: imul rdx, r10
    rdx = t252;

    // 0x141b5de9b: mov rax, qword ptr [rbp - 0xe0]
    rax = v5247;

    // 0x141b5dea2: sub rax, rcx
    rax = t253;

    // 0x141b5dea5: sub rax, rdx
    rax = t254;

    // 0x141b5deb2: add rsi, rax
    rsi = t255;

    // 0x141b5deb5: add rcx, qword ptr [rbp - 0x88]
    rcx = t256;

    // 0x141b5debc: add rcx, rdx
    rcx = t257;

    // 0x141b5dec9: add rdx, rcx
    rdx = t258;

    // 0x141b5decc: mov r9, qword ptr [rbp - 0x28]
    r9 = v5176;

    // 0x141b5ded4: add rdx, rsi
    rdx = v7326;

    // 0x141b5dee5: imul r14, r15
    r14 = t259;

    // 0x141b5def3: imul rdx, r15
    rdx = t260;

    // 0x141b5df01: add rcx, rdx
    rcx = t261;

    // 0x141b5df04: imul rcx, rbx
    rcx = t262;

    // 0x141b5df08: sub rdx, rcx
    rdx = t263;

    // 0x141b5df15: add rsi, rdx
    rsi = t264;

    // 0x141b5df18: imul rsi, qword ptr [rbp - 0x50]
    rsi = v7401;

    // 0x141b5df1d: sub rdx, rsi
    rdx = t265;

    // 0x141b5df2a: add rdi, rdx
    rdi = t266;

    // 0x141b5df31: sub rdx, rdi
    rdx = v7413;

    // 0x141b5df3e: add r8, rdx
    r8 = t267;

    // 0x141b5df46: sub rdx, r8
    rdx = v7435;

    // 0x141b5df53: add r9, rdx
    r9 = t268;

    // 0x141b5df5e: add r14, qword ptr [rbp - 0x138]
    r14 = t269;

    // 0x141b5df65: add r14, rcx
    r14 = t270;

    // 0x141b5df68: add r14, rsi
    r14 = t271;

    // 0x141b5df6b: add r14, rdi
    r14 = v7495;

    // 0x141b5df6e: add r14, r8
    r14 = v7503;

    // 0x141b5df71: add r14, r9
    r14 = v7511;

    // 0x141b5df7e: add rcx, r14
    rcx = t272;

    // 0x141b5df81: add rcx, qword ptr [rbp - 0x18]
    rcx = t273;

    // 0x141b5df85: mov r12, r13
    r12 = v7028;

    // 0x141b5df8f: pop rbp
    rbp = v2057;

    // 0x1403c08c0: mov rsp, r12
    rsp = v7545;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6028;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6188;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6334;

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
    r9 = v6725;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7020;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7049;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7080;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7213;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7579;

    // 0x14014ff7b: mov rax, rcx
    rax = v7573;

    // 0x14014ff88: mov r10, rsi
    r10 = v7707;

    // 0x14014ff8b: imul r10, r8
    r10 = t274;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7715;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t275;

    // 0x14014ff96: mov rcx, r10
    rcx = v7715;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t276;

    // 0x14014ff9d: shr rbx, cl
    rbx = t277;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7629;

    // 0x14014ffa3: xor rbx, r10
    rbx = t278;

    // 0x14014ffa6: imul rbx, r8
    rbx = t279;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t280;

    // 0x14014ffad: shl rax, 0x30
    rax = t281;

    // 0x14014ffb1: or rax, r9
    rax = t282;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t283;

    // 0x14014ffc9: neg rcx
    rcx = t284;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t285;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t286;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t287;

    // 0x14014fff8: imul rdx, rbx
    rdx = t288;

    // 0x140150003: sub r9, rdx
    r9 = t289;

    // 0x140150006: mov rdx, rax
    rdx = v7771;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t290;
    *(uint8_t*)0x7fff001fee4e = t291;
    *(uint8_t*)0x7fff001fee4d = t292;
    *(uint8_t*)0x7fff001fee4c = t293;
    *(uint8_t*)0x7fff001fee4b = t294;
    *(uint8_t*)0x7fff001fee4a = t295;
    *(uint8_t*)0x7fff001fee49 = t296;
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
    *(uint8_t*)0x7fff001fee77 = t297;
    *(uint8_t*)0x7fff001fee76 = t298;
    *(uint8_t*)0x7fff001fee75 = t299;
    *(uint8_t*)0x7fff001fee74 = t300;
    *(uint8_t*)0x7fff001fee73 = t301;
    *(uint8_t*)0x7fff001fee72 = t302;
    *(uint8_t*)0x7fff001fee71 = t303;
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
    *(uint8_t*)0x7fff001fee97 = t304;
    *(uint8_t*)0x7fff001fee96 = t305;
    *(uint8_t*)0x7fff001fee95 = t306;
    *(uint8_t*)0x7fff001fee94 = t307;
    *(uint8_t*)0x7fff001fee93 = t308;
    *(uint8_t*)0x7fff001fee92 = t309;
    *(uint8_t*)0x7fff001fee91 = t310;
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
    *(uint8_t*)0x7fff001feecf = t311;
    *(uint8_t*)0x7fff001feece = t312;
    *(uint8_t*)0x7fff001feecd = t313;
    *(uint8_t*)0x7fff001feecc = t314;
    *(uint8_t*)0x7fff001feecb = t315;
    *(uint8_t*)0x7fff001feeca = t316;
    *(uint8_t*)0x7fff001feec9 = t317;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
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
    *(uint8_t*)0x7fff001fef2f = t325;
    *(uint8_t*)0x7fff001fef2e = t326;
    *(uint8_t*)0x7fff001fef2d = t327;
    *(uint8_t*)0x7fff001fef2c = t328;
    *(uint8_t*)0x7fff001fef2b = t329;
    *(uint8_t*)0x7fff001fef2a = t330;
    *(uint8_t*)0x7fff001fef29 = t331;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t332;
    *(uint8_t*)0x7fff001fef3e = t333;
    *(uint8_t*)0x7fff001fef3d = t334;
    *(uint8_t*)0x7fff001fef3c = t335;
    *(uint8_t*)0x7fff001fef3b = t336;
    *(uint8_t*)0x7fff001fef3a = t337;
    *(uint8_t*)0x7fff001fef39 = t338;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t339;
    *(uint8_t*)0x7fff001fef46 = t340;
    *(uint8_t*)0x7fff001fef45 = t341;
    *(uint8_t*)0x7fff001fef44 = t342;
    *(uint8_t*)0x7fff001fef43 = t343;
    *(uint8_t*)0x7fff001fef42 = t344;
    *(uint8_t*)0x7fff001fef41 = t345;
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
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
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
    *(uint8_t*)0x7fff001fef97 = t353;
    *(uint8_t*)0x7fff001fef96 = t354;
    *(uint8_t*)0x7fff001fef95 = t355;
    *(uint8_t*)0x7fff001fef94 = t356;
    *(uint8_t*)0x7fff001fef93 = t357;
    *(uint8_t*)0x7fff001fef92 = t358;
    *(uint8_t*)0x7fff001fef91 = t359;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t360;
    *(uint8_t*)0x7fff001fef9e = t361;
    *(uint8_t*)0x7fff001fef9d = t362;
    *(uint8_t*)0x7fff001fef9c = t363;
    *(uint8_t*)0x7fff001fef9b = t364;
    *(uint8_t*)0x7fff001fef9a = t365;
    *(uint8_t*)0x7fff001fef99 = t366;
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
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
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

    // 0x140453e29: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141bffadd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141bffaee: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b5cfe0: push rbp
    *(uint8_t*)0x7fff001fee37 = t346;
    *(uint8_t*)0x7fff001fee36 = t347;
    *(uint8_t*)0x7fff001fee35 = t348;
    *(uint8_t*)0x7fff001fee34 = t349;
    *(uint8_t*)0x7fff001fee33 = t350;
    *(uint8_t*)0x7fff001fee32 = t351;
    *(uint8_t*)0x7fff001fee31 = t352;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b5d015: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7b92eb572fb7e071;

    // 0x141b5d018: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141b5d028: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7b92eb572fb7e072;

    // 0x141b5d042: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x141b5d067: cmp r10, r8
    *(bytes<0>*)<sym> = 0x35da20f0bb8c2e65;

    // 0x141b5d06a: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141b5d07b: cmp r10, r8
    *(bytes<0>*)<sym> = 0x35da20f0bb8c2e66;

    // 0x141b5d08f: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xa7;
    *(uint8_t*)0x7fff001fed1e = 0x29;
    *(uint8_t*)0x7fff001fed1d = 0xe2;
    *(uint8_t*)0x7fff001fed1c = 0xfc;
    *(uint8_t*)0x7fff001fed1b = 0x4c;
    *(uint8_t*)0x7fff001fed1a = 0xbe;
    *(uint8_t*)0x7fff001fed19 = 0xbd;
    *(uint64_t*)0x7fff001fed18 = v2926;

    // 0x141b5d0bd: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xe9e7bc26daca8612;

    // 0x141b5d0f1: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3046;

    // 0x141b5d0ff: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3071;

    // 0x141b5d12b: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xe0;
    *(uint8_t*)0x7fff001fedae = 0x6c;
    *(uint8_t*)0x7fff001fedad = 0x38;
    *(uint8_t*)0x7fff001fedac = 0xbb;
    *(uint8_t*)0x7fff001fedab = 0xb2;
    *(uint8_t*)0x7fff001fedaa = 0xf4;
    *(uint8_t*)0x7fff001feda9 = 0xfb;
    *(uint64_t*)0x7fff001feda8 = v3136;

    // 0x141b5d136: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t374;
    *(uint8_t*)0x7fff001fee26 = t375;
    *(uint8_t*)0x7fff001fee25 = t376;
    *(uint8_t*)0x7fff001fee24 = t377;
    *(uint8_t*)0x7fff001fee23 = t378;
    *(uint8_t*)0x7fff001fee22 = t379;
    *(uint8_t*)0x7fff001fee21 = t380;
    *(uint64_t*)0x7fff001fee20 = v3149;

    // 0x141b5d13e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t381;
    *(uint8_t*)0x7fff001fed36 = t382;
    *(uint8_t*)0x7fff001fed35 = t383;
    *(uint8_t*)0x7fff001fed34 = t384;
    *(uint8_t*)0x7fff001fed33 = t385;
    *(uint8_t*)0x7fff001fed32 = t386;
    *(uint8_t*)0x7fff001fed31 = t387;
    *(uint64_t*)0x7fff001fed30 = v3162;

    // 0x141b5d149: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3175;

    // 0x141b5d157: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t388;
    *(uint8_t*)0x7fff001fee16 = t389;
    *(uint8_t*)0x7fff001fee15 = t390;
    *(uint8_t*)0x7fff001fee14 = t391;
    *(uint8_t*)0x7fff001fee13 = t392;
    *(uint8_t*)0x7fff001fee12 = t393;
    *(uint8_t*)0x7fff001fee11 = t394;
    *(uint64_t*)0x7fff001fee10 = v3188;

    // 0x141b5d169: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t395;
    *(uint8_t*)0x7fff001fed16 = t396;
    *(uint8_t*)0x7fff001fed15 = t397;
    *(uint8_t*)0x7fff001fed14 = t398;
    *(uint8_t*)0x7fff001fed13 = t399;
    *(uint8_t*)0x7fff001fed12 = t400;
    *(uint8_t*)0x7fff001fed11 = t401;
    *(uint64_t*)0x7fff001fed10 = v3203;

    // 0x141b5d177: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t402;
    *(uint8_t*)0x7fff001fed0e = t403;
    *(uint8_t*)0x7fff001fed0d = t404;
    *(uint8_t*)0x7fff001fed0c = t405;
    *(uint8_t*)0x7fff001fed0b = t406;
    *(uint8_t*)0x7fff001fed0a = t407;
    *(uint8_t*)0x7fff001fed09 = t408;
    *(uint64_t*)0x7fff001fed08 = v3216;

    // 0x141b5d185: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t409;
    *(uint8_t*)0x7fff001fedfe = t410;
    *(uint8_t*)0x7fff001fedfd = t411;
    *(uint8_t*)0x7fff001fedfc = t412;
    *(uint8_t*)0x7fff001fedfb = t413;
    *(uint8_t*)0x7fff001fedfa = t414;
    *(uint8_t*)0x7fff001fedf9 = t415;
    *(uint64_t*)0x7fff001fedf8 = v3229;

    // 0x141b5d190: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t416;
    *(uint8_t*)0x7fff001fed46 = t417;
    *(uint8_t*)0x7fff001fed45 = t418;
    *(uint8_t*)0x7fff001fed44 = t419;
    *(uint8_t*)0x7fff001fed43 = t420;
    *(uint8_t*)0x7fff001fed42 = t421;
    *(uint8_t*)0x7fff001fed41 = t422;
    *(uint64_t*)0x7fff001fed40 = v3242;

    // 0x141b5d19e: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t423;
    *(uint8_t*)0x7fff001fecee = t424;
    *(uint8_t*)0x7fff001feced = t425;
    *(uint8_t*)0x7fff001fecec = t426;
    *(uint8_t*)0x7fff001feceb = t427;
    *(uint8_t*)0x7fff001fecea = t428;
    *(uint8_t*)0x7fff001fece9 = t429;
    *(uint64_t*)0x7fff001fece8 = v3255;

    // 0x141b5d1af: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v3128;

    // 0x141b5d228: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3419;

    // 0x141b5d276: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3201;

    // 0x141b5d29f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3569;

    // 0x141b5d319: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2993;

    // 0x141b5d392: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3833;

    // 0x141b5d3e0: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3918;

    // 0x141b5d3f1: mov byte ptr [rax + rdi], cl
    *(uint8_t*)0x7fff001fece0 = 0x0;

    // 0x141b5d48f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t430;
    *(uint8_t*)0x7fff001fed66 = t431;
    *(uint8_t*)0x7fff001fed65 = t432;
    *(uint8_t*)0x7fff001fed64 = t433;
    *(uint8_t*)0x7fff001fed63 = t434;
    *(uint8_t*)0x7fff001fed62 = t435;
    *(uint8_t*)0x7fff001fed61 = t436;
    *(uint64_t*)0x7fff001fed60 = v4103;

    // 0x141b5d4d2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t437;
    *(uint8_t*)0x7fff001fed5e = t438;
    *(uint8_t*)0x7fff001fed5d = t439;
    *(uint8_t*)0x7fff001fed5c = t440;
    *(uint8_t*)0x7fff001fed5b = t441;
    *(uint8_t*)0x7fff001fed5a = t442;
    *(uint8_t*)0x7fff001fed59 = t443;
    *(uint64_t*)0x7fff001fed58 = v4183;

    // 0x141b5d4dc: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t444;
    *(uint8_t*)0x7fff001fed26 = t445;
    *(uint8_t*)0x7fff001fed25 = t446;
    *(uint8_t*)0x7fff001fed24 = t447;
    *(uint8_t*)0x7fff001fed23 = t448;
    *(uint8_t*)0x7fff001fed22 = t449;
    *(uint8_t*)0x7fff001fed21 = t450;
    *(uint64_t*)0x7fff001fed20 = v4201;

    // 0x141b5d533: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t451;
    *(uint8_t*)0x7fff001fed6e = t452;
    *(uint8_t*)0x7fff001fed6d = t453;
    *(uint8_t*)0x7fff001fed6c = t454;
    *(uint8_t*)0x7fff001fed6b = t455;
    *(uint8_t*)0x7fff001fed6a = t456;
    *(uint8_t*)0x7fff001fed69 = t457;
    *(uint64_t*)0x7fff001fed68 = v4303;

    // 0x141b5d542: and ecx, r8d
    *(bytes<0>*)<sym> = t458;

    // 0x141b5d548: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t459;
    *(uint8_t*)0x7fff001fee06 = t460;
    *(uint8_t*)0x7fff001fee05 = t461;
    *(uint8_t*)0x7fff001fee04 = t462;
    *(uint8_t*)0x7fff001fee03 = t463;
    *(uint8_t*)0x7fff001fee02 = t464;
    *(uint8_t*)0x7fff001fee01 = t465;
    *(uint64_t*)0x7fff001fee00 = v4326;

    // 0x141b5d5b7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t466;
    *(uint8_t*)0x7fff001fed7e = t467;
    *(uint8_t*)0x7fff001fed7d = t468;
    *(uint8_t*)0x7fff001fed7c = t469;
    *(uint8_t*)0x7fff001fed7b = t470;
    *(uint8_t*)0x7fff001fed7a = t471;
    *(uint8_t*)0x7fff001fed79 = t472;
    *(uint64_t*)0x7fff001fed78 = v4457;

    // 0x141b5d5fa: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t473;
    *(uint8_t*)0x7fff001fed76 = t474;
    *(uint8_t*)0x7fff001fed75 = t475;
    *(uint8_t*)0x7fff001fed74 = t476;
    *(uint8_t*)0x7fff001fed73 = t477;
    *(uint8_t*)0x7fff001fed72 = t478;
    *(uint8_t*)0x7fff001fed71 = t479;
    *(uint64_t*)0x7fff001fed70 = v4537;

    // 0x141b5d60b: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x42;

    // 0x141b5d613: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4574;

    // 0x141b5d671: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t480;
    *(uint8_t*)0x7fff001fed86 = t481;
    *(uint8_t*)0x7fff001fed85 = t482;
    *(uint8_t*)0x7fff001fed84 = t483;
    *(uint8_t*)0x7fff001fed83 = t484;
    *(uint8_t*)0x7fff001fed82 = t485;
    *(uint8_t*)0x7fff001fed81 = t486;
    *(uint64_t*)0x7fff001fed80 = v4684;

    // 0x141b5d681: movzx ecx, bl
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x141b5d684: and esi, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x141b5d689: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t490;
    *(uint8_t*)0x7fff001fedce = t491;
    *(uint8_t*)0x7fff001fedcd = t492;
    *(uint8_t*)0x7fff001fedcc = t493;
    *(uint8_t*)0x7fff001fedcb = t494;
    *(uint8_t*)0x7fff001fedca = t495;
    *(uint8_t*)0x7fff001fedc9 = t496;
    *(uint64_t*)0x7fff001fedc8 = v4711;

    // 0x141b5d6b9: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t497;
    *(uint8_t*)0x7fff001fed4e = t498;
    *(uint8_t*)0x7fff001fed4d = t499;
    *(uint8_t*)0x7fff001fed4c = t500;
    *(uint8_t*)0x7fff001fed4b = t501;
    *(uint8_t*)0x7fff001fed4a = t502;
    *(uint8_t*)0x7fff001fed49 = t503;
    *(uint64_t*)0x7fff001fed48 = v4780;

    // 0x141b5d7a1: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5048;

    // 0x141b5d7ac: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xf6;
    *(uint8_t*)0x7fff001fed96 = 0xfe;
    *(uint8_t*)0x7fff001fed95 = 0x5e;
    *(uint8_t*)0x7fff001fed94 = 0xbf;
    *(uint8_t*)0x7fff001fed93 = 0x6f;
    *(uint8_t*)0x7fff001fed92 = 0xbf;
    *(uint8_t*)0x7fff001fed91 = 0xf9;
    *(uint64_t*)0x7fff001fed90 = v5065;

    // 0x141b5d7f5: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xc6;
    *(uint8_t*)0x7fff001fed9e = 0x7e;
    *(uint8_t*)0x7fff001fed9d = 0xd;
    *(uint8_t*)0x7fff001fed9c = 0x52;
    *(uint8_t*)0x7fff001fed9b = 0x28;
    *(uint8_t*)0x7fff001fed9a = 0x33;
    *(uint8_t*)0x7fff001fed99 = 0x60;
    *(uint64_t*)0x7fff001fed98 = v5152;

    // 0x141b5d80d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5176;

    // 0x141b5d840: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xc6;
    *(uint8_t*)0x7fff001fed56 = 0xae;
    *(uint8_t*)0x7fff001fed55 = 0xf1;
    *(uint8_t*)0x7fff001fed54 = 0xe2;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0xb2;
    *(uint8_t*)0x7fff001fed51 = 0xf8;
    *(uint64_t*)0x7fff001fed50 = v5247;

    // 0x141b5d867: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x141b5d93e: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5532;

    // 0x141b5d989: cmp r11, rcx
    *(bytes<0>*)<sym> = t504;

    // 0x141b5d9f9: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5646;

    // 0x141b5da10: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t505;
    *(uint8_t*)0x7fff001fee1e = t506;
    *(uint8_t*)0x7fff001fee1d = t507;
    *(uint8_t*)0x7fff001fee1c = t508;
    *(uint8_t*)0x7fff001fee1b = t509;
    *(uint8_t*)0x7fff001fee1a = t510;
    *(uint8_t*)0x7fff001fee19 = t511;
    *(uint64_t*)0x7fff001fee18 = v5791;

    // 0x141b5da14: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xa1;
    *(uint8_t*)0x7fff001fedf6 = 0xf9;
    *(uint8_t*)0x7fff001fedf5 = 0x8c;
    *(uint8_t*)0x7fff001fedf4 = 0x1c;
    *(uint8_t*)0x7fff001fedf3 = 0x7a;
    *(uint8_t*)0x7fff001fedf2 = 0xbd;
    *(uint8_t*)0x7fff001fedf1 = 0x98;
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x141b5da4c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t512;
    *(uint8_t*)0x7fff001fee26 = t513;
    *(uint8_t*)0x7fff001fee25 = t514;
    *(uint8_t*)0x7fff001fee24 = t515;
    *(uint8_t*)0x7fff001fee23 = t516;
    *(uint8_t*)0x7fff001fee22 = t517;
    *(uint8_t*)0x7fff001fee21 = t518;
    *(uint64_t*)0x7fff001fee20 = v5877;

    // 0x141b5da88: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5979;

    // 0x141b5daf1: movzx esi, r8b
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x141b5dafb: movzx edi, r8b
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x141b5db79: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001fee47 = t523;
    *(uint8_t*)0x7fff001fee46 = t524;
    *(uint8_t*)0x7fff001fee45 = t525;
    *(uint8_t*)0x7fff001fee44 = t526;
    *(uint8_t*)0x7fff001fee43 = t527;
    *(uint8_t*)0x7fff001fee42 = t528;
    *(uint8_t*)0x7fff001fee41 = t529;
    *(uint64_t*)0x7fff001fee40 = v6250;

    // 0x141b5db7c: mov qword ptr [rax + 8], r15
    *(uint8_t*)0x7fff001fee4f = t530;
    *(uint8_t*)0x7fff001fee4e = t531;
    *(uint8_t*)0x7fff001fee4d = t532;
    *(uint8_t*)0x7fff001fee4c = t533;
    *(uint8_t*)0x7fff001fee4b = t534;
    *(uint8_t*)0x7fff001fee4a = t535;
    *(uint8_t*)0x7fff001fee49 = t536;
    *(uint64_t*)0x7fff001fee48 = v6028;

    // 0x141b5db80: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t537;
    *(uint8_t*)0x7fff001fee76 = t538;
    *(uint8_t*)0x7fff001fee75 = t539;
    *(uint8_t*)0x7fff001fee74 = t540;
    *(uint8_t*)0x7fff001fee73 = t541;
    *(uint8_t*)0x7fff001fee72 = t542;
    *(uint8_t*)0x7fff001fee71 = t543;
    *(uint64_t*)0x7fff001fee70 = v6188;

    // 0x141b5dbaf: mov qword ptr [rax + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v6334;

    // 0x141b5dbbc: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6182;

    // 0x141b5dc0c: cmp r9, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b5dc19: cmp r9, r11
    *(bytes<0>*)<sym> = v6431;

    // 0x141b5dc1f: mov qword ptr [rcx + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t544;
    *(uint8_t*)0x7fff001feeee = t545;
    *(uint8_t*)0x7fff001feeed = t546;
    *(uint8_t*)0x7fff001feeec = t547;
    *(uint8_t*)0x7fff001feeeb = t548;
    *(uint8_t*)0x7fff001feeea = t549;
    *(uint8_t*)0x7fff001feee9 = t550;
    *(uint64_t*)0x7fff001feee8 = v6403;

    // 0x141b5dc85: or r13d, r15d
    *(bytes<0>*)<sym> = t551;

    // 0x141b5dc88: cmp r9, r11
    *(bytes<0>*)<sym> = t552;

    // 0x141b5dc8b: adc eax, r15d
    *(bytes<0>*)<sym> = t553;

    // 0x141b5dc91: cmp r9, r8
    *(bytes<0>*)<sym> = v6586;

    // 0x141b5dc94: sbb eax, r13d
    *(bytes<0>*)<sym> = t554;

    // 0x141b5dccb: mov qword ptr [rbx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t555;
    *(uint8_t*)0x7fff001fef2e = t556;
    *(uint8_t*)0x7fff001fef2d = t557;
    *(uint8_t*)0x7fff001fef2c = t558;
    *(uint8_t*)0x7fff001fef2b = t559;
    *(uint8_t*)0x7fff001fef2a = t560;
    *(uint8_t*)0x7fff001fef29 = t561;
    *(uint64_t*)0x7fff001fef28 = v6725;

    // 0x141b5ddc6: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t562;
    *(uint8_t*)0x7fff001fef36 = t563;
    *(uint8_t*)0x7fff001fef35 = t564;
    *(uint8_t*)0x7fff001fef34 = t565;
    *(uint8_t*)0x7fff001fef33 = t566;
    *(uint8_t*)0x7fff001fef32 = t567;
    *(uint8_t*)0x7fff001fef31 = t568;
    *(uint64_t*)0x7fff001fef30 = v7020;

    // 0x141b5ddd8: mov qword ptr [r13 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t569;
    *(uint8_t*)0x7fff001fef3e = t570;
    *(uint8_t*)0x7fff001fef3d = t571;
    *(uint8_t*)0x7fff001fef3c = t572;
    *(uint8_t*)0x7fff001fef3b = t573;
    *(uint8_t*)0x7fff001fef3a = t574;
    *(uint8_t*)0x7fff001fef39 = t575;
    *(uint64_t*)0x7fff001fef38 = v7049;

    // 0x141b5ddf8: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t576;
    *(uint8_t*)0x7fff001fef46 = t577;
    *(uint8_t*)0x7fff001fef45 = t578;
    *(uint8_t*)0x7fff001fef44 = t579;
    *(uint8_t*)0x7fff001fef43 = t580;
    *(uint8_t*)0x7fff001fef42 = t581;
    *(uint8_t*)0x7fff001fef41 = t582;
    *(uint64_t*)0x7fff001fef40 = v7080;

    // 0x141b5de5e: mov qword ptr [r13 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t583;
    *(uint8_t*)0x7fff001fefb6 = t584;
    *(uint8_t*)0x7fff001fefb5 = t585;
    *(uint8_t*)0x7fff001fefb4 = t586;
    *(uint8_t*)0x7fff001fefb3 = t587;
    *(uint8_t*)0x7fff001fefb2 = t588;
    *(uint8_t*)0x7fff001fefb1 = t589;
    *(uint64_t*)0x7fff001fefb0 = v7213;

    // 0x141b5ded7: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t590;
    *(uint8_t*)0x7fff001fefde = t591;
    *(uint8_t*)0x7fff001fefdd = t592;
    *(uint8_t*)0x7fff001fefdc = t593;
    *(uint8_t*)0x7fff001fefdb = t594;
    *(uint8_t*)0x7fff001fefda = t595;
    *(uint8_t*)0x7fff001fefd9 = t596;
    *(uint64_t*)0x7fff001fefd8 = v7340;

    // 0x1403c08c3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x8;
    *(uint64_t*)0x7fff001fee38 = 0x1403c08c8;

    // 0x1403c08d0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x8;
    *(uint64_t*)0x7fff001feff8 = 0x1403c08d4;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t597;
    *(uint8_t*)0x7fff001feff6 = t598;
    *(uint8_t*)0x7fff001feff5 = t599;
    *(uint8_t*)0x7fff001feff4 = t600;
    *(uint8_t*)0x7fff001feff3 = t601;
    *(uint8_t*)0x7fff001feff2 = t602;
    *(uint8_t*)0x7fff001feff1 = t603;
    *(uint64_t*)0x7fff001feff0 = v7585;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t604;
    *(uint8_t*)0x7fff001fefee = t605;
    *(uint8_t*)0x7fff001fefed = t606;
    *(uint8_t*)0x7fff001fefec = t607;
    *(uint8_t*)0x7fff001fefeb = t608;
    *(uint8_t*)0x7fff001fefea = t609;
    *(uint8_t*)0x7fff001fefe9 = t610;
    *(uint64_t*)0x7fff001fefe8 = v7593;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t611;
    *(uint8_t*)0x7fff001fefe6 = t612;
    *(uint8_t*)0x7fff001fefe5 = t613;
    *(uint8_t*)0x7fff001fefe4 = t614;
    *(uint8_t*)0x7fff001fefe3 = t615;
    *(uint8_t*)0x7fff001fefe2 = t616;
    *(uint8_t*)0x7fff001fefe1 = t617;
    *(uint64_t*)0x7fff001fefe0 = v7625;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t618;
    *(uint8_t*)0x7fff001fefde = t619;
    *(uint8_t*)0x7fff001fefdd = t620;
    *(uint8_t*)0x7fff001fefdc = t621;
    *(uint8_t*)0x7fff001fefdb = t622;
    *(uint8_t*)0x7fff001fefda = t623;
    *(uint8_t*)0x7fff001fefd9 = t624;
    *(uint64_t*)0x7fff001fefd8 = v7623;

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
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;
```
