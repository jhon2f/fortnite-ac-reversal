# Devirtualized pseudocode — chain driver_1403dd5e2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dd5e2` |
| seed | `0xcb800e83db55122e` |
| insns_emulated | `3970` |
| expected_insns | `1206` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3266 |
| raw mem_writes | 5842 |
| stmts after lifting | 9108 |
| constant-only writes before fold | 6319 |
| constant-only writes after fold  | 6319 |
| byte-stores coalesced | 645 |
| stmts killed by DCE | 5343 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x3513e403c6f52d6b
   r13 = 0xeeb8a4f6913d133d
   rsp = 0x7fff001feef0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2798)
    t2 = zext<?>(v2801)
    t3 = zext<?>(v2809)
    t4 = zext<?>(v2812)
    t5 = (v2820 >> 0x17)
    t6 = zext<?>(v2842)
    t7 = zext<?>(v2845)
    t8 = zext<?>(v2861)
    t9 = zext<?>(v2872)
   t10 = (v2862 << 0x17)
   t11 = (v2813 | v2880)
   t12 = (v2894 >> 0x2e)
   t13 = zext<?>(v2911)
   t14 = (v2912 << 0x2e)
   t15 = (v2887 & v2927)
   t16 = (v2929 | v2920)
   t17 = (v2996 - v2936)
   t18 = (v4032 >> 0x24)
   t19 = (0x8 + v4030)
   t20 = (v4041 & v4043)
   t21 = zext<?>(v4060)
   t22 = (v4061 << 0x24)
   t23 = (v4045 - v3673)
   t24 = (v4076 + v4069)
   t25 = (v4127 >> 0x24)
   t26 = (v4125 + v4136)
   t27 = (v4138 & v4043)
   t28 = zext<?>(v4161)
   t29 = zext<?>(v4164)
   t30 = (v4165 << 0x24)
   t31 = (v4173 | v4146)
   t32 = (v4398 - v4220)
   t33 = (v4220 - v4408)
   t34 = (v4513 + v4410)
   t35 = (v4604 + v4602)
   t36 = (v4606 & v4608)
   t37 = zext<?>(v4642)
   t38 = (v4643 << 0x24)
   t39 = (v4651 | v4610)
   t40 = (v4665 - v4658)
   t41 = (v4658 - v4582)
   t42 = (v4704 + v4683)
   t43 = (v5259 ^ v5257)
   t44 = (v5261 * v5257)
   t45 = (v5272 >> 0x3c)
   t46 = (v5281 >> 0x20)
   t47 = (v5283 >> (zext<64>(extract<7:0>(v5274)) & 0x3f))
   t48 = (v5290 ^ v5268)
   t49 = (v5317 * v5257)
   t50 = (v5330 ^ v5328)
   t51 = (v5332 * v5328)
   t52 = (v5343 >> 0x3c)
   t53 = (v5352 >> 0x20)
   t54 = (v5354 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
   t55 = (v5361 ^ v5339)
   t56 = (v5368 * v5328)
   t57 = (v5324 ^ v5375)
   t58 = (v5386 ^ v5379)
   t59 = (v5397 ^ v5395)
   t60 = (v5399 * v5395)
   t61 = (v5410 >> 0x3c)
   t62 = (v5419 >> 0x20)
   t63 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
   t64 = (v5428 ^ v5406)
   t65 = (v5435 * v5395)
   t66 = (v5442 ^ v5375)
   t67 = (v5455 ^ v5453)
   t68 = (v5457 * v5453)
   t69 = (v5468 >> 0x3c)
   t70 = (v5477 >> 0x20)
   t71 = (v5479 >> (zext<64>(extract<7:0>(v5470)) & 0x3f))
   t72 = (v5493 ^ v5446)
   t73 = (v5495 | v5388)
   t74 = (v5486 ^ v5464)
   t75 = (v5509 * v5453)
   t76 = (v5516 ^ v5375)
   t77 = (v5527 ^ v5520)
   t78 = (v5529 | v5502)
   t79 = concat(0x0, ((v5594 == 1) ? 0x1 : 0x0))
   t80 = (v5622 ^ v5620)
   t81 = (v5624 * v5620)
   t82 = (v5635 >> 0x3c)
   t83 = (v5644 >> 0x20)
   t84 = (v5646 >> (zext<64>(extract<7:0>(v5637)) & 0x3f))
   t85 = (v5653 ^ v5631)
   t86 = (v5660 * v5620)
   t87 = (v5667 ^ v5375)
   t88 = (v5707 + v5699)
   t89 = (v5725 ^ v5721)
   t90 = (v5727 * v5721)
   t91 = (v5738 >> 0x3c)
   t92 = (v5747 >> 0x20)
   t93 = (v5749 >> (zext<64>(extract<7:0>(v5740)) & 0x3f))
   t94 = (v5756 ^ v5734)
   t95 = (v5771 * v5721)
   t96 = (v5784 ^ v5782)
   t97 = (v5788 * v5782)
   t98 = (v5799 >> 0x3c)
   t99 = (v5808 >> 0x20)
  t100 = (v5810 >> (zext<64>(extract<7:0>(v5801)) & 0x3f))
  t101 = (v5817 ^ v5795)
  t102 = (v5824 * v5782)
  t103 = (v5831 ^ v5778)
  t104 = (v5842 ^ v5835)
  t105 = (v5866 ^ v5864)
  t106 = (v5868 * v5864)
  t107 = (v5879 >> 0x3c)
  t108 = (v5888 >> 0x20)
  t109 = (v5890 >> (zext<64>(extract<7:0>(v5881)) & 0x3f))
  t110 = (v5897 ^ v5875)
  t111 = (v5904 * v5864)
  t112 = (v5911 ^ v5778)
  t113 = (v5922 ^ v5915)
  t114 = (v5988 | v5924)
  t115 = concat(extract<63:8>(v5990), ((v5995 == 1) ? 0x1 : 0x0))
  t116 = (v6001 ^ v5999)
  t117 = (v6003 * v5999)
  t118 = (v6014 >> 0x3c)
  t119 = (v6023 >> 0x20)
  t120 = (v6025 >> (zext<64>(extract<7:0>(v6016)) & 0x3f))
  t121 = concat(extract<63:8>(v5990), 0x0)
  t122 = (v6032 ^ v6010)
  t123 = (v6046 * v5999)
  t124 = (v6053 ^ v5778)
  t125 = (v6064 ^ v6057)
  t126 = concat(0x0, ((v6071 == 1) ? 0x1 : 0x0))
  t127 = (v5786 ^ v6110)
  t128 = (v6112 * v6110)
  t129 = (v6123 >> 0x3c)
  t130 = (v6132 >> 0x20)
  t131 = (v6134 >> (zext<64>(extract<7:0>(v6125)) & 0x3f))
  t132 = (v6141 ^ v6119)
  t133 = (v6148 * v6110)
  t134 = (v6155 ^ v5778)
  t135 = (v6189 + v6166)
  t136 = zext<?>(v6440)
  t137 = zext<?>(v6447)
  t138 = zext<?>(v6455)
  t139 = zext<?>(v6463)
  t140 = zext<?>(v6466)
  t141 = zext<?>(v6476)
  t142 = zext<?>(v6485)
  t143 = zext<?>(v6488)
  t144 = zext<?>(v6497)
  t145 = concat(0x0, (((~(v6514) & ~(v6518)) == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, (((~(v6531) & ~(v6535)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v6539)
  t148 = zext<?>(v6542)
  t149 = (v6551 << 0x17)
  t150 = (v6498 | v6553)
  t151 = (v6438 >> 0x17)
  t152 = concat(0x0, ((v6583 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v6591)
  t154 = zext<?>(v6602)
  t155 = zext<?>(v6610)
  t156 = concat(0x0, (((~(v6628) & ~(v6632)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v6643)
  t158 = zext<?>(v6646)
  t159 = concat(0x0, ((v6653 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v6657)
  t161 = zext<?>(v6665)
  t162 = zext<?>(v6706)
  t163 = zext<?>(v6730)
  t164 = (v6731 << 0x2e)
  t165 = (v6560 & v6746)
  t166 = (v6748 | v6739)
  t167 = (v6771 * v6773)
  t168 = (v6779 * v6773)
  t169 = (v6773 - v6755)
  t170 = (v6775 - v6799)
  t171 = (v6781 - v6799)
  t172 = -(v6799)
  t173 = (v6961 << 0x17)
  t174 = (v6448 | v6963)
  t175 = (v6994 >> 0x2e)
  t176 = concat(0x0, ((v7015 == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v7019)
  t178 = zext<?>(v7027)
  t179 = (v6970 & v7036)
  t180 = (v7028 << 0x2e)
  t181 = (v7038 | v7045)
  t182 = (v7052 >> 0x2)
  t183 = (v7104 - v7059)
  t184 = -(v7059)
  t185 = (v7193 | v5844)
  t186 = concat(extract<63:8>(v6592), 0x1)
  t187 = (v7195 | v5924)
  t188 = concat(extract<63:8>(v6953), ((v7259 == 0) ? 0x1 : 0x0))
  t189 = concat(extract<63:8>(v6953), (((v7259 == 0) ? 0x1 : 0x0) | 0x1))
  t190 = concat(extract<63:8>(v6953), ((((v7259 == 0) ? 0x1 : 0x0) | 0x1) & 0xd))
  t191 = zext<?>(v7315)
  t192 = (v7336 * v7329)
  t193 = (v7365 * v7329)
  t194 = (v7400 * v7329)
  t195 = (v7543 * v7545)
  t196 = (v7551 * v7545)
  t197 = (v7724 * v7329)
  t198 = (v7734 + v7742)
  t199 = (v7937 & 0xffffffffffffff00)
  t200 = (v7946 | v7939)
  t201 = (v7948 * v7955)
  t202 = -(v7851)
  t203 = (v7975 + v7963)
  t204 = (v8119 * v8127)
  t205 = (v8178 - v8170)
  t206 = (v8188 + v8180)
  t207 = (v8442 * v8127)
  t208 = (v8484 - v8477)
  t209 = (v8494 + v8486)
  t210 = (v8757 + v6159)
  t211 = zext<?>(v9758)
  t212 = zext<?>(v9835)
  t213 = zext<?>(v9912)
  t214 = zext<?>(v10065)
  t215 = zext<?>(v10294)
  t216 = zext<?>(v10333)
  t217 = zext<?>(v10410)
  t218 = zext<?>(v10563)
  t219 = (v10759 * 0x4)
  t220 = (v10962 | v10757)
  t221 = zext<?>(v11351)
  t222 = zext<?>(v11472)
  t223 = zext<?>(v11863)
  t224 = zext<?>(v11984)
  t225 = zext<?>(v12045)
  t226 = zext<?>(v12106)
  t227 = (0x10 + v13049)
  t228 = (v13049 >> 0x2a)
  t229 = (v13053 & v13062)
  t230 = zext<?>(v13079)
  t231 = (v13080 << 0x2a)
  t232 = (v13088 | v13064)
  t233 = (v13149 - v13095)
  t234 = (v13282 >> 0x2a)
  t235 = (v13047 + v13291)
  t236 = (v13293 & v13062)
  t237 = zext<?>(v13310)
  t238 = (v13311 << 0x2a)
  t239 = (v13359 | v13295)
  t240 = (v13529 - v13366)
  t241 = zext<?>(v17497)
  t242 = zext<?>(v17502)
  t243 = (v17510 >> 0x1c)
  t244 = concat(0x0, (((~(v17530) & ~(v17534)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v17538)
  t246 = (v17549 << 0x1c)
  t247 = (v17503 | v17553)
  t248 = zext<?>(v17567)
  t249 = (v17512 >> 0x38)
  t250 = concat(extract<63:8>(v17568), (((~(v17584) & ~(v17588)) == 1) ? 0x1 : 0x0))
  t251 = concat(extract<63:8>(v17539), ((v17597 == 1) ? 0x1 : 0x0))
  t252 = concat(0x0, ((((~(v17530) & ~(v17534)) == 1) ? 0x1 : 0x0) & ((v17597 == 1) ? 0x1 : 0x0)))
  t253 = concat(0x0, (((((~(v17530) & ~(v17534)) == 1) ? 0x1 : 0x0) & ((v17597 == 1) ? 0x1 : 0x0)) | (((~(v17584) & ~(v17588)) == 1) ? 0x1 : 0x0)))
  t254 = concat(0x0, ((((((~(v17530) & ~(v17534)) == 1) ? 0x1 : 0x0) & ((v17597 == 1) ? 0x1 : 0x0)) | (((~(v17584) & ~(v17588)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v17575)))
  t255 = zext<?>(v17624)
  t256 = (v17625 << 0x38)
  t257 = (v17560 & v17634)
  t258 = (v17636 | v17627)
  t259 = (v17673 - v17643)
  t260 = (v17687 - v17643)
  t261 = concat(extract<63:8>(v17864), 0x0)
  t262 = (v19207 ^ v18769)
  t263 = (v19209 * v18769)
  t264 = (v19220 >> 0x3c)
  t265 = (v19229 >> 0x20)
  t266 = (v19231 >> (zext<64>(extract<7:0>(v19222)) & 0x3f))
  t267 = (v19238 ^ v19216)
  t268 = (v19290 * v18769)
  t269 = (v19303 ^ v19301)
  t270 = (v19305 * v19301)
  t271 = (v19316 >> 0x3c)
  t272 = (v19325 >> 0x20)
  t273 = (v19327 >> (zext<64>(extract<7:0>(v19318)) & 0x3f))
  t274 = (v19334 ^ v19312)
  t275 = (v19341 * v19301)
  t276 = (v19297 ^ v19348)
  t277 = (v19359 ^ v19352)
  t278 = (v19370 ^ v19368)
  t279 = (v19372 * v19368)
  t280 = (v19383 >> 0x3c)
  t281 = (v19392 >> 0x20)
  t282 = (v19394 >> (zext<64>(extract<7:0>(v19385)) & 0x3f))
  t283 = (v19401 ^ v19379)
  t284 = (v19408 * v19368)
  t285 = (v19415 ^ v19348)
  t286 = (v19428 ^ v19426)
  t287 = (v19430 * v19426)
  t288 = (v19441 >> 0x3c)
  t289 = (v19450 >> 0x20)
  t290 = (v19452 >> (zext<64>(extract<7:0>(v19443)) & 0x3f))
  t291 = (v19466 ^ v19419)
  t292 = (v19468 | v19361)
  t293 = (v19459 ^ v19437)
  t294 = (v19482 * v19426)
  t295 = (v19489 ^ v19348)
  t296 = (v19500 ^ v19493)
  t297 = (v19502 | v19475)
  t298 = concat(0x0, ((v19542 == 1) ? 0x1 : 0x0))
  t299 = (v19555 ^ v19553)
  t300 = (v19557 * v19553)
  t301 = (v19568 >> 0x3c)
  t302 = (v19577 >> 0x20)
  t303 = (v19579 >> (zext<64>(extract<7:0>(v19570)) & 0x3f))
  t304 = (v19586 ^ v19564)
  t305 = (v19593 * v19553)
  t306 = (v19600 ^ v19348)
  t307 = (v19648 + v19640)
  t308 = (v19817 * v19205)
  t309 = (v19819 + v19801)
  t310 = (v19801 + v19205)
  t311 = (v20369 & v20365)
  t312 = (v20371 - v20378)
  t313 = (v20367 - v20378)
  t314 = (v20784 + v20378)
  t315 = (v20788 - v20784)
  t316 = (v21256 & v21254)
  t317 = (v21252 | v21258)
  t318 = -(v21265)
  t319 = (v21254 - v21265)
  t320 = (v21280 + v21265)
  t321 = (v21294 - v21280)
  t322 = concat(extract<63:8>(v21808), 0x0)
  t323 = (v22296 + v19604)
  t324 = zext<?>(v23305)
  t325 = zext<?>(v23382)
  t326 = zext<?>(v23535)
  t327 = zext<?>(v23802)
  t328 = zext<?>(v23879)
  t329 = extract<63:56>(v2048)
  t330 = extract<55:48>(v2048)
  t331 = extract<47:40>(v2048)
  t332 = extract<39:32>(v2048)
  t333 = extract<31:24>(v2048)
  t334 = extract<23:16>(v2048)
  t335 = extract<15:8>(v2048)
  t336 = extract<63:56>(v2050)
  t337 = extract<55:48>(v2050)
  t338 = extract<47:40>(v2050)
  t339 = extract<39:32>(v2050)
  t340 = extract<31:24>(v2050)
  t341 = extract<23:16>(v2050)
  t342 = extract<15:8>(v2050)
  t343 = extract<63:56>(v2054)
  t344 = extract<55:48>(v2054)
  t345 = extract<47:40>(v2054)
  t346 = extract<39:32>(v2054)
  t347 = extract<31:24>(v2054)
  t348 = extract<23:16>(v2054)
  t349 = extract<15:8>(v2054)
  t350 = extract<63:56>(v2058)
  t351 = extract<55:48>(v2058)
  t352 = extract<47:40>(v2058)
  t353 = extract<39:32>(v2058)
  t354 = extract<31:24>(v2058)
  t355 = extract<23:16>(v2058)
  t356 = extract<15:8>(v2058)
  t357 = extract<63:56>(v2056)
  t358 = extract<55:48>(v2056)
  t359 = extract<47:40>(v2056)
  t360 = extract<39:32>(v2056)
  t361 = extract<31:24>(v2056)
  t362 = extract<23:16>(v2056)
  t363 = extract<15:8>(v2056)
  t364 = extract<63:56>(v2051)
  t365 = extract<55:48>(v2051)
  t366 = extract<47:40>(v2051)
  t367 = extract<39:32>(v2051)
  t368 = extract<31:24>(v2051)
  t369 = extract<23:16>(v2051)
  t370 = extract<15:8>(v2051)
  t371 = extract<63:56>(v2053)
  t372 = extract<55:48>(v2053)
  t373 = extract<47:40>(v2053)
  t374 = extract<39:32>(v2053)
  t375 = extract<31:24>(v2053)
  t376 = extract<23:16>(v2053)
  t377 = extract<15:8>(v2053)
  t378 = extract<63:56>(v2055)
  t379 = extract<55:48>(v2055)
  t380 = extract<47:40>(v2055)
  t381 = extract<39:32>(v2055)
  t382 = extract<31:24>(v2055)
  t383 = extract<23:16>(v2055)
  t384 = extract<15:8>(v2055)
  t385 = extract<63:56>(v2057)
  t386 = extract<55:48>(v2057)
  t387 = extract<47:40>(v2057)
  t388 = extract<39:32>(v2057)
  t389 = extract<31:24>(v2057)
  t390 = extract<23:16>(v2057)
  t391 = extract<15:8>(v2057)
  t392 = extract<63:56>(v2403)
  t393 = extract<55:48>(v2403)
  t394 = extract<47:40>(v2403)
  t395 = extract<39:32>(v2403)
  t396 = extract<31:24>(v2403)
  t397 = extract<23:16>(v2403)
  t398 = extract<15:8>(v2403)
  t399 = extract<63:56>(v2059)
  t400 = extract<55:48>(v2059)
  t401 = extract<47:40>(v2059)
  t402 = extract<39:32>(v2059)
  t403 = extract<31:24>(v2059)
  t404 = extract<23:16>(v2059)
  t405 = extract<15:8>(v2059)
  t406 = extract<63:56>(v2049)
  t407 = extract<55:48>(v2049)
  t408 = extract<47:40>(v2049)
  t409 = extract<39:32>(v2049)
  t410 = extract<31:24>(v2049)
  t411 = extract<23:16>(v2049)
  t412 = extract<15:8>(v2049)
  t413 = extract<31:0>(v2792)
  t414 = (v2798 & 0x7fffff)
  t415 = extract<31:0>((0x18 + v2792))
  t416 = (v2809 & 0x7fffff)
  t417 = extract<63:56>(v2792)
  t418 = extract<55:48>(v2792)
  t419 = extract<47:40>(v2792)
  t420 = extract<39:32>(v2792)
  t421 = extract<31:24>(v2792)
  t422 = extract<23:16>(v2792)
  t423 = extract<15:8>(v2792)
  t424 = extract<31:0>(v2835)
  t425 = (v2842 & 0x7fffff)
  t426 = (v2812 - v2801)
  t427 = (extract<31:0>(v2835) + zext<?>(v2855))
  t428 = (v2861 & 0x7fffff)
  t429 = (v2872 - v2845)
  t430 = (extract<31:0>(v2896) + zext<?>(v2905))
  t431 = extract<63:56>(v3266)
  t432 = extract<55:48>(v3266)
  t433 = extract<47:40>(v3266)
  t434 = extract<39:32>(v3266)
  t435 = extract<31:24>(v3266)
  t436 = extract<23:16>(v3266)
  t437 = extract<15:8>(v3266)
  t438 = extract<63:56>(v3279)
  t439 = extract<55:48>(v3279)
  t440 = extract<47:40>(v3279)
  t441 = extract<39:32>(v3279)
  t442 = extract<31:24>(v3279)
  t443 = extract<23:16>(v3279)
  t444 = extract<15:8>(v3279)
  t445 = extract<63:56>(v3305)
  t446 = extract<55:48>(v3305)
  t447 = extract<47:40>(v3305)
  t448 = extract<39:32>(v3305)
  t449 = extract<31:24>(v3305)
  t450 = extract<23:16>(v3305)
  t451 = extract<15:8>(v3305)
  t452 = extract<63:56>(v3331)
  t453 = extract<55:48>(v3331)
  t454 = extract<47:40>(v3331)
  t455 = extract<39:32>(v3331)
  t456 = extract<31:24>(v3331)
  t457 = extract<23:16>(v3331)
  t458 = extract<15:8>(v3331)
  t459 = extract<63:56>(v3357)
  t460 = extract<55:48>(v3357)
  t461 = extract<47:40>(v3357)
  t462 = extract<39:32>(v3357)
  t463 = extract<31:24>(v3357)
  t464 = extract<23:16>(v3357)
  t465 = extract<15:8>(v3357)
  t466 = extract<63:56>(v3383)
  t467 = extract<55:48>(v3383)
  t468 = extract<47:40>(v3383)
  t469 = extract<39:32>(v3383)
  t470 = extract<31:24>(v3383)
  t471 = extract<23:16>(v3383)
  t472 = extract<15:8>(v3383)
  t473 = extract<63:56>(v3409)
  t474 = extract<55:48>(v3409)
  t475 = extract<47:40>(v3409)
  t476 = extract<39:32>(v3409)
  t477 = extract<31:24>(v3409)
  t478 = extract<23:16>(v3409)
  t479 = extract<15:8>(v3409)
  t480 = extract<63:56>(v3422)
  t481 = extract<55:48>(v3422)
  t482 = extract<47:40>(v3422)
  t483 = extract<39:32>(v3422)
  t484 = extract<31:24>(v3422)
  t485 = extract<23:16>(v3422)
  t486 = extract<15:8>(v3422)
  t487 = extract<63:56>(v3435)
  t488 = extract<55:48>(v3435)
  t489 = extract<47:40>(v3435)
  t490 = extract<39:32>(v3435)
  t491 = extract<31:24>(v3435)
  t492 = extract<23:16>(v3435)
  t493 = extract<15:8>(v3435)
  t494 = (v4045 - 0x8)
  t495 = (extract<31:0>(v4034) + zext<?>(v4054))
  t496 = (v4146 - v4136)
  t497 = extract<31:0>(v4129)
  t498 = (v4161 + zext<?>(v4155))
  t499 = (v4610 - v4602)
  t500 = (extract<31:0>(v4129) + zext<?>(v4636))
  t501 = extract<63:56>(v5671)
  t502 = extract<55:48>(v5671)
  t503 = extract<47:40>(v5671)
  t504 = extract<39:32>(v5671)
  t505 = extract<31:24>(v5671)
  t506 = extract<23:16>(v5671)
  t507 = extract<15:8>(v5671)
  t508 = extract<63:56>(v5844)
  t509 = extract<55:48>(v5844)
  t510 = extract<47:40>(v5844)
  t511 = extract<39:32>(v5844)
  t512 = extract<31:24>(v5844)
  t513 = extract<23:16>(v5844)
  t514 = extract<15:8>(v5844)
  t515 = extract<63:56>(v5924)
  t516 = extract<55:48>(v5924)
  t517 = extract<47:40>(v5924)
  t518 = extract<39:32>(v5924)
  t519 = extract<31:24>(v5924)
  t520 = extract<23:16>(v5924)
  t521 = extract<15:8>(v5924)
  t522 = extract<63:56>(v6066)
  t523 = extract<55:48>(v6066)
  t524 = extract<47:40>(v6066)
  t525 = extract<39:32>(v6066)
  t526 = extract<31:24>(v6066)
  t527 = extract<23:16>(v6066)
  t528 = extract<15:8>(v6066)
  t529 = extract<63:56>(v6159)
  t530 = extract<55:48>(v6159)
  t531 = extract<47:40>(v6159)
  t532 = extract<39:32>(v6159)
  t533 = extract<31:24>(v6159)
  t534 = extract<23:16>(v6159)
  t535 = extract<15:8>(v6159)
  t536 = extract<31:0>((v4604 + v6436))
  t537 = (v6440 & 0x7fffff)
  t538 = (v6440 | 0x3)
  t539 = extract<31:0>((0x1ae + v4604))
  t540 = (v6463 & 0x7fffff)
  t541 = -(v6455)
  t542 = extract<31:0>((v4604 + v6477))
  t543 = (v6485 + 0x1ae)
  t544 = (v6488 & 0x7fffff)
  t545 = (v6447 - v6466)
  t546 = (v6497 - v6466)
  t547 = extract<31:0>(v6520)
  t548 = (v6539 - extract<31:0>(v6537))
  t549 = (v6447 - 0x1ab)
  t550 = (extract<31:0>(v6567) + extract<31:0>(v6589))
  t551 = (v6591 & 0x1ff)
  t552 = (extract<31:0>(v6520) + v6602)
  t553 = (v6542 - v6610)
  t554 = extract<31:0>(v6537)
  t555 = (v6643 + v6602)
  t556 = (extract<31:0>(v6655) & extract<31:0>(v6537))
  t557 = (v6657 | extract<31:0>(v6634))
  t558 = (v6610 - v6602)
  t559 = (v6665 - zext<?>(v6675))
  t560 = -(v6706)
  t561 = (v6591 & 0x7fffff)
  t562 = (extract<31:0>(v7017) & extract<31:0>(v6589))
  t563 = (v7019 + extract<31:0>(v6996))
  t564 = extract<63:56>(v6953)
  t565 = extract<55:48>(v6953)
  t566 = extract<47:40>(v6953)
  t567 = extract<39:32>(v6953)
  t568 = extract<31:24>(v6953)
  t569 = extract<23:16>(v6953)
  t570 = extract<15:8>(v6953)
  t571 = extract<63:56>(v7191)
  t572 = extract<55:48>(v7191)
  t573 = extract<47:40>(v7191)
  t574 = extract<39:32>(v7191)
  t575 = extract<31:24>(v7191)
  t576 = extract<23:16>(v7191)
  t577 = extract<15:8>(v7191)
  t578 = ((((v7259 == 0) ? 0x1 : 0x0) | 0x1) & 0xd)
  t579 = zext<?>(v7314)
  t580 = extract<63:56>(v7342)
  t581 = extract<55:48>(v7342)
  t582 = extract<47:40>(v7342)
  t583 = extract<39:32>(v7342)
  t584 = extract<31:24>(v7342)
  t585 = extract<23:16>(v7342)
  t586 = extract<15:8>(v7342)
  t587 = extract<63:56>(v7377)
  t588 = extract<55:48>(v7377)
  t589 = extract<47:40>(v7377)
  t590 = extract<39:32>(v7377)
  t591 = extract<31:24>(v7377)
  t592 = extract<23:16>(v7377)
  t593 = extract<15:8>(v7377)
  t594 = extract<63:56>(v7329)
  t595 = extract<55:48>(v7329)
  t596 = extract<47:40>(v7329)
  t597 = extract<39:32>(v7329)
  t598 = extract<31:24>(v7315)
  t599 = extract<23:16>(v7315)
  t600 = extract<15:8>(v7315)
  t601 = extract<63:56>(v7423)
  t602 = extract<55:48>(v7423)
  t603 = extract<47:40>(v7423)
  t604 = extract<39:32>(v7423)
  t605 = extract<31:24>(v7423)
  t606 = extract<23:16>(v7423)
  t607 = extract<15:8>(v7423)
  t608 = extract<63:56>(v7746)
  t609 = extract<55:48>(v7746)
  t610 = extract<47:40>(v7746)
  t611 = extract<39:32>(v7746)
  t612 = extract<31:24>(v7746)
  t613 = extract<23:16>(v7746)
  t614 = extract<15:8>(v7746)
  t615 = extract<63:56>(v7995)
  t616 = extract<55:48>(v7995)
  t617 = extract<47:40>(v7995)
  t618 = extract<39:32>(v7995)
  t619 = extract<31:24>(v7995)
  t620 = extract<23:16>(v7995)
  t621 = extract<15:8>(v7995)
  t622 = extract<63:56>(v8133)
  t623 = extract<55:48>(v8133)
  t624 = extract<47:40>(v8133)
  t625 = extract<39:32>(v8133)
  t626 = extract<31:24>(v8133)
  t627 = extract<23:16>(v8133)
  t628 = extract<15:8>(v8133)
  t629 = extract<63:56>(v8454)
  t630 = extract<55:48>(v8454)
  t631 = extract<47:40>(v8454)
  t632 = extract<39:32>(v8454)
  t633 = extract<31:24>(v8454)
  t634 = extract<23:16>(v8454)
  t635 = extract<15:8>(v8454)
  t636 = extract<63:56>(v8978)
  t637 = extract<55:48>(v8978)
  t638 = extract<47:40>(v8978)
  t639 = extract<39:32>(v8978)
  t640 = extract<31:24>(v8978)
  t641 = extract<23:16>(v8978)
  t642 = extract<15:8>(v8978)
  t643 = extract<63:56>(v8984)
  t644 = extract<55:48>(v8984)
  t645 = extract<47:40>(v8984)
  t646 = extract<39:32>(v8984)
  t647 = extract<31:24>(v8984)
  t648 = extract<23:16>(v8984)
  t649 = extract<15:8>(v8984)
  t650 = extract<63:56>(v8988)
  t651 = extract<55:48>(v8988)
  t652 = extract<47:40>(v8988)
  t653 = extract<39:32>(v8988)
  t654 = extract<31:24>(v8988)
  t655 = extract<23:16>(v8988)
  t656 = extract<15:8>(v8988)
  t657 = extract<63:56>(v8990)
  t658 = extract<55:48>(v8990)
  t659 = extract<47:40>(v8990)
  t660 = extract<39:32>(v8990)
  t661 = extract<31:24>(v8990)
  t662 = extract<23:16>(v8990)
  t663 = extract<15:8>(v8990)
  t664 = extract<63:56>(v8998)
  t665 = extract<55:48>(v8998)
  t666 = extract<47:40>(v8998)
  t667 = extract<39:32>(v8998)
  t668 = extract<31:24>(v8998)
  t669 = extract<23:16>(v8998)
  t670 = extract<15:8>(v8998)
  t671 = extract<63:56>(v9010)
  t672 = extract<55:48>(v9010)
  t673 = extract<47:40>(v9010)
  t674 = extract<39:32>(v9010)
  t675 = extract<31:24>(v9010)
  t676 = extract<23:16>(v9010)
  t677 = extract<15:8>(v9010)
  t678 = extract<63:56>(v9278)
  t679 = extract<55:48>(v9278)
  t680 = extract<47:40>(v9278)
  t681 = extract<39:32>(v9278)
  t682 = extract<31:24>(v9278)
  t683 = extract<23:16>(v9278)
  t684 = extract<15:8>(v9278)
  t685 = extract<63:56>(v9325)
  t686 = extract<55:48>(v9325)
  t687 = extract<47:40>(v9325)
  t688 = extract<39:32>(v9325)
  t689 = extract<31:24>(v9325)
  t690 = extract<23:16>(v9325)
  t691 = extract<15:8>(v9325)
  t692 = extract<63:56>(v9403)
  t693 = extract<55:48>(v9403)
  t694 = extract<47:40>(v9403)
  t695 = extract<39:32>(v9403)
  t696 = extract<31:24>(v9403)
  t697 = extract<23:16>(v9403)
  t698 = extract<15:8>(v9403)
  t699 = extract<63:56>(v9012)
  t700 = extract<55:48>(v9012)
  t701 = extract<47:40>(v9012)
  t702 = extract<39:32>(v9012)
  t703 = extract<31:24>(v9012)
  t704 = extract<23:16>(v9012)
  t705 = extract<15:8>(v9012)
  t706 = extract<63:56>(v9014)
  t707 = extract<55:48>(v9014)
  t708 = extract<47:40>(v9014)
  t709 = extract<39:32>(v9014)
  t710 = extract<31:24>(v9014)
  t711 = extract<23:16>(v9014)
  t712 = extract<15:8>(v9014)
  t713 = extract<63:56>(v9020)
  t714 = extract<55:48>(v9020)
  t715 = extract<47:40>(v9020)
  t716 = extract<39:32>(v9020)
  t717 = extract<31:24>(v9020)
  t718 = extract<23:16>(v9020)
  t719 = extract<15:8>(v9020)
  t720 = extract<63:56>(v9030)
  t721 = extract<55:48>(v9030)
  t722 = extract<47:40>(v9030)
  t723 = extract<39:32>(v9030)
  t724 = extract<31:24>(v9030)
  t725 = extract<23:16>(v9030)
  t726 = extract<15:8>(v9030)
  t727 = concat(v9091, v9092, v9093, v9094, v9095, v9096, v9097, v9098, v9072, v9073, v9074, v9075, v9076, v9077, v9078, v9079)
  t728 = concat(v9121, v9122, v9123, v9124, v9125, v9126, v9127, v9128, v9102, v9103, v9104, v9105, v9106, v9107, v9108, v9109)
  t729 = concat(v9162, v9163, v9164, v9165, v9166, v9167, v9168, v9169, v9151, v9152, v9153, v9154, v9155, v9156, v9157, v9158)
  t730 = concat(v9268, v9269, v9270, v9271, v9272, v9273, v9274, v9275, v9230, v9231, v9232, v9233, v9234, v9235, v9236, v9237)
  t731 = concat(v9458, v9459, v9460, v9461, v9462, v9463, v9464, v9465, v9447, v9448, v9449, v9450, v9451, v9452, v9453, v9454)
  t732 = concat(v9480, v9481, v9482, v9483, v9484, v9485, v9486, v9487, v9469, v9470, v9471, v9472, v9473, v9474, v9475, v9476)
  t733 = concat(v9521, v9522, v9523, v9524, v9525, v9526, v9527, v9528, v9502, v9503, v9504, v9505, v9506, v9507, v9508, v9509)
  t734 = concat(v9611, v9612, v9613, v9614, v9615, v9616, v9617, v9618, v9592, v9593, v9594, v9595, v9596, v9597, v9598, v9599)
  t735 = extract<63:56>(v10759)
  t736 = extract<55:48>(v10759)
  t737 = extract<47:40>(v10759)
  t738 = extract<39:32>(v10759)
  t739 = extract<31:24>(v10759)
  t740 = extract<23:16>(v10759)
  t741 = extract<15:8>(v10759)
  t742 = extract<63:56>(v10782)
  t743 = extract<55:48>(v10782)
  t744 = extract<47:40>(v10782)
  t745 = extract<39:32>(v10782)
  t746 = extract<31:24>(v10782)
  t747 = extract<23:16>(v10782)
  t748 = extract<15:8>(v10782)
  t749 = extract<63:56>(v10795)
  t750 = extract<55:48>(v10795)
  t751 = extract<47:40>(v10795)
  t752 = extract<39:32>(v10795)
  t753 = extract<31:24>(v10795)
  t754 = extract<23:16>(v10795)
  t755 = extract<15:8>(v10795)
  t756 = extract<63:56>(v10772)
  t757 = extract<55:48>(v10772)
  t758 = extract<47:40>(v10772)
  t759 = extract<39:32>(v10772)
  t760 = extract<31:24>(v10772)
  t761 = extract<23:16>(v10772)
  t762 = extract<15:8>(v10772)
  t763 = extract<63:56>(v10774)
  t764 = extract<55:48>(v10774)
  t765 = extract<47:40>(v10774)
  t766 = extract<39:32>(v10774)
  t767 = extract<31:24>(v10774)
  t768 = extract<23:16>(v10774)
  t769 = extract<15:8>(v10774)
  t770 = extract<63:56>(v10810)
  t771 = extract<55:48>(v10810)
  t772 = extract<47:40>(v10810)
  t773 = extract<39:32>(v10810)
  t774 = extract<31:24>(v10810)
  t775 = extract<23:16>(v10810)
  t776 = extract<15:8>(v10810)
  t777 = extract<63:56>(v11044)
  t778 = extract<55:48>(v11044)
  t779 = extract<47:40>(v11044)
  t780 = extract<39:32>(v11044)
  t781 = extract<31:24>(v11044)
  t782 = extract<23:16>(v11044)
  t783 = extract<15:8>(v11044)
  t784 = extract<63:56>(v11057)
  t785 = extract<55:48>(v11057)
  t786 = extract<47:40>(v11057)
  t787 = extract<39:32>(v11057)
  t788 = extract<31:24>(v11057)
  t789 = extract<23:16>(v11057)
  t790 = extract<15:8>(v11057)
  t791 = extract<63:56>(v11061)
  t792 = extract<55:48>(v11061)
  t793 = extract<47:40>(v11061)
  t794 = extract<39:32>(v11061)
  t795 = extract<31:24>(v11061)
  t796 = extract<23:16>(v11061)
  t797 = extract<15:8>(v11061)
  t798 = extract<63:56>(v11087)
  t799 = extract<55:48>(v11087)
  t800 = extract<47:40>(v11087)
  t801 = extract<39:32>(v11087)
  t802 = extract<31:24>(v11087)
  t803 = extract<23:16>(v11087)
  t804 = extract<15:8>(v11087)
  t805 = extract<63:56>(v11222)
  t806 = extract<55:48>(v11222)
  t807 = extract<47:40>(v11222)
  t808 = extract<39:32>(v11222)
  t809 = extract<31:24>(v11222)
  t810 = extract<23:16>(v11222)
  t811 = extract<15:8>(v11222)
  t812 = extract<63:56>(v11220)
  t813 = extract<55:48>(v11220)
  t814 = extract<47:40>(v11220)
  t815 = extract<39:32>(v11220)
  t816 = extract<31:24>(v11220)
  t817 = extract<23:16>(v11220)
  t818 = extract<15:8>(v11220)
  t819 = extract<63:56>(v11218)
  t820 = extract<55:48>(v11218)
  t821 = extract<47:40>(v11218)
  t822 = extract<39:32>(v11218)
  t823 = extract<31:24>(v11218)
  t824 = extract<23:16>(v11218)
  t825 = extract<15:8>(v11218)
  t826 = extract<63:56>(v11224)
  t827 = extract<55:48>(v11224)
  t828 = extract<47:40>(v11224)
  t829 = extract<39:32>(v11224)
  t830 = extract<31:24>(v11224)
  t831 = extract<23:16>(v11224)
  t832 = extract<15:8>(v11224)
  t833 = concat(v11293, v11294, v11295, v11296, v11297, v11298, v11299, v11300, v11282, v11283, v11284, v11285, v11286, v11287, v11288, v11289)
  t834 = concat(v11161, v11162, v11163, v11164, v11165, v11166, v11167, v11168, v11271, v11272, v11273, v11274, v11275, v11276, v11277, v11278)
  t835 = concat(v10069, v10070, v10071, v10072, v10073, v10074, v10075, v10076, v11238, v11239, v11240, v11241, v11242, v11243, v11244, v11245)
  t836 = concat(v11227, v11228, v11229, v11230, v11231, v11232, v11233, v11234, v9924, v9925, v9926, v9927, v9928, v9929, v9930, v9931)
  t837 = concat(v11064, v11065, v11066, v11067, v11068, v11069, v11070, v11071, v9847, v9848, v9849, v9850, v9851, v9852, v9853, v9854)
  t838 = concat(v9762, v9763, v9764, v9765, v9766, v9767, v9768, v9769, v11047, v11048, v11049, v11050, v11051, v11052, v11053, v11054)
  t839 = extract<63:56>(v12157)
  t840 = extract<55:48>(v12157)
  t841 = extract<47:40>(v12157)
  t842 = extract<39:32>(v12157)
  t843 = extract<31:24>(v12157)
  t844 = extract<23:16>(v12157)
  t845 = extract<15:8>(v12157)
  t846 = extract<63:56>(v12195)
  t847 = extract<55:48>(v12195)
  t848 = extract<47:40>(v12195)
  t849 = extract<39:32>(v12195)
  t850 = extract<31:24>(v12195)
  t851 = extract<23:16>(v12195)
  t852 = extract<15:8>(v12195)
  t853 = extract<63:56>(v12201)
  t854 = extract<55:48>(v12201)
  t855 = extract<47:40>(v12201)
  t856 = extract<39:32>(v12201)
  t857 = extract<31:24>(v12201)
  t858 = extract<23:16>(v12201)
  t859 = extract<15:8>(v12201)
  t860 = extract<63:56>(v12205)
  t861 = extract<55:48>(v12205)
  t862 = extract<47:40>(v12205)
  t863 = extract<39:32>(v12205)
  t864 = extract<31:24>(v12205)
  t865 = extract<23:16>(v12205)
  t866 = extract<15:8>(v12205)
  t867 = extract<63:56>(v12207)
  t868 = extract<55:48>(v12207)
  t869 = extract<47:40>(v12207)
  t870 = extract<39:32>(v12207)
  t871 = extract<31:24>(v12207)
  t872 = extract<23:16>(v12207)
  t873 = extract<15:8>(v12207)
  t874 = extract<63:56>(v12215)
  t875 = extract<55:48>(v12215)
  t876 = extract<47:40>(v12215)
  t877 = extract<39:32>(v12215)
  t878 = extract<31:24>(v12215)
  t879 = extract<23:16>(v12215)
  t880 = extract<15:8>(v12215)
  t881 = extract<63:56>(v12229)
  t882 = extract<55:48>(v12229)
  t883 = extract<47:40>(v12229)
  t884 = extract<39:32>(v12229)
  t885 = extract<31:24>(v12229)
  t886 = extract<23:16>(v12229)
  t887 = extract<15:8>(v12229)
  t888 = extract<63:56>(v12231)
  t889 = extract<55:48>(v12231)
  t890 = extract<47:40>(v12231)
  t891 = extract<39:32>(v12231)
  t892 = extract<31:24>(v12231)
  t893 = extract<23:16>(v12231)
  t894 = extract<15:8>(v12231)
  t895 = extract<63:56>(v12237)
  t896 = extract<55:48>(v12237)
  t897 = extract<47:40>(v12237)
  t898 = extract<39:32>(v12237)
  t899 = extract<31:24>(v12237)
  t900 = extract<23:16>(v12237)
  t901 = extract<15:8>(v12237)
  t902 = extract<63:56>(v12247)
  t903 = extract<55:48>(v12247)
  t904 = extract<47:40>(v12247)
  t905 = extract<39:32>(v12247)
  t906 = extract<31:24>(v12247)
  t907 = extract<23:16>(v12247)
  t908 = extract<15:8>(v12247)
  t909 = extract<63:56>(v13008)
  t910 = extract<55:48>(v13008)
  t911 = extract<47:40>(v13008)
  t912 = extract<39:32>(v13008)
  t913 = extract<31:24>(v13008)
  t914 = extract<23:16>(v13008)
  t915 = extract<15:8>(v13008)
  t916 = extract<63:56>(v13021)
  t917 = extract<55:48>(v13021)
  t918 = extract<47:40>(v13021)
  t919 = extract<39:32>(v13021)
  t920 = extract<31:24>(v13021)
  t921 = extract<23:16>(v13021)
  t922 = extract<15:8>(v13021)
  t923 = extract<63:56>(v13034)
  t924 = extract<55:48>(v13034)
  t925 = extract<47:40>(v13034)
  t926 = extract<39:32>(v13034)
  t927 = extract<31:24>(v13034)
  t928 = extract<23:16>(v13034)
  t929 = extract<15:8>(v13034)
  t930 = (v13064 - 0x10)
  t931 = (extract<31:0>(v13055) + zext<?>(v13073))
  t932 = extract<63:56>(v13243)
  t933 = extract<55:48>(v13243)
  t934 = extract<47:40>(v13243)
  t935 = extract<39:32>(v13243)
  t936 = extract<31:24>(v13243)
  t937 = extract<23:16>(v13243)
  t938 = extract<15:8>(v13243)
  t939 = extract<63:56>(v13047)
  t940 = extract<55:48>(v13047)
  t941 = extract<47:40>(v13047)
  t942 = extract<39:32>(v13047)
  t943 = extract<31:24>(v13047)
  t944 = extract<23:16>(v13047)
  t945 = extract<15:8>(v13047)
  t946 = (v13295 - v13291)
  t947 = (extract<31:0>(v13284) + zext<?>(v13304))
  t948 = extract<31:0>(v17493)
  t949 = (v17497 & 0xfffffff)
  t950 = -(v17502)
  t951 = (extract<31:0>(v17514) + extract<31:0>(v17536))
  t952 = (v17538 & 0xfffffff)
  t953 = -(v17567)
  t954 = ((((((~(v17530) & ~(v17534)) == 1) ? 0x1 : 0x0) & ((v17597 == 1) ? 0x1 : 0x0)) | (((~(v17584) & ~(v17588)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v17575))
  t955 = zext<?>(v17623)
  t956 = extract<63:56>(v17705)
  t957 = extract<55:48>(v17705)
  t958 = extract<47:40>(v17705)
  t959 = extract<39:32>(v17705)
  t960 = extract<31:24>(v17705)
  t961 = extract<23:16>(v17705)
  t962 = extract<15:8>(v17705)
  t963 = extract<63:56>(v17864)
  t964 = extract<55:48>(v17864)
  t965 = extract<47:40>(v17864)
  t966 = extract<39:32>(v17864)
  t967 = extract<31:24>(v17864)
  t968 = extract<23:16>(v17864)
  t969 = extract<15:8>(v17864)
  t970 = extract<63:56>(v19604)
  t971 = extract<55:48>(v19604)
  t972 = extract<47:40>(v19604)
  t973 = extract<39:32>(v19604)
  t974 = extract<31:24>(v19604)
  t975 = extract<23:16>(v19604)
  t976 = extract<15:8>(v19604)
  t977 = extract<63:56>(v20843)
  t978 = extract<55:48>(v20843)
  t979 = extract<47:40>(v20843)
  t980 = extract<39:32>(v20843)
  t981 = extract<31:24>(v20843)
  t982 = extract<23:16>(v20843)
  t983 = extract<15:8>(v20843)
  t984 = extract<63:56>(v21321)
  t985 = extract<55:48>(v21321)
  t986 = extract<47:40>(v21321)
  t987 = extract<39:32>(v21321)
  t988 = extract<31:24>(v21321)
  t989 = extract<23:16>(v21321)
  t990 = extract<15:8>(v21321)
  t991 = extract<63:56>(v21795)
  t992 = extract<55:48>(v21795)
  t993 = extract<47:40>(v21795)
  t994 = extract<39:32>(v21795)
  t995 = extract<31:24>(v21795)
  t996 = extract<23:16>(v21795)
  t997 = extract<15:8>(v21795)
  t998 = extract<63:56>(v21808)
  t999 = extract<55:48>(v21808)
  t1000 = extract<47:40>(v21808)
  t1001 = extract<39:32>(v21808)
  t1002 = extract<31:24>(v21808)
  t1003 = extract<23:16>(v21808)
  t1004 = extract<15:8>(v21808)
  t1005 = extract<63:56>(v22455)
  t1006 = extract<55:48>(v22455)
  t1007 = extract<47:40>(v22455)
  t1008 = extract<39:32>(v22455)
  t1009 = extract<31:24>(v22455)
  t1010 = extract<23:16>(v22455)
  t1011 = extract<15:8>(v22455)
  t1012 = extract<63:56>(v22459)
  t1013 = extract<55:48>(v22459)
  t1014 = extract<47:40>(v22459)
  t1015 = extract<39:32>(v22459)
  t1016 = extract<31:24>(v22459)
  t1017 = extract<23:16>(v22459)
  t1018 = extract<15:8>(v22459)
  t1019 = extract<63:56>(v22461)
  t1020 = extract<55:48>(v22461)
  t1021 = extract<47:40>(v22461)
  t1022 = extract<39:32>(v22461)
  t1023 = extract<31:24>(v22461)
  t1024 = extract<23:16>(v22461)
  t1025 = extract<15:8>(v22461)
  t1026 = extract<63:56>(v22469)
  t1027 = extract<55:48>(v22469)
  t1028 = extract<47:40>(v22469)
  t1029 = extract<39:32>(v22469)
  t1030 = extract<31:24>(v22469)
  t1031 = extract<23:16>(v22469)
  t1032 = extract<15:8>(v22469)
  t1033 = extract<63:56>(v22483)
  t1034 = extract<55:48>(v22483)
  t1035 = extract<47:40>(v22483)
  t1036 = extract<39:32>(v22483)
  t1037 = extract<31:24>(v22483)
  t1038 = extract<23:16>(v22483)
  t1039 = extract<15:8>(v22483)
  t1040 = extract<63:56>(v22485)
  t1041 = extract<55:48>(v22485)
  t1042 = extract<47:40>(v22485)
  t1043 = extract<39:32>(v22485)
  t1044 = extract<31:24>(v22485)
  t1045 = extract<23:16>(v22485)
  t1046 = extract<15:8>(v22485)
  t1047 = extract<63:56>(v22491)
  t1048 = extract<55:48>(v22491)
  t1049 = extract<47:40>(v22491)
  t1050 = extract<39:32>(v22491)
  t1051 = extract<31:24>(v22491)
  t1052 = extract<23:16>(v22491)
  t1053 = extract<15:8>(v22491)
  t1054 = concat(v22592, v22593, v22594, v22595, v22596, v22597, v22598, v22599, v22573, v22574, v22575, v22576, v22577, v22578, v22579, v22580)
  t1055 = concat(v22633, v22634, v22635, v22636, v22637, v22638, v22639, v22640, v22622, v22623, v22624, v22625, v22626, v22627, v22628, v22629)
  t1056 = concat(v22739, v22740, v22741, v22742, v22743, v22744, v22745, v22746, v22701, v22702, v22703, v22704, v22705, v22706, v22707, v22708)
  t1057 = concat(v22951, v22952, v22953, v22954, v22955, v22956, v22957, v22958, v22940, v22941, v22942, v22943, v22944, v22945, v22946, v22947)
  t1058 = concat(v22992, v22993, v22994, v22995, v22996, v22997, v22998, v22999, v22973, v22974, v22975, v22976, v22977, v22978, v22979, v22980)
  t1059 = extract<63:56>(v24215)
  t1060 = extract<55:48>(v24215)
  t1061 = extract<47:40>(v24215)
  t1062 = extract<39:32>(v24215)
  t1063 = extract<31:24>(v24215)
  t1064 = extract<23:16>(v24215)
  t1065 = extract<15:8>(v24215)
  t1066 = extract<63:56>(v24205)
  t1067 = extract<55:48>(v24205)
  t1068 = extract<47:40>(v24205)
  t1069 = extract<39:32>(v24205)
  t1070 = extract<31:24>(v24205)
  t1071 = extract<23:16>(v24205)
  t1072 = extract<15:8>(v24205)
  t1073 = extract<63:56>(v24213)
  t1074 = extract<55:48>(v24213)
  t1075 = extract<47:40>(v24213)
  t1076 = extract<39:32>(v24213)
  t1077 = extract<31:24>(v24213)
  t1078 = extract<23:16>(v24213)
  t1079 = extract<15:8>(v24213)
  t1080 = extract<63:56>(v24203)
  t1081 = extract<55:48>(v24203)
  t1082 = extract<47:40>(v24203)
  t1083 = extract<39:32>(v24203)
  t1084 = extract<31:24>(v24203)
  t1085 = extract<23:16>(v24203)
  t1086 = extract<15:8>(v24203)
  t1087 = extract<63:56>(v24207)
  t1088 = extract<55:48>(v24207)
  t1089 = extract<47:40>(v24207)
  t1090 = extract<39:32>(v24207)
  t1091 = extract<31:24>(v24207)
  t1092 = extract<23:16>(v24207)
  t1093 = extract<15:8>(v24207)
  t1094 = extract<63:56>(v24217)
  t1095 = extract<55:48>(v24217)
  t1096 = extract<47:40>(v24217)
  t1097 = extract<39:32>(v24217)
  t1098 = extract<31:24>(v24217)
  t1099 = extract<23:16>(v24217)
  t1100 = extract<15:8>(v24217)
  t1101 = extract<63:56>(v24530)
  t1102 = extract<55:48>(v24530)
  t1103 = extract<47:40>(v24530)
  t1104 = extract<39:32>(v24530)
  t1105 = extract<31:24>(v24530)
  t1106 = extract<23:16>(v24530)
  t1107 = extract<15:8>(v24530)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14003d1bd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14278a256: mov rbp, rsp
    rbp = v2770;

    // 0x14278a260: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14278a268: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14278a275: mov ecx, esi
    rcx = t1;

    // 0x14278a277: and ecx, edi
    rcx = t2;

    // 0x14278a279: lea eax, [rsi + 0x18]
    rax = t3;

    // 0x14278a27c: and eax, edi
    rax = t4;

    // 0x14278a27e: mov rdx, rsi
    rdx = v2792;

    // 0x14278a281: mov r9, rsi
    r9 = v2792;

    // 0x14278a28b: shr rdx, 0x17
    rdx = t5;

    // 0x14278a28f: mov esi, edx
    rsi = t6;

    // 0x14278a291: and esi, edi
    rsi = t7;

    // 0x14278a295: adc edx, 0
    rdx = t8;

    // 0x14278a298: mov ecx, edx
    rcx = t8;

    // 0x14278a29a: and ecx, edi
    rcx = t9;

    // 0x14278a29c: shl rdx, 0x17
    rdx = t10;

    // 0x14278a2a0: or rax, rdx
    rax = t11;

    // 0x14278a2a3: mov rdx, r9
    rdx = v2822;

    // 0x14278a2a6: shr rdx, 0x2e
    rdx = t12;

    // 0x14278a2ac: adc edx, 0
    rdx = t13;

    // 0x14278a2af: shl rdx, 0x2e
    rdx = t14;

    // 0x14278a2bd: and rax, rcx
    rax = t15;

    // 0x14278a2c0: or rax, rdx
    rax = t16;

    // 0x14278a2ee: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14278a2fa: mov r15, rcx
    r15 = v2994;

    // 0x14278a2fd: mov r10, rcx
    r10 = v2994;

    // 0x14278a300: sub r15, rax
    r15 = t17;

    // 0x14278a307: mov rcx, rdx
    rcx = v2990;

    // 0x14278a35d: mov rdx, rdi
    rdx = v3106;

    // 0x14278a383: mov rdi, r12
    rdi = v3125;

    // 0x14278a38d: mov r9, r12
    r9 = v3125;

    // 0x14278a3b1: sub r13, rcx
    r13 = v3202;

    // 0x14278a3b7: mov r14, rdx
    r14 = v3108;

    // 0x14278a3d2: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2673;

    // 0x14278a3d9: mov rsi, qword ptr [rdx]
    rsi = v2710;

    // 0x14278a3e3: mov rsi, qword ptr [rdx + 8]
    rsi = v2048;

    // 0x14278a3eb: mov rsi, qword ptr [rdx + 0x30]
    rsi = v2050;

    // 0x14278a3fb: mov rsi, qword ptr [rdx + 0x50]
    rsi = v2054;

    // 0x14278a403: mov rsi, qword ptr [rdx + 0xc0]
    rsi = v2390;

    // 0x14278a411: mov rdi, qword ptr [rdx + 0xe8]
    rdi = v2051;

    // 0x14278a41f: mov rdi, qword ptr [rdx + 0xf0]
    rdi = v2406;

    // 0x14278a42d: mov rdi, qword ptr [rdx + 0x100]
    rdi = v2055;

    // 0x14278a449: mov rdi, qword ptr [rdx + 0x120]
    rdi = v2057;

    // 0x14278a465: mov rdi, qword ptr [rdx + 0x150]
    rdi = v2403;

    // 0x14278a473: mov rdi, qword ptr [rdx + 0x158]
    rdi = v2059;

    // 0x14278a481: mov rdx, qword ptr [rdx + 0x170]
    rdx = v2049;

    // 0x14278a49a: sub r10, rcx
    r10 = v3063;

    // 0x14278a49d: add rcx, rbx
    rcx = v3034;

    // 0x14278a4a0: sub r10, r13
    r10 = v3461;

    // 0x14278a4a3: add rcx, r13
    rcx = v3469;

    // 0x14278a4aa: add rcx, r10
    rcx = v3485;

    // 0x14278a4d8: mov rsi, rdx
    rsi = v3527;

    // 0x14278a500: add rsi, r10
    rsi = v3575;

    // 0x14278a523: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3133;

    // 0x14278a541: mov rsi, r8
    rsi = v3673;

    // 0x14278a54a: imul rsi, rax
    rsi = v3677;

    // 0x14278a571: mov rcx, r8
    rcx = v3673;

    // 0x14278a577: imul rcx, rax
    rcx = v3747;

    // 0x14278a59e: mov rcx, r8
    rcx = v3673;

    // 0x14278a5a4: imul rcx, rax
    rcx = v3815;

    // 0x14278a5cb: mov rcx, r8
    rcx = v3673;

    // 0x14278a5d1: imul rcx, rax
    rcx = v3883;

    // 0x14278a5f8: mov rcx, r8
    rcx = v3673;

    // 0x14278a5fe: imul rcx, rax
    rcx = v3951;

    // 0x14278a62c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2792;

    // 0x14278a633: mov rcx, rdx
    rcx = v4030;

    // 0x14278a636: shr rcx, 0x24
    rcx = t18;

    // 0x14278a63a: lea rsi, [rdx + 8]
    rsi = t19;

    // 0x14278a648: and rsi, rbx
    rsi = t20;

    // 0x14278a64f: adc ecx, 0
    rcx = t21;

    // 0x14278a652: shl rcx, 0x24
    rcx = t22;

    // 0x14278a656: sub rsi, r8
    rsi = t23;

    // 0x14278a659: add rsi, rcx
    rsi = t24;

    // 0x14278a65c: sub rsi, rax
    rsi = v4084;

    // 0x14278a65f: add rax, r8
    rax = v3673;

    // 0x14278a66e: mov rax, qword ptr [rbp - 0x48]
    rax = v3305;

    // 0x14278a672: mov r10, rax
    r10 = v4125;

    // 0x14278a675: shr r10, 0x24
    r10 = t25;

    // 0x14278a67e: add rax, rcx
    rax = t26;

    // 0x14278a681: and rax, rbx
    rax = t27;

    // 0x14278a687: mov ebx, r10d
    rbx = t28;

    // 0x14278a68a: adc ebx, 0
    rbx = t29;

    // 0x14278a68d: shl rbx, 0x24
    rbx = t30;

    // 0x14278a69b: mov r13, rdx
    r13 = v4123;

    // 0x14278a69e: xor r13, rsi
    r13 = v4180;

    // 0x14278a6a5: mov rcx, r13
    rcx = v4191;

    // 0x14278a6ac: mov r15, r13
    r15 = v4191;

    // 0x14278a6b6: or rbx, rax
    rbx = t31;

    // 0x14278a6ca: mov rsi, rdx
    rsi = v4123;

    // 0x14278a6cd: mov rdi, rdx
    rdi = v4123;

    // 0x14278a6d0: xor rsi, rax
    rsi = v4238;

    // 0x14278a6d7: mov rcx, rsi
    rcx = v4251;

    // 0x14278a6de: mov r13, rsi
    r13 = v4251;

    // 0x14278a709: mov rax, rdi
    rax = v4242;

    // 0x14278a70c: mov r8, rdi
    r8 = v4242;

    // 0x14278a713: xor rax, rdx
    rax = v4307;

    // 0x14278a71a: mov rcx, rax
    rcx = v4331;

    // 0x14278a721: mov r13, rax
    r13 = v4331;

    // 0x14278a74d: sub r13, rbx
    r13 = t32;

    // 0x14278a754: sub rbx, rax
    rbx = t33;

    // 0x14278a759: or rcx, rsi
    rcx = v4300;

    // 0x14278a769: mov rax, r8
    rax = v4311;

    // 0x14278a76c: xor rax, rdi
    rax = v4434;

    // 0x14278a773: mov rcx, rax
    rcx = v4445;

    // 0x14278a77a: mov rsi, rax
    rsi = v4445;

    // 0x14278a7a5: imul r13, rax
    r13 = v4400;

    // 0x14278a7a9: mov rdx, rax
    rdx = v4506;

    // 0x14278a7ac: add r13, rbx
    r13 = t34;

    // 0x14278a7de: mov r11, r12
    r11 = v4592;

    // 0x14278a7e6: mov r12, qword ptr [rbp - 0x48]
    r12 = v3305;

    // 0x14278a7ea: lea rcx, [r12 + rax]
    rcx = t35;

    // 0x14278a7f8: and rcx, rsi
    rcx = t36;

    // 0x14278a7fb: mov r13, qword ptr [rbp - 0x30]
    r13 = v3226;

    // 0x14278a80a: adc r10d, 0
    r10 = t37;

    // 0x14278a80e: shl r10, 0x24
    r10 = t38;

    // 0x14278a812: or r10, rcx
    r10 = t39;

    // 0x14278a81c: sub r15, r10
    r15 = t40;

    // 0x14278a81f: sub r10, r14
    r10 = t41;

    // 0x14278a822: sub r10, r11
    r10 = v4675;

    // 0x14278a825: mov rdi, rdx
    rdi = v4517;

    // 0x14278a82c: imul r15, rdx
    r15 = v4667;

    // 0x14278a830: add r15, r10
    r15 = t42;

    // 0x14278a83d: mov r8, qword ptr [rbp - 0x88]
    r8 = v2794;

    // 0x14278a851: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2992;

    // 0x14278a89a: imul rdx, rdi
    rdx = v4761;

    // 0x14278a8a1: mov rbx, rax
    rbx = v4812;

    // 0x14278a8b1: mov r14, r8
    r14 = v4718;

    // 0x14278a8be: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3344;

    // 0x14278a8c5: mov rsi, rdi
    rsi = v4835;

    // 0x14278a8c8: xor rsi, rdx
    rsi = v4833;

    // 0x14278a8cf: mov rcx, rsi
    rcx = v4846;

    // 0x14278a8d6: mov r8, rsi
    r8 = v4846;

    // 0x14278a902: mov r10, r8
    r10 = v4911;

    // 0x14278a905: mov rsi, rdi
    rsi = v4835;

    // 0x14278a912: xor rsi, rax
    rsi = v4919;

    // 0x14278a919: mov rcx, rsi
    rcx = v4928;

    // 0x14278a920: mov rdx, rsi
    rdx = v4928;

    // 0x14278a92a: mov r11, rdi
    r11 = v4835;

    // 0x14278a937: xor rdi, r8
    rdi = v4959;

    // 0x14278a93e: mov rcx, rdi
    rcx = v4968;

    // 0x14278a945: mov r9, rdi
    r9 = v4968;

    // 0x14278a94c: shr r9, cl
    r9 = v4983;

    // 0x14278a96d: mov rsi, r11
    rsi = v4957;

    // 0x14278a97a: xor rsi, rdi
    rsi = v5037;

    // 0x14278a981: mov rcx, rsi
    rcx = v5046;

    // 0x14278a988: mov r8, rsi
    r8 = v5046;

    // 0x14278a9a9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3249;

    // 0x14278a9e2: mov rax, r11
    rax = v4957;

    // 0x14278a9ef: xor rax, rsi
    rax = v5180;

    // 0x14278a9f6: mov rcx, rax
    rcx = v5189;

    // 0x14278a9fd: mov rdi, rax
    rdi = v5189;

    // 0x14278aa04: shr rdi, cl
    rdi = v5204;

    // 0x14278aa23: mov rdi, rcx
    rdi = v5253;

    // 0x14278aa30: mov rdx, r12
    rdx = v4604;

    // 0x14278aa33: xor rdx, rax
    rdx = t43;

    // 0x14278aa36: imul rdx, rax
    rdx = t44;

    // 0x14278aa3a: mov rcx, rdx
    rcx = v5268;

    // 0x14278aa3d: shr rcx, 0x3c
    rcx = t45;

    // 0x14278aa41: mov rsi, rdx
    rsi = v5268;

    // 0x14278aa44: shr rsi, 0x20
    rsi = t46;

    // 0x14278aa48: shr rsi, cl
    rsi = t47;

    // 0x14278aa4d: mov r11, rdi
    r11 = v5297;

    // 0x14278aa57: xor rsi, rdx
    rsi = t48;

    // 0x14278aa5a: imul rsi, rax
    rsi = t49;

    // 0x14278aa68: mov rdi, r12
    rdi = v4604;

    // 0x14278aa6b: xor rdi, rax
    rdi = t50;

    // 0x14278aa6e: imul rdi, rax
    rdi = t51;

    // 0x14278aa72: mov rcx, rdi
    rcx = v5339;

    // 0x14278aa75: shr rcx, 0x3c
    rcx = t52;

    // 0x14278aa79: mov rdx, rdi
    rdx = v5339;

    // 0x14278aa7c: shr rdx, 0x20
    rdx = t53;

    // 0x14278aa80: shr rdx, cl
    rdx = t54;

    // 0x14278aa83: xor rdx, rdi
    rdx = t55;

    // 0x14278aa86: imul rdx, rax
    rdx = t56;

    // 0x14278aa8a: xor rsi, rdx
    rsi = t57;

    // 0x14278aa97: xor rax, rsi
    rax = t58;

    // 0x14278aaa4: mov r8, r12
    r8 = v4604;

    // 0x14278aaa7: xor r8, rdi
    r8 = t59;

    // 0x14278aaaa: imul r8, rdi
    r8 = t60;

    // 0x14278aaae: mov rcx, r8
    rcx = v5406;

    // 0x14278aab1: shr rcx, 0x3c
    rcx = t61;

    // 0x14278aab5: mov rsi, r8
    rsi = v5406;

    // 0x14278aab8: shr rsi, 0x20
    rsi = t62;

    // 0x14278aabc: shr rsi, cl
    rsi = t63;

    // 0x14278aabf: xor rsi, r8
    rsi = t64;

    // 0x14278aac2: imul rsi, rdi
    rsi = t65;

    // 0x14278aac6: xor rsi, rdx
    rsi = t66;

    // 0x14278aad3: mov r8, r12
    r8 = v4604;

    // 0x14278aad6: xor r8, rdi
    r8 = t67;

    // 0x14278aad9: imul r8, rdi
    r8 = t68;

    // 0x14278aadd: mov rcx, r8
    rcx = v5464;

    // 0x14278aae0: shr rcx, 0x3c
    rcx = t69;

    // 0x14278aae4: mov r10, r8
    r10 = v5464;

    // 0x14278aae7: shr r10, 0x20
    r10 = t70;

    // 0x14278aaeb: shr r10, cl
    r10 = t71;

    // 0x14278aaf8: xor rcx, rsi
    rcx = t72;

    // 0x14278aafb: or rcx, rax
    rcx = t73;

    // 0x14278aafe: xor r10, r8
    r10 = t74;

    // 0x14278ab01: imul r10, rdi
    r10 = t75;

    // 0x14278ab05: xor r10, rdx
    r10 = t76;

    // 0x14278ab12: xor rax, r10
    rax = t77;

    // 0x14278ab25: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2990;

    // 0x14278ab3d: sub r10, r9
    r10 = v5575;

    // 0x14278ab44: or rax, rcx
    rax = t78;

    // 0x14278ab4c: sete al
    rax = t79;

    // 0x14278ab51: mov r8, rax
    r8 = v5600;

    // 0x14278ab65: mov rsi, r12
    rsi = v4604;

    // 0x14278ab68: xor rsi, rax
    rsi = t80;

    // 0x14278ab6b: imul rsi, rax
    rsi = t81;

    // 0x14278ab6f: mov rcx, rsi
    rcx = v5631;

    // 0x14278ab72: shr rcx, 0x3c
    rcx = t82;

    // 0x14278ab76: mov r11, rsi
    r11 = v5631;

    // 0x14278ab79: shr r11, 0x20
    r11 = t83;

    // 0x14278ab7d: shr r11, cl
    r11 = t84;

    // 0x14278ab80: xor r11, rsi
    r11 = t85;

    // 0x14278ab83: imul r11, rax
    r11 = t86;

    // 0x14278ab87: xor r11, rdx
    r11 = t87;

    // 0x14278ab91: add r10, r9
    r10 = v5536;

    // 0x14278ab94: mov rax, r11
    rax = v5671;

    // 0x14278ab97: sub rax, r10
    rax = v5697;

    // 0x14278aba4: add r11, rax
    r11 = t88;

    // 0x14278abb5: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3435;

    // 0x14278abbc: mov rdx, rsi
    rdx = v5723;

    // 0x14278abbf: xor rdx, rax
    rdx = t89;

    // 0x14278abc2: imul rdx, rax
    rdx = t90;

    // 0x14278abc6: mov rcx, rdx
    rcx = v5734;

    // 0x14278abc9: shr rcx, 0x3c
    rcx = t91;

    // 0x14278abcd: mov r8, rdx
    r8 = v5734;

    // 0x14278abd0: shr r8, 0x20
    r8 = t92;

    // 0x14278abd4: shr r8, cl
    r8 = t93;

    // 0x14278abd7: add r11, r10
    r11 = v5689;

    // 0x14278abda: xor r8, rdx
    r8 = t94;

    // 0x14278abdd: imul r8, rax
    r8 = t95;

    // 0x14278abeb: mov rdx, rsi
    rdx = v5723;

    // 0x14278abee: mov r10, rsi
    r10 = v5723;

    // 0x14278abf1: xor rdx, rax
    rdx = t96;

    // 0x14278abf4: imul rdx, rax
    rdx = t97;

    // 0x14278abf8: mov rcx, rdx
    rcx = v5795;

    // 0x14278abfb: shr rcx, 0x3c
    rcx = t98;

    // 0x14278abff: mov rsi, rdx
    rsi = v5795;

    // 0x14278ac02: shr rsi, 0x20
    rsi = t99;

    // 0x14278ac06: shr rsi, cl
    rsi = t100;

    // 0x14278ac09: xor rsi, rdx
    rsi = t101;

    // 0x14278ac0c: imul rsi, rax
    rsi = t102;

    // 0x14278ac10: xor rsi, r8
    rsi = t103;

    // 0x14278ac1d: xor rax, rsi
    rax = t104;

    // 0x14278ac20: mov r9, rax
    r9 = v5844;

    // 0x14278ac34: mov rdx, r10
    rdx = v5786;

    // 0x14278ac37: xor rdx, rax
    rdx = t105;

    // 0x14278ac3a: imul rdx, rax
    rdx = t106;

    // 0x14278ac3e: mov rcx, rdx
    rcx = v5875;

    // 0x14278ac41: shr rcx, 0x3c
    rcx = t107;

    // 0x14278ac45: mov rsi, rdx
    rsi = v5875;

    // 0x14278ac48: shr rsi, 0x20
    rsi = t108;

    // 0x14278ac4c: shr rsi, cl
    rsi = t109;

    // 0x14278ac4f: xor rsi, rdx
    rsi = t110;

    // 0x14278ac52: imul rsi, rax
    rsi = t111;

    // 0x14278ac56: xor rsi, r8
    rsi = t112;

    // 0x14278ac63: xor rcx, rsi
    rcx = t113;

    // 0x14278ac73: mov rbx, r11
    rbx = v5763;

    // 0x14278ac83: sub rsi, r11
    rsi = v5961;

    // 0x14278ac91: mov rax, r9
    rax = v5851;

    // 0x14278ac94: or rax, rcx
    rax = t114;

    // 0x14278ac97: sete al
    rax = t115;

    // 0x14278aca4: mov rdi, r10
    rdi = v5786;

    // 0x14278aca7: xor rdi, r9
    rdi = t116;

    // 0x14278acaa: imul rdi, r9
    rdi = t117;

    // 0x14278acae: mov rcx, rdi
    rcx = v6010;

    // 0x14278acb1: shr rcx, 0x3c
    rcx = t118;

    // 0x14278acb5: mov r15, rdi
    r15 = v6010;

    // 0x14278acb8: shr r15, 0x20
    r15 = t119;

    // 0x14278acbc: shr r15, cl
    r15 = t120;

    // 0x14278acbf: and al, r13b
    rax = t121;

    // 0x14278acc2: xor r15, rdi
    r15 = t122;

    // 0x14278acc5: imul r15, r9
    r15 = t123;

    // 0x14278acc9: xor r15, r8
    r15 = t124;

    // 0x14278acd6: xor rcx, r15
    rcx = t125;

    // 0x14278ace5: sete cl
    rcx = t126;

    // 0x14278aced: mov rdi, rcx
    rdi = v6090;

    // 0x14278acfe: xor r10, rax
    r10 = t127;

    // 0x14278ad01: imul r10, rax
    r10 = t128;

    // 0x14278ad05: mov rcx, r10
    rcx = v6119;

    // 0x14278ad08: shr rcx, 0x3c
    rcx = t129;

    // 0x14278ad0c: mov r15, r10
    r15 = v6119;

    // 0x14278ad0f: shr r15, 0x20
    r15 = t130;

    // 0x14278ad13: shr r15, cl
    r15 = t131;

    // 0x14278ad16: xor r15, r10
    r15 = t132;

    // 0x14278ad19: imul r15, rax
    r15 = t133;

    // 0x14278ad1d: xor r15, r8
    r15 = t134;

    // 0x14278ad20: mov rcx, r15
    rcx = v6159;

    // 0x14278ad2a: mov r15, rbx
    r15 = v5953;

    // 0x14278ad2d: sub r15, rsi
    r15 = v6179;

    // 0x14278ad3a: add rax, rcx
    rax = t135;

    // 0x14278ad3d: add rax, r15
    rax = v6191;

    // 0x14278ad44: add rsi, rax
    rsi = v6207;

    // 0x14278ad47: sub rbx, rsi
    rbx = v5953;

    // 0x14278ad54: add rdx, rbx
    rdx = v6227;

    // 0x14278ad5a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3249;

    // 0x14278ad60: mov r14, qword ptr [rbp - 0x50]
    r14 = v4517;

    // 0x14278ad71: mov r8, qword ptr [rbp - 0x58]
    r8 = v4242;

    // 0x14278ad75: xor r8, rdi
    r8 = v6257;

    // 0x14278ad7c: mov rcx, r8
    rcx = v6268;

    // 0x14278ad83: mov r9, r8
    r9 = v6268;

    // 0x14278ad9c: add r15, r9
    r15 = v6308;

    // 0x14278ad9f: sub r15, rax
    r15 = v6326;

    // 0x14278adad: sub r15, rdx
    r15 = v6334;

    // 0x14278adbd: add r11, qword ptr [rbp - 0xd0]
    r11 = v3253;

    // 0x14278adc4: add r11, rsi
    r11 = v6377;

    // 0x14278adc7: add r11, rdx
    r11 = v6385;

    // 0x14278adce: mov r15, r14
    r15 = v6250;

    // 0x14278adde: add r11, rax
    r11 = v6409;

    // 0x14278adea: mov rbx, r12
    rbx = v4604;

    // 0x14278aded: lea eax, [r12 + rsi]
    rax = t136;

    // 0x14278adf1: mov r9d, eax
    r9 = t136;

    // 0x14278adf9: and r9d, ecx
    r9 = t137;

    // 0x14278adfc: or eax, 3
    rax = t138;

    // 0x14278adff: lea edi, [r12 + 0x1ae]
    rdi = t139;

    // 0x14278ae07: and edi, ecx
    rdi = t140;

    // 0x14278ae0e: neg eax
    rax = t141;

    // 0x14278ae10: lea ecx, [r12 + rax]
    rcx = t142;

    // 0x14278ae14: add ecx, 0x1ae
    rcx = t143;

    // 0x14278ae1a: and ecx, edx
    rcx = t144;

    // 0x14278ae21: seta al
    rax = t145;

    // 0x14278ae28: seta dl
    rdx = t146;

    // 0x14278ae2b: mov edi, eax
    rdi = t147;

    // 0x14278ae2d: sub edi, edx
    rdi = t148;

    // 0x14278ae2f: mov r8, rdi
    r8 = v6543;

    // 0x14278ae32: shl r8, 0x17
    r8 = t149;

    // 0x14278ae36: or rcx, r8
    rcx = t150;

    // 0x14278ae39: shr rbx, 0x17
    rbx = t151;

    // 0x14278ae43: setb r10b
    r10 = t152;

    // 0x14278ae47: add ebx, r10d
    rbx = t153;

    // 0x14278ae4a: mov esi, ebx
    rsi = t153;

    // 0x14278ae4c: and esi, 0x1ff
    rsi = t154;

    // 0x14278ae52: add eax, esi
    rax = t155;

    // 0x14278ae59: seta r8b
    r8 = t156;

    // 0x14278ae5f: mov r14d, edx
    r14 = t157;

    // 0x14278ae62: add r14d, esi
    r14 = t158;

    // 0x14278ae65: sete dil
    rdi = t159;

    // 0x14278ae69: and edi, edx
    rdi = t160;

    // 0x14278ae6b: or edi, r8d
    rdi = t161;

    // 0x14278ae74: mov rax, qword ptr [rbp - 0x28]
    rax = v4544;

    // 0x14278ae7c: mov rax, qword ptr [rbp - 0x68]
    rax = v4619;

    // 0x14278ae80: lea rax, [rax + rdx]
    rax = v6681;

    // 0x14278ae84: mov r8, qword ptr [rbp - 0x100]
    r8 = v5104;

    // 0x14278ae93: sbb edi, 0
    rdi = t162;

    // 0x14278ae96: mov rax, qword ptr [rbp - 0x110]
    rax = v4885;

    // 0x14278ae9d: mov r8, qword ptr [rbp - 0x108]
    r8 = v5119;

    // 0x14278aea8: neg edi
    rdi = t163;

    // 0x14278aeaa: shl rdi, 0x2e
    rdi = t164;

    // 0x14278aeb8: and rcx, rax
    rcx = t165;

    // 0x14278aebb: or rcx, rdi
    rcx = t166;

    // 0x14278aebe: mov r13, qword ptr [rbp - 0x90]
    r13 = v5297;

    // 0x14278aec5: or r13, qword ptr [rbp - 0xb0]
    r13 = v5557;

    // 0x14278aed6: mov rax, qword ptr [rbp - 0x78]
    rax = v3266;

    // 0x14278aeda: imul rdi, rax
    rdi = t167;

    // 0x14278aee8: imul r14, rax
    r14 = t168;

    // 0x14278aeec: sub rax, rcx
    rax = t169;

    // 0x14278aeef: mov rdx, rax
    rdx = v6785;

    // 0x14278aef6: add rcx, rdx
    rcx = v6755;

    // 0x14278aef9: sub rdi, rcx
    rdi = t170;

    // 0x14278aefc: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5600;

    // 0x14278af07: sub r14, rcx
    r14 = t171;

    // 0x14278af0a: mov r8, qword ptr [rbp - 0x58]
    r8 = v4242;

    // 0x14278af0e: sub r8, rcx
    r8 = t172;

    // 0x14278af11: add rcx, rdi
    rcx = v6799;

    // 0x14278af14: sub r14, rdi
    r14 = v6821;

    // 0x14278af17: sub r8, rdi
    r8 = v6831;

    // 0x14278af1a: add rdi, rdx
    rdi = v6795;

    // 0x14278af1d: sub rax, rdi
    rax = v6785;

    // 0x14278af20: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5971;

    // 0x14278af24: or rsi, qword ptr [rbp - 0x30]
    rsi = v6090;

    // 0x14278af30: add rcx, r14
    rcx = v6839;

    // 0x14278af33: sub r8, r14
    r8 = v6855;

    // 0x14278af36: sub rax, r14
    rax = v6871;

    // 0x14278af39: mov r14, qword ptr [rbp - 0x18]
    r14 = v6342;

    // 0x14278af41: add rcx, r8
    rcx = v6903;

    // 0x14278af44: sub rax, r8
    rax = v6919;

    // 0x14278af4b: add rax, rcx
    rax = v6933;

    // 0x14278af4e: mov rcx, rbx
    rcx = v6592;

    // 0x14278af51: shl rcx, 0x17
    rcx = t173;

    // 0x14278af55: or r9, rcx
    r9 = t174;

    // 0x14278af58: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2794;

    // 0x14278af65: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3305;

    // 0x14278af69: shr rdx, 0x2e
    rdx = t175;

    // 0x14278af75: sete dil
    rdi = t176;

    // 0x14278af79: and edi, r10d
    rdi = t177;

    // 0x14278af7c: add edi, edx
    rdi = t178;

    // 0x14278af88: and r9, rdx
    r9 = t179;

    // 0x14278af8b: shl rdi, 0x2e
    rdi = t180;

    // 0x14278af8f: or r9, rdi
    r9 = t181;

    // 0x14278af92: shr r9, cl
    r9 = t182;

    // 0x14278af95: mov rcx, r13
    rcx = v6764;

    // 0x14278af98: or rcx, r11
    rcx = v6815;

    // 0x14278af9f: or rsi, rcx
    rsi = v7068;

    // 0x14278afa6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3279;

    // 0x14278afaa: sub rdi, r9
    rdi = t183;

    // 0x14278afb1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6693;

    // 0x14278afb5: sub rdx, r9
    rdx = t184;

    // 0x14278afb8: lea r8, [rsi + r9]
    r8 = v7059;

    // 0x14278afbc: sub rdx, rsi
    rdx = v7120;

    // 0x14278afbf: sub rdi, rsi
    rdi = v7106;

    // 0x14278afc2: mov rsi, r14
    rsi = v6927;

    // 0x14278afc9: add r8, rdx
    r8 = v7128;

    // 0x14278afcc: sub rdi, rdx
    rdi = v7138;

    // 0x14278afd7: add rdi, r8
    rdi = v7152;

    // 0x14278afda: mov r9, rdi
    r9 = v7183;

    // 0x14278afdd: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6066;

    // 0x14278afe4: or rdi, qword ptr [rbp - 0xf0]
    rdi = t185;

    // 0x14278afeb: mov r8, qword ptr [rbp - 0x20]
    r8 = v3292;

    // 0x14278afef: mov r14, qword ptr [rbp - 0x128]
    r14 = v3963;

    // 0x14278aff6: sub r8, r14
    r8 = v7202;

    // 0x14278aff9: or r15, rsi
    r15 = v7146;

    // 0x14278affc: mov rcx, r15
    rcx = v7214;

    // 0x14278b00c: mov bl, byte ptr [rbp - 0x40]
    rbx = t186;

    // 0x14278b011: or rdi, qword ptr [rbp - 0xf8]
    rdi = t187;

    // 0x14278b018: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2673;

    // 0x14278b01f: mov r10, qword ptr [rbp - 0x38]
    r10 = v6417;

    // 0x14278b02e: setne al
    rax = t188;

    // 0x14278b031: or al, bl
    rax = t189;

    // 0x14278b033: and al, dl
    rax = t190;

    // 0x14278b035: movzx edi, al
    rdi = t191;

    // 0x14278b03c: or rdi, rcx
    rdi = v7316;

    // 0x14278b03f: mov rax, r8
    rax = v7206;

    // 0x14278b042: imul rax, rdi
    rax = t192;

    // 0x14278b046: add rax, r14
    rax = v7338;

    // 0x14278b04d: mov rax, qword ptr [rbp - 0x48]
    rax = v3305;

    // 0x14278b051: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4242;

    // 0x14278b055: sub rax, rdx
    rax = v7361;

    // 0x14278b058: imul rax, rdi
    rax = t193;

    // 0x14278b05c: add rax, rdx
    rax = v7373;

    // 0x14278b063: mov rax, qword ptr [rbp - 0xb8]
    rax = v2792;

    // 0x14278b06a: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3895;

    // 0x14278b071: sub rax, rdx
    rax = v7396;

    // 0x14278b074: imul rax, rdi
    rax = t194;

    // 0x14278b07c: add rax, rdx
    rax = v7408;

    // 0x14278b086: mov r8, r11
    r8 = v6815;

    // 0x14278b089: mov rax, qword ptr [rbp - 0xa0]
    rax = v2992;

    // 0x14278b0b0: add rdx, rax
    rdx = v7444;

    // 0x14278b0cf: add r8, r9
    r8 = v7472;

    // 0x14278b0d2: add rax, r9
    rax = v7478;

    // 0x14278b0d5: mov r9, qword ptr [rbp - 0x10]
    r9 = v6881;

    // 0x14278b0dd: add rdx, r8
    rdx = v7462;

    // 0x14278b0e0: sub rax, r8
    rax = v7490;

    // 0x14278b0e7: add rax, rdx
    rax = v7504;

    // 0x14278b0fb: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3331;

    // 0x14278b102: imul r10, rdx
    r10 = t195;

    // 0x14278b110: imul rbx, rdx
    rbx = t196;

    // 0x14278b114: mov rax, qword ptr [rbp - 0x148]
    rax = v3448;

    // 0x14278b11b: sub rdx, rax
    rdx = v7545;

    // 0x14278b122: add rax, r13
    rax = v7567;

    // 0x14278b125: sub r10, rax
    r10 = v7547;

    // 0x14278b12c: mov r14, r11
    r14 = v6815;

    // 0x14278b12f: add rax, r10
    rax = v7587;

    // 0x14278b132: add r10, r13
    r10 = v7567;

    // 0x14278b135: sub rdx, r10
    rdx = v7559;

    // 0x14278b138: sub rbx, rax
    rbx = v7553;

    // 0x14278b13f: sub r12, rax
    r12 = v6685;

    // 0x14278b142: add rax, rbx
    rax = v7625;

    // 0x14278b145: sub r12, rbx
    r12 = v7629;

    // 0x14278b148: sub rdx, rbx
    rdx = v7609;

    // 0x14278b14b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6342;

    // 0x14278b153: add rax, r12
    rax = v7663;

    // 0x14278b156: sub rdx, r12
    rdx = v7653;

    // 0x14278b159: mov r11, qword ptr [rbp - 0x50]
    r11 = v6405;

    // 0x14278b161: add rdx, rax
    rdx = v7667;

    // 0x14278b16b: mov r8, qword ptr [rbp - 0x98]
    r8 = v3344;

    // 0x14278b172: mov rdx, r8
    rdx = v7708;

    // 0x14278b175: mov rax, qword ptr [rbp - 0x150]
    rax = v3527;

    // 0x14278b199: imul rsi, rdi
    rsi = t197;

    // 0x14278b19d: add rdx, rsi
    rdx = t198;

    // 0x14278b1a7: mov rax, qword ptr [rbp - 0x168]
    rax = v2960;

    // 0x14278b1ae: or rax, qword ptr [rbp - 0x80]
    rax = v7765;

    // 0x14278b1b5: or rax, rcx
    rax = v7767;

    // 0x14278b1b8: mov rdi, r14
    rdi = v7591;

    // 0x14278b1bb: or rax, r14
    rax = v7776;

    // 0x14278b1cc: or rax, r9
    rax = v7785;

    // 0x14278b1d9: mov r13, qword ptr [rbp - 0x58]
    r13 = v4242;

    // 0x14278b1dd: mov rbx, r13
    rbx = v7807;

    // 0x14278b1e0: xor rbx, r10
    rbx = v7805;

    // 0x14278b1e7: mov rcx, rbx
    rcx = v7818;

    // 0x14278b1ee: mov r8, rbx
    r8 = v7818;

    // 0x14278b1f8: mov r12, qword ptr [rbp - 0x158]
    r12 = v3357;

    // 0x14278b1ff: lea rcx, [rsi + r12]
    rcx = v7847;

    // 0x14278b203: imul rax, rcx
    rax = v7849;

    // 0x14278b211: xor r13, r14
    r13 = v7855;

    // 0x14278b218: mov rcx, r13
    rcx = v7864;

    // 0x14278b21f: mov r9, r13
    r9 = v7864;

    // 0x14278b242: mov r8, r12
    r8 = v7847;

    // 0x14278b245: and r8, 0xffffffffffffff00
    r8 = t199;

    // 0x14278b250: or rcx, r8
    rcx = t200;

    // 0x14278b25d: mov r9, rdx
    r9 = v7774;

    // 0x14278b264: imul rcx, r8
    rcx = t201;

    // 0x14278b268: add r9, rax
    r9 = v7851;

    // 0x14278b26b: sub rsi, rax
    rsi = t202;

    // 0x14278b26e: add rsi, rcx
    rsi = t203;

    // 0x14278b275: add rsi, r9
    rsi = v7967;

    // 0x14278b27f: mov rsi, rdi
    rsi = v7783;

    // 0x14278b282: mov rbx, rdi
    rbx = v7783;

    // 0x14278b285: mov rax, qword ptr [rbp - 0x170]
    rax = v3370;

    // 0x14278b2ac: add rcx, rax
    rcx = v8018;

    // 0x14278b2cb: add rsi, r8
    rsi = v8032;

    // 0x14278b2ce: add r9, r8
    r9 = v8032;

    // 0x14278b2d6: add rcx, rsi
    rcx = v8072;

    // 0x14278b2d9: sub r9, rsi
    r9 = v8064;

    // 0x14278b2e1: add r9, rcx
    r9 = v8076;

    // 0x14278b2eb: mov rax, qword ptr [rbp - 0x178]
    rax = v3383;

    // 0x14278b2f2: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3759;

    // 0x14278b2f9: sub rax, rcx
    rax = v8115;

    // 0x14278b2fc: mov r11, qword ptr [rbp - 0x40]
    r11 = v7329;

    // 0x14278b300: imul rax, r11
    rax = t204;

    // 0x14278b304: add rax, rcx
    rax = v8129;

    // 0x14278b318: mov rax, qword ptr [rbp - 0x130]
    rax = v5134;

    // 0x14278b322: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5557;

    // 0x14278b32d: add rdi, rax
    rdi = v8154;

    // 0x14278b330: mov rax, qword ptr [rbp - 0x120]
    rax = v5671;

    // 0x14278b337: sub rax, rdi
    rax = t205;

    // 0x14278b344: add r10, rax
    r10 = t206;

    // 0x14278b363: lea r14, [rsi + rax]
    r14 = v8204;

    // 0x14278b36b: mov r8, rbx
    r8 = v8016;

    // 0x14278b372: sub rsi, r14
    rsi = v8200;

    // 0x14278b37f: lea rbx, [rsi + rax]
    rbx = v8226;

    // 0x14278b38e: mov rax, qword ptr [rbp - 0x190]
    rax = v3396;

    // 0x14278b3b5: add r9, rax
    r9 = v8242;

    // 0x14278b3d4: add r8, r12
    r8 = v8256;

    // 0x14278b3d7: add r13, r12
    r13 = v8256;

    // 0x14278b3da: mov r12, qword ptr [rbp - 0x10]
    r12 = v6881;

    // 0x14278b3e2: add r9, r8
    r9 = v8298;

    // 0x14278b3e5: sub r13, r8
    r13 = v8288;

    // 0x14278b3e8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7221;

    // 0x14278b3f0: add r13, r9
    r13 = v8302;

    // 0x14278b3fa: mov r8, qword ptr [rbp - 0x198]
    r8 = v3409;

    // 0x14278b401: sub r8, rdx
    r8 = v8343;

    // 0x14278b404: mov rax, qword ptr [rbp - 0x188]
    rax = v3691;

    // 0x14278b40b: sub rax, rdx
    rax = v8353;

    // 0x14278b40e: mov r9, qword ptr [rbp - 0x78]
    r9 = v7068;

    // 0x14278b416: add rdx, r9
    rdx = v8365;

    // 0x14278b419: sub rax, r9
    rax = v8355;

    // 0x14278b41c: sub r8, r9
    r8 = v8345;

    // 0x14278b423: mov r13, r12
    r13 = v8296;

    // 0x14278b426: add rdx, rax
    rdx = v8393;

    // 0x14278b429: sub r8, rax
    r8 = v8385;

    // 0x14278b430: add r8, rdx
    r8 = v8399;

    // 0x14278b43a: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3422;

    // 0x14278b441: mov rax, qword ptr [rbp - 0x180]
    rax = v3827;

    // 0x14278b448: sub rdx, rax
    rdx = v8438;

    // 0x14278b44b: imul rdx, r11
    rdx = t207;

    // 0x14278b44f: add rdx, rax
    rdx = v8450;

    // 0x14278b463: mov r12, qword ptr [rbp - 0x88]
    r12 = v2794;

    // 0x14278b46d: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3435;

    // 0x14278b474: sub r8, rax
    r8 = t208;

    // 0x14278b481: add rdx, r8
    rdx = t209;

    // 0x14278b484: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7086;

    // 0x14278b49c: sub r8, rcx
    r8 = v8519;

    // 0x14278b4ac: sub rdx, rcx
    rdx = v8496;

    // 0x14278b4af: add rcx, rax
    rcx = v8477;

    // 0x14278b4b2: mov r11, qword ptr [rbp - 0x18]
    r11 = v6342;

    // 0x14278b4ba: sub rdx, r9
    rdx = v8545;

    // 0x14278b4bd: add rcx, r9
    rcx = v8553;

    // 0x14278b4cd: mov r8, qword ptr [rbp - 0x50]
    r8 = v6405;

    // 0x14278b4d5: add rax, rdx
    rax = v8585;

    // 0x14278b4df: add r10, rdi
    r10 = v8170;

    // 0x14278b4e2: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3253;

    // 0x14278b4ed: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6693;

    // 0x14278b501: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6308;

    // 0x14278b50c: sub rdx, rcx
    rdx = v8652;

    // 0x14278b50f: mov r10, rdx
    r10 = v8664;

    // 0x14278b51f: add rcx, rax
    rcx = v8628;

    // 0x14278b533: mov r10, r8
    r10 = v8593;

    // 0x14278b536: add rax, rdx
    rax = v8694;

    // 0x14278b56b: add rax, qword ptr [rbp - 0x118]
    rax = t210;

    // 0x14278b577: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3318;

    // 0x14278b57e: mov rdx, r9
    rdx = v8626;

    // 0x14278b591: add rcx, rax
    rcx = v8785;

    // 0x14278b5ad: sub rsi, rbx
    rsi = v8218;

    // 0x14278b5ba: add rcx, rsi
    rcx = v8826;

    // 0x14278b5c1: sub rsi, rcx
    rsi = v8818;

    // 0x14278b5ce: add rdx, rsi
    rdx = v8848;

    // 0x14278b5d5: sub rsi, rdx
    rsi = v8840;

    // 0x14278b5e2: add rsi, rdi
    rsi = v8870;

    // 0x14278b5e9: add rax, r8
    rax = v8771;

    // 0x14278b5ec: add rax, r14
    rax = v8884;

    // 0x14278b5ef: add rax, rbx
    rax = v8892;

    // 0x14278b5f2: add rax, rcx
    rax = v8900;

    // 0x14278b5f5: add rax, rdx
    rax = v8908;

    // 0x14278b5f8: add rax, rsi
    rax = v8916;

    // 0x14278b60c: mov r12, r15
    r12 = v7261;

    // 0x14278b616: pop rbp
    rbp = v2057;

    // 0x1403f9982: mov rsp, r12
    rsp = v8950;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6953;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7191;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7342;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7377;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7423;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7689;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7746;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7995;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8096;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8133;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8324;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8419;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8454;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8599;

    // 0x14038d2f8: pop rax
    rax = v9010;

    // 0x14038d313: pop rax
    rax = v9278;

    // 0x14038d3d5: pop rbx
    rbx = v9028;

    // 0x14038d3d6: pop rax
    rax = v9325;

    // 0x140130b20: mov rax, qword ptr [r12 + 0xb8]
    rax = v9387;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9703;

    // 0x14038efcd: mov rsp, r12
    rsp = v9670;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t211;
    zmm0 = t212;
    zmm0 = t213;
    zmm0 = t214;
    zmm0 = t215;
    zmm0 = t216;
    zmm0 = t217;
    zmm0 = t218;

    // 0x14038f004: mov r12, rsp
    r12 = v9743;

    // 0x14013097c: mov rbp, rsp
    rbp = v10735;

    // 0x140130983: mov r14, qword ptr [r12]
    r14 = v8978;

    // 0x140130987: mov r11, qword ptr [r12 + 0x28]
    r11 = v8984;

    // 0x140130990: mov rax, qword ptr [r12 + 0x48]
    rax = v8990;

    // 0x140130995: mov rbx, qword ptr [r12 + 0x80]
    rbx = v8998;

    // 0x1401309b5: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v9403;

    // 0x1401309c1: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v9014;

    // 0x1401309d5: mov r10, qword ptr [r12 + 0x150]
    r10 = v9030;

    // 0x140130a48: lea r13, [r11*4]
    r13 = t219;

    // 0x140130a50: or r13, r14
    r13 = t220;

    // 0x140130a76: mov rcx, rdx
    rcx = v10950;

    // 0x140130a79: cmove rcx, r15
    rcx = v11004;

    // 0x140130a83: cmove rsi, r15
    rsi = v11004;

    // 0x140130a8a: cmove rdx, r14
    rdx = v10757;

    // 0x140130a92: cmove rax, qword ptr [rbp - 8]
    rax = v10759;

    // 0x140130a97: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10838;

    // 0x140130a9b: cmovne rbx, rdx
    rbx = v10774;

    // 0x140130aac: mov rax, qword ptr [rbp - 0x30]
    rax = v10782;

    // 0x140130ab0: cmovne rax, qword ptr [rbp - 0x18]
    rax = v11085;

    // 0x140130ac5: cmove r8, qword ptr [rbp - 0x28]
    r8 = v10797;

    // 0x140130ad7: cmove r10, rcx
    r10 = v11124;

    // 0x140130ae3: mov rax, qword ptr [rbp - 0x38]
    rax = v10825;

    // 0x140130ae7: cmovne rax, rcx
    rax = v11139;

    // 0x140130af0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10812;

    // 0x140130af4: cmovne rcx, rsi
    rcx = v11145;

    // 0x140130b08: cmove r13, rdx
    r13 = v11059;

    // 0x140130b14: cmovne rdi, qword ptr [rbp - 0x20]
    rdi = v10986;

    // 0x140130b1d: pop rbp
    rbp = v9020;

    // 0x1401328c7: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v10954;

    // 0x1401328d7: mov rdx, qword ptr [r12 + 0x150]
    rdx = v11126;

    // 0x1401328e7: mov rsi, qword ptr [rcx + 0x60]
    rsi = v10797;

    // 0x1401328eb: mov rdi, qword ptr [rcx + 0x68]
    rdi = v10810;

    // 0x1401328ef: mov r8, qword ptr [rcx + 0x70]
    r8 = v10774;

    // 0x1401328f3: mov r9, qword ptr [rcx + 0x78]
    r9 = v10772;

    // 0x1401328f7: mov rcx, qword ptr [rcx + 0x80]
    rcx = v10795;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v11303;

    // 0x14038d534: mov rsp, r12
    rsp = v10716;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t221;
    zmm0 = t222;
    zmm0 = t217;
    zmm0 = t216;
    zmm0 = t223;
    zmm0 = t224;
    zmm0 = t225;
    zmm0 = t226;

    // 0x14038d56b: mov r12, rsp
    r12 = v12129;

    // 0x14198f041: mov rax, qword ptr [r12 + 0x190]
    rax = v11224;

    // 0x14048f87b: mov rsp, r12
    rsp = v12138;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v11044;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v11057;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v8988;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v11222;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v11220;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v9012;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v12157;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9020;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v11218;

    // 0x14038d0ae: pop rax
    rax = v12227;

    // 0x14038d0c9: pop rax
    rax = v12484;

    // 0x14038d18b: pop rbx
    rbx = v12245;

    // 0x14038d18c: pop rax
    rax = v12531;

    // 0x141899258: mov rax, qword ptr [r12]
    rax = v12880;

    // 0x142952016: mov rbp, rsp
    rbp = v12973;

    // 0x142952020: mov rax, qword ptr [r12]
    rax = v12913;

    // 0x14295202b: mov rax, qword ptr [r12 + 8]
    rax = v12195;

    // 0x142952037: mov rax, qword ptr [r12 + 0x30]
    rax = v12201;

    // 0x142952040: mov rax, qword ptr [r12 + 0x48]
    rax = v12205;

    // 0x14295204c: mov rsi, qword ptr [r12 + 0x50]
    rsi = v12207;

    // 0x142952051: mov rax, qword ptr [r12 + 0x88]
    rax = v12215;

    // 0x142952059: mov r14, qword ptr [r12 + 0x198]
    r14 = v12934;

    // 0x142952061: lea rcx, [rax + 0x10]
    rcx = t227;

    // 0x142952065: shr rax, 0x2a
    rax = t228;

    // 0x142952073: and rcx, rdi
    rcx = t229;

    // 0x14295207a: adc eax, 0
    rax = t230;

    // 0x14295207d: shl rax, 0x2a
    rax = t231;

    // 0x142952081: or rax, rcx
    rax = t232;

    // 0x1429520b2: mov rcx, r8
    rcx = v13147;

    // 0x1429520b5: mov r10, r8
    r10 = v13147;

    // 0x1429520b8: sub rcx, rax
    rcx = t233;

    // 0x1429520bf: mov r13, qword ptr [r12 + 0xa8]
    r13 = v12518;

    // 0x1429520ce: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v12593;

    // 0x1429520dd: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v12225;

    // 0x1429520ec: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v12609;

    // 0x1429520fb: mov rdx, qword ptr [r12 + 0x108]
    rdx = v12233;

    // 0x14295210a: mov rdx, qword ptr [r12 + 0x128]
    rdx = v12239;

    // 0x142952119: mov rdx, qword ptr [r12 + 0x158]
    rdx = v12247;

    // 0x142952128: mov rdx, qword ptr [r12 + 0x170]
    rdx = v12251;

    // 0x142952142: mov rax, rsi
    rax = v13047;

    // 0x142952145: shr rax, 0x2a
    rax = t234;

    // 0x14295214e: lea rdx, [rsi + rcx]
    rdx = t235;

    // 0x142952152: and rdx, rdi
    rdx = t236;

    // 0x142952158: adc eax, 0
    rax = t237;

    // 0x142952165: mov rdi, r15
    rdi = v13269;

    // 0x142952168: xor rdi, rsi
    rdi = v13319;

    // 0x14295216f: mov rcx, rdi
    rcx = v13330;

    // 0x142952176: mov r11, rdi
    r11 = v13330;

    // 0x142952180: shl rax, 0x2a
    rax = t238;

    // 0x142952184: or rax, rdx
    rax = t239;

    // 0x142952198: mov rdi, r15
    rdi = v13269;

    // 0x14295219b: xor rdi, rsi
    rdi = v13384;

    // 0x1429521a2: mov rcx, rdi
    rcx = v13395;

    // 0x1429521a9: mov rdx, rdi
    rdx = v13395;

    // 0x1429521c7: mov rdi, r15
    rdi = v13269;

    // 0x1429521ca: xor rdi, rsi
    rdi = v13442;

    // 0x1429521d1: mov rcx, rdi
    rcx = v13453;

    // 0x1429521d8: mov r8, rdi
    r8 = v13453;

    // 0x14295220a: mov rdi, r10
    rdi = v13151;

    // 0x14295220d: sub rdi, rax
    rdi = t240;

    // 0x14295221b: sub rdx, r15
    rdx = v13543;

    // 0x142952220: or r9, rcx
    r9 = v13484;

    // 0x142952231: mov r9, r15
    r9 = v13269;

    // 0x142952234: xor r9, r8
    r9 = v13569;

    // 0x14295223b: mov rcx, r9
    rcx = v13580;

    // 0x142952242: mov r10, r9
    r10 = v13580;

    // 0x14295227f: imul rdx, rax
    rdx = v13545;

    // 0x14295228a: mov rax, rsi
    rax = v13676;

    // 0x142952294: sub rax, r15
    rax = v13678;

    // 0x14295229a: add rdx, r15
    rdx = v13672;

    // 0x1429522bd: mov r11, r14
    r11 = v13051;

    // 0x1429522c6: mov rcx, rsi
    rcx = v13676;

    // 0x1429522c9: mov r14, rsi
    r14 = v13676;

    // 0x1429522e0: add rdx, rax
    rdx = v13754;

    // 0x14295231e: mov rax, qword ptr [rbp - 0x108]
    rax = v13256;

    // 0x142952330: mov rcx, rax
    rcx = v13849;

    // 0x142952333: mov r9, rax
    r9 = v13849;

    // 0x142952351: mov rdi, r8
    rdi = v13908;

    // 0x14295235b: mov rdi, r9
    rdi = v13871;

    // 0x142952382: mov rbx, r10
    rbx = v13919;

    // 0x142952388: mov r10, r8
    r10 = v13968;

    // 0x1429523af: mov r8, r14
    r8 = v13764;

    // 0x1429523c6: imul r8, rax
    r8 = v14029;

    // 0x1429523ca: mov r11, rax
    r11 = v14059;

    // 0x14295240b: mov rdx, r10
    rdx = v14165;

    // 0x14295240e: xor rdx, rdi
    rdx = v14167;

    // 0x142952415: mov rcx, rdx
    rcx = v14178;

    // 0x14295241c: mov rsi, rdx
    rsi = v14178;

    // 0x142952433: mov r9, r10
    r9 = v14165;

    // 0x142952436: xor r9, r8
    r9 = v14214;

    // 0x14295243d: mov rcx, r9
    rcx = v14225;

    // 0x142952444: mov rdx, r9
    rdx = v14225;

    // 0x142952466: mov r8, r10
    r8 = v14165;

    // 0x142952469: xor r8, rdi
    r8 = v14276;

    // 0x142952470: mov rcx, r8
    rcx = v14287;

    // 0x142952477: mov r9, r8
    r9 = v14287;

    // 0x1429524a8: mov r9, rsi
    r9 = v14352;

    // 0x1429524bc: mov rdi, r10
    rdi = v14165;

    // 0x1429524bf: xor rdi, rsi
    rdi = v14372;

    // 0x1429524c6: mov rcx, rdi
    rcx = v14383;

    // 0x1429524cd: mov r8, rdi
    r8 = v14383;

    // 0x14295256a: mov rdx, r14
    rdx = v13764;

    // 0x142952570: add rax, rcx
    rax = v14158;

    // 0x142952577: sub rdx, rcx
    rdx = v14632;

    // 0x142952580: imul rdx, r11
    rdx = v14659;

    // 0x14295260a: mov rcx, rsi
    rcx = v14918;

    // 0x14295261a: mov r14, rcx
    r14 = v14925;

    // 0x142952620: mov r11, rsi
    r11 = v14927;

    // 0x14295265a: mov r15, r11
    r15 = v14947;

    // 0x142952879: mov r13, qword ptr [rbp - 0x140]
    r13 = v15586;

    // 0x14295289b: mov r12, qword ptr [rbp - 0x138]
    r12 = v15669;

    // 0x142952930: mov rsi, qword ptr [rbp - 0x30]
    rsi = v15567;

    // 0x142952c5f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v13021;

    // 0x142952c63: mov r11, qword ptr [rbp - 0xf0]
    r11 = v14165;

    // 0x142952c6a: lea eax, [rcx + r11]
    rax = t241;

    // 0x142952c73: and eax, edx
    rax = t242;

    // 0x142952c75: mov rsi, rcx
    rsi = v17493;

    // 0x142952c78: mov r9, rcx
    r9 = v17493;

    // 0x142952c7b: shr rsi, 0x1c
    rsi = t243;

    // 0x142952c84: seta cl
    rcx = t244;

    // 0x142952c87: add esi, ecx
    rsi = t245;

    // 0x142952c89: mov r8, qword ptr [rbp - 0x68]
    r8 = v14544;

    // 0x142952c8d: lea edi, [rsi + r8]
    rdi = t245;

    // 0x142952c91: mov ebx, edi
    rbx = t245;

    // 0x142952c93: shl rdi, 0x1c
    rdi = t246;

    // 0x142952c97: or rax, rdi
    rax = t247;

    // 0x142952c9a: and ebx, edx
    rbx = t248;

    // 0x142952c9c: shr r9, 0x38
    r9 = t249;

    // 0x142952ca3: seta bl
    rbx = t250;

    // 0x142952cac: sete sil
    rsi = t251;

    // 0x142952cb0: and cl, sil
    rcx = t252;

    // 0x142952cb3: or cl, bl
    rcx = t253;

    // 0x142952cb5: add cl, r9b
    rcx = t254;

    // 0x142952cb8: movzx ecx, cl
    rcx = t255;

    // 0x142952cbb: shl rcx, 0x38
    rcx = t256;

    // 0x142952cc9: and rax, rsi
    rax = t257;

    // 0x142952ccc: or rax, rcx
    rax = t258;

    // 0x142952ccf: mov r9, r11
    r9 = v17495;

    // 0x142952ce8: sub rdi, rax
    rdi = t259;

    // 0x142952cf7: sub rdx, rax
    rdx = t260;

    // 0x142952cfa: sub rdx, rdi
    rdx = v17689;

    // 0x142952cfd: imul rdx, qword ptr [rbp - 0x20]
    rdx = v17697;

    // 0x142952d06: mov r11, qword ptr [rbp - 0xa8]
    r11 = v13204;

    // 0x142952d53: mov r8, qword ptr [rbp - 0x48]
    r8 = v14678;

    // 0x142952d57: mov rdx, qword ptr [rbp - 0x40]
    rdx = v14640;

    // 0x142952d62: add rax, rdi
    rax = v17643;

    // 0x142952d75: mov rdx, r10
    rdx = v17857;

    // 0x142952de8: seta al
    rax = t261;

    // 0x142952e31: mov rax, qword ptr [rbp - 0x38]
    rax = v17705;

    // 0x142952e35: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17864;

    // 0x142952e45: mov r8, qword ptr [rbp - 0x40]
    r8 = v14640;

    // 0x142952e49: mov r9, qword ptr [rbp - 0x48]
    r9 = v14678;

    // 0x142952eb4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v13981;

    // 0x142952ec5: mov r13, qword ptr [rbp - 0x58]
    r13 = v14608;

    // 0x142952ecd: add rcx, rax
    rcx = v18463;

    // 0x142952ed7: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v14029;

    // 0x142952ede: sub rdx, rax
    rdx = v18500;

    // 0x142952ee1: imul rdx, qword ptr [rbp - 0x20]
    rdx = v18502;

    // 0x142952f2f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v13269;

    // 0x142952f36: xor rdx, rax
    rdx = v18644;

    // 0x142952f3d: mov rcx, rdx
    rcx = v18655;

    // 0x142952f44: mov rsi, rdx
    rsi = v18655;

    // 0x142952f75: mov r8, rax
    r8 = v18704;

    // 0x142952f78: xor r8, rdx
    r8 = v18708;

    // 0x142952f7f: mov rcx, r8
    rcx = v18719;

    // 0x142952f86: mov rdi, r8
    rdi = v18719;

    // 0x142952fae: mov rdx, rax
    rdx = v18704;

    // 0x142952fb1: xor rdx, rsi
    rdx = v18769;

    // 0x142952fb8: mov rcx, rdx
    rcx = v18780;

    // 0x142952fbf: mov r8, rdx
    r8 = v18780;

    // 0x142952fdd: mov r9, rax
    r9 = v18704;

    // 0x142952fe0: xor r9, rdx
    r9 = v18827;

    // 0x142952fe7: mov rcx, r9
    rcx = v18838;

    // 0x142952fee: mov r14, r9
    r14 = v18838;

    // 0x14295301c: mov r9, rdx
    r9 = v18896;

    // 0x142953027: mov r12, qword ptr [rbp - 0x88]
    r12 = v13145;

    // 0x142953031: mov r11, qword ptr [rbp - 0xb8]
    r11 = v13745;

    // 0x142953045: mov r14, rbx
    r14 = v18922;

    // 0x142953048: sub r14, r10
    r14 = v18924;

    // 0x14295306b: mov r8, rax
    r8 = v18704;

    // 0x14295306e: xor r8, rdx
    r8 = v18971;

    // 0x142953075: mov rcx, r8
    rcx = v18982;

    // 0x14295307c: mov r9, r8
    r9 = v18982;

    // 0x142953090: mov r8, r12
    r8 = v18909;

    // 0x1429530ac: mov r12, rcx
    r12 = v19065;

    // 0x1429530b9: xor rax, rdx
    rax = v19069;

    // 0x1429530c0: mov rcx, rax
    rcx = v19078;

    // 0x1429530c7: mov r9, rax
    r9 = v19078;

    // 0x1429530ea: add r14, r10
    r14 = v18905;

    // 0x1429530ed: mov rcx, r9
    rcx = v19138;

    // 0x1429530f0: sub rcx, r14
    rcx = v19164;

    // 0x142953100: mov rdi, r13
    rdi = v18475;

    // 0x14295310a: add rax, r14
    rax = v19156;

    // 0x14295310d: mov r12, qword ptr [rbp - 0x90]
    r12 = v13008;

    // 0x142953114: mov rdx, r12
    rdx = v19205;

    // 0x142953117: xor rdx, rsi
    rdx = t262;

    // 0x14295311a: imul rdx, rsi
    rdx = t263;

    // 0x14295311e: mov rcx, rdx
    rcx = v19216;

    // 0x142953121: shr rcx, 0x3c
    rcx = t264;

    // 0x142953125: mov r10, rdx
    r10 = v19216;

    // 0x142953128: shr r10, 0x20
    r10 = t265;

    // 0x14295312c: shr r10, cl
    r10 = t266;

    // 0x14295312f: mov r14, rbx
    r14 = v18922;

    // 0x142953132: sub r14, rax
    r14 = v19245;

    // 0x142953139: mov rbx, rdi
    rbx = v19186;

    // 0x14295314a: sub r13, rax
    r13 = v19272;

    // 0x14295314d: sub r13, r14
    r13 = v19274;

    // 0x142953150: xor r10, rdx
    r10 = t267;

    // 0x142953153: imul r10, rsi
    r10 = t268;

    // 0x142953161: mov rdi, r12
    rdi = v19205;

    // 0x142953164: xor rdi, rdx
    rdi = t269;

    // 0x142953167: imul rdi, rdx
    rdi = t270;

    // 0x14295316b: mov rcx, rdi
    rcx = v19312;

    // 0x14295316e: shr rcx, 0x3c
    rcx = t271;

    // 0x142953172: mov rsi, rdi
    rsi = v19312;

    // 0x142953175: shr rsi, 0x20
    rsi = t272;

    // 0x142953179: shr rsi, cl
    rsi = t273;

    // 0x14295317c: xor rsi, rdi
    rsi = t274;

    // 0x14295317f: imul rsi, rdx
    rsi = t275;

    // 0x142953183: xor r10, rsi
    r10 = t276;

    // 0x142953190: xor rdi, r10
    rdi = t277;

    // 0x14295319d: mov r9, r12
    r9 = v19205;

    // 0x1429531a0: xor r9, rdx
    r9 = t278;

    // 0x1429531a3: imul r9, rdx
    r9 = t279;

    // 0x1429531a7: mov rcx, r9
    rcx = v19379;

    // 0x1429531aa: shr rcx, 0x3c
    rcx = t280;

    // 0x1429531ae: mov r10, r9
    r10 = v19379;

    // 0x1429531b1: shr r10, 0x20
    r10 = t281;

    // 0x1429531b5: shr r10, cl
    r10 = t282;

    // 0x1429531b8: xor r10, r9
    r10 = t283;

    // 0x1429531bb: imul r10, rdx
    r10 = t284;

    // 0x1429531bf: xor r10, rsi
    r10 = t285;

    // 0x1429531cc: mov r9, r12
    r9 = v19205;

    // 0x1429531cf: xor r9, rdx
    r9 = t286;

    // 0x1429531d2: imul r9, rdx
    r9 = t287;

    // 0x1429531d6: mov rcx, r9
    rcx = v19437;

    // 0x1429531d9: shr rcx, 0x3c
    rcx = t288;

    // 0x1429531dd: mov r15, r9
    r15 = v19437;

    // 0x1429531e0: shr r15, 0x20
    r15 = t289;

    // 0x1429531e4: shr r15, cl
    r15 = t290;

    // 0x1429531f1: xor rcx, r10
    rcx = t291;

    // 0x1429531f4: or rcx, rdi
    rcx = t292;

    // 0x1429531f7: xor r15, r9
    r15 = t293;

    // 0x1429531fa: imul r15, rdx
    r15 = t294;

    // 0x1429531fe: xor r15, rsi
    r15 = t295;

    // 0x14295320b: xor rdx, r15
    rdx = t296;

    // 0x14295320e: mov r8, r11
    r8 = v18913;

    // 0x142953214: mov r9, qword ptr [rbp - 0xc0]
    r9 = v14005;

    // 0x142953226: mov r10, rdi
    r10 = v19522;

    // 0x14295322b: or rdx, rcx
    rdx = t297;

    // 0x14295322e: sete dil
    rdi = t298;

    // 0x14295323f: mov rdi, r12
    rdi = v19205;

    // 0x142953242: xor rdi, rdx
    rdi = t299;

    // 0x142953245: imul rdi, rdx
    rdi = t300;

    // 0x142953249: mov rcx, rdi
    rcx = v19564;

    // 0x14295324c: shr rcx, 0x3c
    rcx = t301;

    // 0x142953250: mov r11, rdi
    r11 = v19564;

    // 0x142953253: shr r11, 0x20
    r11 = t302;

    // 0x142953257: shr r11, cl
    r11 = t303;

    // 0x14295325a: xor r11, rdi
    r11 = t304;

    // 0x14295325d: imul r11, rdx
    r11 = t305;

    // 0x142953261: xor r11, rsi
    r11 = t306;

    // 0x14295326b: mov rcx, r11
    rcx = v19604;

    // 0x14295326e: sub rcx, rax
    rcx = v19622;

    // 0x142953271: sub rcx, r14
    rcx = v19624;

    // 0x142953274: sub rcx, r13
    rcx = v19632;

    // 0x142953281: add rdx, rcx
    rdx = t307;

    // 0x142953284: add rax, qword ptr [rbp - 0x120]
    rax = v12995;

    // 0x14295328b: add rax, r14
    rax = v19658;

    // 0x14295328e: add rax, r13
    rax = v19666;

    // 0x1429532a9: add rcx, rdx
    rcx = v19684;

    // 0x1429532b0: mov rax, qword ptr [rbp - 0x50]
    rax = v14485;

    // 0x1429532b7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v14544;

    // 0x1429532be: mov rdi, qword ptr [rbp - 0x10]
    rdi = v17740;

    // 0x1429532c2: mov rax, qword ptr [rbp - 0x70]
    rax = v17758;

    // 0x142953300: add rcx, rsi
    rcx = v19801;

    // 0x14295330d: imul rdx, r12
    rdx = t308;

    // 0x142953311: add rdx, rsi
    rdx = t309;

    // 0x142953314: add rsi, r12
    rsi = t310;

    // 0x14295331c: sub rdx, rcx
    rdx = v19823;

    // 0x14295331f: sub rsi, rcx
    rsi = v19831;

    // 0x142953322: add rcx, rax
    rcx = v19747;

    // 0x142953325: mov rax, rbx
    rax = v19259;

    // 0x142953328: or rax, qword ptr [rbp - 0x48]
    rax = v19109;

    // 0x142953334: sub rsi, rdx
    rsi = v19851;

    // 0x142953337: add rcx, rdx
    rcx = v19859;

    // 0x142953347: mov r8, rax
    r8 = v19909;

    // 0x14295334a: or r10, r9
    r10 = v19546;

    // 0x14295335b: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v13204;

    // 0x142953362: mov rdi, rbx
    rdi = v19939;

    // 0x142953365: xor rdi, rdx
    rdi = v19937;

    // 0x14295336c: mov rcx, rdi
    rcx = v19950;

    // 0x142953373: mov rax, rdi
    rax = v19950;

    // 0x142953381: add r8, rsi
    r8 = v19917;

    // 0x142953399: mov rdi, rbx
    rdi = v19939;

    // 0x14295339c: xor rdi, rdx
    rdi = v20013;

    // 0x1429533a3: mov rcx, rdi
    rcx = v20024;

    // 0x1429533aa: mov rsi, rdi
    rsi = v20024;

    // 0x1429533c8: mov rdi, rbx
    rdi = v19939;

    // 0x1429533cb: xor rdi, rdx
    rdi = v20071;

    // 0x1429533d2: mov rcx, rdi
    rcx = v20082;

    // 0x1429533d9: mov r11, rdi
    r11 = v20082;

    // 0x142953407: or rsi, rcx
    rsi = v20113;

    // 0x142953414: mov rdi, rbx
    rdi = v19939;

    // 0x142953417: xor rdi, rdx
    rdi = v20154;

    // 0x14295341e: mov rcx, rdi
    rcx = v20165;

    // 0x142953425: mov r11, rdi
    r11 = v20165;

    // 0x142953449: or rax, rsi
    rax = v20147;

    // 0x14295345a: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v13269;

    // 0x142953461: mov rdx, rdi
    rdx = v20239;

    // 0x142953464: xor rdx, rax
    rdx = v20237;

    // 0x14295346b: mov rcx, rdx
    rcx = v20250;

    // 0x142953472: mov rsi, rdx
    rsi = v20250;

    // 0x142953489: xor rdi, rdx
    rdi = v20286;

    // 0x142953490: mov rcx, rdi
    rcx = v20295;

    // 0x142953497: mov r14, rdi
    r14 = v20295;

    // 0x1429534d0: mov r10, qword ptr [rbp - 0xc8]
    r10 = v13034;

    // 0x1429534d7: mov r14, r10
    r14 = v20367;

    // 0x1429534da: and r14, rax
    r14 = t311;

    // 0x1429534dd: or r11, r14
    r11 = v20371;

    // 0x1429534e0: mov rdx, rbx
    rdx = v19939;

    // 0x1429534e3: mov rsi, rbx
    rsi = v19939;

    // 0x1429534f6: mov rcx, r9
    rcx = v20357;

    // 0x1429534f9: sub rcx, rbx
    rcx = v20406;

    // 0x142953500: mov rax, r9
    rax = v20357;

    // 0x14295351d: or rax, rcx
    rax = v20456;

    // 0x14295352a: mov rdx, rax
    rdx = v20486;

    // 0x14295352d: xor rdx, r8
    rdx = v20493;

    // 0x142953534: mov rcx, rdx
    rcx = v20504;

    // 0x14295353b: mov rsi, rdx
    rsi = v20504;

    // 0x14295354f: mov r12, rax
    r12 = v20486;

    // 0x142953552: xor r12, rdi
    r12 = v20533;

    // 0x142953559: mov rcx, r12
    rcx = v20544;

    // 0x142953560: mov r15, r12
    r15 = v20544;

    // 0x142953592: mov r8, rax
    r8 = v20486;

    // 0x142953595: xor r8, rdx
    r8 = v20611;

    // 0x14295359c: mov rcx, r8
    rcx = v20622;

    // 0x1429535a3: mov r15, r8
    r15 = v20622;

    // 0x1429535aa: shr r15, cl
    r15 = v20637;

    // 0x1429535c4: or rdx, rdi
    rdx = v20604;

    // 0x1429535d1: xor rax, rdi
    rax = v20685;

    // 0x1429535d8: mov rcx, rax
    rcx = v20694;

    // 0x1429535df: mov r8, rax
    r8 = v20694;

    // 0x142953602: or rax, rdx
    rax = v20678;

    // 0x142953608: sub r14, r11
    r14 = t312;

    // 0x14295360b: add r14, rcx
    r14 = v20766;

    // 0x14295360e: mov r8, qword ptr [rbp - 0xf8]
    r8 = v13654;

    // 0x142953615: imul r14, r8
    r14 = v20774;

    // 0x142953619: sub r10, r11
    r10 = t313;

    // 0x14295361c: lea rax, [r14 + r11]
    rax = t314;

    // 0x142953620: sub r10, r14
    r10 = t315;

    // 0x142953623: mov rdx, qword ptr [rbp - 0x50]
    rdx = v19869;

    // 0x142953627: mov r11, qword ptr [rbp - 0x20]
    r11 = v18934;

    // 0x14295362b: or rdx, r11
    rdx = v20808;

    // 0x142953635: mov r12, qword ptr [rbp - 0x40]
    r12 = v19919;

    // 0x142953639: or rdx, r12
    rdx = v20828;

    // 0x142953640: mov r14, rdx
    r14 = v20830;

    // 0x142953643: add r10, rax
    r10 = v20796;

    // 0x14295364d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v13637;

    // 0x142953654: mov rax, rdx
    rax = v20862;

    // 0x14295365d: mov r10, qword ptr [rbp - 0x178]
    r10 = v13730;

    // 0x142953664: mov rcx, r10
    rcx = v20881;

    // 0x142953667: sub rcx, rdx
    rcx = v20883;

    // 0x14295367c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v18510;

    // 0x142953683: mov rdi, qword ptr [rbp - 0x98]
    rdi = v18481;

    // 0x14295369f: or r10, rcx
    r10 = v20893;

    // 0x1429536ac: mov rdx, r10
    rdx = v20974;

    // 0x1429536af: xor rdx, rax
    rdx = v20981;

    // 0x1429536b6: mov rcx, rdx
    rcx = v20992;

    // 0x1429536bd: mov r15, rdx
    r15 = v20992;

    // 0x1429536d4: mov rdi, r10
    rdi = v20974;

    // 0x1429536d7: xor rdi, rsi
    rdi = v21028;

    // 0x1429536de: mov rcx, rdi
    rcx = v21039;

    // 0x1429536e5: mov rdx, rdi
    rdx = v21039;

    // 0x142953707: mov rsi, r10
    rsi = v20974;

    // 0x14295370a: xor rsi, rax
    rsi = v21090;

    // 0x142953711: mov rcx, rsi
    rcx = v21101;

    // 0x142953718: mov rdi, rsi
    rdi = v21101;

    // 0x142953746: or rax, rcx
    rax = v21132;

    // 0x142953753: xor r10, rsi
    r10 = v21173;

    // 0x14295375a: mov rcx, r10
    rcx = v21182;

    // 0x142953761: mov rdi, r10
    rdi = v21182;

    // 0x142953784: or rcx, rax
    rcx = v21166;

    // 0x14295378a: mov r13, qword ptr [rbp - 0xd0]
    r13 = v13047;

    // 0x142953798: and rax, r13
    rax = t316;

    // 0x14295379b: or rdx, rax
    rdx = t317;

    // 0x14295379e: sub r9, rdx
    r9 = t318;

    // 0x1429537a1: imul r9, r8
    r9 = v21272;

    // 0x1429537a5: sub r13, rdx
    r13 = t319;

    // 0x1429537a8: lea rax, [r9 + rdx]
    rax = t320;

    // 0x1429537ac: mov rcx, r13
    rcx = v21284;

    // 0x1429537af: sub rcx, r9
    rcx = t321;

    // 0x1429537b2: mov r9, r14
    r9 = v20841;

    // 0x1429537bd: add rcx, rax
    rcx = v21292;

    // 0x1429537c7: mov rax, qword ptr [rbp - 0xb8]
    rax = v13745;

    // 0x1429537d7: mov rax, qword ptr [rbp - 0x30]
    rax = v19047;

    // 0x142953811: or rcx, r12
    rcx = v21430;

    // 0x14295381e: imul rdx, rcx
    rdx = v21444;

    // 0x14295382f: imul rbx, qword ptr [rbp - 0x180]
    rbx = v13165;

    // 0x142953849: mov r8, qword ptr [rbp - 0x110]
    r8 = v13191;

    // 0x142953850: sub rdx, r8
    rdx = v21466;

    // 0x142953853: mov rsi, rdx
    rsi = v21472;

    // 0x142953868: sub rdi, rsi
    rdi = v21488;

    // 0x142953870: add rdi, rsi
    rdi = v21482;

    // 0x142953873: add r8, rdi
    r8 = v21504;

    // 0x142953876: sub rdx, rdi
    rdx = v21472;

    // 0x14295387e: add r8, rdx
    r8 = v21528;

    // 0x142953881: add rdx, rdi
    rdx = v21504;

    // 0x14295388b: add rdx, r8
    rdx = v21532;

    // 0x14295388e: mov r13, qword ptr [rbp - 0xa8]
    r13 = v13204;

    // 0x142953895: mov rsi, r13
    rsi = v21568;

    // 0x142953898: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v13269;

    // 0x14295389f: sub rsi, rdi
    rsi = v21570;

    // 0x1429538a6: add rsi, rdi
    rsi = v21572;

    // 0x1429538a9: mov r8, qword ptr [rbp - 0x150]
    r8 = v14943;

    // 0x1429538c9: mov r11, qword ptr [rbp - 0x160]
    r11 = v14951;

    // 0x1429538d7: mov rcx, r8
    rcx = v21627;

    // 0x1429538da: mov rax, qword ptr [rbp - 0x158]
    rax = v14947;

    // 0x1429538f8: mov r10, qword ptr [rbp - 0x170]
    r10 = v14708;

    // 0x14295390f: mov r9, r8
    r9 = v21701;

    // 0x142953916: or r11, r9
    r11 = v21711;

    // 0x14295392f: mov rdi, qword ptr [rbp - 0x148]
    rdi = v12876;

    // 0x142953936: mov r9, qword ptr [rbp - 0x28]
    r9 = v19707;

    // 0x14295393d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v19983;

    // 0x142953945: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v20843;

    // 0x142953950: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v21321;

    // 0x142953969: seta cl
    rcx = t322;

    // 0x142953997: or r11, rcx
    r11 = v21899;

    // 0x1429539a8: mov rsi, qword ptr [rbp - 0x188]
    rsi = v13217;

    // 0x1429539af: sub rcx, rsi
    rcx = v21915;

    // 0x1429539b2: mov r8, qword ptr [rbp - 0x20]
    r8 = v18934;

    // 0x1429539c8: sub rdx, rcx
    rdx = v21937;

    // 0x1429539cb: mov r11, qword ptr [rbp - 0x50]
    r11 = v19869;

    // 0x1429539d3: add rdx, rcx
    rdx = v21931;

    // 0x1429539d6: add rsi, rdx
    rsi = v21955;

    // 0x1429539dc: mov r10, qword ptr [rbp - 0x40]
    r10 = v19919;

    // 0x1429539e4: add rdx, rsi
    rdx = v21963;

    // 0x1429539ee: mov rax, qword ptr [rbp - 0x78]
    rax = v17902;

    // 0x142953a0c: mov rsi, qword ptr [rbp - 0x190]
    rsi = v13230;

    // 0x142953a13: sub rdx, rsi
    rdx = v22024;

    // 0x142953a28: sub rcx, rdx
    rcx = v22044;

    // 0x142953a2f: add rcx, rdx
    rcx = v22038;

    // 0x142953a32: add rsi, rcx
    rsi = v22060;

    // 0x142953a3c: add rcx, rsi
    rcx = v22068;

    // 0x142953a46: mov rcx, qword ptr [rbp - 0x198]
    rcx = v13243;

    // 0x142953a4d: sub rcx, r13
    rcx = v22107;

    // 0x142953a50: mov rdx, qword ptr [rbp - 0x10]
    rdx = v20841;

    // 0x142953a58: add rcx, r13
    rcx = v21568;

    // 0x142953a62: mov rcx, qword ptr [rbp - 0x108]
    rcx = v13256;

    // 0x142953a69: mov rax, qword ptr [rbp - 0x100]
    rax = v13637;

    // 0x142953a70: sub rcx, rax
    rcx = v22142;

    // 0x142953a77: add rcx, rax
    rcx = v22144;

    // 0x142953a81: or r14, qword ptr [rbp - 0x58]
    r14 = v21375;

    // 0x142953a8f: mov rax, qword ptr [rbp - 0x80]
    rax = v19138;

    // 0x142953a96: imul r14, rcx
    r14 = v22188;

    // 0x142953aab: mov rsi, qword ptr [rbp - 0x120]
    rsi = v12995;

    // 0x142953ace: mov rcx, rax
    rcx = v22253;

    // 0x142953ae2: add rax, rdx
    rax = v22265;

    // 0x142953af6: add rax, qword ptr [rbp - 0x88]
    rax = t323;

    // 0x142953b05: mov rdx, qword ptr [rbp - 0x118]
    rdx = v13178;

    // 0x142953b1c: add rcx, rax
    rcx = v22322;

    // 0x142953b30: mov rsi, qword ptr [rbp - 0x90]
    rsi = v20810;

    // 0x142953b50: mov rsi, rcx
    rsi = v22367;

    // 0x142953b5d: add rcx, rsi
    rcx = v22373;

    // 0x142953b64: add rax, rdx
    rax = v22310;

    // 0x142953b67: add rax, rcx
    rax = v22387;

    // 0x142953b7a: mov r12, rdi
    r12 = v21767;

    // 0x142953b84: pop rbp
    rbp = v12237;

    // 0x140470b04: mov rsp, r12
    rsp = v22421;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v21782;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12201;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v21795;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v21808;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12215;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v21560;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v21586;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12229;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12231;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v21985;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12237;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v22088;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12606;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v22123;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v22158;

    // 0x14038d2f8: pop rax
    rax = v22481;

    // 0x14038d313: pop rax
    rax = v22749;

    // 0x14038d3d5: pop rbx
    rbx = v22499;

    // 0x14038d3d6: pop rax
    rax = v22796;

    // 0x141990d21: mov rax, qword ptr [r12 + 0xb8]
    rax = v22858;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v23174;

    // 0x14038efcd: mov rsp, r12
    rsp = v23141;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t324;
    zmm0 = t325;
    zmm0 = t326;
    zmm0 = t327;
    zmm0 = t328;

    // 0x14038f004: mov r12, rsp
    r12 = v23214;

    // 0x140218766: mov rsi, qword ptr [r12 + 0x40]
    rsi = v22459;

    // 0x14021876b: mov rdi, qword ptr [r12 + 0x48]
    rdi = v22461;

    // 0x140218770: mov r8, qword ptr [r12 + 0x80]
    r8 = v22469;

    // 0x140218788: mov r10, qword ptr [r12 + 0xf0]
    r10 = v22483;

    // 0x140218790: mov r11, qword ptr [r12 + 0xf8]
    r11 = v22485;

    // 0x140218798: mov rbx, qword ptr [r12 + 0x118]
    rbx = v22491;

    // 0x140218815: mov r8, rsi
    r8 = v24346;

    // 0x140495926: mov rsp, r12
    rsp = v24184;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v24365;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v24227;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v24394;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v22461;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v24407;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v24420;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v24365;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v24449;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v22485;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v22491;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v24223;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v24227;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v24348;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v24524;

    // 0x14014ff7b: mov rax, rcx
    rax = v24518;

    // 0x14014ff88: mov r10, rsi
    r10 = v24652;

    // 0x14014ff8f: mov rbx, r10
    rbx = v24660;

    // 0x14014ff96: mov rcx, r10
    rcx = v24660;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v24574;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v24548;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v24716;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feef0;

    // 0x140097d91: mov r9, rdx
    r9 = v24779;

    // 0x140097d94: mov rax, rcx
    rax = v24756;

    // 0x140097da1: mov r10, rcx
    r10 = v24756;

    // 0x140097da8: mov rsi, r10
    rsi = v24837;

    // 0x140097daf: mov rcx, r10
    rcx = v24837;

    // 0x140097db6: shr rsi, cl
    rsi = v24843;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v24892;

    // 0x140097e1c: mov rax, r10
    rax = v24929;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t329;
    *(uint8_t*)0x7fff001fee4e = t330;
    *(uint8_t*)0x7fff001fee4d = t331;
    *(uint8_t*)0x7fff001fee4c = t332;
    *(uint8_t*)0x7fff001fee4b = t333;
    *(uint8_t*)0x7fff001fee4a = t334;
    *(uint8_t*)0x7fff001fee49 = t335;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t336;
    *(uint8_t*)0x7fff001fee76 = t337;
    *(uint8_t*)0x7fff001fee75 = t338;
    *(uint8_t*)0x7fff001fee74 = t339;
    *(uint8_t*)0x7fff001fee73 = t340;
    *(uint8_t*)0x7fff001fee72 = t341;
    *(uint8_t*)0x7fff001fee71 = t342;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t343;
    *(uint8_t*)0x7fff001fee96 = t344;
    *(uint8_t*)0x7fff001fee95 = t345;
    *(uint8_t*)0x7fff001fee94 = t346;
    *(uint8_t*)0x7fff001fee93 = t347;
    *(uint8_t*)0x7fff001fee92 = t348;
    *(uint8_t*)0x7fff001fee91 = t349;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t350;
    *(uint8_t*)0x7fff001feece = t351;
    *(uint8_t*)0x7fff001feecd = t352;
    *(uint8_t*)0x7fff001feecc = t353;
    *(uint8_t*)0x7fff001feecb = t354;
    *(uint8_t*)0x7fff001feeca = t355;
    *(uint8_t*)0x7fff001feec9 = t356;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t357;
    *(uint8_t*)0x7fff001fee26 = t358;
    *(uint8_t*)0x7fff001fee25 = t359;
    *(uint8_t*)0x7fff001fee24 = t360;
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t364;
    *(uint8_t*)0x7fff001fef2e = t365;
    *(uint8_t*)0x7fff001fef2d = t366;
    *(uint8_t*)0x7fff001fef2c = t367;
    *(uint8_t*)0x7fff001fef2b = t368;
    *(uint8_t*)0x7fff001fef2a = t369;
    *(uint8_t*)0x7fff001fef29 = t370;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t371;
    *(uint8_t*)0x7fff001fef3e = t372;
    *(uint8_t*)0x7fff001fef3d = t373;
    *(uint8_t*)0x7fff001fef3c = t374;
    *(uint8_t*)0x7fff001fef3b = t375;
    *(uint8_t*)0x7fff001fef3a = t376;
    *(uint8_t*)0x7fff001fef39 = t377;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t378;
    *(uint8_t*)0x7fff001fef46 = t379;
    *(uint8_t*)0x7fff001fef45 = t380;
    *(uint8_t*)0x7fff001fef44 = t381;
    *(uint8_t*)0x7fff001fef43 = t382;
    *(uint8_t*)0x7fff001fef42 = t383;
    *(uint8_t*)0x7fff001fef41 = t384;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t385;
    *(uint8_t*)0x7fff001fef66 = t386;
    *(uint8_t*)0x7fff001fef65 = t387;
    *(uint8_t*)0x7fff001fef64 = t388;
    *(uint8_t*)0x7fff001fef63 = t389;
    *(uint8_t*)0x7fff001fef62 = t390;
    *(uint8_t*)0x7fff001fef61 = t391;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t392;
    *(uint8_t*)0x7fff001fef96 = t393;
    *(uint8_t*)0x7fff001fef95 = t394;
    *(uint8_t*)0x7fff001fef94 = t395;
    *(uint8_t*)0x7fff001fef93 = t396;
    *(uint8_t*)0x7fff001fef92 = t397;
    *(uint8_t*)0x7fff001fef91 = t398;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t399;
    *(uint8_t*)0x7fff001fef9e = t400;
    *(uint8_t*)0x7fff001fef9d = t401;
    *(uint8_t*)0x7fff001fef9c = t402;
    *(uint8_t*)0x7fff001fef9b = t403;
    *(uint8_t*)0x7fff001fef9a = t404;
    *(uint8_t*)0x7fff001fef99 = t405;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t406;
    *(uint8_t*)0x7fff001fefb6 = t407;
    *(uint8_t*)0x7fff001fefb5 = t408;
    *(uint8_t*)0x7fff001fefb4 = t409;
    *(uint8_t*)0x7fff001fefb3 = t410;
    *(uint8_t*)0x7fff001fefb2 = t411;
    *(uint8_t*)0x7fff001fefb1 = t412;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403dd5f9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14003d1ce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14003d1df: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14278a255: push rbp
    *(uint8_t*)0x7fff001fee37 = t385;
    *(uint8_t*)0x7fff001fee36 = t386;
    *(uint8_t*)0x7fff001fee35 = t387;
    *(uint8_t*)0x7fff001fee34 = t388;
    *(uint8_t*)0x7fff001fee33 = t389;
    *(uint8_t*)0x7fff001fee32 = t390;
    *(uint8_t*)0x7fff001fee31 = t391;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14278a275: mov ecx, esi
    *(bytes<0>*)<sym> = t413;

    // 0x14278a277: and ecx, edi
    *(bytes<0>*)<sym> = t414;

    // 0x14278a279: lea eax, [rsi + 0x18]
    *(bytes<0>*)<sym> = t415;

    // 0x14278a27c: and eax, edi
    *(bytes<0>*)<sym> = t416;

    // 0x14278a284: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t417;
    *(uint8_t*)0x7fff001fed7e = t418;
    *(uint8_t*)0x7fff001fed7d = t419;
    *(uint8_t*)0x7fff001fed7c = t420;
    *(uint8_t*)0x7fff001fed7b = t421;
    *(uint8_t*)0x7fff001fed7a = t422;
    *(uint8_t*)0x7fff001fed79 = t423;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14278a28f: mov esi, edx
    *(bytes<0>*)<sym> = t424;

    // 0x14278a291: and esi, edi
    *(bytes<0>*)<sym> = t425;

    // 0x14278a293: cmp eax, ecx
    *(bytes<0>*)<sym> = t426;

    // 0x14278a295: adc edx, 0
    *(bytes<0>*)<sym> = t427;

    // 0x14278a29a: and ecx, edi
    *(bytes<0>*)<sym> = t428;

    // 0x14278a2aa: cmp ecx, esi
    *(bytes<0>*)<sym> = t429;

    // 0x14278a2ac: adc edx, 0
    *(bytes<0>*)<sym> = t430;

    // 0x14278a2cf: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfa6ef10ad8c97d2f;

    // 0x14278a2d5: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v2960;

    // 0x14278a2e8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfa6ef10ad8c97d30;

    // 0x14278a30a: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2990;

    // 0x14278a31e: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v2992;

    // 0x14278a343: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xabfd0a082a7ff5cd;

    // 0x14278a356: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xabfd0a082a7ff5ce;

    // 0x14278a36a: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x14278a389: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3133;

    // 0x14278a39c: cmp r13, 0x48
    *(bytes<0>*)<sym> = 0x23ad15000;

    // 0x14278a3cb: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x62312e3fe61d1180;

    // 0x14278a3dc: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3253;

    // 0x14278a3e7: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t431;
    *(uint8_t*)0x7fff001fedbe = t432;
    *(uint8_t*)0x7fff001fedbd = t433;
    *(uint8_t*)0x7fff001fedbc = t434;
    *(uint8_t*)0x7fff001fedbb = t435;
    *(uint8_t*)0x7fff001fedba = t436;
    *(uint8_t*)0x7fff001fedb9 = t437;
    *(uint64_t*)0x7fff001fedb8 = v3266;

    // 0x14278a3ef: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t438;
    *(uint8_t*)0x7fff001fedb6 = t439;
    *(uint8_t*)0x7fff001fedb5 = t440;
    *(uint8_t*)0x7fff001fedb4 = t441;
    *(uint8_t*)0x7fff001fedb3 = t442;
    *(uint8_t*)0x7fff001fedb2 = t443;
    *(uint8_t*)0x7fff001fedb1 = t444;
    *(uint64_t*)0x7fff001fedb0 = v3279;

    // 0x14278a3f7: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3292;

    // 0x14278a3ff: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t445;
    *(uint8_t*)0x7fff001fedee = t446;
    *(uint8_t*)0x7fff001feded = t447;
    *(uint8_t*)0x7fff001fedec = t448;
    *(uint8_t*)0x7fff001fedeb = t449;
    *(uint8_t*)0x7fff001fedea = t450;
    *(uint8_t*)0x7fff001fede9 = t451;
    *(uint64_t*)0x7fff001fede8 = v3305;

    // 0x14278a40a: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3318;

    // 0x14278a418: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t452;
    *(uint8_t*)0x7fff001fecf6 = t453;
    *(uint8_t*)0x7fff001fecf5 = t454;
    *(uint8_t*)0x7fff001fecf4 = t455;
    *(uint8_t*)0x7fff001fecf3 = t456;
    *(uint8_t*)0x7fff001fecf2 = t457;
    *(uint8_t*)0x7fff001fecf1 = t458;
    *(uint64_t*)0x7fff001fecf0 = v3331;

    // 0x14278a426: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3344;

    // 0x14278a434: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t459;
    *(uint8_t*)0x7fff001fecde = t460;
    *(uint8_t*)0x7fff001fecdd = t461;
    *(uint8_t*)0x7fff001fecdc = t462;
    *(uint8_t*)0x7fff001fecdb = t463;
    *(uint8_t*)0x7fff001fecda = t464;
    *(uint8_t*)0x7fff001fecd9 = t465;
    *(uint64_t*)0x7fff001fecd8 = v3357;

    // 0x14278a442: mov qword ptr [rbp - 0x170], rdi
    *(uint64_t*)0x7fff001fecc0 = v3370;

    // 0x14278a450: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t466;
    *(uint8_t*)0x7fff001fecbe = t467;
    *(uint8_t*)0x7fff001fecbd = t468;
    *(uint8_t*)0x7fff001fecbc = t469;
    *(uint8_t*)0x7fff001fecbb = t470;
    *(uint8_t*)0x7fff001fecba = t471;
    *(uint8_t*)0x7fff001fecb9 = t472;
    *(uint64_t*)0x7fff001fecb8 = v3383;

    // 0x14278a45e: mov qword ptr [rbp - 0x190], rdi
    *(uint64_t*)0x7fff001feca0 = v3396;

    // 0x14278a46c: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t473;
    *(uint8_t*)0x7fff001fec9e = t474;
    *(uint8_t*)0x7fff001fec9d = t475;
    *(uint8_t*)0x7fff001fec9c = t476;
    *(uint8_t*)0x7fff001fec9b = t477;
    *(uint8_t*)0x7fff001fec9a = t478;
    *(uint8_t*)0x7fff001fec99 = t479;
    *(uint64_t*)0x7fff001fec98 = v3409;

    // 0x14278a47a: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t480;
    *(uint8_t*)0x7fff001fec96 = t481;
    *(uint8_t*)0x7fff001fec95 = t482;
    *(uint8_t*)0x7fff001fec94 = t483;
    *(uint8_t*)0x7fff001fec93 = t484;
    *(uint8_t*)0x7fff001fec92 = t485;
    *(uint8_t*)0x7fff001fec91 = t486;
    *(uint64_t*)0x7fff001fec90 = v3422;

    // 0x14278a488: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t487;
    *(uint8_t*)0x7fff001fed8e = t488;
    *(uint8_t*)0x7fff001fed8d = t489;
    *(uint8_t*)0x7fff001fed8c = t490;
    *(uint8_t*)0x7fff001fed8b = t491;
    *(uint8_t*)0x7fff001fed8a = t492;
    *(uint8_t*)0x7fff001fed89 = t493;
    *(uint64_t*)0x7fff001fed88 = v3435;

    // 0x14278a493: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3448;

    // 0x14278a4b7: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x14278a4ce: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v3527;

    // 0x14278a4fc: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3226;

    // 0x14278a50d: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001ff008 = v3598;

    // 0x14278a527: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x50;

    // 0x14278a552: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3691;

    // 0x14278a561: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x58;

    // 0x14278a57f: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3759;

    // 0x14278a58e: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x60;

    // 0x14278a5ac: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v3827;

    // 0x14278a5bb: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x68;

    // 0x14278a5d9: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v3895;

    // 0x14278a5e8: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x70;

    // 0x14278a606: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3963;

    // 0x14278a615: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x78;

    // 0x14278a64b: cmp rsi, 8
    *(bytes<0>*)<sym> = t494;

    // 0x14278a64f: adc ecx, 0
    *(bytes<0>*)<sym> = t495;

    // 0x14278a666: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3249;

    // 0x14278a684: cmp rax, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x14278a687: mov ebx, r10d
    *(bytes<0>*)<sym> = t497;

    // 0x14278a68a: adc ebx, 0
    *(bytes<0>*)<sym> = t498;

    // 0x14278a70f: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4242;

    // 0x14278a735: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v4234;

    // 0x14278a798: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14278a7c4: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v4544;

    // 0x14278a7c8: cmp r12, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x80;

    // 0x14278a803: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4619;

    // 0x14278a807: cmp rcx, rax
    *(bytes<0>*)<sym> = t499;

    // 0x14278a80a: adc r10d, 0
    *(bytes<0>*)<sym> = t500;

    // 0x14278a828: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4517;

    // 0x14278a8f4: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4885;

    // 0x14278a9b1: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v5104;

    // 0x14278a9bc: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v5119;

    // 0x14278a9c6: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed00 = v5134;

    // 0x14278aa1d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf9551eac33badefd;

    // 0x14278aa50: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5297;

    // 0x14278ab2c: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v5557;

    // 0x14278ab54: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5600;

    // 0x14278ab8a: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t501;
    *(uint8_t*)0x7fff001fed16 = t502;
    *(uint8_t*)0x7fff001fed15 = t503;
    *(uint8_t*)0x7fff001fed14 = t504;
    *(uint8_t*)0x7fff001fed13 = t505;
    *(uint8_t*)0x7fff001fed12 = t506;
    *(uint8_t*)0x7fff001fed11 = t507;
    *(uint64_t*)0x7fff001fed10 = v5671;

    // 0x14278ac23: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t508;
    *(uint8_t*)0x7fff001fed46 = t509;
    *(uint8_t*)0x7fff001fed45 = t510;
    *(uint8_t*)0x7fff001fed44 = t511;
    *(uint8_t*)0x7fff001fed43 = t512;
    *(uint8_t*)0x7fff001fed42 = t513;
    *(uint8_t*)0x7fff001fed41 = t514;
    *(uint64_t*)0x7fff001fed40 = v5844;

    // 0x14278ac66: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t515;
    *(uint8_t*)0x7fff001fed3e = t516;
    *(uint8_t*)0x7fff001fed3d = t517;
    *(uint8_t*)0x7fff001fed3c = t518;
    *(uint8_t*)0x7fff001fed3b = t519;
    *(uint8_t*)0x7fff001fed3a = t520;
    *(uint8_t*)0x7fff001fed39 = t521;
    *(uint64_t*)0x7fff001fed38 = v5924;

    // 0x14278ac89: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5971;

    // 0x14278acd9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t522;
    *(uint8_t*)0x7fff001fed4e = t523;
    *(uint8_t*)0x7fff001fed4d = t524;
    *(uint8_t*)0x7fff001fed4c = t525;
    *(uint8_t*)0x7fff001fed4b = t526;
    *(uint8_t*)0x7fff001fed4a = t527;
    *(uint8_t*)0x7fff001fed49 = t528;
    *(uint64_t*)0x7fff001fed48 = v6066;

    // 0x14278acf0: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6090;

    // 0x14278ad23: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t529;
    *(uint8_t*)0x7fff001fed1e = t530;
    *(uint8_t*)0x7fff001fed1d = t531;
    *(uint8_t*)0x7fff001fed1c = t532;
    *(uint8_t*)0x7fff001fed1b = t533;
    *(uint8_t*)0x7fff001fed1a = t534;
    *(uint8_t*)0x7fff001fed19 = t535;
    *(uint64_t*)0x7fff001fed18 = v6159;

    // 0x14278ad98: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v6308;

    // 0x14278ada5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6342;

    // 0x14278ade1: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v6417;

    // 0x14278aded: lea eax, [r12 + rsi]
    *(bytes<0>*)<sym> = t536;

    // 0x14278adf9: and r9d, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x14278adfc: or eax, 3
    *(bytes<0>*)<sym> = t538;

    // 0x14278adff: lea edi, [r12 + 0x1ae]
    *(bytes<0>*)<sym> = t539;

    // 0x14278ae07: and edi, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x14278ae0e: neg eax
    *(bytes<0>*)<sym> = t541;

    // 0x14278ae10: lea ecx, [r12 + rax]
    *(bytes<0>*)<sym> = t542;

    // 0x14278ae14: add ecx, 0x1ae
    *(bytes<0>*)<sym> = t543;

    // 0x14278ae1a: and ecx, edx
    *(bytes<0>*)<sym> = t544;

    // 0x14278ae1e: cmp r9d, edi
    *(bytes<0>*)<sym> = t545;

    // 0x14278ae26: cmp ecx, edi
    *(bytes<0>*)<sym> = t546;

    // 0x14278ae2b: mov edi, eax
    *(bytes<0>*)<sym> = t547;

    // 0x14278ae2d: sub edi, edx
    *(bytes<0>*)<sym> = t548;

    // 0x14278ae40: cmp r9d, esi
    *(bytes<0>*)<sym> = t549;

    // 0x14278ae47: add ebx, r10d
    *(bytes<0>*)<sym> = t550;

    // 0x14278ae4c: and esi, 0x1ff
    *(bytes<0>*)<sym> = t551;

    // 0x14278ae52: add eax, esi
    *(bytes<0>*)<sym> = t552;

    // 0x14278ae57: cmp edi, eax
    *(bytes<0>*)<sym> = t553;

    // 0x14278ae5f: mov r14d, edx
    *(bytes<0>*)<sym> = t554;

    // 0x14278ae62: add r14d, esi
    *(bytes<0>*)<sym> = t555;

    // 0x14278ae69: and edi, edx
    *(bytes<0>*)<sym> = t556;

    // 0x14278ae6b: or edi, r8d
    *(bytes<0>*)<sym> = t557;

    // 0x14278ae6e: cmp eax, esi
    *(bytes<0>*)<sym> = t558;

    // 0x14278ae8f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6693;

    // 0x14278ae93: sbb edi, 0
    *(bytes<0>*)<sym> = t559;

    // 0x14278aea4: mov qword ptr [r8 + rdx], rax
    *(uint64_t*)0x7fff001fedd0 = v6715;

    // 0x14278aea8: neg edi
    *(bytes<0>*)<sym> = t560;

    // 0x14278af2c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6881;

    // 0x14278af6f: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = t561;

    // 0x14278af79: and edi, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x14278af7c: add edi, edx
    *(bytes<0>*)<sym> = t563;

    // 0x14278af9b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v7068;

    // 0x14278afa2: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7086;

    // 0x14278afcf: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v6405;

    // 0x14278b008: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v7227;

    // 0x14278b023: mov qword ptr [r15], r10
    *(uint64_t*)0x7fff001fee40 = v7263;

    // 0x14278b026: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t564;
    *(uint8_t*)0x7fff001fee4e = t565;
    *(uint8_t*)0x7fff001fee4d = t566;
    *(uint8_t*)0x7fff001fee4c = t567;
    *(uint8_t*)0x7fff001fee4b = t568;
    *(uint8_t*)0x7fff001fee4a = t569;
    *(uint8_t*)0x7fff001fee49 = t570;
    *(uint64_t*)0x7fff001fee48 = v6953;

    // 0x14278b02a: mov qword ptr [r15 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t571;
    *(uint8_t*)0x7fff001fee76 = t572;
    *(uint8_t*)0x7fff001fee75 = t573;
    *(uint8_t*)0x7fff001fee74 = t574;
    *(uint8_t*)0x7fff001fee73 = t575;
    *(uint8_t*)0x7fff001fee72 = t576;
    *(uint8_t*)0x7fff001fee71 = t577;
    *(uint64_t*)0x7fff001fee70 = v7191;

    // 0x14278b035: movzx edi, al
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x14278b038: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7221;

    // 0x14278b049: mov qword ptr [r15 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t580;
    *(uint8_t*)0x7fff001fee8e = t581;
    *(uint8_t*)0x7fff001fee8d = t582;
    *(uint8_t*)0x7fff001fee8c = t583;
    *(uint8_t*)0x7fff001fee8b = t584;
    *(uint8_t*)0x7fff001fee8a = t585;
    *(uint8_t*)0x7fff001fee89 = t586;
    *(uint64_t*)0x7fff001fee88 = v7342;

    // 0x14278b05f: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t587;
    *(uint8_t*)0x7fff001fee96 = t588;
    *(uint8_t*)0x7fff001fee95 = t589;
    *(uint8_t*)0x7fff001fee94 = t590;
    *(uint8_t*)0x7fff001fee93 = t591;
    *(uint8_t*)0x7fff001fee92 = t592;
    *(uint8_t*)0x7fff001fee91 = t593;
    *(uint64_t*)0x7fff001fee90 = v7377;

    // 0x14278b078: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t594;
    *(uint8_t*)0x7fff001fedf6 = t595;
    *(uint8_t*)0x7fff001fedf5 = t596;
    *(uint8_t*)0x7fff001fedf4 = t597;
    *(uint8_t*)0x7fff001fedf3 = t598;
    *(uint8_t*)0x7fff001fedf2 = t599;
    *(uint8_t*)0x7fff001fedf1 = t600;
    *(uint64_t*)0x7fff001fedf0 = v7329;

    // 0x14278b07f: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t601;
    *(uint8_t*)0x7fff001feece = t602;
    *(uint8_t*)0x7fff001feecd = t603;
    *(uint8_t*)0x7fff001feecc = t604;
    *(uint8_t*)0x7fff001feecb = t605;
    *(uint8_t*)0x7fff001feeca = t606;
    *(uint8_t*)0x7fff001feec9 = t607;
    *(uint64_t*)0x7fff001feec8 = v7423;

    // 0x14278b0ea: mov qword ptr [r15 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v7524;

    // 0x14278b164: mov qword ptr [r15 + 0xe8], rdx
    *(uint64_t*)0x7fff001fef28 = v7689;

    // 0x14278b1a0: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t608;
    *(uint8_t*)0x7fff001fef36 = t609;
    *(uint8_t*)0x7fff001fef35 = t610;
    *(uint8_t*)0x7fff001fef34 = t611;
    *(uint8_t*)0x7fff001fef33 = t612;
    *(uint8_t*)0x7fff001fef32 = t613;
    *(uint8_t*)0x7fff001fef31 = t614;
    *(uint64_t*)0x7fff001fef30 = v7746;

    // 0x14278b278: mov qword ptr [r15 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t615;
    *(uint8_t*)0x7fff001fef46 = t616;
    *(uint8_t*)0x7fff001fef45 = t617;
    *(uint8_t*)0x7fff001fef44 = t618;
    *(uint8_t*)0x7fff001fef43 = t619;
    *(uint8_t*)0x7fff001fef42 = t620;
    *(uint8_t*)0x7fff001fef41 = t621;
    *(uint64_t*)0x7fff001fef40 = v7995;

    // 0x14278b2e4: mov qword ptr [r15 + 0x108], r9
    *(uint64_t*)0x7fff001fef48 = v8096;

    // 0x14278b307: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t622;
    *(uint8_t*)0x7fff001fef66 = t623;
    *(uint8_t*)0x7fff001fef65 = t624;
    *(uint8_t*)0x7fff001fef64 = t625;
    *(uint8_t*)0x7fff001fef63 = t626;
    *(uint8_t*)0x7fff001fef62 = t627;
    *(uint8_t*)0x7fff001fef61 = t628;
    *(uint64_t*)0x7fff001fef60 = v8133;

    // 0x14278b3f3: mov qword ptr [r15 + 0x128], r13
    *(uint64_t*)0x7fff001fef68 = v8324;

    // 0x14278b433: mov qword ptr [r15 + 0x150], r8
    *(uint64_t*)0x7fff001fef90 = v8419;

    // 0x14278b452: mov qword ptr [r15 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t629;
    *(uint8_t*)0x7fff001fef9e = t630;
    *(uint8_t*)0x7fff001fef9d = t631;
    *(uint8_t*)0x7fff001fef9c = t632;
    *(uint8_t*)0x7fff001fef9b = t633;
    *(uint8_t*)0x7fff001fef9a = t634;
    *(uint8_t*)0x7fff001fef99 = t635;
    *(uint64_t*)0x7fff001fef98 = v8454;

    // 0x14278b4d8: mov qword ptr [r15 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8599;

    // 0x14278b539: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8708;

    // 0x14278b55a: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8738;

    // 0x14278b594: mov qword ptr [r15 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8793;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t636;
    *(uint8_t*)0x7fff001fee3e = t637;
    *(uint8_t*)0x7fff001fee3d = t638;
    *(uint8_t*)0x7fff001fee3c = t639;
    *(uint8_t*)0x7fff001fee3b = t640;
    *(uint8_t*)0x7fff001fee3a = t641;
    *(uint8_t*)0x7fff001fee39 = t642;
    *(uint64_t*)0x7fff001fee38 = v8978;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t643;
    *(uint8_t*)0x7fff001fee66 = t644;
    *(uint8_t*)0x7fff001fee65 = t645;
    *(uint8_t*)0x7fff001fee64 = t646;
    *(uint8_t*)0x7fff001fee63 = t647;
    *(uint8_t*)0x7fff001fee62 = t648;
    *(uint8_t*)0x7fff001fee61 = t649;
    *(uint64_t*)0x7fff001fee60 = v8984;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t650;
    *(uint8_t*)0x7fff001fee7e = t651;
    *(uint8_t*)0x7fff001fee7d = t652;
    *(uint8_t*)0x7fff001fee7c = t653;
    *(uint8_t*)0x7fff001fee7b = t654;
    *(uint8_t*)0x7fff001fee7a = t655;
    *(uint8_t*)0x7fff001fee79 = t656;
    *(uint64_t*)0x7fff001fee78 = v8988;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t657;
    *(uint8_t*)0x7fff001fee86 = t658;
    *(uint8_t*)0x7fff001fee85 = t659;
    *(uint8_t*)0x7fff001fee84 = t660;
    *(uint8_t*)0x7fff001fee83 = t661;
    *(uint8_t*)0x7fff001fee82 = t662;
    *(uint8_t*)0x7fff001fee81 = t663;
    *(uint64_t*)0x7fff001fee80 = v8990;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t664;
    *(uint8_t*)0x7fff001feebe = t665;
    *(uint8_t*)0x7fff001feebd = t666;
    *(uint8_t*)0x7fff001feebc = t667;
    *(uint8_t*)0x7fff001feebb = t668;
    *(uint8_t*)0x7fff001feeba = t669;
    *(uint8_t*)0x7fff001feeb9 = t670;
    *(uint64_t*)0x7fff001feeb8 = v8998;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t671;
    *(uint8_t*)0x7fff001fee2e = t672;
    *(uint8_t*)0x7fff001fee2d = t673;
    *(uint8_t*)0x7fff001fee2c = t674;
    *(uint8_t*)0x7fff001fee2b = t675;
    *(uint8_t*)0x7fff001fee2a = t676;
    *(uint8_t*)0x7fff001fee29 = t677;
    *(uint64_t*)0x7fff001fee28 = v9010;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9264;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t678;
    *(uint8_t*)0x7fff001fee2e = t679;
    *(uint8_t*)0x7fff001fee2d = t680;
    *(uint8_t*)0x7fff001fee2c = t681;
    *(uint8_t*)0x7fff001fee2b = t682;
    *(uint8_t*)0x7fff001fee2a = t683;
    *(uint8_t*)0x7fff001fee29 = t684;
    *(uint64_t*)0x7fff001fee28 = v9278;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9312;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t685;
    *(uint8_t*)0x7fff001fee26 = t686;
    *(uint8_t*)0x7fff001fee25 = t687;
    *(uint8_t*)0x7fff001fee24 = t688;
    *(uint8_t*)0x7fff001fee23 = t689;
    *(uint8_t*)0x7fff001fee22 = t690;
    *(uint8_t*)0x7fff001fee21 = t691;
    *(uint64_t*)0x7fff001fee20 = v9325;

    // 0x14038d3bc: push rbx
    *(uint64_t*)0x7fff001fee18 = v9028;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9387;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint64_t*)0x7fff001fef18 = v9008;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t692;
    *(uint8_t*)0x7fff001fef26 = t693;
    *(uint8_t*)0x7fff001fef25 = t694;
    *(uint8_t*)0x7fff001fef24 = t695;
    *(uint8_t*)0x7fff001fef23 = t696;
    *(uint8_t*)0x7fff001fef22 = t697;
    *(uint8_t*)0x7fff001fef21 = t698;
    *(uint64_t*)0x7fff001fef20 = v9403;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t699;
    *(uint8_t*)0x7fff001fef2e = t700;
    *(uint8_t*)0x7fff001fef2d = t701;
    *(uint8_t*)0x7fff001fef2c = t702;
    *(uint8_t*)0x7fff001fef2b = t703;
    *(uint8_t*)0x7fff001fef2a = t704;
    *(uint8_t*)0x7fff001fef29 = t705;
    *(uint64_t*)0x7fff001fef28 = v9012;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t706;
    *(uint8_t*)0x7fff001fef36 = t707;
    *(uint8_t*)0x7fff001fef35 = t708;
    *(uint8_t*)0x7fff001fef34 = t709;
    *(uint8_t*)0x7fff001fef33 = t710;
    *(uint8_t*)0x7fff001fef32 = t711;
    *(uint8_t*)0x7fff001fef31 = t712;
    *(uint64_t*)0x7fff001fef30 = v9014;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v9016;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t713;
    *(uint8_t*)0x7fff001fef56 = t714;
    *(uint8_t*)0x7fff001fef55 = t715;
    *(uint8_t*)0x7fff001fef54 = t716;
    *(uint8_t*)0x7fff001fef53 = t717;
    *(uint8_t*)0x7fff001fef52 = t718;
    *(uint8_t*)0x7fff001fef51 = t719;
    *(uint64_t*)0x7fff001fef50 = v9020;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v9022;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint64_t*)0x7fff001fef80 = v9400;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t720;
    *(uint8_t*)0x7fff001fef8e = t721;
    *(uint8_t*)0x7fff001fef8d = t722;
    *(uint8_t*)0x7fff001fef8c = t723;
    *(uint8_t*)0x7fff001fef8b = t724;
    *(uint8_t*)0x7fff001fef8a = t725;
    *(uint8_t*)0x7fff001fef89 = t726;
    *(uint64_t*)0x7fff001fef88 = v9030;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint64_t*)0x7fff001fefa0 = v9034;

    // 0x140130b3b: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9703;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9725;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t727;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v9091;
    *(uint8_t*)0x7fff001fedbe = v9092;
    *(uint8_t*)0x7fff001fedbd = v9093;
    *(uint8_t*)0x7fff001fedbc = v9094;
    *(uint8_t*)0x7fff001fedbb = v9095;
    *(uint8_t*)0x7fff001fedba = v9096;
    *(uint8_t*)0x7fff001fedb9 = v9097;
    *(uint8_t*)0x7fff001fedb7 = v9072;
    *(uint8_t*)0x7fff001fedb6 = v9073;
    *(uint8_t*)0x7fff001fedb5 = v9074;
    *(uint8_t*)0x7fff001fedb4 = v9075;
    *(uint8_t*)0x7fff001fedb3 = v9076;
    *(uint8_t*)0x7fff001fedb2 = v9077;
    *(uint8_t*)0x7fff001fedb1 = v9078;
    *(uint128_t*)0x7fff001fedb0 = v9758;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t728;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9121;
    *(uint8_t*)0x7fff001fedde = v9122;
    *(uint8_t*)0x7fff001feddd = v9123;
    *(uint8_t*)0x7fff001feddc = v9124;
    *(uint8_t*)0x7fff001feddb = v9125;
    *(uint8_t*)0x7fff001fedda = v9126;
    *(uint8_t*)0x7fff001fedd9 = v9127;
    *(uint8_t*)0x7fff001fedd7 = v9102;
    *(uint8_t*)0x7fff001fedd6 = v9103;
    *(uint8_t*)0x7fff001fedd5 = v9104;
    *(uint8_t*)0x7fff001fedd4 = v9105;
    *(uint8_t*)0x7fff001fedd3 = v9106;
    *(uint8_t*)0x7fff001fedd2 = v9107;
    *(uint8_t*)0x7fff001fedd1 = v9108;
    *(uint128_t*)0x7fff001fedd0 = v9835;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t729;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v9162;
    *(uint8_t*)0x7fff001fedfe = v9163;
    *(uint8_t*)0x7fff001fedfd = v9164;
    *(uint8_t*)0x7fff001fedfc = v9165;
    *(uint8_t*)0x7fff001fedfb = v9166;
    *(uint8_t*)0x7fff001fedfa = v9167;
    *(uint8_t*)0x7fff001fedf9 = v9168;
    *(uint8_t*)0x7fff001fedf7 = v9151;
    *(uint8_t*)0x7fff001fedf6 = v9152;
    *(uint8_t*)0x7fff001fedf5 = v9153;
    *(uint8_t*)0x7fff001fedf4 = v9154;
    *(uint8_t*)0x7fff001fedf3 = v9155;
    *(uint8_t*)0x7fff001fedf2 = v9156;
    *(uint8_t*)0x7fff001fedf1 = v9157;
    *(uint128_t*)0x7fff001fedf0 = v9912;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t730;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v9268;
    *(uint8_t*)0x7fff001fee3e = v9269;
    *(uint8_t*)0x7fff001fee3d = v9270;
    *(uint8_t*)0x7fff001fee3c = v9271;
    *(uint8_t*)0x7fff001fee3b = v9272;
    *(uint8_t*)0x7fff001fee3a = v9273;
    *(uint8_t*)0x7fff001fee39 = v9274;
    *(uint8_t*)0x7fff001fee37 = v9230;
    *(uint8_t*)0x7fff001fee36 = v9231;
    *(uint8_t*)0x7fff001fee35 = v9232;
    *(uint8_t*)0x7fff001fee34 = v9233;
    *(uint8_t*)0x7fff001fee33 = v9234;
    *(uint8_t*)0x7fff001fee32 = v9235;
    *(uint8_t*)0x7fff001fee31 = v9236;
    *(uint128_t*)0x7fff001fee30 = v10065;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t731;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v9458;
    *(uint8_t*)0x7fff001fee9e = v9459;
    *(uint8_t*)0x7fff001fee9d = v9460;
    *(uint8_t*)0x7fff001fee9c = v9461;
    *(uint8_t*)0x7fff001fee9b = v9462;
    *(uint8_t*)0x7fff001fee9a = v9463;
    *(uint8_t*)0x7fff001fee99 = v9464;
    *(uint8_t*)0x7fff001fee97 = v9447;
    *(uint8_t*)0x7fff001fee96 = v9448;
    *(uint8_t*)0x7fff001fee95 = v9449;
    *(uint8_t*)0x7fff001fee94 = v9450;
    *(uint8_t*)0x7fff001fee93 = v9451;
    *(uint8_t*)0x7fff001fee92 = v9452;
    *(uint8_t*)0x7fff001fee91 = v9453;
    *(uint128_t*)0x7fff001fee90 = v10294;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t732;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v9480;
    *(uint8_t*)0x7fff001feeae = v9481;
    *(uint8_t*)0x7fff001feead = v9482;
    *(uint8_t*)0x7fff001feeac = v9483;
    *(uint8_t*)0x7fff001feeab = v9484;
    *(uint8_t*)0x7fff001feeaa = v9485;
    *(uint8_t*)0x7fff001feea9 = v9486;
    *(uint8_t*)0x7fff001feea7 = v9469;
    *(uint8_t*)0x7fff001feea6 = v9470;
    *(uint8_t*)0x7fff001feea5 = v9471;
    *(uint8_t*)0x7fff001feea4 = v9472;
    *(uint8_t*)0x7fff001feea3 = v9473;
    *(uint8_t*)0x7fff001feea2 = v9474;
    *(uint8_t*)0x7fff001feea1 = v9475;
    *(uint128_t*)0x7fff001feea0 = v10333;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t733;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v9521;
    *(uint8_t*)0x7fff001feece = v9522;
    *(uint8_t*)0x7fff001feecd = v9523;
    *(uint8_t*)0x7fff001feecc = v9524;
    *(uint8_t*)0x7fff001feecb = v9525;
    *(uint8_t*)0x7fff001feeca = v9526;
    *(uint8_t*)0x7fff001feec9 = v9527;
    *(uint8_t*)0x7fff001feec7 = v9502;
    *(uint8_t*)0x7fff001feec6 = v9503;
    *(uint8_t*)0x7fff001feec5 = v9504;
    *(uint8_t*)0x7fff001feec4 = v9505;
    *(uint8_t*)0x7fff001feec3 = v9506;
    *(uint8_t*)0x7fff001feec2 = v9507;
    *(uint8_t*)0x7fff001feec1 = v9508;
    *(uint128_t*)0x7fff001feec0 = v10410;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t734;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v9611;
    *(uint8_t*)0x7fff001fef0e = v9612;
    *(uint8_t*)0x7fff001fef0d = v9613;
    *(uint8_t*)0x7fff001fef0c = v9614;
    *(uint8_t*)0x7fff001fef0b = v9615;
    *(uint8_t*)0x7fff001fef0a = v9616;
    *(uint8_t*)0x7fff001fef09 = v9617;
    *(uint8_t*)0x7fff001fef07 = v9592;
    *(uint8_t*)0x7fff001fef06 = v9593;
    *(uint8_t*)0x7fff001fef05 = v9594;
    *(uint8_t*)0x7fff001fef04 = v9595;
    *(uint8_t*)0x7fff001fef03 = v9596;
    *(uint8_t*)0x7fff001fef02 = v9597;
    *(uint8_t*)0x7fff001fef01 = v9598;
    *(uint128_t*)0x7fff001fef00 = v10563;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14013097b: push rbp
    *(uint8_t*)0x7fff001feda7 = t713;
    *(uint8_t*)0x7fff001feda6 = t714;
    *(uint8_t*)0x7fff001feda5 = t715;
    *(uint8_t*)0x7fff001feda4 = t716;
    *(uint8_t*)0x7fff001feda3 = t717;
    *(uint8_t*)0x7fff001feda2 = t718;
    *(uint8_t*)0x7fff001feda1 = t719;
    *(uint64_t*)0x7fff001feda0 = v9020;

    // 0x14013098c: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fed9f = t735;
    *(uint8_t*)0x7fff001fed9e = t736;
    *(uint8_t*)0x7fff001fed9d = t737;
    *(uint8_t*)0x7fff001fed9c = t738;
    *(uint8_t*)0x7fff001fed9b = t739;
    *(uint8_t*)0x7fff001fed9a = t740;
    *(uint8_t*)0x7fff001fed99 = t741;
    *(uint64_t*)0x7fff001fed98 = v10759;

    // 0x1401309bd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fed77 = t742;
    *(uint8_t*)0x7fff001fed76 = t743;
    *(uint8_t*)0x7fff001fed75 = t744;
    *(uint8_t*)0x7fff001fed74 = t745;
    *(uint8_t*)0x7fff001fed73 = t746;
    *(uint8_t*)0x7fff001fed72 = t747;
    *(uint8_t*)0x7fff001fed71 = t748;
    *(uint64_t*)0x7fff001fed70 = v10782;

    // 0x1401309d1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fed78 = v10797;

    // 0x1401309e5: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fed60 = v10812;

    // 0x1401309f1: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fed68 = v10825;

    // 0x1401309fd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fed90 = v10838;

    // 0x140130a01: mov qword ptr [r9 - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t749;
    *(uint8_t*)0x7fff001feff6 = t750;
    *(uint8_t*)0x7fff001feff5 = t751;
    *(uint8_t*)0x7fff001feff4 = t752;
    *(uint8_t*)0x7fff001feff3 = t753;
    *(uint8_t*)0x7fff001feff2 = t754;
    *(uint8_t*)0x7fff001feff1 = t755;
    *(uint64_t*)0x7fff001feff0 = v10795;

    // 0x140130a05: mov qword ptr [r9 - 0x10], rax
    *(uint8_t*)0x7fff001fefef = t756;
    *(uint8_t*)0x7fff001fefee = t757;
    *(uint8_t*)0x7fff001fefed = t758;
    *(uint8_t*)0x7fff001fefec = t759;
    *(uint8_t*)0x7fff001fefeb = t760;
    *(uint8_t*)0x7fff001fefea = t761;
    *(uint8_t*)0x7fff001fefe9 = t762;
    *(uint64_t*)0x7fff001fefe8 = v10772;

    // 0x140130a09: mov qword ptr [r9 - 0x18], rbx
    *(uint8_t*)0x7fff001fefe7 = t763;
    *(uint8_t*)0x7fff001fefe6 = t764;
    *(uint8_t*)0x7fff001fefe5 = t765;
    *(uint8_t*)0x7fff001fefe4 = t766;
    *(uint8_t*)0x7fff001fefe3 = t767;
    *(uint8_t*)0x7fff001fefe2 = t768;
    *(uint8_t*)0x7fff001fefe1 = t769;
    *(uint64_t*)0x7fff001fefe0 = v10774;

    // 0x140130a0d: mov qword ptr [r9 - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t770;
    *(uint8_t*)0x7fff001fefde = t771;
    *(uint8_t*)0x7fff001fefdd = t772;
    *(uint8_t*)0x7fff001fefdc = t773;
    *(uint8_t*)0x7fff001fefdb = t774;
    *(uint8_t*)0x7fff001fefda = t775;
    *(uint8_t*)0x7fff001fefd9 = t776;
    *(uint64_t*)0x7fff001fefd8 = v10810;

    // 0x140130a11: mov qword ptr [r9 - 0x28], rsi
    *(uint64_t*)0x7fff001fefd0 = v10797;

    // 0x140130a21: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fed88 = v10917;

    // 0x140130a25: mov qword ptr [rdi + 0x373f55], rax
    *(uint64_t*)0x140377d18 = v10917;

    // 0x140130a61: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fed80 = v10973;

    // 0x140130a6f: cmp rcx, r8
    *(bytes<0>*)<sym> = v10994;

    // 0x140130a80: movups xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x140130a87: mov qword ptr [rsi], r11
    *(uint64_t*)0x7fff001fed50 = v10971;

    // 0x140130a8e: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t777;
    *(uint8_t*)0x7fff001fedb6 = t778;
    *(uint8_t*)0x7fff001fedb5 = t779;
    *(uint8_t*)0x7fff001fedb4 = t780;
    *(uint8_t*)0x7fff001fedb3 = t781;
    *(uint8_t*)0x7fff001fedb2 = t782;
    *(uint8_t*)0x7fff001fedb1 = t783;
    *(uint64_t*)0x7fff001fedb0 = v11044;

    // 0x140130a9f: mov qword ptr [r12 + 0x28], rax
    *(uint8_t*)0x7fff001feddf = t784;
    *(uint8_t*)0x7fff001fedde = t785;
    *(uint8_t*)0x7fff001feddd = t786;
    *(uint8_t*)0x7fff001feddc = t787;
    *(uint8_t*)0x7fff001feddb = t788;
    *(uint8_t*)0x7fff001fedda = t789;
    *(uint8_t*)0x7fff001fedd9 = t790;
    *(uint64_t*)0x7fff001fedd8 = v11057;

    // 0x140130aa4: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001fee37 = t791;
    *(uint8_t*)0x7fff001fee36 = t792;
    *(uint8_t*)0x7fff001fee35 = t793;
    *(uint8_t*)0x7fff001fee34 = t794;
    *(uint8_t*)0x7fff001fee33 = t795;
    *(uint8_t*)0x7fff001fee32 = t796;
    *(uint8_t*)0x7fff001fee31 = t797;
    *(uint64_t*)0x7fff001fee30 = v11061;

    // 0x140130ab5: mov qword ptr [r12 + 0xa0], r9
    *(uint64_t*)0x7fff001fee50 = v10954;

    // 0x140130abd: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fee9f = t798;
    *(uint8_t*)0x7fff001fee9e = t799;
    *(uint8_t*)0x7fff001fee9d = t800;
    *(uint8_t*)0x7fff001fee9c = t801;
    *(uint8_t*)0x7fff001fee9b = t802;
    *(uint8_t*)0x7fff001fee9a = t803;
    *(uint8_t*)0x7fff001fee99 = t804;
    *(uint64_t*)0x7fff001fee98 = v11087;

    // 0x140130aca: mov qword ptr [r12 + 0x148], r8
    *(uint64_t*)0x7fff001feef8 = v11111;

    // 0x140130adb: mov qword ptr [r12 + 0x150], r10
    *(uint64_t*)0x7fff001fef00 = v11126;

    // 0x140130af8: mov qword ptr [r12 + 0x160], rcx
    *(uint64_t*)0x7fff001fef10 = v11147;

    // 0x140130b00: mov qword ptr [r12 + 0x158], rax
    *(uint64_t*)0x7fff001fef08 = v11141;

    // 0x140130b0c: mov qword ptr [r12 + 0x168], r13
    *(uint64_t*)0x7fff001fef18 = v11171;

    // 0x1401328fe: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fedff = t805;
    *(uint8_t*)0x7fff001fedfe = t806;
    *(uint8_t*)0x7fff001fedfd = t807;
    *(uint8_t*)0x7fff001fedfc = t808;
    *(uint8_t*)0x7fff001fedfb = t809;
    *(uint8_t*)0x7fff001fedfa = t810;
    *(uint8_t*)0x7fff001fedf9 = t811;
    *(uint64_t*)0x7fff001fedf8 = v11222;

    // 0x140132903: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001fee37 = t812;
    *(uint8_t*)0x7fff001fee36 = t813;
    *(uint8_t*)0x7fff001fee35 = t814;
    *(uint8_t*)0x7fff001fee34 = t815;
    *(uint8_t*)0x7fff001fee33 = t816;
    *(uint8_t*)0x7fff001fee32 = t817;
    *(uint8_t*)0x7fff001fee31 = t818;
    *(uint64_t*)0x7fff001fee30 = v11220;

    // 0x14013290b: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee98 = v11203;

    // 0x140132913: mov qword ptr [r12 + 0x148], rsi
    *(uint64_t*)0x7fff001feef8 = v11216;

    // 0x14013291b: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef07 = t819;
    *(uint8_t*)0x7fff001fef06 = t820;
    *(uint8_t*)0x7fff001fef05 = t821;
    *(uint8_t*)0x7fff001fef04 = t822;
    *(uint8_t*)0x7fff001fef03 = t823;
    *(uint8_t*)0x7fff001fef02 = t824;
    *(uint8_t*)0x7fff001fef01 = t825;
    *(uint64_t*)0x7fff001fef00 = v11218;

    // 0x140132923: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fef47 = t826;
    *(uint8_t*)0x7fff001fef46 = t827;
    *(uint8_t*)0x7fff001fef45 = t828;
    *(uint8_t*)0x7fff001fef44 = t829;
    *(uint8_t*)0x7fff001fef43 = t830;
    *(uint8_t*)0x7fff001fef42 = t831;
    *(uint8_t*)0x7fff001fef41 = t832;
    *(uint64_t*)0x7fff001fef40 = v11224;

    // 0x14013293e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fef50 = v11303;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v11325;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t833;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v11293;
    *(uint8_t*)0x7fff001fefd6 = v11294;
    *(uint8_t*)0x7fff001fefd5 = v11295;
    *(uint8_t*)0x7fff001fefd4 = v11296;
    *(uint8_t*)0x7fff001fefd3 = v11297;
    *(uint8_t*)0x7fff001fefd2 = v11298;
    *(uint8_t*)0x7fff001fefd1 = v11299;
    *(uint8_t*)0x7fff001fefcf = v11282;
    *(uint8_t*)0x7fff001fefce = v11283;
    *(uint8_t*)0x7fff001fefcd = v11284;
    *(uint8_t*)0x7fff001fefcc = v11285;
    *(uint8_t*)0x7fff001fefcb = v11286;
    *(uint8_t*)0x7fff001fefca = v11287;
    *(uint8_t*)0x7fff001fefc9 = v11288;
    *(uint128_t*)0x7fff001fefc8 = v11351;
    *(uint128_t*)0x7fff001fef98 = 0x153d9d308894bc8a0000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t834;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v11161;
    *(uint8_t*)0x7fff001fef96 = v11162;
    *(uint8_t*)0x7fff001fef95 = v11163;
    *(uint8_t*)0x7fff001fef94 = v11164;
    *(uint8_t*)0x7fff001fef93 = v11165;
    *(uint8_t*)0x7fff001fef92 = v11166;
    *(uint8_t*)0x7fff001fef91 = v11167;
    *(uint8_t*)0x7fff001fef8f = v11271;
    *(uint8_t*)0x7fff001fef8e = v11272;
    *(uint8_t*)0x7fff001fef8d = v11273;
    *(uint8_t*)0x7fff001fef8c = v11274;
    *(uint8_t*)0x7fff001fef8b = v11275;
    *(uint8_t*)0x7fff001fef8a = v11276;
    *(uint8_t*)0x7fff001fef89 = v11277;
    *(uint128_t*)0x7fff001fef88 = v11472;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = v9521;
    *(uint8_t*)0x7fff001fef56 = v9522;
    *(uint8_t*)0x7fff001fef55 = v9523;
    *(uint8_t*)0x7fff001fef54 = v9524;
    *(uint8_t*)0x7fff001fef53 = v9525;
    *(uint8_t*)0x7fff001fef52 = v9526;
    *(uint8_t*)0x7fff001fef51 = v9527;
    *(uint8_t*)0x7fff001fef4f = v9502;
    *(uint8_t*)0x7fff001fef4e = v9503;
    *(uint8_t*)0x7fff001fef4d = v9504;
    *(uint8_t*)0x7fff001fef4c = v9505;
    *(uint8_t*)0x7fff001fef4b = v9506;
    *(uint8_t*)0x7fff001fef4a = v9507;
    *(uint8_t*)0x7fff001fef49 = v9508;
    *(uint128_t*)0x7fff001fef48 = v10410;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = v9480;
    *(uint8_t*)0x7fff001fef36 = v9481;
    *(uint8_t*)0x7fff001fef35 = v9482;
    *(uint8_t*)0x7fff001fef34 = v9483;
    *(uint8_t*)0x7fff001fef33 = v9484;
    *(uint8_t*)0x7fff001fef32 = v9485;
    *(uint8_t*)0x7fff001fef31 = v9486;
    *(uint8_t*)0x7fff001fef2f = v9469;
    *(uint8_t*)0x7fff001fef2e = v9470;
    *(uint8_t*)0x7fff001fef2d = v9471;
    *(uint8_t*)0x7fff001fef2c = v9472;
    *(uint8_t*)0x7fff001fef2b = v9473;
    *(uint8_t*)0x7fff001fef2a = v9474;
    *(uint8_t*)0x7fff001fef29 = v9475;
    *(uint128_t*)0x7fff001fef28 = v10333;
    *(uint128_t*)0x7fff001feee8 = 0x140003dc30000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t835;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v10069;
    *(uint8_t*)0x7fff001feec6 = v10070;
    *(uint8_t*)0x7fff001feec5 = v10071;
    *(uint8_t*)0x7fff001feec4 = v10072;
    *(uint8_t*)0x7fff001feec3 = v10073;
    *(uint8_t*)0x7fff001feec2 = v10074;
    *(uint8_t*)0x7fff001feec1 = v10075;
    *(uint8_t*)0x7fff001feebf = v11238;
    *(uint8_t*)0x7fff001feebe = v11239;
    *(uint8_t*)0x7fff001feebd = v11240;
    *(uint8_t*)0x7fff001feebc = v11241;
    *(uint8_t*)0x7fff001feebb = v11242;
    *(uint8_t*)0x7fff001feeba = v11243;
    *(uint8_t*)0x7fff001feeb9 = v11244;
    *(uint128_t*)0x7fff001feeb8 = v11863;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t836;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v11227;
    *(uint8_t*)0x7fff001fee86 = v11228;
    *(uint8_t*)0x7fff001fee85 = v11229;
    *(uint8_t*)0x7fff001fee84 = v11230;
    *(uint8_t*)0x7fff001fee83 = v11231;
    *(uint8_t*)0x7fff001fee82 = v11232;
    *(uint8_t*)0x7fff001fee81 = v11233;
    *(uint8_t*)0x7fff001fee7f = v9924;
    *(uint8_t*)0x7fff001fee7e = v9925;
    *(uint8_t*)0x7fff001fee7d = v9926;
    *(uint8_t*)0x7fff001fee7c = v9927;
    *(uint8_t*)0x7fff001fee7b = v9928;
    *(uint8_t*)0x7fff001fee7a = v9929;
    *(uint8_t*)0x7fff001fee79 = v9930;
    *(uint128_t*)0x7fff001fee78 = v11984;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t837;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee67 = v11064;
    *(uint8_t*)0x7fff001fee66 = v11065;
    *(uint8_t*)0x7fff001fee65 = v11066;
    *(uint8_t*)0x7fff001fee64 = v11067;
    *(uint8_t*)0x7fff001fee63 = v11068;
    *(uint8_t*)0x7fff001fee62 = v11069;
    *(uint8_t*)0x7fff001fee61 = v11070;
    *(uint8_t*)0x7fff001fee5f = v9847;
    *(uint8_t*)0x7fff001fee5e = v9848;
    *(uint8_t*)0x7fff001fee5d = v9849;
    *(uint8_t*)0x7fff001fee5c = v9850;
    *(uint8_t*)0x7fff001fee5b = v9851;
    *(uint8_t*)0x7fff001fee5a = v9852;
    *(uint8_t*)0x7fff001fee59 = v9853;
    *(uint128_t*)0x7fff001fee58 = v12045;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t838;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee47 = v9762;
    *(uint8_t*)0x7fff001fee46 = v9763;
    *(uint8_t*)0x7fff001fee45 = v9764;
    *(uint8_t*)0x7fff001fee44 = v9765;
    *(uint8_t*)0x7fff001fee43 = v9766;
    *(uint8_t*)0x7fff001fee42 = v9767;
    *(uint8_t*)0x7fff001fee41 = v9768;
    *(uint8_t*)0x7fff001fee3f = v11047;
    *(uint8_t*)0x7fff001fee3e = v11048;
    *(uint8_t*)0x7fff001fee3d = v11049;
    *(uint8_t*)0x7fff001fee3c = v11050;
    *(uint8_t*)0x7fff001fee3b = v11051;
    *(uint8_t*)0x7fff001fee3a = v11052;
    *(uint8_t*)0x7fff001fee39 = v11053;
    *(uint128_t*)0x7fff001fee38 = v12106;

    // 0x14198f049: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t839;
    *(uint8_t*)0x7fff001fef36 = t840;
    *(uint8_t*)0x7fff001fef35 = t841;
    *(uint8_t*)0x7fff001fef34 = t842;
    *(uint8_t*)0x7fff001fef33 = t843;
    *(uint8_t*)0x7fff001fef32 = t844;
    *(uint8_t*)0x7fff001fef31 = t845;
    *(uint64_t*)0x7fff001fef30 = v12157;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t846;
    *(uint8_t*)0x7fff001fee4e = t847;
    *(uint8_t*)0x7fff001fee4d = t848;
    *(uint8_t*)0x7fff001fee4c = t849;
    *(uint8_t*)0x7fff001fee4b = t850;
    *(uint8_t*)0x7fff001fee4a = t851;
    *(uint8_t*)0x7fff001fee49 = t852;
    *(uint64_t*)0x7fff001fee48 = v12195;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t853;
    *(uint8_t*)0x7fff001fee76 = t854;
    *(uint8_t*)0x7fff001fee75 = t855;
    *(uint8_t*)0x7fff001fee74 = t856;
    *(uint8_t*)0x7fff001fee73 = t857;
    *(uint8_t*)0x7fff001fee72 = t858;
    *(uint8_t*)0x7fff001fee71 = t859;
    *(uint64_t*)0x7fff001fee70 = v12201;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = t860;
    *(uint8_t*)0x7fff001fee8e = t861;
    *(uint8_t*)0x7fff001fee8d = t862;
    *(uint8_t*)0x7fff001fee8c = t863;
    *(uint8_t*)0x7fff001fee8b = t864;
    *(uint8_t*)0x7fff001fee8a = t865;
    *(uint8_t*)0x7fff001fee89 = t866;
    *(uint64_t*)0x7fff001fee88 = v12205;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t867;
    *(uint8_t*)0x7fff001fee96 = t868;
    *(uint8_t*)0x7fff001fee95 = t869;
    *(uint8_t*)0x7fff001fee94 = t870;
    *(uint8_t*)0x7fff001fee93 = t871;
    *(uint8_t*)0x7fff001fee92 = t872;
    *(uint8_t*)0x7fff001fee91 = t873;
    *(uint64_t*)0x7fff001fee90 = v12207;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t874;
    *(uint8_t*)0x7fff001feece = t875;
    *(uint8_t*)0x7fff001feecd = t876;
    *(uint8_t*)0x7fff001feecc = t877;
    *(uint8_t*)0x7fff001feecb = t878;
    *(uint8_t*)0x7fff001feeca = t879;
    *(uint8_t*)0x7fff001feec9 = t880;
    *(uint64_t*)0x7fff001feec8 = v12215;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v12227;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v12470;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v12484;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v12518;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v12531;

    // 0x14038d172: push rbx
    *(uint64_t*)0x7fff001fee20 = v12245;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v12593;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint64_t*)0x7fff001fef28 = v12225;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v12609;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t881;
    *(uint8_t*)0x7fff001fef3e = t882;
    *(uint8_t*)0x7fff001fef3d = t883;
    *(uint8_t*)0x7fff001fef3c = t884;
    *(uint8_t*)0x7fff001fef3b = t885;
    *(uint8_t*)0x7fff001fef3a = t886;
    *(uint8_t*)0x7fff001fef39 = t887;
    *(uint64_t*)0x7fff001fef38 = v12229;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t888;
    *(uint8_t*)0x7fff001fef46 = t889;
    *(uint8_t*)0x7fff001fef45 = t890;
    *(uint8_t*)0x7fff001fef44 = t891;
    *(uint8_t*)0x7fff001fef43 = t892;
    *(uint8_t*)0x7fff001fef42 = t893;
    *(uint8_t*)0x7fff001fef41 = t894;
    *(uint64_t*)0x7fff001fef40 = v12231;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v12233;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t895;
    *(uint8_t*)0x7fff001fef66 = t896;
    *(uint8_t*)0x7fff001fef65 = t897;
    *(uint8_t*)0x7fff001fef64 = t898;
    *(uint8_t*)0x7fff001fef63 = t899;
    *(uint8_t*)0x7fff001fef62 = t900;
    *(uint8_t*)0x7fff001fef61 = t901;
    *(uint64_t*)0x7fff001fef60 = v12237;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v12239;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint64_t*)0x7fff001fef90 = v12606;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t902;
    *(uint8_t*)0x7fff001fef9e = t903;
    *(uint8_t*)0x7fff001fef9d = t904;
    *(uint8_t*)0x7fff001fef9c = t905;
    *(uint8_t*)0x7fff001fef9b = t906;
    *(uint8_t*)0x7fff001fef9a = t907;
    *(uint8_t*)0x7fff001fef99 = t908;
    *(uint64_t*)0x7fff001fef98 = v12247;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v12251;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f99ad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v12880;

    // 0x141899269: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v12913;

    // 0x14189927a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12934;

    // 0x142952015: push rbp
    *(uint8_t*)0x7fff001fee37 = t895;
    *(uint8_t*)0x7fff001fee36 = t896;
    *(uint8_t*)0x7fff001fee35 = t897;
    *(uint8_t*)0x7fff001fee34 = t898;
    *(uint8_t*)0x7fff001fee33 = t899;
    *(uint8_t*)0x7fff001fee32 = t900;
    *(uint8_t*)0x7fff001fee31 = t901;
    *(uint64_t*)0x7fff001fee30 = v12237;

    // 0x142952024: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xf;
    *(uint8_t*)0x7fff001fed16 = 0xcb;
    *(uint8_t*)0x7fff001fed15 = 0x25;
    *(uint8_t*)0x7fff001fed14 = 0x9e;
    *(uint8_t*)0x7fff001fed13 = 0xae;
    *(uint8_t*)0x7fff001fed12 = 0xe4;
    *(uint8_t*)0x7fff001fed11 = 0x83;
    *(uint64_t*)0x7fff001fed10 = v12995;

    // 0x142952030: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t909;
    *(uint8_t*)0x7fff001feda6 = t910;
    *(uint8_t*)0x7fff001feda5 = t911;
    *(uint8_t*)0x7fff001feda4 = t912;
    *(uint8_t*)0x7fff001feda3 = t913;
    *(uint8_t*)0x7fff001feda2 = t914;
    *(uint8_t*)0x7fff001feda1 = t915;
    *(uint64_t*)0x7fff001feda0 = v13008;

    // 0x14295203c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t916;
    *(uint8_t*)0x7fff001fedbe = t917;
    *(uint8_t*)0x7fff001fedbd = t918;
    *(uint8_t*)0x7fff001fedbc = t919;
    *(uint8_t*)0x7fff001fedbb = t920;
    *(uint8_t*)0x7fff001fedba = t921;
    *(uint8_t*)0x7fff001fedb9 = t922;
    *(uint64_t*)0x7fff001fedb8 = v13021;

    // 0x142952045: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t923;
    *(uint8_t*)0x7fff001fed6e = t924;
    *(uint8_t*)0x7fff001fed6d = t925;
    *(uint8_t*)0x7fff001fed6c = t926;
    *(uint8_t*)0x7fff001fed6b = t927;
    *(uint8_t*)0x7fff001fed6a = t928;
    *(uint8_t*)0x7fff001fed69 = t929;
    *(uint64_t*)0x7fff001fed68 = v13034;

    // 0x142952076: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t930;

    // 0x14295207a: adc eax, 0
    *(bytes<0>*)<sym> = t931;

    // 0x142952090: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe3dc77e90ee6183b;

    // 0x142952096: mov dword ptr [rbp - 0x5c], edx
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x1429520a5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe3dc77e90ee6183c;

    // 0x1429520c7: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xf0;
    *(uint64_t*)0x7fff001fecb0 = v13165;

    // 0x1429520d6: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v13178;

    // 0x1429520e5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13191;

    // 0x1429520f4: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13204;

    // 0x142952103: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v13217;

    // 0x142952112: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v13230;

    // 0x142952121: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t932;
    *(uint8_t*)0x7fff001fec9e = t933;
    *(uint8_t*)0x7fff001fec9d = t934;
    *(uint8_t*)0x7fff001fec9c = t935;
    *(uint8_t*)0x7fff001fec9b = t936;
    *(uint8_t*)0x7fff001fec9a = t937;
    *(uint8_t*)0x7fff001fec99 = t938;
    *(uint64_t*)0x7fff001fec98 = v13243;

    // 0x142952130: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x15;
    *(uint8_t*)0x7fff001fed2e = 0x3d;
    *(uint8_t*)0x7fff001fed2d = 0x9d;
    *(uint8_t*)0x7fff001fed2c = 0x30;
    *(uint8_t*)0x7fff001fed2b = 0x88;
    *(uint8_t*)0x7fff001fed2a = 0x94;
    *(uint8_t*)0x7fff001fed29 = 0xbc;
    *(uint64_t*)0x7fff001fed28 = v13256;

    // 0x14295213b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t939;
    *(uint8_t*)0x7fff001fed66 = t940;
    *(uint8_t*)0x7fff001fed65 = t941;
    *(uint8_t*)0x7fff001fed64 = t942;
    *(uint8_t*)0x7fff001fed63 = t943;
    *(uint8_t*)0x7fff001fed62 = t944;
    *(uint8_t*)0x7fff001fed61 = t945;
    *(uint64_t*)0x7fff001fed60 = v13047;

    // 0x142952155: cmp rdx, rcx
    *(bytes<0>*)<sym> = t946;

    // 0x142952158: adc eax, 0
    *(bytes<0>*)<sym> = t947;

    // 0x1429521f9: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v13380;

    // 0x142952260: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952267: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13637;

    // 0x142952278: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13654;

    // 0x14295228d: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v13269;

    // 0x14295229d: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v13145;

    // 0x1429522ac: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v13730;

    // 0x1429522f0: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x69;
    *(uint8_t*)0x7fff001fed7e = 0x99;
    *(uint8_t*)0x7fff001fed7d = 0xa6;
    *(uint8_t*)0x7fff001fed7c = 0x8;
    *(uint8_t*)0x7fff001fed7b = 0x82;
    *(uint8_t*)0x7fff001fed7a = 0x16;
    *(uint8_t*)0x7fff001fed79 = 0xb3;
    *(uint64_t*)0x7fff001fed78 = v13745;

    // 0x142952315: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xf0;
    *(uint64_t*)0x7fff001ff008 = v13826;

    // 0x142952346: cmp r10d, 8
    *(bytes<0>*)<sym> = 0x894bc8a;

    // 0x142952362: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x3d9d308;

    // 0x14295239b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xafcd057115dac544;

    // 0x1429523a2: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v14005;

    // 0x1429523b5: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v14029;

    // 0x1429523bc: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v13981;

    // 0x1429523cd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14059;

    // 0x1429523d8: cmp eax, esi
    *(bytes<0>*)<sym> = 0xc;

    // 0x1429523e9: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429524ab: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0xf7;
    *(uint8_t*)0x7fff001fecce = 0xf5;
    *(uint8_t*)0x7fff001feccd = 0x77;
    *(uint8_t*)0x7fff001feccc = 0x40;
    *(uint8_t*)0x7fff001feccb = 0xab;
    *(uint8_t*)0x7fff001fecca = 0xb7;
    *(uint8_t*)0x7fff001fecc9 = 0xbc;
    *(uint64_t*)0x7fff001fecc8 = v14352;

    // 0x1429524fd: mov dword ptr [rbp - 0xe4], edx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x142952516: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v14485;

    // 0x142952521: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14165;

    // 0x142952531: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xf0007fff;

    // 0x14295253f: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v14544;

    // 0x14295254b: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x142952562: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v14608;

    // 0x142952573: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v14640;

    // 0x142952584: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v14678;

    // 0x142952599: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v14708;

    // 0x1429525b1: cmp dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429525bb: cmp bl, dil
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1429525dd: cmp sil, 0xfd
    *(bytes<0>*)<sym> = 0x3;

    // 0x1429525e7: cmp r8b, dil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1429525f1: cmp dil, 3
    *(bytes<0>*)<sym> = 0x2;

    // 0x142952613: mov dword ptr [rbp - 0xe0], r10d
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x142952628: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v14951;

    // 0x142952645: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v14943;

    // 0x14295265d: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v14947;

    // 0x142952669: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952672: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429526a5: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429526b0: test r8d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429526c1: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429526cd: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295273c: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x142952744: mov dword ptr [rbp - 0xdc], edx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x142952774: cmp r10w, cx
    *(bytes<0>*)<sym> = 0x327;

    // 0x142952795: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x6;
    *(uint64_t*)0x7fff001fed00 = v15531;

    // 0x1429527b6: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v15567;

    // 0x1429527be: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v15586;

    // 0x1429527cb: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v12876;

    // 0x1429527eb: mov dword ptr [rbp - 0x38], r14d
    *(uint32_t*)0x7fff001fedf8 = 0x75;

    // 0x1429527f2: cmp r13w, r11w
    *(bytes<0>*)<sym> = 0xf9c5;

    // 0x1429527fa: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0xf;
    *(uint64_t*)0x7fff001fecf8 = v15669;

    // 0x142952841: cmp dword ptr [rbp - 0x18], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295284d: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295286f: cmp cx, word ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = 0xfa00;

    // 0x1429528c2: cmp bx, r11w
    *(bytes<0>*)<sym> = 0x64e;

    // 0x1429528cc: cmp bx, r14w
    *(bytes<0>*)<sym> = 0xc14;

    // 0x1429528d3: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v15998;

    // 0x14295292c: mov dword ptr [rbp - 0x28], r14d
    *(uint32_t*)0x7fff001fee08 = 0x6;

    // 0x142952949: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x8;

    // 0x142952960: cmp word ptr [rbp - 4], r9w
    *(bytes<0>*)<sym> = 0xf87d;

    // 0x14295296c: cmp di, r9w
    *(bytes<0>*)<sym> = 0xf9fa;

    // 0x142952987: cmp dx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952992: cmp di, bx
    *(bytes<0>*)<sym> = 0xfb80;

    // 0x1429529c5: cmp cx, word ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xf700;

    // 0x142952a18: mov dword ptr [rbp - 0x10], r10d
    *(uint32_t*)0x7fff001fee20 = 0xe1a;

    // 0x142952a3d: cmp word ptr [rbp - 0x38], r14w
    *(bytes<0>*)<sym> = 0xfffa;

    // 0x142952a5c: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x142952a6a: cmp r15w, di
    *(bytes<0>*)<sym> = 0xf197;

    // 0x142952a75: test esi, 0xfff
    *(bytes<0>*)<sym> = 0xe69;

    // 0x142952a8e: cmp word ptr [rbp - 4], dx
    *(bytes<0>*)<sym> = 0xf800;

    // 0x142952a9c: cmp dx, cx
    *(bytes<0>*)<sym> = 0xfff7;

    // 0x142952ab6: cmp word ptr [rbp - 0x10], di
    *(bytes<0>*)<sym> = 0xff3e;

    // 0x142952ac3: test eax, 0xfff
    *(bytes<0>*)<sym> = 0xf3e;

    // 0x142952b7e: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0x457;

    // 0x142952bc9: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0xfef60000;

    // 0x142952bd5: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xfa3b8000;

    // 0x142952be4: cmp bx, r11w
    *(bytes<0>*)<sym> = 0xfcb1;

    // 0x142952c1b: cmp bx, si
    *(bytes<0>*)<sym> = 0xfd00;

    // 0x142952c34: cmp ax, r8w
    *(bytes<0>*)<sym> = 0xff84;

    // 0x142952c3e: test ecx, 0xfff
    *(bytes<0>*)<sym> = 0xc7c;

    // 0x142952c6a: lea eax, [rcx + r11]
    *(bytes<0>*)<sym> = t948;

    // 0x142952c73: and eax, edx
    *(bytes<0>*)<sym> = t949;

    // 0x142952c81: cmp dword ptr [rbp - 0x50], eax
    *(bytes<0>*)<sym> = t950;

    // 0x142952c87: add esi, ecx
    *(bytes<0>*)<sym> = t951;

    // 0x142952c9a: and ebx, edx
    *(bytes<0>*)<sym> = t952;

    // 0x142952ca0: cmp r8d, ebx
    *(bytes<0>*)<sym> = t953;

    // 0x142952ca6: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t952;

    // 0x142952cb8: movzx ecx, cl
    *(bytes<0>*)<sym> = t954;
    *(bytes<0>*)<sym> = t955;

    // 0x142952d02: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t956;
    *(uint8_t*)0x7fff001fedfe = t957;
    *(uint8_t*)0x7fff001fedfd = t958;
    *(uint8_t*)0x7fff001fedfc = t959;
    *(uint8_t*)0x7fff001fedfb = t960;
    *(uint8_t*)0x7fff001fedfa = t961;
    *(uint8_t*)0x7fff001fedf9 = t962;
    *(uint64_t*)0x7fff001fedf8 = v17705;

    // 0x142952d1f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v17740;

    // 0x142952d2a: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v17758;

    // 0x142952d3a: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952d42: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x3;

    // 0x142952d65: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t963;
    *(uint8_t*)0x7fff001fee1e = t964;
    *(uint8_t*)0x7fff001fee1d = t965;
    *(uint8_t*)0x7fff001fee1c = t966;
    *(uint8_t*)0x7fff001fee1b = t967;
    *(uint8_t*)0x7fff001fee1a = t968;
    *(uint8_t*)0x7fff001fee19 = t969;
    *(uint64_t*)0x7fff001fee18 = v17864;

    // 0x142952d97: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v17902;

    // 0x142952da5: cmp sil, bl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x142952db0: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952de5: cmp r10b, r13b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x142952dee: test dil, 7
    *(bytes<0>*)<sym> = 0x3;

    // 0x142952dfc: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952e08: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952e2d: mov dword ptr [rbp - 4], r9d
    *(uint32_t*)0x7fff001fee2c = 0xf58f8db;

    // 0x142952e77: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952e83: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952e97: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952e9c: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142952ed0: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v18481;

    // 0x142952ee6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xea;
    *(uint8_t*)0x7fff001fed96 = 0xc2;
    *(uint8_t*)0x7fff001fed95 = 0xe2;
    *(uint8_t*)0x7fff001fed94 = 0xce;
    *(uint8_t*)0x7fff001fed93 = 0x77;
    *(uint8_t*)0x7fff001fed92 = 0x8b;
    *(uint8_t*)0x7fff001fed91 = 0x30;
    *(uint64_t*)0x7fff001fed90 = v18510;

    // 0x142952efd: cmp dx, 1
    *(bytes<0>*)<sym> = 0x3db;

    // 0x142952f12: cmp cx, 1
    *(bytes<0>*)<sym> = 0xffb;

    // 0x142952f22: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x7ac7c3dc;

    // 0x14295304e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v18934;

    // 0x142953059: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v18951;

    // 0x1429530a5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v19047;

    // 0x1429530d8: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v19109;

    // 0x1429530e6: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v19138;

    // 0x14295313c: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v19186;

    // 0x142953264: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t970;
    *(uint8_t*)0x7fff001fedae = t971;
    *(uint8_t*)0x7fff001fedad = t972;
    *(uint8_t*)0x7fff001fedac = t973;
    *(uint8_t*)0x7fff001fedab = t974;
    *(uint8_t*)0x7fff001fedaa = t975;
    *(uint8_t*)0x7fff001feda9 = t976;
    *(uint64_t*)0x7fff001feda8 = v19604;

    // 0x1429532a2: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v19546;

    // 0x1429532ac: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v19707;

    // 0x1429532d8: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295332c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v19869;

    // 0x14295334d: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v19919;

    // 0x142953384: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v19983;

    // 0x142953507: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x142953513: cmp rcx, rsi
    *(bytes<0>*)<sym> = v20456;

    // 0x14295362e: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v20810;

    // 0x142953646: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t977;
    *(uint8_t*)0x7fff001fed6e = t978;
    *(uint8_t*)0x7fff001fed6d = t979;
    *(uint8_t*)0x7fff001fed6c = t980;
    *(uint8_t*)0x7fff001fed6b = t981;
    *(uint8_t*)0x7fff001fed6a = t982;
    *(uint8_t*)0x7fff001fed69 = t983;
    *(uint64_t*)0x7fff001fed68 = v20843;

    // 0x142953675: cmp rcx, rax
    *(bytes<0>*)<sym> = v20893;

    // 0x14295368d: mov dword ptr [rsi + rdi], ebx
    *(uint8_t*)0x7fff001fed0b = 0x7a;
    *(uint8_t*)0x7fff001fed0a = 0xc7;
    *(uint8_t*)0x7fff001fed09 = 0xc3;
    *(uint32_t*)0x7fff001fed08 = 0x7ac7c3dc;

    // 0x142953690: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1429537b5: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v20841;

    // 0x1429537c0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t984;
    *(uint8_t*)0x7fff001fed66 = t985;
    *(uint8_t*)0x7fff001fed65 = t986;
    *(uint8_t*)0x7fff001fed64 = t987;
    *(uint8_t*)0x7fff001fed63 = t988;
    *(uint8_t*)0x7fff001fed62 = t989;
    *(uint8_t*)0x7fff001fed61 = t990;
    *(uint64_t*)0x7fff001fed60 = v21321;

    // 0x1429537f1: cmp qword ptr [rbp - 0x168], 0
    *(bytes<0>*)<sym> = v14352;

    // 0x1429538e7: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429538f1: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142953919: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295392c: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14295393a: mov qword ptr [rdi], r9
    *(uint64_t*)0x7fff001fee40 = v21769;

    // 0x142953941: mov qword ptr [rdi + 8], rcx
    *(uint64_t*)0x7fff001fee48 = v21782;

    // 0x14295394c: mov qword ptr [rdi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t991;
    *(uint8_t*)0x7fff001fee8e = t992;
    *(uint8_t*)0x7fff001fee8d = t993;
    *(uint8_t*)0x7fff001fee8c = t994;
    *(uint8_t*)0x7fff001fee8b = t995;
    *(uint8_t*)0x7fff001fee8a = t996;
    *(uint8_t*)0x7fff001fee89 = t997;
    *(uint64_t*)0x7fff001fee88 = v21795;

    // 0x142953957: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t998;
    *(uint8_t*)0x7fff001fee96 = t999;
    *(uint8_t*)0x7fff001fee95 = t1000;
    *(uint8_t*)0x7fff001fee94 = t1001;
    *(uint8_t*)0x7fff001fee93 = t1002;
    *(uint8_t*)0x7fff001fee92 = t1003;
    *(uint8_t*)0x7fff001fee91 = t1004;
    *(uint64_t*)0x7fff001fee90 = v21808;

    // 0x14295395b: mov qword ptr [rdi + 0xa8], rbx
    *(uint64_t*)0x7fff001feee8 = v21460;

    // 0x142953962: mov qword ptr [rdi + 0xe8], rdx
    *(uint64_t*)0x7fff001fef28 = v21560;

    // 0x14295396c: mov qword ptr [rdi + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v21586;

    // 0x1429539e7: mov qword ptr [rdi + 0x108], rdx
    *(uint64_t*)0x7fff001fef48 = v21985;

    // 0x142953a3f: mov qword ptr [rdi + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v22088;

    // 0x142953a5b: mov qword ptr [rdi + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v22123;

    // 0x142953a7a: mov qword ptr [rdi + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v22158;

    // 0x142953ae5: mov qword ptr [rdi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v22277;

    // 0x142953b1f: mov qword ptr [rdi + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v22330;

    // 0x140470b14: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xb;
    *(uint64_t*)0x7fff001feff8 = 0x140470b18;

    // 0x140426b6b: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x140426b70;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fee38 = v22449;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t1005;
    *(uint8_t*)0x7fff001fee66 = t1006;
    *(uint8_t*)0x7fff001fee65 = t1007;
    *(uint8_t*)0x7fff001fee64 = t1008;
    *(uint8_t*)0x7fff001fee63 = t1009;
    *(uint8_t*)0x7fff001fee62 = t1010;
    *(uint8_t*)0x7fff001fee61 = t1011;
    *(uint64_t*)0x7fff001fee60 = v22455;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t1012;
    *(uint8_t*)0x7fff001fee7e = t1013;
    *(uint8_t*)0x7fff001fee7d = t1014;
    *(uint8_t*)0x7fff001fee7c = t1015;
    *(uint8_t*)0x7fff001fee7b = t1016;
    *(uint8_t*)0x7fff001fee7a = t1017;
    *(uint8_t*)0x7fff001fee79 = t1018;
    *(uint64_t*)0x7fff001fee78 = v22459;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t1019;
    *(uint8_t*)0x7fff001fee86 = t1020;
    *(uint8_t*)0x7fff001fee85 = t1021;
    *(uint8_t*)0x7fff001fee84 = t1022;
    *(uint8_t*)0x7fff001fee83 = t1023;
    *(uint8_t*)0x7fff001fee82 = t1024;
    *(uint8_t*)0x7fff001fee81 = t1025;
    *(uint64_t*)0x7fff001fee80 = v22461;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t1026;
    *(uint8_t*)0x7fff001feebe = t1027;
    *(uint8_t*)0x7fff001feebd = t1028;
    *(uint8_t*)0x7fff001feebc = t1029;
    *(uint8_t*)0x7fff001feebb = t1030;
    *(uint8_t*)0x7fff001feeba = t1031;
    *(uint8_t*)0x7fff001feeb9 = t1032;
    *(uint64_t*)0x7fff001feeb8 = v22469;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v22481;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v22735;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v22749;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v22783;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v22796;

    // 0x14038d3bc: push rbx
    *(uint64_t*)0x7fff001fee18 = v22499;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v22858;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint64_t*)0x7fff001fef18 = v22479;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v22874;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t1033;
    *(uint8_t*)0x7fff001fef2e = t1034;
    *(uint8_t*)0x7fff001fef2d = t1035;
    *(uint8_t*)0x7fff001fef2c = t1036;
    *(uint8_t*)0x7fff001fef2b = t1037;
    *(uint8_t*)0x7fff001fef2a = t1038;
    *(uint8_t*)0x7fff001fef29 = t1039;
    *(uint64_t*)0x7fff001fef28 = v22483;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t1040;
    *(uint8_t*)0x7fff001fef36 = t1041;
    *(uint8_t*)0x7fff001fef35 = t1042;
    *(uint8_t*)0x7fff001fef34 = t1043;
    *(uint8_t*)0x7fff001fef33 = t1044;
    *(uint8_t*)0x7fff001fef32 = t1045;
    *(uint8_t*)0x7fff001fef31 = t1046;
    *(uint64_t*)0x7fff001fef30 = v22485;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v22487;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t1047;
    *(uint8_t*)0x7fff001fef56 = t1048;
    *(uint8_t*)0x7fff001fef55 = t1049;
    *(uint8_t*)0x7fff001fef54 = t1050;
    *(uint8_t*)0x7fff001fef53 = t1051;
    *(uint8_t*)0x7fff001fef52 = t1052;
    *(uint8_t*)0x7fff001fef51 = t1053;
    *(uint64_t*)0x7fff001fef50 = v22491;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v22493;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v22871;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v22501;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v22505;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x141990d3c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v23174;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v23196;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x53f4ed68b31f1036;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1054;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v22592;
    *(uint8_t*)0x7fff001fedce = v22593;
    *(uint8_t*)0x7fff001fedcd = v22594;
    *(uint8_t*)0x7fff001fedcc = v22595;
    *(uint8_t*)0x7fff001fedcb = v22596;
    *(uint8_t*)0x7fff001fedca = v22597;
    *(uint8_t*)0x7fff001fedc9 = v22598;
    *(uint8_t*)0x7fff001fedc7 = v22573;
    *(uint8_t*)0x7fff001fedc6 = v22574;
    *(uint8_t*)0x7fff001fedc5 = v22575;
    *(uint8_t*)0x7fff001fedc4 = v22576;
    *(uint8_t*)0x7fff001fedc3 = v22577;
    *(uint8_t*)0x7fff001fedc2 = v22578;
    *(uint8_t*)0x7fff001fedc1 = v22579;
    *(uint128_t*)0x7fff001fedc0 = v23305;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1055;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v22633;
    *(uint8_t*)0x7fff001fedee = v22634;
    *(uint8_t*)0x7fff001feded = v22635;
    *(uint8_t*)0x7fff001fedec = v22636;
    *(uint8_t*)0x7fff001fedeb = v22637;
    *(uint8_t*)0x7fff001fedea = v22638;
    *(uint8_t*)0x7fff001fede9 = v22639;
    *(uint8_t*)0x7fff001fede7 = v22622;
    *(uint8_t*)0x7fff001fede6 = v22623;
    *(uint8_t*)0x7fff001fede5 = v22624;
    *(uint8_t*)0x7fff001fede4 = v22625;
    *(uint8_t*)0x7fff001fede3 = v22626;
    *(uint8_t*)0x7fff001fede2 = v22627;
    *(uint8_t*)0x7fff001fede1 = v22628;
    *(uint128_t*)0x7fff001fede0 = v23382;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1056;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v22739;
    *(uint8_t*)0x7fff001fee2e = v22740;
    *(uint8_t*)0x7fff001fee2d = v22741;
    *(uint8_t*)0x7fff001fee2c = v22742;
    *(uint8_t*)0x7fff001fee2b = v22743;
    *(uint8_t*)0x7fff001fee2a = v22744;
    *(uint8_t*)0x7fff001fee29 = v22745;
    *(uint8_t*)0x7fff001fee27 = v22701;
    *(uint8_t*)0x7fff001fee26 = v22702;
    *(uint8_t*)0x7fff001fee25 = v22703;
    *(uint8_t*)0x7fff001fee24 = v22704;
    *(uint8_t*)0x7fff001fee23 = v22705;
    *(uint8_t*)0x7fff001fee22 = v22706;
    *(uint8_t*)0x7fff001fee21 = v22707;
    *(uint128_t*)0x7fff001fee20 = v23535;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xef;
    *(uint128_t*)0x7fff001fee40 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x1;
    *(uint8_t*)0x7fff001fee5b = 0x40;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x3d;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1057;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v22951;
    *(uint8_t*)0x7fff001fee9e = v22952;
    *(uint8_t*)0x7fff001fee9d = v22953;
    *(uint8_t*)0x7fff001fee9c = v22954;
    *(uint8_t*)0x7fff001fee9b = v22955;
    *(uint8_t*)0x7fff001fee9a = v22956;
    *(uint8_t*)0x7fff001fee99 = v22957;
    *(uint8_t*)0x7fff001fee97 = v22940;
    *(uint8_t*)0x7fff001fee96 = v22941;
    *(uint8_t*)0x7fff001fee95 = v22942;
    *(uint8_t*)0x7fff001fee94 = v22943;
    *(uint8_t*)0x7fff001fee93 = v22944;
    *(uint8_t*)0x7fff001fee92 = v22945;
    *(uint8_t*)0x7fff001fee91 = v22946;
    *(uint128_t*)0x7fff001fee90 = v23802;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1058;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v22992;
    *(uint8_t*)0x7fff001feebe = v22993;
    *(uint8_t*)0x7fff001feebd = v22994;
    *(uint8_t*)0x7fff001feebc = v22995;
    *(uint8_t*)0x7fff001feebb = v22996;
    *(uint8_t*)0x7fff001feeba = v22997;
    *(uint8_t*)0x7fff001feeb9 = v22998;
    *(uint8_t*)0x7fff001feeb7 = v22973;
    *(uint8_t*)0x7fff001feeb6 = v22974;
    *(uint8_t*)0x7fff001feeb5 = v22975;
    *(uint8_t*)0x7fff001feeb4 = v22976;
    *(uint8_t*)0x7fff001feeb3 = v22977;
    *(uint8_t*)0x7fff001feeb2 = v22978;
    *(uint8_t*)0x7fff001feeb1 = v22979;
    *(uint128_t*)0x7fff001feeb0 = v23879;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1402187c6: mov qword ptr [r9 - 8], r11
    *(uint8_t*)0x7fff001feff7 = t1059;
    *(uint8_t*)0x7fff001feff6 = t1060;
    *(uint8_t*)0x7fff001feff5 = t1061;
    *(uint8_t*)0x7fff001feff4 = t1062;
    *(uint8_t*)0x7fff001feff3 = t1063;
    *(uint8_t*)0x7fff001feff2 = t1064;
    *(uint8_t*)0x7fff001feff1 = t1065;
    *(uint64_t*)0x7fff001feff0 = v24215;

    // 0x1402187ca: mov qword ptr [r9 - 0x10], rdi
    *(uint8_t*)0x7fff001fefef = t1066;
    *(uint8_t*)0x7fff001fefee = t1067;
    *(uint8_t*)0x7fff001fefed = t1068;
    *(uint8_t*)0x7fff001fefec = t1069;
    *(uint8_t*)0x7fff001fefeb = t1070;
    *(uint8_t*)0x7fff001fefea = t1071;
    *(uint8_t*)0x7fff001fefe9 = t1072;
    *(uint64_t*)0x7fff001fefe8 = v24205;

    // 0x1402187ce: mov qword ptr [r9 - 0x18], r10
    *(uint8_t*)0x7fff001fefe7 = t1073;
    *(uint8_t*)0x7fff001fefe6 = t1074;
    *(uint8_t*)0x7fff001fefe5 = t1075;
    *(uint8_t*)0x7fff001fefe4 = t1076;
    *(uint8_t*)0x7fff001fefe3 = t1077;
    *(uint8_t*)0x7fff001fefe2 = t1078;
    *(uint8_t*)0x7fff001fefe1 = t1079;
    *(uint64_t*)0x7fff001fefe0 = v24213;

    // 0x1402187d2: mov qword ptr [r9 - 0x20], rsi
    *(uint8_t*)0x7fff001fefdf = t1080;
    *(uint8_t*)0x7fff001fefde = t1081;
    *(uint8_t*)0x7fff001fefdd = t1082;
    *(uint8_t*)0x7fff001fefdc = t1083;
    *(uint8_t*)0x7fff001fefdb = t1084;
    *(uint8_t*)0x7fff001fefda = t1085;
    *(uint8_t*)0x7fff001fefd9 = t1086;
    *(uint64_t*)0x7fff001fefd8 = v24203;

    // 0x1402187d6: mov qword ptr [r9 - 0x28], r8
    *(uint8_t*)0x7fff001fefd7 = t1087;
    *(uint8_t*)0x7fff001fefd6 = t1088;
    *(uint8_t*)0x7fff001fefd5 = t1089;
    *(uint8_t*)0x7fff001fefd4 = t1090;
    *(uint8_t*)0x7fff001fefd3 = t1091;
    *(uint8_t*)0x7fff001fefd2 = t1092;
    *(uint8_t*)0x7fff001fefd1 = t1093;
    *(uint64_t*)0x7fff001fefd0 = v24207;

    // 0x1402187da: mov qword ptr [r9 - 0x30], r15
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v24221;

    // 0x1402187de: mov qword ptr [r9 - 0x38], rbx
    *(uint8_t*)0x7fff001fefc7 = t1094;
    *(uint8_t*)0x7fff001fefc6 = t1095;
    *(uint8_t*)0x7fff001fefc5 = t1096;
    *(uint8_t*)0x7fff001fefc4 = t1097;
    *(uint8_t*)0x7fff001fefc3 = t1098;
    *(uint8_t*)0x7fff001fefc2 = t1099;
    *(uint8_t*)0x7fff001fefc1 = t1100;
    *(uint64_t*)0x7fff001fefc0 = v24217;

    // 0x1402187e2: mov qword ptr [r9 - 0x40], r14
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v24219;

    // 0x1402187ea: mov qword ptr [r9 - 0x48], 0xeac8703
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xe;
    *(uint8_t*)0x7fff001fefb2 = 0xac;
    *(uint8_t*)0x7fff001fefb1 = 0x87;
    *(uint64_t*)0x7fff001fefb0 = 0xeac8703;

    // 0x1402187f2: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v24322;

    // 0x14021880e: mov qword ptr [r9 - 0x90], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x14;
    *(uint8_t*)0x7fff001fef69 = 0xff;
    *(uint64_t*)0x7fff001fef68 = v24350;

    // 0x14021881c: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v24365;

    // 0x140218820: mov qword ptr [r12 + 0x28], rdx
    *(uint8_t*)0x7fff001fedcf = 0x6e;
    *(uint8_t*)0x7fff001fedce = 0xe;
    *(uint8_t*)0x7fff001fedcd = 0xf6;
    *(uint8_t*)0x7fff001fedcc = 0x51;
    *(uint8_t*)0x7fff001fedcb = 0x5c;
    *(uint8_t*)0x7fff001fedca = 0x70;
    *(uint8_t*)0x7fff001fedc9 = 0x10;
    *(uint64_t*)0x7fff001fedc8 = v24227;

    // 0x14021882f: mov qword ptr [r12 + 0x40], r9
    *(uint8_t*)0x7fff001fede7 = 0x35;
    *(uint8_t*)0x7fff001fede6 = 0x13;
    *(uint8_t*)0x7fff001fede5 = 0xe4;
    *(uint8_t*)0x7fff001fede4 = 0x3;
    *(uint8_t*)0x7fff001fede3 = 0xc6;
    *(uint8_t*)0x7fff001fede2 = 0xf5;
    *(uint8_t*)0x7fff001fede1 = 0x2d;
    *(uint64_t*)0x7fff001fede0 = v24394;

    // 0x14021883e: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0xff;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0xff;
    *(uint64_t*)0x7fff001fee20 = v24407;

    // 0x140218849: mov qword ptr [r12 + 0xe0], rsi
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v24420;

    // 0x140218851: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v24365;

    // 0x140218863: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fee97 = 0xee;
    *(uint8_t*)0x7fff001fee96 = 0xb8;
    *(uint8_t*)0x7fff001fee95 = 0xa4;
    *(uint8_t*)0x7fff001fee94 = 0xf6;
    *(uint8_t*)0x7fff001fee93 = 0x91;
    *(uint8_t*)0x7fff001fee92 = 0x3d;
    *(uint8_t*)0x7fff001fee91 = 0x13;
    *(uint64_t*)0x7fff001fee90 = v24449;

    // 0x14021886b: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v24223;

    // 0x140218873: mov qword ptr [r12 + 0x150], rdx
    *(uint64_t*)0x7fff001feef0 = v24227;

    // 0x14021887b: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fef08 = v24348;

    // 0x140495929: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x49;
    *(uint8_t*)0x7fff001fed99 = 0x59;
    *(uint64_t*)0x7fff001fed98 = 0x14049592e;

    // 0x140495936: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x49;
    *(uint8_t*)0x7fff001fef59 = 0x59;
    *(uint64_t*)0x7fff001fef58 = 0x14049593a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef57 = t1101;
    *(uint8_t*)0x7fff001fef56 = t1102;
    *(uint8_t*)0x7fff001fef55 = t1103;
    *(uint8_t*)0x7fff001fef54 = t1104;
    *(uint8_t*)0x7fff001fef53 = t1105;
    *(uint8_t*)0x7fff001fef52 = t1106;
    *(uint8_t*)0x7fff001fef51 = t1107;
    *(uint64_t*)0x7fff001fef50 = v24530;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0xff;
    *(uint8_t*)0x7fff001fef4c = 0xff;
    *(uint8_t*)0x7fff001fef4b = 0xff;
    *(uint8_t*)0x7fff001fef4a = 0xff;
    *(uint8_t*)0x7fff001fef49 = 0xff;
    *(uint64_t*)0x7fff001fef48 = v24538;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef47 = 0x6e;
    *(uint8_t*)0x7fff001fef46 = 0xe;
    *(uint8_t*)0x7fff001fef45 = 0xf6;
    *(uint8_t*)0x7fff001fef44 = 0x51;
    *(uint8_t*)0x7fff001fef43 = 0x5c;
    *(uint8_t*)0x7fff001fef42 = 0x70;
    *(uint8_t*)0x7fff001fef41 = 0x10;
    *(uint64_t*)0x7fff001fef40 = v24570;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v24568;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x15;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fef07 = 0x6e;
    *(uint8_t*)0x7fff001fef06 = 0xe;
    *(uint8_t*)0x7fff001fef05 = 0xf6;
    *(uint8_t*)0x7fff001fef04 = 0x51;
    *(uint8_t*)0x7fff001fef03 = 0x5c;
    *(uint8_t*)0x7fff001fef02 = 0x70;
    *(uint8_t*)0x7fff001fef01 = 0x10;
    *(uint64_t*)0x7fff001fef00 = v24652;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v24689;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feef7 = 0x16;
    *(uint8_t*)0x7fff001feef6 = 0xe1;
    *(uint8_t*)0x7fff001feef5 = 0x72;
    *(uint8_t*)0x7fff001feef4 = 0x3a;
    *(uint8_t*)0x7fff001feef3 = 0xc;
    *(uint8_t*)0x7fff001feef2 = 0x47;
    *(uint8_t*)0x7fff001feef1 = 0x6b;
    *(uint64_t*)0x7fff001feef0 = v24702;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
