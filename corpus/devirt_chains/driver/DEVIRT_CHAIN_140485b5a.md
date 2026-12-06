# Devirtualized pseudocode — chain driver_140485b5a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140485b5a` |
| seed | `0xee37e0ec109cfb29` |
| insns_emulated | `4000` |
| expected_insns | `1115` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd2398a20ef73b73f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1035 |
| raw mem_writes | 7048 |
| stmts after lifting | 8083 |
| constant-only writes before fold | 7018 |
| constant-only writes after fold  | 7018 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 6346 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xd2398a20ef73a131
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd2398a20ef73b741
```

## CSE common sub-expressions

```
    t1 = (v4390 ^ v4388)
    t2 = (v4394 * v4388)
    t3 = (v4405 >> 0x3c)
    t4 = (v4433 >> 0x6)
    t5 = zext<?>(v4444)
    t6 = (v4437 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
    t7 = (v4447 ^ v4401)
    t8 = (v4463 ^ v4461)
    t9 = (v4467 * v4461)
   t10 = (v4478 >> 0x3c)
   t11 = (v4487 >> 0x6)
   t12 = zext<?>(v4498)
   t13 = (v4491 >> (zext<64>(extract<7:0>(v4480)) & 0x3f))
   t14 = (v4454 * v4388)
   t15 = (v4501 ^ v4474)
   t16 = (v4512 * v4461)
   t17 = (v4508 ^ v4519)
   t18 = (v4532 ^ v4530)
   t19 = (v4545 * v4530)
   t20 = (v4556 >> 0x3c)
   t21 = (v4565 >> 0x6)
   t22 = zext<?>(v4580)
   t23 = (v4573 >> (zext<64>(extract<7:0>(v4558)) & 0x3f))
   t24 = (v4590 ^ v4523)
   t25 = (v4583 ^ v4552)
   t26 = (v4610 * v4530)
   t27 = (v4617 ^ v4519)
   t28 = (v4643 ^ v4641)
   t29 = (v4645 * v4641)
   t30 = (v4656 >> 0x3c)
   t31 = (v4665 >> 0x6)
   t32 = zext<?>(v4676)
   t33 = (v4669 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
   t34 = (v4686 ^ v4621)
   t35 = (v4679 ^ v4652)
   t36 = (v4706 * v4641)
   t37 = (v4732 ^ v4730)
   t38 = (v4736 * v4730)
   t39 = (v4747 >> 0x3c)
   t40 = (v4760 >> 0x2c)
   t41 = zext<?>(v4771)
   t42 = (v4764 >> (zext<64>(extract<7:0>(v4749)) & 0x3f))
   t43 = (v4774 ^ v4743)
   t44 = (v4792 ^ v4790)
   t45 = (v4794 * v4790)
   t46 = (v4805 >> 0x3c)
   t47 = (v4814 >> 0x2c)
   t48 = zext<?>(v4825)
   t49 = (v4818 >> (zext<64>(extract<7:0>(v4807)) & 0x3f))
   t50 = (v4788 * v4730)
   t51 = (v4828 ^ v4801)
   t52 = (v4839 * v4790)
   t53 = (v4713 ^ v4628)
   t54 = (v4846 ^ v4835)
   t55 = (v4864 ^ v4857)
   t56 = concat(0x0, ((v4878 == 0) ? 0x1 : 0x0))
   t57 = (v4919 ^ v4904)
   t58 = (v4921 * v4904)
   t59 = (v4932 >> 0x3c)
   t60 = (v4941 >> 0x2c)
   t61 = zext<?>(v4959)
   t62 = (v4952 >> (zext<64>(extract<7:0>(v4934)) & 0x3f))
   t63 = (v4962 ^ v4928)
   t64 = (v4969 * v4904)
   t65 = (v4976 ^ v4835)
   t66 = (v4998 ^ v4991)
   t67 = concat(0x0, ((v5012 == 0) ? 0x1 : 0x0))
   t68 = (v5040 ^ v5038)
   t69 = (v5042 * v5038)
   t70 = (v5053 >> 0x3c)
   t71 = (v5062 >> 0x2c)
   t72 = zext<?>(v5073)
   t73 = (v5066 >> (zext<64>(extract<7:0>(v5055)) & 0x3f))
   t74 = (v5076 ^ v5049)
   t75 = (v5083 * v5038)
   t76 = (v5090 ^ v4835)
   t77 = concat(0x0, ((v5123 == 1) ? 0x1 : 0x0))
   t78 = concat(0x0, ((v5123 == 0) ? 0x1 : 0x0))
   t79 = (v5157 ^ v5155)
   t80 = (v5161 * v5155)
   t81 = (v5172 >> 0x3c)
   t82 = (v5200 >> 0x2e)
   t83 = zext<?>(v5211)
   t84 = (v5204 >> (zext<64>(extract<7:0>(v5174)) & 0x3f))
   t85 = (v5214 ^ v5168)
   t86 = (v5230 ^ v5228)
   t87 = (v5232 * v5228)
   t88 = (v5243 >> 0x3c)
   t89 = (v5252 >> 0x2e)
   t90 = zext<?>(v5263)
   t91 = (v5256 >> (zext<64>(extract<7:0>(v5245)) & 0x3f))
   t92 = (v5221 * v5155)
   t93 = (v5266 ^ v5239)
   t94 = (v5277 * v5228)
   t95 = (v5273 ^ v5284)
   t96 = concat(0x0, ((v5312 == 1) ? 0x1 : 0x0))
   t97 = (v5318 ^ v5316)
   t98 = (v5331 * v5316)
   t99 = (v5342 >> 0x3c)
  t100 = (v5351 >> 0x2e)
  t101 = zext<?>(v5366)
  t102 = (v5359 >> (zext<64>(extract<7:0>(v5344)) & 0x3f))
  t103 = (v5369 ^ v5338)
  t104 = (v5376 * v5316)
  t105 = (v5383 ^ v5295)
  t106 = concat(0x3f48a37bf9327b, ((v5413 == 1) ? 0x1 : 0x0))
  t107 = (v5419 ^ v5417)
  t108 = (v5421 * v5417)
  t109 = (v5432 >> 0x3c)
  t110 = (v5441 >> 0x2e)
  t111 = zext<?>(v5452)
  t112 = (v5445 >> (zext<64>(extract<7:0>(v5434)) & 0x3f))
  t113 = (v5455 ^ v5428)
  t114 = (v5462 * v5417)
  t115 = (v5469 ^ v5295)
  t116 = concat(0x0, ((v5495 == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, (0x1 | ((v5012 == 0) ? 0x1 : 0x0)))
  t118 = zext<?>(v5541)
  t119 = concat(extract<63:8>(v5542), (((v5123 == 0) ? 0x1 : 0x0) | v4901))
  t120 = concat(extract<63:8>(v5542), ((((v5123 == 0) ? 0x1 : 0x0) | v4901) | (0x1 | ((v5012 == 0) ? 0x1 : 0x0))))
  t121 = zext<?>(v5558)
  t122 = concat(extract<63:8>(v5559), (((v5495 == 1) ? 0x1 : 0x0) & ((v5413 == 1) ? 0x1 : 0x0)))
  t123 = concat(extract<63:8>(v5559), 0x0)
  t124 = zext<?>(v5585)
  t125 = (v5595 * v5588)
  t126 = (v5603 * v5601)
  t127 = extract<127:64>((zext<?>(v5603) * 0x809cf30369e25e18))
  t128 = (v5612 + v5597)
  t129 = (v5624 * v5622)
  t130 = extract<127:64>((zext<?>(v5624) * 0xf1270228c433b0b0))
  t131 = (v5635 * v5588)
  t132 = (v5633 + v5637)
  t133 = (v5651 * v5588)
  t134 = (v5659 * v5657)
  t135 = extract<127:64>((zext<?>(v5659) * 0xe7ee1c3463a8d796))
  t136 = (v5662 + v5653)
  t137 = (v5661 + v5674)
  t138 = ((v5697 + v5666) + zext<?>(v5678))
  t139 = (v5718 + v5631)
  t140 = ((v5741 + v5641) + zext<?>(v5722))
  t141 = (v5762 + v5610)
  t142 = ((v5785 + v5614) + zext<?>(v5766))
  t143 = (v5806 ^ v4850)
  t144 = concat(0x0, ((v5820 == 1) ? 0x1 : 0x0))
  t145 = (v5848 | v4873)
  t146 = concat(extract<63:8>(v5850), ((v5855 == 1) ? 0x1 : 0x0))
  t147 = concat(extract<63:8>(v5850), 0x0)
  t148 = concat(0x0, (((v5312 == 1) ? 0x1 : 0x0) & ((v5413 == 1) ? 0x1 : 0x0)))
  t149 = (v5815 | v4688)
  t150 = (v5989 | v5996)
  t151 = concat(extract<63:8>(v5998), ((v6003 == 0) ? 0x1 : 0x0))
  t152 = concat(extract<63:8>(v5998), (((v6003 == 0) ? 0x1 : 0x0) | 0x1))
  t153 = concat(extract<63:8>(v5998), ((((v6003 == 0) ? 0x1 : 0x0) | 0x1) & 0x53))
  t154 = zext<?>(v6049)
  t155 = (v6059 * v6052)
  t156 = (v6065 + v6061)
  t157 = (v6067 * v2057)
  t158 = (v6155 - v6221)
  t159 = (v6239 + v6258)
  t160 = (v6183 + v6279)
  t161 = zext<?>(v6336)
  t162 = zext<?>(v6339)
  t163 = zext<?>(v6347)
  t164 = zext<?>(v6350)
  t165 = (v6358 >> 0x1f)
  t166 = zext<?>(v6367)
  t167 = zext<?>(v6370)
  t168 = zext<?>(v6386)
  t169 = zext<?>(v6397)
  t170 = (v6387 << 0x1f)
  t171 = (v6405 | v6351)
  t172 = (v6419 >> 0x3e)
  t173 = concat(extract<63:8>(v6423), (extract<7:0>(v6423) + zext<?>(v6432)))
  t174 = (v6446 & v6412)
  t175 = zext<?>(v6456)
  t176 = (v6457 << 0x3e)
  t177 = (v6448 | v6459)
  t178 = (v6482 - v6466)
  t179 = concat(0x0, ((v6622 == 1) ? 0x1 : 0x0))
  t180 = (v6650 ^ v6648)
  t181 = (v6652 * v6648)
  t182 = (v6663 >> 0x3c)
  t183 = concat(extract<63:8>(v6659), 0xc6)
  t184 = (v6672 >> 0x6)
  t185 = zext<?>(v6685)
  t186 = (v6678 >> (zext<64>(extract<7:0>(v6665)) & 0x3f))
  t187 = (v6688 ^ v6674)
  t188 = (v6717 * v6648)
  t189 = (v6724 ^ v4519)
  t190 = (v6751 + v6743)
  t191 = (v6763 ^ v6761)
  t192 = (v6765 * v6761)
  t193 = (v6776 >> 0x3c)
  t194 = (v6785 >> 0x2c)
  t195 = zext<?>(v6796)
  t196 = (v6789 >> (zext<64>(extract<7:0>(v6778)) & 0x3f))
  t197 = (v6799 ^ v6772)
  t198 = (v6818 * v6761)
  t199 = (v6825 ^ v4835)
  t200 = (v6891 + v6829)
  t201 = (v6936 + v6928)
  t202 = (v6950 ^ v6946)
  t203 = (v6952 * v6946)
  t204 = (v6963 >> 0x3c)
  t205 = concat(extract<63:8>(v6901), 0xee)
  t206 = (v6972 >> 0x2e)
  t207 = zext<?>(v6983)
  t208 = (v6976 >> (zext<64>(extract<7:0>(v6965)) & 0x3f))
  t209 = (v6986 ^ v6959)
  t210 = (v6993 * v6946)
  t211 = (v7000 ^ v5295)
  t212 = (v6899 + v7004)
  t213 = (v7092 + v7084)
  t214 = (v7153 * v7155)
  t215 = (v7155 - v6948)
  t216 = (v7226 - v7218)
  t217 = (v7270 | v5025)
  t218 = (v7281 | v5138)
  t219 = (v7288 | v7272)
  t220 = (v7320 * v7302)
  t221 = (v7326 + v7322)
  t222 = (v7328 * v7336)
  t223 = -(v7218)
  t224 = (v7336 - v7218)
  t225 = (v7157 - v7218)
  t226 = (v7650 * v7302)
  t227 = (v7656 + v7652)
  t228 = (v7658 * v4034)
  t229 = (v7990 - v7992)
  t230 = (v8015 + v8017)
  t231 = (v8039 * v6155)
  t232 = (v8041 + v8017)
  t233 = (v8045 - v7992)
  t234 = (v8203 + v8195)
  t235 = extract<63:56>(v2048)
  t236 = extract<55:48>(v2048)
  t237 = extract<47:40>(v2048)
  t238 = extract<39:32>(v2048)
  t239 = extract<31:24>(v2048)
  t240 = extract<23:16>(v2048)
  t241 = extract<15:8>(v2048)
  t242 = extract<63:56>(v2050)
  t243 = extract<55:48>(v2050)
  t244 = extract<47:40>(v2050)
  t245 = extract<39:32>(v2050)
  t246 = extract<31:24>(v2050)
  t247 = extract<23:16>(v2050)
  t248 = extract<15:8>(v2050)
  t249 = extract<63:56>(v2054)
  t250 = extract<55:48>(v2054)
  t251 = extract<47:40>(v2054)
  t252 = extract<39:32>(v2054)
  t253 = extract<31:24>(v2054)
  t254 = extract<23:16>(v2054)
  t255 = extract<15:8>(v2054)
  t256 = extract<63:56>(v2058)
  t257 = extract<55:48>(v2058)
  t258 = extract<47:40>(v2058)
  t259 = extract<39:32>(v2058)
  t260 = extract<31:24>(v2058)
  t261 = extract<23:16>(v2058)
  t262 = extract<15:8>(v2058)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2051)
  t271 = extract<55:48>(v2051)
  t272 = extract<47:40>(v2051)
  t273 = extract<39:32>(v2051)
  t274 = extract<31:24>(v2051)
  t275 = extract<23:16>(v2051)
  t276 = extract<15:8>(v2051)
  t277 = extract<63:56>(v2053)
  t278 = extract<55:48>(v2053)
  t279 = extract<47:40>(v2053)
  t280 = extract<39:32>(v2053)
  t281 = extract<31:24>(v2053)
  t282 = extract<23:16>(v2053)
  t283 = extract<15:8>(v2053)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2057)
  t292 = extract<55:48>(v2057)
  t293 = extract<47:40>(v2057)
  t294 = extract<39:32>(v2057)
  t295 = extract<31:24>(v2057)
  t296 = extract<23:16>(v2057)
  t297 = extract<15:8>(v2057)
  t298 = extract<63:56>(v2403)
  t299 = extract<55:48>(v2403)
  t300 = extract<47:40>(v2403)
  t301 = extract<39:32>(v2403)
  t302 = extract<31:24>(v2403)
  t303 = extract<23:16>(v2403)
  t304 = extract<15:8>(v2403)
  t305 = extract<63:56>(v2059)
  t306 = extract<55:48>(v2059)
  t307 = extract<47:40>(v2059)
  t308 = extract<39:32>(v2059)
  t309 = extract<31:24>(v2059)
  t310 = extract<23:16>(v2059)
  t311 = extract<15:8>(v2059)
  t312 = extract<63:56>(v2049)
  t313 = extract<55:48>(v2049)
  t314 = extract<47:40>(v2049)
  t315 = extract<39:32>(v2049)
  t316 = extract<31:24>(v2049)
  t317 = extract<23:16>(v2049)
  t318 = extract<15:8>(v2049)
  t319 = extract<31:0>(v4407)
  t320 = extract<31:0>(v4480)
  t321 = extract<63:56>(v4465)
  t322 = extract<55:48>(v4465)
  t323 = extract<47:40>(v4465)
  t324 = extract<39:32>(v4465)
  t325 = extract<31:24>(v4465)
  t326 = extract<23:16>(v4465)
  t327 = extract<15:8>(v4465)
  t328 = extract<31:0>(v4558)
  t329 = extract<63:56>(v4592)
  t330 = extract<55:48>(v4592)
  t331 = extract<47:40>(v4592)
  t332 = extract<39:32>(v4592)
  t333 = extract<31:24>(v4592)
  t334 = extract<23:16>(v4592)
  t335 = extract<15:8>(v4592)
  t336 = extract<63:56>(v4519)
  t337 = extract<55:48>(v4519)
  t338 = extract<47:40>(v4519)
  t339 = extract<39:32>(v4519)
  t340 = extract<31:24>(v4519)
  t341 = extract<23:16>(v4519)
  t342 = extract<15:8>(v4519)
  t343 = extract<31:0>(v4658)
  t344 = extract<63:56>(v4688)
  t345 = extract<55:48>(v4688)
  t346 = extract<47:40>(v4688)
  t347 = extract<39:32>(v4688)
  t348 = extract<31:24>(v4688)
  t349 = extract<23:16>(v4688)
  t350 = extract<15:8>(v4688)
  t351 = extract<31:0>(v4749)
  t352 = extract<31:0>(v4807)
  t353 = extract<63:56>(v4873)
  t354 = extract<55:48>(v4873)
  t355 = extract<47:40>(v4873)
  t356 = extract<39:32>(v4873)
  t357 = extract<31:24>(v4873)
  t358 = extract<23:16>(v4873)
  t359 = extract<15:8>(v4873)
  t360 = extract<63:56>(v4734)
  t361 = extract<55:48>(v4734)
  t362 = extract<47:40>(v4734)
  t363 = extract<39:32>(v4734)
  t364 = extract<31:24>(v4734)
  t365 = extract<23:16>(v4734)
  t366 = extract<15:8>(v4734)
  t367 = extract<31:0>(v4934)
  t368 = extract<63:56>(v4835)
  t369 = extract<55:48>(v4835)
  t370 = extract<47:40>(v4835)
  t371 = extract<39:32>(v4835)
  t372 = extract<31:24>(v4835)
  t373 = extract<23:16>(v4835)
  t374 = extract<15:8>(v4835)
  t375 = extract<63:56>(v5007)
  t376 = extract<55:48>(v5007)
  t377 = extract<47:40>(v5007)
  t378 = extract<39:32>(v5007)
  t379 = extract<31:24>(v5007)
  t380 = extract<23:16>(v5007)
  t381 = extract<15:8>(v5007)
  t382 = extract<31:0>(v5055)
  t383 = (v5094 - v5101)
  t384 = extract<31:0>(v5174)
  t385 = extract<31:0>(v5245)
  t386 = (v5288 - v5297)
  t387 = extract<63:56>(v5159)
  t388 = extract<55:48>(v5159)
  t389 = extract<47:40>(v5159)
  t390 = extract<39:32>(v5159)
  t391 = extract<31:24>(v5159)
  t392 = extract<23:16>(v5159)
  t393 = extract<15:8>(v5159)
  t394 = extract<31:0>(v5344)
  t395 = extract<63:56>(v5295)
  t396 = extract<55:48>(v5295)
  t397 = extract<47:40>(v5295)
  t398 = extract<39:32>(v5295)
  t399 = extract<31:24>(v5295)
  t400 = extract<23:16>(v5295)
  t401 = extract<15:8>(v5295)
  t402 = (v5387 - v5405)
  t403 = extract<31:0>(v5434)
  t404 = (v5473 - v5480)
  t405 = extract<31:0>(v5140)
  t406 = extract<31:0>(v5499)
  t407 = ((((v5123 == 0) ? 0x1 : 0x0) | v4901) | (0x1 | ((v5012 == 0) ? 0x1 : 0x0)))
  t408 = zext<?>(v5584)
  t409 = extract<63:56>(v5676)
  t410 = extract<55:48>(v5676)
  t411 = extract<47:40>(v5676)
  t412 = extract<39:32>(v5676)
  t413 = extract<31:24>(v5676)
  t414 = extract<23:16>(v5676)
  t415 = extract<15:8>(v5676)
  t416 = extract<63:56>(v5699)
  t417 = extract<55:48>(v5699)
  t418 = extract<47:40>(v5699)
  t419 = extract<39:32>(v5699)
  t420 = extract<31:24>(v5699)
  t421 = extract<23:16>(v5699)
  t422 = extract<15:8>(v5699)
  t423 = extract<63:56>(v5720)
  t424 = extract<55:48>(v5720)
  t425 = extract<47:40>(v5720)
  t426 = extract<39:32>(v5720)
  t427 = extract<31:24>(v5720)
  t428 = extract<23:16>(v5720)
  t429 = extract<15:8>(v5720)
  t430 = extract<63:56>(v5743)
  t431 = extract<55:48>(v5743)
  t432 = extract<47:40>(v5743)
  t433 = extract<39:32>(v5743)
  t434 = extract<31:24>(v5743)
  t435 = extract<23:16>(v5743)
  t436 = extract<15:8>(v5743)
  t437 = extract<63:56>(v5764)
  t438 = extract<55:48>(v5764)
  t439 = extract<47:40>(v5764)
  t440 = extract<39:32>(v5764)
  t441 = extract<31:24>(v5764)
  t442 = extract<23:16>(v5764)
  t443 = extract<15:8>(v5764)
  t444 = extract<63:56>(v5787)
  t445 = extract<55:48>(v5787)
  t446 = extract<47:40>(v5787)
  t447 = extract<39:32>(v5787)
  t448 = extract<31:24>(v5787)
  t449 = extract<23:16>(v5787)
  t450 = extract<15:8>(v5787)
  t451 = ((((v6003 == 0) ? 0x1 : 0x0) | 0x1) & 0x53)
  t452 = zext<?>(v6048)
  t453 = extract<63:56>(v6075)
  t454 = extract<55:48>(v6075)
  t455 = extract<47:40>(v6075)
  t456 = extract<39:32>(v6075)
  t457 = extract<31:24>(v6075)
  t458 = extract<23:16>(v6075)
  t459 = extract<15:8>(v6075)
  t460 = extract<63:56>(v6103)
  t461 = extract<55:48>(v6103)
  t462 = extract<47:40>(v6103)
  t463 = extract<39:32>(v6103)
  t464 = extract<31:24>(v6103)
  t465 = extract<23:16>(v6103)
  t466 = extract<15:8>(v6103)
  t467 = extract<63:56>(v6129)
  t468 = extract<55:48>(v6129)
  t469 = extract<47:40>(v6129)
  t470 = extract<39:32>(v6129)
  t471 = extract<31:24>(v6129)
  t472 = extract<23:16>(v6129)
  t473 = extract<15:8>(v6129)
  t474 = extract<63:56>(v6155)
  t475 = extract<55:48>(v6155)
  t476 = extract<47:40>(v6155)
  t477 = extract<39:32>(v6155)
  t478 = extract<31:24>(v6155)
  t479 = extract<23:16>(v6155)
  t480 = extract<15:8>(v6155)
  t481 = extract<63:56>(v6239)
  t482 = extract<55:48>(v6239)
  t483 = extract<47:40>(v6239)
  t484 = extract<39:32>(v6239)
  t485 = extract<31:24>(v6239)
  t486 = extract<23:16>(v6239)
  t487 = extract<15:8>(v6239)
  t488 = extract<63:56>(v6298)
  t489 = extract<55:48>(v6298)
  t490 = extract<47:40>(v6298)
  t491 = extract<39:32>(v6298)
  t492 = extract<31:24>(v6298)
  t493 = extract<23:16>(v6298)
  t494 = extract<15:8>(v6298)
  t495 = extract<31:0>(v6334)
  t496 = (v6336 & 0x7fffffff)
  t497 = extract<31:0>((0x18 + v6334))
  t498 = (v6347 & 0x7fffffff)
  t499 = extract<31:0>(v6360)
  t500 = (v6367 & 0x7fffffff)
  t501 = (v6350 - v6339)
  t502 = (extract<31:0>(v6360) + zext<?>(v6380))
  t503 = (v6386 & 0x7fffffff)
  t504 = (v6397 - v6370)
  t505 = (extract<7:0>(v6423) + zext<?>(v6432))
  t506 = zext<?>(v6455)
  t507 = extract<63:56>((v4688 | v5996))
  t508 = extract<55:48>((v4688 | v5996))
  t509 = extract<47:40>((v4688 | v5996))
  t510 = extract<39:32>((v4688 | v5996))
  t511 = extract<31:24>((v4688 | v5996))
  t512 = extract<23:16>((v4688 | v5996))
  t513 = extract<15:8>((v4688 | v5996))
  t514 = (v4688 | v5996)
  t515 = extract<31:0>(v6665)
  t516 = extract<31:0>(v6778)
  t517 = extract<63:56>(v6901)
  t518 = extract<55:48>(v6901)
  t519 = extract<47:40>(v6901)
  t520 = extract<39:32>(v6901)
  t521 = extract<31:24>(v6901)
  t522 = extract<23:16>(v6901)
  t523 = extract<15:8>(v6901)
  t524 = extract<31:0>(v6965)
  t525 = extract<63:56>(v7025)
  t526 = extract<55:48>(v7025)
  t527 = extract<47:40>(v7025)
  t528 = extract<39:32>(v7025)
  t529 = extract<31:24>(v7025)
  t530 = extract<23:16>(v7025)
  t531 = extract<15:8>(v7025)
  t532 = extract<63:56>(v7302)
  t533 = extract<55:48>(v7302)
  t534 = extract<47:40>(v7302)
  t535 = extract<39:32>(v7302)
  t536 = extract<31:24>(v7302)
  t537 = extract<23:16>(v7302)
  t538 = extract<15:8>(v7302)
  t539 = extract<63:56>(v7338)
  t540 = extract<55:48>(v7338)
  t541 = extract<47:40>(v7338)
  t542 = extract<39:32>(v7338)
  t543 = extract<31:24>(v7338)
  t544 = extract<23:16>(v7338)
  t545 = extract<15:8>(v7338)
  t546 = extract<63:56>(v7563)
  t547 = extract<55:48>(v7563)
  t548 = extract<47:40>(v7563)
  t549 = extract<39:32>(v7563)
  t550 = extract<31:24>(v7563)
  t551 = extract<23:16>(v7563)
  t552 = extract<15:8>(v7563)
  t553 = extract<63:56>(v7666)
  t554 = extract<55:48>(v7666)
  t555 = extract<47:40>(v7666)
  t556 = extract<39:32>(v7666)
  t557 = extract<31:24>(v7666)
  t558 = extract<23:16>(v7666)
  t559 = extract<15:8>(v7666)
  t560 = extract<63:56>(v7911)
  t561 = extract<55:48>(v7911)
  t562 = extract<47:40>(v7911)
  t563 = extract<39:32>(v7911)
  t564 = extract<31:24>(v7911)
  t565 = extract<23:16>(v7911)
  t566 = extract<15:8>(v7911)
  t567 = extract<63:56>(v7924)
  t568 = extract<55:48>(v7924)
  t569 = extract<47:40>(v7924)
  t570 = extract<39:32>(v7924)
  t571 = extract<31:24>(v7924)
  t572 = extract<23:16>(v7924)
  t573 = extract<15:8>(v7924)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fcc8f0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cea0c0: mov rbp, rsp
    rbp = v2770;

    // 0x140cea0ca: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140cea0d9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140cea165: add r8, rax
    r8 = v2809;

    // 0x140cea1b1: sub rax, rcx
    rax = v3041;

    // 0x140cea1c1: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140cea1d0: add r8, rcx
    r8 = v3073;

    // 0x140cea1d3: add r8, rdx
    r8 = v3081;

    // 0x140cea1e7: mov rsi, rax
    rsi = v3067;

    // 0x140cea202: mov rax, rsi
    rax = v3130;

    // 0x140cea208: mov rdi, rax
    rdi = v3141;

    // 0x140cea20b: mov r8, rdx
    r8 = v3142;

    // 0x140cea218: mov rax, rcx
    rax = v3123;

    // 0x140cea222: add rax, rdi
    rax = v3146;

    // 0x140cea253: mov r8, rax
    r8 = v3161;

    // 0x140cea25a: mov rsi, rax
    rsi = v3161;

    // 0x140cea29f: mov r10, rax
    r10 = v3161;

    // 0x140cea317: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140cea33e: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3067;

    // 0x140cea345: mov rbx, r13
    rbx = v3602;

    // 0x140cea34b: mov r11, r13
    r11 = v3602;

    // 0x140cea35c: mov rcx, rdx
    rcx = v3629;

    // 0x140cea36a: mov r9, r10
    r9 = v3642;

    // 0x140cea378: add r9, rdi
    r9 = v3655;

    // 0x140cea37b: mov r8, r9
    r8 = v3659;

    // 0x140cea37e: add r9, rcx
    r9 = v3635;

    // 0x140cea38e: add r14, r14
    r14 = v3679;

    // 0x140cea39b: add rcx, r9
    rcx = v3694;

    // 0x140cea39e: mov rsi, rcx
    rsi = v3696;

    // 0x140cea3a1: sub rcx, r14
    rcx = v3696;

    // 0x140cea3aa: mov r14, r13
    r14 = v3602;

    // 0x140cea3e8: mov r11, r9
    r11 = v3669;

    // 0x140cea3fb: mov r14, r10
    r14 = v3794;

    // 0x140cea453: sub r14, rax
    r14 = v3970;

    // 0x140cea456: add rax, r15
    rax = v3545;

    // 0x140cea45e: add r14, rax
    r14 = v3997;

    // 0x140cea474: mov rsi, rax
    rsi = v4028;

    // 0x140cea477: mov r9, rax
    r9 = v4028;

    // 0x140cea481: mov rax, rsi
    rax = v4043;

    // 0x140cea488: mov r11, qword ptr [rbp - 0x58]
    r11 = v2805;

    // 0x140cea495: mov rdi, rsi
    rdi = v4043;

    // 0x140cea4a5: mov r10, rdi
    r10 = v4095;

    // 0x140cea4b2: mov r8, r9
    r8 = v4034;

    // 0x140cea4bc: mov rax, r8
    rax = v4115;

    // 0x140cea4c3: mov rsi, r8
    rsi = v4115;

    // 0x140cea4e8: mov rdi, r9
    rdi = v4034;

    // 0x140cea4f9: mov rax, rdi
    rax = v4192;

    // 0x140cea500: mov r8, rdi
    r8 = v4192;

    // 0x140cea54a: mov rdi, r9
    rdi = v4034;

    // 0x140cea554: mov rax, rdi
    rax = v4303;

    // 0x140cea55b: mov r8, rdi
    r8 = v4303;

    // 0x140cea590: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140cea5a2: mov rdi, rax
    rdi = v4386;

    // 0x140cea5a5: mov r9, rax
    r9 = v4386;

    // 0x140cea5a8: xor rdi, rsi
    rdi = t1;

    // 0x140cea5ab: imul rdi, rsi
    rdi = t2;

    // 0x140cea5af: mov rax, rdi
    rax = v4401;

    // 0x140cea5b2: shr rax, 0x3c
    rax = t3;

    // 0x140cea5b6: mov r10, r11
    r10 = v4056;

    // 0x140cea5c2: mov rdx, rdi
    rdx = v4401;

    // 0x140cea5c7: shr rdx, cl
    rdx = t4;

    // 0x140cea5ca: mov ecx, eax
    rcx = t5;

    // 0x140cea5cc: shr rdx, cl
    rdx = t6;

    // 0x140cea5cf: xor rdx, rdi
    rdx = t7;

    // 0x140cea5dc: mov r8, r9
    r8 = v4392;

    // 0x140cea5df: mov r11, r9
    r11 = v4392;

    // 0x140cea5e2: xor r8, rdi
    r8 = t8;

    // 0x140cea5e5: imul r8, rdi
    r8 = t9;

    // 0x140cea5e9: mov rax, r8
    rax = v4474;

    // 0x140cea5ec: shr rax, 0x3c
    rax = t10;

    // 0x140cea5f0: mov r9, r8
    r9 = v4474;

    // 0x140cea5f5: shr r9, cl
    r9 = t11;

    // 0x140cea5f8: mov ecx, eax
    rcx = t12;

    // 0x140cea5fa: shr r9, cl
    r9 = t13;

    // 0x140cea5fd: imul rdx, rsi
    rdx = t14;

    // 0x140cea601: xor r9, r8
    r9 = t15;

    // 0x140cea604: imul r9, rdi
    r9 = t16;

    // 0x140cea608: xor rdx, r9
    rdx = t17;

    // 0x140cea615: mov r8, r11
    r8 = v4465;

    // 0x140cea61f: xor r8, rdi
    r8 = t18;

    // 0x140cea622: imul r8, rdi
    r8 = t19;

    // 0x140cea626: mov rax, r8
    rax = v4552;

    // 0x140cea629: shr rax, 0x3c
    rax = t20;

    // 0x140cea62d: mov rsi, r8
    rsi = v4552;

    // 0x140cea635: shr rsi, cl
    rsi = t21;

    // 0x140cea638: mov ecx, eax
    rcx = t22;

    // 0x140cea63a: shr rsi, cl
    rsi = t23;

    // 0x140cea647: xor rax, rdx
    rax = t24;

    // 0x140cea651: xor rsi, r8
    rsi = t25;

    // 0x140cea654: imul rsi, rdi
    rsi = t26;

    // 0x140cea658: xor rsi, r9
    rsi = t27;

    // 0x140cea65b: mov r8, r9
    r8 = v4519;

    // 0x140cea66f: mov rdi, r11
    rdi = v4465;

    // 0x140cea672: xor rdi, rdx
    rdi = t28;

    // 0x140cea675: imul rdi, rdx
    rdi = t29;

    // 0x140cea679: mov rax, rdi
    rax = v4652;

    // 0x140cea67c: shr rax, 0x3c
    rax = t30;

    // 0x140cea680: mov r13, rdi
    r13 = v4652;

    // 0x140cea685: shr r13, cl
    r13 = t31;

    // 0x140cea688: mov ecx, eax
    rcx = t32;

    // 0x140cea68a: shr r13, cl
    r13 = t33;

    // 0x140cea697: xor rax, rsi
    rax = t34;

    // 0x140cea69e: xor r13, rdi
    r13 = t35;

    // 0x140cea6a1: imul r13, rdx
    r13 = t36;

    // 0x140cea6a5: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140cea6be: mov rsi, rax
    rsi = v4717;

    // 0x140cea6c1: mov r14, rax
    r14 = v4717;

    // 0x140cea6c4: xor rsi, rdx
    rsi = t37;

    // 0x140cea6c7: imul rsi, rdx
    rsi = t38;

    // 0x140cea6cb: mov rax, rsi
    rax = v4743;

    // 0x140cea6ce: shr rax, 0x3c
    rax = t39;

    // 0x140cea6d6: mov r9, r10
    r9 = v4414;

    // 0x140cea6d9: mov rdi, rsi
    rdi = v4743;

    // 0x140cea6de: shr rdi, cl
    rdi = t40;

    // 0x140cea6e1: mov ecx, eax
    rcx = t41;

    // 0x140cea6e3: shr rdi, cl
    rdi = t42;

    // 0x140cea6e6: xor rdi, rsi
    rdi = t43;

    // 0x140cea6e9: mov r10, rdi
    r10 = v4781;

    // 0x140cea6f6: mov rdi, r14
    rdi = v4734;

    // 0x140cea6f9: xor rdi, rsi
    rdi = t44;

    // 0x140cea6fc: imul rdi, rsi
    rdi = t45;

    // 0x140cea700: mov rax, rdi
    rax = v4801;

    // 0x140cea703: shr rax, 0x3c
    rax = t46;

    // 0x140cea707: mov r11, rdi
    r11 = v4801;

    // 0x140cea70c: shr r11, cl
    r11 = t47;

    // 0x140cea70f: mov ecx, eax
    rcx = t48;

    // 0x140cea711: shr r11, cl
    r11 = t49;

    // 0x140cea714: imul r10, rdx
    r10 = t50;

    // 0x140cea718: xor r11, rdi
    r11 = t51;

    // 0x140cea71b: imul r11, rsi
    r11 = t52;

    // 0x140cea71f: xor r13, r8
    r13 = t53;

    // 0x140cea722: xor r11, r10
    r11 = t54;

    // 0x140cea731: xor rcx, r11
    rcx = t55;

    // 0x140cea738: setne al
    rax = t56;

    // 0x140cea749: mov r8, r14
    r8 = v4734;

    // 0x140cea753: mov rsi, r14
    rsi = v4734;

    // 0x140cea756: xor rsi, rdx
    rsi = t57;

    // 0x140cea759: imul rsi, rdx
    rsi = t58;

    // 0x140cea75d: mov rax, rsi
    rax = v4928;

    // 0x140cea760: shr rax, 0x3c
    rax = t59;

    // 0x140cea764: mov rdi, rsi
    rdi = v4928;

    // 0x140cea76f: shr rdi, cl
    rdi = t60;

    // 0x140cea772: mov ecx, eax
    rcx = t61;

    // 0x140cea774: shr rdi, cl
    rdi = t62;

    // 0x140cea777: xor rdi, rsi
    rdi = t63;

    // 0x140cea77a: imul rdi, rdx
    rdi = t64;

    // 0x140cea785: xor rdi, r10
    rdi = t65;

    // 0x140cea795: xor rcx, rdi
    rcx = t66;

    // 0x140cea79c: setne r14b
    r14 = t67;

    // 0x140cea7b1: mov rsi, r8
    rsi = v4906;

    // 0x140cea7b4: xor rsi, rdx
    rsi = t68;

    // 0x140cea7b7: imul rsi, rdx
    rsi = t69;

    // 0x140cea7bb: mov rax, rsi
    rax = v5049;

    // 0x140cea7be: shr rax, 0x3c
    rax = t70;

    // 0x140cea7c2: mov rdi, rsi
    rdi = v5049;

    // 0x140cea7c7: shr rdi, cl
    rdi = t71;

    // 0x140cea7ca: mov ecx, eax
    rcx = t72;

    // 0x140cea7cc: shr rdi, cl
    rdi = t73;

    // 0x140cea7cf: xor rdi, rsi
    rdi = t74;

    // 0x140cea7d2: imul rdi, rdx
    rdi = t75;

    // 0x140cea7d6: xor rdi, r10
    rdi = t76;

    // 0x140cea7ea: sete cl
    rcx = t77;

    // 0x140cea7f1: setne dl
    rdx = t78;

    // 0x140cea7f4: mov r15, rdx
    r15 = v5138;

    // 0x140cea7fe: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140cea810: mov rdi, rax
    rdi = v5153;

    // 0x140cea813: mov rbx, rax
    rbx = v5153;

    // 0x140cea816: xor rdi, r10
    rdi = t79;

    // 0x140cea819: imul rdi, r10
    rdi = t80;

    // 0x140cea81d: mov rax, rdi
    rax = v5168;

    // 0x140cea820: shr rax, 0x3c
    rax = t81;

    // 0x140cea824: mov r12, r9
    r12 = v4758;

    // 0x140cea830: mov rsi, rdi
    rsi = v5168;

    // 0x140cea835: shr rsi, cl
    rsi = t82;

    // 0x140cea838: mov ecx, eax
    rcx = t83;

    // 0x140cea83a: shr rsi, cl
    rsi = t84;

    // 0x140cea83d: xor rsi, rdi
    rsi = t85;

    // 0x140cea84a: mov rax, rbx
    rax = v5159;

    // 0x140cea84d: xor rax, r8
    rax = t86;

    // 0x140cea850: imul rax, r8
    rax = t87;

    // 0x140cea854: mov rdi, rax
    rdi = v5239;

    // 0x140cea857: shr rdi, 0x3c
    rdi = t88;

    // 0x140cea85b: mov r11, rax
    r11 = v5239;

    // 0x140cea860: shr r11, cl
    r11 = t89;

    // 0x140cea863: mov ecx, edi
    rcx = t90;

    // 0x140cea865: shr r11, cl
    r11 = t91;

    // 0x140cea868: imul rsi, r10
    rsi = t92;

    // 0x140cea86c: xor r11, rax
    r11 = t93;

    // 0x140cea86f: imul r11, r8
    r11 = t94;

    // 0x140cea873: xor rsi, r11
    rsi = t95;

    // 0x140cea876: mov r10, r11
    r10 = v5284;

    // 0x140cea888: sete dil
    rdi = t96;

    // 0x140cea896: mov rsi, rbx
    rsi = v5159;

    // 0x140cea8a0: xor rsi, r8
    rsi = t97;

    // 0x140cea8a3: imul rsi, r8
    rsi = t98;

    // 0x140cea8a7: mov rax, rsi
    rax = v5338;

    // 0x140cea8aa: shr rax, 0x3c
    rax = t99;

    // 0x140cea8ae: mov r11, rsi
    r11 = v5338;

    // 0x140cea8b6: shr r11, cl
    r11 = t100;

    // 0x140cea8b9: mov ecx, eax
    rcx = t101;

    // 0x140cea8bb: shr r11, cl
    r11 = t102;

    // 0x140cea8be: xor r11, rsi
    r11 = t103;

    // 0x140cea8c1: imul r11, r8
    r11 = t104;

    // 0x140cea8c5: xor r11, r10
    r11 = t105;

    // 0x140cea8dc: sete r9b
    r9 = t106;

    // 0x140cea8ea: mov rsi, rbx
    rsi = v5159;

    // 0x140cea8ed: xor rsi, r8
    rsi = t107;

    // 0x140cea8f0: imul rsi, r8
    rsi = t108;

    // 0x140cea8f4: mov rax, rsi
    rax = v5428;

    // 0x140cea8f7: shr rax, 0x3c
    rax = t109;

    // 0x140cea8fb: mov r11, rsi
    r11 = v5428;

    // 0x140cea900: shr r11, cl
    r11 = t110;

    // 0x140cea903: mov ecx, eax
    rcx = t111;

    // 0x140cea905: shr r11, cl
    r11 = t112;

    // 0x140cea908: xor r11, rsi
    r11 = t113;

    // 0x140cea90b: imul r11, r8
    r11 = t114;

    // 0x140cea90f: xor r11, r10
    r11 = t115;

    // 0x140cea921: sete cl
    rcx = t116;

    // 0x140cea924: mov rsi, rcx
    rsi = v5497;

    // 0x140cea92e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3008;

    // 0x140cea934: mov r8, r12
    r8 = v5181;

    // 0x140cea93f: or al, r14b
    rax = t117;

    // 0x140cea942: mov ecx, r15d
    rcx = t118;

    // 0x140cea945: or cl, byte ptr [rbp - 0x48]
    rcx = t119;

    // 0x140cea948: or cl, al
    rcx = t120;

    // 0x140cea94a: mov eax, esi
    rax = t121;

    // 0x140cea94c: and al, r9b
    rax = t122;

    // 0x140cea94f: and al, dl
    rax = t123;

    // 0x140cea956: movzx eax, cl
    rax = t124;

    // 0x140cea959: or rsi, rax
    rsi = v5586;

    // 0x140cea966: imul r14, rsi
    r14 = t125;

    // 0x140cea974: mov rax, rsi
    rax = v5588;

    // 0x140cea977: mul rcx
    rax = t126;
    rdx = t127;

    // 0x140cea97a: mov r11, rax
    r11 = v5605;

    // 0x140cea97d: mov rcx, rdx
    rcx = v5606;

    // 0x140cea980: add rcx, r14
    rcx = t128;

    // 0x140cea98d: mov rax, rsi
    rax = v5588;

    // 0x140cea990: mul rdx
    rax = t129;
    rdx = t130;

    // 0x140cea993: mov r15, rax
    r15 = v5626;

    // 0x140cea996: mov r14, rdx
    r14 = v5627;

    // 0x140cea9a3: imul rax, rsi
    rax = t131;

    // 0x140cea9a7: add r14, rax
    r14 = t132;

    // 0x140cea9aa: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x140cea9bb: imul r12, rsi
    r12 = t133;

    // 0x140cea9c9: mov rax, rsi
    rax = v5588;

    // 0x140cea9cc: mul rdx
    rax = t134;
    rdx = t135;

    // 0x140cea9cf: add rdx, r12
    rdx = t136;

    // 0x140cea9dc: add rax, rsi
    rax = t137;

    // 0x140cea9df: mov r12, rax
    r12 = v5676;

    // 0x140cea9f3: adc rax, rdx
    rax = t138;

    // 0x140ceaa07: add rax, r15
    rax = t139;

    // 0x140ceaa0a: mov r15, rax
    r15 = v5720;

    // 0x140ceaa1e: adc rax, r14
    rax = t140;

    // 0x140ceaa32: add rax, r11
    rax = t141;

    // 0x140ceaa35: mov r14, rax
    r14 = v5764;

    // 0x140ceaa49: adc rax, rcx
    rax = t142;

    // 0x140ceaa5f: xor rcx, r13
    rcx = t143;

    // 0x140ceaa62: sete al
    rax = t144;

    // 0x140ceaa6c: mov rax, r8
    rax = v5516;

    // 0x140ceaa71: mov r8, qword ptr [rbp - 0x40]
    r8 = v2938;

    // 0x140ceaa78: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5007;

    // 0x140ceaa7c: or rsi, qword ptr [rbp - 0x28]
    rsi = t145;

    // 0x140ceaa80: sete sil
    rsi = t146;

    // 0x140ceaa84: and sil, r8b
    rsi = t147;

    // 0x140ceaa8b: mov r8, qword ptr [rbp - 0x18]
    r8 = v5125;

    // 0x140ceaa96: and dil, r9b
    rdi = t148;

    // 0x140ceaa99: mov r11, qword ptr [rbp - 0x10]
    r11 = v3008;

    // 0x140ceaaa4: mov r9, qword ptr [rbp - 0x98]
    r9 = v5497;

    // 0x140ceaad7: or rbx, rdi
    rbx = v5947;

    // 0x140ceaae0: or rcx, qword ptr [rbp - 0x30]
    rcx = t149;

    // 0x140ceaae4: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4592;

    // 0x140ceaaeb: or rcx, r14
    rcx = t150;

    // 0x140ceaaee: setne cl
    rcx = t151;

    // 0x140ceaaf1: or cl, dl
    rcx = t152;

    // 0x140ceaaf3: and cl, sil
    rcx = t153;

    // 0x140ceaaf6: mov rdx, rbx
    rdx = v5973;

    // 0x140ceaaf9: or rdx, r8
    rdx = v5870;

    // 0x140ceab00: or rdx, r9
    rdx = v5908;

    // 0x140ceab03: movzx ecx, cl
    rcx = t154;

    // 0x140ceab06: or rdx, rcx
    rdx = v6050;

    // 0x140ceab13: imul rcx, rdx
    rcx = t155;

    // 0x140ceab21: add rdx, rcx
    rdx = t156;

    // 0x140ceab24: imul rdx, qword ptr [r10 + 0x120]
    rdx = t157;

    // 0x140ceab33: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x140ceab3a: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x140ceab50: mov rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x140ceab69: mov rdi, qword ptr [r10 + 0x170]
    rdi = v2049;

    // 0x140ceab8c: mov r9, qword ptr [r10 + 0x150]
    r9 = v2403;

    // 0x140ceaba4: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3089;

    // 0x140ceabab: mov r10, qword ptr [rbp - 0x70]
    r10 = v4009;

    // 0x140ceabd2: sub rdi, rcx
    rdi = t158;

    // 0x140ceabe6: lea rcx, [rdi + rdx]
    rcx = t159;

    // 0x140ceabea: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4368;

    // 0x140ceabf9: sub rdx, rcx
    rdx = v6258;

    // 0x140ceac03: add r9, rdx
    r9 = t160;

    // 0x140ceac1d: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4734;

    // 0x140ceac24: mov esi, r8d
    rsi = t161;

    // 0x140ceac27: and esi, edx
    rsi = t162;

    // 0x140ceac29: lea edi, [r8 + 0x18]
    rdi = t163;

    // 0x140ceac2d: and edi, edx
    rdi = t164;

    // 0x140ceac2f: mov rcx, r8
    rcx = v6334;

    // 0x140ceac32: shr rcx, 0x1f
    rcx = t165;

    // 0x140ceac36: mov ebx, ecx
    rbx = t166;

    // 0x140ceac38: and ebx, edx
    rbx = t167;

    // 0x140ceac3c: adc ecx, 0
    rcx = t168;

    // 0x140ceac3f: mov esi, ecx
    rsi = t168;

    // 0x140ceac41: and esi, edx
    rsi = t169;

    // 0x140ceac43: shl rcx, 0x1f
    rcx = t170;

    // 0x140ceac47: or rcx, rdi
    rcx = t171;

    // 0x140ceac4a: mov rdx, r8
    rdx = v6334;

    // 0x140ceac4d: mov r10, r8
    r10 = v6334;

    // 0x140ceac50: shr rdx, 0x3e
    rdx = t172;

    // 0x140ceac56: adc dl, 0
    rdx = t173;

    // 0x140ceac63: and rdi, rcx
    rdi = t174;

    // 0x140ceac66: movzx ecx, dl
    rcx = t175;

    // 0x140ceac69: shl rcx, 0x3e
    rcx = t176;

    // 0x140ceac6d: or rdi, rcx
    rdi = t177;

    // 0x140ceac70: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2908;

    // 0x140ceac74: or rcx, r11
    rcx = v6473;

    // 0x140ceac7e: sub r11, rdi
    r11 = t178;

    // 0x140ceac81: imul r11, rcx
    r11 = v6484;

    // 0x140ceac8f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4034;

    // 0x140ceac9d: mov rdx, r8
    rdx = v6507;

    // 0x140ceaca4: mov r9, r8
    r9 = v6507;

    // 0x140ceacd2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2847;

    // 0x140ceace2: sub rsi, r8
    rsi = v6592;

    // 0x140ceace9: mov rbx, rax
    rbx = v6585;

    // 0x140ceacf8: sete cl
    rcx = t179;

    // 0x140ceacfd: mov rax, rdx
    rax = v6639;

    // 0x140cead0a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4465;

    // 0x140cead11: xor rcx, rdi
    rcx = t180;

    // 0x140cead14: imul rcx, rdi
    rcx = t181;

    // 0x140cead18: mov rdx, rcx
    rdx = v6659;

    // 0x140cead1b: shr rdx, 0x3c
    rdx = t182;

    // 0x140cead1f: mov r11, rcx
    r11 = v6659;

    // 0x140cead22: mov r9, rcx
    r9 = v6659;

    // 0x140cead25: mov cl, byte ptr [rbp - 1]
    rcx = t183;

    // 0x140cead28: shr r11, cl
    r11 = t184;

    // 0x140cead2b: mov ecx, edx
    rcx = t185;

    // 0x140cead2d: shr r11, cl
    r11 = t186;

    // 0x140cead33: mov rax, qword ptr [rbp - 0x90]
    rax = v5822;

    // 0x140cead43: xor r11, r9
    r11 = t187;

    // 0x140cead46: imul r11, rdi
    r11 = t188;

    // 0x140cead4a: xor r11, qword ptr [rbp - 0xd8]
    r11 = t189;

    // 0x140cead51: add rsi, r8
    rsi = v6579;

    // 0x140cead54: sub r11, rsi
    r11 = v6728;

    // 0x140cead61: add r8, r11
    r8 = t190;

    // 0x140cead6e: mov r11, r10
    r11 = v6421;

    // 0x140cead71: xor r11, rdi
    r11 = t191;

    // 0x140cead74: imul r11, rdi
    r11 = t192;

    // 0x140cead78: mov rdx, r11
    rdx = v6772;

    // 0x140cead7b: shr rdx, 0x3c
    rdx = t193;

    // 0x140cead7f: mov r10, r11
    r10 = v6772;

    // 0x140cead88: shr r10, cl
    r10 = t194;

    // 0x140cead8b: mov ecx, edx
    rcx = t195;

    // 0x140cead8d: shr r10, cl
    r10 = t196;

    // 0x140cead94: add r8, rsi
    r8 = v6735;

    // 0x140cead97: xor r10, r11
    r10 = t197;

    // 0x140cead9a: imul r10, rdi
    r10 = t198;

    // 0x140cead9e: xor r10, qword ptr [rbp - 0xd0]
    r10 = t199;

    // 0x140ceadaf: sub r15, r8
    r15 = v6836;

    // 0x140ceadb2: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5960;

    // 0x140ceadc4: mov rax, qword ptr [rbp - 0x38]
    rax = v6090;

    // 0x140ceadd3: mov rdx, rax
    rdx = v6854;

    // 0x140ceadd6: sub rdx, rcx
    rdx = v6879;

    // 0x140ceade6: mov r14, rdx
    r14 = v6881;

    // 0x140ceade9: add rcx, r10
    rcx = t200;

    // 0x140ceadf0: sub r10, r8
    r10 = v6829;

    // 0x140ceadf3: sub r10, r15
    r10 = v6920;

    // 0x140ceae00: add rsi, r10
    rsi = t201;

    // 0x140ceae0d: mov r12, qword ptr [rbp - 0x158]
    r12 = v5159;

    // 0x140ceae14: mov r10, r12
    r10 = v6948;

    // 0x140ceae17: xor r10, r9
    r10 = t202;

    // 0x140ceae1a: imul r10, r9
    r10 = t203;

    // 0x140ceae1e: mov rdx, r10
    rdx = v6959;

    // 0x140ceae21: shr rdx, 0x3c
    rdx = t204;

    // 0x140ceae25: mov r11, r10
    r11 = v6959;

    // 0x140ceae28: mov cl, byte ptr [rbp - 0x78]
    rcx = t205;

    // 0x140ceae2b: shr r11, cl
    r11 = t206;

    // 0x140ceae2e: mov ecx, edx
    rcx = t207;

    // 0x140ceae30: shr r11, cl
    r11 = t208;

    // 0x140ceae33: xor r11, r10
    r11 = t209;

    // 0x140ceae36: imul r11, r9
    r11 = t210;

    // 0x140ceae3a: xor r11, qword ptr [rbp - 0x148]
    r11 = t211;

    // 0x140ceae4a: add rcx, r8
    rcx = v6810;

    // 0x140ceae4d: add r14, r11
    r14 = t212;

    // 0x140ceae54: sub r11, r8
    r11 = v7004;

    // 0x140ceae57: sub r11, r15
    r11 = v7044;

    // 0x140ceae5a: sub r11, rsi
    r11 = v7052;

    // 0x140ceae67: sub rdx, rcx
    rdx = v7068;

    // 0x140ceae6a: mov r9, qword ptr [rbp - 0x40]
    r9 = v5947;

    // 0x140ceae72: sub r11, rdx
    r11 = v7060;

    // 0x140ceae7f: add rsi, r11
    rsi = t213;

    // 0x140ceae82: add rcx, rax
    rcx = v6854;

    // 0x140ceae85: add rcx, rdx
    rcx = v7102;

    // 0x140ceae95: mov r14, qword ptr [rbp - 0x98]
    r14 = v5908;

    // 0x140ceaea0: add rax, rsi
    rax = v7120;

    // 0x140ceaeb1: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6103;

    // 0x140ceaeb8: imul rcx, rdx
    rcx = t214;

    // 0x140ceaebc: sub rdx, r12
    rdx = t215;

    // 0x140ceaebf: mov rax, rbx
    rax = v6606;

    // 0x140ceaec6: mov r10, rbx
    r10 = v6606;

    // 0x140ceaec9: or r10, rdi
    r10 = v6846;

    // 0x140ceaecc: mov r15, rdi
    r15 = v6846;

    // 0x140ceaecf: mov rsi, r13
    rsi = v6262;

    // 0x140ceaed2: or r10, r13
    r10 = v6262;

    // 0x140ceaef5: add r12, rsi
    r12 = v6948;

    // 0x140ceaef8: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v6129;

    // 0x140ceaeff: sub rbx, r12
    rbx = t216;

    // 0x140ceaf06: add rsi, rbx
    rsi = v7236;

    // 0x140ceaf09: sub rdx, rsi
    rdx = v7161;

    // 0x140ceaf16: mov rax, qword ptr [rbp - 0x30]
    rax = v6624;

    // 0x140ceaf2c: mov rax, qword ptr [rbp - 0x48]
    rax = v4891;

    // 0x140ceaf30: or rax, qword ptr [rbp - 0x188]
    rax = t217;

    // 0x140ceaf37: mov r11, qword ptr [rbp - 0x20]
    r11 = v2908;

    // 0x140ceaf3b: or r11, r9
    r11 = v7279;

    // 0x140ceaf3e: or r11, qword ptr [rbp - 0x190]
    r11 = t218;

    // 0x140ceaf45: or r11, rax
    r11 = t219;

    // 0x140ceaf48: or r11, r14
    r11 = v7295;

    // 0x140ceaf59: imul rax, r11
    rax = t220;

    // 0x140ceaf67: add r11, rax
    r11 = t221;

    // 0x140ceaf6a: mov rax, qword ptr [rbp - 0xb0]
    rax = v4734;

    // 0x140ceaf71: imul r11, rax
    r11 = t222;

    // 0x140ceaf79: sub r13, r12
    r13 = t223;

    // 0x140ceaf7c: sub r13, rbx
    r13 = v7353;

    // 0x140ceaf7f: sub rsi, r12
    rsi = t223;

    // 0x140ceaf82: sub rsi, rbx
    rsi = v7369;

    // 0x140ceaf85: sub rax, r12
    rax = t224;

    // 0x140ceaf88: sub rax, rbx
    rax = v7385;

    // 0x140ceaf8b: sub rcx, r12
    rcx = t225;

    // 0x140ceaf8e: sub rcx, rbx
    rcx = v7401;

    // 0x140ceaf91: add rbx, r12
    rbx = v7218;

    // 0x140ceaf94: mov r11, rbx
    r11 = v7417;

    // 0x140ceaf97: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6699;

    // 0x140ceafa2: sub r13, rdx
    r13 = v7361;

    // 0x140ceafa5: sub rsi, rdx
    rsi = v7377;

    // 0x140ceafa8: sub rax, rdx
    rax = v7393;

    // 0x140ceafab: sub rcx, rdx
    rcx = v7409;

    // 0x140ceafae: add r11, rdx
    r11 = v7425;

    // 0x140ceafb5: sub rsi, r13
    rsi = v7441;

    // 0x140ceafb8: sub rax, r13
    rax = v7449;

    // 0x140ceafbb: sub rcx, r13
    rcx = v7457;

    // 0x140ceafbe: add r11, r13
    r11 = v7465;

    // 0x140ceafc6: sub rax, rsi
    rax = v7485;

    // 0x140ceafc9: sub rcx, rsi
    rcx = v7493;

    // 0x140ceafcc: add r11, rsi
    r11 = v7501;

    // 0x140ceafd3: sub rcx, rax
    rcx = v7521;

    // 0x140ceafd6: add r11, rax
    r11 = v7529;

    // 0x140ceafd9: mov r12, r14
    r12 = v7128;

    // 0x140ceafe0: add r11, rcx
    r11 = v7549;

    // 0x140ceafe3: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2673;

    // 0x140ceafea: mov rax, qword ptr [rbp - 0x10]
    rax = v7134;

    // 0x140ceaff5: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5787;

    // 0x140ceaffc: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6116;

    // 0x140ceb007: mov rax, qword ptr [rbp - 0x108]
    rax = v5764;

    // 0x140ceb011: add rdx, rcx
    rdx = v7601;

    // 0x140ceb014: add rdx, qword ptr [rbp - 0x110]
    rdx = v5932;

    // 0x140ceb02d: imul rax, qword ptr [rbp - 0x20]
    rax = t226;

    // 0x140ceb03c: add rcx, rax
    rcx = t227;

    // 0x140ceb03f: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t228;

    // 0x140ceb055: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v2792;

    // 0x140ceb064: add rax, rcx
    rax = v7683;

    // 0x140ceb078: add r14, r8
    r14 = v7712;

    // 0x140ceb080: sub r8, r14
    r8 = v7210;

    // 0x140ceb08d: add r13, r8
    r13 = v7734;

    // 0x140ceb090: mov r15, rbx
    r15 = v7427;

    // 0x140ceb097: sub r8, r13
    r8 = v7726;

    // 0x140ceb0a4: add rsi, r8
    rsi = v7758;

    // 0x140ceb0ac: mov rax, qword ptr [rbp - 0x18]
    rax = v5870;

    // 0x140ceb0b0: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6901;

    // 0x140ceb0b8: sub r8, rsi
    r8 = v7750;

    // 0x140ceb0c5: add rcx, r8
    rcx = v7788;

    // 0x140ceb0cc: or rax, r15
    rax = v7744;

    // 0x140ceb0cf: or r10, rax
    r10 = v7802;

    // 0x140ceb0dc: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3067;

    // 0x140ceb0e7: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v3545;

    // 0x140ceb0f8: lea r10, [rdx + r11]
    r10 = v7824;

    // 0x140ceb0fc: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v3970;

    // 0x140ceb103: sub r11, rdx
    r11 = v7848;

    // 0x140ceb106: sub rax, rdx
    rax = v7838;

    // 0x140ceb10d: add r10, r11
    r10 = v7846;

    // 0x140ceb110: sub rax, r11
    rax = v7858;

    // 0x140ceb117: add rax, r10
    rax = v7870;

    // 0x140ceb11a: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2673;

    // 0x140ceb128: mov rax, qword ptr [rbp - 0x170]
    rax = v6075;

    // 0x140ceb136: mov rax, qword ptr [rbp - 0x48]
    rax = v7338;

    // 0x140ceb141: mov r9, qword ptr [rbp - 0x198]
    r9 = v5743;

    // 0x140ceb148: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6142;

    // 0x140ceb153: mov rax, qword ptr [rbp - 0x118]
    rax = v5720;

    // 0x140ceb15d: add rdx, r9
    rdx = v7941;

    // 0x140ceb160: add rdx, qword ptr [rbp - 0x138]
    rdx = v6204;

    // 0x140ceb175: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6298;

    // 0x140ceb17c: mov r10, qword ptr [rbp - 0x130]
    r10 = v6221;

    // 0x140ceb183: sub rdx, r10
    rdx = t229;

    // 0x140ceb18b: mov rax, qword ptr [rbp - 0x80]
    rax = v6023;

    // 0x140ceb18f: or rax, r15
    rax = v7744;

    // 0x140ceb192: mov r9, qword ptr [rbp - 0x140]
    r9 = v6239;

    // 0x140ceb199: mov r15, qword ptr [rbp - 0x128]
    r15 = v6279;

    // 0x140ceb1a0: add r9, r15
    r9 = t230;

    // 0x140ceb1a3: sub r9, rdx
    r9 = v8019;

    // 0x140ceb1b4: imul rax, qword ptr [rbp - 0x150]
    rax = t231;

    // 0x140ceb1bc: add rax, r15
    rax = t232;

    // 0x140ceb1bf: sub rax, r10
    rax = t233;

    // 0x140ceb1c2: mov r15, r10
    r15 = v7992;

    // 0x140ceb1c5: mov r10, qword ptr [rbp - 0x70]
    r10 = v6264;

    // 0x140ceb1c9: add r10, r15
    r10 = v8061;

    // 0x140ceb1cc: sub rax, rdx
    rax = v8053;

    // 0x140ceb1cf: add r10, rdx
    r10 = v8065;

    // 0x140ceb1d2: sub rax, r9
    rax = v8073;

    // 0x140ceb1d5: add r10, r9
    r10 = v8081;

    // 0x140ceb1e9: add rdx, rax
    rdx = v8115;

    // 0x140ceb1f3: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v5699;

    // 0x140ceb1fa: mov rdx, qword ptr [rbp - 0x180]
    rdx = v6168;

    // 0x140ceb205: mov rax, qword ptr [rbp - 0x160]
    rax = v5676;

    // 0x140ceb20f: add rdx, r10
    rdx = v8142;

    // 0x140ceb212: add rdx, qword ptr [rbp - 0x88]
    rdx = v6317;

    // 0x140ceb227: mov rdx, rbx
    rdx = v7776;

    // 0x140ceb22a: mov r10, qword ptr [rbp - 0x78]
    r10 = v7025;

    // 0x140ceb22e: sub r10, rbx
    r10 = v8193;

    // 0x140ceb23b: add rax, r10
    rax = t234;

    // 0x140ceb23e: add rdx, qword ptr [rbp - 0x50]
    rdx = v6864;

    // 0x140ceb242: mov r10, rdx
    r10 = v8213;

    // 0x140ceb24f: add rdx, r10
    rdx = v8223;

    // 0x140ceb256: add rdx, rax
    rdx = v8225;

    // 0x140ceb279: sub r8, rcx
    r8 = v7780;

    // 0x140ceb286: add rax, r8
    rax = v8293;

    // 0x140ceb28e: sub r8, rax
    r8 = v8285;

    // 0x140ceb29b: add rdx, r8
    rdx = v8315;

    // 0x140ceb2a2: add rdi, qword ptr [rbp - 0x1b8]
    rdi = v3561;

    // 0x140ceb2a9: add rdi, r14
    rdi = v8329;

    // 0x140ceb2ac: add rdi, r13
    rdi = v8337;

    // 0x140ceb2af: add rdi, rsi
    rdi = v8345;

    // 0x140ceb2b2: add rdi, rcx
    rdi = v8353;

    // 0x140ceb2b5: add rdi, rax
    rdi = v8361;

    // 0x140ceb2b8: add rdi, rdx
    rdi = v8369;

    // 0x140ceb2cc: mov r12, r11
    r12 = v7898;

    // 0x140ceb2d6: pop rbp
    rbp = v2057;

    // 0x14042f7f0: mov rsp, r12
    rsp = v8403;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7563;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7666;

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
    rax = v7890;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7911;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7924;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8119;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042f800: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t235;
    *(uint8_t*)0x7fff001fee4e = t236;
    *(uint8_t*)0x7fff001fee4d = t237;
    *(uint8_t*)0x7fff001fee4c = t238;
    *(uint8_t*)0x7fff001fee4b = t239;
    *(uint8_t*)0x7fff001fee4a = t240;
    *(uint8_t*)0x7fff001fee49 = t241;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t242;
    *(uint8_t*)0x7fff001fee76 = t243;
    *(uint8_t*)0x7fff001fee75 = t244;
    *(uint8_t*)0x7fff001fee74 = t245;
    *(uint8_t*)0x7fff001fee73 = t246;
    *(uint8_t*)0x7fff001fee72 = t247;
    *(uint8_t*)0x7fff001fee71 = t248;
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
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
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
    *(uint8_t*)0x7fff001feecf = t256;
    *(uint8_t*)0x7fff001feece = t257;
    *(uint8_t*)0x7fff001feecd = t258;
    *(uint8_t*)0x7fff001feecc = t259;
    *(uint8_t*)0x7fff001feecb = t260;
    *(uint8_t*)0x7fff001feeca = t261;
    *(uint8_t*)0x7fff001feec9 = t262;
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
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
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
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t277;
    *(uint8_t*)0x7fff001fef3e = t278;
    *(uint8_t*)0x7fff001fef3d = t279;
    *(uint8_t*)0x7fff001fef3c = t280;
    *(uint8_t*)0x7fff001fef3b = t281;
    *(uint8_t*)0x7fff001fef3a = t282;
    *(uint8_t*)0x7fff001fef39 = t283;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t284;
    *(uint8_t*)0x7fff001fef46 = t285;
    *(uint8_t*)0x7fff001fef45 = t286;
    *(uint8_t*)0x7fff001fef44 = t287;
    *(uint8_t*)0x7fff001fef43 = t288;
    *(uint8_t*)0x7fff001fef42 = t289;
    *(uint8_t*)0x7fff001fef41 = t290;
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
    *(uint8_t*)0x7fff001fef67 = t291;
    *(uint8_t*)0x7fff001fef66 = t292;
    *(uint8_t*)0x7fff001fef65 = t293;
    *(uint8_t*)0x7fff001fef64 = t294;
    *(uint8_t*)0x7fff001fef63 = t295;
    *(uint8_t*)0x7fff001fef62 = t296;
    *(uint8_t*)0x7fff001fef61 = t297;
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
    *(uint8_t*)0x7fff001fef97 = t298;
    *(uint8_t*)0x7fff001fef96 = t299;
    *(uint8_t*)0x7fff001fef95 = t300;
    *(uint8_t*)0x7fff001fef94 = t301;
    *(uint8_t*)0x7fff001fef93 = t302;
    *(uint8_t*)0x7fff001fef92 = t303;
    *(uint8_t*)0x7fff001fef91 = t304;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t305;
    *(uint8_t*)0x7fff001fef9e = t306;
    *(uint8_t*)0x7fff001fef9d = t307;
    *(uint8_t*)0x7fff001fef9c = t308;
    *(uint8_t*)0x7fff001fef9b = t309;
    *(uint8_t*)0x7fff001fef9a = t310;
    *(uint8_t*)0x7fff001fef99 = t311;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t312;
    *(uint8_t*)0x7fff001fefb6 = t313;
    *(uint8_t*)0x7fff001fefb5 = t314;
    *(uint8_t*)0x7fff001fefb4 = t315;
    *(uint8_t*)0x7fff001fefb3 = t316;
    *(uint8_t*)0x7fff001fefb2 = t317;
    *(uint8_t*)0x7fff001fefb1 = t318;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x140485b71: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fcc901: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fcc912: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cea0bf: push rbp
    *(uint8_t*)0x7fff001fee37 = t291;
    *(uint8_t*)0x7fff001fee36 = t292;
    *(uint8_t*)0x7fff001fee35 = t293;
    *(uint8_t*)0x7fff001fee34 = t294;
    *(uint8_t*)0x7fff001fee33 = t295;
    *(uint8_t*)0x7fff001fee32 = t296;
    *(uint8_t*)0x7fff001fee31 = t297;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cea0d2: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xf0;
    *(uint64_t*)0x7fff001fec70 = v2792;

    // 0x140cea0f8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf705a79f325d307d;

    // 0x140cea10b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf705a79f325d307e;

    // 0x140cea112: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v2847;

    // 0x140cea143: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8d1270de8f8d475b;

    // 0x140cea14a: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2908;

    // 0x140cea15a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8d1270de8f8d475c;

    // 0x140cea161: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2938;

    // 0x140cea192: cmp r13, rax
    *(bytes<0>*)<sym> = 0x52d6e2eda02fb9b4;

    // 0x140cea199: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3008;

    // 0x140cea1aa: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x140cea1d6: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v3089;

    // 0x140cea1ea: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3067;

    // 0x140cea269: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cea271: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cea2b5: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cea2be: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cea2d3: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cea2e0: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cea31f: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x3d;
    *(uint64_t*)0x7fff001fec78 = v3561;

    // 0x140cea404: cmp rdi, r8
    *(bytes<0>*)<sym> = v3655;

    // 0x140cea40a: cmp r10, r8
    *(bytes<0>*)<sym> = v3794;

    // 0x140cea425: cmp rsi, r11
    *(bytes<0>*)<sym> = v3812;

    // 0x140cea42e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cea442: mov qword ptr [rbp - 0x1a8], r15
    *(uint8_t*)0x7fff001fec8f = 0xd2;
    *(uint8_t*)0x7fff001fec8e = 0x39;
    *(uint8_t*)0x7fff001fec8d = 0x8a;
    *(uint8_t*)0x7fff001fec8c = 0x20;
    *(uint8_t*)0x7fff001fec8b = 0xef;
    *(uint8_t*)0x7fff001fec8a = 0x73;
    *(uint8_t*)0x7fff001fec89 = 0xa1;
    *(uint64_t*)0x7fff001fec88 = v3545;

    // 0x140cea44c: mov qword ptr [rbp - 0x1b0], r14
    *(uint8_t*)0x7fff001fec87 = 0x3e;
    *(uint8_t*)0x7fff001fec86 = 0x2;
    *(uint8_t*)0x7fff001fec85 = 0x90;
    *(uint8_t*)0x7fff001fec84 = 0xc3;
    *(uint8_t*)0x7fff001fec83 = 0x41;
    *(uint8_t*)0x7fff001fec82 = 0xc8;
    *(uint8_t*)0x7fff001fec81 = 0x28;
    *(uint64_t*)0x7fff001fec80 = v3970;

    // 0x140cea461: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v4009;

    // 0x140cea4eb: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v4034;

    // 0x140cea527: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v4148;

    // 0x140cea57c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x53a58070e86ee5ea;

    // 0x140cea589: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4368;

    // 0x140cea5ca: mov ecx, eax
    *(bytes<0>*)<sym> = t319;

    // 0x140cea5f8: mov ecx, eax
    *(bytes<0>*)<sym> = t320;

    // 0x140cea618: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t321;
    *(uint8_t*)0x7fff001fed4e = t322;
    *(uint8_t*)0x7fff001fed4d = t323;
    *(uint8_t*)0x7fff001fed4c = t324;
    *(uint8_t*)0x7fff001fed4b = t325;
    *(uint8_t*)0x7fff001fed4a = t326;
    *(uint8_t*)0x7fff001fed49 = t327;
    *(uint64_t*)0x7fff001fed48 = v4465;

    // 0x140cea632: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xc6;

    // 0x140cea638: mov ecx, eax
    *(bytes<0>*)<sym> = t328;

    // 0x140cea64a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t329;
    *(uint8_t*)0x7fff001fed6e = t330;
    *(uint8_t*)0x7fff001fed6d = t331;
    *(uint8_t*)0x7fff001fed6c = t332;
    *(uint8_t*)0x7fff001fed6b = t333;
    *(uint8_t*)0x7fff001fed6a = t334;
    *(uint8_t*)0x7fff001fed69 = t335;
    *(uint64_t*)0x7fff001fed68 = v4592;

    // 0x140cea65e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t336;
    *(uint8_t*)0x7fff001fed5e = t337;
    *(uint8_t*)0x7fff001fed5d = t338;
    *(uint8_t*)0x7fff001fed5c = t339;
    *(uint8_t*)0x7fff001fed5b = t340;
    *(uint8_t*)0x7fff001fed5a = t341;
    *(uint8_t*)0x7fff001fed59 = t342;
    *(uint64_t*)0x7fff001fed58 = v4519;

    // 0x140cea688: mov ecx, eax
    *(bytes<0>*)<sym> = t343;

    // 0x140cea69a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t344;
    *(uint8_t*)0x7fff001fee06 = t345;
    *(uint8_t*)0x7fff001fee05 = t346;
    *(uint8_t*)0x7fff001fee04 = t347;
    *(uint8_t*)0x7fff001fee03 = t348;
    *(uint8_t*)0x7fff001fee02 = t349;
    *(uint8_t*)0x7fff001fee01 = t350;
    *(uint64_t*)0x7fff001fee00 = v4688;

    // 0x140cea6ad: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140cea6e1: mov ecx, eax
    *(bytes<0>*)<sym> = t351;

    // 0x140cea70f: mov ecx, eax
    *(bytes<0>*)<sym> = t352;

    // 0x140cea734: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t353;
    *(uint8_t*)0x7fff001fee0e = t354;
    *(uint8_t*)0x7fff001fee0d = t355;
    *(uint8_t*)0x7fff001fee0c = t356;
    *(uint8_t*)0x7fff001fee0b = t357;
    *(uint8_t*)0x7fff001fee0a = t358;
    *(uint8_t*)0x7fff001fee09 = t359;
    *(uint64_t*)0x7fff001fee08 = v4873;

    // 0x140cea73b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4891;

    // 0x140cea74c: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t360;
    *(uint8_t*)0x7fff001fed86 = t361;
    *(uint8_t*)0x7fff001fed85 = t362;
    *(uint8_t*)0x7fff001fed84 = t363;
    *(uint8_t*)0x7fff001fed83 = t364;
    *(uint8_t*)0x7fff001fed82 = t365;
    *(uint8_t*)0x7fff001fed81 = t366;
    *(uint64_t*)0x7fff001fed80 = v4734;

    // 0x140cea767: mov dword ptr [rbp - 0xa4], ebx
    *(uint8_t*)0x7fff001fed8f = 0xf9;
    *(uint8_t*)0x7fff001fed8e = 0x32;
    *(uint8_t*)0x7fff001fed8d = 0x7c;
    *(uint8_t*)0x7fff001fed8c = 0x2c;
    *(uint32_t*)0x7fff001fed8c = 0xf9327c2c;

    // 0x140cea772: mov ecx, eax
    *(bytes<0>*)<sym> = t367;

    // 0x140cea77e: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t368;
    *(uint8_t*)0x7fff001fed66 = t369;
    *(uint8_t*)0x7fff001fed65 = t370;
    *(uint8_t*)0x7fff001fed64 = t371;
    *(uint8_t*)0x7fff001fed63 = t372;
    *(uint8_t*)0x7fff001fed62 = t373;
    *(uint8_t*)0x7fff001fed61 = t374;
    *(uint64_t*)0x7fff001fed60 = v4835;

    // 0x140cea798: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t375;
    *(uint8_t*)0x7fff001fedb6 = t376;
    *(uint8_t*)0x7fff001fedb5 = t377;
    *(uint8_t*)0x7fff001fedb4 = t378;
    *(uint8_t*)0x7fff001fedb3 = t379;
    *(uint8_t*)0x7fff001fedb2 = t380;
    *(uint8_t*)0x7fff001fedb1 = t381;
    *(uint64_t*)0x7fff001fedb0 = v5007;

    // 0x140cea7a0: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5025;

    // 0x140cea7ca: mov ecx, eax
    *(bytes<0>*)<sym> = t382;

    // 0x140cea7e7: cmp rdi, rax
    *(bytes<0>*)<sym> = t383;

    // 0x140cea7ed: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5125;

    // 0x140cea7f7: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5138;

    // 0x140cea838: mov ecx, eax
    *(bytes<0>*)<sym> = t384;

    // 0x140cea863: mov ecx, edi
    *(bytes<0>*)<sym> = t385;

    // 0x140cea885: cmp rsi, rax
    *(bytes<0>*)<sym> = t386;

    // 0x140cea899: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t387;
    *(uint8_t*)0x7fff001fecde = t388;
    *(uint8_t*)0x7fff001fecdd = t389;
    *(uint8_t*)0x7fff001fecdc = t390;
    *(uint8_t*)0x7fff001fecdb = t391;
    *(uint8_t*)0x7fff001fecda = t392;
    *(uint8_t*)0x7fff001fecd9 = t393;
    *(uint64_t*)0x7fff001fecd8 = v5159;

    // 0x140cea8b9: mov ecx, eax
    *(bytes<0>*)<sym> = t394;

    // 0x140cea8c8: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t395;
    *(uint8_t*)0x7fff001fecee = t396;
    *(uint8_t*)0x7fff001feced = t397;
    *(uint8_t*)0x7fff001fecec = t398;
    *(uint8_t*)0x7fff001feceb = t399;
    *(uint8_t*)0x7fff001fecea = t400;
    *(uint8_t*)0x7fff001fece9 = t401;
    *(uint64_t*)0x7fff001fece8 = v5295;

    // 0x140cea8d9: cmp r11, rax
    *(bytes<0>*)<sym> = t402;

    // 0x140cea903: mov ecx, eax
    *(bytes<0>*)<sym> = t403;

    // 0x140cea91e: cmp r11, rax
    *(bytes<0>*)<sym> = t404;

    // 0x140cea927: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5497;

    // 0x140cea942: mov ecx, r15d
    *(bytes<0>*)<sym> = t405;

    // 0x140cea94a: mov eax, esi
    *(bytes<0>*)<sym> = t406;

    // 0x140cea956: movzx eax, cl
    *(bytes<0>*)<sym> = t407;
    *(bytes<0>*)<sym> = t408;

    // 0x140cea9e2: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t409;
    *(uint8_t*)0x7fff001fecd6 = t410;
    *(uint8_t*)0x7fff001fecd5 = t411;
    *(uint8_t*)0x7fff001fecd4 = t412;
    *(uint8_t*)0x7fff001fecd3 = t413;
    *(uint8_t*)0x7fff001fecd2 = t414;
    *(uint8_t*)0x7fff001fecd1 = t415;
    *(uint64_t*)0x7fff001fecd0 = v5676;

    // 0x140cea9f6: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t416;
    *(uint8_t*)0x7fff001fec96 = t417;
    *(uint8_t*)0x7fff001fec95 = t418;
    *(uint8_t*)0x7fff001fec94 = t419;
    *(uint8_t*)0x7fff001fec93 = t420;
    *(uint8_t*)0x7fff001fec92 = t421;
    *(uint8_t*)0x7fff001fec91 = t422;
    *(uint64_t*)0x7fff001fec90 = v5699;

    // 0x140ceaa0d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t423;
    *(uint8_t*)0x7fff001fed1e = t424;
    *(uint8_t*)0x7fff001fed1d = t425;
    *(uint8_t*)0x7fff001fed1c = t426;
    *(uint8_t*)0x7fff001fed1b = t427;
    *(uint8_t*)0x7fff001fed1a = t428;
    *(uint8_t*)0x7fff001fed19 = t429;
    *(uint64_t*)0x7fff001fed18 = v5720;

    // 0x140ceaa21: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t430;
    *(uint8_t*)0x7fff001fec9e = t431;
    *(uint8_t*)0x7fff001fec9d = t432;
    *(uint8_t*)0x7fff001fec9c = t433;
    *(uint8_t*)0x7fff001fec9b = t434;
    *(uint8_t*)0x7fff001fec9a = t435;
    *(uint8_t*)0x7fff001fec99 = t436;
    *(uint64_t*)0x7fff001fec98 = v5743;

    // 0x140ceaa38: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t437;
    *(uint8_t*)0x7fff001fed2e = t438;
    *(uint8_t*)0x7fff001fed2d = t439;
    *(uint8_t*)0x7fff001fed2c = t440;
    *(uint8_t*)0x7fff001fed2b = t441;
    *(uint8_t*)0x7fff001fed2a = t442;
    *(uint8_t*)0x7fff001fed29 = t443;
    *(uint64_t*)0x7fff001fed28 = v5764;

    // 0x140ceaa4c: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t444;
    *(uint8_t*)0x7fff001fecbe = t445;
    *(uint8_t*)0x7fff001fecbd = t446;
    *(uint8_t*)0x7fff001fecbc = t447;
    *(uint8_t*)0x7fff001fecbb = t448;
    *(uint8_t*)0x7fff001fecba = t449;
    *(uint8_t*)0x7fff001fecb9 = t450;
    *(uint64_t*)0x7fff001fecb8 = v5787;

    // 0x140ceaa65: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5822;

    // 0x140ceaa92: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5870;

    // 0x140ceaaae: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5908;

    // 0x140ceaac2: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5932;

    // 0x140ceaacc: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5947;

    // 0x140ceaad3: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5960;

    // 0x140ceaafc: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6023;

    // 0x140ceab03: movzx ecx, cl
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x140ceab2c: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t453;
    *(uint8_t*)0x7fff001fecc6 = t454;
    *(uint8_t*)0x7fff001fecc5 = t455;
    *(uint8_t*)0x7fff001fecc4 = t456;
    *(uint8_t*)0x7fff001fecc3 = t457;
    *(uint8_t*)0x7fff001fecc2 = t458;
    *(uint8_t*)0x7fff001fecc1 = t459;
    *(uint64_t*)0x7fff001fecc0 = v6075;

    // 0x140ceab36: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x97;
    *(uint8_t*)0x7fff001fedfe = 0xcd;
    *(uint8_t*)0x7fff001fedfd = 0x65;
    *(uint8_t*)0x7fff001fedfc = 0x20;
    *(uint8_t*)0x7fff001fedfb = 0xb4;
    *(uint8_t*)0x7fff001fedfa = 0xfa;
    *(uint8_t*)0x7fff001fedf9 = 0x3;
    *(uint64_t*)0x7fff001fedf8 = v6090;

    // 0x140ceab3e: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t460;
    *(uint8_t*)0x7fff001fed46 = t461;
    *(uint8_t*)0x7fff001fed45 = t462;
    *(uint8_t*)0x7fff001fed44 = t463;
    *(uint8_t*)0x7fff001fed43 = t464;
    *(uint8_t*)0x7fff001fed42 = t465;
    *(uint8_t*)0x7fff001fed41 = t466;
    *(uint64_t*)0x7fff001fed40 = v6103;

    // 0x140ceab49: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6116;

    // 0x140ceab54: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t467;
    *(uint8_t*)0x7fff001fed3e = t468;
    *(uint8_t*)0x7fff001fed3d = t469;
    *(uint8_t*)0x7fff001fed3c = t470;
    *(uint8_t*)0x7fff001fed3b = t471;
    *(uint8_t*)0x7fff001fed3a = t472;
    *(uint8_t*)0x7fff001fed39 = t473;
    *(uint64_t*)0x7fff001fed38 = v6129;

    // 0x140ceab62: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6142;

    // 0x140ceab70: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t474;
    *(uint8_t*)0x7fff001fece6 = t475;
    *(uint8_t*)0x7fff001fece5 = t476;
    *(uint8_t*)0x7fff001fece4 = t477;
    *(uint8_t*)0x7fff001fece3 = t478;
    *(uint8_t*)0x7fff001fece2 = t479;
    *(uint8_t*)0x7fff001fece1 = t480;
    *(uint64_t*)0x7fff001fece0 = v6155;

    // 0x140ceab7e: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6168;

    // 0x140ceabaf: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001ff00f = 0xd2;
    *(uint8_t*)0x7fff001ff00e = 0x39;
    *(uint8_t*)0x7fff001ff00d = 0x8a;
    *(uint8_t*)0x7fff001ff00c = 0x20;
    *(uint8_t*)0x7fff001ff00b = 0xef;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0xa1;
    *(uint64_t*)0x7fff001ff008 = v6191;

    // 0x140ceabb7: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6204;

    // 0x140ceabcb: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x5e;
    *(uint8_t*)0x7fff001fed06 = 0x56;
    *(uint8_t*)0x7fff001fed05 = 0x32;
    *(uint8_t*)0x7fff001fed04 = 0x76;
    *(uint8_t*)0x7fff001fed03 = 0xfd;
    *(uint8_t*)0x7fff001fed02 = 0x58;
    *(uint8_t*)0x7fff001fed01 = 0xa5;
    *(uint64_t*)0x7fff001fed00 = v6221;

    // 0x140ceabd5: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t481;
    *(uint8_t*)0x7fff001fecf6 = t482;
    *(uint8_t*)0x7fff001fecf5 = t483;
    *(uint8_t*)0x7fff001fecf4 = t484;
    *(uint8_t*)0x7fff001fecf3 = t485;
    *(uint8_t*)0x7fff001fecf2 = t486;
    *(uint8_t*)0x7fff001fecf1 = t487;
    *(uint64_t*)0x7fff001fecf0 = v6239;

    // 0x140ceabf5: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6264;

    // 0x140ceabfc: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x5e;
    *(uint8_t*)0x7fff001fed0e = 0x56;
    *(uint8_t*)0x7fff001fed0d = 0x32;
    *(uint8_t*)0x7fff001fed0c = 0x76;
    *(uint8_t*)0x7fff001fed0b = 0xfd;
    *(uint8_t*)0x7fff001fed0a = 0x58;
    *(uint8_t*)0x7fff001fed09 = 0xa5;
    *(uint64_t*)0x7fff001fed08 = v6279;

    // 0x140ceac06: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t488;
    *(uint8_t*)0x7fff001fed16 = t489;
    *(uint8_t*)0x7fff001fed15 = t490;
    *(uint8_t*)0x7fff001fed14 = t491;
    *(uint8_t*)0x7fff001fed13 = t492;
    *(uint8_t*)0x7fff001fed12 = t493;
    *(uint8_t*)0x7fff001fed11 = t494;
    *(uint64_t*)0x7fff001fed10 = v6298;

    // 0x140ceac11: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6317;

    // 0x140ceac24: mov esi, r8d
    *(bytes<0>*)<sym> = t495;

    // 0x140ceac27: and esi, edx
    *(bytes<0>*)<sym> = t496;

    // 0x140ceac29: lea edi, [r8 + 0x18]
    *(bytes<0>*)<sym> = t497;

    // 0x140ceac2d: and edi, edx
    *(bytes<0>*)<sym> = t498;

    // 0x140ceac36: mov ebx, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x140ceac38: and ebx, edx
    *(bytes<0>*)<sym> = t500;

    // 0x140ceac3a: cmp edi, esi
    *(bytes<0>*)<sym> = t501;

    // 0x140ceac3c: adc ecx, 0
    *(bytes<0>*)<sym> = t502;

    // 0x140ceac41: and esi, edx
    *(bytes<0>*)<sym> = t503;

    // 0x140ceac54: cmp esi, ebx
    *(bytes<0>*)<sym> = t504;

    // 0x140ceac66: movzx ecx, dl
    *(bytes<0>*)<sym> = t505;
    *(bytes<0>*)<sym> = t506;

    // 0x140ceacbd: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xdb;
    *(uint8_t*)0x7fff001fedce = 0xcb;
    *(uint8_t*)0x7fff001fedcd = 0x30;
    *(uint8_t*)0x7fff001fedcc = 0x50;
    *(uint8_t*)0x7fff001fedcb = 0x16;
    *(uint8_t*)0x7fff001fedca = 0xc4;
    *(uint8_t*)0x7fff001fedc9 = 0xde;
    *(uint64_t*)0x7fff001fedc8 = v6551;

    // 0x140ceacec: or qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t507;
    *(uint8_t*)0x7fff001fee06 = t508;
    *(uint8_t*)0x7fff001fee05 = t509;
    *(uint8_t*)0x7fff001fee04 = t510;
    *(uint8_t*)0x7fff001fee03 = t511;
    *(uint8_t*)0x7fff001fee02 = t512;
    *(uint8_t*)0x7fff001fee01 = t513;
    *(uint64_t*)0x7fff001fee00 = t514;

    // 0x140ceacf4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6624;

    // 0x140cead2b: mov ecx, edx
    *(bytes<0>*)<sym> = t515;

    // 0x140cead3c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6699;

    // 0x140cead8b: mov ecx, edx
    *(bytes<0>*)<sym> = t516;

    // 0x140ceadcf: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6864;

    // 0x140ceadec: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t517;
    *(uint8_t*)0x7fff001fedd6 = t518;
    *(uint8_t*)0x7fff001fedd5 = t519;
    *(uint8_t*)0x7fff001fedd4 = t520;
    *(uint8_t*)0x7fff001fedd3 = t521;
    *(uint8_t*)0x7fff001fedd2 = t522;
    *(uint8_t*)0x7fff001fedd1 = t523;
    *(uint64_t*)0x7fff001fedd0 = v6901;

    // 0x140ceae2e: mov ecx, edx
    *(bytes<0>*)<sym> = t524;

    // 0x140ceae50: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t525;
    *(uint8_t*)0x7fff001fedbe = t526;
    *(uint8_t*)0x7fff001fedbd = t527;
    *(uint8_t*)0x7fff001fedbc = t528;
    *(uint8_t*)0x7fff001fedbb = t529;
    *(uint8_t*)0x7fff001fedba = t530;
    *(uint8_t*)0x7fff001fedb9 = t531;
    *(uint64_t*)0x7fff001fedb8 = v7025;

    // 0x140ceaea3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xe;
    *(uint8_t*)0x7fff001fee26 = 0xb3;
    *(uint8_t*)0x7fff001fee25 = 0x5c;
    *(uint8_t*)0x7fff001fee24 = 0x3a;
    *(uint8_t*)0x7fff001fee23 = 0x29;
    *(uint8_t*)0x7fff001fee22 = 0xbc;
    *(uint8_t*)0x7fff001fee21 = 0x44;
    *(uint64_t*)0x7fff001fee20 = v7134;

    // 0x140ceaec2: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6606;

    // 0x140ceaf4b: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t532;
    *(uint8_t*)0x7fff001fee16 = t533;
    *(uint8_t*)0x7fff001fee15 = t534;
    *(uint8_t*)0x7fff001fee14 = t535;
    *(uint8_t*)0x7fff001fee13 = t536;
    *(uint8_t*)0x7fff001fee12 = t537;
    *(uint8_t*)0x7fff001fee11 = t538;
    *(uint64_t*)0x7fff001fee10 = v7302;

    // 0x140ceaf75: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t539;
    *(uint8_t*)0x7fff001fedee = t540;
    *(uint8_t*)0x7fff001feded = t541;
    *(uint8_t*)0x7fff001fedec = t542;
    *(uint8_t*)0x7fff001fedeb = t543;
    *(uint8_t*)0x7fff001fedea = t544;
    *(uint8_t*)0x7fff001fede9 = t545;
    *(uint64_t*)0x7fff001fede8 = v7338;

    // 0x140ceafee: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = 0xe;
    *(uint8_t*)0x7fff001fee46 = 0xb3;
    *(uint8_t*)0x7fff001fee45 = 0x5c;
    *(uint8_t*)0x7fff001fee44 = 0x3a;
    *(uint8_t*)0x7fff001fee43 = 0x29;
    *(uint8_t*)0x7fff001fee42 = 0xbc;
    *(uint8_t*)0x7fff001fee41 = 0x44;
    *(uint64_t*)0x7fff001fee40 = v7573;

    // 0x140ceaff1: mov qword ptr [rsi + 8], r11
    *(uint8_t*)0x7fff001fee4f = t546;
    *(uint8_t*)0x7fff001fee4e = t547;
    *(uint8_t*)0x7fff001fee4d = t548;
    *(uint8_t*)0x7fff001fee4c = t549;
    *(uint8_t*)0x7fff001fee4b = t550;
    *(uint8_t*)0x7fff001fee4a = t551;
    *(uint8_t*)0x7fff001fee49 = t552;
    *(uint64_t*)0x7fff001fee48 = v7563;

    // 0x140ceb01b: mov qword ptr [rsi + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7607;

    // 0x140ceb01f: mov qword ptr [rsi + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7620;

    // 0x140ceb047: mov qword ptr [rsi + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t553;
    *(uint8_t*)0x7fff001fee8e = t554;
    *(uint8_t*)0x7fff001fee8d = t555;
    *(uint8_t*)0x7fff001fee8c = t556;
    *(uint8_t*)0x7fff001fee8b = t557;
    *(uint8_t*)0x7fff001fee8a = t558;
    *(uint8_t*)0x7fff001fee89 = t559;
    *(uint64_t*)0x7fff001fee88 = v7666;

    // 0x140ceb067: mov qword ptr [rsi + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7693;

    // 0x140ceb121: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xd2;
    *(uint8_t*)0x7fff001fef36 = 0x39;
    *(uint8_t*)0x7fff001fef35 = 0x8a;
    *(uint8_t*)0x7fff001fef34 = 0x20;
    *(uint8_t*)0x7fff001fef33 = 0xef;
    *(uint8_t*)0x7fff001fef32 = 0x73;
    *(uint8_t*)0x7fff001fef31 = 0xa1;
    *(uint64_t*)0x7fff001fef30 = v7890;

    // 0x140ceb12f: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t560;
    *(uint8_t*)0x7fff001fef66 = t561;
    *(uint8_t*)0x7fff001fef65 = t562;
    *(uint8_t*)0x7fff001fef64 = t563;
    *(uint8_t*)0x7fff001fef63 = t564;
    *(uint8_t*)0x7fff001fef62 = t565;
    *(uint8_t*)0x7fff001fef61 = t566;
    *(uint64_t*)0x7fff001fef60 = v7911;

    // 0x140ceb13a: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t567;
    *(uint8_t*)0x7fff001fef9e = t568;
    *(uint8_t*)0x7fff001fef9d = t569;
    *(uint8_t*)0x7fff001fef9c = t570;
    *(uint8_t*)0x7fff001fef9b = t571;
    *(uint8_t*)0x7fff001fef9a = t572;
    *(uint8_t*)0x7fff001fef99 = t573;
    *(uint64_t*)0x7fff001fef98 = v7924;

    // 0x140ceb167: mov qword ptr [r11 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7960;

    // 0x140ceb16e: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7947;

    // 0x140ceb1ec: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8119;

    // 0x140ceb219: mov qword ptr [r11 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8161;

    // 0x140ceb220: mov qword ptr [r11 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8148;

    // 0x140ceb259: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x9d;
    *(uint8_t*)0x7fff001fefde = 0xb3;
    *(uint8_t*)0x7fff001fefdd = 0xfe;
    *(uint8_t*)0x7fff001fefdc = 0x80;
    *(uint8_t*)0x7fff001fefdb = 0xc6;
    *(uint8_t*)0x7fff001fefda = 0xfa;
    *(uint8_t*)0x7fff001fefd9 = 0x5c;
    *(uint64_t*)0x7fff001fefd8 = v8237;

    // 0x140ceb272: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x50;
    *(uint8_t*)0x7fff001fefe6 = 0xde;
    *(uint8_t*)0x7fff001fefe5 = 0xa2;
    *(uint8_t*)0x7fff001fefe4 = 0x40;
    *(uint8_t*)0x7fff001fefe3 = 0x19;
    *(uint8_t*)0x7fff001fefe2 = 0xe1;
    *(uint8_t*)0x7fff001fefe1 = 0xe3;
    *(uint64_t*)0x7fff001fefe0 = v8266;

    // 0x14042f7f3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x14042f7f8;

    // 0x14042f800: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x14042f804;

    // 0xd2398a20ef73b73f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = 0x88;
```
