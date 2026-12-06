# Devirtualized pseudocode — chain bdll_1803cb5bb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cb5bb` |
| seed | `0xb16cee5c3326c5d` |
| insns_emulated | `2450` |
| expected_insns | `796` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803d4957` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2161 |
| raw mem_writes | 2453 |
| stmts after lifting | 4614 |
| constant-only writes before fold | 2800 |
| constant-only writes after fold  | 2800 |
| byte-stores coalesced | 253 |
| stmts killed by DCE | 2004 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff120
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2955 ^ v3205)
    t2 = (v4189 ^ v4185)
    t3 = (v4191 * v4185)
    t4 = (v4202 >> 0x3c)
    t5 = (v4211 >> 0x20)
    t6 = (v4213 >> (zext<64>(extract<7:0>(v4204)) & 0x3f))
    t7 = (v4220 ^ v4198)
    t8 = (v4245 * v4185)
    t9 = (v4258 ^ v4256)
   t10 = (v4260 * v4256)
   t11 = (v4271 >> 0x3c)
   t12 = (v4280 >> 0x20)
   t13 = (v4282 >> (zext<64>(extract<7:0>(v4273)) & 0x3f))
   t14 = (v4289 ^ v4267)
   t15 = (v4296 * v4256)
   t16 = (v4252 ^ v4303)
   t17 = (v4314 ^ v4307)
   t18 = (v4325 ^ v4323)
   t19 = (v4327 * v4323)
   t20 = (v4338 >> 0x3c)
   t21 = (v4347 >> 0x20)
   t22 = (v4349 >> (zext<64>(extract<7:0>(v4340)) & 0x3f))
   t23 = (v4356 ^ v4334)
   t24 = (v4363 * v4323)
   t25 = (v4370 ^ v4303)
   t26 = (v4381 ^ v4374)
   t27 = (v4383 | v4316)
   t28 = concat(extract<63:8>(v4316), ((v4457 == 1) ? 0x1 : 0x0))
   t29 = (v4463 ^ v4461)
   t30 = (v4465 * v4461)
   t31 = (v4476 >> 0x3c)
   t32 = (v4485 >> 0x20)
   t33 = (v4487 >> (zext<64>(extract<7:0>(v4478)) & 0x3f))
   t34 = concat(extract<63:8>(v4316), 0x0)
   t35 = (v4494 ^ v4472)
   t36 = (v4516 * v4461)
   t37 = (v4523 ^ v4303)
   t38 = concat(0x0, ((v4542 == 1) ? 0x1 : 0x0))
   t39 = (v4572 ^ v4570)
   t40 = (v4574 * v4570)
   t41 = (v4585 >> 0x3c)
   t42 = (v4594 >> 0x20)
   t43 = (v4596 >> (zext<64>(extract<7:0>(v4587)) & 0x3f))
   t44 = (v4603 ^ v4581)
   t45 = (v4610 * v4570)
   t46 = (v4617 ^ v4303)
   t47 = (v4621 - v4628)
   t48 = (v4644 + v4636)
   t49 = (v4680 ^ v4678)
   t50 = (v4682 * v4678)
   t51 = (v4693 >> 0x3c)
   t52 = (v4702 >> 0x20)
   t53 = (v4704 >> (zext<64>(extract<7:0>(v4695)) & 0x3f))
   t54 = (v4720 ^ v4718)
   t55 = (v4724 * v4718)
   t56 = (v4735 >> 0x3c)
   t57 = (v4744 >> 0x20)
   t58 = (v4746 >> (zext<64>(extract<7:0>(v4737)) & 0x3f))
   t59 = (v4711 ^ v4689)
   t60 = (v4760 * v4678)
   t61 = (v4753 ^ v4731)
   t62 = (v4771 * v4718)
   t63 = (v4767 ^ v4778)
   t64 = (v4789 ^ v4782)
   t65 = (v4800 ^ v4798)
   t66 = (v4802 * v4798)
   t67 = (v4813 >> 0x3c)
   t68 = (v4822 >> 0x20)
   t69 = (v4824 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
   t70 = (v4831 ^ v4809)
   t71 = (v4838 * v4798)
   t72 = (v4845 ^ v4778)
   t73 = (v4856 ^ v4849)
   t74 = (v4858 | v4791)
   t75 = concat(extract<63:8>(v4809), ((v4906 == 1) ? 0x1 : 0x0))
   t76 = (v4912 ^ v4910)
   t77 = (v4914 * v4910)
   t78 = (v4925 >> 0x3c)
   t79 = (v4934 >> 0x20)
   t80 = (v4936 >> (zext<64>(extract<7:0>(v4927)) & 0x3f))
   t81 = (v4943 ^ v4921)
   t82 = (v4979 * v4910)
   t83 = concat(extract<63:8>(v4809), 0x0)
   t84 = (v4986 ^ v4778)
   t85 = concat(0x0, ((v5012 == 1) ? 0x1 : 0x0))
   t86 = (v5029 ^ v5027)
   t87 = (v5031 * v5027)
   t88 = (v5042 >> 0x3c)
   t89 = (v5051 >> 0x20)
   t90 = (v5053 >> (zext<64>(extract<7:0>(v5044)) & 0x3f))
   t91 = (v5060 ^ v5038)
   t92 = (v5067 * v5027)
   t93 = (v5074 ^ v4778)
   t94 = (v5096 - v4670)
   t95 = (v5114 + v5106)
   t96 = (v5128 ^ v5124)
   t97 = (v5130 * v5124)
   t98 = (v5141 >> 0x3c)
   t99 = (v5150 >> 0x20)
  t100 = (v5152 >> (zext<64>(extract<7:0>(v5143)) & 0x3f))
  t101 = (v5168 ^ v5166)
  t102 = (v5170 * v5166)
  t103 = (v5181 >> 0x3c)
  t104 = (v5190 >> 0x20)
  t105 = (v5192 >> (zext<64>(extract<7:0>(v5183)) & 0x3f))
  t106 = (v5159 ^ v5137)
  t107 = (v5206 * v5124)
  t108 = (v5199 ^ v5177)
  t109 = (v5217 * v5166)
  t110 = (v5213 ^ v5224)
  t111 = (v5235 ^ v5228)
  t112 = (v5246 ^ v5244)
  t113 = (v5248 * v5244)
  t114 = (v5259 >> 0x3c)
  t115 = (v5268 >> 0x20)
  t116 = (v5270 >> (zext<64>(extract<7:0>(v5261)) & 0x3f))
  t117 = (v5277 ^ v5255)
  t118 = (v5284 * v5244)
  t119 = (v5291 ^ v5224)
  t120 = (v5302 ^ v5295)
  t121 = (v5304 | v5237)
  t122 = concat(extract<63:8>(v5237), ((v5385 == 1) ? 0x1 : 0x0))
  t123 = (v5391 ^ v5389)
  t124 = (v5393 * v5389)
  t125 = (v5404 >> 0x3c)
  t126 = (v5413 >> 0x20)
  t127 = (v5415 >> (zext<64>(extract<7:0>(v5406)) & 0x3f))
  t128 = concat(extract<63:8>(v5237), 0x0)
  t129 = (v5422 ^ v5400)
  t130 = (v5436 * v5389)
  t131 = (v5443 ^ v5224)
  t132 = concat(0x0, ((v5469 == 1) ? 0x1 : 0x0))
  t133 = (v5126 ^ v5473)
  t134 = (v5475 * v5473)
  t135 = (v5486 >> 0x3c)
  t136 = (v5495 >> 0x20)
  t137 = (v5497 >> (zext<64>(extract<7:0>(v5488)) & 0x3f))
  t138 = (v5504 ^ v5482)
  t139 = (v5520 * v5473)
  t140 = (v5527 ^ v5224)
  t141 = (v5538 - v4670)
  t142 = (v5572 + v5564)
  t143 = (v5667 * v5669)
  t144 = (v5675 * v5669)
  t145 = (v5669 - v5681)
  t146 = (v5695 + v5681)
  t147 = (v5671 - v5697)
  t148 = (v5677 - v5697)
  t149 = concat(extract<63:8>(v5447), 0x0)
  t150 = (v6353 - v6331)
  t151 = (v6373 + v6371)
  t152 = (v5531 - v6331)
  t153 = (v6443 + v6435)
  t154 = (v7220 + v2049)
  t155 = (v8087 * v8085)
  t156 = (v8248 * v8246)
  t157 = -(v9946)
  t158 = (v9965 + v9946)
  t159 = (v10137 & 0xffffffffffffff00)
  t160 = (v10157 * v10150)
  t161 = (v10174 * v10150)
  t162 = (v10135 + v10176)
  t163 = (v10205 + v10176)
  t164 = (v10209 - v10239)
  t165 = (v10262 + v10254)
  t166 = (v10276 * v10278)
  t167 = (v10301 * v10295)
  t168 = (v10295 * v10274)
  t169 = (v10323 + v8254)
  t170 = (v10503 * v10497)
  t171 = (v10497 * v10525)
  t172 = (v10527 + v8093)
  t173 = -(v7386)
  t174 = -(v10880)
  t175 = (v10956 + v10958)
  t176 = (v10968 - v10958)
  t177 = (v10996 + v10980)
  t178 = (v11029 + v11025)
  t179 = (v11077 + v10280)
  t180 = (v10862 + v11079)
  t181 = (v11117 - v11110)
  t182 = (v11127 + v11119)
  t183 = (v11139 + v11147)
  t184 = (v10876 + v7386)
  t185 = (v10892 + v10880)
  t186 = (v11259 * v7412)
  t187 = (v11270 + v11266)
  t188 = (v11280 + v11272)
  t189 = zext<?>(v11622)
  t190 = zext<?>(v11743)
  t191 = zext<?>(v11774)
  t192 = zext<?>(v11865)
  t193 = zext<?>(v11956)
  t194 = zext<?>(v11987)
  t195 = zext<?>(v12018)
  t196 = zext<?>(v12079)
  t197 = zext<?>(v12110)
  t198 = zext<?>(v12231)
  t199 = zext<?>(v12322)
  t200 = (v12641 ^ v12639)
  t201 = (v12645 * v12639)
  t202 = (v12656 >> 0x3c)
  t203 = (v12665 >> 0x20)
  t204 = (v12667 >> (zext<64>(extract<7:0>(v12658)) & 0x3f))
  t205 = (v12674 ^ v12652)
  t206 = (v12690 ^ v12688)
  t207 = (v12692 * v12688)
  t208 = (v12703 >> 0x3c)
  t209 = (v12712 >> 0x20)
  t210 = (v12714 >> (zext<64>(extract<7:0>(v12705)) & 0x3f))
  t211 = (v12681 * v12639)
  t212 = (v12721 ^ v12699)
  t213 = (v12732 * v12688)
  t214 = (v12728 ^ v12739)
  t215 = (v12752 ^ v12750)
  t216 = (v12756 * v12750)
  t217 = (v12767 >> 0x3c)
  t218 = (v12776 >> 0x20)
  t219 = (v12778 >> (zext<64>(extract<7:0>(v12769)) & 0x3f))
  t220 = (v12792 + v12743)
  t221 = (v12785 ^ v12763)
  t222 = (v12802 * v12750)
  t223 = (v12809 ^ v12739)
  t224 = (v12820 ^ v12813)
  t225 = (v12831 ^ v12829)
  t226 = (v12844 * v12829)
  t227 = (v12855 >> 0x3c)
  t228 = (v12864 >> 0x20)
  t229 = (v12866 >> (zext<64>(extract<7:0>(v12857)) & 0x3f))
  t230 = (v12873 ^ v12851)
  t231 = (v12880 * v12829)
  t232 = (v12891 ^ v12739)
  t233 = (v12902 ^ v12895)
  t234 = (v12904 | v12822)
  t235 = concat(0x0, ((v12923 == 1) ? 0x1 : 0x0))
  t236 = (v12929 ^ v12927)
  t237 = (v12931 * v12927)
  t238 = (v12942 >> 0x3c)
  t239 = (v12951 >> 0x20)
  t240 = (v12953 >> (zext<64>(extract<7:0>(v12944)) & 0x3f))
  t241 = (v12960 ^ v12938)
  t242 = (v12967 * v12927)
  t243 = (v12974 ^ v12739)
  t244 = concat(0x0, ((v13000 == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v13006)
  t246 = (v13007 * v12794)
  t247 = (v13039 ^ v13037)
  t248 = (v13041 * v13037)
  t249 = (v13052 >> 0x3c)
  t250 = (v13061 >> 0x20)
  t251 = (v13063 >> (zext<64>(extract<7:0>(v13054)) & 0x3f))
  t252 = (v13070 ^ v13048)
  t253 = (v13086 ^ v13084)
  t254 = (v13088 * v13084)
  t255 = (v13099 >> 0x3c)
  t256 = (v13108 >> 0x20)
  t257 = (v13110 >> (zext<64>(extract<7:0>(v13101)) & 0x3f))
  t258 = (v13077 * v13037)
  t259 = (v13117 ^ v13095)
  t260 = (v13128 * v13084)
  t261 = (v13124 ^ v13135)
  t262 = (v13148 ^ v13146)
  t263 = (v13150 * v13146)
  t264 = (v13161 >> 0x3c)
  t265 = (v13170 >> 0x20)
  t266 = (v13172 >> (zext<64>(extract<7:0>(v13163)) & 0x3f))
  t267 = (v13186 ^ v13139)
  t268 = (v13179 ^ v13157)
  t269 = (v13195 * v13146)
  t270 = (v13202 ^ v13135)
  t271 = (v13213 ^ v13206)
  t272 = (v13244 - v13014)
  t273 = (v13215 | v13188)
  t274 = concat(extract<63:8>(v13258), ((v13263 == 1) ? 0x1 : 0x0))
  t275 = (v13269 ^ v13267)
  t276 = (v13282 * v13267)
  t277 = (v13293 >> 0x3c)
  t278 = (v13304 >> 0x20)
  t279 = (v13306 >> (zext<64>(extract<7:0>(v13295)) & 0x3f))
  t280 = (v13313 ^ v13289)
  t281 = (v13320 * v13267)
  t282 = (v13327 ^ v13135)
  t283 = concat(0x0, ((v13353 == 1) ? 0x1 : 0x0))
  t284 = (v13002 ^ v13472)
  t285 = (v13474 * v13472)
  t286 = (v13485 >> 0x3c)
  t287 = (v13494 >> 0x20)
  t288 = (v13496 >> (zext<64>(extract<7:0>(v13487)) & 0x3f))
  t289 = (v13503 ^ v13481)
  t290 = (v13510 * v13472)
  t291 = (v13517 ^ v13135)
  t292 = (v13547 - v13539)
  t293 = (v13557 + v13549)
  t294 = (v13795 - v13611)
  t295 = (v14008 - v13797)
  t296 = (v14079 + v14031)
  t297 = (v14259 - v14251)
  t298 = (v14404 - v13444)
  t299 = (v14455 + v13444)
  t300 = (v14523 - v13797)
  t301 = (v14557 + v14549)
  t302 = (v14251 + v13366)
  t303 = (v14575 + v14587)
  t304 = (v14680 ^ v14682)
  t305 = (v14691 - v14684)
  t306 = (v14682 ^ v14672)
  t307 = (v14705 - v14684)
  t308 = (v14684 + v14701)
  t309 = (v14712 - v14701)
  t310 = (v14693 - v14701)
  t311 = (v15138 + v13521)
  t312 = (v15307 + v14597)
  t313 = extract<63:56>(v2059)
  t314 = extract<55:48>(v2059)
  t315 = extract<47:40>(v2059)
  t316 = extract<39:32>(v2059)
  t317 = extract<31:24>(v2059)
  t318 = extract<23:16>(v2059)
  t319 = extract<15:8>(v2059)
  t320 = extract<63:56>(v2050)
  t321 = extract<55:48>(v2050)
  t322 = extract<47:40>(v2050)
  t323 = extract<39:32>(v2050)
  t324 = extract<31:24>(v2050)
  t325 = extract<23:16>(v2050)
  t326 = extract<15:8>(v2050)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2048)
  t335 = extract<55:48>(v2048)
  t336 = extract<47:40>(v2048)
  t337 = extract<39:32>(v2048)
  t338 = extract<31:24>(v2048)
  t339 = extract<23:16>(v2048)
  t340 = extract<15:8>(v2048)
  t341 = extract<63:56>(v2049)
  t342 = extract<55:48>(v2049)
  t343 = extract<47:40>(v2049)
  t344 = extract<39:32>(v2049)
  t345 = extract<31:24>(v2049)
  t346 = extract<23:16>(v2049)
  t347 = extract<15:8>(v2049)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2054)
  t356 = extract<55:48>(v2054)
  t357 = extract<47:40>(v2054)
  t358 = extract<39:32>(v2054)
  t359 = extract<31:24>(v2054)
  t360 = extract<23:16>(v2054)
  t361 = extract<15:8>(v2054)
  t362 = extract<63:56>(v2051)
  t363 = extract<55:48>(v2051)
  t364 = extract<47:40>(v2051)
  t365 = extract<39:32>(v2051)
  t366 = extract<31:24>(v2051)
  t367 = extract<23:16>(v2051)
  t368 = extract<15:8>(v2051)
  t369 = extract<63:56>(v2247)
  t370 = extract<55:48>(v2247)
  t371 = extract<47:40>(v2247)
  t372 = extract<39:32>(v2247)
  t373 = extract<31:24>(v2247)
  t374 = extract<23:16>(v2247)
  t375 = extract<15:8>(v2247)
  t376 = extract<63:56>(v2058)
  t377 = extract<55:48>(v2058)
  t378 = extract<47:40>(v2058)
  t379 = extract<39:32>(v2058)
  t380 = extract<31:24>(v2058)
  t381 = extract<23:16>(v2058)
  t382 = extract<15:8>(v2058)
  t383 = extract<63:56>(v2053)
  t384 = extract<55:48>(v2053)
  t385 = extract<47:40>(v2053)
  t386 = extract<39:32>(v2053)
  t387 = extract<31:24>(v2053)
  t388 = extract<23:16>(v2053)
  t389 = extract<15:8>(v2053)
  t390 = extract<63:56>(v2057)
  t391 = extract<55:48>(v2057)
  t392 = extract<47:40>(v2057)
  t393 = extract<39:32>(v2057)
  t394 = extract<31:24>(v2057)
  t395 = extract<23:16>(v2057)
  t396 = extract<15:8>(v2057)
  t397 = extract<63:56>(v2805)
  t398 = extract<55:48>(v2805)
  t399 = extract<47:40>(v2805)
  t400 = extract<39:32>(v2805)
  t401 = extract<31:24>(v2805)
  t402 = extract<23:16>(v2805)
  t403 = extract<15:8>(v2805)
  t404 = extract<63:56>(v2831)
  t405 = extract<55:48>(v2831)
  t406 = extract<47:40>(v2831)
  t407 = extract<39:32>(v2831)
  t408 = extract<31:24>(v2831)
  t409 = extract<23:16>(v2831)
  t410 = extract<15:8>(v2831)
  t411 = extract<63:56>(v3224)
  t412 = extract<55:48>(v3224)
  t413 = extract<47:40>(v3224)
  t414 = extract<39:32>(v3224)
  t415 = extract<31:24>(v3224)
  t416 = extract<23:16>(v3224)
  t417 = extract<15:8>(v3224)
  t418 = (v4527 - v4534)
  t419 = (v4997 - v5004)
  t420 = extract<63:56>(v5078)
  t421 = extract<55:48>(v5078)
  t422 = extract<47:40>(v5078)
  t423 = extract<39:32>(v5078)
  t424 = extract<31:24>(v5078)
  t425 = extract<23:16>(v5078)
  t426 = extract<15:8>(v5078)
  t427 = (v5447 - v5454)
  t428 = extract<63:56>(v5783)
  t429 = extract<55:48>(v5783)
  t430 = extract<47:40>(v5783)
  t431 = extract<39:32>(v5783)
  t432 = extract<31:24>(v5783)
  t433 = extract<23:16>(v5783)
  t434 = extract<15:8>(v5783)
  t435 = extract<63:56>(v6670)
  t436 = extract<55:48>(v6670)
  t437 = extract<47:40>(v6670)
  t438 = extract<39:32>(v6670)
  t439 = extract<31:24>(v6670)
  t440 = extract<23:16>(v6670)
  t441 = extract<15:8>(v6670)
  t442 = extract<63:56>(v7222)
  t443 = extract<55:48>(v7222)
  t444 = extract<47:40>(v7222)
  t445 = extract<39:32>(v7222)
  t446 = extract<31:24>(v7222)
  t447 = extract<23:16>(v7222)
  t448 = extract<15:8>(v7222)
  t449 = extract<63:56>(v7308)
  t450 = extract<55:48>(v7308)
  t451 = extract<47:40>(v7308)
  t452 = extract<39:32>(v7308)
  t453 = extract<31:24>(v7308)
  t454 = extract<23:16>(v7308)
  t455 = extract<15:8>(v7308)
  t456 = extract<63:56>(v7321)
  t457 = extract<55:48>(v7321)
  t458 = extract<47:40>(v7321)
  t459 = extract<39:32>(v7321)
  t460 = extract<31:24>(v7321)
  t461 = extract<23:16>(v7321)
  t462 = extract<15:8>(v7321)
  t463 = extract<63:56>(v7347)
  t464 = extract<55:48>(v7347)
  t465 = extract<47:40>(v7347)
  t466 = extract<39:32>(v7347)
  t467 = extract<31:24>(v7347)
  t468 = extract<23:16>(v7347)
  t469 = extract<15:8>(v7347)
  t470 = extract<63:56>(v7360)
  t471 = extract<55:48>(v7360)
  t472 = extract<47:40>(v7360)
  t473 = extract<39:32>(v7360)
  t474 = extract<31:24>(v7360)
  t475 = extract<23:16>(v7360)
  t476 = extract<15:8>(v7360)
  t477 = extract<63:56>(v7373)
  t478 = extract<55:48>(v7373)
  t479 = extract<47:40>(v7373)
  t480 = extract<39:32>(v7373)
  t481 = extract<31:24>(v7373)
  t482 = extract<23:16>(v7373)
  t483 = extract<15:8>(v7373)
  t484 = extract<63:56>(v7386)
  t485 = extract<55:48>(v7386)
  t486 = extract<47:40>(v7386)
  t487 = extract<39:32>(v7386)
  t488 = extract<31:24>(v7386)
  t489 = extract<23:16>(v7386)
  t490 = extract<15:8>(v7386)
  t491 = extract<63:56>(v7399)
  t492 = extract<55:48>(v7399)
  t493 = extract<47:40>(v7399)
  t494 = extract<39:32>(v7399)
  t495 = extract<31:24>(v7399)
  t496 = extract<23:16>(v7399)
  t497 = extract<15:8>(v7399)
  t498 = extract<63:56>(v7412)
  t499 = extract<55:48>(v7412)
  t500 = extract<47:40>(v7412)
  t501 = extract<39:32>(v7412)
  t502 = extract<31:24>(v7412)
  t503 = extract<23:16>(v7412)
  t504 = extract<15:8>(v7412)
  t505 = extract<63:56>(v8093)
  t506 = extract<55:48>(v8093)
  t507 = extract<47:40>(v8093)
  t508 = extract<39:32>(v8093)
  t509 = extract<31:24>(v8093)
  t510 = extract<23:16>(v8093)
  t511 = extract<15:8>(v8093)
  t512 = extract<63:56>(v8254)
  t513 = extract<55:48>(v8254)
  t514 = extract<47:40>(v8254)
  t515 = extract<39:32>(v8254)
  t516 = extract<31:24>(v8254)
  t517 = extract<23:16>(v8254)
  t518 = extract<15:8>(v8254)
  t519 = extract<63:56>(v9980)
  t520 = extract<55:48>(v9980)
  t521 = extract<47:40>(v9980)
  t522 = extract<39:32>(v9980)
  t523 = extract<31:24>(v9980)
  t524 = extract<23:16>(v9980)
  t525 = extract<15:8>(v9980)
  t526 = extract<63:56>(v10116)
  t527 = extract<55:48>(v10116)
  t528 = extract<47:40>(v10116)
  t529 = extract<39:32>(v10116)
  t530 = extract<31:24>(v10116)
  t531 = extract<23:16>(v10116)
  t532 = extract<15:8>(v10116)
  t533 = extract<63:56>(v10159)
  t534 = extract<55:48>(v10159)
  t535 = extract<47:40>(v10159)
  t536 = extract<39:32>(v10159)
  t537 = extract<31:24>(v10159)
  t538 = extract<23:16>(v10159)
  t539 = extract<15:8>(v10159)
  t540 = extract<63:56>(v10180)
  t541 = extract<55:48>(v10180)
  t542 = extract<47:40>(v10180)
  t543 = extract<39:32>(v10180)
  t544 = extract<31:24>(v10180)
  t545 = extract<23:16>(v10180)
  t546 = extract<15:8>(v10180)
  t547 = extract<63:56>(v10239)
  t548 = extract<55:48>(v10239)
  t549 = extract<47:40>(v10239)
  t550 = extract<39:32>(v10239)
  t551 = extract<31:24>(v10239)
  t552 = extract<23:16>(v10239)
  t553 = extract<15:8>(v10239)
  t554 = extract<63:56>(v10280)
  t555 = extract<55:48>(v10280)
  t556 = extract<47:40>(v10280)
  t557 = extract<39:32>(v10280)
  t558 = extract<31:24>(v10280)
  t559 = extract<23:16>(v10280)
  t560 = extract<15:8>(v10280)
  t561 = extract<63:56>(v10308)
  t562 = extract<55:48>(v10308)
  t563 = extract<47:40>(v10308)
  t564 = extract<39:32>(v10308)
  t565 = extract<31:24>(v10308)
  t566 = extract<23:16>(v10308)
  t567 = extract<15:8>(v10308)
  t568 = extract<63:56>(v10327)
  t569 = extract<55:48>(v10327)
  t570 = extract<47:40>(v10327)
  t571 = extract<39:32>(v10327)
  t572 = extract<31:24>(v10327)
  t573 = extract<23:16>(v10327)
  t574 = extract<15:8>(v10327)
  t575 = extract<63:56>(v10510)
  t576 = extract<55:48>(v10510)
  t577 = extract<47:40>(v10510)
  t578 = extract<39:32>(v10510)
  t579 = extract<31:24>(v10510)
  t580 = extract<23:16>(v10510)
  t581 = extract<15:8>(v10510)
  t582 = extract<63:56>(v10531)
  t583 = extract<55:48>(v10531)
  t584 = extract<47:40>(v10531)
  t585 = extract<39:32>(v10531)
  t586 = extract<31:24>(v10531)
  t587 = extract<23:16>(v10531)
  t588 = extract<15:8>(v10531)
  t589 = extract<63:56>(v10902)
  t590 = extract<55:48>(v10902)
  t591 = extract<47:40>(v10902)
  t592 = extract<39:32>(v10902)
  t593 = extract<31:24>(v10902)
  t594 = extract<23:16>(v10902)
  t595 = extract<15:8>(v10902)
  t596 = extract<63:56>(v11000)
  t597 = extract<55:48>(v11000)
  t598 = extract<47:40>(v11000)
  t599 = extract<39:32>(v11000)
  t600 = extract<31:24>(v11000)
  t601 = extract<23:16>(v11000)
  t602 = extract<15:8>(v11000)
  t603 = extract<63:56>(v11031)
  t604 = extract<55:48>(v11031)
  t605 = extract<47:40>(v11031)
  t606 = extract<39:32>(v11031)
  t607 = extract<31:24>(v11031)
  t608 = extract<23:16>(v11031)
  t609 = extract<15:8>(v11031)
  t610 = extract<63:56>(v11087)
  t611 = extract<55:48>(v11087)
  t612 = extract<47:40>(v11087)
  t613 = extract<39:32>(v11087)
  t614 = extract<31:24>(v11087)
  t615 = extract<23:16>(v11087)
  t616 = extract<15:8>(v11087)
  t617 = extract<63:56>(v11151)
  t618 = extract<55:48>(v11151)
  t619 = extract<47:40>(v11151)
  t620 = extract<39:32>(v11151)
  t621 = extract<31:24>(v11151)
  t622 = extract<23:16>(v11151)
  t623 = extract<15:8>(v11151)
  t624 = extract<63:56>(v11170)
  t625 = extract<55:48>(v11170)
  t626 = extract<47:40>(v11170)
  t627 = extract<39:32>(v11170)
  t628 = extract<31:24>(v11170)
  t629 = extract<23:16>(v11170)
  t630 = extract<15:8>(v11170)
  t631 = extract<63:56>(v11189)
  t632 = extract<55:48>(v11189)
  t633 = extract<47:40>(v11189)
  t634 = extract<39:32>(v11189)
  t635 = extract<31:24>(v11189)
  t636 = extract<23:16>(v11189)
  t637 = extract<15:8>(v11189)
  t638 = extract<63:56>(v11282)
  t639 = extract<55:48>(v11282)
  t640 = extract<47:40>(v11282)
  t641 = extract<39:32>(v11282)
  t642 = extract<31:24>(v11282)
  t643 = extract<23:16>(v11282)
  t644 = extract<15:8>(v11282)
  t645 = concat(v11291, v11292, v11293, v11294, v11295, v11296, v11297, v11298, v11247, v11248, v11249, v11250, v11251, v11252, v11253, v11254)
  t646 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t647 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v11198, v11199, v11200, v11201, v11202, v11203, v11204, v11205)
  t648 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v11179, v11180, v11181, v11182, v11183, v11184, v11185, v11186)
  t649 = concat(v11160, v11161, v11162, v11163, v11164, v11165, v11166, v11167, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t650 = concat(v11096, v11097, v11098, v11099, v11100, v11101, v11102, v11103, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t651 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t652 = concat(v11067, v11068, v11069, v11070, v11071, v11072, v11073, v11074, v11040, v11041, v11042, v11043, v11044, v11045, v11046, v11047)
  t653 = concat(v11011, v11012, v11013, v11014, v11015, v11016, v11017, v11018, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t654 = concat(v10125, v10126, v10127, v10128, v10129, v10130, v10131, v10132, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t655 = concat(v10002, v10003, v10004, v10005, v10006, v10007, v10008, v10009, v9991, v9992, v9993, v9994, v9995, v9996, v9997, v9998)
  t656 = extract<63:56>(v11532)
  t657 = extract<55:48>(v11532)
  t658 = extract<47:40>(v11532)
  t659 = extract<39:32>(v11532)
  t660 = extract<31:24>(v11532)
  t661 = extract<23:16>(v11532)
  t662 = extract<15:8>(v11532)
  t663 = extract<63:56>(v12754)
  t664 = extract<55:48>(v12754)
  t665 = extract<47:40>(v12754)
  t666 = extract<39:32>(v12754)
  t667 = extract<31:24>(v12754)
  t668 = extract<23:16>(v12754)
  t669 = extract<15:8>(v12754)
  t670 = (v12978 - v12985)
  t671 = (extract<31:0>(v13004) & extract<31:0>(v12925))
  t672 = extract<63:56>(v13002)
  t673 = extract<55:48>(v13002)
  t674 = extract<47:40>(v13002)
  t675 = extract<39:32>(v13002)
  t676 = extract<31:24>(v13002)
  t677 = extract<23:16>(v13002)
  t678 = extract<15:8>(v13002)
  t679 = (v13338 - v13345)
  t680 = extract<63:56>(v13392)
  t681 = extract<55:48>(v13392)
  t682 = extract<47:40>(v13392)
  t683 = extract<39:32>(v13392)
  t684 = extract<31:24>(v13392)
  t685 = extract<23:16>(v13392)
  t686 = extract<15:8>(v13392)
  t687 = extract<63:56>(v13405)
  t688 = extract<55:48>(v13405)
  t689 = extract<47:40>(v13405)
  t690 = extract<39:32>(v13405)
  t691 = extract<31:24>(v13405)
  t692 = extract<23:16>(v13405)
  t693 = extract<15:8>(v13405)
  t694 = extract<63:56>(v13521)
  t695 = extract<55:48>(v13521)
  t696 = extract<47:40>(v13521)
  t697 = extract<39:32>(v13521)
  t698 = extract<31:24>(v13521)
  t699 = extract<23:16>(v13521)
  t700 = extract<15:8>(v13521)
  t701 = extract<63:56>(v13797)
  t702 = extract<55:48>(v13797)
  t703 = extract<47:40>(v13797)
  t704 = extract<39:32>(v13797)
  t705 = extract<31:24>(v13797)
  t706 = extract<23:16>(v13797)
  t707 = extract<15:8>(v13797)
  t708 = extract<63:56>(v14597)
  t709 = extract<55:48>(v14597)
  t710 = extract<47:40>(v14597)
  t711 = extract<39:32>(v14597)
  t712 = extract<31:24>(v14597)
  t713 = extract<23:16>(v14597)
  t714 = extract<15:8>(v14597)
  t715 = extract<63:56>(v14459)
  t716 = extract<55:48>(v14459)
  t717 = extract<47:40>(v14459)
  t718 = extract<39:32>(v14459)
  t719 = extract<31:24>(v14459)
  t720 = extract<23:16>(v14459)
  t721 = extract<15:8>(v14459)
  t722 = extract<63:56>(v14770)
  t723 = extract<55:48>(v14770)
  t724 = extract<47:40>(v14770)
  t725 = extract<39:32>(v14770)
  t726 = extract<31:24>(v14770)
  t727 = extract<23:16>(v14770)
  t728 = extract<15:8>(v14770)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18109e40d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181149ead: mov rbp, rsp
    rbp = v2770;

    // 0x181149eb7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181149ebf: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181149ec8: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181149ed4: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181149edd: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x181149ee5: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x181149f0c: mov rdi, rdx
    rdi = v2874;

    // 0x181149f13: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181149f2d: mov rcx, r8
    rcx = v2921;

    // 0x181149f44: add rdx, rax
    rdx = v2913;

    // 0x181149f47: mov r13, qword ptr [r12 + 0x120]
    r13 = v2058;

    // 0x181149f8b: mov r10, rax
    r10 = v2959;

    // 0x181149f8e: xor r10, rdx
    r10 = v2998;

    // 0x181149f95: mov rcx, r10
    rcx = v3009;

    // 0x181149f9c: mov rdi, r10
    rdi = v3009;

    // 0x181149fb3: mov rbx, rax
    rbx = v2959;

    // 0x181149fb6: xor rbx, r11
    rbx = v3045;

    // 0x181149fbd: mov rcx, rbx
    rcx = v3056;

    // 0x181149fc4: mov r10, rbx
    r10 = v3056;

    // 0x181149fe6: mov r11, rax
    r11 = v2959;

    // 0x181149fe9: xor r11, rdx
    r11 = v3107;

    // 0x181149ff0: mov rcx, r11
    rcx = v3118;

    // 0x181149ff7: mov rbx, r11
    rbx = v3118;

    // 0x181149ffe: shr rbx, cl
    rbx = v3133;

    // 0x18114a04d: xor r13, rdx
    r13 = t1;

    // 0x18114a059: or r10, rcx
    r10 = v3149;

    // 0x18114a069: mov r11, rax
    r11 = v2959;

    // 0x18114a06c: xor r11, r10
    r11 = v3258;

    // 0x18114a073: mov rcx, r11
    rcx = v3269;

    // 0x18114a07a: mov rbx, r11
    rbx = v3269;

    // 0x18114a0a5: imul r9, rcx
    r9 = v2990;

    // 0x18114a0a9: mov r13, rcx
    r13 = v3330;

    // 0x18114a0b3: mov rcx, r8
    rcx = v3354;

    // 0x18114a0b9: mov r11, qword ptr [rbp - 0x10]
    r11 = v2874;

    // 0x18114a0c5: add rdx, rcx
    rdx = v3378;

    // 0x18114a0f3: sub rdx, rcx
    rdx = v3435;

    // 0x18114a103: mov r9, rcx
    r9 = v3453;

    // 0x18114a11f: mov rbx, r10
    rbx = v3465;

    // 0x18114a18c: imul rdx, r13
    rdx = v3615;

    // 0x18114a1a1: add rsi, r8
    rsi = v3646;

    // 0x18114a1a8: sub rcx, r8
    rcx = v3662;

    // 0x18114a1b8: mov r11, rdx
    r11 = v3703;

    // 0x18114a1c5: xor rax, rdx
    rax = v3713;

    // 0x18114a1cc: mov rcx, rax
    rcx = v3722;

    // 0x18114a1d3: mov rsi, rax
    rsi = v3722;

    // 0x18114a1e7: mov r13, rsi
    r13 = v3762;

    // 0x18114a1fb: mov r9, qword ptr [rbp - 0x58]
    r9 = v2889;

    // 0x18114a1ff: mov rsi, r9
    rsi = v3784;

    // 0x18114a202: xor rsi, rdx
    rsi = v3782;

    // 0x18114a209: mov rcx, rsi
    rcx = v3795;

    // 0x18114a210: mov rax, rsi
    rax = v3795;

    // 0x18114a227: mov r8, r9
    r8 = v3784;

    // 0x18114a22a: xor r8, rsi
    r8 = v3831;

    // 0x18114a231: mov rcx, r8
    rcx = v3842;

    // 0x18114a238: mov rdi, r8
    rdi = v3842;

    // 0x18114a25a: mov rsi, r9
    rsi = v3784;

    // 0x18114a25d: xor rsi, rdx
    rsi = v3893;

    // 0x18114a264: mov rcx, rsi
    rcx = v3904;

    // 0x18114a26b: mov r8, rsi
    r8 = v3904;

    // 0x18114a2fe: xor r9, r8
    r9 = v4110;

    // 0x18114a305: mov rcx, r9
    rcx = v4119;

    // 0x18114a30c: mov r15, r9
    r15 = v4119;

    // 0x18114a33c: mov r10, qword ptr [rbp - 0x48]
    r10 = v2805;

    // 0x18114a340: mov r8, r10
    r8 = v4187;

    // 0x18114a343: xor r8, rdi
    r8 = t2;

    // 0x18114a346: imul r8, rdi
    r8 = t3;

    // 0x18114a34a: mov rcx, r8
    rcx = v4198;

    // 0x18114a34d: shr rcx, 0x3c
    rcx = t4;

    // 0x18114a351: mov r15, r8
    r15 = v4198;

    // 0x18114a354: shr r15, 0x20
    r15 = t5;

    // 0x18114a358: shr r15, cl
    r15 = t6;

    // 0x18114a364: xor r15, r8
    r15 = t7;

    // 0x18114a367: imul r15, rdi
    r15 = t8;

    // 0x18114a375: mov r8, r10
    r8 = v4187;

    // 0x18114a378: xor r8, rax
    r8 = t9;

    // 0x18114a37b: imul r8, rax
    r8 = t10;

    // 0x18114a37f: mov rcx, r8
    rcx = v4267;

    // 0x18114a382: shr rcx, 0x3c
    rcx = t11;

    // 0x18114a386: mov rdi, r8
    rdi = v4267;

    // 0x18114a389: shr rdi, 0x20
    rdi = t12;

    // 0x18114a38d: shr rdi, cl
    rdi = t13;

    // 0x18114a390: xor rdi, r8
    rdi = t14;

    // 0x18114a393: imul rdi, rax
    rdi = t15;

    // 0x18114a397: xor r15, rdi
    r15 = t16;

    // 0x18114a3a4: xor r8, r15
    r8 = t17;

    // 0x18114a3b1: mov r13, r10
    r13 = v4187;

    // 0x18114a3b4: xor r13, rax
    r13 = t18;

    // 0x18114a3b7: imul r13, rax
    r13 = t19;

    // 0x18114a3bb: mov rcx, r13
    rcx = v4334;

    // 0x18114a3be: shr rcx, 0x3c
    rcx = t20;

    // 0x18114a3c2: mov r15, r13
    r15 = v4334;

    // 0x18114a3c5: shr r15, 0x20
    r15 = t21;

    // 0x18114a3c9: shr r15, cl
    r15 = t22;

    // 0x18114a3cc: xor r15, r13
    r15 = t23;

    // 0x18114a3cf: imul r15, rax
    r15 = t24;

    // 0x18114a3d3: xor r15, rdi
    r15 = t25;

    // 0x18114a3e0: xor rcx, r15
    rcx = t26;

    // 0x18114a3e3: mov rax, qword ptr [rbp - 0x28]
    rax = v3330;

    // 0x18114a3e7: or rax, rdx
    rax = v4390;

    // 0x18114a3ee: imul rsi, rax
    rsi = v4086;

    // 0x18114a3f2: mov r9, qword ptr [rbp - 0x10]
    r9 = v2874;

    // 0x18114a415: or rcx, r8
    rcx = t27;

    // 0x18114a418: sete r8b
    r8 = t28;

    // 0x18114a426: mov rax, r10
    rax = v4187;

    // 0x18114a429: xor rax, r13
    rax = t29;

    // 0x18114a42c: imul rax, r13
    rax = t30;

    // 0x18114a430: mov rcx, rax
    rcx = v4472;

    // 0x18114a433: shr rcx, 0x3c
    rcx = t31;

    // 0x18114a437: mov r12, rax
    r12 = v4472;

    // 0x18114a43a: shr r12, 0x20
    r12 = t32;

    // 0x18114a43e: shr r12, cl
    r12 = t33;

    // 0x18114a441: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3380;

    // 0x18114a445: mov r15, qword ptr [rbp - 0x40]
    r15 = v3503;

    // 0x18114a44d: and r8b, r9b
    r8 = t34;

    // 0x18114a450: xor r12, rax
    r12 = t35;

    // 0x18114a453: imul r12, r13
    r12 = t36;

    // 0x18114a457: xor r12, rdi
    r12 = t37;

    // 0x18114a46c: sete cl
    rcx = t38;

    // 0x18114a475: mov rbx, rcx
    rbx = v4550;

    // 0x18114a486: mov r8, r10
    r8 = v4187;

    // 0x18114a489: xor r8, rax
    r8 = t39;

    // 0x18114a48c: imul r8, rax
    r8 = t40;

    // 0x18114a490: mov rcx, r8
    rcx = v4581;

    // 0x18114a493: shr rcx, 0x3c
    rcx = t41;

    // 0x18114a497: mov r9, r8
    r9 = v4581;

    // 0x18114a49a: shr r9, 0x20
    r9 = t42;

    // 0x18114a49e: shr r9, cl
    r9 = t43;

    // 0x18114a4a1: xor r9, r8
    r9 = t44;

    // 0x18114a4a4: imul r9, rax
    r9 = t45;

    // 0x18114a4a8: xor r9, rdi
    r9 = t46;

    // 0x18114a4ab: add rdx, rsi
    rdx = v4410;

    // 0x18114a4ae: sub r9, rdx
    r9 = t47;

    // 0x18114a4bb: add rdi, r9
    rdi = t48;

    // 0x18114a4d2: add rdi, rdx
    rdi = v4628;

    // 0x18114a4df: mov r9, r10
    r9 = v4187;

    // 0x18114a4e2: xor r9, r8
    r9 = t49;

    // 0x18114a4e5: imul r9, r8
    r9 = t50;

    // 0x18114a4e9: mov rcx, r9
    rcx = v4689;

    // 0x18114a4ec: shr rcx, 0x3c
    rcx = t51;

    // 0x18114a4f0: mov rsi, r9
    rsi = v4689;

    // 0x18114a4f3: shr rsi, 0x20
    rsi = t52;

    // 0x18114a4f7: shr rsi, cl
    rsi = t53;

    // 0x18114a504: mov r12, r10
    r12 = v4187;

    // 0x18114a507: mov r15, r10
    r15 = v4187;

    // 0x18114a50a: xor r12, rdx
    r12 = t54;

    // 0x18114a50d: imul r12, rdx
    r12 = t55;

    // 0x18114a511: mov rcx, r12
    rcx = v4731;

    // 0x18114a514: shr rcx, 0x3c
    rcx = t56;

    // 0x18114a518: mov rax, r12
    rax = v4731;

    // 0x18114a51b: shr rax, 0x20
    rax = t57;

    // 0x18114a51f: shr rax, cl
    rax = t58;

    // 0x18114a522: xor rsi, r9
    rsi = t59;

    // 0x18114a525: imul rsi, r8
    rsi = t60;

    // 0x18114a529: xor rax, r12
    rax = t61;

    // 0x18114a52c: imul rax, rdx
    rax = t62;

    // 0x18114a530: xor rsi, rax
    rsi = t63;

    // 0x18114a53d: xor r9, rsi
    r9 = t64;

    // 0x18114a54a: mov rsi, r10
    rsi = v4187;

    // 0x18114a54d: xor rsi, rdx
    rsi = t65;

    // 0x18114a550: imul rsi, rdx
    rsi = t66;

    // 0x18114a554: mov rcx, rsi
    rcx = v4809;

    // 0x18114a557: shr rcx, 0x3c
    rcx = t67;

    // 0x18114a55b: mov r8, rsi
    r8 = v4809;

    // 0x18114a55e: shr r8, 0x20
    r8 = t68;

    // 0x18114a562: shr r8, cl
    r8 = t69;

    // 0x18114a565: xor r8, rsi
    r8 = t70;

    // 0x18114a568: imul r8, rdx
    r8 = t71;

    // 0x18114a56c: xor r8, rax
    r8 = t72;

    // 0x18114a579: xor rcx, r8
    rcx = t73;

    // 0x18114a599: or rcx, r9
    rcx = t74;

    // 0x18114a59c: sete sil
    rsi = t75;

    // 0x18114a5aa: mov r9, r10
    r9 = v4187;

    // 0x18114a5ad: xor r9, rdx
    r9 = t76;

    // 0x18114a5b0: imul r9, rdx
    r9 = t77;

    // 0x18114a5b4: mov rcx, r9
    rcx = v4921;

    // 0x18114a5b7: shr rcx, 0x3c
    rcx = t78;

    // 0x18114a5bb: mov r12, r9
    r12 = v4921;

    // 0x18114a5be: shr r12, 0x20
    r12 = t79;

    // 0x18114a5c2: shr r12, cl
    r12 = t80;

    // 0x18114a5c5: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4037;

    // 0x18114a5d5: mov r10, qword ptr [rbp - 0x18]
    r10 = v3674;

    // 0x18114a5d9: mov r11, qword ptr [rbp - 0x30]
    r11 = v4020;

    // 0x18114a5e1: xor r12, r9
    r12 = t81;

    // 0x18114a5e4: imul r12, rdx
    r12 = t82;

    // 0x18114a5e8: and sil, bl
    rsi = t83;

    // 0x18114a5eb: xor r12, rax
    r12 = t84;

    // 0x18114a601: sete r10b
    r10 = t85;

    // 0x18114a616: mov rsi, r15
    rsi = v4722;

    // 0x18114a619: xor rsi, rdx
    rsi = t86;

    // 0x18114a61c: imul rsi, rdx
    rsi = t87;

    // 0x18114a620: mov rcx, rsi
    rcx = v5038;

    // 0x18114a623: shr rcx, 0x3c
    rcx = t88;

    // 0x18114a627: mov r9, rsi
    r9 = v5038;

    // 0x18114a62a: shr r9, 0x20
    r9 = t89;

    // 0x18114a62e: shr r9, cl
    r9 = t90;

    // 0x18114a631: xor r9, rsi
    r9 = t91;

    // 0x18114a634: imul r9, rdx
    r9 = t92;

    // 0x18114a638: xor r9, rax
    r9 = t93;

    // 0x18114a63f: mov rax, r9
    rax = v5078;

    // 0x18114a642: sub rax, rdi
    rax = t94;

    // 0x18114a645: sub rax, r8
    rax = v5098;

    // 0x18114a652: add rsi, rax
    rsi = t95;

    // 0x18114a65f: mov r9, r15
    r9 = v4722;

    // 0x18114a662: mov rbx, r15
    rbx = v4722;

    // 0x18114a665: xor rbx, r11
    rbx = t96;

    // 0x18114a668: imul rbx, r11
    rbx = t97;

    // 0x18114a66c: mov rcx, rbx
    rcx = v5137;

    // 0x18114a66f: shr rcx, 0x3c
    rcx = t98;

    // 0x18114a673: mov rdx, rbx
    rdx = v5137;

    // 0x18114a676: shr rdx, 0x20
    rdx = t99;

    // 0x18114a67a: shr rdx, cl
    rdx = t100;

    // 0x18114a687: mov r13, r15
    r13 = v4722;

    // 0x18114a68a: xor r13, r12
    r13 = t101;

    // 0x18114a68d: imul r13, r12
    r13 = t102;

    // 0x18114a691: mov rcx, r13
    rcx = v5177;

    // 0x18114a694: shr rcx, 0x3c
    rcx = t103;

    // 0x18114a698: mov rax, r13
    rax = v5177;

    // 0x18114a69b: shr rax, 0x20
    rax = t104;

    // 0x18114a69f: shr rax, cl
    rax = t105;

    // 0x18114a6a2: xor rdx, rbx
    rdx = t106;

    // 0x18114a6a5: imul rdx, r11
    rdx = t107;

    // 0x18114a6a9: xor rax, r13
    rax = t108;

    // 0x18114a6ac: imul rax, r12
    rax = t109;

    // 0x18114a6b0: xor rdx, rax
    rdx = t110;

    // 0x18114a6bd: xor rbx, rdx
    rbx = t111;

    // 0x18114a6ca: mov r11, r15
    r11 = v4722;

    // 0x18114a6cd: xor r11, rdx
    r11 = t112;

    // 0x18114a6d0: imul r11, rdx
    r11 = t113;

    // 0x18114a6d4: mov rcx, r11
    rcx = v5255;

    // 0x18114a6d7: shr rcx, 0x3c
    rcx = t114;

    // 0x18114a6db: mov r12, r11
    r12 = v5255;

    // 0x18114a6de: shr r12, 0x20
    r12 = t115;

    // 0x18114a6e2: shr r12, cl
    r12 = t116;

    // 0x18114a6e5: xor r12, r11
    r12 = t117;

    // 0x18114a6e8: imul r12, rdx
    r12 = t118;

    // 0x18114a6ec: xor r12, rax
    r12 = t119;

    // 0x18114a6f9: xor rcx, r12
    rcx = t120;

    // 0x18114a704: mov r11, qword ptr [rbp - 0x38]
    r11 = v3416;

    // 0x18114a717: add r15, rdi
    r15 = v4670;

    // 0x18114a732: or rcx, rbx
    rcx = t121;

    // 0x18114a735: sete bl
    rbx = t122;

    // 0x18114a742: mov r12, r9
    r12 = v5126;

    // 0x18114a745: xor r12, r14
    r12 = t123;

    // 0x18114a748: imul r12, r14
    r12 = t124;

    // 0x18114a74c: mov rcx, r12
    rcx = v5400;

    // 0x18114a74f: shr rcx, 0x3c
    rcx = t125;

    // 0x18114a753: mov r13, r12
    r13 = v5400;

    // 0x18114a756: shr r13, 0x20
    r13 = t126;

    // 0x18114a75a: shr r13, cl
    r13 = t127;

    // 0x18114a75d: and bl, r11b
    rbx = t128;

    // 0x18114a760: xor r13, r12
    r13 = t129;

    // 0x18114a763: imul r13, r14
    r13 = t130;

    // 0x18114a767: xor r13, rax
    r13 = t131;

    // 0x18114a77a: sete r11b
    r11 = t132;

    // 0x18114a788: xor r9, r12
    r9 = t133;

    // 0x18114a78b: imul r9, r12
    r9 = t134;

    // 0x18114a78f: mov rcx, r9
    rcx = v5482;

    // 0x18114a792: shr rcx, 0x3c
    rcx = t135;

    // 0x18114a796: mov r14, r9
    r14 = v5482;

    // 0x18114a799: shr r14, 0x20
    r14 = t136;

    // 0x18114a79d: shr r14, cl
    r14 = t137;

    // 0x18114a7a6: xor r14, r9
    r14 = t138;

    // 0x18114a7a9: imul r14, r12
    r14 = t139;

    // 0x18114a7ad: xor r14, rax
    r14 = t140;

    // 0x18114a7b0: mov rax, r14
    rax = v5531;

    // 0x18114a7b3: sub rax, rdi
    rax = t141;

    // 0x18114a7b6: sub rax, r8
    rax = v5540;

    // 0x18114a7b9: sub rax, rsi
    rax = v5548;

    // 0x18114a7bc: sub rax, rdx
    rax = v5556;

    // 0x18114a7c9: add rcx, rax
    rcx = t142;

    // 0x18114a7d0: add r15, rdx
    r15 = v5582;

    // 0x18114a7e8: add r15, rcx
    r15 = v5615;

    // 0x18114a7ef: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4550;

    // 0x18114a7f3: or rdi, qword ptr [rbp - 0x70]
    rdi = v4435;

    // 0x18114a7f7: mov r8, qword ptr [rbp - 0x90]
    r8 = v4227;

    // 0x18114a7fe: or r8, rdi
    r8 = v5644;

    // 0x18114a801: or r8, qword ptr [rbp - 0x28]
    r8 = v3330;

    // 0x18114a80f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2831;

    // 0x18114a813: imul rax, rdx
    rax = t143;

    // 0x18114a821: imul rcx, rdx
    rcx = t144;

    // 0x18114a825: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3224;

    // 0x18114a82c: sub rdx, rsi
    rdx = t145;

    // 0x18114a82f: imul r8, rdx
    r8 = v5683;

    // 0x18114a833: mov rdx, r8
    rdx = v5691;

    // 0x18114a836: add rdx, rsi
    rdx = t146;

    // 0x18114a839: or r10, qword ptr [rbp - 0x20]
    r10 = v4884;

    // 0x18114a841: sub rax, rdx
    rax = t147;

    // 0x18114a848: sub rcx, rdx
    rcx = t148;

    // 0x18114a84b: sub rcx, rax
    rcx = v5735;

    // 0x18114a84e: add rax, rdx
    rax = v5697;

    // 0x18114a851: mov rdx, r11
    rdx = v5513;

    // 0x18114a854: or rdx, qword ptr [rbp - 0x18]
    rdx = v5335;

    // 0x18114a860: add rax, rcx
    rax = v5751;

    // 0x18114a863: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x18114a889: mov r15, qword ptr [rbp - 0x58]
    r15 = v2889;

    // 0x18114a88d: mov r8, r15
    r8 = v5827;

    // 0x18114a894: add r8, r10
    r8 = v5817;

    // 0x18114a897: imul r8, qword ptr [rbp - 0x78]
    r8 = v5835;

    // 0x18114a8cd: seta r13b
    r13 = t149;

    // 0x18114a957: or rdx, r15
    rdx = v6147;

    // 0x18114a968: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3465;

    // 0x18114a976: or rcx, rdx
    rcx = v6164;

    // 0x18114a987: sub r10, r12
    r10 = v5847;

    // 0x18114a98a: add rax, r10
    rax = v6158;

    // 0x18114a98d: add rcx, r10
    rcx = v6186;

    // 0x18114a990: add rsi, r10
    rsi = v6186;

    // 0x18114a99a: add r8, r12
    r8 = v5857;

    // 0x18114a99d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5705;

    // 0x18114a9a5: sub rcx, rax
    rcx = v6202;

    // 0x18114a9a8: sub rsi, rax
    rsi = v6210;

    // 0x18114a9ab: add r8, rax
    r8 = v6236;

    // 0x18114a9ae: mov r10, qword ptr [rbp - 0x18]
    r10 = v5335;

    // 0x18114a9b6: sub rsi, rcx
    rsi = v6248;

    // 0x18114a9b9: add r8, rcx
    r8 = v6266;

    // 0x18114a9bc: mov r11, qword ptr [rbp - 0x38]
    r11 = v5513;

    // 0x18114a9c4: add r8, rsi
    r8 = v6288;

    // 0x18114a9c7: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x18114a9dd: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3762;

    // 0x18114a9e7: mov r9, qword ptr [rbp - 0x70]
    r9 = v4435;

    // 0x18114a9ef: add rax, rcx
    rax = v6315;

    // 0x18114aa04: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5078;

    // 0x18114aa08: sub rdx, rax
    rdx = t150;

    // 0x18114aa0b: sub rdx, rcx
    rdx = v6355;

    // 0x18114aa0e: mov rsi, rdx
    rsi = v6363;

    // 0x18114aa1b: add rdx, rsi
    rdx = t151;

    // 0x18114aa27: add rsi, rax
    rsi = v6331;

    // 0x18114aa3b: sub r14, rax
    r14 = t152;

    // 0x18114aa3e: sub r14, rcx
    r14 = v6411;

    // 0x18114aa41: sub r14, rdx
    r14 = v6419;

    // 0x18114aa44: sub r14, rdi
    r14 = v6427;

    // 0x18114aa51: add rax, r14
    rax = t153;

    // 0x18114aa5c: add rsi, rdi
    rsi = v6457;

    // 0x18114aa6c: add rcx, rax
    rcx = v6475;

    // 0x18114aa81: mov r8, qword ptr [rbp - 0x78]
    r8 = v4392;

    // 0x18114aa85: mov rcx, r8
    rcx = v6504;

    // 0x18114aa88: imul rcx, rdx
    rcx = v6502;

    // 0x18114aa9d: imul r8, rax
    r8 = v6520;

    // 0x18114aab2: sub r8, rax
    r8 = v6522;

    // 0x18114aac7: sub r8, rsi
    r8 = v6540;

    // 0x18114aae2: sub r8, rdi
    r8 = v6562;

    // 0x18114aaed: add rax, rcx
    rax = v6512;

    // 0x18114aaf0: add rax, rsi
    rax = v6612;

    // 0x18114aaf3: add rax, rdi
    rax = v6620;

    // 0x18114aaf6: add rax, r8
    rax = v6628;

    // 0x18114ab11: pop rbp
    rbp = v2057;

    // 0x1816961cd: mov rbp, rsp
    rbp = v6675;

    // 0x1816961d7: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1816961df: mov rax, qword ptr [r12 + 0x170]
    rax = v6292;

    // 0x1816961eb: mov r11, qword ptr [r12 + 0x198]
    r11 = v6483;

    // 0x181696220: mov r9, rcx
    r9 = v6735;

    // 0x181696223: mov r10, rcx
    r10 = v6735;

    // 0x181696226: xor r9, r8
    r9 = v6737;

    // 0x18169622d: mov rcx, r9
    rcx = v6750;

    // 0x181696234: mov rdi, r9
    rdi = v6750;

    // 0x181696252: mov r9, r10
    r9 = v6741;

    // 0x181696255: mov r15, r10
    r15 = v6741;

    // 0x181696258: xor r9, r8
    r9 = v6798;

    // 0x18169625f: mov rcx, r9
    rcx = v6811;

    // 0x181696266: mov r10, r9
    r10 = v6811;

    // 0x18169627a: mov r14, r10
    r14 = v6847;

    // 0x181696294: mov r9, r15
    r9 = v6802;

    // 0x18169629e: xor r9, rdi
    r9 = v6869;

    // 0x1816962a5: mov rcx, r9
    rcx = v6891;

    // 0x1816962ac: mov r10, r9
    r10 = v6891;

    // 0x1816962d3: or rcx, r8
    rcx = v6862;

    // 0x1816962e4: mov r9, r15
    r9 = v6802;

    // 0x1816962e7: xor r9, r8
    r9 = v6974;

    // 0x1816962ee: mov rcx, r9
    rcx = v6985;

    // 0x1816962f5: mov r10, r9
    r10 = v6985;

    // 0x1816962fc: shr r10, cl
    r10 = v7000;

    // 0x181696328: imul rcx, rax
    rcx = v7042;

    // 0x18169633e: mov r9, rax
    r9 = v7087;

    // 0x18169636a: mov r14, r11
    r14 = v6712;

    // 0x181696392: or r8, r9
    r8 = v7089;

    // 0x18169639f: add rcx, qword ptr [r12 + 0x80]
    rcx = t154;

    // 0x1816963ae: imul rsi, r8
    rsi = v7189;

    // 0x1816963bc: add rcx, qword ptr [r12 + 0x88]
    rcx = v7245;

    // 0x1816963d8: add rcx, qword ptr [r12 + 0x190]
    rcx = v7274;

    // 0x1816963e7: mov rcx, qword ptr [r12]
    rcx = v5623;

    // 0x1816963f2: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1816963fe: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18169640a: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181696416: mov rcx, qword ptr [r12 + 0x78]
    rcx = v5783;

    // 0x181696422: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18169642e: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18169643d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18169644c: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18169645b: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x181696481: mov r9, rax
    r9 = v7427;

    // 0x181696484: xor r9, rdx
    r9 = v7429;

    // 0x18169648b: mov rcx, r9
    rcx = v7440;

    // 0x181696492: mov r11, r9
    r11 = v7440;

    // 0x1816964ad: mov r9, rax
    r9 = v7427;

    // 0x1816964b0: xor r9, rdx
    r9 = v7480;

    // 0x1816964b7: mov rcx, r9
    rcx = v7491;

    // 0x1816964be: mov rbx, r9
    rbx = v7491;

    // 0x1816964dc: mov rsi, r14
    rsi = v7145;

    // 0x181696511: mov r15, rax
    r15 = v7427;

    // 0x181696518: xor r15, rbx
    r15 = v7592;

    // 0x18169651f: mov rcx, r15
    rcx = v7614;

    // 0x18169652d: mov r12, r15
    r12 = v7614;

    // 0x181696571: xor rax, r14
    rax = v7724;

    // 0x181696578: mov rcx, rax
    rcx = v7733;

    // 0x18169657f: mov r12, rax
    r12 = v7733;

    // 0x1816965ba: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7048;

    // 0x1816965c1: or rcx, r9
    rcx = v7827;

    // 0x1816965c4: imul rcx, r13
    rcx = v7552;

    // 0x1816965ce: imul r10, r8
    r10 = v7853;

    // 0x1816965d2: mov rdi, qword ptr [rbp - 8]
    rdi = v6697;

    // 0x181696600: mov rax, rdi
    rax = v7865;

    // 0x181696637: mov r9, qword ptr [rbp - 0x38]
    r9 = v7087;

    // 0x18169663b: imul rdx, r9
    rdx = v7937;

    // 0x181696650: mov r13, rsi
    r13 = v7540;

    // 0x18169669d: imul rdx, r9
    rdx = v8002;

    // 0x1816966ac: imul rdi, r9
    rdi = v8029;

    // 0x1816966ba: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7412;

    // 0x1816966c1: imul rsi, rdx
    rsi = t155;

    // 0x1816966c5: add rsi, qword ptr [rdi + r10]
    rsi = v8089;

    // 0x18169672e: mov rsi, rax
    rsi = v8196;

    // 0x181696731: imul rcx, r9
    rcx = v8056;

    // 0x18169673d: imul rdi, r9
    rdi = v8131;

    // 0x18169674c: imul r8, r9
    r8 = v8158;

    // 0x181696750: mov r15, r9
    r15 = v7964;

    // 0x18169675d: mov rax, qword ptr [rbp - 0x10]
    rax = v7360;

    // 0x181696761: imul rax, rcx
    rax = t156;

    // 0x181696765: add rax, qword ptr [r8 + r10]
    rax = v8250;

    // 0x18169677a: mov r9, qword ptr [rbp - 0x40]
    r9 = v6699;

    // 0x18169677e: mov rdx, r9
    rdx = v8275;

    // 0x181696781: xor rdx, rax
    rdx = v8273;

    // 0x181696788: mov rcx, rdx
    rcx = v8286;

    // 0x18169678f: mov rdi, rdx
    rdi = v8286;

    // 0x1816967a6: mov r10, r9
    r10 = v8275;

    // 0x1816967a9: xor r10, r8
    r10 = v8322;

    // 0x1816967b0: mov rcx, r10
    rcx = v8333;

    // 0x1816967b7: mov rdx, r10
    rdx = v8333;

    // 0x1816967d9: mov r10, r9
    r10 = v8275;

    // 0x1816967dc: xor r10, r8
    r10 = v8384;

    // 0x1816967e3: mov rcx, r10
    rcx = v8395;

    // 0x1816967ea: mov r14, r10
    r14 = v8395;

    // 0x181696822: mov r10, r9
    r10 = v8275;

    // 0x181696825: xor r10, rdi
    r10 = v8461;

    // 0x18169682c: mov rcx, r10
    rcx = v8472;

    // 0x181696833: mov r14, r10
    r14 = v8472;

    // 0x181696854: imul rsi, r15
    rsi = v8204;

    // 0x181696872: mov r10, r9
    r10 = v8275;

    // 0x181696875: xor r10, r8
    r10 = v8559;

    // 0x18169687c: mov rcx, r10
    rcx = v8570;

    // 0x181696883: mov r14, r10
    r14 = v8570;

    // 0x1816968b3: mov r10, r9
    r10 = v8275;

    // 0x1816968b6: xor r10, r8
    r10 = v8636;

    // 0x1816968bd: mov rcx, r10
    rcx = v8647;

    // 0x1816968c4: mov rdx, r10
    rdx = v8647;

    // 0x1816968e5: mov r14, r9
    r14 = v8275;

    // 0x1816968e8: mov rdi, r9
    rdi = v8275;

    // 0x1816968eb: xor rdi, rax
    rdi = v8698;

    // 0x1816968f2: mov rcx, rdi
    rcx = v8711;

    // 0x1816968f9: mov r8, rdi
    r8 = v8711;

    // 0x181696914: mov r12, rbx
    r12 = v8683;

    // 0x181696928: sub r9, rbx
    r9 = v8792;

    // 0x181696947: sub r12, r9
    r12 = v8773;

    // 0x181696954: add rcx, r12
    rcx = v8844;

    // 0x181696957: imul rcx, rax
    rcx = v8846;

    // 0x18169695b: mov r13, rcx
    r13 = v8854;

    // 0x181696981: mov rax, r14
    rax = v8700;

    // 0x181696984: xor rax, r8
    rax = v8896;

    // 0x18169698b: mov rcx, rax
    rcx = v8907;

    // 0x181696992: mov r15, rax
    r15 = v8907;

    // 0x1816969bd: mov rax, r14
    rax = v8700;

    // 0x1816969c0: xor rax, r8
    rax = v8963;

    // 0x1816969c7: mov rcx, rax
    rcx = v8974;

    // 0x1816969ce: mov r15, rax
    r15 = v8974;

    // 0x181696a09: mov r14, qword ptr [rbp - 0x20]
    r14 = v7797;

    // 0x181696a22: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7427;

    // 0x181696a26: xor rdx, rax
    rdx = v9107;

    // 0x181696a2d: mov rcx, rdx
    rcx = v9118;

    // 0x181696a34: mov rdi, rdx
    rdi = v9118;

    // 0x181696a4c: sub rdi, rbx
    rdi = v9158;

    // 0x181696a53: mov r8, r13
    r8 = v8858;

    // 0x181696a56: lea rcx, [r9 + r13]
    rcx = v8858;

    // 0x181696a5a: mov rax, rdi
    rax = v9176;

    // 0x181696a60: mov rdi, rcx
    rdi = v9197;

    // 0x181696a7e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6802;

    // 0x181696a85: xor rdx, rax
    rdx = v9232;

    // 0x181696a8c: mov rcx, rdx
    rcx = v9243;

    // 0x181696a93: mov r13, rdx
    r13 = v9243;

    // 0x181696a9d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7048;

    // 0x181696ab7: sub r13, rbx
    r13 = v9303;

    // 0x181696aba: mov rax, r13
    rax = v9314;

    // 0x181696ac0: sub rax, r15
    rax = v9324;

    // 0x181696ad4: mov rax, r8
    rax = v9195;

    // 0x181696ad7: add rax, r15
    rax = v9354;

    // 0x181696ae1: sub r12, rbx
    r12 = v9375;

    // 0x181696aee: mov r8, qword ptr [rbp - 0xf0]
    r8 = v8227;

    // 0x181696af5: mov r11, r8
    r11 = v9393;

    // 0x181696af8: xor r11, rsi
    r11 = v9391;

    // 0x181696aff: mov rcx, r11
    rcx = v9404;

    // 0x181696b06: mov rdx, r11
    rdx = v9404;

    // 0x181696b2e: mov r11, r8
    r11 = v9393;

    // 0x181696b31: xor r11, rsi
    r11 = v9454;

    // 0x181696b38: mov rcx, r11
    rcx = v9465;

    // 0x181696b3f: mov r12, r11
    r12 = v9465;

    // 0x181696b6a: mov rax, r8
    rax = v9393;

    // 0x181696b6d: xor rax, rsi
    rax = v9521;

    // 0x181696b74: mov rcx, rax
    rcx = v9532;

    // 0x181696b7b: mov r12, rax
    r12 = v9532;

    // 0x181696b9c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7087;

    // 0x181696bac: imul r10, r14
    r10 = v9435;

    // 0x181696bc4: mov rsi, r8
    rsi = v9393;

    // 0x181696bc7: xor rsi, rax
    rsi = v9621;

    // 0x181696bce: mov rcx, rsi
    rcx = v9632;

    // 0x181696bd5: mov r12, rsi
    r12 = v9632;

    // 0x181696bdc: shr r12, cl
    r12 = v9647;

    // 0x181696bff: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8528;

    // 0x181696c1c: xor r8, rax
    r8 = v9715;

    // 0x181696c23: mov rcx, r8
    rcx = v9724;

    // 0x181696c2a: mov r12, r8
    r12 = v9724;

    // 0x181696c48: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8683;

    // 0x181696c4c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9197;

    // 0x181696c50: add rcx, rdx
    rcx = v9793;

    // 0x181696c53: mov rax, r12
    rax = v9773;

    // 0x181696c59: sub rax, r15
    rax = v9805;

    // 0x181696c5c: sub rax, rbx
    rax = v9813;

    // 0x181696c6f: mov rax, qword ptr [rbp - 0xd8]
    rax = v7295;

    // 0x181696c76: add rax, rdx
    rax = v9847;

    // 0x181696c80: add r9, rax
    r9 = v9849;

    // 0x181696c87: add r9, rbx
    r9 = v9876;

    // 0x181696ca2: add rax, rcx
    rax = v9902;

    // 0x181696ca5: mov rdx, rax
    rdx = v9925;

    // 0x181696cac: mov rax, qword ptr [rbp - 0xb0]
    rax = v7308;

    // 0x181696cb3: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8210;

    // 0x181696cb7: sub rcx, rax
    rcx = t157;

    // 0x181696cba: or r14, rdi
    r14 = v9599;

    // 0x181696cbd: imul rcx, r14
    rcx = v9950;

    // 0x181696cc5: add rcx, rax
    rcx = t158;

    // 0x181696cc8: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6300;

    // 0x181696ce0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7893;

    // 0x181696cf9: add rcx, qword ptr [rbp - 0xb8]
    rcx = v7321;

    // 0x181696d0d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8883;

    // 0x181696d13: or rsi, qword ptr [rbp - 0xc8]
    rsi = v7147;

    // 0x181696d1a: or rsi, qword ptr [rbp - 0xa0]
    rsi = v7812;

    // 0x181696d28: mov r15, qword ptr [rbp - 0x48]
    r15 = v9274;

    // 0x181696d2f: mov rdx, rsi
    rdx = v10083;

    // 0x181696d32: mov rbx, rsi
    rbx = v10083;

    // 0x181696d35: or rdx, r14
    rdx = v10090;

    // 0x181696d3f: imul rcx, rdx
    rcx = v10026;

    // 0x181696d43: add rcx, rax
    rcx = v10112;

    // 0x181696d4a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7347;

    // 0x181696d51: mov rcx, rsi
    rcx = v10135;

    // 0x181696d54: and rcx, 0xffffffffffffff00
    rcx = t159;

    // 0x181696d5b: mov r11, qword ptr [rbp - 0x40]
    r11 = v6699;

    // 0x181696d63: or rcx, rax
    rcx = v10139;

    // 0x181696d70: imul rdx, rcx
    rdx = t160;

    // 0x181696d85: imul rdx, rcx
    rdx = t161;

    // 0x181696d89: add rsi, rdx
    rsi = t162;

    // 0x181696d8c: mov r10, rsi
    r10 = v10180;

    // 0x181696da0: mov rdi, qword ptr [rbp - 8]
    rdi = v6697;

    // 0x181696da8: add rcx, rdx
    rcx = t163;

    // 0x181696db3: mov r12, qword ptr [rbp - 0x120]
    r12 = v8818;

    // 0x181696dbd: mov rax, rsi
    rax = v10230;

    // 0x181696dc0: imul rax, r10
    rax = v10188;

    // 0x181696dcb: sub rcx, rax
    rcx = t164;

    // 0x181696dd8: add rax, rcx
    rax = t165;

    // 0x181696ddb: mov r10, rax
    r10 = v10264;

    // 0x181696dec: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7360;

    // 0x181696df0: imul rdx, rcx
    rdx = t166;

    // 0x181696dfb: imul rcx, rbx
    rcx = v10278;

    // 0x181696e0c: imul rdx, rcx
    rdx = t167;

    // 0x181696e17: imul rcx, rax
    rcx = t168;

    // 0x181696e1b: add rcx, qword ptr [rbp - 0x98]
    rcx = t169;

    // 0x181696e63: imul rsi, r11
    rsi = v10377;

    // 0x181696e81: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9089;

    // 0x181696e90: sub r11, rcx
    r11 = v10426;

    // 0x181696e97: mov rsi, r15
    rsi = v10081;

    // 0x181696e9d: sub r14, rcx
    r14 = v10465;

    // 0x181696ea0: sub r14, r11
    r14 = v10473;

    // 0x181696ea6: imul rbx, qword ptr [rbp - 0xe8]
    rbx = v7412;

    // 0x181696ebb: imul rax, rbx
    rax = t170;

    // 0x181696ed0: imul rbx, rax
    rbx = t171;

    // 0x181696ed4: add rbx, qword ptr [rbp - 0xc0]
    rbx = t172;

    // 0x181696ee9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8683;

    // 0x181696eed: sub rdx, rbx
    rdx = v10550;

    // 0x181696ef0: mov rax, qword ptr [rbp - 0x80]
    rax = v8753;

    // 0x181696ef8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8773;

    // 0x181696efc: sub rcx, rdx
    rcx = v10568;

    // 0x181696f09: add r15, rcx
    r15 = v10578;

    // 0x181696f0c: imul r15, r12
    r15 = v10580;

    // 0x181696f10: add r15, rdx
    r15 = v10588;

    // 0x181696f13: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9176;

    // 0x181696f2e: sub r13, rdx
    r13 = v10624;

    // 0x181696f45: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9700;

    // 0x181696f4c: sub rcx, rbx
    rcx = v10663;

    // 0x181696f57: sub rcx, rdx
    rcx = v10671;

    // 0x181696f5a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7295;

    // 0x181696f61: add rdx, r8
    rdx = v10702;

    // 0x181696f9e: lea rdx, [rax + r13]
    rdx = v10753;

    // 0x181696fa2: imul rdx, r12
    rdx = v10755;

    // 0x181696fca: sub rax, rdx
    rax = v10787;

    // 0x181696fd4: sub rax, r13
    rax = v10820;

    // 0x181696fe4: mov rax, qword ptr [rbp - 0x70]
    rax = v9958;

    // 0x181696fe8: mov r8, qword ptr [rbp - 0x10]
    r8 = v10327;

    // 0x181696fec: imul r8, rax
    r8 = v10860;

    // 0x181696ff0: mov r10, qword ptr [rbp - 0x128]
    r10 = v8068;

    // 0x181696ff7: sub r10, qword ptr [rbp - 0x100]
    r10 = t173;

    // 0x181696ffe: imul r10, rax
    r10 = v10868;

    // 0x181697002: mov r12, qword ptr [rbp - 0x130]
    r12 = v7399;

    // 0x181697009: mov r9, qword ptr [rbp - 0xf0]
    r9 = v8227;

    // 0x181697010: sub r9, r12
    r9 = t174;

    // 0x181697013: imul r9, rax
    r9 = v10884;

    // 0x18169701b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10531;

    // 0x18169701f: imul rdx, rax
    rdx = v10900;

    // 0x181697027: mov rdx, qword ptr [rbp - 8]
    rdx = v10722;

    // 0x18169702b: imul rdx, rax
    rdx = v10917;

    // 0x181697033: imul rcx, rax
    rcx = v10850;

    // 0x18169703b: or rax, rsi
    rax = v10858;

    // 0x18169703e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10159;

    // 0x181697045: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v10239;

    // 0x18169704c: add rdx, rsi
    rdx = t175;

    // 0x18169704f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10180;

    // 0x181697056: sub rcx, rsi
    rcx = t176;

    // 0x181697059: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10772;

    // 0x18169705d: add rdx, rsi
    rdx = v10960;

    // 0x181697060: sub rcx, rsi
    rcx = v10970;

    // 0x181697063: imul rcx, rax
    rcx = v10988;

    // 0x181697067: add rcx, rdx
    rcx = t177;

    // 0x18169706a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6300;

    // 0x181697075: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7222;

    // 0x18169707c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10094;

    // 0x181697083: imul rcx, rdi
    rcx = v11021;

    // 0x181697091: add rax, rcx
    rax = t178;

    // 0x18169709b: mov rcx, qword ptr [rbp - 0x140]
    rcx = v7247;

    // 0x1816970a2: imul rcx, rdi
    rcx = v11050;

    // 0x1816970ba: mov rax, qword ptr [rbp - 0xa0]
    rax = v10308;

    // 0x1816970c1: add rax, qword ptr [rbp - 0xa8]
    rax = t179;

    // 0x1816970c8: add r8, rax
    r8 = t180;

    // 0x1816970dc: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7990;

    // 0x1816970e6: mov rax, qword ptr [rbp - 0x138]
    rax = v7373;

    // 0x1816970ed: sub rax, rdx
    rax = t181;

    // 0x1816970fa: add rcx, rax
    rcx = t182;

    // 0x18169710a: imul rcx, rdi
    rcx = v11129;

    // 0x18169710e: add rax, rcx
    rax = t183;

    // 0x181697118: add r10, qword ptr [rbp - 0x100]
    r10 = t184;

    // 0x181697126: add r9, r12
    r9 = t185;

    // 0x181697130: mov rax, qword ptr [rbp - 0x98]
    rax = v10436;

    // 0x181697137: add rax, qword ptr [rbp - 0x40]
    rax = v10389;

    // 0x18169713b: add rax, r11
    rax = v11210;

    // 0x18169713e: mov rcx, rax
    rcx = v11218;

    // 0x18169714e: add rax, r14
    rax = v10896;

    // 0x181697165: imul rax, qword ptr [rbp - 0xe8]
    rax = t186;

    // 0x18169716d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10510;

    // 0x181697174: add rcx, rax
    rcx = t187;

    // 0x181697177: mov rax, qword ptr [rbp - 0x28]
    rax = v10902;

    // 0x18169717b: add rax, rcx
    rax = t188;

    // 0x181697185: imul rdi, qword ptr [rbp - 0x150]
    rdi = v7276;

    // 0x1816971a8: add r15, qword ptr [rbp - 0xc0]
    r15 = v11326;

    // 0x1816971af: add r15, qword ptr [rbp - 0x30]
    r15 = v11334;

    // 0x1816971ff: mov rdx, qword ptr [rbp - 0x158]
    rdx = v7334;

    // 0x181697206: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v7295;

    // 0x18169721d: add rcx, rax
    rcx = v11437;

    // 0x181697227: add rbx, rdx
    rbx = v11423;

    // 0x18169722e: add rbx, qword ptr [rbp - 0x20]
    rbx = v11472;

    // 0x181697232: add rbx, r13
    rbx = v11480;

    // 0x18169724a: mov r12, rsi
    r12 = v11008;

    // 0x181697254: pop rbp
    rbp = v6670;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11390;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11445;

    // 0x180390c4e: mov rsp, r12
    rsp = v11522;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;
    zmm0 = t192;
    zmm0 = t193;
    zmm0 = t194;
    zmm0 = t195;
    zmm0 = t196;
    zmm0 = t197;
    zmm0 = t198;
    zmm0 = t199;

    // 0x180390c85: mov r12, rsp
    r12 = v12345;

    // 0x18166d12d: mov rbp, rsp
    rbp = v12437;

    // 0x18166d13f: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v12398;

    // 0x18166d199: add rdx, rdi
    rdx = v12507;

    // 0x18166d1c1: mov rax, r8
    rax = v12587;

    // 0x18166d1c8: mov r9, qword ptr [r12 + 0x120]
    r9 = v11189;

    // 0x18166d1e0: sub r8, rdi
    r8 = v12613;

    // 0x18166d1fa: mov rdi, r9
    rdi = v12602;

    // 0x18166d1fd: mov rbx, r9
    rbx = v12602;

    // 0x18166d200: xor rdi, r8
    rdi = t200;

    // 0x18166d203: imul rdi, r8
    rdi = t201;

    // 0x18166d207: mov rcx, rdi
    rcx = v12652;

    // 0x18166d20a: shr rcx, 0x3c
    rcx = t202;

    // 0x18166d20e: mov r9, rdi
    r9 = v12652;

    // 0x18166d211: shr r9, 0x20
    r9 = t203;

    // 0x18166d215: shr r9, cl
    r9 = t204;

    // 0x18166d218: xor r9, rdi
    r9 = t205;

    // 0x18166d225: mov r11, rbx
    r11 = v12643;

    // 0x18166d228: xor r11, r10
    r11 = t206;

    // 0x18166d22b: imul r11, r10
    r11 = t207;

    // 0x18166d22f: mov rcx, r11
    rcx = v12699;

    // 0x18166d232: shr rcx, 0x3c
    rcx = t208;

    // 0x18166d236: mov rdi, r11
    rdi = v12699;

    // 0x18166d239: shr rdi, 0x20
    rdi = t209;

    // 0x18166d23d: shr rdi, cl
    rdi = t210;

    // 0x18166d240: imul r9, r8
    r9 = t211;

    // 0x18166d244: xor rdi, r11
    rdi = t212;

    // 0x18166d247: imul rdi, r10
    rdi = t213;

    // 0x18166d24b: xor r9, rdi
    r9 = t214;

    // 0x18166d258: mov r11, rbx
    r11 = v12643;

    // 0x18166d25b: mov r15, rbx
    r15 = v12643;

    // 0x18166d25e: xor r11, r10
    r11 = t215;

    // 0x18166d261: imul r11, r10
    r11 = t216;

    // 0x18166d265: mov rcx, r11
    rcx = v12763;

    // 0x18166d268: shr rcx, 0x3c
    rcx = t217;

    // 0x18166d26c: mov rbx, r11
    rbx = v12763;

    // 0x18166d26f: shr rbx, 0x20
    rbx = t218;

    // 0x18166d273: shr rbx, cl
    rbx = t219;

    // 0x18166d280: add r8, r9
    r8 = t220;

    // 0x18166d283: xor rbx, r11
    rbx = t221;

    // 0x18166d286: imul rbx, r10
    rbx = t222;

    // 0x18166d28a: xor rbx, rdi
    rbx = t223;

    // 0x18166d297: xor r9, rbx
    r9 = t224;

    // 0x18166d2a4: mov r11, r15
    r11 = v12754;

    // 0x18166d2ae: xor r11, r10
    r11 = t225;

    // 0x18166d2b1: imul r11, r10
    r11 = t226;

    // 0x18166d2b5: mov rcx, r11
    rcx = v12851;

    // 0x18166d2b8: shr rcx, 0x3c
    rcx = t227;

    // 0x18166d2bc: mov rbx, r11
    rbx = v12851;

    // 0x18166d2bf: shr rbx, 0x20
    rbx = t228;

    // 0x18166d2c3: shr rbx, cl
    rbx = t229;

    // 0x18166d2c6: xor rbx, r11
    rbx = t230;

    // 0x18166d2cd: imul rbx, r10
    rbx = t231;

    // 0x18166d2d1: xor rbx, rdi
    rbx = t232;

    // 0x18166d2de: xor rcx, rbx
    rcx = t233;

    // 0x18166d2e3: or rcx, r9
    rcx = t234;

    // 0x18166d2e6: sete bl
    rbx = t235;

    // 0x18166d2f3: mov r10, r15
    r10 = v12754;

    // 0x18166d2f6: xor r10, r9
    r10 = t236;

    // 0x18166d2f9: imul r10, r9
    r10 = t237;

    // 0x18166d2fd: mov rcx, r10
    rcx = v12938;

    // 0x18166d300: shr rcx, 0x3c
    rcx = t238;

    // 0x18166d304: mov r11, r10
    r11 = v12938;

    // 0x18166d307: shr r11, 0x20
    r11 = t239;

    // 0x18166d30b: shr r11, cl
    r11 = t240;

    // 0x18166d30e: xor r11, r10
    r11 = t241;

    // 0x18166d311: imul r11, r9
    r11 = t242;

    // 0x18166d315: xor r11, rdi
    r11 = t243;

    // 0x18166d327: mov rax, qword ptr [r12 + 0x80]
    rax = v11031;

    // 0x18166d32f: sete dil
    rdi = t244;

    // 0x18166d333: and edi, ebx
    rdi = t245;

    // 0x18166d335: imul rdi, r8
    rdi = t246;

    // 0x18166d355: mov r8, rax
    r8 = v13002;

    // 0x18166d358: xor r8, r10
    r8 = t247;

    // 0x18166d35b: imul r8, r10
    r8 = t248;

    // 0x18166d35f: mov rcx, r8
    rcx = v13048;

    // 0x18166d362: shr rcx, 0x3c
    rcx = t249;

    // 0x18166d366: mov r9, r8
    r9 = v13048;

    // 0x18166d369: shr r9, 0x20
    r9 = t250;

    // 0x18166d36d: shr r9, cl
    r9 = t251;

    // 0x18166d370: xor r9, r8
    r9 = t252;

    // 0x18166d37d: mov r15, rax
    r15 = v13002;

    // 0x18166d380: xor r15, r11
    r15 = t253;

    // 0x18166d383: imul r15, r11
    r15 = t254;

    // 0x18166d387: mov rcx, r15
    rcx = v13095;

    // 0x18166d38a: shr rcx, 0x3c
    rcx = t255;

    // 0x18166d38e: mov r8, r15
    r8 = v13095;

    // 0x18166d391: shr r8, 0x20
    r8 = t256;

    // 0x18166d395: shr r8, cl
    r8 = t257;

    // 0x18166d398: imul r9, r10
    r9 = t258;

    // 0x18166d39c: xor r8, r15
    r8 = t259;

    // 0x18166d39f: imul r8, r11
    r8 = t260;

    // 0x18166d3a3: xor r9, r8
    r9 = t261;

    // 0x18166d3b0: mov r11, rax
    r11 = v13002;

    // 0x18166d3b3: xor r11, r10
    r11 = t262;

    // 0x18166d3b6: imul r11, r10
    r11 = t263;

    // 0x18166d3ba: mov rcx, r11
    rcx = v13157;

    // 0x18166d3bd: shr rcx, 0x3c
    rcx = t264;

    // 0x18166d3c1: mov r15, r11
    r15 = v13157;

    // 0x18166d3c4: shr r15, 0x20
    r15 = t265;

    // 0x18166d3c8: shr r15, cl
    r15 = t266;

    // 0x18166d3d5: xor rcx, r9
    rcx = t267;

    // 0x18166d3d8: xor r15, r11
    r15 = t268;

    // 0x18166d3db: imul r15, r10
    r15 = t269;

    // 0x18166d3df: xor r15, r8
    r15 = t270;

    // 0x18166d3ec: xor r10, r15
    r10 = t271;

    // 0x18166d407: sub r9, rdi
    r9 = t272;

    // 0x18166d40e: or r10, rcx
    r10 = t273;

    // 0x18166d411: sete r10b
    r10 = t274;

    // 0x18166d41f: mov r15, rax
    r15 = v13002;

    // 0x18166d426: xor r15, r11
    r15 = t275;

    // 0x18166d429: imul r15, r11
    r15 = t276;

    // 0x18166d42d: mov rcx, r15
    rcx = v13289;

    // 0x18166d430: shr rcx, 0x3c
    rcx = t277;

    // 0x18166d434: mov r13, r12
    r13 = v12354;

    // 0x18166d437: mov r12, r15
    r12 = v13289;

    // 0x18166d43a: shr r12, 0x20
    r12 = t278;

    // 0x18166d43e: shr r12, cl
    r12 = t279;

    // 0x18166d441: xor r12, r15
    r12 = t280;

    // 0x18166d444: imul r12, r11
    r12 = t281;

    // 0x18166d44b: xor r12, r8
    r12 = t282;

    // 0x18166d45f: mov rcx, qword ptr [r13]
    rcx = v12377;

    // 0x18166d472: mov rcx, qword ptr [r13 + 0x78]
    rcx = v11000;

    // 0x18166d47a: mov rcx, qword ptr [r13 + 0xa0]
    rcx = v2055;

    // 0x18166d4a1: mov r15, qword ptr [rsi + rdx]
    r15 = v2234;

    // 0x18166d4aa: sete dl
    rdx = t283;

    // 0x18166d4b2: mov rsi, rdx
    rsi = v13452;

    // 0x18166d4c3: xor rax, rdx
    rax = t284;

    // 0x18166d4c6: imul rax, rdx
    rax = t285;

    // 0x18166d4ca: mov rcx, rax
    rcx = v13481;

    // 0x18166d4cd: shr rcx, 0x3c
    rcx = t286;

    // 0x18166d4d1: mov r11, rax
    r11 = v13481;

    // 0x18166d4d4: shr r11, 0x20
    r11 = t287;

    // 0x18166d4d8: shr r11, cl
    r11 = t288;

    // 0x18166d4db: xor r11, rax
    r11 = t289;

    // 0x18166d4de: imul r11, rdx
    r11 = t290;

    // 0x18166d4e2: xor r11, r8
    r11 = t291;

    // 0x18166d4ec: add r9, rdi
    r9 = v13014;

    // 0x18166d4ef: mov rcx, r11
    rcx = v13521;

    // 0x18166d4f2: sub rcx, r9
    rcx = t292;

    // 0x18166d4ff: add rax, rcx
    rax = t293;

    // 0x18166d510: mov rdi, r15
    rdi = v13444;

    // 0x18166d51a: mov rcx, rdi
    rcx = v13582;

    // 0x18166d521: mov r8, rdi
    r8 = v13582;

    // 0x18166d52b: add rax, r9
    rax = v13539;

    // 0x18166d53f: mov r9, r15
    r9 = v13444;

    // 0x18166d549: mov rcx, r9
    rcx = v13641;

    // 0x18166d550: mov rdx, r9
    rdx = v13641;

    // 0x18166d57b: mov r9, r15
    r9 = v13444;

    // 0x18166d585: mov rcx, r9
    rcx = v13708;

    // 0x18166d58c: mov r11, r9
    r11 = v13708;

    // 0x18166d5ba: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12494;

    // 0x18166d5cb: mov r10, rax
    r10 = v13611;

    // 0x18166d5ce: sub r11, rax
    r11 = t294;

    // 0x18166d5f1: mov r8, r15
    r8 = v13444;

    // 0x18166d5fb: mov rcx, r8
    rcx = v13851;

    // 0x18166d602: mov r9, r8
    r9 = v13851;

    // 0x18166d628: mov rsi, rcx
    rsi = v13915;

    // 0x18166d635: mov r8, r15
    r8 = v13444;

    // 0x18166d63f: mov rcx, r8
    rcx = v13930;

    // 0x18166d646: mov r9, r8
    r9 = v13930;

    // 0x18166d668: mov rax, r9
    rax = v13990;

    // 0x18166d66b: sub rax, r10
    rax = t295;

    // 0x18166d66e: mov r12, r10
    r12 = v13797;

    // 0x18166d675: sub rax, r11
    rax = v14010;

    // 0x18166d682: mov r8, r15
    r8 = v13444;

    // 0x18166d68c: mov rcx, r8
    rcx = v14050;

    // 0x18166d693: mov rdi, r8
    rdi = v14050;

    // 0x18166d6a7: add r13, rax
    r13 = t296;

    // 0x18166d6bb: mov r8, r15
    r8 = v13444;

    // 0x18166d6c5: mov rcx, r8
    rcx = v14111;

    // 0x18166d6cc: mov rdx, r8
    rdx = v14111;

    // 0x18166d6f7: mov r8, r15
    r8 = v13444;

    // 0x18166d701: mov rcx, r8
    rcx = v14178;

    // 0x18166d708: mov r9, r8
    r9 = v14178;

    // 0x18166d72d: mov r9, qword ptr [rbp - 0x78]
    r9 = v12587;

    // 0x18166d73b: add r10, r12
    r10 = v14018;

    // 0x18166d748: sub rdi, r10
    rdi = t297;

    // 0x18166d767: mov r14, r15
    r14 = v13444;

    // 0x18166d771: mov rcx, r14
    rcx = v14306;

    // 0x18166d778: mov rsi, r14
    rsi = v14306;

    // 0x18166d7b1: mov rcx, qword ptr [rbp - 0x68]
    rcx = v13392;

    // 0x18166d7b5: sub rcx, r15
    rcx = t298;

    // 0x18166d7be: mov r9, qword ptr [rbp - 0x48]
    r9 = v13961;

    // 0x18166d7c2: or rbx, r9
    rbx = v14416;

    // 0x18166d7d0: imul rax, rcx
    rax = v14406;

    // 0x18166d7d4: add rax, r15
    rax = t299;

    // 0x18166d7e8: mov rcx, r15
    rcx = v14476;

    // 0x18166d7ef: mov r8, r15
    r8 = v14476;

    // 0x18166d803: mov rcx, r8
    rcx = v14516;

    // 0x18166d806: sub rcx, qword ptr [rbp - 0x50]
    rcx = t300;

    // 0x18166d80a: sub rcx, r11
    rcx = v14525;

    // 0x18166d80d: sub rcx, r13
    rcx = v14533;

    // 0x18166d810: sub rcx, rdi
    rcx = v14541;

    // 0x18166d81d: add rdx, rcx
    rdx = t301;

    // 0x18166d820: add r10, qword ptr [rbp - 0x40]
    r10 = t302;

    // 0x18166d824: add r10, rdi
    r10 = v14567;

    // 0x18166d835: add r10, rcx
    r10 = t303;

    // 0x18166d838: add r10, rdx
    r10 = v14589;

    // 0x18166d83f: mov r13, qword ptr [rbp - 0x30]
    r13 = v13302;

    // 0x18166d855: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12461;

    // 0x18166d883: mov rdx, r10
    rdx = v14653;

    // 0x18166d886: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v12754;

    // 0x18166d88d: xor rdx, rdi
    rdx = t304;

    // 0x18166d890: mov r11, qword ptr [rbp - 0x70]
    r11 = v13002;

    // 0x18166d894: sub r11, rdx
    r11 = t305;

    // 0x18166d897: imul rbx, r11
    rbx = v14693;

    // 0x18166d89b: xor rdi, rsi
    rdi = t306;

    // 0x18166d89e: sub rdi, rdx
    rdi = t307;

    // 0x18166d8a1: add rdx, rbx
    rdx = t308;

    // 0x18166d8a4: sub rdi, rbx
    rdi = t309;

    // 0x18166d8a7: sub r11, rbx
    r11 = t310;

    // 0x18166d8aa: mov rbx, qword ptr [rbp - 0x58]
    rbx = v14269;

    // 0x18166d8b2: add rdx, rdi
    rdx = v14720;

    // 0x18166d8b5: sub r11, rdi
    r11 = v14736;

    // 0x18166d8bc: add r11, rdx
    r11 = v14750;

    // 0x18166d8c6: mov r13, qword ptr [rbp - 0x80]
    r13 = v13418;

    // 0x18166d8ca: sub r10, r13
    r10 = v14653;

    // 0x18166d8cd: mov rcx, r9
    rcx = v14423;

    // 0x18166d8d0: mov rax, qword ptr [rbp - 0x60]
    rax = v13807;

    // 0x18166d8d4: or r9, rax
    r9 = v14801;

    // 0x18166d8db: mov r15, qword ptr [rbp - 0x20]
    r15 = v13231;

    // 0x18166d8df: or r15, qword ptr [rbp - 0x38]
    r15 = v13452;

    // 0x18166d8e7: sub rsi, r13
    rsi = v14672;

    // 0x18166d8ea: sub rsi, r9
    rsi = v14834;

    // 0x18166d8f1: mov rdi, rbx
    rdi = v14744;

    // 0x18166d913: add r10, r14
    r10 = v14870;

    // 0x18166d91a: sub r14, r10
    r14 = v14866;

    // 0x18166d927: add r11, r14
    r11 = v14892;

    // 0x18166d92e: sub r14, r11
    r14 = v14884;

    // 0x18166d93b: add rbx, r14
    rbx = v14914;

    // 0x18166d942: or rdi, rax
    rdi = v14801;

    // 0x18166d945: mov rax, qword ptr [rbp - 0x98]
    rax = v13405;

    // 0x18166d94c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v13431;

    // 0x18166d953: sub rax, rdx
    rax = v14935;

    // 0x18166d956: or rdi, r15
    rdi = v14816;

    // 0x18166d959: or rdi, r12
    rdi = v14381;

    // 0x18166d95c: or rdi, rcx
    rdi = v14799;

    // 0x18166d95f: mov r15, rcx
    r15 = v14799;

    // 0x18166d966: add rdi, rdx
    rdi = v14937;

    // 0x18166d969: mov rax, qword ptr [rbp - 0x30]
    rax = v13302;

    // 0x18166d974: add rsi, r9
    rsi = v14810;

    // 0x18166d977: add r13, rsi
    r13 = v14995;

    // 0x18166d981: add rsi, r13
    rsi = v15003;

    // 0x18166d98b: mov rsi, rax
    rsi = v14982;

    // 0x18166d99c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13366;

    // 0x18166d9a0: mov rdx, rcx
    rdx = v15053;

    // 0x18166d9bb: add rdi, rax
    rdi = v15046;

    // 0x18166d9dc: add rdx, rax
    rdx = v15107;

    // 0x18166d9f0: add rax, qword ptr [rbp - 0x88]
    rax = t311;

    // 0x18166d9fc: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v13379;

    // 0x18166da03: sub r8, rax
    r8 = v14516;

    // 0x18166da19: add rcx, rax
    rcx = v15180;

    // 0x18166da2d: add rax, rdx
    rax = v15198;

    // 0x18166da46: sub r14, rbx
    r14 = v14906;

    // 0x18166da53: add rcx, r14
    rcx = v15243;

    // 0x18166da61: add rax, rdi
    rax = v15152;

    // 0x18166da64: add rax, r10
    rax = v15265;

    // 0x18166da67: add rax, r11
    rax = v15273;

    // 0x18166da6a: add rax, rbx
    rax = v15281;

    // 0x18166da6d: add rax, rcx
    rax = v15289;

    // 0x18166da7d: add rcx, qword ptr [rbp - 0x18]
    rcx = t312;

    // 0x18166da81: mov r12, rsi
    r12 = v15042;

    // 0x18166da8b: pop rbp
    rbp = v11532;

    // 0x1803d4947: mov rsp, r12
    rsp = v15323;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9980;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10116;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14459;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14770;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14974;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11087;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11151;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11170;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11189;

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
    rax = v15023;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11282;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803d4957: ret
    rsp = 0x7fff001ff120;

    // 0x1803cb5c3: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xb5;
    *(uint64_t*)0x7fff001fee38 = 0x1803cb5c8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t313;
    *(uint8_t*)0x7fff001fee4e = t314;
    *(uint8_t*)0x7fff001fee4d = t315;
    *(uint8_t*)0x7fff001fee4c = t316;
    *(uint8_t*)0x7fff001fee4b = t317;
    *(uint8_t*)0x7fff001fee4a = t318;
    *(uint8_t*)0x7fff001fee49 = t319;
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
    *(uint8_t*)0x7fff001fee7f = t320;
    *(uint8_t*)0x7fff001fee7e = t321;
    *(uint8_t*)0x7fff001fee7d = t322;
    *(uint8_t*)0x7fff001fee7c = t323;
    *(uint8_t*)0x7fff001fee7b = t324;
    *(uint8_t*)0x7fff001fee7a = t325;
    *(uint8_t*)0x7fff001fee79 = t326;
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
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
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
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t334;
    *(uint8_t*)0x7fff001feebe = t335;
    *(uint8_t*)0x7fff001feebd = t336;
    *(uint8_t*)0x7fff001feebc = t337;
    *(uint8_t*)0x7fff001feebb = t338;
    *(uint8_t*)0x7fff001feeba = t339;
    *(uint8_t*)0x7fff001feeb9 = t340;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t341;
    *(uint8_t*)0x7fff001feec6 = t342;
    *(uint8_t*)0x7fff001feec5 = t343;
    *(uint8_t*)0x7fff001feec4 = t344;
    *(uint8_t*)0x7fff001feec3 = t345;
    *(uint8_t*)0x7fff001feec2 = t346;
    *(uint8_t*)0x7fff001feec1 = t347;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t348;
    *(uint8_t*)0x7fff001feee6 = t349;
    *(uint8_t*)0x7fff001feee5 = t350;
    *(uint8_t*)0x7fff001feee4 = t351;
    *(uint8_t*)0x7fff001feee3 = t352;
    *(uint8_t*)0x7fff001feee2 = t353;
    *(uint8_t*)0x7fff001feee1 = t354;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t355;
    *(uint8_t*)0x7fff001feefe = t356;
    *(uint8_t*)0x7fff001feefd = t357;
    *(uint8_t*)0x7fff001feefc = t358;
    *(uint8_t*)0x7fff001feefb = t359;
    *(uint8_t*)0x7fff001feefa = t360;
    *(uint8_t*)0x7fff001feef9 = t361;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t362;
    *(uint8_t*)0x7fff001fef0e = t363;
    *(uint8_t*)0x7fff001fef0d = t364;
    *(uint8_t*)0x7fff001fef0c = t365;
    *(uint8_t*)0x7fff001fef0b = t366;
    *(uint8_t*)0x7fff001fef0a = t367;
    *(uint8_t*)0x7fff001fef09 = t368;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t369;
    *(uint8_t*)0x7fff001fef36 = t370;
    *(uint8_t*)0x7fff001fef35 = t371;
    *(uint8_t*)0x7fff001fef34 = t372;
    *(uint8_t*)0x7fff001fef33 = t373;
    *(uint8_t*)0x7fff001fef32 = t374;
    *(uint8_t*)0x7fff001fef31 = t375;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t383;
    *(uint8_t*)0x7fff001fef7e = t384;
    *(uint8_t*)0x7fff001fef7d = t385;
    *(uint8_t*)0x7fff001fef7c = t386;
    *(uint8_t*)0x7fff001fef7b = t387;
    *(uint8_t*)0x7fff001fef7a = t388;
    *(uint8_t*)0x7fff001fef79 = t389;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t390;
    *(uint8_t*)0x7fff001fefbe = t391;
    *(uint8_t*)0x7fff001fefbd = t392;
    *(uint8_t*)0x7fff001fefbc = t393;
    *(uint8_t*)0x7fff001fefbb = t394;
    *(uint8_t*)0x7fff001fefba = t395;
    *(uint8_t*)0x7fff001fefb9 = t396;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803cb5d2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18109e41e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18109e42f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181149eac: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181149ebb: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x181149ec4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t397;
    *(uint8_t*)0x7fff001fedee = t398;
    *(uint8_t*)0x7fff001feded = t399;
    *(uint8_t*)0x7fff001fedec = t400;
    *(uint8_t*)0x7fff001fedeb = t401;
    *(uint8_t*)0x7fff001fedea = t402;
    *(uint8_t*)0x7fff001fede9 = t403;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x181149ecd: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x181149ed9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t404;
    *(uint8_t*)0x7fff001fede6 = t405;
    *(uint8_t*)0x7fff001fede5 = t406;
    *(uint8_t*)0x7fff001fede4 = t407;
    *(uint8_t*)0x7fff001fede3 = t408;
    *(uint8_t*)0x7fff001fede2 = t409;
    *(uint8_t*)0x7fff001fede1 = t410;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x181149f06: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xff745dad0b336084;

    // 0x181149f0f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2874;

    // 0x181149f1b: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2889;

    // 0x181149f1f: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x18114a032: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v3185;

    // 0x18114a046: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3205;

    // 0x18114a050: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t411;
    *(uint8_t*)0x7fff001fed96 = t412;
    *(uint8_t*)0x7fff001fed95 = t413;
    *(uint8_t*)0x7fff001fed94 = t414;
    *(uint8_t*)0x7fff001fed93 = t415;
    *(uint8_t*)0x7fff001fed92 = t416;
    *(uint8_t*)0x7fff001fed91 = t417;
    *(uint64_t*)0x7fff001fed90 = v3224;

    // 0x18114a098: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18114a0ac: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3330;

    // 0x18114a0c8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3380;

    // 0x18114a0d9: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x8e2438b9ac10fc50;

    // 0x18114a122: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v3465;

    // 0x18114a132: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3503;

    // 0x18114a146: cmp cl, r10b
    *(bytes<0>*)<sym> = 0xff;

    // 0x18114a14f: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x18114a1a4: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3674;

    // 0x18114a1ea: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3762;

    // 0x18114a2a0: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3416;

    // 0x18114a2b3: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4020;

    // 0x18114a2c0: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4037;

    // 0x18114a32c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x707d4386706a7445;

    // 0x18114a35d: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4227;

    // 0x18114a3ea: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4392;

    // 0x18114a40d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4435;

    // 0x18114a464: cmp r12, rax
    *(bytes<0>*)<sym> = t418;

    // 0x18114a478: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4550;

    // 0x18114a4cc: cmp r14, rax
    *(bytes<0>*)<sym> = 0xda51cc97e626c528;

    // 0x18114a591: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4884;

    // 0x18114a5dd: mov dword ptr [r11 + r10], ecx
    *(uint32_t*)0x7fff001ff0b4 = 0x1;

    // 0x18114a5f8: cmp r12, rcx
    *(bytes<0>*)<sym> = t419;

    // 0x18114a63b: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t420;
    *(uint8_t*)0x7fff001fedf6 = t421;
    *(uint8_t*)0x7fff001fedf5 = t422;
    *(uint8_t*)0x7fff001fedf4 = t423;
    *(uint8_t*)0x7fff001fedf3 = t424;
    *(uint8_t*)0x7fff001fedf2 = t425;
    *(uint8_t*)0x7fff001fedf1 = t426;
    *(uint64_t*)0x7fff001fedf0 = v5078;

    // 0x18114a6fc: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5020;

    // 0x18114a70f: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v5335;

    // 0x18114a777: cmp r13, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x18114a7d7: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5513;

    // 0x18114a7eb: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v5623;

    // 0x18114a83d: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5705;

    // 0x18114a858: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5761;

    // 0x18114a867: mov qword ptr [rcx], r15
    *(uint64_t*)0x7fff001fee40 = v5623;

    // 0x18114a86a: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t428;
    *(uint8_t*)0x7fff001feebe = t429;
    *(uint8_t*)0x7fff001feebd = t430;
    *(uint8_t*)0x7fff001feebc = t431;
    *(uint8_t*)0x7fff001feebb = t432;
    *(uint8_t*)0x7fff001feeba = t433;
    *(uint8_t*)0x7fff001feeb9 = t434;
    *(uint64_t*)0x7fff001feeb8 = v5783;

    // 0x18114a8c2: cmp dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18114a8cb: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18114a8fc: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18114a905: cmp dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18114a915: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18114a91f: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18114a9cb: mov qword ptr [r12 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v6292;

    // 0x18114aa6f: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6483;

    // 0x1816961cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t435;
    *(uint8_t*)0x7fff001fee36 = t436;
    *(uint8_t*)0x7fff001fee35 = t437;
    *(uint8_t*)0x7fff001fee34 = t438;
    *(uint8_t*)0x7fff001fee33 = t439;
    *(uint8_t*)0x7fff001fee32 = t440;
    *(uint8_t*)0x7fff001fee31 = t441;
    *(uint64_t*)0x7fff001fee30 = v6670;

    // 0x1816961e7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6699;

    // 0x181696297: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v6802;

    // 0x1816962c0: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v6858;

    // 0x181696313: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181696324: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7048;

    // 0x181696338: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x87e236c4cc0e0abc;

    // 0x181696341: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7087;

    // 0x181696351: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xe69d168ccf46ced4;

    // 0x181696357: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x181696367: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xe69d168ccf46ced3;

    // 0x181696371: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v7147;

    // 0x18169637f: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v6697;

    // 0x1816963a7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t442;
    *(uint8_t*)0x7fff001fecee = t443;
    *(uint8_t*)0x7fff001feced = t444;
    *(uint8_t*)0x7fff001fecec = t445;
    *(uint8_t*)0x7fff001feceb = t446;
    *(uint8_t*)0x7fff001fecea = t447;
    *(uint8_t*)0x7fff001fece9 = t448;
    *(uint64_t*)0x7fff001fece8 = v7222;

    // 0x1816963c4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xa1;
    *(uint8_t*)0x7fff001fecf6 = 0x41;
    *(uint8_t*)0x7fff001fecf5 = 0x4f;
    *(uint8_t*)0x7fff001fecf4 = 0x6a;
    *(uint8_t*)0x7fff001fecf3 = 0xed;
    *(uint8_t*)0x7fff001fecf2 = 0x37;
    *(uint8_t*)0x7fff001fecf1 = 0xcb;
    *(uint64_t*)0x7fff001fecf0 = v7247;

    // 0x1816963e0: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x76;
    *(uint8_t*)0x7fff001fece6 = 0xa7;
    *(uint8_t*)0x7fff001fece5 = 0xec;
    *(uint8_t*)0x7fff001fece4 = 0xce;
    *(uint8_t*)0x7fff001fece3 = 0xbf;
    *(uint8_t*)0x7fff001fece2 = 0x3c;
    *(uint8_t*)0x7fff001fece1 = 0x4a;
    *(uint64_t*)0x7fff001fece0 = v7276;

    // 0x1816963eb: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xef;
    *(uint8_t*)0x7fff001fed5e = 0xcb;
    *(uint8_t*)0x7fff001fed5d = 0xa1;
    *(uint8_t*)0x7fff001fed5c = 0x1d;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x4a;
    *(uint8_t*)0x7fff001fed59 = 0xd0;
    *(uint64_t*)0x7fff001fed58 = v7295;

    // 0x1816963f7: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t449;
    *(uint8_t*)0x7fff001fed86 = t450;
    *(uint8_t*)0x7fff001fed85 = t451;
    *(uint8_t*)0x7fff001fed84 = t452;
    *(uint8_t*)0x7fff001fed83 = t453;
    *(uint8_t*)0x7fff001fed82 = t454;
    *(uint8_t*)0x7fff001fed81 = t455;
    *(uint64_t*)0x7fff001fed80 = v7308;

    // 0x181696403: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t456;
    *(uint8_t*)0x7fff001fed7e = t457;
    *(uint8_t*)0x7fff001fed7d = t458;
    *(uint8_t*)0x7fff001fed7c = t459;
    *(uint8_t*)0x7fff001fed7b = t460;
    *(uint8_t*)0x7fff001fed7a = t461;
    *(uint8_t*)0x7fff001fed79 = t462;
    *(uint64_t*)0x7fff001fed78 = v7321;

    // 0x18169640f: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v7334;

    // 0x18169641b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t463;
    *(uint8_t*)0x7fff001fed56 = t464;
    *(uint8_t*)0x7fff001fed55 = t465;
    *(uint8_t*)0x7fff001fed54 = t466;
    *(uint8_t*)0x7fff001fed53 = t467;
    *(uint8_t*)0x7fff001fed52 = t468;
    *(uint8_t*)0x7fff001fed51 = t469;
    *(uint64_t*)0x7fff001fed50 = v7347;

    // 0x18169642a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t470;
    *(uint8_t*)0x7fff001fee26 = t471;
    *(uint8_t*)0x7fff001fee25 = t472;
    *(uint8_t*)0x7fff001fee24 = t473;
    *(uint8_t*)0x7fff001fee23 = t474;
    *(uint8_t*)0x7fff001fee22 = t475;
    *(uint8_t*)0x7fff001fee21 = t476;
    *(uint64_t*)0x7fff001fee20 = v7360;

    // 0x181696436: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t477;
    *(uint8_t*)0x7fff001fecfe = t478;
    *(uint8_t*)0x7fff001fecfd = t479;
    *(uint8_t*)0x7fff001fecfc = t480;
    *(uint8_t*)0x7fff001fecfb = t481;
    *(uint8_t*)0x7fff001fecfa = t482;
    *(uint8_t*)0x7fff001fecf9 = t483;
    *(uint64_t*)0x7fff001fecf8 = v7373;

    // 0x181696445: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t484;
    *(uint8_t*)0x7fff001fed36 = t485;
    *(uint8_t*)0x7fff001fed35 = t486;
    *(uint8_t*)0x7fff001fed34 = t487;
    *(uint8_t*)0x7fff001fed33 = t488;
    *(uint8_t*)0x7fff001fed32 = t489;
    *(uint8_t*)0x7fff001fed31 = t490;
    *(uint64_t*)0x7fff001fed30 = v7386;

    // 0x181696454: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t491;
    *(uint8_t*)0x7fff001fed06 = t492;
    *(uint8_t*)0x7fff001fed05 = t493;
    *(uint8_t*)0x7fff001fed04 = t494;
    *(uint8_t*)0x7fff001fed03 = t495;
    *(uint8_t*)0x7fff001fed02 = t496;
    *(uint8_t*)0x7fff001fed01 = t497;
    *(uint64_t*)0x7fff001fed00 = v7399;

    // 0x181696463: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t498;
    *(uint8_t*)0x7fff001fed4e = t499;
    *(uint8_t*)0x7fff001fed4d = t500;
    *(uint8_t*)0x7fff001fed4c = t501;
    *(uint8_t*)0x7fff001fed4b = t502;
    *(uint8_t*)0x7fff001fed4a = t503;
    *(uint8_t*)0x7fff001fed49 = t504;
    *(uint64_t*)0x7fff001fed48 = v7412;

    // 0x181696504: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x181696514: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7427;

    // 0x181696526: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v6300;

    // 0x181696553: mov dword ptr [rbp - 0x50], ebx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x181696560: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v7711;

    // 0x18169659f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x415ef1fbe1a22411;

    // 0x1816965a5: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7797;

    // 0x1816965b3: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v7812;

    // 0x1816965ec: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v7893;

    // 0x18169663f: mov qword ptr [rdx + r10], rdi
    *(uint64_t*)0x7fff001ff0e0 = v7956;

    // 0x1816966a5: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8068;

    // 0x1816966c9: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t505;
    *(uint8_t*)0x7fff001fed76 = t506;
    *(uint8_t*)0x7fff001fed75 = t507;
    *(uint8_t*)0x7fff001fed74 = t508;
    *(uint8_t*)0x7fff001fed73 = t509;
    *(uint8_t*)0x7fff001fed72 = t510;
    *(uint8_t*)0x7fff001fed71 = t511;
    *(uint64_t*)0x7fff001fed70 = v8093;

    // 0x181696717: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0xf1;
    *(uint8_t*)0x7fff001fed66 = 0x17;
    *(uint8_t*)0x7fff001fed65 = 0xbc;
    *(uint8_t*)0x7fff001fed64 = 0x2f;
    *(uint8_t*)0x7fff001fed63 = 0xd8;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7990;

    // 0x181696739: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v8210;

    // 0x181696745: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8227;

    // 0x181696769: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t512;
    *(uint8_t*)0x7fff001fed9e = t513;
    *(uint8_t*)0x7fff001fed9d = t514;
    *(uint8_t*)0x7fff001fed9c = t515;
    *(uint8_t*)0x7fff001fed9b = t516;
    *(uint8_t*)0x7fff001fed9a = t517;
    *(uint8_t*)0x7fff001fed99 = t518;
    *(uint64_t*)0x7fff001fed98 = v8254;

    // 0x181696858: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3;
    *(uint64_t*)0x7fff001fed18 = v8528;

    // 0x1816968a3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x73bcdce0bb1c31c4;

    // 0x181696910: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8753;

    // 0x18169691a: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v8773;

    // 0x181696940: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8818;

    // 0x181696973: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8883;

    // 0x1816969f2: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xeb;
    *(uint8_t*)0x7fff001fed25 = 0xfa;
    *(uint8_t*)0x7fff001fed24 = 0xdf;
    *(uint8_t*)0x7fff001fed23 = 0xbf;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0x57;
    *(uint64_t*)0x7fff001fed20 = v9030;

    // 0x181696a14: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v9089;

    // 0x181696a48: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v8683;

    // 0x181696a4f: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xb6;
    *(uint8_t*)0x7fff001fedce = 0x4c;
    *(uint8_t*)0x7fff001fedcd = 0x16;
    *(uint8_t*)0x7fff001fedcc = 0xeb;
    *(uint8_t*)0x7fff001fedcb = 0x1;
    *(uint8_t*)0x7fff001fedca = 0xc0;
    *(uint8_t*)0x7fff001fedc9 = 0x87;
    *(uint64_t*)0x7fff001fedc8 = v9176;

    // 0x181696a63: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xb1;
    *(uint8_t*)0x7fff001fede6 = 0x64;
    *(uint8_t*)0x7fff001fede5 = 0xcd;
    *(uint8_t*)0x7fff001fede4 = 0x89;
    *(uint8_t*)0x7fff001fede3 = 0xe4;
    *(uint8_t*)0x7fff001fede2 = 0x3f;
    *(uint8_t*)0x7fff001fede1 = 0x1c;
    *(uint64_t*)0x7fff001fede0 = v9197;

    // 0x181696aa4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9274;

    // 0x181696ada: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9356;

    // 0x181696bf5: cmp r12, rax
    *(bytes<0>*)<sym> = 0x670a6c3e69a8c8a5;

    // 0x181696c0a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9700;

    // 0x181696c44: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x67;
    *(uint8_t*)0x7fff001fedfe = 0x9c;
    *(uint8_t*)0x7fff001fedfd = 0x84;
    *(uint8_t*)0x7fff001fedfc = 0xad;
    *(uint8_t*)0x7fff001fedfb = 0x6e;
    *(uint8_t*)0x7fff001fedfa = 0x4;
    *(uint8_t*)0x7fff001fedf9 = 0x32;
    *(uint64_t*)0x7fff001fedf8 = v9773;

    // 0x181696c79: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xef;
    *(uint8_t*)0x7fff001feda6 = 0xcb;
    *(uint8_t*)0x7fff001feda5 = 0xa1;
    *(uint8_t*)0x7fff001feda4 = 0x1d;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x4a;
    *(uint8_t*)0x7fff001feda1 = 0xd0;
    *(uint64_t*)0x7fff001feda0 = v9849;

    // 0x181696c9a: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9755;

    // 0x181696ca8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x6c;
    *(uint8_t*)0x7fff001fee1e = 0xed;
    *(uint8_t*)0x7fff001fee1d = 0xd3;
    *(uint8_t*)0x7fff001fee1c = 0xa1;
    *(uint8_t*)0x7fff001fee1b = 0xa1;
    *(uint8_t*)0x7fff001fee1a = 0x91;
    *(uint8_t*)0x7fff001fee19 = 0xd8;
    *(uint64_t*)0x7fff001fee18 = v9925;

    // 0x181696cc1: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9958;

    // 0x181696ccf: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = 0x6c;
    *(uint8_t*)0x7fff001fee46 = 0xed;
    *(uint8_t*)0x7fff001fee45 = 0xd3;
    *(uint8_t*)0x7fff001fee44 = 0xa1;
    *(uint8_t*)0x7fff001fee43 = 0xa1;
    *(uint8_t*)0x7fff001fee42 = 0x91;
    *(uint8_t*)0x7fff001fee41 = 0xd8;
    *(uint64_t*)0x7fff001fee40 = v9933;

    // 0x181696cd2: mov qword ptr [rdi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t519;
    *(uint8_t*)0x7fff001fee4e = t520;
    *(uint8_t*)0x7fff001fee4d = t521;
    *(uint8_t*)0x7fff001fee4c = t522;
    *(uint8_t*)0x7fff001fee4b = t523;
    *(uint8_t*)0x7fff001fee4a = t524;
    *(uint8_t*)0x7fff001fee49 = t525;
    *(uint64_t*)0x7fff001fee48 = v9980;

    // 0x181696d02: cmp qword ptr [rbp - 0x110], 0
    *(bytes<0>*)<sym> = v9030;

    // 0x181696d38: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10094;

    // 0x181696d46: mov qword ptr [rdi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t526;
    *(uint8_t*)0x7fff001fee7e = t527;
    *(uint8_t*)0x7fff001fee7d = t528;
    *(uint8_t*)0x7fff001fee7c = t529;
    *(uint8_t*)0x7fff001fee7b = t530;
    *(uint8_t*)0x7fff001fee7a = t531;
    *(uint8_t*)0x7fff001fee79 = t532;
    *(uint64_t*)0x7fff001fee78 = v10116;

    // 0x181696d74: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t533;
    *(uint8_t*)0x7fff001fed7e = t534;
    *(uint8_t*)0x7fff001fed7d = t535;
    *(uint8_t*)0x7fff001fed7c = t536;
    *(uint8_t*)0x7fff001fed7b = t537;
    *(uint8_t*)0x7fff001fed7a = t538;
    *(uint8_t*)0x7fff001fed79 = t539;
    *(uint64_t*)0x7fff001fed78 = v10159;

    // 0x181696d8f: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t540;
    *(uint8_t*)0x7fff001fed56 = t541;
    *(uint8_t*)0x7fff001fed55 = t542;
    *(uint8_t*)0x7fff001fed54 = t543;
    *(uint8_t*)0x7fff001fed53 = t544;
    *(uint8_t*)0x7fff001fed52 = t545;
    *(uint8_t*)0x7fff001fed51 = t546;
    *(uint64_t*)0x7fff001fed50 = v10180;

    // 0x181696dc4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t547;
    *(uint8_t*)0x7fff001fed86 = t548;
    *(uint8_t*)0x7fff001fed85 = t549;
    *(uint8_t*)0x7fff001fed84 = t550;
    *(uint8_t*)0x7fff001fed83 = t551;
    *(uint8_t*)0x7fff001fed82 = t552;
    *(uint8_t*)0x7fff001fed81 = t553;
    *(uint64_t*)0x7fff001fed80 = v10239;

    // 0x181696df4: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t554;
    *(uint8_t*)0x7fff001fed8e = t555;
    *(uint8_t*)0x7fff001fed8d = t556;
    *(uint8_t*)0x7fff001fed8c = t557;
    *(uint8_t*)0x7fff001fed8b = t558;
    *(uint8_t*)0x7fff001fed8a = t559;
    *(uint8_t*)0x7fff001fed89 = t560;
    *(uint64_t*)0x7fff001fed88 = v10280;

    // 0x181696e10: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t561;
    *(uint8_t*)0x7fff001fed96 = t562;
    *(uint8_t*)0x7fff001fed95 = t563;
    *(uint8_t*)0x7fff001fed94 = t564;
    *(uint8_t*)0x7fff001fed93 = t565;
    *(uint8_t*)0x7fff001fed92 = t566;
    *(uint8_t*)0x7fff001fed91 = t567;
    *(uint64_t*)0x7fff001fed90 = v10308;

    // 0x181696e22: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t568;
    *(uint8_t*)0x7fff001fee26 = t569;
    *(uint8_t*)0x7fff001fee25 = t570;
    *(uint8_t*)0x7fff001fee24 = t571;
    *(uint8_t*)0x7fff001fee23 = t572;
    *(uint8_t*)0x7fff001fee22 = t573;
    *(uint8_t*)0x7fff001fee21 = t574;
    *(uint64_t*)0x7fff001fee20 = v10327;

    // 0x181696e6d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x40;
    *(uint8_t*)0x7fff001fedf6 = 0x5a;
    *(uint8_t*)0x7fff001fedf5 = 0x4b;
    *(uint8_t*)0x7fff001fedf4 = 0x2f;
    *(uint8_t*)0x7fff001fedf3 = 0x24;
    *(uint8_t*)0x7fff001fedf2 = 0x9a;
    *(uint8_t*)0x7fff001fedf1 = 0x34;
    *(uint64_t*)0x7fff001fedf0 = v10389;

    // 0x181696e89: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10436;

    // 0x181696ebf: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t575;
    *(uint8_t*)0x7fff001fedae = t576;
    *(uint8_t*)0x7fff001fedad = t577;
    *(uint8_t*)0x7fff001fedac = t578;
    *(uint8_t*)0x7fff001fedab = t579;
    *(uint8_t*)0x7fff001fedaa = t580;
    *(uint8_t*)0x7fff001feda9 = t581;
    *(uint64_t*)0x7fff001feda8 = v10510;

    // 0x181696edb: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t582;
    *(uint8_t*)0x7fff001fee0e = t583;
    *(uint8_t*)0x7fff001fee0d = t584;
    *(uint8_t*)0x7fff001fee0c = t585;
    *(uint8_t*)0x7fff001fee0b = t586;
    *(uint8_t*)0x7fff001fee0a = t587;
    *(uint8_t*)0x7fff001fee09 = t588;
    *(uint64_t*)0x7fff001fee08 = v10531;

    // 0x181696f31: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10620;

    // 0x181696f53: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10679;

    // 0x181696f74: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v10722;

    // 0x181696fa6: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x4e;
    *(uint8_t*)0x7fff001fedb6 = 0x9b;
    *(uint8_t*)0x7fff001fedb5 = 0x32;
    *(uint8_t*)0x7fff001fedb4 = 0x76;
    *(uint8_t*)0x7fff001fedb3 = 0x1b;
    *(uint8_t*)0x7fff001fedb2 = 0xc7;
    *(uint8_t*)0x7fff001fedb1 = 0x50;
    *(uint64_t*)0x7fff001fedb0 = v10757;

    // 0x181696fae: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10772;

    // 0x181696fc6: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10805;

    // 0x181697023: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t589;
    *(uint8_t*)0x7fff001fee0e = t590;
    *(uint8_t*)0x7fff001fee0d = t591;
    *(uint8_t*)0x7fff001fee0c = t592;
    *(uint8_t*)0x7fff001fee0b = t593;
    *(uint8_t*)0x7fff001fee0a = t594;
    *(uint8_t*)0x7fff001fee09 = t595;
    *(uint64_t*)0x7fff001fee08 = v10902;

    // 0x18169702f: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x16;
    *(uint8_t*)0x7fff001fee2e = 0x28;
    *(uint8_t*)0x7fff001fee2d = 0x3b;
    *(uint8_t*)0x7fff001fee2c = 0xe9;
    *(uint8_t*)0x7fff001fee2b = 0x9c;
    *(uint8_t*)0x7fff001fee2a = 0x3e;
    *(uint8_t*)0x7fff001fee29 = 0x5b;
    *(uint64_t*)0x7fff001fee28 = v10919;

    // 0x181697037: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xa6;
    *(uint8_t*)0x7fff001fee26 = 0x41;
    *(uint8_t*)0x7fff001fee25 = 0x98;
    *(uint8_t*)0x7fff001fee24 = 0x66;
    *(uint8_t*)0x7fff001fee23 = 0x9a;
    *(uint8_t*)0x7fff001fee22 = 0x5f;
    *(uint8_t*)0x7fff001fee21 = 0x81;
    *(uint64_t*)0x7fff001fee20 = v10934;

    // 0x181697071: mov qword ptr [rsi + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t596;
    *(uint8_t*)0x7fff001feebe = t597;
    *(uint8_t*)0x7fff001feebd = t598;
    *(uint8_t*)0x7fff001feebc = t599;
    *(uint8_t*)0x7fff001feebb = t600;
    *(uint8_t*)0x7fff001feeba = t601;
    *(uint8_t*)0x7fff001feeb9 = t602;
    *(uint64_t*)0x7fff001feeb8 = v11000;

    // 0x181697094: mov qword ptr [rsi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t603;
    *(uint8_t*)0x7fff001feec6 = t604;
    *(uint8_t*)0x7fff001feec5 = t605;
    *(uint8_t*)0x7fff001feec4 = t606;
    *(uint8_t*)0x7fff001feec3 = t607;
    *(uint8_t*)0x7fff001feec2 = t608;
    *(uint8_t*)0x7fff001feec1 = t609;
    *(uint64_t*)0x7fff001feec0 = v11031;

    // 0x1816970b3: mov qword ptr [rsi + 0x88], rax
    *(uint64_t*)0x7fff001feec8 = v11058;

    // 0x1816970cb: mov qword ptr [rsi + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t610;
    *(uint8_t*)0x7fff001feefe = t611;
    *(uint8_t*)0x7fff001feefd = t612;
    *(uint8_t*)0x7fff001feefc = t613;
    *(uint8_t*)0x7fff001feefb = t614;
    *(uint8_t*)0x7fff001feefa = t615;
    *(uint8_t*)0x7fff001feef9 = t616;
    *(uint64_t*)0x7fff001feef8 = v11087;

    // 0x181697111: mov qword ptr [rsi + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t617;
    *(uint8_t*)0x7fff001fef0e = t618;
    *(uint8_t*)0x7fff001fef0d = t619;
    *(uint8_t*)0x7fff001fef0c = t620;
    *(uint8_t*)0x7fff001fef0b = t621;
    *(uint8_t*)0x7fff001fef0a = t622;
    *(uint8_t*)0x7fff001fef09 = t623;
    *(uint64_t*)0x7fff001fef08 = v11151;

    // 0x18169711f: mov qword ptr [rsi + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t624;
    *(uint8_t*)0x7fff001fef36 = t625;
    *(uint8_t*)0x7fff001fef35 = t626;
    *(uint8_t*)0x7fff001fef34 = t627;
    *(uint8_t*)0x7fff001fef33 = t628;
    *(uint8_t*)0x7fff001fef32 = t629;
    *(uint8_t*)0x7fff001fef31 = t630;
    *(uint64_t*)0x7fff001fef30 = v11170;

    // 0x181697129: mov qword ptr [rsi + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t631;
    *(uint8_t*)0x7fff001fef66 = t632;
    *(uint8_t*)0x7fff001fef65 = t633;
    *(uint8_t*)0x7fff001fef64 = t634;
    *(uint8_t*)0x7fff001fef63 = t635;
    *(uint8_t*)0x7fff001fef62 = t636;
    *(uint8_t*)0x7fff001fef61 = t637;
    *(uint64_t*)0x7fff001fef60 = v11189;

    // 0x181697151: mov qword ptr [rsi + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v11238;

    // 0x18169717e: mov qword ptr [rsi + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t638;
    *(uint8_t*)0x7fff001fefbe = t639;
    *(uint8_t*)0x7fff001fefbd = t640;
    *(uint8_t*)0x7fff001fefbc = t641;
    *(uint8_t*)0x7fff001fefbb = t642;
    *(uint8_t*)0x7fff001fefba = t643;
    *(uint8_t*)0x7fff001fefb9 = t644;
    *(uint64_t*)0x7fff001fefb8 = v11282;

    // 0x18169719a: mov qword ptr [rsi + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v11307;

    // 0x1816971c4: mov qword ptr [rsi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11360;

    // 0x1816971e5: mov qword ptr [rsi + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11390;

    // 0x181697220: mov qword ptr [rsi + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v11445;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v11536;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t645;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0d7 = v11291;
    *(uint8_t*)0x7fff001ff0d6 = v11292;
    *(uint8_t*)0x7fff001ff0d5 = v11293;
    *(uint8_t*)0x7fff001ff0d4 = v11294;
    *(uint8_t*)0x7fff001ff0d3 = v11295;
    *(uint8_t*)0x7fff001ff0d2 = v11296;
    *(uint8_t*)0x7fff001ff0d1 = v11297;
    *(uint8_t*)0x7fff001ff0d0 = v11298;
    *(uint8_t*)0x7fff001ff0cf = v11247;
    *(uint8_t*)0x7fff001ff0ce = v11248;
    *(uint8_t*)0x7fff001ff0cd = v11249;
    *(uint8_t*)0x7fff001ff0cc = v11250;
    *(uint8_t*)0x7fff001ff0cb = v11251;
    *(uint8_t*)0x7fff001ff0ca = v11252;
    *(uint8_t*)0x7fff001ff0c9 = v11253;
    *(uint128_t*)0x7fff001ff0c8 = v11622;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t646;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v2554;
    *(uint8_t*)0x7fff001ff096 = v2555;
    *(uint8_t*)0x7fff001ff095 = v2556;
    *(uint8_t*)0x7fff001ff094 = v2557;
    *(uint8_t*)0x7fff001ff093 = v2558;
    *(uint8_t*)0x7fff001ff092 = v2559;
    *(uint8_t*)0x7fff001ff091 = v2560;
    *(uint8_t*)0x7fff001ff090 = v2561;
    *(uint8_t*)0x7fff001ff08f = v2535;
    *(uint8_t*)0x7fff001ff08e = v2536;
    *(uint8_t*)0x7fff001ff08d = v2537;
    *(uint8_t*)0x7fff001ff08c = v2538;
    *(uint8_t*)0x7fff001ff08b = v2539;
    *(uint8_t*)0x7fff001ff08a = v2540;
    *(uint8_t*)0x7fff001ff089 = v2541;
    *(uint128_t*)0x7fff001ff088 = v11743;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t647;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v2543;
    *(uint8_t*)0x7fff001ff086 = v2544;
    *(uint8_t*)0x7fff001ff085 = v2545;
    *(uint8_t*)0x7fff001ff084 = v2546;
    *(uint8_t*)0x7fff001ff083 = v2547;
    *(uint8_t*)0x7fff001ff082 = v2548;
    *(uint8_t*)0x7fff001ff081 = v2549;
    *(uint8_t*)0x7fff001ff080 = v2550;
    *(uint8_t*)0x7fff001ff07f = v11198;
    *(uint8_t*)0x7fff001ff07e = v11199;
    *(uint8_t*)0x7fff001ff07d = v11200;
    *(uint8_t*)0x7fff001ff07c = v11201;
    *(uint8_t*)0x7fff001ff07b = v11202;
    *(uint8_t*)0x7fff001ff07a = v11203;
    *(uint8_t*)0x7fff001ff079 = v11204;
    *(uint128_t*)0x7fff001ff078 = v11774;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t648;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v2475;
    *(uint8_t*)0x7fff001ff056 = v2476;
    *(uint8_t*)0x7fff001ff055 = v2477;
    *(uint8_t*)0x7fff001ff054 = v2478;
    *(uint8_t*)0x7fff001ff053 = v2479;
    *(uint8_t*)0x7fff001ff052 = v2480;
    *(uint8_t*)0x7fff001ff051 = v2481;
    *(uint8_t*)0x7fff001ff050 = v2482;
    *(uint8_t*)0x7fff001ff04f = v11179;
    *(uint8_t*)0x7fff001ff04e = v11180;
    *(uint8_t*)0x7fff001ff04d = v11181;
    *(uint8_t*)0x7fff001ff04c = v11182;
    *(uint8_t*)0x7fff001ff04b = v11183;
    *(uint8_t*)0x7fff001ff04a = v11184;
    *(uint8_t*)0x7fff001ff049 = v11185;
    *(uint128_t*)0x7fff001ff048 = v11865;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t649;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v11160;
    *(uint8_t*)0x7fff001ff026 = v11161;
    *(uint8_t*)0x7fff001ff025 = v11162;
    *(uint8_t*)0x7fff001ff024 = v11163;
    *(uint8_t*)0x7fff001ff023 = v11164;
    *(uint8_t*)0x7fff001ff022 = v11165;
    *(uint8_t*)0x7fff001ff021 = v11166;
    *(uint8_t*)0x7fff001ff020 = v11167;
    *(uint8_t*)0x7fff001ff01f = v2401;
    *(uint8_t*)0x7fff001ff01e = v2402;
    *(uint8_t*)0x7fff001ff01d = v2403;
    *(uint8_t*)0x7fff001ff01c = v2404;
    *(uint8_t*)0x7fff001ff01b = v2405;
    *(uint8_t*)0x7fff001ff01a = v2406;
    *(uint8_t*)0x7fff001ff019 = v2407;
    *(uint128_t*)0x7fff001ff018 = v11956;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t650;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v11096;
    *(uint8_t*)0x7fff001ff016 = v11097;
    *(uint8_t*)0x7fff001ff015 = v11098;
    *(uint8_t*)0x7fff001ff014 = v11099;
    *(uint8_t*)0x7fff001ff013 = v11100;
    *(uint8_t*)0x7fff001ff012 = v11101;
    *(uint8_t*)0x7fff001ff011 = v11102;
    *(uint8_t*)0x7fff001ff010 = v11103;
    *(uint8_t*)0x7fff001ff00f = v2357;
    *(uint8_t*)0x7fff001ff00e = v2358;
    *(uint8_t*)0x7fff001ff00d = v2359;
    *(uint8_t*)0x7fff001ff00c = v2360;
    *(uint8_t*)0x7fff001ff00b = v2361;
    *(uint8_t*)0x7fff001ff00a = v2362;
    *(uint8_t*)0x7fff001ff009 = v2363;
    *(uint128_t*)0x7fff001ff008 = v11987;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t651;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2365;
    *(uint8_t*)0x7fff001ff006 = v2366;
    *(uint8_t*)0x7fff001ff005 = v2367;
    *(uint8_t*)0x7fff001ff004 = v2368;
    *(uint8_t*)0x7fff001ff003 = v2369;
    *(uint8_t*)0x7fff001ff002 = v2370;
    *(uint8_t*)0x7fff001ff001 = v2371;
    *(uint8_t*)0x7fff001ff000 = v2372;
    *(uint8_t*)0x7fff001fefff = v2346;
    *(uint8_t*)0x7fff001feffe = v2347;
    *(uint8_t*)0x7fff001feffd = v2348;
    *(uint8_t*)0x7fff001feffc = v2349;
    *(uint8_t*)0x7fff001feffb = v2350;
    *(uint8_t*)0x7fff001feffa = v2351;
    *(uint8_t*)0x7fff001feff9 = v2352;
    *(uint128_t*)0x7fff001feff8 = v12018;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t652;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v11067;
    *(uint8_t*)0x7fff001fefe6 = v11068;
    *(uint8_t*)0x7fff001fefe5 = v11069;
    *(uint8_t*)0x7fff001fefe4 = v11070;
    *(uint8_t*)0x7fff001fefe3 = v11071;
    *(uint8_t*)0x7fff001fefe2 = v11072;
    *(uint8_t*)0x7fff001fefe1 = v11073;
    *(uint8_t*)0x7fff001fefdf = v11040;
    *(uint8_t*)0x7fff001fefde = v11041;
    *(uint8_t*)0x7fff001fefdd = v11042;
    *(uint8_t*)0x7fff001fefdc = v11043;
    *(uint8_t*)0x7fff001fefdb = v11044;
    *(uint8_t*)0x7fff001fefda = v11045;
    *(uint8_t*)0x7fff001fefd9 = v11046;
    *(uint128_t*)0x7fff001fefd8 = v12079;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t653;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v11011;
    *(uint8_t*)0x7fff001fefd6 = v11012;
    *(uint8_t*)0x7fff001fefd5 = v11013;
    *(uint8_t*)0x7fff001fefd4 = v11014;
    *(uint8_t*)0x7fff001fefd3 = v11015;
    *(uint8_t*)0x7fff001fefd2 = v11016;
    *(uint8_t*)0x7fff001fefd1 = v11017;
    *(uint8_t*)0x7fff001fefcf = v2275;
    *(uint8_t*)0x7fff001fefce = v2276;
    *(uint8_t*)0x7fff001fefcd = v2277;
    *(uint8_t*)0x7fff001fefcc = v2278;
    *(uint8_t*)0x7fff001fefcb = v2279;
    *(uint8_t*)0x7fff001fefca = v2280;
    *(uint8_t*)0x7fff001fefc9 = v2281;
    *(uint128_t*)0x7fff001fefc8 = v12110;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x7f;
    *(uint8_t*)0x7fff001fefaa = 0xff;
    *(uint8_t*)0x7fff001fefa9 = 0xb6;
    *(uint128_t*)0x7fff001fefa8 = 0x17fffb669;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t654;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v10125;
    *(uint8_t*)0x7fff001fef96 = v10126;
    *(uint8_t*)0x7fff001fef95 = v10127;
    *(uint8_t*)0x7fff001fef94 = v10128;
    *(uint8_t*)0x7fff001fef93 = v10129;
    *(uint8_t*)0x7fff001fef92 = v10130;
    *(uint8_t*)0x7fff001fef91 = v10131;
    *(uint8_t*)0x7fff001fef8f = v2146;
    *(uint8_t*)0x7fff001fef8e = v2147;
    *(uint8_t*)0x7fff001fef8d = v2148;
    *(uint8_t*)0x7fff001fef8c = v2149;
    *(uint8_t*)0x7fff001fef8b = v2150;
    *(uint8_t*)0x7fff001fef8a = v2151;
    *(uint8_t*)0x7fff001fef89 = v2152;
    *(uint128_t*)0x7fff001fef88 = v12231;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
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
    *(uint128_t*)0x7fff001fef68 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t655;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v10002;
    *(uint8_t*)0x7fff001fef66 = v10003;
    *(uint8_t*)0x7fff001fef65 = v10004;
    *(uint8_t*)0x7fff001fef64 = v10005;
    *(uint8_t*)0x7fff001fef63 = v10006;
    *(uint8_t*)0x7fff001fef62 = v10007;
    *(uint8_t*)0x7fff001fef61 = v10008;
    *(uint8_t*)0x7fff001fef5f = v9991;
    *(uint8_t*)0x7fff001fef5e = v9992;
    *(uint8_t*)0x7fff001fef5d = v9993;
    *(uint8_t*)0x7fff001fef5c = v9994;
    *(uint8_t*)0x7fff001fef5b = v9995;
    *(uint8_t*)0x7fff001fef5a = v9996;
    *(uint8_t*)0x7fff001fef59 = v9997;
    *(uint128_t*)0x7fff001fef58 = v12322;

    // 0x180dec272: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef58 = v12377;

    // 0x180dec283: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff0f8 = v12398;

    // 0x18166d12c: push rbp
    *(uint8_t*)0x7fff001fef47 = t656;
    *(uint8_t*)0x7fff001fef46 = t657;
    *(uint8_t*)0x7fff001fef45 = t658;
    *(uint8_t*)0x7fff001fef44 = t659;
    *(uint8_t*)0x7fff001fef43 = t660;
    *(uint8_t*)0x7fff001fef42 = t661;
    *(uint8_t*)0x7fff001fef41 = t662;
    *(uint64_t*)0x7fff001fef40 = v11532;

    // 0x18166d151: cmp r14, rax
    *(bytes<0>*)<sym> = 0x86f46e794df3f5b3;

    // 0x18166d164: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x86f46e794df3f5b4;

    // 0x18166d16a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fef30 = v12494;

    // 0x18166d1a6: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x4004c1e514513835;

    // 0x18166d1a9: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fef3f = 0x1;

    // 0x18166d1ba: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x4004c1e514513836;

    // 0x18166d1c4: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v12587;

    // 0x18166d2a7: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001feea7 = t663;
    *(uint8_t*)0x7fff001feea6 = t664;
    *(uint8_t*)0x7fff001feea5 = t665;
    *(uint8_t*)0x7fff001feea4 = t666;
    *(uint8_t*)0x7fff001feea3 = t667;
    *(uint8_t*)0x7fff001feea2 = t668;
    *(uint8_t*)0x7fff001feea1 = t669;
    *(uint64_t*)0x7fff001feea0 = v12754;

    // 0x18166d324: cmp r11, rcx
    *(bytes<0>*)<sym> = t670;

    // 0x18166d333: and edi, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x18166d345: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfdc33a5c53f1d9d8;

    // 0x18166d3f9: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fef20 = v13231;

    // 0x18166d422: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001feed7 = t672;
    *(uint8_t*)0x7fff001feed6 = t673;
    *(uint8_t*)0x7fff001feed5 = t674;
    *(uint8_t*)0x7fff001feed4 = t675;
    *(uint8_t*)0x7fff001feed3 = t676;
    *(uint8_t*)0x7fff001feed2 = t677;
    *(uint8_t*)0x7fff001feed1 = t678;
    *(uint64_t*)0x7fff001feed0 = v13002;

    // 0x18166d458: cmp r12, rcx
    *(bytes<0>*)<sym> = t679;

    // 0x18166d45b: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x7f;
    *(uint8_t*)0x7fff001fef14 = 0xff;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x1f;
    *(uint8_t*)0x7fff001fef11 = 0xef;
    *(uint64_t*)0x7fff001fef10 = v13302;

    // 0x18166d463: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fef07 = 0x2a;
    *(uint8_t*)0x7fff001fef06 = 0x58;
    *(uint8_t*)0x7fff001fef05 = 0xb2;
    *(uint8_t*)0x7fff001fef04 = 0x19;
    *(uint8_t*)0x7fff001fef03 = 0x77;
    *(uint8_t*)0x7fff001fef02 = 0x5b;
    *(uint8_t*)0x7fff001fef01 = 0x82;
    *(uint64_t*)0x7fff001fef00 = v13366;

    // 0x18166d46b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x7f;
    *(uint8_t*)0x7fff001fee9a = 0xff;
    *(uint8_t*)0x7fff001fee99 = 0xb6;
    *(uint64_t*)0x7fff001fee98 = v13379;

    // 0x18166d476: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001feedf = t680;
    *(uint8_t*)0x7fff001feede = t681;
    *(uint8_t*)0x7fff001feedd = t682;
    *(uint8_t*)0x7fff001feedc = t683;
    *(uint8_t*)0x7fff001feedb = t684;
    *(uint8_t*)0x7fff001feeda = t685;
    *(uint8_t*)0x7fff001feed9 = t686;
    *(uint64_t*)0x7fff001feed8 = v13392;

    // 0x18166d481: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001feeaf = t687;
    *(uint8_t*)0x7fff001feeae = t688;
    *(uint8_t*)0x7fff001feead = t689;
    *(uint8_t*)0x7fff001feeac = t690;
    *(uint8_t*)0x7fff001feeab = t691;
    *(uint8_t*)0x7fff001feeaa = t692;
    *(uint8_t*)0x7fff001feea9 = t693;
    *(uint64_t*)0x7fff001feea8 = v13405;

    // 0x18166d48f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v13418;

    // 0x18166d49a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v13431;

    // 0x18166d4b5: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v13452;

    // 0x18166d4e5: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001feebf = t694;
    *(uint8_t*)0x7fff001feebe = t695;
    *(uint8_t*)0x7fff001feebd = t696;
    *(uint8_t*)0x7fff001feebc = t697;
    *(uint8_t*)0x7fff001feebb = t698;
    *(uint8_t*)0x7fff001feeba = t699;
    *(uint8_t*)0x7fff001feeb9 = t700;
    *(uint64_t*)0x7fff001feeb8 = v13521;

    // 0x18166d5b6: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fef1f = 0xc;
    *(uint8_t*)0x7fff001fef1e = 0xa5;
    *(uint8_t*)0x7fff001fef1d = 0xdf;
    *(uint8_t*)0x7fff001fef1c = 0x60;
    *(uint8_t*)0x7fff001fef1b = 0xc1;
    *(uint8_t*)0x7fff001fef1a = 0x31;
    *(uint8_t*)0x7fff001fef19 = 0xd7;
    *(uint64_t*)0x7fff001fef18 = v12461;

    // 0x18166d5d5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v13807;

    // 0x18166d622: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3a2abcfd302f08df;

    // 0x18166d656: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v13961;

    // 0x18166d664: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fef37 = 0x38;
    *(uint8_t*)0x7fff001fef36 = 0x5c;
    *(uint8_t*)0x7fff001fef35 = 0x41;
    *(uint8_t*)0x7fff001fef34 = 0x27;
    *(uint8_t*)0x7fff001fef33 = 0xa0;
    *(uint8_t*)0x7fff001fef32 = 0xca;
    *(uint8_t*)0x7fff001fef31 = 0x82;
    *(uint64_t*)0x7fff001fef30 = v13990;

    // 0x18166d671: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001feef7 = t701;
    *(uint8_t*)0x7fff001feef6 = t702;
    *(uint8_t*)0x7fff001feef5 = t703;
    *(uint8_t*)0x7fff001feef4 = t704;
    *(uint8_t*)0x7fff001feef3 = t705;
    *(uint8_t*)0x7fff001feef2 = t706;
    *(uint8_t*)0x7fff001feef1 = t707;
    *(uint64_t*)0x7fff001feef0 = v13797;

    // 0x18166d74f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v14269;

    // 0x18166d79c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x392a38bd28426f32;

    // 0x18166d83b: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fef2f = t708;
    *(uint8_t*)0x7fff001fef2e = t709;
    *(uint8_t*)0x7fff001fef2d = t710;
    *(uint8_t*)0x7fff001fef2c = t711;
    *(uint8_t*)0x7fff001fef2b = t712;
    *(uint8_t*)0x7fff001fef2a = t713;
    *(uint8_t*)0x7fff001fef29 = t714;
    *(uint64_t*)0x7fff001fef28 = v14597;

    // 0x18166d843: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fef5f = t708;
    *(uint8_t*)0x7fff001fef5e = t709;
    *(uint8_t*)0x7fff001fef5d = t710;
    *(uint8_t*)0x7fff001fef5c = t711;
    *(uint8_t*)0x7fff001fef5b = t712;
    *(uint8_t*)0x7fff001fef5a = t713;
    *(uint8_t*)0x7fff001fef59 = t714;
    *(uint64_t*)0x7fff001fef58 = v14597;

    // 0x18166d847: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001fefd7 = t715;
    *(uint8_t*)0x7fff001fefd6 = t716;
    *(uint8_t*)0x7fff001fefd5 = t717;
    *(uint8_t*)0x7fff001fefd4 = t718;
    *(uint8_t*)0x7fff001fefd3 = t719;
    *(uint8_t*)0x7fff001fefd2 = t720;
    *(uint8_t*)0x7fff001fefd1 = t721;
    *(uint64_t*)0x7fff001fefd0 = v14459;

    // 0x18166d8bf: mov qword ptr [r13 + 0x80], r11
    *(uint8_t*)0x7fff001fefdf = t722;
    *(uint8_t*)0x7fff001fefde = t723;
    *(uint8_t*)0x7fff001fefdd = t724;
    *(uint8_t*)0x7fff001fefdc = t725;
    *(uint8_t*)0x7fff001fefdb = t726;
    *(uint8_t*)0x7fff001fefda = t727;
    *(uint8_t*)0x7fff001fefd9 = t728;
    *(uint64_t*)0x7fff001fefd8 = v14770;

    // 0x18166d8e3: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v14816;

    // 0x18166d96d: mov qword ptr [rax + 0xa0], rdi
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = v14974;

    // 0x18166d984: mov qword ptr [rax + 0x170], rsi
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v15023;

    // 0x18166d9df: mov qword ptr [rsi + 0x198], rdx
    *(uint8_t*)0x7fff001ff0f7 = 0x7b;
    *(uint8_t*)0x7fff001ff0f6 = 0xcf;
    *(uint8_t*)0x7fff001ff0f5 = 0x1d;
    *(uint8_t*)0x7fff001ff0f4 = 0x4c;
    *(uint8_t*)0x7fff001ff0f3 = 0xc9;
    *(uint8_t*)0x7fff001ff0f2 = 0xf7;
    *(uint8_t*)0x7fff001ff0f1 = 0x1f;
    *(uint64_t*)0x7fff001ff0f0 = v15119;

    // 0x18166da30: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x1;
    *(uint8_t*)0x7fff001ff0fb = 0x80;
    *(uint8_t*)0x7fff001ff0fa = 0x40;
    *(uint8_t*)0x7fff001ff0f9 = 0xba;
    *(uint64_t*)0x7fff001ff0f8 = v15210;

    // 0x1803d494a: call 0x180390039
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x1;
    *(uint8_t*)0x7fff001fef53 = 0x80;
    *(uint8_t*)0x7fff001fef52 = 0x3d;
    *(uint8_t*)0x7fff001fef51 = 0x49;
    *(uint64_t*)0x7fff001fef50 = 0x1803d494f;
```
