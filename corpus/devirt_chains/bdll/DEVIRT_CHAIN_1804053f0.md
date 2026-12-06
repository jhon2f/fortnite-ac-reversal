# Devirtualized pseudocode — chain bdll_1804053f0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804053f0` |
| seed | `0x29c8bdab7b7348c9` |
| insns_emulated | `4000` |
| expected_insns | `1863` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8b0f753d68fbea82` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1802 |
| raw mem_writes | 5792 |
| stmts after lifting | 3646 |
| constant-only writes before fold | 1871 |
| constant-only writes after fold  | 1871 |
| byte-stores coalesced | 176 |
| stmts killed by DCE | 1352 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.66 |

## Final register state (meta.final_regs)

```
   rax = 0x6dca5dd43c849c00
   rcx = 0x0
   rdx = 0x0
   r12 = 0x4828bd4149bc0d00
   r13 = 0xe2f7850
   rsp = 0x7fff001fef98
   rip = 0x8b0f753d68fbea84
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4337)
    t2 = zext<?>(v4342)
    t3 = zext<?>(v4351)
    t4 = zext<?>(v4360)
    t5 = zext<?>(v4368)
    t6 = zext<?>(v4371)
    t7 = concat(extract<63:8>(v4379), (extract<7:0>(v4371) & extract<7:0>(v4360)))
    t8 = concat(extract<63:8>(v4379), ((extract<7:0>(v4371) & extract<7:0>(v4360)) ^ extract<7:0>(v4360)))
    t9 = zext<?>(v4395)
   t10 = (v4400 ^ v4398)
   t11 = (v4402 * v4398)
   t12 = (v4413 >> 0x3c)
   t13 = (v4439 >> 0xa)
   t14 = zext<?>(v4450)
   t15 = (v4443 >> (zext<64>(extract<7:0>(v4415)) & 0x3f))
   t16 = (v4453 ^ v4409)
   t17 = (v4469 ^ v4467)
   t18 = (v4471 * v4467)
   t19 = (v4482 >> 0x3c)
   t20 = (v4491 >> 0xa)
   t21 = zext<?>(v4502)
   t22 = (v4495 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
   t23 = (v4460 * v4398)
   t24 = (v4505 ^ v4478)
   t25 = (v4516 * v4467)
   t26 = (v4523 ^ v4512)
   t27 = (v4536 ^ v4534)
   t28 = (v4538 * v4534)
   t29 = (v4549 >> 0x3c)
   t30 = (v4558 >> 0xa)
   t31 = zext<?>(v4569)
   t32 = (v4562 >> (zext<64>(extract<7:0>(v4551)) & 0x3f))
   t33 = (v4579 ^ v4527)
   t34 = (v4572 ^ v4545)
   t35 = (v4588 * v4534)
   t36 = (v4595 ^ v4512)
   t37 = (v4606 ^ v4599)
   t38 = (v4396 ^ v4615)
   t39 = (v4617 * v4615)
   t40 = (v4628 >> 0x3c)
   t41 = (v4637 >> 0xa)
   t42 = zext<?>(v4648)
   t43 = (v4641 >> (zext<64>(extract<7:0>(v4630)) & 0x3f))
   t44 = (v4608 | v4581)
   t45 = (v4651 ^ v4624)
   t46 = (v4665 * v4615)
   t47 = (v4672 ^ v4512)
   t48 = (v4683 ^ v4676)
   t49 = (v4685 | v4658)
   t50 = concat(extract<63:8>(v4379), ~(((extract<7:0>(v4371) & extract<7:0>(v4360)) ^ extract<7:0>(v4360))))
   t51 = concat(extract<63:8>(v4512), ((v4712 == 0) ? 0x1 : 0x0))
   t52 = concat(extract<63:8>(v4512), (((v4712 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4371) & extract<7:0>(v4360)) ^ extract<7:0>(v4360)))))
   t53 = concat(0x33f3a1, (0x93 ^ (((v4712 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4371) & extract<7:0>(v4360)) ^ extract<7:0>(v4360))))))
   t54 = concat(0x33f3a1, ((0x93 ^ (((v4712 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4371) & extract<7:0>(v4360)) ^ extract<7:0>(v4360))))) ^ 0x1))
   t55 = concat(0x33f3a1, (((0x93 ^ (((v4712 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4371) & extract<7:0>(v4360)) ^ extract<7:0>(v4360))))) ^ 0x1) & extract<7:0>(v4371)))
   t56 = concat(0x33f3a1, ((((0x93 ^ (((v4712 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4371) & extract<7:0>(v4360)) ^ extract<7:0>(v4360))))) ^ 0x1) & extract<7:0>(v4371)) ^ (((v4712 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4371) & extract<7:0>(v4360)) ^ extract<7:0>(v4360))))))
   t57 = zext<?>(v4955)
   t58 = (v4960 * v4958)
   t59 = (v5175 ^ v5171)
   t60 = (v5177 * v5171)
   t61 = (v5188 >> 0x3c)
   t62 = (v5197 >> 0xa)
   t63 = zext<?>(v5208)
   t64 = (v5201 >> (zext<64>(extract<7:0>(v5190)) & 0x3f))
   t65 = (v5211 ^ v5184)
   t66 = (v5241 * v5171)
   t67 = (v5254 ^ v5252)
   t68 = (v5258 * v5252)
   t69 = (v5269 >> 0x3c)
   t70 = (v5278 >> 0xa)
   t71 = zext<?>(v5289)
   t72 = (v5282 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t73 = (v5292 ^ v5265)
   t74 = (v5299 * v5252)
   t75 = (v5314 * v4956)
   t76 = (v5228 + v5316)
   t77 = (v5248 ^ v5306)
   t78 = (v5344 ^ v5337)
   t79 = concat(0x0, ((v5358 == 0) ? 0x1 : 0x0))
   t80 = (v5377 ^ v5373)
   t81 = (v5379 * v5373)
   t82 = (v5390 >> 0x3c)
   t83 = (v5399 >> 0xa)
   t84 = zext<?>(v5410)
   t85 = (v5403 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t86 = (v5413 ^ v5386)
   t87 = (v5420 * v5373)
   t88 = (v5427 ^ v5306)
   t89 = (v5438 ^ v5431)
   t90 = concat(0x0, ((v5452 == 0) ? 0x1 : 0x0))
   t91 = (v5447 | v5353)
   t92 = concat(0x0, ((v5479 == 1) ? 0x1 : 0x0))
   t93 = (v5485 ^ v5483)
   t94 = (v5489 * v5483)
   t95 = (v5500 >> 0x3c)
   t96 = (v5509 >> 0xa)
   t97 = zext<?>(v5520)
   t98 = (v5513 >> (zext<64>(extract<7:0>(v5502)) & 0x3f))
   t99 = (v5523 ^ v5496)
  t100 = (v5530 * v5483)
  t101 = (v5537 ^ v5306)
  t102 = concat(0x0, ((v5570 == 0) ? 0x1 : 0x0))
  t103 = concat(0x0, ((v5570 == 1) ? 0x1 : 0x0))
  t104 = (v5487 ^ v5589)
  t105 = (v5591 * v5589)
  t106 = (v5602 >> 0x3c)
  t107 = (v5611 >> 0xa)
  t108 = zext<?>(v5622)
  t109 = (v5615 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
  t110 = zext<?>(v5638)
  t111 = (v5625 ^ v5598)
  t112 = (v5657 * v5589)
  t113 = (v5664 ^ v5306)
  t114 = (v5908 + v5668)
  t115 = (v5910 + v5900)
  t116 = (v5918 * v5639)
  t117 = (v5900 - v5926)
  t118 = (v5930 + v5962)
  t119 = (v5930 - v5966)
  t120 = (v6012 + v6004)
  t121 = (v6184 + v5930)
  t122 = (v6191 - v5966)
  t123 = (v6215 + v6207)
  t124 = (v6246 + v6254)
  t125 = (v6266 + v6264)
  t126 = (v6276 + v5926)
  t127 = (v6284 + v5966)
  t128 = (v6316 + v6308)
  t129 = (v6318 + v6326)
  t130 = -(v6355)
  t131 = (v6371 - v6355)
  t132 = (v6373 - v6367)
  t133 = (v6355 + v6393)
  t134 = (v6357 - v6393)
  t135 = -(v6393)
  t136 = (v6456 + v6440)
  t137 = zext<?>(v6485)
  t138 = zext<?>(v6488)
  t139 = zext<?>(v6496)
  t140 = zext<?>(v6499)
  t141 = (v6507 >> 0x1a)
  t142 = zext<?>(v6518)
  t143 = zext<?>(v6521)
  t144 = zext<?>(v6537)
  t145 = zext<?>(v6546)
  t146 = (v6538 << 0x1a)
  t147 = (v6500 | v6554)
  t148 = (v6509 >> 0x34)
  t149 = concat(extract<63:16>(v6568), (extract<15:0>(v6568) + zext<?>(v6577)))
  t150 = (v6615 & v6561)
  t151 = zext<?>(v6625)
  t152 = (v6626 << 0x34)
  t153 = (v6617 | v6628)
  t154 = (v6713 - v6642)
  t155 = (v6723 + v6642)
  t156 = concat(extract<63:8>(v6746), (v4954 ^ 0x1))
  t157 = zext<?>(v6756)
  t158 = (v6765 | v6757)
  t159 = (v6781 * v6789)
  t160 = (v6800 - v6796)
  t161 = (v6810 + v6802)
  t162 = (v6826 * v6789)
  t163 = (v6789 * v6849)
  t164 = (v6820 * v6759)
  t165 = (v6870 + v6851)
  t166 = (v6872 * v6759)
  t167 = (v6759 * v6884)
  t168 = (v6898 * v6886)
  t169 = (v6904 - v6884)
  t170 = (v6922 - v6934)
  t171 = (v6851 - v6880)
  t172 = (v6952 + v6960)
  t173 = (v6952 - v6964)
  t174 = (v6976 + v6968)
  t175 = (v6772 | v6997)
  t176 = (v7011 * v7004)
  t177 = (v7017 + v7013)
  t178 = (v7019 * v3468)
  t179 = (v7044 * v6886)
  t180 = (v6914 - v6934)
  t181 = (v7046 + v3481)
  t182 = (v6900 - v6934)
  t183 = (v7066 + v6934)
  t184 = (v7120 + v7130)
  t185 = (v7153 - v7155)
  t186 = (v7165 + v7155)
  t187 = (v7188 | v5454)
  t188 = (v7197 | v7190)
  t189 = (v7199 | v6997)
  t190 = (v7215 * v7213)
  t191 = (v7221 + v7217)
  t192 = (v7254 + v7246)
  t193 = (v7268 + v7276)
  t194 = (v6796 + v7299)
  t195 = (v7301 + v6855)
  t196 = (v7317 - v7309)
  t197 = (v7327 + v7309)
  t198 = (v7329 + v7337)
  t199 = (v7444 + v3429)
  t200 = (v6880 + v7446)
  t201 = (v7454 + v6964)
  t202 = (v7478 + v7288)
  t203 = (v7486 + v6332)
  t204 = (v7502 + v7494)
  t205 = (v8981 ^ v8979)
  t206 = (v8983 * v8979)
  t207 = (v8994 >> 0x3c)
  t208 = (v9003 >> 0x20)
  t209 = zext<?>(v9014)
  t210 = (v9007 >> (zext<64>(extract<7:0>(v8996)) & 0x3f))
  t211 = (v9017 ^ v8990)
  t212 = (v9033 ^ v9031)
  t213 = (v9035 * v9031)
  t214 = (v9046 >> 0x3c)
  t215 = (v9055 >> 0x20)
  t216 = zext<?>(v9066)
  t217 = (v9059 >> (zext<64>(extract<7:0>(v9048)) & 0x3f))
  t218 = (v9024 * v8979)
  t219 = (v9082 ^ v9080)
  t220 = (v9084 * v9080)
  t221 = (v9095 >> 0x3c)
  t222 = (v9104 >> 0x20)
  t223 = zext<?>(v9115)
  t224 = (v9108 >> (zext<64>(extract<7:0>(v9097)) & 0x3f))
  t225 = (v9069 ^ v9042)
  t226 = (v9125 * v9031)
  t227 = (v9118 ^ v9091)
  t228 = (v9136 * v9080)
  t229 = (v9076 ^ v9132)
  t230 = (v9187 - v9180)
  t231 = (v9197 + v9180)
  t232 = -(v9180)
  t233 = (v9143 ^ v9132)
  t234 = (v9246 ^ v9239)
  t235 = concat(0x0, ((v9260 == 1) ? 0x1 : 0x0))
  t236 = (v9277 ^ v9275)
  t237 = (v9279 * v9275)
  t238 = (v9290 >> 0x3c)
  t239 = (v9299 >> 0x20)
  t240 = zext<?>(v9310)
  t241 = (v9303 >> (zext<64>(extract<7:0>(v9292)) & 0x3f))
  t242 = (v9313 ^ v9286)
  t243 = (v9320 * v9275)
  t244 = (v9327 ^ v9132)
  t245 = (v9338 ^ v9331)
  t246 = (v9255 | v9340)
  t247 = concat(extract<63:8>(v9331), ((v9363 == 0) ? 0x1 : 0x0))
  t248 = (v8136 ^ v9367)
  t249 = (v9369 * v9367)
  t250 = (v9380 >> 0x3c)
  t251 = (v9389 >> 0x20)
  t252 = zext<?>(v9400)
  t253 = (v9393 >> (zext<64>(extract<7:0>(v9382)) & 0x3f))
  t254 = (v9403 ^ v9376)
  t255 = (v9410 * v9367)
  t256 = (v9417 ^ v9132)
  t257 = (v9428 ^ v9421)
  t258 = concat(extract<63:8>(v9239), ((v9435 == 0) ? 0x1 : 0x0))
  t259 = zext<?>(v9741)
  t260 = concat(extract<63:8>(v9742), (((v9435 == 0) ? 0x1 : 0x0) | ((v9363 == 0) ? 0x1 : 0x0)))
  t261 = zext<?>(v9763)
  t262 = (v9189 * v9764)
  t263 = (v9781 - v9777)
  t264 = (v9793 + v9783)
  t265 = (v9832 + v9824)
  t266 = (v9908 + v9916)
  t267 = concat(v1023, v1021, v1019, v1017, v1015, v1013, v1011, v1009)
  t268 = (v9824 + v10113)
  t269 = (v10155 + v10147)
  t270 = (v9777 + v9199)
  t271 = (v10197 + v10189)
  t272 = zext<?>(v10245)
  t273 = (v10250 | v10248)
  t274 = -(v10252)
  t275 = (v10259 + v10246)
  t276 = (v10267 + 0x1ff)
  t277 = (v10246 + v10248)
  t278 = concat(0x0, ((v10300 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v10316)
  t280 = (v10317 << 0x28)
  t281 = (v10275 & v10332)
  t282 = (v10334 | v10325)
  t283 = (v10355 | v9340)
  t284 = concat(0x0, ((v10362 == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v10368)
  t286 = (v10376 - v10341)
  t287 = (v10386 * v10369)
  t288 = -(v10341)
  t289 = (v10341 + v10388)
  t290 = (v10489 - v10388)
  t291 = (v10513 - v10388)
  t292 = (v10683 ^ v8123)
  t293 = (v10703 - v10685)
  t294 = zext<?>(v10721)
  t295 = (v10705 * v10729)
  t296 = (v10747 + v10685)
  t297 = (v10804 * v10806)
  t298 = (v10808 - v10797)
  t299 = (v10820 * v10812)
  t300 = (v10797 + v10833)
  t301 = (v10759 - v10837)
  t302 = (v10854 + v10847)
  t303 = (v10806 - v10837)
  t304 = (v10812 - v10920)
  t305 = concat(0x0, (((v9435 == 0) ? 0x1 : 0x0) | ((v9363 == 0) ? 0x1 : 0x0)))
  t306 = zext<?>(v10948)
  t307 = (v10984 >> 0x9)
  t308 = (v11004 * v11006)
  t309 = (v11008 - v10986)
  t310 = (v11012 * v10369)
  t311 = (v11022 - v10986)
  t312 = (v11041 - v11029)
  t313 = (v11029 + v10986)
  t314 = (v11074 * v11006)
  t315 = (v11076 - v11051)
  t316 = (v11102 - v8046)
  t317 = (v11112 + v11104)
  t318 = (v11126 * v9764)
  t319 = (v11132 + v11128)
  t320 = (v11236 - v11238)
  t321 = (v11240 * v10729)
  t322 = (v11248 + v11238)
  t323 = zext<?>(v11295)
  t324 = zext<?>(v11303)
  t325 = (v11318 * v11311)
  t326 = (v11324 + v11320)
  t327 = (v11326 * v7549)
  t328 = (v11349 - v11051)
  t329 = (v11410 - v11412)
  t330 = (v11422 * v11414)
  t331 = (v11033 - v11424)
  t332 = (v11412 + v11424)
  t333 = (v11414 - v11424)
  t334 = -(v11518)
  t335 = (v11538 * v11532)
  t336 = (v11552 * v11568)
  t337 = -(v11570)
  t338 = (v11560 - v11570)
  t339 = (v11683 + v11675)
  t340 = (v11699 + v11707)
  t341 = (v11104 + v11518)
  t342 = (v11755 + v11747)
  t343 = (v11789 + v11781)
  t344 = (v11869 + v8046)
  t345 = (v11901 + v11899)
  t346 = (v11934 * v11568)
  t347 = (v11948 + v11940)
  t348 = (v11984 + v11976)
  t349 = (v11936 + v11857)
  t350 = (v12038 + v12030)
  t351 = (v12040 + v10224)
  t352 = (v12260 * v12258)
  t353 = (v12266 >> 0x20)
  t354 = (v12275 >> 0x3c)
  t355 = zext<?>(v12286)
  t356 = (v12284 >> (zext<64>(extract<7:0>(v12277)) & 0x3f))
  t357 = (v12289 ^ v12262)
  t358 = (v12296 * v12258)
  t359 = (v12303 ^ v12256)
  t360 = (v12254 << 0x9)
  t361 = (v12314 | v12090)
  t362 = zext<?>(v12329)
  t363 = (v12268 >> (zext<64>(extract<7:0>(v12277)) & 0x3f))
  t364 = (v12262 ^ v12332)
  t365 = (v12339 * v12258)
  t366 = (v12346 ^ v12256)
  t367 = (v12357 * v12307)
  t368 = -(v12359)
  t369 = (v12375 * v12307)
  t370 = -(v12377)
  t371 = (v12393 * v12307)
  t372 = -(v12395)
  t373 = (v12411 * v12307)
  t374 = -(v12413)
  t375 = (v12429 * v12350)
  t376 = (v12435 ^ v12256)
  t377 = (v12437 ^ v12431)
  t378 = (v12451 * v12307)
  t379 = (v12457 - v12453)
  t380 = extract<63:56>(v2059)
  t381 = extract<55:48>(v2059)
  t382 = extract<47:40>(v2059)
  t383 = extract<39:32>(v2059)
  t384 = extract<31:24>(v2059)
  t385 = extract<23:16>(v2059)
  t386 = extract<15:8>(v2059)
  t387 = extract<63:56>(v2050)
  t388 = extract<55:48>(v2050)
  t389 = extract<47:40>(v2050)
  t390 = extract<39:32>(v2050)
  t391 = extract<31:24>(v2050)
  t392 = extract<23:16>(v2050)
  t393 = extract<15:8>(v2050)
  t394 = extract<63:56>(v2056)
  t395 = extract<55:48>(v2056)
  t396 = extract<47:40>(v2056)
  t397 = extract<39:32>(v2056)
  t398 = extract<31:24>(v2056)
  t399 = extract<23:16>(v2056)
  t400 = extract<15:8>(v2056)
  t401 = extract<63:56>(v2048)
  t402 = extract<55:48>(v2048)
  t403 = extract<47:40>(v2048)
  t404 = extract<39:32>(v2048)
  t405 = extract<31:24>(v2048)
  t406 = extract<23:16>(v2048)
  t407 = extract<15:8>(v2048)
  t408 = extract<63:56>(v2049)
  t409 = extract<55:48>(v2049)
  t410 = extract<47:40>(v2049)
  t411 = extract<39:32>(v2049)
  t412 = extract<31:24>(v2049)
  t413 = extract<23:16>(v2049)
  t414 = extract<15:8>(v2049)
  t415 = extract<63:56>(v2055)
  t416 = extract<55:48>(v2055)
  t417 = extract<47:40>(v2055)
  t418 = extract<39:32>(v2055)
  t419 = extract<31:24>(v2055)
  t420 = extract<23:16>(v2055)
  t421 = extract<15:8>(v2055)
  t422 = extract<63:56>(v2054)
  t423 = extract<55:48>(v2054)
  t424 = extract<47:40>(v2054)
  t425 = extract<39:32>(v2054)
  t426 = extract<31:24>(v2054)
  t427 = extract<23:16>(v2054)
  t428 = extract<15:8>(v2054)
  t429 = extract<63:56>(v2051)
  t430 = extract<55:48>(v2051)
  t431 = extract<47:40>(v2051)
  t432 = extract<39:32>(v2051)
  t433 = extract<31:24>(v2051)
  t434 = extract<23:16>(v2051)
  t435 = extract<15:8>(v2051)
  t436 = extract<63:56>(v2247)
  t437 = extract<55:48>(v2247)
  t438 = extract<47:40>(v2247)
  t439 = extract<39:32>(v2247)
  t440 = extract<31:24>(v2247)
  t441 = extract<23:16>(v2247)
  t442 = extract<15:8>(v2247)
  t443 = extract<63:56>(v2058)
  t444 = extract<55:48>(v2058)
  t445 = extract<47:40>(v2058)
  t446 = extract<39:32>(v2058)
  t447 = extract<31:24>(v2058)
  t448 = extract<23:16>(v2058)
  t449 = extract<15:8>(v2058)
  t450 = extract<63:56>(v2053)
  t451 = extract<55:48>(v2053)
  t452 = extract<47:40>(v2053)
  t453 = extract<39:32>(v2053)
  t454 = extract<31:24>(v2053)
  t455 = extract<23:16>(v2053)
  t456 = extract<15:8>(v2053)
  t457 = extract<63:56>(v2057)
  t458 = extract<55:48>(v2057)
  t459 = extract<47:40>(v2057)
  t460 = extract<39:32>(v2057)
  t461 = extract<31:24>(v2057)
  t462 = extract<23:16>(v2057)
  t463 = extract<15:8>(v2057)
  t464 = extract<63:56>(v3416)
  t465 = extract<55:48>(v3416)
  t466 = extract<47:40>(v3416)
  t467 = extract<39:32>(v3416)
  t468 = extract<31:24>(v3416)
  t469 = extract<23:16>(v3416)
  t470 = extract<15:8>(v3416)
  t471 = extract<63:56>(v3442)
  t472 = extract<55:48>(v3442)
  t473 = extract<47:40>(v3442)
  t474 = extract<39:32>(v3442)
  t475 = extract<31:24>(v3442)
  t476 = extract<23:16>(v3442)
  t477 = extract<15:8>(v3442)
  t478 = extract<63:56>(v3455)
  t479 = extract<55:48>(v3455)
  t480 = extract<47:40>(v3455)
  t481 = extract<39:32>(v3455)
  t482 = extract<31:24>(v3455)
  t483 = extract<23:16>(v3455)
  t484 = extract<15:8>(v3455)
  t485 = extract<63:56>(v3468)
  t486 = extract<55:48>(v3468)
  t487 = extract<47:40>(v3468)
  t488 = extract<39:32>(v3468)
  t489 = extract<31:24>(v3468)
  t490 = extract<23:16>(v3468)
  t491 = extract<15:8>(v3468)
  t492 = extract<63:56>(v3481)
  t493 = extract<55:48>(v3481)
  t494 = extract<47:40>(v3481)
  t495 = extract<39:32>(v3481)
  t496 = extract<31:24>(v3481)
  t497 = extract<23:16>(v3481)
  t498 = extract<15:8>(v3481)
  t499 = extract<63:56>(v3494)
  t500 = extract<55:48>(v3494)
  t501 = extract<47:40>(v3494)
  t502 = extract<39:32>(v3494)
  t503 = extract<31:24>(v3494)
  t504 = extract<23:16>(v3494)
  t505 = extract<15:8>(v3494)
  t506 = extract<63:56>(v3507)
  t507 = extract<55:48>(v3507)
  t508 = extract<47:40>(v3507)
  t509 = extract<39:32>(v3507)
  t510 = extract<31:24>(v3507)
  t511 = extract<23:16>(v3507)
  t512 = extract<15:8>(v3507)
  t513 = (0x10a407f5 * extract<31:0>(v4335))
  t514 = (0xa4f77cd9 + v4337)
  t515 = (v4342 + 0xabd49b40)
  t516 = (v4351 >> 0x1f)
  t517 = extract<31:0>(v4335)
  t518 = (v4368 >> 0x1f)
  t519 = extract<31:0>(v4415)
  t520 = extract<31:0>(v4484)
  t521 = extract<31:0>(v4551)
  t522 = extract<31:0>(v4630)
  t523 = ((((0x93 ^ (((v4712 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4371) & extract<7:0>(v4360)) ^ extract<7:0>(v4360))))) ^ 0x1) & extract<7:0>(v4371)) ^ (((v4712 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4371) & extract<7:0>(v4360)) ^ extract<7:0>(v4360)))))
  t524 = zext<?>(v4954)
  t525 = extract<63:56>(v4956)
  t526 = extract<55:48>(v4956)
  t527 = extract<47:40>(v4956)
  t528 = extract<39:32>(v4956)
  t529 = extract<31:24>(v4955)
  t530 = extract<23:16>(v4955)
  t531 = extract<15:8>(v4955)
  t532 = extract<63:56>(v4973)
  t533 = extract<55:48>(v4973)
  t534 = extract<47:40>(v4973)
  t535 = extract<39:32>(v4973)
  t536 = extract<31:24>(v4973)
  t537 = extract<23:16>(v4973)
  t538 = extract<15:8>(v4973)
  t539 = extract<31:0>(v5190)
  t540 = extract<31:0>(v5271)
  t541 = extract<31:0>(v5392)
  t542 = extract<31:0>(v5502)
  t543 = (v5541 - v5548)
  t544 = extract<31:0>(v5604)
  t545 = (extract<31:0>(v5587) & extract<31:0>(v5481))
  t546 = extract<63:56>(v5639)
  t547 = extract<55:48>(v5639)
  t548 = extract<47:40>(v5639)
  t549 = extract<39:32>(v5639)
  t550 = extract<31:24>(v5638)
  t551 = extract<23:16>(v5638)
  t552 = extract<15:8>(v5638)
  t553 = extract<63:56>(v5668)
  t554 = extract<55:48>(v5668)
  t555 = extract<47:40>(v5668)
  t556 = extract<39:32>(v5668)
  t557 = extract<31:24>(v5668)
  t558 = extract<23:16>(v5668)
  t559 = extract<15:8>(v5668)
  t560 = extract<63:56>(v5930)
  t561 = extract<55:48>(v5930)
  t562 = extract<47:40>(v5930)
  t563 = extract<39:32>(v5930)
  t564 = extract<31:24>(v5930)
  t565 = extract<23:16>(v5930)
  t566 = extract<15:8>(v5930)
  t567 = extract<63:56>(v6332)
  t568 = extract<55:48>(v6332)
  t569 = extract<47:40>(v6332)
  t570 = extract<39:32>(v6332)
  t571 = extract<31:24>(v6332)
  t572 = extract<23:16>(v6332)
  t573 = extract<15:8>(v6332)
  t574 = extract<31:0>(v6483)
  t575 = (v6485 & 0x3ffffff)
  t576 = extract<31:0>((0x21f8 + v6483))
  t577 = (v6496 & 0x3ffffff)
  t578 = extract<31:0>(v6511)
  t579 = (v6518 & 0x3ffffff)
  t580 = (v6499 - v6488)
  t581 = (extract<31:0>(v6511) + zext<?>(v6531))
  t582 = (0x3ffffff & v6537)
  t583 = (v6546 - v6521)
  t584 = extract<63:56>(v6340)
  t585 = extract<55:48>(v6340)
  t586 = extract<47:40>(v6340)
  t587 = extract<39:32>(v6340)
  t588 = extract<31:24>(v6340)
  t589 = extract<23:16>(v6340)
  t590 = extract<15:8>(v6340)
  t591 = extract<63:56>(v6473)
  t592 = extract<55:48>(v6473)
  t593 = extract<47:40>(v6473)
  t594 = extract<39:32>(v6473)
  t595 = extract<31:24>(v6473)
  t596 = extract<23:16>(v6473)
  t597 = extract<15:8>(v6473)
  t598 = (extract<15:0>(v6568) + zext<?>(v6577))
  t599 = zext<?>(v6624)
  t600 = extract<63:56>(v6635)
  t601 = extract<55:48>(v6635)
  t602 = extract<47:40>(v6635)
  t603 = extract<39:32>(v6635)
  t604 = extract<31:24>(v6635)
  t605 = extract<23:16>(v6635)
  t606 = extract<15:8>(v6635)
  t607 = extract<63:56>(v6727)
  t608 = extract<55:48>(v6727)
  t609 = extract<47:40>(v6727)
  t610 = extract<39:32>(v6727)
  t611 = extract<31:24>(v6727)
  t612 = extract<23:16>(v6727)
  t613 = extract<15:8>(v6727)
  t614 = (v4954 ^ 0x1)
  t615 = zext<?>(v6755)
  t616 = extract<63:56>(v6834)
  t617 = extract<55:48>(v6834)
  t618 = extract<47:40>(v6834)
  t619 = extract<39:32>(v6834)
  t620 = extract<31:24>(v6834)
  t621 = extract<23:16>(v6834)
  t622 = extract<15:8>(v6834)
  t623 = extract<63:56>(v6855)
  t624 = extract<55:48>(v6855)
  t625 = extract<47:40>(v6855)
  t626 = extract<39:32>(v6855)
  t627 = extract<31:24>(v6855)
  t628 = extract<23:16>(v6855)
  t629 = extract<15:8>(v6855)
  t630 = extract<63:56>(v7027)
  t631 = extract<55:48>(v7027)
  t632 = extract<47:40>(v7027)
  t633 = extract<39:32>(v7027)
  t634 = extract<31:24>(v7027)
  t635 = extract<23:16>(v7027)
  t636 = extract<15:8>(v7027)
  t637 = extract<63:56>(v7134)
  t638 = extract<55:48>(v7134)
  t639 = extract<47:40>(v7134)
  t640 = extract<39:32>(v7134)
  t641 = extract<31:24>(v7134)
  t642 = extract<23:16>(v7134)
  t643 = extract<15:8>(v7134)
  t644 = extract<63:56>(v7169)
  t645 = extract<55:48>(v7169)
  t646 = extract<47:40>(v7169)
  t647 = extract<39:32>(v7169)
  t648 = extract<31:24>(v7169)
  t649 = extract<23:16>(v7169)
  t650 = extract<15:8>(v7169)
  t651 = extract<63:56>(v7341)
  t652 = extract<55:48>(v7341)
  t653 = extract<47:40>(v7341)
  t654 = extract<39:32>(v7341)
  t655 = extract<31:24>(v7341)
  t656 = extract<23:16>(v7341)
  t657 = extract<15:8>(v7341)
  t658 = extract<63:56>(v7522)
  t659 = extract<55:48>(v7522)
  t660 = extract<47:40>(v7522)
  t661 = extract<39:32>(v7522)
  t662 = extract<31:24>(v7522)
  t663 = extract<23:16>(v7522)
  t664 = extract<15:8>(v7522)
  t665 = extract<63:56>(v8046)
  t666 = extract<55:48>(v8046)
  t667 = extract<47:40>(v8046)
  t668 = extract<39:32>(v8046)
  t669 = extract<31:24>(v8046)
  t670 = extract<23:16>(v8046)
  t671 = extract<15:8>(v8046)
  t672 = extract<63:56>(v8071)
  t673 = extract<55:48>(v8071)
  t674 = extract<47:40>(v8071)
  t675 = extract<39:32>(v8071)
  t676 = extract<31:24>(v8071)
  t677 = extract<23:16>(v8071)
  t678 = extract<15:8>(v8071)
  t679 = extract<63:56>(v8097)
  t680 = extract<55:48>(v8097)
  t681 = extract<47:40>(v8097)
  t682 = extract<39:32>(v8097)
  t683 = extract<31:24>(v8097)
  t684 = extract<23:16>(v8097)
  t685 = extract<15:8>(v8097)
  t686 = extract<63:56>(v8110)
  t687 = extract<55:48>(v8110)
  t688 = extract<47:40>(v8110)
  t689 = extract<39:32>(v8110)
  t690 = extract<31:24>(v8110)
  t691 = extract<23:16>(v8110)
  t692 = extract<15:8>(v8110)
  t693 = extract<63:56>(v8123)
  t694 = extract<55:48>(v8123)
  t695 = extract<47:40>(v8123)
  t696 = extract<39:32>(v8123)
  t697 = extract<31:24>(v8123)
  t698 = extract<23:16>(v8123)
  t699 = extract<15:8>(v8123)
  t700 = extract<63:56>(v8138)
  t701 = extract<55:48>(v8138)
  t702 = extract<47:40>(v8138)
  t703 = extract<39:32>(v8138)
  t704 = extract<31:24>(v8138)
  t705 = extract<23:16>(v8138)
  t706 = extract<15:8>(v8138)
  t707 = extract<63:56>(v8164)
  t708 = extract<55:48>(v8164)
  t709 = extract<47:40>(v8164)
  t710 = extract<39:32>(v8164)
  t711 = extract<31:24>(v8164)
  t712 = extract<23:16>(v8164)
  t713 = extract<15:8>(v8164)
  t714 = extract<31:0>(v8996)
  t715 = extract<31:0>(v9048)
  t716 = extract<31:0>(v9097)
  t717 = extract<63:56>(v9199)
  t718 = extract<55:48>(v9199)
  t719 = extract<47:40>(v9199)
  t720 = extract<39:32>(v9199)
  t721 = extract<31:24>(v9199)
  t722 = extract<23:16>(v9199)
  t723 = extract<15:8>(v9199)
  t724 = extract<63:56>(v9218)
  t725 = extract<55:48>(v9218)
  t726 = extract<47:40>(v9218)
  t727 = extract<39:32>(v9218)
  t728 = extract<31:24>(v9218)
  t729 = extract<23:16>(v9218)
  t730 = extract<15:8>(v9218)
  t731 = extract<31:0>(v9292)
  t732 = extract<63:56>(v9340)
  t733 = extract<55:48>(v9340)
  t734 = extract<47:40>(v9340)
  t735 = extract<39:32>(v9340)
  t736 = extract<31:24>(v9340)
  t737 = extract<23:16>(v9340)
  t738 = extract<15:8>(v9340)
  t739 = extract<31:0>(v9382)
  t740 = extract<63:56>(v9430)
  t741 = extract<55:48>(v9430)
  t742 = extract<47:40>(v9430)
  t743 = extract<39:32>(v9430)
  t744 = extract<31:24>(v9430)
  t745 = extract<23:16>(v9430)
  t746 = extract<15:8>(v9430)
  t747 = extract<31:0>(v9448)
  t748 = (((v9435 == 0) ? 0x1 : 0x0) | ((v9363 == 0) ? 0x1 : 0x0))
  t749 = zext<?>(v9762)
  t750 = extract<63:56>(v9764)
  t751 = extract<55:48>(v9764)
  t752 = extract<47:40>(v9764)
  t753 = extract<39:32>(v9764)
  t754 = extract<31:24>(v9763)
  t755 = extract<23:16>(v9763)
  t756 = extract<15:8>(v9763)
  t757 = extract<63:56>(v10224)
  t758 = extract<55:48>(v10224)
  t759 = extract<47:40>(v10224)
  t760 = extract<39:32>(v10224)
  t761 = extract<31:24>(v10224)
  t762 = extract<23:16>(v10224)
  t763 = extract<15:8>(v10224)
  t764 = extract<31:0>(v10041)
  t765 = (v10283 - v10248)
  t766 = (v10283 - v10275)
  t767 = (extract<31:0>(v10306) - zext<?>(v10310))
  t768 = (extract<31:0>(v10366) & extract<31:0>(v10364))
  t769 = extract<63:56>(v10232)
  t770 = extract<55:48>(v10232)
  t771 = extract<47:40>(v10232)
  t772 = extract<39:32>(v10232)
  t773 = extract<31:24>(v10232)
  t774 = extract<23:16>(v10232)
  t775 = extract<15:8>(v10232)
  t776 = extract<63:56>(v10600)
  t777 = extract<55:48>(v10600)
  t778 = extract<47:40>(v10600)
  t779 = extract<39:32>(v10600)
  t780 = extract<31:24>(v10600)
  t781 = extract<23:16>(v10600)
  t782 = extract<15:8>(v10600)
  t783 = extract<63:56>(v10685)
  t784 = extract<55:48>(v10685)
  t785 = extract<47:40>(v10685)
  t786 = extract<39:32>(v10685)
  t787 = extract<31:24>(v10685)
  t788 = extract<23:16>(v10685)
  t789 = extract<15:8>(v10685)
  t790 = (0xff & v10368)
  t791 = extract<63:56>(v10729)
  t792 = extract<55:48>(v10729)
  t793 = extract<47:40>(v10729)
  t794 = extract<39:32>(v10729)
  t795 = extract<31:24>(v10721)
  t796 = extract<23:16>(v10721)
  t797 = extract<15:8>(v10721)
  t798 = extract<63:56>(v10751)
  t799 = extract<55:48>(v10751)
  t800 = extract<47:40>(v10751)
  t801 = extract<39:32>(v10751)
  t802 = extract<31:24>(v10751)
  t803 = extract<23:16>(v10751)
  t804 = extract<15:8>(v10751)
  t805 = extract<63:56>(v10369)
  t806 = extract<55:48>(v10369)
  t807 = extract<47:40>(v10369)
  t808 = extract<39:32>(v10369)
  t809 = extract<31:24>(v10368)
  t810 = extract<23:16>(v10368)
  t811 = extract<15:8>(v10368)
  t812 = extract<63:56>(v10882)
  t813 = extract<55:48>(v10882)
  t814 = extract<47:40>(v10882)
  t815 = extract<39:32>(v10882)
  t816 = extract<31:24>(v10882)
  t817 = extract<23:16>(v10882)
  t818 = extract<15:8>(v10882)
  t819 = extract<63:56>(v10901)
  t820 = extract<55:48>(v10901)
  t821 = extract<47:40>(v10901)
  t822 = extract<39:32>(v10901)
  t823 = extract<31:24>(v10901)
  t824 = extract<23:16>(v10901)
  t825 = extract<15:8>(v10901)
  t826 = zext<?>(v10947)
  t827 = extract<31:24>(v10948)
  t828 = extract<23:16>(v10948)
  t829 = extract<15:8>(v10948)
  t830 = extract<63:56>(v10986)
  t831 = extract<55:48>(v10986)
  t832 = extract<47:40>(v10986)
  t833 = extract<39:32>(v10986)
  t834 = extract<31:24>(v10986)
  t835 = extract<23:16>(v10986)
  t836 = extract<15:8>(v10986)
  t837 = extract<63:56>(v11215)
  t838 = extract<55:48>(v11215)
  t839 = extract<47:40>(v11215)
  t840 = extract<39:32>(v11215)
  t841 = extract<31:24>(v11215)
  t842 = extract<23:16>(v11215)
  t843 = extract<15:8>(v11215)
  t844 = extract<63:56>(v11252)
  t845 = extract<55:48>(v11252)
  t846 = extract<47:40>(v11252)
  t847 = extract<39:32>(v11252)
  t848 = extract<31:24>(v11252)
  t849 = extract<23:16>(v11252)
  t850 = extract<15:8>(v11252)
  t851 = (0x6b & v10948)
  t852 = (v11295 & 0x1)
  t853 = extract<63:56>(v11334)
  t854 = extract<55:48>(v11334)
  t855 = extract<47:40>(v11334)
  t856 = extract<39:32>(v11334)
  t857 = extract<31:24>(v11334)
  t858 = extract<23:16>(v11334)
  t859 = extract<15:8>(v11334)
  t860 = extract<63:56>(v11391)
  t861 = extract<55:48>(v11391)
  t862 = extract<47:40>(v11391)
  t863 = extract<39:32>(v11391)
  t864 = extract<31:24>(v11391)
  t865 = extract<23:16>(v11391)
  t866 = extract<15:8>(v11391)
  t867 = extract<63:56>(v11476)
  t868 = extract<55:48>(v11476)
  t869 = extract<47:40>(v11476)
  t870 = extract<39:32>(v11476)
  t871 = extract<31:24>(v11476)
  t872 = extract<23:16>(v11476)
  t873 = extract<15:8>(v11476)
  t874 = extract<63:56>(v11654)
  t875 = extract<55:48>(v11654)
  t876 = extract<47:40>(v11654)
  t877 = extract<39:32>(v11654)
  t878 = extract<31:24>(v11654)
  t879 = extract<23:16>(v11654)
  t880 = extract<15:8>(v11654)
  t881 = extract<63:56>(v11803)
  t882 = extract<55:48>(v11803)
  t883 = extract<47:40>(v11803)
  t884 = extract<39:32>(v11803)
  t885 = extract<31:24>(v11803)
  t886 = extract<23:16>(v11803)
  t887 = extract<15:8>(v11803)
  t888 = extract<63:56>(v11915)
  t889 = extract<55:48>(v11915)
  t890 = extract<47:40>(v11915)
  t891 = extract<39:32>(v11915)
  t892 = extract<31:24>(v11915)
  t893 = extract<23:16>(v11915)
  t894 = extract<15:8>(v11915)
  t895 = extract<63:56>(v12106)
  t896 = extract<55:48>(v12106)
  t897 = extract<47:40>(v12106)
  t898 = extract<39:32>(v12106)
  t899 = extract<31:24>(v12106)
  t900 = extract<23:16>(v12106)
  t901 = extract<15:8>(v12106)
  t902 = extract<63:56>(v12110)
  t903 = extract<55:48>(v12110)
  t904 = extract<47:40>(v12110)
  t905 = extract<39:32>(v12110)
  t906 = extract<31:24>(v12110)
  t907 = extract<23:16>(v12110)
  t908 = extract<15:8>(v12110)
  t909 = extract<63:56>(v12130)
  t910 = extract<55:48>(v12130)
  t911 = extract<47:40>(v12130)
  t912 = extract<39:32>(v12130)
  t913 = extract<31:24>(v12130)
  t914 = extract<23:16>(v12130)
  t915 = extract<15:8>(v12130)
  t916 = extract<63:56>(v12120)
  t917 = extract<55:48>(v12120)
  t918 = extract<47:40>(v12120)
  t919 = extract<39:32>(v12120)
  t920 = extract<31:24>(v12120)
  t921 = extract<23:16>(v12120)
  t922 = extract<15:8>(v12120)
  t923 = extract<63:56>(v12126)
  t924 = extract<55:48>(v12126)
  t925 = extract<47:40>(v12126)
  t926 = extract<39:32>(v12126)
  t927 = extract<31:24>(v12126)
  t928 = extract<23:16>(v12126)
  t929 = extract<15:8>(v12126)
  t930 = extract<63:56>(v12084)
  t931 = extract<55:48>(v12084)
  t932 = extract<47:40>(v12084)
  t933 = extract<39:32>(v12084)
  t934 = extract<31:24>(v12084)
  t935 = extract<23:16>(v12084)
  t936 = extract<15:8>(v12084)
  t937 = extract<63:56>(v12118)
  t938 = extract<55:48>(v12118)
  t939 = extract<47:40>(v12118)
  t940 = extract<39:32>(v12118)
  t941 = extract<31:24>(v12118)
  t942 = extract<23:16>(v12118)
  t943 = extract<15:8>(v12118)
  t944 = extract<31:0>(v12277)
  t945 = extract<7:0>(v12453)
  t946 = (0x2 * extract<7:0>(v12453))
  t947 = (0x3 * extract<7:0>(v12453))
  t948 = (0x4 * extract<7:0>(v12453))
  t949 = (0x5 * extract<7:0>(v12453))
  t950 = (0x6 * extract<7:0>(v12453))
  t951 = (0x7 * extract<7:0>(v12453))
  t952 = (0x8 * extract<7:0>(v12453))
  t953 = (0x9 * extract<7:0>(v12453))
  t954 = (0xa * extract<7:0>(v12453))
  t955 = (0xb * extract<7:0>(v12453))
  t956 = (0xc * extract<7:0>(v12453))
  t957 = (0xd * extract<7:0>(v12453))
  t958 = (0xe * extract<7:0>(v12453))
  t959 = (0xf * extract<7:0>(v12453))
  t960 = (0x10 * extract<7:0>(v12453))
  t961 = (0x11 * extract<7:0>(v12453))
  t962 = (0x12 * extract<7:0>(v12453))
  t963 = (0x13 * extract<7:0>(v12453))
  t964 = (0x14 * extract<7:0>(v12453))
  t965 = (0x15 * extract<7:0>(v12453))
  t966 = (0x16 * extract<7:0>(v12453))
  t967 = (0x17 * extract<7:0>(v12453))
  t968 = (0x18 * extract<7:0>(v12453))
  t969 = (0x19 * extract<7:0>(v12453))
  t970 = (0x1a * extract<7:0>(v12453))
  t971 = (0x1b * extract<7:0>(v12453))
  t972 = (0x1c * extract<7:0>(v12453))
  t973 = (0x1d * extract<7:0>(v12453))
  t974 = (0x1e * extract<7:0>(v12453))
  t975 = (0x1f * extract<7:0>(v12453))
  t976 = (0x20 * extract<7:0>(v12453))
  t977 = (0x21 * extract<7:0>(v12453))
  t978 = (0x22 * extract<7:0>(v12453))
  t979 = (0x23 * extract<7:0>(v12453))
  t980 = (0x24 * extract<7:0>(v12453))
  t981 = (0x25 * extract<7:0>(v12453))
  t982 = (0x26 * extract<7:0>(v12453))
  t983 = (0x27 * extract<7:0>(v12453))
  t984 = (0x28 * extract<7:0>(v12453))
  t985 = (0x29 * extract<7:0>(v12453))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812ddf5e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809c8bea: mov rbp, rsp
    rbp = v2770;

    // 0x1809c8bf4: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1809c8bfc: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1809c8c0b: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1809c8c58: mov r14, rdx
    r14 = v2871;

    // 0x1809c8cb8: mov r13, rsi
    r13 = v2984;

    // 0x1809c8cbb: xor r13, r12
    r13 = v2997;

    // 0x1809c8cc2: mov rdx, r13
    rdx = v3008;

    // 0x1809c8cd4: mov r11, r13
    r11 = v3008;

    // 0x1809c8d00: mov r12, rsi
    r12 = v2984;

    // 0x1809c8d03: xor r12, r14
    r12 = v3079;

    // 0x1809c8d0a: mov rdx, r12
    rdx = v3090;

    // 0x1809c8d11: mov r13, r12
    r13 = v3090;

    // 0x1809c8d40: mov rdx, rsi
    rdx = v2984;

    // 0x1809c8d47: xor rdx, rdi
    rdx = v3150;

    // 0x1809c8d4e: mov r14, rdx
    r14 = v3172;

    // 0x1809c8d55: mov r13, rdx
    r13 = v3172;

    // 0x1809c8d7b: imul r10, r9
    r10 = v2921;

    // 0x1809c8d7f: imul r8, r9
    r8 = v2948;

    // 0x1809c8d86: or rcx, r12
    rcx = v3143;

    // 0x1809c8d97: xor rsi, rdi
    rsi = v3256;

    // 0x1809c8d9e: mov rdx, rsi
    rdx = v3265;

    // 0x1809c8da5: mov r13, rsi
    r13 = v3265;

    // 0x1809c8de5: imul rax, r11
    rax = v3060;

    // 0x1809c8dfa: mov rax, qword ptr [rbp - 0x10]
    rax = v2871;

    // 0x1809c8e0e: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x1809c8e12: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x1809c8e19: mov rdx, qword ptr [rax + 8]
    rdx = v2059;

    // 0x1809c8e24: mov rdx, qword ptr [rax + 0x50]
    rdx = v2234;

    // 0x1809c8e2f: mov rdx, qword ptr [rax + 0x78]
    rdx = v2048;

    // 0x1809c8e3a: mov rdx, qword ptr [rax + 0x80]
    rdx = v2049;

    // 0x1809c8e45: mov rdx, qword ptr [rax + 0xb8]
    rdx = v2054;

    // 0x1809c8e50: mov rdx, qword ptr [rax + 0xc8]
    rdx = v2051;

    // 0x1809c8e5e: mov rdx, qword ptr [rax + 0xf0]
    rdx = v2247;

    // 0x1809c8e6c: mov rax, qword ptr [rax + 0x138]
    rax = v2053;

    // 0x1809c8e94: imul rcx, r9
    rcx = v3364;

    // 0x1809c8ea9: mov rax, rcx
    rax = v3563;

    // 0x1809c8eac: mov r13, rcx
    r13 = v3563;

    // 0x1809c8eaf: xor rax, r8
    rax = v3565;

    // 0x1809c8eb6: mov rdx, rax
    rdx = v3578;

    // 0x1809c8ebd: mov rdi, rax
    rdi = v3578;

    // 0x1809c8ed8: mov r12, r13
    r12 = v3569;

    // 0x1809c8edb: xor r12, rsi
    r12 = v3618;

    // 0x1809c8ee2: mov rdx, r12
    rdx = v3629;

    // 0x1809c8ee9: mov rax, r12
    rax = v3629;

    // 0x1809c8f16: mov r8, r13
    r8 = v3569;

    // 0x1809c8f19: xor r8, rsi
    r8 = v3686;

    // 0x1809c8f20: mov rdx, r8
    rdx = v3708;

    // 0x1809c8f27: mov r12, r8
    r12 = v3708;

    // 0x1809c8f6c: mov r8, r13
    r8 = v3569;

    // 0x1809c8f6f: xor r8, rsi
    r8 = v3793;

    // 0x1809c8f76: mov rdx, r8
    rdx = v3804;

    // 0x1809c8f7d: mov r12, r8
    r12 = v3804;

    // 0x1809c8faf: mov r15, qword ptr [rbp - 0x18]
    r15 = v2892;

    // 0x1809c8fc3: imul r14, r8
    r14 = v3393;

    // 0x1809c8fca: imul rax, r9
    rax = v3912;

    // 0x1809c8fe3: mov rax, qword ptr [rbp - 0x10]
    rax = v2871;

    // 0x1809c8ff4: mov r13, rdi
    r13 = v3926;

    // 0x1809c8ff7: xor r13, r12
    r13 = v3947;

    // 0x1809c8ffe: mov rdx, r13
    rdx = v3958;

    // 0x1809c9005: mov r14, r13
    r14 = v3958;

    // 0x1809c902a: mov r9, rdi
    r9 = v3926;

    // 0x1809c902d: xor r9, rsi
    r9 = v4001;

    // 0x1809c9034: mov rdx, r9
    rdx = v4012;

    // 0x1809c903b: mov rax, r9
    rax = v4012;

    // 0x1809c9064: mov r9, rdi
    r9 = v3926;

    // 0x1809c9067: xor r9, rsi
    r9 = v4074;

    // 0x1809c906e: mov rdx, r9
    rdx = v4085;

    // 0x1809c9075: mov r12, r9
    r12 = v4085;

    // 0x1809c90bf: xor rdi, rsi
    rdi = v4174;

    // 0x1809c90c6: mov rdx, rdi
    rdx = v4183;

    // 0x1809c90cd: mov r14, rdi
    r14 = v4183;

    // 0x1809c9114: imul rbx, rax
    rbx = v3993;

    // 0x1809c911b: mov r15, rcx
    r15 = v4295;

    // 0x1809c911e: mov rdx, qword ptr [rbp - 8]
    rdx = v2807;

    // 0x1809c912b: mov rdi, rdx
    rdi = v4305;

    // 0x1809c913a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3494;

    // 0x1809c9141: imul ecx, edx
    rcx = t1;

    // 0x1809c9144: add eax, ecx
    rax = t2;

    // 0x1809c9146: add eax, 0xabd49b40
    rax = t3;

    // 0x1809c914b: shr eax, 0x1f
    rax = t4;

    // 0x1809c914e: mov ebx, edx
    rbx = t5;

    // 0x1809c9150: shr ebx, 0x1f
    rbx = t6;

    // 0x1809c9153: mov r8d, ebx
    r8 = t6;

    // 0x1809c9156: and r8b, al
    r8 = t7;

    // 0x1809c9159: xor r8b, al
    r8 = t8;

    // 0x1809c915c: mov eax, edx
    rax = t9;

    // 0x1809c9168: mov r10, rax
    r10 = v4396;

    // 0x1809c916b: xor r10, r11
    r10 = t10;

    // 0x1809c916e: imul r10, r11
    r10 = t11;

    // 0x1809c9172: mov rsi, r10
    rsi = v4409;

    // 0x1809c9175: shr rsi, 0x3c
    rsi = t12;

    // 0x1809c9181: mov r9, r10
    r9 = v4409;

    // 0x1809c9186: shr r9, cl
    r9 = t13;

    // 0x1809c9189: mov ecx, esi
    rcx = t14;

    // 0x1809c918b: shr r9, cl
    r9 = t15;

    // 0x1809c918e: xor r9, r10
    r9 = t16;

    // 0x1809c919b: mov r12, rax
    r12 = v4396;

    // 0x1809c919e: xor r12, r10
    r12 = t17;

    // 0x1809c91a1: imul r12, r10
    r12 = t18;

    // 0x1809c91a5: mov rsi, r12
    rsi = v4478;

    // 0x1809c91a8: shr rsi, 0x3c
    rsi = t19;

    // 0x1809c91ac: mov r14, r12
    r14 = v4478;

    // 0x1809c91b1: shr r14, cl
    r14 = t20;

    // 0x1809c91b4: mov ecx, esi
    rcx = t21;

    // 0x1809c91b6: shr r14, cl
    r14 = t22;

    // 0x1809c91b9: imul r9, r11
    r9 = t23;

    // 0x1809c91bd: xor r14, r12
    r14 = t24;

    // 0x1809c91c0: imul r14, r10
    r14 = t25;

    // 0x1809c91c4: xor r14, r9
    r14 = t26;

    // 0x1809c91d1: mov r11, rax
    r11 = v4396;

    // 0x1809c91d4: xor r11, r10
    r11 = t27;

    // 0x1809c91d7: imul r11, r10
    r11 = t28;

    // 0x1809c91db: mov rsi, r11
    rsi = v4545;

    // 0x1809c91de: shr rsi, 0x3c
    rsi = t29;

    // 0x1809c91e2: mov r12, r11
    r12 = v4545;

    // 0x1809c91e7: shr r12, cl
    r12 = t30;

    // 0x1809c91ea: mov ecx, esi
    rcx = t31;

    // 0x1809c91ec: shr r12, cl
    r12 = t32;

    // 0x1809c91f9: xor r13, r14
    r13 = t33;

    // 0x1809c91fc: xor r12, r11
    r12 = t34;

    // 0x1809c91ff: imul r12, r10
    r12 = t35;

    // 0x1809c9203: xor r12, r9
    r12 = t36;

    // 0x1809c9210: xor r11, r12
    r11 = t37;

    // 0x1809c921d: xor rax, r10
    rax = t38;

    // 0x1809c9220: imul rax, r10
    rax = t39;

    // 0x1809c9224: mov rsi, rax
    rsi = v4624;

    // 0x1809c9227: shr rsi, 0x3c
    rsi = t40;

    // 0x1809c922b: mov r14, rax
    r14 = v4624;

    // 0x1809c9230: shr r14, cl
    r14 = t41;

    // 0x1809c9233: mov ecx, esi
    rcx = t42;

    // 0x1809c9235: shr r14, cl
    r14 = t43;

    // 0x1809c9238: or r11, r13
    r11 = t44;

    // 0x1809c923b: xor r14, rax
    r14 = t45;

    // 0x1809c923e: imul r14, r10
    r14 = t46;

    // 0x1809c9242: xor r14, r9
    r14 = t47;

    // 0x1809c924f: xor rax, r14
    rax = t48;

    // 0x1809c9252: imul r15, qword ptr [rbp - 0x30]
    r15 = v4303;

    // 0x1809c925b: or rax, r11
    rax = t49;

    // 0x1809c925e: not r8b
    r8 = t50;

    // 0x1809c9261: setne r9b
    r9 = t51;

    // 0x1809c9265: and r9b, r8b
    r9 = t52;

    // 0x1809c926b: xor r8b, r9b
    r8 = t53;

    // 0x1809c9278: mov r15, qword ptr [rbp - 0x38]
    r15 = v2984;

    // 0x1809c927c: mov r10, r15
    r10 = v4736;

    // 0x1809c927f: xor r10, rax
    r10 = v4734;

    // 0x1809c9286: mov rsi, r10
    rsi = v4747;

    // 0x1809c928d: mov r11, r10
    r11 = v4747;

    // 0x1809c929a: xor r8b, 1
    r8 = t54;

    // 0x1809c929e: and r8b, bl
    r8 = t55;

    // 0x1809c92b2: mov rbx, r15
    rbx = v4736;

    // 0x1809c92b5: xor rbx, r10
    rbx = v4805;

    // 0x1809c92bc: mov rsi, rbx
    rsi = v4816;

    // 0x1809c92c3: mov rax, rbx
    rax = v4816;

    // 0x1809c92f1: mov r11, r15
    r11 = v4736;

    // 0x1809c92f4: xor r11, r10
    r11 = v4876;

    // 0x1809c92fb: mov rsi, r11
    rsi = v4887;

    // 0x1809c9302: mov rbx, r11
    rbx = v4887;

    // 0x1809c9326: xor r8b, r9b
    r8 = t56;

    // 0x1809c9329: movzx edi, r8b
    rdi = t57;

    // 0x1809c9337: mov r9, rdi
    r9 = v4956;

    // 0x1809c9341: imul r9, rsi
    r9 = t58;

    // 0x1809c9360: mov r10, r15
    r10 = v4736;

    // 0x1809c9363: xor r10, r9
    r10 = v5004;

    // 0x1809c936a: mov rsi, r10
    rsi = v5015;

    // 0x1809c9371: mov r11, r10
    r11 = v5015;

    // 0x1809c939b: mov r11, rsi
    r11 = v5083;

    // 0x1809c93a8: mov rcx, r15
    rcx = v4736;

    // 0x1809c93ab: xor rcx, r10
    rcx = v5087;

    // 0x1809c93b2: mov rsi, rcx
    rsi = v5098;

    // 0x1809c93b9: mov r9, rcx
    r9 = v5098;

    // 0x1809c93bc: mov rbx, rcx
    rbx = v5098;

    // 0x1809c93cc: mov r14, r11
    r14 = v5133;

    // 0x1809c93e7: mov r11, qword ptr [rbp - 0x78]
    r11 = v3468;

    // 0x1809c93eb: mov r10, r11
    r10 = v5173;

    // 0x1809c93ee: xor r10, rax
    r10 = t59;

    // 0x1809c93f1: imul r10, rax
    r10 = t60;

    // 0x1809c93f5: mov rsi, r10
    rsi = v5184;

    // 0x1809c93f8: shr rsi, 0x3c
    rsi = t61;

    // 0x1809c93fc: mov r8, r10
    r8 = v5184;

    // 0x1809c9401: shr r8, cl
    r8 = t62;

    // 0x1809c9404: mov ecx, esi
    rcx = t63;

    // 0x1809c9406: shr r8, cl
    r8 = t64;

    // 0x1809c9416: mov r15, rcx
    r15 = v5220;

    // 0x1809c9420: xor r8, r10
    r8 = t65;

    // 0x1809c9423: imul r8, rax
    r8 = t66;

    // 0x1809c9431: mov r9, r11
    r9 = v5173;

    // 0x1809c9434: mov r10, r11
    r10 = v5173;

    // 0x1809c9437: xor r9, rax
    r9 = t67;

    // 0x1809c943a: imul r9, rax
    r9 = t68;

    // 0x1809c943e: mov rsi, r9
    rsi = v5265;

    // 0x1809c9441: shr rsi, 0x3c
    rsi = t69;

    // 0x1809c9445: mov r12, r9
    r12 = v5265;

    // 0x1809c944a: shr r12, cl
    r12 = t70;

    // 0x1809c944d: mov ecx, esi
    rcx = t71;

    // 0x1809c944f: shr r12, cl
    r12 = t72;

    // 0x1809c9452: xor r12, r9
    r12 = t73;

    // 0x1809c9455: imul r12, rax
    r12 = t74;

    // 0x1809c946c: imul r13, rdi
    r13 = t75;

    // 0x1809c9470: lea rax, [r15 + r13]
    rax = t76;

    // 0x1809c947c: xor r8, r12
    r8 = t77;

    // 0x1809c948b: xor r11, r8
    r11 = t78;

    // 0x1809c948e: setne al
    rax = t79;

    // 0x1809c94a2: mov rax, r10
    rax = v5256;

    // 0x1809c94a5: mov r9, r10
    r9 = v5256;

    // 0x1809c94a8: xor r9, r8
    r9 = t80;

    // 0x1809c94ab: imul r9, r8
    r9 = t81;

    // 0x1809c94af: mov rsi, r9
    rsi = v5386;

    // 0x1809c94b2: shr rsi, 0x3c
    rsi = t82;

    // 0x1809c94b6: mov r10, r9
    r10 = v5386;

    // 0x1809c94bb: shr r10, cl
    r10 = t83;

    // 0x1809c94be: mov ecx, esi
    rcx = t84;

    // 0x1809c94c0: shr r10, cl
    r10 = t85;

    // 0x1809c94c3: xor r10, r9
    r10 = t86;

    // 0x1809c94c6: imul r10, r8
    r10 = t87;

    // 0x1809c94ca: xor r10, r12
    r10 = t88;

    // 0x1809c94d9: xor rcx, r10
    rcx = t89;

    // 0x1809c94dc: setne sil
    rsi = t90;

    // 0x1809c94ea: or rcx, r11
    rcx = t91;

    // 0x1809c94ed: sete r9b
    r9 = t92;

    // 0x1809c94fb: mov r10, rax
    r10 = v5375;

    // 0x1809c94fe: mov r15, rax
    r15 = v5375;

    // 0x1809c9501: xor r10, r8
    r10 = t93;

    // 0x1809c9504: imul r10, r8
    r10 = t94;

    // 0x1809c9508: mov rsi, r10
    rsi = v5496;

    // 0x1809c950b: shr rsi, 0x3c
    rsi = t95;

    // 0x1809c950f: mov r11, r10
    r11 = v5496;

    // 0x1809c9514: shr r11, cl
    r11 = t96;

    // 0x1809c9517: mov ecx, esi
    rcx = t97;

    // 0x1809c9519: shr r11, cl
    r11 = t98;

    // 0x1809c951c: xor r11, r10
    r11 = t99;

    // 0x1809c951f: imul r11, r8
    r11 = t100;

    // 0x1809c9523: xor r11, r12
    r11 = t101;

    // 0x1809c9537: setne sil
    rsi = t102;

    // 0x1809c9542: sete al
    rax = t103;

    // 0x1809c9545: mov rdi, rax
    rdi = v5585;

    // 0x1809c9552: xor r15, r10
    r15 = t104;

    // 0x1809c9555: imul r15, r10
    r15 = t105;

    // 0x1809c9559: mov rsi, r15
    rsi = v5598;

    // 0x1809c955c: shr rsi, 0x3c
    rsi = t106;

    // 0x1809c9560: mov r11, r15
    r11 = v5598;

    // 0x1809c9565: shr r11, cl
    r11 = t107;

    // 0x1809c9568: mov ecx, esi
    rcx = t108;

    // 0x1809c956a: shr r11, cl
    r11 = t109;

    // 0x1809c9571: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4692;

    // 0x1809c9579: and edi, r9d
    rdi = t110;

    // 0x1809c9580: xor r11, r15
    r11 = t111;

    // 0x1809c9583: imul r11, r10
    r11 = t112;

    // 0x1809c9587: xor r11, r12
    r11 = t113;

    // 0x1809c959b: mov rax, qword ptr [rbp - 0x48]
    rax = v3569;

    // 0x1809c959f: mov r9, rax
    r9 = v5688;

    // 0x1809c95a2: xor r9, rdi
    r9 = v5686;

    // 0x1809c95a9: mov rdx, r9
    rdx = v5699;

    // 0x1809c95b0: mov r12, r9
    r12 = v5699;

    // 0x1809c95bf: shr r12, cl
    r12 = v5718;

    // 0x1809c95c2: mov r14, qword ptr [rbp - 0x30]
    r14 = v2856;

    // 0x1809c95dd: mov r9, rax
    r9 = v5688;

    // 0x1809c95e0: xor r9, rdi
    r9 = v5756;

    // 0x1809c95e7: mov rdx, r9
    rdx = v5767;

    // 0x1809c95ee: mov r15, r9
    r15 = v5767;

    // 0x1809c961d: mov r9, rax
    r9 = v5688;

    // 0x1809c9620: xor r9, rdi
    r9 = v5827;

    // 0x1809c9627: mov rdx, r9
    rdx = v5838;

    // 0x1809c962e: mov r15, r9
    r15 = v5838;

    // 0x1809c9653: mov r15, r13
    r15 = v5316;

    // 0x1809c9656: sub r15, qword ptr [rbp - 0x28]
    r15 = v5898;

    // 0x1809c9664: add rdi, r11
    rdi = t114;

    // 0x1809c9667: add rdi, r15
    rdi = t115;

    // 0x1809c966a: imul rdi, qword ptr [rbp - 0x20]
    rdi = t116;

    // 0x1809c966f: sub r15, rdi
    r15 = t117;

    // 0x1809c968a: lea r13, [r15 + r9]
    r13 = t118;

    // 0x1809c968e: imul r13, rax
    r13 = v5964;

    // 0x1809c96a4: sub r15, r13
    r15 = t119;

    // 0x1809c96b1: add r8, r15
    r8 = t120;

    // 0x1809c96c9: mov r10, qword ptr [rbp - 0x48]
    r10 = v3569;

    // 0x1809c96cd: mov rax, r10
    rax = v6037;

    // 0x1809c96d0: xor rax, r11
    rax = v6035;

    // 0x1809c96d7: mov rsi, rax
    rsi = v6048;

    // 0x1809c96de: mov rdx, rax
    rdx = v6048;

    // 0x1809c9723: xor r10, rax
    r10 = v6131;

    // 0x1809c972a: mov rdx, r10
    rdx = v6140;

    // 0x1809c9731: mov rsi, r10
    rsi = v6140;

    // 0x1809c9748: add rsi, qword ptr [rbp - 0x98]
    rsi = t121;

    // 0x1809c974f: sub rsi, r13
    rsi = t122;

    // 0x1809c9752: sub rsi, r8
    rsi = v6199;

    // 0x1809c975f: add rax, rsi
    rax = t123;

    // 0x1809c9762: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4255;

    // 0x1809c976d: sub r15, r8
    r15 = v6004;

    // 0x1809c9770: sub r15, rax
    r15 = v6238;

    // 0x1809c977d: add r15, rdx
    r15 = t124;

    // 0x1809c9780: mov r9, qword ptr [rbp - 0x80]
    r9 = v3403;

    // 0x1809c9784: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4973;

    // 0x1809c978b: add rdx, r9
    rdx = t125;

    // 0x1809c978e: add rdx, qword ptr [rbp - 0x28]
    rdx = v6268;

    // 0x1809c9792: add rdx, rdi
    rdx = t126;

    // 0x1809c9795: add rdx, r13
    rdx = t127;

    // 0x1809c9798: add rdx, r8
    rdx = v6292;

    // 0x1809c979b: add rdx, rax
    rdx = v6300;

    // 0x1809c97a8: add rax, rdx
    rax = t128;

    // 0x1809c97ab: imul r15, rcx
    r15 = v6256;

    // 0x1809c97af: mov rdi, rcx
    rdi = v6227;

    // 0x1809c97b2: add rax, r15
    rax = t129;

    // 0x1809c97b5: mov rbx, rax
    rbx = v6332;

    // 0x1809c97bc: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3535;

    // 0x1809c97c3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3442;

    // 0x1809c97ca: sub r10, rcx
    r10 = t130;

    // 0x1809c97cd: mov rax, qword ptr [rbp - 8]
    rax = v5949;

    // 0x1809c97d1: imul rax, r10
    rax = v6357;

    // 0x1809c97d5: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3507;

    // 0x1809c97dc: sub rdx, rcx
    rdx = t131;

    // 0x1809c97df: sub rdx, rax
    rdx = t132;

    // 0x1809c97e7: add rdx, rax
    rdx = v6367;

    // 0x1809c97ea: add rcx, rdx
    rcx = t133;

    // 0x1809c97ed: sub r10, rdx
    r10 = t134;

    // 0x1809c97f0: neg rdx
    rdx = t135;

    // 0x1809c97fe: add rcx, rdx
    rcx = v6401;

    // 0x1809c9801: sub r10, rdx
    r10 = v6409;

    // 0x1809c9804: imul r10, rdi
    r10 = v6448;

    // 0x1809c9808: mov r15, rdi
    r15 = v6330;

    // 0x1809c980f: add r10, rcx
    r10 = t136;

    // 0x1809c9817: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3416;

    // 0x1809c981e: mov edx, edi
    rdx = t137;

    // 0x1809c9820: and edx, ecx
    rdx = t138;

    // 0x1809c9822: lea eax, [rdi + 0x21f8]
    rax = t139;

    // 0x1809c9828: and eax, ecx
    rax = t140;

    // 0x1809c982a: mov rsi, rdi
    rsi = v6483;

    // 0x1809c982d: mov r8, rdi
    r8 = v6483;

    // 0x1809c9830: shr rsi, 0x1a
    rsi = t141;

    // 0x1809c9834: mov edi, esi
    rdi = t142;

    // 0x1809c9836: and edi, ecx
    rdi = t143;

    // 0x1809c983a: adc esi, 0
    rsi = t144;

    // 0x1809c983d: and ecx, esi
    rcx = t145;

    // 0x1809c983f: shl rsi, 0x1a
    rsi = t146;

    // 0x1809c9843: or rax, rsi
    rax = t147;

    // 0x1809c9846: shr r8, 0x34
    r8 = t148;

    // 0x1809c984c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2673;

    // 0x1809c9857: adc r8w, 0
    r8 = t149;

    // 0x1809c9866: and rcx, rax
    rcx = t150;

    // 0x1809c9869: movzx eax, r8w
    rax = t151;

    // 0x1809c986d: shl rax, 0x34
    rax = t152;

    // 0x1809c9871: or rcx, rax
    rcx = t153;

    // 0x1809c9874: mov rsi, rcx
    rsi = v6635;

    // 0x1809c9886: or r15, r11
    r15 = v6460;

    // 0x1809c988d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2826;

    // 0x1809c9891: or rcx, r15
    rcx = v6668;

    // 0x1809c989b: mov rax, qword ptr [rbp - 0x50]
    rax = v3455;

    // 0x1809c989f: sub rax, rsi
    rax = t154;

    // 0x1809c98a2: imul rax, rcx
    rax = v6715;

    // 0x1809c98a6: add rax, rsi
    rax = t155;

    // 0x1809c98b0: mov rax, qword ptr [rbp - 0xb8]
    rax = v4956;

    // 0x1809c98b7: xor al, 1
    rax = t156;

    // 0x1809c98b9: movzx r8d, al
    r8 = t157;

    // 0x1809c98bd: mov r14, qword ptr [rbp - 0x20]
    r14 = v5639;

    // 0x1809c98c1: mov r15, r14
    r15 = v6759;

    // 0x1809c98c4: mov rax, qword ptr [rbp - 0x18]
    rax = v5133;

    // 0x1809c98c8: or r15, rax
    r15 = v6761;

    // 0x1809c98cb: or r15, r8
    r15 = t158;

    // 0x1809c98db: or r8, rax
    r8 = v6757;

    // 0x1809c98de: imul rbx, r8
    rbx = t159;

    // 0x1809c98e2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5668;

    // 0x1809c98e9: sub rcx, rbx
    rcx = t160;

    // 0x1809c98f6: add rax, rcx
    rax = t161;

    // 0x1809c98f9: mov rdx, rax
    rdx = v6812;

    // 0x1809c990e: imul rax, r8
    rax = t162;

    // 0x1809c9920: imul r8, rax
    r8 = t163;

    // 0x1809c9924: imul rdx, r14
    rdx = t164;

    // 0x1809c9936: add r11, r8
    r11 = t165;

    // 0x1809c9939: imul r11, r14
    r11 = t166;

    // 0x1809c993d: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3481;

    // 0x1809c9944: imul r14, rdx
    r14 = t167;

    // 0x1809c9952: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3522;

    // 0x1809c9967: imul rcx, r14
    rcx = t168;

    // 0x1809c996b: mov rax, rcx
    rax = v6900;

    // 0x1809c996e: sub rax, rdx
    rax = t169;

    // 0x1809c9971: add r13, rax
    r13 = v6906;

    // 0x1809c9974: add rax, rsi
    rax = v6906;

    // 0x1809c9977: mov rdi, r13
    rdi = v6914;

    // 0x1809c997a: mov rdx, qword ptr [rbp - 8]
    rdx = v5949;

    // 0x1809c997e: imul rdi, rdx
    rdi = v6930;

    // 0x1809c9982: sub rax, rdi
    rax = t170;

    // 0x1809c9985: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5986;

    // 0x1809c998d: sub r8, r11
    r8 = t171;

    // 0x1809c999a: lea r12, [r8 + r9]
    r12 = t172;

    // 0x1809c999e: imul r12, rdx
    r12 = v6962;

    // 0x1809c99a2: sub r8, r12
    r8 = t173;

    // 0x1809c99af: add r10, r8
    r10 = t174;

    // 0x1809c99b6: or rsi, rdx
    rsi = v6932;

    // 0x1809c99bd: or r15, rsi
    r15 = t175;

    // 0x1809c99ca: imul rdx, r15
    rdx = t176;

    // 0x1809c99d8: add r15, rdx
    r15 = t177;

    // 0x1809c99db: imul r15, qword ptr [rbp - 0x78]
    r15 = t178;

    // 0x1809c99e0: mov r9, qword ptr [rbp - 0x58]
    r9 = v2673;

    // 0x1809c99f5: imul rdx, r14
    rdx = t179;

    // 0x1809c99f9: sub r13, rdi
    r13 = t180;

    // 0x1809c99fc: sub r13, rax
    r13 = v7050;

    // 0x1809c99ff: add rdx, qword ptr [rbp - 0x90]
    rdx = t181;

    // 0x1809c9a06: sub rcx, rdi
    rcx = t182;

    // 0x1809c9a09: add rdx, rdi
    rdx = t183;

    // 0x1809c9a0c: sub rcx, rax
    rcx = v7074;

    // 0x1809c9a0f: add rdx, rax
    rdx = v7082;

    // 0x1809c9a12: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6124;

    // 0x1809c9a1d: sub r13, rcx
    r13 = v7058;

    // 0x1809c9a20: add rdx, rcx
    rdx = v7098;

    // 0x1809c9a23: mov r15, qword ptr [rbp - 0x10]
    r15 = v6330;

    // 0x1809c9a27: imul r13, r15
    r13 = v7112;

    // 0x1809c9a2b: add rdx, r13
    rdx = t184;

    // 0x1809c9a35: mov rax, qword ptr [rbp - 0x88]
    rax = v3494;

    // 0x1809c9a3c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6635;

    // 0x1809c9a40: sub rax, rcx
    rax = t185;

    // 0x1809c9a43: imul rax, qword ptr [rbp - 0x60]
    rax = v7157;

    // 0x1809c9a48: add rax, rcx
    rax = t186;

    // 0x1809c9a52: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5572;

    // 0x1809c9a59: or rcx, qword ptr [rbp - 0xc8]
    rcx = t187;

    // 0x1809c9a60: mov rax, qword ptr [rbp - 0xd0]
    rax = v5360;

    // 0x1809c9a67: or rax, rcx
    rax = t188;

    // 0x1809c9a6a: or rax, rsi
    rax = t189;

    // 0x1809c9a6d: mov rcx, rax
    rcx = v7206;

    // 0x1809c9a7a: imul rax, rcx
    rax = t190;

    // 0x1809c9a88: add rcx, rax
    rcx = t191;

    // 0x1809c9a9a: sub r8, r10
    r8 = v6968;

    // 0x1809c9aa7: add rax, r8
    rax = t192;

    // 0x1809c9aae: sub r8, rax
    r8 = v7246;

    // 0x1809c9abb: add r8, rcx
    r8 = t193;

    // 0x1809c9abe: mov rcx, r15
    rcx = v7128;

    // 0x1809c9ac1: imul r8, r15
    r8 = v7278;

    // 0x1809c9ac9: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3403;

    // 0x1809c9acd: add rbx, rdi
    rbx = t194;

    // 0x1809c9ad0: add rbx, qword ptr [rbp - 0x50]
    rbx = t195;

    // 0x1809c9ade: sub rdx, rbx
    rdx = t196;

    // 0x1809c9aeb: add rsi, rbx
    rsi = t197;

    // 0x1809c9aee: imul rdx, rcx
    rdx = v7319;

    // 0x1809c9af2: add rsi, rdx
    rsi = t198;

    // 0x1809c9b06: imul rdx, rcx
    rdx = v7360;

    // 0x1809c9b1e: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5220;

    // 0x1809c9b34: sub rdx, rsi
    rdx = v7393;

    // 0x1809c9b37: imul rdx, rcx
    rdx = v7395;

    // 0x1809c9b3b: add rsi, rdi
    rsi = v7299;

    // 0x1809c9b55: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6834;

    // 0x1809c9b59: add rcx, qword ptr [rbp - 0x108]
    rcx = t199;

    // 0x1809c9b60: add r11, rcx
    r11 = t200;

    // 0x1809c9b63: add r11, r12
    r11 = t201;

    // 0x1809c9b66: add r11, r10
    r11 = v7462;

    // 0x1809c9b69: add r11, rax
    r11 = v7470;

    // 0x1809c9b6c: add r11, r8
    r11 = t202;

    // 0x1809c9b6f: add r11, qword ptr [rbp - 0x48]
    r11 = t203;

    // 0x1809c9b7d: add rax, r11
    rax = t204;

    // 0x1809c9b80: mov r12, r9
    r12 = v7031;

    // 0x1809c9b8a: pop rbp
    rbp = v2057;

    // 0x180b4c9dd: mov rbp, rsp
    rbp = v7527;

    // 0x180b4c9e7: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180b4c9f7: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v7425;

    // 0x180b4ca2e: mov r10, r13
    r10 = v7551;

    // 0x180b4ca38: mov rsi, r10
    rsi = v7607;

    // 0x180b4ca4c: mov rdx, r10
    rdx = v7607;

    // 0x180b4ca67: mov rbx, r13
    rbx = v7551;

    // 0x180b4ca71: mov rsi, rbx
    rsi = v7684;

    // 0x180b4ca78: mov r10, rbx
    r10 = v7684;

    // 0x180b4ca9e: mov rdi, r13
    rdi = v7551;

    // 0x180b4caa8: mov rsi, rdi
    rsi = v7750;

    // 0x180b4caaf: mov rbx, rdi
    rbx = v7750;

    // 0x180b4cb05: mov r14, r13
    r14 = v7551;

    // 0x180b4cb0f: mov rsi, r14
    rsi = v7869;

    // 0x180b4cb16: mov r15, r14
    r15 = v7869;

    // 0x180b4cb5a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7553;

    // 0x180b4cb88: sub r9, rdi
    r9 = v8012;

    // 0x180b4cb8e: add r8, rdi
    r8 = v8028;

    // 0x180b4cb91: mov rax, qword ptr [rbp - 0x98]
    rax = v7512;

    // 0x180b4cb98: mov rcx, qword ptr [rax]
    rcx = v6340;

    // 0x180b4cba6: add r8, r9
    r8 = v8036;

    // 0x180b4cba9: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x180b4cbb1: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x180b4cbbc: mov rcx, qword ptr [rax + 0x78]
    rcx = v6473;

    // 0x180b4cbc4: mov rcx, qword ptr [rax + 0x80]
    rcx = v6727;

    // 0x180b4cbd2: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x180b4cbe0: mov rbx, qword ptr [rax + 0xb8]
    rbx = v7027;

    // 0x180b4cbe7: mov rcx, qword ptr [rax + 0xc8]
    rcx = v7134;

    // 0x180b4cbf5: mov rcx, qword ptr [rax + 0x170]
    rcx = v7231;

    // 0x180b4cc03: mov rcx, qword ptr [rax + 0x198]
    rcx = v7341;

    // 0x180b4cc11: mov rcx, qword ptr [rax + 0x1a0]
    rcx = v7368;

    // 0x180b4cc37: mov r8, r13
    r8 = v7551;

    // 0x180b4cc3d: mov rdx, r13
    rdx = v7551;

    // 0x180b4cc6f: mov rcx, rax
    rcx = v8192;

    // 0x180b4cc76: mov rdi, rax
    rdi = v8192;

    // 0x180b4cc79: mov r10, r9
    r10 = v8194;

    // 0x180b4cc7f: mov r9, rax
    r9 = v8192;

    // 0x180b4cc88: mov r11, r13
    r11 = v7551;

    // 0x180b4cc8b: sub r11, rax
    r11 = v8324;

    // 0x180b4cc8e: mov r15, r11
    r15 = v8326;

    // 0x180b4ccc7: mov r9, r13
    r9 = v7551;

    // 0x180b4cd23: mov r13, rsi
    r13 = v8569;

    // 0x180b4cd2d: mov rdi, r13
    rdi = v8616;

    // 0x180b4cd34: mov r11, r13
    r11 = v8616;

    // 0x180b4cd3f: shr r11, cl
    r11 = v8633;

    // 0x180b4cd5c: mov r15, rsi
    r15 = v8569;

    // 0x180b4cd66: mov r8, r15
    r8 = v8687;

    // 0x180b4cd6d: mov r13, r15
    r13 = v8687;

    // 0x180b4cd9d: mov r8, rsi
    r8 = v8569;

    // 0x180b4cda7: mov rax, r8
    rax = v8758;

    // 0x180b4cdae: mov r13, r8
    r13 = v8758;

    // 0x180b4cde7: mov rax, rsi
    rax = v8834;

    // 0x180b4cdee: mov r15, rsi
    r15 = v8834;

    // 0x180b4ce1f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7553;

    // 0x180b4ce34: or rax, qword ptr [rbp - 0xa0]
    rax = v7934;

    // 0x180b4ce40: mov r8, rax
    r8 = v8962;

    // 0x180b4ce54: mov rax, rbx
    rax = v8136;

    // 0x180b4ce57: xor rax, r10
    rax = t205;

    // 0x180b4ce5a: imul rax, r10
    rax = t206;

    // 0x180b4ce5e: mov rsi, rax
    rsi = v8990;

    // 0x180b4ce61: shr rsi, 0x3c
    rsi = t207;

    // 0x180b4ce65: mov rdx, rax
    rdx = v8990;

    // 0x180b4ce6b: shr rdx, cl
    rdx = t208;

    // 0x180b4ce6e: mov ecx, esi
    rcx = t209;

    // 0x180b4ce70: shr rdx, cl
    rdx = t210;

    // 0x180b4ce73: xor rdx, rax
    rdx = t211;

    // 0x180b4ce80: mov r9, rbx
    r9 = v8136;

    // 0x180b4ce83: xor r9, rdi
    r9 = t212;

    // 0x180b4ce86: imul r9, rdi
    r9 = t213;

    // 0x180b4ce8a: mov rsi, r9
    rsi = v9042;

    // 0x180b4ce8d: shr rsi, 0x3c
    rsi = t214;

    // 0x180b4ce91: mov r11, r9
    r11 = v9042;

    // 0x180b4ce97: shr r11, cl
    r11 = t215;

    // 0x180b4ce9a: mov ecx, esi
    rcx = t216;

    // 0x180b4ce9c: shr r11, cl
    r11 = t217;

    // 0x180b4ce9f: imul rdx, r10
    rdx = t218;

    // 0x180b4cead: mov r10, rbx
    r10 = v8136;

    // 0x180b4ceb0: xor r10, rax
    r10 = t219;

    // 0x180b4ceb3: imul r10, rax
    r10 = t220;

    // 0x180b4ceb7: mov rsi, r10
    rsi = v9091;

    // 0x180b4ceba: shr rsi, 0x3c
    rsi = t221;

    // 0x180b4cebe: mov r14, r10
    r14 = v9091;

    // 0x180b4cec4: shr r14, cl
    r14 = t222;

    // 0x180b4cec7: mov ecx, esi
    rcx = t223;

    // 0x180b4cec9: shr r14, cl
    r14 = t224;

    // 0x180b4cecc: xor r11, r9
    r11 = t225;

    // 0x180b4cecf: imul r11, rdi
    r11 = t226;

    // 0x180b4ced3: xor r14, r10
    r14 = t227;

    // 0x180b4ced6: imul r14, rax
    r14 = t228;

    // 0x180b4cee5: sub rax, r8
    rax = v9149;

    // 0x180b4cef1: xor rdx, r11
    rdx = t229;

    // 0x180b4cefe: sub r13, rdx
    r13 = t230;

    // 0x180b4cf01: mov rax, qword ptr [rbp - 0xb0]
    rax = v8046;

    // 0x180b4cf08: add rax, rdx
    rax = t231;

    // 0x180b4cf12: neg rdx
    rdx = t232;

    // 0x180b4cf15: mov r15, rdx
    r15 = v9218;

    // 0x180b4cf1f: xor r14, r11
    r14 = t233;

    // 0x180b4cf2e: xor rdi, r14
    rdi = t234;

    // 0x180b4cf31: sete al
    rax = t235;

    // 0x180b4cf42: mov r9, rbx
    r9 = v8136;

    // 0x180b4cf45: xor r9, rax
    r9 = t236;

    // 0x180b4cf48: imul r9, rax
    r9 = t237;

    // 0x180b4cf4c: mov rsi, r9
    rsi = v9286;

    // 0x180b4cf4f: shr rsi, 0x3c
    rsi = t238;

    // 0x180b4cf53: mov r10, r9
    r10 = v9286;

    // 0x180b4cf59: shr r10, cl
    r10 = t239;

    // 0x180b4cf5c: mov ecx, esi
    rcx = t240;

    // 0x180b4cf5e: shr r10, cl
    r10 = t241;

    // 0x180b4cf61: xor r10, r9
    r10 = t242;

    // 0x180b4cf64: imul r10, rax
    r10 = t243;

    // 0x180b4cf68: xor r10, r11
    r10 = t244;

    // 0x180b4cf75: xor rax, r10
    rax = t245;

    // 0x180b4cf7c: or rdi, rax
    rdi = t246;

    // 0x180b4cf7f: setne r10b
    r10 = t247;

    // 0x180b4cf8d: xor rbx, rax
    rbx = t248;

    // 0x180b4cf90: imul rbx, rax
    rbx = t249;

    // 0x180b4cf94: mov rsi, rbx
    rsi = v9376;

    // 0x180b4cf97: shr rsi, 0x3c
    rsi = t250;

    // 0x180b4cf9b: mov rdi, rbx
    rdi = v9376;

    // 0x180b4cfa1: shr rdi, cl
    rdi = t251;

    // 0x180b4cfa4: mov ecx, esi
    rcx = t252;

    // 0x180b4cfa6: shr rdi, cl
    rdi = t253;

    // 0x180b4cfa9: xor rdi, rbx
    rdi = t254;

    // 0x180b4cfac: imul rdi, rax
    rdi = t255;

    // 0x180b4cfb0: xor rdi, r11
    rdi = t256;

    // 0x180b4cfbd: xor rax, rdi
    rax = t257;

    // 0x180b4cfc4: setne r14b
    r14 = t258;

    // 0x180b4cfd2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7551;

    // 0x180b4cfdd: mov rsi, rdi
    rsi = v9461;

    // 0x180b4cfe4: mov r8, rdi
    r8 = v9461;

    // 0x180b4d00b: mov r8, qword ptr [rbp - 0x88]
    r8 = v8151;

    // 0x180b4d012: mov r9, r8
    r9 = v9525;

    // 0x180b4d015: xor r9, rdi
    r9 = v9523;

    // 0x180b4d01c: mov rsi, r9
    rsi = v9536;

    // 0x180b4d023: mov r12, qword ptr [rbp - 0x18]
    r12 = v7553;

    // 0x180b4d030: mov rax, r9
    rax = v9536;

    // 0x180b4d04e: mov r9, r8
    r9 = v9525;

    // 0x180b4d051: xor r9, rdi
    r9 = v9599;

    // 0x180b4d058: mov rsi, r9
    rsi = v9610;

    // 0x180b4d05f: mov r11, r9
    r11 = v9610;

    // 0x180b4d08d: mov r11, r8
    r11 = v9525;

    // 0x180b4d090: xor r11, rdi
    r11 = v9670;

    // 0x180b4d097: mov rsi, r11
    rsi = v9681;

    // 0x180b4d09e: mov rbx, r11
    rbx = v9681;

    // 0x180b4d0c2: mov ebx, r14d
    rbx = t259;

    // 0x180b4d0c5: or bl, r10b
    rbx = t260;

    // 0x180b4d0cb: or bl, byte ptr [rbp - 0x80]
    rbx = t260;

    // 0x180b4d0ce: movzx esi, bl
    rsi = t261;

    // 0x180b4d0d8: imul r13, rsi
    r13 = t262;

    // 0x180b4d0dc: mov r14, r15
    r14 = v9226;

    // 0x180b4d0df: sub r14, r13
    r14 = t263;

    // 0x180b4d0f0: add r10, r14
    r10 = t264;

    // 0x180b4d0fb: mov r8, qword ptr [rbp - 0x10]
    r8 = v7989;

    // 0x180b4d105: sub r14, r10
    r14 = v9783;

    // 0x180b4d112: add rdi, r14
    rdi = t265;

    // 0x180b4d123: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8177;

    // 0x180b4d146: mov rbx, r14
    rbx = v9824;

    // 0x180b4d149: sub rbx, rdi
    rbx = v9906;

    // 0x180b4d156: add rbx, r8
    rbx = t266;

    // 0x180b4d179: mov r8, qword ptr [rbp - 0x88]
    r8 = v8151;

    // 0x180b4d180: mov rsi, r8
    rsi = v9954;

    // 0x180b4d183: xor rsi, r15
    rsi = v9952;

    // 0x180b4d18a: mov r11, rsi
    r11 = v9965;

    // 0x180b4d191: mov r12, rsi
    r12 = v9965;

    // 0x180b4d1ba: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8250;

    // 0x180b4d1be: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8962;

    // 0x180b4d1c5: lea rcx, [rsi + rcx]
    rcx = v10033;

    // 0x180b4d1c9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9165;

    // 0x180b4d1cd: mov r12, qword ptr [rsi + rcx]
    r12 = t267;

    // 0x180b4d1e0: mov r15, rsi
    r15 = v10049;

    // 0x180b4d1ed: mov r9, r8
    r9 = v9954;

    // 0x180b4d1f0: xor r9, r11
    r9 = v10058;

    // 0x180b4d1f7: mov rsi, r9
    rsi = v10069;

    // 0x180b4d1fe: mov r8, r9
    r8 = v10069;

    // 0x180b4d219: add r14, r8
    r14 = t268;

    // 0x180b4d21c: sub r14, rdi
    r14 = v10131;

    // 0x180b4d21f: sub r14, rbx
    r14 = v10139;

    // 0x180b4d22c: add rax, r14
    rax = t269;

    // 0x180b4d22f: add r13, qword ptr [rbp - 0xe0]
    r13 = t270;

    // 0x180b4d236: add r13, r10
    r13 = v10165;

    // 0x180b4d239: add r13, rdi
    r13 = v10173;

    // 0x180b4d23c: add r13, rbx
    r13 = v10181;

    // 0x180b4d249: add rcx, r13
    rcx = t271;

    // 0x180b4d250: mov r13, r15
    r13 = v10056;

    // 0x180b4d257: add rcx, rax
    rcx = v10199;

    // 0x180b4d25a: mov rbx, rcx
    rbx = v10224;

    // 0x180b4d261: mov edx, r12d
    rdx = t272;

    // 0x180b4d269: mov rax, rdx
    rax = v10246;

    // 0x180b4d26c: or rax, rcx
    rax = t273;

    // 0x180b4d26f: neg rax
    rax = t274;

    // 0x180b4d272: add rax, rdx
    rax = t275;

    // 0x180b4d275: add rax, 0x1ff
    rax = t276;

    // 0x180b4d27b: add rdx, rcx
    rdx = t277;

    // 0x180b4d283: setb sil
    rsi = t278;

    // 0x180b4d28a: sbb esi, 0
    rsi = t279;

    // 0x180b4d28d: shl rsi, 0x28
    rsi = t280;

    // 0x180b4d29b: and rax, r11
    rax = t281;

    // 0x180b4d29e: or rax, rsi
    rax = t282;

    // 0x180b4d2a3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9430;

    // 0x180b4d2a7: or rsi, qword ptr [rbp - 0x48]
    rsi = t283;

    // 0x180b4d2ab: sete dl
    rdx = t284;

    // 0x180b4d2ae: mov r15, qword ptr [rbp - 0x20]
    r15 = v9262;

    // 0x180b4d2b2: and r15d, edx
    r15 = t285;

    // 0x180b4d2b5: mov r9, qword ptr [rbp - 0x58]
    r9 = v8071;

    // 0x180b4d2b9: sub r9, rax
    r9 = t286;

    // 0x180b4d2bc: mov rdx, r9
    rdx = v10378;

    // 0x180b4d2bf: imul rdx, r15
    rdx = t287;

    // 0x180b4d2c6: mov rsi, rdi
    rsi = v10392;

    // 0x180b4d2f4: or rsi, r8
    rsi = v10468;

    // 0x180b4d2f7: sub rsi, rax
    rsi = t288;

    // 0x180b4d2fa: add rax, rdx
    rax = t289;

    // 0x180b4d2fd: sub rsi, rdx
    rsi = t290;

    // 0x180b4d300: mov rcx, r9
    rcx = v10378;

    // 0x180b4d303: sub rcx, rdx
    rcx = t291;

    // 0x180b4d306: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8942;

    // 0x180b4d30e: add rax, rsi
    rax = v10497;

    // 0x180b4d311: sub rcx, rsi
    rcx = v10515;

    // 0x180b4d314: mov r14, qword ptr [rbp - 0xc0]
    r14 = v9842;

    // 0x180b4d31b: mov rsi, r14
    rsi = v10545;

    // 0x180b4d31e: or rsi, qword ptr [rbp - 0xc8]
    rsi = v9926;

    // 0x180b4d325: or rsi, r13
    rsi = v10211;

    // 0x180b4d32c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7934;

    // 0x180b4d333: or rsi, rdi
    rsi = v10574;

    // 0x180b4d33a: mov r8, rsi
    r8 = v10576;

    // 0x180b4d341: add rcx, rax
    rcx = v10529;

    // 0x180b4d344: mov r13, qword ptr [rbp - 0x98]
    r13 = v7512;

    // 0x180b4d35d: mov r10, qword ptr [rbp - 0x18]
    r10 = v7553;

    // 0x180b4d375: mov rax, qword ptr [rbp - 0x60]
    rax = v8462;

    // 0x180b4d380: mov r9, rax
    r9 = v10674;

    // 0x180b4d383: mov r11, rcx
    r11 = v10645;

    // 0x180b4d386: xor r11, qword ptr [rbp - 0xf0]
    r11 = t292;

    // 0x180b4d391: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8097;

    // 0x180b4d395: sub rcx, r11
    rcx = t293;

    // 0x180b4d398: mov rsi, rdx
    rsi = v10523;

    // 0x180b4d3a2: and eax, r15d
    rax = t294;

    // 0x180b4d3a5: or rax, r8
    rax = v10722;

    // 0x180b4d3ac: imul rcx, rax
    rcx = t295;

    // 0x180b4d3b0: add rcx, r11
    rcx = t296;

    // 0x180b4d3b3: mov r8, qword ptr [rbp - 0x70]
    r8 = v8481;

    // 0x180b4d3ba: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8543;

    // 0x180b4d3dc: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8110;

    // 0x180b4d3e3: imul rbx, rcx
    rbx = t297;

    // 0x180b4d3e7: sub rbx, rdx
    rbx = t298;

    // 0x180b4d3ea: mov rax, r15
    rax = v10369;

    // 0x180b4d3f1: imul rax, rbx
    rax = t299;

    // 0x180b4d3f5: add rdx, rax
    rdx = t300;

    // 0x180b4d3f8: mov r9, qword ptr [rbp - 0x68]
    r9 = v8576;

    // 0x180b4d400: sub r8, rdx
    r8 = t301;

    // 0x180b4d403: add r8, r9
    r8 = t302;

    // 0x180b4d40a: sub rcx, rdx
    rcx = t303;

    // 0x180b4d40d: add rdx, r8
    rdx = v10837;

    // 0x180b4d417: sub rcx, r8
    rcx = v10874;

    // 0x180b4d421: add r8, rax
    r8 = v10833;

    // 0x180b4d424: sub rbx, r8
    rbx = t304;

    // 0x180b4d42a: mov r11, r14
    r11 = v10545;

    // 0x180b4d42d: or al, byte ptr [rbp - 1]
    rax = t305;

    // 0x180b4d430: movzx ecx, al
    rcx = t306;

    // 0x180b4d433: mov rax, rdi
    rax = v10574;

    // 0x180b4d436: or ecx, eax
    rcx = t306;

    // 0x180b4d446: mov rdi, r12
    rdi = v10041;

    // 0x180b4d449: shr rdi, cl
    rdi = t307;

    // 0x180b4d45a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8138;

    // 0x180b4d461: imul r12, rdx
    r12 = t308;

    // 0x180b4d465: sub r12, rdi
    r12 = t309;

    // 0x180b4d468: mov r13, qword ptr [rbp - 0x38]
    r13 = v7551;

    // 0x180b4d46f: imul r12, r15
    r12 = t310;

    // 0x180b4d473: sub r13, rdi
    r13 = t311;

    // 0x180b4d476: mov rcx, r13
    rcx = v11033;

    // 0x180b4d479: sub rcx, r12
    rcx = t312;

    // 0x180b4d47c: add r12, rdi
    r12 = t313;

    // 0x180b4d491: imul rdi, rdx
    rdi = t314;

    // 0x180b4d495: sub rdi, r12
    rdi = t315;

    // 0x180b4d498: sub rdi, rcx
    rdi = v11080;

    // 0x180b4d49f: mov rdx, rax
    rdx = v10951;

    // 0x180b4d4a2: mov r10, qword ptr [rbp - 0xd0]
    r10 = v9218;

    // 0x180b4d4a9: sub r10, qword ptr [rbp - 0xb0]
    r10 = t316;

    // 0x180b4d4ba: add rsi, r10
    rsi = t317;

    // 0x180b4d4cb: imul r8, qword ptr [rbp - 0xd8]
    r8 = t318;

    // 0x180b4d4dd: add r14, r8
    r14 = t319;

    // 0x180b4d4e4: or rdx, r11
    rdx = v10938;

    // 0x180b4d4e7: mov rax, qword ptr [rbp - 0xa8]
    rax = v10901;

    // 0x180b4d4ee: mov rcx, rax
    rcx = v11153;

    // 0x180b4d4f5: mov r9, qword ptr [rbp - 0x90]
    r9 = v10882;

    // 0x180b4d4fc: add r9, rcx
    r9 = v11161;

    // 0x180b4d4ff: sub rbx, rcx
    rbx = v10928;

    // 0x180b4d502: sub rax, rcx
    rax = v11153;

    // 0x180b4d505: mov r15, qword ptr [rbp - 0xc8]
    r15 = v9926;

    // 0x180b4d510: add r9, rbx
    r9 = v11163;

    // 0x180b4d513: sub rax, rbx
    rax = v11179;

    // 0x180b4d516: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10056;

    // 0x180b4d51e: add rax, r9
    rax = v11193;

    // 0x180b4d521: mov r11, qword ptr [rbp - 0x98]
    r11 = v7512;

    // 0x180b4d52f: mov rax, qword ptr [rbp - 0xf0]
    rax = v8123;

    // 0x180b4d536: mov rbx, qword ptr [rbp - 0x60]
    rbx = v10685;

    // 0x180b4d53a: sub rax, rbx
    rax = t320;

    // 0x180b4d53d: imul rax, qword ptr [rbp - 0x78]
    rax = t321;

    // 0x180b4d542: add rax, rbx
    rax = t322;

    // 0x180b4d557: mov r9, qword ptr [rbp - 0x80]
    r9 = v8942;

    // 0x180b4d55b: mov ebx, dword ptr [rbp - 0x70]
    rbx = t306;

    // 0x180b4d55e: or ebx, r9d
    rbx = t306;

    // 0x180b4d564: and eax, ebx
    rax = t323;

    // 0x180b4d566: and eax, 1
    rax = t324;

    // 0x180b4d569: or eax, ecx
    rax = t324;

    // 0x180b4d575: imul rbx, rax
    rbx = t325;

    // 0x180b4d583: add rax, rbx
    rax = t326;

    // 0x180b4d586: imul rax, qword ptr [rbp - 0x118]
    rax = t327;

    // 0x180b4d595: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v8138;

    // 0x180b4d59c: sub rbx, r12
    rbx = t328;

    // 0x180b4d59f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11059;

    // 0x180b4d5a3: lea rax, [r12 + rcx]
    rax = v11051;

    // 0x180b4d5a7: sub rbx, rcx
    rbx = v11351;

    // 0x180b4d5aa: add rax, rdi
    rax = v11361;

    // 0x180b4d5ad: sub rbx, rdi
    rbx = v11363;

    // 0x180b4d5b5: add rbx, rax
    rbx = v11371;

    // 0x180b4d5bf: mov rax, qword ptr [rbp - 0x38]
    rax = v7551;

    // 0x180b4d5c3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10986;

    // 0x180b4d5c7: sub rax, rdi
    rax = t329;

    // 0x180b4d5ca: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10369;

    // 0x180b4d5ce: imul rcx, rax
    rcx = t330;

    // 0x180b4d5d2: sub r13, rcx
    r13 = t331;

    // 0x180b4d5d9: add rdi, rcx
    rdi = t332;

    // 0x180b4d5dc: sub rax, rcx
    rax = t333;

    // 0x180b4d5df: add rdi, r13
    rdi = v11440;

    // 0x180b4d5e2: sub rax, r13
    rax = v11448;

    // 0x180b4d5ea: add rax, rdi
    rax = v11456;

    // 0x180b4d5fe: mov r12, qword ptr [rbp - 0x88]
    r12 = v8151;

    // 0x180b4d605: mov rdi, r12
    rdi = v11497;

    // 0x180b4d613: mov r9, r12
    r9 = v11497;

    // 0x180b4d616: mov rbx, qword ptr [rbp - 0x120]
    rbx = v8164;

    // 0x180b4d61d: sub r12, rbx
    r12 = t334;

    // 0x180b4d636: add r12, rbx
    r12 = v11518;

    // 0x180b4d639: imul r12, rcx
    r12 = t335;

    // 0x180b4d63d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10645;

    // 0x180b4d641: add rcx, rdi
    rcx = v11550;

    // 0x180b4d644: add r12, rdi
    r12 = v11546;

    // 0x180b4d647: mov r13, qword ptr [rbp - 0xd8]
    r13 = v9764;

    // 0x180b4d64e: imul rcx, r13
    rcx = t336;

    // 0x180b4d652: add r9, rcx
    r9 = v11570;

    // 0x180b4d655: sub rax, rcx
    rax = t337;

    // 0x180b4d658: sub r12, rcx
    r12 = t338;

    // 0x180b4d65f: add r9, rdx
    r9 = v11574;

    // 0x180b4d662: sub r12, rdx
    r12 = v11590;

    // 0x180b4d665: sub rax, rdx
    rax = v11582;

    // 0x180b4d668: mov rcx, r15
    rcx = v11187;

    // 0x180b4d66f: add r9, r12
    r9 = v11602;

    // 0x180b4d672: sub rax, r12
    rax = v11618;

    // 0x180b4d675: mov r15, qword ptr [rbp - 0x10]
    r15 = v10056;

    // 0x180b4d67d: add rax, r9
    rax = v11632;

    // 0x180b4d687: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9218;

    // 0x180b4d68e: sub rdx, rsi
    rdx = v11673;

    // 0x180b4d69b: add rax, rdx
    rax = t339;

    // 0x180b4d69e: mov r9, qword ptr [rbp - 0xc0]
    r9 = v9842;

    // 0x180b4d6a9: sub rdx, rax
    rdx = v11675;

    // 0x180b4d6b6: add rdx, rdi
    rdx = t340;

    // 0x180b4d6b9: add r10, rbx
    r10 = t341;

    // 0x180b4d6c0: mov rbx, rcx
    rbx = v11626;

    // 0x180b4d6c3: sub r10, rsi
    r10 = v11717;

    // 0x180b4d6c6: sub r10, rax
    r10 = v11731;

    // 0x180b4d6c9: sub r10, rdx
    r10 = v11739;

    // 0x180b4d6d6: add rcx, r10
    rcx = t342;

    // 0x180b4d6d9: add rsi, qword ptr [rbp - 0xe0]
    rsi = v9199;

    // 0x180b4d6e0: add rsi, rax
    rsi = v11765;

    // 0x180b4d6e3: add rsi, rdx
    rsi = v11773;

    // 0x180b4d6f0: add rax, rsi
    rax = t343;

    // 0x180b4d6f7: add rax, rcx
    rax = v11791;

    // 0x180b4d720: add rcx, rax
    rcx = v11836;

    // 0x180b4d72a: mov rdi, qword ptr [rbp - 0x128]
    rdi = v8084;

    // 0x180b4d731: mov rax, qword ptr [rbp - 0x28]
    rax = v10113;

    // 0x180b4d738: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9505;

    // 0x180b4d73f: mov rdx, rax
    rdx = v11871;

    // 0x180b4d74f: add rcx, qword ptr [rbp - 0xb0]
    rcx = t344;

    // 0x180b4d756: mov rdx, rcx
    rdx = v11891;

    // 0x180b4d763: add rcx, rdx
    rcx = t345;

    // 0x180b4d76a: add rcx, rax
    rcx = v11903;

    // 0x180b4d77e: imul rax, r13
    rax = t346;

    // 0x180b4d782: sub r8, r14
    r8 = v11128;

    // 0x180b4d78f: add rcx, r8
    rcx = t347;

    // 0x180b4d796: sub r8, rcx
    r8 = v11940;

    // 0x180b4d799: mov rdx, rbx
    rdx = v11729;

    // 0x180b4d7a0: sub r8, rdx
    r8 = v11962;

    // 0x180b4d7ad: add rsi, r8
    rsi = t348;

    // 0x180b4d7b4: add rax, rdi
    rax = t349;

    // 0x180b4d7b7: add rax, r14
    rax = v11998;

    // 0x180b4d7ba: add rax, rcx
    rax = v12006;

    // 0x180b4d7bd: add rax, rdx
    rax = v12014;

    // 0x180b4d7c0: add rax, rsi
    rax = v12022;

    // 0x180b4d7cd: add rcx, rax
    rcx = t350;

    // 0x180b4d7d0: add rcx, qword ptr [rbp - 0x50]
    rcx = t351;

    // 0x180b4d7d4: mov r12, r11
    r12 = v11223;

    // 0x180b4d7de: pop rbp
    rbp = v7522;

    // 0x1803c8b0a: mov rsp, r12
    rsp = v12056;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10600;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10751;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11215;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11252;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7027;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11391;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7169;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11476;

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
    rax = v11654;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v12112;

    // 0x180185f4a: mov rdi, rcx
    rdi = v12098;

    // 0x180185f57: mov r15, rcx
    r15 = v12098;

    // 0x180185f5a: imul r15, r14
    r15 = t352;

    // 0x180185f5e: mov r13, r15
    r13 = v12262;

    // 0x180185f61: shr r13, 0x20
    r13 = t353;

    // 0x180185f65: mov rbx, r15
    rbx = v12262;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t354;

    // 0x180185f6c: mov r12, r13
    r12 = v12268;

    // 0x180185f6f: mov ecx, ebx
    rcx = t355;

    // 0x180185f71: shr r12, cl
    r12 = t356;

    // 0x180185f74: xor r12, r15
    r12 = t357;

    // 0x180185f77: imul r12, r14
    r12 = t358;

    // 0x180185f7b: xor r12, rdi
    r12 = t359;

    // 0x180185f7e: shl rsi, 9
    rsi = t360;

    // 0x180185f82: or rsi, r8
    rsi = t361;

    // 0x180185f97: mov ecx, ebx
    rcx = t362;

    // 0x180185f99: shr r13, cl
    r13 = t363;

    // 0x180185f9c: xor r15, r13
    r15 = t364;

    // 0x180185f9f: imul r15, r14
    r15 = t365;

    // 0x180185fa3: xor r15, rdi
    r15 = t366;

    // 0x180185fb0: imul rax, r12
    rax = t367;

    // 0x180185fbb: neg rax
    rax = t368;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t369;

    // 0x180185fd7: neg rax
    rax = t370;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t371;

    // 0x180185ff3: neg rax
    rax = t372;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t373;

    // 0x18018600f: neg rax
    rax = t374;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t375;

    // 0x18018602e: xor r8, rdi
    r8 = t376;

    // 0x180186031: xor r8, rax
    r8 = t377;

    // 0x18018603e: imul rax, r12
    rax = t378;

    // 0x180186049: sub r9, rax
    r9 = t379;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t380;
    *(uint8_t*)0x7fff001fee4e = t381;
    *(uint8_t*)0x7fff001fee4d = t382;
    *(uint8_t*)0x7fff001fee4c = t383;
    *(uint8_t*)0x7fff001fee4b = t384;
    *(uint8_t*)0x7fff001fee4a = t385;
    *(uint8_t*)0x7fff001fee49 = t386;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t387;
    *(uint8_t*)0x7fff001fee7e = t388;
    *(uint8_t*)0x7fff001fee7d = t389;
    *(uint8_t*)0x7fff001fee7c = t390;
    *(uint8_t*)0x7fff001fee7b = t391;
    *(uint8_t*)0x7fff001fee7a = t392;
    *(uint8_t*)0x7fff001fee79 = t393;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t401;
    *(uint8_t*)0x7fff001feebe = t402;
    *(uint8_t*)0x7fff001feebd = t403;
    *(uint8_t*)0x7fff001feebc = t404;
    *(uint8_t*)0x7fff001feebb = t405;
    *(uint8_t*)0x7fff001feeba = t406;
    *(uint8_t*)0x7fff001feeb9 = t407;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t408;
    *(uint8_t*)0x7fff001feec6 = t409;
    *(uint8_t*)0x7fff001feec5 = t410;
    *(uint8_t*)0x7fff001feec4 = t411;
    *(uint8_t*)0x7fff001feec3 = t412;
    *(uint8_t*)0x7fff001feec2 = t413;
    *(uint8_t*)0x7fff001feec1 = t414;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t415;
    *(uint8_t*)0x7fff001feee6 = t416;
    *(uint8_t*)0x7fff001feee5 = t417;
    *(uint8_t*)0x7fff001feee4 = t418;
    *(uint8_t*)0x7fff001feee3 = t419;
    *(uint8_t*)0x7fff001feee2 = t420;
    *(uint8_t*)0x7fff001feee1 = t421;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t422;
    *(uint8_t*)0x7fff001feefe = t423;
    *(uint8_t*)0x7fff001feefd = t424;
    *(uint8_t*)0x7fff001feefc = t425;
    *(uint8_t*)0x7fff001feefb = t426;
    *(uint8_t*)0x7fff001feefa = t427;
    *(uint8_t*)0x7fff001feef9 = t428;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t429;
    *(uint8_t*)0x7fff001fef0e = t430;
    *(uint8_t*)0x7fff001fef0d = t431;
    *(uint8_t*)0x7fff001fef0c = t432;
    *(uint8_t*)0x7fff001fef0b = t433;
    *(uint8_t*)0x7fff001fef0a = t434;
    *(uint8_t*)0x7fff001fef09 = t435;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t436;
    *(uint8_t*)0x7fff001fef36 = t437;
    *(uint8_t*)0x7fff001fef35 = t438;
    *(uint8_t*)0x7fff001fef34 = t439;
    *(uint8_t*)0x7fff001fef33 = t440;
    *(uint8_t*)0x7fff001fef32 = t441;
    *(uint8_t*)0x7fff001fef31 = t442;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t443;
    *(uint8_t*)0x7fff001fef66 = t444;
    *(uint8_t*)0x7fff001fef65 = t445;
    *(uint8_t*)0x7fff001fef64 = t446;
    *(uint8_t*)0x7fff001fef63 = t447;
    *(uint8_t*)0x7fff001fef62 = t448;
    *(uint8_t*)0x7fff001fef61 = t449;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t450;
    *(uint8_t*)0x7fff001fef7e = t451;
    *(uint8_t*)0x7fff001fef7d = t452;
    *(uint8_t*)0x7fff001fef7c = t453;
    *(uint8_t*)0x7fff001fef7b = t454;
    *(uint8_t*)0x7fff001fef7a = t455;
    *(uint8_t*)0x7fff001fef79 = t456;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t457;
    *(uint8_t*)0x7fff001fefbe = t458;
    *(uint8_t*)0x7fff001fefbd = t459;
    *(uint8_t*)0x7fff001fefbc = t460;
    *(uint8_t*)0x7fff001fefbb = t461;
    *(uint8_t*)0x7fff001fefba = t462;
    *(uint8_t*)0x7fff001fefb9 = t463;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180405407: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812ddf6f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812ddf80: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809c8be9: push rbp
    *(uint8_t*)0x7fff001fee37 = t457;
    *(uint8_t*)0x7fff001fee36 = t458;
    *(uint8_t*)0x7fff001fee35 = t459;
    *(uint8_t*)0x7fff001fee34 = t460;
    *(uint8_t*)0x7fff001fee33 = t461;
    *(uint8_t*)0x7fff001fee32 = t462;
    *(uint8_t*)0x7fff001fee31 = t463;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809c8c04: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v2794;

    // 0x1809c8c1f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8135de8785e7e13;

    // 0x1809c8c25: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2826;

    // 0x1809c8c36: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8135de8785e7e14;

    // 0x1809c8c5b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2871;

    // 0x1809c8c62: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2892;

    // 0x1809c8ca0: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x1809c8caa: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1809c8d43: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2984;

    // 0x1809c8dca: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809c8e15: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3403;

    // 0x1809c8e1d: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t464;
    *(uint8_t*)0x7fff001fed3e = t465;
    *(uint8_t*)0x7fff001fed3d = t466;
    *(uint8_t*)0x7fff001fed3c = t467;
    *(uint8_t*)0x7fff001fed3b = t468;
    *(uint8_t*)0x7fff001fed3a = t469;
    *(uint8_t*)0x7fff001fed39 = t470;
    *(uint64_t*)0x7fff001fed38 = v3416;

    // 0x1809c8e28: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3429;

    // 0x1809c8e33: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t471;
    *(uint8_t*)0x7fff001fed46 = t472;
    *(uint8_t*)0x7fff001fed45 = t473;
    *(uint8_t*)0x7fff001fed44 = t474;
    *(uint8_t*)0x7fff001fed43 = t475;
    *(uint8_t*)0x7fff001fed42 = t476;
    *(uint8_t*)0x7fff001fed41 = t477;
    *(uint64_t*)0x7fff001fed40 = v3442;

    // 0x1809c8e41: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t478;
    *(uint8_t*)0x7fff001fede6 = t479;
    *(uint8_t*)0x7fff001fede5 = t480;
    *(uint8_t*)0x7fff001fede4 = t481;
    *(uint8_t*)0x7fff001fede3 = t482;
    *(uint8_t*)0x7fff001fede2 = t483;
    *(uint8_t*)0x7fff001fede1 = t484;
    *(uint64_t*)0x7fff001fede0 = v3455;

    // 0x1809c8e4c: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t485;
    *(uint8_t*)0x7fff001fedbe = t486;
    *(uint8_t*)0x7fff001fedbd = t487;
    *(uint8_t*)0x7fff001fedbc = t488;
    *(uint8_t*)0x7fff001fedbb = t489;
    *(uint8_t*)0x7fff001fedba = t490;
    *(uint8_t*)0x7fff001fedb9 = t491;
    *(uint64_t*)0x7fff001fedb8 = v3468;

    // 0x1809c8e57: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t492;
    *(uint8_t*)0x7fff001feda6 = t493;
    *(uint8_t*)0x7fff001feda5 = t494;
    *(uint8_t*)0x7fff001feda4 = t495;
    *(uint8_t*)0x7fff001feda3 = t496;
    *(uint8_t*)0x7fff001feda2 = t497;
    *(uint8_t*)0x7fff001feda1 = t498;
    *(uint64_t*)0x7fff001feda0 = v3481;

    // 0x1809c8e65: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t499;
    *(uint8_t*)0x7fff001fedae = t500;
    *(uint8_t*)0x7fff001fedad = t501;
    *(uint8_t*)0x7fff001fedac = t502;
    *(uint8_t*)0x7fff001fedab = t503;
    *(uint8_t*)0x7fff001fedaa = t504;
    *(uint8_t*)0x7fff001feda9 = t505;
    *(uint64_t*)0x7fff001feda8 = v3494;

    // 0x1809c8e73: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t506;
    *(uint8_t*)0x7fff001fed4e = t507;
    *(uint8_t*)0x7fff001fed4d = t508;
    *(uint8_t*)0x7fff001fed4c = t509;
    *(uint8_t*)0x7fff001fed4b = t510;
    *(uint8_t*)0x7fff001fed4a = t511;
    *(uint8_t*)0x7fff001fed49 = t512;
    *(uint64_t*)0x7fff001fed48 = v3507;

    // 0x1809c8e82: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3522;

    // 0x1809c8e8d: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3535;

    // 0x1809c8e98: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2856;

    // 0x1809c8f12: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v3569;

    // 0x1809c8fa2: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5724729100273fb8;

    // 0x1809c90ef: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb1d7ec52824b30aa;

    // 0x1809c9100: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4255;

    // 0x1809c9141: imul ecx, edx
    *(bytes<0>*)<sym> = t513;

    // 0x1809c9144: add eax, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x1809c9146: add eax, 0xabd49b40
    *(bytes<0>*)<sym> = t515;

    // 0x1809c914b: shr eax, 0x1f
    *(bytes<0>*)<sym> = t516;

    // 0x1809c914e: mov ebx, edx
    *(bytes<0>*)<sym> = t517;

    // 0x1809c9150: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t518;

    // 0x1809c915c: mov eax, edx
    *(bytes<0>*)<sym> = t517;

    // 0x1809c9189: mov ecx, esi
    *(bytes<0>*)<sym> = t519;

    // 0x1809c91b4: mov ecx, esi
    *(bytes<0>*)<sym> = t520;

    // 0x1809c91ea: mov ecx, esi
    *(bytes<0>*)<sym> = t521;

    // 0x1809c9233: mov ecx, esi
    *(bytes<0>*)<sym> = t522;

    // 0x1809c9257: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v4692;

    // 0x1809c9329: movzx edi, r8b
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x1809c933a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t525;
    *(uint8_t*)0x7fff001fed7e = t526;
    *(uint8_t*)0x7fff001fed7d = t527;
    *(uint8_t*)0x7fff001fed7c = t528;
    *(uint8_t*)0x7fff001fed7b = t529;
    *(uint8_t*)0x7fff001fed7a = t530;
    *(uint8_t*)0x7fff001fed79 = t531;
    *(uint64_t*)0x7fff001fed78 = v4956;

    // 0x1809c9345: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t532;
    *(uint8_t*)0x7fff001fed86 = t533;
    *(uint8_t*)0x7fff001fed85 = t534;
    *(uint8_t*)0x7fff001fed84 = t535;
    *(uint8_t*)0x7fff001fed83 = t536;
    *(uint8_t*)0x7fff001fed82 = t537;
    *(uint8_t*)0x7fff001fed81 = t538;
    *(uint64_t*)0x7fff001fed80 = v4973;

    // 0x1809c9394: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1727553d63dd12f0;

    // 0x1809c93cf: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5133;

    // 0x1809c9404: mov ecx, esi
    *(bytes<0>*)<sym> = t539;

    // 0x1809c9419: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5220;

    // 0x1809c944d: mov ecx, esi
    *(bytes<0>*)<sym> = t540;

    // 0x1809c9478: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5322;

    // 0x1809c9491: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5360;

    // 0x1809c94be: mov ecx, esi
    *(bytes<0>*)<sym> = t541;

    // 0x1809c94e0: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v5454;

    // 0x1809c9517: mov ecx, esi
    *(bytes<0>*)<sym> = t542;

    // 0x1809c9534: cmp r11, rcx
    *(bytes<0>*)<sym> = t543;

    // 0x1809c953b: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v5572;

    // 0x1809c9568: mov ecx, esi
    *(bytes<0>*)<sym> = t544;

    // 0x1809c9579: and edi, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x1809c957c: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t546;
    *(uint8_t*)0x7fff001fee16 = t547;
    *(uint8_t*)0x7fff001fee15 = t548;
    *(uint8_t*)0x7fff001fee14 = t549;
    *(uint8_t*)0x7fff001fee13 = t550;
    *(uint8_t*)0x7fff001fee12 = t551;
    *(uint8_t*)0x7fff001fee11 = t552;
    *(uint64_t*)0x7fff001fee10 = v5639;

    // 0x1809c958a: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t553;
    *(uint8_t*)0x7fff001fed96 = t554;
    *(uint8_t*)0x7fff001fed95 = t555;
    *(uint8_t*)0x7fff001fed94 = t556;
    *(uint8_t*)0x7fff001fed93 = t557;
    *(uint8_t*)0x7fff001fed92 = t558;
    *(uint8_t*)0x7fff001fed91 = t559;
    *(uint64_t*)0x7fff001fed90 = v5668;

    // 0x1809c9672: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t560;
    *(uint8_t*)0x7fff001fed9e = t561;
    *(uint8_t*)0x7fff001fed9d = t562;
    *(uint8_t*)0x7fff001fed9c = t563;
    *(uint8_t*)0x7fff001fed9b = t564;
    *(uint8_t*)0x7fff001fed9a = t565;
    *(uint8_t*)0x7fff001fed99 = t566;
    *(uint64_t*)0x7fff001fed98 = v5930;

    // 0x1809c967c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5949;

    // 0x1809c969a: mov dword ptr [rbp - 0x6c], eax
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1809c96a0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5986;

    // 0x1809c9705: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe9e103cafd4dfeab;

    // 0x1809c97b8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t567;
    *(uint8_t*)0x7fff001fedee = t568;
    *(uint8_t*)0x7fff001feded = t569;
    *(uint8_t*)0x7fff001fedec = t570;
    *(uint8_t*)0x7fff001fedeb = t571;
    *(uint8_t*)0x7fff001fedea = t572;
    *(uint8_t*)0x7fff001fede9 = t573;
    *(uint64_t*)0x7fff001fede8 = v6332;

    // 0x1809c97f7: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v6124;

    // 0x1809c980b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6330;

    // 0x1809c981e: mov edx, edi
    *(bytes<0>*)<sym> = t574;

    // 0x1809c9820: and edx, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x1809c9822: lea eax, [rdi + 0x21f8]
    *(bytes<0>*)<sym> = t576;

    // 0x1809c9828: and eax, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x1809c9834: mov edi, esi
    *(bytes<0>*)<sym> = t578;

    // 0x1809c9836: and edi, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x1809c9838: cmp eax, edx
    *(bytes<0>*)<sym> = t580;

    // 0x1809c983a: adc esi, 0
    *(bytes<0>*)<sym> = t581;

    // 0x1809c983d: and ecx, esi
    *(bytes<0>*)<sym> = t582;

    // 0x1809c984a: cmp ecx, edi
    *(bytes<0>*)<sym> = t583;

    // 0x1809c9850: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = t584;
    *(uint8_t*)0x7fff001fee46 = t585;
    *(uint8_t*)0x7fff001fee45 = t586;
    *(uint8_t*)0x7fff001fee44 = t587;
    *(uint8_t*)0x7fff001fee43 = t588;
    *(uint8_t*)0x7fff001fee42 = t589;
    *(uint8_t*)0x7fff001fee41 = t590;
    *(uint64_t*)0x7fff001fee40 = v6340;

    // 0x1809c9853: mov qword ptr [rdx + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t591;
    *(uint8_t*)0x7fff001feebe = t592;
    *(uint8_t*)0x7fff001feebd = t593;
    *(uint8_t*)0x7fff001feebc = t594;
    *(uint8_t*)0x7fff001feebb = t595;
    *(uint8_t*)0x7fff001feeba = t596;
    *(uint8_t*)0x7fff001feeb9 = t597;
    *(uint64_t*)0x7fff001feeb8 = v6473;

    // 0x1809c9869: movzx eax, r8w
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x1809c9877: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t600;
    *(uint8_t*)0x7fff001fedf6 = t601;
    *(uint8_t*)0x7fff001fedf5 = t602;
    *(uint8_t*)0x7fff001fedf4 = t603;
    *(uint8_t*)0x7fff001fedf3 = t604;
    *(uint8_t*)0x7fff001fedf2 = t605;
    *(uint8_t*)0x7fff001fedf1 = t606;
    *(uint64_t*)0x7fff001fedf0 = v6635;

    // 0x1809c9889: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v6668;

    // 0x1809c9897: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6695;

    // 0x1809c98a9: mov qword ptr [rdx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t607;
    *(uint8_t*)0x7fff001feec6 = t608;
    *(uint8_t*)0x7fff001feec5 = t609;
    *(uint8_t*)0x7fff001feec4 = t610;
    *(uint8_t*)0x7fff001feec3 = t611;
    *(uint8_t*)0x7fff001feec2 = t612;
    *(uint8_t*)0x7fff001feec1 = t613;
    *(uint64_t*)0x7fff001feec0 = v6727;

    // 0x1809c98b9: movzx r8d, al
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x1809c9912: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t616;
    *(uint8_t*)0x7fff001fee0e = t617;
    *(uint8_t*)0x7fff001fee0d = t618;
    *(uint8_t*)0x7fff001fee0c = t619;
    *(uint8_t*)0x7fff001fee0b = t620;
    *(uint8_t*)0x7fff001fee0a = t621;
    *(uint8_t*)0x7fff001fee09 = t622;
    *(uint64_t*)0x7fff001fee08 = v6834;

    // 0x1809c9928: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t623;
    *(uint8_t*)0x7fff001fede6 = t624;
    *(uint8_t*)0x7fff001fede5 = t625;
    *(uint8_t*)0x7fff001fede4 = t626;
    *(uint8_t*)0x7fff001fede3 = t627;
    *(uint8_t*)0x7fff001fede2 = t628;
    *(uint8_t*)0x7fff001fede1 = t629;
    *(uint64_t*)0x7fff001fede0 = v6855;

    // 0x1809c99e4: mov qword ptr [r9 + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t630;
    *(uint8_t*)0x7fff001feefe = t631;
    *(uint8_t*)0x7fff001feefd = t632;
    *(uint8_t*)0x7fff001feefc = t633;
    *(uint8_t*)0x7fff001feefb = t634;
    *(uint8_t*)0x7fff001feefa = t635;
    *(uint8_t*)0x7fff001feef9 = t636;
    *(uint64_t*)0x7fff001feef8 = v7027;

    // 0x1809c9a2e: mov qword ptr [r9 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t637;
    *(uint8_t*)0x7fff001fef0e = t638;
    *(uint8_t*)0x7fff001fef0d = t639;
    *(uint8_t*)0x7fff001fef0c = t640;
    *(uint8_t*)0x7fff001fef0b = t641;
    *(uint8_t*)0x7fff001fef0a = t642;
    *(uint8_t*)0x7fff001fef09 = t643;
    *(uint64_t*)0x7fff001fef08 = v7134;

    // 0x1809c9a4b: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t644;
    *(uint8_t*)0x7fff001fef36 = t645;
    *(uint8_t*)0x7fff001fef35 = t646;
    *(uint8_t*)0x7fff001fef34 = t647;
    *(uint8_t*)0x7fff001fef33 = t648;
    *(uint8_t*)0x7fff001fef32 = t649;
    *(uint8_t*)0x7fff001fef31 = t650;
    *(uint64_t*)0x7fff001fef30 = v7169;

    // 0x1809c9a93: mov qword ptr [r9 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v7231;

    // 0x1809c9af5: mov qword ptr [r9 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t651;
    *(uint8_t*)0x7fff001fefde = t652;
    *(uint8_t*)0x7fff001fefdd = t653;
    *(uint8_t*)0x7fff001fefdc = t654;
    *(uint8_t*)0x7fff001fefdb = t655;
    *(uint8_t*)0x7fff001fefda = t656;
    *(uint8_t*)0x7fff001fefd9 = t657;
    *(uint64_t*)0x7fff001fefd8 = v7341;

    // 0x1809c9b17: mov qword ptr [r9 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v7368;

    // 0x1809c9b4e: mov qword ptr [r9 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7425;

    // 0x180b4c9dc: push rbp
    *(uint8_t*)0x7fff001fee37 = t658;
    *(uint8_t*)0x7fff001fee36 = t659;
    *(uint8_t*)0x7fff001fee35 = t660;
    *(uint8_t*)0x7fff001fee34 = t661;
    *(uint8_t*)0x7fff001fee33 = t662;
    *(uint8_t*)0x7fff001fee32 = t663;
    *(uint8_t*)0x7fff001fee31 = t664;
    *(uint64_t*)0x7fff001fee30 = v7522;

    // 0x180b4ca0c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7553;

    // 0x180b4ca1d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v7549;

    // 0x180b4ca45: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v7512;

    // 0x180b4cadf: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7717;

    // 0x180b4cb38: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1e22c1d43e1d1b1;

    // 0x180b4cb45: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7934;

    // 0x180b4cb5e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xdef21f566405d85b;

    // 0x180b4cb61: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180b4cb71: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xdef21f566405d85c;

    // 0x180b4cb77: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7989;

    // 0x180b4cb9b: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t665;
    *(uint8_t*)0x7fff001fed86 = t666;
    *(uint8_t*)0x7fff001fed85 = t667;
    *(uint8_t*)0x7fff001fed84 = t668;
    *(uint8_t*)0x7fff001fed83 = t669;
    *(uint8_t*)0x7fff001fed82 = t670;
    *(uint8_t*)0x7fff001fed81 = t671;
    *(uint64_t*)0x7fff001fed80 = v8046;

    // 0x180b4cbad: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t672;
    *(uint8_t*)0x7fff001fedde = t673;
    *(uint8_t*)0x7fff001feddd = t674;
    *(uint8_t*)0x7fff001feddc = t675;
    *(uint8_t*)0x7fff001feddb = t676;
    *(uint8_t*)0x7fff001fedda = t677;
    *(uint8_t*)0x7fff001fedd9 = t678;
    *(uint64_t*)0x7fff001fedd8 = v8071;

    // 0x180b4cbb5: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v8084;

    // 0x180b4cbc0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t679;
    *(uint8_t*)0x7fff001fedbe = t680;
    *(uint8_t*)0x7fff001fedbd = t681;
    *(uint8_t*)0x7fff001fedbc = t682;
    *(uint8_t*)0x7fff001fedbb = t683;
    *(uint8_t*)0x7fff001fedba = t684;
    *(uint8_t*)0x7fff001fedb9 = t685;
    *(uint64_t*)0x7fff001fedb8 = v8097;

    // 0x180b4cbcb: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t686;
    *(uint8_t*)0x7fff001fed8e = t687;
    *(uint8_t*)0x7fff001fed8d = t688;
    *(uint8_t*)0x7fff001fed8c = t689;
    *(uint8_t*)0x7fff001fed8b = t690;
    *(uint8_t*)0x7fff001fed8a = t691;
    *(uint8_t*)0x7fff001fed89 = t692;
    *(uint64_t*)0x7fff001fed88 = v8110;

    // 0x180b4cbd9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t693;
    *(uint8_t*)0x7fff001fed46 = t694;
    *(uint8_t*)0x7fff001fed45 = t695;
    *(uint8_t*)0x7fff001fed44 = t696;
    *(uint8_t*)0x7fff001fed43 = t697;
    *(uint8_t*)0x7fff001fed42 = t698;
    *(uint8_t*)0x7fff001fed41 = t699;
    *(uint64_t*)0x7fff001fed40 = v8123;

    // 0x180b4cbee: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t700;
    *(uint8_t*)0x7fff001fed4e = t701;
    *(uint8_t*)0x7fff001fed4d = t702;
    *(uint8_t*)0x7fff001fed4c = t703;
    *(uint8_t*)0x7fff001fed4b = t704;
    *(uint8_t*)0x7fff001fed4a = t705;
    *(uint8_t*)0x7fff001fed49 = t706;
    *(uint64_t*)0x7fff001fed48 = v8138;

    // 0x180b4cbfc: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8151;

    // 0x180b4cc0a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t707;
    *(uint8_t*)0x7fff001fed16 = t708;
    *(uint8_t*)0x7fff001fed15 = t709;
    *(uint8_t*)0x7fff001fed14 = t710;
    *(uint8_t*)0x7fff001fed13 = t711;
    *(uint8_t*)0x7fff001fed12 = t712;
    *(uint8_t*)0x7fff001fed11 = t713;
    *(uint64_t*)0x7fff001fed10 = v8164;

    // 0x180b4cc18: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xef;
    *(uint8_t*)0x7fff001fed3e = 0x5f;
    *(uint8_t*)0x7fff001fed3d = 0xa4;
    *(uint8_t*)0x7fff001fed3c = 0xdd;
    *(uint8_t*)0x7fff001fed3b = 0xb3;
    *(uint8_t*)0x7fff001fed3a = 0x69;
    *(uint8_t*)0x7fff001fed39 = 0x25;
    *(uint64_t*)0x7fff001fed38 = v8177;

    // 0x180b4cc55: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xffffff0000000400;

    // 0x180b4cc64: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8250;

    // 0x180b4cc6b: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v8268;

    // 0x180b4cc94: cmp r15, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b4cc9c: cmp r9, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180b4ccb1: cmp r11, r9
    *(bytes<0>*)<sym> = 0x400;

    // 0x180b4ccc3: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v7551;

    // 0x180b4ccd3: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8462;

    // 0x180b4ccda: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint64_t*)0x7fff001fedc0 = v8481;

    // 0x180b4cce1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xffffff0000000400;

    // 0x180b4cce8: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8514;

    // 0x180b4ccef: cmp r9, 1
    *(bytes<0>*)<sym> = 0xfffffffbff;

    // 0x180b4ccf8: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v8543;

    // 0x180b4cd0a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v8576;

    // 0x180b4ce30: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8942;

    // 0x180b4ce43: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8962;

    // 0x180b4ce6e: mov ecx, esi
    *(bytes<0>*)<sym> = t714;

    // 0x180b4ce9a: mov ecx, esi
    *(bytes<0>*)<sym> = t715;

    // 0x180b4cec7: mov ecx, esi
    *(bytes<0>*)<sym> = t716;

    // 0x180b4ceed: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9165;

    // 0x180b4cf0b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t717;
    *(uint8_t*)0x7fff001fed56 = t718;
    *(uint8_t*)0x7fff001fed55 = t719;
    *(uint8_t*)0x7fff001fed54 = t720;
    *(uint8_t*)0x7fff001fed53 = t721;
    *(uint8_t*)0x7fff001fed52 = t722;
    *(uint8_t*)0x7fff001fed51 = t723;
    *(uint64_t*)0x7fff001fed50 = v9199;

    // 0x180b4cf18: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t724;
    *(uint8_t*)0x7fff001fed66 = t725;
    *(uint8_t*)0x7fff001fed65 = t726;
    *(uint8_t*)0x7fff001fed64 = t727;
    *(uint8_t*)0x7fff001fed63 = t728;
    *(uint8_t*)0x7fff001fed62 = t729;
    *(uint8_t*)0x7fff001fed61 = t730;
    *(uint64_t*)0x7fff001fed60 = v9218;

    // 0x180b4cf34: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9262;

    // 0x180b4cf5c: mov ecx, esi
    *(bytes<0>*)<sym> = t731;

    // 0x180b4cf78: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t732;
    *(uint8_t*)0x7fff001fedee = t733;
    *(uint8_t*)0x7fff001feded = t734;
    *(uint8_t*)0x7fff001fedec = t735;
    *(uint8_t*)0x7fff001fedeb = t736;
    *(uint8_t*)0x7fff001fedea = t737;
    *(uint8_t*)0x7fff001fede9 = t738;
    *(uint64_t*)0x7fff001fede8 = v9340;

    // 0x180b4cfa4: mov ecx, esi
    *(bytes<0>*)<sym> = t739;

    // 0x180b4cfc0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t740;
    *(uint8_t*)0x7fff001fedf6 = t741;
    *(uint8_t*)0x7fff001fedf5 = t742;
    *(uint8_t*)0x7fff001fedf4 = t743;
    *(uint8_t*)0x7fff001fedf3 = t744;
    *(uint8_t*)0x7fff001fedf2 = t745;
    *(uint8_t*)0x7fff001fedf1 = t746;
    *(uint64_t*)0x7fff001fedf0 = v9430;

    // 0x180b4cffd: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x16;
    *(uint8_t*)0x7fff001fee06 = 0x47;
    *(uint8_t*)0x7fff001fee05 = 0xb6;
    *(uint8_t*)0x7fff001fee04 = 0x8d;
    *(uint8_t*)0x7fff001fee03 = 0x4f;
    *(uint8_t*)0x7fff001fee02 = 0xc6;
    *(uint8_t*)0x7fff001fee01 = 0xe1;
    *(uint64_t*)0x7fff001fee00 = v9505;

    // 0x180b4d0c2: mov ebx, r14d
    *(bytes<0>*)<sym> = t747;

    // 0x180b4d0c8: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t748;
    *(uint8_t*)0x7fff001fee2f = t748;

    // 0x180b4d0ce: movzx esi, bl
    *(bytes<0>*)<sym> = t748;
    *(bytes<0>*)<sym> = t749;

    // 0x180b4d0d1: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t750;
    *(uint8_t*)0x7fff001fed5e = t751;
    *(uint8_t*)0x7fff001fed5d = t752;
    *(uint8_t*)0x7fff001fed5c = t753;
    *(uint8_t*)0x7fff001fed5b = t754;
    *(uint8_t*)0x7fff001fed5a = t755;
    *(uint8_t*)0x7fff001fed59 = t756;
    *(uint64_t*)0x7fff001fed58 = v9764;

    // 0x180b4d118: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9842;

    // 0x180b4d12f: mov dword ptr [rbp - 0xb4], ebx
    *(uint8_t*)0x7fff001fed7f = 0x2;
    *(uint8_t*)0x7fff001fed7e = 0xcd;
    *(uint8_t*)0x7fff001fed7d = 0xa4;
    *(uint8_t*)0x7fff001fed7c = 0x94;
    *(uint32_t*)0x7fff001fed7c = 0x2cda494;

    // 0x180b4d13a: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9879;

    // 0x180b4d15d: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9926;

    // 0x180b4d1b7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xef2b89de3f26fec3;

    // 0x180b4d215: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0xab;
    *(uint8_t*)0x7fff001fee0e = 0x8d;
    *(uint8_t*)0x7fff001fee0d = 0xec;
    *(uint8_t*)0x7fff001fee0c = 0xe7;
    *(uint8_t*)0x7fff001fee0b = 0xd7;
    *(uint8_t*)0x7fff001fee0a = 0x5d;
    *(uint8_t*)0x7fff001fee09 = 0x7a;
    *(uint64_t*)0x7fff001fee08 = v10113;

    // 0x180b4d253: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10056;

    // 0x180b4d25d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t757;
    *(uint8_t*)0x7fff001fede6 = t758;
    *(uint8_t*)0x7fff001fede5 = t759;
    *(uint8_t*)0x7fff001fede4 = t760;
    *(uint8_t*)0x7fff001fede3 = t761;
    *(uint8_t*)0x7fff001fede2 = t762;
    *(uint8_t*)0x7fff001fede1 = t763;
    *(uint64_t*)0x7fff001fede0 = v10224;

    // 0x180b4d261: mov edx, r12d
    *(bytes<0>*)<sym> = t764;

    // 0x180b4d280: cmp rdx, rcx
    *(bytes<0>*)<sym> = t765;

    // 0x180b4d287: cmp rdx, rax
    *(bytes<0>*)<sym> = t766;

    // 0x180b4d28a: sbb esi, 0
    *(bytes<0>*)<sym> = t767;

    // 0x180b4d2b2: and r15d, edx
    *(bytes<0>*)<sym> = t768;

    // 0x180b4d2df: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x400;

    // 0x180b4d2e6: cmp rdi, rsi
    *(bytes<0>*)<sym> = v10427;

    // 0x180b4d328: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10556;

    // 0x180b4d33d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10576;

    // 0x180b4d34b: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t769;
    *(uint8_t*)0x7fff001fee46 = t770;
    *(uint8_t*)0x7fff001fee45 = t771;
    *(uint8_t*)0x7fff001fee44 = t772;
    *(uint8_t*)0x7fff001fee43 = t773;
    *(uint8_t*)0x7fff001fee42 = t774;
    *(uint8_t*)0x7fff001fee41 = t775;
    *(uint64_t*)0x7fff001fee40 = v10232;

    // 0x180b4d34f: mov qword ptr [r13 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t776;
    *(uint8_t*)0x7fff001fee7e = t777;
    *(uint8_t*)0x7fff001fee7d = t778;
    *(uint8_t*)0x7fff001fee7c = t779;
    *(uint8_t*)0x7fff001fee7b = t780;
    *(uint8_t*)0x7fff001fee7a = t781;
    *(uint8_t*)0x7fff001fee79 = t782;
    *(uint64_t*)0x7fff001fee78 = v10600;

    // 0x180b4d371: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x5c;
    *(uint8_t*)0x7fff001fedee = 0x5;
    *(uint8_t*)0x7fff001feded = 0xfa;
    *(uint8_t*)0x7fff001fedec = 0xc2;
    *(uint8_t*)0x7fff001fedeb = 0x79;
    *(uint8_t*)0x7fff001fedea = 0xc0;
    *(uint8_t*)0x7fff001fede9 = 0x37;
    *(uint64_t*)0x7fff001fede8 = v10645;

    // 0x180b4d38d: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t783;
    *(uint8_t*)0x7fff001fedd6 = t784;
    *(uint8_t*)0x7fff001fedd5 = t785;
    *(uint8_t*)0x7fff001fedd4 = t786;
    *(uint8_t*)0x7fff001fedd3 = t787;
    *(uint8_t*)0x7fff001fedd2 = t788;
    *(uint8_t*)0x7fff001fedd1 = t789;
    *(uint64_t*)0x7fff001fedd0 = v10685;

    // 0x180b4d3a2: and eax, r15d
    *(bytes<0>*)<sym> = t790;

    // 0x180b4d3a8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t791;
    *(uint8_t*)0x7fff001fedbe = t792;
    *(uint8_t*)0x7fff001fedbd = t793;
    *(uint8_t*)0x7fff001fedbc = t794;
    *(uint8_t*)0x7fff001fedbb = t795;
    *(uint8_t*)0x7fff001fedba = t796;
    *(uint8_t*)0x7fff001fedb9 = t797;
    *(uint64_t*)0x7fff001fedb8 = v10729;

    // 0x180b4d3b7: cmp r9, r8
    *(bytes<0>*)<sym> = 0x27;

    // 0x180b4d3c7: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t798;
    *(uint8_t*)0x7fff001feebe = t799;
    *(uint8_t*)0x7fff001feebd = t800;
    *(uint8_t*)0x7fff001feebc = t801;
    *(uint8_t*)0x7fff001feebb = t802;
    *(uint8_t*)0x7fff001feeba = t803;
    *(uint8_t*)0x7fff001feeb9 = t804;
    *(uint64_t*)0x7fff001feeb8 = v10751;

    // 0x180b4d3ed: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t805;
    *(uint8_t*)0x7fff001fee16 = t806;
    *(uint8_t*)0x7fff001fee15 = t807;
    *(uint8_t*)0x7fff001fee14 = t808;
    *(uint8_t*)0x7fff001fee13 = t809;
    *(uint8_t*)0x7fff001fee12 = t810;
    *(uint8_t*)0x7fff001fee11 = t811;
    *(uint64_t*)0x7fff001fee10 = v10369;

    // 0x180b4d410: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t812;
    *(uint8_t*)0x7fff001feda6 = t813;
    *(uint8_t*)0x7fff001feda5 = t814;
    *(uint8_t*)0x7fff001feda4 = t815;
    *(uint8_t*)0x7fff001feda3 = t816;
    *(uint8_t*)0x7fff001feda2 = t817;
    *(uint8_t*)0x7fff001feda1 = t818;
    *(uint64_t*)0x7fff001feda0 = v10882;

    // 0x180b4d41a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t819;
    *(uint8_t*)0x7fff001fed8e = t820;
    *(uint8_t*)0x7fff001fed8d = t821;
    *(uint8_t*)0x7fff001fed8c = t822;
    *(uint8_t*)0x7fff001fed8b = t823;
    *(uint8_t*)0x7fff001fed8a = t824;
    *(uint8_t*)0x7fff001fed89 = t825;
    *(uint64_t*)0x7fff001fed88 = v10901;

    // 0x180b4d430: movzx ecx, al
    *(bytes<0>*)<sym> = t748;
    *(bytes<0>*)<sym> = t826;

    // 0x180b4d438: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = t827;
    *(uint8_t*)0x7fff001fedc2 = t828;
    *(uint8_t*)0x7fff001fedc1 = t829;
    *(uint32_t*)0x7fff001fedc0 = v10948;

    // 0x180b4d44c: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t830;
    *(uint8_t*)0x7fff001fee1e = t831;
    *(uint8_t*)0x7fff001fee1d = t832;
    *(uint8_t*)0x7fff001fee1c = t833;
    *(uint8_t*)0x7fff001fee1b = t834;
    *(uint8_t*)0x7fff001fee1a = t835;
    *(uint8_t*)0x7fff001fee19 = t836;
    *(uint64_t*)0x7fff001fee18 = v10986;

    // 0x180b4d483: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11059;

    // 0x180b4d528: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t837;
    *(uint8_t*)0x7fff001feec6 = t838;
    *(uint8_t*)0x7fff001feec5 = t839;
    *(uint8_t*)0x7fff001feec4 = t840;
    *(uint8_t*)0x7fff001feec3 = t841;
    *(uint8_t*)0x7fff001feec2 = t842;
    *(uint8_t*)0x7fff001feec1 = t843;
    *(uint64_t*)0x7fff001feec0 = v11215;

    // 0x180b4d545: mov qword ptr [r11 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t844;
    *(uint8_t*)0x7fff001feee6 = t845;
    *(uint8_t*)0x7fff001feee5 = t846;
    *(uint8_t*)0x7fff001feee4 = t847;
    *(uint8_t*)0x7fff001feee3 = t848;
    *(uint8_t*)0x7fff001feee2 = t849;
    *(uint8_t*)0x7fff001feee1 = t850;
    *(uint64_t*)0x7fff001feee0 = v11252;

    // 0x180b4d564: and eax, ebx
    *(bytes<0>*)<sym> = t851;

    // 0x180b4d566: and eax, 1
    *(bytes<0>*)<sym> = t852;

    // 0x180b4d58e: mov qword ptr [r11 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t853;
    *(uint8_t*)0x7fff001fef06 = t854;
    *(uint8_t*)0x7fff001fef05 = t855;
    *(uint8_t*)0x7fff001fef04 = t856;
    *(uint8_t*)0x7fff001fef03 = t857;
    *(uint8_t*)0x7fff001fef02 = t858;
    *(uint8_t*)0x7fff001fef01 = t859;
    *(uint64_t*)0x7fff001fef00 = v11334;

    // 0x180b4d5b8: mov qword ptr [r11 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t860;
    *(uint8_t*)0x7fff001fef0e = t861;
    *(uint8_t*)0x7fff001fef0d = t862;
    *(uint8_t*)0x7fff001fef0c = t863;
    *(uint8_t*)0x7fff001fef0b = t864;
    *(uint8_t*)0x7fff001fef0a = t865;
    *(uint8_t*)0x7fff001fef09 = t866;
    *(uint64_t*)0x7fff001fef08 = v11391;

    // 0x180b4d5ed: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t867;
    *(uint8_t*)0x7fff001fef3e = t868;
    *(uint8_t*)0x7fff001fef3d = t869;
    *(uint8_t*)0x7fff001fef3c = t870;
    *(uint8_t*)0x7fff001fef3b = t871;
    *(uint8_t*)0x7fff001fef3a = t872;
    *(uint8_t*)0x7fff001fef39 = t873;
    *(uint64_t*)0x7fff001fef38 = v11476;

    // 0x180b4d680: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t874;
    *(uint8_t*)0x7fff001fefb6 = t875;
    *(uint8_t*)0x7fff001fefb5 = t876;
    *(uint8_t*)0x7fff001fefb4 = t877;
    *(uint8_t*)0x7fff001fefb3 = t878;
    *(uint8_t*)0x7fff001fefb2 = t879;
    *(uint8_t*)0x7fff001fefb1 = t880;
    *(uint64_t*)0x7fff001fefb0 = v11654;

    // 0x180b4d6fa: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t881;
    *(uint8_t*)0x7fff001fefde = t882;
    *(uint8_t*)0x7fff001fefdd = t883;
    *(uint8_t*)0x7fff001fefdc = t884;
    *(uint8_t*)0x7fff001fefdb = t885;
    *(uint8_t*)0x7fff001fefda = t886;
    *(uint8_t*)0x7fff001fefd9 = t887;
    *(uint64_t*)0x7fff001fefd8 = v11803;

    // 0x180b4d723: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11838;

    // 0x180b4d76d: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t888;
    *(uint8_t*)0x7fff001fefee = t889;
    *(uint8_t*)0x7fff001fefed = t890;
    *(uint8_t*)0x7fff001fefec = t891;
    *(uint8_t*)0x7fff001fefeb = t892;
    *(uint8_t*)0x7fff001fefea = t893;
    *(uint8_t*)0x7fff001fefe9 = t894;
    *(uint64_t*)0x7fff001fefe8 = v11915;

    // 0x1803c8b0d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x8b;
    *(uint64_t*)0x7fff001fee38 = 0x1803c8b12;

    // 0x1803c8b1a: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x8b;
    *(uint64_t*)0x7fff001feff8 = 0x1803c8b1f;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t895;
    *(uint8_t*)0x7fff001feff6 = t896;
    *(uint8_t*)0x7fff001feff5 = t897;
    *(uint8_t*)0x7fff001feff4 = t898;
    *(uint8_t*)0x7fff001feff3 = t899;
    *(uint8_t*)0x7fff001feff2 = t900;
    *(uint8_t*)0x7fff001feff1 = t901;
    *(uint64_t*)0x7fff001feff0 = v12106;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t902;
    *(uint8_t*)0x7fff001fefee = t903;
    *(uint8_t*)0x7fff001fefed = t904;
    *(uint8_t*)0x7fff001fefec = t905;
    *(uint8_t*)0x7fff001fefeb = t906;
    *(uint8_t*)0x7fff001fefea = t907;
    *(uint8_t*)0x7fff001fefe9 = t908;
    *(uint64_t*)0x7fff001fefe8 = v12110;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t909;
    *(uint8_t*)0x7fff001fefe6 = t910;
    *(uint8_t*)0x7fff001fefe5 = t911;
    *(uint8_t*)0x7fff001fefe4 = t912;
    *(uint8_t*)0x7fff001fefe3 = t913;
    *(uint8_t*)0x7fff001fefe2 = t914;
    *(uint8_t*)0x7fff001fefe1 = t915;
    *(uint64_t*)0x7fff001fefe0 = v12130;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = t916;
    *(uint8_t*)0x7fff001fefde = t917;
    *(uint8_t*)0x7fff001fefdd = t918;
    *(uint8_t*)0x7fff001fefdc = t919;
    *(uint8_t*)0x7fff001fefdb = t920;
    *(uint8_t*)0x7fff001fefda = t921;
    *(uint8_t*)0x7fff001fefd9 = t922;
    *(uint64_t*)0x7fff001fefd8 = v12120;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t923;
    *(uint8_t*)0x7fff001fefd6 = t924;
    *(uint8_t*)0x7fff001fefd5 = t925;
    *(uint8_t*)0x7fff001fefd4 = t926;
    *(uint8_t*)0x7fff001fefd3 = t927;
    *(uint8_t*)0x7fff001fefd2 = t928;
    *(uint8_t*)0x7fff001fefd1 = t929;
    *(uint64_t*)0x7fff001fefd0 = v12126;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t930;
    *(uint8_t*)0x7fff001fefce = t931;
    *(uint8_t*)0x7fff001fefcd = t932;
    *(uint8_t*)0x7fff001fefcc = t933;
    *(uint8_t*)0x7fff001fefcb = t934;
    *(uint8_t*)0x7fff001fefca = t935;
    *(uint8_t*)0x7fff001fefc9 = t936;
    *(uint64_t*)0x7fff001fefc8 = v12084;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t937;
    *(uint8_t*)0x7fff001fefc6 = t938;
    *(uint8_t*)0x7fff001fefc5 = t939;
    *(uint8_t*)0x7fff001fefc4 = t940;
    *(uint8_t*)0x7fff001fefc3 = t941;
    *(uint8_t*)0x7fff001fefc2 = t942;
    *(uint8_t*)0x7fff001fefc1 = t943;
    *(uint64_t*)0x7fff001fefc0 = v12118;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t944;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t944;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0x8b0f753d68fbdac6: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t945;
    *(uint8_t*)0x6dca5dd43c849c00 = t945;

    // 0x8b0f753d68fbdac8: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t946;
    *(uint8_t*)0x6dca5dd43c849c00 = t946;

    // 0x8b0f753d68fbdaca: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t947;
    *(uint8_t*)0x6dca5dd43c849c00 = t947;

    // 0x8b0f753d68fbdacc: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t948;
    *(uint8_t*)0x6dca5dd43c849c00 = t948;

    // 0x8b0f753d68fbdace: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t949;
    *(uint8_t*)0x6dca5dd43c849c00 = t949;

    // 0x8b0f753d68fbdad0: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t950;
    *(uint8_t*)0x6dca5dd43c849c00 = t950;

    // 0x8b0f753d68fbdad2: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t951;
    *(uint8_t*)0x6dca5dd43c849c00 = t951;

    // 0x8b0f753d68fbdad4: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t952;
    *(uint8_t*)0x6dca5dd43c849c00 = t952;

    // 0x8b0f753d68fbdad6: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t953;
    *(uint8_t*)0x6dca5dd43c849c00 = t953;

    // 0x8b0f753d68fbdad8: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t954;
    *(uint8_t*)0x6dca5dd43c849c00 = t954;

    // 0x8b0f753d68fbdada: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t955;
    *(uint8_t*)0x6dca5dd43c849c00 = t955;

    // 0x8b0f753d68fbdadc: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t956;
    *(uint8_t*)0x6dca5dd43c849c00 = t956;

    // 0x8b0f753d68fbdade: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t957;
    *(uint8_t*)0x6dca5dd43c849c00 = t957;

    // 0x8b0f753d68fbdae0: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t958;
    *(uint8_t*)0x6dca5dd43c849c00 = t958;

    // 0x8b0f753d68fbdae2: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t959;
    *(uint8_t*)0x6dca5dd43c849c00 = t959;

    // 0x8b0f753d68fbdae4: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t960;
    *(uint8_t*)0x6dca5dd43c849c00 = t960;

    // 0x8b0f753d68fbdae6: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t961;
    *(uint8_t*)0x6dca5dd43c849c00 = t961;

    // 0x8b0f753d68fbdae8: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t962;
    *(uint8_t*)0x6dca5dd43c849c00 = t962;

    // 0x8b0f753d68fbdaea: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t963;
    *(uint8_t*)0x6dca5dd43c849c00 = t963;

    // 0x8b0f753d68fbdaec: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t964;
    *(uint8_t*)0x6dca5dd43c849c00 = t964;

    // 0x8b0f753d68fbdaee: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t965;
    *(uint8_t*)0x6dca5dd43c849c00 = t965;

    // 0x8b0f753d68fbdaf0: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t966;
    *(uint8_t*)0x6dca5dd43c849c00 = t966;

    // 0x8b0f753d68fbdaf2: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t967;
    *(uint8_t*)0x6dca5dd43c849c00 = t967;

    // 0x8b0f753d68fbdaf4: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t968;
    *(uint8_t*)0x6dca5dd43c849c00 = t968;

    // 0x8b0f753d68fbdaf6: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t969;
    *(uint8_t*)0x6dca5dd43c849c00 = t969;

    // 0x8b0f753d68fbdaf8: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t970;
    *(uint8_t*)0x6dca5dd43c849c00 = t970;

    // 0x8b0f753d68fbdafa: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t971;
    *(uint8_t*)0x6dca5dd43c849c00 = t971;

    // 0x8b0f753d68fbdafc: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t972;
    *(uint8_t*)0x6dca5dd43c849c00 = t972;

    // 0x8b0f753d68fbdafe: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t973;
    *(uint8_t*)0x6dca5dd43c849c00 = t973;

    // 0x8b0f753d68fbdb00: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t974;
    *(uint8_t*)0x6dca5dd43c849c00 = t974;

    // 0x8b0f753d68fbdb02: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t975;
    *(uint8_t*)0x6dca5dd43c849c00 = t975;

    // 0x8b0f753d68fbdb04: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t976;
    *(uint8_t*)0x6dca5dd43c849c00 = t976;

    // 0x8b0f753d68fbdb06: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t977;
    *(uint8_t*)0x6dca5dd43c849c00 = t977;

    // 0x8b0f753d68fbdb08: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t978;
    *(uint8_t*)0x6dca5dd43c849c00 = t978;

    // 0x8b0f753d68fbdb0a: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t979;
    *(uint8_t*)0x6dca5dd43c849c00 = t979;

    // 0x8b0f753d68fbdb0c: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t980;
    *(uint8_t*)0x6dca5dd43c849c00 = t980;

    // 0x8b0f753d68fbdb0e: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t981;
    *(uint8_t*)0x6dca5dd43c849c00 = t981;

    // 0x8b0f753d68fbdb10: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t982;
    *(uint8_t*)0x6dca5dd43c849c00 = t982;

    // 0x8b0f753d68fbdb12: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t983;
    *(uint8_t*)0x6dca5dd43c849c00 = t983;

    // 0x8b0f753d68fbdb14: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t984;
    *(uint8_t*)0x6dca5dd43c849c00 = t984;

    // 0x8b0f753d68fbdb16: add byte ptr [rax], al
    *(uint8_t*)0x6dca5dd43c849c00 = t985;
    *(uint8_t*)0x6dca5dd43c849c00 = t985;
```
