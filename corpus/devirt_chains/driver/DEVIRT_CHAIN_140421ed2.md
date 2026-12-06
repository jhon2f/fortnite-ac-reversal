# Devirtualized pseudocode — chain driver_140421ed2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140421ed2` |
| seed | `0x1d8d61d95dbf2ba3` |
| insns_emulated | `3690` |
| expected_insns | `992` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb6bc8a2f05e52286` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 973 |
| raw mem_writes | 6402 |
| stmts after lifting | 2261 |
| constant-only writes before fold | 1288 |
| constant-only writes after fold  | 1288 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 660 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xff0bdb6eaf426c04
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb6bc8a2f05e52288
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v4221 * v4206)
    t3 = (v4229 ^ v4227)
    t4 = (v4233 * v4227)
    t5 = (v4244 >> 0x3c)
    t6 = (v4253 >> 0x20)
    t7 = (v4255 >> (zext<64>(extract<7:0>(v4246)) & 0x3f))
    t8 = (v4271 ^ v4269)
    t9 = (v4275 * v4269)
   t10 = (v4286 >> 0x3c)
   t11 = (v4295 >> 0x20)
   t12 = (v4297 >> (zext<64>(extract<7:0>(v4288)) & 0x3f))
   t13 = (v4262 ^ v4240)
   t14 = (v4311 * v4227)
   t15 = (v4304 ^ v4282)
   t16 = (v4322 * v4269)
   t17 = (v4329 ^ v4318)
   t18 = (v4340 ^ v4333)
   t19 = (v4351 ^ v4349)
   t20 = (v4353 * v4349)
   t21 = (v4364 >> 0x3c)
   t22 = (v4373 >> 0x20)
   t23 = (v4375 >> (zext<64>(extract<7:0>(v4366)) & 0x3f))
   t24 = (v4382 ^ v4360)
   t25 = (v4389 * v4349)
   t26 = (v4396 ^ v4318)
   t27 = (v4407 ^ v4400)
   t28 = (v4409 | v4342)
   t29 = concat(extract<63:8>(v4342), ((v4459 == 1) ? 0x1 : 0x0))
   t30 = (v4465 ^ v4463)
   t31 = (v4478 * v4463)
   t32 = (v4489 >> 0x3c)
   t33 = (v4498 >> 0x20)
   t34 = (v4500 >> (zext<64>(extract<7:0>(v4491)) & 0x3f))
   t35 = concat(extract<63:8>(v4342), 0x0)
   t36 = (v4507 ^ v4485)
   t37 = (v4521 * v4463)
   t38 = (v4528 ^ v4318)
   t39 = concat(0x0, ((v4547 == 1) ? 0x1 : 0x0))
   t40 = (v4575 ^ v4573)
   t41 = (v4577 * v4573)
   t42 = (v4588 >> 0x3c)
   t43 = (v4597 >> 0x20)
   t44 = (v4599 >> (zext<64>(extract<7:0>(v4590)) & 0x3f))
   t45 = (v4606 ^ v4584)
   t46 = (v4613 * v4573)
   t47 = (v4620 ^ v4318)
   t48 = (v4642 - v4204)
   t49 = (v4684 + v4665)
   t50 = (v4698 ^ v4696)
   t51 = (v4700 * v4696)
   t52 = (v4711 >> 0x3c)
   t53 = (v4720 >> 0x20)
   t54 = (v4722 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
   t55 = (v4738 ^ v4736)
   t56 = (v4740 * v4736)
   t57 = (v4751 >> 0x3c)
   t58 = (v4760 >> 0x20)
   t59 = (v4762 >> (zext<64>(extract<7:0>(v4753)) & 0x3f))
   t60 = (v4729 ^ v4707)
   t61 = (v4776 * v4696)
   t62 = (v4769 ^ v4747)
   t63 = (v4787 * v4736)
   t64 = (v4794 ^ v4783)
   t65 = (v4805 ^ v4798)
   t66 = (v4816 ^ v4814)
   t67 = (v4818 * v4814)
   t68 = (v4829 >> 0x3c)
   t69 = (v4838 >> 0x20)
   t70 = (v4840 >> (zext<64>(extract<7:0>(v4831)) & 0x3f))
   t71 = (v4847 ^ v4825)
   t72 = (v4854 * v4814)
   t73 = (v4861 ^ v4783)
   t74 = (v4872 ^ v4865)
   t75 = (v4883 ^ v4881)
   t76 = (v4885 * v4881)
   t77 = (v4896 >> 0x3c)
   t78 = (v4905 >> 0x20)
   t79 = (v4907 >> (zext<64>(extract<7:0>(v4898)) & 0x3f))
   t80 = (v4874 | v4807)
   t81 = (v4914 ^ v4892)
   t82 = (v4928 * v4881)
   t83 = (v4935 ^ v4783)
   t84 = (v4946 ^ v4939)
   t85 = (v4948 | v4921)
   t86 = concat(0x0, ((v5014 == 1) ? 0x1 : 0x0))
   t87 = (v5165 ^ v5163)
   t88 = (v5167 * v5163)
   t89 = (v5178 >> 0x3c)
   t90 = (v5187 >> 0x20)
   t91 = (v5189 >> (zext<64>(extract<7:0>(v5180)) & 0x3f))
   t92 = (v5196 ^ v5174)
   t93 = (v5203 * v5163)
   t94 = (v5210 ^ v4783)
   t95 = (v5214 - v4204)
   t96 = (v5264 + v5256)
   t97 = (v5066 * v5456)
   t98 = (v5462 * v5456)
   t99 = (v5583 & v4694)
  t100 = (v5585 + v5585)
  t101 = (v5600 + v4694)
  t102 = (v5602 - v5592)
  t103 = (v5622 & v5620)
  t104 = (v5610 & v5620)
  t105 = (v5638 >> 0x24)
  t106 = (v5647 >> 0x23)
  t107 = zext<?>(v5656)
  t108 = zext<?>(v5672)
  t109 = (v5612 & v5620)
  t110 = zext<?>(v5696)
  t111 = zext<?>(v5705)
  t112 = (v5706 << 0x24)
  t113 = (v5714 | v5681)
  t114 = (v5728 - v5721)
  t115 = (v5744 - v5721)
  t116 = (v5767 + v5759)
  t117 = (v4694 - v5721)
  t118 = (v6123 & v6135)
  t119 = (v6112 >> 0x24)
  t120 = zext<?>(v6167)
  t121 = zext<?>(v6183)
  t122 = zext<?>(v6207)
  t123 = (v6208 << 0x24)
  t124 = (v6258 - v6240)
  t125 = (v6254 - v6240)
  t126 = (v6801 - v6803)
  t127 = (v6803 + v6813)
  t128 = (v6825 - v6817)
  t129 = (v6799 - v6638)
  t130 = (v6805 - v7325)
  t131 = (v7321 - v6839)
  t132 = (v7396 * v7398)
  t133 = (v7524 - v7522)
  t134 = (v7522 + v7534)
  t135 = (v7544 - v7536)
  t136 = (v7568 + v7566)
  t137 = (v7586 + v7578)
  t138 = (v7966 * v7964)
  t139 = (v7972 >> 0x20)
  t140 = (v7981 >> 0x3c)
  t141 = (v7974 >> (zext<64>(extract<7:0>(v7983)) & 0x3f))
  t142 = (v7990 ^ v7968)
  t143 = (v7999 * v7964)
  t144 = (v8006 ^ v7960)
  t145 = (v8031 * v8010)
  t146 = -(v8033)
  t147 = (v8049 * v8010)
  t148 = (v8055 ^ v7960)
  t149 = (v8057 ^ v8051)
  t150 = (v8071 * v8010)
  t151 = (v8077 - v8073)
  t152 = extract<63:56>(v2048)
  t153 = extract<55:48>(v2048)
  t154 = extract<47:40>(v2048)
  t155 = extract<39:32>(v2048)
  t156 = extract<31:24>(v2048)
  t157 = extract<23:16>(v2048)
  t158 = extract<15:8>(v2048)
  t159 = extract<63:56>(v2050)
  t160 = extract<55:48>(v2050)
  t161 = extract<47:40>(v2050)
  t162 = extract<39:32>(v2050)
  t163 = extract<31:24>(v2050)
  t164 = extract<23:16>(v2050)
  t165 = extract<15:8>(v2050)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2058)
  t174 = extract<55:48>(v2058)
  t175 = extract<47:40>(v2058)
  t176 = extract<39:32>(v2058)
  t177 = extract<31:24>(v2058)
  t178 = extract<23:16>(v2058)
  t179 = extract<15:8>(v2058)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2057)
  t209 = extract<55:48>(v2057)
  t210 = extract<47:40>(v2057)
  t211 = extract<39:32>(v2057)
  t212 = extract<31:24>(v2057)
  t213 = extract<23:16>(v2057)
  t214 = extract<15:8>(v2057)
  t215 = extract<63:56>(v2403)
  t216 = extract<55:48>(v2403)
  t217 = extract<47:40>(v2403)
  t218 = extract<39:32>(v2403)
  t219 = extract<31:24>(v2403)
  t220 = extract<23:16>(v2403)
  t221 = extract<15:8>(v2403)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2049)
  t230 = extract<55:48>(v2049)
  t231 = extract<47:40>(v2049)
  t232 = extract<39:32>(v2049)
  t233 = extract<31:24>(v2049)
  t234 = extract<23:16>(v2049)
  t235 = extract<15:8>(v2049)
  t236 = extract<63:56>(v4206)
  t237 = extract<55:48>(v4206)
  t238 = extract<47:40>(v4206)
  t239 = extract<39:32>(v4206)
  t240 = extract<31:24>(v4206)
  t241 = extract<23:16>(v4206)
  t242 = extract<15:8>(v4206)
  t243 = extract<63:56>(v4273)
  t244 = extract<55:48>(v4273)
  t245 = extract<47:40>(v4273)
  t246 = extract<39:32>(v4273)
  t247 = extract<31:24>(v4273)
  t248 = extract<23:16>(v4273)
  t249 = extract<15:8>(v4273)
  t250 = (v4532 - v4539)
  t251 = extract<63:56>(v4624)
  t252 = extract<55:48>(v4624)
  t253 = extract<47:40>(v4624)
  t254 = extract<39:32>(v4624)
  t255 = extract<31:24>(v4624)
  t256 = extract<23:16>(v4624)
  t257 = extract<15:8>(v4624)
  t258 = extract<63:56>(v5040)
  t259 = extract<55:48>(v5040)
  t260 = extract<47:40>(v5040)
  t261 = extract<39:32>(v5040)
  t262 = extract<31:24>(v5040)
  t263 = extract<23:16>(v5040)
  t264 = extract<15:8>(v5040)
  t265 = extract<63:56>(v5053)
  t266 = extract<55:48>(v5053)
  t267 = extract<47:40>(v5053)
  t268 = extract<39:32>(v5053)
  t269 = extract<31:24>(v5053)
  t270 = extract<23:16>(v5053)
  t271 = extract<15:8>(v5053)
  t272 = extract<63:56>(v5068)
  t273 = extract<55:48>(v5068)
  t274 = extract<47:40>(v5068)
  t275 = extract<39:32>(v5068)
  t276 = extract<31:24>(v5068)
  t277 = extract<23:16>(v5068)
  t278 = extract<15:8>(v5068)
  t279 = extract<63:56>(v5081)
  t280 = extract<55:48>(v5081)
  t281 = extract<47:40>(v5081)
  t282 = extract<39:32>(v5081)
  t283 = extract<31:24>(v5081)
  t284 = extract<23:16>(v5081)
  t285 = extract<15:8>(v5081)
  t286 = extract<63:56>(v5094)
  t287 = extract<55:48>(v5094)
  t288 = extract<47:40>(v5094)
  t289 = extract<39:32>(v5094)
  t290 = extract<31:24>(v5094)
  t291 = extract<23:16>(v5094)
  t292 = extract<15:8>(v5094)
  t293 = extract<63:56>(v5107)
  t294 = extract<55:48>(v5107)
  t295 = extract<47:40>(v5107)
  t296 = extract<39:32>(v5107)
  t297 = extract<31:24>(v5107)
  t298 = extract<23:16>(v5107)
  t299 = extract<15:8>(v5107)
  t300 = extract<63:56>(v5120)
  t301 = extract<55:48>(v5120)
  t302 = extract<47:40>(v5120)
  t303 = extract<39:32>(v5120)
  t304 = extract<31:24>(v5120)
  t305 = extract<23:16>(v5120)
  t306 = extract<15:8>(v5120)
  t307 = extract<63:56>(v5214)
  t308 = extract<55:48>(v5214)
  t309 = extract<47:40>(v5214)
  t310 = extract<39:32>(v5214)
  t311 = extract<31:24>(v5214)
  t312 = extract<23:16>(v5214)
  t313 = extract<15:8>(v5214)
  t314 = (extract<31:0>(v5649) & 0x658efd)
  t315 = (v5631 - v5624)
  t316 = (extract<31:0>(v5640) + zext<?>(v5666))
  t317 = (v5631 - v5681)
  t318 = (v5672 - (v5656 + zext<?>(v5690)))
  t319 = (v5696 + 0x832c77e)
  t320 = extract<63:56>(v5855)
  t321 = extract<55:48>(v5855)
  t322 = extract<47:40>(v5855)
  t323 = extract<39:32>(v5855)
  t324 = extract<31:24>(v5855)
  t325 = extract<23:16>(v5855)
  t326 = extract<15:8>(v5855)
  t327 = extract<63:56>(v6026)
  t328 = extract<55:48>(v6026)
  t329 = extract<47:40>(v6026)
  t330 = extract<39:32>(v6026)
  t331 = extract<31:24>(v6026)
  t332 = extract<23:16>(v6026)
  t333 = extract<15:8>(v6026)
  t334 = extract<31:0>(v6158)
  t335 = (extract<31:0>(v6158) + zext<?>(v6177))
  t336 = (v6183 - (v6167 + zext<?>(v6201)))
  t337 = extract<63:56>(v6328)
  t338 = extract<55:48>(v6328)
  t339 = extract<47:40>(v6328)
  t340 = extract<39:32>(v6328)
  t341 = extract<31:24>(v6328)
  t342 = extract<23:16>(v6328)
  t343 = extract<15:8>(v6328)
  t344 = extract<63:56>(v6608)
  t345 = extract<55:48>(v6608)
  t346 = extract<47:40>(v6608)
  t347 = extract<39:32>(v6608)
  t348 = extract<31:24>(v6608)
  t349 = extract<23:16>(v6608)
  t350 = extract<15:8>(v6608)
  t351 = extract<63:56>(v6847)
  t352 = extract<55:48>(v6847)
  t353 = extract<47:40>(v6847)
  t354 = extract<39:32>(v6847)
  t355 = extract<31:24>(v6847)
  t356 = extract<23:16>(v6847)
  t357 = extract<15:8>(v6847)
  t358 = extract<63:56>(v7222)
  t359 = extract<55:48>(v7222)
  t360 = extract<47:40>(v7222)
  t361 = extract<39:32>(v7222)
  t362 = extract<31:24>(v7222)
  t363 = extract<23:16>(v7222)
  t364 = extract<15:8>(v7222)
  t365 = extract<63:56>(v7248)
  t366 = extract<55:48>(v7248)
  t367 = extract<47:40>(v7248)
  t368 = extract<39:32>(v7248)
  t369 = extract<31:24>(v7248)
  t370 = extract<23:16>(v7248)
  t371 = extract<15:8>(v7248)
  t372 = extract<63:56>(v7274)
  t373 = extract<55:48>(v7274)
  t374 = extract<47:40>(v7274)
  t375 = extract<39:32>(v7274)
  t376 = extract<31:24>(v7274)
  t377 = extract<23:16>(v7274)
  t378 = extract<15:8>(v7274)
  t379 = extract<63:56>(v7377)
  t380 = extract<55:48>(v7377)
  t381 = extract<47:40>(v7377)
  t382 = extract<39:32>(v7377)
  t383 = extract<31:24>(v7377)
  t384 = extract<23:16>(v7377)
  t385 = extract<15:8>(v7377)
  t386 = extract<63:56>(v7408)
  t387 = extract<55:48>(v7408)
  t388 = extract<47:40>(v7408)
  t389 = extract<39:32>(v7408)
  t390 = extract<31:24>(v7408)
  t391 = extract<23:16>(v7408)
  t392 = extract<15:8>(v7408)
  t393 = extract<63:56>(v7600)
  t394 = extract<55:48>(v7600)
  t395 = extract<47:40>(v7600)
  t396 = extract<39:32>(v7600)
  t397 = extract<31:24>(v7600)
  t398 = extract<23:16>(v7600)
  t399 = extract<15:8>(v7600)
  t400 = extract<63:56>(v7838)
  t401 = extract<55:48>(v7838)
  t402 = extract<47:40>(v7838)
  t403 = extract<39:32>(v7838)
  t404 = extract<31:24>(v7838)
  t405 = extract<23:16>(v7838)
  t406 = extract<15:8>(v7838)
  t407 = extract<63:56>(v7846)
  t408 = extract<55:48>(v7846)
  t409 = extract<47:40>(v7846)
  t410 = extract<39:32>(v7846)
  t411 = extract<31:24>(v7846)
  t412 = extract<23:16>(v7846)
  t413 = extract<15:8>(v7846)
  t414 = extract<63:56>(v7878)
  t415 = extract<55:48>(v7878)
  t416 = extract<47:40>(v7878)
  t417 = extract<39:32>(v7878)
  t418 = extract<31:24>(v7878)
  t419 = extract<23:16>(v7878)
  t420 = extract<15:8>(v7878)
  t421 = extract<63:56>(v7876)
  t422 = extract<55:48>(v7876)
  t423 = extract<47:40>(v7876)
  t424 = extract<39:32>(v7876)
  t425 = extract<31:24>(v7876)
  t426 = extract<23:16>(v7876)
  t427 = extract<15:8>(v7876)
  t428 = extract<7:0>(v8024)
  t429 = (0x2 * extract<7:0>(v8024))
  t430 = (0x3 * extract<7:0>(v8024))
  t431 = (0x4 * extract<7:0>(v8024))
  t432 = (0x5 * extract<7:0>(v8024))
  t433 = (0x6 * extract<7:0>(v8024))
  t434 = (0x7 * extract<7:0>(v8024))
  t435 = (0x8 * extract<7:0>(v8024))
  t436 = (0x9 * extract<7:0>(v8024))
  t437 = (0xa * extract<7:0>(v8024))
  t438 = (0xb * extract<7:0>(v8024))
  t439 = (0xc * extract<7:0>(v8024))
  t440 = (0xd * extract<7:0>(v8024))
  t441 = (0xe * extract<7:0>(v8024))
  t442 = (0xf * extract<7:0>(v8024))
  t443 = (0x10 * extract<7:0>(v8024))
  t444 = (0x11 * extract<7:0>(v8024))
  t445 = (0x12 * extract<7:0>(v8024))
  t446 = (0x13 * extract<7:0>(v8024))
  t447 = (0x14 * extract<7:0>(v8024))
  t448 = (0x15 * extract<7:0>(v8024))
  t449 = (0x16 * extract<7:0>(v8024))
  t450 = (0x17 * extract<7:0>(v8024))
  t451 = (0x18 * extract<7:0>(v8024))
  t452 = (0x19 * extract<7:0>(v8024))
  t453 = (0x1a * extract<7:0>(v8024))
  t454 = (0x1b * extract<7:0>(v8024))
  t455 = (0x1c * extract<7:0>(v8024))
  t456 = (0x1d * extract<7:0>(v8024))
  t457 = (0x1e * extract<7:0>(v8024))
  t458 = (0x1f * extract<7:0>(v8024))
  t459 = (0x20 * extract<7:0>(v8024))
  t460 = (0x21 * extract<7:0>(v8024))
  t461 = (0x22 * extract<7:0>(v8024))
  t462 = (0x23 * extract<7:0>(v8024))
  t463 = (0x24 * extract<7:0>(v8024))
  t464 = (0x25 * extract<7:0>(v8024))
  t465 = (0x26 * extract<7:0>(v8024))
  t466 = (0x27 * extract<7:0>(v8024))
  t467 = (0x28 * extract<7:0>(v8024))
  t468 = (0x29 * extract<7:0>(v8024))
  t469 = (0x2a * extract<7:0>(v8024))
  t470 = (0x2b * extract<7:0>(v8024))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410238f1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142616a40: mov rbp, rsp
    rbp = v2783;

    // 0x142616a4a: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142616a52: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x142616a5a: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x142616a62: mov rdi, r12
    rdi = v2673;

    // 0x142616a79: mov r8, rcx
    r8 = v2822;

    // 0x142616a7f: mov rax, r8
    rax = v2826;

    // 0x142616ad4: setb bl
    rbx = t1;

    // 0x142616ada: or bl, sil
    rbx = t1;

    // 0x142616ae8: add r12, r9
    r12 = v2933;

    // 0x142616b13: mov rbx, r11
    rbx = v2807;

    // 0x142616b1d: add r13, r9
    r13 = v2991;

    // 0x142616b3b: mov r9, rcx
    r9 = v2822;

    // 0x142616b7d: imul rdx, r10
    rdx = v3071;

    // 0x142616b8b: mov rdx, r14
    rdx = v2805;

    // 0x142616bbe: imul r8, rax
    r8 = v3184;

    // 0x142616bd6: add r13, r8
    r13 = v3209;

    // 0x142616c13: mov rbx, rdx
    rbx = v3289;

    // 0x142616c28: mov r11, rcx
    r11 = v3303;

    // 0x142616c2b: mov r14, rcx
    r14 = v3303;

    // 0x142616c35: mov rcx, r11
    rcx = v3318;

    // 0x142616c3c: mov rdx, r11
    rdx = v3318;

    // 0x142616c43: shr rdx, cl
    rdx = v3333;

    // 0x142616c46: add rbx, r8
    rbx = v3297;

    // 0x142616c61: mov r10, r14
    r10 = v3309;

    // 0x142616c6b: mov rcx, r10
    rcx = v3388;

    // 0x142616c72: mov r11, r10
    r11 = v3388;

    // 0x142616c79: shr r11, cl
    r11 = v3403;

    // 0x142616c9d: mov rbx, r14
    rbx = v3309;

    // 0x142616ca7: mov rcx, rbx
    rcx = v3456;

    // 0x142616cae: mov r8, rbx
    r8 = v3456;

    // 0x142616ccc: mov rbx, r14
    rbx = v3309;

    // 0x142616ccf: mov r12, r14
    r12 = v3309;

    // 0x142616ce0: mov rcx, rbx
    rcx = v3527;

    // 0x142616ce7: mov r14, rbx
    r14 = v3527;

    // 0x142616d47: mov r11, r12
    r11 = v3507;

    // 0x142616d51: mov rcx, r11
    rcx = v3663;

    // 0x142616d58: mov r14, r11
    r14 = v3663;

    // 0x142616d7e: mov r12, qword ptr [rdi + 0xf0]
    r12 = v2406;

    // 0x142616d8f: mov r14, r12
    r14 = v3729;

    // 0x142616d92: xor r14, r11
    r14 = v3731;

    // 0x142616d99: mov rcx, r14
    rcx = v3742;

    // 0x142616da0: mov r8, r14
    r8 = v3742;

    // 0x142616da7: shr r8, cl
    r8 = v3757;

    // 0x142616dc1: mov rbx, r12
    rbx = v3729;

    // 0x142616dc4: xor rbx, r11
    rbx = v3793;

    // 0x142616dcb: mov rcx, rbx
    rcx = v3804;

    // 0x142616dd2: mov r10, rbx
    r10 = v3804;

    // 0x142616df0: mov rbx, r12
    rbx = v3729;

    // 0x142616df3: xor rbx, r11
    rbx = v3851;

    // 0x142616dfa: mov rcx, rbx
    rcx = v3862;

    // 0x142616e01: mov r14, rbx
    r14 = v3862;

    // 0x142616e3b: mov r9, r15
    r9 = v2809;

    // 0x142616e58: sub r10, rdx
    r10 = v3973;

    // 0x142616e5b: imul r10, rbx
    r10 = v3975;

    // 0x142616e6f: mov r14, r12
    r14 = v3729;

    // 0x142616e79: xor r14, r11
    r14 = v3996;

    // 0x142616e80: mov rcx, r14
    rcx = v4018;

    // 0x142616e87: mov r15, r14
    r15 = v4018;

    // 0x142616eb7: mov r14, rcx
    r14 = v4088;

    // 0x142616ec8: mov r11, r12
    r11 = v3729;

    // 0x142616ecb: xor r11, rax
    r11 = v4108;

    // 0x142616ed2: mov rcx, r11
    rcx = v4119;

    // 0x142616ed9: mov rbx, r11
    rbx = v4119;

    // 0x142616eed: add r10, rdx
    r10 = v3983;

    // 0x142616f04: add rax, r10
    rax = v4166;

    // 0x142616f07: mov r15, rax
    r15 = v4196;

    // 0x142616f0a: mov rcx, qword ptr [rdi + 0x100]
    rcx = v2055;

    // 0x142616f11: mov r12, rdi
    r12 = v2811;

    // 0x142616f22: imul rax, rcx
    rax = t2;

    // 0x142616f30: mov r8, rax
    r8 = v4223;

    // 0x142616f33: mov rbx, rax
    rbx = v4223;

    // 0x142616f36: xor r8, rdx
    r8 = t3;

    // 0x142616f39: imul r8, rdx
    r8 = t4;

    // 0x142616f3d: mov rcx, r8
    rcx = v4240;

    // 0x142616f40: shr rcx, 0x3c
    rcx = t5;

    // 0x142616f44: mov rax, r8
    rax = v4240;

    // 0x142616f47: shr rax, 0x20
    rax = t6;

    // 0x142616f4b: shr rax, cl
    rax = t7;

    // 0x142616f58: mov r11, rbx
    r11 = v4231;

    // 0x142616f5b: mov r14, rbx
    r14 = v4231;

    // 0x142616f5e: xor r11, r10
    r11 = t8;

    // 0x142616f61: imul r11, r10
    r11 = t9;

    // 0x142616f65: mov rcx, r11
    rcx = v4282;

    // 0x142616f68: shr rcx, 0x3c
    rcx = t10;

    // 0x142616f6c: mov rbx, r11
    rbx = v4282;

    // 0x142616f6f: shr rbx, 0x20
    rbx = t11;

    // 0x142616f73: shr rbx, cl
    rbx = t12;

    // 0x142616f76: xor rax, r8
    rax = t13;

    // 0x142616f79: imul rax, rdx
    rax = t14;

    // 0x142616f7d: xor rbx, r11
    rbx = t15;

    // 0x142616f80: imul rbx, r10
    rbx = t16;

    // 0x142616f84: xor rbx, rax
    rbx = t17;

    // 0x142616f91: xor rdx, rbx
    rdx = t18;

    // 0x142616f9e: mov r10, r14
    r10 = v4273;

    // 0x142616fa1: xor r10, r8
    r10 = t19;

    // 0x142616fa4: imul r10, r8
    r10 = t20;

    // 0x142616fa8: mov rcx, r10
    rcx = v4360;

    // 0x142616fab: shr rcx, 0x3c
    rcx = t21;

    // 0x142616faf: mov r11, r10
    r11 = v4360;

    // 0x142616fb2: shr r11, 0x20
    r11 = t22;

    // 0x142616fb6: shr r11, cl
    r11 = t23;

    // 0x142616fb9: xor r11, r10
    r11 = t24;

    // 0x142616fbc: imul r11, r8
    r11 = t25;

    // 0x142616fc0: xor r11, rax
    r11 = t26;

    // 0x142616fcd: xor rcx, r11
    rcx = t27;

    // 0x142616fef: mov rbx, rdi
    rbx = v4448;

    // 0x142616ff2: or rcx, rdx
    rcx = t28;

    // 0x142616ff5: sete dl
    rdx = t29;

    // 0x142617002: mov r10, r14
    r10 = v4273;

    // 0x14261700c: xor r10, r8
    r10 = t30;

    // 0x14261700f: imul r10, r8
    r10 = t31;

    // 0x142617013: mov rcx, r10
    rcx = v4485;

    // 0x142617016: shr rcx, 0x3c
    rcx = t32;

    // 0x14261701a: mov r11, r10
    r11 = v4485;

    // 0x14261701d: shr r11, 0x20
    r11 = t33;

    // 0x142617021: shr r11, cl
    r11 = t34;

    // 0x142617024: and dl, sil
    rdx = t35;

    // 0x142617027: xor r11, r10
    r11 = t36;

    // 0x14261702a: imul r11, r8
    r11 = t37;

    // 0x14261702e: xor r11, rax
    r11 = t38;

    // 0x142617044: sete r9b
    r9 = t39;

    // 0x14261705c: mov rsi, r14
    rsi = v4273;

    // 0x14261705f: xor rsi, rdx
    rsi = t40;

    // 0x142617062: imul rsi, rdx
    rsi = t41;

    // 0x142617066: mov rcx, rsi
    rcx = v4584;

    // 0x142617069: shr rcx, 0x3c
    rcx = t42;

    // 0x14261706d: mov r8, rsi
    r8 = v4584;

    // 0x142617070: shr r8, 0x20
    r8 = t43;

    // 0x142617074: shr r8, cl
    r8 = t44;

    // 0x142617077: xor r8, rsi
    r8 = t45;

    // 0x14261707a: imul r8, rdx
    r8 = t46;

    // 0x14261707e: xor r8, rax
    r8 = t47;

    // 0x142617088: mov rax, r8
    rax = v4624;

    // 0x14261708b: sub rax, r15
    rax = t48;

    // 0x14261708e: mov rdi, r15
    rdi = v4204;

    // 0x142617095: sub rax, rbx
    rax = v4644;

    // 0x1426170a6: add r8, rax
    r8 = t49;

    // 0x1426170a9: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x1426170bb: mov r10, r13
    r10 = v4694;

    // 0x1426170be: xor r10, rdx
    r10 = t50;

    // 0x1426170c1: imul r10, rdx
    r10 = t51;

    // 0x1426170c5: mov rcx, r10
    rcx = v4707;

    // 0x1426170c8: shr rcx, 0x3c
    rcx = t52;

    // 0x1426170cc: mov rsi, r10
    rsi = v4707;

    // 0x1426170cf: shr rsi, 0x20
    rsi = t53;

    // 0x1426170d3: shr rsi, cl
    rsi = t54;

    // 0x1426170e0: mov r14, r13
    r14 = v4694;

    // 0x1426170e3: xor r14, r11
    r14 = t55;

    // 0x1426170e6: imul r14, r11
    r14 = t56;

    // 0x1426170ea: mov rcx, r14
    rcx = v4747;

    // 0x1426170ed: shr rcx, 0x3c
    rcx = t57;

    // 0x1426170f1: mov r15, r14
    r15 = v4747;

    // 0x1426170f4: shr r15, 0x20
    r15 = t58;

    // 0x1426170f8: shr r15, cl
    r15 = t59;

    // 0x1426170fb: xor rsi, r10
    rsi = t60;

    // 0x1426170fe: imul rsi, rdx
    rsi = t61;

    // 0x142617102: xor r15, r14
    r15 = t62;

    // 0x142617105: imul r15, r11
    r15 = t63;

    // 0x142617109: xor r15, rsi
    r15 = t64;

    // 0x142617116: xor rdx, r15
    rdx = t65;

    // 0x142617123: mov r11, r13
    r11 = v4694;

    // 0x142617126: xor r11, r10
    r11 = t66;

    // 0x142617129: imul r11, r10
    r11 = t67;

    // 0x14261712d: mov rcx, r11
    rcx = v4825;

    // 0x142617130: shr rcx, 0x3c
    rcx = t68;

    // 0x142617134: mov r14, r11
    r14 = v4825;

    // 0x142617137: shr r14, 0x20
    r14 = t69;

    // 0x14261713b: shr r14, cl
    r14 = t70;

    // 0x14261713e: xor r14, r11
    r14 = t71;

    // 0x142617141: imul r14, r10
    r14 = t72;

    // 0x142617145: xor r14, rsi
    r14 = t73;

    // 0x142617152: xor r11, r14
    r11 = t74;

    // 0x14261715f: mov r14, r13
    r14 = v4694;

    // 0x142617162: xor r14, r10
    r14 = t75;

    // 0x142617165: imul r14, r10
    r14 = t76;

    // 0x142617169: mov rcx, r14
    rcx = v4892;

    // 0x14261716c: shr rcx, 0x3c
    rcx = t77;

    // 0x142617170: mov r15, r14
    r15 = v4892;

    // 0x142617173: shr r15, 0x20
    r15 = t78;

    // 0x142617177: shr r15, cl
    r15 = t79;

    // 0x14261717a: or r11, rdx
    r11 = t80;

    // 0x14261717d: xor r15, r14
    r15 = t81;

    // 0x142617180: imul r15, r10
    r15 = t82;

    // 0x142617184: xor r15, rsi
    r15 = t83;

    // 0x142617191: xor rcx, r15
    rcx = t84;

    // 0x142617198: mov r15, qword ptr [rbp - 0x88]
    r15 = v2809;

    // 0x1426171a2: mov r14, qword ptr [rbp - 0x28]
    r14 = v3110;

    // 0x1426171ad: add rax, rdi
    rax = v4652;

    // 0x1426171c8: or rcx, r11
    rcx = t85;

    // 0x1426171d2: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1426171dd: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1426171e6: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1426171ef: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x1426171f4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142617200: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14261720f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14261721e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14261722d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14261723c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x142617255: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2941;

    // 0x142617262: sete bl
    rbx = t86;

    // 0x142617272: mov r12, r13
    r12 = v4694;

    // 0x142617275: xor r12, r9
    r12 = t87;

    // 0x142617278: imul r12, r9
    r12 = t88;

    // 0x14261727c: mov rcx, r12
    rcx = v5174;

    // 0x14261727f: shr rcx, 0x3c
    rcx = t89;

    // 0x142617283: mov r14, r12
    r14 = v5174;

    // 0x142617286: shr r14, 0x20
    r14 = t90;

    // 0x14261728a: shr r14, cl
    r14 = t91;

    // 0x14261728d: xor r14, r12
    r14 = t92;

    // 0x142617290: imul r14, r9
    r14 = t93;

    // 0x142617294: xor r14, rsi
    r14 = t94;

    // 0x14261729e: sub r14, qword ptr [rbp - 0x38]
    r14 = t95;

    // 0x1426172a2: sub r14, qword ptr [rbp - 0x20]
    r14 = v5232;

    // 0x1426172a6: sub r14, r8
    r14 = v5240;

    // 0x1426172a9: sub r14, r10
    r14 = v5248;

    // 0x1426172b6: add rsi, r14
    rsi = t96;

    // 0x1426172bc: add rax, r10
    rax = v5274;

    // 0x1426172bf: mov r10, rbx
    r10 = v5156;

    // 0x1426172d7: add rax, rsi
    rax = v5309;

    // 0x1426172e7: mov rsi, rdi
    rsi = v5150;

    // 0x1426172ed: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5040;

    // 0x1426172f1: mov rcx, rdx
    rcx = v5362;

    // 0x1426172f4: sub rcx, rsi
    rcx = v5364;

    // 0x142617305: mov r14, r12
    r14 = v5385;

    // 0x142617308: or r14, qword ptr [rbp - 0x18]
    r14 = v4088;

    // 0x14261730c: mov r9, rcx
    r9 = v5366;

    // 0x142617317: add rsi, r9
    rsi = v5403;

    // 0x14261731a: mov r8, r11
    r8 = v5066;

    // 0x14261731d: sub r8, rsi
    r8 = v5426;

    // 0x142617325: add r9, r8
    r9 = v5436;

    // 0x142617328: sub rcx, r9
    rcx = v5366;

    // 0x142617335: imul r11, r9
    r11 = t97;

    // 0x142617339: mov rax, rdx
    rax = v5362;

    // 0x14261733c: imul rax, r9
    rax = t98;

    // 0x142617340: sub r11, rsi
    r11 = v5458;

    // 0x142617343: sub rax, rsi
    rax = v5464;

    // 0x142617346: add rsi, r8
    rsi = v5436;

    // 0x142617349: sub r11, r8
    r11 = v5468;

    // 0x14261734c: sub rax, r8
    rax = v5476;

    // 0x14261734f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4555;

    // 0x142617357: add rsi, r11
    rsi = v5510;

    // 0x14261735a: sub rcx, r11
    rcx = v5448;

    // 0x14261735d: sub rax, r11
    rax = v5500;

    // 0x142617360: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4992;

    // 0x142617368: add rsi, rcx
    rsi = v5540;

    // 0x14261736b: sub rax, rcx
    rax = v5530;

    // 0x142617372: add rax, rsi
    rax = v5544;

    // 0x142617383: and rcx, r13
    rcx = t99;

    // 0x142617386: add rcx, rcx
    rcx = t100;

    // 0x142617393: add r8, r13
    r8 = t101;

    // 0x142617396: mov r9, r8
    r9 = v5602;

    // 0x142617399: sub r8, rcx
    r8 = t102;

    // 0x1426173a6: mov r10, r13
    r10 = v4694;

    // 0x1426173a9: and r10, rax
    r10 = t103;

    // 0x1426173ac: and r9, rax
    r9 = t104;

    // 0x1426173af: mov rsi, r13
    rsi = v4694;

    // 0x1426173b2: shr rsi, 0x24
    rsi = t105;

    // 0x1426173b6: mov r11, r13
    r11 = v4694;

    // 0x1426173b9: shr r11, 0x23
    r11 = t106;

    // 0x1426173bd: and r11d, 0x658efd
    r11 = t107;

    // 0x1426173c7: adc esi, 0
    rsi = t108;

    // 0x1426173ca: and r8, rax
    r8 = t109;

    // 0x1426173d0: sbb esi, r11d
    rsi = t110;

    // 0x1426173d3: add esi, 0x832c77e
    rsi = t111;

    // 0x1426173d9: shl rsi, 0x24
    rsi = t112;

    // 0x1426173dd: or rsi, r8
    rsi = t113;

    // 0x1426173e0: mov rax, qword ptr [rbp - 0x60]
    rax = v5053;

    // 0x1426173e4: sub rax, rsi
    rax = t114;

    // 0x1426173f8: sub r9, rsi
    r9 = t115;

    // 0x1426173fb: sub r9, r14
    r9 = v5751;

    // 0x142617408: add r10, r9
    r10 = t116;

    // 0x14261740b: sub rax, r14
    rax = v5730;

    // 0x14261740e: lea r8, [r14 + rsi]
    r8 = v5721;

    // 0x142617412: mov rcx, rbx
    rcx = v5508;

    // 0x142617415: mov r11, qword ptr [rbp - 0x70]
    r11 = v4435;

    // 0x142617419: or rcx, r11
    rcx = v5789;

    // 0x142617424: add r8, r10
    r8 = v5785;

    // 0x142617427: sub rax, r10
    rax = v5777;

    // 0x14261742a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5156;

    // 0x14261742e: mov r9, rbx
    r9 = v5829;

    // 0x142617431: or r9, rdx
    r9 = v5538;

    // 0x14261743c: add rax, r8
    rax = v5813;

    // 0x14261744d: mov r15, qword ptr [rbp - 0x100]
    r15 = v2805;

    // 0x142617458: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3309;

    // 0x14261748f: add rcx, r14
    rcx = v5882;

    // 0x142617492: add r9, rax
    r9 = v5894;

    // 0x142617499: add rcx, r9
    rcx = v5918;

    // 0x14261749c: sub rax, r9
    rax = v5908;

    // 0x1426174a3: add rax, rcx
    rax = v5938;

    // 0x1426174ad: sub r13, rsi
    r13 = t117;

    // 0x1426174b0: or r12, r11
    r12 = v5789;

    // 0x1426174b3: or r12, rdx
    r12 = v5538;

    // 0x1426174b6: or r12, qword ptr [rbp - 0x18]
    r12 = v4088;

    // 0x1426174ba: or r12, rbx
    r12 = v5829;

    // 0x1426174bd: mov r9, qword ptr [rbp - 0x68]
    r9 = v4555;

    // 0x1426174c1: or r12, r9
    r12 = v6013;

    // 0x1426174c8: add r12, rsi
    r12 = v5721;

    // 0x1426174f6: add rdx, r15
    rdx = v5876;

    // 0x1426174fd: mov rsi, rdi
    rsi = v5150;

    // 0x142617500: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5107;

    // 0x142617507: or rsi, rcx
    rsi = v6112;

    // 0x14261750a: lea rax, [rdi + rcx]
    rax = v6112;

    // 0x14261750e: mov r9, rax
    r9 = v6121;

    // 0x142617514: mov rsi, rdi
    rsi = v5150;

    // 0x142617524: and r9, rdx
    r9 = t118;

    // 0x14261752b: shr rcx, 0x24
    rcx = t119;

    // 0x142617531: or ebx, ecx
    rbx = t120;

    // 0x142617536: adc edi, ecx
    rdi = t121;

    // 0x14261753e: sbb edi, ebx
    rdi = t122;

    // 0x14261754a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3012;

    // 0x142617556: shl rdi, 0x24
    rdi = t123;

    // 0x14261755a: or rdi, rax
    rdi = v6233;

    // 0x142617564: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5068;

    // 0x142617568: sub rdx, rdi
    rdx = t124;

    // 0x14261756b: mov rax, rdx
    rax = v6260;

    // 0x14261756e: mov r11, qword ptr [rbp - 0x20]
    r11 = v5394;

    // 0x142617576: sub r8, rdi
    r8 = t125;

    // 0x142617579: lea rcx, [rax + rdi]
    rcx = v6240;

    // 0x14261757d: sub r8, rax
    r8 = v6276;

    // 0x142617580: sub rdx, rax
    rdx = v6260;

    // 0x142617583: mov r13, qword ptr [rbp - 8]
    r13 = v5791;

    // 0x14261758b: add rcx, r8
    rcx = v6284;

    // 0x14261758e: sub rdx, r8
    rdx = v6294;

    // 0x142617596: add rdx, rcx
    rdx = v6308;

    // 0x1426175a7: mov rax, qword ptr [rbp - 0xd0]
    rax = v3729;

    // 0x1426175bf: mov r15, rax
    r15 = v6349;

    // 0x1426175d0: mov rsi, rax
    rsi = v6366;

    // 0x1426175d6: mov r8, rax
    r8 = v6377;

    // 0x1426175ed: mov r12, qword ptr [rbp - 0x88]
    r12 = v2809;

    // 0x14261760c: sub r10, rdi
    r10 = v6415;

    // 0x14261760f: mov r11, r10
    r11 = v6423;

    // 0x142617615: add r9, r11
    r9 = v6433;

    // 0x142617626: mov rax, rcx
    rax = v6357;

    // 0x14261762c: add rax, r8
    rax = v6382;

    // 0x14261763c: add r8, r8
    r8 = v6480;

    // 0x142617649: lea rsi, [rax + r14]
    rsi = v6495;

    // 0x14261764d: mov rcx, rsi
    rcx = v6497;

    // 0x142617650: sub rsi, r8
    rsi = v6497;

    // 0x142617653: mov r8, rax
    r8 = v6462;

    // 0x14261767e: mov r8, rsi
    r8 = v6501;

    // 0x142617694: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3136;

    // 0x14261769b: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5081;

    // 0x1426176ac: mov r14, rdx
    r14 = v6621;

    // 0x1426176ca: add rdi, rbx
    rdi = v6400;

    // 0x1426176cd: sub rax, r9
    rax = v6651;

    // 0x1426176d0: sub r10, r9
    r10 = v6659;

    // 0x1426176d3: add rdi, r9
    rdi = v6667;

    // 0x1426176db: sub r10, rax
    r10 = v6683;

    // 0x1426176de: add rdi, rax
    rdi = v6691;

    // 0x1426176f3: add r9, r10
    r9 = v6721;

    // 0x1426176f6: mov r10, qword ptr [rbp - 0x18]
    r10 = v4088;

    // 0x1426176fa: or r10, qword ptr [rbp - 0x108]
    r10 = v3955;

    // 0x14261772d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4206;

    // 0x142617731: mov r11, rcx
    r11 = v6799;

    // 0x142617734: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5133;

    // 0x14261773b: sub r11, r13
    r11 = t126;

    // 0x14261773e: imul r10, r11
    r10 = v6805;

    // 0x142617742: add r13, r10
    r13 = t127;

    // 0x142617745: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4273;

    // 0x14261774c: sub rdi, r13
    rdi = t128;

    // 0x142617754: add r13, rdi
    r13 = v6817;

    // 0x142617757: sub rcx, r14
    rcx = t129;

    // 0x142617778: mov rsi, rax
    rsi = v6896;

    // 0x142617782: mov rcx, rsi
    rcx = v6914;

    // 0x142617789: mov r8, rsi
    r8 = v6914;

    // 0x142617793: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3347;

    // 0x14261779a: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3594;

    // 0x1426177a1: mov r15, qword ptr [rbp - 0x118]
    r15 = v3621;

    // 0x1426177bd: mov rbx, rax
    rbx = v6896;

    // 0x1426177c7: mov rcx, rbx
    rcx = v6982;

    // 0x1426177ce: mov rdx, rbx
    rdx = v6982;

    // 0x1426177f9: mov rbx, rax
    rbx = v6896;

    // 0x142617803: mov rcx, rbx
    rcx = v7049;

    // 0x14261780a: mov r15, rbx
    r15 = v7049;

    // 0x142617844: mov rcx, rax
    rcx = v7130;

    // 0x14261784b: mov r8, rax
    r8 = v7130;

    // 0x14261786e: mov r15, qword ptr [rbp - 0x38]
    r15 = v5317;

    // 0x142617872: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4208;

    // 0x14261787d: mov rax, qword ptr [rbp - 0x78]
    rax = v5564;

    // 0x142617886: mov rax, qword ptr [rbp - 0x60]
    rax = v5855;

    // 0x14261788f: mov rax, qword ptr [rbp - 0xb0]
    rax = v5958;

    // 0x14261789b: mov rax, qword ptr [rbp - 0xa8]
    rax = v6026;

    // 0x1426178aa: mov rax, qword ptr [rbp - 0x40]
    rax = v6091;

    // 0x1426178b6: mov rax, qword ptr [rbp - 0x50]
    rax = v6328;

    // 0x1426178d4: add rcx, r14
    rcx = v6638;

    // 0x1426178e5: add rdi, r10
    rdi = v6813;

    // 0x1426178e8: sub r11, rdi
    r11 = t130;

    // 0x1426178eb: sub rax, r13
    rax = t131;

    // 0x1426178ee: mov r9, qword ptr [rbp - 0x58]
    r9 = v4992;

    // 0x1426178f6: add r13, rax
    r13 = v6839;

    // 0x1426178f9: sub r11, rax
    r11 = v7333;

    // 0x1426178fc: mov r10, qword ptr [rbp - 0x10]
    r10 = v5156;

    // 0x142617904: add r11, r13
    r11 = v7355;

    // 0x142617919: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5094;

    // 0x142617920: imul rax, rcx
    rax = t132;

    // 0x142617929: add rax, rcx
    rax = v7398;

    // 0x142617934: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5120;

    // 0x14261793b: mov rax, qword ptr [rbp - 0x48]
    rax = v6220;

    // 0x14261793f: sub rdx, rax
    rdx = v7427;

    // 0x142617942: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5394;

    // 0x14261794a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4273;

    // 0x142617951: sub rcx, rax
    rcx = v7445;

    // 0x142617954: sub rcx, rsi
    rcx = v7447;

    // 0x14261795c: add rax, rsi
    rax = v7441;

    // 0x14261795f: sub rdx, rsi
    rdx = v7431;

    // 0x142617962: add rax, rcx
    rax = v7463;

    // 0x142617965: sub rdx, rcx
    rdx = v7475;

    // 0x14261796d: add rdx, rax
    rdx = v7483;

    // 0x142617978: mov rax, qword ptr [rbp - 0x110]
    rax = v4624;

    // 0x14261797f: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5214;

    // 0x142617986: sub rdx, rax
    rdx = t133;

    // 0x142617989: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5027;

    // 0x142617990: add rax, rsi
    rax = t134;

    // 0x14261799d: sub rcx, rax
    rcx = t135;

    // 0x1426179a4: sub rdx, rcx
    rdx = v7526;

    // 0x1426179a7: mov rdi, rdx
    rdi = v7558;

    // 0x1426179b4: add rdx, rdi
    rdx = t136;

    // 0x1426179b7: add rcx, rax
    rcx = v7536;

    // 0x1426179c4: add rax, rcx
    rax = t137;

    // 0x1426179cb: add rax, rdx
    rax = v7588;

    // 0x1426179f5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6743;

    // 0x1426179f9: imul rax, rcx
    rax = v7640;

    // 0x142617a0e: imul r8, rcx
    r8 = v7650;

    // 0x142617a24: sub r8, rcx
    r8 = v7658;

    // 0x142617a3a: sub r8, rsi
    r8 = v7676;

    // 0x142617a55: sub r8, rdi
    r8 = v7692;

    // 0x142617a66: add rax, rcx
    rax = v7742;

    // 0x142617a69: add rax, rsi
    rax = v7750;

    // 0x142617a6c: add rax, rdi
    rax = v7758;

    // 0x142617a6f: add rax, r8
    rax = v7766;

    // 0x142617a89: pop rbp
    rbp = v2057;

    // 0x14038d904: mov rsp, r12
    rsp = v7196;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7209;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7222;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7235;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7248;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7274;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6733;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7377;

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
    rbx = v7408;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7503;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7832;

    // 0x14014ff7b: mov rax, rcx
    rax = v7826;

    // 0x14014ff88: mov r10, rsi
    r10 = v7960;

    // 0x14014ff8b: imul r10, r8
    r10 = t138;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7968;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t139;

    // 0x14014ff96: mov rcx, r10
    rcx = v7968;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t140;

    // 0x14014ff9d: shr rbx, cl
    rbx = t141;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7882;

    // 0x14014ffa3: xor rbx, r10
    rbx = t142;

    // 0x14014ffa6: imul rbx, r8
    rbx = t143;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t144;

    // 0x14014ffb1: or rax, r9
    rax = v7856;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t145;

    // 0x14014ffc9: neg rcx
    rcx = t146;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t147;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t148;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t149;

    // 0x14014fff8: imul rdx, rbx
    rdx = t150;

    // 0x140150003: sub r9, rdx
    r9 = t151;

    // 0x140150006: mov rdx, rax
    rdx = v8024;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t152;
    *(uint8_t*)0x7fff001fee4e = t153;
    *(uint8_t*)0x7fff001fee4d = t154;
    *(uint8_t*)0x7fff001fee4c = t155;
    *(uint8_t*)0x7fff001fee4b = t156;
    *(uint8_t*)0x7fff001fee4a = t157;
    *(uint8_t*)0x7fff001fee49 = t158;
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
    *(uint8_t*)0x7fff001fee77 = t159;
    *(uint8_t*)0x7fff001fee76 = t160;
    *(uint8_t*)0x7fff001fee75 = t161;
    *(uint8_t*)0x7fff001fee74 = t162;
    *(uint8_t*)0x7fff001fee73 = t163;
    *(uint8_t*)0x7fff001fee72 = t164;
    *(uint8_t*)0x7fff001fee71 = t165;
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
    *(uint8_t*)0x7fff001fee97 = t166;
    *(uint8_t*)0x7fff001fee96 = t167;
    *(uint8_t*)0x7fff001fee95 = t168;
    *(uint8_t*)0x7fff001fee94 = t169;
    *(uint8_t*)0x7fff001fee93 = t170;
    *(uint8_t*)0x7fff001fee92 = t171;
    *(uint8_t*)0x7fff001fee91 = t172;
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
    *(uint8_t*)0x7fff001feecf = t173;
    *(uint8_t*)0x7fff001feece = t174;
    *(uint8_t*)0x7fff001feecd = t175;
    *(uint8_t*)0x7fff001feecc = t176;
    *(uint8_t*)0x7fff001feecb = t177;
    *(uint8_t*)0x7fff001feeca = t178;
    *(uint8_t*)0x7fff001feec9 = t179;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001fef2f = t187;
    *(uint8_t*)0x7fff001fef2e = t188;
    *(uint8_t*)0x7fff001fef2d = t189;
    *(uint8_t*)0x7fff001fef2c = t190;
    *(uint8_t*)0x7fff001fef2b = t191;
    *(uint8_t*)0x7fff001fef2a = t192;
    *(uint8_t*)0x7fff001fef29 = t193;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t194;
    *(uint8_t*)0x7fff001fef3e = t195;
    *(uint8_t*)0x7fff001fef3d = t196;
    *(uint8_t*)0x7fff001fef3c = t197;
    *(uint8_t*)0x7fff001fef3b = t198;
    *(uint8_t*)0x7fff001fef3a = t199;
    *(uint8_t*)0x7fff001fef39 = t200;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t201;
    *(uint8_t*)0x7fff001fef46 = t202;
    *(uint8_t*)0x7fff001fef45 = t203;
    *(uint8_t*)0x7fff001fef44 = t204;
    *(uint8_t*)0x7fff001fef43 = t205;
    *(uint8_t*)0x7fff001fef42 = t206;
    *(uint8_t*)0x7fff001fef41 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef97 = t215;
    *(uint8_t*)0x7fff001fef96 = t216;
    *(uint8_t*)0x7fff001fef95 = t217;
    *(uint8_t*)0x7fff001fef94 = t218;
    *(uint8_t*)0x7fff001fef93 = t219;
    *(uint8_t*)0x7fff001fef92 = t220;
    *(uint8_t*)0x7fff001fef91 = t221;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t222;
    *(uint8_t*)0x7fff001fef9e = t223;
    *(uint8_t*)0x7fff001fef9d = t224;
    *(uint8_t*)0x7fff001fef9c = t225;
    *(uint8_t*)0x7fff001fef9b = t226;
    *(uint8_t*)0x7fff001fef9a = t227;
    *(uint8_t*)0x7fff001fef99 = t228;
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
    *(uint8_t*)0x7fff001fefb7 = t229;
    *(uint8_t*)0x7fff001fefb6 = t230;
    *(uint8_t*)0x7fff001fefb5 = t231;
    *(uint8_t*)0x7fff001fefb4 = t232;
    *(uint8_t*)0x7fff001fefb3 = t233;
    *(uint8_t*)0x7fff001fefb2 = t234;
    *(uint8_t*)0x7fff001fefb1 = t235;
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

    // 0x140421ee9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141023902: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141023910: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141023925: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142616a3f: push rbp
    *(uint8_t*)0x7fff001fee37 = t208;
    *(uint8_t*)0x7fff001fee36 = t209;
    *(uint8_t*)0x7fff001fee35 = t210;
    *(uint8_t*)0x7fff001fee34 = t211;
    *(uint8_t*)0x7fff001fee33 = t212;
    *(uint8_t*)0x7fff001fee32 = t213;
    *(uint8_t*)0x7fff001fee31 = t214;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142616a9c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xec72d91fe458e64d;

    // 0x142616aae: cmp r15, rax
    *(bytes<0>*)<sym> = 0xec72d91fe458e64e;

    // 0x142616ac1: cmp r15, r10
    *(bytes<0>*)<sym> = 0x60d6e1a486603e6;

    // 0x142616ad1: cmp r15, r10
    *(bytes<0>*)<sym> = 0x60d6e1a486603e5;

    // 0x142616aeb: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v2941;

    // 0x142616b16: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2807;

    // 0x142616b20: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v3012;

    // 0x142616b31: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x142616b58: cmp r15, r9
    *(bytes<0>*)<sym> = 0x8972a844a0e49355;

    // 0x142616b6c: cmp r15, r11
    *(bytes<0>*)<sym> = 0x8972a844a0e49356;

    // 0x142616b76: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3110;

    // 0x142616b84: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x46;
    *(uint8_t*)0x7fff001fed0e = 0x45;
    *(uint8_t*)0x7fff001fed0d = 0xd3;
    *(uint8_t*)0x7fff001fed0c = 0x21;
    *(uint8_t*)0x7fff001fed0b = 0x65;
    *(uint8_t*)0x7fff001fed0a = 0x72;
    *(uint8_t*)0x7fff001fed09 = 0xc9;
    *(uint64_t*)0x7fff001fed08 = v3136;

    // 0x142616c49: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x14;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v3347;

    // 0x142616cd2: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3309;

    // 0x142616d20: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v3594;

    // 0x142616d2e: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3621;

    // 0x142616d78: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4cff9a2c95d4e83f;

    // 0x142616e3e: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x5b;
    *(uint8_t*)0x7fff001fedae = 0xa3;
    *(uint8_t*)0x7fff001fedad = 0x83;
    *(uint8_t*)0x7fff001fedac = 0xee;
    *(uint8_t*)0x7fff001fedab = 0xe2;
    *(uint8_t*)0x7fff001fedaa = 0xc0;
    *(uint8_t*)0x7fff001feda9 = 0xed;
    *(uint64_t*)0x7fff001feda8 = v2809;

    // 0x142616e47: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3955;

    // 0x142616e72: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3729;

    // 0x142616ea7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x97cfcfff5e0f96a1;

    // 0x142616eba: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4088;

    // 0x142616f14: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t236;
    *(uint8_t*)0x7fff001fedb6 = t237;
    *(uint8_t*)0x7fff001fedb5 = t238;
    *(uint8_t*)0x7fff001fedb4 = t239;
    *(uint8_t*)0x7fff001fedb3 = t240;
    *(uint8_t*)0x7fff001fedb2 = t241;
    *(uint8_t*)0x7fff001fedb1 = t242;
    *(uint64_t*)0x7fff001fedb0 = v4206;

    // 0x142616fe7: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4435;

    // 0x142617005: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t243;
    *(uint8_t*)0x7fff001feda6 = t244;
    *(uint8_t*)0x7fff001feda5 = t245;
    *(uint8_t*)0x7fff001feda4 = t246;
    *(uint8_t*)0x7fff001feda3 = t247;
    *(uint8_t*)0x7fff001feda2 = t248;
    *(uint8_t*)0x7fff001feda1 = t249;
    *(uint64_t*)0x7fff001feda0 = v4273;

    // 0x14261703b: cmp r11, rcx
    *(bytes<0>*)<sym> = t250;

    // 0x14261704e: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4555;

    // 0x142617081: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t251;
    *(uint8_t*)0x7fff001fed26 = t252;
    *(uint8_t*)0x7fff001fed25 = t253;
    *(uint8_t*)0x7fff001fed24 = t254;
    *(uint8_t*)0x7fff001fed23 = t255;
    *(uint8_t*)0x7fff001fed22 = t256;
    *(uint8_t*)0x7fff001fed21 = t257;
    *(uint64_t*)0x7fff001fed20 = v4624;

    // 0x142617091: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4204;

    // 0x142617098: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v4452;

    // 0x1426171c0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4992;

    // 0x1426171cb: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v4208;

    // 0x1426171d6: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0xd4;
    *(uint8_t*)0x7fff001fed56 = 0x9c;
    *(uint8_t*)0x7fff001fed55 = 0xf3;
    *(uint8_t*)0x7fff001fed54 = 0x9f;
    *(uint8_t*)0x7fff001fed53 = 0xf;
    *(uint8_t*)0x7fff001fed52 = 0xc;
    *(uint8_t*)0x7fff001fed51 = 0x3a;
    *(uint64_t*)0x7fff001fed50 = v5027;

    // 0x1426171e2: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t258;
    *(uint8_t*)0x7fff001fedbe = t259;
    *(uint8_t*)0x7fff001fedbd = t260;
    *(uint8_t*)0x7fff001fedbc = t261;
    *(uint8_t*)0x7fff001fedbb = t262;
    *(uint8_t*)0x7fff001fedba = t263;
    *(uint8_t*)0x7fff001fedb9 = t264;
    *(uint64_t*)0x7fff001fedb8 = v5040;

    // 0x1426171eb: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t265;
    *(uint8_t*)0x7fff001fedd6 = t266;
    *(uint8_t*)0x7fff001fedd5 = t267;
    *(uint8_t*)0x7fff001fedd4 = t268;
    *(uint8_t*)0x7fff001fedd3 = t269;
    *(uint8_t*)0x7fff001fedd2 = t270;
    *(uint8_t*)0x7fff001fedd1 = t271;
    *(uint64_t*)0x7fff001fedd0 = v5053;

    // 0x1426171fc: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t272;
    *(uint8_t*)0x7fff001fede6 = t273;
    *(uint8_t*)0x7fff001fede5 = t274;
    *(uint8_t*)0x7fff001fede4 = t275;
    *(uint8_t*)0x7fff001fede3 = t276;
    *(uint8_t*)0x7fff001fede2 = t277;
    *(uint8_t*)0x7fff001fede1 = t278;
    *(uint64_t*)0x7fff001fede0 = v5068;

    // 0x142617208: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t279;
    *(uint8_t*)0x7fff001fed7e = t280;
    *(uint8_t*)0x7fff001fed7d = t281;
    *(uint8_t*)0x7fff001fed7c = t282;
    *(uint8_t*)0x7fff001fed7b = t283;
    *(uint8_t*)0x7fff001fed7a = t284;
    *(uint8_t*)0x7fff001fed79 = t285;
    *(uint64_t*)0x7fff001fed78 = v5081;

    // 0x142617217: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t286;
    *(uint8_t*)0x7fff001fed4e = t287;
    *(uint8_t*)0x7fff001fed4d = t288;
    *(uint8_t*)0x7fff001fed4c = t289;
    *(uint8_t*)0x7fff001fed4b = t290;
    *(uint8_t*)0x7fff001fed4a = t291;
    *(uint8_t*)0x7fff001fed49 = t292;
    *(uint64_t*)0x7fff001fed48 = v5094;

    // 0x142617226: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t293;
    *(uint8_t*)0x7fff001fed96 = t294;
    *(uint8_t*)0x7fff001fed95 = t295;
    *(uint8_t*)0x7fff001fed94 = t296;
    *(uint8_t*)0x7fff001fed93 = t297;
    *(uint8_t*)0x7fff001fed92 = t298;
    *(uint8_t*)0x7fff001fed91 = t299;
    *(uint64_t*)0x7fff001fed90 = v5107;

    // 0x142617235: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t300;
    *(uint8_t*)0x7fff001fed46 = t301;
    *(uint8_t*)0x7fff001fed45 = t302;
    *(uint8_t*)0x7fff001fed44 = t303;
    *(uint8_t*)0x7fff001fed43 = t304;
    *(uint8_t*)0x7fff001fed42 = t305;
    *(uint8_t*)0x7fff001fed41 = t306;
    *(uint64_t*)0x7fff001fed40 = v5120;

    // 0x142617244: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x23;
    *(uint8_t*)0x7fff001fed76 = 0xb7;
    *(uint8_t*)0x7fff001fed75 = 0x83;
    *(uint8_t*)0x7fff001fed74 = 0x13;
    *(uint8_t*)0x7fff001fed73 = 0x6;
    *(uint8_t*)0x7fff001fed72 = 0x8a;
    *(uint8_t*)0x7fff001fed71 = 0xcc;
    *(uint64_t*)0x7fff001fed70 = v5133;

    // 0x142617297: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t307;
    *(uint8_t*)0x7fff001fed3e = t308;
    *(uint8_t*)0x7fff001fed3d = t309;
    *(uint8_t*)0x7fff001fed3c = t310;
    *(uint8_t*)0x7fff001fed3b = t311;
    *(uint8_t*)0x7fff001fed3a = t312;
    *(uint8_t*)0x7fff001fed39 = t313;
    *(uint64_t*)0x7fff001fed38 = v5214;

    // 0x1426172c2: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5156;

    // 0x1426172da: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x24;
    *(uint8_t*)0x7fff001fedfe = 0x5c;
    *(uint8_t*)0x7fff001fedfd = 0x18;
    *(uint8_t*)0x7fff001fedfc = 0xd9;
    *(uint8_t*)0x7fff001fedfb = 0xe8;
    *(uint8_t*)0x7fff001fedfa = 0x19;
    *(uint8_t*)0x7fff001fedf9 = 0x8;
    *(uint64_t*)0x7fff001fedf8 = v5317;

    // 0x142617313: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5394;

    // 0x142617375: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5564;

    // 0x1426173bd: and r11d, 0x658efd
    *(bytes<0>*)<sym> = t314;

    // 0x1426173c4: cmp r9, r10
    *(bytes<0>*)<sym> = t315;

    // 0x1426173c7: adc esi, 0
    *(bytes<0>*)<sym> = t316;

    // 0x1426173cd: cmp r9, r8
    *(bytes<0>*)<sym> = t317;

    // 0x1426173d0: sbb esi, r11d
    *(bytes<0>*)<sym> = t318;

    // 0x1426173d3: add esi, 0x832c77e
    *(bytes<0>*)<sym> = t319;

    // 0x142617420: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5791;

    // 0x142617434: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5833;

    // 0x14261743f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t320;
    *(uint8_t*)0x7fff001fedd6 = t321;
    *(uint8_t*)0x7fff001fedd5 = t322;
    *(uint8_t*)0x7fff001fedd4 = t323;
    *(uint8_t*)0x7fff001fedd3 = t324;
    *(uint8_t*)0x7fff001fedd2 = t325;
    *(uint8_t*)0x7fff001fedd1 = t326;
    *(uint64_t*)0x7fff001fedd0 = v5855;

    // 0x1426174a6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v5958;

    // 0x1426174cb: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t327;
    *(uint8_t*)0x7fff001fed8e = t328;
    *(uint8_t*)0x7fff001fed8d = t329;
    *(uint8_t*)0x7fff001fed8c = t330;
    *(uint8_t*)0x7fff001fed8b = t331;
    *(uint8_t*)0x7fff001fed8a = t332;
    *(uint8_t*)0x7fff001fed89 = t333;
    *(uint64_t*)0x7fff001fed88 = v6026;

    // 0x1426174e0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6063;

    // 0x1426174f9: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v6091;

    // 0x142617531: or ebx, ecx
    *(bytes<0>*)<sym> = t334;

    // 0x142617533: cmp r9, rsi
    *(bytes<0>*)<sym> = v6144;

    // 0x142617536: adc edi, ecx
    *(bytes<0>*)<sym> = t335;

    // 0x14261753b: cmp r9, rax
    *(bytes<0>*)<sym> = v6144;

    // 0x14261753e: sbb edi, ebx
    *(bytes<0>*)<sym> = t336;

    // 0x142617552: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6220;

    // 0x142617599: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t337;
    *(uint8_t*)0x7fff001fede6 = t338;
    *(uint8_t*)0x7fff001fede5 = t339;
    *(uint8_t*)0x7fff001fede4 = t340;
    *(uint8_t*)0x7fff001fede3 = t341;
    *(uint8_t*)0x7fff001fede2 = t342;
    *(uint8_t*)0x7fff001fede1 = t343;
    *(uint64_t*)0x7fff001fede0 = v6328;

    // 0x142617678: cmp rcx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x142617684: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426176a2: mov qword ptr [rax + rcx], r14
    *(uint8_t*)0x7fff001fecff = t344;
    *(uint8_t*)0x7fff001fecfe = t345;
    *(uint8_t*)0x7fff001fecfd = t346;
    *(uint8_t*)0x7fff001fecfc = t347;
    *(uint8_t*)0x7fff001fecfb = t348;
    *(uint8_t*)0x7fff001fecfa = t349;
    *(uint8_t*)0x7fff001fecf9 = t350;
    *(uint64_t*)0x7fff001fecf8 = v6608;

    // 0x142617701: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6743;

    // 0x14261775a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t351;
    *(uint8_t*)0x7fff001fedb6 = t352;
    *(uint8_t*)0x7fff001fedb5 = t353;
    *(uint8_t*)0x7fff001fedb4 = t354;
    *(uint8_t*)0x7fff001fedb3 = t355;
    *(uint8_t*)0x7fff001fedb2 = t356;
    *(uint8_t*)0x7fff001fedb1 = t357;
    *(uint64_t*)0x7fff001fedb0 = v6847;

    // 0x142617762: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x1a692c53d;

    // 0x1426177a8: mov qword ptr [r15 + rbx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6943;

    // 0x14261786b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x65fb27f6d48e9112;

    // 0x142617879: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0x24;
    *(uint8_t*)0x7fff001fee46 = 0x5c;
    *(uint8_t*)0x7fff001fee45 = 0x18;
    *(uint8_t*)0x7fff001fee44 = 0xd9;
    *(uint8_t*)0x7fff001fee43 = 0xe8;
    *(uint8_t*)0x7fff001fee42 = 0x19;
    *(uint8_t*)0x7fff001fee41 = 0x8;
    *(uint64_t*)0x7fff001fee40 = v7194;

    // 0x142617881: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7209;

    // 0x14261788a: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t358;
    *(uint8_t*)0x7fff001fee76 = t359;
    *(uint8_t*)0x7fff001fee75 = t360;
    *(uint8_t*)0x7fff001fee74 = t361;
    *(uint8_t*)0x7fff001fee73 = t362;
    *(uint8_t*)0x7fff001fee72 = t363;
    *(uint8_t*)0x7fff001fee71 = t364;
    *(uint64_t*)0x7fff001fee70 = v7222;

    // 0x142617896: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7235;

    // 0x1426178a2: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t365;
    *(uint8_t*)0x7fff001feece = t366;
    *(uint8_t*)0x7fff001feecd = t367;
    *(uint8_t*)0x7fff001feecc = t368;
    *(uint8_t*)0x7fff001feecb = t369;
    *(uint8_t*)0x7fff001feeca = t370;
    *(uint8_t*)0x7fff001feec9 = t371;
    *(uint64_t*)0x7fff001feec8 = v7248;

    // 0x1426178ae: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7261;

    // 0x1426178ba: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t372;
    *(uint8_t*)0x7fff001fef2e = t373;
    *(uint8_t*)0x7fff001fef2d = t374;
    *(uint8_t*)0x7fff001fef2c = t375;
    *(uint8_t*)0x7fff001fef2b = t376;
    *(uint8_t*)0x7fff001fef2a = t377;
    *(uint8_t*)0x7fff001fef29 = t378;
    *(uint64_t*)0x7fff001fef28 = v7274;

    // 0x1426178c2: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x83;
    *(uint8_t*)0x7fff001fef36 = 0x2c;
    *(uint8_t*)0x7fff001fef35 = 0x77;
    *(uint8_t*)0x7fff001fef34 = 0xeb;
    *(uint8_t*)0x7fff001fef33 = 0xe4;
    *(uint8_t*)0x7fff001fef32 = 0x65;
    *(uint8_t*)0x7fff001fef31 = 0xe0;
    *(uint64_t*)0x7fff001fef30 = v6733;

    // 0x142617907: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t379;
    *(uint8_t*)0x7fff001fef46 = t380;
    *(uint8_t*)0x7fff001fef45 = t381;
    *(uint8_t*)0x7fff001fef44 = t382;
    *(uint8_t*)0x7fff001fef43 = t383;
    *(uint8_t*)0x7fff001fef42 = t384;
    *(uint8_t*)0x7fff001fef41 = t385;
    *(uint64_t*)0x7fff001fef40 = v7377;

    // 0x14261792c: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v7408;

    // 0x142617970: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7503;

    // 0x1426179ce: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t393;
    *(uint8_t*)0x7fff001fefde = t394;
    *(uint8_t*)0x7fff001fefdd = t395;
    *(uint8_t*)0x7fff001fefdc = t396;
    *(uint8_t*)0x7fff001fefdb = t397;
    *(uint8_t*)0x7fff001fefda = t398;
    *(uint8_t*)0x7fff001fefd9 = t399;
    *(uint64_t*)0x7fff001fefd8 = v7600;

    // 0x1426179e3: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7621;

    // 0x14038d907: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x14038d90c;

    // 0x14038d914: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x14038d918;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t400;
    *(uint8_t*)0x7fff001feff6 = t401;
    *(uint8_t*)0x7fff001feff5 = t402;
    *(uint8_t*)0x7fff001feff4 = t403;
    *(uint8_t*)0x7fff001feff3 = t404;
    *(uint8_t*)0x7fff001feff2 = t405;
    *(uint8_t*)0x7fff001feff1 = t406;
    *(uint64_t*)0x7fff001feff0 = v7838;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t407;
    *(uint8_t*)0x7fff001fefee = t408;
    *(uint8_t*)0x7fff001fefed = t409;
    *(uint8_t*)0x7fff001fefec = t410;
    *(uint8_t*)0x7fff001fefeb = t411;
    *(uint8_t*)0x7fff001fefea = t412;
    *(uint8_t*)0x7fff001fefe9 = t413;
    *(uint64_t*)0x7fff001fefe8 = v7846;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t414;
    *(uint8_t*)0x7fff001fefe6 = t415;
    *(uint8_t*)0x7fff001fefe5 = t416;
    *(uint8_t*)0x7fff001fefe4 = t417;
    *(uint8_t*)0x7fff001fefe3 = t418;
    *(uint8_t*)0x7fff001fefe2 = t419;
    *(uint8_t*)0x7fff001fefe1 = t420;
    *(uint64_t*)0x7fff001fefe0 = v7878;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t421;
    *(uint8_t*)0x7fff001fefde = t422;
    *(uint8_t*)0x7fff001fefdd = t423;
    *(uint8_t*)0x7fff001fefdc = t424;
    *(uint8_t*)0x7fff001fefdb = t425;
    *(uint8_t*)0x7fff001fefda = t426;
    *(uint8_t*)0x7fff001fefd9 = t427;
    *(uint64_t*)0x7fff001fefd8 = v7876;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0xb6bc8a2f05e50e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0xb6bc8a2f05e50e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0xb6bc8a2f05e50e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0xb6bc8a2f05e50e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0xb6bc8a2f05e50e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0xb6bc8a2f05e50e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0xb6bc8a2f05e50e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0xb6bc8a2f05e50e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0xb6bc8a2f05e50e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0xb6bc8a2f05e50e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0xb6bc8a2f05e50e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0xb6bc8a2f05e50e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0xb6bc8a2f05e50e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0xb6bc8a2f05e50e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0xb6bc8a2f05e50e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0xb6bc8a2f05e50e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0xb6bc8a2f05e50e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0xb6bc8a2f05e50e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0xb6bc8a2f05e50e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0xb6bc8a2f05e50e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0xb6bc8a2f05e50e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xb6bc8a2f05e50e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xb6bc8a2f05e50e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xb6bc8a2f05e50e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xb6bc8a2f05e50e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0xb6bc8a2f05e50e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0xb6bc8a2f05e50e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xb6bc8a2f05e50e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xb6bc8a2f05e50e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xb6bc8a2f05e50e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0xb6bc8a2f05e50e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0xb6bc8a2f05e50e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0xb6bc8a2f05e50e78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0xb6bc8a2f05e50e7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0xb6bc8a2f05e50e7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0xb6bc8a2f05e50e7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0xb6bc8a2f05e50e80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xb6bc8a2f05e50e82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xb6bc8a2f05e50e84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xb6bc8a2f05e50e86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xb6bc8a2f05e50e88: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xb6bc8a2f05e50e8a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xb6bc8a2f05e50e8c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;
```
