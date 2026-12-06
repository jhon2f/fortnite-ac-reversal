# Devirtualized pseudocode — chain bdll_1803e3351

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e3351` |
| seed | `0x5f2794d748e037a4` |
| insns_emulated | `1173` |
| expected_insns | `1079` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1041 |
| raw mem_writes | 1353 |
| stmts after lifting | 2394 |
| constant-only writes before fold | 1321 |
| constant-only writes after fold  | 1321 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 676 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v3835 ^ v3833)
    t2 = (v3839 * v3833)
    t3 = (v3850 >> 0x3c)
    t4 = (v3859 >> 0x20)
    t5 = (v3861 >> (zext<64>(extract<7:0>(v3852)) & 0x3f))
    t6 = (v3868 ^ v3846)
    t7 = (v3886 ^ v3882)
    t8 = (v3888 * v3882)
    t9 = (v3899 >> 0x3c)
   t10 = (v3908 >> 0x20)
   t11 = (v3910 >> (zext<64>(extract<7:0>(v3901)) & 0x3f))
   t12 = (v3875 * v3833)
   t13 = (v3917 ^ v3895)
   t14 = (v3928 * v3882)
   t15 = (v3924 ^ v3935)
   t16 = (v3948 ^ v3946)
   t17 = (v3950 * v3946)
   t18 = (v3961 >> 0x3c)
   t19 = (v3970 >> 0x20)
   t20 = (v3972 >> (zext<64>(extract<7:0>(v3963)) & 0x3f))
   t21 = (v3986 + v3939)
   t22 = (v3979 ^ v3957)
   t23 = (v3996 * v3946)
   t24 = (v4003 ^ v3935)
   t25 = (v4014 ^ v4007)
   t26 = (v4025 ^ v4023)
   t27 = (v4038 * v4023)
   t28 = (v4049 >> 0x3c)
   t29 = (v4058 >> 0x20)
   t30 = (v4060 >> (zext<64>(extract<7:0>(v4051)) & 0x3f))
   t31 = (v4067 ^ v4045)
   t32 = (v4074 * v4023)
   t33 = (v4081 ^ v3935)
   t34 = (v4092 ^ v4085)
   t35 = (v4094 | v4016)
   t36 = concat(0x0, ((v4113 == 1) ? 0x1 : 0x0))
   t37 = (v4119 ^ v4117)
   t38 = (v4121 * v4117)
   t39 = (v4132 >> 0x3c)
   t40 = (v4141 >> 0x20)
   t41 = (v4143 >> (zext<64>(extract<7:0>(v4134)) & 0x3f))
   t42 = (v4150 ^ v4128)
   t43 = (v4157 * v4117)
   t44 = (v4164 ^ v3935)
   t45 = concat(0x0, ((v4183 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4189)
   t47 = (v3988 * v4190)
   t48 = (v4336 - v4312)
   t49 = (v4955 - v4947)
   t50 = (v4965 + v4957)
   t51 = (v5211 - v5019)
   t52 = (v5427 - v5019)
   t53 = (v5445 + v5437)
   t54 = (v5473 ^ v5469)
   t55 = (v5475 * v5469)
   t56 = (v5486 >> 0x3c)
   t57 = (v5495 >> 0x20)
   t58 = (v5497 >> (zext<64>(extract<7:0>(v5488)) & 0x3f))
   t59 = (v5511 - v5461)
   t60 = (v5504 ^ v5482)
   t61 = (v5521 * v5469)
   t62 = (v5534 ^ v5532)
   t63 = (v5536 * v5532)
   t64 = (v5547 >> 0x3c)
   t65 = (v5556 >> 0x20)
   t66 = (v5558 >> (zext<64>(extract<7:0>(v5549)) & 0x3f))
   t67 = (v5565 ^ v5543)
   t68 = (v5572 * v5532)
   t69 = (v5579 ^ v5528)
   t70 = (v5590 ^ v5583)
   t71 = (v5601 ^ v5599)
   t72 = (v5603 * v5599)
   t73 = (v5614 >> 0x3c)
   t74 = (v5623 >> 0x20)
   t75 = (v5625 >> (zext<64>(extract<7:0>(v5616)) & 0x3f))
   t76 = (v5632 ^ v5610)
   t77 = (v5639 * v5599)
   t78 = (v5646 ^ v5528)
   t79 = (v5657 ^ v5650)
   t80 = (v5659 | v5592)
   t81 = concat(0x62b4c48d75a5d3, ((v5688 == 1) ? 0x1 : 0x0))
   t82 = (v5701 ^ v5699)
   t83 = (v5703 * v5699)
   t84 = (v5714 >> 0x3c)
   t85 = (v5723 >> 0x20)
   t86 = (v5725 >> (zext<64>(extract<7:0>(v5716)) & 0x3f))
   t87 = (v5732 ^ v5710)
   t88 = (v5739 * v5699)
   t89 = (v5746 ^ v5528)
   t90 = concat(0x0, ((v5772 == 1) ? 0x1 : 0x0))
   t91 = (v5471 ^ v5776)
   t92 = (v5778 * v5776)
   t93 = (v5789 >> 0x3c)
   t94 = (v5798 >> 0x20)
   t95 = (v5800 >> (zext<64>(extract<7:0>(v5791)) & 0x3f))
   t96 = (v5807 ^ v5785)
   t97 = (v5823 * v5776)
   t98 = (v5830 ^ v5528)
   t99 = (v5834 - v5019)
  t100 = (v5873 + v5865)
  t101 = (v5019 + v4437)
  t102 = (v5915 + v5907)
  t103 = (v5992 - v5952)
  t104 = (v6068 - v6075)
  t105 = (v6085 + v6077)
  t106 = (v6128 - v6075)
  t107 = zext<?>(v6179)
  t108 = zext<?>(v6182)
  t109 = zext<?>(v6190)
  t110 = zext<?>(v6193)
  t111 = zext<?>(v6201)
  t112 = zext<?>(v6210)
  t113 = zext<?>(v6213)
  t114 = zext<?>(v6221)
  t115 = zext<?>(v6230)
  t116 = zext<?>(v6239)
  t117 = zext<?>(v6248)
  t118 = (v6256 >> 0x1f)
  t119 = zext<?>(v6265)
  t120 = zext<?>(v6268)
  t121 = (v6276 >> 0x1e)
  t122 = zext<?>(v6285)
  t123 = concat(0x0, (((~(v6302) & ~(v6306)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6318)
  t125 = zext<?>(v6329)
  t126 = zext<?>(v6338)
  t127 = (v6339 << 0x1f)
  t128 = (v6249 | v6349)
  t129 = zext<?>(v6363)
  t130 = zext<?>(v6371)
  t131 = (v6381 >> 0x3e)
  t132 = (v6379 >> 0x3d)
  t133 = concat(extract<63:8>(v6390), (extract<7:0>(v6390) & 0x2))
  t134 = zext<?>(v6404)
  t135 = zext<?>(v6413)
  t136 = concat(extract<63:8>(v6214), ((v6427 == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, ((((~(v6302) & ~(v6306)) == 1) ? 0x1 : 0x0) & ((v6427 == 1) ? 0x1 : 0x0)))
  t138 = concat(extract<63:8>(v6214), (((~(v6440) & ~(v6444)) == 1) ? 0x1 : 0x0))
  t139 = concat(extract<63:8>(v6214), ((((~(v6440) & ~(v6444)) == 1) ? 0x1 : 0x0) | ((((~(v6302) & ~(v6306)) == 1) ? 0x1 : 0x0) & ((v6427 == 1) ? 0x1 : 0x0))))
  t140 = concat(extract<63:8>(v6214), (((((~(v6440) & ~(v6444)) == 1) ? 0x1 : 0x0) | ((((~(v6302) & ~(v6306)) == 1) ? 0x1 : 0x0) & ((v6427 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6390) & 0x2)))
  t141 = concat(extract<63:8>(v6383), (extract<7:0>(v6383) + zext<?>(v6464)))
  t142 = (v6478 & v6356)
  t143 = concat(extract<63:8>(v6383), ((extract<7:0>(v6383) + zext<?>(v6464)) - (((((~(v6440) & ~(v6444)) == 1) ? 0x1 : 0x0) | ((((~(v6302) & ~(v6306)) == 1) ? 0x1 : 0x0) & ((v6427 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6390) & 0x2))))
  t144 = concat(extract<63:8>(v6383), (((extract<7:0>(v6383) + zext<?>(v6464)) - (((((~(v6440) & ~(v6444)) == 1) ? 0x1 : 0x0) | ((((~(v6302) & ~(v6306)) == 1) ? 0x1 : 0x0) & ((v6427 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6390) & 0x2))) + 0x1))
  t145 = zext<?>(v6503)
  t146 = (v6504 << 0x3e)
  t147 = (v6480 | v6506)
  t148 = (v6520 * v6513)
  t149 = zext<?>(v6574)
  t150 = concat(extract<63:8>(v6214), 0x1)
  t151 = (v6760 - v6740)
  t152 = (v7008 - v7010)
  t153 = (v7020 + v7010)
  t154 = -(v7043)
  t155 = (v7248 + v7006)
  t156 = (v7248 & v7006)
  t157 = (v7255 - v7257)
  t158 = (v7293 & v7291)
  t159 = (v7264 & v7291)
  t160 = (v7006 >> 0x21)
  t161 = zext<?>(v7342)
  t162 = (v7266 & v7291)
  t163 = zext<?>(v7366)
  t164 = (v7375 << 0x21)
  t165 = (v7377 | v7351)
  t166 = (v7393 & v7391)
  t167 = (v7384 >> 0x15)
  t168 = (v7402 & v7391)
  t169 = (v7395 * 0xb6ac0)
  t170 = (v7420 << 0x15)
  t171 = (v7395 * 0x18e353)
  t172 = (v7422 + v7429)
  t173 = (v7409 * 0x18e353)
  t174 = (v7456 << 0x15)
  t175 = (v7458 + v7444)
  t176 = (v7444 & v7473)
  t177 = (v7473 & v7465)
  t178 = zext<?>(v7489)
  t179 = zext<?>(v7492)
  t180 = (v7493 + v7493)
  t181 = (v7465 + v7508)
  t182 = (v7510 - v7500)
  t183 = (v7518 & v7291)
  t184 = (v7520 & v7291)
  t185 = concat(0x0, (((~(v7551) & ~(v7555)) == 1) ? 0x1 : 0x0))
  t186 = (v7559 >> 0x21)
  t187 = zext<?>(v7570)
  t188 = zext<?>(v7578)
  t189 = (v7416 >> 0x15)
  t190 = (v7452 >> 0x15)
  t191 = zext<?>(v7600)
  t192 = zext<?>(v7608)
  t193 = zext<?>(v7616)
  t194 = concat(0x0, (((~(v7630) & ~(v7634)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v7638)
  t196 = zext<?>(v7643)
  t197 = zext<?>(v7652)
  t198 = zext<?>(v7657)
  t199 = zext<?>(v7666)
  t200 = zext<?>(v7671)
  t201 = zext<?>(v7680)
  t202 = zext<?>(v7689)
  t203 = zext<?>(v7706)
  t204 = (v7482 >> 0x20)
  t205 = zext<?>(v7724)
  t206 = zext<?>(v7732)
  t207 = zext<?>(v7740)
  t208 = zext<?>(v7748)
  t209 = zext<?>(v7756)
  t210 = zext<?>(v7906)
  t211 = zext<?>(v7915)
  t212 = zext<?>(v7932)
  t213 = (v7933 << 0x21)
  t214 = (v7924 + v7941)
  t215 = (v8236 * v8238)
  t216 = (v8244 * v8238)
  t217 = (v8250 + v8246)
  t218 = (v8272 + v8264)
  t219 = (v8294 + v8286)
  t220 = (v8316 + v8308)
  t221 = (v8240 + v8197)
  t222 = (v8370 + v8362)
  t223 = (v8372 + v7776)
  t224 = (v8534 * v8532)
  t225 = (v8540 >> 0x20)
  t226 = (v8549 >> 0x3c)
  t227 = (v8542 >> (zext<64>(extract<7:0>(v8551)) & 0x3f))
  t228 = (v8558 ^ v8536)
  t229 = (v8565 * v8532)
  t230 = (v8572 ^ v8420)
  t231 = (v8583 * v8576)
  t232 = (v8589 ^ v8585)
  t233 = (v8598 * v8576)
  t234 = (v8604 ^ v8600)
  t235 = (v8613 * v8576)
  t236 = (v8619 ^ v8615)
  t237 = extract<63:56>(v2059)
  t238 = extract<55:48>(v2059)
  t239 = extract<47:40>(v2059)
  t240 = extract<39:32>(v2059)
  t241 = extract<31:24>(v2059)
  t242 = extract<23:16>(v2059)
  t243 = extract<15:8>(v2059)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2056)
  t252 = extract<55:48>(v2056)
  t253 = extract<47:40>(v2056)
  t254 = extract<39:32>(v2056)
  t255 = extract<31:24>(v2056)
  t256 = extract<23:16>(v2056)
  t257 = extract<15:8>(v2056)
  t258 = extract<63:56>(v2048)
  t259 = extract<55:48>(v2048)
  t260 = extract<47:40>(v2048)
  t261 = extract<39:32>(v2048)
  t262 = extract<31:24>(v2048)
  t263 = extract<23:16>(v2048)
  t264 = extract<15:8>(v2048)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<63:56>(v2055)
  t273 = extract<55:48>(v2055)
  t274 = extract<47:40>(v2055)
  t275 = extract<39:32>(v2055)
  t276 = extract<31:24>(v2055)
  t277 = extract<23:16>(v2055)
  t278 = extract<15:8>(v2055)
  t279 = extract<63:56>(v2054)
  t280 = extract<55:48>(v2054)
  t281 = extract<47:40>(v2054)
  t282 = extract<39:32>(v2054)
  t283 = extract<31:24>(v2054)
  t284 = extract<23:16>(v2054)
  t285 = extract<15:8>(v2054)
  t286 = extract<63:56>(v2051)
  t287 = extract<55:48>(v2051)
  t288 = extract<47:40>(v2051)
  t289 = extract<39:32>(v2051)
  t290 = extract<31:24>(v2051)
  t291 = extract<23:16>(v2051)
  t292 = extract<15:8>(v2051)
  t293 = extract<63:56>(v2247)
  t294 = extract<55:48>(v2247)
  t295 = extract<47:40>(v2247)
  t296 = extract<39:32>(v2247)
  t297 = extract<31:24>(v2247)
  t298 = extract<23:16>(v2247)
  t299 = extract<15:8>(v2247)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2053)
  t308 = extract<55:48>(v2053)
  t309 = extract<47:40>(v2053)
  t310 = extract<39:32>(v2053)
  t311 = extract<31:24>(v2053)
  t312 = extract<23:16>(v2053)
  t313 = extract<15:8>(v2053)
  t314 = extract<63:56>(v2057)
  t315 = extract<55:48>(v2057)
  t316 = extract<47:40>(v2057)
  t317 = extract<39:32>(v2057)
  t318 = extract<31:24>(v2057)
  t319 = extract<23:16>(v2057)
  t320 = extract<15:8>(v2057)
  t321 = extract<63:56>(v3837)
  t322 = extract<55:48>(v3837)
  t323 = extract<47:40>(v3837)
  t324 = extract<39:32>(v3837)
  t325 = extract<31:24>(v3837)
  t326 = extract<23:16>(v3837)
  t327 = extract<15:8>(v3837)
  t328 = (v4168 - v4175)
  t329 = (extract<31:0>(v4187) & extract<31:0>(v4115))
  t330 = extract<63:56>(v4190)
  t331 = extract<55:48>(v4190)
  t332 = extract<47:40>(v4190)
  t333 = extract<39:32>(v4190)
  t334 = extract<31:24>(v4189)
  t335 = extract<23:16>(v4189)
  t336 = extract<15:8>(v4189)
  t337 = extract<63:56>(v4450)
  t338 = extract<55:48>(v4450)
  t339 = extract<47:40>(v4450)
  t340 = extract<39:32>(v4450)
  t341 = extract<31:24>(v4450)
  t342 = extract<23:16>(v4450)
  t343 = extract<15:8>(v4450)
  t344 = extract<63:56>(v4463)
  t345 = extract<55:48>(v4463)
  t346 = extract<47:40>(v4463)
  t347 = extract<39:32>(v4463)
  t348 = extract<31:24>(v4463)
  t349 = extract<23:16>(v4463)
  t350 = extract<15:8>(v4463)
  t351 = extract<63:56>(v4476)
  t352 = extract<55:48>(v4476)
  t353 = extract<47:40>(v4476)
  t354 = extract<39:32>(v4476)
  t355 = extract<31:24>(v4476)
  t356 = extract<23:16>(v4476)
  t357 = extract<15:8>(v4476)
  t358 = extract<63:56>(v4489)
  t359 = extract<55:48>(v4489)
  t360 = extract<47:40>(v4489)
  t361 = extract<39:32>(v4489)
  t362 = extract<31:24>(v4489)
  t363 = extract<23:16>(v4489)
  t364 = extract<15:8>(v4489)
  t365 = extract<63:56>(v4502)
  t366 = extract<55:48>(v4502)
  t367 = extract<47:40>(v4502)
  t368 = extract<39:32>(v4502)
  t369 = extract<31:24>(v4502)
  t370 = extract<23:16>(v4502)
  t371 = extract<15:8>(v4502)
  t372 = extract<63:56>(v4515)
  t373 = extract<55:48>(v4515)
  t374 = extract<47:40>(v4515)
  t375 = extract<39:32>(v4515)
  t376 = extract<31:24>(v4515)
  t377 = extract<23:16>(v4515)
  t378 = extract<15:8>(v4515)
  t379 = extract<63:56>(v4528)
  t380 = extract<55:48>(v4528)
  t381 = extract<47:40>(v4528)
  t382 = extract<39:32>(v4528)
  t383 = extract<31:24>(v4528)
  t384 = extract<23:16>(v4528)
  t385 = extract<15:8>(v4528)
  t386 = extract<63:56>(v4541)
  t387 = extract<55:48>(v4541)
  t388 = extract<47:40>(v4541)
  t389 = extract<39:32>(v4541)
  t390 = extract<31:24>(v4541)
  t391 = extract<23:16>(v4541)
  t392 = extract<15:8>(v4541)
  t393 = (v5750 - v5757)
  t394 = extract<63:56>(v5929)
  t395 = extract<55:48>(v5929)
  t396 = extract<47:40>(v5929)
  t397 = extract<39:32>(v5929)
  t398 = extract<31:24>(v5929)
  t399 = extract<23:16>(v5929)
  t400 = extract<15:8>(v5929)
  t401 = extract<63:56>(v6047)
  t402 = extract<55:48>(v6047)
  t403 = extract<47:40>(v6047)
  t404 = extract<39:32>(v6047)
  t405 = extract<31:24>(v6047)
  t406 = extract<23:16>(v6047)
  t407 = extract<15:8>(v6047)
  t408 = extract<63:56>(v6158)
  t409 = extract<55:48>(v6158)
  t410 = extract<47:40>(v6158)
  t411 = extract<39:32>(v6158)
  t412 = extract<31:24>(v6158)
  t413 = extract<23:16>(v6158)
  t414 = extract<15:8>(v6158)
  t415 = extract<31:0>(v5952)
  t416 = (v6179 & 0x7fffffff)
  t417 = (v6190 & 0x1cdb8e82)
  t418 = (v6193 + v6193)
  t419 = extract<31:0>((0x5cdb8e82 + v5952))
  t420 = (v6210 & 0x7fffffff)
  t421 = -(v6201)
  t422 = (v6221 + extract<31:0>(v5952))
  t423 = (v6230 + 0x5cdb8e82)
  t424 = (v6239 & 0x7fffffff)
  t425 = extract<31:0>(v6258)
  t426 = (v6265 & 0x7fffffff)
  t427 = (extract<31:0>(v6278) & 0x45950ae1)
  t428 = (v6248 - v6213)
  t429 = (v6213 - v6182)
  t430 = ((extract<31:0>(v6258) + 0x22ca8570) + zext<?>(v6312))
  t431 = (v6318 - v6285)
  t432 = (v6329 - extract<31:0>(v6308))
  t433 = (v6338 & 0x7fffffff)
  t434 = (v6318 & 0x7fffffff)
  t435 = (v6285 + extract<31:0>(v6308))
  t436 = -(v6404)
  t437 = (v6413 & 0x7fffffff)
  t438 = (v6363 - v6371)
  t439 = (v6371 - v6268)
  t440 = (((extract<7:0>(v6383) + zext<?>(v6464)) - (((((~(v6440) & ~(v6444)) == 1) ? 0x1 : 0x0) | ((((~(v6302) & ~(v6306)) == 1) ? 0x1 : 0x0) & ((v6427 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6390) & 0x2))) + 0x1)
  t441 = zext<?>(v6502)
  t442 = extract<31:0>(v4541)
  t443 = extract<63:56>(v6808)
  t444 = extract<55:48>(v6808)
  t445 = extract<47:40>(v6808)
  t446 = extract<39:32>(v6808)
  t447 = extract<31:24>(v6808)
  t448 = extract<23:16>(v6808)
  t449 = extract<15:8>(v6808)
  t450 = extract<63:56>(v6860)
  t451 = extract<55:48>(v6860)
  t452 = extract<47:40>(v6860)
  t453 = extract<39:32>(v6860)
  t454 = extract<31:24>(v6860)
  t455 = extract<23:16>(v6860)
  t456 = extract<15:8>(v6860)
  t457 = extract<63:56>(v7024)
  t458 = extract<55:48>(v7024)
  t459 = extract<47:40>(v7024)
  t460 = extract<39:32>(v7024)
  t461 = extract<31:24>(v7024)
  t462 = extract<23:16>(v7024)
  t463 = extract<15:8>(v7024)
  t464 = extract<63:56>(v7111)
  t465 = extract<55:48>(v7111)
  t466 = extract<47:40>(v7111)
  t467 = extract<39:32>(v7111)
  t468 = extract<31:24>(v7111)
  t469 = extract<23:16>(v7111)
  t470 = extract<15:8>(v7111)
  t471 = (v7302 - v7295)
  t472 = (extract<31:0>(v7316) + zext<?>(v7336))
  t473 = (v7302 - v7351)
  t474 = (v7342 - zext<?>(v7360))
  t475 = extract<63:56>(v7429)
  t476 = extract<55:48>(v7429)
  t477 = extract<47:40>(v7429)
  t478 = extract<39:32>(v7429)
  t479 = extract<31:24>(v7429)
  t480 = extract<23:16>(v7429)
  t481 = extract<15:8>(v7429)
  t482 = extract<31:0>(v7465)
  t483 = (v7489 & 0x30460cb9)
  t484 = (v7535 - v7528)
  t485 = (v7366 >> 0x9)
  t486 = (v7570 & 0x1fffff)
  t487 = (v7366 >> 0x1e)
  t488 = (v7600 & 0x1)
  t489 = (v7608 * 0x6a600000)
  t490 = (v7429 - v7475)
  t491 = (v7578 * 0x5818e353)
  t492 = (v7638 + v7616)
  t493 = (extract<31:0>(v7395) * 0xffea0908)
  t494 = (v7643 + v7652)
  t495 = (extract<31:0>(v7409) * 0x210b6ac0)
  t496 = (v7657 + v7666)
  t497 = (extract<31:0>(v7586) + v7671)
  t498 = (extract<31:0>(v7593) + v7680)
  t499 = (v7482 - v7475)
  t500 = ((extract<31:0>(v7636) + v7689) + zext<?>(v7700))
  t501 = (v7706 << 0xa)
  t502 = (extract<31:0>(v7715) | v7724)
  t503 = (v7732 & 0x1a749c4e)
  t504 = (v7740 | extract<31:0>(v7557))
  t505 = (v7706 << 0x9)
  t506 = (v7528 - v7764)
  t507 = extract<63:56>(v7776)
  t508 = extract<55:48>(v7776)
  t509 = extract<47:40>(v7776)
  t510 = extract<39:32>(v7776)
  t511 = extract<31:24>(v7776)
  t512 = extract<23:16>(v7776)
  t513 = extract<15:8>(v7776)
  t514 = extract<63:56>(v7789)
  t515 = extract<55:48>(v7789)
  t516 = extract<47:40>(v7789)
  t517 = extract<39:32>(v7789)
  t518 = extract<31:24>(v7789)
  t519 = extract<23:16>(v7789)
  t520 = extract<15:8>(v7789)
  t521 = extract<63:56>(v7802)
  t522 = extract<55:48>(v7802)
  t523 = extract<47:40>(v7802)
  t524 = extract<39:32>(v7802)
  t525 = extract<31:24>(v7802)
  t526 = extract<23:16>(v7802)
  t527 = extract<15:8>(v7802)
  t528 = extract<63:56>(v7841)
  t529 = extract<55:48>(v7841)
  t530 = extract<47:40>(v7841)
  t531 = extract<39:32>(v7841)
  t532 = extract<31:24>(v7841)
  t533 = extract<23:16>(v7841)
  t534 = extract<15:8>(v7841)
  t535 = extract<63:56>(v7854)
  t536 = extract<55:48>(v7854)
  t537 = extract<47:40>(v7854)
  t538 = extract<39:32>(v7854)
  t539 = extract<31:24>(v7854)
  t540 = extract<23:16>(v7854)
  t541 = extract<15:8>(v7854)
  t542 = extract<63:56>(v7878)
  t543 = extract<55:48>(v7878)
  t544 = extract<47:40>(v7878)
  t545 = extract<39:32>(v7878)
  t546 = extract<31:24>(v7878)
  t547 = extract<23:16>(v7878)
  t548 = extract<15:8>(v7878)
  t549 = extract<63:56>(v7891)
  t550 = extract<55:48>(v7891)
  t551 = extract<47:40>(v7891)
  t552 = extract<39:32>(v7891)
  t553 = extract<31:24>(v7891)
  t554 = extract<23:16>(v7891)
  t555 = extract<15:8>(v7891)
  t556 = ((extract<31:0>(v7561) + v7756) + zext<?>(v7768))
  t557 = (v7906 - v7748)
  t558 = (v7915 + 0xd3a4e27)
  t559 = extract<63:56>(v8456)
  t560 = extract<55:48>(v8456)
  t561 = extract<47:40>(v8456)
  t562 = extract<39:32>(v8456)
  t563 = extract<31:24>(v8456)
  t564 = extract<23:16>(v8456)
  t565 = extract<15:8>(v8456)
  t566 = extract<63:56>(v8414)
  t567 = extract<55:48>(v8414)
  t568 = extract<47:40>(v8414)
  t569 = extract<39:32>(v8414)
  t570 = extract<31:24>(v8414)
  t571 = extract<23:16>(v8414)
  t572 = extract<15:8>(v8414)
  t573 = extract<63:56>(v8448)
  t574 = extract<55:48>(v8448)
  t575 = extract<47:40>(v8448)
  t576 = extract<39:32>(v8448)
  t577 = extract<31:24>(v8448)
  t578 = extract<23:16>(v8448)
  t579 = extract<15:8>(v8448)
  t580 = (v8606 & v8591)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18096ab92: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b816cd: mov rbp, rsp
    rbp = v2770;

    // 0x180b816d7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180b816df: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180b81719: mov r13, rsi
    r13 = v2841;

    // 0x180b81734: mov r10, rdx
    r10 = v2822;

    // 0x180b81741: mov rdx, rdi
    rdx = v2872;

    // 0x180b81747: mov rsi, rdx
    rsi = v2876;

    // 0x180b8175a: imul r8, rax
    r8 = v2896;

    // 0x180b81793: mov rsi, rdx
    rsi = v2876;

    // 0x180b817a6: imul r8, rax
    r8 = v2986;

    // 0x180b817c1: mov rsi, rdx
    rsi = v2876;

    // 0x180b817d4: imul r8, rax
    r8 = v3046;

    // 0x180b817ef: mov rsi, rdx
    rsi = v2876;

    // 0x180b81802: imul r8, rax
    r8 = v3106;

    // 0x180b8181d: mov rsi, rdx
    rsi = v2876;

    // 0x180b81830: imul r8, rax
    r8 = v3166;

    // 0x180b8185b: imul rsi, rax
    rsi = v3224;

    // 0x180b818a1: mov rsi, rdx
    rsi = v3319;

    // 0x180b818a4: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x180b818ac: mov rdx, rdi
    rdx = v3325;

    // 0x180b818bf: mov rdx, rax
    rdx = v3345;

    // 0x180b818c6: mov r11, rsi
    r11 = v3321;

    // 0x180b818df: sub rsi, rdx
    rsi = v3386;

    // 0x180b818ef: sub rax, rdx
    rax = v3345;

    // 0x180b818f5: add r15, rdx
    r15 = v3420;

    // 0x180b818fc: sub rax, r8
    rax = v3412;

    // 0x180b818ff: add r15, r8
    r15 = v3428;

    // 0x180b81906: add r15, rax
    r15 = v3448;

    // 0x180b8191a: mov rdx, rdi
    rdx = v3325;

    // 0x180b8192d: mov rdx, rax
    rdx = v3500;

    // 0x180b81934: mov r15, r11
    r15 = v3359;

    // 0x180b8194a: sub rsi, rdx
    rsi = v3533;

    // 0x180b8195a: sub rax, rdx
    rax = v3500;

    // 0x180b81967: add r9, rdx
    r9 = v3578;

    // 0x180b81972: sub rax, r11
    rax = v3559;

    // 0x180b81975: add r9, r11
    r9 = v3586;

    // 0x180b81980: add r9, rax
    r9 = v3617;

    // 0x180b819db: sub r11, r8
    r11 = v3739;

    // 0x180b819eb: add rdx, r8
    rdx = v3669;

    // 0x180b819f5: sub rdi, rcx
    rdi = v3773;

    // 0x180b81a05: add r8, rax
    r8 = v3700;

    // 0x180b81a08: add r8, rcx
    r8 = v3803;

    // 0x180b81a0f: add r8, rdx
    r8 = v3811;

    // 0x180b81a12: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180b81a21: mov rax, rcx
    rax = v3831;

    // 0x180b81a24: mov rsi, rcx
    rsi = v3831;

    // 0x180b81a27: xor rax, rdi
    rax = t1;

    // 0x180b81a2a: imul rax, rdi
    rax = t2;

    // 0x180b81a2e: mov rcx, rax
    rcx = v3846;

    // 0x180b81a31: shr rcx, 0x3c
    rcx = t3;

    // 0x180b81a35: mov rdx, rax
    rdx = v3846;

    // 0x180b81a38: shr rdx, 0x20
    rdx = t4;

    // 0x180b81a3c: shr rdx, cl
    rdx = t5;

    // 0x180b81a3f: xor rdx, rax
    rdx = t6;

    // 0x180b81a4c: mov r14, r12
    r14 = v2673;

    // 0x180b81a4f: mov r12, rsi
    r12 = v3837;

    // 0x180b81a52: xor r12, r11
    r12 = t7;

    // 0x180b81a55: imul r12, r11
    r12 = t8;

    // 0x180b81a59: mov rcx, r12
    rcx = v3895;

    // 0x180b81a5c: shr rcx, 0x3c
    rcx = t9;

    // 0x180b81a60: mov rax, r12
    rax = v3895;

    // 0x180b81a63: shr rax, 0x20
    rax = t10;

    // 0x180b81a67: shr rax, cl
    rax = t11;

    // 0x180b81a6a: imul rdx, rdi
    rdx = t12;

    // 0x180b81a6e: xor rax, r12
    rax = t13;

    // 0x180b81a71: imul rax, r11
    rax = t14;

    // 0x180b81a75: xor rdx, rax
    rdx = t15;

    // 0x180b81a82: mov rbx, rsi
    rbx = v3837;

    // 0x180b81a85: xor rbx, rdi
    rbx = t16;

    // 0x180b81a88: imul rbx, rdi
    rbx = t17;

    // 0x180b81a8c: mov rcx, rbx
    rcx = v3957;

    // 0x180b81a8f: shr rcx, 0x3c
    rcx = t18;

    // 0x180b81a93: mov r12, rbx
    r12 = v3957;

    // 0x180b81a96: shr r12, 0x20
    r12 = t19;

    // 0x180b81a9a: shr r12, cl
    r12 = t20;

    // 0x180b81aa7: add r13, rdx
    r13 = t21;

    // 0x180b81aaa: xor r12, rbx
    r12 = t22;

    // 0x180b81aad: imul r12, rdi
    r12 = t23;

    // 0x180b81ab1: xor r12, rax
    r12 = t24;

    // 0x180b81abe: xor rdi, r12
    rdi = t25;

    // 0x180b81acb: mov rbx, rsi
    rbx = v3837;

    // 0x180b81ad5: xor rbx, rdx
    rbx = t26;

    // 0x180b81ad8: imul rbx, rdx
    rbx = t27;

    // 0x180b81adc: mov rcx, rbx
    rcx = v4045;

    // 0x180b81adf: shr rcx, 0x3c
    rcx = t28;

    // 0x180b81ae3: mov r12, rbx
    r12 = v4045;

    // 0x180b81ae6: shr r12, 0x20
    r12 = t29;

    // 0x180b81aea: shr r12, cl
    r12 = t30;

    // 0x180b81aed: xor r12, rbx
    r12 = t31;

    // 0x180b81af0: imul r12, rdx
    r12 = t32;

    // 0x180b81af4: xor r12, rax
    r12 = t33;

    // 0x180b81b01: xor rcx, r12
    rcx = t34;

    // 0x180b81b06: or rcx, rdi
    rcx = t35;

    // 0x180b81b09: sete dl
    rdx = t36;

    // 0x180b81b16: mov rbx, rsi
    rbx = v3837;

    // 0x180b81b19: xor rbx, rdi
    rbx = t37;

    // 0x180b81b1c: imul rbx, rdi
    rbx = t38;

    // 0x180b81b20: mov rcx, rbx
    rcx = v4128;

    // 0x180b81b23: shr rcx, 0x3c
    rcx = t39;

    // 0x180b81b27: mov r12, rbx
    r12 = v4128;

    // 0x180b81b2a: shr r12, 0x20
    r12 = t40;

    // 0x180b81b2e: shr r12, cl
    r12 = t41;

    // 0x180b81b31: xor r12, rbx
    r12 = t42;

    // 0x180b81b34: imul r12, rdi
    r12 = t43;

    // 0x180b81b38: xor r12, rax
    r12 = t44;

    // 0x180b81b4d: sete dil
    rdi = t45;

    // 0x180b81b51: and edi, edx
    rdi = t46;

    // 0x180b81b5a: mov r11, qword ptr [r14 + 0x170]
    r11 = v2411;

    // 0x180b81b6b: mov r12, r11
    r12 = v4208;

    // 0x180b81b6e: xor r12, r10
    r12 = v4210;

    // 0x180b81b75: mov rcx, r12
    rcx = v4221;

    // 0x180b81b7c: mov rax, r12
    rax = v4221;

    // 0x180b81b90: mov rdx, r11
    rdx = v4208;

    // 0x180b81b93: xor rdx, rbx
    rdx = v4250;

    // 0x180b81b9a: mov rcx, rdx
    rcx = v4261;

    // 0x180b81ba1: mov rsi, rdx
    rsi = v4261;

    // 0x180b81bb9: imul r13, rdi
    r13 = t47;

    // 0x180b81bbd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2794;

    // 0x180b81bd5: sub rdi, r13
    rdi = t48;

    // 0x180b81c02: mov rdx, r11
    rdx = v4208;

    // 0x180b81c05: xor rdx, rax
    rdx = v4386;

    // 0x180b81c0c: mov rcx, rdx
    rcx = v4397;

    // 0x180b81c13: mov rbx, rdx
    rbx = v4397;

    // 0x180b81c24: mov r10, qword ptr [r14]
    r10 = v2710;

    // 0x180b81c2e: mov r10, qword ptr [r14 + 0x38]
    r10 = v2050;

    // 0x180b81c39: mov r10, qword ptr [r14 + 0x78]
    r10 = v2048;

    // 0x180b81c41: mov r10, qword ptr [r14 + 0x80]
    r10 = v2049;

    // 0x180b81c4f: mov r10, qword ptr [r14 + 0xb8]
    r10 = v2054;

    // 0x180b81c5d: mov r10, qword ptr [r14 + 0xf0]
    r10 = v2247;

    // 0x180b81c68: mov r10, qword ptr [r14 + 0x120]
    r10 = v2058;

    // 0x180b81c73: mov r10, qword ptr [r14 + 0x138]
    r10 = v2053;

    // 0x180b81c81: mov r10, qword ptr [r14 + 0x178]
    r10 = v2057;

    // 0x180b81c99: mov r10, qword ptr [rbp - 8]
    r10 = v2916;

    // 0x180b81c9d: mov r14, qword ptr [rbp - 0x30]
    r14 = v2946;

    // 0x180b81cdf: mov rbx, r11
    rbx = v4208;

    // 0x180b81ce2: xor rbx, rdx
    rbx = v4627;

    // 0x180b81ce9: mov rcx, rbx
    rcx = v4649;

    // 0x180b81cf0: mov r12, rbx
    r12 = v4649;

    // 0x180b81d20: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3006;

    // 0x180b81d24: mov rax, qword ptr [rax + rdx]
    rax = v4558;

    // 0x180b81d39: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3066;

    // 0x180b81d3d: mov rax, qword ptr [rax + rdx]
    rax = v4558;

    // 0x180b81d52: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3126;

    // 0x180b81d56: mov rax, qword ptr [rax + rdx]
    rax = v4558;

    // 0x180b81d68: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3186;

    // 0x180b81d6c: mov rax, qword ptr [rax + rdx]
    rax = v4558;

    // 0x180b81d81: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3244;

    // 0x180b81d85: mov rax, qword ptr [rax + rdx]
    rax = v4558;

    // 0x180b81d9a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3460;

    // 0x180b81ddb: mov r10, rcx
    r10 = v4860;

    // 0x180b81dec: xor r11, rax
    r11 = v4880;

    // 0x180b81df3: mov rcx, r11
    rcx = v4889;

    // 0x180b81dfa: mov r8, r11
    r8 = v4889;

    // 0x180b81e12: add rdi, r13
    rdi = v4312;

    // 0x180b81e15: mov rax, r8
    rax = v4929;

    // 0x180b81e18: sub rax, rdi
    rax = t49;

    // 0x180b81e25: add rsi, rax
    rsi = t50;

    // 0x180b81e36: mov r8, r9
    r8 = v4839;

    // 0x180b81e39: xor r8, rax
    r8 = v4979;

    // 0x180b81e40: mov rcx, r8
    rcx = v4990;

    // 0x180b81e47: mov rdx, r8
    rdx = v4990;

    // 0x180b81e51: add rsi, rdi
    rsi = v4947;

    // 0x180b81e65: mov r8, r9
    r8 = v4839;

    // 0x180b81e68: xor r8, rdi
    r8 = v5038;

    // 0x180b81e6f: mov rcx, r8
    rcx = v5049;

    // 0x180b81e76: mov rax, r8
    rax = v5049;

    // 0x180b81e97: mov r10, rcx
    r10 = v5098;

    // 0x180b81eab: mov rdi, r9
    rdi = v4839;

    // 0x180b81eae: mov r11, r9
    r11 = v4839;

    // 0x180b81eb1: xor rdi, rdx
    rdi = v5118;

    // 0x180b81eb8: mov rcx, rdi
    rcx = v5131;

    // 0x180b81ebf: mov r8, rdi
    r8 = v5131;

    // 0x180b81ee7: mov r12, qword ptr [rbp - 0x18]
    r12 = v2794;

    // 0x180b81eee: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2843;

    // 0x180b81eff: sub rbx, rsi
    rbx = t51;

    // 0x180b81f0a: mov rcx, r10
    rcx = v5105;

    // 0x180b81f24: xor r9, rdi
    r9 = v5245;

    // 0x180b81f2b: mov rcx, r9
    rcx = v5265;

    // 0x180b81f32: mov r10, r9
    r10 = v5265;

    // 0x180b81f68: mov r8, rdi
    r8 = v5338;

    // 0x180b81f79: mov rdi, r11
    rdi = v5122;

    // 0x180b81f7c: xor rdi, rdx
    rdi = v5358;

    // 0x180b81f83: mov rcx, rdi
    rcx = v5369;

    // 0x180b81f8a: mov r9, rdi
    r9 = v5369;

    // 0x180b81fa2: mov rax, r9
    rax = v5409;

    // 0x180b81fa5: sub rax, rsi
    rax = t52;

    // 0x180b81fa8: sub rax, rbx
    rax = v5429;

    // 0x180b81fb5: add r9, rax
    r9 = t53;

    // 0x180b81fc0: add rax, rsi
    rax = v5019;

    // 0x180b81fcd: mov r14, qword ptr [rbp - 0x28]
    r14 = v4515;

    // 0x180b81fd1: mov r10, r14
    r10 = v5471;

    // 0x180b81fd4: xor r10, rdi
    r10 = t54;

    // 0x180b81fd7: imul r10, rdi
    r10 = t55;

    // 0x180b81fdb: mov rcx, r10
    rcx = v5482;

    // 0x180b81fde: shr rcx, 0x3c
    rcx = t56;

    // 0x180b81fe2: mov r11, r10
    r11 = v5482;

    // 0x180b81fe5: shr r11, 0x20
    r11 = t57;

    // 0x180b81fe9: shr r11, cl
    r11 = t58;

    // 0x180b81ff6: sub r8, rax
    r8 = t59;

    // 0x180b81ff9: xor r11, r10
    r11 = t60;

    // 0x180b81ffc: imul r11, rdi
    r11 = t61;

    // 0x180b8200a: mov rdi, r14
    rdi = v5471;

    // 0x180b8200d: xor rdi, rax
    rdi = t62;

    // 0x180b82010: imul rdi, rax
    rdi = t63;

    // 0x180b82014: mov rcx, rdi
    rcx = v5543;

    // 0x180b82017: shr rcx, 0x3c
    rcx = t64;

    // 0x180b8201b: mov r10, rdi
    r10 = v5543;

    // 0x180b8201e: shr r10, 0x20
    r10 = t65;

    // 0x180b82022: shr r10, cl
    r10 = t66;

    // 0x180b82025: xor r10, rdi
    r10 = t67;

    // 0x180b82028: imul r10, rax
    r10 = t68;

    // 0x180b8202c: xor r10, r11
    r10 = t69;

    // 0x180b82039: xor rax, r10
    rax = t70;

    // 0x180b82046: mov r10, r14
    r10 = v5471;

    // 0x180b82049: xor r10, rdi
    r10 = t71;

    // 0x180b8204c: imul r10, rdi
    r10 = t72;

    // 0x180b82050: mov rcx, r10
    rcx = v5610;

    // 0x180b82053: shr rcx, 0x3c
    rcx = t73;

    // 0x180b82057: mov r15, r10
    r15 = v5610;

    // 0x180b8205a: shr r15, 0x20
    r15 = t74;

    // 0x180b8205e: shr r15, cl
    r15 = t75;

    // 0x180b82061: xor r15, r10
    r15 = t76;

    // 0x180b82064: imul r15, rdi
    r15 = t77;

    // 0x180b82068: xor r15, r11
    r15 = t78;

    // 0x180b82075: xor rcx, r15
    rcx = t79;

    // 0x180b8207b: mov r15, qword ptr [rbp - 0x20]
    r15 = v2868;

    // 0x180b8208a: or rcx, rax
    rcx = t80;

    // 0x180b8208d: sete dl
    rdx = t81;

    // 0x180b8209d: mov rax, r14
    rax = v5471;

    // 0x180b820a0: xor rax, rdi
    rax = t82;

    // 0x180b820a3: imul rax, rdi
    rax = t83;

    // 0x180b820a7: mov rcx, rax
    rcx = v5710;

    // 0x180b820aa: shr rcx, 0x3c
    rcx = t84;

    // 0x180b820ae: mov r15, rax
    r15 = v5710;

    // 0x180b820b1: shr r15, 0x20
    r15 = t85;

    // 0x180b820b5: shr r15, cl
    r15 = t86;

    // 0x180b820b8: xor r15, rax
    r15 = t87;

    // 0x180b820bb: imul r15, rdi
    r15 = t88;

    // 0x180b820bf: xor r15, r11
    r15 = t89;

    // 0x180b820d2: sete r12b
    r12 = t90;

    // 0x180b820e0: xor r14, rax
    r14 = t91;

    // 0x180b820e3: imul r14, rax
    r14 = t92;

    // 0x180b820e7: mov rcx, r14
    rcx = v5785;

    // 0x180b820ea: shr rcx, 0x3c
    rcx = t93;

    // 0x180b820ee: mov r15, r14
    r15 = v5785;

    // 0x180b820f1: shr r15, 0x20
    r15 = t94;

    // 0x180b820f5: shr r15, cl
    r15 = t95;

    // 0x180b820fe: xor r15, r14
    r15 = t96;

    // 0x180b82101: imul r15, rax
    r15 = t97;

    // 0x180b82105: xor r15, r11
    r15 = t98;

    // 0x180b82108: sub r15, rsi
    r15 = t99;

    // 0x180b8210b: sub r15, rbx
    r15 = v5841;

    // 0x180b8210e: sub r15, r8
    r15 = v5849;

    // 0x180b82111: sub r15, r9
    r15 = v5857;

    // 0x180b8211e: add rax, r15
    rax = t100;

    // 0x180b82121: add rsi, qword ptr [rbp - 0xd0]
    rsi = t101;

    // 0x180b82128: add rsi, rbx
    rsi = v5883;

    // 0x180b8212b: add rsi, r9
    rsi = v5891;

    // 0x180b8212e: add rsi, r8
    rsi = v5899;

    // 0x180b8213b: add rcx, rsi
    rcx = t102;

    // 0x180b82142: add rcx, rax
    rcx = v5917;

    // 0x180b82149: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4860;

    // 0x180b8214d: mov rcx, rdx
    rcx = v5948;

    // 0x180b82150: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3837;

    // 0x180b82177: or r12, r10
    r12 = v5677;

    // 0x180b8217a: add rax, r14
    rax = v5952;

    // 0x180b8217d: or r13, qword ptr [rbp - 0x38]
    r13 = v5338;

    // 0x180b82181: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4758;

    // 0x180b82185: sub rcx, r14
    rcx = t103;

    // 0x180b82188: add rcx, rsi
    rcx = v5994;

    // 0x180b8218f: mov r8, r13
    r8 = v5985;

    // 0x180b82196: add rax, rcx
    rax = v5977;

    // 0x180b82199: sub rsi, rcx
    rsi = v5966;

    // 0x180b821a0: add rsi, rax
    rsi = v6027;

    // 0x180b821b8: mov r15, qword ptr [rbp - 0x98]
    r15 = v4489;

    // 0x180b821bf: sub rax, r15
    rax = t104;

    // 0x180b821cc: add rcx, rax
    rcx = t105;

    // 0x180b821cf: mov rax, rdx
    rax = v5948;

    // 0x180b821d2: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4318;

    // 0x180b821d9: or rax, r13
    rax = v6097;

    // 0x180b821e4: or r8, r12
    r8 = v5970;

    // 0x180b821e7: mov rax, qword ptr [rbp - 0xa0]
    rax = v4450;

    // 0x180b821ee: sub rax, r15
    rax = t106;

    // 0x180b821f1: sub rax, rcx
    rax = v6130;

    // 0x180b821f4: add rcx, r15
    rcx = v6075;

    // 0x180b821fb: add rax, rcx
    rax = v6146;

    // 0x180b8220a: mov edi, r14d
    rdi = t107;

    // 0x180b8220d: and edi, edx
    rdi = t108;

    // 0x180b8220f: mov eax, r14d
    rax = t109;

    // 0x180b82212: and eax, 0x1cdb8e82
    rax = t110;

    // 0x180b82217: add eax, eax
    rax = t111;

    // 0x180b82219: lea ebx, [r14 + 0x5cdb8e82]
    rbx = t112;

    // 0x180b82220: and ebx, edx
    rbx = t113;

    // 0x180b82222: neg eax
    rax = t114;

    // 0x180b82224: add eax, r14d
    rax = t115;

    // 0x180b82227: add eax, 0x5cdb8e82
    rax = t116;

    // 0x180b8222c: and eax, edx
    rax = t117;

    // 0x180b8222e: mov rcx, r14
    rcx = v5952;

    // 0x180b82231: shr rcx, 0x1f
    rcx = t118;

    // 0x180b82235: mov esi, ecx
    rsi = t119;

    // 0x180b82237: and esi, edx
    rsi = t120;

    // 0x180b82239: mov r10, r14
    r10 = v5952;

    // 0x180b8223c: shr r10, 0x1e
    r10 = t121;

    // 0x180b82240: and r10d, 0x45950ae1
    r10 = t122;

    // 0x180b8224c: seta r9b
    r9 = t123;

    // 0x180b82252: adc ecx, 0x22ca8570
    rcx = t124;

    // 0x180b82258: mov r11d, ecx
    r11 = t124;

    // 0x180b8225b: sub r11d, r10d
    r11 = t125;

    // 0x180b8225e: sub r11d, r9d
    r11 = t126;

    // 0x180b82261: mov edi, r11d
    rdi = t126;

    // 0x180b82264: shl r11, 0x1f
    r11 = t127;

    // 0x180b82268: or rax, r11
    rax = t128;

    // 0x180b8226b: and edi, edx
    rdi = t129;

    // 0x180b8226d: and ecx, edx
    rcx = t130;

    // 0x180b8226f: mov r11, r14
    r11 = v5952;

    // 0x180b82272: mov rdx, r14
    rdx = v5952;

    // 0x180b82275: shr rdx, 0x3e
    rdx = t131;

    // 0x180b82279: shr r11, 0x3d
    r11 = t132;

    // 0x180b8227d: and r11b, 2
    r11 = t133;

    // 0x180b82281: add r10d, r9d
    r10 = t134;

    // 0x180b82284: neg r10d
    r10 = t135;

    // 0x180b8228e: sete bl
    rbx = t136;

    // 0x180b82291: and r9b, bl
    r9 = t137;

    // 0x180b82296: seta bl
    rbx = t138;

    // 0x180b82299: or bl, r9b
    rbx = t139;

    // 0x180b8229c: or bl, r11b
    rbx = t140;

    // 0x180b822a1: adc dl, 0
    rdx = t141;

    // 0x180b822ae: and rcx, rax
    rcx = t142;

    // 0x180b822b1: sub dl, bl
    rdx = t143;

    // 0x180b822b3: inc dl
    rdx = t144;

    // 0x180b822b5: movzx eax, dl
    rax = t145;

    // 0x180b822b8: shl rax, 0x3e
    rax = t146;

    // 0x180b822bc: or rcx, rax
    rcx = t147;

    // 0x180b822c9: imul rax, rcx
    rax = t148;

    // 0x180b822cd: mov rdx, qword ptr [rbp - 8]
    rdx = v4809;

    // 0x180b822d1: sub rcx, rdx
    rcx = v6513;

    // 0x180b822d4: mov rdi, r13
    rdi = v6097;

    // 0x180b822db: add rcx, rdx
    rcx = v6526;

    // 0x180b822de: sub rax, rcx
    rax = v6522;

    // 0x180b822e1: mov r10, qword ptr [rbp - 0x10]
    r10 = v4860;

    // 0x180b822e9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4463;

    // 0x180b822ed: sub rdx, rcx
    rdx = v6564;

    // 0x180b822f0: mov esi, dword ptr [rbp - 0xc8]
    rsi = t149;

    // 0x180b822f6: sub rsi, rcx
    rsi = v6575;

    // 0x180b822f9: add rcx, rax
    rcx = v6560;

    // 0x180b822fc: sub rdx, rax
    rdx = v6566;

    // 0x180b822ff: sub rsi, rax
    rsi = v6577;

    // 0x180b82302: mov rax, rdx
    rax = v6593;

    // 0x180b82305: mov r13, qword ptr [rbp - 0x20]
    r13 = v5985;

    // 0x180b8230d: add rcx, rax
    rcx = v6613;

    // 0x180b82310: sub rsi, rax
    rsi = v6601;

    // 0x180b82317: add rsi, rcx
    rsi = v6617;

    // 0x180b8231e: mov rax, qword ptr [rbp - 0xa8]
    rax = v4476;

    // 0x180b82325: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4839;

    // 0x180b82329: sub rax, rcx
    rax = v6656;

    // 0x180b82330: mov rsi, rax
    rsi = v6668;

    // 0x180b82333: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5314;

    // 0x180b82341: mov r9, qword ptr [rbp - 0x18]
    r9 = v2794;

    // 0x180b8234a: add rsi, rcx
    rsi = v6658;

    // 0x180b82354: mov r14, qword ptr [rbp - 0x50]
    r14 = v4824;

    // 0x180b82358: sub r15, r14
    r15 = v6075;

    // 0x180b8235b: mov bl, byte ptr [rbp - 0x88]
    rbx = t150;

    // 0x180b8236d: mov rdx, r10
    rdx = v6558;

    // 0x180b82370: mov r8, r10
    r8 = v6558;

    // 0x180b82373: mov r10, qword ptr [rbp - 0x60]
    r10 = v4502;

    // 0x180b82389: add rsi, r10
    rsi = v6740;

    // 0x180b8238c: mov r11, qword ptr [rbp - 0x108]
    r11 = v4724;

    // 0x180b82393: sub r11, r10
    r11 = t151;

    // 0x180b823a4: add r11, r10
    r11 = v6762;

    // 0x180b823ab: add rsi, r11
    rsi = v6752;

    // 0x180b823ae: sub r10, r11
    r10 = v6772;

    // 0x180b823b5: add r10, rsi
    r10 = v6788;

    // 0x180b823c3: or rax, r12
    rax = v6841;

    // 0x180b823c6: mov rbx, r12
    rbx = v5970;

    // 0x180b823c9: mov rcx, r15
    rcx = v6710;

    // 0x180b823cc: imul rcx, rax
    rcx = v6852;

    // 0x180b823d0: mov rsi, r14
    rsi = v6708;

    // 0x180b823d3: add rcx, r14
    rcx = v6854;

    // 0x180b823e7: mov r12, qword ptr [rbp - 0x80]
    r12 = v3687;

    // 0x180b823ef: sub r12, r14
    r12 = v6881;

    // 0x180b823f2: mov rdx, r12
    rdx = v6887;

    // 0x180b823f9: add rsi, rdx
    rsi = v6897;

    // 0x180b823fc: sub rcx, rsi
    rcx = v6883;

    // 0x180b82403: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4792;

    // 0x180b8240a: sub rdi, rsi
    rdi = v6921;

    // 0x180b8240d: add rsi, rcx
    rsi = v6917;

    // 0x180b82410: sub rdi, rcx
    rdi = v6923;

    // 0x180b82413: add rcx, rdx
    rcx = v6897;

    // 0x180b82416: sub r12, rcx
    r12 = v6887;

    // 0x180b8241d: add rsi, rdi
    rsi = v6963;

    // 0x180b82420: sub r12, rdi
    r12 = v6955;

    // 0x180b8242e: add r12, rsi
    r12 = v6967;

    // 0x180b82431: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4515;

    // 0x180b82435: mov rdx, rdi
    rdx = v7006;

    // 0x180b82438: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4775;

    // 0x180b8243f: sub rdx, rcx
    rdx = t152;

    // 0x180b82442: imul rdx, rax
    rdx = v7012;

    // 0x180b82446: add rdx, rcx
    rdx = t153;

    // 0x180b82450: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4528;

    // 0x180b82469: add rcx, rdx
    rcx = v7043;

    // 0x180b8246c: mov rsi, qword ptr [rbp - 8]
    rsi = v4809;

    // 0x180b82470: sub rsi, rdx
    rsi = t154;

    // 0x180b82481: add rsi, rdx
    rsi = v7065;

    // 0x180b82488: add rcx, rsi
    rcx = v7055;

    // 0x180b8248b: sub rdx, rsi
    rdx = v7075;

    // 0x180b82492: add rdx, rcx
    rdx = v7091;

    // 0x180b82499: mov rax, qword ptr [rbp - 0x128]
    rax = v4605;

    // 0x180b824a7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4841;

    // 0x180b824ae: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4373;

    // 0x180b824c6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4208;

    // 0x180b824d1: or rsi, r13
    rsi = v7150;

    // 0x180b824ea: add r8, rcx
    r8 = v7163;

    // 0x180b8250c: mov rsi, rdx
    rsi = v7161;

    // 0x180b8250f: mov rcx, rdx
    rcx = v7161;

    // 0x180b82516: or rax, rcx
    rax = v7229;

    // 0x180b82519: lea rdx, [rax + rdi]
    rdx = t155;

    // 0x180b8251d: and rax, rdi
    rax = t156;

    // 0x180b82520: mov rcx, rdx
    rcx = v7255;

    // 0x180b82523: sub rdx, rax
    rdx = t157;

    // 0x180b8252e: mov r13, rsi
    r13 = v7237;

    // 0x180b8253b: mov rsi, rdi
    rsi = v7006;

    // 0x180b8253e: and rsi, rax
    rsi = t158;

    // 0x180b82541: and rcx, rax
    rcx = t159;

    // 0x180b82544: shr rdi, 0x21
    rdi = t160;

    // 0x180b82548: mov r8, rdi
    r8 = v7309;

    // 0x180b82557: adc r13d, r8d
    r13 = t161;

    // 0x180b8255a: and rdx, rax
    rdx = t162;

    // 0x180b82560: sbb r13d, edi
    r13 = t163;

    // 0x180b82563: mov rdi, r13
    rdi = v7367;

    // 0x180b82566: shl rdi, 0x21
    rdi = t164;

    // 0x180b8256a: or rdi, rdx
    rdi = t165;

    // 0x180b82572: mov r9, rdi
    r9 = v7384;

    // 0x180b82575: and r9, rdx
    r9 = t166;

    // 0x180b82578: shr rdi, 0x15
    rdi = t167;

    // 0x180b8257c: and rdi, rdx
    rdi = t168;

    // 0x180b8257f: imul rdx, r9, 0xb6ac0
    rdx = t169;

    // 0x180b82586: mov r8, rdx
    r8 = v7416;

    // 0x180b82589: shl r8, 0x15
    r8 = t170;

    // 0x180b8258d: imul rcx, r9, 0x18e353
    rcx = t171;

    // 0x180b82598: add r8, rcx
    r8 = t172;

    // 0x180b8259b: imul rsi, rdi, 0x18e353
    rsi = t173;

    // 0x180b825a2: mov r11, rsi
    r11 = v7452;

    // 0x180b825a5: shl r11, 0x15
    r11 = t174;

    // 0x180b825a9: add r11, r8
    r11 = t175;

    // 0x180b825b6: and r8, r10
    r8 = t176;

    // 0x180b825b9: and r10, r11
    r10 = t177;

    // 0x180b825bc: mov ebx, r11d
    rbx = t178;

    // 0x180b825bf: and ebx, 0x30460cb9
    rbx = t179;

    // 0x180b825c5: add rbx, rbx
    rbx = t180;

    // 0x180b825cd: add r11, rcx
    r11 = t181;

    // 0x180b825d0: mov r14, r11
    r14 = v7510;

    // 0x180b825d3: sub r11, rbx
    r11 = t182;

    // 0x180b825d6: and r14, rax
    r14 = t183;

    // 0x180b825d9: and r11, rax
    r11 = t184;

    // 0x180b825e2: seta r15b
    r15 = t185;

    // 0x180b825e6: mov rcx, r10
    rcx = v7482;

    // 0x180b825e9: shr rcx, 0x21
    rcx = t186;

    // 0x180b825ed: mov eax, r13d
    rax = t163;

    // 0x180b825f0: shr eax, 9
    rax = t187;

    // 0x180b825f3: and eax, 0x1fffff
    rax = t188;

    // 0x180b825f8: shr rdx, 0x15
    rdx = t189;

    // 0x180b825fc: shr rsi, 0x15
    rsi = t190;

    // 0x180b82600: shr r13d, 0x1e
    r13 = t191;

    // 0x180b82604: and r13d, 1
    r13 = t192;

    // 0x180b82608: imul ebx, r13d, 0x6a600000
    rbx = t193;

    // 0x180b82616: seta r13b
    r13 = t194;

    // 0x180b8261a: imul eax, eax, 0x5818e353
    rax = t195;

    // 0x180b82620: add eax, ebx
    rax = t196;

    // 0x180b82622: imul ebx, r9d, 0xffea0908
    rbx = t197;

    // 0x180b82629: add eax, ebx
    rax = t198;

    // 0x180b8262b: imul edi, edi, 0x210b6ac0
    rdi = t199;

    // 0x180b82631: add eax, edi
    rax = t200;

    // 0x180b82633: add edx, eax
    rdx = t201;

    // 0x180b82635: add esi, edx
    rsi = t202;

    // 0x180b8263a: adc r13d, esi
    r13 = t203;

    // 0x180b8263d: shr r10, 0x20
    r10 = t204;

    // 0x180b82641: mov eax, r13d
    rax = t203;

    // 0x180b82644: shl r13d, 0xa
    r13 = t205;

    // 0x180b82648: or r10d, r13d
    r10 = t206;

    // 0x180b8264b: and r10d, 0x1a749c4e
    r10 = t207;

    // 0x180b82652: or r10d, r15d
    r10 = t208;

    // 0x180b82655: shl eax, 9
    rax = t209;

    // 0x180b82660: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3884;

    // 0x180b82667: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5929;

    // 0x180b8266e: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6047;

    // 0x180b82679: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6158;

    // 0x180b82684: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6637;

    // 0x180b8268c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6689;

    // 0x180b8269a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6860;

    // 0x180b826a8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6808;

    // 0x180b826ba: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7024;

    // 0x180b826c8: mov rsi, qword ptr [rbp - 8]
    rsi = v7111;

    // 0x180b826d3: mov r12, rdx
    r12 = v7774;

    // 0x180b826d6: adc ecx, eax
    rcx = t210;

    // 0x180b826d8: sub ecx, r10d
    rcx = t211;

    // 0x180b826db: add r11, qword ptr [rbp - 0x80]
    r11 = v7535;

    // 0x180b826df: add ecx, 0xd3a4e27
    rcx = t212;

    // 0x180b826e5: shl rcx, 0x21
    rcx = t213;

    // 0x180b826e9: add r11, rcx
    r11 = t214;

    // 0x180b826ec: add r11, qword ptr [rbp - 0xb0]
    r11 = v7948;

    // 0x180b826f3: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6850;

    // 0x180b826fe: add r11, qword ptr [rbp - 0x90]
    r11 = v7186;

    // 0x180b82712: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4541;

    // 0x180b82719: sub rcx, rax
    rcx = v7991;

    // 0x180b8271c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6099;

    // 0x180b82724: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4741;

    // 0x180b8272b: sub rdx, rax
    rdx = v8007;

    // 0x180b8272e: add rax, rsi
    rax = v8003;

    // 0x180b82731: sub rdx, rsi
    rdx = v8009;

    // 0x180b82734: sub rcx, rsi
    rcx = v7993;

    // 0x180b82737: mov r8, qword ptr [rbp - 0x20]
    r8 = v5985;

    // 0x180b8273f: add rax, rdx
    rax = v8043;

    // 0x180b82742: sub rcx, rdx
    rcx = v8033;

    // 0x180b82749: add rcx, rax
    rcx = v8047;

    // 0x180b82754: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4437;

    // 0x180b8275b: mov rax, qword ptr [rbp - 0x78]
    rax = v4929;

    // 0x180b82762: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4839;

    // 0x180b82769: mov rsi, rax
    rsi = v8090;

    // 0x180b8278a: add rcx, rax
    rcx = v8122;

    // 0x180b827cb: mov r9, qword ptr [rbp - 0x148]
    r9 = v3323;

    // 0x180b827e2: add rcx, rax
    rcx = v8209;

    // 0x180b827f7: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4190;

    // 0x180b827fe: imul rax, rcx
    rax = t215;

    // 0x180b8280c: imul rdx, rcx
    rdx = t216;

    // 0x180b8281a: add rcx, rdx
    rcx = t217;

    // 0x180b82825: sub rdx, rcx
    rdx = v8246;

    // 0x180b82832: add rsi, rdx
    rsi = t218;

    // 0x180b8283a: sub rdx, rsi
    rdx = v8264;

    // 0x180b82847: add rdi, rdx
    rdi = t219;

    // 0x180b8284e: sub rdx, rdi
    rdx = v8286;

    // 0x180b8285b: add r8, rdx
    r8 = t220;

    // 0x180b82862: add rax, r9
    rax = t221;

    // 0x180b82865: add rax, rcx
    rax = v8330;

    // 0x180b82868: add rax, rsi
    rax = v8338;

    // 0x180b8286b: add rax, rdi
    rax = v8346;

    // 0x180b8286e: add rax, r8
    rax = v8354;

    // 0x180b8287b: add rcx, rax
    rcx = t222;

    // 0x180b8287e: add rcx, rbx
    rcx = t223;

    // 0x180b82888: pop rbp
    rbp = v2057;

    // 0x1804084c5: mov rsp, r12
    rsp = v7904;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7789;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7802;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7815;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7828;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7841;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7854;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6998;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7878;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7891;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7970;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8067;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v8430;

    // 0x18000fb7c: mov r9, rcx
    r9 = v8428;

    // 0x18000fb89: mov rdx, r8
    rdx = v8420;

    // 0x18000fb8c: imul rdx, rax
    rdx = t224;

    // 0x18000fb90: mov r10, rdx
    r10 = v8536;

    // 0x18000fb93: shr r10, 0x20
    r10 = t225;

    // 0x18000fb97: mov rcx, rdx
    rcx = v8536;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t226;

    // 0x18000fb9e: shr r10, cl
    r10 = t227;

    // 0x18000fba1: xor r10, rdx
    r10 = t228;

    // 0x18000fba4: imul r10, rax
    r10 = t229;

    // 0x18000fba8: xor r10, r8
    r10 = t230;

    // 0x18000fbb5: imul rax, r10
    rax = t231;

    // 0x18000fbc3: xor rcx, rax
    rcx = t232;

    // 0x18000fbd0: imul rax, r10
    rax = t233;

    // 0x18000fbde: xor r8, rax
    r8 = t234;

    // 0x18000fbeb: imul rax, r10
    rax = t235;

    // 0x18000fbf9: xor rsi, rax
    rsi = t236;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8591;

    // 0x18000fc04: mov rax, r10
    rax = v8628;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee7f = t244;
    *(uint8_t*)0x7fff001fee7e = t245;
    *(uint8_t*)0x7fff001fee7d = t246;
    *(uint8_t*)0x7fff001fee7c = t247;
    *(uint8_t*)0x7fff001fee7b = t248;
    *(uint8_t*)0x7fff001fee7a = t249;
    *(uint8_t*)0x7fff001fee79 = t250;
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
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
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
    *(uint8_t*)0x7fff001feebf = t258;
    *(uint8_t*)0x7fff001feebe = t259;
    *(uint8_t*)0x7fff001feebd = t260;
    *(uint8_t*)0x7fff001feebc = t261;
    *(uint8_t*)0x7fff001feebb = t262;
    *(uint8_t*)0x7fff001feeba = t263;
    *(uint8_t*)0x7fff001feeb9 = t264;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t265;
    *(uint8_t*)0x7fff001feec6 = t266;
    *(uint8_t*)0x7fff001feec5 = t267;
    *(uint8_t*)0x7fff001feec4 = t268;
    *(uint8_t*)0x7fff001feec3 = t269;
    *(uint8_t*)0x7fff001feec2 = t270;
    *(uint8_t*)0x7fff001feec1 = t271;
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
    *(uint8_t*)0x7fff001feee7 = t272;
    *(uint8_t*)0x7fff001feee6 = t273;
    *(uint8_t*)0x7fff001feee5 = t274;
    *(uint8_t*)0x7fff001feee4 = t275;
    *(uint8_t*)0x7fff001feee3 = t276;
    *(uint8_t*)0x7fff001feee2 = t277;
    *(uint8_t*)0x7fff001feee1 = t278;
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
    *(uint8_t*)0x7fff001feeff = t279;
    *(uint8_t*)0x7fff001feefe = t280;
    *(uint8_t*)0x7fff001feefd = t281;
    *(uint8_t*)0x7fff001feefc = t282;
    *(uint8_t*)0x7fff001feefb = t283;
    *(uint8_t*)0x7fff001feefa = t284;
    *(uint8_t*)0x7fff001feef9 = t285;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t286;
    *(uint8_t*)0x7fff001fef0e = t287;
    *(uint8_t*)0x7fff001fef0d = t288;
    *(uint8_t*)0x7fff001fef0c = t289;
    *(uint8_t*)0x7fff001fef0b = t290;
    *(uint8_t*)0x7fff001fef0a = t291;
    *(uint8_t*)0x7fff001fef09 = t292;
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
    *(uint8_t*)0x7fff001fef37 = t293;
    *(uint8_t*)0x7fff001fef36 = t294;
    *(uint8_t*)0x7fff001fef35 = t295;
    *(uint8_t*)0x7fff001fef34 = t296;
    *(uint8_t*)0x7fff001fef33 = t297;
    *(uint8_t*)0x7fff001fef32 = t298;
    *(uint8_t*)0x7fff001fef31 = t299;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint8_t*)0x7fff001fef7f = t307;
    *(uint8_t*)0x7fff001fef7e = t308;
    *(uint8_t*)0x7fff001fef7d = t309;
    *(uint8_t*)0x7fff001fef7c = t310;
    *(uint8_t*)0x7fff001fef7b = t311;
    *(uint8_t*)0x7fff001fef7a = t312;
    *(uint8_t*)0x7fff001fef79 = t313;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t314;
    *(uint8_t*)0x7fff001fefbe = t315;
    *(uint8_t*)0x7fff001fefbd = t316;
    *(uint8_t*)0x7fff001fefbc = t317;
    *(uint8_t*)0x7fff001fefbb = t318;
    *(uint8_t*)0x7fff001fefba = t319;
    *(uint8_t*)0x7fff001fefb9 = t320;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e3368: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18096aba3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18096abb4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b816cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t314;
    *(uint8_t*)0x7fff001fee36 = t315;
    *(uint8_t*)0x7fff001fee35 = t316;
    *(uint8_t*)0x7fff001fee34 = t317;
    *(uint8_t*)0x7fff001fee33 = t318;
    *(uint8_t*)0x7fff001fee32 = t319;
    *(uint8_t*)0x7fff001fee31 = t320;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b81700: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2cb0156dfbc1dcfc;

    // 0x180b81712: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa282ded937e6c306;

    // 0x180b81726: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa282ded937e6c305;

    // 0x180b81764: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2916;

    // 0x180b81782: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2946;

    // 0x180b817b0: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3006;

    // 0x180b817de: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3066;

    // 0x180b8180c: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3126;

    // 0x180b8183a: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3186;

    // 0x180b81865: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3244;

    // 0x180b81882: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb83745e26ce8b961;

    // 0x180b81888: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3289;

    // 0x180b8189b: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb83745e26ce8b962;

    // 0x180b81909: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3460;

    // 0x180b8195d: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v3323;

    // 0x180b8196a: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2843;

    // 0x180b8197c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2868;

    // 0x180b819aa: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x27;
    *(uint8_t*)0x7fff001fee1e = 0x5e;
    *(uint8_t*)0x7fff001fee1d = 0x78;
    *(uint8_t*)0x7fff001fee1c = 0xc9;
    *(uint8_t*)0x7fff001fee1b = 0x50;
    *(uint8_t*)0x7fff001fee1a = 0xf9;
    *(uint8_t*)0x7fff001fee19 = 0xd4;
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x180b819b6: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3687;

    // 0x180b81ace: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t321;
    *(uint8_t*)0x7fff001fed3e = t322;
    *(uint8_t*)0x7fff001fed3d = t323;
    *(uint8_t*)0x7fff001fed3c = t324;
    *(uint8_t*)0x7fff001fed3b = t325;
    *(uint8_t*)0x7fff001fed3a = t326;
    *(uint8_t*)0x7fff001fed39 = t327;
    *(uint64_t*)0x7fff001fed38 = v3837;

    // 0x180b81b45: cmp r12, rax
    *(bytes<0>*)<sym> = t328;

    // 0x180b81b51: and edi, edx
    *(bytes<0>*)<sym> = t329;

    // 0x180b81b53: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t330;
    *(uint8_t*)0x7fff001fecf6 = t331;
    *(uint8_t*)0x7fff001fecf5 = t332;
    *(uint8_t*)0x7fff001fecf4 = t333;
    *(uint8_t*)0x7fff001fecf3 = t334;
    *(uint8_t*)0x7fff001fecf2 = t335;
    *(uint8_t*)0x7fff001fecf1 = t336;
    *(uint64_t*)0x7fff001fecf0 = v4190;

    // 0x180b81bc4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4318;

    // 0x180b81bf1: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4373;

    // 0x180b81c1d: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v3884;

    // 0x180b81c27: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x85;
    *(uint8_t*)0x7fff001fed66 = 0x46;
    *(uint8_t*)0x7fff001fed65 = 0x80;
    *(uint8_t*)0x7fff001fed64 = 0xf5;
    *(uint8_t*)0x7fff001fed63 = 0xf1;
    *(uint8_t*)0x7fff001fed62 = 0x4a;
    *(uint8_t*)0x7fff001fed61 = 0x90;
    *(uint64_t*)0x7fff001fed60 = v4437;

    // 0x180b81c32: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t337;
    *(uint8_t*)0x7fff001fed96 = t338;
    *(uint8_t*)0x7fff001fed95 = t339;
    *(uint8_t*)0x7fff001fed94 = t340;
    *(uint8_t*)0x7fff001fed93 = t341;
    *(uint8_t*)0x7fff001fed92 = t342;
    *(uint8_t*)0x7fff001fed91 = t343;
    *(uint64_t*)0x7fff001fed90 = v4450;

    // 0x180b81c3d: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t344;
    *(uint8_t*)0x7fff001fedde = t345;
    *(uint8_t*)0x7fff001feddd = t346;
    *(uint8_t*)0x7fff001feddc = t347;
    *(uint8_t*)0x7fff001feddb = t348;
    *(uint8_t*)0x7fff001fedda = t349;
    *(uint8_t*)0x7fff001fedd9 = t350;
    *(uint64_t*)0x7fff001fedd8 = v4463;

    // 0x180b81c48: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t351;
    *(uint8_t*)0x7fff001fed8e = t352;
    *(uint8_t*)0x7fff001fed8d = t353;
    *(uint8_t*)0x7fff001fed8c = t354;
    *(uint8_t*)0x7fff001fed8b = t355;
    *(uint8_t*)0x7fff001fed8a = t356;
    *(uint8_t*)0x7fff001fed89 = t357;
    *(uint64_t*)0x7fff001fed88 = v4476;

    // 0x180b81c56: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t358;
    *(uint8_t*)0x7fff001fed9e = t359;
    *(uint8_t*)0x7fff001fed9d = t360;
    *(uint8_t*)0x7fff001fed9c = t361;
    *(uint8_t*)0x7fff001fed9b = t362;
    *(uint8_t*)0x7fff001fed9a = t363;
    *(uint8_t*)0x7fff001fed99 = t364;
    *(uint64_t*)0x7fff001fed98 = v4489;

    // 0x180b81c64: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t365;
    *(uint8_t*)0x7fff001fedd6 = t366;
    *(uint8_t*)0x7fff001fedd5 = t367;
    *(uint8_t*)0x7fff001fedd4 = t368;
    *(uint8_t*)0x7fff001fedd3 = t369;
    *(uint8_t*)0x7fff001fedd2 = t370;
    *(uint8_t*)0x7fff001fedd1 = t371;
    *(uint64_t*)0x7fff001fedd0 = v4502;

    // 0x180b81c6f: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t372;
    *(uint8_t*)0x7fff001fee0e = t373;
    *(uint8_t*)0x7fff001fee0d = t374;
    *(uint8_t*)0x7fff001fee0c = t375;
    *(uint8_t*)0x7fff001fee0b = t376;
    *(uint8_t*)0x7fff001fee0a = t377;
    *(uint8_t*)0x7fff001fee09 = t378;
    *(uint64_t*)0x7fff001fee08 = v4515;

    // 0x180b81c7a: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t379;
    *(uint8_t*)0x7fff001fed16 = t380;
    *(uint8_t*)0x7fff001fed15 = t381;
    *(uint8_t*)0x7fff001fed14 = t382;
    *(uint8_t*)0x7fff001fed13 = t383;
    *(uint8_t*)0x7fff001fed12 = t384;
    *(uint8_t*)0x7fff001fed11 = t385;
    *(uint64_t*)0x7fff001fed10 = v4528;

    // 0x180b81c88: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t386;
    *(uint8_t*)0x7fff001fed6e = t387;
    *(uint8_t*)0x7fff001fed6d = t388;
    *(uint8_t*)0x7fff001fed6c = t389;
    *(uint8_t*)0x7fff001fed6b = t390;
    *(uint8_t*)0x7fff001fed6a = t391;
    *(uint8_t*)0x7fff001fed69 = t392;
    *(uint64_t*)0x7fff001fed68 = v4541;

    // 0x180b81ca1: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001fece7 = 0x12;
    *(uint8_t*)0x7fff001fece6 = 0xfc;
    *(uint8_t*)0x7fff001fece5 = 0xb8;
    *(uint8_t*)0x7fff001fece4 = 0x94;
    *(uint8_t*)0x7fff001fece3 = 0x4f;
    *(uint8_t*)0x7fff001fece2 = 0x4b;
    *(uint8_t*)0x7fff001fece1 = 0xb7;
    *(uint64_t*)0x7fff001fece0 = v4558;

    // 0x180b81cc1: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4605;

    // 0x180b81cd8: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4208;

    // 0x180b81d13: cmp r12, rax
    *(bytes<0>*)<sym> = 0x505f50bb65861031;

    // 0x180b81d28: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x12;
    *(uint8_t*)0x7fff001fed2e = 0xfc;
    *(uint8_t*)0x7fff001fed2d = 0xb8;
    *(uint8_t*)0x7fff001fed2c = 0x94;
    *(uint8_t*)0x7fff001fed2b = 0x4f;
    *(uint8_t*)0x7fff001fed2a = 0x4b;
    *(uint8_t*)0x7fff001fed29 = 0xb7;
    *(uint64_t*)0x7fff001fed28 = v4724;

    // 0x180b81d41: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x12;
    *(uint8_t*)0x7fff001fed06 = 0xfc;
    *(uint8_t*)0x7fff001fed05 = 0xb8;
    *(uint8_t*)0x7fff001fed04 = 0x94;
    *(uint8_t*)0x7fff001fed03 = 0x4f;
    *(uint8_t*)0x7fff001fed02 = 0x4b;
    *(uint8_t*)0x7fff001fed01 = 0xb7;
    *(uint64_t*)0x7fff001fed00 = v4741;

    // 0x180b81d5a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4758;

    // 0x180b81d70: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x12;
    *(uint8_t*)0x7fff001fed1e = 0xfc;
    *(uint8_t*)0x7fff001fed1d = 0xb8;
    *(uint8_t*)0x7fff001fed1c = 0x94;
    *(uint8_t*)0x7fff001fed1b = 0x4f;
    *(uint8_t*)0x7fff001fed1a = 0x4b;
    *(uint8_t*)0x7fff001fed19 = 0xb7;
    *(uint64_t*)0x7fff001fed18 = v4775;

    // 0x180b81d89: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x12;
    *(uint8_t*)0x7fff001fed26 = 0xfc;
    *(uint8_t*)0x7fff001fed25 = 0xb8;
    *(uint8_t*)0x7fff001fed24 = 0x94;
    *(uint8_t*)0x7fff001fed23 = 0x4f;
    *(uint8_t*)0x7fff001fed22 = 0x4b;
    *(uint8_t*)0x7fff001fed21 = 0xb7;
    *(uint64_t*)0x7fff001fed20 = v4792;

    // 0x180b81da2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4809;

    // 0x180b81db4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4824;

    // 0x180b81dc9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4841;

    // 0x180b81dde: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4860;

    // 0x180b81e0e: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0xfa;
    *(uint8_t*)0x7fff001fedbe = 0x81;
    *(uint8_t*)0x7fff001fedbd = 0x10;
    *(uint8_t*)0x7fff001fedbc = 0x3e;
    *(uint8_t*)0x7fff001fedbb = 0x72;
    *(uint8_t*)0x7fff001fedba = 0x4a;
    *(uint8_t*)0x7fff001fedb9 = 0xe2;
    *(uint64_t*)0x7fff001fedb8 = v4929;

    // 0x180b81e9a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xff;
    *(uint8_t*)0x7fff001fed4e = 0x67;
    *(uint8_t*)0x7fff001fed4d = 0x3f;
    *(uint8_t*)0x7fff001fed4c = 0xd8;
    *(uint8_t*)0x7fff001fed4b = 0xa9;
    *(uint8_t*)0x7fff001fed4a = 0x71;
    *(uint8_t*)0x7fff001fed49 = 0x2a;
    *(uint64_t*)0x7fff001fed48 = v5098;

    // 0x180b81ee0: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xfd;
    *(uint8_t*)0x7fff001fed46 = 0x1d;
    *(uint8_t*)0x7fff001fed45 = 0x3e;
    *(uint8_t*)0x7fff001fed44 = 0xc3;
    *(uint8_t*)0x7fff001fed43 = 0x57;
    *(uint8_t*)0x7fff001fed42 = 0x2c;
    *(uint8_t*)0x7fff001fed41 = 0x25;
    *(uint64_t*)0x7fff001fed40 = v5180;

    // 0x180b81f20: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4839;

    // 0x180b81f53: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xc9;
    *(uint8_t*)0x7fff001fed56 = 0xe7;
    *(uint8_t*)0x7fff001fed55 = 0x14;
    *(uint8_t*)0x7fff001fed54 = 0xa;
    *(uint8_t*)0x7fff001fed53 = 0x19;
    *(uint8_t*)0x7fff001fed52 = 0xe8;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v5314;

    // 0x180b81f6b: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5338;

    // 0x180b81f9e: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x65;
    *(uint8_t*)0x7fff001fedc6 = 0x6e;
    *(uint8_t*)0x7fff001fedc5 = 0x71;
    *(uint8_t*)0x7fff001fedc4 = 0xae;
    *(uint8_t*)0x7fff001fedc3 = 0x14;
    *(uint8_t*)0x7fff001fedc2 = 0x4b;
    *(uint8_t*)0x7fff001fedc1 = 0x2d;
    *(uint64_t*)0x7fff001fedc0 = v5409;

    // 0x180b820cf: cmp r15, rax
    *(bytes<0>*)<sym> = t393;

    // 0x180b82145: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t394;
    *(uint8_t*)0x7fff001fedee = t395;
    *(uint8_t*)0x7fff001feded = t396;
    *(uint8_t*)0x7fff001fedec = t397;
    *(uint8_t*)0x7fff001fedeb = t398;
    *(uint8_t*)0x7fff001fedea = t399;
    *(uint8_t*)0x7fff001fede9 = t400;
    *(uint64_t*)0x7fff001fede8 = v5929;

    // 0x180b82192: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5985;

    // 0x180b821a3: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t401;
    *(uint8_t*)0x7fff001fed36 = t402;
    *(uint8_t*)0x7fff001fed35 = t403;
    *(uint8_t*)0x7fff001fed34 = t404;
    *(uint8_t*)0x7fff001fed33 = t405;
    *(uint8_t*)0x7fff001fed32 = t406;
    *(uint8_t*)0x7fff001fed31 = t407;
    *(uint64_t*)0x7fff001fed30 = v6047;

    // 0x180b821dc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6099;

    // 0x180b821fe: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t408;
    *(uint8_t*)0x7fff001fed96 = t409;
    *(uint8_t*)0x7fff001fed95 = t410;
    *(uint8_t*)0x7fff001fed94 = t411;
    *(uint8_t*)0x7fff001fed93 = t412;
    *(uint8_t*)0x7fff001fed92 = t413;
    *(uint8_t*)0x7fff001fed91 = t414;
    *(uint64_t*)0x7fff001fed90 = v6158;

    // 0x180b8220a: mov edi, r14d
    *(bytes<0>*)<sym> = t415;

    // 0x180b8220d: and edi, edx
    *(bytes<0>*)<sym> = t416;

    // 0x180b8220f: mov eax, r14d
    *(bytes<0>*)<sym> = t415;

    // 0x180b82212: and eax, 0x1cdb8e82
    *(bytes<0>*)<sym> = t417;

    // 0x180b82217: add eax, eax
    *(bytes<0>*)<sym> = t418;

    // 0x180b82219: lea ebx, [r14 + 0x5cdb8e82]
    *(bytes<0>*)<sym> = t419;

    // 0x180b82220: and ebx, edx
    *(bytes<0>*)<sym> = t420;

    // 0x180b82222: neg eax
    *(bytes<0>*)<sym> = t421;

    // 0x180b82224: add eax, r14d
    *(bytes<0>*)<sym> = t422;

    // 0x180b82227: add eax, 0x5cdb8e82
    *(bytes<0>*)<sym> = t423;

    // 0x180b8222c: and eax, edx
    *(bytes<0>*)<sym> = t424;

    // 0x180b82235: mov esi, ecx
    *(bytes<0>*)<sym> = t425;

    // 0x180b82237: and esi, edx
    *(bytes<0>*)<sym> = t426;

    // 0x180b82240: and r10d, 0x45950ae1
    *(bytes<0>*)<sym> = t427;

    // 0x180b8224a: cmp eax, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x180b82250: cmp ebx, edi
    *(bytes<0>*)<sym> = t429;

    // 0x180b82252: adc ecx, 0x22ca8570
    *(bytes<0>*)<sym> = t430;

    // 0x180b8225b: sub r11d, r10d
    *(bytes<0>*)<sym> = t431;

    // 0x180b8225e: sub r11d, r9d
    *(bytes<0>*)<sym> = t432;

    // 0x180b8226b: and edi, edx
    *(bytes<0>*)<sym> = t433;

    // 0x180b8226d: and ecx, edx
    *(bytes<0>*)<sym> = t434;

    // 0x180b82281: add r10d, r9d
    *(bytes<0>*)<sym> = t435;

    // 0x180b82284: neg r10d
    *(bytes<0>*)<sym> = t436;

    // 0x180b82287: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t437;

    // 0x180b82294: cmp edi, ecx
    *(bytes<0>*)<sym> = t438;

    // 0x180b8229f: cmp ecx, esi
    *(bytes<0>*)<sym> = t439;

    // 0x180b822b5: movzx eax, dl
    *(bytes<0>*)<sym> = t440;
    *(bytes<0>*)<sym> = t441;

    // 0x180b822f0: mov esi, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t442;

    // 0x180b8231a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6637;

    // 0x180b8234d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6689;

    // 0x180b823b8: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t443;
    *(uint8_t*)0x7fff001fedd6 = t444;
    *(uint8_t*)0x7fff001fedd5 = t445;
    *(uint8_t*)0x7fff001fedd4 = t446;
    *(uint8_t*)0x7fff001fedd3 = t447;
    *(uint8_t*)0x7fff001fedd2 = t448;
    *(uint8_t*)0x7fff001fedd1 = t449;
    *(uint64_t*)0x7fff001fedd0 = v6808;

    // 0x180b823d6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t450;
    *(uint8_t*)0x7fff001fed9e = t451;
    *(uint8_t*)0x7fff001fed9d = t452;
    *(uint8_t*)0x7fff001fed9c = t453;
    *(uint8_t*)0x7fff001fed9b = t454;
    *(uint8_t*)0x7fff001fed9a = t455;
    *(uint8_t*)0x7fff001fed99 = t456;
    *(uint64_t*)0x7fff001fed98 = v6860;

    // 0x180b82423: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6850;

    // 0x180b82449: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t457;
    *(uint8_t*)0x7fff001fedae = t458;
    *(uint8_t*)0x7fff001fedad = t459;
    *(uint8_t*)0x7fff001fedac = t460;
    *(uint8_t*)0x7fff001fedab = t461;
    *(uint8_t*)0x7fff001fedaa = t462;
    *(uint8_t*)0x7fff001feda9 = t463;
    *(uint64_t*)0x7fff001feda8 = v7024;

    // 0x180b82495: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t464;
    *(uint8_t*)0x7fff001fee2e = t465;
    *(uint8_t*)0x7fff001fee2d = t466;
    *(uint8_t*)0x7fff001fee2c = t467;
    *(uint8_t*)0x7fff001fee2b = t468;
    *(uint8_t*)0x7fff001fee2a = t469;
    *(uint8_t*)0x7fff001fee29 = t470;
    *(uint64_t*)0x7fff001fee28 = v7111;

    // 0x180b824ed: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7186;

    // 0x180b824f8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7205;

    // 0x180b8252a: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7274;

    // 0x180b82554: cmp rcx, rsi
    *(bytes<0>*)<sym> = t471;

    // 0x180b82557: adc r13d, r8d
    *(bytes<0>*)<sym> = t472;

    // 0x180b8255d: cmp rcx, rdx
    *(bytes<0>*)<sym> = t473;

    // 0x180b82560: sbb r13d, edi
    *(bytes<0>*)<sym> = t474;

    // 0x180b82594: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t475;
    *(uint8_t*)0x7fff001fee0e = t476;
    *(uint8_t*)0x7fff001fee0d = t477;
    *(uint8_t*)0x7fff001fee0c = t478;
    *(uint8_t*)0x7fff001fee0b = t479;
    *(uint8_t*)0x7fff001fee0a = t480;
    *(uint8_t*)0x7fff001fee09 = t481;
    *(uint64_t*)0x7fff001fee08 = v7429;

    // 0x180b825bc: mov ebx, r11d
    *(bytes<0>*)<sym> = t482;

    // 0x180b825bf: and ebx, 0x30460cb9
    *(bytes<0>*)<sym> = t483;

    // 0x180b825df: cmp r11, r14
    *(bytes<0>*)<sym> = t484;

    // 0x180b825f0: shr eax, 9
    *(bytes<0>*)<sym> = t485;

    // 0x180b825f3: and eax, 0x1fffff
    *(bytes<0>*)<sym> = t486;

    // 0x180b82600: shr r13d, 0x1e
    *(bytes<0>*)<sym> = t487;

    // 0x180b82604: and r13d, 1
    *(bytes<0>*)<sym> = t488;

    // 0x180b82608: imul ebx, r13d, 0x6a600000
    *(bytes<0>*)<sym> = t489;

    // 0x180b82612: cmp qword ptr [rbp - 0x28], r8
    *(bytes<0>*)<sym> = t490;

    // 0x180b8261a: imul eax, eax, 0x5818e353
    *(bytes<0>*)<sym> = t491;

    // 0x180b82620: add eax, ebx
    *(bytes<0>*)<sym> = t492;

    // 0x180b82622: imul ebx, r9d, 0xffea0908
    *(bytes<0>*)<sym> = t493;

    // 0x180b82629: add eax, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x180b8262b: imul edi, edi, 0x210b6ac0
    *(bytes<0>*)<sym> = t495;

    // 0x180b82631: add eax, edi
    *(bytes<0>*)<sym> = t496;

    // 0x180b82633: add edx, eax
    *(bytes<0>*)<sym> = t497;

    // 0x180b82635: add esi, edx
    *(bytes<0>*)<sym> = t498;

    // 0x180b82637: cmp r10, r8
    *(bytes<0>*)<sym> = t499;

    // 0x180b8263a: adc r13d, esi
    *(bytes<0>*)<sym> = t500;

    // 0x180b82644: shl r13d, 0xa
    *(bytes<0>*)<sym> = t501;

    // 0x180b82648: or r10d, r13d
    *(bytes<0>*)<sym> = t502;

    // 0x180b8264b: and r10d, 0x1a749c4e
    *(bytes<0>*)<sym> = t503;

    // 0x180b82652: or r10d, r15d
    *(bytes<0>*)<sym> = t504;

    // 0x180b82655: shl eax, 9
    *(bytes<0>*)<sym> = t505;

    // 0x180b8265d: cmp r14, rdx
    *(bytes<0>*)<sym> = t506;

    // 0x180b8266b: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = t507;
    *(uint8_t*)0x7fff001fee46 = t508;
    *(uint8_t*)0x7fff001fee45 = t509;
    *(uint8_t*)0x7fff001fee44 = t510;
    *(uint8_t*)0x7fff001fee43 = t511;
    *(uint8_t*)0x7fff001fee42 = t512;
    *(uint8_t*)0x7fff001fee41 = t513;
    *(uint64_t*)0x7fff001fee40 = v7776;

    // 0x180b82675: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t514;
    *(uint8_t*)0x7fff001fee4e = t515;
    *(uint8_t*)0x7fff001fee4d = t516;
    *(uint8_t*)0x7fff001fee4c = t517;
    *(uint8_t*)0x7fff001fee4b = t518;
    *(uint8_t*)0x7fff001fee4a = t519;
    *(uint8_t*)0x7fff001fee49 = t520;
    *(uint64_t*)0x7fff001fee48 = v7789;

    // 0x180b82680: mov qword ptr [rdx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t521;
    *(uint8_t*)0x7fff001fee7e = t522;
    *(uint8_t*)0x7fff001fee7d = t523;
    *(uint8_t*)0x7fff001fee7c = t524;
    *(uint8_t*)0x7fff001fee7b = t525;
    *(uint8_t*)0x7fff001fee7a = t526;
    *(uint8_t*)0x7fff001fee79 = t527;
    *(uint64_t*)0x7fff001fee78 = v7802;

    // 0x180b82688: mov qword ptr [rdx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7815;

    // 0x180b82693: mov qword ptr [rdx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7828;

    // 0x180b826a1: mov qword ptr [rdx + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t528;
    *(uint8_t*)0x7fff001feefe = t529;
    *(uint8_t*)0x7fff001feefd = t530;
    *(uint8_t*)0x7fff001feefc = t531;
    *(uint8_t*)0x7fff001feefb = t532;
    *(uint8_t*)0x7fff001feefa = t533;
    *(uint8_t*)0x7fff001feef9 = t534;
    *(uint64_t*)0x7fff001feef8 = v7841;

    // 0x180b826ac: mov qword ptr [rdx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t535;
    *(uint8_t*)0x7fff001fef36 = t536;
    *(uint8_t*)0x7fff001fef35 = t537;
    *(uint8_t*)0x7fff001fef34 = t538;
    *(uint8_t*)0x7fff001fef33 = t539;
    *(uint8_t*)0x7fff001fef32 = t540;
    *(uint8_t*)0x7fff001fef31 = t541;
    *(uint64_t*)0x7fff001fef30 = v7854;

    // 0x180b826b3: mov qword ptr [rdx + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6998;

    // 0x180b826c1: mov qword ptr [rdx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t542;
    *(uint8_t*)0x7fff001fef66 = t543;
    *(uint8_t*)0x7fff001fef65 = t544;
    *(uint8_t*)0x7fff001fef64 = t545;
    *(uint8_t*)0x7fff001fef63 = t546;
    *(uint8_t*)0x7fff001fef62 = t547;
    *(uint8_t*)0x7fff001fef61 = t548;
    *(uint64_t*)0x7fff001fef60 = v7878;

    // 0x180b826cc: mov qword ptr [rdx + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t549;
    *(uint8_t*)0x7fff001fef7e = t550;
    *(uint8_t*)0x7fff001fef7d = t551;
    *(uint8_t*)0x7fff001fef7c = t552;
    *(uint8_t*)0x7fff001fef7b = t553;
    *(uint8_t*)0x7fff001fef7a = t554;
    *(uint8_t*)0x7fff001fef79 = t555;
    *(uint64_t*)0x7fff001fef78 = v7891;

    // 0x180b826d6: adc ecx, eax
    *(bytes<0>*)<sym> = t556;

    // 0x180b826d8: sub ecx, r10d
    *(bytes<0>*)<sym> = t557;

    // 0x180b826df: add ecx, 0xd3a4e27
    *(bytes<0>*)<sym> = t558;

    // 0x180b82705: mov qword ptr [rdx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7970;

    // 0x180b8274c: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8067;

    // 0x180b8278d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xe2;
    *(uint8_t*)0x7fff001fefde = 0x76;
    *(uint8_t*)0x7fff001fefdd = 0xfa;
    *(uint8_t*)0x7fff001fefdc = 0x7e;
    *(uint8_t*)0x7fff001fefdb = 0x53;
    *(uint8_t*)0x7fff001fefda = 0x14;
    *(uint8_t*)0x7fff001fefd9 = 0xcd;
    *(uint64_t*)0x7fff001fefd8 = v8134;

    // 0x180b827b0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8164;

    // 0x180b827e5: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8217;

    // 0x1804084c8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x84;
    *(uint64_t*)0x7fff001fee38 = 0x1804084cd;

    // 0x1804084d5: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x84;
    *(uint64_t*)0x7fff001feff8 = 0x1804084da;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t559;
    *(uint8_t*)0x7fff001feff6 = t560;
    *(uint8_t*)0x7fff001feff5 = t561;
    *(uint8_t*)0x7fff001feff4 = t562;
    *(uint8_t*)0x7fff001feff3 = t563;
    *(uint8_t*)0x7fff001feff2 = t564;
    *(uint8_t*)0x7fff001feff1 = t565;
    *(uint64_t*)0x7fff001feff0 = v8456;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t566;
    *(uint8_t*)0x7fff001fefee = t567;
    *(uint8_t*)0x7fff001fefed = t568;
    *(uint8_t*)0x7fff001fefec = t569;
    *(uint8_t*)0x7fff001fefeb = t570;
    *(uint8_t*)0x7fff001fefea = t571;
    *(uint8_t*)0x7fff001fefe9 = t572;
    *(uint64_t*)0x7fff001fefe8 = v8414;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t573;
    *(uint8_t*)0x7fff001fefe6 = t574;
    *(uint8_t*)0x7fff001fefe5 = t575;
    *(uint8_t*)0x7fff001fefe4 = t576;
    *(uint8_t*)0x7fff001fefe3 = t577;
    *(uint8_t*)0x7fff001fefe2 = t578;
    *(uint8_t*)0x7fff001fefe1 = t579;
    *(uint64_t*)0x7fff001fefe0 = v8448;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t580;
```
