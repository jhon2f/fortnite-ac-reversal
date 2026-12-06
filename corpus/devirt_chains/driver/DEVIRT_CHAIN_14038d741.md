# Devirtualized pseudocode — chain driver_14038d741

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038d741` |
| seed | `0xdc0a78f5b6d5e845` |
| insns_emulated | `1090` |
| expected_insns | `926` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 938 |
| raw mem_writes | 1499 |
| stmts after lifting | 2437 |
| constant-only writes before fold | 1381 |
| constant-only writes after fold  | 1381 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 753 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v4179 ^ v4177)
    t2 = (v4183 * v4177)
    t3 = (v4194 >> 0x3c)
    t4 = (v4203 >> 0x20)
    t5 = (v4205 >> (zext<64>(extract<7:0>(v4196)) & 0x3f))
    t6 = (v4212 ^ v4190)
    t7 = (v4228 ^ v4226)
    t8 = (v4230 * v4226)
    t9 = (v4241 >> 0x3c)
   t10 = (v4250 >> 0x20)
   t11 = (v4252 >> (zext<64>(extract<7:0>(v4243)) & 0x3f))
   t12 = (v4219 * v4177)
   t13 = (v4259 ^ v4237)
   t14 = (v4270 * v4226)
   t15 = (v4277 ^ v4266)
   t16 = (v4290 ^ v4288)
   t17 = (v4292 * v4288)
   t18 = (v4303 >> 0x3c)
   t19 = (v4312 >> 0x20)
   t20 = (v4314 >> (zext<64>(extract<7:0>(v4305)) & 0x3f))
   t21 = (v4328 ^ v4281)
   t22 = (v4321 ^ v4299)
   t23 = (v4337 * v4288)
   t24 = (v4344 ^ v4266)
   t25 = (v4355 ^ v4348)
   t26 = (v4357 | v4330)
   t27 = concat(extract<63:8>(v4406), ((v4411 == 1) ? 0x1 : 0x0))
   t28 = (v4430 ^ v4415)
   t29 = (v4432 * v4415)
   t30 = (v4443 >> 0x3c)
   t31 = (v4454 >> 0x20)
   t32 = (v4456 >> (zext<64>(extract<7:0>(v4445)) & 0x3f))
   t33 = concat(extract<63:8>(v4406), (((v4411 == 1) ? 0x1 : 0x0) & 0x1))
   t34 = (v4463 ^ v4439)
   t35 = (v4622 * v4415)
   t36 = (v4629 ^ v4266)
   t37 = concat(0x0, ((v4655 == 1) ? 0x1 : 0x0))
   t38 = (v4701 ^ v4699)
   t39 = (v4703 * v4699)
   t40 = (v4714 >> 0x3c)
   t41 = (v4723 >> 0x20)
   t42 = (v4725 >> (zext<64>(extract<7:0>(v4716)) & 0x3f))
   t43 = zext<?>(v4740)
   t44 = zext<?>(v4743)
   t45 = (v4732 ^ v4710)
   t46 = (v4762 * v4699)
   t47 = (v4769 ^ v4266)
   t48 = (v4773 - v4780)
   t49 = (v4796 + v4788)
   t50 = (v4798 * v4744)
   t51 = (v4806 + v4780)
   t52 = (v5042 - v4810)
   t53 = (v5273 - v4810)
   t54 = (v5291 + v5283)
   t55 = (v5305 ^ v5301)
   t56 = (v5307 * v5301)
   t57 = (v5318 >> 0x3c)
   t58 = (v5327 >> 0x20)
   t59 = (v5329 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t60 = (v5336 ^ v5314)
   t61 = (v5352 ^ v5350)
   t62 = (v5354 * v5350)
   t63 = (v5365 >> 0x3c)
   t64 = (v5374 >> 0x20)
   t65 = (v5376 >> (zext<64>(extract<7:0>(v5367)) & 0x3f))
   t66 = (v5343 * v5301)
   t67 = (v5383 ^ v5361)
   t68 = (v5394 * v5350)
   t69 = (v5401 ^ v5390)
   t70 = (v5414 ^ v5412)
   t71 = (v5416 * v5412)
   t72 = (v5427 >> 0x3c)
   t73 = (v5436 >> 0x20)
   t74 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
   t75 = (v5452 ^ v5405)
   t76 = (v5445 ^ v5423)
   t77 = (v5461 * v5412)
   t78 = (v5468 ^ v5390)
   t79 = (v5479 ^ v5472)
   t80 = (v5481 | v5454)
   t81 = (v5497 ^ v5495)
   t82 = (v5499 * v5495)
   t83 = (v5510 >> 0x3c)
   t84 = (v5519 >> 0x20)
   t85 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
   t86 = (v5528 ^ v5506)
   t87 = (v5535 * v5495)
   t88 = (v5542 ^ v5390)
   t89 = (v5553 ^ v5546)
   t90 = (v5587 - v5579)
   t91 = (v5555 | v5488)
   t92 = concat(0x0, ((v5626 == 1) ? 0x1 : 0x0))
   t93 = (v5303 ^ v5709)
   t94 = (v5711 * v5709)
   t95 = (v5722 >> 0x3c)
   t96 = (v5731 >> 0x20)
   t97 = (v5733 >> (zext<64>(extract<7:0>(v5724)) & 0x3f))
   t98 = (v5740 ^ v5718)
   t99 = (v5747 * v5709)
  t100 = (v5754 ^ v5390)
  t101 = (v5758 - v4810)
  t102 = (v5797 + v5789)
  t103 = (v5579 + v4470)
  t104 = (v5815 + v5827)
  t105 = zext<?>(v5860)
  t106 = zext<?>(v5863)
  t107 = zext<?>(v5871)
  t108 = zext<?>(v5874)
  t109 = zext<?>(v5882)
  t110 = zext<?>(v5891)
  t111 = zext<?>(v5894)
  t112 = zext<?>(v5902)
  t113 = zext<?>(v5911)
  t114 = zext<?>(v5914)
  t115 = zext<?>(v5923)
  t116 = (v5931 >> 0x17)
  t117 = zext<?>(v5940)
  t118 = zext<?>(v5943)
  t119 = (v5951 >> 0x16)
  t120 = zext<?>(v5960)
  t121 = concat(0x0, (((~(v5977) & ~(v5981)) == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v5993)
  t123 = zext<?>(v6004)
  t124 = zext<?>(v6013)
  t125 = (v6014 << 0x17)
  t126 = (v5924 | v6024)
  t127 = zext<?>(v6038)
  t128 = (v6046 >> 0x2e)
  t129 = (v6055 >> 0x2d)
  t130 = zext<?>(v6064)
  t131 = zext<?>(v6072)
  t132 = zext<?>(v6080)
  t133 = zext<?>(v6089)
  t134 = concat(0x0, ((v6110 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v6114)
  t136 = concat(0x0, (((~(v6131) & ~(v6135)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v6139)
  t138 = zext<?>(v6147)
  t139 = zext<?>(v6164)
  t140 = zext<?>(v6173)
  t141 = zext<?>(v6182)
  t142 = (v6183 << 0x2e)
  t143 = (v6031 & v6198)
  t144 = (v6200 | v6191)
  t145 = (v6214 | v4389)
  t146 = (v6223 & v5858)
  t147 = (v6225 + v6225)
  t148 = (v5858 + v6240)
  t149 = (v6242 - v6232)
  t150 = (v6254 - v6207)
  t151 = (v6244 & v6270)
  t152 = (v6279 >> 0x27)
  t153 = (v6288 >> 0x26)
  t154 = zext<?>(v6297)
  t155 = zext<?>(v6313)
  t156 = (v6246 & v6270)
  t157 = zext<?>(v6337)
  t158 = zext<?>(v6346)
  t159 = (v6347 << 0x27)
  t160 = (v6355 | v6322)
  t161 = (v6362 - v6207)
  t162 = (v6388 * v6216)
  t163 = (v6386 + v6417)
  t164 = (v6398 - v6417)
  t165 = (v6495 - v6493)
  t166 = (v6512 * v6497)
  t167 = (v6216 * v6527)
  t168 = -(v6535)
  t169 = (v6527 - v6535)
  t170 = (v6519 + v6493)
  t171 = zext<?>(v6769)
  t172 = -(v6770)
  t173 = (v6784 + v6770)
  t174 = (v6796 - v6798)
  t175 = -(v6493)
  t176 = (v6883 * v6891)
  t177 = (v6899 - v6893)
  t178 = (v6881 + v6919)
  t179 = -(v6919)
  t180 = (v7207 - v7200)
  t181 = (v7243 * v6891)
  t182 = (v7235 + v7259)
  t183 = (v7251 - v7259)
  t184 = (v7478 * v6891)
  t185 = -(v7486)
  t186 = (v7498 + v7490)
  t187 = (v7520 + v7512)
  t188 = (v7534 + v7486)
  t189 = (v7566 + v7558)
  t190 = (v7568 + v7043)
  t191 = (v7762 * v7760)
  t192 = (v7768 >> 0x20)
  t193 = (v7777 >> 0x3c)
  t194 = (v7786 >> (zext<64>(extract<7:0>(v7779)) & 0x3f))
  t195 = (v7788 ^ v7764)
  t196 = (v7803 * v7760)
  t197 = (v7810 ^ v7758)
  t198 = (v7770 >> (zext<64>(extract<7:0>(v7779)) & 0x3f))
  t199 = (v7821 ^ v7764)
  t200 = (v7828 * v7760)
  t201 = (v7835 ^ v7758)
  t202 = (v7846 * v7839)
  t203 = (v7852 ^ v7848)
  t204 = (v7878 * v7814)
  t205 = -(v7880)
  t206 = (v7911 * v7839)
  t207 = (v7917 ^ v7913)
  t208 = (v7926 * v7814)
  t209 = -(v7928)
  t210 = (v7854 + v7668)
  t211 = (v7963 * v7839)
  t212 = (v7969 ^ v7965)
  t213 = concat(extract<63:8>(v7978), 0x0)
  t214 = concat(extract<63:8>(v7978), 0x8)
  t215 = extract<63:56>(v2048)
  t216 = extract<55:48>(v2048)
  t217 = extract<47:40>(v2048)
  t218 = extract<39:32>(v2048)
  t219 = extract<31:24>(v2048)
  t220 = extract<23:16>(v2048)
  t221 = extract<15:8>(v2048)
  t222 = extract<63:56>(v2050)
  t223 = extract<55:48>(v2050)
  t224 = extract<47:40>(v2050)
  t225 = extract<39:32>(v2050)
  t226 = extract<31:24>(v2050)
  t227 = extract<23:16>(v2050)
  t228 = extract<15:8>(v2050)
  t229 = extract<63:56>(v2054)
  t230 = extract<55:48>(v2054)
  t231 = extract<47:40>(v2054)
  t232 = extract<39:32>(v2054)
  t233 = extract<31:24>(v2054)
  t234 = extract<23:16>(v2054)
  t235 = extract<15:8>(v2054)
  t236 = extract<63:56>(v2058)
  t237 = extract<55:48>(v2058)
  t238 = extract<47:40>(v2058)
  t239 = extract<39:32>(v2058)
  t240 = extract<31:24>(v2058)
  t241 = extract<23:16>(v2058)
  t242 = extract<15:8>(v2058)
  t243 = extract<63:56>(v2056)
  t244 = extract<55:48>(v2056)
  t245 = extract<47:40>(v2056)
  t246 = extract<39:32>(v2056)
  t247 = extract<31:24>(v2056)
  t248 = extract<23:16>(v2056)
  t249 = extract<15:8>(v2056)
  t250 = extract<63:56>(v2051)
  t251 = extract<55:48>(v2051)
  t252 = extract<47:40>(v2051)
  t253 = extract<39:32>(v2051)
  t254 = extract<31:24>(v2051)
  t255 = extract<23:16>(v2051)
  t256 = extract<15:8>(v2051)
  t257 = extract<63:56>(v2053)
  t258 = extract<55:48>(v2053)
  t259 = extract<47:40>(v2053)
  t260 = extract<39:32>(v2053)
  t261 = extract<31:24>(v2053)
  t262 = extract<23:16>(v2053)
  t263 = extract<15:8>(v2053)
  t264 = extract<63:56>(v2055)
  t265 = extract<55:48>(v2055)
  t266 = extract<47:40>(v2055)
  t267 = extract<39:32>(v2055)
  t268 = extract<31:24>(v2055)
  t269 = extract<23:16>(v2055)
  t270 = extract<15:8>(v2055)
  t271 = extract<63:56>(v2057)
  t272 = extract<55:48>(v2057)
  t273 = extract<47:40>(v2057)
  t274 = extract<39:32>(v2057)
  t275 = extract<31:24>(v2057)
  t276 = extract<23:16>(v2057)
  t277 = extract<15:8>(v2057)
  t278 = extract<63:56>(v2403)
  t279 = extract<55:48>(v2403)
  t280 = extract<47:40>(v2403)
  t281 = extract<39:32>(v2403)
  t282 = extract<31:24>(v2403)
  t283 = extract<23:16>(v2403)
  t284 = extract<15:8>(v2403)
  t285 = extract<63:56>(v2059)
  t286 = extract<55:48>(v2059)
  t287 = extract<47:40>(v2059)
  t288 = extract<39:32>(v2059)
  t289 = extract<31:24>(v2059)
  t290 = extract<23:16>(v2059)
  t291 = extract<15:8>(v2059)
  t292 = extract<63:56>(v2049)
  t293 = extract<55:48>(v2049)
  t294 = extract<47:40>(v2049)
  t295 = extract<39:32>(v2049)
  t296 = extract<31:24>(v2049)
  t297 = extract<23:16>(v2049)
  t298 = extract<15:8>(v2049)
  t299 = extract<63:56>(v4181)
  t300 = extract<55:48>(v4181)
  t301 = extract<47:40>(v4181)
  t302 = extract<39:32>(v4181)
  t303 = extract<31:24>(v4181)
  t304 = extract<23:16>(v4181)
  t305 = extract<15:8>(v4181)
  t306 = extract<63:56>(v4483)
  t307 = extract<55:48>(v4483)
  t308 = extract<47:40>(v4483)
  t309 = extract<39:32>(v4483)
  t310 = extract<31:24>(v4483)
  t311 = extract<23:16>(v4483)
  t312 = extract<15:8>(v4483)
  t313 = extract<63:56>(v4496)
  t314 = extract<55:48>(v4496)
  t315 = extract<47:40>(v4496)
  t316 = extract<39:32>(v4496)
  t317 = extract<31:24>(v4496)
  t318 = extract<23:16>(v4496)
  t319 = extract<15:8>(v4496)
  t320 = extract<63:56>(v4522)
  t321 = extract<55:48>(v4522)
  t322 = extract<47:40>(v4522)
  t323 = extract<39:32>(v4522)
  t324 = extract<31:24>(v4522)
  t325 = extract<23:16>(v4522)
  t326 = extract<15:8>(v4522)
  t327 = extract<63:56>(v4535)
  t328 = extract<55:48>(v4535)
  t329 = extract<47:40>(v4535)
  t330 = extract<39:32>(v4535)
  t331 = extract<31:24>(v4535)
  t332 = extract<23:16>(v4535)
  t333 = extract<15:8>(v4535)
  t334 = extract<63:56>(v4548)
  t335 = extract<55:48>(v4548)
  t336 = extract<47:40>(v4548)
  t337 = extract<39:32>(v4548)
  t338 = extract<31:24>(v4548)
  t339 = extract<23:16>(v4548)
  t340 = extract<15:8>(v4548)
  t341 = extract<63:56>(v4561)
  t342 = extract<55:48>(v4561)
  t343 = extract<47:40>(v4561)
  t344 = extract<39:32>(v4561)
  t345 = extract<31:24>(v4561)
  t346 = extract<23:16>(v4561)
  t347 = extract<15:8>(v4561)
  t348 = extract<63:56>(v4574)
  t349 = extract<55:48>(v4574)
  t350 = extract<47:40>(v4574)
  t351 = extract<39:32>(v4574)
  t352 = extract<31:24>(v4574)
  t353 = extract<23:16>(v4574)
  t354 = extract<15:8>(v4574)
  t355 = (v4633 - v4640)
  t356 = (((v4411 == 1) ? 0x1 : 0x0) & 0x1)
  t357 = zext<?>(v4739)
  t358 = (extract<31:0>(v4697) & v4740)
  t359 = extract<63:56>(v4744)
  t360 = extract<55:48>(v4744)
  t361 = extract<47:40>(v4744)
  t362 = extract<39:32>(v4744)
  t363 = extract<31:24>(v4743)
  t364 = extract<23:16>(v4743)
  t365 = extract<15:8>(v4743)
  t366 = extract<63:56>(v5837)
  t367 = extract<55:48>(v5837)
  t368 = extract<47:40>(v5837)
  t369 = extract<39:32>(v5837)
  t370 = extract<31:24>(v5837)
  t371 = extract<23:16>(v5837)
  t372 = extract<15:8>(v5837)
  t373 = extract<31:0>(v5858)
  t374 = (v5860 & 0x7fffff)
  t375 = (v5871 & 0x3e28dd)
  t376 = (v5874 + v5874)
  t377 = extract<31:0>((0x7e28dd + v5858))
  t378 = (v5891 & 0x7fffff)
  t379 = -(v5882)
  t380 = extract<31:0>((v5858 + v5903))
  t381 = (v5911 + 0x7e28dd)
  t382 = (v5914 & 0x7fffff)
  t383 = extract<31:0>(v5933)
  t384 = (v5940 & 0x7fffff)
  t385 = (extract<31:0>(v5953) & 0x5da2b1)
  t386 = (v5923 - v5894)
  t387 = (v5894 - v5863)
  t388 = ((extract<31:0>(v5933) + 0x6ed158) + zext<?>(v5987))
  t389 = (v5993 - v5960)
  t390 = (v6004 - extract<31:0>(v5983))
  t391 = (v6013 & 0x7fffff)
  t392 = (extract<31:0>(v6057) & 0x3c227)
  t393 = (v5993 & 0x7fffff)
  t394 = (v5960 + extract<31:0>(v5983))
  t395 = -(v6080)
  t396 = (v6089 & 0x7fffff)
  t397 = (extract<31:0>(v6112) & extract<31:0>(v5983))
  t398 = (v6038 - v6072)
  t399 = (extract<31:0>(v6137) | v6114)
  t400 = (v6139 + v6064)
  t401 = (v6072 - v5943)
  t402 = (extract<31:0>(v6048) + zext<?>(v6158))
  t403 = (v6164 - v6147)
  t404 = (v6173 + 0x3e113)
  t405 = (extract<31:0>(v6290) & 0x21ed65)
  t406 = (v6272 - v6240)
  t407 = (extract<31:0>(v6281) + zext<?>(v6307))
  t408 = (v6272 - v6322)
  t409 = (v6313 - (v6297 + zext<?>(v6331)))
  t410 = (v6337 + 0x110f6b2)
  t411 = extract<63:56>(v6216)
  t412 = extract<55:48>(v6216)
  t413 = extract<47:40>(v6216)
  t414 = extract<39:32>(v6216)
  t415 = extract<31:24>(v6216)
  t416 = extract<23:16>(v6216)
  t417 = extract<15:8>(v6216)
  t418 = extract<63:56>(v6474)
  t419 = extract<55:48>(v6474)
  t420 = extract<47:40>(v6474)
  t421 = extract<39:32>(v6474)
  t422 = extract<31:24>(v6474)
  t423 = extract<23:16>(v6474)
  t424 = extract<15:8>(v6474)
  t425 = extract<63:56>(v6699)
  t426 = extract<55:48>(v6699)
  t427 = extract<47:40>(v6699)
  t428 = extract<39:32>(v6699)
  t429 = extract<31:24>(v6699)
  t430 = extract<23:16>(v6699)
  t431 = extract<15:8>(v6699)
  t432 = extract<63:56>(v6732)
  t433 = extract<55:48>(v6732)
  t434 = extract<47:40>(v6732)
  t435 = extract<39:32>(v6732)
  t436 = extract<31:24>(v6732)
  t437 = extract<23:16>(v6732)
  t438 = extract<15:8>(v6732)
  t439 = (extract<31:0>(v6493) * 0x61df42a1)
  t440 = extract<63:56>(v6825)
  t441 = extract<55:48>(v6825)
  t442 = extract<47:40>(v6825)
  t443 = extract<39:32>(v6825)
  t444 = extract<31:24>(v6825)
  t445 = extract<23:16>(v6825)
  t446 = extract<15:8>(v6825)
  t447 = extract<63:56>(v6860)
  t448 = extract<55:48>(v6860)
  t449 = extract<47:40>(v6860)
  t450 = extract<39:32>(v6860)
  t451 = extract<31:24>(v6860)
  t452 = extract<23:16>(v6860)
  t453 = extract<15:8>(v6860)
  t454 = extract<63:56>(v7043)
  t455 = extract<55:48>(v7043)
  t456 = extract<47:40>(v7043)
  t457 = extract<39:32>(v7043)
  t458 = extract<31:24>(v7043)
  t459 = extract<23:16>(v7043)
  t460 = extract<15:8>(v7043)
  t461 = extract<63:56>(v7056)
  t462 = extract<55:48>(v7056)
  t463 = extract<47:40>(v7056)
  t464 = extract<39:32>(v7056)
  t465 = extract<31:24>(v7056)
  t466 = extract<23:16>(v7056)
  t467 = extract<15:8>(v7056)
  t468 = extract<63:56>(v6632)
  t469 = extract<55:48>(v6632)
  t470 = extract<47:40>(v6632)
  t471 = extract<39:32>(v6632)
  t472 = extract<31:24>(v6632)
  t473 = extract<23:16>(v6632)
  t474 = extract<15:8>(v6632)
  t475 = extract<63:56>(v6611)
  t476 = extract<55:48>(v6611)
  t477 = extract<47:40>(v6611)
  t478 = extract<39:32>(v6611)
  t479 = extract<31:24>(v6611)
  t480 = extract<23:16>(v6611)
  t481 = extract<15:8>(v6611)
  t482 = extract<63:56>(v7091)
  t483 = extract<55:48>(v7091)
  t484 = extract<47:40>(v7091)
  t485 = extract<39:32>(v7091)
  t486 = extract<31:24>(v7091)
  t487 = extract<23:16>(v7091)
  t488 = extract<15:8>(v7091)
  t489 = extract<63:56>(v7104)
  t490 = extract<55:48>(v7104)
  t491 = extract<47:40>(v7104)
  t492 = extract<39:32>(v7104)
  t493 = extract<31:24>(v7104)
  t494 = extract<23:16>(v7104)
  t495 = extract<15:8>(v7104)
  t496 = extract<63:56>(v6788)
  t497 = extract<55:48>(v6788)
  t498 = extract<47:40>(v6788)
  t499 = extract<39:32>(v6788)
  t500 = extract<31:24>(v6788)
  t501 = extract<23:16>(v6788)
  t502 = extract<15:8>(v6788)
  t503 = extract<63:56>(v7139)
  t504 = extract<55:48>(v7139)
  t505 = extract<47:40>(v7139)
  t506 = extract<39:32>(v7139)
  t507 = extract<31:24>(v7139)
  t508 = extract<23:16>(v7139)
  t509 = extract<15:8>(v7139)
  t510 = extract<63:56>(v7152)
  t511 = extract<55:48>(v7152)
  t512 = extract<47:40>(v7152)
  t513 = extract<39:32>(v7152)
  t514 = extract<31:24>(v7152)
  t515 = extract<23:16>(v7152)
  t516 = extract<15:8>(v7152)
  t517 = extract<63:56>(v6947)
  t518 = extract<55:48>(v6947)
  t519 = extract<47:40>(v6947)
  t520 = extract<39:32>(v6947)
  t521 = extract<31:24>(v6947)
  t522 = extract<23:16>(v6947)
  t523 = extract<15:8>(v6947)
  t524 = extract<63:56>(v7283)
  t525 = extract<55:48>(v7283)
  t526 = extract<47:40>(v7283)
  t527 = extract<39:32>(v7283)
  t528 = extract<31:24>(v7283)
  t529 = extract<23:16>(v7283)
  t530 = extract<15:8>(v7283)
  t531 = extract<63:56>(v7648)
  t532 = extract<55:48>(v7648)
  t533 = extract<47:40>(v7648)
  t534 = extract<39:32>(v7648)
  t535 = extract<31:24>(v7648)
  t536 = extract<23:16>(v7648)
  t537 = extract<15:8>(v7648)
  t538 = extract<63:56>(v7624)
  t539 = extract<55:48>(v7624)
  t540 = extract<47:40>(v7624)
  t541 = extract<39:32>(v7624)
  t542 = extract<31:24>(v7624)
  t543 = extract<23:16>(v7624)
  t544 = extract<15:8>(v7624)
  t545 = extract<63:56>(v7632)
  t546 = extract<55:48>(v7632)
  t547 = extract<47:40>(v7632)
  t548 = extract<39:32>(v7632)
  t549 = extract<31:24>(v7632)
  t550 = extract<23:16>(v7632)
  t551 = extract<15:8>(v7632)
  t552 = extract<63:56>(v7664)
  t553 = extract<55:48>(v7664)
  t554 = extract<47:40>(v7664)
  t555 = extract<39:32>(v7664)
  t556 = extract<31:24>(v7664)
  t557 = extract<23:16>(v7664)
  t558 = extract<15:8>(v7664)
  t559 = extract<63:56>(v7662)
  t560 = extract<55:48>(v7662)
  t561 = extract<47:40>(v7662)
  t562 = extract<39:32>(v7662)
  t563 = extract<31:24>(v7662)
  t564 = extract<23:16>(v7662)
  t565 = extract<15:8>(v7662)
  t566 = extract<63:56>(-(v7919))
  t567 = extract<55:48>(-(v7919))
  t568 = extract<47:40>(-(v7919))
  t569 = extract<39:32>(-(v7919))
  t570 = extract<31:24>(-(v7919))
  t571 = extract<23:16>(-(v7919))
  t572 = extract<15:8>(-(v7919))
  t573 = -(v7919)
  t574 = (v7978 - 0x40)
  t575 = (v7978 - 0x320)
  t576 = extract<63:56>(v7959)
  t577 = extract<55:48>(v7959)
  t578 = extract<47:40>(v7959)
  t579 = extract<39:32>(v7959)
  t580 = extract<31:24>(v7959)
  t581 = extract<23:16>(v7959)
  t582 = extract<15:8>(v7959)
  t583 = extract<63:56>(v7978)
  t584 = extract<55:48>(v7978)
  t585 = extract<47:40>(v7978)
  t586 = extract<39:32>(v7978)
  t587 = extract<31:24>(v7978)
  t588 = extract<23:16>(v7978)
  t589 = extract<15:8>(v7978)
  t590 = extract<63:56>(v7986)
  t591 = extract<55:48>(v7986)
  t592 = extract<47:40>(v7986)
  t593 = extract<39:32>(v7986)
  t594 = extract<31:24>(v7986)
  t595 = extract<23:16>(v7986)
  t596 = extract<15:8>(v7986)
  t597 = extract<63:56>(v8007)
  t598 = extract<55:48>(v8007)
  t599 = extract<47:40>(v8007)
  t600 = extract<39:32>(v8007)
  t601 = extract<31:24>(v8007)
  t602 = extract<23:16>(v8007)
  t603 = extract<15:8>(v8007)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e7b05e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a20675: mov rbp, rsp
    rbp = v2783;

    // 0x142a20686: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x142a2068e: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x142a206d3: imul rax, rsi
    rax = v2867;

    // 0x142a20700: mov r13, r8
    r13 = v2921;

    // 0x142a2071b: mov rdi, r8
    rdi = v2927;

    // 0x142a20725: mov r15, r8
    r15 = v2927;

    // 0x142a20728: mov r14, r8
    r14 = v2927;

    // 0x142a20765: mov rcx, r13
    rcx = v2923;

    // 0x142a20796: sub r8, rdx
    r8 = v3094;

    // 0x142a20799: add rbx, rdx
    rbx = v3110;

    // 0x142a207a4: add rbx, r8
    rbx = v3126;

    // 0x142a207d5: imul r8, rsi
    r8 = v3196;

    // 0x142a207e9: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2673;

    // 0x142a207f0: mov r10, qword ptr [rsi + 0xc0]
    r10 = v2390;

    // 0x142a20828: add rdx, r9
    rdx = v3284;

    // 0x142a2085a: mov rdx, r12
    rdx = v3076;

    // 0x142a20863: imul rdx, rax
    rdx = v3380;

    // 0x142a2088a: mov rdx, r12
    rdx = v3076;

    // 0x142a20890: imul rdx, rax
    rdx = v3459;

    // 0x142a208b1: mov rcx, r12
    rcx = v3076;

    // 0x142a208b7: imul rcx, rax
    rcx = v3525;

    // 0x142a208db: mov r8, r12
    r8 = v3076;

    // 0x142a208e1: imul r8, rax
    r8 = v3602;

    // 0x142a20916: mov r10, r12
    r10 = v3076;

    // 0x142a2091c: imul r10, rax
    r10 = v3699;

    // 0x142a2093c: imul r12, rax
    r12 = v3763;

    // 0x142a20944: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2406;

    // 0x142a20955: mov r8, rcx
    r8 = v3786;

    // 0x142a20958: mov r15, rcx
    r15 = v3786;

    // 0x142a2095b: xor r8, rax
    r8 = v3788;

    // 0x142a20962: mov rcx, r8
    rcx = v3801;

    // 0x142a20969: mov rdi, r8
    rdi = v3801;

    // 0x142a20970: shr rdi, cl
    rdi = v3816;

    // 0x142a2097d: mov r14, r15
    r14 = v3792;

    // 0x142a20980: xor r14, r10
    r14 = v3830;

    // 0x142a20987: mov rcx, r14
    rcx = v3841;

    // 0x142a2098e: mov rdx, r14
    rdx = v3841;

    // 0x142a209b0: mov r10, r15
    r10 = v3792;

    // 0x142a209b3: xor r10, r8
    r10 = v3892;

    // 0x142a209ba: mov rcx, r10
    rcx = v3903;

    // 0x142a209c1: mov rax, r10
    rax = v3903;

    // 0x142a209df: mov r10, r15
    r10 = v3792;

    // 0x142a209e9: xor r10, r8
    r10 = v3950;

    // 0x142a209f0: mov rcx, r10
    rcx = v3972;

    // 0x142a209f7: mov r14, r10
    r14 = v3972;

    // 0x142a20a4e: mov r14, r15
    r14 = v3792;

    // 0x142a20a51: xor r14, r10
    r14 = v4081;

    // 0x142a20a58: mov rcx, r14
    rcx = v4092;

    // 0x142a20a5f: mov r15, r14
    r15 = v4092;

    // 0x142a20a8a: mov rdx, rcx
    rdx = v4153;

    // 0x142a20a94: mov rcx, qword ptr [rsi + 0x158]
    rcx = v2059;

    // 0x142a20a9b: mov r12, rsi
    r12 = v3225;

    // 0x142a20aa8: mov r10, rcx
    r10 = v4173;

    // 0x142a20aab: mov r13, rcx
    r13 = v4173;

    // 0x142a20aae: xor r10, rax
    r10 = t1;

    // 0x142a20ab1: imul r10, rax
    r10 = t2;

    // 0x142a20ab5: mov rcx, r10
    rcx = v4190;

    // 0x142a20ab8: shr rcx, 0x3c
    rcx = t3;

    // 0x142a20abc: mov rdi, r10
    rdi = v4190;

    // 0x142a20abf: shr rdi, 0x20
    rdi = t4;

    // 0x142a20ac3: shr rdi, cl
    rdi = t5;

    // 0x142a20ac6: xor rdi, r10
    rdi = t6;

    // 0x142a20ad3: mov r15, r13
    r15 = v4181;

    // 0x142a20ad6: xor r15, r14
    r15 = t7;

    // 0x142a20ad9: imul r15, r14
    r15 = t8;

    // 0x142a20add: mov rcx, r15
    rcx = v4237;

    // 0x142a20ae0: shr rcx, 0x3c
    rcx = t9;

    // 0x142a20ae4: mov r10, r15
    r10 = v4237;

    // 0x142a20ae7: shr r10, 0x20
    r10 = t10;

    // 0x142a20aeb: shr r10, cl
    r10 = t11;

    // 0x142a20aee: imul rdi, rax
    rdi = t12;

    // 0x142a20af2: xor r10, r15
    r10 = t13;

    // 0x142a20af5: imul r10, r14
    r10 = t14;

    // 0x142a20af9: xor r10, rdi
    r10 = t15;

    // 0x142a20b06: mov r14, r13
    r14 = v4181;

    // 0x142a20b09: xor r14, rax
    r14 = t16;

    // 0x142a20b0c: imul r14, rax
    r14 = t17;

    // 0x142a20b10: mov rcx, r14
    rcx = v4299;

    // 0x142a20b13: shr rcx, 0x3c
    rcx = t18;

    // 0x142a20b17: mov r15, r14
    r15 = v4299;

    // 0x142a20b1a: shr r15, 0x20
    r15 = t19;

    // 0x142a20b1e: shr r15, cl
    r15 = t20;

    // 0x142a20b2b: xor rcx, r10
    rcx = t21;

    // 0x142a20b2e: xor r15, r14
    r15 = t22;

    // 0x142a20b31: imul r15, rax
    r15 = t23;

    // 0x142a20b35: xor r15, rdi
    r15 = t24;

    // 0x142a20b42: xor r10, r15
    r10 = t25;

    // 0x142a20b49: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2846;

    // 0x142a20b5e: sub rdx, r8
    rdx = v4379;

    // 0x142a20b6c: imul rdx, rax
    rdx = v4381;

    // 0x142a20b70: or r10, rcx
    r10 = t26;

    // 0x142a20b73: sete r10b
    r10 = t27;

    // 0x142a20b81: mov r14, r13
    r14 = v4181;

    // 0x142a20b8b: mov rax, r13
    rax = v4181;

    // 0x142a20b8e: xor rax, r15
    rax = t28;

    // 0x142a20b91: imul rax, r15
    rax = t29;

    // 0x142a20b95: mov rcx, rax
    rcx = v4439;

    // 0x142a20b98: shr rcx, 0x3c
    rcx = t30;

    // 0x142a20b9c: mov r13, r12
    r13 = v4175;

    // 0x142a20b9f: mov r12, rax
    r12 = v4439;

    // 0x142a20ba2: shr r12, 0x20
    r12 = t31;

    // 0x142a20ba6: shr r12, cl
    r12 = t32;

    // 0x142a20ba9: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x142a20bb4: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x142a20bbc: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x142a20bd2: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x142a20bdd: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x142a20beb: mov rcx, qword ptr [r13 + 0x100]
    rcx = v2055;

    // 0x142a20bf9: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x142a20c07: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x142a20c15: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x142a20c2d: mov r9, qword ptr [rbp - 0x10]
    r9 = v3296;

    // 0x142a20c35: and r10b, sil
    r10 = t33;

    // 0x142a20c38: xor r12, rax
    r12 = t34;

    // 0x142a20c3b: imul r12, r15
    r12 = t35;

    // 0x142a20c3f: xor r12, rdi
    r12 = t36;

    // 0x142a20c51: mov rax, qword ptr [rbp - 0x20]
    rax = v3351;

    // 0x142a20c55: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3390;

    // 0x142a20c64: mov rax, qword ptr [rbp - 0x68]
    rax = v3439;

    // 0x142a20c68: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3467;

    // 0x142a20c77: mov rax, qword ptr [rbp - 0x40]
    rax = v3533;

    // 0x142a20c7f: sete cl
    rcx = t37;

    // 0x142a20c82: mov rbx, rcx
    rbx = v4695;

    // 0x142a20c8f: mov rsi, r14
    rsi = v4417;

    // 0x142a20c92: xor rsi, rax
    rsi = t38;

    // 0x142a20c95: imul rsi, rax
    rsi = t39;

    // 0x142a20c99: mov rcx, rsi
    rcx = v4710;

    // 0x142a20c9c: shr rcx, 0x3c
    rcx = t40;

    // 0x142a20ca0: mov r9, rsi
    r9 = v4710;

    // 0x142a20ca3: shr r9, 0x20
    r9 = t41;

    // 0x142a20ca7: shr r9, cl
    r9 = t42;

    // 0x142a20caa: movzx ecx, r10b
    rcx = t43;

    // 0x142a20cae: and ebx, ecx
    rbx = t44;

    // 0x142a20cb4: xor r9, rsi
    r9 = t45;

    // 0x142a20cb7: imul r9, rax
    r9 = t46;

    // 0x142a20cbb: xor r9, rdi
    r9 = t47;

    // 0x142a20cbe: add rdx, r8
    rdx = v4402;

    // 0x142a20cc1: sub r9, rdx
    r9 = t48;

    // 0x142a20cce: add rdi, r9
    rdi = t49;

    // 0x142a20cd1: imul rdi, rbx
    rdi = t50;

    // 0x142a20cd5: add rdi, rdx
    rdi = t51;

    // 0x142a20ce2: mov r10, r11
    r10 = v4693;

    // 0x142a20ce5: mov rax, r11
    rax = v4693;

    // 0x142a20ce8: xor rax, rsi
    rax = v4818;

    // 0x142a20cef: mov rcx, rax
    rcx = v4831;

    // 0x142a20cf6: mov rdx, rax
    rdx = v4831;

    // 0x142a20d0d: mov r9, r11
    r9 = v4693;

    // 0x142a20d10: xor r9, r8
    r9 = v4867;

    // 0x142a20d17: mov rcx, r9
    rcx = v4878;

    // 0x142a20d1e: mov rax, r9
    rax = v4878;

    // 0x142a20d40: mov r8, r11
    r8 = v4693;

    // 0x142a20d43: xor r8, rsi
    r8 = v4929;

    // 0x142a20d4a: mov rcx, r8
    rcx = v4940;

    // 0x142a20d51: mov r9, r8
    r9 = v4940;

    // 0x142a20d68: mov rbx, rcx
    rbx = v4971;

    // 0x142a20d8a: mov r14, qword ptr [rbp - 0x38]
    r14 = v2818;

    // 0x142a20d91: mov r11, qword ptr [rbp - 0x28]
    r11 = v2923;

    // 0x142a20da2: sub r8, rdi
    r8 = t52;

    // 0x142a20db0: mov rcx, rbx
    rcx = v4978;

    // 0x142a20dc3: mov r9, r10
    r9 = v4820;

    // 0x142a20dc6: mov rbx, r10
    rbx = v4820;

    // 0x142a20dd0: xor r9, rsi
    r9 = v5080;

    // 0x142a20dd7: mov rcx, r9
    rcx = v5104;

    // 0x142a20dde: mov r10, r9
    r10 = v5104;

    // 0x142a20e17: mov r12, rsi
    r12 = v5184;

    // 0x142a20e28: mov rsi, rbx
    rsi = v5084;

    // 0x142a20e2b: xor rsi, rdx
    rsi = v5204;

    // 0x142a20e32: mov rcx, rsi
    rcx = v5215;

    // 0x142a20e39: mov r9, rsi
    r9 = v5215;

    // 0x142a20e51: mov rax, r9
    rax = v5255;

    // 0x142a20e54: sub rax, rdi
    rax = t53;

    // 0x142a20e57: sub rax, r8
    rax = v5275;

    // 0x142a20e64: add rsi, rax
    rsi = t54;

    // 0x142a20e71: mov r15, qword ptr [rbp - 0x30]
    r15 = v4483;

    // 0x142a20e75: mov r9, r15
    r9 = v5303;

    // 0x142a20e78: xor r9, rdx
    r9 = t55;

    // 0x142a20e7b: imul r9, rdx
    r9 = t56;

    // 0x142a20e7f: mov rcx, r9
    rcx = v5314;

    // 0x142a20e82: shr rcx, 0x3c
    rcx = t57;

    // 0x142a20e86: mov rax, r9
    rax = v5314;

    // 0x142a20e89: shr rax, 0x20
    rax = t58;

    // 0x142a20e8d: shr rax, cl
    rax = t59;

    // 0x142a20e90: xor rax, r9
    rax = t60;

    // 0x142a20e9d: mov r11, r15
    r11 = v5303;

    // 0x142a20ea0: xor r11, r10
    r11 = t61;

    // 0x142a20ea3: imul r11, r10
    r11 = t62;

    // 0x142a20ea7: mov rcx, r11
    rcx = v5361;

    // 0x142a20eaa: shr rcx, 0x3c
    rcx = t63;

    // 0x142a20eae: mov r9, r11
    r9 = v5361;

    // 0x142a20eb1: shr r9, 0x20
    r9 = t64;

    // 0x142a20eb5: shr r9, cl
    r9 = t65;

    // 0x142a20eb8: imul rax, rdx
    rax = t66;

    // 0x142a20ebc: xor r9, r11
    r9 = t67;

    // 0x142a20ebf: imul r9, r10
    r9 = t68;

    // 0x142a20ec3: xor r9, rax
    r9 = t69;

    // 0x142a20ed0: mov r10, r15
    r10 = v5303;

    // 0x142a20ed3: xor r10, rdx
    r10 = t70;

    // 0x142a20ed6: imul r10, rdx
    r10 = t71;

    // 0x142a20eda: mov rcx, r10
    rcx = v5423;

    // 0x142a20edd: shr rcx, 0x3c
    rcx = t72;

    // 0x142a20ee1: mov r11, r10
    r11 = v5423;

    // 0x142a20ee4: shr r11, 0x20
    r11 = t73;

    // 0x142a20ee8: shr r11, cl
    r11 = t74;

    // 0x142a20ef5: xor rcx, r9
    rcx = t75;

    // 0x142a20ef8: xor r11, r10
    r11 = t76;

    // 0x142a20efb: imul r11, rdx
    r11 = t77;

    // 0x142a20eff: xor r11, rax
    r11 = t78;

    // 0x142a20f0c: xor r9, r11
    r9 = t79;

    // 0x142a20f0f: or r9, rcx
    r9 = t80;

    // 0x142a20f1c: mov r10, r15
    r10 = v5303;

    // 0x142a20f1f: xor r10, rdx
    r10 = t81;

    // 0x142a20f22: imul r10, rdx
    r10 = t82;

    // 0x142a20f26: mov rcx, r10
    rcx = v5506;

    // 0x142a20f29: shr rcx, 0x3c
    rcx = t83;

    // 0x142a20f2d: mov r11, r10
    r11 = v5506;

    // 0x142a20f30: shr r11, 0x20
    r11 = t84;

    // 0x142a20f34: shr r11, cl
    r11 = t85;

    // 0x142a20f37: xor r11, r10
    r11 = t86;

    // 0x142a20f3a: imul r11, rdx
    r11 = t87;

    // 0x142a20f3e: xor r11, rax
    r11 = t88;

    // 0x142a20f4b: xor rcx, r11
    rcx = t89;

    // 0x142a20f52: mov r10, qword ptr [rbp - 0x18]
    r10 = v3074;

    // 0x142a20f60: add r11, rdi
    r11 = v4810;

    // 0x142a20f6d: sub rdx, r11
    rdx = t90;

    // 0x142a20f80: or rcx, r9
    rcx = t91;

    // 0x142a20f83: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3582;

    // 0x142a20f87: mov r9, qword ptr [rbp - 0x58]
    r9 = v3610;

    // 0x142a20f93: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3670;

    // 0x142a20f97: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3707;

    // 0x142a20fa6: sete bl
    rbx = t92;

    // 0x142a20fa9: mov r14, rbx
    r14 = v5662;

    // 0x142a20fb6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3745;

    // 0x142a20fba: mov r9, qword ptr [rbp - 0x70]
    r9 = v3771;

    // 0x142a20fbe: add rbx, qword ptr [r9 + rcx]
    rbx = v5666;

    // 0x142a20fd7: xor r15, r9
    r15 = t93;

    // 0x142a20fda: imul r15, r9
    r15 = t94;

    // 0x142a20fde: mov rcx, r15
    rcx = v5718;

    // 0x142a20fe1: shr rcx, 0x3c
    rcx = t95;

    // 0x142a20fe5: mov rbx, r15
    rbx = v5718;

    // 0x142a20fe8: shr rbx, 0x20
    rbx = t96;

    // 0x142a20fec: shr rbx, cl
    rbx = t97;

    // 0x142a20fef: xor rbx, r15
    rbx = t98;

    // 0x142a20ff2: imul rbx, r9
    rbx = t99;

    // 0x142a20ff6: xor rbx, rax
    rbx = t100;

    // 0x142a20ff9: sub rbx, rdi
    rbx = t101;

    // 0x142a20ffc: sub rbx, r8
    rbx = v5765;

    // 0x142a20fff: sub rbx, rsi
    rbx = v5773;

    // 0x142a21002: sub rbx, rdx
    rbx = v5781;

    // 0x142a2100f: add rax, rbx
    rax = t102;

    // 0x142a21012: add r11, qword ptr [rbp - 0xc0]
    r11 = t103;

    // 0x142a21019: add r11, rdx
    r11 = v5807;

    // 0x142a2102a: add r11, r12
    r11 = t104;

    // 0x142a2102d: add r11, rax
    r11 = v5829;

    // 0x142a2103a: mov r11, qword ptr [rbp - 0x90]
    r11 = v4535;

    // 0x142a21041: mov ecx, r11d
    rcx = t105;

    // 0x142a21044: and ecx, r10d
    rcx = t106;

    // 0x142a21047: mov eax, r11d
    rax = t107;

    // 0x142a2104a: and eax, 0x3e28dd
    rax = t108;

    // 0x142a2104f: add eax, eax
    rax = t109;

    // 0x142a21051: lea edi, [r11 + 0x7e28dd]
    rdi = t110;

    // 0x142a21058: and edi, r10d
    rdi = t111;

    // 0x142a2105b: neg eax
    rax = t112;

    // 0x142a2105d: lea r9d, [r11 + rax]
    r9 = t113;

    // 0x142a21061: add r9d, 0x7e28dd
    r9 = t114;

    // 0x142a21068: and r9d, r10d
    r9 = t115;

    // 0x142a2106b: mov rsi, r11
    rsi = v5858;

    // 0x142a2106e: shr rsi, 0x17
    rsi = t116;

    // 0x142a21072: mov ebx, esi
    rbx = t117;

    // 0x142a21074: and ebx, r10d
    rbx = t118;

    // 0x142a21077: mov r8, r11
    r8 = v5858;

    // 0x142a2107a: shr r8, 0x16
    r8 = t119;

    // 0x142a2107e: and r8d, 0x5da2b1
    r8 = t120;

    // 0x142a2108a: seta dl
    rdx = t121;

    // 0x142a2108f: adc esi, 0x6ed158
    rsi = t122;

    // 0x142a21095: mov ecx, esi
    rcx = t122;

    // 0x142a21097: sub ecx, r8d
    rcx = t123;

    // 0x142a2109a: sub ecx, edx
    rcx = t124;

    // 0x142a2109c: mov edi, ecx
    rdi = t124;

    // 0x142a2109e: shl rcx, 0x17
    rcx = t125;

    // 0x142a210a2: or r9, rcx
    r9 = t126;

    // 0x142a210a5: and edi, r10d
    rdi = t127;

    // 0x142a210a8: mov rcx, r11
    rcx = v5858;

    // 0x142a210ab: shr rcx, 0x2e
    rcx = t128;

    // 0x142a210af: mov r14, r11
    r14 = v5858;

    // 0x142a210b2: shr r14, 0x2d
    r14 = t129;

    // 0x142a210b6: and r14d, 0x3c227
    r14 = t130;

    // 0x142a210bd: and esi, r10d
    rsi = t131;

    // 0x142a210c0: add r8d, edx
    r8 = t132;

    // 0x142a210c3: neg r8d
    r8 = t133;

    // 0x142a210cf: sete al
    rax = t134;

    // 0x142a210d2: and eax, edx
    rax = t135;

    // 0x142a210d8: seta dl
    rdx = t136;

    // 0x142a210db: or edx, eax
    rdx = t137;

    // 0x142a210dd: add edx, r14d
    rdx = t138;

    // 0x142a210e2: adc ecx, 0
    rcx = t139;

    // 0x142a210e5: sub ecx, edx
    rcx = t140;

    // 0x142a210e7: add ecx, 0x3e113
    rcx = t141;

    // 0x142a210ed: shl rcx, 0x2e
    rcx = t142;

    // 0x142a210fb: and r9, rax
    r9 = t143;

    // 0x142a210fe: or r9, rcx
    r9 = t144;

    // 0x142a21101: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4744;

    // 0x142a21105: or rdx, qword ptr [rbp - 0xe8]
    rdx = t145;

    // 0x142a21116: and rcx, r11
    rcx = t146;

    // 0x142a21119: add rcx, rcx
    rcx = t147;

    // 0x142a21126: lea rax, [r11 + r15]
    rax = t148;

    // 0x142a2112a: mov rdi, rax
    rdi = v6242;

    // 0x142a2112d: sub rax, rcx
    rax = t149;

    // 0x142a21130: mov r14, qword ptr [rbp - 0x30]
    r14 = v4483;

    // 0x142a21134: sub r14, r9
    r14 = t150;

    // 0x142a21137: mov rcx, r14
    rcx = v6256;

    // 0x142a2114c: and rdi, r8
    rdi = t151;

    // 0x142a2114f: mov rsi, r11
    rsi = v5858;

    // 0x142a21152: shr rsi, 0x27
    rsi = t152;

    // 0x142a21156: mov rbx, r11
    rbx = v5858;

    // 0x142a21159: shr rbx, 0x26
    rbx = t153;

    // 0x142a2115d: and ebx, 0x21ed65
    rbx = t154;

    // 0x142a21166: adc esi, 0
    rsi = t155;

    // 0x142a21169: and rax, r8
    rax = t156;

    // 0x142a2116f: sbb esi, ebx
    rsi = t157;

    // 0x142a21171: add esi, 0x110f6b2
    rsi = t158;

    // 0x142a21177: shl rsi, 0x27
    rsi = t159;

    // 0x142a2117b: or rsi, rax
    rsi = t160;

    // 0x142a2117e: mov r15, qword ptr [rbp - 0x18]
    r15 = v5691;

    // 0x142a21182: or r15, qword ptr [rbp - 0xd0]
    r15 = v5597;

    // 0x142a21189: sub rsi, r9
    rsi = t161;

    // 0x142a2118c: lea rax, [rcx + r9]
    rax = v6207;

    // 0x142a21190: sub rsi, rcx
    rsi = v6378;

    // 0x142a21193: mov rdi, r14
    rdi = v6256;

    // 0x142a21196: sub rdi, rcx
    rdi = v6396;

    // 0x142a2119d: imul rsi, rdx
    rsi = t162;

    // 0x142a211a1: add rax, rsi
    rax = t163;

    // 0x142a211a4: sub rdi, rsi
    rdi = t164;

    // 0x142a211a7: mov rsi, r15
    rsi = v6371;

    // 0x142a211aa: mov r8, qword ptr [rbp - 0x10]
    r8 = v5052;

    // 0x142a211ae: or rsi, r8
    rsi = v6439;

    // 0x142a211b1: mov r9, rsi
    r9 = v6441;

    // 0x142a211b4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5184;

    // 0x142a211b8: or r9, rbx
    r9 = v6450;

    // 0x142a211c3: add rdi, rax
    rdi = v6421;

    // 0x142a211ca: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4181;

    // 0x142a211d1: mov rax, qword ptr [rbp - 0x100]
    rax = v4496;

    // 0x142a211d8: sub rax, r9
    rax = t165;

    // 0x142a211db: or rsi, rdx
    rsi = v6216;

    // 0x142a211de: or rsi, rbx
    rsi = v6505;

    // 0x142a211e1: imul rsi, rax
    rsi = t166;

    // 0x142a211e5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4509;

    // 0x142a211ec: mov r14, qword ptr [rbp - 0x110]
    r14 = v3792;

    // 0x142a211f3: sub rcx, r14
    rcx = v6523;

    // 0x142a211f6: imul rdx, rcx
    rdx = t167;

    // 0x142a211fa: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5632;

    // 0x142a211fe: sub rdi, r14
    rdi = v6539;

    // 0x142a21201: sub rdi, rdx
    rdi = t168;

    // 0x142a21204: sub rcx, rdx
    rcx = t169;

    // 0x142a21207: lea rax, [rdx + r14]
    rax = v6535;

    // 0x142a2120b: mov rdx, r8
    rdx = v6439;

    // 0x142a2120e: or rdx, rbx
    rdx = v6450;

    // 0x142a21219: add rax, rdi
    rax = v6565;

    // 0x142a2121c: sub rcx, rdi
    rcx = v6557;

    // 0x142a21223: add rcx, rax
    rcx = v6591;

    // 0x142a21226: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5160;

    // 0x142a21231: mov rax, qword ptr [rbp - 0x38]
    rax = v2818;

    // 0x142a21237: add rsi, r9
    rsi = t170;

    // 0x142a2123a: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4522;

    // 0x142a21241: mov r8, qword ptr [rbp - 0x60]
    r8 = v5649;

    // 0x142a21245: sub rdi, r8
    rdi = v6640;

    // 0x142a2125b: or rax, r15
    rax = v6684;

    // 0x142a2125e: mov rdx, rdi
    rdx = v6644;

    // 0x142a21261: imul rdx, rax
    rdx = v6693;

    // 0x142a21265: add rdx, r8
    rdx = v6695;

    // 0x142a2126f: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4820;

    // 0x142a21276: sub r11, rdi
    r11 = v5858;

    // 0x142a21279: imul r11, rax
    r11 = v6720;

    // 0x142a2127d: add r11, rdi
    r11 = v6728;

    // 0x142a21299: imul r11, rax
    r11 = v6753;

    // 0x142a212a4: imul edx, r9d, 0x61df42a1
    rdx = t171;

    // 0x142a212ab: mov r8, r14
    r8 = v6525;

    // 0x142a212ae: sub r8, rdx
    r8 = t172;

    // 0x142a212b1: imul r8, rax
    r8 = v6776;

    // 0x142a212b5: add r8, rdx
    r8 = t173;

    // 0x142a212b8: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4587;

    // 0x142a212bf: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4548;

    // 0x142a212c6: sub rdx, rdi
    rdx = t174;

    // 0x142a212cd: mov rbx, r15
    rbx = v6371;

    // 0x142a212d4: add rdx, rdi
    rdx = v6798;

    // 0x142a212de: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4561;

    // 0x142a212e5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4661;

    // 0x142a212e9: sub rdi, rdx
    rdi = v6844;

    // 0x142a212ec: imul rdi, rax
    rdi = v6848;

    // 0x142a212f0: add rdi, rdx
    rdi = v6856;

    // 0x142a212fd: mov rdx, r9
    rdx = v6493;

    // 0x142a21300: sub rax, r9
    rax = t175;

    // 0x142a21303: mov r15, qword ptr [rbp - 0x20]
    r15 = v6216;

    // 0x142a21307: imul rax, r15
    rax = t176;

    // 0x142a2130b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4678;

    // 0x142a21312: sub rdi, r9
    rdi = t175;

    // 0x142a21315: sub rdi, rax
    rdi = t177;

    // 0x142a2131d: add rdi, rax
    rdi = v6893;

    // 0x142a21320: add rdx, rdi
    rdx = t178;

    // 0x142a21323: neg rdi
    rdi = t179;

    // 0x142a2132a: add rdi, rdx
    rdi = v6927;

    // 0x142a2133a: mov r9, r14
    r9 = v6525;

    // 0x142a21354: or rax, r9
    rax = v6966;

    // 0x142a2135e: mov r9, qword ptr [rbp - 0x70]
    r9 = v5837;

    // 0x142a21366: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6474;

    // 0x142a21376: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6699;

    // 0x142a21381: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6732;

    // 0x142a2139d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6825;

    // 0x142a213ab: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6860;

    // 0x142a213d5: or rax, r14
    rax = v7186;

    // 0x142a213d8: mov r8, qword ptr [rbp - 0x118]
    r8 = v4574;

    // 0x142a213df: sub r8, rax
    r8 = t180;

    // 0x142a213e2: mov rcx, r8
    rcx = v7209;

    // 0x142a213e5: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4153;

    // 0x142a213f0: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4509;

    // 0x142a213fa: add rax, rcx
    rax = v7200;

    // 0x142a213fd: sub rdx, rcx
    rdx = v7227;

    // 0x142a21400: sub r8, rcx
    r8 = v7209;

    // 0x142a21403: imul rdx, r15
    rdx = t181;

    // 0x142a21407: add rax, rdx
    rax = t182;

    // 0x142a2140a: sub r8, rdx
    r8 = t183;

    // 0x142a21412: add r8, rax
    r8 = v7263;

    // 0x142a2141c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5672;

    // 0x142a21420: mov r11, qword ptr [rbp - 0x10]
    r11 = v6569;

    // 0x142a21432: add rax, rcx
    rax = v7310;

    // 0x142a2144a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4037;

    // 0x142a21451: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4470;

    // 0x142a2145e: mov rdx, rcx
    rdx = v7344;

    // 0x142a2147f: add rax, rcx
    rax = v7374;

    // 0x142a2149c: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3227;

    // 0x142a214b3: add rcx, rax
    rcx = v7431;

    // 0x142a214e0: add rcx, rax
    rcx = v7476;

    // 0x142a214e3: imul rcx, r15
    rcx = t184;

    // 0x142a214e7: sub rax, rcx
    rax = t185;

    // 0x142a214f4: add rdx, rax
    rdx = t186;

    // 0x142a214fb: sub rax, rdx
    rax = v7490;

    // 0x142a21508: add rsi, rax
    rsi = t187;

    // 0x142a21510: add r12, rdi
    r12 = v7419;

    // 0x142a21513: add r12, rcx
    r12 = t188;

    // 0x142a21516: add r12, rdx
    r12 = v7542;

    // 0x142a21519: add r12, rsi
    r12 = v7550;

    // 0x142a21526: add rax, r12
    rax = t189;

    // 0x142a21529: add rax, r9
    rax = t190;

    // 0x142a2152c: mov r12, r13
    r12 = v4452;

    // 0x142a21536: pop rbp
    rbp = v2057;

    // 0x1404542fc: mov rsp, r12
    rsp = v7584;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7056;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6632;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6611;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7091;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7104;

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
    rax = v6788;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7139;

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
    rbx = v7152;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6947;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7283;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v7612;

    // 0x1401b0df3: mov r8, rcx
    r8 = v7612;

    // 0x1401b0df6: imul r8, rax
    r8 = t191;

    // 0x1401b0dfa: mov r14, r8
    r14 = v7764;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t192;

    // 0x1401b0e01: mov rcx, r8
    rcx = v7764;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t193;

    // 0x1401b0e08: mov r15, r14
    r15 = v7770;

    // 0x1401b0e0b: shr r15, cl
    r15 = t194;

    // 0x1401b0e17: xor r15, r8
    r15 = t195;

    // 0x1401b0e1a: imul r15, rax
    r15 = t196;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t197;

    // 0x1401b0e21: shr r14, cl
    r14 = t198;

    // 0x1401b0e24: xor r14, r8
    r14 = t199;

    // 0x1401b0e27: imul r14, rax
    r14 = t200;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t201;

    // 0x1401b0e38: imul rcx, r14
    rcx = t202;

    // 0x1401b0e46: xor rax, rcx
    rax = t203;

    // 0x1401b0e51: sub r8, rcx
    r8 = v7863;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t204;

    // 0x1401b0e69: neg rcx
    rcx = t205;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t206;

    // 0x1401b0e89: xor r8, rcx
    r8 = t207;

    // 0x1401b0e96: imul rcx, r15
    rcx = t208;

    // 0x1401b0ea1: neg rcx
    rcx = t209;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t210;

    // 0x1401b0eba: imul rcx, r14
    rcx = t211;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t212;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v7971;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v7959;

    // 0x14027c200: mov rax, rcx
    rax = v7986;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t213;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t214;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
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
    *(uint8_t*)0x7fff001fee77 = t222;
    *(uint8_t*)0x7fff001fee76 = t223;
    *(uint8_t*)0x7fff001fee75 = t224;
    *(uint8_t*)0x7fff001fee74 = t225;
    *(uint8_t*)0x7fff001fee73 = t226;
    *(uint8_t*)0x7fff001fee72 = t227;
    *(uint8_t*)0x7fff001fee71 = t228;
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
    *(uint8_t*)0x7fff001fee97 = t229;
    *(uint8_t*)0x7fff001fee96 = t230;
    *(uint8_t*)0x7fff001fee95 = t231;
    *(uint8_t*)0x7fff001fee94 = t232;
    *(uint8_t*)0x7fff001fee93 = t233;
    *(uint8_t*)0x7fff001fee92 = t234;
    *(uint8_t*)0x7fff001fee91 = t235;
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
    *(uint8_t*)0x7fff001feecf = t236;
    *(uint8_t*)0x7fff001feece = t237;
    *(uint8_t*)0x7fff001feecd = t238;
    *(uint8_t*)0x7fff001feecc = t239;
    *(uint8_t*)0x7fff001feecb = t240;
    *(uint8_t*)0x7fff001feeca = t241;
    *(uint8_t*)0x7fff001feec9 = t242;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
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
    *(uint8_t*)0x7fff001fef2f = t250;
    *(uint8_t*)0x7fff001fef2e = t251;
    *(uint8_t*)0x7fff001fef2d = t252;
    *(uint8_t*)0x7fff001fef2c = t253;
    *(uint8_t*)0x7fff001fef2b = t254;
    *(uint8_t*)0x7fff001fef2a = t255;
    *(uint8_t*)0x7fff001fef29 = t256;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t257;
    *(uint8_t*)0x7fff001fef3e = t258;
    *(uint8_t*)0x7fff001fef3d = t259;
    *(uint8_t*)0x7fff001fef3c = t260;
    *(uint8_t*)0x7fff001fef3b = t261;
    *(uint8_t*)0x7fff001fef3a = t262;
    *(uint8_t*)0x7fff001fef39 = t263;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t264;
    *(uint8_t*)0x7fff001fef46 = t265;
    *(uint8_t*)0x7fff001fef45 = t266;
    *(uint8_t*)0x7fff001fef44 = t267;
    *(uint8_t*)0x7fff001fef43 = t268;
    *(uint8_t*)0x7fff001fef42 = t269;
    *(uint8_t*)0x7fff001fef41 = t270;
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
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t278;
    *(uint8_t*)0x7fff001fef96 = t279;
    *(uint8_t*)0x7fff001fef95 = t280;
    *(uint8_t*)0x7fff001fef94 = t281;
    *(uint8_t*)0x7fff001fef93 = t282;
    *(uint8_t*)0x7fff001fef92 = t283;
    *(uint8_t*)0x7fff001fef91 = t284;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t285;
    *(uint8_t*)0x7fff001fef9e = t286;
    *(uint8_t*)0x7fff001fef9d = t287;
    *(uint8_t*)0x7fff001fef9c = t288;
    *(uint8_t*)0x7fff001fef9b = t289;
    *(uint8_t*)0x7fff001fef9a = t290;
    *(uint8_t*)0x7fff001fef99 = t291;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t292;
    *(uint8_t*)0x7fff001fefb6 = t293;
    *(uint8_t*)0x7fff001fefb5 = t294;
    *(uint8_t*)0x7fff001fefb4 = t295;
    *(uint8_t*)0x7fff001fefb3 = t296;
    *(uint8_t*)0x7fff001fefb2 = t297;
    *(uint8_t*)0x7fff001fefb1 = t298;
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

    // 0x14038d758: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e7b06f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e7b07d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141e7b092: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142a20674: push rbp
    *(uint8_t*)0x7fff001fee37 = t271;
    *(uint8_t*)0x7fff001fee36 = t272;
    *(uint8_t*)0x7fff001fee35 = t273;
    *(uint8_t*)0x7fff001fee34 = t274;
    *(uint8_t*)0x7fff001fee33 = t275;
    *(uint8_t*)0x7fff001fee32 = t276;
    *(uint8_t*)0x7fff001fee31 = t277;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a2067f: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x142a206af: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1732ec233af68b80;

    // 0x142a206d7: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2846;

    // 0x142a206e5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd8bdf192430f390b;

    // 0x142a206e8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142a206f9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd8bdf192430f390c;

    // 0x142a20732: cmp rdx, 0x50
    *(bytes<0>*)<sym> = 0x42b367000;

    // 0x142a2074e: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v2816;

    // 0x142a20768: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2923;

    // 0x142a20779: cmp r10, r9
    *(bytes<0>*)<sym> = 0xb0798fd66205e5fa;

    // 0x142a207a0: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3074;

    // 0x142a207c1: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x99;
    *(uint8_t*)0x7fff001fedfe = 0x7b;
    *(uint8_t*)0x7fff001fedfd = 0x5c;
    *(uint8_t*)0x7fff001fedfc = 0x26;
    *(uint8_t*)0x7fff001fedfb = 0x35;
    *(uint8_t*)0x7fff001fedfa = 0x14;
    *(uint8_t*)0x7fff001fedf9 = 0x2d;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x142a207f7: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3227;

    // 0x142a2082b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3296;

    // 0x142a20840: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x58;

    // 0x142a20850: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3351;

    // 0x142a20867: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3390;

    // 0x142a20875: cmp rdx, 0x60
    *(bytes<0>*)<sym> = 0x42b367000;

    // 0x142a20886: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3439;

    // 0x142a20894: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3467;

    // 0x142a2089f: cmp rdx, 0x68
    *(bytes<0>*)<sym> = 0x42b367000;

    // 0x142a208bb: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3533;

    // 0x142a208c6: cmp r8, 0x70
    *(bytes<0>*)<sym> = 0x42b367000;

    // 0x142a208d7: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3582;

    // 0x142a208e5: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3610;

    // 0x142a208ed: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x29;
    *(uint8_t*)0x7fff001fed16 = 0x4b;
    *(uint8_t*)0x7fff001fed15 = 0xe0;
    *(uint8_t*)0x7fff001fed14 = 0x4c;
    *(uint8_t*)0x7fff001fed13 = 0x2b;
    *(uint8_t*)0x7fff001fed12 = 0x36;
    *(uint8_t*)0x7fff001fed11 = 0x70;
    *(uint64_t*)0x7fff001fed10 = v2946;

    // 0x142a208f7: cmp r8, 0x78
    *(bytes<0>*)<sym> = 0x42b367000;

    // 0x142a20908: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3670;

    // 0x142a20920: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xd6;
    *(uint8_t*)0x7fff001fed3e = 0xb4;
    *(uint8_t*)0x7fff001fed3d = 0x9f;
    *(uint8_t*)0x7fff001fed3c = 0xb2;
    *(uint8_t*)0x7fff001fed3b = 0xd4;
    *(uint8_t*)0x7fff001fed3a = 0xe9;
    *(uint8_t*)0x7fff001fed39 = 0x7c;
    *(uint64_t*)0x7fff001fed38 = v3707;

    // 0x142a20927: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x80;

    // 0x142a20935: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v3745;

    // 0x142a20940: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v3771;

    // 0x142a209e2: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3792;

    // 0x142a20a28: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x8e;
    *(uint8_t*)0x7fff001fed0e = 0x85;
    *(uint8_t*)0x7fff001fed0d = 0x6c;
    *(uint8_t*)0x7fff001fed0c = 0x91;
    *(uint8_t*)0x7fff001fed0b = 0xee;
    *(uint8_t*)0x7fff001fed0a = 0xbb;
    *(uint8_t*)0x7fff001fed09 = 0xae;
    *(uint64_t*)0x7fff001fed08 = v4037;

    // 0x142a20a7d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2c00606d127196a5;

    // 0x142a20a8d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4153;

    // 0x142a20b65: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4389;

    // 0x142a20b84: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t299;
    *(uint8_t*)0x7fff001fed46 = t300;
    *(uint8_t*)0x7fff001fed45 = t301;
    *(uint8_t*)0x7fff001fed44 = t302;
    *(uint8_t*)0x7fff001fed43 = t303;
    *(uint8_t*)0x7fff001fed42 = t304;
    *(uint8_t*)0x7fff001fed41 = t305;
    *(uint64_t*)0x7fff001fed40 = v4181;

    // 0x142a20bad: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x46;
    *(uint8_t*)0x7fff001fed76 = 0x44;
    *(uint8_t*)0x7fff001fed75 = 0x1c;
    *(uint8_t*)0x7fff001fed74 = 0xc;
    *(uint8_t*)0x7fff001fed73 = 0x97;
    *(uint8_t*)0x7fff001fed72 = 0x91;
    *(uint8_t*)0x7fff001fed71 = 0x1;
    *(uint64_t*)0x7fff001fed70 = v4470;

    // 0x142a20bb8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t306;
    *(uint8_t*)0x7fff001fee06 = t307;
    *(uint8_t*)0x7fff001fee05 = t308;
    *(uint8_t*)0x7fff001fee04 = t309;
    *(uint8_t*)0x7fff001fee03 = t310;
    *(uint8_t*)0x7fff001fee02 = t311;
    *(uint8_t*)0x7fff001fee01 = t312;
    *(uint64_t*)0x7fff001fee00 = v4483;

    // 0x142a20bc0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t313;
    *(uint8_t*)0x7fff001fed36 = t314;
    *(uint8_t*)0x7fff001fed35 = t315;
    *(uint8_t*)0x7fff001fed34 = t316;
    *(uint8_t*)0x7fff001fed33 = t317;
    *(uint8_t*)0x7fff001fed32 = t318;
    *(uint8_t*)0x7fff001fed31 = t319;
    *(uint64_t*)0x7fff001fed30 = v4496;

    // 0x142a20bcb: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v4509;

    // 0x142a20bd6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t320;
    *(uint8_t*)0x7fff001fed9e = t321;
    *(uint8_t*)0x7fff001fed9d = t322;
    *(uint8_t*)0x7fff001fed9c = t323;
    *(uint8_t*)0x7fff001fed9b = t324;
    *(uint8_t*)0x7fff001fed9a = t325;
    *(uint8_t*)0x7fff001fed99 = t326;
    *(uint64_t*)0x7fff001fed98 = v4522;

    // 0x142a20be4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t327;
    *(uint8_t*)0x7fff001feda6 = t328;
    *(uint8_t*)0x7fff001feda5 = t329;
    *(uint8_t*)0x7fff001feda4 = t330;
    *(uint8_t*)0x7fff001feda3 = t331;
    *(uint8_t*)0x7fff001feda2 = t332;
    *(uint8_t*)0x7fff001feda1 = t333;
    *(uint64_t*)0x7fff001feda0 = v4535;

    // 0x142a20bf2: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t334;
    *(uint8_t*)0x7fff001fed2e = t335;
    *(uint8_t*)0x7fff001fed2d = t336;
    *(uint8_t*)0x7fff001fed2c = t337;
    *(uint8_t*)0x7fff001fed2b = t338;
    *(uint8_t*)0x7fff001fed2a = t339;
    *(uint8_t*)0x7fff001fed29 = t340;
    *(uint64_t*)0x7fff001fed28 = v4548;

    // 0x142a20c00: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t341;
    *(uint8_t*)0x7fff001fed8e = t342;
    *(uint8_t*)0x7fff001fed8d = t343;
    *(uint8_t*)0x7fff001fed8c = t344;
    *(uint8_t*)0x7fff001fed8b = t345;
    *(uint8_t*)0x7fff001fed8a = t346;
    *(uint8_t*)0x7fff001fed89 = t347;
    *(uint64_t*)0x7fff001fed88 = v4561;

    // 0x142a20c0e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t348;
    *(uint8_t*)0x7fff001fed1e = t349;
    *(uint8_t*)0x7fff001fed1d = t350;
    *(uint8_t*)0x7fff001fed1c = t351;
    *(uint8_t*)0x7fff001fed1b = t352;
    *(uint8_t*)0x7fff001fed1a = t353;
    *(uint8_t*)0x7fff001fed19 = t354;
    *(uint64_t*)0x7fff001fed18 = v4574;

    // 0x142a20c1c: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4587;

    // 0x142a20c31: mov qword ptr [rcx + rbx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v4602;

    // 0x142a20c4e: cmp r12, rax
    *(bytes<0>*)<sym> = t355;

    // 0x142a20c60: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4661;

    // 0x142a20c70: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4678;

    // 0x142a20caa: movzx ecx, r10b
    *(bytes<0>*)<sym> = t356;
    *(bytes<0>*)<sym> = t357;

    // 0x142a20cae: and ebx, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x142a20cb0: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t359;
    *(uint8_t*)0x7fff001fee16 = t360;
    *(uint8_t*)0x7fff001fee15 = t361;
    *(uint8_t*)0x7fff001fee14 = t362;
    *(uint8_t*)0x7fff001fee13 = t363;
    *(uint8_t*)0x7fff001fee12 = t364;
    *(uint8_t*)0x7fff001fee11 = t365;
    *(uint64_t*)0x7fff001fee10 = v4744;

    // 0x142a20d6b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x20;
    *(uint8_t*)0x7fff001fedf6 = 0xe;
    *(uint8_t*)0x7fff001fedf5 = 0xc4;
    *(uint8_t*)0x7fff001fedf4 = 0x27;
    *(uint8_t*)0x7fff001fedf3 = 0x30;
    *(uint8_t*)0x7fff001fedf2 = 0x43;
    *(uint8_t*)0x7fff001fedf1 = 0xca;
    *(uint64_t*)0x7fff001fedf0 = v4971;

    // 0x142a20d86: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xc5;
    *(uint8_t*)0x7fff001fedee = 0xb7;
    *(uint8_t*)0x7fff001feded = 0xf5;
    *(uint8_t*)0x7fff001fedec = 0x10;
    *(uint8_t*)0x7fff001fedeb = 0x43;
    *(uint8_t*)0x7fff001fedea = 0xe3;
    *(uint8_t*)0x7fff001fede9 = 0x56;
    *(uint64_t*)0x7fff001fede8 = v5011;

    // 0x142a20da8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5052;

    // 0x142a20dc9: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4820;

    // 0x142a20e02: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x22;
    *(uint8_t*)0x7fff001fed5e = 0xc0;
    *(uint8_t*)0x7fff001fed5d = 0xb;
    *(uint8_t*)0x7fff001fed5c = 0xd8;
    *(uint8_t*)0x7fff001fed5b = 0x74;
    *(uint8_t*)0x7fff001fed5a = 0xee;
    *(uint8_t*)0x7fff001fed59 = 0xbd;
    *(uint64_t*)0x7fff001fed58 = v5160;

    // 0x142a20e1a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5184;

    // 0x142a20e4d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x8c;
    *(uint8_t*)0x7fff001fedce = 0xce;
    *(uint8_t*)0x7fff001fedcd = 0xb8;
    *(uint8_t*)0x7fff001fedcc = 0x9;
    *(uint8_t*)0x7fff001fedcb = 0xf6;
    *(uint8_t*)0x7fff001fedca = 0x6;
    *(uint8_t*)0x7fff001fedc9 = 0xe0;
    *(uint64_t*)0x7fff001fedc8 = v5255;

    // 0x142a20f73: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5597;

    // 0x142a20f8f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5632;

    // 0x142a20fa2: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5649;

    // 0x142a20fc2: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0xd;
    *(uint8_t*)0x7fff001fedbe = 0x5a;
    *(uint8_t*)0x7fff001fedbd = 0xae;
    *(uint8_t*)0x7fff001fedbc = 0x19;
    *(uint8_t*)0x7fff001fedbb = 0x75;
    *(uint8_t*)0x7fff001fedba = 0x8c;
    *(uint8_t*)0x7fff001fedb9 = 0x70;
    *(uint64_t*)0x7fff001fedb8 = v5672;

    // 0x142a20fc9: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v5691;

    // 0x142a21030: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t366;
    *(uint8_t*)0x7fff001fedc6 = t367;
    *(uint8_t*)0x7fff001fedc5 = t368;
    *(uint8_t*)0x7fff001fedc4 = t369;
    *(uint8_t*)0x7fff001fedc3 = t370;
    *(uint8_t*)0x7fff001fedc2 = t371;
    *(uint8_t*)0x7fff001fedc1 = t372;
    *(uint64_t*)0x7fff001fedc0 = v5837;

    // 0x142a21041: mov ecx, r11d
    *(bytes<0>*)<sym> = t373;

    // 0x142a21044: and ecx, r10d
    *(bytes<0>*)<sym> = t374;

    // 0x142a21047: mov eax, r11d
    *(bytes<0>*)<sym> = t373;

    // 0x142a2104a: and eax, 0x3e28dd
    *(bytes<0>*)<sym> = t375;

    // 0x142a2104f: add eax, eax
    *(bytes<0>*)<sym> = t376;

    // 0x142a21051: lea edi, [r11 + 0x7e28dd]
    *(bytes<0>*)<sym> = t377;

    // 0x142a21058: and edi, r10d
    *(bytes<0>*)<sym> = t378;

    // 0x142a2105b: neg eax
    *(bytes<0>*)<sym> = t379;

    // 0x142a2105d: lea r9d, [r11 + rax]
    *(bytes<0>*)<sym> = t380;

    // 0x142a21061: add r9d, 0x7e28dd
    *(bytes<0>*)<sym> = t381;

    // 0x142a21068: and r9d, r10d
    *(bytes<0>*)<sym> = t382;

    // 0x142a21072: mov ebx, esi
    *(bytes<0>*)<sym> = t383;

    // 0x142a21074: and ebx, r10d
    *(bytes<0>*)<sym> = t384;

    // 0x142a2107e: and r8d, 0x5da2b1
    *(bytes<0>*)<sym> = t385;

    // 0x142a21087: cmp r9d, edi
    *(bytes<0>*)<sym> = t386;

    // 0x142a2108d: cmp edi, ecx
    *(bytes<0>*)<sym> = t387;

    // 0x142a2108f: adc esi, 0x6ed158
    *(bytes<0>*)<sym> = t388;

    // 0x142a21097: sub ecx, r8d
    *(bytes<0>*)<sym> = t389;

    // 0x142a2109a: sub ecx, edx
    *(bytes<0>*)<sym> = t390;

    // 0x142a210a5: and edi, r10d
    *(bytes<0>*)<sym> = t391;

    // 0x142a210b6: and r14d, 0x3c227
    *(bytes<0>*)<sym> = t392;

    // 0x142a210bd: and esi, r10d
    *(bytes<0>*)<sym> = t393;

    // 0x142a210c0: add r8d, edx
    *(bytes<0>*)<sym> = t394;

    // 0x142a210c3: neg r8d
    *(bytes<0>*)<sym> = t395;

    // 0x142a210c8: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t396;

    // 0x142a210d2: and eax, edx
    *(bytes<0>*)<sym> = t397;

    // 0x142a210d6: cmp edi, esi
    *(bytes<0>*)<sym> = t398;

    // 0x142a210db: or edx, eax
    *(bytes<0>*)<sym> = t399;

    // 0x142a210dd: add edx, r14d
    *(bytes<0>*)<sym> = t400;

    // 0x142a210e0: cmp esi, ebx
    *(bytes<0>*)<sym> = t401;

    // 0x142a210e2: adc ecx, 0
    *(bytes<0>*)<sym> = t402;

    // 0x142a210e5: sub ecx, edx
    *(bytes<0>*)<sym> = t403;

    // 0x142a210e7: add ecx, 0x3e113
    *(bytes<0>*)<sym> = t404;

    // 0x142a2115d: and ebx, 0x21ed65
    *(bytes<0>*)<sym> = t405;

    // 0x142a21163: cmp rdi, r15
    *(bytes<0>*)<sym> = t406;

    // 0x142a21166: adc esi, 0
    *(bytes<0>*)<sym> = t407;

    // 0x142a2116c: cmp rdi, rax
    *(bytes<0>*)<sym> = t408;

    // 0x142a2116f: sbb esi, ebx
    *(bytes<0>*)<sym> = t409;

    // 0x142a21171: add esi, 0x110f6b2
    *(bytes<0>*)<sym> = t410;

    // 0x142a21199: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t411;
    *(uint8_t*)0x7fff001fee16 = t412;
    *(uint8_t*)0x7fff001fee15 = t413;
    *(uint8_t*)0x7fff001fee14 = t414;
    *(uint8_t*)0x7fff001fee13 = t415;
    *(uint8_t*)0x7fff001fee12 = t416;
    *(uint8_t*)0x7fff001fee11 = t417;
    *(uint64_t*)0x7fff001fee10 = v6216;

    // 0x142a211bb: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6452;

    // 0x142a211c6: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t418;
    *(uint8_t*)0x7fff001fee06 = t419;
    *(uint8_t*)0x7fff001fee05 = t420;
    *(uint8_t*)0x7fff001fee04 = t421;
    *(uint8_t*)0x7fff001fee03 = t422;
    *(uint8_t*)0x7fff001fee02 = t423;
    *(uint8_t*)0x7fff001fee01 = t424;
    *(uint64_t*)0x7fff001fee00 = v6474;

    // 0x142a21211: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6569;

    // 0x142a21268: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t425;
    *(uint8_t*)0x7fff001fed9e = t426;
    *(uint8_t*)0x7fff001fed9d = t427;
    *(uint8_t*)0x7fff001fed9c = t428;
    *(uint8_t*)0x7fff001fed9b = t429;
    *(uint8_t*)0x7fff001fed9a = t430;
    *(uint8_t*)0x7fff001fed99 = t431;
    *(uint64_t*)0x7fff001fed98 = v6699;

    // 0x142a21280: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t432;
    *(uint8_t*)0x7fff001feda6 = t433;
    *(uint8_t*)0x7fff001feda5 = t434;
    *(uint8_t*)0x7fff001feda4 = t435;
    *(uint8_t*)0x7fff001feda3 = t436;
    *(uint8_t*)0x7fff001feda2 = t437;
    *(uint8_t*)0x7fff001feda1 = t438;
    *(uint64_t*)0x7fff001feda0 = v6732;

    // 0x142a212a4: imul edx, r9d, 0x61df42a1
    *(bytes<0>*)<sym> = t439;

    // 0x142a212d0: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6371;

    // 0x142a212d7: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t440;
    *(uint8_t*)0x7fff001fed96 = t441;
    *(uint8_t*)0x7fff001fed95 = t442;
    *(uint8_t*)0x7fff001fed94 = t443;
    *(uint8_t*)0x7fff001fed93 = t444;
    *(uint8_t*)0x7fff001fed92 = t445;
    *(uint8_t*)0x7fff001fed91 = t446;
    *(uint64_t*)0x7fff001fed90 = v6825;

    // 0x142a212f3: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t447;
    *(uint8_t*)0x7fff001fed8e = t448;
    *(uint8_t*)0x7fff001fed8d = t449;
    *(uint8_t*)0x7fff001fed8c = t450;
    *(uint8_t*)0x7fff001fed8b = t451;
    *(uint8_t*)0x7fff001fed8a = t452;
    *(uint8_t*)0x7fff001fed89 = t453;
    *(uint64_t*)0x7fff001fed88 = v6860;

    // 0x142a21347: cmp eax, edx
    *(bytes<0>*)<sym> = 0xc;

    // 0x142a2135b: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a21362: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001fee47 = t454;
    *(uint8_t*)0x7fff001fee46 = t455;
    *(uint8_t*)0x7fff001fee45 = t456;
    *(uint8_t*)0x7fff001fee44 = t457;
    *(uint8_t*)0x7fff001fee43 = t458;
    *(uint8_t*)0x7fff001fee42 = t459;
    *(uint8_t*)0x7fff001fee41 = t460;
    *(uint64_t*)0x7fff001fee40 = v7043;

    // 0x142a2136a: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t461;
    *(uint8_t*)0x7fff001fee4e = t462;
    *(uint8_t*)0x7fff001fee4d = t463;
    *(uint8_t*)0x7fff001fee4c = t464;
    *(uint8_t*)0x7fff001fee4b = t465;
    *(uint8_t*)0x7fff001fee4a = t466;
    *(uint8_t*)0x7fff001fee49 = t467;
    *(uint64_t*)0x7fff001fee48 = v7056;

    // 0x142a2136e: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t468;
    *(uint8_t*)0x7fff001fee76 = t469;
    *(uint8_t*)0x7fff001fee75 = t470;
    *(uint8_t*)0x7fff001fee74 = t471;
    *(uint8_t*)0x7fff001fee73 = t472;
    *(uint8_t*)0x7fff001fee72 = t473;
    *(uint8_t*)0x7fff001fee71 = t474;
    *(uint64_t*)0x7fff001fee70 = v6632;

    // 0x142a21372: mov qword ptr [r13 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t475;
    *(uint8_t*)0x7fff001fee8e = t476;
    *(uint8_t*)0x7fff001fee8d = t477;
    *(uint8_t*)0x7fff001fee8c = t478;
    *(uint8_t*)0x7fff001fee8b = t479;
    *(uint8_t*)0x7fff001fee8a = t480;
    *(uint8_t*)0x7fff001fee89 = t481;
    *(uint64_t*)0x7fff001fee88 = v6611;

    // 0x142a2137d: mov qword ptr [r13 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t482;
    *(uint8_t*)0x7fff001fee96 = t483;
    *(uint8_t*)0x7fff001fee95 = t484;
    *(uint8_t*)0x7fff001fee94 = t485;
    *(uint8_t*)0x7fff001fee93 = t486;
    *(uint8_t*)0x7fff001fee92 = t487;
    *(uint8_t*)0x7fff001fee91 = t488;
    *(uint64_t*)0x7fff001fee90 = v7091;

    // 0x142a21388: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t489;
    *(uint8_t*)0x7fff001feece = t490;
    *(uint8_t*)0x7fff001feecd = t491;
    *(uint8_t*)0x7fff001feecc = t492;
    *(uint8_t*)0x7fff001feecb = t493;
    *(uint8_t*)0x7fff001feeca = t494;
    *(uint8_t*)0x7fff001feec9 = t495;
    *(uint64_t*)0x7fff001feec8 = v7104;

    // 0x142a2138f: mov qword ptr [r13 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6761;

    // 0x142a21396: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t496;
    *(uint8_t*)0x7fff001fef36 = t497;
    *(uint8_t*)0x7fff001fef35 = t498;
    *(uint8_t*)0x7fff001fef34 = t499;
    *(uint8_t*)0x7fff001fef33 = t500;
    *(uint8_t*)0x7fff001fef32 = t501;
    *(uint8_t*)0x7fff001fef31 = t502;
    *(uint64_t*)0x7fff001fef30 = v6788;

    // 0x142a213a4: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t503;
    *(uint8_t*)0x7fff001fef46 = t504;
    *(uint8_t*)0x7fff001fef45 = t505;
    *(uint8_t*)0x7fff001fef44 = t506;
    *(uint8_t*)0x7fff001fef43 = t507;
    *(uint8_t*)0x7fff001fef42 = t508;
    *(uint8_t*)0x7fff001fef41 = t509;
    *(uint64_t*)0x7fff001fef40 = v7139;

    // 0x142a213b2: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t510;
    *(uint8_t*)0x7fff001fef96 = t511;
    *(uint8_t*)0x7fff001fef95 = t512;
    *(uint8_t*)0x7fff001fef94 = t513;
    *(uint8_t*)0x7fff001fef93 = t514;
    *(uint8_t*)0x7fff001fef92 = t515;
    *(uint8_t*)0x7fff001fef91 = t516;
    *(uint64_t*)0x7fff001fef90 = v7152;

    // 0x142a213b9: mov qword ptr [r13 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t517;
    *(uint8_t*)0x7fff001fef9e = t518;
    *(uint8_t*)0x7fff001fef9d = t519;
    *(uint8_t*)0x7fff001fef9c = t520;
    *(uint8_t*)0x7fff001fef9b = t521;
    *(uint8_t*)0x7fff001fef9a = t522;
    *(uint8_t*)0x7fff001fef99 = t523;
    *(uint64_t*)0x7fff001fef98 = v6947;

    // 0x142a21415: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t524;
    *(uint8_t*)0x7fff001fefb6 = t525;
    *(uint8_t*)0x7fff001fefb5 = t526;
    *(uint8_t*)0x7fff001fefb4 = t527;
    *(uint8_t*)0x7fff001fefb3 = t528;
    *(uint8_t*)0x7fff001fefb2 = t529;
    *(uint8_t*)0x7fff001fefb1 = t530;
    *(uint64_t*)0x7fff001fefb0 = v7283;

    // 0x142a21435: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7312;

    // 0x142a21482: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7386;

    // 0x142a214b6: mov qword ptr [r13 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7439;

    // 0x1404542ff: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x43;
    *(uint64_t*)0x7fff001fee38 = 0x140454304;

    // 0x14045430c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x43;
    *(uint64_t*)0x7fff001feff8 = 0x140454310;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t531;
    *(uint8_t*)0x7fff001feff6 = t532;
    *(uint8_t*)0x7fff001feff5 = t533;
    *(uint8_t*)0x7fff001feff4 = t534;
    *(uint8_t*)0x7fff001feff3 = t535;
    *(uint8_t*)0x7fff001feff2 = t536;
    *(uint8_t*)0x7fff001feff1 = t537;
    *(uint64_t*)0x7fff001feff0 = v7648;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t538;
    *(uint8_t*)0x7fff001fefee = t539;
    *(uint8_t*)0x7fff001fefed = t540;
    *(uint8_t*)0x7fff001fefec = t541;
    *(uint8_t*)0x7fff001fefeb = t542;
    *(uint8_t*)0x7fff001fefea = t543;
    *(uint8_t*)0x7fff001fefe9 = t544;
    *(uint64_t*)0x7fff001fefe8 = v7624;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t545;
    *(uint8_t*)0x7fff001fefe6 = t546;
    *(uint8_t*)0x7fff001fefe5 = t547;
    *(uint8_t*)0x7fff001fefe4 = t548;
    *(uint8_t*)0x7fff001fefe3 = t549;
    *(uint8_t*)0x7fff001fefe2 = t550;
    *(uint8_t*)0x7fff001fefe1 = t551;
    *(uint64_t*)0x7fff001fefe0 = v7632;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t552;
    *(uint8_t*)0x7fff001fefde = t553;
    *(uint8_t*)0x7fff001fefdd = t554;
    *(uint8_t*)0x7fff001fefdc = t555;
    *(uint8_t*)0x7fff001fefdb = t556;
    *(uint8_t*)0x7fff001fefda = t557;
    *(uint8_t*)0x7fff001fefd9 = t558;
    *(uint64_t*)0x7fff001fefd8 = v7664;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t559;
    *(uint8_t*)0x7fff001fefd6 = t560;
    *(uint8_t*)0x7fff001fefd5 = t561;
    *(uint8_t*)0x7fff001fefd4 = t562;
    *(uint8_t*)0x7fff001fefd3 = t563;
    *(uint8_t*)0x7fff001fefd2 = t564;
    *(uint8_t*)0x7fff001fefd1 = t565;
    *(uint64_t*)0x7fff001fefd0 = v7662;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v7668;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x40c313640288f8eb = 0x0;
    *(uint8_t*)0x40c313640288f8ea = 0x0;
    *(uint8_t*)0x40c313640288f8e9 = 0x0;
    *(uint8_t*)0x40c313640288f8e8 = 0x0;
    *(uint8_t*)0x40c313640288f8e7 = 0x0;
    *(uint8_t*)0x40c313640288f8e6 = 0x0;
    *(uint8_t*)0x40c313640288f8e5 = 0x0;
    *(uint64_t*)0x40c313640288f8e4 = v7870;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0x67811542c3f217c3 = t566;
    *(uint8_t*)0x67811542c3f217c2 = t567;
    *(uint8_t*)0x67811542c3f217c1 = t568;
    *(uint8_t*)0x67811542c3f217c0 = t569;
    *(uint8_t*)0x67811542c3f217bf = t570;
    *(uint8_t*)0x67811542c3f217be = t571;
    *(uint8_t*)0x67811542c3f217bd = t572;
    *(uint64_t*)0x67811542c3f217bc = t573;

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
    *(bytes<0>*)<sym> = t574;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t575;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t576;
    *(uint8_t*)0x7fff001fefa6 = t577;
    *(uint8_t*)0x7fff001fefa5 = t578;
    *(uint8_t*)0x7fff001fefa4 = t579;
    *(uint8_t*)0x7fff001fefa3 = t580;
    *(uint8_t*)0x7fff001fefa2 = t581;
    *(uint8_t*)0x7fff001fefa1 = t582;
    *(uint64_t*)0x7fff001fefa0 = v7959;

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
    *(uint64_t*)0x7fff001fef90 = v8011;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t583;
    *(uint8_t*)0x7fff001fef8e = t584;
    *(uint8_t*)0x7fff001fef8d = t585;
    *(uint8_t*)0x7fff001fef8c = t586;
    *(uint8_t*)0x7fff001fef8b = t587;
    *(uint8_t*)0x7fff001fef8a = t588;
    *(uint8_t*)0x7fff001fef89 = t589;
    *(uint64_t*)0x7fff001fef88 = v7978;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8013;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t590;
    *(uint8_t*)0x7fff001fef7e = t591;
    *(uint8_t*)0x7fff001fef7d = t592;
    *(uint8_t*)0x7fff001fef7c = t593;
    *(uint8_t*)0x7fff001fef7b = t594;
    *(uint8_t*)0x7fff001fef7a = t595;
    *(uint8_t*)0x7fff001fef79 = t596;
    *(uint64_t*)0x7fff001fef78 = v7986;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t597;
    *(uint8_t*)0x7fff001fef76 = t598;
    *(uint8_t*)0x7fff001fef75 = t599;
    *(uint8_t*)0x7fff001fef74 = t600;
    *(uint8_t*)0x7fff001fef73 = t601;
    *(uint8_t*)0x7fff001fef72 = t602;
    *(uint8_t*)0x7fff001fef71 = t603;
    *(uint64_t*)0x7fff001fef70 = v8007;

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
    *(uint64_t*)0x7fff001fef30 = v7961;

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
