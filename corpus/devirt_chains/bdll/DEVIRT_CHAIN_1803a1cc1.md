# Devirtualized pseudocode — chain bdll_1803a1cc1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a1cc1` |
| seed | `0x316b26b1d19ea649` |
| insns_emulated | `10000` |
| expected_insns | `2516` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180032c0f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 9448 |
| raw mem_writes | 13421 |
| stmts after lifting | 22868 |
| constant-only writes before fold | 17571 |
| constant-only writes after fold  | 17571 |
| byte-stores coalesced | 1464 |
| stmts killed by DCE | 8311 |
| CSE duplicate RHS avoided | 1103 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.58 |

## Final register state (meta.final_regs)

```
   rax = 0x22c1c49b56872999
   rcx = 0x70be84a45f05f02d
   rdx = 0x0
   r12 = 0x180185f38
   r13 = 0x0
   rsp = 0x7fff001fb5e0
   rip = 0x180032c19
```

## CSE common sub-expressions

```
    t1 = (v2824 - v2792)
    t2 = (v2834 - v2798)
    t3 = (v2844 + v2836)
    t4 = (v2877 - v2792)
    t5 = (v2900 + v2890)
    t6 = (v2907 - v2798)
    t7 = (v2931 + v2923)
    t8 = (v2798 + v2792)
    t9 = (v3153 * v3021)
   t10 = (v3159 & v3142)
   t11 = (v3179 & v3142)
   t12 = (v3155 >> 0x26)
   t13 = zext<?>(v3228)
   t14 = concat(0x0, (((~(v3246) & ~(v3250)) == 1) ? 0x1 : 0x0))
   t15 = (v3254 + 0x8)
   t16 = (v3256 & v3142)
   t17 = zext<?>(v3279)
   t18 = (v3280 << 0x26)
   t19 = (v3264 - v3295)
   t20 = (v3297 + v3288)
   t21 = (v2826 - v3315)
   t22 = (v3330 + v3322)
   t23 = (v3342 + v2890)
   t24 = (v3349 - v3315)
   t25 = (v3377 + v3369)
   t26 = (v3315 + v2792)
   t27 = concat(extract<63:8>(v2792), 0x0)
   t28 = zext<?>(v4762)
   t29 = (v4788 & v4790)
   t30 = concat(0x0, (((~(v4808) & ~(v4812)) == 1) ? 0x1 : 0x0))
   t31 = (v4816 + 0x8)
   t32 = (v4824 & v4790)
   t33 = zext<?>(v4847)
   t34 = (v4848 << 0x26)
   t35 = (v4832 - v4337)
   t36 = (v4863 + v4856)
   t37 = (v4879 * v3008)
   t38 = zext<?>(v4887)
   t39 = concat(extract<63:8>(v4888), 0x0)
   t40 = zext<?>(v4897)
   t41 = zext<?>(v4915)
   t42 = concat(extract<63:8>(v4898), (extract<7:0>((v4885 + v4881)) - extract<7:0>((v4890 + v4890))))
   t43 = zext<?>(v4930)
   t44 = concat(extract<63:8>(v4931), 0x0)
   t45 = concat(extract<63:8>(v4913), (extract<7:0>((v4885 + v4881)) & 0x1f))
   t46 = zext<?>(v4954)
   t47 = concat(extract<63:8>(v4955), (extract<7:0>(v4900) >> 0x5))
   t48 = concat(extract<63:8>(v4955), ((extract<7:0>(v4900) >> 0x5) + zext<?>(v4973)))
   t49 = concat(extract<63:8>(v4898), ((extract<7:0>((v4885 + v4881)) - extract<7:0>((v4890 + v4890))) & 0x1f))
   t50 = concat(extract<63:8>(v4955), (((extract<7:0>(v4900) >> 0x5) + zext<?>(v4973)) - zext<?>(v4996)))
   t51 = concat(extract<63:8>(v4955), ((((extract<7:0>(v4900) >> 0x5) + zext<?>(v4973)) - zext<?>(v4996)) << 0x5))
   t52 = concat(extract<63:8>(v4955), (((((extract<7:0>(v4900) >> 0x5) + zext<?>(v4973)) - zext<?>(v4996)) << 0x5) | ((extract<7:0>((v4885 + v4881)) - extract<7:0>((v4890 + v4890))) & 0x1f)))
   t53 = (v4786 ^ v5028)
   t54 = (v5032 * v5028)
   t55 = (v5043 >> 0x3c)
   t56 = (v5052 >> 0x20)
   t57 = (v5054 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
   t58 = (v5070 ^ v5068)
   t59 = (v5072 * v5068)
   t60 = (v5083 >> 0x3c)
   t61 = (v5092 >> 0x20)
   t62 = (v5094 >> (zext<64>(extract<7:0>(v5085)) & 0x3f))
   t63 = (v5061 ^ v5039)
   t64 = (v5108 * v5028)
   t65 = (v5101 ^ v5079)
   t66 = (v5119 * v5068)
   t67 = (v5115 ^ v5126)
   t68 = (v5170 ^ v5163)
   t69 = concat(extract<63:8>(v2792), ((v5177 == 1) ? 0x1 : 0x0))
   t70 = (v5198 ^ v5196)
   t71 = (v5200 * v5196)
   t72 = (v5211 >> 0x3c)
   t73 = (v5220 >> 0x20)
   t74 = (v5222 >> (zext<64>(extract<7:0>(v5213)) & 0x3f))
   t75 = (v5229 ^ v5207)
   t76 = (v5264 * v5196)
   t77 = (v5271 ^ v5126)
   t78 = (v5293 ^ v5275)
   t79 = concat(0x818726a524d611, ((v5300 == 1) ? 0x1 : 0x0))
   t80 = (v5030 ^ v5308)
   t81 = (v5310 * v5308)
   t82 = (v5321 >> 0x3c)
   t83 = (v5330 >> 0x20)
   t84 = (v5332 >> (zext<64>(extract<7:0>(v5323)) & 0x3f))
   t85 = (v5339 ^ v5317)
   t86 = (v5359 * v5308)
   t87 = zext<?>(v5370)
   t88 = concat(extract<63:8>(v5371), (((v5300 == 1) ? 0x1 : 0x0) & ((v5177 == 1) ? 0x1 : 0x0)))
   t89 = (v5366 ^ v5126)
   t90 = (v5387 ^ v5380)
   t91 = concat(0x0, ((v5394 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v5408)
   t93 = zext<?>(v5411)
   t94 = (v5134 * v5412)
   t95 = (v5430 + v5144)
   t96 = (v5295 | v5172)
   t97 = (v5473 | v5389)
   t98 = concat(0x0, (((((extract<7:0>(v4900) >> 0x5) + zext<?>(v4973)) - zext<?>(v4996)) << 0x5) | ((extract<7:0>((v4885 + v4881)) - extract<7:0>((v4890 + v4890))) & 0x1f)))
   t99 = zext<?>(v5509)
  t100 = concat(0x0, ((v5498 == 0) ? 0x1 : 0x0))
  t101 = (v5516 ^ v5514)
  t102 = (v5520 * v5514)
  t103 = (v5531 >> 0x3c)
  t104 = (v5540 >> 0x20)
  t105 = (v5542 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
  t106 = (v5549 ^ v5527)
  t107 = (v5565 ^ v5563)
  t108 = (v5567 * v5563)
  t109 = (v5578 >> 0x3c)
  t110 = (v5587 >> 0x20)
  t111 = (v5589 >> (zext<64>(extract<7:0>(v5580)) & 0x3f))
  t112 = (v5556 * v5514)
  t113 = (v5596 ^ v5574)
  t114 = (v5607 * v5563)
  t115 = (v5603 ^ v5614)
  t116 = concat(0x0, ((v5640 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5644)
  t118 = (v5656 ^ v5654)
  t119 = (v5669 * v5654)
  t120 = (v5680 >> 0x3c)
  t121 = (v5689 >> 0x20)
  t122 = (v5691 >> (zext<64>(extract<7:0>(v5682)) & 0x3f))
  t123 = (v5698 ^ v5676)
  t124 = (v5705 * v5654)
  t125 = (v5712 ^ v5614)
  t126 = concat(0x0, ((v5738 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v5742)
  t128 = (v5754 ^ v5752)
  t129 = (v5756 * v5752)
  t130 = (v5767 >> 0x3c)
  t131 = (v5776 >> 0x20)
  t132 = (v5778 >> (zext<64>(extract<7:0>(v5769)) & 0x3f))
  t133 = (v5785 ^ v5763)
  t134 = (v5792 * v5752)
  t135 = concat(extract<63:8>(v5803), (((v5738 == 1) ? 0x1 : 0x0) & ((v5640 == 1) ? 0x1 : 0x0)))
  t136 = (v5799 ^ v5614)
  t137 = concat(0x0, ((v5827 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v5841)
  t139 = zext<?>(v5844)
  t140 = (v5845 | v5512)
  t141 = (v5852 * v5465)
  t142 = (v5925 + v5859)
  t143 = zext<?>(v7295)
  t144 = (v7442 ^ v7440)
  t145 = (v7444 * v7440)
  t146 = (v7455 >> 0x3c)
  t147 = (v7464 >> 0x20)
  t148 = (v7466 >> (zext<64>(extract<7:0>(v7457)) & 0x3f))
  t149 = (v7473 ^ v7451)
  t150 = (v7490 * v7440)
  t151 = (v7497 ^ v5126)
  t152 = (v7512 - v6477)
  t153 = (v7569 ^ v7567)
  t154 = (v7571 * v7567)
  t155 = (v7582 >> 0x3c)
  t156 = (v7591 >> 0x20)
  t157 = (v7593 >> (zext<64>(extract<7:0>(v7584)) & 0x3f))
  t158 = (v7607 + v7559)
  t159 = (v7600 ^ v7578)
  t160 = (v7617 * v7567)
  t161 = (v7624 ^ v5614)
  t162 = zext<?>(v7655)
  t163 = zext<?>(v7660)
  t164 = (v7687 + v7501)
  t165 = (v7717 - v6477)
  t166 = (v7771 + v7763)
  t167 = zext<?>(v7864)
  t168 = (v7874 * v7867)
  t169 = (v7880 * v7882)
  t170 = (v7884 - v7888)
  t171 = (v7876 - v7888)
  t172 = zext<?>(v8043)
  t173 = zext<?>(v8046)
  t174 = (v8054 * v8047)
  t175 = (v8060 * v8047)
  t176 = (v8066 * v7882)
  t177 = (v8072 - v8020)
  t178 = (v8080 - v8020)
  t179 = (v8088 - v8020)
  t180 = (v8096 - v8020)
  t181 = (v8020 + v7968)
  t182 = (v8232 + v8224)
  t183 = (v8265 * v8267)
  t184 = (v8273 + v8269)
  t185 = (v8287 ^ v8283)
  t186 = (v8289 * v8283)
  t187 = (v8300 >> 0x3c)
  t188 = (v8309 >> 0x20)
  t189 = (v8311 >> (zext<64>(extract<7:0>(v8302)) & 0x3f))
  t190 = (v8318 ^ v8296)
  t191 = (v8285 ^ v8332)
  t192 = (v8334 * v8332)
  t193 = (v8345 >> 0x3c)
  t194 = (v8354 >> 0x20)
  t195 = (v8356 >> (zext<64>(extract<7:0>(v8347)) & 0x3f))
  t196 = (v8325 * v8283)
  t197 = (v8363 ^ v8341)
  t198 = (v8374 * v8332)
  t199 = (v8381 ^ v8370)
  t200 = (v8392 ^ v8385)
  t201 = (v8401 * v8394)
  t202 = (v8407 * v8267)
  t203 = (v8403 + v8409)
  t204 = -(v8267)
  t205 = (v8477 + v8469)
  t206 = (v8510 + v8502)
  t207 = -(v8570)
  t208 = (v8861 * v8863)
  t209 = (v8863 + v8869)
  t210 = (v8871 + v8857)
  t211 = (v8887 + v8899)
  t212 = concat(0x0, ((v5177 == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v9623)
  t214 = concat(extract<63:8>(v9624), (((v5394 == 1) ? 0x1 : 0x0) & ((v5300 == 1) ? 0x1 : 0x0)))
  t215 = zext<?>(v9634)
  t216 = zext<?>(v9646)
  t217 = zext<?>(v9649)
  t218 = zext<?>(v9657)
  t219 = (v10032 - v9902)
  t220 = (v10076 + v10074)
  t221 = (v10086 - v9902)
  t222 = (v10142 + v10134)
  t223 = (v10651 - v10572)
  t224 = (v10666 + v10644)
  t225 = (v10690 + v10682)
  t226 = (v11064 + v10653)
  t227 = (v11071 - v11041)
  t228 = (v11135 + v11087)
  t229 = (v12010 * v10787)
  t230 = (v12012 - v11631)
  t231 = (v12027 - v11213)
  t232 = (v12043 + v12035)
  t233 = (v12065 ^ v12061)
  t234 = (v12067 * v12061)
  t235 = (v12078 >> 0x3c)
  t236 = (v12087 >> 0x20)
  t237 = (v12089 >> (zext<64>(extract<7:0>(v12080)) & 0x3f))
  t238 = (v12096 ^ v12074)
  t239 = (v12122 * v12061)
  t240 = (v12135 ^ v12133)
  t241 = (v12139 * v12133)
  t242 = (v12150 >> 0x3c)
  t243 = (v12159 >> 0x20)
  t244 = (v12161 >> (zext<64>(extract<7:0>(v12152)) & 0x3f))
  t245 = (v12168 ^ v12146)
  t246 = (v12184 ^ v12182)
  t247 = (v12186 * v12182)
  t248 = (v12197 >> 0x3c)
  t249 = (v12206 >> 0x20)
  t250 = (v12208 >> (zext<64>(extract<7:0>(v12199)) & 0x3f))
  t251 = (v12175 * v12133)
  t252 = (v12215 ^ v12193)
  t253 = (v12226 * v12182)
  t254 = (v12233 ^ v12129)
  t255 = (v12246 ^ v12244)
  t256 = (v12248 * v12244)
  t257 = (v12259 >> 0x3c)
  t258 = (v12268 >> 0x20)
  t259 = (v12270 >> (zext<64>(extract<7:0>(v12261)) & 0x3f))
  t260 = (v12284 ^ v12237)
  t261 = (v12277 ^ v12255)
  t262 = (v12293 * v12244)
  t263 = (v12300 ^ v12129)
  t264 = (v12311 ^ v12304)
  t265 = (v12222 ^ v12129)
  t266 = (v12371 + v12353)
  t267 = (v12313 | v12286)
  t268 = concat(0x0, ((v12393 == 1) ? 0x1 : 0x0))
  t269 = (v12399 ^ v12397)
  t270 = (v12401 * v12397)
  t271 = (v12412 >> 0x3c)
  t272 = (v12421 >> 0x20)
  t273 = (v12423 >> (zext<64>(extract<7:0>(v12414)) & 0x3f))
  t274 = (v12430 ^ v12408)
  t275 = (v12437 * v12397)
  t276 = (v12444 ^ v12129)
  t277 = concat(0x0, ((v12463 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v12469)
  t279 = (v12373 * v12477)
  t280 = (v12587 - v12559)
  t281 = (v12609 - v12601)
  t282 = (v12619 + v12611)
  t283 = (v12655 ^ v12651)
  t284 = (v12657 * v12651)
  t285 = (v12668 >> 0x3c)
  t286 = (v12677 >> 0x20)
  t287 = (v12679 >> (zext<64>(extract<7:0>(v12670)) & 0x3f))
  t288 = (v12686 ^ v12664)
  t289 = (v12701 * v12651)
  t290 = (v12714 ^ v12712)
  t291 = (v12716 * v12712)
  t292 = (v12727 >> 0x3c)
  t293 = (v12736 >> 0x20)
  t294 = (v12738 >> (zext<64>(extract<7:0>(v12729)) & 0x3f))
  t295 = (v12745 ^ v12723)
  t296 = (v12752 * v12712)
  t297 = (v12708 ^ v12759)
  t298 = (v12770 ^ v12763)
  t299 = (v12794 ^ v12792)
  t300 = (v12796 * v12792)
  t301 = (v12807 >> 0x3c)
  t302 = (v12816 >> 0x20)
  t303 = (v12818 >> (zext<64>(extract<7:0>(v12809)) & 0x3f))
  t304 = (v12825 ^ v12803)
  t305 = (v12832 * v12792)
  t306 = (v12839 ^ v12759)
  t307 = (v12852 ^ v12850)
  t308 = (v12854 * v12850)
  t309 = (v12865 >> 0x3c)
  t310 = (v12874 >> 0x20)
  t311 = (v12876 >> (zext<64>(extract<7:0>(v12867)) & 0x3f))
  t312 = (v12890 ^ v12843)
  t313 = (v12883 ^ v12861)
  t314 = (v12912 * v12850)
  t315 = (v12919 ^ v12759)
  t316 = (v12930 ^ v12923)
  t317 = (v12974 - v12693)
  t318 = (v13001 | v12779)
  t319 = (v13003 | v12939)
  t320 = concat(0x0, ((v13022 == 1) ? 0x1 : 0x0))
  t321 = (v13028 ^ v13026)
  t322 = (v13030 * v13026)
  t323 = (v13041 >> 0x3c)
  t324 = (v13050 >> 0x20)
  t325 = (v13052 >> (zext<64>(extract<7:0>(v13043)) & 0x3f))
  t326 = (v13059 ^ v13037)
  t327 = (v13066 * v13026)
  t328 = (v13073 ^ v12759)
  t329 = (v13095 - v12693)
  t330 = (v13124 + v13116)
  t331 = (v13366 - v13358)
  t332 = (v13580 - v12693)
  t333 = (v13619 + v13611)
  t334 = (v13358 + v10502)
  t335 = (v13645 + v13637)
  t336 = -(v13957)
  t337 = (v13998 * v14000)
  t338 = (v14002 + v14008)
  t339 = (v14000 + v14008)
  t340 = (v14163 * v14165)
  t341 = (v14191 * v14165)
  t342 = (v14283 | v12772)
  t343 = (v14285 | v12892)
  t344 = concat(extract<63:8>(v13979), ((v14310 == 0) ? 0x1 : 0x0))
  t345 = (v14362 * v10787)
  t346 = concat(extract<63:8>(v13979), (((v14310 == 0) ? 0x1 : 0x0) | 0x1))
  t347 = concat(extract<63:8>(v13979), ((((v14310 == 0) ? 0x1 : 0x0) | 0x1) & 0x61))
  t348 = zext<?>(v14383)
  t349 = (v14364 * v14386)
  t350 = (v14393 + v12012)
  t351 = (v14416 * v14386)
  t352 = (v14422 + v14418)
  t353 = (v14424 * v10800)
  t354 = (v14742 & 0xffffffffffffff00)
  t355 = (v14751 | v14744)
  t356 = (v14800 * v14753)
  t357 = (v14890 | v14744)
  t358 = (v14899 * v14892)
  t359 = (v14802 - v14740)
  t360 = (v14901 - v14919)
  t361 = (v15419 + v13077)
  t362 = (v15457 + v15449)
  t363 = (v15576 - v15578)
  t364 = (v15578 + v15387)
  t365 = (v15598 + v15596)
  t366 = (v15631 * v15633)
  t367 = (v15639 * v15633)
  t368 = (v15645 + v15641)
  t369 = (v15667 + v15659)
  t370 = (v15689 + v15681)
  t371 = (v15711 + v15703)
  t372 = (v15733 + v15725)
  t373 = (v15755 + v15747)
  t374 = (v15635 + v10721)
  t375 = (v15825 + v15817)
  t376 = (v15827 + v13670)
  t377 = extract<63:56>(v2059)
  t378 = extract<55:48>(v2059)
  t379 = extract<47:40>(v2059)
  t380 = extract<39:32>(v2059)
  t381 = extract<31:24>(v2059)
  t382 = extract<23:16>(v2059)
  t383 = extract<15:8>(v2059)
  t384 = extract<63:56>(v2050)
  t385 = extract<55:48>(v2050)
  t386 = extract<47:40>(v2050)
  t387 = extract<39:32>(v2050)
  t388 = extract<31:24>(v2050)
  t389 = extract<23:16>(v2050)
  t390 = extract<15:8>(v2050)
  t391 = extract<63:56>(v2056)
  t392 = extract<55:48>(v2056)
  t393 = extract<47:40>(v2056)
  t394 = extract<39:32>(v2056)
  t395 = extract<31:24>(v2056)
  t396 = extract<23:16>(v2056)
  t397 = extract<15:8>(v2056)
  t398 = extract<63:56>(v2048)
  t399 = extract<55:48>(v2048)
  t400 = extract<47:40>(v2048)
  t401 = extract<39:32>(v2048)
  t402 = extract<31:24>(v2048)
  t403 = extract<23:16>(v2048)
  t404 = extract<15:8>(v2048)
  t405 = extract<63:56>(v2049)
  t406 = extract<55:48>(v2049)
  t407 = extract<47:40>(v2049)
  t408 = extract<39:32>(v2049)
  t409 = extract<31:24>(v2049)
  t410 = extract<23:16>(v2049)
  t411 = extract<15:8>(v2049)
  t412 = extract<63:56>(v2055)
  t413 = extract<55:48>(v2055)
  t414 = extract<47:40>(v2055)
  t415 = extract<39:32>(v2055)
  t416 = extract<31:24>(v2055)
  t417 = extract<23:16>(v2055)
  t418 = extract<15:8>(v2055)
  t419 = extract<63:56>(v2054)
  t420 = extract<55:48>(v2054)
  t421 = extract<47:40>(v2054)
  t422 = extract<39:32>(v2054)
  t423 = extract<31:24>(v2054)
  t424 = extract<23:16>(v2054)
  t425 = extract<15:8>(v2054)
  t426 = extract<63:56>(v2051)
  t427 = extract<55:48>(v2051)
  t428 = extract<47:40>(v2051)
  t429 = extract<39:32>(v2051)
  t430 = extract<31:24>(v2051)
  t431 = extract<23:16>(v2051)
  t432 = extract<15:8>(v2051)
  t433 = extract<63:56>(v2247)
  t434 = extract<55:48>(v2247)
  t435 = extract<47:40>(v2247)
  t436 = extract<39:32>(v2247)
  t437 = extract<31:24>(v2247)
  t438 = extract<23:16>(v2247)
  t439 = extract<15:8>(v2247)
  t440 = extract<63:56>(v2058)
  t441 = extract<55:48>(v2058)
  t442 = extract<47:40>(v2058)
  t443 = extract<39:32>(v2058)
  t444 = extract<31:24>(v2058)
  t445 = extract<23:16>(v2058)
  t446 = extract<15:8>(v2058)
  t447 = extract<63:56>(v2053)
  t448 = extract<55:48>(v2053)
  t449 = extract<47:40>(v2053)
  t450 = extract<39:32>(v2053)
  t451 = extract<31:24>(v2053)
  t452 = extract<23:16>(v2053)
  t453 = extract<15:8>(v2053)
  t454 = extract<63:56>(v2057)
  t455 = extract<55:48>(v2057)
  t456 = extract<47:40>(v2057)
  t457 = extract<39:32>(v2057)
  t458 = extract<31:24>(v2057)
  t459 = extract<23:16>(v2057)
  t460 = extract<15:8>(v2057)
  t461 = extract<63:56>(v2970)
  t462 = extract<55:48>(v2970)
  t463 = extract<47:40>(v2970)
  t464 = extract<39:32>(v2970)
  t465 = extract<31:24>(v2970)
  t466 = extract<23:16>(v2970)
  t467 = extract<15:8>(v2970)
  t468 = extract<63:56>(v3008)
  t469 = extract<55:48>(v3008)
  t470 = extract<47:40>(v3008)
  t471 = extract<39:32>(v3008)
  t472 = extract<31:24>(v3008)
  t473 = extract<23:16>(v3008)
  t474 = extract<15:8>(v3008)
  t475 = extract<63:56>(v3021)
  t476 = extract<55:48>(v3021)
  t477 = extract<47:40>(v3021)
  t478 = extract<39:32>(v3021)
  t479 = extract<31:24>(v3021)
  t480 = extract<23:16>(v3021)
  t481 = extract<15:8>(v3021)
  t482 = extract<63:56>(v3034)
  t483 = extract<55:48>(v3034)
  t484 = extract<47:40>(v3034)
  t485 = extract<39:32>(v3034)
  t486 = extract<31:24>(v3034)
  t487 = extract<23:16>(v3034)
  t488 = extract<15:8>(v3034)
  t489 = extract<63:56>(v3060)
  t490 = extract<55:48>(v3060)
  t491 = extract<47:40>(v3060)
  t492 = extract<39:32>(v3060)
  t493 = extract<31:24>(v3060)
  t494 = extract<23:16>(v3060)
  t495 = extract<15:8>(v3060)
  t496 = extract<63:56>(v3086)
  t497 = extract<55:48>(v3086)
  t498 = extract<47:40>(v3086)
  t499 = extract<39:32>(v3086)
  t500 = extract<31:24>(v3086)
  t501 = extract<23:16>(v3086)
  t502 = extract<15:8>(v3086)
  t503 = extract<63:56>(v3161)
  t504 = extract<55:48>(v3161)
  t505 = extract<47:40>(v3161)
  t506 = extract<39:32>(v3161)
  t507 = extract<31:24>(v3161)
  t508 = extract<23:16>(v3161)
  t509 = extract<15:8>(v3161)
  t510 = extract<63:56>(v3155)
  t511 = extract<55:48>(v3155)
  t512 = extract<47:40>(v3155)
  t513 = extract<39:32>(v3155)
  t514 = extract<31:24>(v3155)
  t515 = extract<23:16>(v3155)
  t516 = extract<15:8>(v3155)
  t517 = extract<63:56>(v3210)
  t518 = extract<55:48>(v3210)
  t519 = extract<47:40>(v3210)
  t520 = extract<39:32>(v3210)
  t521 = extract<31:24>(v3210)
  t522 = extract<23:16>(v3210)
  t523 = extract<15:8>(v3210)
  t524 = extract<31:0>(v3210)
  t525 = -(v3194)
  t526 = (v3264 - 0x8)
  t527 = ((extract<31:0>(v3252) + v3228) + zext<?>(v3273))
  t528 = extract<63:56>(v2792)
  t529 = extract<55:48>(v2792)
  t530 = extract<47:40>(v2792)
  t531 = extract<39:32>(v2792)
  t532 = extract<31:24>(v2792)
  t533 = extract<23:16>(v2792)
  t534 = extract<15:8>(v2792)
  t535 = (v3161 - v4792)
  t536 = (v4832 - 0x8)
  t537 = ((extract<31:0>(v4814) + v4762) + zext<?>(v4841))
  t538 = extract<31:0>(v4885)
  t539 = extract<31:0>((v4885 + v4881))
  t540 = extract<63:56>(v4881)
  t541 = extract<55:48>(v4881)
  t542 = extract<47:40>(v4881)
  t543 = extract<39:32>(v4881)
  t544 = extract<31:24>(v4881)
  t545 = extract<23:16>(v4881)
  t546 = extract<15:8>(v4881)
  t547 = extract<31:0>((v4890 + v4890))
  t548 = extract<31:0>(v4900)
  t549 = (extract<7:0>((v4885 + v4881)) & 0x1f)
  t550 = ((extract<7:0>((v4885 + v4881)) & 0x1f) - ((extract<7:0>((v4885 + v4881)) - extract<7:0>((v4890 + v4890))) & 0x1f))
  t551 = (((((extract<7:0>(v4900) >> 0x5) + zext<?>(v4973)) - zext<?>(v4996)) << 0x5) | ((extract<7:0>((v4885 + v4881)) - extract<7:0>((v4890 + v4890))) & 0x1f))
  t552 = extract<63:56>(v5172)
  t553 = extract<55:48>(v5172)
  t554 = extract<47:40>(v5172)
  t555 = extract<39:32>(v5172)
  t556 = extract<31:24>(v5172)
  t557 = extract<23:16>(v5172)
  t558 = extract<15:8>(v5172)
  t559 = ((v5177 == 1) ? 0x1 : 0x0)
  t560 = extract<63:56>(v5126)
  t561 = extract<55:48>(v5126)
  t562 = extract<47:40>(v5126)
  t563 = extract<39:32>(v5126)
  t564 = extract<31:24>(v5126)
  t565 = extract<23:16>(v5126)
  t566 = extract<15:8>(v5126)
  t567 = ((v5300 == 1) ? 0x1 : 0x0)
  t568 = extract<31:0>(v5302)
  t569 = extract<31:0>(v5398)
  t570 = (((v5300 == 1) ? 0x1 : 0x0) & ((v5177 == 1) ? 0x1 : 0x0))
  t571 = zext<?>(v5407)
  t572 = (v5408 & extract<31:0>(v5398))
  t573 = extract<63:56>(v5412)
  t574 = extract<55:48>(v5412)
  t575 = extract<47:40>(v5412)
  t576 = extract<39:32>(v5412)
  t577 = extract<31:24>(v5411)
  t578 = extract<23:16>(v5411)
  t579 = extract<15:8>(v5411)
  t580 = concat(0x0, v5505)
  t581 = zext<?>(v5508)
  t582 = (v5618 - v5625)
  t583 = extract<31:0>(v5642)
  t584 = extract<63:56>(v5518)
  t585 = extract<55:48>(v5518)
  t586 = extract<47:40>(v5518)
  t587 = extract<39:32>(v5518)
  t588 = extract<31:24>(v5509)
  t589 = extract<23:16>(v5509)
  t590 = (v5716 - v5723)
  t591 = extract<31:0>(v5740)
  t592 = (v5812 - v5819)
  t593 = extract<31:0>(v5831)
  t594 = (((v5738 == 1) ? 0x1 : 0x0) & ((v5640 == 1) ? 0x1 : 0x0))
  t595 = zext<?>(v5840)
  t596 = (v5841 & extract<31:0>(v5831))
  t597 = zext<?>(v7294)
  t598 = extract<63:56>(v7296)
  t599 = extract<55:48>(v7296)
  t600 = extract<47:40>(v7296)
  t601 = extract<39:32>(v7296)
  t602 = extract<31:24>(v7295)
  t603 = extract<23:16>(v7295)
  t604 = extract<63:56>(v7501)
  t605 = extract<55:48>(v7501)
  t606 = extract<47:40>(v7501)
  t607 = extract<39:32>(v7501)
  t608 = extract<31:24>(v7501)
  t609 = extract<23:16>(v7501)
  t610 = extract<15:8>(v7501)
  t611 = (v7655 & extract<31:0>(v5831))
  t612 = extract<63:56>(v7698)
  t613 = extract<55:48>(v7698)
  t614 = extract<47:40>(v7698)
  t615 = extract<39:32>(v7698)
  t616 = extract<31:24>(v7698)
  t617 = extract<23:16>(v7698)
  t618 = extract<15:8>(v7698)
  t619 = zext<?>(v7863)
  t620 = extract<63:56>(v7930)
  t621 = extract<55:48>(v7930)
  t622 = extract<47:40>(v7930)
  t623 = extract<39:32>(v7930)
  t624 = extract<31:24>(v7930)
  t625 = extract<23:16>(v7930)
  t626 = extract<15:8>(v7930)
  t627 = extract<31:0>(v8041)
  t628 = (v8043 >> 0xe)
  t629 = extract<63:56>(v8246)
  t630 = extract<55:48>(v8246)
  t631 = extract<47:40>(v8246)
  t632 = extract<39:32>(v8246)
  t633 = extract<31:24>(v8246)
  t634 = extract<23:16>(v8246)
  t635 = extract<15:8>(v8246)
  t636 = extract<63:56>(v8551)
  t637 = extract<55:48>(v8551)
  t638 = extract<47:40>(v8551)
  t639 = extract<39:32>(v8551)
  t640 = extract<31:24>(v8551)
  t641 = extract<23:16>(v8551)
  t642 = extract<15:8>(v8551)
  t643 = extract<63:56>(v8604)
  t644 = extract<55:48>(v8604)
  t645 = extract<47:40>(v8604)
  t646 = extract<39:32>(v8604)
  t647 = extract<31:24>(v8604)
  t648 = extract<23:16>(v8604)
  t649 = extract<15:8>(v8604)
  t650 = (((v5394 == 1) ? 0x1 : 0x0) & ((v5300 == 1) ? 0x1 : 0x0))
  t651 = zext<?>(v9633)
  t652 = (v9646 & extract<31:0>(v5831))
  t653 = extract<63:56>(v9376)
  t654 = extract<55:48>(v9376)
  t655 = extract<47:40>(v9376)
  t656 = extract<39:32>(v9376)
  t657 = extract<31:24>(v9376)
  t658 = extract<23:16>(v9376)
  t659 = extract<15:8>(v9376)
  t660 = extract<63:56>(v10475)
  t661 = extract<55:48>(v10475)
  t662 = extract<47:40>(v10475)
  t663 = extract<39:32>(v10475)
  t664 = extract<31:24>(v10475)
  t665 = extract<23:16>(v10475)
  t666 = extract<15:8>(v10475)
  t667 = extract<63:56>(v10640)
  t668 = extract<55:48>(v10640)
  t669 = extract<47:40>(v10640)
  t670 = extract<39:32>(v10640)
  t671 = extract<31:24>(v10640)
  t672 = extract<23:16>(v10640)
  t673 = extract<15:8>(v10640)
  t674 = extract<63:56>(v10700)
  t675 = extract<55:48>(v10700)
  t676 = extract<47:40>(v10700)
  t677 = extract<39:32>(v10700)
  t678 = extract<31:24>(v10700)
  t679 = extract<23:16>(v10700)
  t680 = extract<15:8>(v10700)
  t681 = extract<63:56>(v10759)
  t682 = extract<55:48>(v10759)
  t683 = extract<47:40>(v10759)
  t684 = extract<39:32>(v10759)
  t685 = extract<31:24>(v10759)
  t686 = extract<23:16>(v10759)
  t687 = extract<15:8>(v10759)
  t688 = extract<63:56>(v10774)
  t689 = extract<55:48>(v10774)
  t690 = extract<47:40>(v10774)
  t691 = extract<39:32>(v10774)
  t692 = extract<31:24>(v10774)
  t693 = extract<23:16>(v10774)
  t694 = extract<15:8>(v10774)
  t695 = extract<63:56>(v10787)
  t696 = extract<55:48>(v10787)
  t697 = extract<47:40>(v10787)
  t698 = extract<39:32>(v10787)
  t699 = extract<31:24>(v10787)
  t700 = extract<23:16>(v10787)
  t701 = extract<15:8>(v10787)
  t702 = extract<63:56>(v10800)
  t703 = extract<55:48>(v10800)
  t704 = extract<47:40>(v10800)
  t705 = extract<39:32>(v10800)
  t706 = extract<31:24>(v10800)
  t707 = extract<23:16>(v10800)
  t708 = extract<15:8>(v10800)
  t709 = extract<63:56>(v10839)
  t710 = extract<55:48>(v10839)
  t711 = extract<47:40>(v10839)
  t712 = extract<39:32>(v10839)
  t713 = extract<31:24>(v10839)
  t714 = extract<23:16>(v10839)
  t715 = extract<15:8>(v10839)
  t716 = extract<63:56>(v12012)
  t717 = extract<55:48>(v12012)
  t718 = extract<47:40>(v12012)
  t719 = extract<39:32>(v12012)
  t720 = extract<31:24>(v12012)
  t721 = extract<23:16>(v12012)
  t722 = extract<15:8>(v12012)
  t723 = extract<63:56>(v12353)
  t724 = extract<55:48>(v12353)
  t725 = extract<47:40>(v12353)
  t726 = extract<39:32>(v12353)
  t727 = extract<31:24>(v12353)
  t728 = extract<23:16>(v12353)
  t729 = extract<15:8>(v12353)
  t730 = (v12448 - v12455)
  t731 = (extract<31:0>(v12467) & extract<31:0>(v12395))
  t732 = extract<63:56>(v12470)
  t733 = extract<55:48>(v12470)
  t734 = extract<47:40>(v12470)
  t735 = extract<39:32>(v12470)
  t736 = extract<31:24>(v12469)
  t737 = extract<23:16>(v12469)
  t738 = extract<15:8>(v12469)
  t739 = extract<63:56>(v12772)
  t740 = extract<55:48>(v12772)
  t741 = extract<47:40>(v12772)
  t742 = extract<39:32>(v12772)
  t743 = extract<31:24>(v12772)
  t744 = extract<23:16>(v12772)
  t745 = extract<15:8>(v12772)
  t746 = extract<63:56>(v12892)
  t747 = extract<55:48>(v12892)
  t748 = extract<47:40>(v12892)
  t749 = extract<39:32>(v12892)
  t750 = extract<31:24>(v12892)
  t751 = extract<23:16>(v12892)
  t752 = extract<15:8>(v12892)
  t753 = extract<63:56>(v12932)
  t754 = extract<55:48>(v12932)
  t755 = extract<47:40>(v12932)
  t756 = extract<39:32>(v12932)
  t757 = extract<31:24>(v12932)
  t758 = extract<23:16>(v12932)
  t759 = extract<15:8>(v12932)
  t760 = extract<63:56>(v13077)
  t761 = extract<55:48>(v13077)
  t762 = extract<47:40>(v13077)
  t763 = extract<39:32>(v13077)
  t764 = extract<31:24>(v13077)
  t765 = extract<23:16>(v13077)
  t766 = extract<15:8>(v13077)
  t767 = extract<63:56>(v12693)
  t768 = extract<55:48>(v12693)
  t769 = extract<47:40>(v12693)
  t770 = extract<39:32>(v12693)
  t771 = extract<31:24>(v12693)
  t772 = extract<23:16>(v12693)
  t773 = extract<15:8>(v12693)
  t774 = extract<63:56>(v13670)
  t775 = extract<55:48>(v13670)
  t776 = extract<47:40>(v13670)
  t777 = extract<39:32>(v13670)
  t778 = extract<31:24>(v13670)
  t779 = extract<23:16>(v13670)
  t780 = extract<15:8>(v13670)
  t781 = extract<63:56>(v14314)
  t782 = extract<55:48>(v14314)
  t783 = extract<47:40>(v14314)
  t784 = extract<39:32>(v14314)
  t785 = extract<31:24>(v14314)
  t786 = extract<23:16>(v14314)
  t787 = extract<15:8>(v14314)
  t788 = extract<63:56>(v13979)
  t789 = extract<55:48>(v13979)
  t790 = extract<47:40>(v13979)
  t791 = extract<39:32>(v13979)
  t792 = extract<31:24>(v13979)
  t793 = extract<23:16>(v13979)
  t794 = extract<15:8>(v13979)
  t795 = ((((v14310 == 0) ? 0x1 : 0x0) | 0x1) & 0x61)
  t796 = zext<?>(v14382)
  t797 = extract<63:56>(v14397)
  t798 = extract<55:48>(v14397)
  t799 = extract<47:40>(v14397)
  t800 = extract<39:32>(v14397)
  t801 = extract<31:24>(v14397)
  t802 = extract<23:16>(v14397)
  t803 = extract<15:8>(v14397)
  t804 = extract<63:56>(v14432)
  t805 = extract<55:48>(v14432)
  t806 = extract<47:40>(v14432)
  t807 = extract<39:32>(v14432)
  t808 = extract<31:24>(v14432)
  t809 = extract<23:16>(v14432)
  t810 = extract<15:8>(v14432)
  t811 = extract<63:56>(v14987)
  t812 = extract<55:48>(v14987)
  t813 = extract<47:40>(v14987)
  t814 = extract<39:32>(v14987)
  t815 = extract<31:24>(v14987)
  t816 = extract<23:16>(v14987)
  t817 = extract<15:8>(v14987)
  t818 = extract<63:56>(v15612)
  t819 = extract<55:48>(v15612)
  t820 = extract<47:40>(v15612)
  t821 = extract<39:32>(v15612)
  t822 = extract<31:24>(v15612)
  t823 = extract<23:16>(v15612)
  t824 = extract<15:8>(v15612)
  t825 = extract<63:56>(v15891)
  t826 = extract<55:48>(v15891)
  t827 = extract<47:40>(v15891)
  t828 = extract<39:32>(v15891)
  t829 = extract<31:24>(v15891)
  t830 = extract<23:16>(v15891)
  t831 = extract<15:8>(v15891)
  t832 = extract<63:56>(v15895)
  t833 = extract<55:48>(v15895)
  t834 = extract<47:40>(v15895)
  t835 = extract<39:32>(v15895)
  t836 = extract<31:24>(v15895)
  t837 = extract<23:16>(v15895)
  t838 = extract<15:8>(v15895)
  t839 = extract<63:56>(v15915)
  t840 = extract<55:48>(v15915)
  t841 = extract<47:40>(v15915)
  t842 = extract<39:32>(v15915)
  t843 = extract<31:24>(v15915)
  t844 = extract<23:16>(v15915)
  t845 = extract<15:8>(v15915)
  t846 = extract<63:56>(v15869)
  t847 = extract<55:48>(v15869)
  t848 = extract<47:40>(v15869)
  t849 = extract<39:32>(v15869)
  t850 = extract<31:24>(v15869)
  t851 = extract<23:16>(v15869)
  t852 = extract<15:8>(v15869)
  t853 = extract<63:56>(v15903)
  t854 = extract<55:48>(v15903)
  t855 = extract<47:40>(v15903)
  t856 = extract<39:32>(v15903)
  t857 = extract<31:24>(v15903)
  t858 = extract<23:16>(v15903)
  t859 = extract<15:8>(v15903)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181586503: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18137da56: mov rbp, rsp
    rbp = v2770;

    // 0x18137da60: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18137da68: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18137da98: sub rcx, rax
    rcx = t1;

    // 0x18137da9b: mov rdx, rcx
    rdx = v2826;

    // 0x18137da9e: sub rdx, rsi
    rdx = t2;

    // 0x18137daab: add rdi, rdx
    rdi = t3;

    // 0x18137dac6: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18137dad2: sub rdx, rax
    rdx = t4;

    // 0x18137dae2: add r8, rdx
    r8 = t5;

    // 0x18137dae5: sub r8, rsi
    r8 = t6;

    // 0x18137dae8: sub r8, rdi
    r8 = v2915;

    // 0x18137daf5: add r9, r8
    r9 = t7;

    // 0x18137daf8: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x18137db03: add rsi, rax
    rsi = t8;

    // 0x18137db06: add rsi, rdi
    rsi = v2954;

    // 0x18137db09: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x18137db19: add rsi, r9
    rsi = v2962;

    // 0x18137db1c: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18137db28: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x18137db34: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x18137db43: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x18137db61: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x18137db70: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x18137db7f: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x18137dbd3: mov rsi, rbx
    rsi = v3140;

    // 0x18137dbe3: imul r9, r8
    r9 = t9;

    // 0x18137dbe7: mov rdi, r9
    rdi = v3155;

    // 0x18137dbea: and rdi, r15
    rdi = t10;

    // 0x18137dbf1: lea rdi, [rbx + r9]
    rdi = v3155;

    // 0x18137dbf5: mov r13, r9
    r13 = v3155;

    // 0x18137dbfc: and rdi, r15
    rdi = t11;

    // 0x18137dbff: mov r8, rbx
    r8 = v3140;

    // 0x18137dc06: shr r9, 0x26
    r9 = t12;

    // 0x18137dc0e: add r8d, r9d
    r8 = t13;

    // 0x18137dc17: seta r9b
    r9 = t14;

    // 0x18137dc1b: lea rsi, [rbx + r13]
    rsi = v3181;

    // 0x18137dc1f: add rsi, 8
    rsi = t15;

    // 0x18137dc23: and rsi, r15
    rsi = t16;

    // 0x18137dc2a: adc r9d, r8d
    r9 = t17;

    // 0x18137dc2d: shl r9, 0x26
    r9 = t18;

    // 0x18137dc38: sub rsi, r15
    rsi = t19;

    // 0x18137dc3b: add rsi, r9
    rsi = t20;

    // 0x18137dc4b: sub rcx, rdi
    rcx = t21;

    // 0x18137dc58: add r8, rcx
    r8 = t22;

    // 0x18137dc68: add rcx, rdx
    rcx = t23;

    // 0x18137dc6f: sub rcx, rdi
    rcx = t24;

    // 0x18137dc72: sub rcx, r8
    rcx = v3361;

    // 0x18137dc7f: add rdx, rcx
    rdx = t25;

    // 0x18137dc82: add rdi, rax
    rdi = t26;

    // 0x18137dc85: add rdi, r8
    rdi = v3387;

    // 0x18137dc90: add rdi, rdx
    rdi = v3395;

    // 0x18137dc97: mov al, byte ptr [rsi + r15]
    rax = t27;

    // 0x18137dcc1: mov rdx, r15
    rdx = v3295;

    // 0x18137dcc4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2877;

    // 0x18137dccb: mov r12, rdx
    r12 = v3471;

    // 0x18137dcce: mov r8, rdx
    r8 = v3471;

    // 0x18137dced: mov r11, r14
    r11 = v2822;

    // 0x18137dcfd: mov r9, rcx
    r9 = v3469;

    // 0x18137dd42: mov rax, r8
    rax = v3481;

    // 0x18137dd55: mov rcx, r11
    rcx = v3527;

    // 0x18137dd66: add r14, rdx
    r14 = v3655;

    // 0x18137dd76: mov rax, r8
    rax = v3481;

    // 0x18137dd90: add r11, rdx
    r11 = v3704;

    // 0x18137dd93: mov r8, rdi
    r8 = v3445;

    // 0x18137dd96: mov rax, rdi
    rax = v3445;

    // 0x18137dda9: mov r15, rbx
    r15 = v3140;

    // 0x18137ddb3: sub rbx, rdi
    rbx = v3140;

    // 0x18137ddfb: mov r13, qword ptr [rbp - 0x100]
    r13 = v2995;

    // 0x18137de2e: mov rax, qword ptr [rbp - 0x30]
    rax = v3541;

    // 0x18137de3f: or r15, rbx
    r15 = v3773;

    // 0x18137de4c: mov r12, r15
    r12 = v3942;

    // 0x18137de4f: xor r12, rax
    r12 = v3949;

    // 0x18137de56: mov rcx, r12
    rcx = v3960;

    // 0x18137de5d: mov rbx, r12
    rbx = v3960;

    // 0x18137de7d: mov r12, rbx
    r12 = v4003;

    // 0x18137de8a: mov rdi, r15
    rdi = v3942;

    // 0x18137de8d: xor rdi, rax
    rdi = v4009;

    // 0x18137de94: mov rcx, rdi
    rcx = v4020;

    // 0x18137de9b: mov r14, rdi
    r14 = v4020;

    // 0x18137ded2: mov r14, r15
    r14 = v3942;

    // 0x18137ded5: mov rbx, r15
    rbx = v3942;

    // 0x18137dedf: xor r14, rax
    r14 = v4096;

    // 0x18137dee6: mov rcx, r14
    rcx = v4120;

    // 0x18137deed: mov r15, r14
    r15 = v4120;

    // 0x18137df2e: or rcx, rdi
    rcx = v4076;

    // 0x18137df3e: mov r8, rbx
    r8 = v4100;

    // 0x18137df41: xor r8, rdi
    r8 = v4232;

    // 0x18137df48: mov rcx, r8
    rcx = v4243;

    // 0x18137df4f: mov r11, r8
    r11 = v4243;

    // 0x18137df87: imul r10, rcx
    r10 = v3850;

    // 0x18137df8b: mov r11, rcx
    r11 = v4324;

    // 0x18137dfa4: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3527;

    // 0x18137dfaf: add rdx, rsi
    rdx = v4371;

    // 0x18137dfcb: mov r15, qword ptr [rbp - 0x48]
    r15 = v2794;

    // 0x18137dfe9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2877;

    // 0x18137dff3: mov r9, rsi
    r9 = v4430;

    // 0x18137e007: mov rsi, rdx
    rsi = v4420;

    // 0x18137e00e: mov rdx, r8
    rdx = v4453;

    // 0x18137e011: imul rax, r11
    rax = v4463;

    // 0x18137e015: mov r10, qword ptr [rbp - 0x60]
    r10 = v3481;

    // 0x18137e01f: mov r8, rbx
    r8 = v4379;

    // 0x18137e04c: mov rbx, rdx
    rbx = v4465;

    // 0x18137e04f: imul rcx, r11
    rcx = v4541;

    // 0x18137e053: mov rdx, r11
    rdx = v4335;

    // 0x18137e05f: mov r9, rsi
    r9 = v4461;

    // 0x18137e069: add r14, rax
    r14 = v4577;

    // 0x18137e076: mov rcx, r15
    rcx = v4399;

    // 0x18137e089: mov r11, rbx
    r11 = v4543;

    // 0x18137e0a1: imul r11, rdx
    r11 = v4641;

    // 0x18137e0a9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3504;

    // 0x18137e0d5: imul rcx, rdx
    rcx = v4701;

    // 0x18137e0e6: add r13, rax
    r13 = v4731;

    // 0x18137e0e9: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3445;

    // 0x18137e0f0: mov rax, rdx
    rax = v4751;

    // 0x18137e0f7: add eax, dword ptr [rbp - 0x20]
    rax = t28;

    // 0x18137e102: mov r10, qword ptr [rbp - 0x40]
    r10 = v3155;

    // 0x18137e106: lea rcx, [rdx + r10]
    rcx = v4786;

    // 0x18137e114: and rcx, r8
    rcx = t29;

    // 0x18137e11d: seta sil
    rsi = t30;

    // 0x18137e121: add rdx, r10
    rdx = v4786;

    // 0x18137e124: add rdx, 8
    rdx = t31;

    // 0x18137e128: and rdx, r8
    rdx = t32;

    // 0x18137e12f: adc esi, eax
    rsi = t33;

    // 0x18137e131: shl rsi, 0x26
    rsi = t34;

    // 0x18137e135: sub rdx, rdi
    rdx = t35;

    // 0x18137e138: add rdx, rsi
    rdx = t36;

    // 0x18137e145: imul rsi, qword ptr [rbp - 0xe0]
    rsi = t37;

    // 0x18137e14d: mov r8, qword ptr [rbp - 0x70]
    r8 = v3430;

    // 0x18137e151: mov ecx, r8d
    rcx = t38;

    // 0x18137e154: and cl, sil
    rcx = t39;

    // 0x18137e157: lea eax, [r8 + rsi]
    rax = t40;

    // 0x18137e15b: mov rdi, rsi
    rdi = v4881;

    // 0x18137e165: mov esi, eax
    rsi = t40;

    // 0x18137e167: lea r9d, [rcx + rcx]
    r9 = t41;

    // 0x18137e16b: sub al, r9b
    rax = t42;

    // 0x18137e173: mov r9d, r8d
    r9 = t43;

    // 0x18137e176: and r9b, 0x1f
    r9 = t44;

    // 0x18137e17a: and sil, 0x1f
    rsi = t45;

    // 0x18137e17e: shr r8b, 5
    r8 = t27;

    // 0x18137e182: mov ebx, edi
    rbx = t46;

    // 0x18137e184: shr bl, 5
    rbx = t47;

    // 0x18137e187: shr cl, 4
    rcx = t39;

    // 0x18137e18d: adc bl, r8b
    rbx = t48;

    // 0x18137e190: and al, 0x1f
    rax = t49;

    // 0x18137e195: sbb bl, cl
    rbx = t50;

    // 0x18137e197: shl bl, 5
    rbx = t51;

    // 0x18137e19a: or bl, al
    rbx = t52;

    // 0x18137e1a9: mov rbx, r10
    rbx = v4786;

    // 0x18137e1ac: xor r10, rsi
    r10 = t53;

    // 0x18137e1af: imul r10, rsi
    r10 = t54;

    // 0x18137e1b3: mov rcx, r10
    rcx = v5039;

    // 0x18137e1b6: shr rcx, 0x3c
    rcx = t55;

    // 0x18137e1ba: mov rax, r10
    rax = v5039;

    // 0x18137e1bd: shr rax, 0x20
    rax = t56;

    // 0x18137e1c1: shr rax, cl
    rax = t57;

    // 0x18137e1ce: mov r12, rbx
    r12 = v5030;

    // 0x18137e1d1: xor r12, r9
    r12 = t58;

    // 0x18137e1d4: imul r12, r9
    r12 = t59;

    // 0x18137e1d8: mov rcx, r12
    rcx = v5079;

    // 0x18137e1db: shr rcx, 0x3c
    rcx = t60;

    // 0x18137e1df: mov rdi, r12
    rdi = v5079;

    // 0x18137e1e2: shr rdi, 0x20
    rdi = t61;

    // 0x18137e1e6: shr rdi, cl
    rdi = t62;

    // 0x18137e1e9: xor rax, r10
    rax = t63;

    // 0x18137e1ec: imul rax, rsi
    rax = t64;

    // 0x18137e1f0: xor rdi, r12
    rdi = t65;

    // 0x18137e1f3: imul rdi, r9
    rdi = t66;

    // 0x18137e1f7: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3073;

    // 0x18137e216: xor rax, rdi
    rax = t67;

    // 0x18137e223: xor rcx, rax
    rcx = t68;

    // 0x18137e22a: sete r8b
    r8 = t69;

    // 0x18137e23c: mov r9, rbx
    r9 = v5030;

    // 0x18137e23f: xor r9, rsi
    r9 = t70;

    // 0x18137e242: imul r9, rsi
    r9 = t71;

    // 0x18137e246: mov rcx, r9
    rcx = v5207;

    // 0x18137e249: shr rcx, 0x3c
    rcx = t72;

    // 0x18137e24d: mov r12, r9
    r12 = v5207;

    // 0x18137e250: shr r12, 0x20
    r12 = t73;

    // 0x18137e254: shr r12, cl
    r12 = t74;

    // 0x18137e265: mov rax, qword ptr [rbp - 0x90]
    rax = v4430;

    // 0x18137e26c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4771;

    // 0x18137e274: xor r12, r9
    r12 = t75;

    // 0x18137e277: imul r12, rsi
    r12 = t76;

    // 0x18137e27b: xor r12, rdi
    r12 = t77;

    // 0x18137e28c: xor r9, r12
    r9 = t78;

    // 0x18137e28f: sete r15b
    r15 = t79;

    // 0x18137e2a1: xor rbx, rsi
    rbx = t80;

    // 0x18137e2a4: imul rbx, rsi
    rbx = t81;

    // 0x18137e2a8: mov rcx, rbx
    rcx = v5317;

    // 0x18137e2ab: shr rcx, 0x3c
    rcx = t82;

    // 0x18137e2af: mov r14, rbx
    r14 = v5317;

    // 0x18137e2b2: shr r14, 0x20
    r14 = t83;

    // 0x18137e2b6: shr r14, cl
    r14 = t84;

    // 0x18137e2c7: xor r14, rbx
    r14 = t85;

    // 0x18137e2ca: imul r14, rsi
    r14 = t86;

    // 0x18137e2ce: mov eax, r15d
    rax = t87;

    // 0x18137e2d1: and al, r8b
    rax = t88;

    // 0x18137e2d4: xor r14, rdi
    r14 = t89;

    // 0x18137e2e1: xor rcx, r14
    rcx = t90;

    // 0x18137e2e9: sete bl
    rbx = t91;

    // 0x18137e2f2: movzx eax, al
    rax = t92;

    // 0x18137e2f5: and eax, ebx
    rax = t93;

    // 0x18137e2fb: imul r10, rax
    r10 = t94;

    // 0x18137e2ff: add r10, qword ptr [rbp - 0x20]
    r10 = t95;

    // 0x18137e30d: mov r15, qword ptr [rbp - 0x48]
    r15 = v2794;

    // 0x18137e314: mov rax, qword ptr [rbp - 0x50]
    rax = v4543;

    // 0x18137e328: or r9, qword ptr [rbp - 0x28]
    r9 = t96;

    // 0x18137e32c: mov r12, qword ptr [rbp - 0x78]
    r12 = v2875;

    // 0x18137e336: or r9, rcx
    r9 = t97;

    // 0x18137e340: mov bl, byte ptr [rbp - 1]
    rbx = t98;

    // 0x18137e347: movzx edx, word ptr [r10 + r13]
    rdx = t99;

    // 0x18137e34c: setne al
    rax = t100;

    // 0x18137e359: mov rdi, rdx
    rdi = v5510;

    // 0x18137e35c: mov r8, rdx
    r8 = v5510;

    // 0x18137e35f: xor rdi, rsi
    rdi = t101;

    // 0x18137e362: imul rdi, rsi
    rdi = t102;

    // 0x18137e366: mov rcx, rdi
    rcx = v5527;

    // 0x18137e369: shr rcx, 0x3c
    rcx = t103;

    // 0x18137e36d: mov rdx, rdi
    rdx = v5527;

    // 0x18137e370: shr rdx, 0x20
    rdx = t104;

    // 0x18137e374: shr rdx, cl
    rdx = t105;

    // 0x18137e377: xor rdx, rdi
    rdx = t106;

    // 0x18137e384: mov r10, r8
    r10 = v5518;

    // 0x18137e387: xor r10, r9
    r10 = t107;

    // 0x18137e38a: imul r10, r9
    r10 = t108;

    // 0x18137e38e: mov rcx, r10
    rcx = v5574;

    // 0x18137e391: shr rcx, 0x3c
    rcx = t109;

    // 0x18137e395: mov rdi, r10
    rdi = v5574;

    // 0x18137e398: shr rdi, 0x20
    rdi = t110;

    // 0x18137e39c: shr rdi, cl
    rdi = t111;

    // 0x18137e39f: imul rdx, rsi
    rdx = t112;

    // 0x18137e3a3: xor rdi, r10
    rdi = t113;

    // 0x18137e3a6: imul rdi, r9
    rdi = t114;

    // 0x18137e3aa: xor rdx, rdi
    rdx = t115;

    // 0x18137e3bc: sete sil
    rsi = t116;

    // 0x18137e3c0: mov ebx, esi
    rbx = t117;

    // 0x18137e3cf: mov rsi, r8
    rsi = v5518;

    // 0x18137e3d9: xor rsi, rdx
    rsi = t118;

    // 0x18137e3dc: imul rsi, rdx
    rsi = t119;

    // 0x18137e3e0: mov rcx, rsi
    rcx = v5676;

    // 0x18137e3e3: shr rcx, 0x3c
    rcx = t120;

    // 0x18137e3e7: mov r9, rsi
    r9 = v5676;

    // 0x18137e3ea: shr r9, 0x20
    r9 = t121;

    // 0x18137e3ee: shr r9, cl
    r9 = t122;

    // 0x18137e3f1: xor r9, rsi
    r9 = t123;

    // 0x18137e3f4: imul r9, rdx
    r9 = t124;

    // 0x18137e3f8: xor r9, rdi
    r9 = t125;

    // 0x18137e40a: sete dl
    rdx = t126;

    // 0x18137e40d: mov r10d, edx
    r10 = t127;

    // 0x18137e41d: mov rsi, r8
    rsi = v5518;

    // 0x18137e420: xor rsi, rdx
    rsi = t128;

    // 0x18137e423: imul rsi, rdx
    rsi = t129;

    // 0x18137e427: mov rcx, rsi
    rcx = v5763;

    // 0x18137e42a: shr rcx, 0x3c
    rcx = t130;

    // 0x18137e42e: mov r9, rsi
    r9 = v5763;

    // 0x18137e431: shr r9, 0x20
    r9 = t131;

    // 0x18137e435: shr r9, cl
    r9 = t132;

    // 0x18137e438: xor r9, rsi
    r9 = t133;

    // 0x18137e43b: imul r9, rdx
    r9 = t134;

    // 0x18137e43f: mov ecx, r10d
    rcx = t127;

    // 0x18137e442: and cl, bl
    rcx = t135;

    // 0x18137e444: xor r9, rdi
    r9 = t136;

    // 0x18137e459: sete sil
    rsi = t137;

    // 0x18137e460: movzx edx, cl
    rdx = t138;

    // 0x18137e463: and edx, esi
    rdx = t139;

    // 0x18137e465: or rdx, rax
    rdx = t140;

    // 0x18137e468: imul rdx, r14
    rdx = t141;

    // 0x18137e46c: mov rax, qword ptr [rbp - 0x10]
    rax = v2877;

    // 0x18137e476: mov r9, rax
    r9 = v5873;

    // 0x18137e483: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3942;

    // 0x18137e48a: xor rsi, rax
    rsi = v5883;

    // 0x18137e491: mov rcx, rsi
    rcx = v5894;

    // 0x18137e498: mov r8, rsi
    r8 = v5894;

    // 0x18137e4af: add r10, rdx
    r10 = t142;

    // 0x18137e4c3: mov r11, qword ptr [rbp - 0x98]
    r11 = v3445;

    // 0x18137e4ca: mov rsi, r11
    rsi = v5954;

    // 0x18137e4cd: xor rsi, rdx
    rsi = v5952;

    // 0x18137e4d4: mov rcx, rsi
    rcx = v5965;

    // 0x18137e4db: mov rax, rsi
    rax = v5965;

    // 0x18137e4e9: mov r9, r8
    r9 = v5994;

    // 0x18137e504: mov rsi, r11
    rsi = v5954;

    // 0x18137e507: mov rbx, r11
    rbx = v5954;

    // 0x18137e50a: xor rsi, rdx
    rsi = v6025;

    // 0x18137e511: mov rcx, rsi
    rcx = v6038;

    // 0x18137e518: mov r8, rsi
    r8 = v6038;

    // 0x18137e53a: imul rdx, qword ptr [rbp - 0x80]
    rdx = v6084;

    // 0x18137e56e: mov r8, rbx
    r8 = v6029;

    // 0x18137e571: mov r12, rbx
    r12 = v6029;

    // 0x18137e574: xor r8, rsi
    r8 = v6139;

    // 0x18137e57b: mov rcx, r8
    rcx = v6152;

    // 0x18137e582: mov r9, r8
    r9 = v6152;

    // 0x18137e5b7: mov rbx, rsi
    rbx = v6236;

    // 0x18137e5cb: mov r8, r12
    r8 = v6143;

    // 0x18137e5ce: xor r8, rsi
    r8 = v6251;

    // 0x18137e5d5: mov rcx, r8
    rcx = v6262;

    // 0x18137e5dc: mov r9, r8
    r9 = v6262;

    // 0x18137e624: mov r8, r12
    r8 = v6143;

    // 0x18137e627: xor r8, rsi
    r8 = v6364;

    // 0x18137e62e: mov rcx, r8
    rcx = v6375;

    // 0x18137e635: mov r9, r8
    r9 = v6375;

    // 0x18137e650: mov rax, r9
    rax = v6415;

    // 0x18137e671: add r13, rdx
    r13 = v6092;

    // 0x18137e67e: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3073;

    // 0x18137e685: mov rdx, r9
    rdx = v6487;

    // 0x18137e688: xor rdx, rbx
    rdx = v6485;

    // 0x18137e68f: mov rcx, rdx
    rcx = v6498;

    // 0x18137e696: mov rax, rdx
    rax = v6498;

    // 0x18137e6ad: mov rsi, r9
    rsi = v6487;

    // 0x18137e6b0: mov r11, r9
    r11 = v6487;

    // 0x18137e6b3: xor rsi, rdx
    rsi = v6534;

    // 0x18137e6ba: mov rcx, rsi
    rcx = v6547;

    // 0x18137e6c1: mov r9, rsi
    r9 = v6547;

    // 0x18137e6d5: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3527;

    // 0x18137e71a: mov r9, r11
    r9 = v6538;

    // 0x18137e71d: mov rsi, r11
    rsi = v6538;

    // 0x18137e720: xor r9, rdx
    r9 = v6650;

    // 0x18137e727: mov rcx, r9
    rcx = v6663;

    // 0x18137e72e: mov r11, r9
    r11 = v6663;

    // 0x18137e764: mov r9, rsi
    r9 = v6654;

    // 0x18137e767: xor r9, rbx
    r9 = v6736;

    // 0x18137e76e: mov rcx, r9
    rcx = v6747;

    // 0x18137e775: mov r11, r9
    r11 = v6747;

    // 0x18137e7b6: xor rsi, rdx
    rsi = v6838;

    // 0x18137e7bd: mov rcx, rsi
    rcx = v6847;

    // 0x18137e7c4: mov r11, rsi
    r11 = v6847;

    // 0x18137e7df: mov rax, r11
    rax = v6887;

    // 0x18137e7ec: sub rax, r8
    rax = v6907;

    // 0x18137e806: mov r14, r12
    r14 = v6143;

    // 0x18137e809: xor r14, r11
    r14 = v6944;

    // 0x18137e810: mov rcx, r14
    rcx = v6955;

    // 0x18137e817: mov r9, r14
    r9 = v6955;

    // 0x18137e83a: lea rcx, [rax + r13]
    rcx = v6477;

    // 0x18137e85c: mov r14, r12
    r14 = v6143;

    // 0x18137e85f: xor r14, rbx
    r14 = v7044;

    // 0x18137e866: mov rcx, r14
    rcx = v7055;

    // 0x18137e86d: mov r11, r14
    r11 = v7055;

    // 0x18137e88b: mov r14, r12
    r14 = v6143;

    // 0x18137e88e: mov rsi, r12
    rsi = v6143;

    // 0x18137e891: xor r14, rbx
    r14 = v7102;

    // 0x18137e898: mov rcx, r14
    rcx = v7115;

    // 0x18137e89f: mov r15, r14
    r15 = v7115;

    // 0x18137e8cd: mov r12, qword ptr [rbp - 0x78]
    r12 = v2875;

    // 0x18137e8f3: mov r14, rsi
    r14 = v7106;

    // 0x18137e8f6: xor r14, r11
    r14 = v7217;

    // 0x18137e8fd: mov rcx, r14
    rcx = v7228;

    // 0x18137e904: mov r15, r14
    r15 = v7228;

    // 0x18137e92f: movzx ecx, word ptr [r10 + rcx]
    rcx = t143;

    // 0x18137e94b: mov r14, r10
    r14 = v7315;

    // 0x18137e952: mov r10, rsi
    r10 = v7106;

    // 0x18137e95f: xor r10, rsi
    r10 = v7337;

    // 0x18137e966: mov rcx, r10
    rcx = v7346;

    // 0x18137e96d: mov r11, r10
    r11 = v7346;

    // 0x18137e988: mov r8, r11
    r8 = v7386;

    // 0x18137e98e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v6619;

    // 0x18137e995: sub r8, rsi
    r8 = v7406;

    // 0x18137e998: sub r8, rdx
    r8 = v7416;

    // 0x18137e99b: sub r8, rax
    r8 = v7424;

    // 0x18137e9a8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3155;

    // 0x18137e9ac: xor rbx, r10
    rbx = t144;

    // 0x18137e9af: imul rbx, r10
    rbx = t145;

    // 0x18137e9b3: mov rcx, rbx
    rcx = v7451;

    // 0x18137e9b6: shr rcx, 0x3c
    rcx = t146;

    // 0x18137e9ba: mov r11, rbx
    r11 = v7451;

    // 0x18137e9bd: shr r11, 0x20
    r11 = t147;

    // 0x18137e9c1: shr r11, cl
    r11 = t148;

    // 0x18137e9d1: xor r11, rbx
    r11 = t149;

    // 0x18137e9d4: imul r11, r10
    r11 = t150;

    // 0x18137e9d8: xor r11, qword ptr [rbp - 0x58]
    r11 = t151;

    // 0x18137e9e0: mov r15, r11
    r15 = v7501;

    // 0x18137e9ea: sub r15, r13
    r15 = t152;

    // 0x18137e9ed: sub r15, rsi
    r15 = v7525;

    // 0x18137e9f0: mov r14, rsi
    r14 = v7414;

    // 0x18137e9f3: sub r15, rdx
    r15 = v7533;

    // 0x18137e9f6: sub r15, rax
    r15 = v7543;

    // 0x18137e9f9: sub r15, r9
    r15 = v7551;

    // 0x18137ea06: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5518;

    // 0x18137ea0d: xor rsi, r8
    rsi = t153;

    // 0x18137ea10: imul rsi, r8
    rsi = t154;

    // 0x18137ea14: mov rcx, rsi
    rcx = v7578;

    // 0x18137ea17: shr rcx, 0x3c
    rcx = t155;

    // 0x18137ea1b: mov r10, rsi
    r10 = v7578;

    // 0x18137ea1e: shr r10, 0x20
    r10 = t156;

    // 0x18137ea22: shr r10, cl
    r10 = t157;

    // 0x18137ea2f: add rbx, r15
    rbx = t158;

    // 0x18137ea32: xor r10, rsi
    r10 = t159;

    // 0x18137ea35: imul r10, r8
    r10 = t160;

    // 0x18137ea39: xor r10, rdi
    r10 = t161;

    // 0x18137ea3c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5412;

    // 0x18137ea45: mov r12, rcx
    r12 = v7637;

    // 0x18137ea4b: mov ecx, dword ptr [rbp - 0x70]
    rcx = t162;

    // 0x18137ea4e: mov r15d, ecx
    r15 = t162;

    // 0x18137ea51: and r15d, dword ptr [rbp - 0x60]
    r15 = t163;

    // 0x18137ea55: mov r8, qword ptr [rbp - 0x48]
    r8 = v2794;

    // 0x18137ea6b: add r10, r11
    r10 = t164;

    // 0x18137ea75: mov rcx, r10
    rcx = v7698;

    // 0x18137ea78: sub rcx, r13
    rcx = t165;

    // 0x18137ea7b: sub rcx, r14
    rcx = v7719;

    // 0x18137ea7e: sub rcx, rdx
    rcx = v7727;

    // 0x18137ea85: sub rcx, rax
    rcx = v7735;

    // 0x18137ea88: sub rcx, r9
    rcx = v7747;

    // 0x18137ea8b: sub rcx, rbx
    rcx = v7755;

    // 0x18137ea98: add rdx, rcx
    rdx = t166;

    // 0x18137eaa2: add r13, qword ptr [rbp - 0x120]
    r13 = v7781;

    // 0x18137eaa9: add r13, rax
    r13 = v7789;

    // 0x18137eaac: add r13, r9
    r13 = v7797;

    // 0x18137eaaf: add r13, rbx
    r13 = v7805;

    // 0x18137eac3: add r13, rdx
    r13 = v7827;

    // 0x18137eacd: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3140;

    // 0x18137eadb: movzx eax, byte ptr [rbp - 1]
    rax = t167;

    // 0x18137eadf: or rax, rcx
    rax = v7865;

    // 0x18137eaec: imul rcx, rax
    rcx = t168;

    // 0x18137eafa: mov r11, qword ptr [rbp - 0x118]
    r11 = v7296;

    // 0x18137eb01: imul rax, r11
    rax = t169;

    // 0x18137eb05: mov rdx, qword ptr [rbp - 0x180]
    rdx = v2970;

    // 0x18137eb0c: sub rax, rdx
    rax = t170;

    // 0x18137eb13: sub rcx, rdx
    rcx = t171;

    // 0x18137eb16: add rdx, rax
    rdx = v7888;

    // 0x18137eb19: sub rcx, rax
    rcx = v7902;

    // 0x18137eb20: add rcx, rdx
    rcx = v7910;

    // 0x18137eb23: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x18137eb31: mov r13, rax
    r13 = v7938;

    // 0x18137eb3e: mov rax, r8
    rax = v7668;

    // 0x18137eb51: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3008;

    // 0x18137eb58: add rcx, rdx
    rcx = v7985;

    // 0x18137eb5b: mov r8, qword ptr [rbp - 0x10]
    r8 = v6455;

    // 0x18137eb5f: or r8, qword ptr [rbp - 0x18]
    r8 = v6591;

    // 0x18137eb63: mov rsi, r8
    rsi = v7997;

    // 0x18137eb66: or rsi, qword ptr [rbp - 0x20]
    rsi = v6986;

    // 0x18137eb6a: or rsi, qword ptr [rbp - 0x80]
    rsi = v4549;

    // 0x18137eb6e: imul rsi, rcx
    rsi = v7987;

    // 0x18137eb7a: mov r10, qword ptr [rbp - 0x140]
    r10 = v4881;

    // 0x18137eb81: mov eax, r10d
    rax = t172;

    // 0x18137eb84: shr eax, cl
    rax = t173;

    // 0x18137eb90: imul rcx, rax
    rcx = t174;

    // 0x18137eb9e: imul r9, rax
    r9 = t175;

    // 0x18137ebac: imul rbx, r11
    rbx = t176;

    // 0x18137ebb0: add rcx, rdx
    rcx = v8056;

    // 0x18137ebb3: add r9, rdx
    r9 = v8062;

    // 0x18137ebb6: add rbx, rdx
    rbx = v8068;

    // 0x18137ebb9: add rdx, r10
    rdx = v8041;

    // 0x18137ebbc: sub rcx, rsi
    rcx = t177;

    // 0x18137ebbf: sub r9, rsi
    r9 = t178;

    // 0x18137ebc2: sub rbx, rsi
    rbx = t179;

    // 0x18137ebc5: sub rdx, rsi
    rdx = t180;

    // 0x18137ebc8: add rsi, rdi
    rsi = t181;

    // 0x18137ebcb: mov r10, qword ptr [rbp - 0x50]
    r10 = v7191;

    // 0x18137ebd3: sub r9, rcx
    r9 = v8112;

    // 0x18137ebd6: sub rbx, rcx
    rbx = v8120;

    // 0x18137ebd9: sub rdx, rcx
    rdx = v8128;

    // 0x18137ebdc: add rsi, rcx
    rsi = v8136;

    // 0x18137ebdf: mov r14, qword ptr [rbp - 0x38]
    r14 = v7315;

    // 0x18137ebe7: sub rbx, r9
    rbx = v8158;

    // 0x18137ebea: sub rdx, r9
    rdx = v8166;

    // 0x18137ebed: add rsi, r9
    rsi = v8174;

    // 0x18137ebf4: sub rdx, rbx
    rdx = v8196;

    // 0x18137ebf7: add rsi, rbx
    rsi = v8204;

    // 0x18137ec04: add rax, rsi
    rax = t182;

    // 0x18137ec0b: add rax, rdx
    rax = v8234;

    // 0x18137ec1c: mov r11, qword ptr [rbp - 0x188]
    r11 = v3021;

    // 0x18137ec23: imul rax, r11
    rax = t183;

    // 0x18137ec31: add rdx, rax
    rdx = t184;

    // 0x18137ec3e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3155;

    // 0x18137ec42: mov rdi, rbx
    rdi = v8285;

    // 0x18137ec45: xor rdi, rax
    rdi = t185;

    // 0x18137ec48: imul rdi, rax
    rdi = t186;

    // 0x18137ec4c: mov rcx, rdi
    rcx = v8296;

    // 0x18137ec4f: shr rcx, 0x3c
    rcx = t187;

    // 0x18137ec53: mov rsi, rdi
    rsi = v8296;

    // 0x18137ec56: shr rsi, 0x20
    rsi = t188;

    // 0x18137ec5a: shr rsi, cl
    rsi = t189;

    // 0x18137ec5d: xor rsi, rdi
    rsi = t190;

    // 0x18137ec6a: xor rbx, rdi
    rbx = t191;

    // 0x18137ec6d: imul rbx, rdi
    rbx = t192;

    // 0x18137ec71: mov rcx, rbx
    rcx = v8341;

    // 0x18137ec74: shr rcx, 0x3c
    rcx = t193;

    // 0x18137ec78: mov r9, rbx
    r9 = v8341;

    // 0x18137ec7b: shr r9, 0x20
    r9 = t194;

    // 0x18137ec7f: shr r9, cl
    r9 = t195;

    // 0x18137ec82: imul rsi, rax
    rsi = t196;

    // 0x18137ec86: xor r9, rbx
    r9 = t197;

    // 0x18137ec89: imul r9, rdi
    r9 = t198;

    // 0x18137ec8d: xor r9, rsi
    r9 = t199;

    // 0x18137ec9a: xor rax, r9
    rax = t200;

    // 0x18137eca7: imul rcx, rax
    rcx = t201;

    // 0x18137ecb5: imul rax, r11
    rax = t202;

    // 0x18137ecb9: add rcx, rax
    rcx = t203;

    // 0x18137ecca: add rax, r11
    rax = v8267;

    // 0x18137ecdb: add rdx, rsi
    rdx = v8275;

    // 0x18137ece2: sub rsi, rdx
    rsi = v8437;

    // 0x18137ece5: add rcx, rsi
    rcx = v8413;

    // 0x18137ece8: sub rsi, r11
    rsi = t204;

    // 0x18137ecf5: add rdi, rsi
    rdi = t205;

    // 0x18137ed00: sub rcx, rdi
    rcx = v8461;

    // 0x18137ed0d: add rsi, rcx
    rsi = t206;

    // 0x18137ed10: add rdx, rax
    rdx = v8427;

    // 0x18137ed13: add rdx, rdi
    rdx = v8520;

    // 0x18137ed1e: add rdx, rsi
    rdx = v8528;

    // 0x18137ed28: mov rax, qword ptr [rbp - 0x190]
    rax = v3034;

    // 0x18137ed2f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3445;

    // 0x18137ed36: sub rcx, rax
    rcx = t207;

    // 0x18137ed39: or r15, r12
    r15 = v7646;

    // 0x18137ed44: add rcx, rax
    rcx = v8570;

    // 0x18137ed58: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3942;

    // 0x18137ed5f: mov rsi, rdx
    rsi = v8625;

    // 0x18137ed62: xor rsi, rax
    rsi = v8623;

    // 0x18137ed69: mov rcx, rsi
    rcx = v8636;

    // 0x18137ed70: mov rdi, rsi
    rdi = v8636;

    // 0x18137ed8b: xor rdx, rax
    rdx = v8676;

    // 0x18137ed92: mov rcx, rdx
    rcx = v8685;

    // 0x18137ed99: mov r14, rdx
    r14 = v8685;

    // 0x18137ede0: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3047;

    // 0x18137edff: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4203;

    // 0x18137ee10: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6455;

    // 0x18137ee14: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4083;

    // 0x18137ee1b: or rbx, rcx
    rbx = v8794;

    // 0x18137ee22: or rbx, r12
    rbx = v8803;

    // 0x18137ee29: sub rax, rbx
    rax = v8757;

    // 0x18137ee2c: add rdi, rax
    rdi = v8816;

    // 0x18137ee2f: or r8, rcx
    r8 = v8794;

    // 0x18137ee32: or r8, r12
    r8 = v8803;

    // 0x18137ee5a: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3060;

    // 0x18137ee61: imul rcx, rax
    rcx = t208;

    // 0x18137ee6f: add rax, rdx
    rax = t209;

    // 0x18137ee72: add rax, r12
    rax = t210;

    // 0x18137ee7c: sub rcx, r8
    rcx = v8865;

    // 0x18137ee7f: add r12, rcx
    r12 = t211;

    // 0x18137ee82: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6591;

    // 0x18137ee8a: mov rcx, r10
    rcx = v8144;

    // 0x18137ee8d: or rcx, qword ptr [rbp - 0x38]
    rcx = v7315;

    // 0x18137ee91: or rcx, r15
    rcx = v8582;

    // 0x18137ee94: mov r15, qword ptr [rbp - 0x20]
    r15 = v6986;

    // 0x18137ee9c: sub rax, r8
    rax = v8879;

    // 0x18137ee9f: sub rax, r12
    rax = v8943;

    // 0x18137eea6: or rcx, r15
    rcx = v8937;

    // 0x18137eea9: sub r9, rbx
    r9 = v8765;

    // 0x18137eeac: sub r9, rdi
    r9 = v8970;

    // 0x18137eeb3: add rbx, r11
    rbx = v8743;

    // 0x18137eeb6: add rbx, rdi
    rbx = v8990;

    // 0x18137eec6: add rcx, r9
    rcx = v8986;

    // 0x18137eec9: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2673;

    // 0x18137eee5: add r8, rcx
    r8 = v9039;

    // 0x18137eee8: add r8, r12
    r8 = v9043;

    // 0x18137eef8: add rcx, rax
    rcx = v9061;

    // 0x18137ef02: mov r13, rdx
    r13 = v9024;

    // 0x18137ef0f: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3073;

    // 0x18137ef16: lea rdi, [r11 + r8]
    rdi = v9090;

    // 0x18137ef1a: imul rdi, qword ptr [rbp - 0x80]
    rdi = v9094;

    // 0x18137ef31: mov rax, rsi
    rax = v8915;

    // 0x18137ef34: or rax, r10
    rax = v8144;

    // 0x18137ef37: or rax, r15
    rax = v8937;

    // 0x18137ef3a: mov r15, qword ptr [rbp - 0x38]
    r15 = v7315;

    // 0x18137ef3e: mov rdx, r15
    rdx = v9130;

    // 0x18137ef41: or rdx, rax
    rdx = v9123;

    // 0x18137ef4b: sub r9, rcx
    r9 = v9149;

    // 0x18137ef6e: add rbx, r8
    rbx = v9141;

    // 0x18137ef71: add r12, r8
    r12 = v9141;

    // 0x18137ef74: sub rbx, rcx
    rbx = v9175;

    // 0x18137ef77: sub r12, rcx
    r12 = v9183;

    // 0x18137ef7a: add rcx, rdi
    rcx = v9096;

    // 0x18137ef7d: sub rbx, r9
    rbx = v9191;

    // 0x18137ef80: sub r12, r9
    r12 = v9199;

    // 0x18137ef83: add rcx, r9
    rcx = v9207;

    // 0x18137ef8b: sub r12, rbx
    r12 = v9223;

    // 0x18137ef8e: add rcx, rbx
    rcx = v9231;

    // 0x18137efa3: add rdx, r12
    rdx = v9269;

    // 0x18137efad: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6340;

    // 0x18137efb1: or rcx, rax
    rcx = v9292;

    // 0x18137efbb: or rcx, qword ptr [rbp - 0x158]
    rcx = v9301;

    // 0x18137efc2: or rcx, r15
    rcx = v9308;

    // 0x18137efc5: or rcx, qword ptr [rbp - 0x40]
    rcx = v9315;

    // 0x18137efd7: imul rax, rcx
    rax = v9340;

    // 0x18137efff: mov rax, rdi
    rax = v9358;

    // 0x18137f005: mov r9, rax
    r9 = v9369;

    // 0x18137f008: imul rbx, qword ptr [rbp - 0x1a8]
    rbx = v3086;

    // 0x18137f046: mov rax, rdi
    rax = v9358;

    // 0x18137f080: add rdx, rcx
    rdx = v9439;

    // 0x18137f097: mov rdi, qword ptr [rbp - 0x160]
    rdi = v6236;

    // 0x18137f0a0: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4203;

    // 0x18137f0a7: or rsi, rdi
    rsi = v9492;

    // 0x18137f0aa: mov rax, qword ptr [rbp - 0xf0]
    rax = v4307;

    // 0x18137f0b1: or rax, qword ptr [rbp - 0xe8]
    rax = v4083;

    // 0x18137f0b8: or rax, rsi
    rax = v9501;

    // 0x18137f0c2: mov rdi, rax
    rdi = v9528;

    // 0x18137f0c5: mov rsi, rdx
    rsi = v9529;

    // 0x18137f0c8: or rsi, r8
    rsi = v9524;

    // 0x18137f0cb: mov r8, qword ptr [rbp - 0x48]
    r8 = v2794;

    // 0x18137f0d3: mov rax, qword ptr [rbp - 0x78]
    rax = v2875;

    // 0x18137f0d7: mov r11b, byte ptr [rbp - 4]
    r11 = t212;

    // 0x18137f0e1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3527;

    // 0x18137f10a: mov eax, dword ptr [rbp - 0x90]
    rax = t213;

    // 0x18137f110: and al, byte ptr [rbp - 5]
    rax = t214;

    // 0x18137f113: movzx edx, al
    rdx = t215;

    // 0x18137f11c: mov edx, dword ptr [rbp - 0x68]
    rdx = t216;

    // 0x18137f11f: and edx, dword ptr [rbp - 0x60]
    rdx = t217;

    // 0x18137f122: mov r8d, dword ptr [rbp - 0x70]
    r8 = t218;

    // 0x18137f134: add rcx, qword ptr [rbp - 0x1b0]
    rcx = v3112;

    // 0x18137f142: sub rcx, rdi
    rcx = v9695;

    // 0x18137f145: sbb r13, rsi
    r13 = v9703;

    // 0x18137f14f: add rdx, r13
    rdx = v9727;

    // 0x18137f152: add r9, rdi
    r9 = v9374;

    // 0x18137f155: adc rsi, r12
    rsi = v9396;

    // 0x18137f158: add r9, rax
    r9 = v9744;

    // 0x18137f15b: adc rsi, rdx
    rsi = v9752;

    // 0x18137f178: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x18137f1a1: imul rax, qword ptr [rbp - 0x28]
    rax = v9831;

    // 0x18137f1d4: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4549;

    // 0x18137f1d8: imul rcx, rbx
    rcx = v9864;

    // 0x18137f1dc: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6415;

    // 0x18137f1f8: add rax, rcx
    rax = v9874;

    // 0x18137f20d: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6887;

    // 0x18137f217: sub rcx, rsi
    rcx = v9926;

    // 0x18137f227: mov r11, qword ptr [rbp - 0x20]
    r11 = v6986;

    // 0x18137f23d: sub rdx, rcx
    rdx = v9960;

    // 0x18137f243: mov r13, qword ptr [rbp - 0x50]
    r13 = v7191;

    // 0x18137f24b: mov r8, qword ptr [rbp - 0x138]
    r8 = v7386;

    // 0x18137f255: sub r8, rsi
    r8 = v9986;

    // 0x18137f258: sub r8, rdi
    r8 = v9994;

    // 0x18137f25b: sub r8, rdx
    r8 = v10002;

    // 0x18137f26f: mov r8, qword ptr [rbp - 0x130]
    r8 = v7501;

    // 0x18137f276: sub r8, rax
    r8 = t219;

    // 0x18137f279: sub r8, rsi
    r8 = v10034;

    // 0x18137f27c: sub r8, rdi
    r8 = v10042;

    // 0x18137f27f: sub r8, rdx
    r8 = v10050;

    // 0x18137f282: sub r8, r9
    r8 = v10058;

    // 0x18137f285: mov r10, r8
    r10 = v10066;

    // 0x18137f292: add r8, r10
    r8 = t220;

    // 0x18137f295: mov r10, qword ptr [rbp - 0x128]
    r10 = v7698;

    // 0x18137f29c: sub r10, rax
    r10 = t221;

    // 0x18137f29f: sub r10, rsi
    r10 = v10088;

    // 0x18137f2a2: sub r10, rdi
    r10 = v10096;

    // 0x18137f2a5: mov r15, qword ptr [rbp - 0x30]
    r15 = v7646;

    // 0x18137f2ad: sub r10, rdx
    r10 = v10104;

    // 0x18137f2b0: sub r10, r9
    r10 = v10118;

    // 0x18137f2b3: sub r10, r8
    r10 = v10126;

    // 0x18137f2c0: add rsi, r10
    rsi = t222;

    // 0x18137f2ca: add rax, rcx
    rax = v10152;

    // 0x18137f2cd: add rax, rdx
    rax = v10160;

    // 0x18137f2d0: add rax, r9
    rax = v10168;

    // 0x18137f2d3: add rax, r8
    rax = v10176;

    // 0x18137f2e3: mov r14, qword ptr [rbp - 0x58]
    r14 = v7691;

    // 0x18137f2eb: add rcx, rsi
    rcx = v10194;

    // 0x18137f300: imul rax, rbx
    rax = v10227;

    // 0x18137f30e: imul rcx, rbx
    rcx = v10233;

    // 0x18137f324: sub rcx, rdx
    rcx = v10235;

    // 0x18137f339: sub rcx, rsi
    rcx = v10253;

    // 0x18137f34e: sub rcx, rdi
    rcx = v10275;

    // 0x18137f369: sub rcx, r8
    rcx = v10291;

    // 0x18137f37e: sub rcx, r9
    rcx = v10321;

    // 0x18137f392: sub rcx, r11
    rcx = v10343;

    // 0x18137f3a3: add rax, rdx
    rax = v10385;

    // 0x18137f3a6: add rax, rsi
    rax = v10393;

    // 0x18137f3a9: add rax, rdi
    rax = v10401;

    // 0x18137f3ac: add rax, r8
    rax = v10409;

    // 0x18137f3af: add rax, r9
    rax = v10417;

    // 0x18137f3b2: add rax, r11
    rax = v10425;

    // 0x18137f3b5: add rax, rcx
    rax = v10433;

    // 0x18137f3d3: pop rbp
    rbp = v2057;

    // 0x180ea655a: mov rbp, rsp
    rbp = v10480;

    // 0x180ea6564: mov rax, qword ptr [r12]
    rax = v7835;

    // 0x180ea656c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180ea6578: mov r8, qword ptr [r12 + 0x198]
    r8 = v10208;

    // 0x180ea65bb: mov rdx, rcx
    rdx = v10580;

    // 0x180ea65be: mov r14, rcx
    r14 = v10580;

    // 0x180ea65d5: mov rbx, rsi
    rbx = v10570;

    // 0x180ea65ef: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x180ea6604: mov rdi, r9
    rdi = v10640;

    // 0x180ea6607: mov r11, r9
    r11 = v10640;

    // 0x180ea660e: sub rdi, rax
    rdi = t223;

    // 0x180ea6611: add rdi, rdx
    rdi = t224;

    // 0x180ea6614: sub rdi, rcx
    rdi = v10674;

    // 0x180ea6621: add rdx, rdi
    rdx = t225;

    // 0x180ea6624: mov rdi, qword ptr [r12 + 0x38]
    rdi = v7930;

    // 0x180ea6630: add rcx, rax
    rcx = v10572;

    // 0x180ea6633: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180ea6643: mov rdi, rsi
    rdi = v10638;

    // 0x180ea664a: add rcx, rdx
    rcx = v10713;

    // 0x180ea664d: mov rax, qword ptr [r12 + 0x78]
    rax = v8246;

    // 0x180ea6662: mov rax, qword ptr [r12 + 0x80]
    rax = v8551;

    // 0x180ea666e: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180ea667a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180ea6689: mov rax, qword ptr [r12 + 0xf8]
    rax = v9016;

    // 0x180ea6698: mov rax, qword ptr [r12 + 0x120]
    rax = v9069;

    // 0x180ea66a7: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180ea66b6: mov r13, qword ptr [r12 + 0x170]
    r13 = v9273;

    // 0x180ea66be: mov rax, qword ptr [r12 + 0x188]
    rax = v9788;

    // 0x180ea66cd: mov rax, qword ptr [r12 + 0x180]
    rax = v9778;

    // 0x180ea66fa: mov rdx, rcx
    rdx = v10882;

    // 0x180ea66fd: mov r10, rcx
    r10 = v10882;

    // 0x180ea6721: or r9, rax
    r9 = v10897;

    // 0x180ea6726: mov rax, r10
    rax = v10906;

    // 0x180ea674c: or r9, rax
    r9 = v11034;

    // 0x180ea674f: mov r10, r14
    r10 = v10584;

    // 0x180ea6766: add rax, r11
    rax = t226;

    // 0x180ea6769: sub rax, r9
    rax = t227;

    // 0x180ea676c: sub rax, r10
    rax = v11079;

    // 0x180ea6779: mov r14, r13
    r14 = v10852;

    // 0x180ea677c: xor r14, rdx
    r14 = v11095;

    // 0x180ea6783: mov rcx, r14
    rcx = v11106;

    // 0x180ea678a: mov r15, r14
    r15 = v11106;

    // 0x180ea679e: add r11, rax
    r11 = t228;

    // 0x180ea67b2: mov rsi, r13
    rsi = v10852;

    // 0x180ea67b5: xor rsi, rax
    rsi = v11156;

    // 0x180ea67bc: mov rcx, rsi
    rcx = v11167;

    // 0x180ea67c3: mov rdx, rsi
    rdx = v11167;

    // 0x180ea6832: mov r12, r13
    r12 = v10852;

    // 0x180ea6839: mov rdx, r13
    rdx = v10852;

    // 0x180ea683c: xor rdx, rsi
    rdx = v11314;

    // 0x180ea6843: mov rcx, rdx
    rcx = v11338;

    // 0x180ea684a: mov rax, rdx
    rax = v11338;

    // 0x180ea6883: mov rdx, r12
    rdx = v11316;

    // 0x180ea6886: xor rdx, rax
    rdx = v11415;

    // 0x180ea688d: mov rcx, rdx
    rcx = v11426;

    // 0x180ea6894: mov rsi, rdx
    rsi = v11426;

    // 0x180ea68b8: lea rax, [r10 + r9]
    rax = v11041;

    // 0x180ea68ca: imul rbx, r13
    rbx = v11273;

    // 0x180ea68f1: mov rdi, rdx
    rdi = v11545;

    // 0x180ea6906: mov rcx, r12
    rcx = v11562;

    // 0x180ea690c: mov rax, rcx
    rax = v11566;

    // 0x180ea690f: mov r10, rcx
    r10 = v11566;

    // 0x180ea6922: imul rax, rcx
    rax = v11578;

    // 0x180ea6937: mov r11, qword ptr [rbp - 0x18]
    r11 = v10515;

    // 0x180ea693b: mov rax, r11
    rax = v11631;

    // 0x180ea6972: imul rsi, r13
    rsi = v11653;

    // 0x180ea6976: mov rdx, r10
    rdx = v11576;

    // 0x180ea697f: imul rdx, rcx
    rdx = v11697;

    // 0x180ea69a4: imul rsi, r13
    rsi = v11747;

    // 0x180ea69ab: imul r10, rcx
    r10 = v11759;

    // 0x180ea6a06: imul rax, r13
    rax = v11850;

    // 0x180ea6a17: mov r8, qword ptr [rbp - 0x58]
    r8 = v10852;

    // 0x180ea6a30: mov rdx, rsi
    rdx = v11901;

    // 0x180ea6a3d: mov r14, qword ptr [rbp - 0x70]
    r14 = v10570;

    // 0x180ea6a45: mov rcx, rsi
    rcx = v11901;

    // 0x180ea6a59: add rbx, rcx
    rbx = v11967;

    // 0x180ea6a5c: sub rbx, rax
    rbx = v11982;

    // 0x180ea6a63: add rbx, rax
    rbx = v11938;

    // 0x180ea6a70: imul rax, qword ptr [rbp - 0x80]
    rax = t229;

    // 0x180ea6a7c: sub rax, r11
    rax = t230;

    // 0x180ea6a7f: sub rax, qword ptr [rbp - 0x30]
    rax = t231;

    // 0x180ea6a8d: add rcx, rax
    rcx = t232;

    // 0x180ea6a94: mov r9, rcx
    r9 = v12053;

    // 0x180ea6a97: mov r12, rdi
    r12 = v11547;

    // 0x180ea6aa4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v10774;

    // 0x180ea6aa8: mov rdx, rdi
    rdx = v12063;

    // 0x180ea6aab: xor rdx, rax
    rdx = t233;

    // 0x180ea6aae: imul rdx, rax
    rdx = t234;

    // 0x180ea6ab2: mov rcx, rdx
    rcx = v12074;

    // 0x180ea6ab5: shr rcx, 0x3c
    rcx = t235;

    // 0x180ea6ab9: mov rsi, rdx
    rsi = v12074;

    // 0x180ea6abc: shr rsi, 0x20
    rsi = t236;

    // 0x180ea6ac0: shr rsi, cl
    rsi = t237;

    // 0x180ea6ac3: add r9, qword ptr [rbp - 0x38]
    r9 = v11252;

    // 0x180ea6ace: xor rsi, rdx
    rsi = t238;

    // 0x180ea6ad1: imul rsi, rax
    rsi = t239;

    // 0x180ea6adf: mov rdx, rdi
    rdx = v12063;

    // 0x180ea6ae2: mov r11, rdi
    r11 = v12063;

    // 0x180ea6ae5: xor rdx, rax
    rdx = t240;

    // 0x180ea6ae8: imul rdx, rax
    rdx = t241;

    // 0x180ea6aec: mov rcx, rdx
    rcx = v12146;

    // 0x180ea6aef: shr rcx, 0x3c
    rcx = t242;

    // 0x180ea6af3: mov rdi, rdx
    rdi = v12146;

    // 0x180ea6af6: shr rdi, 0x20
    rdi = t243;

    // 0x180ea6afa: shr rdi, cl
    rdi = t244;

    // 0x180ea6afd: xor rdi, rdx
    rdi = t245;

    // 0x180ea6b0a: mov r10, r11
    r10 = v12137;

    // 0x180ea6b0d: xor r10, r9
    r10 = t246;

    // 0x180ea6b10: imul r10, r9
    r10 = t247;

    // 0x180ea6b14: mov rcx, r10
    rcx = v12193;

    // 0x180ea6b17: shr rcx, 0x3c
    rcx = t248;

    // 0x180ea6b1b: mov rdx, r10
    rdx = v12193;

    // 0x180ea6b1e: shr rdx, 0x20
    rdx = t249;

    // 0x180ea6b22: shr rdx, cl
    rdx = t250;

    // 0x180ea6b25: imul rdi, rax
    rdi = t251;

    // 0x180ea6b29: xor rdx, r10
    rdx = t252;

    // 0x180ea6b2c: imul rdx, r9
    rdx = t253;

    // 0x180ea6b30: xor rdx, rsi
    rdx = t254;

    // 0x180ea6b3d: mov r9, r11
    r9 = v12137;

    // 0x180ea6b40: xor r9, rax
    r9 = t255;

    // 0x180ea6b43: imul r9, rax
    r9 = t256;

    // 0x180ea6b47: mov rcx, r9
    rcx = v12255;

    // 0x180ea6b4a: shr rcx, 0x3c
    rcx = t257;

    // 0x180ea6b4e: mov r10, r9
    r10 = v12255;

    // 0x180ea6b51: shr r10, 0x20
    r10 = t258;

    // 0x180ea6b55: shr r10, cl
    r10 = t259;

    // 0x180ea6b62: xor rcx, rdx
    rcx = t260;

    // 0x180ea6b65: xor r10, r9
    r10 = t261;

    // 0x180ea6b68: imul r10, rax
    r10 = t262;

    // 0x180ea6b6c: xor r10, rsi
    r10 = t263;

    // 0x180ea6b79: xor r9, r10
    r9 = t264;

    // 0x180ea6b7c: lea rax, [rbx + rbp]
    rax = v10492;

    // 0x180ea6b95: xor rdi, rsi
    rdi = t265;

    // 0x180ea6ba9: add rax, rdi
    rax = t266;

    // 0x180ea6bae: or r9, rcx
    r9 = t267;

    // 0x180ea6bb1: sete dl
    rdx = t268;

    // 0x180ea6bbe: mov r10, r11
    r10 = v12137;

    // 0x180ea6bc1: xor r10, r9
    r10 = t269;

    // 0x180ea6bc4: imul r10, r9
    r10 = t270;

    // 0x180ea6bc8: mov rcx, r10
    rcx = v12408;

    // 0x180ea6bcb: shr rcx, 0x3c
    rcx = t271;

    // 0x180ea6bcf: mov r11, r10
    r11 = v12408;

    // 0x180ea6bd2: shr r11, 0x20
    r11 = t272;

    // 0x180ea6bd6: shr r11, cl
    r11 = t273;

    // 0x180ea6bd9: xor r11, r10
    r11 = t274;

    // 0x180ea6bdc: imul r11, r9
    r11 = t275;

    // 0x180ea6be0: xor r11, rsi
    r11 = t276;

    // 0x180ea6bf5: sete cl
    rcx = t277;

    // 0x180ea6bf8: and ecx, edx
    rcx = t278;

    // 0x180ea6bfa: mov rdi, rcx
    rdi = v12470;

    // 0x180ea6c0e: mov rsi, r8
    rsi = v11899;

    // 0x180ea6c11: xor rsi, rdx
    rsi = v12490;

    // 0x180ea6c18: mov rcx, rsi
    rcx = v12501;

    // 0x180ea6c1f: mov r8, rsi
    r8 = v12501;

    // 0x180ea6c3a: imul rax, rdi
    rax = t279;

    // 0x180ea6c3e: mov r11, qword ptr [rbp - 0x20]
    r11 = v10528;

    // 0x180ea6c45: mov rcx, r14
    rcx = v11936;

    // 0x180ea6c5b: sub rdx, rax
    rdx = t280;

    // 0x180ea6c62: add rdx, rax
    rdx = v12559;

    // 0x180ea6c65: mov rax, r8
    rax = v12541;

    // 0x180ea6c68: sub rax, rdx
    rax = t281;

    // 0x180ea6c75: add r14, rax
    r14 = t282;

    // 0x180ea6c8d: mov r10, qword ptr [rbp - 0x28]
    r10 = v10640;

    // 0x180ea6c91: mov rdi, r10
    rdi = v12653;

    // 0x180ea6c94: xor rdi, rax
    rdi = t283;

    // 0x180ea6c97: imul rdi, rax
    rdi = t284;

    // 0x180ea6c9b: mov rcx, rdi
    rcx = v12664;

    // 0x180ea6c9e: shr rcx, 0x3c
    rcx = t285;

    // 0x180ea6ca2: mov rsi, rdi
    rsi = v12664;

    // 0x180ea6ca5: shr rsi, 0x20
    rsi = t286;

    // 0x180ea6ca9: shr rsi, cl
    rsi = t287;

    // 0x180ea6cac: add r14, rdx
    r14 = v12601;

    // 0x180ea6caf: xor rsi, rdi
    rsi = t288;

    // 0x180ea6cb2: imul rsi, rax
    rsi = t289;

    // 0x180ea6cc0: mov rdi, r10
    rdi = v12653;

    // 0x180ea6cc3: xor rdi, rdx
    rdi = t290;

    // 0x180ea6cc6: imul rdi, rdx
    rdi = t291;

    // 0x180ea6cca: mov rcx, rdi
    rcx = v12723;

    // 0x180ea6ccd: shr rcx, 0x3c
    rcx = t292;

    // 0x180ea6cd1: mov rax, rdi
    rax = v12723;

    // 0x180ea6cd4: shr rax, 0x20
    rax = t293;

    // 0x180ea6cd8: shr rax, cl
    rax = t294;

    // 0x180ea6cdb: xor rax, rdi
    rax = t295;

    // 0x180ea6cde: imul rax, rdx
    rax = t296;

    // 0x180ea6ce2: xor rsi, rax
    rsi = t297;

    // 0x180ea6cef: xor rcx, rsi
    rcx = t298;

    // 0x180ea6cf2: mov r8, rcx
    r8 = v12772;

    // 0x180ea6d06: mov rdi, r10
    rdi = v12653;

    // 0x180ea6d09: xor rdi, rsi
    rdi = t299;

    // 0x180ea6d0c: imul rdi, rsi
    rdi = t300;

    // 0x180ea6d10: mov rcx, rdi
    rcx = v12803;

    // 0x180ea6d13: shr rcx, 0x3c
    rcx = t301;

    // 0x180ea6d17: mov rdx, rdi
    rdx = v12803;

    // 0x180ea6d1a: shr rdx, 0x20
    rdx = t302;

    // 0x180ea6d1e: shr rdx, cl
    rdx = t303;

    // 0x180ea6d21: xor rdx, rdi
    rdx = t304;

    // 0x180ea6d24: imul rdx, rsi
    rdx = t305;

    // 0x180ea6d28: xor rdx, rax
    rdx = t306;

    // 0x180ea6d35: mov rdi, r10
    rdi = v12653;

    // 0x180ea6d38: xor rdi, rsi
    rdi = t307;

    // 0x180ea6d3b: imul rdi, rsi
    rdi = t308;

    // 0x180ea6d3f: mov rcx, rdi
    rcx = v12861;

    // 0x180ea6d42: shr rcx, 0x3c
    rcx = t309;

    // 0x180ea6d46: mov r9, rdi
    r9 = v12861;

    // 0x180ea6d49: shr r9, 0x20
    r9 = t310;

    // 0x180ea6d4d: shr r9, cl
    r9 = t311;

    // 0x180ea6d5a: xor rcx, rdx
    rcx = t312;

    // 0x180ea6d5d: mov rdx, rcx
    rdx = v12892;

    // 0x180ea6d67: xor r9, rdi
    r9 = t313;

    // 0x180ea6d6a: imul r9, rsi
    r9 = t314;

    // 0x180ea6d6e: xor r9, rax
    r9 = t315;

    // 0x180ea6d7b: xor rcx, r9
    rcx = t316;

    // 0x180ea6d7e: mov rsi, rcx
    rsi = v12932;

    // 0x180ea6d8b: mov r9, r12
    r9 = v12059;

    // 0x180ea6da2: sub r11, r14
    r11 = t317;

    // 0x180ea6db0: mov rcx, rdx
    rcx = v12899;

    // 0x180ea6db3: or rcx, r8
    rcx = t318;

    // 0x180ea6db9: or rcx, rsi
    rcx = t319;

    // 0x180ea6dbc: sete r8b
    r8 = t320;

    // 0x180ea6dca: mov rdi, r10
    rdi = v12653;

    // 0x180ea6dcd: xor rdi, rdx
    rdi = t321;

    // 0x180ea6dd0: imul rdi, rdx
    rdi = t322;

    // 0x180ea6dd4: mov rcx, rdi
    rcx = v13037;

    // 0x180ea6dd7: shr rcx, 0x3c
    rcx = t323;

    // 0x180ea6ddb: mov rsi, rdi
    rsi = v13037;

    // 0x180ea6dde: shr rsi, 0x20
    rsi = t324;

    // 0x180ea6de2: shr rsi, cl
    rsi = t325;

    // 0x180ea6de5: xor rsi, rdi
    rsi = t326;

    // 0x180ea6de8: imul rsi, rdx
    rsi = t327;

    // 0x180ea6dec: xor rsi, rax
    rsi = t328;

    // 0x180ea6df6: mov rax, rsi
    rax = v13077;

    // 0x180ea6df9: sub rax, r14
    rax = t329;

    // 0x180ea6e03: sub rax, r11
    rax = v13097;

    // 0x180ea6e10: add r13, rax
    r13 = t330;

    // 0x180ea6e1d: mov r12, qword ptr [rbp - 0x40]
    r12 = v10882;

    // 0x180ea6e21: mov rsi, r12
    rsi = v13136;

    // 0x180ea6e24: xor rsi, r10
    rsi = v13134;

    // 0x180ea6e2b: mov rcx, rsi
    rcx = v13147;

    // 0x180ea6e32: mov rdx, rsi
    rdx = v13147;

    // 0x180ea6e46: mov rax, r12
    rax = v13136;

    // 0x180ea6e49: xor rax, rdi
    rax = v13176;

    // 0x180ea6e50: mov rcx, rax
    rcx = v13187;

    // 0x180ea6e57: mov r15, rax
    r15 = v13187;

    // 0x180ea6e89: mov rsi, r12
    rsi = v13136;

    // 0x180ea6e8c: xor rsi, rax
    rsi = v13254;

    // 0x180ea6e93: mov rcx, rsi
    rcx = v13265;

    // 0x180ea6e9a: mov r10, rsi
    r10 = v13265;

    // 0x180ea6ec6: mov rax, qword ptr [rbp - 0x20]
    rax = v10528;

    // 0x180ea6ecd: mov r8, qword ptr [rbp - 0x50]
    r8 = v10638;

    // 0x180ea6ed8: add rsi, r14
    rsi = v12693;

    // 0x180ea6ee5: sub r9, rsi
    r9 = t331;

    // 0x180ea6f05: mov rax, r12
    rax = v13136;

    // 0x180ea6f08: xor rax, r10
    rax = v13402;

    // 0x180ea6f0f: mov rcx, rax
    rcx = v13413;

    // 0x180ea6f16: mov r15, rax
    r15 = v13413;

    // 0x180ea6f20: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11767;

    // 0x180ea6f24: mov r12, qword ptr [rbp - 0x48]
    r12 = v11812;

    // 0x180ea6f28: mov r14, qword ptr [rbp - 0xc8]
    r14 = v11858;

    // 0x180ea6f33: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v12103;

    // 0x180ea6f3a: mov r14, qword ptr [rbp - 0x98]
    r14 = v12322;

    // 0x180ea6f77: mov r15, qword ptr [rbp - 0x40]
    r15 = v10882;

    // 0x180ea6f7b: mov rdi, r15
    rdi = v13529;

    // 0x180ea6f7e: xor rdi, rax
    rdi = v13527;

    // 0x180ea6f85: mov rcx, rdi
    rcx = v13540;

    // 0x180ea6f8c: mov rbx, rdi
    rbx = v13540;

    // 0x180ea6fa0: sub rbx, qword ptr [rbp - 0x90]
    rbx = t332;

    // 0x180ea6fa7: sub rbx, r11
    rbx = v13587;

    // 0x180ea6faa: sub rbx, r13
    rbx = v13595;

    // 0x180ea6fad: sub rbx, r9
    rbx = v13603;

    // 0x180ea6fba: add rax, rbx
    rax = t333;

    // 0x180ea6fbd: add rsi, qword ptr [rbp - 0x78]
    rsi = t334;

    // 0x180ea6fc1: add rsi, r9
    rsi = v13629;

    // 0x180ea6fce: add rdx, rsi
    rdx = t335;

    // 0x180ea6fd9: add rdx, rax
    rdx = v13647;

    // 0x180ea6fe0: or r14, qword ptr [rbp - 0x18]
    r14 = v13376;

    // 0x180ea6fe4: mov r11, qword ptr [rbp - 0xd8]
    r11 = v11549;

    // 0x180ea6ff8: mov rdx, r15
    rdx = v13529;

    // 0x180ea7003: mov r9, r11
    r9 = v13696;

    // 0x180ea7028: mov rax, qword ptr [rbp - 0xf0]
    rax = v10919;

    // 0x180ea703f: or rcx, r9
    rcx = v13826;

    // 0x180ea7044: mov r9, r11
    r9 = v13696;

    // 0x180ea7093: mov rax, qword ptr [rbp - 0x110]
    rax = v10700;

    // 0x180ea709a: sub rcx, rax
    rcx = t336;

    // 0x180ea709d: add rcx, rdx
    rcx = v13959;

    // 0x180ea70a4: add rcx, rax
    rcx = v13957;

    // 0x180ea70b1: mov r12, qword ptr [rbp - 0x20]
    r12 = v10528;

    // 0x180ea70c2: mov rax, qword ptr [rbp - 0x118]
    rax = v10759;

    // 0x180ea70c9: imul rsi, rax
    rsi = t337;

    // 0x180ea70da: add rsi, r8
    rsi = t338;

    // 0x180ea70dd: mov r13, qword ptr [rbp - 0xc0]
    r13 = v12569;

    // 0x180ea70e8: add rdx, rsi
    rdx = v13991;

    // 0x180ea70eb: add rax, r8
    rax = t339;

    // 0x180ea70ee: sub rax, rsi
    rax = v14038;

    // 0x180ea70f1: add r8, qword ptr [rbp - 0x58]
    r8 = v14008;

    // 0x180ea70f5: sub r8, rsi
    r8 = v14054;

    // 0x180ea7105: mov r10, qword ptr [rbp - 0x38]
    r10 = v12629;

    // 0x180ea710d: sub rax, rdi
    rax = v14046;

    // 0x180ea7110: sub r8, rdi
    r8 = v14062;

    // 0x180ea7113: add rdi, rdx
    rdi = v14030;

    // 0x180ea7116: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13321;

    // 0x180ea711a: mov r15, qword ptr [rbp - 0x30]
    r15 = v12984;

    // 0x180ea711e: or rdx, r15
    rdx = v14112;

    // 0x180ea7125: sub r8, rax
    r8 = v14094;

    // 0x180ea7128: add rdi, rax
    rdi = v14102;

    // 0x180ea713c: add rsi, r8
    rsi = v14143;

    // 0x180ea7149: mov r9, qword ptr [rbp - 0x68]
    r9 = v10774;

    // 0x180ea714d: imul r8, r9
    r8 = t340;

    // 0x180ea7151: sub r8, r11
    r8 = v14167;

    // 0x180ea7158: add r8, r11
    r8 = v13696;

    // 0x180ea7165: imul rdi, r9
    rdi = t341;

    // 0x180ea7169: sub r9, r8
    r9 = v14165;

    // 0x180ea7170: sub rdi, r8
    rdi = v14193;

    // 0x180ea7173: mov r11, qword ptr [rbp - 0x40]
    r11 = v10882;

    // 0x180ea7177: sub r11, r8
    r11 = v14217;

    // 0x180ea717a: add r8, r9
    r8 = v14205;

    // 0x180ea717d: sub rdi, r9
    rdi = v14209;

    // 0x180ea7180: sub r11, r9
    r11 = v14219;

    // 0x180ea7187: add r8, rdi
    r8 = v14251;

    // 0x180ea718a: sub r11, rdi
    r11 = v14243;

    // 0x180ea7191: add r11, r8
    r11 = v14255;

    // 0x180ea7194: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v12932;

    // 0x180ea719b: or rdi, qword ptr [rbp - 0xa8]
    rdi = t342;

    // 0x180ea71ac: or rdi, qword ptr [rbp - 0xb0]
    rdi = t343;

    // 0x180ea71b3: mov r12, qword ptr [rbp - 0x108]
    r12 = v9796;

    // 0x180ea71ba: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13670;

    // 0x180ea71d4: setne cl
    rcx = t344;

    // 0x180ea71e1: imul rsi, qword ptr [rbp - 0x80]
    rsi = t345;

    // 0x180ea71e6: or cl, al
    rcx = t346;

    // 0x180ea71e8: and cl, bl
    rcx = t347;

    // 0x180ea71ea: movzx ecx, cl
    rcx = t348;

    // 0x180ea71ed: or rcx, r14
    rcx = v14384;

    // 0x180ea71f0: imul rsi, rcx
    rsi = t349;

    // 0x180ea71f4: add rsi, qword ptr [rbp - 0xe0]
    rsi = t350;

    // 0x180ea720d: imul rsi, rcx
    rsi = t351;

    // 0x180ea721b: add rcx, rsi
    rcx = t352;

    // 0x180ea721e: imul rcx, qword ptr [rbp - 0x140]
    rcx = t353;

    // 0x180ea723c: mov rax, qword ptr [rbp - 0x148]
    rax = v10813;

    // 0x180ea7247: mov rcx, r10
    rcx = v14080;

    // 0x180ea724a: or rcx, r13
    rcx = v14024;

    // 0x180ea724d: mov r8, rcx
    r8 = v14459;

    // 0x180ea725e: mov rsi, r8
    rsi = v14468;

    // 0x180ea7265: add rsi, r11
    rsi = v14453;

    // 0x180ea727a: add rdi, r8
    rdi = v14488;

    // 0x180ea727d: mov rbx, r15
    rbx = v14112;

    // 0x180ea7284: add rsi, rdi
    rsi = v14508;

    // 0x180ea7287: sub r8, rdi
    r8 = v14488;

    // 0x180ea729c: add rdi, r8
    rdi = v14520;

    // 0x180ea729f: add rax, r8
    rax = v14520;

    // 0x180ea72a2: mov r15, qword ptr [rbp - 0x28]
    r15 = v13321;

    // 0x180ea72aa: add rsi, rdi
    rsi = v14556;

    // 0x180ea72ad: sub rax, rdi
    rax = v14546;

    // 0x180ea72b0: mov r10, r14
    r10 = v13689;

    // 0x180ea72b7: add rax, rsi
    rax = v14560;

    // 0x180ea72d0: mov rax, qword ptr [rbp - 0x150]
    rax = v10826;

    // 0x180ea72db: or rcx, rbx
    rcx = v14506;

    // 0x180ea72f4: add rsi, r8
    rsi = v14607;

    // 0x180ea730d: add rdi, rcx
    rdi = v14644;

    // 0x180ea7310: mov r14, qword ptr [rbp - 0x58]
    r14 = v10852;

    // 0x180ea7314: add rax, r14
    rax = v14648;

    // 0x180ea7317: add rax, rcx
    rax = v14662;

    // 0x180ea731e: add rsi, rdi
    rsi = v14630;

    // 0x180ea7321: sub rax, rdi
    rax = v14670;

    // 0x180ea7328: add rax, rsi
    rax = v14682;

    // 0x180ea7333: mov rax, qword ptr [rbp - 0x20]
    rax = v10528;

    // 0x180ea733f: mov rax, qword ptr [rbp - 0x160]
    rax = v10839;

    // 0x180ea7346: mov rsi, rax
    rsi = v14740;

    // 0x180ea7349: and rsi, 0xffffffffffffff00
    rsi = t354;

    // 0x180ea7353: or rdi, rsi
    rdi = t355;

    // 0x180ea7360: mov r11, r14
    r11 = v14660;

    // 0x180ea7363: xor r11, r9
    r11 = v14760;

    // 0x180ea736a: mov rcx, r11
    rcx = v14771;

    // 0x180ea7371: mov rbx, r11
    rbx = v14771;

    // 0x180ea7385: imul r8, rdi
    r8 = t356;

    // 0x180ea7390: mov rdi, r14
    rdi = v14660;

    // 0x180ea739d: xor rdi, r11
    rdi = v14819;

    // 0x180ea73a4: mov rcx, rdi
    rcx = v14828;

    // 0x180ea73ab: mov rbx, rdi
    rbx = v14828;

    // 0x180ea73b2: shr rbx, cl
    rbx = v14843;

    // 0x180ea73ca: or rcx, rsi
    rcx = t357;

    // 0x180ea73d7: imul rsi, rcx
    rsi = t358;

    // 0x180ea73db: sub r8, rax
    r8 = t359;

    // 0x180ea73de: mov r11, r13
    r11 = v14024;

    // 0x180ea73e5: add rax, r8
    rax = v14740;

    // 0x180ea73e8: sub rsi, rax
    rsi = t360;

    // 0x180ea73eb: mov r9, qword ptr [rbp - 0x38]
    r9 = v12629;

    // 0x180ea73f3: add rax, rsi
    rax = v14919;

    // 0x180ea73f6: add rsi, r8
    rsi = v14915;

    // 0x180ea73f9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v13376;

    // 0x180ea73fd: or rdx, rbx
    rdx = v14957;

    // 0x180ea7400: mov r13, qword ptr [rbp - 0x48]
    r13 = v13520;

    // 0x180ea7404: or rdx, r13
    rdx = v14966;

    // 0x180ea740e: add rsi, rax
    rsi = v14941;

    // 0x180ea7423: mov rcx, r14
    rcx = v14660;

    // 0x180ea742a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10882;

    // 0x180ea742e: sub rcx, rdi
    rcx = v15008;

    // 0x180ea7431: mov rsi, r11
    rsi = v14913;

    // 0x180ea7434: mov r14, r11
    r14 = v14913;

    // 0x180ea743b: add rdi, rsi
    rdi = v15028;

    // 0x180ea743e: mov rax, qword ptr [rbp - 0x138]
    rax = v11672;

    // 0x180ea7445: sub rax, rdi
    rax = v15040;

    // 0x180ea744c: sub rdx, rdi
    rdx = v15010;

    // 0x180ea744f: mov r8, qword ptr [rbp - 0x128]
    r8 = v11901;

    // 0x180ea7456: sub r8, rdi
    r8 = v15062;

    // 0x180ea7459: add rdi, rax
    rdi = v15050;

    // 0x180ea745c: sub rdx, rax
    rdx = v15054;

    // 0x180ea745f: sub r8, rax
    r8 = v15064;

    // 0x180ea7462: add rax, rsi
    rax = v15028;

    // 0x180ea7465: sub rcx, rax
    rcx = v15016;

    // 0x180ea7468: mov r11, qword ptr [rbp - 0x30]
    r11 = v12984;

    // 0x180ea7470: add rdi, rdx
    rdi = v15114;

    // 0x180ea7473: mov rax, r8
    rax = v15088;

    // 0x180ea7476: sub rax, rdx
    rax = v15126;

    // 0x180ea7479: sub rcx, rdx
    rcx = v15104;

    // 0x180ea7480: add rdi, rax
    rdi = v15144;

    // 0x180ea7483: sub rcx, rax
    rcx = v15136;

    // 0x180ea748a: add rcx, rdi
    rcx = v15148;

    // 0x180ea748d: mov rax, qword ptr [rbp - 0x20]
    rax = v10528;

    // 0x180ea7494: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v12059;

    // 0x180ea749d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10638;

    // 0x180ea74a5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10570;

    // 0x180ea74b2: mov rdi, qword ptr [rbp - 0x158]
    rdi = v11402;

    // 0x180ea74d4: mov rax, rdi
    rax = v15265;

    // 0x180ea74e4: add rdx, rsi
    rdx = v15274;

    // 0x180ea74f1: add rax, rsi
    rax = v15295;

    // 0x180ea74fe: adc rsi, rdx
    rsi = v15305;

    // 0x180ea7509: mov rdx, qword ptr [rbp - 0x168]
    rdx = v10867;

    // 0x180ea7514: mov rcx, qword ptr [rbp - 0x170]
    rcx = v10854;

    // 0x180ea7522: add rdx, rcx
    rdx = v15334;

    // 0x180ea7525: add rdx, rsi
    rdx = v15328;

    // 0x180ea7546: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10502;

    // 0x180ea754a: add rcx, rdi
    rcx = v15387;

    // 0x180ea7565: sub rcx, rax
    rcx = v15389;

    // 0x180ea7575: add rcx, qword ptr [rbp - 0xe8]
    rcx = t361;

    // 0x180ea7580: sub rcx, rdx
    rcx = v15437;

    // 0x180ea758d: add rsi, rcx
    rsi = t362;

    // 0x180ea759e: add rax, rcx
    rax = v15469;

    // 0x180ea75a1: add rax, rdx
    rax = v15445;

    // 0x180ea75ae: add rcx, rax
    rcx = v15489;

    // 0x180ea75b5: add rcx, rsi
    rcx = v15491;

    // 0x180ea75d8: add rcx, rax
    rcx = v15528;

    // 0x180ea75fb: add rcx, rax
    rcx = v15555;

    // 0x180ea7610: mov rcx, qword ptr [rbp - 0x130]
    rcx = v12353;

    // 0x180ea7617: sub rax, rcx
    rax = t363;

    // 0x180ea761a: add rcx, rdi
    rcx = t364;

    // 0x180ea761d: mov rdx, rcx
    rdx = v15588;

    // 0x180ea762a: add rcx, rdx
    rcx = t365;

    // 0x180ea7631: add rcx, rax
    rcx = v15600;

    // 0x180ea7646: mov rcx, qword ptr [rbp - 0x120]
    rcx = v12470;

    // 0x180ea764d: imul rax, rcx
    rax = t366;

    // 0x180ea765b: imul rdx, rcx
    rdx = t367;

    // 0x180ea7669: add rcx, rdx
    rcx = t368;

    // 0x180ea7670: sub rdx, rcx
    rdx = v15641;

    // 0x180ea767d: add rsi, rdx
    rsi = t369;

    // 0x180ea7684: sub rdx, rsi
    rdx = v15659;

    // 0x180ea7691: add r8, rdx
    r8 = t370;

    // 0x180ea7698: sub rdx, r8
    rdx = v15681;

    // 0x180ea76a5: add rdi, rdx
    rdi = t371;

    // 0x180ea76ac: sub rdx, rdi
    rdx = v15703;

    // 0x180ea76b9: add r9, rdx
    r9 = t372;

    // 0x180ea76c0: sub rdx, r9
    rdx = v15725;

    // 0x180ea76cd: add r11, rdx
    r11 = t373;

    // 0x180ea76d4: add rax, qword ptr [rbp - 0x88]
    rax = t374;

    // 0x180ea76db: add rax, rcx
    rax = v15769;

    // 0x180ea76de: add rax, rsi
    rax = v15777;

    // 0x180ea76e1: add rax, r8
    rax = v15785;

    // 0x180ea76e4: add rax, rdi
    rax = v15793;

    // 0x180ea76e7: add rax, r9
    rax = v15801;

    // 0x180ea76ea: add rax, r11
    rax = v15809;

    // 0x180ea76f7: add rcx, rax
    rcx = t375;

    // 0x180ea76fa: add rcx, qword ptr [rbp - 0x10]
    rcx = t376;

    // 0x180ea7705: pop rbp
    rbp = v10475;

    // 0x1804064b0: mov rsp, r12
    rsp = v14312;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13979;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14155;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14275;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14397;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8604;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14432;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14582;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14702;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14987;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15168;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9376;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9847;

    // 0x180032bb5: mov rsi, rcx
    rsi = v15883;

    // 0x180032bc2: mov r10, rcx
    r10 = v15883;

    // 0x180032bc9: mov r8, r10
    r8 = v16045;

    // 0x180032bd0: mov rcx, r10
    rcx = v16045;

    // 0x180032bd7: mov rax, r8
    rax = v16051;

    // 0x180032be7: mov rdi, rdx
    rdi = v15885;

    // 0x180032c6e: mov rcx, rsi
    rcx = v16039;

    // 0x180032bb5: mov rsi, rcx
    rsi = v16201;

    // 0x180032bc2: mov r10, rcx
    r10 = v16201;

    // 0x180032bc9: mov r8, r10
    r8 = v16313;

    // 0x180032bd0: mov rcx, r10
    rcx = v16313;

    // 0x180032bd7: mov rax, r8
    rax = v16319;

    // 0x180032be7: mov rdi, rdx
    rdi = v16199;

    // 0x180032c6e: mov rcx, rsi
    rcx = v16307;

    // 0x180032bb5: mov rsi, rcx
    rsi = v16469;

    // 0x180032bc2: mov r10, rcx
    r10 = v16469;

    // 0x180032bc9: mov r8, r10
    r8 = v16581;

    // 0x180032bd0: mov rcx, r10
    rcx = v16581;

    // 0x180032bd7: mov rax, r8
    rax = v16587;

    // 0x180032be7: mov rdi, rdx
    rdi = v16467;

    // 0x180032c6e: mov rcx, rsi
    rcx = v16575;

    // 0x180032bb5: mov rsi, rcx
    rsi = v16737;

    // 0x180032bc2: mov r10, rcx
    r10 = v16737;

    // 0x180032bc9: mov r8, r10
    r8 = v16849;

    // 0x180032bd0: mov rcx, r10
    rcx = v16849;

    // 0x180032bd7: mov rax, r8
    rax = v16855;

    // 0x180032be7: mov rdi, rdx
    rdi = v16735;

    // 0x180032c6e: mov rcx, rsi
    rcx = v16843;

    // 0x180032bb5: mov rsi, rcx
    rsi = v17005;

    // 0x180032bc2: mov r10, rcx
    r10 = v17005;

    // 0x180032bc9: mov r8, r10
    r8 = v17117;

    // 0x180032bd0: mov rcx, r10
    rcx = v17117;

    // 0x180032bd7: mov rax, r8
    rax = v17123;

    // 0x180032be7: mov rdi, rdx
    rdi = v17003;

    // 0x180032c6e: mov rcx, rsi
    rcx = v17111;

    // 0x180032bb5: mov rsi, rcx
    rsi = v17273;

    // 0x180032bc2: mov r10, rcx
    r10 = v17273;

    // 0x180032bc9: mov r8, r10
    r8 = v17385;

    // 0x180032bd0: mov rcx, r10
    rcx = v17385;

    // 0x180032bd7: mov rax, r8
    rax = v17391;

    // 0x180032be7: mov rdi, rdx
    rdi = v17271;

    // 0x180032c6e: mov rcx, rsi
    rcx = v17379;

    // 0x180032bb5: mov rsi, rcx
    rsi = v17541;

    // 0x180032bc2: mov r10, rcx
    r10 = v17541;

    // 0x180032bc9: mov r8, r10
    r8 = v17653;

    // 0x180032bd0: mov rcx, r10
    rcx = v17653;

    // 0x180032bd7: mov rax, r8
    rax = v17659;

    // 0x180032be7: mov rdi, rdx
    rdi = v17539;

    // 0x180032c6e: mov rcx, rsi
    rcx = v17647;

    // 0x180032bb5: mov rsi, rcx
    rsi = v17809;

    // 0x180032bc2: mov r10, rcx
    r10 = v17809;

    // 0x180032bc9: mov r8, r10
    r8 = v17921;

    // 0x180032bd0: mov rcx, r10
    rcx = v17921;

    // 0x180032bd7: mov rax, r8
    rax = v17927;

    // 0x180032be7: mov rdi, rdx
    rdi = v17807;

    // 0x180032c6e: mov rcx, rsi
    rcx = v17915;

    // 0x180032bb5: mov rsi, rcx
    rsi = v18077;

    // 0x180032bc2: mov r10, rcx
    r10 = v18077;

    // 0x180032bc9: mov r8, r10
    r8 = v18189;

    // 0x180032bd0: mov rcx, r10
    rcx = v18189;

    // 0x180032bd7: mov rax, r8
    rax = v18195;

    // 0x180032be7: mov rdi, rdx
    rdi = v18075;

    // 0x180032c6e: mov rcx, rsi
    rcx = v18183;

    // 0x180032bb5: mov rsi, rcx
    rsi = v18345;

    // 0x180032bc2: mov r10, rcx
    r10 = v18345;

    // 0x180032bc9: mov r8, r10
    r8 = v18457;

    // 0x180032bd0: mov rcx, r10
    rcx = v18457;

    // 0x180032bd7: mov rax, r8
    rax = v18463;

    // 0x180032be7: mov rdi, rdx
    rdi = v18343;

    // 0x180032c6e: mov rcx, rsi
    rcx = v18451;

    // 0x180032bb5: mov rsi, rcx
    rsi = v18613;

    // 0x180032bc2: mov r10, rcx
    r10 = v18613;

    // 0x180032bc9: mov r8, r10
    r8 = v18725;

    // 0x180032bd0: mov rcx, r10
    rcx = v18725;

    // 0x180032bd7: mov rax, r8
    rax = v18731;

    // 0x180032be7: mov rdi, rdx
    rdi = v18611;

    // 0x180032c6e: mov rcx, rsi
    rcx = v18719;

    // 0x180032bb5: mov rsi, rcx
    rsi = v18881;

    // 0x180032bc2: mov r10, rcx
    r10 = v18881;

    // 0x180032bc9: mov r8, r10
    r8 = v18993;

    // 0x180032bd0: mov rcx, r10
    rcx = v18993;

    // 0x180032bd7: mov rax, r8
    rax = v18999;

    // 0x180032be7: mov rdi, rdx
    rdi = v18879;

    // 0x180032c6e: mov rcx, rsi
    rcx = v18987;

    // 0x180032bb5: mov rsi, rcx
    rsi = v19149;

    // 0x180032bc2: mov r10, rcx
    r10 = v19149;

    // 0x180032bc9: mov r8, r10
    r8 = v19261;

    // 0x180032bd0: mov rcx, r10
    rcx = v19261;

    // 0x180032bd7: mov rax, r8
    rax = v19267;

    // 0x180032be7: mov rdi, rdx
    rdi = v19147;

    // 0x180032c6e: mov rcx, rsi
    rcx = v19255;

    // 0x180032bb5: mov rsi, rcx
    rsi = v19417;

    // 0x180032bc2: mov r10, rcx
    r10 = v19417;

    // 0x180032bc9: mov r8, r10
    r8 = v19529;

    // 0x180032bd0: mov rcx, r10
    rcx = v19529;

    // 0x180032bd7: mov rax, r8
    rax = v19535;

    // 0x180032be7: mov rdi, rdx
    rdi = v19415;

    // 0x180032c6e: mov rcx, rsi
    rcx = v19523;

    // 0x180032bb5: mov rsi, rcx
    rsi = v19685;

    // 0x180032bc2: mov r10, rcx
    r10 = v19685;

    // 0x180032bc9: mov r8, r10
    r8 = v19797;

    // 0x180032bd0: mov rcx, r10
    rcx = v19797;

    // 0x180032bd7: mov rax, r8
    rax = v19803;

    // 0x180032be7: mov rdi, rdx
    rdi = v19683;

    // 0x180032c6e: mov rcx, rsi
    rcx = v19791;

    // 0x180032bb5: mov rsi, rcx
    rsi = v19953;

    // 0x180032bc2: mov r10, rcx
    r10 = v19953;

    // 0x180032bc9: mov r8, r10
    r8 = v20065;

    // 0x180032bd0: mov rcx, r10
    rcx = v20065;

    // 0x180032bd7: mov rax, r8
    rax = v20071;

    // 0x180032be7: mov rdi, rdx
    rdi = v19951;

    // 0x180032c6e: mov rcx, rsi
    rcx = v20059;

    // 0x180032bb5: mov rsi, rcx
    rsi = v20221;

    // 0x180032bc2: mov r10, rcx
    r10 = v20221;

    // 0x180032bc9: mov r8, r10
    r8 = v20333;

    // 0x180032bd0: mov rcx, r10
    rcx = v20333;

    // 0x180032bd7: mov rax, r8
    rax = v20339;

    // 0x180032be7: mov rdi, rdx
    rdi = v20219;

    // 0x180032c6e: mov rcx, rsi
    rcx = v20327;

    // 0x180032bb5: mov rsi, rcx
    rsi = v20489;

    // 0x180032bc2: mov r10, rcx
    r10 = v20489;

    // 0x180032bc9: mov r8, r10
    r8 = v20601;

    // 0x180032bd0: mov rcx, r10
    rcx = v20601;

    // 0x180032bd7: mov rax, r8
    rax = v20607;

    // 0x180032be7: mov rdi, rdx
    rdi = v20487;

    // 0x180032c6e: mov rcx, rsi
    rcx = v20595;

    // 0x180032bb5: mov rsi, rcx
    rsi = v20757;

    // 0x180032bc2: mov r10, rcx
    r10 = v20757;

    // 0x180032bc9: mov r8, r10
    r8 = v20869;

    // 0x180032bd0: mov rcx, r10
    rcx = v20869;

    // 0x180032bd7: mov rax, r8
    rax = v20875;

    // 0x180032be7: mov rdi, rdx
    rdi = v20755;

    // 0x180032c6e: mov rcx, rsi
    rcx = v20863;

    // 0x180032bb5: mov rsi, rcx
    rsi = v21025;

    // 0x180032bc2: mov r10, rcx
    r10 = v21025;

    // 0x180032bc9: mov r8, r10
    r8 = v21137;

    // 0x180032bd0: mov rcx, r10
    rcx = v21137;

    // 0x180032bd7: mov rax, r8
    rax = v21143;

    // 0x180032be7: mov rdi, rdx
    rdi = v21023;

    // 0x180032c6e: mov rcx, rsi
    rcx = v21131;

    // 0x180032bb5: mov rsi, rcx
    rsi = v21293;

    // 0x180032bc2: mov r10, rcx
    r10 = v21293;

    // 0x180032bc9: mov r8, r10
    r8 = v21405;

    // 0x180032bd0: mov rcx, r10
    rcx = v21405;

    // 0x180032bd7: mov rax, r8
    rax = v21411;

    // 0x180032be7: mov rdi, rdx
    rdi = v21291;

    // 0x180032c6e: mov rcx, rsi
    rcx = v21399;

    // 0x180032bb5: mov rsi, rcx
    rsi = v21561;

    // 0x180032bc2: mov r10, rcx
    r10 = v21561;

    // 0x180032bc9: mov r8, r10
    r8 = v21673;

    // 0x180032bd0: mov rcx, r10
    rcx = v21673;

    // 0x180032bd7: mov rax, r8
    rax = v21679;

    // 0x180032be7: mov rdi, rdx
    rdi = v21559;

    // 0x180032c6e: mov rcx, rsi
    rcx = v21667;

    // 0x180032bb5: mov rsi, rcx
    rsi = v21829;

    // 0x180032bc2: mov r10, rcx
    r10 = v21829;

    // 0x180032bc9: mov r8, r10
    r8 = v21941;

    // 0x180032bd0: mov rcx, r10
    rcx = v21941;

    // 0x180032bd7: mov rax, r8
    rax = v21947;

    // 0x180032be7: mov rdi, rdx
    rdi = v21827;

    // 0x180032c6e: mov rcx, rsi
    rcx = v21935;

    // 0x180032bb5: mov rsi, rcx
    rsi = v22097;

    // 0x180032bc2: mov r10, rcx
    r10 = v22097;

    // 0x180032bc9: mov r8, r10
    r8 = v22209;

    // 0x180032bd0: mov rcx, r10
    rcx = v22209;

    // 0x180032bd7: mov rax, r8
    rax = v22215;

    // 0x180032be7: mov rdi, rdx
    rdi = v22095;

    // 0x180032c6e: mov rcx, rsi
    rcx = v22203;

    // 0x180032bb5: mov rsi, rcx
    rsi = v22365;

    // 0x180032bc2: mov r10, rcx
    r10 = v22365;

    // 0x180032bc9: mov r8, r10
    r8 = v22477;

    // 0x180032bd0: mov rcx, r10
    rcx = v22477;

    // 0x180032bd7: mov rax, r8
    rax = v22483;

    // 0x180032be7: mov rdi, rdx
    rdi = v22363;

    // 0x180032c6e: mov rcx, rsi
    rcx = v22471;

    // 0x180032bb5: mov rsi, rcx
    rsi = v22633;

    // 0x180032bc2: mov r10, rcx
    r10 = v22633;

    // 0x180032bc9: mov r8, r10
    r8 = v22745;

    // 0x180032bd0: mov rcx, r10
    rcx = v22745;

    // 0x180032bd7: mov rax, r8
    rax = v22751;

    // 0x180032be7: mov rdi, rdx
    rdi = v22631;

    // 0x180032c6e: mov rcx, rsi
    rcx = v22739;

    // 0x180032bb5: mov rsi, rcx
    rsi = v22901;

    // 0x180032bc2: mov r10, rcx
    r10 = v22901;

    // 0x180032bc9: mov r8, r10
    r8 = v23013;

    // 0x180032bd0: mov rcx, r10
    rcx = v23013;

    // 0x180032bd7: mov rax, r8
    rax = v23019;

    // 0x180032be7: mov rdi, rdx
    rdi = v22899;

    // 0x180032c6e: mov rcx, rsi
    rcx = v23007;

    // 0x180032bb5: mov rsi, rcx
    rsi = v23169;

    // 0x180032bc2: mov r10, rcx
    r10 = v23169;

    // 0x180032bc9: mov r8, r10
    r8 = v23281;

    // 0x180032bd0: mov rcx, r10
    rcx = v23281;

    // 0x180032bd7: mov rax, r8
    rax = v23287;

    // 0x180032be7: mov rdi, rdx
    rdi = v23167;

    // 0x180032c6e: mov rcx, rsi
    rcx = v23275;

    // 0x180032bb5: mov rsi, rcx
    rsi = v23437;

    // 0x180032bc2: mov r10, rcx
    r10 = v23437;

    // 0x180032bc9: mov r8, r10
    r8 = v23549;

    // 0x180032bd0: mov rcx, r10
    rcx = v23549;

    // 0x180032bd7: mov rax, r8
    rax = v23555;

    // 0x180032be7: mov rdi, rdx
    rdi = v23435;

    // 0x180032c6e: mov rcx, rsi
    rcx = v23543;

    // 0x180032bb5: mov rsi, rcx
    rsi = v23705;

    // 0x180032bc2: mov r10, rcx
    r10 = v23705;

    // 0x180032bc9: mov r8, r10
    r8 = v23817;

    // 0x180032bd0: mov rcx, r10
    rcx = v23817;

    // 0x180032bd7: mov rax, r8
    rax = v23823;

    // 0x180032be7: mov rdi, rdx
    rdi = v23703;

    // 0x180032c6e: mov rcx, rsi
    rcx = v23811;

    // 0x180032bb5: mov rsi, rcx
    rsi = v23973;

    // 0x180032bc2: mov r10, rcx
    r10 = v23973;

    // 0x180032bc9: mov r8, r10
    r8 = v24085;

    // 0x180032bd0: mov rcx, r10
    rcx = v24085;

    // 0x180032bd7: mov rax, r8
    rax = v24091;

    // 0x180032be7: mov rdi, rdx
    rdi = v23971;

    // 0x180032c6e: mov rcx, rsi
    rcx = v24079;

    // 0x180032bb5: mov rsi, rcx
    rsi = v24241;

    // 0x180032bc2: mov r10, rcx
    r10 = v24241;

    // 0x180032bc9: mov r8, r10
    r8 = v24353;

    // 0x180032bd0: mov rcx, r10
    rcx = v24353;

    // 0x180032bd7: mov rax, r8
    rax = v24359;

    // 0x180032be7: mov rdi, rdx
    rdi = v24239;

    // 0x180032c6e: mov rcx, rsi
    rcx = v24347;

    // 0x180032bb5: mov rsi, rcx
    rsi = v24509;

    // 0x180032bc2: mov r10, rcx
    r10 = v24509;

    // 0x180032bc9: mov r8, r10
    r8 = v24621;

    // 0x180032bd0: mov rcx, r10
    rcx = v24621;

    // 0x180032bd7: mov rax, r8
    rax = v24627;

    // 0x180032be7: mov rdi, rdx
    rdi = v24507;

    // 0x180032c6e: mov rcx, rsi
    rcx = v24615;

    // 0x180032bb5: mov rsi, rcx
    rsi = v24777;

    // 0x180032bc2: mov r10, rcx
    r10 = v24777;

    // 0x180032bc9: mov r8, r10
    r8 = v24889;

    // 0x180032bd0: mov rcx, r10
    rcx = v24889;

    // 0x180032bd7: mov rax, r8
    rax = v24895;

    // 0x180032be7: mov rdi, rdx
    rdi = v24775;

    // 0x180032c6e: mov rcx, rsi
    rcx = v24883;

    // 0x180032bb5: mov rsi, rcx
    rsi = v25045;

    // 0x180032bc2: mov r10, rcx
    r10 = v25045;

    // 0x180032bc9: mov r8, r10
    r8 = v25157;

    // 0x180032bd0: mov rcx, r10
    rcx = v25157;

    // 0x180032bd7: mov rax, r8
    rax = v25163;

    // 0x180032be7: mov rdi, rdx
    rdi = v25043;

    // 0x180032c6e: mov rcx, rsi
    rcx = v25151;

    // 0x180032bb5: mov rsi, rcx
    rsi = v25313;

    // 0x180032bc2: mov r10, rcx
    r10 = v25313;

    // 0x180032bc9: mov r8, r10
    r8 = v25425;

    // 0x180032bd0: mov rcx, r10
    rcx = v25425;

    // 0x180032bd7: mov rax, r8
    rax = v25431;

    // 0x180032be7: mov rdi, rdx
    rdi = v25311;

    // 0x180032c6e: mov rcx, rsi
    rcx = v25419;

    // 0x180032bb5: mov rsi, rcx
    rsi = v25581;

    // 0x180032bc2: mov r10, rcx
    r10 = v25581;

    // 0x180032bc9: mov r8, r10
    r8 = v25693;

    // 0x180032bd0: mov rcx, r10
    rcx = v25693;

    // 0x180032bd7: mov rax, r8
    rax = v25699;

    // 0x180032be7: mov rdi, rdx
    rdi = v25579;

    // 0x180032c6e: mov rcx, rsi
    rcx = v25687;

    // 0x180032bb5: mov rsi, rcx
    rsi = v25849;

    // 0x180032bc2: mov r10, rcx
    r10 = v25849;

    // 0x180032bc9: mov r8, r10
    r8 = v25961;

    // 0x180032bd0: mov rcx, r10
    rcx = v25961;

    // 0x180032bd7: mov rax, r8
    rax = v25967;

    // 0x180032be7: mov rdi, rdx
    rdi = v25847;

    // 0x180032c6e: mov rcx, rsi
    rcx = v25955;

    // 0x180032bb5: mov rsi, rcx
    rsi = v26117;

    // 0x180032bc2: mov r10, rcx
    r10 = v26117;

    // 0x180032bc9: mov r8, r10
    r8 = v26229;

    // 0x180032bd0: mov rcx, r10
    rcx = v26229;

    // 0x180032bd7: mov rax, r8
    rax = v26235;

    // 0x180032be7: mov rdi, rdx
    rdi = v26115;

    // 0x180032c6e: mov rcx, rsi
    rcx = v26223;

    // 0x180032bb5: mov rsi, rcx
    rsi = v26385;

    // 0x180032bc2: mov r10, rcx
    r10 = v26385;

    // 0x180032bc9: mov r8, r10
    r8 = v26497;

    // 0x180032bd0: mov rcx, r10
    rcx = v26497;

    // 0x180032bd7: mov rax, r8
    rax = v26503;

    // 0x180032be7: mov rdi, rdx
    rdi = v26383;

    // 0x180032c6e: mov rcx, rsi
    rcx = v26491;

    // 0x180032bb5: mov rsi, rcx
    rsi = v26653;

    // 0x180032bc2: mov r10, rcx
    r10 = v26653;

    // 0x180032bc9: mov r8, r10
    r8 = v26765;

    // 0x180032bd0: mov rcx, r10
    rcx = v26765;

    // 0x180032bd7: mov rax, r8
    rax = v26771;

    // 0x180032be7: mov rdi, rdx
    rdi = v26651;

    // 0x180032c6e: mov rcx, rsi
    rcx = v26759;

    // 0x180032bb5: mov rsi, rcx
    rsi = v26921;

    // 0x180032bc2: mov r10, rcx
    r10 = v26921;

    // 0x180032bc9: mov r8, r10
    r8 = v27033;

    // 0x180032bd0: mov rcx, r10
    rcx = v27033;

    // 0x180032bd7: mov rax, r8
    rax = v27039;

    // 0x180032be7: mov rdi, rdx
    rdi = v26919;

    // 0x180032c6e: mov rcx, rsi
    rcx = v27027;

    // 0x180032bb5: mov rsi, rcx
    rsi = v27189;

    // 0x180032bc2: mov r10, rcx
    r10 = v27189;

    // 0x180032bc9: mov r8, r10
    r8 = v27301;

    // 0x180032bd0: mov rcx, r10
    rcx = v27301;

    // 0x180032bd7: mov rax, r8
    rax = v27307;

    // 0x180032be7: mov rdi, rdx
    rdi = v27187;

    // 0x180032c6e: mov rcx, rsi
    rcx = v27295;

    // 0x180032bb5: mov rsi, rcx
    rsi = v27457;

    // 0x180032bc2: mov r10, rcx
    r10 = v27457;

    // 0x180032bc9: mov r8, r10
    r8 = v27569;

    // 0x180032bd0: mov rcx, r10
    rcx = v27569;

    // 0x180032bd7: mov rax, r8
    rax = v27575;

    // 0x180032be7: mov rdi, rdx
    rdi = v27455;

    // 0x180032c6e: mov rcx, rsi
    rcx = v27563;

    // 0x180032bb5: mov rsi, rcx
    rsi = v27725;

    // 0x180032bc2: mov r10, rcx
    r10 = v27725;

    // 0x180032bc9: mov r8, r10
    r8 = v27837;

    // 0x180032bd0: mov rcx, r10
    rcx = v27837;

    // 0x180032bd7: mov rax, r8
    rax = v27843;

    // 0x180032be7: mov rdi, rdx
    rdi = v27723;

    // 0x180032c6e: mov rcx, rsi
    rcx = v27831;

    // 0x180032bb5: mov rsi, rcx
    rsi = v27993;

    // 0x180032bc2: mov r10, rcx
    r10 = v27993;

    // 0x180032bc9: mov r8, r10
    r8 = v28105;

    // 0x180032bd0: mov rcx, r10
    rcx = v28105;

    // 0x180032bd7: mov rax, r8
    rax = v28111;

    // 0x180032be7: mov rdi, rdx
    rdi = v27991;

    // 0x180032c6e: mov rcx, rsi
    rcx = v28099;

    // 0x180032bb5: mov rsi, rcx
    rsi = v28261;

    // 0x180032bc2: mov r10, rcx
    r10 = v28261;

    // 0x180032bc9: mov r8, r10
    r8 = v28373;

    // 0x180032bd0: mov rcx, r10
    rcx = v28373;

    // 0x180032bd7: mov rax, r8
    rax = v28379;

    // 0x180032be7: mov rdi, rdx
    rdi = v28259;

    // 0x180032c6e: mov rcx, rsi
    rcx = v28367;

    // 0x180032bb5: mov rsi, rcx
    rsi = v28529;

    // 0x180032bc2: mov r10, rcx
    r10 = v28529;

    // 0x180032bc9: mov r8, r10
    r8 = v28641;

    // 0x180032bd0: mov rcx, r10
    rcx = v28641;

    // 0x180032bd7: mov rax, r8
    rax = v28647;

    // 0x180032be7: mov rdi, rdx
    rdi = v28527;

    // 0x180032c6e: mov rcx, rsi
    rcx = v28635;

    // 0x180032bb5: mov rsi, rcx
    rsi = v28797;

    // 0x180032bc2: mov r10, rcx
    r10 = v28797;

    // 0x180032bc9: mov r8, r10
    r8 = v28909;

    // 0x180032bd0: mov rcx, r10
    rcx = v28909;

    // 0x180032bd7: mov rax, r8
    rax = v28915;

    // 0x180032be7: mov rdi, rdx
    rdi = v28795;

    // 0x180032c6e: mov rcx, rsi
    rcx = v28903;

    // 0x180032bb5: mov rsi, rcx
    rsi = v29065;

    // 0x180032bc2: mov r10, rcx
    r10 = v29065;

    // 0x180032bc9: mov r8, r10
    r8 = v29177;

    // 0x180032bd0: mov rcx, r10
    rcx = v29177;

    // 0x180032bd7: mov rax, r8
    rax = v29183;

    // 0x180032be7: mov rdi, rdx
    rdi = v29063;

    // 0x180032c6e: mov rcx, rsi
    rcx = v29171;

    // 0x180032bb5: mov rsi, rcx
    rsi = v29333;

    // 0x180032bc2: mov r10, rcx
    r10 = v29333;

    // 0x180032bc9: mov r8, r10
    r8 = v29445;

    // 0x180032bd0: mov rcx, r10
    rcx = v29445;

    // 0x180032bd7: mov rax, r8
    rax = v29451;

    // 0x180032be7: mov rdi, rdx
    rdi = v29331;

    // 0x180032c6e: mov rcx, rsi
    rcx = v29439;

    // 0x180032bb5: mov rsi, rcx
    rsi = v29601;

    // 0x180032bc2: mov r10, rcx
    r10 = v29601;

    // 0x180032bc9: mov r8, r10
    r8 = v29713;

    // 0x180032bd0: mov rcx, r10
    rcx = v29713;

    // 0x180032bd7: mov rax, r8
    rax = v29719;

    // 0x180032be7: mov rdi, rdx
    rdi = v29599;

    // 0x180032c6e: mov rcx, rsi
    rcx = v29707;

    // 0x180032bb5: mov rsi, rcx
    rsi = v29869;

    // 0x180032bc2: mov r10, rcx
    r10 = v29869;

    // 0x180032bc9: mov r8, r10
    r8 = v29981;

    // 0x180032bd0: mov rcx, r10
    rcx = v29981;

    // 0x180032bd7: mov rax, r8
    rax = v29987;

    // 0x180032be7: mov rdi, rdx
    rdi = v29867;

    // 0x180032c6e: mov rcx, rsi
    rcx = v29975;

    // 0x180032bb5: mov rsi, rcx
    rsi = v30137;

    // 0x180032bc2: mov r10, rcx
    r10 = v30137;

    // 0x180032bc9: mov r8, r10
    r8 = v30249;

    // 0x180032bd0: mov rcx, r10
    rcx = v30249;

    // 0x180032bd7: mov rax, r8
    rax = v30255;

    // 0x180032be7: mov rdi, rdx
    rdi = v30135;

    // 0x180032c6e: mov rcx, rsi
    rcx = v30243;

    // 0x180032bb5: mov rsi, rcx
    rsi = v30405;

    // 0x180032bc2: mov r10, rcx
    r10 = v30405;

    // 0x180032bc9: mov r8, r10
    r8 = v30517;

    // 0x180032bd0: mov rcx, r10
    rcx = v30517;

    // 0x180032bd7: mov rax, r8
    rax = v30523;

    // 0x180032be7: mov rdi, rdx
    rdi = v30403;

    // 0x180032c6e: mov rcx, rsi
    rcx = v30511;

    // 0x180032bb5: mov rsi, rcx
    rsi = v30673;

    // 0x180032bc2: mov r10, rcx
    r10 = v30673;

    // 0x180032bc9: mov r8, r10
    r8 = v30785;

    // 0x180032bd0: mov rcx, r10
    rcx = v30785;

    // 0x180032bd7: mov rax, r8
    rax = v30791;

    // 0x180032be7: mov rdi, rdx
    rdi = v30671;

    // 0x180032c6e: mov rcx, rsi
    rcx = v30779;

    // 0x180032bb5: mov rsi, rcx
    rsi = v30941;

    // 0x180032bc2: mov r10, rcx
    r10 = v30941;

    // 0x180032bc9: mov r8, r10
    r8 = v31053;

    // 0x180032bd0: mov rcx, r10
    rcx = v31053;

    // 0x180032bd7: mov rax, r8
    rax = v31059;

    // 0x180032be7: mov rdi, rdx
    rdi = v30939;

    // 0x180032c6e: mov rcx, rsi
    rcx = v31047;

    // 0x180032bb5: mov rsi, rcx
    rsi = v31209;

    // 0x180032bc2: mov r10, rcx
    r10 = v31209;

    // 0x180032bc9: mov r8, r10
    r8 = v31321;

    // 0x180032bd0: mov rcx, r10
    rcx = v31321;

    // 0x180032bd7: mov rax, r8
    rax = v31327;

    // 0x180032be7: mov rdi, rdx
    rdi = v31207;

    // 0x180032c6e: mov rcx, rsi
    rcx = v31315;

    // 0x180032bb5: mov rsi, rcx
    rsi = v31477;

    // 0x180032bc2: mov r10, rcx
    r10 = v31477;

    // 0x180032bc9: mov r8, r10
    r8 = v31589;

    // 0x180032bd0: mov rcx, r10
    rcx = v31589;

    // 0x180032bd7: mov rax, r8
    rax = v31595;

    // 0x180032be7: mov rdi, rdx
    rdi = v31475;

    // 0x180032c6e: mov rcx, rsi
    rcx = v31583;

    // 0x180032bb5: mov rsi, rcx
    rsi = v31745;

    // 0x180032bc2: mov r10, rcx
    r10 = v31745;

    // 0x180032bc9: mov r8, r10
    r8 = v31857;

    // 0x180032bd0: mov rcx, r10
    rcx = v31857;

    // 0x180032bd7: mov rax, r8
    rax = v31863;

    // 0x180032be7: mov rdi, rdx
    rdi = v31743;

    // 0x180032c6e: mov rcx, rsi
    rcx = v31851;

    // 0x180032bb5: mov rsi, rcx
    rsi = v32013;

    // 0x180032bc2: mov r10, rcx
    r10 = v32013;

    // 0x180032bc9: mov r8, r10
    r8 = v32125;

    // 0x180032bd0: mov rcx, r10
    rcx = v32125;

    // 0x180032bd7: mov rax, r8
    rax = v32131;

    // 0x180032be7: mov rdi, rdx
    rdi = v32011;

    // 0x180032c6e: mov rcx, rsi
    rcx = v32119;

    // 0x180032bb5: mov rsi, rcx
    rsi = v32281;

    // 0x180032bc2: mov r10, rcx
    r10 = v32281;

    // 0x180032bc9: mov r8, r10
    r8 = v32393;

    // 0x180032bd0: mov rcx, r10
    rcx = v32393;

    // 0x180032bd7: mov rax, r8
    rax = v32399;

    // 0x180032be7: mov rdi, rdx
    rdi = v32279;

    // 0x180032c6e: mov rcx, rsi
    rcx = v32387;

    // 0x180032bb5: mov rsi, rcx
    rsi = v32549;

    // 0x180032bc2: mov r10, rcx
    r10 = v32549;

    // 0x180032bc9: mov r8, r10
    r8 = v32661;

    // 0x180032bd0: mov rcx, r10
    rcx = v32661;

    // 0x180032bd7: mov rax, r8
    rax = v32667;

    // 0x180032be7: mov rdi, rdx
    rdi = v32547;

    // 0x180032c6e: mov rcx, rsi
    rcx = v32655;

    // 0x180032bb5: mov rsi, rcx
    rsi = v32817;

    // 0x180032bc2: mov r10, rcx
    r10 = v32817;

    // 0x180032bc9: mov r8, r10
    r8 = v32929;

    // 0x180032bd0: mov rcx, r10
    rcx = v32929;

    // 0x180032bd7: mov rax, r8
    rax = v32935;

    // 0x180032be7: mov rdi, rdx
    rdi = v32815;

    // 0x180032c6e: mov rcx, rsi
    rcx = v32923;

    // 0x180032bb5: mov rsi, rcx
    rsi = v33085;

    // 0x180032bc2: mov r10, rcx
    r10 = v33085;

    // 0x180032bc9: mov r8, r10
    r8 = v33197;

    // 0x180032bd0: mov rcx, r10
    rcx = v33197;

    // 0x180032bd7: mov rax, r8
    rax = v33203;

    // 0x180032be7: mov rdi, rdx
    rdi = v33083;

    // 0x180032c6e: mov rcx, rsi
    rcx = v33191;

    // 0x180032bb5: mov rsi, rcx
    rsi = v33353;

    // 0x180032bc2: mov r10, rcx
    r10 = v33353;

    // 0x180032bc9: mov r8, r10
    r8 = v33465;

    // 0x180032bd0: mov rcx, r10
    rcx = v33465;

    // 0x180032bd7: mov rax, r8
    rax = v33471;

    // 0x180032be7: mov rdi, rdx
    rdi = v33351;

    // 0x180032c6e: mov rcx, rsi
    rcx = v33459;

    // 0x180032bb5: mov rsi, rcx
    rsi = v33621;

    // 0x180032bc2: mov r10, rcx
    r10 = v33621;

    // 0x180032bc9: mov r8, r10
    r8 = v33733;

    // 0x180032bd0: mov rcx, r10
    rcx = v33733;

    // 0x180032bd7: mov rax, r8
    rax = v33739;

    // 0x180032be7: mov rdi, rdx
    rdi = v33619;

    // 0x180032c6e: mov rcx, rsi
    rcx = v33727;

    // 0x180032bb5: mov rsi, rcx
    rsi = v33889;

    // 0x180032bc2: mov r10, rcx
    r10 = v33889;

    // 0x180032bc9: mov r8, r10
    r8 = v34001;

    // 0x180032bd0: mov rcx, r10
    rcx = v34001;

    // 0x180032bd7: mov rax, r8
    rax = v34007;

    // 0x180032be7: mov rdi, rdx
    rdi = v33887;

    // 0x180032c6e: mov rcx, rsi
    rcx = v33995;

    // 0x180032bb5: mov rsi, rcx
    rsi = v34157;

    // 0x180032bc2: mov r10, rcx
    r10 = v34157;

    // 0x180032bc9: mov r8, r10
    r8 = v34269;

    // 0x180032bd0: mov rcx, r10
    rcx = v34269;

    // 0x180032bd7: mov rax, r8
    rax = v34275;

    // 0x180032be7: mov rdi, rdx
    rdi = v34155;

    // 0x180032c6e: mov rcx, rsi
    rcx = v34263;

    // 0x180032bb5: mov rsi, rcx
    rsi = v34425;

    // 0x180032bc2: mov r10, rcx
    r10 = v34425;

    // 0x180032bc9: mov r8, r10
    r8 = v34537;

    // 0x180032bd0: mov rcx, r10
    rcx = v34537;

    // 0x180032bd7: mov rax, r8
    rax = v34543;

    // 0x180032be7: mov rdi, rdx
    rdi = v34423;

    // 0x180032c6e: mov rcx, rsi
    rcx = v34531;

    // 0x180032bb5: mov rsi, rcx
    rsi = v34693;

    // 0x180032bc2: mov r10, rcx
    r10 = v34693;

    // 0x180032bc9: mov r8, r10
    r8 = v34805;

    // 0x180032bd0: mov rcx, r10
    rcx = v34805;

    // 0x180032bd7: mov rax, r8
    rax = v34811;

    // 0x180032be7: mov rdi, rdx
    rdi = v34691;

    // 0x180032c6e: mov rcx, rsi
    rcx = v34799;

    // 0x180032bb5: mov rsi, rcx
    rsi = v34961;

    // 0x180032bc2: mov r10, rcx
    r10 = v34961;

    // 0x180032bc9: mov r8, r10
    r8 = v35073;

    // 0x180032bd0: mov rcx, r10
    rcx = v35073;

    // 0x180032bd7: mov rax, r8
    rax = v35079;

    // 0x180032be7: mov rdi, rdx
    rdi = v34959;

    // 0x180032c6e: mov rcx, rsi
    rcx = v35067;

    // 0x180032bb5: mov rsi, rcx
    rsi = v35229;

    // 0x180032bc2: mov r10, rcx
    r10 = v35229;

    // 0x180032bc9: mov r8, r10
    r8 = v35341;

    // 0x180032bd0: mov rcx, r10
    rcx = v35341;

    // 0x180032bd7: mov rax, r8
    rax = v35347;

    // 0x180032be7: mov rdi, rdx
    rdi = v35227;

    // 0x180032c6e: mov rcx, rsi
    rcx = v35335;

    // 0x180032bb5: mov rsi, rcx
    rsi = v35497;

    // 0x180032bc2: mov r10, rcx
    r10 = v35497;

    // 0x180032bc9: mov r8, r10
    r8 = v35609;

    // 0x180032bd0: mov rcx, r10
    rcx = v35609;

    // 0x180032bd7: mov rax, r8
    rax = v35615;

    // 0x180032be7: mov rdi, rdx
    rdi = v35495;

    // 0x180032c6e: mov rcx, rsi
    rcx = v35603;

    // 0x180032bb5: mov rsi, rcx
    rsi = v35765;

    // 0x180032bc2: mov r10, rcx
    r10 = v35765;

    // 0x180032bc9: mov r8, r10
    r8 = v35877;

    // 0x180032bd0: mov rcx, r10
    rcx = v35877;

    // 0x180032bd7: mov rax, r8
    rax = v35883;

    // 0x180032be7: mov rdi, rdx
    rdi = v35763;

    // 0x180032c6e: mov rcx, rsi
    rcx = v35871;

    // 0x180032bb5: mov rsi, rcx
    rsi = v36033;

    // 0x180032bc2: mov r10, rcx
    r10 = v36033;

    // 0x180032bc9: mov r8, r10
    r8 = v36145;

    // 0x180032bd0: mov rcx, r10
    rcx = v36145;

    // 0x180032bd7: mov rax, r8
    rax = v36151;

    // 0x180032be7: mov rdi, rdx
    rdi = v36031;

    // 0x180032c6e: mov rcx, rsi
    rcx = v36139;

    // 0x180032bb5: mov rsi, rcx
    rsi = v36301;

    // 0x180032bc2: mov r10, rcx
    r10 = v36301;

    // 0x180032bc9: mov r8, r10
    r8 = v36413;

    // 0x180032bd0: mov rcx, r10
    rcx = v36413;

    // 0x180032bd7: mov rax, r8
    rax = v36419;

    // 0x180032be7: mov rdi, rdx
    rdi = v36299;

    // 0x180032c6e: mov rcx, rsi
    rcx = v36407;

    // 0x180032bb5: mov rsi, rcx
    rsi = v36569;

    // 0x180032bc2: mov r10, rcx
    r10 = v36569;

    // 0x180032bc9: mov r8, r10
    r8 = v36681;

    // 0x180032bd0: mov rcx, r10
    rcx = v36681;

    // 0x180032bd7: mov rax, r8
    rax = v36687;

    // 0x180032be7: mov rdi, rdx
    rdi = v36567;

    // 0x180032c6e: mov rcx, rsi
    rcx = v36675;

    // 0x180032bb5: mov rsi, rcx
    rsi = v36837;

    // 0x180032bc2: mov r10, rcx
    r10 = v36837;

    // 0x180032bc9: mov r8, r10
    r8 = v36949;

    // 0x180032bd0: mov rcx, r10
    rcx = v36949;

    // 0x180032bd7: mov rax, r8
    rax = v36955;

    // 0x180032be7: mov rdi, rdx
    rdi = v36835;

    // 0x180032c6e: mov rcx, rsi
    rcx = v36943;

    // 0x180032bb5: mov rsi, rcx
    rsi = v37105;

    // 0x180032bc2: mov r10, rcx
    r10 = v37105;

    // 0x180032bc9: mov r8, r10
    r8 = v37217;

    // 0x180032bd0: mov rcx, r10
    rcx = v37217;

    // 0x180032bd7: mov rax, r8
    rax = v37223;

    // 0x180032be7: mov rdi, rdx
    rdi = v37103;

    // 0x180032c6e: mov rcx, rsi
    rcx = v37211;

    // 0x180032bb5: mov rsi, rcx
    rsi = v37373;

    // 0x180032bc2: mov r10, rcx
    r10 = v37373;

    // 0x180032bc9: mov r8, r10
    r8 = v37485;

    // 0x180032bd0: mov rcx, r10
    rcx = v37485;

    // 0x180032bd7: mov rax, r8
    rax = v37491;

    // 0x180032be7: mov rdi, rdx
    rdi = v37371;

    // 0x180032c6e: mov rcx, rsi
    rcx = v37479;

    // 0x180032bb5: mov rsi, rcx
    rsi = v37641;

    // 0x180032bc2: mov r10, rcx
    r10 = v37641;

    // 0x180032bc9: mov r8, r10
    r8 = v37753;

    // 0x180032bd0: mov rcx, r10
    rcx = v37753;

    // 0x180032bd7: mov rax, r8
    rax = v37759;

    // 0x180032be7: mov rdi, rdx
    rdi = v37639;

    // 0x180032c6e: mov rcx, rsi
    rcx = v37747;

    // 0x180032bb5: mov rsi, rcx
    rsi = v37909;

    // 0x180032bc2: mov r10, rcx
    r10 = v37909;

    // 0x180032bc9: mov r8, r10
    r8 = v38021;

    // 0x180032bd0: mov rcx, r10
    rcx = v38021;

    // 0x180032bd7: mov rax, r8
    rax = v38027;

    // 0x180032be7: mov rdi, rdx
    rdi = v37907;

    // 0x180032c6e: mov rcx, rsi
    rcx = v38015;

    // 0x180032bb5: mov rsi, rcx
    rsi = v38177;

    // 0x180032bc2: mov r10, rcx
    r10 = v38177;

    // 0x180032bc9: mov r8, r10
    r8 = v38289;

    // 0x180032bd0: mov rcx, r10
    rcx = v38289;

    // 0x180032bd7: mov rax, r8
    rax = v38295;

    // 0x180032be7: mov rdi, rdx
    rdi = v38175;

    // 0x180032c6e: mov rcx, rsi
    rcx = v38283;

    // 0x180032bb5: mov rsi, rcx
    rsi = v38445;

    // 0x180032bc2: mov r10, rcx
    r10 = v38445;

    // 0x180032bc9: mov r8, r10
    r8 = v38557;

    // 0x180032bd0: mov rcx, r10
    rcx = v38557;

    // 0x180032bd7: mov rax, r8
    rax = v38563;

    // 0x180032be7: mov rdi, rdx
    rdi = v38443;

    // 0x180032c6e: mov rcx, rsi
    rcx = v38551;

    // 0x180032bb5: mov rsi, rcx
    rsi = v38713;

    // 0x180032bc2: mov r10, rcx
    r10 = v38713;

    // 0x180032bc9: mov r8, r10
    r8 = v38825;

    // 0x180032bd0: mov rcx, r10
    rcx = v38825;

    // 0x180032bd7: mov rax, r8
    rax = v38831;

    // 0x180032be7: mov rdi, rdx
    rdi = v38711;

    // 0x180032c6e: mov rcx, rsi
    rcx = v38819;

    // 0x180032bb5: mov rsi, rcx
    rsi = v38981;

    // 0x180032bc2: mov r10, rcx
    r10 = v38981;

    // 0x180032bc9: mov r8, r10
    r8 = v39093;

    // 0x180032bd0: mov rcx, r10
    rcx = v39093;

    // 0x180032bd7: mov rax, r8
    rax = v39099;

    // 0x180032be7: mov rdi, rdx
    rdi = v38979;

    // 0x180032c6e: mov rcx, rsi
    rcx = v39087;

    // 0x180032bb5: mov rsi, rcx
    rsi = v39249;

    // 0x180032bc2: mov r10, rcx
    r10 = v39249;

    // 0x180032bc9: mov r8, r10
    r8 = v39361;

    // 0x180032bd0: mov rcx, r10
    rcx = v39361;

    // 0x180032bd7: mov rax, r8
    rax = v39367;

    // 0x180032be7: mov rdi, rdx
    rdi = v39247;

    // 0x180032c6e: mov rcx, rsi
    rcx = v39355;

    // 0x180032bb5: mov rsi, rcx
    rsi = v39517;

    // 0x180032bc2: mov r10, rcx
    r10 = v39517;

    // 0x180032bc9: mov r8, r10
    r8 = v39629;

    // 0x180032bd0: mov rcx, r10
    rcx = v39629;

    // 0x180032bd7: mov rax, r8
    rax = v39635;

    // 0x180032be7: mov rdi, rdx
    rdi = v39515;

    // 0x180032c6e: mov rcx, rsi
    rcx = v39623;

    // 0x180032bb5: mov rsi, rcx
    rsi = v39785;

    // 0x180032bc2: mov r10, rcx
    r10 = v39785;

    // 0x180032bc9: mov r8, r10
    r8 = v39897;

    // 0x180032bd0: mov rcx, r10
    rcx = v39897;

    // 0x180032bd7: mov rax, r8
    rax = v39903;

    // 0x180032be7: mov rdi, rdx
    rdi = v39783;

    // 0x180032c6e: mov rcx, rsi
    rcx = v39891;

    // 0x180032bb5: mov rsi, rcx
    rsi = v40053;

    // 0x180032bc2: mov r10, rcx
    r10 = v40053;

    // 0x180032bc9: mov r8, r10
    r8 = v40165;

    // 0x180032bd0: mov rcx, r10
    rcx = v40165;

    // 0x180032bd7: mov rax, r8
    rax = v40171;

    // 0x180032be7: mov rdi, rdx
    rdi = v40051;

    // 0x180032c6e: mov rcx, rsi
    rcx = v40159;

    // 0x180032bb5: mov rsi, rcx
    rsi = v40321;

    // 0x180032bc2: mov r10, rcx
    r10 = v40321;

    // 0x180032bc9: mov r8, r10
    r8 = v40433;

    // 0x180032bd0: mov rcx, r10
    rcx = v40433;

    // 0x180032bd7: mov rax, r8
    rax = v40439;

    // 0x180032be7: mov rdi, rdx
    rdi = v40319;

    // 0x180032c6e: mov rcx, rsi
    rcx = v40427;

    // 0x180032bb5: mov rsi, rcx
    rsi = v40589;

    // 0x180032bc2: mov r10, rcx
    r10 = v40589;

    // 0x180032bc9: mov r8, r10
    r8 = v40701;

    // 0x180032bd0: mov rcx, r10
    rcx = v40701;

    // 0x180032bd7: mov rax, r8
    rax = v40707;

    // 0x180032be7: mov rdi, rdx
    rdi = v40587;

    // 0x180032c6e: mov rcx, rsi
    rcx = v40695;

    // 0x180032bb5: mov rsi, rcx
    rsi = v40857;

    // 0x180032bc2: mov r10, rcx
    r10 = v40857;

    // 0x180032bc9: mov r8, r10
    r8 = v40969;

    // 0x180032bd0: mov rcx, r10
    rcx = v40969;

    // 0x180032bd7: mov rax, r8
    rax = v40975;

    // 0x180032be7: mov rdi, rdx
    rdi = v40855;

    // 0x180032c6e: mov rcx, rsi
    rcx = v40963;

    // 0x180032bb5: mov rsi, rcx
    rsi = v41125;

    // 0x180032bc2: mov r10, rcx
    r10 = v41125;

    // 0x180032bc9: mov r8, r10
    r8 = v41237;

    // 0x180032bd0: mov rcx, r10
    rcx = v41237;

    // 0x180032bd7: mov rax, r8
    rax = v41243;

    // 0x180032be7: mov rdi, rdx
    rdi = v41123;

    // 0x180032c6e: mov rcx, rsi
    rcx = v41231;

    // 0x180032bb5: mov rsi, rcx
    rsi = v41393;

    // 0x180032bc2: mov r10, rcx
    r10 = v41393;

    // 0x180032bc9: mov r8, r10
    r8 = v41505;

    // 0x180032bd0: mov rcx, r10
    rcx = v41505;

    // 0x180032bd7: mov rax, r8
    rax = v41511;

    // 0x180032be7: mov rdi, rdx
    rdi = v41391;

    // 0x180032c6e: mov rcx, rsi
    rcx = v41499;

    // 0x180032bb5: mov rsi, rcx
    rsi = v41661;

    // 0x180032bc2: mov r10, rcx
    r10 = v41661;

    // 0x180032bc9: mov r8, r10
    r8 = v41773;

    // 0x180032bd0: mov rcx, r10
    rcx = v41773;

    // 0x180032bd7: mov rax, r8
    rax = v41779;

    // 0x180032be7: mov rdi, rdx
    rdi = v41659;

    // 0x180032c6e: mov rcx, rsi
    rcx = v41767;

    // 0x180032bb5: mov rsi, rcx
    rsi = v41929;

    // 0x180032bc2: mov r10, rcx
    r10 = v41929;

    // 0x180032bc9: mov r8, r10
    r8 = v42041;

    // 0x180032bd0: mov rcx, r10
    rcx = v42041;

    // 0x180032bd7: mov rax, r8
    rax = v42047;

    // 0x180032be7: mov rdi, rdx
    rdi = v41927;

    // 0x180032c6e: mov rcx, rsi
    rcx = v42035;

    // 0x180032bb5: mov rsi, rcx
    rsi = v42197;

    // 0x180032bc2: mov r10, rcx
    r10 = v42197;

    // 0x180032bc9: mov r8, r10
    r8 = v42309;

    // 0x180032bd0: mov rcx, r10
    rcx = v42309;

    // 0x180032bd7: mov rax, r8
    rax = v42315;

    // 0x180032be7: mov rdi, rdx
    rdi = v42195;

    // 0x180032c6e: mov rcx, rsi
    rcx = v42303;

    // 0x180032bb5: mov rsi, rcx
    rsi = v42465;

    // 0x180032bc2: mov r10, rcx
    r10 = v42465;

    // 0x180032bc9: mov r8, r10
    r8 = v42577;

    // 0x180032bd0: mov rcx, r10
    rcx = v42577;

    // 0x180032bd7: mov rax, r8
    rax = v42583;

    // 0x180032be7: mov rdi, rdx
    rdi = v42463;

    // 0x180032c6e: mov rcx, rsi
    rcx = v42571;

    // 0x180032bb5: mov rsi, rcx
    rsi = v42733;

    // 0x180032bc2: mov r10, rcx
    r10 = v42733;

    // 0x180032bc9: mov r8, r10
    r8 = v42845;

    // 0x180032bd0: mov rcx, r10
    rcx = v42845;

    // 0x180032bd7: mov rax, r8
    rax = v42851;

    // 0x180032be7: mov rdi, rdx
    rdi = v42731;

    // 0x180032c6e: mov rcx, rsi
    rcx = v42839;

    // 0x180032bb5: mov rsi, rcx
    rsi = v43001;

    // 0x180032bc2: mov r10, rcx
    r10 = v43001;

    // 0x180032bc9: mov r8, r10
    r8 = v43113;

    // 0x180032bd0: mov rcx, r10
    rcx = v43113;

    // 0x180032bd7: mov rax, r8
    rax = v43119;

    // 0x180032be7: mov rdi, rdx
    rdi = v42999;

    // 0x180032c6e: mov rcx, rsi
    rcx = v43107;

    // 0x180032bb5: mov rsi, rcx
    rsi = v43269;

    // 0x180032bc2: mov r10, rcx
    r10 = v43269;

    // 0x180032bc9: mov r8, r10
    r8 = v43381;

    // 0x180032bd0: mov rcx, r10
    rcx = v43381;

    // 0x180032bd7: mov rax, r8
    rax = v43387;

    // 0x180032be7: mov rdi, rdx
    rdi = v43267;

    // 0x180032c6e: mov rcx, rsi
    rcx = v43375;

    // 0x180032bb5: mov rsi, rcx
    rsi = v43537;

    // 0x180032bc2: mov r10, rcx
    r10 = v43537;

    // 0x180032bc9: mov r8, r10
    r8 = v43649;

    // 0x180032bd0: mov rcx, r10
    rcx = v43649;

    // 0x180032bd7: mov rax, r8
    rax = v43655;

    // 0x180032be7: mov rdi, rdx
    rdi = v43535;

    // 0x180032c6e: mov rcx, rsi
    rcx = v43643;

    // 0x180032bb5: mov rsi, rcx
    rsi = v43805;

    // 0x180032bc2: mov r10, rcx
    r10 = v43805;

    // 0x180032bc9: mov r8, r10
    r8 = v43917;

    // 0x180032bd0: mov rcx, r10
    rcx = v43917;

    // 0x180032bd7: mov rax, r8
    rax = v43923;

    // 0x180032be7: mov rdi, rdx
    rdi = v43803;

    // 0x180032c6e: mov rcx, rsi
    rcx = v43911;

    // 0x180032bb5: mov rsi, rcx
    rsi = v44073;

    // 0x180032bc2: mov r10, rcx
    r10 = v44073;

    // 0x180032bc9: mov r8, r10
    r8 = v44185;

    // 0x180032bd0: mov rcx, r10
    rcx = v44185;

    // 0x180032bd7: mov rax, r8
    rax = v44191;

    // 0x180032be7: mov rdi, rdx
    rdi = v44071;

    // 0x180032c6e: mov rcx, rsi
    rcx = v44179;

    // 0x180032bb5: mov rsi, rcx
    rsi = v44341;

    // 0x180032bc2: mov r10, rcx
    r10 = v44341;

    // 0x180032bc9: mov r8, r10
    r8 = v44453;

    // 0x180032bd0: mov rcx, r10
    rcx = v44453;

    // 0x180032bd7: mov rax, r8
    rax = v44459;

    // 0x180032be7: mov rdi, rdx
    rdi = v44339;

    // 0x180032c6e: mov rcx, rsi
    rcx = v44447;

    // 0x180032bb5: mov rsi, rcx
    rsi = v44609;

    // 0x180032bc2: mov r10, rcx
    r10 = v44609;

    // 0x180032bc9: mov r8, r10
    r8 = v44721;

    // 0x180032bd0: mov rcx, r10
    rcx = v44721;

    // 0x180032bd7: mov rax, r8
    rax = v44727;

    // 0x180032be7: mov rdi, rdx
    rdi = v44607;

    // 0x180032c6e: mov rcx, rsi
    rcx = v44715;

    // 0x180032bb5: mov rsi, rcx
    rsi = v44877;

    // 0x180032bc2: mov r10, rcx
    r10 = v44877;

    // 0x180032bc9: mov r8, r10
    r8 = v44989;

    // 0x180032bd0: mov rcx, r10
    rcx = v44989;

    // 0x180032bd7: mov rax, r8
    rax = v44995;

    // 0x180032be7: mov rdi, rdx
    rdi = v44875;

    // 0x180032c6e: mov rcx, rsi
    rcx = v44983;

    // 0x180032bb5: mov rsi, rcx
    rsi = v45145;

    // 0x180032bc2: mov r10, rcx
    r10 = v45145;

    // 0x180032bc9: mov r8, r10
    r8 = v45257;

    // 0x180032bd0: mov rcx, r10
    rcx = v45257;

    // 0x180032bd7: mov rax, r8
    rax = v45263;

    // 0x180032be7: mov rdi, rdx
    rdi = v45143;

    // 0x180032c6e: mov rcx, rsi
    rcx = v45251;

    // 0x180032bb5: mov rsi, rcx
    rsi = v45413;

    // 0x180032bc2: mov r10, rcx
    r10 = v45413;

    // 0x180032bc9: mov r8, r10
    r8 = v45525;

    // 0x180032bd0: mov rcx, r10
    rcx = v45525;

    // 0x180032bd7: mov rax, r8
    rax = v45531;

    // 0x180032be7: mov rdi, rdx
    rdi = v45411;

    // 0x180032c6e: mov rcx, rsi
    rcx = v45519;

    // 0x180032bb5: mov rsi, rcx
    rsi = v45681;

    // 0x180032bc2: mov r10, rcx
    r10 = v45681;

    // 0x180032bc9: mov r8, r10
    r8 = v45793;

    // 0x180032bd0: mov rcx, r10
    rcx = v45793;

    // 0x180032bd7: mov rax, r8
    rax = v45799;

    // 0x180032be7: mov rdi, rdx
    rdi = v45679;

    // 0x180032c6e: mov rcx, rsi
    rcx = v45787;

    // 0x180032bb5: mov rsi, rcx
    rsi = v45949;

    // 0x180032bc2: mov r10, rcx
    r10 = v45949;

    // 0x180032bc9: mov r8, r10
    r8 = v46061;

    // 0x180032bd0: mov rcx, r10
    rcx = v46061;

    // 0x180032bd7: mov rax, r8
    rax = v46067;

    // 0x180032be7: mov rdi, rdx
    rdi = v45947;

    // 0x180032c6e: mov rcx, rsi
    rcx = v46055;

    // 0x180032bb5: mov rsi, rcx
    rsi = v46217;

    // 0x180032bc2: mov r10, rcx
    r10 = v46217;

    // 0x180032bc9: mov r8, r10
    r8 = v46329;

    // 0x180032bd0: mov rcx, r10
    rcx = v46329;

    // 0x180032bd7: mov rax, r8
    rax = v46335;

    // 0x180032be7: mov rdi, rdx
    rdi = v46215;

    // 0x180032c6e: mov rcx, rsi
    rcx = v46323;

    // 0x180032bb5: mov rsi, rcx
    rsi = v46485;

    // 0x180032bc2: mov r10, rcx
    r10 = v46485;

    // 0x180032bc9: mov r8, r10
    r8 = v46597;

    // 0x180032bd0: mov rcx, r10
    rcx = v46597;

    // 0x180032bd7: mov rax, r8
    rax = v46603;

    // 0x180032be7: mov rdi, rdx
    rdi = v46483;

    // 0x180032c6e: mov rcx, rsi
    rcx = v46591;

    // 0x180032bb5: mov rsi, rcx
    rsi = v46753;

    // 0x180032bc2: mov r10, rcx
    r10 = v46753;

    // 0x180032bc9: mov r8, r10
    r8 = v46865;

    // 0x180032bd0: mov rcx, r10
    rcx = v46865;

    // 0x180032bd7: mov rax, r8
    rax = v46871;

    // 0x180032be7: mov rdi, rdx
    rdi = v46751;

    // 0x180032c6e: mov rcx, rsi
    rcx = v46859;

    // 0x180032bb5: mov rsi, rcx
    rsi = v47021;

    // 0x180032bc2: mov r10, rcx
    r10 = v47021;

    // 0x180032bc9: mov r8, r10
    r8 = v47133;

    // 0x180032bd0: mov rcx, r10
    rcx = v47133;

    // 0x180032bd7: mov rax, r8
    rax = v47139;

    // 0x180032be7: mov rdi, rdx
    rdi = v47019;

    // 0x180032c6e: mov rcx, rsi
    rcx = v47127;

    // 0x180032bb5: mov rsi, rcx
    rsi = v47289;

    // 0x180032bc2: mov r10, rcx
    r10 = v47289;

    // 0x180032bc9: mov r8, r10
    r8 = v47401;

    // 0x180032bd0: mov rcx, r10
    rcx = v47401;

    // 0x180032bd7: mov rax, r8
    rax = v47407;

    // 0x180032be7: mov rdi, rdx
    rdi = v47287;

    // 0x180032c6e: mov rcx, rsi
    rcx = v47395;

    // 0x180032bb5: mov rsi, rcx
    rsi = v47557;

    // 0x180032bc2: mov r10, rcx
    r10 = v47557;

    // 0x180032bc9: mov r8, r10
    r8 = v47669;

    // 0x180032bd0: mov rcx, r10
    rcx = v47669;

    // 0x180032bd7: mov rax, r8
    rax = v47675;

    // 0x180032be7: mov rdi, rdx
    rdi = v47555;

    // 0x180032c6e: mov rcx, rsi
    rcx = v47663;

    // 0x180032bb5: mov rsi, rcx
    rsi = v47825;

    // 0x180032bc2: mov r10, rcx
    r10 = v47825;

    // 0x180032bc9: mov r8, r10
    r8 = v47937;

    // 0x180032bd0: mov rcx, r10
    rcx = v47937;

    // 0x180032bd7: mov rax, r8
    rax = v47943;

    // 0x180032be7: mov rdi, rdx
    rdi = v47823;

    // 0x180032c6e: mov rcx, rsi
    rcx = v47931;

    // 0x180032bb5: mov rsi, rcx
    rsi = v48093;

    // 0x180032bc2: mov r10, rcx
    r10 = v48093;

    // 0x180032bc9: mov r8, r10
    r8 = v48205;

    // 0x180032bd0: mov rcx, r10
    rcx = v48205;

    // 0x180032bd7: mov rax, r8
    rax = v48211;

    // 0x180032be7: mov rdi, rdx
    rdi = v48091;

    // 0x180032c6e: mov rcx, rsi
    rcx = v48199;

    // 0x180032bb5: mov rsi, rcx
    rsi = v48361;

    // 0x180032bc2: mov r10, rcx
    r10 = v48361;

    // 0x180032bc9: mov r8, r10
    r8 = v48473;

    // 0x180032bd0: mov rcx, r10
    rcx = v48473;

    // 0x180032bd7: mov rax, r8
    rax = v48479;

    // 0x180032be7: mov rdi, rdx
    rdi = v48359;

    // 0x180032c6e: mov rcx, rsi
    rcx = v48467;

    // 0x180032bb5: mov rsi, rcx
    rsi = v48629;

    // 0x180032bc2: mov r10, rcx
    r10 = v48629;

    // 0x180032bc9: mov r8, r10
    r8 = v48741;

    // 0x180032bd0: mov rcx, r10
    rcx = v48741;

    // 0x180032bd7: mov rax, r8
    rax = v48747;

    // 0x180032be7: mov rdi, rdx
    rdi = v48627;

    // 0x180032c6e: mov rcx, rsi
    rcx = v48735;

    // 0x180032bb5: mov rsi, rcx
    rsi = v48897;

    // 0x180032bc2: mov r10, rcx
    r10 = v48897;

    // 0x180032bc9: mov r8, r10
    r8 = v49009;

    // 0x180032bd0: mov rcx, r10
    rcx = v49009;

    // 0x180032bd7: mov rax, r8
    rax = v49015;

    // 0x180032be7: mov rdi, rdx
    rdi = v48895;

    // 0x180032c6e: mov rcx, rsi
    rcx = v49003;

    // 0x180032bb5: mov rsi, rcx
    rsi = v49165;

    // 0x180032bc2: mov r10, rcx
    r10 = v49165;

    // 0x180032bc9: mov r8, r10
    r8 = v49277;

    // 0x180032bd0: mov rcx, r10
    rcx = v49277;

    // 0x180032bd7: mov rax, r8
    rax = v49283;

    // 0x180032be7: mov rdi, rdx
    rdi = v49163;

    // 0x180032c6e: mov rcx, rsi
    rcx = v49271;

    // 0x180032bb5: mov rsi, rcx
    rsi = v49433;

    // 0x180032bc2: mov r10, rcx
    r10 = v49433;

    // 0x180032bc9: mov r8, r10
    r8 = v49545;

    // 0x180032bd0: mov rcx, r10
    rcx = v49545;

    // 0x180032bd7: mov rax, r8
    rax = v49551;

    // 0x180032be7: mov rdi, rdx
    rdi = v49431;

    // 0x180032c6e: mov rcx, rsi
    rcx = v49539;

    // 0x180032bb5: mov rsi, rcx
    rsi = v49701;

    // 0x180032bc2: mov r10, rcx
    r10 = v49701;

    // 0x180032bc9: mov r8, r10
    r8 = v49813;

    // 0x180032bd0: mov rcx, r10
    rcx = v49813;

    // 0x180032bd7: mov rax, r8
    rax = v49819;

    // 0x180032be7: mov rdi, rdx
    rdi = v49699;

    // 0x180032c6e: mov rcx, rsi
    rcx = v49807;

    // 0x180032bb5: mov rsi, rcx
    rsi = v49969;

    // 0x180032bc2: mov r10, rcx
    r10 = v49969;

    // 0x180032bc9: mov r8, r10
    r8 = v50081;

    // 0x180032bd0: mov rcx, r10
    rcx = v50081;

    // 0x180032bd7: mov rax, r8
    rax = v50087;

    // 0x180032be7: mov rdi, rdx
    rdi = v49967;

    // 0x180032c6e: mov rcx, rsi
    rcx = v50075;

    // 0x180032bb5: mov rsi, rcx
    rsi = v50237;

    // 0x180032bc2: mov r10, rcx
    r10 = v50237;

    // 0x180032bc9: mov r8, r10
    r8 = v50349;

    // 0x180032bd0: mov rcx, r10
    rcx = v50349;

    // 0x180032bd7: mov rax, r8
    rax = v50355;

    // 0x180032be7: mov rdi, rdx
    rdi = v50235;

    // 0x180032c6e: mov rcx, rsi
    rcx = v50343;

    // 0x180032bb5: mov rsi, rcx
    rsi = v50505;

    // 0x180032bc2: mov r10, rcx
    r10 = v50505;

    // 0x180032bc9: mov r8, r10
    r8 = v50617;

    // 0x180032bd0: mov rcx, r10
    rcx = v50617;

    // 0x180032bd7: mov rax, r8
    rax = v50623;

    // 0x180032be7: mov rdi, rdx
    rdi = v50503;

    // 0x180032c6e: mov rcx, rsi
    rcx = v50611;

    // 0x180032bb5: mov rsi, rcx
    rsi = v50773;

    // 0x180032bc2: mov r10, rcx
    r10 = v50773;

    // 0x180032bc9: mov r8, r10
    r8 = v50885;

    // 0x180032bd0: mov rcx, r10
    rcx = v50885;

    // 0x180032bd7: mov rax, r8
    rax = v50891;

    // 0x180032be7: mov rdi, rdx
    rdi = v50771;

    // 0x180032c6e: mov rcx, rsi
    rcx = v50879;

    // 0x180032bb5: mov rsi, rcx
    rsi = v51041;

    // 0x180032bc2: mov r10, rcx
    r10 = v51041;

    // 0x180032bc9: mov r8, r10
    r8 = v51153;

    // 0x180032bd0: mov rcx, r10
    rcx = v51153;

    // 0x180032bd7: mov rax, r8
    rax = v51159;

    // 0x180032be7: mov rdi, rdx
    rdi = v51039;

    // 0x180032c6e: mov rcx, rsi
    rcx = v51147;

    // 0x180032bb5: mov rsi, rcx
    rsi = v51309;

    // 0x180032bc2: mov r10, rcx
    r10 = v51309;

    // 0x180032bc9: mov r8, r10
    r8 = v51421;

    // 0x180032bd0: mov rcx, r10
    rcx = v51421;

    // 0x180032bd7: mov rax, r8
    rax = v51427;

    // 0x180032be7: mov rdi, rdx
    rdi = v51307;

    // 0x180032c6e: mov rcx, rsi
    rcx = v51415;

    // 0x180032bb5: mov rsi, rcx
    rsi = v51577;

    // 0x180032bc2: mov r10, rcx
    r10 = v51577;

    // 0x180032bc9: mov r8, r10
    r8 = v51689;

    // 0x180032bd0: mov rcx, r10
    rcx = v51689;

    // 0x180032bd7: mov rax, r8
    rax = v51695;

    // 0x180032be7: mov rdi, rdx
    rdi = v51575;

    // 0x180032c6e: mov rcx, rsi
    rcx = v51683;

    // 0x180032bb5: mov rsi, rcx
    rsi = v51845;

    // 0x180032bc2: mov r10, rcx
    r10 = v51845;

    // 0x180032bc9: mov r8, r10
    r8 = v51957;

    // 0x180032bd0: mov rcx, r10
    rcx = v51957;

    // 0x180032bd7: mov rax, r8
    rax = v51963;

    // 0x180032be7: mov rdi, rdx
    rdi = v51843;

    // 0x180032c6e: mov rcx, rsi
    rcx = v51951;

    // 0x180032bb5: mov rsi, rcx
    rsi = v52113;

    // 0x180032bc2: mov r10, rcx
    r10 = v52113;

    // 0x180032bc9: mov r8, r10
    r8 = v52225;

    // 0x180032bd0: mov rcx, r10
    rcx = v52225;

    // 0x180032bd7: mov rax, r8
    rax = v52231;

    // 0x180032be7: mov rdi, rdx
    rdi = v52111;

    // 0x180032c6e: mov rcx, rsi
    rcx = v52219;

    // 0x180032bb5: mov rsi, rcx
    rsi = v52381;

    // 0x180032bc2: mov r10, rcx
    r10 = v52381;

    // 0x180032bc9: mov r8, r10
    r8 = v52493;

    // 0x180032bd0: mov rcx, r10
    rcx = v52493;

    // 0x180032bd7: mov rax, r8
    rax = v52499;

    // 0x180032be7: mov rdi, rdx
    rdi = v52379;

    // 0x180032c6e: mov rcx, rsi
    rcx = v52487;

    // 0x180032bb5: mov rsi, rcx
    rsi = v52649;

    // 0x180032bc2: mov r10, rcx
    r10 = v52649;

    // 0x180032bc9: mov r8, r10
    r8 = v52761;

    // 0x180032bd0: mov rcx, r10
    rcx = v52761;

    // 0x180032bd7: mov rax, r8
    rax = v52767;

    // 0x180032be7: mov rdi, rdx
    rdi = v52647;

    // 0x180032c6e: mov rcx, rsi
    rcx = v52755;

    // 0x180032bb5: mov rsi, rcx
    rsi = v52917;

    // 0x180032bc2: mov r10, rcx
    r10 = v52917;

    // 0x180032bc9: mov r8, r10
    r8 = v53029;

    // 0x180032bd0: mov rcx, r10
    rcx = v53029;

    // 0x180032bd7: mov rax, r8
    rax = v53035;

    // 0x180032be7: mov rdi, rdx
    rdi = v52915;

    // 0x180032c6e: mov rcx, rsi
    rcx = v53023;

    // 0x180032bb5: mov rsi, rcx
    rsi = v53185;

    // 0x180032bc2: mov r10, rcx
    r10 = v53185;

    // 0x180032bc9: mov r8, r10
    r8 = v53297;

    // 0x180032bd0: mov rcx, r10
    rcx = v53297;

    // 0x180032bd7: mov rax, r8
    rax = v53303;

    // 0x180032be7: mov rdi, rdx
    rdi = v53183;

    // 0x180032c6e: mov rcx, rsi
    rcx = v53291;

    // 0x180032bb5: mov rsi, rcx
    rsi = v53453;

    // 0x180032bc2: mov r10, rcx
    r10 = v53453;

    // 0x180032bc9: mov r8, r10
    r8 = v53565;

    // 0x180032bd0: mov rcx, r10
    rcx = v53565;

    // 0x180032bd7: mov rax, r8
    rax = v53571;

    // 0x180032be7: mov rdi, rdx
    rdi = v53451;

    // 0x180032c6e: mov rcx, rsi
    rcx = v53559;

    // 0x180032bb5: mov rsi, rcx
    rsi = v53721;

    // 0x180032bc2: mov r10, rcx
    r10 = v53721;

    // 0x180032bc9: mov r8, r10
    r8 = v53833;

    // 0x180032bd0: mov rcx, r10
    rcx = v53833;

    // 0x180032bd7: mov rax, r8
    rax = v53839;

    // 0x180032be7: mov rdi, rdx
    rdi = v53719;

    // 0x180032c6e: mov rcx, rsi
    rcx = v53827;

    // 0x180032bb5: mov rsi, rcx
    rsi = v53989;

    // 0x180032bc2: mov r10, rcx
    r10 = v53989;

    // 0x180032bc9: mov r8, r10
    r8 = v54101;

    // 0x180032bd0: mov rcx, r10
    rcx = v54101;

    // 0x180032bd7: mov rax, r8
    rax = v54107;

    // 0x180032be7: mov rdi, rdx
    rdi = v53987;

    // 0x180032c6e: mov rcx, rsi
    rcx = v54095;

    // 0x180032bb5: mov rsi, rcx
    rsi = v54257;

    // 0x180032bc2: mov r10, rcx
    r10 = v54257;

    // 0x180032bc9: mov r8, r10
    r8 = v54369;

    // 0x180032bd0: mov rcx, r10
    rcx = v54369;

    // 0x180032bd7: mov rax, r8
    rax = v54375;

    // 0x180032be7: mov rdi, rdx
    rdi = v54255;

    // 0x180032c6e: mov rcx, rsi
    rcx = v54363;

    // 0x180032bb5: mov rsi, rcx
    rsi = v54525;

    // 0x180032bc2: mov r10, rcx
    r10 = v54525;

    // 0x180032bc9: mov r8, r10
    r8 = v54637;

    // 0x180032bd0: mov rcx, r10
    rcx = v54637;

    // 0x180032bd7: mov rax, r8
    rax = v54643;

    // 0x180032be7: mov rdi, rdx
    rdi = v54523;

    // 0x180032c6e: mov rcx, rsi
    rcx = v54631;

    // 0x180032bb5: mov rsi, rcx
    rsi = v54793;

    // 0x180032bc2: mov r10, rcx
    r10 = v54793;

    // 0x180032bc9: mov r8, r10
    r8 = v54905;

    // 0x180032bd0: mov rcx, r10
    rcx = v54905;

    // 0x180032bd7: mov rax, r8
    rax = v54911;

    // 0x180032be7: mov rdi, rdx
    rdi = v54791;

    // 0x180032c6e: mov rcx, rsi
    rcx = v54899;

    // 0x180032bb5: mov rsi, rcx
    rsi = v55061;

    // 0x180032bc2: mov r10, rcx
    r10 = v55061;

    // 0x180032bc9: mov r8, r10
    r8 = v55173;

    // 0x180032bd0: mov rcx, r10
    rcx = v55173;

    // 0x180032bd7: mov rax, r8
    rax = v55179;

    // 0x180032be7: mov rdi, rdx
    rdi = v55059;

    // 0x180032c6e: mov rcx, rsi
    rcx = v55167;

    // 0x180032bb5: mov rsi, rcx
    rsi = v55329;

    // 0x180032bc2: mov r10, rcx
    r10 = v55329;

    // 0x180032bc9: mov r8, r10
    r8 = v55441;

    // 0x180032bd0: mov rcx, r10
    rcx = v55441;

    // 0x180032bd7: mov rax, r8
    rax = v55447;

    // 0x180032be7: mov rdi, rdx
    rdi = v55327;

    // 0x180032c6e: mov rcx, rsi
    rcx = v55435;

    // 0x180032bb5: mov rsi, rcx
    rsi = v55597;

    // 0x180032bc2: mov r10, rcx
    r10 = v55597;

    // 0x180032bc9: mov r8, r10
    r8 = v55709;

    // 0x180032bd0: mov rcx, r10
    rcx = v55709;

    // 0x180032bd7: mov rax, r8
    rax = v55715;

    // 0x180032be7: mov rdi, rdx
    rdi = v55595;

    // 0x180032c6e: mov rcx, rsi
    rcx = v55703;

    // 0x180032bb5: mov rsi, rcx
    rsi = v55865;

    // 0x180032bc2: mov r10, rcx
    r10 = v55865;

    // 0x180032bc9: mov r8, r10
    r8 = v55977;

    // 0x180032bd0: mov rcx, r10
    rcx = v55977;

    // 0x180032bd7: mov rax, r8
    rax = v55983;

    // 0x180032be7: mov rdi, rdx
    rdi = v55863;

    // 0x180032c6e: mov rcx, rsi
    rcx = v55971;

    // 0x180032bb5: mov rsi, rcx
    rsi = v56133;

    // 0x180032bc2: mov r10, rcx
    r10 = v56133;

    // 0x180032bc9: mov r8, r10
    r8 = v56245;

    // 0x180032bd0: mov rcx, r10
    rcx = v56245;

    // 0x180032bd7: mov rax, r8
    rax = v56251;

    // 0x180032be7: mov rdi, rdx
    rdi = v56131;

    // 0x180032c6e: mov rcx, rsi
    rcx = v56239;

    // 0x180032bb5: mov rsi, rcx
    rsi = v56401;

    // 0x180032bc2: mov r10, rcx
    r10 = v56401;

    // 0x180032bc9: mov r8, r10
    r8 = v56513;

    // 0x180032bd0: mov rcx, r10
    rcx = v56513;

    // 0x180032bd7: mov rax, r8
    rax = v56519;

    // 0x180032be7: mov rdi, rdx
    rdi = v56399;

    // 0x180032c6e: mov rcx, rsi
    rcx = v56507;

    // 0x180032bb5: mov rsi, rcx
    rsi = v56669;

    // 0x180032bc2: mov r10, rcx
    r10 = v56669;

    // 0x180032bc9: mov r8, r10
    r8 = v56781;

    // 0x180032bd0: mov rcx, r10
    rcx = v56781;

    // 0x180032bd7: mov rax, r8
    rax = v56787;

    // 0x180032be7: mov rdi, rdx
    rdi = v56667;

    // 0x180032c6e: mov rcx, rsi
    rcx = v56775;

    // 0x180032bb5: mov rsi, rcx
    rsi = v56937;

    // 0x180032bc2: mov r10, rcx
    r10 = v56937;

    // 0x180032bc9: mov r8, r10
    r8 = v57049;

    // 0x180032bd0: mov rcx, r10
    rcx = v57049;

    // 0x180032bd7: mov rax, r8
    rax = v57055;

    // 0x180032be7: mov rdi, rdx
    rdi = v56935;

    // 0x180032c37: xor r14, rcx
    r14 = 0x30;

    // 0x180032c4f: sub r15, rcx
    r15 = 0x180032ba6;

    // 0x180032c67: sub r12, rcx
    r12 = 0x180185f38;

    // 0x180032c6a: mov rdx, qword ptr [rdi + 0x10]
    rdx = 0x0;

    // 0x180032c6e: mov rcx, rsi
    rcx = v57043;

    // 0x180032bb1: sub rsp, 0x20
    rsp = 0x7fff001fb5e0;

    // 0x180032bb5: mov rsi, rcx
    rsi = v57205;

    // 0x180032bb8: movabs r9, 0x94d049bb133111eb
    r9 = 0x94d049bb133111eb;

    // 0x180032bc2: mov r10, rcx
    r10 = v57205;

    // 0x180032bc5: imul r10, r9
    r10 = 0x795e619951c418f7;

    // 0x180032bc9: mov r8, r10
    r8 = v57317;

    // 0x180032bd0: mov rcx, r10
    rcx = v57317;

    // 0x180032bd7: mov rax, r8
    rax = v57323;

    // 0x180032be7: mov rdi, rdx
    rdi = v57203;

    // 0x180032bf1: xor rax, rsi
    rax = 0x22c1c49b56872999;

    // 0x180032bfe: xor r8, rsi
    r8 = 0x22c1c49b56872999;

    // 0x180032c0b: imul rcx, r8
    rcx = 0x70be84a45f05f02d;

    // 0x180032c0f: movabs rbx, 0xccab084338a7b098
    rbx = 0xccab084338a7b098;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t377;
    *(uint8_t*)0x7fff001fee4e = t378;
    *(uint8_t*)0x7fff001fee4d = t379;
    *(uint8_t*)0x7fff001fee4c = t380;
    *(uint8_t*)0x7fff001fee4b = t381;
    *(uint8_t*)0x7fff001fee4a = t382;
    *(uint8_t*)0x7fff001fee49 = t383;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t384;
    *(uint8_t*)0x7fff001fee7e = t385;
    *(uint8_t*)0x7fff001fee7d = t386;
    *(uint8_t*)0x7fff001fee7c = t387;
    *(uint8_t*)0x7fff001fee7b = t388;
    *(uint8_t*)0x7fff001fee7a = t389;
    *(uint8_t*)0x7fff001fee79 = t390;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t391;
    *(uint8_t*)0x7fff001fee26 = t392;
    *(uint8_t*)0x7fff001fee25 = t393;
    *(uint8_t*)0x7fff001fee24 = t394;
    *(uint8_t*)0x7fff001fee23 = t395;
    *(uint8_t*)0x7fff001fee22 = t396;
    *(uint8_t*)0x7fff001fee21 = t397;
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
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t398;
    *(uint8_t*)0x7fff001feebe = t399;
    *(uint8_t*)0x7fff001feebd = t400;
    *(uint8_t*)0x7fff001feebc = t401;
    *(uint8_t*)0x7fff001feebb = t402;
    *(uint8_t*)0x7fff001feeba = t403;
    *(uint8_t*)0x7fff001feeb9 = t404;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t405;
    *(uint8_t*)0x7fff001feec6 = t406;
    *(uint8_t*)0x7fff001feec5 = t407;
    *(uint8_t*)0x7fff001feec4 = t408;
    *(uint8_t*)0x7fff001feec3 = t409;
    *(uint8_t*)0x7fff001feec2 = t410;
    *(uint8_t*)0x7fff001feec1 = t411;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t412;
    *(uint8_t*)0x7fff001feee6 = t413;
    *(uint8_t*)0x7fff001feee5 = t414;
    *(uint8_t*)0x7fff001feee4 = t415;
    *(uint8_t*)0x7fff001feee3 = t416;
    *(uint8_t*)0x7fff001feee2 = t417;
    *(uint8_t*)0x7fff001feee1 = t418;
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
    *(uint8_t*)0x7fff001feeff = t419;
    *(uint8_t*)0x7fff001feefe = t420;
    *(uint8_t*)0x7fff001feefd = t421;
    *(uint8_t*)0x7fff001feefc = t422;
    *(uint8_t*)0x7fff001feefb = t423;
    *(uint8_t*)0x7fff001feefa = t424;
    *(uint8_t*)0x7fff001feef9 = t425;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t426;
    *(uint8_t*)0x7fff001fef0e = t427;
    *(uint8_t*)0x7fff001fef0d = t428;
    *(uint8_t*)0x7fff001fef0c = t429;
    *(uint8_t*)0x7fff001fef0b = t430;
    *(uint8_t*)0x7fff001fef0a = t431;
    *(uint8_t*)0x7fff001fef09 = t432;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t433;
    *(uint8_t*)0x7fff001fef36 = t434;
    *(uint8_t*)0x7fff001fef35 = t435;
    *(uint8_t*)0x7fff001fef34 = t436;
    *(uint8_t*)0x7fff001fef33 = t437;
    *(uint8_t*)0x7fff001fef32 = t438;
    *(uint8_t*)0x7fff001fef31 = t439;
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
    *(uint8_t*)0x7fff001fef67 = t440;
    *(uint8_t*)0x7fff001fef66 = t441;
    *(uint8_t*)0x7fff001fef65 = t442;
    *(uint8_t*)0x7fff001fef64 = t443;
    *(uint8_t*)0x7fff001fef63 = t444;
    *(uint8_t*)0x7fff001fef62 = t445;
    *(uint8_t*)0x7fff001fef61 = t446;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t447;
    *(uint8_t*)0x7fff001fef7e = t448;
    *(uint8_t*)0x7fff001fef7d = t449;
    *(uint8_t*)0x7fff001fef7c = t450;
    *(uint8_t*)0x7fff001fef7b = t451;
    *(uint8_t*)0x7fff001fef7a = t452;
    *(uint8_t*)0x7fff001fef79 = t453;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t454;
    *(uint8_t*)0x7fff001fefbe = t455;
    *(uint8_t*)0x7fff001fefbd = t456;
    *(uint8_t*)0x7fff001fefbc = t457;
    *(uint8_t*)0x7fff001fefbb = t458;
    *(uint8_t*)0x7fff001fefba = t459;
    *(uint8_t*)0x7fff001fefb9 = t460;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a1cd8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181586514: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181586525: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18137da55: push rbp
    *(uint8_t*)0x7fff001fee37 = t454;
    *(uint8_t*)0x7fff001fee36 = t455;
    *(uint8_t*)0x7fff001fee35 = t456;
    *(uint8_t*)0x7fff001fee34 = t457;
    *(uint8_t*)0x7fff001fee33 = t458;
    *(uint8_t*)0x7fff001fee32 = t459;
    *(uint8_t*)0x7fff001fee31 = t460;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18137da8a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4cc2415f929aecca;

    // 0x18137dabf: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x26326ce3297dd21c;

    // 0x18137dace: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x18137dafc: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v2941;

    // 0x18137db0e: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t461;
    *(uint8_t*)0x7fff001fecb6 = t462;
    *(uint8_t*)0x7fff001fecb5 = t463;
    *(uint8_t*)0x7fff001fecb4 = t464;
    *(uint8_t*)0x7fff001fecb3 = t465;
    *(uint8_t*)0x7fff001fecb2 = t466;
    *(uint8_t*)0x7fff001fecb1 = t467;
    *(uint64_t*)0x7fff001fecb0 = v2970;

    // 0x18137db21: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v2995;

    // 0x18137db2d: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t468;
    *(uint8_t*)0x7fff001fed56 = t469;
    *(uint8_t*)0x7fff001fed55 = t470;
    *(uint8_t*)0x7fff001fed54 = t471;
    *(uint8_t*)0x7fff001fed53 = t472;
    *(uint8_t*)0x7fff001fed52 = t473;
    *(uint8_t*)0x7fff001fed51 = t474;
    *(uint64_t*)0x7fff001fed50 = v3008;

    // 0x18137db3c: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t475;
    *(uint8_t*)0x7fff001fecae = t476;
    *(uint8_t*)0x7fff001fecad = t477;
    *(uint8_t*)0x7fff001fecac = t478;
    *(uint8_t*)0x7fff001fecab = t479;
    *(uint8_t*)0x7fff001fecaa = t480;
    *(uint8_t*)0x7fff001feca9 = t481;
    *(uint64_t*)0x7fff001feca8 = v3021;

    // 0x18137db4b: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t482;
    *(uint8_t*)0x7fff001feca6 = t483;
    *(uint8_t*)0x7fff001feca5 = t484;
    *(uint8_t*)0x7fff001feca4 = t485;
    *(uint8_t*)0x7fff001feca3 = t486;
    *(uint8_t*)0x7fff001feca2 = t487;
    *(uint8_t*)0x7fff001feca1 = t488;
    *(uint64_t*)0x7fff001feca0 = v3034;

    // 0x18137db5a: mov qword ptr [rbp - 0x198], rdi
    *(uint64_t*)0x7fff001fec98 = v3047;

    // 0x18137db69: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t489;
    *(uint8_t*)0x7fff001fec96 = t490;
    *(uint8_t*)0x7fff001fec95 = t491;
    *(uint8_t*)0x7fff001fec94 = t492;
    *(uint8_t*)0x7fff001fec93 = t493;
    *(uint8_t*)0x7fff001fec92 = t494;
    *(uint8_t*)0x7fff001fec91 = t495;
    *(uint64_t*)0x7fff001fec90 = v3060;

    // 0x18137db78: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3073;

    // 0x18137db87: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t496;
    *(uint8_t*)0x7fff001fec8e = t497;
    *(uint8_t*)0x7fff001fec8d = t498;
    *(uint8_t*)0x7fff001fec8c = t499;
    *(uint8_t*)0x7fff001fec8b = t500;
    *(uint8_t*)0x7fff001fec8a = t501;
    *(uint8_t*)0x7fff001fec89 = t502;
    *(uint64_t*)0x7fff001fec88 = v3086;

    // 0x18137db96: mov qword ptr [rbp - 0x1b8], rdi
    *(uint64_t*)0x7fff001fec78 = v3099;

    // 0x18137dba5: mov qword ptr [rbp - 0x1b0], rdi
    *(uint64_t*)0x7fff001fec80 = v3112;

    // 0x18137dbb4: mov qword ptr [rbp - 0x1c0], rdi
    *(uint64_t*)0x7fff001fec70 = v3125;

    // 0x18137dbed: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t503;
    *(uint8_t*)0x7fff001fee0e = t504;
    *(uint8_t*)0x7fff001fee0d = t505;
    *(uint8_t*)0x7fff001fee0c = t506;
    *(uint8_t*)0x7fff001fee0b = t507;
    *(uint8_t*)0x7fff001fee0a = t508;
    *(uint8_t*)0x7fff001fee09 = t509;
    *(uint64_t*)0x7fff001fee08 = v3161;

    // 0x18137dbf8: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t510;
    *(uint8_t*)0x7fff001fedf6 = t511;
    *(uint8_t*)0x7fff001fedf5 = t512;
    *(uint8_t*)0x7fff001fedf4 = t513;
    *(uint8_t*)0x7fff001fedf3 = t514;
    *(uint8_t*)0x7fff001fedf2 = t515;
    *(uint8_t*)0x7fff001fedf1 = t516;
    *(uint64_t*)0x7fff001fedf0 = v3155;

    // 0x18137dc0a: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t517;
    *(uint8_t*)0x7fff001fee16 = t518;
    *(uint8_t*)0x7fff001fee15 = t519;
    *(uint8_t*)0x7fff001fee14 = t520;
    *(uint8_t*)0x7fff001fee13 = t521;
    *(uint8_t*)0x7fff001fee12 = t522;
    *(uint8_t*)0x7fff001fee11 = t523;
    *(uint64_t*)0x7fff001fee10 = v3210;

    // 0x18137dc0e: add r8d, r9d
    *(bytes<0>*)<sym> = t524;

    // 0x18137dc14: cmp rsi, rdi
    *(bytes<0>*)<sym> = t525;

    // 0x18137dc26: cmp rsi, 8
    *(bytes<0>*)<sym> = t526;

    // 0x18137dc2a: adc r9d, r8d
    *(bytes<0>*)<sym> = t527;

    // 0x18137dc88: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v2875;

    // 0x18137dc9b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t528;
    *(uint8_t*)0x7fff001fedc6 = t529;
    *(uint8_t*)0x7fff001fedc5 = t530;
    *(uint8_t*)0x7fff001fedc4 = t531;
    *(uint8_t*)0x7fff001fedc3 = t532;
    *(uint8_t*)0x7fff001fedc2 = t533;
    *(uint8_t*)0x7fff001fedc1 = t534;
    *(uint64_t*)0x7fff001fedc0 = v3430;

    // 0x18137dcba: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x18137dcd4: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3449;

    // 0x18137dce5: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v3504;

    // 0x18137dd03: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3541;

    // 0x18137dd3e: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3481;

    // 0x18137dd58: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v3527;

    // 0x18137ddac: mov qword ptr [rbp - 0x170], rbx
    *(uint64_t*)0x7fff001fecc0 = v3140;

    // 0x18137ddb6: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3445;

    // 0x18137ddc0: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x18137de1b: cmp rbx, rax
    *(bytes<0>*)<sym> = v3773;

    // 0x18137de22: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18137de32: movdqu xmmword ptr [r12 + rax], xmm0
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint8_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint128_t*)0x7fff001ff150 = 0x0;

    // 0x18137de71: mov word ptr [rcx + r14], di
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint16_t*)0x7fff001ff164 = 0x0;

    // 0x18137dec1: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4083;

    // 0x18137ded8: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v3942;

    // 0x18137df01: mov dword ptr [rcx + r11], r9d
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint32_t*)0x7fff001ff160 = 0x0;

    // 0x18137df0c: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v4007;

    // 0x18137df25: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4203;

    // 0x18137df6f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18137df76: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v4307;

    // 0x18137dff6: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4430;

    // 0x18137e029: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x18137e08c: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4543;

    // 0x18137e0a5: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4549;

    // 0x18137e0f7: add eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t524;

    // 0x18137e0fe: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4771;

    // 0x18137e119: cmp qword ptr [rbp - 0x28], rcx
    *(bytes<0>*)<sym> = t535;

    // 0x18137e12b: cmp rdx, 8
    *(bytes<0>*)<sym> = t536;

    // 0x18137e12f: adc esi, eax
    *(bytes<0>*)<sym> = t537;

    // 0x18137e151: mov ecx, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x18137e157: lea eax, [r8 + rsi]
    *(bytes<0>*)<sym> = t539;

    // 0x18137e15e: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t540;
    *(uint8_t*)0x7fff001fecf6 = t541;
    *(uint8_t*)0x7fff001fecf5 = t542;
    *(uint8_t*)0x7fff001fecf4 = t543;
    *(uint8_t*)0x7fff001fecf3 = t544;
    *(uint8_t*)0x7fff001fecf2 = t545;
    *(uint8_t*)0x7fff001fecf1 = t546;
    *(uint64_t*)0x7fff001fecf0 = v4881;

    // 0x18137e167: lea r9d, [rcx + rcx]
    *(bytes<0>*)<sym> = t547;

    // 0x18137e173: mov r9d, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x18137e182: mov ebx, edi
    *(bytes<0>*)<sym> = t548;

    // 0x18137e18a: cmp sil, r9b
    *(bytes<0>*)<sym> = t549;

    // 0x18137e192: cmp sil, al
    *(bytes<0>*)<sym> = t550;

    // 0x18137e19c: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t551;
    *(uint8_t*)0x7fff001fee2f = t551;

    // 0x18137e212: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5144;

    // 0x18137e226: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t552;
    *(uint8_t*)0x7fff001fee0e = t553;
    *(uint8_t*)0x7fff001fee0d = t554;
    *(uint8_t*)0x7fff001fee0c = t555;
    *(uint8_t*)0x7fff001fee0b = t556;
    *(uint8_t*)0x7fff001fee0a = t557;
    *(uint8_t*)0x7fff001fee09 = t558;
    *(uint64_t*)0x7fff001fee08 = v5172;

    // 0x18137e22e: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = t559;
    *(uint8_t*)0x7fff001fee2c = t559;

    // 0x18137e261: mov qword ptr [rcx + r14], r15
    *(uint64_t*)0x7fff001fec60 = v4610;

    // 0x18137e270: mov qword ptr [rcx + r11], rax
    *(uint64_t*)0x7fff001fec60 = v5249;

    // 0x18137e27e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t560;
    *(uint8_t*)0x7fff001fedde = t561;
    *(uint8_t*)0x7fff001feddd = t562;
    *(uint8_t*)0x7fff001feddc = t563;
    *(uint8_t*)0x7fff001feddb = t564;
    *(uint8_t*)0x7fff001fedda = t565;
    *(uint8_t*)0x7fff001fedd9 = t566;
    *(uint64_t*)0x7fff001fedd8 = v5126;

    // 0x18137e293: mov byte ptr [rbp - 5], r15b
    *(uint8_t*)0x7fff001fee2b = t567;
    *(uint8_t*)0x7fff001fee2b = t567;

    // 0x18137e2c3: mov qword ptr [rcx + r13], rax
    *(uint64_t*)0x7fff001fec60 = v5249;

    // 0x18137e2ce: mov eax, r15d
    *(bytes<0>*)<sym> = t568;

    // 0x18137e2ec: mov dword ptr [rbp - 0x90], ebx
    *(uint32_t*)0x7fff001feda0 = t569;

    // 0x18137e2f2: movzx eax, al
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x18137e2f5: and eax, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x18137e2f7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t573;
    *(uint8_t*)0x7fff001fee06 = t574;
    *(uint8_t*)0x7fff001fee05 = t575;
    *(uint8_t*)0x7fff001fee04 = t576;
    *(uint8_t*)0x7fff001fee03 = t577;
    *(uint8_t*)0x7fff001fee02 = t578;
    *(uint8_t*)0x7fff001fee01 = t579;
    *(uint64_t*)0x7fff001fee00 = v5412;

    // 0x18137e347: movzx edx, word ptr [r10 + r13]
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x18137e3b9: cmp rdx, rcx
    *(bytes<0>*)<sym> = t582;

    // 0x18137e3c0: mov ebx, esi
    *(bytes<0>*)<sym> = t583;

    // 0x18137e3c2: mov dword ptr [rbp - 0x68], esi
    *(uint32_t*)0x7fff001fedc8 = t583;

    // 0x18137e3d2: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t584;
    *(uint8_t*)0x7fff001fedae = t585;
    *(uint8_t*)0x7fff001fedad = t586;
    *(uint8_t*)0x7fff001fedac = t587;
    *(uint8_t*)0x7fff001fedab = t588;
    *(uint8_t*)0x7fff001fedaa = t589;
    *(uint64_t*)0x7fff001feda8 = v5518;

    // 0x18137e407: cmp r9, rcx
    *(bytes<0>*)<sym> = t590;

    // 0x18137e40d: mov r10d, edx
    *(bytes<0>*)<sym> = t591;

    // 0x18137e410: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = t591;

    // 0x18137e451: cmp r9, rdx
    *(bytes<0>*)<sym> = t592;

    // 0x18137e45d: mov dword ptr [rbp - 0x60], esi
    *(uint32_t*)0x7fff001fedd0 = t593;

    // 0x18137e460: movzx edx, cl
    *(bytes<0>*)<sym> = t594;
    *(bytes<0>*)<sym> = t595;

    // 0x18137e463: and edx, esi
    *(bytes<0>*)<sym> = t596;

    // 0x18137e4ec: mov qword ptr [rbp - 0x178], r8
    *(uint64_t*)0x7fff001fecb8 = v5994;

    // 0x18137e54e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdf02663a1b90337e;

    // 0x18137e555: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v6120;

    // 0x18137e560: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18137e5a5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4bedfe4f6b303ac6;

    // 0x18137e5ac: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v6223;

    // 0x18137e5ba: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v6236;

    // 0x18137e602: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x21e406b7e1a7e81d;

    // 0x18137e609: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6340;

    // 0x18137e614: mov dword ptr [rbp - 0xbc], esi
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x18137e649: mov qword ptr [rbp - 0x168], r9
    *(uint64_t*)0x7fff001fecc8 = v6415;

    // 0x18137e669: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6455;

    // 0x18137e6df: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6591;

    // 0x18137e705: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa8c41ddf590e6036;

    // 0x18137e70c: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18137e74e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x25fb63910222afc1;

    // 0x18137e754: mov dword ptr [rbp - 0xb8], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18137e79d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3c1790ce6e3384a2;

    // 0x18137e7a6: mov dword ptr [rbp - 0xb4], edx
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x18137e7d8: mov qword ptr [rbp - 0x150], r11
    *(uint64_t*)0x7fff001fece0 = v6887;

    // 0x18137e7e5: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v6619;

    // 0x18137e827: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6986;

    // 0x18137e833: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v7008;

    // 0x18137e8db: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v7191;

    // 0x18137e925: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7e1c582dae0da928;

    // 0x18137e92f: movzx ecx, word ptr [r10 + rcx]
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t597;

    // 0x18137e934: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t598;
    *(uint8_t*)0x7fff001fed1e = t599;
    *(uint8_t*)0x7fff001fed1d = t600;
    *(uint8_t*)0x7fff001fed1c = t601;
    *(uint8_t*)0x7fff001fed1b = t602;
    *(uint8_t*)0x7fff001fed1a = t603;
    *(uint64_t*)0x7fff001fed18 = v7296;

    // 0x18137e94e: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v7315;

    // 0x18137e981: mov qword ptr [rbp - 0x138], r11
    *(uint64_t*)0x7fff001fecf8 = v7386;

    // 0x18137e9e3: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t604;
    *(uint8_t*)0x7fff001fed06 = t605;
    *(uint8_t*)0x7fff001fed05 = t606;
    *(uint8_t*)0x7fff001fed04 = t607;
    *(uint8_t*)0x7fff001fed03 = t608;
    *(uint8_t*)0x7fff001fed02 = t609;
    *(uint8_t*)0x7fff001fed01 = t610;
    *(uint64_t*)0x7fff001fed00 = v7501;

    // 0x18137ea4b: mov ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t591;

    // 0x18137ea51: and r15d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t611;

    // 0x18137ea6e: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t612;
    *(uint8_t*)0x7fff001fed0e = t613;
    *(uint8_t*)0x7fff001fed0d = t614;
    *(uint8_t*)0x7fff001fed0c = t615;
    *(uint8_t*)0x7fff001fed0b = t616;
    *(uint8_t*)0x7fff001fed0a = t617;
    *(uint8_t*)0x7fff001fed09 = t618;
    *(uint64_t*)0x7fff001fed08 = v7698;

    // 0x18137eac6: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v7835;

    // 0x18137eadb: movzx eax, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t619;

    // 0x18137eb2a: mov qword ptr [rax], r13
    *(uint64_t*)0x7fff001fee40 = v7835;

    // 0x18137eb2d: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t620;
    *(uint8_t*)0x7fff001fee7e = t621;
    *(uint8_t*)0x7fff001fee7d = t622;
    *(uint8_t*)0x7fff001fee7c = t623;
    *(uint8_t*)0x7fff001fee7b = t624;
    *(uint8_t*)0x7fff001fee7a = t625;
    *(uint8_t*)0x7fff001fee79 = t626;
    *(uint64_t*)0x7fff001fee78 = v7930;

    // 0x18137eb81: mov eax, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x18137eb84: shr eax, cl
    *(bytes<0>*)<sym> = t628;

    // 0x18137ec0e: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t629;
    *(uint8_t*)0x7fff001feebe = t630;
    *(uint8_t*)0x7fff001feebd = t631;
    *(uint8_t*)0x7fff001feebc = t632;
    *(uint8_t*)0x7fff001feebb = t633;
    *(uint8_t*)0x7fff001feeba = t634;
    *(uint8_t*)0x7fff001feeb9 = t635;
    *(uint64_t*)0x7fff001feeb8 = v8246;

    // 0x18137ecf8: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v7646;

    // 0x18137ed16: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v7691;

    // 0x18137ed21: mov qword ptr [r13 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t636;
    *(uint8_t*)0x7fff001feec6 = t637;
    *(uint8_t*)0x7fff001feec5 = t638;
    *(uint8_t*)0x7fff001feec4 = t639;
    *(uint8_t*)0x7fff001feec3 = t640;
    *(uint8_t*)0x7fff001feec2 = t641;
    *(uint8_t*)0x7fff001feec1 = t642;
    *(uint64_t*)0x7fff001feec0 = v8551;

    // 0x18137ed40: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v8582;

    // 0x18137ed47: mov qword ptr [r13 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t643;
    *(uint8_t*)0x7fff001fef0e = t644;
    *(uint8_t*)0x7fff001fef0d = t645;
    *(uint8_t*)0x7fff001fef0c = t646;
    *(uint8_t*)0x7fff001fef0b = t647;
    *(uint8_t*)0x7fff001fef0a = t648;
    *(uint8_t*)0x7fff001fef09 = t649;
    *(uint64_t*)0x7fff001fef08 = v8604;

    // 0x18137eed0: mov qword ptr [rdx + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v9016;

    // 0x18137eefb: mov qword ptr [rdx + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v9069;

    // 0x18137efa6: mov qword ptr [r13 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v9273;

    // 0x18137efc9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v9322;

    // 0x18137f10a: mov eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t569;

    // 0x18137f113: movzx edx, al
    *(bytes<0>*)<sym> = t650;
    *(bytes<0>*)<sym> = t651;

    // 0x18137f11c: mov edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t583;

    // 0x18137f11f: and edx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t652;

    // 0x18137f122: mov r8d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t591;

    // 0x18137f17f: mov qword ptr [r12 + 0x178], rbx
    *(uint8_t*)0x7fff001fefbf = t653;
    *(uint8_t*)0x7fff001fefbe = t654;
    *(uint8_t*)0x7fff001fefbd = t655;
    *(uint8_t*)0x7fff001fefbc = t656;
    *(uint8_t*)0x7fff001fefbb = t657;
    *(uint8_t*)0x7fff001fefba = t658;
    *(uint8_t*)0x7fff001fefb9 = t659;
    *(uint64_t*)0x7fff001fefb8 = v9376;

    // 0x18137f187: mov qword ptr [r12 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v9788;

    // 0x18137f18f: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v9778;

    // 0x18137f1bb: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v9847;

    // 0x18137f2ee: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10208;

    // 0x180ea6559: push rbp
    *(uint8_t*)0x7fff001fee37 = t660;
    *(uint8_t*)0x7fff001fee36 = t661;
    *(uint8_t*)0x7fff001fee35 = t662;
    *(uint8_t*)0x7fff001fee34 = t663;
    *(uint8_t*)0x7fff001fee33 = t664;
    *(uint8_t*)0x7fff001fee32 = t665;
    *(uint8_t*)0x7fff001fee31 = t666;
    *(uint64_t*)0x7fff001fee30 = v10475;

    // 0x180ea6568: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10502;

    // 0x180ea6574: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v10515;

    // 0x180ea6597: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfd209b163b3700a1;

    // 0x180ea65aa: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfd209b163b3700a2;

    // 0x180ea65d8: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10570;

    // 0x180ea65e8: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x9dafb57464423874;

    // 0x180ea660a: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t667;
    *(uint8_t*)0x7fff001fee0e = t668;
    *(uint8_t*)0x7fff001fee0d = t669;
    *(uint8_t*)0x7fff001fee0c = t670;
    *(uint8_t*)0x7fff001fee0b = t671;
    *(uint8_t*)0x7fff001fee0a = t672;
    *(uint8_t*)0x7fff001fee09 = t673;
    *(uint64_t*)0x7fff001fee08 = v10640;

    // 0x180ea6629: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t674;
    *(uint8_t*)0x7fff001fed26 = t675;
    *(uint8_t*)0x7fff001fed25 = t676;
    *(uint8_t*)0x7fff001fed24 = t677;
    *(uint8_t*)0x7fff001fed23 = t678;
    *(uint8_t*)0x7fff001fed22 = t679;
    *(uint8_t*)0x7fff001fed21 = t680;
    *(uint64_t*)0x7fff001fed20 = v10700;

    // 0x180ea6638: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v10721;

    // 0x180ea6646: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v10638;

    // 0x180ea6652: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t681;
    *(uint8_t*)0x7fff001fed1e = t682;
    *(uint8_t*)0x7fff001fed1d = t683;
    *(uint8_t*)0x7fff001fed1c = t684;
    *(uint8_t*)0x7fff001fed1b = t685;
    *(uint8_t*)0x7fff001fed1a = t686;
    *(uint8_t*)0x7fff001fed19 = t687;
    *(uint64_t*)0x7fff001fed18 = v10759;

    // 0x180ea666a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t688;
    *(uint8_t*)0x7fff001fedce = t689;
    *(uint8_t*)0x7fff001fedcd = t690;
    *(uint8_t*)0x7fff001fedcc = t691;
    *(uint8_t*)0x7fff001fedcb = t692;
    *(uint8_t*)0x7fff001fedca = t693;
    *(uint8_t*)0x7fff001fedc9 = t694;
    *(uint64_t*)0x7fff001fedc8 = v10774;

    // 0x180ea6676: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t695;
    *(uint8_t*)0x7fff001fedb6 = t696;
    *(uint8_t*)0x7fff001fedb5 = t697;
    *(uint8_t*)0x7fff001fedb4 = t698;
    *(uint8_t*)0x7fff001fedb3 = t699;
    *(uint8_t*)0x7fff001fedb2 = t700;
    *(uint8_t*)0x7fff001fedb1 = t701;
    *(uint64_t*)0x7fff001fedb0 = v10787;

    // 0x180ea6682: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t702;
    *(uint8_t*)0x7fff001fecf6 = t703;
    *(uint8_t*)0x7fff001fecf5 = t704;
    *(uint8_t*)0x7fff001fecf4 = t705;
    *(uint8_t*)0x7fff001fecf3 = t706;
    *(uint8_t*)0x7fff001fecf2 = t707;
    *(uint8_t*)0x7fff001fecf1 = t708;
    *(uint64_t*)0x7fff001fecf0 = v10800;

    // 0x180ea6691: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v10813;

    // 0x180ea66a0: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v10826;

    // 0x180ea66af: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t709;
    *(uint8_t*)0x7fff001fecd6 = t710;
    *(uint8_t*)0x7fff001fecd5 = t711;
    *(uint8_t*)0x7fff001fecd4 = t712;
    *(uint8_t*)0x7fff001fecd3 = t713;
    *(uint8_t*)0x7fff001fecd2 = t714;
    *(uint8_t*)0x7fff001fecd1 = t715;
    *(uint64_t*)0x7fff001fecd0 = v10839;

    // 0x180ea66c6: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v10854;

    // 0x180ea66d5: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v10867;

    // 0x180ea6700: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10882;

    // 0x180ea6708: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v10919;

    // 0x180ea6713: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x180ea672d: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v10989;

    // 0x180ea6734: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea67e5: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11213;

    // 0x180ea67e9: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v9796;

    // 0x180ea6801: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v11252;

    // 0x180ea681e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea6825: mov dword ptr [rbp - 0x60], edi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x180ea6835: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10852;

    // 0x180ea686b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea6872: mov qword ptr [rbp - 0x158], r13
    *(uint64_t*)0x7fff001fecd8 = v11402;

    // 0x180ea68b5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea68c4: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x180ea68d8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa5de2b9f9b9c16a9;

    // 0x180ea68db: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180ea68eb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa5de2b9f9b9c16aa;

    // 0x180ea68f8: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v11549;

    // 0x180ea6926: movups xmmword ptr [rax + rdx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x180ea696b: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v11672;

    // 0x180ea6983: mov qword ptr [rdx + rsi], r9
    *(uint64_t*)0x7fff001fecb0 = v11672;

    // 0x180ea69af: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v11767;

    // 0x180ea69bd: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v10528;

    // 0x180ea69d8: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v11812;

    // 0x180ea69fc: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x69;
    *(uint8_t*)0x7fff001fed6e = 0x34;
    *(uint8_t*)0x7fff001fed6d = 0xbd;
    *(uint8_t*)0x7fff001fed6c = 0x13;
    *(uint8_t*)0x7fff001fed6b = 0x89;
    *(uint8_t*)0x7fff001fed6a = 0xa8;
    *(uint8_t*)0x7fff001fed69 = 0x1f;
    *(uint64_t*)0x7fff001fed68 = v11858;

    // 0x180ea6a1f: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11901;

    // 0x180ea6a4c: cmp rbx, rdx
    *(bytes<0>*)<sym> = v11929;

    // 0x180ea6a75: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t716;
    *(uint8_t*)0x7fff001fed56 = t717;
    *(uint8_t*)0x7fff001fed55 = t718;
    *(uint8_t*)0x7fff001fed54 = t719;
    *(uint8_t*)0x7fff001fed53 = t720;
    *(uint8_t*)0x7fff001fed52 = t721;
    *(uint8_t*)0x7fff001fed51 = t722;
    *(uint64_t*)0x7fff001fed50 = v12012;

    // 0x180ea6ac7: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xa2;
    *(uint8_t*)0x7fff001fed7e = 0xf4;
    *(uint8_t*)0x7fff001fed7d = 0x4a;
    *(uint8_t*)0x7fff001fed7c = 0x92;
    *(uint8_t*)0x7fff001fed7b = 0x92;
    *(uint8_t*)0x7fff001fed7a = 0x78;
    *(uint8_t*)0x7fff001fed79 = 0x40;
    *(uint64_t*)0x7fff001fed78 = v12103;

    // 0x180ea6b86: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v12322;

    // 0x180ea6b98: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t723;
    *(uint8_t*)0x7fff001fed06 = t724;
    *(uint8_t*)0x7fff001fed05 = t725;
    *(uint8_t*)0x7fff001fed04 = t726;
    *(uint8_t*)0x7fff001fed03 = t727;
    *(uint8_t*)0x7fff001fed02 = t728;
    *(uint8_t*)0x7fff001fed01 = t729;
    *(uint64_t*)0x7fff001fed00 = v12353;

    // 0x180ea6bed: cmp r11, rcx
    *(bytes<0>*)<sym> = t730;

    // 0x180ea6bf8: and ecx, edx
    *(bytes<0>*)<sym> = t731;

    // 0x180ea6bfd: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t732;
    *(uint8_t*)0x7fff001fed16 = t733;
    *(uint8_t*)0x7fff001fed15 = t734;
    *(uint8_t*)0x7fff001fed14 = t735;
    *(uint8_t*)0x7fff001fed13 = t736;
    *(uint8_t*)0x7fff001fed12 = t737;
    *(uint8_t*)0x7fff001fed11 = t738;
    *(uint64_t*)0x7fff001fed10 = v12470;

    // 0x180ea6c33: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v12541;

    // 0x180ea6c4a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12569;

    // 0x180ea6c7b: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v12629;

    // 0x180ea6cf5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t739;
    *(uint8_t*)0x7fff001fed8e = t740;
    *(uint8_t*)0x7fff001fed8d = t741;
    *(uint8_t*)0x7fff001fed8c = t742;
    *(uint8_t*)0x7fff001fed8b = t743;
    *(uint8_t*)0x7fff001fed8a = t744;
    *(uint8_t*)0x7fff001fed89 = t745;
    *(uint64_t*)0x7fff001fed88 = v12772;

    // 0x180ea6d60: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t746;
    *(uint8_t*)0x7fff001fed86 = t747;
    *(uint8_t*)0x7fff001fed85 = t748;
    *(uint8_t*)0x7fff001fed84 = t749;
    *(uint8_t*)0x7fff001fed83 = t750;
    *(uint8_t*)0x7fff001fed82 = t751;
    *(uint8_t*)0x7fff001fed81 = t752;
    *(uint64_t*)0x7fff001fed80 = v12892;

    // 0x180ea6d81: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t753;
    *(uint8_t*)0x7fff001fed96 = t754;
    *(uint8_t*)0x7fff001fed95 = t755;
    *(uint8_t*)0x7fff001fed94 = t756;
    *(uint8_t*)0x7fff001fed93 = t757;
    *(uint8_t*)0x7fff001fed92 = t758;
    *(uint8_t*)0x7fff001fed91 = t759;
    *(uint64_t*)0x7fff001fed90 = v12932;

    // 0x180ea6d8e: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12059;

    // 0x180ea6da8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12984;

    // 0x180ea6def: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t760;
    *(uint8_t*)0x7fff001fed4e = t761;
    *(uint8_t*)0x7fff001fed4d = t762;
    *(uint8_t*)0x7fff001fed4c = t763;
    *(uint8_t*)0x7fff001fed4b = t764;
    *(uint8_t*)0x7fff001fed4a = t765;
    *(uint8_t*)0x7fff001fed49 = t766;
    *(uint64_t*)0x7fff001fed48 = v13077;

    // 0x180ea6dfc: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t767;
    *(uint8_t*)0x7fff001feda6 = t768;
    *(uint8_t*)0x7fff001feda5 = t769;
    *(uint8_t*)0x7fff001feda4 = t770;
    *(uint8_t*)0x7fff001feda3 = t771;
    *(uint8_t*)0x7fff001feda2 = t772;
    *(uint8_t*)0x7fff001feda1 = t773;
    *(uint64_t*)0x7fff001feda0 = v12693;

    // 0x180ea6ebe: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v13321;

    // 0x180ea6eec: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13376;

    // 0x180ea6f2f: mov qword ptr [rcx + r14], r12
    *(uint64_t*)0x7fff001fecb0 = v13444;

    // 0x180ea6f41: mov qword ptr [rbx + r14], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xa2;
    *(uint8_t*)0x7fff001fecb6 = 0xf4;
    *(uint8_t*)0x7fff001fecb5 = 0x4a;
    *(uint8_t*)0x7fff001fecb4 = 0x92;
    *(uint8_t*)0x7fff001fecb3 = 0x92;
    *(uint8_t*)0x7fff001fecb2 = 0x78;
    *(uint8_t*)0x7fff001fecb1 = 0x40;
    *(uint64_t*)0x7fff001fecb0 = v13459;

    // 0x180ea6f5f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3fad9eb2da06452d;

    // 0x180ea6fd1: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v13520;

    // 0x180ea6fdc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t774;
    *(uint8_t*)0x7fff001fee26 = t775;
    *(uint8_t*)0x7fff001fee25 = t776;
    *(uint8_t*)0x7fff001fee24 = t777;
    *(uint8_t*)0x7fff001fee23 = t778;
    *(uint8_t*)0x7fff001fee22 = t779;
    *(uint8_t*)0x7fff001fee21 = t780;
    *(uint64_t*)0x7fff001fee20 = v13670;

    // 0x180ea7017: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea701e: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea704b: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea7051: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea7060: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ea71be: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t781;
    *(uint8_t*)0x7fff001fee46 = t782;
    *(uint8_t*)0x7fff001fee45 = t783;
    *(uint8_t*)0x7fff001fee44 = t784;
    *(uint8_t*)0x7fff001fee43 = t785;
    *(uint8_t*)0x7fff001fee42 = t786;
    *(uint8_t*)0x7fff001fee41 = t787;
    *(uint64_t*)0x7fff001fee40 = v14314;

    // 0x180ea71c2: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t788;
    *(uint8_t*)0x7fff001fee7e = t789;
    *(uint8_t*)0x7fff001fee7d = t790;
    *(uint8_t*)0x7fff001fee7c = t791;
    *(uint8_t*)0x7fff001fee7b = t792;
    *(uint8_t*)0x7fff001fee7a = t793;
    *(uint8_t*)0x7fff001fee79 = t794;
    *(uint64_t*)0x7fff001fee78 = v13979;

    // 0x180ea71c7: mov qword ptr [r12 + 0x78], rsi
    *(uint64_t*)0x7fff001feeb8 = v14155;

    // 0x180ea71cc: mov qword ptr [r12 + 0x80], r11
    *(uint64_t*)0x7fff001feec0 = v14275;

    // 0x180ea71ea: movzx ecx, cl
    *(bytes<0>*)<sym> = t795;
    *(bytes<0>*)<sym> = t796;

    // 0x180ea71fb: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t797;
    *(uint8_t*)0x7fff001feefe = t798;
    *(uint8_t*)0x7fff001feefd = t799;
    *(uint8_t*)0x7fff001feefc = t800;
    *(uint8_t*)0x7fff001feefb = t801;
    *(uint8_t*)0x7fff001feefa = t802;
    *(uint8_t*)0x7fff001feef9 = t803;
    *(uint64_t*)0x7fff001feef8 = v14397;

    // 0x180ea7226: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t804;
    *(uint8_t*)0x7fff001fef36 = t805;
    *(uint8_t*)0x7fff001fef35 = t806;
    *(uint8_t*)0x7fff001fef34 = t807;
    *(uint8_t*)0x7fff001fef33 = t808;
    *(uint8_t*)0x7fff001fef32 = t809;
    *(uint8_t*)0x7fff001fef31 = t810;
    *(uint64_t*)0x7fff001fef30 = v14432;

    // 0x180ea72ba: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v14582;

    // 0x180ea732b: mov qword ptr [r12 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v14702;

    // 0x180ea7411: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t811;
    *(uint8_t*)0x7fff001fef7e = t812;
    *(uint8_t*)0x7fff001fef7d = t813;
    *(uint8_t*)0x7fff001fef7c = t814;
    *(uint8_t*)0x7fff001fef7b = t815;
    *(uint8_t*)0x7fff001fef7a = t816;
    *(uint8_t*)0x7fff001fef79 = t817;
    *(uint64_t*)0x7fff001fef78 = v14987;

    // 0x180ea7501: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15168;

    // 0x180ea7528: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v15351;

    // 0x180ea7530: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v15338;

    // 0x180ea75b8: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v15503;

    // 0x180ea75db: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v15530;

    // 0x180ea75fe: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v15557;

    // 0x180ea7634: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t818;
    *(uint8_t*)0x7fff001feff6 = t819;
    *(uint8_t*)0x7fff001feff5 = t820;
    *(uint8_t*)0x7fff001feff4 = t821;
    *(uint8_t*)0x7fff001feff3 = t822;
    *(uint8_t*)0x7fff001feff2 = t823;
    *(uint8_t*)0x7fff001feff1 = t824;
    *(uint64_t*)0x7fff001feff0 = v15612;

    // 0x1804064b3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x1804064b8;

    // 0x1804064c0: call 0x180032ba6
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x1804064c5;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001feff7 = t825;
    *(uint8_t*)0x7fff001feff6 = t826;
    *(uint8_t*)0x7fff001feff5 = t827;
    *(uint8_t*)0x7fff001feff4 = t828;
    *(uint8_t*)0x7fff001feff3 = t829;
    *(uint8_t*)0x7fff001feff2 = t830;
    *(uint8_t*)0x7fff001feff1 = t831;
    *(uint64_t*)0x7fff001feff0 = v15891;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fefef = t832;
    *(uint8_t*)0x7fff001fefee = t833;
    *(uint8_t*)0x7fff001fefed = t834;
    *(uint8_t*)0x7fff001fefec = t835;
    *(uint8_t*)0x7fff001fefeb = t836;
    *(uint8_t*)0x7fff001fefea = t837;
    *(uint8_t*)0x7fff001fefe9 = t838;
    *(uint64_t*)0x7fff001fefe8 = v15895;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fefe7 = t839;
    *(uint8_t*)0x7fff001fefe6 = t840;
    *(uint8_t*)0x7fff001fefe5 = t841;
    *(uint8_t*)0x7fff001fefe4 = t842;
    *(uint8_t*)0x7fff001fefe3 = t843;
    *(uint8_t*)0x7fff001fefe2 = t844;
    *(uint8_t*)0x7fff001fefe1 = t845;
    *(uint64_t*)0x7fff001fefe0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v15905;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x61;
    *(uint8_t*)0x7fff001fefd6 = 0x9;
    *(uint8_t*)0x7fff001fefd5 = 0xf0;
    *(uint8_t*)0x7fff001fefd4 = 0xcd;
    *(uint8_t*)0x7fff001fefd3 = 0x39;
    *(uint8_t*)0x7fff001fefd2 = 0x87;
    *(uint8_t*)0x7fff001fefd1 = 0x42;
    *(uint64_t*)0x7fff001fefd0 = v15911;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fefcf = t846;
    *(uint8_t*)0x7fff001fefce = t847;
    *(uint8_t*)0x7fff001fefcd = t848;
    *(uint8_t*)0x7fff001fefcc = t849;
    *(uint8_t*)0x7fff001fefcb = t850;
    *(uint8_t*)0x7fff001fefca = t851;
    *(uint8_t*)0x7fff001fefc9 = t852;
    *(uint64_t*)0x7fff001fefc8 = v15869;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fefc7 = t853;
    *(uint8_t*)0x7fff001fefc6 = t854;
    *(uint8_t*)0x7fff001fefc5 = t855;
    *(uint8_t*)0x7fff001fefc4 = t856;
    *(uint8_t*)0x7fff001fefc3 = t857;
    *(uint8_t*)0x7fff001fefc2 = t858;
    *(uint8_t*)0x7fff001fefc1 = t859;
    *(uint64_t*)0x7fff001fefc0 = v15903;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x3;
    *(uint8_t*)0x7fff001fef99 = 0x2c;
    *(uint64_t*)0x7fff001fef98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x80;
    *(uint8_t*)0x7fff001fef92 = 0x3;
    *(uint8_t*)0x7fff001fef91 = 0x2b;
    *(uint64_t*)0x7fff001fef90 = v16175;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v16160;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fef87 = t839;
    *(uint8_t*)0x7fff001fef86 = t840;
    *(uint8_t*)0x7fff001fef85 = t841;
    *(uint8_t*)0x7fff001fef84 = t842;
    *(uint8_t*)0x7fff001fef83 = t843;
    *(uint8_t*)0x7fff001fef82 = t844;
    *(uint8_t*)0x7fff001fef81 = t845;
    *(uint64_t*)0x7fff001fef80 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x18;
    *(uint8_t*)0x7fff001fef79 = 0x5f;
    *(uint64_t*)0x7fff001fef78 = v16191;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fef77 = 0x3d;
    *(uint8_t*)0x7fff001fef76 = 0xba;
    *(uint8_t*)0x7fff001fef75 = 0xe1;
    *(uint8_t*)0x7fff001fef74 = 0x58;
    *(uint8_t*)0x7fff001fef73 = 0x2e;
    *(uint8_t*)0x7fff001fef72 = 0x83;
    *(uint8_t*)0x7fff001fef71 = 0x6;
    *(uint64_t*)0x7fff001fef70 = v16039;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v16085;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fef67 = 0x81;
    *(uint8_t*)0x7fff001fef66 = 0xaf;
    *(uint8_t*)0x7fff001fef65 = 0x6d;
    *(uint8_t*)0x7fff001fef64 = 0xbf;
    *(uint8_t*)0x7fff001fef63 = 0x49;
    *(uint8_t*)0x7fff001fef62 = 0x21;
    *(uint8_t*)0x7fff001fef61 = 0x46;
    *(uint64_t*)0x7fff001fef60 = v16145;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x80;
    *(uint8_t*)0x7fff001fef3a = 0x3;
    *(uint8_t*)0x7fff001fef39 = 0x2c;
    *(uint64_t*)0x7fff001fef38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x1;
    *(uint8_t*)0x7fff001fef33 = 0x80;
    *(uint8_t*)0x7fff001fef32 = 0x3;
    *(uint8_t*)0x7fff001fef31 = 0x2b;
    *(uint64_t*)0x7fff001fef30 = v16443;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v16428;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fef27 = t839;
    *(uint8_t*)0x7fff001fef26 = t840;
    *(uint8_t*)0x7fff001fef25 = t841;
    *(uint8_t*)0x7fff001fef24 = t842;
    *(uint8_t*)0x7fff001fef23 = t843;
    *(uint8_t*)0x7fff001fef22 = t844;
    *(uint8_t*)0x7fff001fef21 = t845;
    *(uint64_t*)0x7fff001fef20 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x18;
    *(uint8_t*)0x7fff001fef19 = 0x5f;
    *(uint64_t*)0x7fff001fef18 = v16459;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fef17 = 0x3d;
    *(uint8_t*)0x7fff001fef16 = 0xba;
    *(uint8_t*)0x7fff001fef15 = 0xe1;
    *(uint8_t*)0x7fff001fef14 = 0x58;
    *(uint8_t*)0x7fff001fef13 = 0x2e;
    *(uint8_t*)0x7fff001fef12 = 0x83;
    *(uint8_t*)0x7fff001fef11 = 0x6;
    *(uint64_t*)0x7fff001fef10 = v16307;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v16353;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fef07 = 0x81;
    *(uint8_t*)0x7fff001fef06 = 0xaf;
    *(uint8_t*)0x7fff001fef05 = 0x6d;
    *(uint8_t*)0x7fff001fef04 = 0xbf;
    *(uint8_t*)0x7fff001fef03 = 0x49;
    *(uint8_t*)0x7fff001fef02 = 0x21;
    *(uint8_t*)0x7fff001fef01 = 0x46;
    *(uint64_t*)0x7fff001fef00 = v16413;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x80;
    *(uint8_t*)0x7fff001feeda = 0x3;
    *(uint8_t*)0x7fff001feed9 = 0x2c;
    *(uint64_t*)0x7fff001feed8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x1;
    *(uint8_t*)0x7fff001feed3 = 0x80;
    *(uint8_t*)0x7fff001feed2 = 0x3;
    *(uint8_t*)0x7fff001feed1 = 0x2b;
    *(uint64_t*)0x7fff001feed0 = v16711;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v16696;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001feec7 = t839;
    *(uint8_t*)0x7fff001feec6 = t840;
    *(uint8_t*)0x7fff001feec5 = t841;
    *(uint8_t*)0x7fff001feec4 = t842;
    *(uint8_t*)0x7fff001feec3 = t843;
    *(uint8_t*)0x7fff001feec2 = t844;
    *(uint8_t*)0x7fff001feec1 = t845;
    *(uint64_t*)0x7fff001feec0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x80;
    *(uint8_t*)0x7fff001feeba = 0x18;
    *(uint8_t*)0x7fff001feeb9 = 0x5f;
    *(uint64_t*)0x7fff001feeb8 = v16727;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001feeb7 = 0x3d;
    *(uint8_t*)0x7fff001feeb6 = 0xba;
    *(uint8_t*)0x7fff001feeb5 = 0xe1;
    *(uint8_t*)0x7fff001feeb4 = 0x58;
    *(uint8_t*)0x7fff001feeb3 = 0x2e;
    *(uint8_t*)0x7fff001feeb2 = 0x83;
    *(uint8_t*)0x7fff001feeb1 = 0x6;
    *(uint64_t*)0x7fff001feeb0 = v16575;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v16621;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001feea7 = 0x81;
    *(uint8_t*)0x7fff001feea6 = 0xaf;
    *(uint8_t*)0x7fff001feea5 = 0x6d;
    *(uint8_t*)0x7fff001feea4 = 0xbf;
    *(uint8_t*)0x7fff001feea3 = 0x49;
    *(uint8_t*)0x7fff001feea2 = 0x21;
    *(uint8_t*)0x7fff001feea1 = 0x46;
    *(uint64_t*)0x7fff001feea0 = v16681;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x80;
    *(uint8_t*)0x7fff001fee7a = 0x3;
    *(uint8_t*)0x7fff001fee79 = 0x2c;
    *(uint64_t*)0x7fff001fee78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x80;
    *(uint8_t*)0x7fff001fee72 = 0x3;
    *(uint8_t*)0x7fff001fee71 = 0x2b;
    *(uint64_t*)0x7fff001fee70 = v16979;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v16964;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fee67 = t839;
    *(uint8_t*)0x7fff001fee66 = t840;
    *(uint8_t*)0x7fff001fee65 = t841;
    *(uint8_t*)0x7fff001fee64 = t842;
    *(uint8_t*)0x7fff001fee63 = t843;
    *(uint8_t*)0x7fff001fee62 = t844;
    *(uint8_t*)0x7fff001fee61 = t845;
    *(uint64_t*)0x7fff001fee60 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x1;
    *(uint8_t*)0x7fff001fee5b = 0x80;
    *(uint8_t*)0x7fff001fee5a = 0x18;
    *(uint8_t*)0x7fff001fee59 = 0x5f;
    *(uint64_t*)0x7fff001fee58 = v16995;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fee57 = 0x3d;
    *(uint8_t*)0x7fff001fee56 = 0xba;
    *(uint8_t*)0x7fff001fee55 = 0xe1;
    *(uint8_t*)0x7fff001fee54 = 0x58;
    *(uint8_t*)0x7fff001fee53 = 0x2e;
    *(uint8_t*)0x7fff001fee52 = 0x83;
    *(uint8_t*)0x7fff001fee51 = 0x6;
    *(uint64_t*)0x7fff001fee50 = v16843;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v16889;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fee47 = 0x81;
    *(uint8_t*)0x7fff001fee46 = 0xaf;
    *(uint8_t*)0x7fff001fee45 = 0x6d;
    *(uint8_t*)0x7fff001fee44 = 0xbf;
    *(uint8_t*)0x7fff001fee43 = 0x49;
    *(uint8_t*)0x7fff001fee42 = 0x21;
    *(uint8_t*)0x7fff001fee41 = 0x46;
    *(uint64_t*)0x7fff001fee40 = v16949;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x80;
    *(uint8_t*)0x7fff001fee1a = 0x3;
    *(uint8_t*)0x7fff001fee19 = 0x2c;
    *(uint64_t*)0x7fff001fee18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x80;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x2b;
    *(uint64_t*)0x7fff001fee10 = v17247;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v17232;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fee07 = t839;
    *(uint8_t*)0x7fff001fee06 = t840;
    *(uint8_t*)0x7fff001fee05 = t841;
    *(uint8_t*)0x7fff001fee04 = t842;
    *(uint8_t*)0x7fff001fee03 = t843;
    *(uint8_t*)0x7fff001fee02 = t844;
    *(uint8_t*)0x7fff001fee01 = t845;
    *(uint64_t*)0x7fff001fee00 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x80;
    *(uint8_t*)0x7fff001fedfa = 0x18;
    *(uint8_t*)0x7fff001fedf9 = 0x5f;
    *(uint64_t*)0x7fff001fedf8 = v17263;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fedf7 = 0x3d;
    *(uint8_t*)0x7fff001fedf6 = 0xba;
    *(uint8_t*)0x7fff001fedf5 = 0xe1;
    *(uint8_t*)0x7fff001fedf4 = 0x58;
    *(uint8_t*)0x7fff001fedf3 = 0x2e;
    *(uint8_t*)0x7fff001fedf2 = 0x83;
    *(uint8_t*)0x7fff001fedf1 = 0x6;
    *(uint64_t*)0x7fff001fedf0 = v17111;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v17157;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fede7 = 0x81;
    *(uint8_t*)0x7fff001fede6 = 0xaf;
    *(uint8_t*)0x7fff001fede5 = 0x6d;
    *(uint8_t*)0x7fff001fede4 = 0xbf;
    *(uint8_t*)0x7fff001fede3 = 0x49;
    *(uint8_t*)0x7fff001fede2 = 0x21;
    *(uint8_t*)0x7fff001fede1 = 0x46;
    *(uint64_t*)0x7fff001fede0 = v17217;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x80;
    *(uint8_t*)0x7fff001fedba = 0x3;
    *(uint8_t*)0x7fff001fedb9 = 0x2c;
    *(uint64_t*)0x7fff001fedb8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x80;
    *(uint8_t*)0x7fff001fedb2 = 0x3;
    *(uint8_t*)0x7fff001fedb1 = 0x2b;
    *(uint64_t*)0x7fff001fedb0 = v17515;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v17500;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001feda7 = t839;
    *(uint8_t*)0x7fff001feda6 = t840;
    *(uint8_t*)0x7fff001feda5 = t841;
    *(uint8_t*)0x7fff001feda4 = t842;
    *(uint8_t*)0x7fff001feda3 = t843;
    *(uint8_t*)0x7fff001feda2 = t844;
    *(uint8_t*)0x7fff001feda1 = t845;
    *(uint64_t*)0x7fff001feda0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x80;
    *(uint8_t*)0x7fff001fed9a = 0x18;
    *(uint8_t*)0x7fff001fed99 = 0x5f;
    *(uint64_t*)0x7fff001fed98 = v17531;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fed97 = 0x3d;
    *(uint8_t*)0x7fff001fed96 = 0xba;
    *(uint8_t*)0x7fff001fed95 = 0xe1;
    *(uint8_t*)0x7fff001fed94 = 0x58;
    *(uint8_t*)0x7fff001fed93 = 0x2e;
    *(uint8_t*)0x7fff001fed92 = 0x83;
    *(uint8_t*)0x7fff001fed91 = 0x6;
    *(uint64_t*)0x7fff001fed90 = v17379;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v17425;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fed87 = 0x81;
    *(uint8_t*)0x7fff001fed86 = 0xaf;
    *(uint8_t*)0x7fff001fed85 = 0x6d;
    *(uint8_t*)0x7fff001fed84 = 0xbf;
    *(uint8_t*)0x7fff001fed83 = 0x49;
    *(uint8_t*)0x7fff001fed82 = 0x21;
    *(uint8_t*)0x7fff001fed81 = 0x46;
    *(uint64_t*)0x7fff001fed80 = v17485;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x80;
    *(uint8_t*)0x7fff001fed5a = 0x3;
    *(uint8_t*)0x7fff001fed59 = 0x2c;
    *(uint64_t*)0x7fff001fed58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x80;
    *(uint8_t*)0x7fff001fed52 = 0x3;
    *(uint8_t*)0x7fff001fed51 = 0x2b;
    *(uint64_t*)0x7fff001fed50 = v17783;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17768;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fed47 = t839;
    *(uint8_t*)0x7fff001fed46 = t840;
    *(uint8_t*)0x7fff001fed45 = t841;
    *(uint8_t*)0x7fff001fed44 = t842;
    *(uint8_t*)0x7fff001fed43 = t843;
    *(uint8_t*)0x7fff001fed42 = t844;
    *(uint8_t*)0x7fff001fed41 = t845;
    *(uint64_t*)0x7fff001fed40 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x80;
    *(uint8_t*)0x7fff001fed3a = 0x18;
    *(uint8_t*)0x7fff001fed39 = 0x5f;
    *(uint64_t*)0x7fff001fed38 = v17799;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fed37 = 0x3d;
    *(uint8_t*)0x7fff001fed36 = 0xba;
    *(uint8_t*)0x7fff001fed35 = 0xe1;
    *(uint8_t*)0x7fff001fed34 = 0x58;
    *(uint8_t*)0x7fff001fed33 = 0x2e;
    *(uint8_t*)0x7fff001fed32 = 0x83;
    *(uint8_t*)0x7fff001fed31 = 0x6;
    *(uint64_t*)0x7fff001fed30 = v17647;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v17693;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fed27 = 0x81;
    *(uint8_t*)0x7fff001fed26 = 0xaf;
    *(uint8_t*)0x7fff001fed25 = 0x6d;
    *(uint8_t*)0x7fff001fed24 = 0xbf;
    *(uint8_t*)0x7fff001fed23 = 0x49;
    *(uint8_t*)0x7fff001fed22 = 0x21;
    *(uint8_t*)0x7fff001fed21 = 0x46;
    *(uint64_t*)0x7fff001fed20 = v17753;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x80;
    *(uint8_t*)0x7fff001fecfa = 0x3;
    *(uint8_t*)0x7fff001fecf9 = 0x2c;
    *(uint64_t*)0x7fff001fecf8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x80;
    *(uint8_t*)0x7fff001fecf2 = 0x3;
    *(uint8_t*)0x7fff001fecf1 = 0x2b;
    *(uint64_t*)0x7fff001fecf0 = v18051;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v18036;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fece7 = t839;
    *(uint8_t*)0x7fff001fece6 = t840;
    *(uint8_t*)0x7fff001fece5 = t841;
    *(uint8_t*)0x7fff001fece4 = t842;
    *(uint8_t*)0x7fff001fece3 = t843;
    *(uint8_t*)0x7fff001fece2 = t844;
    *(uint8_t*)0x7fff001fece1 = t845;
    *(uint64_t*)0x7fff001fece0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x80;
    *(uint8_t*)0x7fff001fecda = 0x18;
    *(uint8_t*)0x7fff001fecd9 = 0x5f;
    *(uint64_t*)0x7fff001fecd8 = v18067;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fecd7 = 0x3d;
    *(uint8_t*)0x7fff001fecd6 = 0xba;
    *(uint8_t*)0x7fff001fecd5 = 0xe1;
    *(uint8_t*)0x7fff001fecd4 = 0x58;
    *(uint8_t*)0x7fff001fecd3 = 0x2e;
    *(uint8_t*)0x7fff001fecd2 = 0x83;
    *(uint8_t*)0x7fff001fecd1 = 0x6;
    *(uint64_t*)0x7fff001fecd0 = v17915;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v17961;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fecc7 = 0x81;
    *(uint8_t*)0x7fff001fecc6 = 0xaf;
    *(uint8_t*)0x7fff001fecc5 = 0x6d;
    *(uint8_t*)0x7fff001fecc4 = 0xbf;
    *(uint8_t*)0x7fff001fecc3 = 0x49;
    *(uint8_t*)0x7fff001fecc2 = 0x21;
    *(uint8_t*)0x7fff001fecc1 = 0x46;
    *(uint64_t*)0x7fff001fecc0 = v18021;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x80;
    *(uint8_t*)0x7fff001fec9a = 0x3;
    *(uint8_t*)0x7fff001fec99 = 0x2c;
    *(uint64_t*)0x7fff001fec98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x80;
    *(uint8_t*)0x7fff001fec92 = 0x3;
    *(uint8_t*)0x7fff001fec91 = 0x2b;
    *(uint64_t*)0x7fff001fec90 = v18319;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v18304;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fec87 = t839;
    *(uint8_t*)0x7fff001fec86 = t840;
    *(uint8_t*)0x7fff001fec85 = t841;
    *(uint8_t*)0x7fff001fec84 = t842;
    *(uint8_t*)0x7fff001fec83 = t843;
    *(uint8_t*)0x7fff001fec82 = t844;
    *(uint8_t*)0x7fff001fec81 = t845;
    *(uint64_t*)0x7fff001fec80 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x80;
    *(uint8_t*)0x7fff001fec7a = 0x18;
    *(uint8_t*)0x7fff001fec79 = 0x5f;
    *(uint64_t*)0x7fff001fec78 = v18335;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fec77 = 0x3d;
    *(uint8_t*)0x7fff001fec76 = 0xba;
    *(uint8_t*)0x7fff001fec75 = 0xe1;
    *(uint8_t*)0x7fff001fec74 = 0x58;
    *(uint8_t*)0x7fff001fec73 = 0x2e;
    *(uint8_t*)0x7fff001fec72 = 0x83;
    *(uint8_t*)0x7fff001fec71 = 0x6;
    *(uint64_t*)0x7fff001fec70 = v18183;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v18229;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fec67 = 0x81;
    *(uint8_t*)0x7fff001fec66 = 0xaf;
    *(uint8_t*)0x7fff001fec65 = 0x6d;
    *(uint8_t*)0x7fff001fec64 = 0xbf;
    *(uint8_t*)0x7fff001fec63 = 0x49;
    *(uint8_t*)0x7fff001fec62 = 0x21;
    *(uint8_t*)0x7fff001fec61 = 0x46;
    *(uint64_t*)0x7fff001fec60 = v18289;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint8_t*)0x7fff001fec3b = 0x80;
    *(uint8_t*)0x7fff001fec3a = 0x3;
    *(uint8_t*)0x7fff001fec39 = 0x2c;
    *(uint64_t*)0x7fff001fec38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x80;
    *(uint8_t*)0x7fff001fec32 = 0x3;
    *(uint8_t*)0x7fff001fec31 = 0x2b;
    *(uint64_t*)0x7fff001fec30 = v18587;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v18572;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fec27 = t839;
    *(uint8_t*)0x7fff001fec26 = t840;
    *(uint8_t*)0x7fff001fec25 = t841;
    *(uint8_t*)0x7fff001fec24 = t842;
    *(uint8_t*)0x7fff001fec23 = t843;
    *(uint8_t*)0x7fff001fec22 = t844;
    *(uint8_t*)0x7fff001fec21 = t845;
    *(uint64_t*)0x7fff001fec20 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x1;
    *(uint8_t*)0x7fff001fec1b = 0x80;
    *(uint8_t*)0x7fff001fec1a = 0x18;
    *(uint8_t*)0x7fff001fec19 = 0x5f;
    *(uint64_t*)0x7fff001fec18 = v18603;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fec17 = 0x3d;
    *(uint8_t*)0x7fff001fec16 = 0xba;
    *(uint8_t*)0x7fff001fec15 = 0xe1;
    *(uint8_t*)0x7fff001fec14 = 0x58;
    *(uint8_t*)0x7fff001fec13 = 0x2e;
    *(uint8_t*)0x7fff001fec12 = 0x83;
    *(uint8_t*)0x7fff001fec11 = 0x6;
    *(uint64_t*)0x7fff001fec10 = v18451;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v18497;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fec07 = 0x81;
    *(uint8_t*)0x7fff001fec06 = 0xaf;
    *(uint8_t*)0x7fff001fec05 = 0x6d;
    *(uint8_t*)0x7fff001fec04 = 0xbf;
    *(uint8_t*)0x7fff001fec03 = 0x49;
    *(uint8_t*)0x7fff001fec02 = 0x21;
    *(uint8_t*)0x7fff001fec01 = 0x46;
    *(uint64_t*)0x7fff001fec00 = v18557;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x1;
    *(uint8_t*)0x7fff001febdb = 0x80;
    *(uint8_t*)0x7fff001febda = 0x3;
    *(uint8_t*)0x7fff001febd9 = 0x2c;
    *(uint64_t*)0x7fff001febd8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x1;
    *(uint8_t*)0x7fff001febd3 = 0x80;
    *(uint8_t*)0x7fff001febd2 = 0x3;
    *(uint8_t*)0x7fff001febd1 = 0x2b;
    *(uint64_t*)0x7fff001febd0 = v18855;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v18840;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001febc7 = t839;
    *(uint8_t*)0x7fff001febc6 = t840;
    *(uint8_t*)0x7fff001febc5 = t841;
    *(uint8_t*)0x7fff001febc4 = t842;
    *(uint8_t*)0x7fff001febc3 = t843;
    *(uint8_t*)0x7fff001febc2 = t844;
    *(uint8_t*)0x7fff001febc1 = t845;
    *(uint64_t*)0x7fff001febc0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x1;
    *(uint8_t*)0x7fff001febbb = 0x80;
    *(uint8_t*)0x7fff001febba = 0x18;
    *(uint8_t*)0x7fff001febb9 = 0x5f;
    *(uint64_t*)0x7fff001febb8 = v18871;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001febb7 = 0x3d;
    *(uint8_t*)0x7fff001febb6 = 0xba;
    *(uint8_t*)0x7fff001febb5 = 0xe1;
    *(uint8_t*)0x7fff001febb4 = 0x58;
    *(uint8_t*)0x7fff001febb3 = 0x2e;
    *(uint8_t*)0x7fff001febb2 = 0x83;
    *(uint8_t*)0x7fff001febb1 = 0x6;
    *(uint64_t*)0x7fff001febb0 = v18719;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v18765;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001feba7 = 0x81;
    *(uint8_t*)0x7fff001feba6 = 0xaf;
    *(uint8_t*)0x7fff001feba5 = 0x6d;
    *(uint8_t*)0x7fff001feba4 = 0xbf;
    *(uint8_t*)0x7fff001feba3 = 0x49;
    *(uint8_t*)0x7fff001feba2 = 0x21;
    *(uint8_t*)0x7fff001feba1 = 0x46;
    *(uint64_t*)0x7fff001feba0 = v18825;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x1;
    *(uint8_t*)0x7fff001feb7b = 0x80;
    *(uint8_t*)0x7fff001feb7a = 0x3;
    *(uint8_t*)0x7fff001feb79 = 0x2c;
    *(uint64_t*)0x7fff001feb78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x1;
    *(uint8_t*)0x7fff001feb73 = 0x80;
    *(uint8_t*)0x7fff001feb72 = 0x3;
    *(uint8_t*)0x7fff001feb71 = 0x2b;
    *(uint64_t*)0x7fff001feb70 = v19123;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v19108;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001feb67 = t839;
    *(uint8_t*)0x7fff001feb66 = t840;
    *(uint8_t*)0x7fff001feb65 = t841;
    *(uint8_t*)0x7fff001feb64 = t842;
    *(uint8_t*)0x7fff001feb63 = t843;
    *(uint8_t*)0x7fff001feb62 = t844;
    *(uint8_t*)0x7fff001feb61 = t845;
    *(uint64_t*)0x7fff001feb60 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x1;
    *(uint8_t*)0x7fff001feb5b = 0x80;
    *(uint8_t*)0x7fff001feb5a = 0x18;
    *(uint8_t*)0x7fff001feb59 = 0x5f;
    *(uint64_t*)0x7fff001feb58 = v19139;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001feb57 = 0x3d;
    *(uint8_t*)0x7fff001feb56 = 0xba;
    *(uint8_t*)0x7fff001feb55 = 0xe1;
    *(uint8_t*)0x7fff001feb54 = 0x58;
    *(uint8_t*)0x7fff001feb53 = 0x2e;
    *(uint8_t*)0x7fff001feb52 = 0x83;
    *(uint8_t*)0x7fff001feb51 = 0x6;
    *(uint64_t*)0x7fff001feb50 = v18987;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v19033;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001feb47 = 0x81;
    *(uint8_t*)0x7fff001feb46 = 0xaf;
    *(uint8_t*)0x7fff001feb45 = 0x6d;
    *(uint8_t*)0x7fff001feb44 = 0xbf;
    *(uint8_t*)0x7fff001feb43 = 0x49;
    *(uint8_t*)0x7fff001feb42 = 0x21;
    *(uint8_t*)0x7fff001feb41 = 0x46;
    *(uint64_t*)0x7fff001feb40 = v19093;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x1;
    *(uint8_t*)0x7fff001feb1b = 0x80;
    *(uint8_t*)0x7fff001feb1a = 0x3;
    *(uint8_t*)0x7fff001feb19 = 0x2c;
    *(uint64_t*)0x7fff001feb18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x1;
    *(uint8_t*)0x7fff001feb13 = 0x80;
    *(uint8_t*)0x7fff001feb12 = 0x3;
    *(uint8_t*)0x7fff001feb11 = 0x2b;
    *(uint64_t*)0x7fff001feb10 = v19391;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v19376;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001feb07 = t839;
    *(uint8_t*)0x7fff001feb06 = t840;
    *(uint8_t*)0x7fff001feb05 = t841;
    *(uint8_t*)0x7fff001feb04 = t842;
    *(uint8_t*)0x7fff001feb03 = t843;
    *(uint8_t*)0x7fff001feb02 = t844;
    *(uint8_t*)0x7fff001feb01 = t845;
    *(uint64_t*)0x7fff001feb00 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x1;
    *(uint8_t*)0x7fff001feafb = 0x80;
    *(uint8_t*)0x7fff001feafa = 0x18;
    *(uint8_t*)0x7fff001feaf9 = 0x5f;
    *(uint64_t*)0x7fff001feaf8 = v19407;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001feaf7 = 0x3d;
    *(uint8_t*)0x7fff001feaf6 = 0xba;
    *(uint8_t*)0x7fff001feaf5 = 0xe1;
    *(uint8_t*)0x7fff001feaf4 = 0x58;
    *(uint8_t*)0x7fff001feaf3 = 0x2e;
    *(uint8_t*)0x7fff001feaf2 = 0x83;
    *(uint8_t*)0x7fff001feaf1 = 0x6;
    *(uint64_t*)0x7fff001feaf0 = v19255;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v19301;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001feae7 = 0x81;
    *(uint8_t*)0x7fff001feae6 = 0xaf;
    *(uint8_t*)0x7fff001feae5 = 0x6d;
    *(uint8_t*)0x7fff001feae4 = 0xbf;
    *(uint8_t*)0x7fff001feae3 = 0x49;
    *(uint8_t*)0x7fff001feae2 = 0x21;
    *(uint8_t*)0x7fff001feae1 = 0x46;
    *(uint64_t*)0x7fff001feae0 = v19361;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x1;
    *(uint8_t*)0x7fff001feabb = 0x80;
    *(uint8_t*)0x7fff001feaba = 0x3;
    *(uint8_t*)0x7fff001feab9 = 0x2c;
    *(uint64_t*)0x7fff001feab8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x1;
    *(uint8_t*)0x7fff001feab3 = 0x80;
    *(uint8_t*)0x7fff001feab2 = 0x3;
    *(uint8_t*)0x7fff001feab1 = 0x2b;
    *(uint64_t*)0x7fff001feab0 = v19659;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v19644;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001feaa7 = t839;
    *(uint8_t*)0x7fff001feaa6 = t840;
    *(uint8_t*)0x7fff001feaa5 = t841;
    *(uint8_t*)0x7fff001feaa4 = t842;
    *(uint8_t*)0x7fff001feaa3 = t843;
    *(uint8_t*)0x7fff001feaa2 = t844;
    *(uint8_t*)0x7fff001feaa1 = t845;
    *(uint64_t*)0x7fff001feaa0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x1;
    *(uint8_t*)0x7fff001fea9b = 0x80;
    *(uint8_t*)0x7fff001fea9a = 0x18;
    *(uint8_t*)0x7fff001fea99 = 0x5f;
    *(uint64_t*)0x7fff001fea98 = v19675;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fea97 = 0x3d;
    *(uint8_t*)0x7fff001fea96 = 0xba;
    *(uint8_t*)0x7fff001fea95 = 0xe1;
    *(uint8_t*)0x7fff001fea94 = 0x58;
    *(uint8_t*)0x7fff001fea93 = 0x2e;
    *(uint8_t*)0x7fff001fea92 = 0x83;
    *(uint8_t*)0x7fff001fea91 = 0x6;
    *(uint64_t*)0x7fff001fea90 = v19523;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v19569;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fea87 = 0x81;
    *(uint8_t*)0x7fff001fea86 = 0xaf;
    *(uint8_t*)0x7fff001fea85 = 0x6d;
    *(uint8_t*)0x7fff001fea84 = 0xbf;
    *(uint8_t*)0x7fff001fea83 = 0x49;
    *(uint8_t*)0x7fff001fea82 = 0x21;
    *(uint8_t*)0x7fff001fea81 = 0x46;
    *(uint64_t*)0x7fff001fea80 = v19629;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x1;
    *(uint8_t*)0x7fff001fea5b = 0x80;
    *(uint8_t*)0x7fff001fea5a = 0x3;
    *(uint8_t*)0x7fff001fea59 = 0x2c;
    *(uint64_t*)0x7fff001fea58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x1;
    *(uint8_t*)0x7fff001fea53 = 0x80;
    *(uint8_t*)0x7fff001fea52 = 0x3;
    *(uint8_t*)0x7fff001fea51 = 0x2b;
    *(uint64_t*)0x7fff001fea50 = v19927;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v19912;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fea47 = t839;
    *(uint8_t*)0x7fff001fea46 = t840;
    *(uint8_t*)0x7fff001fea45 = t841;
    *(uint8_t*)0x7fff001fea44 = t842;
    *(uint8_t*)0x7fff001fea43 = t843;
    *(uint8_t*)0x7fff001fea42 = t844;
    *(uint8_t*)0x7fff001fea41 = t845;
    *(uint64_t*)0x7fff001fea40 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x1;
    *(uint8_t*)0x7fff001fea3b = 0x80;
    *(uint8_t*)0x7fff001fea3a = 0x18;
    *(uint8_t*)0x7fff001fea39 = 0x5f;
    *(uint64_t*)0x7fff001fea38 = v19943;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fea37 = 0x3d;
    *(uint8_t*)0x7fff001fea36 = 0xba;
    *(uint8_t*)0x7fff001fea35 = 0xe1;
    *(uint8_t*)0x7fff001fea34 = 0x58;
    *(uint8_t*)0x7fff001fea33 = 0x2e;
    *(uint8_t*)0x7fff001fea32 = 0x83;
    *(uint8_t*)0x7fff001fea31 = 0x6;
    *(uint64_t*)0x7fff001fea30 = v19791;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v19837;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fea27 = 0x81;
    *(uint8_t*)0x7fff001fea26 = 0xaf;
    *(uint8_t*)0x7fff001fea25 = 0x6d;
    *(uint8_t*)0x7fff001fea24 = 0xbf;
    *(uint8_t*)0x7fff001fea23 = 0x49;
    *(uint8_t*)0x7fff001fea22 = 0x21;
    *(uint8_t*)0x7fff001fea21 = 0x46;
    *(uint64_t*)0x7fff001fea20 = v19897;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x1;
    *(uint8_t*)0x7fff001fe9fb = 0x80;
    *(uint8_t*)0x7fff001fe9fa = 0x3;
    *(uint8_t*)0x7fff001fe9f9 = 0x2c;
    *(uint64_t*)0x7fff001fe9f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x1;
    *(uint8_t*)0x7fff001fe9f3 = 0x80;
    *(uint8_t*)0x7fff001fe9f2 = 0x3;
    *(uint8_t*)0x7fff001fe9f1 = 0x2b;
    *(uint64_t*)0x7fff001fe9f0 = v20195;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v20180;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe9e7 = t839;
    *(uint8_t*)0x7fff001fe9e6 = t840;
    *(uint8_t*)0x7fff001fe9e5 = t841;
    *(uint8_t*)0x7fff001fe9e4 = t842;
    *(uint8_t*)0x7fff001fe9e3 = t843;
    *(uint8_t*)0x7fff001fe9e2 = t844;
    *(uint8_t*)0x7fff001fe9e1 = t845;
    *(uint64_t*)0x7fff001fe9e0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x1;
    *(uint8_t*)0x7fff001fe9db = 0x80;
    *(uint8_t*)0x7fff001fe9da = 0x18;
    *(uint8_t*)0x7fff001fe9d9 = 0x5f;
    *(uint64_t*)0x7fff001fe9d8 = v20211;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe9d7 = 0x3d;
    *(uint8_t*)0x7fff001fe9d6 = 0xba;
    *(uint8_t*)0x7fff001fe9d5 = 0xe1;
    *(uint8_t*)0x7fff001fe9d4 = 0x58;
    *(uint8_t*)0x7fff001fe9d3 = 0x2e;
    *(uint8_t*)0x7fff001fe9d2 = 0x83;
    *(uint8_t*)0x7fff001fe9d1 = 0x6;
    *(uint64_t*)0x7fff001fe9d0 = v20059;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v20105;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe9c7 = 0x81;
    *(uint8_t*)0x7fff001fe9c6 = 0xaf;
    *(uint8_t*)0x7fff001fe9c5 = 0x6d;
    *(uint8_t*)0x7fff001fe9c4 = 0xbf;
    *(uint8_t*)0x7fff001fe9c3 = 0x49;
    *(uint8_t*)0x7fff001fe9c2 = 0x21;
    *(uint8_t*)0x7fff001fe9c1 = 0x46;
    *(uint64_t*)0x7fff001fe9c0 = v20165;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x1;
    *(uint8_t*)0x7fff001fe99b = 0x80;
    *(uint8_t*)0x7fff001fe99a = 0x3;
    *(uint8_t*)0x7fff001fe999 = 0x2c;
    *(uint64_t*)0x7fff001fe998 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x1;
    *(uint8_t*)0x7fff001fe993 = 0x80;
    *(uint8_t*)0x7fff001fe992 = 0x3;
    *(uint8_t*)0x7fff001fe991 = 0x2b;
    *(uint64_t*)0x7fff001fe990 = v20463;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v20448;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe987 = t839;
    *(uint8_t*)0x7fff001fe986 = t840;
    *(uint8_t*)0x7fff001fe985 = t841;
    *(uint8_t*)0x7fff001fe984 = t842;
    *(uint8_t*)0x7fff001fe983 = t843;
    *(uint8_t*)0x7fff001fe982 = t844;
    *(uint8_t*)0x7fff001fe981 = t845;
    *(uint64_t*)0x7fff001fe980 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x1;
    *(uint8_t*)0x7fff001fe97b = 0x80;
    *(uint8_t*)0x7fff001fe97a = 0x18;
    *(uint8_t*)0x7fff001fe979 = 0x5f;
    *(uint64_t*)0x7fff001fe978 = v20479;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe977 = 0x3d;
    *(uint8_t*)0x7fff001fe976 = 0xba;
    *(uint8_t*)0x7fff001fe975 = 0xe1;
    *(uint8_t*)0x7fff001fe974 = 0x58;
    *(uint8_t*)0x7fff001fe973 = 0x2e;
    *(uint8_t*)0x7fff001fe972 = 0x83;
    *(uint8_t*)0x7fff001fe971 = 0x6;
    *(uint64_t*)0x7fff001fe970 = v20327;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint64_t*)0x7fff001fe968 = v20373;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe967 = 0x81;
    *(uint8_t*)0x7fff001fe966 = 0xaf;
    *(uint8_t*)0x7fff001fe965 = 0x6d;
    *(uint8_t*)0x7fff001fe964 = 0xbf;
    *(uint8_t*)0x7fff001fe963 = 0x49;
    *(uint8_t*)0x7fff001fe962 = 0x21;
    *(uint8_t*)0x7fff001fe961 = 0x46;
    *(uint64_t*)0x7fff001fe960 = v20433;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x1;
    *(uint8_t*)0x7fff001fe93b = 0x80;
    *(uint8_t*)0x7fff001fe93a = 0x3;
    *(uint8_t*)0x7fff001fe939 = 0x2c;
    *(uint64_t*)0x7fff001fe938 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x1;
    *(uint8_t*)0x7fff001fe933 = 0x80;
    *(uint8_t*)0x7fff001fe932 = 0x3;
    *(uint8_t*)0x7fff001fe931 = 0x2b;
    *(uint64_t*)0x7fff001fe930 = v20731;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint64_t*)0x7fff001fe928 = v20716;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe927 = t839;
    *(uint8_t*)0x7fff001fe926 = t840;
    *(uint8_t*)0x7fff001fe925 = t841;
    *(uint8_t*)0x7fff001fe924 = t842;
    *(uint8_t*)0x7fff001fe923 = t843;
    *(uint8_t*)0x7fff001fe922 = t844;
    *(uint8_t*)0x7fff001fe921 = t845;
    *(uint64_t*)0x7fff001fe920 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x1;
    *(uint8_t*)0x7fff001fe91b = 0x80;
    *(uint8_t*)0x7fff001fe91a = 0x18;
    *(uint8_t*)0x7fff001fe919 = 0x5f;
    *(uint64_t*)0x7fff001fe918 = v20747;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe917 = 0x3d;
    *(uint8_t*)0x7fff001fe916 = 0xba;
    *(uint8_t*)0x7fff001fe915 = 0xe1;
    *(uint8_t*)0x7fff001fe914 = 0x58;
    *(uint8_t*)0x7fff001fe913 = 0x2e;
    *(uint8_t*)0x7fff001fe912 = 0x83;
    *(uint8_t*)0x7fff001fe911 = 0x6;
    *(uint64_t*)0x7fff001fe910 = v20595;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v20641;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe907 = 0x81;
    *(uint8_t*)0x7fff001fe906 = 0xaf;
    *(uint8_t*)0x7fff001fe905 = 0x6d;
    *(uint8_t*)0x7fff001fe904 = 0xbf;
    *(uint8_t*)0x7fff001fe903 = 0x49;
    *(uint8_t*)0x7fff001fe902 = 0x21;
    *(uint8_t*)0x7fff001fe901 = 0x46;
    *(uint64_t*)0x7fff001fe900 = v20701;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x1;
    *(uint8_t*)0x7fff001fe8db = 0x80;
    *(uint8_t*)0x7fff001fe8da = 0x3;
    *(uint8_t*)0x7fff001fe8d9 = 0x2c;
    *(uint64_t*)0x7fff001fe8d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe8d7 = 0x0;
    *(uint8_t*)0x7fff001fe8d6 = 0x0;
    *(uint8_t*)0x7fff001fe8d5 = 0x0;
    *(uint8_t*)0x7fff001fe8d4 = 0x1;
    *(uint8_t*)0x7fff001fe8d3 = 0x80;
    *(uint8_t*)0x7fff001fe8d2 = 0x3;
    *(uint8_t*)0x7fff001fe8d1 = 0x2b;
    *(uint64_t*)0x7fff001fe8d0 = v20999;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v20984;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe8c7 = t839;
    *(uint8_t*)0x7fff001fe8c6 = t840;
    *(uint8_t*)0x7fff001fe8c5 = t841;
    *(uint8_t*)0x7fff001fe8c4 = t842;
    *(uint8_t*)0x7fff001fe8c3 = t843;
    *(uint8_t*)0x7fff001fe8c2 = t844;
    *(uint8_t*)0x7fff001fe8c1 = t845;
    *(uint64_t*)0x7fff001fe8c0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x0;
    *(uint8_t*)0x7fff001fe8bc = 0x1;
    *(uint8_t*)0x7fff001fe8bb = 0x80;
    *(uint8_t*)0x7fff001fe8ba = 0x18;
    *(uint8_t*)0x7fff001fe8b9 = 0x5f;
    *(uint64_t*)0x7fff001fe8b8 = v21015;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe8b7 = 0x3d;
    *(uint8_t*)0x7fff001fe8b6 = 0xba;
    *(uint8_t*)0x7fff001fe8b5 = 0xe1;
    *(uint8_t*)0x7fff001fe8b4 = 0x58;
    *(uint8_t*)0x7fff001fe8b3 = 0x2e;
    *(uint8_t*)0x7fff001fe8b2 = 0x83;
    *(uint8_t*)0x7fff001fe8b1 = 0x6;
    *(uint64_t*)0x7fff001fe8b0 = v20863;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint64_t*)0x7fff001fe8a8 = v20909;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe8a7 = 0x81;
    *(uint8_t*)0x7fff001fe8a6 = 0xaf;
    *(uint8_t*)0x7fff001fe8a5 = 0x6d;
    *(uint8_t*)0x7fff001fe8a4 = 0xbf;
    *(uint8_t*)0x7fff001fe8a3 = 0x49;
    *(uint8_t*)0x7fff001fe8a2 = 0x21;
    *(uint8_t*)0x7fff001fe8a1 = 0x46;
    *(uint64_t*)0x7fff001fe8a0 = v20969;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x1;
    *(uint8_t*)0x7fff001fe87b = 0x80;
    *(uint8_t*)0x7fff001fe87a = 0x3;
    *(uint8_t*)0x7fff001fe879 = 0x2c;
    *(uint64_t*)0x7fff001fe878 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe877 = 0x0;
    *(uint8_t*)0x7fff001fe876 = 0x0;
    *(uint8_t*)0x7fff001fe875 = 0x0;
    *(uint8_t*)0x7fff001fe874 = 0x1;
    *(uint8_t*)0x7fff001fe873 = 0x80;
    *(uint8_t*)0x7fff001fe872 = 0x3;
    *(uint8_t*)0x7fff001fe871 = 0x2b;
    *(uint64_t*)0x7fff001fe870 = v21267;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe86f = 0x0;
    *(uint8_t*)0x7fff001fe86e = 0x0;
    *(uint8_t*)0x7fff001fe86d = 0x0;
    *(uint8_t*)0x7fff001fe86c = 0x0;
    *(uint8_t*)0x7fff001fe86b = 0x0;
    *(uint8_t*)0x7fff001fe86a = 0x0;
    *(uint8_t*)0x7fff001fe869 = 0x0;
    *(uint64_t*)0x7fff001fe868 = v21252;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe867 = t839;
    *(uint8_t*)0x7fff001fe866 = t840;
    *(uint8_t*)0x7fff001fe865 = t841;
    *(uint8_t*)0x7fff001fe864 = t842;
    *(uint8_t*)0x7fff001fe863 = t843;
    *(uint8_t*)0x7fff001fe862 = t844;
    *(uint8_t*)0x7fff001fe861 = t845;
    *(uint64_t*)0x7fff001fe860 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe85f = 0x0;
    *(uint8_t*)0x7fff001fe85e = 0x0;
    *(uint8_t*)0x7fff001fe85d = 0x0;
    *(uint8_t*)0x7fff001fe85c = 0x1;
    *(uint8_t*)0x7fff001fe85b = 0x80;
    *(uint8_t*)0x7fff001fe85a = 0x18;
    *(uint8_t*)0x7fff001fe859 = 0x5f;
    *(uint64_t*)0x7fff001fe858 = v21283;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe857 = 0x3d;
    *(uint8_t*)0x7fff001fe856 = 0xba;
    *(uint8_t*)0x7fff001fe855 = 0xe1;
    *(uint8_t*)0x7fff001fe854 = 0x58;
    *(uint8_t*)0x7fff001fe853 = 0x2e;
    *(uint8_t*)0x7fff001fe852 = 0x83;
    *(uint8_t*)0x7fff001fe851 = 0x6;
    *(uint64_t*)0x7fff001fe850 = v21131;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe84f = 0x0;
    *(uint8_t*)0x7fff001fe84e = 0x0;
    *(uint8_t*)0x7fff001fe84d = 0x0;
    *(uint8_t*)0x7fff001fe84c = 0x0;
    *(uint8_t*)0x7fff001fe84b = 0x0;
    *(uint8_t*)0x7fff001fe84a = 0x0;
    *(uint8_t*)0x7fff001fe849 = 0x0;
    *(uint64_t*)0x7fff001fe848 = v21177;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe847 = 0x81;
    *(uint8_t*)0x7fff001fe846 = 0xaf;
    *(uint8_t*)0x7fff001fe845 = 0x6d;
    *(uint8_t*)0x7fff001fe844 = 0xbf;
    *(uint8_t*)0x7fff001fe843 = 0x49;
    *(uint8_t*)0x7fff001fe842 = 0x21;
    *(uint8_t*)0x7fff001fe841 = 0x46;
    *(uint64_t*)0x7fff001fe840 = v21237;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe81f = 0x0;
    *(uint8_t*)0x7fff001fe81e = 0x0;
    *(uint8_t*)0x7fff001fe81d = 0x0;
    *(uint8_t*)0x7fff001fe81c = 0x1;
    *(uint8_t*)0x7fff001fe81b = 0x80;
    *(uint8_t*)0x7fff001fe81a = 0x3;
    *(uint8_t*)0x7fff001fe819 = 0x2c;
    *(uint64_t*)0x7fff001fe818 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe817 = 0x0;
    *(uint8_t*)0x7fff001fe816 = 0x0;
    *(uint8_t*)0x7fff001fe815 = 0x0;
    *(uint8_t*)0x7fff001fe814 = 0x1;
    *(uint8_t*)0x7fff001fe813 = 0x80;
    *(uint8_t*)0x7fff001fe812 = 0x3;
    *(uint8_t*)0x7fff001fe811 = 0x2b;
    *(uint64_t*)0x7fff001fe810 = v21535;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe80f = 0x0;
    *(uint8_t*)0x7fff001fe80e = 0x0;
    *(uint8_t*)0x7fff001fe80d = 0x0;
    *(uint8_t*)0x7fff001fe80c = 0x0;
    *(uint8_t*)0x7fff001fe80b = 0x0;
    *(uint8_t*)0x7fff001fe80a = 0x0;
    *(uint8_t*)0x7fff001fe809 = 0x0;
    *(uint64_t*)0x7fff001fe808 = v21520;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe807 = t839;
    *(uint8_t*)0x7fff001fe806 = t840;
    *(uint8_t*)0x7fff001fe805 = t841;
    *(uint8_t*)0x7fff001fe804 = t842;
    *(uint8_t*)0x7fff001fe803 = t843;
    *(uint8_t*)0x7fff001fe802 = t844;
    *(uint8_t*)0x7fff001fe801 = t845;
    *(uint64_t*)0x7fff001fe800 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe7ff = 0x0;
    *(uint8_t*)0x7fff001fe7fe = 0x0;
    *(uint8_t*)0x7fff001fe7fd = 0x0;
    *(uint8_t*)0x7fff001fe7fc = 0x1;
    *(uint8_t*)0x7fff001fe7fb = 0x80;
    *(uint8_t*)0x7fff001fe7fa = 0x18;
    *(uint8_t*)0x7fff001fe7f9 = 0x5f;
    *(uint64_t*)0x7fff001fe7f8 = v21551;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe7f7 = 0x3d;
    *(uint8_t*)0x7fff001fe7f6 = 0xba;
    *(uint8_t*)0x7fff001fe7f5 = 0xe1;
    *(uint8_t*)0x7fff001fe7f4 = 0x58;
    *(uint8_t*)0x7fff001fe7f3 = 0x2e;
    *(uint8_t*)0x7fff001fe7f2 = 0x83;
    *(uint8_t*)0x7fff001fe7f1 = 0x6;
    *(uint64_t*)0x7fff001fe7f0 = v21399;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe7ef = 0x0;
    *(uint8_t*)0x7fff001fe7ee = 0x0;
    *(uint8_t*)0x7fff001fe7ed = 0x0;
    *(uint8_t*)0x7fff001fe7ec = 0x0;
    *(uint8_t*)0x7fff001fe7eb = 0x0;
    *(uint8_t*)0x7fff001fe7ea = 0x0;
    *(uint8_t*)0x7fff001fe7e9 = 0x0;
    *(uint64_t*)0x7fff001fe7e8 = v21445;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe7e7 = 0x81;
    *(uint8_t*)0x7fff001fe7e6 = 0xaf;
    *(uint8_t*)0x7fff001fe7e5 = 0x6d;
    *(uint8_t*)0x7fff001fe7e4 = 0xbf;
    *(uint8_t*)0x7fff001fe7e3 = 0x49;
    *(uint8_t*)0x7fff001fe7e2 = 0x21;
    *(uint8_t*)0x7fff001fe7e1 = 0x46;
    *(uint64_t*)0x7fff001fe7e0 = v21505;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe7bf = 0x0;
    *(uint8_t*)0x7fff001fe7be = 0x0;
    *(uint8_t*)0x7fff001fe7bd = 0x0;
    *(uint8_t*)0x7fff001fe7bc = 0x1;
    *(uint8_t*)0x7fff001fe7bb = 0x80;
    *(uint8_t*)0x7fff001fe7ba = 0x3;
    *(uint8_t*)0x7fff001fe7b9 = 0x2c;
    *(uint64_t*)0x7fff001fe7b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe7b7 = 0x0;
    *(uint8_t*)0x7fff001fe7b6 = 0x0;
    *(uint8_t*)0x7fff001fe7b5 = 0x0;
    *(uint8_t*)0x7fff001fe7b4 = 0x1;
    *(uint8_t*)0x7fff001fe7b3 = 0x80;
    *(uint8_t*)0x7fff001fe7b2 = 0x3;
    *(uint8_t*)0x7fff001fe7b1 = 0x2b;
    *(uint64_t*)0x7fff001fe7b0 = v21803;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe7af = 0x0;
    *(uint8_t*)0x7fff001fe7ae = 0x0;
    *(uint8_t*)0x7fff001fe7ad = 0x0;
    *(uint8_t*)0x7fff001fe7ac = 0x0;
    *(uint8_t*)0x7fff001fe7ab = 0x0;
    *(uint8_t*)0x7fff001fe7aa = 0x0;
    *(uint8_t*)0x7fff001fe7a9 = 0x0;
    *(uint64_t*)0x7fff001fe7a8 = v21788;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe7a7 = t839;
    *(uint8_t*)0x7fff001fe7a6 = t840;
    *(uint8_t*)0x7fff001fe7a5 = t841;
    *(uint8_t*)0x7fff001fe7a4 = t842;
    *(uint8_t*)0x7fff001fe7a3 = t843;
    *(uint8_t*)0x7fff001fe7a2 = t844;
    *(uint8_t*)0x7fff001fe7a1 = t845;
    *(uint64_t*)0x7fff001fe7a0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe79f = 0x0;
    *(uint8_t*)0x7fff001fe79e = 0x0;
    *(uint8_t*)0x7fff001fe79d = 0x0;
    *(uint8_t*)0x7fff001fe79c = 0x1;
    *(uint8_t*)0x7fff001fe79b = 0x80;
    *(uint8_t*)0x7fff001fe79a = 0x18;
    *(uint8_t*)0x7fff001fe799 = 0x5f;
    *(uint64_t*)0x7fff001fe798 = v21819;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe797 = 0x3d;
    *(uint8_t*)0x7fff001fe796 = 0xba;
    *(uint8_t*)0x7fff001fe795 = 0xe1;
    *(uint8_t*)0x7fff001fe794 = 0x58;
    *(uint8_t*)0x7fff001fe793 = 0x2e;
    *(uint8_t*)0x7fff001fe792 = 0x83;
    *(uint8_t*)0x7fff001fe791 = 0x6;
    *(uint64_t*)0x7fff001fe790 = v21667;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe78f = 0x0;
    *(uint8_t*)0x7fff001fe78e = 0x0;
    *(uint8_t*)0x7fff001fe78d = 0x0;
    *(uint8_t*)0x7fff001fe78c = 0x0;
    *(uint8_t*)0x7fff001fe78b = 0x0;
    *(uint8_t*)0x7fff001fe78a = 0x0;
    *(uint8_t*)0x7fff001fe789 = 0x0;
    *(uint64_t*)0x7fff001fe788 = v21713;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe787 = 0x81;
    *(uint8_t*)0x7fff001fe786 = 0xaf;
    *(uint8_t*)0x7fff001fe785 = 0x6d;
    *(uint8_t*)0x7fff001fe784 = 0xbf;
    *(uint8_t*)0x7fff001fe783 = 0x49;
    *(uint8_t*)0x7fff001fe782 = 0x21;
    *(uint8_t*)0x7fff001fe781 = 0x46;
    *(uint64_t*)0x7fff001fe780 = v21773;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe75f = 0x0;
    *(uint8_t*)0x7fff001fe75e = 0x0;
    *(uint8_t*)0x7fff001fe75d = 0x0;
    *(uint8_t*)0x7fff001fe75c = 0x1;
    *(uint8_t*)0x7fff001fe75b = 0x80;
    *(uint8_t*)0x7fff001fe75a = 0x3;
    *(uint8_t*)0x7fff001fe759 = 0x2c;
    *(uint64_t*)0x7fff001fe758 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe757 = 0x0;
    *(uint8_t*)0x7fff001fe756 = 0x0;
    *(uint8_t*)0x7fff001fe755 = 0x0;
    *(uint8_t*)0x7fff001fe754 = 0x1;
    *(uint8_t*)0x7fff001fe753 = 0x80;
    *(uint8_t*)0x7fff001fe752 = 0x3;
    *(uint8_t*)0x7fff001fe751 = 0x2b;
    *(uint64_t*)0x7fff001fe750 = v22071;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe74f = 0x0;
    *(uint8_t*)0x7fff001fe74e = 0x0;
    *(uint8_t*)0x7fff001fe74d = 0x0;
    *(uint8_t*)0x7fff001fe74c = 0x0;
    *(uint8_t*)0x7fff001fe74b = 0x0;
    *(uint8_t*)0x7fff001fe74a = 0x0;
    *(uint8_t*)0x7fff001fe749 = 0x0;
    *(uint64_t*)0x7fff001fe748 = v22056;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe747 = t839;
    *(uint8_t*)0x7fff001fe746 = t840;
    *(uint8_t*)0x7fff001fe745 = t841;
    *(uint8_t*)0x7fff001fe744 = t842;
    *(uint8_t*)0x7fff001fe743 = t843;
    *(uint8_t*)0x7fff001fe742 = t844;
    *(uint8_t*)0x7fff001fe741 = t845;
    *(uint64_t*)0x7fff001fe740 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe73f = 0x0;
    *(uint8_t*)0x7fff001fe73e = 0x0;
    *(uint8_t*)0x7fff001fe73d = 0x0;
    *(uint8_t*)0x7fff001fe73c = 0x1;
    *(uint8_t*)0x7fff001fe73b = 0x80;
    *(uint8_t*)0x7fff001fe73a = 0x18;
    *(uint8_t*)0x7fff001fe739 = 0x5f;
    *(uint64_t*)0x7fff001fe738 = v22087;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe737 = 0x3d;
    *(uint8_t*)0x7fff001fe736 = 0xba;
    *(uint8_t*)0x7fff001fe735 = 0xe1;
    *(uint8_t*)0x7fff001fe734 = 0x58;
    *(uint8_t*)0x7fff001fe733 = 0x2e;
    *(uint8_t*)0x7fff001fe732 = 0x83;
    *(uint8_t*)0x7fff001fe731 = 0x6;
    *(uint64_t*)0x7fff001fe730 = v21935;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe72f = 0x0;
    *(uint8_t*)0x7fff001fe72e = 0x0;
    *(uint8_t*)0x7fff001fe72d = 0x0;
    *(uint8_t*)0x7fff001fe72c = 0x0;
    *(uint8_t*)0x7fff001fe72b = 0x0;
    *(uint8_t*)0x7fff001fe72a = 0x0;
    *(uint8_t*)0x7fff001fe729 = 0x0;
    *(uint64_t*)0x7fff001fe728 = v21981;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe727 = 0x81;
    *(uint8_t*)0x7fff001fe726 = 0xaf;
    *(uint8_t*)0x7fff001fe725 = 0x6d;
    *(uint8_t*)0x7fff001fe724 = 0xbf;
    *(uint8_t*)0x7fff001fe723 = 0x49;
    *(uint8_t*)0x7fff001fe722 = 0x21;
    *(uint8_t*)0x7fff001fe721 = 0x46;
    *(uint64_t*)0x7fff001fe720 = v22041;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe6ff = 0x0;
    *(uint8_t*)0x7fff001fe6fe = 0x0;
    *(uint8_t*)0x7fff001fe6fd = 0x0;
    *(uint8_t*)0x7fff001fe6fc = 0x1;
    *(uint8_t*)0x7fff001fe6fb = 0x80;
    *(uint8_t*)0x7fff001fe6fa = 0x3;
    *(uint8_t*)0x7fff001fe6f9 = 0x2c;
    *(uint64_t*)0x7fff001fe6f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe6f7 = 0x0;
    *(uint8_t*)0x7fff001fe6f6 = 0x0;
    *(uint8_t*)0x7fff001fe6f5 = 0x0;
    *(uint8_t*)0x7fff001fe6f4 = 0x1;
    *(uint8_t*)0x7fff001fe6f3 = 0x80;
    *(uint8_t*)0x7fff001fe6f2 = 0x3;
    *(uint8_t*)0x7fff001fe6f1 = 0x2b;
    *(uint64_t*)0x7fff001fe6f0 = v22339;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe6ef = 0x0;
    *(uint8_t*)0x7fff001fe6ee = 0x0;
    *(uint8_t*)0x7fff001fe6ed = 0x0;
    *(uint8_t*)0x7fff001fe6ec = 0x0;
    *(uint8_t*)0x7fff001fe6eb = 0x0;
    *(uint8_t*)0x7fff001fe6ea = 0x0;
    *(uint8_t*)0x7fff001fe6e9 = 0x0;
    *(uint64_t*)0x7fff001fe6e8 = v22324;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe6e7 = t839;
    *(uint8_t*)0x7fff001fe6e6 = t840;
    *(uint8_t*)0x7fff001fe6e5 = t841;
    *(uint8_t*)0x7fff001fe6e4 = t842;
    *(uint8_t*)0x7fff001fe6e3 = t843;
    *(uint8_t*)0x7fff001fe6e2 = t844;
    *(uint8_t*)0x7fff001fe6e1 = t845;
    *(uint64_t*)0x7fff001fe6e0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe6df = 0x0;
    *(uint8_t*)0x7fff001fe6de = 0x0;
    *(uint8_t*)0x7fff001fe6dd = 0x0;
    *(uint8_t*)0x7fff001fe6dc = 0x1;
    *(uint8_t*)0x7fff001fe6db = 0x80;
    *(uint8_t*)0x7fff001fe6da = 0x18;
    *(uint8_t*)0x7fff001fe6d9 = 0x5f;
    *(uint64_t*)0x7fff001fe6d8 = v22355;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe6d7 = 0x3d;
    *(uint8_t*)0x7fff001fe6d6 = 0xba;
    *(uint8_t*)0x7fff001fe6d5 = 0xe1;
    *(uint8_t*)0x7fff001fe6d4 = 0x58;
    *(uint8_t*)0x7fff001fe6d3 = 0x2e;
    *(uint8_t*)0x7fff001fe6d2 = 0x83;
    *(uint8_t*)0x7fff001fe6d1 = 0x6;
    *(uint64_t*)0x7fff001fe6d0 = v22203;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe6cf = 0x0;
    *(uint8_t*)0x7fff001fe6ce = 0x0;
    *(uint8_t*)0x7fff001fe6cd = 0x0;
    *(uint8_t*)0x7fff001fe6cc = 0x0;
    *(uint8_t*)0x7fff001fe6cb = 0x0;
    *(uint8_t*)0x7fff001fe6ca = 0x0;
    *(uint8_t*)0x7fff001fe6c9 = 0x0;
    *(uint64_t*)0x7fff001fe6c8 = v22249;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe6c7 = 0x81;
    *(uint8_t*)0x7fff001fe6c6 = 0xaf;
    *(uint8_t*)0x7fff001fe6c5 = 0x6d;
    *(uint8_t*)0x7fff001fe6c4 = 0xbf;
    *(uint8_t*)0x7fff001fe6c3 = 0x49;
    *(uint8_t*)0x7fff001fe6c2 = 0x21;
    *(uint8_t*)0x7fff001fe6c1 = 0x46;
    *(uint64_t*)0x7fff001fe6c0 = v22309;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe69f = 0x0;
    *(uint8_t*)0x7fff001fe69e = 0x0;
    *(uint8_t*)0x7fff001fe69d = 0x0;
    *(uint8_t*)0x7fff001fe69c = 0x1;
    *(uint8_t*)0x7fff001fe69b = 0x80;
    *(uint8_t*)0x7fff001fe69a = 0x3;
    *(uint8_t*)0x7fff001fe699 = 0x2c;
    *(uint64_t*)0x7fff001fe698 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe697 = 0x0;
    *(uint8_t*)0x7fff001fe696 = 0x0;
    *(uint8_t*)0x7fff001fe695 = 0x0;
    *(uint8_t*)0x7fff001fe694 = 0x1;
    *(uint8_t*)0x7fff001fe693 = 0x80;
    *(uint8_t*)0x7fff001fe692 = 0x3;
    *(uint8_t*)0x7fff001fe691 = 0x2b;
    *(uint64_t*)0x7fff001fe690 = v22607;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe68f = 0x0;
    *(uint8_t*)0x7fff001fe68e = 0x0;
    *(uint8_t*)0x7fff001fe68d = 0x0;
    *(uint8_t*)0x7fff001fe68c = 0x0;
    *(uint8_t*)0x7fff001fe68b = 0x0;
    *(uint8_t*)0x7fff001fe68a = 0x0;
    *(uint8_t*)0x7fff001fe689 = 0x0;
    *(uint64_t*)0x7fff001fe688 = v22592;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe687 = t839;
    *(uint8_t*)0x7fff001fe686 = t840;
    *(uint8_t*)0x7fff001fe685 = t841;
    *(uint8_t*)0x7fff001fe684 = t842;
    *(uint8_t*)0x7fff001fe683 = t843;
    *(uint8_t*)0x7fff001fe682 = t844;
    *(uint8_t*)0x7fff001fe681 = t845;
    *(uint64_t*)0x7fff001fe680 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe67f = 0x0;
    *(uint8_t*)0x7fff001fe67e = 0x0;
    *(uint8_t*)0x7fff001fe67d = 0x0;
    *(uint8_t*)0x7fff001fe67c = 0x1;
    *(uint8_t*)0x7fff001fe67b = 0x80;
    *(uint8_t*)0x7fff001fe67a = 0x18;
    *(uint8_t*)0x7fff001fe679 = 0x5f;
    *(uint64_t*)0x7fff001fe678 = v22623;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe677 = 0x3d;
    *(uint8_t*)0x7fff001fe676 = 0xba;
    *(uint8_t*)0x7fff001fe675 = 0xe1;
    *(uint8_t*)0x7fff001fe674 = 0x58;
    *(uint8_t*)0x7fff001fe673 = 0x2e;
    *(uint8_t*)0x7fff001fe672 = 0x83;
    *(uint8_t*)0x7fff001fe671 = 0x6;
    *(uint64_t*)0x7fff001fe670 = v22471;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe66f = 0x0;
    *(uint8_t*)0x7fff001fe66e = 0x0;
    *(uint8_t*)0x7fff001fe66d = 0x0;
    *(uint8_t*)0x7fff001fe66c = 0x0;
    *(uint8_t*)0x7fff001fe66b = 0x0;
    *(uint8_t*)0x7fff001fe66a = 0x0;
    *(uint8_t*)0x7fff001fe669 = 0x0;
    *(uint64_t*)0x7fff001fe668 = v22517;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe667 = 0x81;
    *(uint8_t*)0x7fff001fe666 = 0xaf;
    *(uint8_t*)0x7fff001fe665 = 0x6d;
    *(uint8_t*)0x7fff001fe664 = 0xbf;
    *(uint8_t*)0x7fff001fe663 = 0x49;
    *(uint8_t*)0x7fff001fe662 = 0x21;
    *(uint8_t*)0x7fff001fe661 = 0x46;
    *(uint64_t*)0x7fff001fe660 = v22577;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe63f = 0x0;
    *(uint8_t*)0x7fff001fe63e = 0x0;
    *(uint8_t*)0x7fff001fe63d = 0x0;
    *(uint8_t*)0x7fff001fe63c = 0x1;
    *(uint8_t*)0x7fff001fe63b = 0x80;
    *(uint8_t*)0x7fff001fe63a = 0x3;
    *(uint8_t*)0x7fff001fe639 = 0x2c;
    *(uint64_t*)0x7fff001fe638 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe637 = 0x0;
    *(uint8_t*)0x7fff001fe636 = 0x0;
    *(uint8_t*)0x7fff001fe635 = 0x0;
    *(uint8_t*)0x7fff001fe634 = 0x1;
    *(uint8_t*)0x7fff001fe633 = 0x80;
    *(uint8_t*)0x7fff001fe632 = 0x3;
    *(uint8_t*)0x7fff001fe631 = 0x2b;
    *(uint64_t*)0x7fff001fe630 = v22875;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe62f = 0x0;
    *(uint8_t*)0x7fff001fe62e = 0x0;
    *(uint8_t*)0x7fff001fe62d = 0x0;
    *(uint8_t*)0x7fff001fe62c = 0x0;
    *(uint8_t*)0x7fff001fe62b = 0x0;
    *(uint8_t*)0x7fff001fe62a = 0x0;
    *(uint8_t*)0x7fff001fe629 = 0x0;
    *(uint64_t*)0x7fff001fe628 = v22860;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe627 = t839;
    *(uint8_t*)0x7fff001fe626 = t840;
    *(uint8_t*)0x7fff001fe625 = t841;
    *(uint8_t*)0x7fff001fe624 = t842;
    *(uint8_t*)0x7fff001fe623 = t843;
    *(uint8_t*)0x7fff001fe622 = t844;
    *(uint8_t*)0x7fff001fe621 = t845;
    *(uint64_t*)0x7fff001fe620 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe61f = 0x0;
    *(uint8_t*)0x7fff001fe61e = 0x0;
    *(uint8_t*)0x7fff001fe61d = 0x0;
    *(uint8_t*)0x7fff001fe61c = 0x1;
    *(uint8_t*)0x7fff001fe61b = 0x80;
    *(uint8_t*)0x7fff001fe61a = 0x18;
    *(uint8_t*)0x7fff001fe619 = 0x5f;
    *(uint64_t*)0x7fff001fe618 = v22891;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe617 = 0x3d;
    *(uint8_t*)0x7fff001fe616 = 0xba;
    *(uint8_t*)0x7fff001fe615 = 0xe1;
    *(uint8_t*)0x7fff001fe614 = 0x58;
    *(uint8_t*)0x7fff001fe613 = 0x2e;
    *(uint8_t*)0x7fff001fe612 = 0x83;
    *(uint8_t*)0x7fff001fe611 = 0x6;
    *(uint64_t*)0x7fff001fe610 = v22739;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe60f = 0x0;
    *(uint8_t*)0x7fff001fe60e = 0x0;
    *(uint8_t*)0x7fff001fe60d = 0x0;
    *(uint8_t*)0x7fff001fe60c = 0x0;
    *(uint8_t*)0x7fff001fe60b = 0x0;
    *(uint8_t*)0x7fff001fe60a = 0x0;
    *(uint8_t*)0x7fff001fe609 = 0x0;
    *(uint64_t*)0x7fff001fe608 = v22785;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe607 = 0x81;
    *(uint8_t*)0x7fff001fe606 = 0xaf;
    *(uint8_t*)0x7fff001fe605 = 0x6d;
    *(uint8_t*)0x7fff001fe604 = 0xbf;
    *(uint8_t*)0x7fff001fe603 = 0x49;
    *(uint8_t*)0x7fff001fe602 = 0x21;
    *(uint8_t*)0x7fff001fe601 = 0x46;
    *(uint64_t*)0x7fff001fe600 = v22845;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe5df = 0x0;
    *(uint8_t*)0x7fff001fe5de = 0x0;
    *(uint8_t*)0x7fff001fe5dd = 0x0;
    *(uint8_t*)0x7fff001fe5dc = 0x1;
    *(uint8_t*)0x7fff001fe5db = 0x80;
    *(uint8_t*)0x7fff001fe5da = 0x3;
    *(uint8_t*)0x7fff001fe5d9 = 0x2c;
    *(uint64_t*)0x7fff001fe5d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe5d7 = 0x0;
    *(uint8_t*)0x7fff001fe5d6 = 0x0;
    *(uint8_t*)0x7fff001fe5d5 = 0x0;
    *(uint8_t*)0x7fff001fe5d4 = 0x1;
    *(uint8_t*)0x7fff001fe5d3 = 0x80;
    *(uint8_t*)0x7fff001fe5d2 = 0x3;
    *(uint8_t*)0x7fff001fe5d1 = 0x2b;
    *(uint64_t*)0x7fff001fe5d0 = v23143;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe5cf = 0x0;
    *(uint8_t*)0x7fff001fe5ce = 0x0;
    *(uint8_t*)0x7fff001fe5cd = 0x0;
    *(uint8_t*)0x7fff001fe5cc = 0x0;
    *(uint8_t*)0x7fff001fe5cb = 0x0;
    *(uint8_t*)0x7fff001fe5ca = 0x0;
    *(uint8_t*)0x7fff001fe5c9 = 0x0;
    *(uint64_t*)0x7fff001fe5c8 = v23128;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe5c7 = t839;
    *(uint8_t*)0x7fff001fe5c6 = t840;
    *(uint8_t*)0x7fff001fe5c5 = t841;
    *(uint8_t*)0x7fff001fe5c4 = t842;
    *(uint8_t*)0x7fff001fe5c3 = t843;
    *(uint8_t*)0x7fff001fe5c2 = t844;
    *(uint8_t*)0x7fff001fe5c1 = t845;
    *(uint64_t*)0x7fff001fe5c0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe5bf = 0x0;
    *(uint8_t*)0x7fff001fe5be = 0x0;
    *(uint8_t*)0x7fff001fe5bd = 0x0;
    *(uint8_t*)0x7fff001fe5bc = 0x1;
    *(uint8_t*)0x7fff001fe5bb = 0x80;
    *(uint8_t*)0x7fff001fe5ba = 0x18;
    *(uint8_t*)0x7fff001fe5b9 = 0x5f;
    *(uint64_t*)0x7fff001fe5b8 = v23159;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe5b7 = 0x3d;
    *(uint8_t*)0x7fff001fe5b6 = 0xba;
    *(uint8_t*)0x7fff001fe5b5 = 0xe1;
    *(uint8_t*)0x7fff001fe5b4 = 0x58;
    *(uint8_t*)0x7fff001fe5b3 = 0x2e;
    *(uint8_t*)0x7fff001fe5b2 = 0x83;
    *(uint8_t*)0x7fff001fe5b1 = 0x6;
    *(uint64_t*)0x7fff001fe5b0 = v23007;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe5af = 0x0;
    *(uint8_t*)0x7fff001fe5ae = 0x0;
    *(uint8_t*)0x7fff001fe5ad = 0x0;
    *(uint8_t*)0x7fff001fe5ac = 0x0;
    *(uint8_t*)0x7fff001fe5ab = 0x0;
    *(uint8_t*)0x7fff001fe5aa = 0x0;
    *(uint8_t*)0x7fff001fe5a9 = 0x0;
    *(uint64_t*)0x7fff001fe5a8 = v23053;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe5a7 = 0x81;
    *(uint8_t*)0x7fff001fe5a6 = 0xaf;
    *(uint8_t*)0x7fff001fe5a5 = 0x6d;
    *(uint8_t*)0x7fff001fe5a4 = 0xbf;
    *(uint8_t*)0x7fff001fe5a3 = 0x49;
    *(uint8_t*)0x7fff001fe5a2 = 0x21;
    *(uint8_t*)0x7fff001fe5a1 = 0x46;
    *(uint64_t*)0x7fff001fe5a0 = v23113;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe57f = 0x0;
    *(uint8_t*)0x7fff001fe57e = 0x0;
    *(uint8_t*)0x7fff001fe57d = 0x0;
    *(uint8_t*)0x7fff001fe57c = 0x1;
    *(uint8_t*)0x7fff001fe57b = 0x80;
    *(uint8_t*)0x7fff001fe57a = 0x3;
    *(uint8_t*)0x7fff001fe579 = 0x2c;
    *(uint64_t*)0x7fff001fe578 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe577 = 0x0;
    *(uint8_t*)0x7fff001fe576 = 0x0;
    *(uint8_t*)0x7fff001fe575 = 0x0;
    *(uint8_t*)0x7fff001fe574 = 0x1;
    *(uint8_t*)0x7fff001fe573 = 0x80;
    *(uint8_t*)0x7fff001fe572 = 0x3;
    *(uint8_t*)0x7fff001fe571 = 0x2b;
    *(uint64_t*)0x7fff001fe570 = v23411;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe56f = 0x0;
    *(uint8_t*)0x7fff001fe56e = 0x0;
    *(uint8_t*)0x7fff001fe56d = 0x0;
    *(uint8_t*)0x7fff001fe56c = 0x0;
    *(uint8_t*)0x7fff001fe56b = 0x0;
    *(uint8_t*)0x7fff001fe56a = 0x0;
    *(uint8_t*)0x7fff001fe569 = 0x0;
    *(uint64_t*)0x7fff001fe568 = v23396;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe567 = t839;
    *(uint8_t*)0x7fff001fe566 = t840;
    *(uint8_t*)0x7fff001fe565 = t841;
    *(uint8_t*)0x7fff001fe564 = t842;
    *(uint8_t*)0x7fff001fe563 = t843;
    *(uint8_t*)0x7fff001fe562 = t844;
    *(uint8_t*)0x7fff001fe561 = t845;
    *(uint64_t*)0x7fff001fe560 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe55f = 0x0;
    *(uint8_t*)0x7fff001fe55e = 0x0;
    *(uint8_t*)0x7fff001fe55d = 0x0;
    *(uint8_t*)0x7fff001fe55c = 0x1;
    *(uint8_t*)0x7fff001fe55b = 0x80;
    *(uint8_t*)0x7fff001fe55a = 0x18;
    *(uint8_t*)0x7fff001fe559 = 0x5f;
    *(uint64_t*)0x7fff001fe558 = v23427;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe557 = 0x3d;
    *(uint8_t*)0x7fff001fe556 = 0xba;
    *(uint8_t*)0x7fff001fe555 = 0xe1;
    *(uint8_t*)0x7fff001fe554 = 0x58;
    *(uint8_t*)0x7fff001fe553 = 0x2e;
    *(uint8_t*)0x7fff001fe552 = 0x83;
    *(uint8_t*)0x7fff001fe551 = 0x6;
    *(uint64_t*)0x7fff001fe550 = v23275;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe54f = 0x0;
    *(uint8_t*)0x7fff001fe54e = 0x0;
    *(uint8_t*)0x7fff001fe54d = 0x0;
    *(uint8_t*)0x7fff001fe54c = 0x0;
    *(uint8_t*)0x7fff001fe54b = 0x0;
    *(uint8_t*)0x7fff001fe54a = 0x0;
    *(uint8_t*)0x7fff001fe549 = 0x0;
    *(uint64_t*)0x7fff001fe548 = v23321;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe547 = 0x81;
    *(uint8_t*)0x7fff001fe546 = 0xaf;
    *(uint8_t*)0x7fff001fe545 = 0x6d;
    *(uint8_t*)0x7fff001fe544 = 0xbf;
    *(uint8_t*)0x7fff001fe543 = 0x49;
    *(uint8_t*)0x7fff001fe542 = 0x21;
    *(uint8_t*)0x7fff001fe541 = 0x46;
    *(uint64_t*)0x7fff001fe540 = v23381;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe51f = 0x0;
    *(uint8_t*)0x7fff001fe51e = 0x0;
    *(uint8_t*)0x7fff001fe51d = 0x0;
    *(uint8_t*)0x7fff001fe51c = 0x1;
    *(uint8_t*)0x7fff001fe51b = 0x80;
    *(uint8_t*)0x7fff001fe51a = 0x3;
    *(uint8_t*)0x7fff001fe519 = 0x2c;
    *(uint64_t*)0x7fff001fe518 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe517 = 0x0;
    *(uint8_t*)0x7fff001fe516 = 0x0;
    *(uint8_t*)0x7fff001fe515 = 0x0;
    *(uint8_t*)0x7fff001fe514 = 0x1;
    *(uint8_t*)0x7fff001fe513 = 0x80;
    *(uint8_t*)0x7fff001fe512 = 0x3;
    *(uint8_t*)0x7fff001fe511 = 0x2b;
    *(uint64_t*)0x7fff001fe510 = v23679;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe50f = 0x0;
    *(uint8_t*)0x7fff001fe50e = 0x0;
    *(uint8_t*)0x7fff001fe50d = 0x0;
    *(uint8_t*)0x7fff001fe50c = 0x0;
    *(uint8_t*)0x7fff001fe50b = 0x0;
    *(uint8_t*)0x7fff001fe50a = 0x0;
    *(uint8_t*)0x7fff001fe509 = 0x0;
    *(uint64_t*)0x7fff001fe508 = v23664;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe507 = t839;
    *(uint8_t*)0x7fff001fe506 = t840;
    *(uint8_t*)0x7fff001fe505 = t841;
    *(uint8_t*)0x7fff001fe504 = t842;
    *(uint8_t*)0x7fff001fe503 = t843;
    *(uint8_t*)0x7fff001fe502 = t844;
    *(uint8_t*)0x7fff001fe501 = t845;
    *(uint64_t*)0x7fff001fe500 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe4ff = 0x0;
    *(uint8_t*)0x7fff001fe4fe = 0x0;
    *(uint8_t*)0x7fff001fe4fd = 0x0;
    *(uint8_t*)0x7fff001fe4fc = 0x1;
    *(uint8_t*)0x7fff001fe4fb = 0x80;
    *(uint8_t*)0x7fff001fe4fa = 0x18;
    *(uint8_t*)0x7fff001fe4f9 = 0x5f;
    *(uint64_t*)0x7fff001fe4f8 = v23695;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe4f7 = 0x3d;
    *(uint8_t*)0x7fff001fe4f6 = 0xba;
    *(uint8_t*)0x7fff001fe4f5 = 0xe1;
    *(uint8_t*)0x7fff001fe4f4 = 0x58;
    *(uint8_t*)0x7fff001fe4f3 = 0x2e;
    *(uint8_t*)0x7fff001fe4f2 = 0x83;
    *(uint8_t*)0x7fff001fe4f1 = 0x6;
    *(uint64_t*)0x7fff001fe4f0 = v23543;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe4ef = 0x0;
    *(uint8_t*)0x7fff001fe4ee = 0x0;
    *(uint8_t*)0x7fff001fe4ed = 0x0;
    *(uint8_t*)0x7fff001fe4ec = 0x0;
    *(uint8_t*)0x7fff001fe4eb = 0x0;
    *(uint8_t*)0x7fff001fe4ea = 0x0;
    *(uint8_t*)0x7fff001fe4e9 = 0x0;
    *(uint64_t*)0x7fff001fe4e8 = v23589;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe4e7 = 0x81;
    *(uint8_t*)0x7fff001fe4e6 = 0xaf;
    *(uint8_t*)0x7fff001fe4e5 = 0x6d;
    *(uint8_t*)0x7fff001fe4e4 = 0xbf;
    *(uint8_t*)0x7fff001fe4e3 = 0x49;
    *(uint8_t*)0x7fff001fe4e2 = 0x21;
    *(uint8_t*)0x7fff001fe4e1 = 0x46;
    *(uint64_t*)0x7fff001fe4e0 = v23649;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe4bf = 0x0;
    *(uint8_t*)0x7fff001fe4be = 0x0;
    *(uint8_t*)0x7fff001fe4bd = 0x0;
    *(uint8_t*)0x7fff001fe4bc = 0x1;
    *(uint8_t*)0x7fff001fe4bb = 0x80;
    *(uint8_t*)0x7fff001fe4ba = 0x3;
    *(uint8_t*)0x7fff001fe4b9 = 0x2c;
    *(uint64_t*)0x7fff001fe4b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe4b7 = 0x0;
    *(uint8_t*)0x7fff001fe4b6 = 0x0;
    *(uint8_t*)0x7fff001fe4b5 = 0x0;
    *(uint8_t*)0x7fff001fe4b4 = 0x1;
    *(uint8_t*)0x7fff001fe4b3 = 0x80;
    *(uint8_t*)0x7fff001fe4b2 = 0x3;
    *(uint8_t*)0x7fff001fe4b1 = 0x2b;
    *(uint64_t*)0x7fff001fe4b0 = v23947;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe4af = 0x0;
    *(uint8_t*)0x7fff001fe4ae = 0x0;
    *(uint8_t*)0x7fff001fe4ad = 0x0;
    *(uint8_t*)0x7fff001fe4ac = 0x0;
    *(uint8_t*)0x7fff001fe4ab = 0x0;
    *(uint8_t*)0x7fff001fe4aa = 0x0;
    *(uint8_t*)0x7fff001fe4a9 = 0x0;
    *(uint64_t*)0x7fff001fe4a8 = v23932;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe4a7 = t839;
    *(uint8_t*)0x7fff001fe4a6 = t840;
    *(uint8_t*)0x7fff001fe4a5 = t841;
    *(uint8_t*)0x7fff001fe4a4 = t842;
    *(uint8_t*)0x7fff001fe4a3 = t843;
    *(uint8_t*)0x7fff001fe4a2 = t844;
    *(uint8_t*)0x7fff001fe4a1 = t845;
    *(uint64_t*)0x7fff001fe4a0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe49f = 0x0;
    *(uint8_t*)0x7fff001fe49e = 0x0;
    *(uint8_t*)0x7fff001fe49d = 0x0;
    *(uint8_t*)0x7fff001fe49c = 0x1;
    *(uint8_t*)0x7fff001fe49b = 0x80;
    *(uint8_t*)0x7fff001fe49a = 0x18;
    *(uint8_t*)0x7fff001fe499 = 0x5f;
    *(uint64_t*)0x7fff001fe498 = v23963;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe497 = 0x3d;
    *(uint8_t*)0x7fff001fe496 = 0xba;
    *(uint8_t*)0x7fff001fe495 = 0xe1;
    *(uint8_t*)0x7fff001fe494 = 0x58;
    *(uint8_t*)0x7fff001fe493 = 0x2e;
    *(uint8_t*)0x7fff001fe492 = 0x83;
    *(uint8_t*)0x7fff001fe491 = 0x6;
    *(uint64_t*)0x7fff001fe490 = v23811;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe48f = 0x0;
    *(uint8_t*)0x7fff001fe48e = 0x0;
    *(uint8_t*)0x7fff001fe48d = 0x0;
    *(uint8_t*)0x7fff001fe48c = 0x0;
    *(uint8_t*)0x7fff001fe48b = 0x0;
    *(uint8_t*)0x7fff001fe48a = 0x0;
    *(uint8_t*)0x7fff001fe489 = 0x0;
    *(uint64_t*)0x7fff001fe488 = v23857;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe487 = 0x81;
    *(uint8_t*)0x7fff001fe486 = 0xaf;
    *(uint8_t*)0x7fff001fe485 = 0x6d;
    *(uint8_t*)0x7fff001fe484 = 0xbf;
    *(uint8_t*)0x7fff001fe483 = 0x49;
    *(uint8_t*)0x7fff001fe482 = 0x21;
    *(uint8_t*)0x7fff001fe481 = 0x46;
    *(uint64_t*)0x7fff001fe480 = v23917;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe45f = 0x0;
    *(uint8_t*)0x7fff001fe45e = 0x0;
    *(uint8_t*)0x7fff001fe45d = 0x0;
    *(uint8_t*)0x7fff001fe45c = 0x1;
    *(uint8_t*)0x7fff001fe45b = 0x80;
    *(uint8_t*)0x7fff001fe45a = 0x3;
    *(uint8_t*)0x7fff001fe459 = 0x2c;
    *(uint64_t*)0x7fff001fe458 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe457 = 0x0;
    *(uint8_t*)0x7fff001fe456 = 0x0;
    *(uint8_t*)0x7fff001fe455 = 0x0;
    *(uint8_t*)0x7fff001fe454 = 0x1;
    *(uint8_t*)0x7fff001fe453 = 0x80;
    *(uint8_t*)0x7fff001fe452 = 0x3;
    *(uint8_t*)0x7fff001fe451 = 0x2b;
    *(uint64_t*)0x7fff001fe450 = v24215;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe44f = 0x0;
    *(uint8_t*)0x7fff001fe44e = 0x0;
    *(uint8_t*)0x7fff001fe44d = 0x0;
    *(uint8_t*)0x7fff001fe44c = 0x0;
    *(uint8_t*)0x7fff001fe44b = 0x0;
    *(uint8_t*)0x7fff001fe44a = 0x0;
    *(uint8_t*)0x7fff001fe449 = 0x0;
    *(uint64_t*)0x7fff001fe448 = v24200;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe447 = t839;
    *(uint8_t*)0x7fff001fe446 = t840;
    *(uint8_t*)0x7fff001fe445 = t841;
    *(uint8_t*)0x7fff001fe444 = t842;
    *(uint8_t*)0x7fff001fe443 = t843;
    *(uint8_t*)0x7fff001fe442 = t844;
    *(uint8_t*)0x7fff001fe441 = t845;
    *(uint64_t*)0x7fff001fe440 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe43f = 0x0;
    *(uint8_t*)0x7fff001fe43e = 0x0;
    *(uint8_t*)0x7fff001fe43d = 0x0;
    *(uint8_t*)0x7fff001fe43c = 0x1;
    *(uint8_t*)0x7fff001fe43b = 0x80;
    *(uint8_t*)0x7fff001fe43a = 0x18;
    *(uint8_t*)0x7fff001fe439 = 0x5f;
    *(uint64_t*)0x7fff001fe438 = v24231;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe437 = 0x3d;
    *(uint8_t*)0x7fff001fe436 = 0xba;
    *(uint8_t*)0x7fff001fe435 = 0xe1;
    *(uint8_t*)0x7fff001fe434 = 0x58;
    *(uint8_t*)0x7fff001fe433 = 0x2e;
    *(uint8_t*)0x7fff001fe432 = 0x83;
    *(uint8_t*)0x7fff001fe431 = 0x6;
    *(uint64_t*)0x7fff001fe430 = v24079;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe42f = 0x0;
    *(uint8_t*)0x7fff001fe42e = 0x0;
    *(uint8_t*)0x7fff001fe42d = 0x0;
    *(uint8_t*)0x7fff001fe42c = 0x0;
    *(uint8_t*)0x7fff001fe42b = 0x0;
    *(uint8_t*)0x7fff001fe42a = 0x0;
    *(uint8_t*)0x7fff001fe429 = 0x0;
    *(uint64_t*)0x7fff001fe428 = v24125;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe427 = 0x81;
    *(uint8_t*)0x7fff001fe426 = 0xaf;
    *(uint8_t*)0x7fff001fe425 = 0x6d;
    *(uint8_t*)0x7fff001fe424 = 0xbf;
    *(uint8_t*)0x7fff001fe423 = 0x49;
    *(uint8_t*)0x7fff001fe422 = 0x21;
    *(uint8_t*)0x7fff001fe421 = 0x46;
    *(uint64_t*)0x7fff001fe420 = v24185;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe3ff = 0x0;
    *(uint8_t*)0x7fff001fe3fe = 0x0;
    *(uint8_t*)0x7fff001fe3fd = 0x0;
    *(uint8_t*)0x7fff001fe3fc = 0x1;
    *(uint8_t*)0x7fff001fe3fb = 0x80;
    *(uint8_t*)0x7fff001fe3fa = 0x3;
    *(uint8_t*)0x7fff001fe3f9 = 0x2c;
    *(uint64_t*)0x7fff001fe3f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe3f7 = 0x0;
    *(uint8_t*)0x7fff001fe3f6 = 0x0;
    *(uint8_t*)0x7fff001fe3f5 = 0x0;
    *(uint8_t*)0x7fff001fe3f4 = 0x1;
    *(uint8_t*)0x7fff001fe3f3 = 0x80;
    *(uint8_t*)0x7fff001fe3f2 = 0x3;
    *(uint8_t*)0x7fff001fe3f1 = 0x2b;
    *(uint64_t*)0x7fff001fe3f0 = v24483;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe3ef = 0x0;
    *(uint8_t*)0x7fff001fe3ee = 0x0;
    *(uint8_t*)0x7fff001fe3ed = 0x0;
    *(uint8_t*)0x7fff001fe3ec = 0x0;
    *(uint8_t*)0x7fff001fe3eb = 0x0;
    *(uint8_t*)0x7fff001fe3ea = 0x0;
    *(uint8_t*)0x7fff001fe3e9 = 0x0;
    *(uint64_t*)0x7fff001fe3e8 = v24468;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe3e7 = t839;
    *(uint8_t*)0x7fff001fe3e6 = t840;
    *(uint8_t*)0x7fff001fe3e5 = t841;
    *(uint8_t*)0x7fff001fe3e4 = t842;
    *(uint8_t*)0x7fff001fe3e3 = t843;
    *(uint8_t*)0x7fff001fe3e2 = t844;
    *(uint8_t*)0x7fff001fe3e1 = t845;
    *(uint64_t*)0x7fff001fe3e0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe3df = 0x0;
    *(uint8_t*)0x7fff001fe3de = 0x0;
    *(uint8_t*)0x7fff001fe3dd = 0x0;
    *(uint8_t*)0x7fff001fe3dc = 0x1;
    *(uint8_t*)0x7fff001fe3db = 0x80;
    *(uint8_t*)0x7fff001fe3da = 0x18;
    *(uint8_t*)0x7fff001fe3d9 = 0x5f;
    *(uint64_t*)0x7fff001fe3d8 = v24499;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe3d7 = 0x3d;
    *(uint8_t*)0x7fff001fe3d6 = 0xba;
    *(uint8_t*)0x7fff001fe3d5 = 0xe1;
    *(uint8_t*)0x7fff001fe3d4 = 0x58;
    *(uint8_t*)0x7fff001fe3d3 = 0x2e;
    *(uint8_t*)0x7fff001fe3d2 = 0x83;
    *(uint8_t*)0x7fff001fe3d1 = 0x6;
    *(uint64_t*)0x7fff001fe3d0 = v24347;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe3cf = 0x0;
    *(uint8_t*)0x7fff001fe3ce = 0x0;
    *(uint8_t*)0x7fff001fe3cd = 0x0;
    *(uint8_t*)0x7fff001fe3cc = 0x0;
    *(uint8_t*)0x7fff001fe3cb = 0x0;
    *(uint8_t*)0x7fff001fe3ca = 0x0;
    *(uint8_t*)0x7fff001fe3c9 = 0x0;
    *(uint64_t*)0x7fff001fe3c8 = v24393;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe3c7 = 0x81;
    *(uint8_t*)0x7fff001fe3c6 = 0xaf;
    *(uint8_t*)0x7fff001fe3c5 = 0x6d;
    *(uint8_t*)0x7fff001fe3c4 = 0xbf;
    *(uint8_t*)0x7fff001fe3c3 = 0x49;
    *(uint8_t*)0x7fff001fe3c2 = 0x21;
    *(uint8_t*)0x7fff001fe3c1 = 0x46;
    *(uint64_t*)0x7fff001fe3c0 = v24453;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe39f = 0x0;
    *(uint8_t*)0x7fff001fe39e = 0x0;
    *(uint8_t*)0x7fff001fe39d = 0x0;
    *(uint8_t*)0x7fff001fe39c = 0x1;
    *(uint8_t*)0x7fff001fe39b = 0x80;
    *(uint8_t*)0x7fff001fe39a = 0x3;
    *(uint8_t*)0x7fff001fe399 = 0x2c;
    *(uint64_t*)0x7fff001fe398 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe397 = 0x0;
    *(uint8_t*)0x7fff001fe396 = 0x0;
    *(uint8_t*)0x7fff001fe395 = 0x0;
    *(uint8_t*)0x7fff001fe394 = 0x1;
    *(uint8_t*)0x7fff001fe393 = 0x80;
    *(uint8_t*)0x7fff001fe392 = 0x3;
    *(uint8_t*)0x7fff001fe391 = 0x2b;
    *(uint64_t*)0x7fff001fe390 = v24751;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe38f = 0x0;
    *(uint8_t*)0x7fff001fe38e = 0x0;
    *(uint8_t*)0x7fff001fe38d = 0x0;
    *(uint8_t*)0x7fff001fe38c = 0x0;
    *(uint8_t*)0x7fff001fe38b = 0x0;
    *(uint8_t*)0x7fff001fe38a = 0x0;
    *(uint8_t*)0x7fff001fe389 = 0x0;
    *(uint64_t*)0x7fff001fe388 = v24736;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe387 = t839;
    *(uint8_t*)0x7fff001fe386 = t840;
    *(uint8_t*)0x7fff001fe385 = t841;
    *(uint8_t*)0x7fff001fe384 = t842;
    *(uint8_t*)0x7fff001fe383 = t843;
    *(uint8_t*)0x7fff001fe382 = t844;
    *(uint8_t*)0x7fff001fe381 = t845;
    *(uint64_t*)0x7fff001fe380 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe37f = 0x0;
    *(uint8_t*)0x7fff001fe37e = 0x0;
    *(uint8_t*)0x7fff001fe37d = 0x0;
    *(uint8_t*)0x7fff001fe37c = 0x1;
    *(uint8_t*)0x7fff001fe37b = 0x80;
    *(uint8_t*)0x7fff001fe37a = 0x18;
    *(uint8_t*)0x7fff001fe379 = 0x5f;
    *(uint64_t*)0x7fff001fe378 = v24767;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe377 = 0x3d;
    *(uint8_t*)0x7fff001fe376 = 0xba;
    *(uint8_t*)0x7fff001fe375 = 0xe1;
    *(uint8_t*)0x7fff001fe374 = 0x58;
    *(uint8_t*)0x7fff001fe373 = 0x2e;
    *(uint8_t*)0x7fff001fe372 = 0x83;
    *(uint8_t*)0x7fff001fe371 = 0x6;
    *(uint64_t*)0x7fff001fe370 = v24615;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe36f = 0x0;
    *(uint8_t*)0x7fff001fe36e = 0x0;
    *(uint8_t*)0x7fff001fe36d = 0x0;
    *(uint8_t*)0x7fff001fe36c = 0x0;
    *(uint8_t*)0x7fff001fe36b = 0x0;
    *(uint8_t*)0x7fff001fe36a = 0x0;
    *(uint8_t*)0x7fff001fe369 = 0x0;
    *(uint64_t*)0x7fff001fe368 = v24661;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe367 = 0x81;
    *(uint8_t*)0x7fff001fe366 = 0xaf;
    *(uint8_t*)0x7fff001fe365 = 0x6d;
    *(uint8_t*)0x7fff001fe364 = 0xbf;
    *(uint8_t*)0x7fff001fe363 = 0x49;
    *(uint8_t*)0x7fff001fe362 = 0x21;
    *(uint8_t*)0x7fff001fe361 = 0x46;
    *(uint64_t*)0x7fff001fe360 = v24721;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe33f = 0x0;
    *(uint8_t*)0x7fff001fe33e = 0x0;
    *(uint8_t*)0x7fff001fe33d = 0x0;
    *(uint8_t*)0x7fff001fe33c = 0x1;
    *(uint8_t*)0x7fff001fe33b = 0x80;
    *(uint8_t*)0x7fff001fe33a = 0x3;
    *(uint8_t*)0x7fff001fe339 = 0x2c;
    *(uint64_t*)0x7fff001fe338 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe337 = 0x0;
    *(uint8_t*)0x7fff001fe336 = 0x0;
    *(uint8_t*)0x7fff001fe335 = 0x0;
    *(uint8_t*)0x7fff001fe334 = 0x1;
    *(uint8_t*)0x7fff001fe333 = 0x80;
    *(uint8_t*)0x7fff001fe332 = 0x3;
    *(uint8_t*)0x7fff001fe331 = 0x2b;
    *(uint64_t*)0x7fff001fe330 = v25019;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe32f = 0x0;
    *(uint8_t*)0x7fff001fe32e = 0x0;
    *(uint8_t*)0x7fff001fe32d = 0x0;
    *(uint8_t*)0x7fff001fe32c = 0x0;
    *(uint8_t*)0x7fff001fe32b = 0x0;
    *(uint8_t*)0x7fff001fe32a = 0x0;
    *(uint8_t*)0x7fff001fe329 = 0x0;
    *(uint64_t*)0x7fff001fe328 = v25004;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe327 = t839;
    *(uint8_t*)0x7fff001fe326 = t840;
    *(uint8_t*)0x7fff001fe325 = t841;
    *(uint8_t*)0x7fff001fe324 = t842;
    *(uint8_t*)0x7fff001fe323 = t843;
    *(uint8_t*)0x7fff001fe322 = t844;
    *(uint8_t*)0x7fff001fe321 = t845;
    *(uint64_t*)0x7fff001fe320 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe31f = 0x0;
    *(uint8_t*)0x7fff001fe31e = 0x0;
    *(uint8_t*)0x7fff001fe31d = 0x0;
    *(uint8_t*)0x7fff001fe31c = 0x1;
    *(uint8_t*)0x7fff001fe31b = 0x80;
    *(uint8_t*)0x7fff001fe31a = 0x18;
    *(uint8_t*)0x7fff001fe319 = 0x5f;
    *(uint64_t*)0x7fff001fe318 = v25035;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe317 = 0x3d;
    *(uint8_t*)0x7fff001fe316 = 0xba;
    *(uint8_t*)0x7fff001fe315 = 0xe1;
    *(uint8_t*)0x7fff001fe314 = 0x58;
    *(uint8_t*)0x7fff001fe313 = 0x2e;
    *(uint8_t*)0x7fff001fe312 = 0x83;
    *(uint8_t*)0x7fff001fe311 = 0x6;
    *(uint64_t*)0x7fff001fe310 = v24883;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe30f = 0x0;
    *(uint8_t*)0x7fff001fe30e = 0x0;
    *(uint8_t*)0x7fff001fe30d = 0x0;
    *(uint8_t*)0x7fff001fe30c = 0x0;
    *(uint8_t*)0x7fff001fe30b = 0x0;
    *(uint8_t*)0x7fff001fe30a = 0x0;
    *(uint8_t*)0x7fff001fe309 = 0x0;
    *(uint64_t*)0x7fff001fe308 = v24929;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe307 = 0x81;
    *(uint8_t*)0x7fff001fe306 = 0xaf;
    *(uint8_t*)0x7fff001fe305 = 0x6d;
    *(uint8_t*)0x7fff001fe304 = 0xbf;
    *(uint8_t*)0x7fff001fe303 = 0x49;
    *(uint8_t*)0x7fff001fe302 = 0x21;
    *(uint8_t*)0x7fff001fe301 = 0x46;
    *(uint64_t*)0x7fff001fe300 = v24989;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe2df = 0x0;
    *(uint8_t*)0x7fff001fe2de = 0x0;
    *(uint8_t*)0x7fff001fe2dd = 0x0;
    *(uint8_t*)0x7fff001fe2dc = 0x1;
    *(uint8_t*)0x7fff001fe2db = 0x80;
    *(uint8_t*)0x7fff001fe2da = 0x3;
    *(uint8_t*)0x7fff001fe2d9 = 0x2c;
    *(uint64_t*)0x7fff001fe2d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe2d7 = 0x0;
    *(uint8_t*)0x7fff001fe2d6 = 0x0;
    *(uint8_t*)0x7fff001fe2d5 = 0x0;
    *(uint8_t*)0x7fff001fe2d4 = 0x1;
    *(uint8_t*)0x7fff001fe2d3 = 0x80;
    *(uint8_t*)0x7fff001fe2d2 = 0x3;
    *(uint8_t*)0x7fff001fe2d1 = 0x2b;
    *(uint64_t*)0x7fff001fe2d0 = v25287;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe2cf = 0x0;
    *(uint8_t*)0x7fff001fe2ce = 0x0;
    *(uint8_t*)0x7fff001fe2cd = 0x0;
    *(uint8_t*)0x7fff001fe2cc = 0x0;
    *(uint8_t*)0x7fff001fe2cb = 0x0;
    *(uint8_t*)0x7fff001fe2ca = 0x0;
    *(uint8_t*)0x7fff001fe2c9 = 0x0;
    *(uint64_t*)0x7fff001fe2c8 = v25272;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe2c7 = t839;
    *(uint8_t*)0x7fff001fe2c6 = t840;
    *(uint8_t*)0x7fff001fe2c5 = t841;
    *(uint8_t*)0x7fff001fe2c4 = t842;
    *(uint8_t*)0x7fff001fe2c3 = t843;
    *(uint8_t*)0x7fff001fe2c2 = t844;
    *(uint8_t*)0x7fff001fe2c1 = t845;
    *(uint64_t*)0x7fff001fe2c0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe2bf = 0x0;
    *(uint8_t*)0x7fff001fe2be = 0x0;
    *(uint8_t*)0x7fff001fe2bd = 0x0;
    *(uint8_t*)0x7fff001fe2bc = 0x1;
    *(uint8_t*)0x7fff001fe2bb = 0x80;
    *(uint8_t*)0x7fff001fe2ba = 0x18;
    *(uint8_t*)0x7fff001fe2b9 = 0x5f;
    *(uint64_t*)0x7fff001fe2b8 = v25303;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe2b7 = 0x3d;
    *(uint8_t*)0x7fff001fe2b6 = 0xba;
    *(uint8_t*)0x7fff001fe2b5 = 0xe1;
    *(uint8_t*)0x7fff001fe2b4 = 0x58;
    *(uint8_t*)0x7fff001fe2b3 = 0x2e;
    *(uint8_t*)0x7fff001fe2b2 = 0x83;
    *(uint8_t*)0x7fff001fe2b1 = 0x6;
    *(uint64_t*)0x7fff001fe2b0 = v25151;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe2af = 0x0;
    *(uint8_t*)0x7fff001fe2ae = 0x0;
    *(uint8_t*)0x7fff001fe2ad = 0x0;
    *(uint8_t*)0x7fff001fe2ac = 0x0;
    *(uint8_t*)0x7fff001fe2ab = 0x0;
    *(uint8_t*)0x7fff001fe2aa = 0x0;
    *(uint8_t*)0x7fff001fe2a9 = 0x0;
    *(uint64_t*)0x7fff001fe2a8 = v25197;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe2a7 = 0x81;
    *(uint8_t*)0x7fff001fe2a6 = 0xaf;
    *(uint8_t*)0x7fff001fe2a5 = 0x6d;
    *(uint8_t*)0x7fff001fe2a4 = 0xbf;
    *(uint8_t*)0x7fff001fe2a3 = 0x49;
    *(uint8_t*)0x7fff001fe2a2 = 0x21;
    *(uint8_t*)0x7fff001fe2a1 = 0x46;
    *(uint64_t*)0x7fff001fe2a0 = v25257;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe27f = 0x0;
    *(uint8_t*)0x7fff001fe27e = 0x0;
    *(uint8_t*)0x7fff001fe27d = 0x0;
    *(uint8_t*)0x7fff001fe27c = 0x1;
    *(uint8_t*)0x7fff001fe27b = 0x80;
    *(uint8_t*)0x7fff001fe27a = 0x3;
    *(uint8_t*)0x7fff001fe279 = 0x2c;
    *(uint64_t*)0x7fff001fe278 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe277 = 0x0;
    *(uint8_t*)0x7fff001fe276 = 0x0;
    *(uint8_t*)0x7fff001fe275 = 0x0;
    *(uint8_t*)0x7fff001fe274 = 0x1;
    *(uint8_t*)0x7fff001fe273 = 0x80;
    *(uint8_t*)0x7fff001fe272 = 0x3;
    *(uint8_t*)0x7fff001fe271 = 0x2b;
    *(uint64_t*)0x7fff001fe270 = v25555;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe26f = 0x0;
    *(uint8_t*)0x7fff001fe26e = 0x0;
    *(uint8_t*)0x7fff001fe26d = 0x0;
    *(uint8_t*)0x7fff001fe26c = 0x0;
    *(uint8_t*)0x7fff001fe26b = 0x0;
    *(uint8_t*)0x7fff001fe26a = 0x0;
    *(uint8_t*)0x7fff001fe269 = 0x0;
    *(uint64_t*)0x7fff001fe268 = v25540;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe267 = t839;
    *(uint8_t*)0x7fff001fe266 = t840;
    *(uint8_t*)0x7fff001fe265 = t841;
    *(uint8_t*)0x7fff001fe264 = t842;
    *(uint8_t*)0x7fff001fe263 = t843;
    *(uint8_t*)0x7fff001fe262 = t844;
    *(uint8_t*)0x7fff001fe261 = t845;
    *(uint64_t*)0x7fff001fe260 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe25f = 0x0;
    *(uint8_t*)0x7fff001fe25e = 0x0;
    *(uint8_t*)0x7fff001fe25d = 0x0;
    *(uint8_t*)0x7fff001fe25c = 0x1;
    *(uint8_t*)0x7fff001fe25b = 0x80;
    *(uint8_t*)0x7fff001fe25a = 0x18;
    *(uint8_t*)0x7fff001fe259 = 0x5f;
    *(uint64_t*)0x7fff001fe258 = v25571;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe257 = 0x3d;
    *(uint8_t*)0x7fff001fe256 = 0xba;
    *(uint8_t*)0x7fff001fe255 = 0xe1;
    *(uint8_t*)0x7fff001fe254 = 0x58;
    *(uint8_t*)0x7fff001fe253 = 0x2e;
    *(uint8_t*)0x7fff001fe252 = 0x83;
    *(uint8_t*)0x7fff001fe251 = 0x6;
    *(uint64_t*)0x7fff001fe250 = v25419;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe24f = 0x0;
    *(uint8_t*)0x7fff001fe24e = 0x0;
    *(uint8_t*)0x7fff001fe24d = 0x0;
    *(uint8_t*)0x7fff001fe24c = 0x0;
    *(uint8_t*)0x7fff001fe24b = 0x0;
    *(uint8_t*)0x7fff001fe24a = 0x0;
    *(uint8_t*)0x7fff001fe249 = 0x0;
    *(uint64_t*)0x7fff001fe248 = v25465;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe247 = 0x81;
    *(uint8_t*)0x7fff001fe246 = 0xaf;
    *(uint8_t*)0x7fff001fe245 = 0x6d;
    *(uint8_t*)0x7fff001fe244 = 0xbf;
    *(uint8_t*)0x7fff001fe243 = 0x49;
    *(uint8_t*)0x7fff001fe242 = 0x21;
    *(uint8_t*)0x7fff001fe241 = 0x46;
    *(uint64_t*)0x7fff001fe240 = v25525;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe21f = 0x0;
    *(uint8_t*)0x7fff001fe21e = 0x0;
    *(uint8_t*)0x7fff001fe21d = 0x0;
    *(uint8_t*)0x7fff001fe21c = 0x1;
    *(uint8_t*)0x7fff001fe21b = 0x80;
    *(uint8_t*)0x7fff001fe21a = 0x3;
    *(uint8_t*)0x7fff001fe219 = 0x2c;
    *(uint64_t*)0x7fff001fe218 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe217 = 0x0;
    *(uint8_t*)0x7fff001fe216 = 0x0;
    *(uint8_t*)0x7fff001fe215 = 0x0;
    *(uint8_t*)0x7fff001fe214 = 0x1;
    *(uint8_t*)0x7fff001fe213 = 0x80;
    *(uint8_t*)0x7fff001fe212 = 0x3;
    *(uint8_t*)0x7fff001fe211 = 0x2b;
    *(uint64_t*)0x7fff001fe210 = v25823;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe20f = 0x0;
    *(uint8_t*)0x7fff001fe20e = 0x0;
    *(uint8_t*)0x7fff001fe20d = 0x0;
    *(uint8_t*)0x7fff001fe20c = 0x0;
    *(uint8_t*)0x7fff001fe20b = 0x0;
    *(uint8_t*)0x7fff001fe20a = 0x0;
    *(uint8_t*)0x7fff001fe209 = 0x0;
    *(uint64_t*)0x7fff001fe208 = v25808;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe207 = t839;
    *(uint8_t*)0x7fff001fe206 = t840;
    *(uint8_t*)0x7fff001fe205 = t841;
    *(uint8_t*)0x7fff001fe204 = t842;
    *(uint8_t*)0x7fff001fe203 = t843;
    *(uint8_t*)0x7fff001fe202 = t844;
    *(uint8_t*)0x7fff001fe201 = t845;
    *(uint64_t*)0x7fff001fe200 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe1ff = 0x0;
    *(uint8_t*)0x7fff001fe1fe = 0x0;
    *(uint8_t*)0x7fff001fe1fd = 0x0;
    *(uint8_t*)0x7fff001fe1fc = 0x1;
    *(uint8_t*)0x7fff001fe1fb = 0x80;
    *(uint8_t*)0x7fff001fe1fa = 0x18;
    *(uint8_t*)0x7fff001fe1f9 = 0x5f;
    *(uint64_t*)0x7fff001fe1f8 = v25839;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe1f7 = 0x3d;
    *(uint8_t*)0x7fff001fe1f6 = 0xba;
    *(uint8_t*)0x7fff001fe1f5 = 0xe1;
    *(uint8_t*)0x7fff001fe1f4 = 0x58;
    *(uint8_t*)0x7fff001fe1f3 = 0x2e;
    *(uint8_t*)0x7fff001fe1f2 = 0x83;
    *(uint8_t*)0x7fff001fe1f1 = 0x6;
    *(uint64_t*)0x7fff001fe1f0 = v25687;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe1ef = 0x0;
    *(uint8_t*)0x7fff001fe1ee = 0x0;
    *(uint8_t*)0x7fff001fe1ed = 0x0;
    *(uint8_t*)0x7fff001fe1ec = 0x0;
    *(uint8_t*)0x7fff001fe1eb = 0x0;
    *(uint8_t*)0x7fff001fe1ea = 0x0;
    *(uint8_t*)0x7fff001fe1e9 = 0x0;
    *(uint64_t*)0x7fff001fe1e8 = v25733;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe1e7 = 0x81;
    *(uint8_t*)0x7fff001fe1e6 = 0xaf;
    *(uint8_t*)0x7fff001fe1e5 = 0x6d;
    *(uint8_t*)0x7fff001fe1e4 = 0xbf;
    *(uint8_t*)0x7fff001fe1e3 = 0x49;
    *(uint8_t*)0x7fff001fe1e2 = 0x21;
    *(uint8_t*)0x7fff001fe1e1 = 0x46;
    *(uint64_t*)0x7fff001fe1e0 = v25793;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe1bf = 0x0;
    *(uint8_t*)0x7fff001fe1be = 0x0;
    *(uint8_t*)0x7fff001fe1bd = 0x0;
    *(uint8_t*)0x7fff001fe1bc = 0x1;
    *(uint8_t*)0x7fff001fe1bb = 0x80;
    *(uint8_t*)0x7fff001fe1ba = 0x3;
    *(uint8_t*)0x7fff001fe1b9 = 0x2c;
    *(uint64_t*)0x7fff001fe1b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe1b7 = 0x0;
    *(uint8_t*)0x7fff001fe1b6 = 0x0;
    *(uint8_t*)0x7fff001fe1b5 = 0x0;
    *(uint8_t*)0x7fff001fe1b4 = 0x1;
    *(uint8_t*)0x7fff001fe1b3 = 0x80;
    *(uint8_t*)0x7fff001fe1b2 = 0x3;
    *(uint8_t*)0x7fff001fe1b1 = 0x2b;
    *(uint64_t*)0x7fff001fe1b0 = v26091;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe1af = 0x0;
    *(uint8_t*)0x7fff001fe1ae = 0x0;
    *(uint8_t*)0x7fff001fe1ad = 0x0;
    *(uint8_t*)0x7fff001fe1ac = 0x0;
    *(uint8_t*)0x7fff001fe1ab = 0x0;
    *(uint8_t*)0x7fff001fe1aa = 0x0;
    *(uint8_t*)0x7fff001fe1a9 = 0x0;
    *(uint64_t*)0x7fff001fe1a8 = v26076;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe1a7 = t839;
    *(uint8_t*)0x7fff001fe1a6 = t840;
    *(uint8_t*)0x7fff001fe1a5 = t841;
    *(uint8_t*)0x7fff001fe1a4 = t842;
    *(uint8_t*)0x7fff001fe1a3 = t843;
    *(uint8_t*)0x7fff001fe1a2 = t844;
    *(uint8_t*)0x7fff001fe1a1 = t845;
    *(uint64_t*)0x7fff001fe1a0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe19f = 0x0;
    *(uint8_t*)0x7fff001fe19e = 0x0;
    *(uint8_t*)0x7fff001fe19d = 0x0;
    *(uint8_t*)0x7fff001fe19c = 0x1;
    *(uint8_t*)0x7fff001fe19b = 0x80;
    *(uint8_t*)0x7fff001fe19a = 0x18;
    *(uint8_t*)0x7fff001fe199 = 0x5f;
    *(uint64_t*)0x7fff001fe198 = v26107;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe197 = 0x3d;
    *(uint8_t*)0x7fff001fe196 = 0xba;
    *(uint8_t*)0x7fff001fe195 = 0xe1;
    *(uint8_t*)0x7fff001fe194 = 0x58;
    *(uint8_t*)0x7fff001fe193 = 0x2e;
    *(uint8_t*)0x7fff001fe192 = 0x83;
    *(uint8_t*)0x7fff001fe191 = 0x6;
    *(uint64_t*)0x7fff001fe190 = v25955;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe18f = 0x0;
    *(uint8_t*)0x7fff001fe18e = 0x0;
    *(uint8_t*)0x7fff001fe18d = 0x0;
    *(uint8_t*)0x7fff001fe18c = 0x0;
    *(uint8_t*)0x7fff001fe18b = 0x0;
    *(uint8_t*)0x7fff001fe18a = 0x0;
    *(uint8_t*)0x7fff001fe189 = 0x0;
    *(uint64_t*)0x7fff001fe188 = v26001;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe187 = 0x81;
    *(uint8_t*)0x7fff001fe186 = 0xaf;
    *(uint8_t*)0x7fff001fe185 = 0x6d;
    *(uint8_t*)0x7fff001fe184 = 0xbf;
    *(uint8_t*)0x7fff001fe183 = 0x49;
    *(uint8_t*)0x7fff001fe182 = 0x21;
    *(uint8_t*)0x7fff001fe181 = 0x46;
    *(uint64_t*)0x7fff001fe180 = v26061;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe15f = 0x0;
    *(uint8_t*)0x7fff001fe15e = 0x0;
    *(uint8_t*)0x7fff001fe15d = 0x0;
    *(uint8_t*)0x7fff001fe15c = 0x1;
    *(uint8_t*)0x7fff001fe15b = 0x80;
    *(uint8_t*)0x7fff001fe15a = 0x3;
    *(uint8_t*)0x7fff001fe159 = 0x2c;
    *(uint64_t*)0x7fff001fe158 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe157 = 0x0;
    *(uint8_t*)0x7fff001fe156 = 0x0;
    *(uint8_t*)0x7fff001fe155 = 0x0;
    *(uint8_t*)0x7fff001fe154 = 0x1;
    *(uint8_t*)0x7fff001fe153 = 0x80;
    *(uint8_t*)0x7fff001fe152 = 0x3;
    *(uint8_t*)0x7fff001fe151 = 0x2b;
    *(uint64_t*)0x7fff001fe150 = v26359;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe14f = 0x0;
    *(uint8_t*)0x7fff001fe14e = 0x0;
    *(uint8_t*)0x7fff001fe14d = 0x0;
    *(uint8_t*)0x7fff001fe14c = 0x0;
    *(uint8_t*)0x7fff001fe14b = 0x0;
    *(uint8_t*)0x7fff001fe14a = 0x0;
    *(uint8_t*)0x7fff001fe149 = 0x0;
    *(uint64_t*)0x7fff001fe148 = v26344;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe147 = t839;
    *(uint8_t*)0x7fff001fe146 = t840;
    *(uint8_t*)0x7fff001fe145 = t841;
    *(uint8_t*)0x7fff001fe144 = t842;
    *(uint8_t*)0x7fff001fe143 = t843;
    *(uint8_t*)0x7fff001fe142 = t844;
    *(uint8_t*)0x7fff001fe141 = t845;
    *(uint64_t*)0x7fff001fe140 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe13f = 0x0;
    *(uint8_t*)0x7fff001fe13e = 0x0;
    *(uint8_t*)0x7fff001fe13d = 0x0;
    *(uint8_t*)0x7fff001fe13c = 0x1;
    *(uint8_t*)0x7fff001fe13b = 0x80;
    *(uint8_t*)0x7fff001fe13a = 0x18;
    *(uint8_t*)0x7fff001fe139 = 0x5f;
    *(uint64_t*)0x7fff001fe138 = v26375;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe137 = 0x3d;
    *(uint8_t*)0x7fff001fe136 = 0xba;
    *(uint8_t*)0x7fff001fe135 = 0xe1;
    *(uint8_t*)0x7fff001fe134 = 0x58;
    *(uint8_t*)0x7fff001fe133 = 0x2e;
    *(uint8_t*)0x7fff001fe132 = 0x83;
    *(uint8_t*)0x7fff001fe131 = 0x6;
    *(uint64_t*)0x7fff001fe130 = v26223;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe12f = 0x0;
    *(uint8_t*)0x7fff001fe12e = 0x0;
    *(uint8_t*)0x7fff001fe12d = 0x0;
    *(uint8_t*)0x7fff001fe12c = 0x0;
    *(uint8_t*)0x7fff001fe12b = 0x0;
    *(uint8_t*)0x7fff001fe12a = 0x0;
    *(uint8_t*)0x7fff001fe129 = 0x0;
    *(uint64_t*)0x7fff001fe128 = v26269;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe127 = 0x81;
    *(uint8_t*)0x7fff001fe126 = 0xaf;
    *(uint8_t*)0x7fff001fe125 = 0x6d;
    *(uint8_t*)0x7fff001fe124 = 0xbf;
    *(uint8_t*)0x7fff001fe123 = 0x49;
    *(uint8_t*)0x7fff001fe122 = 0x21;
    *(uint8_t*)0x7fff001fe121 = 0x46;
    *(uint64_t*)0x7fff001fe120 = v26329;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe0ff = 0x0;
    *(uint8_t*)0x7fff001fe0fe = 0x0;
    *(uint8_t*)0x7fff001fe0fd = 0x0;
    *(uint8_t*)0x7fff001fe0fc = 0x1;
    *(uint8_t*)0x7fff001fe0fb = 0x80;
    *(uint8_t*)0x7fff001fe0fa = 0x3;
    *(uint8_t*)0x7fff001fe0f9 = 0x2c;
    *(uint64_t*)0x7fff001fe0f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe0f7 = 0x0;
    *(uint8_t*)0x7fff001fe0f6 = 0x0;
    *(uint8_t*)0x7fff001fe0f5 = 0x0;
    *(uint8_t*)0x7fff001fe0f4 = 0x1;
    *(uint8_t*)0x7fff001fe0f3 = 0x80;
    *(uint8_t*)0x7fff001fe0f2 = 0x3;
    *(uint8_t*)0x7fff001fe0f1 = 0x2b;
    *(uint64_t*)0x7fff001fe0f0 = v26627;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe0ef = 0x0;
    *(uint8_t*)0x7fff001fe0ee = 0x0;
    *(uint8_t*)0x7fff001fe0ed = 0x0;
    *(uint8_t*)0x7fff001fe0ec = 0x0;
    *(uint8_t*)0x7fff001fe0eb = 0x0;
    *(uint8_t*)0x7fff001fe0ea = 0x0;
    *(uint8_t*)0x7fff001fe0e9 = 0x0;
    *(uint64_t*)0x7fff001fe0e8 = v26612;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe0e7 = t839;
    *(uint8_t*)0x7fff001fe0e6 = t840;
    *(uint8_t*)0x7fff001fe0e5 = t841;
    *(uint8_t*)0x7fff001fe0e4 = t842;
    *(uint8_t*)0x7fff001fe0e3 = t843;
    *(uint8_t*)0x7fff001fe0e2 = t844;
    *(uint8_t*)0x7fff001fe0e1 = t845;
    *(uint64_t*)0x7fff001fe0e0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe0df = 0x0;
    *(uint8_t*)0x7fff001fe0de = 0x0;
    *(uint8_t*)0x7fff001fe0dd = 0x0;
    *(uint8_t*)0x7fff001fe0dc = 0x1;
    *(uint8_t*)0x7fff001fe0db = 0x80;
    *(uint8_t*)0x7fff001fe0da = 0x18;
    *(uint8_t*)0x7fff001fe0d9 = 0x5f;
    *(uint64_t*)0x7fff001fe0d8 = v26643;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe0d7 = 0x3d;
    *(uint8_t*)0x7fff001fe0d6 = 0xba;
    *(uint8_t*)0x7fff001fe0d5 = 0xe1;
    *(uint8_t*)0x7fff001fe0d4 = 0x58;
    *(uint8_t*)0x7fff001fe0d3 = 0x2e;
    *(uint8_t*)0x7fff001fe0d2 = 0x83;
    *(uint8_t*)0x7fff001fe0d1 = 0x6;
    *(uint64_t*)0x7fff001fe0d0 = v26491;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe0cf = 0x0;
    *(uint8_t*)0x7fff001fe0ce = 0x0;
    *(uint8_t*)0x7fff001fe0cd = 0x0;
    *(uint8_t*)0x7fff001fe0cc = 0x0;
    *(uint8_t*)0x7fff001fe0cb = 0x0;
    *(uint8_t*)0x7fff001fe0ca = 0x0;
    *(uint8_t*)0x7fff001fe0c9 = 0x0;
    *(uint64_t*)0x7fff001fe0c8 = v26537;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe0c7 = 0x81;
    *(uint8_t*)0x7fff001fe0c6 = 0xaf;
    *(uint8_t*)0x7fff001fe0c5 = 0x6d;
    *(uint8_t*)0x7fff001fe0c4 = 0xbf;
    *(uint8_t*)0x7fff001fe0c3 = 0x49;
    *(uint8_t*)0x7fff001fe0c2 = 0x21;
    *(uint8_t*)0x7fff001fe0c1 = 0x46;
    *(uint64_t*)0x7fff001fe0c0 = v26597;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe09f = 0x0;
    *(uint8_t*)0x7fff001fe09e = 0x0;
    *(uint8_t*)0x7fff001fe09d = 0x0;
    *(uint8_t*)0x7fff001fe09c = 0x1;
    *(uint8_t*)0x7fff001fe09b = 0x80;
    *(uint8_t*)0x7fff001fe09a = 0x3;
    *(uint8_t*)0x7fff001fe099 = 0x2c;
    *(uint64_t*)0x7fff001fe098 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe097 = 0x0;
    *(uint8_t*)0x7fff001fe096 = 0x0;
    *(uint8_t*)0x7fff001fe095 = 0x0;
    *(uint8_t*)0x7fff001fe094 = 0x1;
    *(uint8_t*)0x7fff001fe093 = 0x80;
    *(uint8_t*)0x7fff001fe092 = 0x3;
    *(uint8_t*)0x7fff001fe091 = 0x2b;
    *(uint64_t*)0x7fff001fe090 = v26895;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe08f = 0x0;
    *(uint8_t*)0x7fff001fe08e = 0x0;
    *(uint8_t*)0x7fff001fe08d = 0x0;
    *(uint8_t*)0x7fff001fe08c = 0x0;
    *(uint8_t*)0x7fff001fe08b = 0x0;
    *(uint8_t*)0x7fff001fe08a = 0x0;
    *(uint8_t*)0x7fff001fe089 = 0x0;
    *(uint64_t*)0x7fff001fe088 = v26880;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe087 = t839;
    *(uint8_t*)0x7fff001fe086 = t840;
    *(uint8_t*)0x7fff001fe085 = t841;
    *(uint8_t*)0x7fff001fe084 = t842;
    *(uint8_t*)0x7fff001fe083 = t843;
    *(uint8_t*)0x7fff001fe082 = t844;
    *(uint8_t*)0x7fff001fe081 = t845;
    *(uint64_t*)0x7fff001fe080 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe07f = 0x0;
    *(uint8_t*)0x7fff001fe07e = 0x0;
    *(uint8_t*)0x7fff001fe07d = 0x0;
    *(uint8_t*)0x7fff001fe07c = 0x1;
    *(uint8_t*)0x7fff001fe07b = 0x80;
    *(uint8_t*)0x7fff001fe07a = 0x18;
    *(uint8_t*)0x7fff001fe079 = 0x5f;
    *(uint64_t*)0x7fff001fe078 = v26911;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe077 = 0x3d;
    *(uint8_t*)0x7fff001fe076 = 0xba;
    *(uint8_t*)0x7fff001fe075 = 0xe1;
    *(uint8_t*)0x7fff001fe074 = 0x58;
    *(uint8_t*)0x7fff001fe073 = 0x2e;
    *(uint8_t*)0x7fff001fe072 = 0x83;
    *(uint8_t*)0x7fff001fe071 = 0x6;
    *(uint64_t*)0x7fff001fe070 = v26759;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe06f = 0x0;
    *(uint8_t*)0x7fff001fe06e = 0x0;
    *(uint8_t*)0x7fff001fe06d = 0x0;
    *(uint8_t*)0x7fff001fe06c = 0x0;
    *(uint8_t*)0x7fff001fe06b = 0x0;
    *(uint8_t*)0x7fff001fe06a = 0x0;
    *(uint8_t*)0x7fff001fe069 = 0x0;
    *(uint64_t*)0x7fff001fe068 = v26805;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe067 = 0x81;
    *(uint8_t*)0x7fff001fe066 = 0xaf;
    *(uint8_t*)0x7fff001fe065 = 0x6d;
    *(uint8_t*)0x7fff001fe064 = 0xbf;
    *(uint8_t*)0x7fff001fe063 = 0x49;
    *(uint8_t*)0x7fff001fe062 = 0x21;
    *(uint8_t*)0x7fff001fe061 = 0x46;
    *(uint64_t*)0x7fff001fe060 = v26865;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fe03f = 0x0;
    *(uint8_t*)0x7fff001fe03e = 0x0;
    *(uint8_t*)0x7fff001fe03d = 0x0;
    *(uint8_t*)0x7fff001fe03c = 0x1;
    *(uint8_t*)0x7fff001fe03b = 0x80;
    *(uint8_t*)0x7fff001fe03a = 0x3;
    *(uint8_t*)0x7fff001fe039 = 0x2c;
    *(uint64_t*)0x7fff001fe038 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fe037 = 0x0;
    *(uint8_t*)0x7fff001fe036 = 0x0;
    *(uint8_t*)0x7fff001fe035 = 0x0;
    *(uint8_t*)0x7fff001fe034 = 0x1;
    *(uint8_t*)0x7fff001fe033 = 0x80;
    *(uint8_t*)0x7fff001fe032 = 0x3;
    *(uint8_t*)0x7fff001fe031 = 0x2b;
    *(uint64_t*)0x7fff001fe030 = v27163;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fe02f = 0x0;
    *(uint8_t*)0x7fff001fe02e = 0x0;
    *(uint8_t*)0x7fff001fe02d = 0x0;
    *(uint8_t*)0x7fff001fe02c = 0x0;
    *(uint8_t*)0x7fff001fe02b = 0x0;
    *(uint8_t*)0x7fff001fe02a = 0x0;
    *(uint8_t*)0x7fff001fe029 = 0x0;
    *(uint64_t*)0x7fff001fe028 = v27148;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fe027 = t839;
    *(uint8_t*)0x7fff001fe026 = t840;
    *(uint8_t*)0x7fff001fe025 = t841;
    *(uint8_t*)0x7fff001fe024 = t842;
    *(uint8_t*)0x7fff001fe023 = t843;
    *(uint8_t*)0x7fff001fe022 = t844;
    *(uint8_t*)0x7fff001fe021 = t845;
    *(uint64_t*)0x7fff001fe020 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fe01f = 0x0;
    *(uint8_t*)0x7fff001fe01e = 0x0;
    *(uint8_t*)0x7fff001fe01d = 0x0;
    *(uint8_t*)0x7fff001fe01c = 0x1;
    *(uint8_t*)0x7fff001fe01b = 0x80;
    *(uint8_t*)0x7fff001fe01a = 0x18;
    *(uint8_t*)0x7fff001fe019 = 0x5f;
    *(uint64_t*)0x7fff001fe018 = v27179;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fe017 = 0x3d;
    *(uint8_t*)0x7fff001fe016 = 0xba;
    *(uint8_t*)0x7fff001fe015 = 0xe1;
    *(uint8_t*)0x7fff001fe014 = 0x58;
    *(uint8_t*)0x7fff001fe013 = 0x2e;
    *(uint8_t*)0x7fff001fe012 = 0x83;
    *(uint8_t*)0x7fff001fe011 = 0x6;
    *(uint64_t*)0x7fff001fe010 = v27027;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fe00f = 0x0;
    *(uint8_t*)0x7fff001fe00e = 0x0;
    *(uint8_t*)0x7fff001fe00d = 0x0;
    *(uint8_t*)0x7fff001fe00c = 0x0;
    *(uint8_t*)0x7fff001fe00b = 0x0;
    *(uint8_t*)0x7fff001fe00a = 0x0;
    *(uint8_t*)0x7fff001fe009 = 0x0;
    *(uint64_t*)0x7fff001fe008 = v27073;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fe007 = 0x81;
    *(uint8_t*)0x7fff001fe006 = 0xaf;
    *(uint8_t*)0x7fff001fe005 = 0x6d;
    *(uint8_t*)0x7fff001fe004 = 0xbf;
    *(uint8_t*)0x7fff001fe003 = 0x49;
    *(uint8_t*)0x7fff001fe002 = 0x21;
    *(uint8_t*)0x7fff001fe001 = 0x46;
    *(uint64_t*)0x7fff001fe000 = v27133;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdfdf = 0x0;
    *(uint8_t*)0x7fff001fdfde = 0x0;
    *(uint8_t*)0x7fff001fdfdd = 0x0;
    *(uint8_t*)0x7fff001fdfdc = 0x1;
    *(uint8_t*)0x7fff001fdfdb = 0x80;
    *(uint8_t*)0x7fff001fdfda = 0x3;
    *(uint8_t*)0x7fff001fdfd9 = 0x2c;
    *(uint64_t*)0x7fff001fdfd8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdfd7 = 0x0;
    *(uint8_t*)0x7fff001fdfd6 = 0x0;
    *(uint8_t*)0x7fff001fdfd5 = 0x0;
    *(uint8_t*)0x7fff001fdfd4 = 0x1;
    *(uint8_t*)0x7fff001fdfd3 = 0x80;
    *(uint8_t*)0x7fff001fdfd2 = 0x3;
    *(uint8_t*)0x7fff001fdfd1 = 0x2b;
    *(uint64_t*)0x7fff001fdfd0 = v27431;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdfcf = 0x0;
    *(uint8_t*)0x7fff001fdfce = 0x0;
    *(uint8_t*)0x7fff001fdfcd = 0x0;
    *(uint8_t*)0x7fff001fdfcc = 0x0;
    *(uint8_t*)0x7fff001fdfcb = 0x0;
    *(uint8_t*)0x7fff001fdfca = 0x0;
    *(uint8_t*)0x7fff001fdfc9 = 0x0;
    *(uint64_t*)0x7fff001fdfc8 = v27416;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdfc7 = t839;
    *(uint8_t*)0x7fff001fdfc6 = t840;
    *(uint8_t*)0x7fff001fdfc5 = t841;
    *(uint8_t*)0x7fff001fdfc4 = t842;
    *(uint8_t*)0x7fff001fdfc3 = t843;
    *(uint8_t*)0x7fff001fdfc2 = t844;
    *(uint8_t*)0x7fff001fdfc1 = t845;
    *(uint64_t*)0x7fff001fdfc0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdfbf = 0x0;
    *(uint8_t*)0x7fff001fdfbe = 0x0;
    *(uint8_t*)0x7fff001fdfbd = 0x0;
    *(uint8_t*)0x7fff001fdfbc = 0x1;
    *(uint8_t*)0x7fff001fdfbb = 0x80;
    *(uint8_t*)0x7fff001fdfba = 0x18;
    *(uint8_t*)0x7fff001fdfb9 = 0x5f;
    *(uint64_t*)0x7fff001fdfb8 = v27447;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdfb7 = 0x3d;
    *(uint8_t*)0x7fff001fdfb6 = 0xba;
    *(uint8_t*)0x7fff001fdfb5 = 0xe1;
    *(uint8_t*)0x7fff001fdfb4 = 0x58;
    *(uint8_t*)0x7fff001fdfb3 = 0x2e;
    *(uint8_t*)0x7fff001fdfb2 = 0x83;
    *(uint8_t*)0x7fff001fdfb1 = 0x6;
    *(uint64_t*)0x7fff001fdfb0 = v27295;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdfaf = 0x0;
    *(uint8_t*)0x7fff001fdfae = 0x0;
    *(uint8_t*)0x7fff001fdfad = 0x0;
    *(uint8_t*)0x7fff001fdfac = 0x0;
    *(uint8_t*)0x7fff001fdfab = 0x0;
    *(uint8_t*)0x7fff001fdfaa = 0x0;
    *(uint8_t*)0x7fff001fdfa9 = 0x0;
    *(uint64_t*)0x7fff001fdfa8 = v27341;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdfa7 = 0x81;
    *(uint8_t*)0x7fff001fdfa6 = 0xaf;
    *(uint8_t*)0x7fff001fdfa5 = 0x6d;
    *(uint8_t*)0x7fff001fdfa4 = 0xbf;
    *(uint8_t*)0x7fff001fdfa3 = 0x49;
    *(uint8_t*)0x7fff001fdfa2 = 0x21;
    *(uint8_t*)0x7fff001fdfa1 = 0x46;
    *(uint64_t*)0x7fff001fdfa0 = v27401;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdf7f = 0x0;
    *(uint8_t*)0x7fff001fdf7e = 0x0;
    *(uint8_t*)0x7fff001fdf7d = 0x0;
    *(uint8_t*)0x7fff001fdf7c = 0x1;
    *(uint8_t*)0x7fff001fdf7b = 0x80;
    *(uint8_t*)0x7fff001fdf7a = 0x3;
    *(uint8_t*)0x7fff001fdf79 = 0x2c;
    *(uint64_t*)0x7fff001fdf78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdf77 = 0x0;
    *(uint8_t*)0x7fff001fdf76 = 0x0;
    *(uint8_t*)0x7fff001fdf75 = 0x0;
    *(uint8_t*)0x7fff001fdf74 = 0x1;
    *(uint8_t*)0x7fff001fdf73 = 0x80;
    *(uint8_t*)0x7fff001fdf72 = 0x3;
    *(uint8_t*)0x7fff001fdf71 = 0x2b;
    *(uint64_t*)0x7fff001fdf70 = v27699;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdf6f = 0x0;
    *(uint8_t*)0x7fff001fdf6e = 0x0;
    *(uint8_t*)0x7fff001fdf6d = 0x0;
    *(uint8_t*)0x7fff001fdf6c = 0x0;
    *(uint8_t*)0x7fff001fdf6b = 0x0;
    *(uint8_t*)0x7fff001fdf6a = 0x0;
    *(uint8_t*)0x7fff001fdf69 = 0x0;
    *(uint64_t*)0x7fff001fdf68 = v27684;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdf67 = t839;
    *(uint8_t*)0x7fff001fdf66 = t840;
    *(uint8_t*)0x7fff001fdf65 = t841;
    *(uint8_t*)0x7fff001fdf64 = t842;
    *(uint8_t*)0x7fff001fdf63 = t843;
    *(uint8_t*)0x7fff001fdf62 = t844;
    *(uint8_t*)0x7fff001fdf61 = t845;
    *(uint64_t*)0x7fff001fdf60 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdf5f = 0x0;
    *(uint8_t*)0x7fff001fdf5e = 0x0;
    *(uint8_t*)0x7fff001fdf5d = 0x0;
    *(uint8_t*)0x7fff001fdf5c = 0x1;
    *(uint8_t*)0x7fff001fdf5b = 0x80;
    *(uint8_t*)0x7fff001fdf5a = 0x18;
    *(uint8_t*)0x7fff001fdf59 = 0x5f;
    *(uint64_t*)0x7fff001fdf58 = v27715;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdf57 = 0x3d;
    *(uint8_t*)0x7fff001fdf56 = 0xba;
    *(uint8_t*)0x7fff001fdf55 = 0xe1;
    *(uint8_t*)0x7fff001fdf54 = 0x58;
    *(uint8_t*)0x7fff001fdf53 = 0x2e;
    *(uint8_t*)0x7fff001fdf52 = 0x83;
    *(uint8_t*)0x7fff001fdf51 = 0x6;
    *(uint64_t*)0x7fff001fdf50 = v27563;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdf4f = 0x0;
    *(uint8_t*)0x7fff001fdf4e = 0x0;
    *(uint8_t*)0x7fff001fdf4d = 0x0;
    *(uint8_t*)0x7fff001fdf4c = 0x0;
    *(uint8_t*)0x7fff001fdf4b = 0x0;
    *(uint8_t*)0x7fff001fdf4a = 0x0;
    *(uint8_t*)0x7fff001fdf49 = 0x0;
    *(uint64_t*)0x7fff001fdf48 = v27609;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdf47 = 0x81;
    *(uint8_t*)0x7fff001fdf46 = 0xaf;
    *(uint8_t*)0x7fff001fdf45 = 0x6d;
    *(uint8_t*)0x7fff001fdf44 = 0xbf;
    *(uint8_t*)0x7fff001fdf43 = 0x49;
    *(uint8_t*)0x7fff001fdf42 = 0x21;
    *(uint8_t*)0x7fff001fdf41 = 0x46;
    *(uint64_t*)0x7fff001fdf40 = v27669;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdf1f = 0x0;
    *(uint8_t*)0x7fff001fdf1e = 0x0;
    *(uint8_t*)0x7fff001fdf1d = 0x0;
    *(uint8_t*)0x7fff001fdf1c = 0x1;
    *(uint8_t*)0x7fff001fdf1b = 0x80;
    *(uint8_t*)0x7fff001fdf1a = 0x3;
    *(uint8_t*)0x7fff001fdf19 = 0x2c;
    *(uint64_t*)0x7fff001fdf18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdf17 = 0x0;
    *(uint8_t*)0x7fff001fdf16 = 0x0;
    *(uint8_t*)0x7fff001fdf15 = 0x0;
    *(uint8_t*)0x7fff001fdf14 = 0x1;
    *(uint8_t*)0x7fff001fdf13 = 0x80;
    *(uint8_t*)0x7fff001fdf12 = 0x3;
    *(uint8_t*)0x7fff001fdf11 = 0x2b;
    *(uint64_t*)0x7fff001fdf10 = v27967;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdf0f = 0x0;
    *(uint8_t*)0x7fff001fdf0e = 0x0;
    *(uint8_t*)0x7fff001fdf0d = 0x0;
    *(uint8_t*)0x7fff001fdf0c = 0x0;
    *(uint8_t*)0x7fff001fdf0b = 0x0;
    *(uint8_t*)0x7fff001fdf0a = 0x0;
    *(uint8_t*)0x7fff001fdf09 = 0x0;
    *(uint64_t*)0x7fff001fdf08 = v27952;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdf07 = t839;
    *(uint8_t*)0x7fff001fdf06 = t840;
    *(uint8_t*)0x7fff001fdf05 = t841;
    *(uint8_t*)0x7fff001fdf04 = t842;
    *(uint8_t*)0x7fff001fdf03 = t843;
    *(uint8_t*)0x7fff001fdf02 = t844;
    *(uint8_t*)0x7fff001fdf01 = t845;
    *(uint64_t*)0x7fff001fdf00 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdeff = 0x0;
    *(uint8_t*)0x7fff001fdefe = 0x0;
    *(uint8_t*)0x7fff001fdefd = 0x0;
    *(uint8_t*)0x7fff001fdefc = 0x1;
    *(uint8_t*)0x7fff001fdefb = 0x80;
    *(uint8_t*)0x7fff001fdefa = 0x18;
    *(uint8_t*)0x7fff001fdef9 = 0x5f;
    *(uint64_t*)0x7fff001fdef8 = v27983;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdef7 = 0x3d;
    *(uint8_t*)0x7fff001fdef6 = 0xba;
    *(uint8_t*)0x7fff001fdef5 = 0xe1;
    *(uint8_t*)0x7fff001fdef4 = 0x58;
    *(uint8_t*)0x7fff001fdef3 = 0x2e;
    *(uint8_t*)0x7fff001fdef2 = 0x83;
    *(uint8_t*)0x7fff001fdef1 = 0x6;
    *(uint64_t*)0x7fff001fdef0 = v27831;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdeef = 0x0;
    *(uint8_t*)0x7fff001fdeee = 0x0;
    *(uint8_t*)0x7fff001fdeed = 0x0;
    *(uint8_t*)0x7fff001fdeec = 0x0;
    *(uint8_t*)0x7fff001fdeeb = 0x0;
    *(uint8_t*)0x7fff001fdeea = 0x0;
    *(uint8_t*)0x7fff001fdee9 = 0x0;
    *(uint64_t*)0x7fff001fdee8 = v27877;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdee7 = 0x81;
    *(uint8_t*)0x7fff001fdee6 = 0xaf;
    *(uint8_t*)0x7fff001fdee5 = 0x6d;
    *(uint8_t*)0x7fff001fdee4 = 0xbf;
    *(uint8_t*)0x7fff001fdee3 = 0x49;
    *(uint8_t*)0x7fff001fdee2 = 0x21;
    *(uint8_t*)0x7fff001fdee1 = 0x46;
    *(uint64_t*)0x7fff001fdee0 = v27937;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdebf = 0x0;
    *(uint8_t*)0x7fff001fdebe = 0x0;
    *(uint8_t*)0x7fff001fdebd = 0x0;
    *(uint8_t*)0x7fff001fdebc = 0x1;
    *(uint8_t*)0x7fff001fdebb = 0x80;
    *(uint8_t*)0x7fff001fdeba = 0x3;
    *(uint8_t*)0x7fff001fdeb9 = 0x2c;
    *(uint64_t*)0x7fff001fdeb8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdeb7 = 0x0;
    *(uint8_t*)0x7fff001fdeb6 = 0x0;
    *(uint8_t*)0x7fff001fdeb5 = 0x0;
    *(uint8_t*)0x7fff001fdeb4 = 0x1;
    *(uint8_t*)0x7fff001fdeb3 = 0x80;
    *(uint8_t*)0x7fff001fdeb2 = 0x3;
    *(uint8_t*)0x7fff001fdeb1 = 0x2b;
    *(uint64_t*)0x7fff001fdeb0 = v28235;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdeaf = 0x0;
    *(uint8_t*)0x7fff001fdeae = 0x0;
    *(uint8_t*)0x7fff001fdead = 0x0;
    *(uint8_t*)0x7fff001fdeac = 0x0;
    *(uint8_t*)0x7fff001fdeab = 0x0;
    *(uint8_t*)0x7fff001fdeaa = 0x0;
    *(uint8_t*)0x7fff001fdea9 = 0x0;
    *(uint64_t*)0x7fff001fdea8 = v28220;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdea7 = t839;
    *(uint8_t*)0x7fff001fdea6 = t840;
    *(uint8_t*)0x7fff001fdea5 = t841;
    *(uint8_t*)0x7fff001fdea4 = t842;
    *(uint8_t*)0x7fff001fdea3 = t843;
    *(uint8_t*)0x7fff001fdea2 = t844;
    *(uint8_t*)0x7fff001fdea1 = t845;
    *(uint64_t*)0x7fff001fdea0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fde9f = 0x0;
    *(uint8_t*)0x7fff001fde9e = 0x0;
    *(uint8_t*)0x7fff001fde9d = 0x0;
    *(uint8_t*)0x7fff001fde9c = 0x1;
    *(uint8_t*)0x7fff001fde9b = 0x80;
    *(uint8_t*)0x7fff001fde9a = 0x18;
    *(uint8_t*)0x7fff001fde99 = 0x5f;
    *(uint64_t*)0x7fff001fde98 = v28251;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fde97 = 0x3d;
    *(uint8_t*)0x7fff001fde96 = 0xba;
    *(uint8_t*)0x7fff001fde95 = 0xe1;
    *(uint8_t*)0x7fff001fde94 = 0x58;
    *(uint8_t*)0x7fff001fde93 = 0x2e;
    *(uint8_t*)0x7fff001fde92 = 0x83;
    *(uint8_t*)0x7fff001fde91 = 0x6;
    *(uint64_t*)0x7fff001fde90 = v28099;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fde8f = 0x0;
    *(uint8_t*)0x7fff001fde8e = 0x0;
    *(uint8_t*)0x7fff001fde8d = 0x0;
    *(uint8_t*)0x7fff001fde8c = 0x0;
    *(uint8_t*)0x7fff001fde8b = 0x0;
    *(uint8_t*)0x7fff001fde8a = 0x0;
    *(uint8_t*)0x7fff001fde89 = 0x0;
    *(uint64_t*)0x7fff001fde88 = v28145;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fde87 = 0x81;
    *(uint8_t*)0x7fff001fde86 = 0xaf;
    *(uint8_t*)0x7fff001fde85 = 0x6d;
    *(uint8_t*)0x7fff001fde84 = 0xbf;
    *(uint8_t*)0x7fff001fde83 = 0x49;
    *(uint8_t*)0x7fff001fde82 = 0x21;
    *(uint8_t*)0x7fff001fde81 = 0x46;
    *(uint64_t*)0x7fff001fde80 = v28205;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fde5f = 0x0;
    *(uint8_t*)0x7fff001fde5e = 0x0;
    *(uint8_t*)0x7fff001fde5d = 0x0;
    *(uint8_t*)0x7fff001fde5c = 0x1;
    *(uint8_t*)0x7fff001fde5b = 0x80;
    *(uint8_t*)0x7fff001fde5a = 0x3;
    *(uint8_t*)0x7fff001fde59 = 0x2c;
    *(uint64_t*)0x7fff001fde58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fde57 = 0x0;
    *(uint8_t*)0x7fff001fde56 = 0x0;
    *(uint8_t*)0x7fff001fde55 = 0x0;
    *(uint8_t*)0x7fff001fde54 = 0x1;
    *(uint8_t*)0x7fff001fde53 = 0x80;
    *(uint8_t*)0x7fff001fde52 = 0x3;
    *(uint8_t*)0x7fff001fde51 = 0x2b;
    *(uint64_t*)0x7fff001fde50 = v28503;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fde4f = 0x0;
    *(uint8_t*)0x7fff001fde4e = 0x0;
    *(uint8_t*)0x7fff001fde4d = 0x0;
    *(uint8_t*)0x7fff001fde4c = 0x0;
    *(uint8_t*)0x7fff001fde4b = 0x0;
    *(uint8_t*)0x7fff001fde4a = 0x0;
    *(uint8_t*)0x7fff001fde49 = 0x0;
    *(uint64_t*)0x7fff001fde48 = v28488;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fde47 = t839;
    *(uint8_t*)0x7fff001fde46 = t840;
    *(uint8_t*)0x7fff001fde45 = t841;
    *(uint8_t*)0x7fff001fde44 = t842;
    *(uint8_t*)0x7fff001fde43 = t843;
    *(uint8_t*)0x7fff001fde42 = t844;
    *(uint8_t*)0x7fff001fde41 = t845;
    *(uint64_t*)0x7fff001fde40 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fde3f = 0x0;
    *(uint8_t*)0x7fff001fde3e = 0x0;
    *(uint8_t*)0x7fff001fde3d = 0x0;
    *(uint8_t*)0x7fff001fde3c = 0x1;
    *(uint8_t*)0x7fff001fde3b = 0x80;
    *(uint8_t*)0x7fff001fde3a = 0x18;
    *(uint8_t*)0x7fff001fde39 = 0x5f;
    *(uint64_t*)0x7fff001fde38 = v28519;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fde37 = 0x3d;
    *(uint8_t*)0x7fff001fde36 = 0xba;
    *(uint8_t*)0x7fff001fde35 = 0xe1;
    *(uint8_t*)0x7fff001fde34 = 0x58;
    *(uint8_t*)0x7fff001fde33 = 0x2e;
    *(uint8_t*)0x7fff001fde32 = 0x83;
    *(uint8_t*)0x7fff001fde31 = 0x6;
    *(uint64_t*)0x7fff001fde30 = v28367;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fde2f = 0x0;
    *(uint8_t*)0x7fff001fde2e = 0x0;
    *(uint8_t*)0x7fff001fde2d = 0x0;
    *(uint8_t*)0x7fff001fde2c = 0x0;
    *(uint8_t*)0x7fff001fde2b = 0x0;
    *(uint8_t*)0x7fff001fde2a = 0x0;
    *(uint8_t*)0x7fff001fde29 = 0x0;
    *(uint64_t*)0x7fff001fde28 = v28413;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fde27 = 0x81;
    *(uint8_t*)0x7fff001fde26 = 0xaf;
    *(uint8_t*)0x7fff001fde25 = 0x6d;
    *(uint8_t*)0x7fff001fde24 = 0xbf;
    *(uint8_t*)0x7fff001fde23 = 0x49;
    *(uint8_t*)0x7fff001fde22 = 0x21;
    *(uint8_t*)0x7fff001fde21 = 0x46;
    *(uint64_t*)0x7fff001fde20 = v28473;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fddff = 0x0;
    *(uint8_t*)0x7fff001fddfe = 0x0;
    *(uint8_t*)0x7fff001fddfd = 0x0;
    *(uint8_t*)0x7fff001fddfc = 0x1;
    *(uint8_t*)0x7fff001fddfb = 0x80;
    *(uint8_t*)0x7fff001fddfa = 0x3;
    *(uint8_t*)0x7fff001fddf9 = 0x2c;
    *(uint64_t*)0x7fff001fddf8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fddf7 = 0x0;
    *(uint8_t*)0x7fff001fddf6 = 0x0;
    *(uint8_t*)0x7fff001fddf5 = 0x0;
    *(uint8_t*)0x7fff001fddf4 = 0x1;
    *(uint8_t*)0x7fff001fddf3 = 0x80;
    *(uint8_t*)0x7fff001fddf2 = 0x3;
    *(uint8_t*)0x7fff001fddf1 = 0x2b;
    *(uint64_t*)0x7fff001fddf0 = v28771;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fddef = 0x0;
    *(uint8_t*)0x7fff001fddee = 0x0;
    *(uint8_t*)0x7fff001fdded = 0x0;
    *(uint8_t*)0x7fff001fddec = 0x0;
    *(uint8_t*)0x7fff001fddeb = 0x0;
    *(uint8_t*)0x7fff001fddea = 0x0;
    *(uint8_t*)0x7fff001fdde9 = 0x0;
    *(uint64_t*)0x7fff001fdde8 = v28756;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdde7 = t839;
    *(uint8_t*)0x7fff001fdde6 = t840;
    *(uint8_t*)0x7fff001fdde5 = t841;
    *(uint8_t*)0x7fff001fdde4 = t842;
    *(uint8_t*)0x7fff001fdde3 = t843;
    *(uint8_t*)0x7fff001fdde2 = t844;
    *(uint8_t*)0x7fff001fdde1 = t845;
    *(uint64_t*)0x7fff001fdde0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdddf = 0x0;
    *(uint8_t*)0x7fff001fddde = 0x0;
    *(uint8_t*)0x7fff001fdddd = 0x0;
    *(uint8_t*)0x7fff001fdddc = 0x1;
    *(uint8_t*)0x7fff001fdddb = 0x80;
    *(uint8_t*)0x7fff001fddda = 0x18;
    *(uint8_t*)0x7fff001fddd9 = 0x5f;
    *(uint64_t*)0x7fff001fddd8 = v28787;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fddd7 = 0x3d;
    *(uint8_t*)0x7fff001fddd6 = 0xba;
    *(uint8_t*)0x7fff001fddd5 = 0xe1;
    *(uint8_t*)0x7fff001fddd4 = 0x58;
    *(uint8_t*)0x7fff001fddd3 = 0x2e;
    *(uint8_t*)0x7fff001fddd2 = 0x83;
    *(uint8_t*)0x7fff001fddd1 = 0x6;
    *(uint64_t*)0x7fff001fddd0 = v28635;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fddcf = 0x0;
    *(uint8_t*)0x7fff001fddce = 0x0;
    *(uint8_t*)0x7fff001fddcd = 0x0;
    *(uint8_t*)0x7fff001fddcc = 0x0;
    *(uint8_t*)0x7fff001fddcb = 0x0;
    *(uint8_t*)0x7fff001fddca = 0x0;
    *(uint8_t*)0x7fff001fddc9 = 0x0;
    *(uint64_t*)0x7fff001fddc8 = v28681;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fddc7 = 0x81;
    *(uint8_t*)0x7fff001fddc6 = 0xaf;
    *(uint8_t*)0x7fff001fddc5 = 0x6d;
    *(uint8_t*)0x7fff001fddc4 = 0xbf;
    *(uint8_t*)0x7fff001fddc3 = 0x49;
    *(uint8_t*)0x7fff001fddc2 = 0x21;
    *(uint8_t*)0x7fff001fddc1 = 0x46;
    *(uint64_t*)0x7fff001fddc0 = v28741;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdd9f = 0x0;
    *(uint8_t*)0x7fff001fdd9e = 0x0;
    *(uint8_t*)0x7fff001fdd9d = 0x0;
    *(uint8_t*)0x7fff001fdd9c = 0x1;
    *(uint8_t*)0x7fff001fdd9b = 0x80;
    *(uint8_t*)0x7fff001fdd9a = 0x3;
    *(uint8_t*)0x7fff001fdd99 = 0x2c;
    *(uint64_t*)0x7fff001fdd98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdd97 = 0x0;
    *(uint8_t*)0x7fff001fdd96 = 0x0;
    *(uint8_t*)0x7fff001fdd95 = 0x0;
    *(uint8_t*)0x7fff001fdd94 = 0x1;
    *(uint8_t*)0x7fff001fdd93 = 0x80;
    *(uint8_t*)0x7fff001fdd92 = 0x3;
    *(uint8_t*)0x7fff001fdd91 = 0x2b;
    *(uint64_t*)0x7fff001fdd90 = v29039;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdd8f = 0x0;
    *(uint8_t*)0x7fff001fdd8e = 0x0;
    *(uint8_t*)0x7fff001fdd8d = 0x0;
    *(uint8_t*)0x7fff001fdd8c = 0x0;
    *(uint8_t*)0x7fff001fdd8b = 0x0;
    *(uint8_t*)0x7fff001fdd8a = 0x0;
    *(uint8_t*)0x7fff001fdd89 = 0x0;
    *(uint64_t*)0x7fff001fdd88 = v29024;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdd87 = t839;
    *(uint8_t*)0x7fff001fdd86 = t840;
    *(uint8_t*)0x7fff001fdd85 = t841;
    *(uint8_t*)0x7fff001fdd84 = t842;
    *(uint8_t*)0x7fff001fdd83 = t843;
    *(uint8_t*)0x7fff001fdd82 = t844;
    *(uint8_t*)0x7fff001fdd81 = t845;
    *(uint64_t*)0x7fff001fdd80 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdd7f = 0x0;
    *(uint8_t*)0x7fff001fdd7e = 0x0;
    *(uint8_t*)0x7fff001fdd7d = 0x0;
    *(uint8_t*)0x7fff001fdd7c = 0x1;
    *(uint8_t*)0x7fff001fdd7b = 0x80;
    *(uint8_t*)0x7fff001fdd7a = 0x18;
    *(uint8_t*)0x7fff001fdd79 = 0x5f;
    *(uint64_t*)0x7fff001fdd78 = v29055;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdd77 = 0x3d;
    *(uint8_t*)0x7fff001fdd76 = 0xba;
    *(uint8_t*)0x7fff001fdd75 = 0xe1;
    *(uint8_t*)0x7fff001fdd74 = 0x58;
    *(uint8_t*)0x7fff001fdd73 = 0x2e;
    *(uint8_t*)0x7fff001fdd72 = 0x83;
    *(uint8_t*)0x7fff001fdd71 = 0x6;
    *(uint64_t*)0x7fff001fdd70 = v28903;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdd6f = 0x0;
    *(uint8_t*)0x7fff001fdd6e = 0x0;
    *(uint8_t*)0x7fff001fdd6d = 0x0;
    *(uint8_t*)0x7fff001fdd6c = 0x0;
    *(uint8_t*)0x7fff001fdd6b = 0x0;
    *(uint8_t*)0x7fff001fdd6a = 0x0;
    *(uint8_t*)0x7fff001fdd69 = 0x0;
    *(uint64_t*)0x7fff001fdd68 = v28949;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdd67 = 0x81;
    *(uint8_t*)0x7fff001fdd66 = 0xaf;
    *(uint8_t*)0x7fff001fdd65 = 0x6d;
    *(uint8_t*)0x7fff001fdd64 = 0xbf;
    *(uint8_t*)0x7fff001fdd63 = 0x49;
    *(uint8_t*)0x7fff001fdd62 = 0x21;
    *(uint8_t*)0x7fff001fdd61 = 0x46;
    *(uint64_t*)0x7fff001fdd60 = v29009;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdd3f = 0x0;
    *(uint8_t*)0x7fff001fdd3e = 0x0;
    *(uint8_t*)0x7fff001fdd3d = 0x0;
    *(uint8_t*)0x7fff001fdd3c = 0x1;
    *(uint8_t*)0x7fff001fdd3b = 0x80;
    *(uint8_t*)0x7fff001fdd3a = 0x3;
    *(uint8_t*)0x7fff001fdd39 = 0x2c;
    *(uint64_t*)0x7fff001fdd38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdd37 = 0x0;
    *(uint8_t*)0x7fff001fdd36 = 0x0;
    *(uint8_t*)0x7fff001fdd35 = 0x0;
    *(uint8_t*)0x7fff001fdd34 = 0x1;
    *(uint8_t*)0x7fff001fdd33 = 0x80;
    *(uint8_t*)0x7fff001fdd32 = 0x3;
    *(uint8_t*)0x7fff001fdd31 = 0x2b;
    *(uint64_t*)0x7fff001fdd30 = v29307;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdd2f = 0x0;
    *(uint8_t*)0x7fff001fdd2e = 0x0;
    *(uint8_t*)0x7fff001fdd2d = 0x0;
    *(uint8_t*)0x7fff001fdd2c = 0x0;
    *(uint8_t*)0x7fff001fdd2b = 0x0;
    *(uint8_t*)0x7fff001fdd2a = 0x0;
    *(uint8_t*)0x7fff001fdd29 = 0x0;
    *(uint64_t*)0x7fff001fdd28 = v29292;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdd27 = t839;
    *(uint8_t*)0x7fff001fdd26 = t840;
    *(uint8_t*)0x7fff001fdd25 = t841;
    *(uint8_t*)0x7fff001fdd24 = t842;
    *(uint8_t*)0x7fff001fdd23 = t843;
    *(uint8_t*)0x7fff001fdd22 = t844;
    *(uint8_t*)0x7fff001fdd21 = t845;
    *(uint64_t*)0x7fff001fdd20 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdd1f = 0x0;
    *(uint8_t*)0x7fff001fdd1e = 0x0;
    *(uint8_t*)0x7fff001fdd1d = 0x0;
    *(uint8_t*)0x7fff001fdd1c = 0x1;
    *(uint8_t*)0x7fff001fdd1b = 0x80;
    *(uint8_t*)0x7fff001fdd1a = 0x18;
    *(uint8_t*)0x7fff001fdd19 = 0x5f;
    *(uint64_t*)0x7fff001fdd18 = v29323;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdd17 = 0x3d;
    *(uint8_t*)0x7fff001fdd16 = 0xba;
    *(uint8_t*)0x7fff001fdd15 = 0xe1;
    *(uint8_t*)0x7fff001fdd14 = 0x58;
    *(uint8_t*)0x7fff001fdd13 = 0x2e;
    *(uint8_t*)0x7fff001fdd12 = 0x83;
    *(uint8_t*)0x7fff001fdd11 = 0x6;
    *(uint64_t*)0x7fff001fdd10 = v29171;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdd0f = 0x0;
    *(uint8_t*)0x7fff001fdd0e = 0x0;
    *(uint8_t*)0x7fff001fdd0d = 0x0;
    *(uint8_t*)0x7fff001fdd0c = 0x0;
    *(uint8_t*)0x7fff001fdd0b = 0x0;
    *(uint8_t*)0x7fff001fdd0a = 0x0;
    *(uint8_t*)0x7fff001fdd09 = 0x0;
    *(uint64_t*)0x7fff001fdd08 = v29217;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdd07 = 0x81;
    *(uint8_t*)0x7fff001fdd06 = 0xaf;
    *(uint8_t*)0x7fff001fdd05 = 0x6d;
    *(uint8_t*)0x7fff001fdd04 = 0xbf;
    *(uint8_t*)0x7fff001fdd03 = 0x49;
    *(uint8_t*)0x7fff001fdd02 = 0x21;
    *(uint8_t*)0x7fff001fdd01 = 0x46;
    *(uint64_t*)0x7fff001fdd00 = v29277;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdcdf = 0x0;
    *(uint8_t*)0x7fff001fdcde = 0x0;
    *(uint8_t*)0x7fff001fdcdd = 0x0;
    *(uint8_t*)0x7fff001fdcdc = 0x1;
    *(uint8_t*)0x7fff001fdcdb = 0x80;
    *(uint8_t*)0x7fff001fdcda = 0x3;
    *(uint8_t*)0x7fff001fdcd9 = 0x2c;
    *(uint64_t*)0x7fff001fdcd8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdcd7 = 0x0;
    *(uint8_t*)0x7fff001fdcd6 = 0x0;
    *(uint8_t*)0x7fff001fdcd5 = 0x0;
    *(uint8_t*)0x7fff001fdcd4 = 0x1;
    *(uint8_t*)0x7fff001fdcd3 = 0x80;
    *(uint8_t*)0x7fff001fdcd2 = 0x3;
    *(uint8_t*)0x7fff001fdcd1 = 0x2b;
    *(uint64_t*)0x7fff001fdcd0 = v29575;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdccf = 0x0;
    *(uint8_t*)0x7fff001fdcce = 0x0;
    *(uint8_t*)0x7fff001fdccd = 0x0;
    *(uint8_t*)0x7fff001fdccc = 0x0;
    *(uint8_t*)0x7fff001fdccb = 0x0;
    *(uint8_t*)0x7fff001fdcca = 0x0;
    *(uint8_t*)0x7fff001fdcc9 = 0x0;
    *(uint64_t*)0x7fff001fdcc8 = v29560;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdcc7 = t839;
    *(uint8_t*)0x7fff001fdcc6 = t840;
    *(uint8_t*)0x7fff001fdcc5 = t841;
    *(uint8_t*)0x7fff001fdcc4 = t842;
    *(uint8_t*)0x7fff001fdcc3 = t843;
    *(uint8_t*)0x7fff001fdcc2 = t844;
    *(uint8_t*)0x7fff001fdcc1 = t845;
    *(uint64_t*)0x7fff001fdcc0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdcbf = 0x0;
    *(uint8_t*)0x7fff001fdcbe = 0x0;
    *(uint8_t*)0x7fff001fdcbd = 0x0;
    *(uint8_t*)0x7fff001fdcbc = 0x1;
    *(uint8_t*)0x7fff001fdcbb = 0x80;
    *(uint8_t*)0x7fff001fdcba = 0x18;
    *(uint8_t*)0x7fff001fdcb9 = 0x5f;
    *(uint64_t*)0x7fff001fdcb8 = v29591;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdcb7 = 0x3d;
    *(uint8_t*)0x7fff001fdcb6 = 0xba;
    *(uint8_t*)0x7fff001fdcb5 = 0xe1;
    *(uint8_t*)0x7fff001fdcb4 = 0x58;
    *(uint8_t*)0x7fff001fdcb3 = 0x2e;
    *(uint8_t*)0x7fff001fdcb2 = 0x83;
    *(uint8_t*)0x7fff001fdcb1 = 0x6;
    *(uint64_t*)0x7fff001fdcb0 = v29439;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdcaf = 0x0;
    *(uint8_t*)0x7fff001fdcae = 0x0;
    *(uint8_t*)0x7fff001fdcad = 0x0;
    *(uint8_t*)0x7fff001fdcac = 0x0;
    *(uint8_t*)0x7fff001fdcab = 0x0;
    *(uint8_t*)0x7fff001fdcaa = 0x0;
    *(uint8_t*)0x7fff001fdca9 = 0x0;
    *(uint64_t*)0x7fff001fdca8 = v29485;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdca7 = 0x81;
    *(uint8_t*)0x7fff001fdca6 = 0xaf;
    *(uint8_t*)0x7fff001fdca5 = 0x6d;
    *(uint8_t*)0x7fff001fdca4 = 0xbf;
    *(uint8_t*)0x7fff001fdca3 = 0x49;
    *(uint8_t*)0x7fff001fdca2 = 0x21;
    *(uint8_t*)0x7fff001fdca1 = 0x46;
    *(uint64_t*)0x7fff001fdca0 = v29545;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdc7f = 0x0;
    *(uint8_t*)0x7fff001fdc7e = 0x0;
    *(uint8_t*)0x7fff001fdc7d = 0x0;
    *(uint8_t*)0x7fff001fdc7c = 0x1;
    *(uint8_t*)0x7fff001fdc7b = 0x80;
    *(uint8_t*)0x7fff001fdc7a = 0x3;
    *(uint8_t*)0x7fff001fdc79 = 0x2c;
    *(uint64_t*)0x7fff001fdc78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdc77 = 0x0;
    *(uint8_t*)0x7fff001fdc76 = 0x0;
    *(uint8_t*)0x7fff001fdc75 = 0x0;
    *(uint8_t*)0x7fff001fdc74 = 0x1;
    *(uint8_t*)0x7fff001fdc73 = 0x80;
    *(uint8_t*)0x7fff001fdc72 = 0x3;
    *(uint8_t*)0x7fff001fdc71 = 0x2b;
    *(uint64_t*)0x7fff001fdc70 = v29843;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdc6f = 0x0;
    *(uint8_t*)0x7fff001fdc6e = 0x0;
    *(uint8_t*)0x7fff001fdc6d = 0x0;
    *(uint8_t*)0x7fff001fdc6c = 0x0;
    *(uint8_t*)0x7fff001fdc6b = 0x0;
    *(uint8_t*)0x7fff001fdc6a = 0x0;
    *(uint8_t*)0x7fff001fdc69 = 0x0;
    *(uint64_t*)0x7fff001fdc68 = v29828;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdc67 = t839;
    *(uint8_t*)0x7fff001fdc66 = t840;
    *(uint8_t*)0x7fff001fdc65 = t841;
    *(uint8_t*)0x7fff001fdc64 = t842;
    *(uint8_t*)0x7fff001fdc63 = t843;
    *(uint8_t*)0x7fff001fdc62 = t844;
    *(uint8_t*)0x7fff001fdc61 = t845;
    *(uint64_t*)0x7fff001fdc60 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdc5f = 0x0;
    *(uint8_t*)0x7fff001fdc5e = 0x0;
    *(uint8_t*)0x7fff001fdc5d = 0x0;
    *(uint8_t*)0x7fff001fdc5c = 0x1;
    *(uint8_t*)0x7fff001fdc5b = 0x80;
    *(uint8_t*)0x7fff001fdc5a = 0x18;
    *(uint8_t*)0x7fff001fdc59 = 0x5f;
    *(uint64_t*)0x7fff001fdc58 = v29859;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdc57 = 0x3d;
    *(uint8_t*)0x7fff001fdc56 = 0xba;
    *(uint8_t*)0x7fff001fdc55 = 0xe1;
    *(uint8_t*)0x7fff001fdc54 = 0x58;
    *(uint8_t*)0x7fff001fdc53 = 0x2e;
    *(uint8_t*)0x7fff001fdc52 = 0x83;
    *(uint8_t*)0x7fff001fdc51 = 0x6;
    *(uint64_t*)0x7fff001fdc50 = v29707;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdc4f = 0x0;
    *(uint8_t*)0x7fff001fdc4e = 0x0;
    *(uint8_t*)0x7fff001fdc4d = 0x0;
    *(uint8_t*)0x7fff001fdc4c = 0x0;
    *(uint8_t*)0x7fff001fdc4b = 0x0;
    *(uint8_t*)0x7fff001fdc4a = 0x0;
    *(uint8_t*)0x7fff001fdc49 = 0x0;
    *(uint64_t*)0x7fff001fdc48 = v29753;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdc47 = 0x81;
    *(uint8_t*)0x7fff001fdc46 = 0xaf;
    *(uint8_t*)0x7fff001fdc45 = 0x6d;
    *(uint8_t*)0x7fff001fdc44 = 0xbf;
    *(uint8_t*)0x7fff001fdc43 = 0x49;
    *(uint8_t*)0x7fff001fdc42 = 0x21;
    *(uint8_t*)0x7fff001fdc41 = 0x46;
    *(uint64_t*)0x7fff001fdc40 = v29813;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdc1f = 0x0;
    *(uint8_t*)0x7fff001fdc1e = 0x0;
    *(uint8_t*)0x7fff001fdc1d = 0x0;
    *(uint8_t*)0x7fff001fdc1c = 0x1;
    *(uint8_t*)0x7fff001fdc1b = 0x80;
    *(uint8_t*)0x7fff001fdc1a = 0x3;
    *(uint8_t*)0x7fff001fdc19 = 0x2c;
    *(uint64_t*)0x7fff001fdc18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdc17 = 0x0;
    *(uint8_t*)0x7fff001fdc16 = 0x0;
    *(uint8_t*)0x7fff001fdc15 = 0x0;
    *(uint8_t*)0x7fff001fdc14 = 0x1;
    *(uint8_t*)0x7fff001fdc13 = 0x80;
    *(uint8_t*)0x7fff001fdc12 = 0x3;
    *(uint8_t*)0x7fff001fdc11 = 0x2b;
    *(uint64_t*)0x7fff001fdc10 = v30111;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdc0f = 0x0;
    *(uint8_t*)0x7fff001fdc0e = 0x0;
    *(uint8_t*)0x7fff001fdc0d = 0x0;
    *(uint8_t*)0x7fff001fdc0c = 0x0;
    *(uint8_t*)0x7fff001fdc0b = 0x0;
    *(uint8_t*)0x7fff001fdc0a = 0x0;
    *(uint8_t*)0x7fff001fdc09 = 0x0;
    *(uint64_t*)0x7fff001fdc08 = v30096;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdc07 = t839;
    *(uint8_t*)0x7fff001fdc06 = t840;
    *(uint8_t*)0x7fff001fdc05 = t841;
    *(uint8_t*)0x7fff001fdc04 = t842;
    *(uint8_t*)0x7fff001fdc03 = t843;
    *(uint8_t*)0x7fff001fdc02 = t844;
    *(uint8_t*)0x7fff001fdc01 = t845;
    *(uint64_t*)0x7fff001fdc00 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdbff = 0x0;
    *(uint8_t*)0x7fff001fdbfe = 0x0;
    *(uint8_t*)0x7fff001fdbfd = 0x0;
    *(uint8_t*)0x7fff001fdbfc = 0x1;
    *(uint8_t*)0x7fff001fdbfb = 0x80;
    *(uint8_t*)0x7fff001fdbfa = 0x18;
    *(uint8_t*)0x7fff001fdbf9 = 0x5f;
    *(uint64_t*)0x7fff001fdbf8 = v30127;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdbf7 = 0x3d;
    *(uint8_t*)0x7fff001fdbf6 = 0xba;
    *(uint8_t*)0x7fff001fdbf5 = 0xe1;
    *(uint8_t*)0x7fff001fdbf4 = 0x58;
    *(uint8_t*)0x7fff001fdbf3 = 0x2e;
    *(uint8_t*)0x7fff001fdbf2 = 0x83;
    *(uint8_t*)0x7fff001fdbf1 = 0x6;
    *(uint64_t*)0x7fff001fdbf0 = v29975;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdbef = 0x0;
    *(uint8_t*)0x7fff001fdbee = 0x0;
    *(uint8_t*)0x7fff001fdbed = 0x0;
    *(uint8_t*)0x7fff001fdbec = 0x0;
    *(uint8_t*)0x7fff001fdbeb = 0x0;
    *(uint8_t*)0x7fff001fdbea = 0x0;
    *(uint8_t*)0x7fff001fdbe9 = 0x0;
    *(uint64_t*)0x7fff001fdbe8 = v30021;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdbe7 = 0x81;
    *(uint8_t*)0x7fff001fdbe6 = 0xaf;
    *(uint8_t*)0x7fff001fdbe5 = 0x6d;
    *(uint8_t*)0x7fff001fdbe4 = 0xbf;
    *(uint8_t*)0x7fff001fdbe3 = 0x49;
    *(uint8_t*)0x7fff001fdbe2 = 0x21;
    *(uint8_t*)0x7fff001fdbe1 = 0x46;
    *(uint64_t*)0x7fff001fdbe0 = v30081;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdbbf = 0x0;
    *(uint8_t*)0x7fff001fdbbe = 0x0;
    *(uint8_t*)0x7fff001fdbbd = 0x0;
    *(uint8_t*)0x7fff001fdbbc = 0x1;
    *(uint8_t*)0x7fff001fdbbb = 0x80;
    *(uint8_t*)0x7fff001fdbba = 0x3;
    *(uint8_t*)0x7fff001fdbb9 = 0x2c;
    *(uint64_t*)0x7fff001fdbb8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdbb7 = 0x0;
    *(uint8_t*)0x7fff001fdbb6 = 0x0;
    *(uint8_t*)0x7fff001fdbb5 = 0x0;
    *(uint8_t*)0x7fff001fdbb4 = 0x1;
    *(uint8_t*)0x7fff001fdbb3 = 0x80;
    *(uint8_t*)0x7fff001fdbb2 = 0x3;
    *(uint8_t*)0x7fff001fdbb1 = 0x2b;
    *(uint64_t*)0x7fff001fdbb0 = v30379;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdbaf = 0x0;
    *(uint8_t*)0x7fff001fdbae = 0x0;
    *(uint8_t*)0x7fff001fdbad = 0x0;
    *(uint8_t*)0x7fff001fdbac = 0x0;
    *(uint8_t*)0x7fff001fdbab = 0x0;
    *(uint8_t*)0x7fff001fdbaa = 0x0;
    *(uint8_t*)0x7fff001fdba9 = 0x0;
    *(uint64_t*)0x7fff001fdba8 = v30364;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdba7 = t839;
    *(uint8_t*)0x7fff001fdba6 = t840;
    *(uint8_t*)0x7fff001fdba5 = t841;
    *(uint8_t*)0x7fff001fdba4 = t842;
    *(uint8_t*)0x7fff001fdba3 = t843;
    *(uint8_t*)0x7fff001fdba2 = t844;
    *(uint8_t*)0x7fff001fdba1 = t845;
    *(uint64_t*)0x7fff001fdba0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdb9f = 0x0;
    *(uint8_t*)0x7fff001fdb9e = 0x0;
    *(uint8_t*)0x7fff001fdb9d = 0x0;
    *(uint8_t*)0x7fff001fdb9c = 0x1;
    *(uint8_t*)0x7fff001fdb9b = 0x80;
    *(uint8_t*)0x7fff001fdb9a = 0x18;
    *(uint8_t*)0x7fff001fdb99 = 0x5f;
    *(uint64_t*)0x7fff001fdb98 = v30395;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdb97 = 0x3d;
    *(uint8_t*)0x7fff001fdb96 = 0xba;
    *(uint8_t*)0x7fff001fdb95 = 0xe1;
    *(uint8_t*)0x7fff001fdb94 = 0x58;
    *(uint8_t*)0x7fff001fdb93 = 0x2e;
    *(uint8_t*)0x7fff001fdb92 = 0x83;
    *(uint8_t*)0x7fff001fdb91 = 0x6;
    *(uint64_t*)0x7fff001fdb90 = v30243;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdb8f = 0x0;
    *(uint8_t*)0x7fff001fdb8e = 0x0;
    *(uint8_t*)0x7fff001fdb8d = 0x0;
    *(uint8_t*)0x7fff001fdb8c = 0x0;
    *(uint8_t*)0x7fff001fdb8b = 0x0;
    *(uint8_t*)0x7fff001fdb8a = 0x0;
    *(uint8_t*)0x7fff001fdb89 = 0x0;
    *(uint64_t*)0x7fff001fdb88 = v30289;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdb87 = 0x81;
    *(uint8_t*)0x7fff001fdb86 = 0xaf;
    *(uint8_t*)0x7fff001fdb85 = 0x6d;
    *(uint8_t*)0x7fff001fdb84 = 0xbf;
    *(uint8_t*)0x7fff001fdb83 = 0x49;
    *(uint8_t*)0x7fff001fdb82 = 0x21;
    *(uint8_t*)0x7fff001fdb81 = 0x46;
    *(uint64_t*)0x7fff001fdb80 = v30349;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdb5f = 0x0;
    *(uint8_t*)0x7fff001fdb5e = 0x0;
    *(uint8_t*)0x7fff001fdb5d = 0x0;
    *(uint8_t*)0x7fff001fdb5c = 0x1;
    *(uint8_t*)0x7fff001fdb5b = 0x80;
    *(uint8_t*)0x7fff001fdb5a = 0x3;
    *(uint8_t*)0x7fff001fdb59 = 0x2c;
    *(uint64_t*)0x7fff001fdb58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdb57 = 0x0;
    *(uint8_t*)0x7fff001fdb56 = 0x0;
    *(uint8_t*)0x7fff001fdb55 = 0x0;
    *(uint8_t*)0x7fff001fdb54 = 0x1;
    *(uint8_t*)0x7fff001fdb53 = 0x80;
    *(uint8_t*)0x7fff001fdb52 = 0x3;
    *(uint8_t*)0x7fff001fdb51 = 0x2b;
    *(uint64_t*)0x7fff001fdb50 = v30647;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdb4f = 0x0;
    *(uint8_t*)0x7fff001fdb4e = 0x0;
    *(uint8_t*)0x7fff001fdb4d = 0x0;
    *(uint8_t*)0x7fff001fdb4c = 0x0;
    *(uint8_t*)0x7fff001fdb4b = 0x0;
    *(uint8_t*)0x7fff001fdb4a = 0x0;
    *(uint8_t*)0x7fff001fdb49 = 0x0;
    *(uint64_t*)0x7fff001fdb48 = v30632;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdb47 = t839;
    *(uint8_t*)0x7fff001fdb46 = t840;
    *(uint8_t*)0x7fff001fdb45 = t841;
    *(uint8_t*)0x7fff001fdb44 = t842;
    *(uint8_t*)0x7fff001fdb43 = t843;
    *(uint8_t*)0x7fff001fdb42 = t844;
    *(uint8_t*)0x7fff001fdb41 = t845;
    *(uint64_t*)0x7fff001fdb40 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdb3f = 0x0;
    *(uint8_t*)0x7fff001fdb3e = 0x0;
    *(uint8_t*)0x7fff001fdb3d = 0x0;
    *(uint8_t*)0x7fff001fdb3c = 0x1;
    *(uint8_t*)0x7fff001fdb3b = 0x80;
    *(uint8_t*)0x7fff001fdb3a = 0x18;
    *(uint8_t*)0x7fff001fdb39 = 0x5f;
    *(uint64_t*)0x7fff001fdb38 = v30663;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdb37 = 0x3d;
    *(uint8_t*)0x7fff001fdb36 = 0xba;
    *(uint8_t*)0x7fff001fdb35 = 0xe1;
    *(uint8_t*)0x7fff001fdb34 = 0x58;
    *(uint8_t*)0x7fff001fdb33 = 0x2e;
    *(uint8_t*)0x7fff001fdb32 = 0x83;
    *(uint8_t*)0x7fff001fdb31 = 0x6;
    *(uint64_t*)0x7fff001fdb30 = v30511;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdb2f = 0x0;
    *(uint8_t*)0x7fff001fdb2e = 0x0;
    *(uint8_t*)0x7fff001fdb2d = 0x0;
    *(uint8_t*)0x7fff001fdb2c = 0x0;
    *(uint8_t*)0x7fff001fdb2b = 0x0;
    *(uint8_t*)0x7fff001fdb2a = 0x0;
    *(uint8_t*)0x7fff001fdb29 = 0x0;
    *(uint64_t*)0x7fff001fdb28 = v30557;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdb27 = 0x81;
    *(uint8_t*)0x7fff001fdb26 = 0xaf;
    *(uint8_t*)0x7fff001fdb25 = 0x6d;
    *(uint8_t*)0x7fff001fdb24 = 0xbf;
    *(uint8_t*)0x7fff001fdb23 = 0x49;
    *(uint8_t*)0x7fff001fdb22 = 0x21;
    *(uint8_t*)0x7fff001fdb21 = 0x46;
    *(uint64_t*)0x7fff001fdb20 = v30617;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fdaff = 0x0;
    *(uint8_t*)0x7fff001fdafe = 0x0;
    *(uint8_t*)0x7fff001fdafd = 0x0;
    *(uint8_t*)0x7fff001fdafc = 0x1;
    *(uint8_t*)0x7fff001fdafb = 0x80;
    *(uint8_t*)0x7fff001fdafa = 0x3;
    *(uint8_t*)0x7fff001fdaf9 = 0x2c;
    *(uint64_t*)0x7fff001fdaf8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fdaf7 = 0x0;
    *(uint8_t*)0x7fff001fdaf6 = 0x0;
    *(uint8_t*)0x7fff001fdaf5 = 0x0;
    *(uint8_t*)0x7fff001fdaf4 = 0x1;
    *(uint8_t*)0x7fff001fdaf3 = 0x80;
    *(uint8_t*)0x7fff001fdaf2 = 0x3;
    *(uint8_t*)0x7fff001fdaf1 = 0x2b;
    *(uint64_t*)0x7fff001fdaf0 = v30915;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fdaef = 0x0;
    *(uint8_t*)0x7fff001fdaee = 0x0;
    *(uint8_t*)0x7fff001fdaed = 0x0;
    *(uint8_t*)0x7fff001fdaec = 0x0;
    *(uint8_t*)0x7fff001fdaeb = 0x0;
    *(uint8_t*)0x7fff001fdaea = 0x0;
    *(uint8_t*)0x7fff001fdae9 = 0x0;
    *(uint64_t*)0x7fff001fdae8 = v30900;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fdae7 = t839;
    *(uint8_t*)0x7fff001fdae6 = t840;
    *(uint8_t*)0x7fff001fdae5 = t841;
    *(uint8_t*)0x7fff001fdae4 = t842;
    *(uint8_t*)0x7fff001fdae3 = t843;
    *(uint8_t*)0x7fff001fdae2 = t844;
    *(uint8_t*)0x7fff001fdae1 = t845;
    *(uint64_t*)0x7fff001fdae0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fdadf = 0x0;
    *(uint8_t*)0x7fff001fdade = 0x0;
    *(uint8_t*)0x7fff001fdadd = 0x0;
    *(uint8_t*)0x7fff001fdadc = 0x1;
    *(uint8_t*)0x7fff001fdadb = 0x80;
    *(uint8_t*)0x7fff001fdada = 0x18;
    *(uint8_t*)0x7fff001fdad9 = 0x5f;
    *(uint64_t*)0x7fff001fdad8 = v30931;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fdad7 = 0x3d;
    *(uint8_t*)0x7fff001fdad6 = 0xba;
    *(uint8_t*)0x7fff001fdad5 = 0xe1;
    *(uint8_t*)0x7fff001fdad4 = 0x58;
    *(uint8_t*)0x7fff001fdad3 = 0x2e;
    *(uint8_t*)0x7fff001fdad2 = 0x83;
    *(uint8_t*)0x7fff001fdad1 = 0x6;
    *(uint64_t*)0x7fff001fdad0 = v30779;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fdacf = 0x0;
    *(uint8_t*)0x7fff001fdace = 0x0;
    *(uint8_t*)0x7fff001fdacd = 0x0;
    *(uint8_t*)0x7fff001fdacc = 0x0;
    *(uint8_t*)0x7fff001fdacb = 0x0;
    *(uint8_t*)0x7fff001fdaca = 0x0;
    *(uint8_t*)0x7fff001fdac9 = 0x0;
    *(uint64_t*)0x7fff001fdac8 = v30825;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fdac7 = 0x81;
    *(uint8_t*)0x7fff001fdac6 = 0xaf;
    *(uint8_t*)0x7fff001fdac5 = 0x6d;
    *(uint8_t*)0x7fff001fdac4 = 0xbf;
    *(uint8_t*)0x7fff001fdac3 = 0x49;
    *(uint8_t*)0x7fff001fdac2 = 0x21;
    *(uint8_t*)0x7fff001fdac1 = 0x46;
    *(uint64_t*)0x7fff001fdac0 = v30885;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fda9f = 0x0;
    *(uint8_t*)0x7fff001fda9e = 0x0;
    *(uint8_t*)0x7fff001fda9d = 0x0;
    *(uint8_t*)0x7fff001fda9c = 0x1;
    *(uint8_t*)0x7fff001fda9b = 0x80;
    *(uint8_t*)0x7fff001fda9a = 0x3;
    *(uint8_t*)0x7fff001fda99 = 0x2c;
    *(uint64_t*)0x7fff001fda98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fda97 = 0x0;
    *(uint8_t*)0x7fff001fda96 = 0x0;
    *(uint8_t*)0x7fff001fda95 = 0x0;
    *(uint8_t*)0x7fff001fda94 = 0x1;
    *(uint8_t*)0x7fff001fda93 = 0x80;
    *(uint8_t*)0x7fff001fda92 = 0x3;
    *(uint8_t*)0x7fff001fda91 = 0x2b;
    *(uint64_t*)0x7fff001fda90 = v31183;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fda8f = 0x0;
    *(uint8_t*)0x7fff001fda8e = 0x0;
    *(uint8_t*)0x7fff001fda8d = 0x0;
    *(uint8_t*)0x7fff001fda8c = 0x0;
    *(uint8_t*)0x7fff001fda8b = 0x0;
    *(uint8_t*)0x7fff001fda8a = 0x0;
    *(uint8_t*)0x7fff001fda89 = 0x0;
    *(uint64_t*)0x7fff001fda88 = v31168;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fda87 = t839;
    *(uint8_t*)0x7fff001fda86 = t840;
    *(uint8_t*)0x7fff001fda85 = t841;
    *(uint8_t*)0x7fff001fda84 = t842;
    *(uint8_t*)0x7fff001fda83 = t843;
    *(uint8_t*)0x7fff001fda82 = t844;
    *(uint8_t*)0x7fff001fda81 = t845;
    *(uint64_t*)0x7fff001fda80 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fda7f = 0x0;
    *(uint8_t*)0x7fff001fda7e = 0x0;
    *(uint8_t*)0x7fff001fda7d = 0x0;
    *(uint8_t*)0x7fff001fda7c = 0x1;
    *(uint8_t*)0x7fff001fda7b = 0x80;
    *(uint8_t*)0x7fff001fda7a = 0x18;
    *(uint8_t*)0x7fff001fda79 = 0x5f;
    *(uint64_t*)0x7fff001fda78 = v31199;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fda77 = 0x3d;
    *(uint8_t*)0x7fff001fda76 = 0xba;
    *(uint8_t*)0x7fff001fda75 = 0xe1;
    *(uint8_t*)0x7fff001fda74 = 0x58;
    *(uint8_t*)0x7fff001fda73 = 0x2e;
    *(uint8_t*)0x7fff001fda72 = 0x83;
    *(uint8_t*)0x7fff001fda71 = 0x6;
    *(uint64_t*)0x7fff001fda70 = v31047;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fda6f = 0x0;
    *(uint8_t*)0x7fff001fda6e = 0x0;
    *(uint8_t*)0x7fff001fda6d = 0x0;
    *(uint8_t*)0x7fff001fda6c = 0x0;
    *(uint8_t*)0x7fff001fda6b = 0x0;
    *(uint8_t*)0x7fff001fda6a = 0x0;
    *(uint8_t*)0x7fff001fda69 = 0x0;
    *(uint64_t*)0x7fff001fda68 = v31093;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fda67 = 0x81;
    *(uint8_t*)0x7fff001fda66 = 0xaf;
    *(uint8_t*)0x7fff001fda65 = 0x6d;
    *(uint8_t*)0x7fff001fda64 = 0xbf;
    *(uint8_t*)0x7fff001fda63 = 0x49;
    *(uint8_t*)0x7fff001fda62 = 0x21;
    *(uint8_t*)0x7fff001fda61 = 0x46;
    *(uint64_t*)0x7fff001fda60 = v31153;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fda3f = 0x0;
    *(uint8_t*)0x7fff001fda3e = 0x0;
    *(uint8_t*)0x7fff001fda3d = 0x0;
    *(uint8_t*)0x7fff001fda3c = 0x1;
    *(uint8_t*)0x7fff001fda3b = 0x80;
    *(uint8_t*)0x7fff001fda3a = 0x3;
    *(uint8_t*)0x7fff001fda39 = 0x2c;
    *(uint64_t*)0x7fff001fda38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fda37 = 0x0;
    *(uint8_t*)0x7fff001fda36 = 0x0;
    *(uint8_t*)0x7fff001fda35 = 0x0;
    *(uint8_t*)0x7fff001fda34 = 0x1;
    *(uint8_t*)0x7fff001fda33 = 0x80;
    *(uint8_t*)0x7fff001fda32 = 0x3;
    *(uint8_t*)0x7fff001fda31 = 0x2b;
    *(uint64_t*)0x7fff001fda30 = v31451;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fda2f = 0x0;
    *(uint8_t*)0x7fff001fda2e = 0x0;
    *(uint8_t*)0x7fff001fda2d = 0x0;
    *(uint8_t*)0x7fff001fda2c = 0x0;
    *(uint8_t*)0x7fff001fda2b = 0x0;
    *(uint8_t*)0x7fff001fda2a = 0x0;
    *(uint8_t*)0x7fff001fda29 = 0x0;
    *(uint64_t*)0x7fff001fda28 = v31436;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fda27 = t839;
    *(uint8_t*)0x7fff001fda26 = t840;
    *(uint8_t*)0x7fff001fda25 = t841;
    *(uint8_t*)0x7fff001fda24 = t842;
    *(uint8_t*)0x7fff001fda23 = t843;
    *(uint8_t*)0x7fff001fda22 = t844;
    *(uint8_t*)0x7fff001fda21 = t845;
    *(uint64_t*)0x7fff001fda20 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fda1f = 0x0;
    *(uint8_t*)0x7fff001fda1e = 0x0;
    *(uint8_t*)0x7fff001fda1d = 0x0;
    *(uint8_t*)0x7fff001fda1c = 0x1;
    *(uint8_t*)0x7fff001fda1b = 0x80;
    *(uint8_t*)0x7fff001fda1a = 0x18;
    *(uint8_t*)0x7fff001fda19 = 0x5f;
    *(uint64_t*)0x7fff001fda18 = v31467;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fda17 = 0x3d;
    *(uint8_t*)0x7fff001fda16 = 0xba;
    *(uint8_t*)0x7fff001fda15 = 0xe1;
    *(uint8_t*)0x7fff001fda14 = 0x58;
    *(uint8_t*)0x7fff001fda13 = 0x2e;
    *(uint8_t*)0x7fff001fda12 = 0x83;
    *(uint8_t*)0x7fff001fda11 = 0x6;
    *(uint64_t*)0x7fff001fda10 = v31315;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fda0f = 0x0;
    *(uint8_t*)0x7fff001fda0e = 0x0;
    *(uint8_t*)0x7fff001fda0d = 0x0;
    *(uint8_t*)0x7fff001fda0c = 0x0;
    *(uint8_t*)0x7fff001fda0b = 0x0;
    *(uint8_t*)0x7fff001fda0a = 0x0;
    *(uint8_t*)0x7fff001fda09 = 0x0;
    *(uint64_t*)0x7fff001fda08 = v31361;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fda07 = 0x81;
    *(uint8_t*)0x7fff001fda06 = 0xaf;
    *(uint8_t*)0x7fff001fda05 = 0x6d;
    *(uint8_t*)0x7fff001fda04 = 0xbf;
    *(uint8_t*)0x7fff001fda03 = 0x49;
    *(uint8_t*)0x7fff001fda02 = 0x21;
    *(uint8_t*)0x7fff001fda01 = 0x46;
    *(uint64_t*)0x7fff001fda00 = v31421;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd9df = 0x0;
    *(uint8_t*)0x7fff001fd9de = 0x0;
    *(uint8_t*)0x7fff001fd9dd = 0x0;
    *(uint8_t*)0x7fff001fd9dc = 0x1;
    *(uint8_t*)0x7fff001fd9db = 0x80;
    *(uint8_t*)0x7fff001fd9da = 0x3;
    *(uint8_t*)0x7fff001fd9d9 = 0x2c;
    *(uint64_t*)0x7fff001fd9d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd9d7 = 0x0;
    *(uint8_t*)0x7fff001fd9d6 = 0x0;
    *(uint8_t*)0x7fff001fd9d5 = 0x0;
    *(uint8_t*)0x7fff001fd9d4 = 0x1;
    *(uint8_t*)0x7fff001fd9d3 = 0x80;
    *(uint8_t*)0x7fff001fd9d2 = 0x3;
    *(uint8_t*)0x7fff001fd9d1 = 0x2b;
    *(uint64_t*)0x7fff001fd9d0 = v31719;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd9cf = 0x0;
    *(uint8_t*)0x7fff001fd9ce = 0x0;
    *(uint8_t*)0x7fff001fd9cd = 0x0;
    *(uint8_t*)0x7fff001fd9cc = 0x0;
    *(uint8_t*)0x7fff001fd9cb = 0x0;
    *(uint8_t*)0x7fff001fd9ca = 0x0;
    *(uint8_t*)0x7fff001fd9c9 = 0x0;
    *(uint64_t*)0x7fff001fd9c8 = v31704;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd9c7 = t839;
    *(uint8_t*)0x7fff001fd9c6 = t840;
    *(uint8_t*)0x7fff001fd9c5 = t841;
    *(uint8_t*)0x7fff001fd9c4 = t842;
    *(uint8_t*)0x7fff001fd9c3 = t843;
    *(uint8_t*)0x7fff001fd9c2 = t844;
    *(uint8_t*)0x7fff001fd9c1 = t845;
    *(uint64_t*)0x7fff001fd9c0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd9bf = 0x0;
    *(uint8_t*)0x7fff001fd9be = 0x0;
    *(uint8_t*)0x7fff001fd9bd = 0x0;
    *(uint8_t*)0x7fff001fd9bc = 0x1;
    *(uint8_t*)0x7fff001fd9bb = 0x80;
    *(uint8_t*)0x7fff001fd9ba = 0x18;
    *(uint8_t*)0x7fff001fd9b9 = 0x5f;
    *(uint64_t*)0x7fff001fd9b8 = v31735;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd9b7 = 0x3d;
    *(uint8_t*)0x7fff001fd9b6 = 0xba;
    *(uint8_t*)0x7fff001fd9b5 = 0xe1;
    *(uint8_t*)0x7fff001fd9b4 = 0x58;
    *(uint8_t*)0x7fff001fd9b3 = 0x2e;
    *(uint8_t*)0x7fff001fd9b2 = 0x83;
    *(uint8_t*)0x7fff001fd9b1 = 0x6;
    *(uint64_t*)0x7fff001fd9b0 = v31583;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd9af = 0x0;
    *(uint8_t*)0x7fff001fd9ae = 0x0;
    *(uint8_t*)0x7fff001fd9ad = 0x0;
    *(uint8_t*)0x7fff001fd9ac = 0x0;
    *(uint8_t*)0x7fff001fd9ab = 0x0;
    *(uint8_t*)0x7fff001fd9aa = 0x0;
    *(uint8_t*)0x7fff001fd9a9 = 0x0;
    *(uint64_t*)0x7fff001fd9a8 = v31629;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd9a7 = 0x81;
    *(uint8_t*)0x7fff001fd9a6 = 0xaf;
    *(uint8_t*)0x7fff001fd9a5 = 0x6d;
    *(uint8_t*)0x7fff001fd9a4 = 0xbf;
    *(uint8_t*)0x7fff001fd9a3 = 0x49;
    *(uint8_t*)0x7fff001fd9a2 = 0x21;
    *(uint8_t*)0x7fff001fd9a1 = 0x46;
    *(uint64_t*)0x7fff001fd9a0 = v31689;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd97f = 0x0;
    *(uint8_t*)0x7fff001fd97e = 0x0;
    *(uint8_t*)0x7fff001fd97d = 0x0;
    *(uint8_t*)0x7fff001fd97c = 0x1;
    *(uint8_t*)0x7fff001fd97b = 0x80;
    *(uint8_t*)0x7fff001fd97a = 0x3;
    *(uint8_t*)0x7fff001fd979 = 0x2c;
    *(uint64_t*)0x7fff001fd978 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd977 = 0x0;
    *(uint8_t*)0x7fff001fd976 = 0x0;
    *(uint8_t*)0x7fff001fd975 = 0x0;
    *(uint8_t*)0x7fff001fd974 = 0x1;
    *(uint8_t*)0x7fff001fd973 = 0x80;
    *(uint8_t*)0x7fff001fd972 = 0x3;
    *(uint8_t*)0x7fff001fd971 = 0x2b;
    *(uint64_t*)0x7fff001fd970 = v31987;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd96f = 0x0;
    *(uint8_t*)0x7fff001fd96e = 0x0;
    *(uint8_t*)0x7fff001fd96d = 0x0;
    *(uint8_t*)0x7fff001fd96c = 0x0;
    *(uint8_t*)0x7fff001fd96b = 0x0;
    *(uint8_t*)0x7fff001fd96a = 0x0;
    *(uint8_t*)0x7fff001fd969 = 0x0;
    *(uint64_t*)0x7fff001fd968 = v31972;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd967 = t839;
    *(uint8_t*)0x7fff001fd966 = t840;
    *(uint8_t*)0x7fff001fd965 = t841;
    *(uint8_t*)0x7fff001fd964 = t842;
    *(uint8_t*)0x7fff001fd963 = t843;
    *(uint8_t*)0x7fff001fd962 = t844;
    *(uint8_t*)0x7fff001fd961 = t845;
    *(uint64_t*)0x7fff001fd960 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd95f = 0x0;
    *(uint8_t*)0x7fff001fd95e = 0x0;
    *(uint8_t*)0x7fff001fd95d = 0x0;
    *(uint8_t*)0x7fff001fd95c = 0x1;
    *(uint8_t*)0x7fff001fd95b = 0x80;
    *(uint8_t*)0x7fff001fd95a = 0x18;
    *(uint8_t*)0x7fff001fd959 = 0x5f;
    *(uint64_t*)0x7fff001fd958 = v32003;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd957 = 0x3d;
    *(uint8_t*)0x7fff001fd956 = 0xba;
    *(uint8_t*)0x7fff001fd955 = 0xe1;
    *(uint8_t*)0x7fff001fd954 = 0x58;
    *(uint8_t*)0x7fff001fd953 = 0x2e;
    *(uint8_t*)0x7fff001fd952 = 0x83;
    *(uint8_t*)0x7fff001fd951 = 0x6;
    *(uint64_t*)0x7fff001fd950 = v31851;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd94f = 0x0;
    *(uint8_t*)0x7fff001fd94e = 0x0;
    *(uint8_t*)0x7fff001fd94d = 0x0;
    *(uint8_t*)0x7fff001fd94c = 0x0;
    *(uint8_t*)0x7fff001fd94b = 0x0;
    *(uint8_t*)0x7fff001fd94a = 0x0;
    *(uint8_t*)0x7fff001fd949 = 0x0;
    *(uint64_t*)0x7fff001fd948 = v31897;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd947 = 0x81;
    *(uint8_t*)0x7fff001fd946 = 0xaf;
    *(uint8_t*)0x7fff001fd945 = 0x6d;
    *(uint8_t*)0x7fff001fd944 = 0xbf;
    *(uint8_t*)0x7fff001fd943 = 0x49;
    *(uint8_t*)0x7fff001fd942 = 0x21;
    *(uint8_t*)0x7fff001fd941 = 0x46;
    *(uint64_t*)0x7fff001fd940 = v31957;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd91f = 0x0;
    *(uint8_t*)0x7fff001fd91e = 0x0;
    *(uint8_t*)0x7fff001fd91d = 0x0;
    *(uint8_t*)0x7fff001fd91c = 0x1;
    *(uint8_t*)0x7fff001fd91b = 0x80;
    *(uint8_t*)0x7fff001fd91a = 0x3;
    *(uint8_t*)0x7fff001fd919 = 0x2c;
    *(uint64_t*)0x7fff001fd918 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd917 = 0x0;
    *(uint8_t*)0x7fff001fd916 = 0x0;
    *(uint8_t*)0x7fff001fd915 = 0x0;
    *(uint8_t*)0x7fff001fd914 = 0x1;
    *(uint8_t*)0x7fff001fd913 = 0x80;
    *(uint8_t*)0x7fff001fd912 = 0x3;
    *(uint8_t*)0x7fff001fd911 = 0x2b;
    *(uint64_t*)0x7fff001fd910 = v32255;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd90f = 0x0;
    *(uint8_t*)0x7fff001fd90e = 0x0;
    *(uint8_t*)0x7fff001fd90d = 0x0;
    *(uint8_t*)0x7fff001fd90c = 0x0;
    *(uint8_t*)0x7fff001fd90b = 0x0;
    *(uint8_t*)0x7fff001fd90a = 0x0;
    *(uint8_t*)0x7fff001fd909 = 0x0;
    *(uint64_t*)0x7fff001fd908 = v32240;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd907 = t839;
    *(uint8_t*)0x7fff001fd906 = t840;
    *(uint8_t*)0x7fff001fd905 = t841;
    *(uint8_t*)0x7fff001fd904 = t842;
    *(uint8_t*)0x7fff001fd903 = t843;
    *(uint8_t*)0x7fff001fd902 = t844;
    *(uint8_t*)0x7fff001fd901 = t845;
    *(uint64_t*)0x7fff001fd900 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd8ff = 0x0;
    *(uint8_t*)0x7fff001fd8fe = 0x0;
    *(uint8_t*)0x7fff001fd8fd = 0x0;
    *(uint8_t*)0x7fff001fd8fc = 0x1;
    *(uint8_t*)0x7fff001fd8fb = 0x80;
    *(uint8_t*)0x7fff001fd8fa = 0x18;
    *(uint8_t*)0x7fff001fd8f9 = 0x5f;
    *(uint64_t*)0x7fff001fd8f8 = v32271;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd8f7 = 0x3d;
    *(uint8_t*)0x7fff001fd8f6 = 0xba;
    *(uint8_t*)0x7fff001fd8f5 = 0xe1;
    *(uint8_t*)0x7fff001fd8f4 = 0x58;
    *(uint8_t*)0x7fff001fd8f3 = 0x2e;
    *(uint8_t*)0x7fff001fd8f2 = 0x83;
    *(uint8_t*)0x7fff001fd8f1 = 0x6;
    *(uint64_t*)0x7fff001fd8f0 = v32119;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd8ef = 0x0;
    *(uint8_t*)0x7fff001fd8ee = 0x0;
    *(uint8_t*)0x7fff001fd8ed = 0x0;
    *(uint8_t*)0x7fff001fd8ec = 0x0;
    *(uint8_t*)0x7fff001fd8eb = 0x0;
    *(uint8_t*)0x7fff001fd8ea = 0x0;
    *(uint8_t*)0x7fff001fd8e9 = 0x0;
    *(uint64_t*)0x7fff001fd8e8 = v32165;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd8e7 = 0x81;
    *(uint8_t*)0x7fff001fd8e6 = 0xaf;
    *(uint8_t*)0x7fff001fd8e5 = 0x6d;
    *(uint8_t*)0x7fff001fd8e4 = 0xbf;
    *(uint8_t*)0x7fff001fd8e3 = 0x49;
    *(uint8_t*)0x7fff001fd8e2 = 0x21;
    *(uint8_t*)0x7fff001fd8e1 = 0x46;
    *(uint64_t*)0x7fff001fd8e0 = v32225;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd8bf = 0x0;
    *(uint8_t*)0x7fff001fd8be = 0x0;
    *(uint8_t*)0x7fff001fd8bd = 0x0;
    *(uint8_t*)0x7fff001fd8bc = 0x1;
    *(uint8_t*)0x7fff001fd8bb = 0x80;
    *(uint8_t*)0x7fff001fd8ba = 0x3;
    *(uint8_t*)0x7fff001fd8b9 = 0x2c;
    *(uint64_t*)0x7fff001fd8b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd8b7 = 0x0;
    *(uint8_t*)0x7fff001fd8b6 = 0x0;
    *(uint8_t*)0x7fff001fd8b5 = 0x0;
    *(uint8_t*)0x7fff001fd8b4 = 0x1;
    *(uint8_t*)0x7fff001fd8b3 = 0x80;
    *(uint8_t*)0x7fff001fd8b2 = 0x3;
    *(uint8_t*)0x7fff001fd8b1 = 0x2b;
    *(uint64_t*)0x7fff001fd8b0 = v32523;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd8af = 0x0;
    *(uint8_t*)0x7fff001fd8ae = 0x0;
    *(uint8_t*)0x7fff001fd8ad = 0x0;
    *(uint8_t*)0x7fff001fd8ac = 0x0;
    *(uint8_t*)0x7fff001fd8ab = 0x0;
    *(uint8_t*)0x7fff001fd8aa = 0x0;
    *(uint8_t*)0x7fff001fd8a9 = 0x0;
    *(uint64_t*)0x7fff001fd8a8 = v32508;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd8a7 = t839;
    *(uint8_t*)0x7fff001fd8a6 = t840;
    *(uint8_t*)0x7fff001fd8a5 = t841;
    *(uint8_t*)0x7fff001fd8a4 = t842;
    *(uint8_t*)0x7fff001fd8a3 = t843;
    *(uint8_t*)0x7fff001fd8a2 = t844;
    *(uint8_t*)0x7fff001fd8a1 = t845;
    *(uint64_t*)0x7fff001fd8a0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd89f = 0x0;
    *(uint8_t*)0x7fff001fd89e = 0x0;
    *(uint8_t*)0x7fff001fd89d = 0x0;
    *(uint8_t*)0x7fff001fd89c = 0x1;
    *(uint8_t*)0x7fff001fd89b = 0x80;
    *(uint8_t*)0x7fff001fd89a = 0x18;
    *(uint8_t*)0x7fff001fd899 = 0x5f;
    *(uint64_t*)0x7fff001fd898 = v32539;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd897 = 0x3d;
    *(uint8_t*)0x7fff001fd896 = 0xba;
    *(uint8_t*)0x7fff001fd895 = 0xe1;
    *(uint8_t*)0x7fff001fd894 = 0x58;
    *(uint8_t*)0x7fff001fd893 = 0x2e;
    *(uint8_t*)0x7fff001fd892 = 0x83;
    *(uint8_t*)0x7fff001fd891 = 0x6;
    *(uint64_t*)0x7fff001fd890 = v32387;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd88f = 0x0;
    *(uint8_t*)0x7fff001fd88e = 0x0;
    *(uint8_t*)0x7fff001fd88d = 0x0;
    *(uint8_t*)0x7fff001fd88c = 0x0;
    *(uint8_t*)0x7fff001fd88b = 0x0;
    *(uint8_t*)0x7fff001fd88a = 0x0;
    *(uint8_t*)0x7fff001fd889 = 0x0;
    *(uint64_t*)0x7fff001fd888 = v32433;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd887 = 0x81;
    *(uint8_t*)0x7fff001fd886 = 0xaf;
    *(uint8_t*)0x7fff001fd885 = 0x6d;
    *(uint8_t*)0x7fff001fd884 = 0xbf;
    *(uint8_t*)0x7fff001fd883 = 0x49;
    *(uint8_t*)0x7fff001fd882 = 0x21;
    *(uint8_t*)0x7fff001fd881 = 0x46;
    *(uint64_t*)0x7fff001fd880 = v32493;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd85f = 0x0;
    *(uint8_t*)0x7fff001fd85e = 0x0;
    *(uint8_t*)0x7fff001fd85d = 0x0;
    *(uint8_t*)0x7fff001fd85c = 0x1;
    *(uint8_t*)0x7fff001fd85b = 0x80;
    *(uint8_t*)0x7fff001fd85a = 0x3;
    *(uint8_t*)0x7fff001fd859 = 0x2c;
    *(uint64_t*)0x7fff001fd858 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd857 = 0x0;
    *(uint8_t*)0x7fff001fd856 = 0x0;
    *(uint8_t*)0x7fff001fd855 = 0x0;
    *(uint8_t*)0x7fff001fd854 = 0x1;
    *(uint8_t*)0x7fff001fd853 = 0x80;
    *(uint8_t*)0x7fff001fd852 = 0x3;
    *(uint8_t*)0x7fff001fd851 = 0x2b;
    *(uint64_t*)0x7fff001fd850 = v32791;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd84f = 0x0;
    *(uint8_t*)0x7fff001fd84e = 0x0;
    *(uint8_t*)0x7fff001fd84d = 0x0;
    *(uint8_t*)0x7fff001fd84c = 0x0;
    *(uint8_t*)0x7fff001fd84b = 0x0;
    *(uint8_t*)0x7fff001fd84a = 0x0;
    *(uint8_t*)0x7fff001fd849 = 0x0;
    *(uint64_t*)0x7fff001fd848 = v32776;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd847 = t839;
    *(uint8_t*)0x7fff001fd846 = t840;
    *(uint8_t*)0x7fff001fd845 = t841;
    *(uint8_t*)0x7fff001fd844 = t842;
    *(uint8_t*)0x7fff001fd843 = t843;
    *(uint8_t*)0x7fff001fd842 = t844;
    *(uint8_t*)0x7fff001fd841 = t845;
    *(uint64_t*)0x7fff001fd840 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd83f = 0x0;
    *(uint8_t*)0x7fff001fd83e = 0x0;
    *(uint8_t*)0x7fff001fd83d = 0x0;
    *(uint8_t*)0x7fff001fd83c = 0x1;
    *(uint8_t*)0x7fff001fd83b = 0x80;
    *(uint8_t*)0x7fff001fd83a = 0x18;
    *(uint8_t*)0x7fff001fd839 = 0x5f;
    *(uint64_t*)0x7fff001fd838 = v32807;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd837 = 0x3d;
    *(uint8_t*)0x7fff001fd836 = 0xba;
    *(uint8_t*)0x7fff001fd835 = 0xe1;
    *(uint8_t*)0x7fff001fd834 = 0x58;
    *(uint8_t*)0x7fff001fd833 = 0x2e;
    *(uint8_t*)0x7fff001fd832 = 0x83;
    *(uint8_t*)0x7fff001fd831 = 0x6;
    *(uint64_t*)0x7fff001fd830 = v32655;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd82f = 0x0;
    *(uint8_t*)0x7fff001fd82e = 0x0;
    *(uint8_t*)0x7fff001fd82d = 0x0;
    *(uint8_t*)0x7fff001fd82c = 0x0;
    *(uint8_t*)0x7fff001fd82b = 0x0;
    *(uint8_t*)0x7fff001fd82a = 0x0;
    *(uint8_t*)0x7fff001fd829 = 0x0;
    *(uint64_t*)0x7fff001fd828 = v32701;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd827 = 0x81;
    *(uint8_t*)0x7fff001fd826 = 0xaf;
    *(uint8_t*)0x7fff001fd825 = 0x6d;
    *(uint8_t*)0x7fff001fd824 = 0xbf;
    *(uint8_t*)0x7fff001fd823 = 0x49;
    *(uint8_t*)0x7fff001fd822 = 0x21;
    *(uint8_t*)0x7fff001fd821 = 0x46;
    *(uint64_t*)0x7fff001fd820 = v32761;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd7ff = 0x0;
    *(uint8_t*)0x7fff001fd7fe = 0x0;
    *(uint8_t*)0x7fff001fd7fd = 0x0;
    *(uint8_t*)0x7fff001fd7fc = 0x1;
    *(uint8_t*)0x7fff001fd7fb = 0x80;
    *(uint8_t*)0x7fff001fd7fa = 0x3;
    *(uint8_t*)0x7fff001fd7f9 = 0x2c;
    *(uint64_t*)0x7fff001fd7f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd7f7 = 0x0;
    *(uint8_t*)0x7fff001fd7f6 = 0x0;
    *(uint8_t*)0x7fff001fd7f5 = 0x0;
    *(uint8_t*)0x7fff001fd7f4 = 0x1;
    *(uint8_t*)0x7fff001fd7f3 = 0x80;
    *(uint8_t*)0x7fff001fd7f2 = 0x3;
    *(uint8_t*)0x7fff001fd7f1 = 0x2b;
    *(uint64_t*)0x7fff001fd7f0 = v33059;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd7ef = 0x0;
    *(uint8_t*)0x7fff001fd7ee = 0x0;
    *(uint8_t*)0x7fff001fd7ed = 0x0;
    *(uint8_t*)0x7fff001fd7ec = 0x0;
    *(uint8_t*)0x7fff001fd7eb = 0x0;
    *(uint8_t*)0x7fff001fd7ea = 0x0;
    *(uint8_t*)0x7fff001fd7e9 = 0x0;
    *(uint64_t*)0x7fff001fd7e8 = v33044;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd7e7 = t839;
    *(uint8_t*)0x7fff001fd7e6 = t840;
    *(uint8_t*)0x7fff001fd7e5 = t841;
    *(uint8_t*)0x7fff001fd7e4 = t842;
    *(uint8_t*)0x7fff001fd7e3 = t843;
    *(uint8_t*)0x7fff001fd7e2 = t844;
    *(uint8_t*)0x7fff001fd7e1 = t845;
    *(uint64_t*)0x7fff001fd7e0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd7df = 0x0;
    *(uint8_t*)0x7fff001fd7de = 0x0;
    *(uint8_t*)0x7fff001fd7dd = 0x0;
    *(uint8_t*)0x7fff001fd7dc = 0x1;
    *(uint8_t*)0x7fff001fd7db = 0x80;
    *(uint8_t*)0x7fff001fd7da = 0x18;
    *(uint8_t*)0x7fff001fd7d9 = 0x5f;
    *(uint64_t*)0x7fff001fd7d8 = v33075;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd7d7 = 0x3d;
    *(uint8_t*)0x7fff001fd7d6 = 0xba;
    *(uint8_t*)0x7fff001fd7d5 = 0xe1;
    *(uint8_t*)0x7fff001fd7d4 = 0x58;
    *(uint8_t*)0x7fff001fd7d3 = 0x2e;
    *(uint8_t*)0x7fff001fd7d2 = 0x83;
    *(uint8_t*)0x7fff001fd7d1 = 0x6;
    *(uint64_t*)0x7fff001fd7d0 = v32923;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd7cf = 0x0;
    *(uint8_t*)0x7fff001fd7ce = 0x0;
    *(uint8_t*)0x7fff001fd7cd = 0x0;
    *(uint8_t*)0x7fff001fd7cc = 0x0;
    *(uint8_t*)0x7fff001fd7cb = 0x0;
    *(uint8_t*)0x7fff001fd7ca = 0x0;
    *(uint8_t*)0x7fff001fd7c9 = 0x0;
    *(uint64_t*)0x7fff001fd7c8 = v32969;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd7c7 = 0x81;
    *(uint8_t*)0x7fff001fd7c6 = 0xaf;
    *(uint8_t*)0x7fff001fd7c5 = 0x6d;
    *(uint8_t*)0x7fff001fd7c4 = 0xbf;
    *(uint8_t*)0x7fff001fd7c3 = 0x49;
    *(uint8_t*)0x7fff001fd7c2 = 0x21;
    *(uint8_t*)0x7fff001fd7c1 = 0x46;
    *(uint64_t*)0x7fff001fd7c0 = v33029;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd79f = 0x0;
    *(uint8_t*)0x7fff001fd79e = 0x0;
    *(uint8_t*)0x7fff001fd79d = 0x0;
    *(uint8_t*)0x7fff001fd79c = 0x1;
    *(uint8_t*)0x7fff001fd79b = 0x80;
    *(uint8_t*)0x7fff001fd79a = 0x3;
    *(uint8_t*)0x7fff001fd799 = 0x2c;
    *(uint64_t*)0x7fff001fd798 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd797 = 0x0;
    *(uint8_t*)0x7fff001fd796 = 0x0;
    *(uint8_t*)0x7fff001fd795 = 0x0;
    *(uint8_t*)0x7fff001fd794 = 0x1;
    *(uint8_t*)0x7fff001fd793 = 0x80;
    *(uint8_t*)0x7fff001fd792 = 0x3;
    *(uint8_t*)0x7fff001fd791 = 0x2b;
    *(uint64_t*)0x7fff001fd790 = v33327;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd78f = 0x0;
    *(uint8_t*)0x7fff001fd78e = 0x0;
    *(uint8_t*)0x7fff001fd78d = 0x0;
    *(uint8_t*)0x7fff001fd78c = 0x0;
    *(uint8_t*)0x7fff001fd78b = 0x0;
    *(uint8_t*)0x7fff001fd78a = 0x0;
    *(uint8_t*)0x7fff001fd789 = 0x0;
    *(uint64_t*)0x7fff001fd788 = v33312;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd787 = t839;
    *(uint8_t*)0x7fff001fd786 = t840;
    *(uint8_t*)0x7fff001fd785 = t841;
    *(uint8_t*)0x7fff001fd784 = t842;
    *(uint8_t*)0x7fff001fd783 = t843;
    *(uint8_t*)0x7fff001fd782 = t844;
    *(uint8_t*)0x7fff001fd781 = t845;
    *(uint64_t*)0x7fff001fd780 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd77f = 0x0;
    *(uint8_t*)0x7fff001fd77e = 0x0;
    *(uint8_t*)0x7fff001fd77d = 0x0;
    *(uint8_t*)0x7fff001fd77c = 0x1;
    *(uint8_t*)0x7fff001fd77b = 0x80;
    *(uint8_t*)0x7fff001fd77a = 0x18;
    *(uint8_t*)0x7fff001fd779 = 0x5f;
    *(uint64_t*)0x7fff001fd778 = v33343;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd777 = 0x3d;
    *(uint8_t*)0x7fff001fd776 = 0xba;
    *(uint8_t*)0x7fff001fd775 = 0xe1;
    *(uint8_t*)0x7fff001fd774 = 0x58;
    *(uint8_t*)0x7fff001fd773 = 0x2e;
    *(uint8_t*)0x7fff001fd772 = 0x83;
    *(uint8_t*)0x7fff001fd771 = 0x6;
    *(uint64_t*)0x7fff001fd770 = v33191;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd76f = 0x0;
    *(uint8_t*)0x7fff001fd76e = 0x0;
    *(uint8_t*)0x7fff001fd76d = 0x0;
    *(uint8_t*)0x7fff001fd76c = 0x0;
    *(uint8_t*)0x7fff001fd76b = 0x0;
    *(uint8_t*)0x7fff001fd76a = 0x0;
    *(uint8_t*)0x7fff001fd769 = 0x0;
    *(uint64_t*)0x7fff001fd768 = v33237;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd767 = 0x81;
    *(uint8_t*)0x7fff001fd766 = 0xaf;
    *(uint8_t*)0x7fff001fd765 = 0x6d;
    *(uint8_t*)0x7fff001fd764 = 0xbf;
    *(uint8_t*)0x7fff001fd763 = 0x49;
    *(uint8_t*)0x7fff001fd762 = 0x21;
    *(uint8_t*)0x7fff001fd761 = 0x46;
    *(uint64_t*)0x7fff001fd760 = v33297;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd73f = 0x0;
    *(uint8_t*)0x7fff001fd73e = 0x0;
    *(uint8_t*)0x7fff001fd73d = 0x0;
    *(uint8_t*)0x7fff001fd73c = 0x1;
    *(uint8_t*)0x7fff001fd73b = 0x80;
    *(uint8_t*)0x7fff001fd73a = 0x3;
    *(uint8_t*)0x7fff001fd739 = 0x2c;
    *(uint64_t*)0x7fff001fd738 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd737 = 0x0;
    *(uint8_t*)0x7fff001fd736 = 0x0;
    *(uint8_t*)0x7fff001fd735 = 0x0;
    *(uint8_t*)0x7fff001fd734 = 0x1;
    *(uint8_t*)0x7fff001fd733 = 0x80;
    *(uint8_t*)0x7fff001fd732 = 0x3;
    *(uint8_t*)0x7fff001fd731 = 0x2b;
    *(uint64_t*)0x7fff001fd730 = v33595;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd72f = 0x0;
    *(uint8_t*)0x7fff001fd72e = 0x0;
    *(uint8_t*)0x7fff001fd72d = 0x0;
    *(uint8_t*)0x7fff001fd72c = 0x0;
    *(uint8_t*)0x7fff001fd72b = 0x0;
    *(uint8_t*)0x7fff001fd72a = 0x0;
    *(uint8_t*)0x7fff001fd729 = 0x0;
    *(uint64_t*)0x7fff001fd728 = v33580;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd727 = t839;
    *(uint8_t*)0x7fff001fd726 = t840;
    *(uint8_t*)0x7fff001fd725 = t841;
    *(uint8_t*)0x7fff001fd724 = t842;
    *(uint8_t*)0x7fff001fd723 = t843;
    *(uint8_t*)0x7fff001fd722 = t844;
    *(uint8_t*)0x7fff001fd721 = t845;
    *(uint64_t*)0x7fff001fd720 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd71f = 0x0;
    *(uint8_t*)0x7fff001fd71e = 0x0;
    *(uint8_t*)0x7fff001fd71d = 0x0;
    *(uint8_t*)0x7fff001fd71c = 0x1;
    *(uint8_t*)0x7fff001fd71b = 0x80;
    *(uint8_t*)0x7fff001fd71a = 0x18;
    *(uint8_t*)0x7fff001fd719 = 0x5f;
    *(uint64_t*)0x7fff001fd718 = v33611;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd717 = 0x3d;
    *(uint8_t*)0x7fff001fd716 = 0xba;
    *(uint8_t*)0x7fff001fd715 = 0xe1;
    *(uint8_t*)0x7fff001fd714 = 0x58;
    *(uint8_t*)0x7fff001fd713 = 0x2e;
    *(uint8_t*)0x7fff001fd712 = 0x83;
    *(uint8_t*)0x7fff001fd711 = 0x6;
    *(uint64_t*)0x7fff001fd710 = v33459;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd70f = 0x0;
    *(uint8_t*)0x7fff001fd70e = 0x0;
    *(uint8_t*)0x7fff001fd70d = 0x0;
    *(uint8_t*)0x7fff001fd70c = 0x0;
    *(uint8_t*)0x7fff001fd70b = 0x0;
    *(uint8_t*)0x7fff001fd70a = 0x0;
    *(uint8_t*)0x7fff001fd709 = 0x0;
    *(uint64_t*)0x7fff001fd708 = v33505;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd707 = 0x81;
    *(uint8_t*)0x7fff001fd706 = 0xaf;
    *(uint8_t*)0x7fff001fd705 = 0x6d;
    *(uint8_t*)0x7fff001fd704 = 0xbf;
    *(uint8_t*)0x7fff001fd703 = 0x49;
    *(uint8_t*)0x7fff001fd702 = 0x21;
    *(uint8_t*)0x7fff001fd701 = 0x46;
    *(uint64_t*)0x7fff001fd700 = v33565;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd6df = 0x0;
    *(uint8_t*)0x7fff001fd6de = 0x0;
    *(uint8_t*)0x7fff001fd6dd = 0x0;
    *(uint8_t*)0x7fff001fd6dc = 0x1;
    *(uint8_t*)0x7fff001fd6db = 0x80;
    *(uint8_t*)0x7fff001fd6da = 0x3;
    *(uint8_t*)0x7fff001fd6d9 = 0x2c;
    *(uint64_t*)0x7fff001fd6d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd6d7 = 0x0;
    *(uint8_t*)0x7fff001fd6d6 = 0x0;
    *(uint8_t*)0x7fff001fd6d5 = 0x0;
    *(uint8_t*)0x7fff001fd6d4 = 0x1;
    *(uint8_t*)0x7fff001fd6d3 = 0x80;
    *(uint8_t*)0x7fff001fd6d2 = 0x3;
    *(uint8_t*)0x7fff001fd6d1 = 0x2b;
    *(uint64_t*)0x7fff001fd6d0 = v33863;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd6cf = 0x0;
    *(uint8_t*)0x7fff001fd6ce = 0x0;
    *(uint8_t*)0x7fff001fd6cd = 0x0;
    *(uint8_t*)0x7fff001fd6cc = 0x0;
    *(uint8_t*)0x7fff001fd6cb = 0x0;
    *(uint8_t*)0x7fff001fd6ca = 0x0;
    *(uint8_t*)0x7fff001fd6c9 = 0x0;
    *(uint64_t*)0x7fff001fd6c8 = v33848;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd6c7 = t839;
    *(uint8_t*)0x7fff001fd6c6 = t840;
    *(uint8_t*)0x7fff001fd6c5 = t841;
    *(uint8_t*)0x7fff001fd6c4 = t842;
    *(uint8_t*)0x7fff001fd6c3 = t843;
    *(uint8_t*)0x7fff001fd6c2 = t844;
    *(uint8_t*)0x7fff001fd6c1 = t845;
    *(uint64_t*)0x7fff001fd6c0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd6bf = 0x0;
    *(uint8_t*)0x7fff001fd6be = 0x0;
    *(uint8_t*)0x7fff001fd6bd = 0x0;
    *(uint8_t*)0x7fff001fd6bc = 0x1;
    *(uint8_t*)0x7fff001fd6bb = 0x80;
    *(uint8_t*)0x7fff001fd6ba = 0x18;
    *(uint8_t*)0x7fff001fd6b9 = 0x5f;
    *(uint64_t*)0x7fff001fd6b8 = v33879;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd6b7 = 0x3d;
    *(uint8_t*)0x7fff001fd6b6 = 0xba;
    *(uint8_t*)0x7fff001fd6b5 = 0xe1;
    *(uint8_t*)0x7fff001fd6b4 = 0x58;
    *(uint8_t*)0x7fff001fd6b3 = 0x2e;
    *(uint8_t*)0x7fff001fd6b2 = 0x83;
    *(uint8_t*)0x7fff001fd6b1 = 0x6;
    *(uint64_t*)0x7fff001fd6b0 = v33727;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd6af = 0x0;
    *(uint8_t*)0x7fff001fd6ae = 0x0;
    *(uint8_t*)0x7fff001fd6ad = 0x0;
    *(uint8_t*)0x7fff001fd6ac = 0x0;
    *(uint8_t*)0x7fff001fd6ab = 0x0;
    *(uint8_t*)0x7fff001fd6aa = 0x0;
    *(uint8_t*)0x7fff001fd6a9 = 0x0;
    *(uint64_t*)0x7fff001fd6a8 = v33773;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd6a7 = 0x81;
    *(uint8_t*)0x7fff001fd6a6 = 0xaf;
    *(uint8_t*)0x7fff001fd6a5 = 0x6d;
    *(uint8_t*)0x7fff001fd6a4 = 0xbf;
    *(uint8_t*)0x7fff001fd6a3 = 0x49;
    *(uint8_t*)0x7fff001fd6a2 = 0x21;
    *(uint8_t*)0x7fff001fd6a1 = 0x46;
    *(uint64_t*)0x7fff001fd6a0 = v33833;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd67f = 0x0;
    *(uint8_t*)0x7fff001fd67e = 0x0;
    *(uint8_t*)0x7fff001fd67d = 0x0;
    *(uint8_t*)0x7fff001fd67c = 0x1;
    *(uint8_t*)0x7fff001fd67b = 0x80;
    *(uint8_t*)0x7fff001fd67a = 0x3;
    *(uint8_t*)0x7fff001fd679 = 0x2c;
    *(uint64_t*)0x7fff001fd678 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd677 = 0x0;
    *(uint8_t*)0x7fff001fd676 = 0x0;
    *(uint8_t*)0x7fff001fd675 = 0x0;
    *(uint8_t*)0x7fff001fd674 = 0x1;
    *(uint8_t*)0x7fff001fd673 = 0x80;
    *(uint8_t*)0x7fff001fd672 = 0x3;
    *(uint8_t*)0x7fff001fd671 = 0x2b;
    *(uint64_t*)0x7fff001fd670 = v34131;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd66f = 0x0;
    *(uint8_t*)0x7fff001fd66e = 0x0;
    *(uint8_t*)0x7fff001fd66d = 0x0;
    *(uint8_t*)0x7fff001fd66c = 0x0;
    *(uint8_t*)0x7fff001fd66b = 0x0;
    *(uint8_t*)0x7fff001fd66a = 0x0;
    *(uint8_t*)0x7fff001fd669 = 0x0;
    *(uint64_t*)0x7fff001fd668 = v34116;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd667 = t839;
    *(uint8_t*)0x7fff001fd666 = t840;
    *(uint8_t*)0x7fff001fd665 = t841;
    *(uint8_t*)0x7fff001fd664 = t842;
    *(uint8_t*)0x7fff001fd663 = t843;
    *(uint8_t*)0x7fff001fd662 = t844;
    *(uint8_t*)0x7fff001fd661 = t845;
    *(uint64_t*)0x7fff001fd660 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd65f = 0x0;
    *(uint8_t*)0x7fff001fd65e = 0x0;
    *(uint8_t*)0x7fff001fd65d = 0x0;
    *(uint8_t*)0x7fff001fd65c = 0x1;
    *(uint8_t*)0x7fff001fd65b = 0x80;
    *(uint8_t*)0x7fff001fd65a = 0x18;
    *(uint8_t*)0x7fff001fd659 = 0x5f;
    *(uint64_t*)0x7fff001fd658 = v34147;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd657 = 0x3d;
    *(uint8_t*)0x7fff001fd656 = 0xba;
    *(uint8_t*)0x7fff001fd655 = 0xe1;
    *(uint8_t*)0x7fff001fd654 = 0x58;
    *(uint8_t*)0x7fff001fd653 = 0x2e;
    *(uint8_t*)0x7fff001fd652 = 0x83;
    *(uint8_t*)0x7fff001fd651 = 0x6;
    *(uint64_t*)0x7fff001fd650 = v33995;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd64f = 0x0;
    *(uint8_t*)0x7fff001fd64e = 0x0;
    *(uint8_t*)0x7fff001fd64d = 0x0;
    *(uint8_t*)0x7fff001fd64c = 0x0;
    *(uint8_t*)0x7fff001fd64b = 0x0;
    *(uint8_t*)0x7fff001fd64a = 0x0;
    *(uint8_t*)0x7fff001fd649 = 0x0;
    *(uint64_t*)0x7fff001fd648 = v34041;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd647 = 0x81;
    *(uint8_t*)0x7fff001fd646 = 0xaf;
    *(uint8_t*)0x7fff001fd645 = 0x6d;
    *(uint8_t*)0x7fff001fd644 = 0xbf;
    *(uint8_t*)0x7fff001fd643 = 0x49;
    *(uint8_t*)0x7fff001fd642 = 0x21;
    *(uint8_t*)0x7fff001fd641 = 0x46;
    *(uint64_t*)0x7fff001fd640 = v34101;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd61f = 0x0;
    *(uint8_t*)0x7fff001fd61e = 0x0;
    *(uint8_t*)0x7fff001fd61d = 0x0;
    *(uint8_t*)0x7fff001fd61c = 0x1;
    *(uint8_t*)0x7fff001fd61b = 0x80;
    *(uint8_t*)0x7fff001fd61a = 0x3;
    *(uint8_t*)0x7fff001fd619 = 0x2c;
    *(uint64_t*)0x7fff001fd618 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd617 = 0x0;
    *(uint8_t*)0x7fff001fd616 = 0x0;
    *(uint8_t*)0x7fff001fd615 = 0x0;
    *(uint8_t*)0x7fff001fd614 = 0x1;
    *(uint8_t*)0x7fff001fd613 = 0x80;
    *(uint8_t*)0x7fff001fd612 = 0x3;
    *(uint8_t*)0x7fff001fd611 = 0x2b;
    *(uint64_t*)0x7fff001fd610 = v34399;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd60f = 0x0;
    *(uint8_t*)0x7fff001fd60e = 0x0;
    *(uint8_t*)0x7fff001fd60d = 0x0;
    *(uint8_t*)0x7fff001fd60c = 0x0;
    *(uint8_t*)0x7fff001fd60b = 0x0;
    *(uint8_t*)0x7fff001fd60a = 0x0;
    *(uint8_t*)0x7fff001fd609 = 0x0;
    *(uint64_t*)0x7fff001fd608 = v34384;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd607 = t839;
    *(uint8_t*)0x7fff001fd606 = t840;
    *(uint8_t*)0x7fff001fd605 = t841;
    *(uint8_t*)0x7fff001fd604 = t842;
    *(uint8_t*)0x7fff001fd603 = t843;
    *(uint8_t*)0x7fff001fd602 = t844;
    *(uint8_t*)0x7fff001fd601 = t845;
    *(uint64_t*)0x7fff001fd600 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd5ff = 0x0;
    *(uint8_t*)0x7fff001fd5fe = 0x0;
    *(uint8_t*)0x7fff001fd5fd = 0x0;
    *(uint8_t*)0x7fff001fd5fc = 0x1;
    *(uint8_t*)0x7fff001fd5fb = 0x80;
    *(uint8_t*)0x7fff001fd5fa = 0x18;
    *(uint8_t*)0x7fff001fd5f9 = 0x5f;
    *(uint64_t*)0x7fff001fd5f8 = v34415;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd5f7 = 0x3d;
    *(uint8_t*)0x7fff001fd5f6 = 0xba;
    *(uint8_t*)0x7fff001fd5f5 = 0xe1;
    *(uint8_t*)0x7fff001fd5f4 = 0x58;
    *(uint8_t*)0x7fff001fd5f3 = 0x2e;
    *(uint8_t*)0x7fff001fd5f2 = 0x83;
    *(uint8_t*)0x7fff001fd5f1 = 0x6;
    *(uint64_t*)0x7fff001fd5f0 = v34263;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd5ef = 0x0;
    *(uint8_t*)0x7fff001fd5ee = 0x0;
    *(uint8_t*)0x7fff001fd5ed = 0x0;
    *(uint8_t*)0x7fff001fd5ec = 0x0;
    *(uint8_t*)0x7fff001fd5eb = 0x0;
    *(uint8_t*)0x7fff001fd5ea = 0x0;
    *(uint8_t*)0x7fff001fd5e9 = 0x0;
    *(uint64_t*)0x7fff001fd5e8 = v34309;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd5e7 = 0x81;
    *(uint8_t*)0x7fff001fd5e6 = 0xaf;
    *(uint8_t*)0x7fff001fd5e5 = 0x6d;
    *(uint8_t*)0x7fff001fd5e4 = 0xbf;
    *(uint8_t*)0x7fff001fd5e3 = 0x49;
    *(uint8_t*)0x7fff001fd5e2 = 0x21;
    *(uint8_t*)0x7fff001fd5e1 = 0x46;
    *(uint64_t*)0x7fff001fd5e0 = v34369;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd5bf = 0x0;
    *(uint8_t*)0x7fff001fd5be = 0x0;
    *(uint8_t*)0x7fff001fd5bd = 0x0;
    *(uint8_t*)0x7fff001fd5bc = 0x1;
    *(uint8_t*)0x7fff001fd5bb = 0x80;
    *(uint8_t*)0x7fff001fd5ba = 0x3;
    *(uint8_t*)0x7fff001fd5b9 = 0x2c;
    *(uint64_t*)0x7fff001fd5b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd5b7 = 0x0;
    *(uint8_t*)0x7fff001fd5b6 = 0x0;
    *(uint8_t*)0x7fff001fd5b5 = 0x0;
    *(uint8_t*)0x7fff001fd5b4 = 0x1;
    *(uint8_t*)0x7fff001fd5b3 = 0x80;
    *(uint8_t*)0x7fff001fd5b2 = 0x3;
    *(uint8_t*)0x7fff001fd5b1 = 0x2b;
    *(uint64_t*)0x7fff001fd5b0 = v34667;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd5af = 0x0;
    *(uint8_t*)0x7fff001fd5ae = 0x0;
    *(uint8_t*)0x7fff001fd5ad = 0x0;
    *(uint8_t*)0x7fff001fd5ac = 0x0;
    *(uint8_t*)0x7fff001fd5ab = 0x0;
    *(uint8_t*)0x7fff001fd5aa = 0x0;
    *(uint8_t*)0x7fff001fd5a9 = 0x0;
    *(uint64_t*)0x7fff001fd5a8 = v34652;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd5a7 = t839;
    *(uint8_t*)0x7fff001fd5a6 = t840;
    *(uint8_t*)0x7fff001fd5a5 = t841;
    *(uint8_t*)0x7fff001fd5a4 = t842;
    *(uint8_t*)0x7fff001fd5a3 = t843;
    *(uint8_t*)0x7fff001fd5a2 = t844;
    *(uint8_t*)0x7fff001fd5a1 = t845;
    *(uint64_t*)0x7fff001fd5a0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd59f = 0x0;
    *(uint8_t*)0x7fff001fd59e = 0x0;
    *(uint8_t*)0x7fff001fd59d = 0x0;
    *(uint8_t*)0x7fff001fd59c = 0x1;
    *(uint8_t*)0x7fff001fd59b = 0x80;
    *(uint8_t*)0x7fff001fd59a = 0x18;
    *(uint8_t*)0x7fff001fd599 = 0x5f;
    *(uint64_t*)0x7fff001fd598 = v34683;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd597 = 0x3d;
    *(uint8_t*)0x7fff001fd596 = 0xba;
    *(uint8_t*)0x7fff001fd595 = 0xe1;
    *(uint8_t*)0x7fff001fd594 = 0x58;
    *(uint8_t*)0x7fff001fd593 = 0x2e;
    *(uint8_t*)0x7fff001fd592 = 0x83;
    *(uint8_t*)0x7fff001fd591 = 0x6;
    *(uint64_t*)0x7fff001fd590 = v34531;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd58f = 0x0;
    *(uint8_t*)0x7fff001fd58e = 0x0;
    *(uint8_t*)0x7fff001fd58d = 0x0;
    *(uint8_t*)0x7fff001fd58c = 0x0;
    *(uint8_t*)0x7fff001fd58b = 0x0;
    *(uint8_t*)0x7fff001fd58a = 0x0;
    *(uint8_t*)0x7fff001fd589 = 0x0;
    *(uint64_t*)0x7fff001fd588 = v34577;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd587 = 0x81;
    *(uint8_t*)0x7fff001fd586 = 0xaf;
    *(uint8_t*)0x7fff001fd585 = 0x6d;
    *(uint8_t*)0x7fff001fd584 = 0xbf;
    *(uint8_t*)0x7fff001fd583 = 0x49;
    *(uint8_t*)0x7fff001fd582 = 0x21;
    *(uint8_t*)0x7fff001fd581 = 0x46;
    *(uint64_t*)0x7fff001fd580 = v34637;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd55f = 0x0;
    *(uint8_t*)0x7fff001fd55e = 0x0;
    *(uint8_t*)0x7fff001fd55d = 0x0;
    *(uint8_t*)0x7fff001fd55c = 0x1;
    *(uint8_t*)0x7fff001fd55b = 0x80;
    *(uint8_t*)0x7fff001fd55a = 0x3;
    *(uint8_t*)0x7fff001fd559 = 0x2c;
    *(uint64_t*)0x7fff001fd558 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd557 = 0x0;
    *(uint8_t*)0x7fff001fd556 = 0x0;
    *(uint8_t*)0x7fff001fd555 = 0x0;
    *(uint8_t*)0x7fff001fd554 = 0x1;
    *(uint8_t*)0x7fff001fd553 = 0x80;
    *(uint8_t*)0x7fff001fd552 = 0x3;
    *(uint8_t*)0x7fff001fd551 = 0x2b;
    *(uint64_t*)0x7fff001fd550 = v34935;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd54f = 0x0;
    *(uint8_t*)0x7fff001fd54e = 0x0;
    *(uint8_t*)0x7fff001fd54d = 0x0;
    *(uint8_t*)0x7fff001fd54c = 0x0;
    *(uint8_t*)0x7fff001fd54b = 0x0;
    *(uint8_t*)0x7fff001fd54a = 0x0;
    *(uint8_t*)0x7fff001fd549 = 0x0;
    *(uint64_t*)0x7fff001fd548 = v34920;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd547 = t839;
    *(uint8_t*)0x7fff001fd546 = t840;
    *(uint8_t*)0x7fff001fd545 = t841;
    *(uint8_t*)0x7fff001fd544 = t842;
    *(uint8_t*)0x7fff001fd543 = t843;
    *(uint8_t*)0x7fff001fd542 = t844;
    *(uint8_t*)0x7fff001fd541 = t845;
    *(uint64_t*)0x7fff001fd540 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd53f = 0x0;
    *(uint8_t*)0x7fff001fd53e = 0x0;
    *(uint8_t*)0x7fff001fd53d = 0x0;
    *(uint8_t*)0x7fff001fd53c = 0x1;
    *(uint8_t*)0x7fff001fd53b = 0x80;
    *(uint8_t*)0x7fff001fd53a = 0x18;
    *(uint8_t*)0x7fff001fd539 = 0x5f;
    *(uint64_t*)0x7fff001fd538 = v34951;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd537 = 0x3d;
    *(uint8_t*)0x7fff001fd536 = 0xba;
    *(uint8_t*)0x7fff001fd535 = 0xe1;
    *(uint8_t*)0x7fff001fd534 = 0x58;
    *(uint8_t*)0x7fff001fd533 = 0x2e;
    *(uint8_t*)0x7fff001fd532 = 0x83;
    *(uint8_t*)0x7fff001fd531 = 0x6;
    *(uint64_t*)0x7fff001fd530 = v34799;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd52f = 0x0;
    *(uint8_t*)0x7fff001fd52e = 0x0;
    *(uint8_t*)0x7fff001fd52d = 0x0;
    *(uint8_t*)0x7fff001fd52c = 0x0;
    *(uint8_t*)0x7fff001fd52b = 0x0;
    *(uint8_t*)0x7fff001fd52a = 0x0;
    *(uint8_t*)0x7fff001fd529 = 0x0;
    *(uint64_t*)0x7fff001fd528 = v34845;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd527 = 0x81;
    *(uint8_t*)0x7fff001fd526 = 0xaf;
    *(uint8_t*)0x7fff001fd525 = 0x6d;
    *(uint8_t*)0x7fff001fd524 = 0xbf;
    *(uint8_t*)0x7fff001fd523 = 0x49;
    *(uint8_t*)0x7fff001fd522 = 0x21;
    *(uint8_t*)0x7fff001fd521 = 0x46;
    *(uint64_t*)0x7fff001fd520 = v34905;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd4ff = 0x0;
    *(uint8_t*)0x7fff001fd4fe = 0x0;
    *(uint8_t*)0x7fff001fd4fd = 0x0;
    *(uint8_t*)0x7fff001fd4fc = 0x1;
    *(uint8_t*)0x7fff001fd4fb = 0x80;
    *(uint8_t*)0x7fff001fd4fa = 0x3;
    *(uint8_t*)0x7fff001fd4f9 = 0x2c;
    *(uint64_t*)0x7fff001fd4f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd4f7 = 0x0;
    *(uint8_t*)0x7fff001fd4f6 = 0x0;
    *(uint8_t*)0x7fff001fd4f5 = 0x0;
    *(uint8_t*)0x7fff001fd4f4 = 0x1;
    *(uint8_t*)0x7fff001fd4f3 = 0x80;
    *(uint8_t*)0x7fff001fd4f2 = 0x3;
    *(uint8_t*)0x7fff001fd4f1 = 0x2b;
    *(uint64_t*)0x7fff001fd4f0 = v35203;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd4ef = 0x0;
    *(uint8_t*)0x7fff001fd4ee = 0x0;
    *(uint8_t*)0x7fff001fd4ed = 0x0;
    *(uint8_t*)0x7fff001fd4ec = 0x0;
    *(uint8_t*)0x7fff001fd4eb = 0x0;
    *(uint8_t*)0x7fff001fd4ea = 0x0;
    *(uint8_t*)0x7fff001fd4e9 = 0x0;
    *(uint64_t*)0x7fff001fd4e8 = v35188;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd4e7 = t839;
    *(uint8_t*)0x7fff001fd4e6 = t840;
    *(uint8_t*)0x7fff001fd4e5 = t841;
    *(uint8_t*)0x7fff001fd4e4 = t842;
    *(uint8_t*)0x7fff001fd4e3 = t843;
    *(uint8_t*)0x7fff001fd4e2 = t844;
    *(uint8_t*)0x7fff001fd4e1 = t845;
    *(uint64_t*)0x7fff001fd4e0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd4df = 0x0;
    *(uint8_t*)0x7fff001fd4de = 0x0;
    *(uint8_t*)0x7fff001fd4dd = 0x0;
    *(uint8_t*)0x7fff001fd4dc = 0x1;
    *(uint8_t*)0x7fff001fd4db = 0x80;
    *(uint8_t*)0x7fff001fd4da = 0x18;
    *(uint8_t*)0x7fff001fd4d9 = 0x5f;
    *(uint64_t*)0x7fff001fd4d8 = v35219;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd4d7 = 0x3d;
    *(uint8_t*)0x7fff001fd4d6 = 0xba;
    *(uint8_t*)0x7fff001fd4d5 = 0xe1;
    *(uint8_t*)0x7fff001fd4d4 = 0x58;
    *(uint8_t*)0x7fff001fd4d3 = 0x2e;
    *(uint8_t*)0x7fff001fd4d2 = 0x83;
    *(uint8_t*)0x7fff001fd4d1 = 0x6;
    *(uint64_t*)0x7fff001fd4d0 = v35067;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd4cf = 0x0;
    *(uint8_t*)0x7fff001fd4ce = 0x0;
    *(uint8_t*)0x7fff001fd4cd = 0x0;
    *(uint8_t*)0x7fff001fd4cc = 0x0;
    *(uint8_t*)0x7fff001fd4cb = 0x0;
    *(uint8_t*)0x7fff001fd4ca = 0x0;
    *(uint8_t*)0x7fff001fd4c9 = 0x0;
    *(uint64_t*)0x7fff001fd4c8 = v35113;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd4c7 = 0x81;
    *(uint8_t*)0x7fff001fd4c6 = 0xaf;
    *(uint8_t*)0x7fff001fd4c5 = 0x6d;
    *(uint8_t*)0x7fff001fd4c4 = 0xbf;
    *(uint8_t*)0x7fff001fd4c3 = 0x49;
    *(uint8_t*)0x7fff001fd4c2 = 0x21;
    *(uint8_t*)0x7fff001fd4c1 = 0x46;
    *(uint64_t*)0x7fff001fd4c0 = v35173;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd49f = 0x0;
    *(uint8_t*)0x7fff001fd49e = 0x0;
    *(uint8_t*)0x7fff001fd49d = 0x0;
    *(uint8_t*)0x7fff001fd49c = 0x1;
    *(uint8_t*)0x7fff001fd49b = 0x80;
    *(uint8_t*)0x7fff001fd49a = 0x3;
    *(uint8_t*)0x7fff001fd499 = 0x2c;
    *(uint64_t*)0x7fff001fd498 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd497 = 0x0;
    *(uint8_t*)0x7fff001fd496 = 0x0;
    *(uint8_t*)0x7fff001fd495 = 0x0;
    *(uint8_t*)0x7fff001fd494 = 0x1;
    *(uint8_t*)0x7fff001fd493 = 0x80;
    *(uint8_t*)0x7fff001fd492 = 0x3;
    *(uint8_t*)0x7fff001fd491 = 0x2b;
    *(uint64_t*)0x7fff001fd490 = v35471;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd48f = 0x0;
    *(uint8_t*)0x7fff001fd48e = 0x0;
    *(uint8_t*)0x7fff001fd48d = 0x0;
    *(uint8_t*)0x7fff001fd48c = 0x0;
    *(uint8_t*)0x7fff001fd48b = 0x0;
    *(uint8_t*)0x7fff001fd48a = 0x0;
    *(uint8_t*)0x7fff001fd489 = 0x0;
    *(uint64_t*)0x7fff001fd488 = v35456;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd487 = t839;
    *(uint8_t*)0x7fff001fd486 = t840;
    *(uint8_t*)0x7fff001fd485 = t841;
    *(uint8_t*)0x7fff001fd484 = t842;
    *(uint8_t*)0x7fff001fd483 = t843;
    *(uint8_t*)0x7fff001fd482 = t844;
    *(uint8_t*)0x7fff001fd481 = t845;
    *(uint64_t*)0x7fff001fd480 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd47f = 0x0;
    *(uint8_t*)0x7fff001fd47e = 0x0;
    *(uint8_t*)0x7fff001fd47d = 0x0;
    *(uint8_t*)0x7fff001fd47c = 0x1;
    *(uint8_t*)0x7fff001fd47b = 0x80;
    *(uint8_t*)0x7fff001fd47a = 0x18;
    *(uint8_t*)0x7fff001fd479 = 0x5f;
    *(uint64_t*)0x7fff001fd478 = v35487;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd477 = 0x3d;
    *(uint8_t*)0x7fff001fd476 = 0xba;
    *(uint8_t*)0x7fff001fd475 = 0xe1;
    *(uint8_t*)0x7fff001fd474 = 0x58;
    *(uint8_t*)0x7fff001fd473 = 0x2e;
    *(uint8_t*)0x7fff001fd472 = 0x83;
    *(uint8_t*)0x7fff001fd471 = 0x6;
    *(uint64_t*)0x7fff001fd470 = v35335;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd46f = 0x0;
    *(uint8_t*)0x7fff001fd46e = 0x0;
    *(uint8_t*)0x7fff001fd46d = 0x0;
    *(uint8_t*)0x7fff001fd46c = 0x0;
    *(uint8_t*)0x7fff001fd46b = 0x0;
    *(uint8_t*)0x7fff001fd46a = 0x0;
    *(uint8_t*)0x7fff001fd469 = 0x0;
    *(uint64_t*)0x7fff001fd468 = v35381;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd467 = 0x81;
    *(uint8_t*)0x7fff001fd466 = 0xaf;
    *(uint8_t*)0x7fff001fd465 = 0x6d;
    *(uint8_t*)0x7fff001fd464 = 0xbf;
    *(uint8_t*)0x7fff001fd463 = 0x49;
    *(uint8_t*)0x7fff001fd462 = 0x21;
    *(uint8_t*)0x7fff001fd461 = 0x46;
    *(uint64_t*)0x7fff001fd460 = v35441;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd43f = 0x0;
    *(uint8_t*)0x7fff001fd43e = 0x0;
    *(uint8_t*)0x7fff001fd43d = 0x0;
    *(uint8_t*)0x7fff001fd43c = 0x1;
    *(uint8_t*)0x7fff001fd43b = 0x80;
    *(uint8_t*)0x7fff001fd43a = 0x3;
    *(uint8_t*)0x7fff001fd439 = 0x2c;
    *(uint64_t*)0x7fff001fd438 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd437 = 0x0;
    *(uint8_t*)0x7fff001fd436 = 0x0;
    *(uint8_t*)0x7fff001fd435 = 0x0;
    *(uint8_t*)0x7fff001fd434 = 0x1;
    *(uint8_t*)0x7fff001fd433 = 0x80;
    *(uint8_t*)0x7fff001fd432 = 0x3;
    *(uint8_t*)0x7fff001fd431 = 0x2b;
    *(uint64_t*)0x7fff001fd430 = v35739;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd42f = 0x0;
    *(uint8_t*)0x7fff001fd42e = 0x0;
    *(uint8_t*)0x7fff001fd42d = 0x0;
    *(uint8_t*)0x7fff001fd42c = 0x0;
    *(uint8_t*)0x7fff001fd42b = 0x0;
    *(uint8_t*)0x7fff001fd42a = 0x0;
    *(uint8_t*)0x7fff001fd429 = 0x0;
    *(uint64_t*)0x7fff001fd428 = v35724;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd427 = t839;
    *(uint8_t*)0x7fff001fd426 = t840;
    *(uint8_t*)0x7fff001fd425 = t841;
    *(uint8_t*)0x7fff001fd424 = t842;
    *(uint8_t*)0x7fff001fd423 = t843;
    *(uint8_t*)0x7fff001fd422 = t844;
    *(uint8_t*)0x7fff001fd421 = t845;
    *(uint64_t*)0x7fff001fd420 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd41f = 0x0;
    *(uint8_t*)0x7fff001fd41e = 0x0;
    *(uint8_t*)0x7fff001fd41d = 0x0;
    *(uint8_t*)0x7fff001fd41c = 0x1;
    *(uint8_t*)0x7fff001fd41b = 0x80;
    *(uint8_t*)0x7fff001fd41a = 0x18;
    *(uint8_t*)0x7fff001fd419 = 0x5f;
    *(uint64_t*)0x7fff001fd418 = v35755;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd417 = 0x3d;
    *(uint8_t*)0x7fff001fd416 = 0xba;
    *(uint8_t*)0x7fff001fd415 = 0xe1;
    *(uint8_t*)0x7fff001fd414 = 0x58;
    *(uint8_t*)0x7fff001fd413 = 0x2e;
    *(uint8_t*)0x7fff001fd412 = 0x83;
    *(uint8_t*)0x7fff001fd411 = 0x6;
    *(uint64_t*)0x7fff001fd410 = v35603;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd40f = 0x0;
    *(uint8_t*)0x7fff001fd40e = 0x0;
    *(uint8_t*)0x7fff001fd40d = 0x0;
    *(uint8_t*)0x7fff001fd40c = 0x0;
    *(uint8_t*)0x7fff001fd40b = 0x0;
    *(uint8_t*)0x7fff001fd40a = 0x0;
    *(uint8_t*)0x7fff001fd409 = 0x0;
    *(uint64_t*)0x7fff001fd408 = v35649;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd407 = 0x81;
    *(uint8_t*)0x7fff001fd406 = 0xaf;
    *(uint8_t*)0x7fff001fd405 = 0x6d;
    *(uint8_t*)0x7fff001fd404 = 0xbf;
    *(uint8_t*)0x7fff001fd403 = 0x49;
    *(uint8_t*)0x7fff001fd402 = 0x21;
    *(uint8_t*)0x7fff001fd401 = 0x46;
    *(uint64_t*)0x7fff001fd400 = v35709;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd3df = 0x0;
    *(uint8_t*)0x7fff001fd3de = 0x0;
    *(uint8_t*)0x7fff001fd3dd = 0x0;
    *(uint8_t*)0x7fff001fd3dc = 0x1;
    *(uint8_t*)0x7fff001fd3db = 0x80;
    *(uint8_t*)0x7fff001fd3da = 0x3;
    *(uint8_t*)0x7fff001fd3d9 = 0x2c;
    *(uint64_t*)0x7fff001fd3d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd3d7 = 0x0;
    *(uint8_t*)0x7fff001fd3d6 = 0x0;
    *(uint8_t*)0x7fff001fd3d5 = 0x0;
    *(uint8_t*)0x7fff001fd3d4 = 0x1;
    *(uint8_t*)0x7fff001fd3d3 = 0x80;
    *(uint8_t*)0x7fff001fd3d2 = 0x3;
    *(uint8_t*)0x7fff001fd3d1 = 0x2b;
    *(uint64_t*)0x7fff001fd3d0 = v36007;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd3cf = 0x0;
    *(uint8_t*)0x7fff001fd3ce = 0x0;
    *(uint8_t*)0x7fff001fd3cd = 0x0;
    *(uint8_t*)0x7fff001fd3cc = 0x0;
    *(uint8_t*)0x7fff001fd3cb = 0x0;
    *(uint8_t*)0x7fff001fd3ca = 0x0;
    *(uint8_t*)0x7fff001fd3c9 = 0x0;
    *(uint64_t*)0x7fff001fd3c8 = v35992;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd3c7 = t839;
    *(uint8_t*)0x7fff001fd3c6 = t840;
    *(uint8_t*)0x7fff001fd3c5 = t841;
    *(uint8_t*)0x7fff001fd3c4 = t842;
    *(uint8_t*)0x7fff001fd3c3 = t843;
    *(uint8_t*)0x7fff001fd3c2 = t844;
    *(uint8_t*)0x7fff001fd3c1 = t845;
    *(uint64_t*)0x7fff001fd3c0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd3bf = 0x0;
    *(uint8_t*)0x7fff001fd3be = 0x0;
    *(uint8_t*)0x7fff001fd3bd = 0x0;
    *(uint8_t*)0x7fff001fd3bc = 0x1;
    *(uint8_t*)0x7fff001fd3bb = 0x80;
    *(uint8_t*)0x7fff001fd3ba = 0x18;
    *(uint8_t*)0x7fff001fd3b9 = 0x5f;
    *(uint64_t*)0x7fff001fd3b8 = v36023;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd3b7 = 0x3d;
    *(uint8_t*)0x7fff001fd3b6 = 0xba;
    *(uint8_t*)0x7fff001fd3b5 = 0xe1;
    *(uint8_t*)0x7fff001fd3b4 = 0x58;
    *(uint8_t*)0x7fff001fd3b3 = 0x2e;
    *(uint8_t*)0x7fff001fd3b2 = 0x83;
    *(uint8_t*)0x7fff001fd3b1 = 0x6;
    *(uint64_t*)0x7fff001fd3b0 = v35871;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd3af = 0x0;
    *(uint8_t*)0x7fff001fd3ae = 0x0;
    *(uint8_t*)0x7fff001fd3ad = 0x0;
    *(uint8_t*)0x7fff001fd3ac = 0x0;
    *(uint8_t*)0x7fff001fd3ab = 0x0;
    *(uint8_t*)0x7fff001fd3aa = 0x0;
    *(uint8_t*)0x7fff001fd3a9 = 0x0;
    *(uint64_t*)0x7fff001fd3a8 = v35917;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd3a7 = 0x81;
    *(uint8_t*)0x7fff001fd3a6 = 0xaf;
    *(uint8_t*)0x7fff001fd3a5 = 0x6d;
    *(uint8_t*)0x7fff001fd3a4 = 0xbf;
    *(uint8_t*)0x7fff001fd3a3 = 0x49;
    *(uint8_t*)0x7fff001fd3a2 = 0x21;
    *(uint8_t*)0x7fff001fd3a1 = 0x46;
    *(uint64_t*)0x7fff001fd3a0 = v35977;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd37f = 0x0;
    *(uint8_t*)0x7fff001fd37e = 0x0;
    *(uint8_t*)0x7fff001fd37d = 0x0;
    *(uint8_t*)0x7fff001fd37c = 0x1;
    *(uint8_t*)0x7fff001fd37b = 0x80;
    *(uint8_t*)0x7fff001fd37a = 0x3;
    *(uint8_t*)0x7fff001fd379 = 0x2c;
    *(uint64_t*)0x7fff001fd378 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd377 = 0x0;
    *(uint8_t*)0x7fff001fd376 = 0x0;
    *(uint8_t*)0x7fff001fd375 = 0x0;
    *(uint8_t*)0x7fff001fd374 = 0x1;
    *(uint8_t*)0x7fff001fd373 = 0x80;
    *(uint8_t*)0x7fff001fd372 = 0x3;
    *(uint8_t*)0x7fff001fd371 = 0x2b;
    *(uint64_t*)0x7fff001fd370 = v36275;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd36f = 0x0;
    *(uint8_t*)0x7fff001fd36e = 0x0;
    *(uint8_t*)0x7fff001fd36d = 0x0;
    *(uint8_t*)0x7fff001fd36c = 0x0;
    *(uint8_t*)0x7fff001fd36b = 0x0;
    *(uint8_t*)0x7fff001fd36a = 0x0;
    *(uint8_t*)0x7fff001fd369 = 0x0;
    *(uint64_t*)0x7fff001fd368 = v36260;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd367 = t839;
    *(uint8_t*)0x7fff001fd366 = t840;
    *(uint8_t*)0x7fff001fd365 = t841;
    *(uint8_t*)0x7fff001fd364 = t842;
    *(uint8_t*)0x7fff001fd363 = t843;
    *(uint8_t*)0x7fff001fd362 = t844;
    *(uint8_t*)0x7fff001fd361 = t845;
    *(uint64_t*)0x7fff001fd360 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd35f = 0x0;
    *(uint8_t*)0x7fff001fd35e = 0x0;
    *(uint8_t*)0x7fff001fd35d = 0x0;
    *(uint8_t*)0x7fff001fd35c = 0x1;
    *(uint8_t*)0x7fff001fd35b = 0x80;
    *(uint8_t*)0x7fff001fd35a = 0x18;
    *(uint8_t*)0x7fff001fd359 = 0x5f;
    *(uint64_t*)0x7fff001fd358 = v36291;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd357 = 0x3d;
    *(uint8_t*)0x7fff001fd356 = 0xba;
    *(uint8_t*)0x7fff001fd355 = 0xe1;
    *(uint8_t*)0x7fff001fd354 = 0x58;
    *(uint8_t*)0x7fff001fd353 = 0x2e;
    *(uint8_t*)0x7fff001fd352 = 0x83;
    *(uint8_t*)0x7fff001fd351 = 0x6;
    *(uint64_t*)0x7fff001fd350 = v36139;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd34f = 0x0;
    *(uint8_t*)0x7fff001fd34e = 0x0;
    *(uint8_t*)0x7fff001fd34d = 0x0;
    *(uint8_t*)0x7fff001fd34c = 0x0;
    *(uint8_t*)0x7fff001fd34b = 0x0;
    *(uint8_t*)0x7fff001fd34a = 0x0;
    *(uint8_t*)0x7fff001fd349 = 0x0;
    *(uint64_t*)0x7fff001fd348 = v36185;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd347 = 0x81;
    *(uint8_t*)0x7fff001fd346 = 0xaf;
    *(uint8_t*)0x7fff001fd345 = 0x6d;
    *(uint8_t*)0x7fff001fd344 = 0xbf;
    *(uint8_t*)0x7fff001fd343 = 0x49;
    *(uint8_t*)0x7fff001fd342 = 0x21;
    *(uint8_t*)0x7fff001fd341 = 0x46;
    *(uint64_t*)0x7fff001fd340 = v36245;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd31f = 0x0;
    *(uint8_t*)0x7fff001fd31e = 0x0;
    *(uint8_t*)0x7fff001fd31d = 0x0;
    *(uint8_t*)0x7fff001fd31c = 0x1;
    *(uint8_t*)0x7fff001fd31b = 0x80;
    *(uint8_t*)0x7fff001fd31a = 0x3;
    *(uint8_t*)0x7fff001fd319 = 0x2c;
    *(uint64_t*)0x7fff001fd318 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd317 = 0x0;
    *(uint8_t*)0x7fff001fd316 = 0x0;
    *(uint8_t*)0x7fff001fd315 = 0x0;
    *(uint8_t*)0x7fff001fd314 = 0x1;
    *(uint8_t*)0x7fff001fd313 = 0x80;
    *(uint8_t*)0x7fff001fd312 = 0x3;
    *(uint8_t*)0x7fff001fd311 = 0x2b;
    *(uint64_t*)0x7fff001fd310 = v36543;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd30f = 0x0;
    *(uint8_t*)0x7fff001fd30e = 0x0;
    *(uint8_t*)0x7fff001fd30d = 0x0;
    *(uint8_t*)0x7fff001fd30c = 0x0;
    *(uint8_t*)0x7fff001fd30b = 0x0;
    *(uint8_t*)0x7fff001fd30a = 0x0;
    *(uint8_t*)0x7fff001fd309 = 0x0;
    *(uint64_t*)0x7fff001fd308 = v36528;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd307 = t839;
    *(uint8_t*)0x7fff001fd306 = t840;
    *(uint8_t*)0x7fff001fd305 = t841;
    *(uint8_t*)0x7fff001fd304 = t842;
    *(uint8_t*)0x7fff001fd303 = t843;
    *(uint8_t*)0x7fff001fd302 = t844;
    *(uint8_t*)0x7fff001fd301 = t845;
    *(uint64_t*)0x7fff001fd300 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd2ff = 0x0;
    *(uint8_t*)0x7fff001fd2fe = 0x0;
    *(uint8_t*)0x7fff001fd2fd = 0x0;
    *(uint8_t*)0x7fff001fd2fc = 0x1;
    *(uint8_t*)0x7fff001fd2fb = 0x80;
    *(uint8_t*)0x7fff001fd2fa = 0x18;
    *(uint8_t*)0x7fff001fd2f9 = 0x5f;
    *(uint64_t*)0x7fff001fd2f8 = v36559;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd2f7 = 0x3d;
    *(uint8_t*)0x7fff001fd2f6 = 0xba;
    *(uint8_t*)0x7fff001fd2f5 = 0xe1;
    *(uint8_t*)0x7fff001fd2f4 = 0x58;
    *(uint8_t*)0x7fff001fd2f3 = 0x2e;
    *(uint8_t*)0x7fff001fd2f2 = 0x83;
    *(uint8_t*)0x7fff001fd2f1 = 0x6;
    *(uint64_t*)0x7fff001fd2f0 = v36407;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd2ef = 0x0;
    *(uint8_t*)0x7fff001fd2ee = 0x0;
    *(uint8_t*)0x7fff001fd2ed = 0x0;
    *(uint8_t*)0x7fff001fd2ec = 0x0;
    *(uint8_t*)0x7fff001fd2eb = 0x0;
    *(uint8_t*)0x7fff001fd2ea = 0x0;
    *(uint8_t*)0x7fff001fd2e9 = 0x0;
    *(uint64_t*)0x7fff001fd2e8 = v36453;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd2e7 = 0x81;
    *(uint8_t*)0x7fff001fd2e6 = 0xaf;
    *(uint8_t*)0x7fff001fd2e5 = 0x6d;
    *(uint8_t*)0x7fff001fd2e4 = 0xbf;
    *(uint8_t*)0x7fff001fd2e3 = 0x49;
    *(uint8_t*)0x7fff001fd2e2 = 0x21;
    *(uint8_t*)0x7fff001fd2e1 = 0x46;
    *(uint64_t*)0x7fff001fd2e0 = v36513;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd2bf = 0x0;
    *(uint8_t*)0x7fff001fd2be = 0x0;
    *(uint8_t*)0x7fff001fd2bd = 0x0;
    *(uint8_t*)0x7fff001fd2bc = 0x1;
    *(uint8_t*)0x7fff001fd2bb = 0x80;
    *(uint8_t*)0x7fff001fd2ba = 0x3;
    *(uint8_t*)0x7fff001fd2b9 = 0x2c;
    *(uint64_t*)0x7fff001fd2b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd2b7 = 0x0;
    *(uint8_t*)0x7fff001fd2b6 = 0x0;
    *(uint8_t*)0x7fff001fd2b5 = 0x0;
    *(uint8_t*)0x7fff001fd2b4 = 0x1;
    *(uint8_t*)0x7fff001fd2b3 = 0x80;
    *(uint8_t*)0x7fff001fd2b2 = 0x3;
    *(uint8_t*)0x7fff001fd2b1 = 0x2b;
    *(uint64_t*)0x7fff001fd2b0 = v36811;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd2af = 0x0;
    *(uint8_t*)0x7fff001fd2ae = 0x0;
    *(uint8_t*)0x7fff001fd2ad = 0x0;
    *(uint8_t*)0x7fff001fd2ac = 0x0;
    *(uint8_t*)0x7fff001fd2ab = 0x0;
    *(uint8_t*)0x7fff001fd2aa = 0x0;
    *(uint8_t*)0x7fff001fd2a9 = 0x0;
    *(uint64_t*)0x7fff001fd2a8 = v36796;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd2a7 = t839;
    *(uint8_t*)0x7fff001fd2a6 = t840;
    *(uint8_t*)0x7fff001fd2a5 = t841;
    *(uint8_t*)0x7fff001fd2a4 = t842;
    *(uint8_t*)0x7fff001fd2a3 = t843;
    *(uint8_t*)0x7fff001fd2a2 = t844;
    *(uint8_t*)0x7fff001fd2a1 = t845;
    *(uint64_t*)0x7fff001fd2a0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd29f = 0x0;
    *(uint8_t*)0x7fff001fd29e = 0x0;
    *(uint8_t*)0x7fff001fd29d = 0x0;
    *(uint8_t*)0x7fff001fd29c = 0x1;
    *(uint8_t*)0x7fff001fd29b = 0x80;
    *(uint8_t*)0x7fff001fd29a = 0x18;
    *(uint8_t*)0x7fff001fd299 = 0x5f;
    *(uint64_t*)0x7fff001fd298 = v36827;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd297 = 0x3d;
    *(uint8_t*)0x7fff001fd296 = 0xba;
    *(uint8_t*)0x7fff001fd295 = 0xe1;
    *(uint8_t*)0x7fff001fd294 = 0x58;
    *(uint8_t*)0x7fff001fd293 = 0x2e;
    *(uint8_t*)0x7fff001fd292 = 0x83;
    *(uint8_t*)0x7fff001fd291 = 0x6;
    *(uint64_t*)0x7fff001fd290 = v36675;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd28f = 0x0;
    *(uint8_t*)0x7fff001fd28e = 0x0;
    *(uint8_t*)0x7fff001fd28d = 0x0;
    *(uint8_t*)0x7fff001fd28c = 0x0;
    *(uint8_t*)0x7fff001fd28b = 0x0;
    *(uint8_t*)0x7fff001fd28a = 0x0;
    *(uint8_t*)0x7fff001fd289 = 0x0;
    *(uint64_t*)0x7fff001fd288 = v36721;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd287 = 0x81;
    *(uint8_t*)0x7fff001fd286 = 0xaf;
    *(uint8_t*)0x7fff001fd285 = 0x6d;
    *(uint8_t*)0x7fff001fd284 = 0xbf;
    *(uint8_t*)0x7fff001fd283 = 0x49;
    *(uint8_t*)0x7fff001fd282 = 0x21;
    *(uint8_t*)0x7fff001fd281 = 0x46;
    *(uint64_t*)0x7fff001fd280 = v36781;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd25f = 0x0;
    *(uint8_t*)0x7fff001fd25e = 0x0;
    *(uint8_t*)0x7fff001fd25d = 0x0;
    *(uint8_t*)0x7fff001fd25c = 0x1;
    *(uint8_t*)0x7fff001fd25b = 0x80;
    *(uint8_t*)0x7fff001fd25a = 0x3;
    *(uint8_t*)0x7fff001fd259 = 0x2c;
    *(uint64_t*)0x7fff001fd258 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd257 = 0x0;
    *(uint8_t*)0x7fff001fd256 = 0x0;
    *(uint8_t*)0x7fff001fd255 = 0x0;
    *(uint8_t*)0x7fff001fd254 = 0x1;
    *(uint8_t*)0x7fff001fd253 = 0x80;
    *(uint8_t*)0x7fff001fd252 = 0x3;
    *(uint8_t*)0x7fff001fd251 = 0x2b;
    *(uint64_t*)0x7fff001fd250 = v37079;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd24f = 0x0;
    *(uint8_t*)0x7fff001fd24e = 0x0;
    *(uint8_t*)0x7fff001fd24d = 0x0;
    *(uint8_t*)0x7fff001fd24c = 0x0;
    *(uint8_t*)0x7fff001fd24b = 0x0;
    *(uint8_t*)0x7fff001fd24a = 0x0;
    *(uint8_t*)0x7fff001fd249 = 0x0;
    *(uint64_t*)0x7fff001fd248 = v37064;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd247 = t839;
    *(uint8_t*)0x7fff001fd246 = t840;
    *(uint8_t*)0x7fff001fd245 = t841;
    *(uint8_t*)0x7fff001fd244 = t842;
    *(uint8_t*)0x7fff001fd243 = t843;
    *(uint8_t*)0x7fff001fd242 = t844;
    *(uint8_t*)0x7fff001fd241 = t845;
    *(uint64_t*)0x7fff001fd240 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd23f = 0x0;
    *(uint8_t*)0x7fff001fd23e = 0x0;
    *(uint8_t*)0x7fff001fd23d = 0x0;
    *(uint8_t*)0x7fff001fd23c = 0x1;
    *(uint8_t*)0x7fff001fd23b = 0x80;
    *(uint8_t*)0x7fff001fd23a = 0x18;
    *(uint8_t*)0x7fff001fd239 = 0x5f;
    *(uint64_t*)0x7fff001fd238 = v37095;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd237 = 0x3d;
    *(uint8_t*)0x7fff001fd236 = 0xba;
    *(uint8_t*)0x7fff001fd235 = 0xe1;
    *(uint8_t*)0x7fff001fd234 = 0x58;
    *(uint8_t*)0x7fff001fd233 = 0x2e;
    *(uint8_t*)0x7fff001fd232 = 0x83;
    *(uint8_t*)0x7fff001fd231 = 0x6;
    *(uint64_t*)0x7fff001fd230 = v36943;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd22f = 0x0;
    *(uint8_t*)0x7fff001fd22e = 0x0;
    *(uint8_t*)0x7fff001fd22d = 0x0;
    *(uint8_t*)0x7fff001fd22c = 0x0;
    *(uint8_t*)0x7fff001fd22b = 0x0;
    *(uint8_t*)0x7fff001fd22a = 0x0;
    *(uint8_t*)0x7fff001fd229 = 0x0;
    *(uint64_t*)0x7fff001fd228 = v36989;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd227 = 0x81;
    *(uint8_t*)0x7fff001fd226 = 0xaf;
    *(uint8_t*)0x7fff001fd225 = 0x6d;
    *(uint8_t*)0x7fff001fd224 = 0xbf;
    *(uint8_t*)0x7fff001fd223 = 0x49;
    *(uint8_t*)0x7fff001fd222 = 0x21;
    *(uint8_t*)0x7fff001fd221 = 0x46;
    *(uint64_t*)0x7fff001fd220 = v37049;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd1ff = 0x0;
    *(uint8_t*)0x7fff001fd1fe = 0x0;
    *(uint8_t*)0x7fff001fd1fd = 0x0;
    *(uint8_t*)0x7fff001fd1fc = 0x1;
    *(uint8_t*)0x7fff001fd1fb = 0x80;
    *(uint8_t*)0x7fff001fd1fa = 0x3;
    *(uint8_t*)0x7fff001fd1f9 = 0x2c;
    *(uint64_t*)0x7fff001fd1f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd1f7 = 0x0;
    *(uint8_t*)0x7fff001fd1f6 = 0x0;
    *(uint8_t*)0x7fff001fd1f5 = 0x0;
    *(uint8_t*)0x7fff001fd1f4 = 0x1;
    *(uint8_t*)0x7fff001fd1f3 = 0x80;
    *(uint8_t*)0x7fff001fd1f2 = 0x3;
    *(uint8_t*)0x7fff001fd1f1 = 0x2b;
    *(uint64_t*)0x7fff001fd1f0 = v37347;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd1ef = 0x0;
    *(uint8_t*)0x7fff001fd1ee = 0x0;
    *(uint8_t*)0x7fff001fd1ed = 0x0;
    *(uint8_t*)0x7fff001fd1ec = 0x0;
    *(uint8_t*)0x7fff001fd1eb = 0x0;
    *(uint8_t*)0x7fff001fd1ea = 0x0;
    *(uint8_t*)0x7fff001fd1e9 = 0x0;
    *(uint64_t*)0x7fff001fd1e8 = v37332;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd1e7 = t839;
    *(uint8_t*)0x7fff001fd1e6 = t840;
    *(uint8_t*)0x7fff001fd1e5 = t841;
    *(uint8_t*)0x7fff001fd1e4 = t842;
    *(uint8_t*)0x7fff001fd1e3 = t843;
    *(uint8_t*)0x7fff001fd1e2 = t844;
    *(uint8_t*)0x7fff001fd1e1 = t845;
    *(uint64_t*)0x7fff001fd1e0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd1df = 0x0;
    *(uint8_t*)0x7fff001fd1de = 0x0;
    *(uint8_t*)0x7fff001fd1dd = 0x0;
    *(uint8_t*)0x7fff001fd1dc = 0x1;
    *(uint8_t*)0x7fff001fd1db = 0x80;
    *(uint8_t*)0x7fff001fd1da = 0x18;
    *(uint8_t*)0x7fff001fd1d9 = 0x5f;
    *(uint64_t*)0x7fff001fd1d8 = v37363;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd1d7 = 0x3d;
    *(uint8_t*)0x7fff001fd1d6 = 0xba;
    *(uint8_t*)0x7fff001fd1d5 = 0xe1;
    *(uint8_t*)0x7fff001fd1d4 = 0x58;
    *(uint8_t*)0x7fff001fd1d3 = 0x2e;
    *(uint8_t*)0x7fff001fd1d2 = 0x83;
    *(uint8_t*)0x7fff001fd1d1 = 0x6;
    *(uint64_t*)0x7fff001fd1d0 = v37211;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd1cf = 0x0;
    *(uint8_t*)0x7fff001fd1ce = 0x0;
    *(uint8_t*)0x7fff001fd1cd = 0x0;
    *(uint8_t*)0x7fff001fd1cc = 0x0;
    *(uint8_t*)0x7fff001fd1cb = 0x0;
    *(uint8_t*)0x7fff001fd1ca = 0x0;
    *(uint8_t*)0x7fff001fd1c9 = 0x0;
    *(uint64_t*)0x7fff001fd1c8 = v37257;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd1c7 = 0x81;
    *(uint8_t*)0x7fff001fd1c6 = 0xaf;
    *(uint8_t*)0x7fff001fd1c5 = 0x6d;
    *(uint8_t*)0x7fff001fd1c4 = 0xbf;
    *(uint8_t*)0x7fff001fd1c3 = 0x49;
    *(uint8_t*)0x7fff001fd1c2 = 0x21;
    *(uint8_t*)0x7fff001fd1c1 = 0x46;
    *(uint64_t*)0x7fff001fd1c0 = v37317;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd19f = 0x0;
    *(uint8_t*)0x7fff001fd19e = 0x0;
    *(uint8_t*)0x7fff001fd19d = 0x0;
    *(uint8_t*)0x7fff001fd19c = 0x1;
    *(uint8_t*)0x7fff001fd19b = 0x80;
    *(uint8_t*)0x7fff001fd19a = 0x3;
    *(uint8_t*)0x7fff001fd199 = 0x2c;
    *(uint64_t*)0x7fff001fd198 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd197 = 0x0;
    *(uint8_t*)0x7fff001fd196 = 0x0;
    *(uint8_t*)0x7fff001fd195 = 0x0;
    *(uint8_t*)0x7fff001fd194 = 0x1;
    *(uint8_t*)0x7fff001fd193 = 0x80;
    *(uint8_t*)0x7fff001fd192 = 0x3;
    *(uint8_t*)0x7fff001fd191 = 0x2b;
    *(uint64_t*)0x7fff001fd190 = v37615;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd18f = 0x0;
    *(uint8_t*)0x7fff001fd18e = 0x0;
    *(uint8_t*)0x7fff001fd18d = 0x0;
    *(uint8_t*)0x7fff001fd18c = 0x0;
    *(uint8_t*)0x7fff001fd18b = 0x0;
    *(uint8_t*)0x7fff001fd18a = 0x0;
    *(uint8_t*)0x7fff001fd189 = 0x0;
    *(uint64_t*)0x7fff001fd188 = v37600;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd187 = t839;
    *(uint8_t*)0x7fff001fd186 = t840;
    *(uint8_t*)0x7fff001fd185 = t841;
    *(uint8_t*)0x7fff001fd184 = t842;
    *(uint8_t*)0x7fff001fd183 = t843;
    *(uint8_t*)0x7fff001fd182 = t844;
    *(uint8_t*)0x7fff001fd181 = t845;
    *(uint64_t*)0x7fff001fd180 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd17f = 0x0;
    *(uint8_t*)0x7fff001fd17e = 0x0;
    *(uint8_t*)0x7fff001fd17d = 0x0;
    *(uint8_t*)0x7fff001fd17c = 0x1;
    *(uint8_t*)0x7fff001fd17b = 0x80;
    *(uint8_t*)0x7fff001fd17a = 0x18;
    *(uint8_t*)0x7fff001fd179 = 0x5f;
    *(uint64_t*)0x7fff001fd178 = v37631;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd177 = 0x3d;
    *(uint8_t*)0x7fff001fd176 = 0xba;
    *(uint8_t*)0x7fff001fd175 = 0xe1;
    *(uint8_t*)0x7fff001fd174 = 0x58;
    *(uint8_t*)0x7fff001fd173 = 0x2e;
    *(uint8_t*)0x7fff001fd172 = 0x83;
    *(uint8_t*)0x7fff001fd171 = 0x6;
    *(uint64_t*)0x7fff001fd170 = v37479;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd16f = 0x0;
    *(uint8_t*)0x7fff001fd16e = 0x0;
    *(uint8_t*)0x7fff001fd16d = 0x0;
    *(uint8_t*)0x7fff001fd16c = 0x0;
    *(uint8_t*)0x7fff001fd16b = 0x0;
    *(uint8_t*)0x7fff001fd16a = 0x0;
    *(uint8_t*)0x7fff001fd169 = 0x0;
    *(uint64_t*)0x7fff001fd168 = v37525;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd167 = 0x81;
    *(uint8_t*)0x7fff001fd166 = 0xaf;
    *(uint8_t*)0x7fff001fd165 = 0x6d;
    *(uint8_t*)0x7fff001fd164 = 0xbf;
    *(uint8_t*)0x7fff001fd163 = 0x49;
    *(uint8_t*)0x7fff001fd162 = 0x21;
    *(uint8_t*)0x7fff001fd161 = 0x46;
    *(uint64_t*)0x7fff001fd160 = v37585;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd13f = 0x0;
    *(uint8_t*)0x7fff001fd13e = 0x0;
    *(uint8_t*)0x7fff001fd13d = 0x0;
    *(uint8_t*)0x7fff001fd13c = 0x1;
    *(uint8_t*)0x7fff001fd13b = 0x80;
    *(uint8_t*)0x7fff001fd13a = 0x3;
    *(uint8_t*)0x7fff001fd139 = 0x2c;
    *(uint64_t*)0x7fff001fd138 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd137 = 0x0;
    *(uint8_t*)0x7fff001fd136 = 0x0;
    *(uint8_t*)0x7fff001fd135 = 0x0;
    *(uint8_t*)0x7fff001fd134 = 0x1;
    *(uint8_t*)0x7fff001fd133 = 0x80;
    *(uint8_t*)0x7fff001fd132 = 0x3;
    *(uint8_t*)0x7fff001fd131 = 0x2b;
    *(uint64_t*)0x7fff001fd130 = v37883;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd12f = 0x0;
    *(uint8_t*)0x7fff001fd12e = 0x0;
    *(uint8_t*)0x7fff001fd12d = 0x0;
    *(uint8_t*)0x7fff001fd12c = 0x0;
    *(uint8_t*)0x7fff001fd12b = 0x0;
    *(uint8_t*)0x7fff001fd12a = 0x0;
    *(uint8_t*)0x7fff001fd129 = 0x0;
    *(uint64_t*)0x7fff001fd128 = v37868;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd127 = t839;
    *(uint8_t*)0x7fff001fd126 = t840;
    *(uint8_t*)0x7fff001fd125 = t841;
    *(uint8_t*)0x7fff001fd124 = t842;
    *(uint8_t*)0x7fff001fd123 = t843;
    *(uint8_t*)0x7fff001fd122 = t844;
    *(uint8_t*)0x7fff001fd121 = t845;
    *(uint64_t*)0x7fff001fd120 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd11f = 0x0;
    *(uint8_t*)0x7fff001fd11e = 0x0;
    *(uint8_t*)0x7fff001fd11d = 0x0;
    *(uint8_t*)0x7fff001fd11c = 0x1;
    *(uint8_t*)0x7fff001fd11b = 0x80;
    *(uint8_t*)0x7fff001fd11a = 0x18;
    *(uint8_t*)0x7fff001fd119 = 0x5f;
    *(uint64_t*)0x7fff001fd118 = v37899;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd117 = 0x3d;
    *(uint8_t*)0x7fff001fd116 = 0xba;
    *(uint8_t*)0x7fff001fd115 = 0xe1;
    *(uint8_t*)0x7fff001fd114 = 0x58;
    *(uint8_t*)0x7fff001fd113 = 0x2e;
    *(uint8_t*)0x7fff001fd112 = 0x83;
    *(uint8_t*)0x7fff001fd111 = 0x6;
    *(uint64_t*)0x7fff001fd110 = v37747;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd10f = 0x0;
    *(uint8_t*)0x7fff001fd10e = 0x0;
    *(uint8_t*)0x7fff001fd10d = 0x0;
    *(uint8_t*)0x7fff001fd10c = 0x0;
    *(uint8_t*)0x7fff001fd10b = 0x0;
    *(uint8_t*)0x7fff001fd10a = 0x0;
    *(uint8_t*)0x7fff001fd109 = 0x0;
    *(uint64_t*)0x7fff001fd108 = v37793;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd107 = 0x81;
    *(uint8_t*)0x7fff001fd106 = 0xaf;
    *(uint8_t*)0x7fff001fd105 = 0x6d;
    *(uint8_t*)0x7fff001fd104 = 0xbf;
    *(uint8_t*)0x7fff001fd103 = 0x49;
    *(uint8_t*)0x7fff001fd102 = 0x21;
    *(uint8_t*)0x7fff001fd101 = 0x46;
    *(uint64_t*)0x7fff001fd100 = v37853;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd0df = 0x0;
    *(uint8_t*)0x7fff001fd0de = 0x0;
    *(uint8_t*)0x7fff001fd0dd = 0x0;
    *(uint8_t*)0x7fff001fd0dc = 0x1;
    *(uint8_t*)0x7fff001fd0db = 0x80;
    *(uint8_t*)0x7fff001fd0da = 0x3;
    *(uint8_t*)0x7fff001fd0d9 = 0x2c;
    *(uint64_t*)0x7fff001fd0d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd0d7 = 0x0;
    *(uint8_t*)0x7fff001fd0d6 = 0x0;
    *(uint8_t*)0x7fff001fd0d5 = 0x0;
    *(uint8_t*)0x7fff001fd0d4 = 0x1;
    *(uint8_t*)0x7fff001fd0d3 = 0x80;
    *(uint8_t*)0x7fff001fd0d2 = 0x3;
    *(uint8_t*)0x7fff001fd0d1 = 0x2b;
    *(uint64_t*)0x7fff001fd0d0 = v38151;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd0cf = 0x0;
    *(uint8_t*)0x7fff001fd0ce = 0x0;
    *(uint8_t*)0x7fff001fd0cd = 0x0;
    *(uint8_t*)0x7fff001fd0cc = 0x0;
    *(uint8_t*)0x7fff001fd0cb = 0x0;
    *(uint8_t*)0x7fff001fd0ca = 0x0;
    *(uint8_t*)0x7fff001fd0c9 = 0x0;
    *(uint64_t*)0x7fff001fd0c8 = v38136;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd0c7 = t839;
    *(uint8_t*)0x7fff001fd0c6 = t840;
    *(uint8_t*)0x7fff001fd0c5 = t841;
    *(uint8_t*)0x7fff001fd0c4 = t842;
    *(uint8_t*)0x7fff001fd0c3 = t843;
    *(uint8_t*)0x7fff001fd0c2 = t844;
    *(uint8_t*)0x7fff001fd0c1 = t845;
    *(uint64_t*)0x7fff001fd0c0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd0bf = 0x0;
    *(uint8_t*)0x7fff001fd0be = 0x0;
    *(uint8_t*)0x7fff001fd0bd = 0x0;
    *(uint8_t*)0x7fff001fd0bc = 0x1;
    *(uint8_t*)0x7fff001fd0bb = 0x80;
    *(uint8_t*)0x7fff001fd0ba = 0x18;
    *(uint8_t*)0x7fff001fd0b9 = 0x5f;
    *(uint64_t*)0x7fff001fd0b8 = v38167;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd0b7 = 0x3d;
    *(uint8_t*)0x7fff001fd0b6 = 0xba;
    *(uint8_t*)0x7fff001fd0b5 = 0xe1;
    *(uint8_t*)0x7fff001fd0b4 = 0x58;
    *(uint8_t*)0x7fff001fd0b3 = 0x2e;
    *(uint8_t*)0x7fff001fd0b2 = 0x83;
    *(uint8_t*)0x7fff001fd0b1 = 0x6;
    *(uint64_t*)0x7fff001fd0b0 = v38015;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd0af = 0x0;
    *(uint8_t*)0x7fff001fd0ae = 0x0;
    *(uint8_t*)0x7fff001fd0ad = 0x0;
    *(uint8_t*)0x7fff001fd0ac = 0x0;
    *(uint8_t*)0x7fff001fd0ab = 0x0;
    *(uint8_t*)0x7fff001fd0aa = 0x0;
    *(uint8_t*)0x7fff001fd0a9 = 0x0;
    *(uint64_t*)0x7fff001fd0a8 = v38061;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd0a7 = 0x81;
    *(uint8_t*)0x7fff001fd0a6 = 0xaf;
    *(uint8_t*)0x7fff001fd0a5 = 0x6d;
    *(uint8_t*)0x7fff001fd0a4 = 0xbf;
    *(uint8_t*)0x7fff001fd0a3 = 0x49;
    *(uint8_t*)0x7fff001fd0a2 = 0x21;
    *(uint8_t*)0x7fff001fd0a1 = 0x46;
    *(uint64_t*)0x7fff001fd0a0 = v38121;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd07f = 0x0;
    *(uint8_t*)0x7fff001fd07e = 0x0;
    *(uint8_t*)0x7fff001fd07d = 0x0;
    *(uint8_t*)0x7fff001fd07c = 0x1;
    *(uint8_t*)0x7fff001fd07b = 0x80;
    *(uint8_t*)0x7fff001fd07a = 0x3;
    *(uint8_t*)0x7fff001fd079 = 0x2c;
    *(uint64_t*)0x7fff001fd078 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd077 = 0x0;
    *(uint8_t*)0x7fff001fd076 = 0x0;
    *(uint8_t*)0x7fff001fd075 = 0x0;
    *(uint8_t*)0x7fff001fd074 = 0x1;
    *(uint8_t*)0x7fff001fd073 = 0x80;
    *(uint8_t*)0x7fff001fd072 = 0x3;
    *(uint8_t*)0x7fff001fd071 = 0x2b;
    *(uint64_t*)0x7fff001fd070 = v38419;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd06f = 0x0;
    *(uint8_t*)0x7fff001fd06e = 0x0;
    *(uint8_t*)0x7fff001fd06d = 0x0;
    *(uint8_t*)0x7fff001fd06c = 0x0;
    *(uint8_t*)0x7fff001fd06b = 0x0;
    *(uint8_t*)0x7fff001fd06a = 0x0;
    *(uint8_t*)0x7fff001fd069 = 0x0;
    *(uint64_t*)0x7fff001fd068 = v38404;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd067 = t839;
    *(uint8_t*)0x7fff001fd066 = t840;
    *(uint8_t*)0x7fff001fd065 = t841;
    *(uint8_t*)0x7fff001fd064 = t842;
    *(uint8_t*)0x7fff001fd063 = t843;
    *(uint8_t*)0x7fff001fd062 = t844;
    *(uint8_t*)0x7fff001fd061 = t845;
    *(uint64_t*)0x7fff001fd060 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fd05f = 0x0;
    *(uint8_t*)0x7fff001fd05e = 0x0;
    *(uint8_t*)0x7fff001fd05d = 0x0;
    *(uint8_t*)0x7fff001fd05c = 0x1;
    *(uint8_t*)0x7fff001fd05b = 0x80;
    *(uint8_t*)0x7fff001fd05a = 0x18;
    *(uint8_t*)0x7fff001fd059 = 0x5f;
    *(uint64_t*)0x7fff001fd058 = v38435;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fd057 = 0x3d;
    *(uint8_t*)0x7fff001fd056 = 0xba;
    *(uint8_t*)0x7fff001fd055 = 0xe1;
    *(uint8_t*)0x7fff001fd054 = 0x58;
    *(uint8_t*)0x7fff001fd053 = 0x2e;
    *(uint8_t*)0x7fff001fd052 = 0x83;
    *(uint8_t*)0x7fff001fd051 = 0x6;
    *(uint64_t*)0x7fff001fd050 = v38283;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fd04f = 0x0;
    *(uint8_t*)0x7fff001fd04e = 0x0;
    *(uint8_t*)0x7fff001fd04d = 0x0;
    *(uint8_t*)0x7fff001fd04c = 0x0;
    *(uint8_t*)0x7fff001fd04b = 0x0;
    *(uint8_t*)0x7fff001fd04a = 0x0;
    *(uint8_t*)0x7fff001fd049 = 0x0;
    *(uint64_t*)0x7fff001fd048 = v38329;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fd047 = 0x81;
    *(uint8_t*)0x7fff001fd046 = 0xaf;
    *(uint8_t*)0x7fff001fd045 = 0x6d;
    *(uint8_t*)0x7fff001fd044 = 0xbf;
    *(uint8_t*)0x7fff001fd043 = 0x49;
    *(uint8_t*)0x7fff001fd042 = 0x21;
    *(uint8_t*)0x7fff001fd041 = 0x46;
    *(uint64_t*)0x7fff001fd040 = v38389;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fd01f = 0x0;
    *(uint8_t*)0x7fff001fd01e = 0x0;
    *(uint8_t*)0x7fff001fd01d = 0x0;
    *(uint8_t*)0x7fff001fd01c = 0x1;
    *(uint8_t*)0x7fff001fd01b = 0x80;
    *(uint8_t*)0x7fff001fd01a = 0x3;
    *(uint8_t*)0x7fff001fd019 = 0x2c;
    *(uint64_t*)0x7fff001fd018 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fd017 = 0x0;
    *(uint8_t*)0x7fff001fd016 = 0x0;
    *(uint8_t*)0x7fff001fd015 = 0x0;
    *(uint8_t*)0x7fff001fd014 = 0x1;
    *(uint8_t*)0x7fff001fd013 = 0x80;
    *(uint8_t*)0x7fff001fd012 = 0x3;
    *(uint8_t*)0x7fff001fd011 = 0x2b;
    *(uint64_t*)0x7fff001fd010 = v38687;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fd00f = 0x0;
    *(uint8_t*)0x7fff001fd00e = 0x0;
    *(uint8_t*)0x7fff001fd00d = 0x0;
    *(uint8_t*)0x7fff001fd00c = 0x0;
    *(uint8_t*)0x7fff001fd00b = 0x0;
    *(uint8_t*)0x7fff001fd00a = 0x0;
    *(uint8_t*)0x7fff001fd009 = 0x0;
    *(uint64_t*)0x7fff001fd008 = v38672;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fd007 = t839;
    *(uint8_t*)0x7fff001fd006 = t840;
    *(uint8_t*)0x7fff001fd005 = t841;
    *(uint8_t*)0x7fff001fd004 = t842;
    *(uint8_t*)0x7fff001fd003 = t843;
    *(uint8_t*)0x7fff001fd002 = t844;
    *(uint8_t*)0x7fff001fd001 = t845;
    *(uint64_t*)0x7fff001fd000 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcfff = 0x0;
    *(uint8_t*)0x7fff001fcffe = 0x0;
    *(uint8_t*)0x7fff001fcffd = 0x0;
    *(uint8_t*)0x7fff001fcffc = 0x1;
    *(uint8_t*)0x7fff001fcffb = 0x80;
    *(uint8_t*)0x7fff001fcffa = 0x18;
    *(uint8_t*)0x7fff001fcff9 = 0x5f;
    *(uint64_t*)0x7fff001fcff8 = v38703;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcff7 = 0x3d;
    *(uint8_t*)0x7fff001fcff6 = 0xba;
    *(uint8_t*)0x7fff001fcff5 = 0xe1;
    *(uint8_t*)0x7fff001fcff4 = 0x58;
    *(uint8_t*)0x7fff001fcff3 = 0x2e;
    *(uint8_t*)0x7fff001fcff2 = 0x83;
    *(uint8_t*)0x7fff001fcff1 = 0x6;
    *(uint64_t*)0x7fff001fcff0 = v38551;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcfef = 0x0;
    *(uint8_t*)0x7fff001fcfee = 0x0;
    *(uint8_t*)0x7fff001fcfed = 0x0;
    *(uint8_t*)0x7fff001fcfec = 0x0;
    *(uint8_t*)0x7fff001fcfeb = 0x0;
    *(uint8_t*)0x7fff001fcfea = 0x0;
    *(uint8_t*)0x7fff001fcfe9 = 0x0;
    *(uint64_t*)0x7fff001fcfe8 = v38597;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcfe7 = 0x81;
    *(uint8_t*)0x7fff001fcfe6 = 0xaf;
    *(uint8_t*)0x7fff001fcfe5 = 0x6d;
    *(uint8_t*)0x7fff001fcfe4 = 0xbf;
    *(uint8_t*)0x7fff001fcfe3 = 0x49;
    *(uint8_t*)0x7fff001fcfe2 = 0x21;
    *(uint8_t*)0x7fff001fcfe1 = 0x46;
    *(uint64_t*)0x7fff001fcfe0 = v38657;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcfbf = 0x0;
    *(uint8_t*)0x7fff001fcfbe = 0x0;
    *(uint8_t*)0x7fff001fcfbd = 0x0;
    *(uint8_t*)0x7fff001fcfbc = 0x1;
    *(uint8_t*)0x7fff001fcfbb = 0x80;
    *(uint8_t*)0x7fff001fcfba = 0x3;
    *(uint8_t*)0x7fff001fcfb9 = 0x2c;
    *(uint64_t*)0x7fff001fcfb8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcfb7 = 0x0;
    *(uint8_t*)0x7fff001fcfb6 = 0x0;
    *(uint8_t*)0x7fff001fcfb5 = 0x0;
    *(uint8_t*)0x7fff001fcfb4 = 0x1;
    *(uint8_t*)0x7fff001fcfb3 = 0x80;
    *(uint8_t*)0x7fff001fcfb2 = 0x3;
    *(uint8_t*)0x7fff001fcfb1 = 0x2b;
    *(uint64_t*)0x7fff001fcfb0 = v38955;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcfaf = 0x0;
    *(uint8_t*)0x7fff001fcfae = 0x0;
    *(uint8_t*)0x7fff001fcfad = 0x0;
    *(uint8_t*)0x7fff001fcfac = 0x0;
    *(uint8_t*)0x7fff001fcfab = 0x0;
    *(uint8_t*)0x7fff001fcfaa = 0x0;
    *(uint8_t*)0x7fff001fcfa9 = 0x0;
    *(uint64_t*)0x7fff001fcfa8 = v38940;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcfa7 = t839;
    *(uint8_t*)0x7fff001fcfa6 = t840;
    *(uint8_t*)0x7fff001fcfa5 = t841;
    *(uint8_t*)0x7fff001fcfa4 = t842;
    *(uint8_t*)0x7fff001fcfa3 = t843;
    *(uint8_t*)0x7fff001fcfa2 = t844;
    *(uint8_t*)0x7fff001fcfa1 = t845;
    *(uint64_t*)0x7fff001fcfa0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcf9f = 0x0;
    *(uint8_t*)0x7fff001fcf9e = 0x0;
    *(uint8_t*)0x7fff001fcf9d = 0x0;
    *(uint8_t*)0x7fff001fcf9c = 0x1;
    *(uint8_t*)0x7fff001fcf9b = 0x80;
    *(uint8_t*)0x7fff001fcf9a = 0x18;
    *(uint8_t*)0x7fff001fcf99 = 0x5f;
    *(uint64_t*)0x7fff001fcf98 = v38971;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcf97 = 0x3d;
    *(uint8_t*)0x7fff001fcf96 = 0xba;
    *(uint8_t*)0x7fff001fcf95 = 0xe1;
    *(uint8_t*)0x7fff001fcf94 = 0x58;
    *(uint8_t*)0x7fff001fcf93 = 0x2e;
    *(uint8_t*)0x7fff001fcf92 = 0x83;
    *(uint8_t*)0x7fff001fcf91 = 0x6;
    *(uint64_t*)0x7fff001fcf90 = v38819;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcf8f = 0x0;
    *(uint8_t*)0x7fff001fcf8e = 0x0;
    *(uint8_t*)0x7fff001fcf8d = 0x0;
    *(uint8_t*)0x7fff001fcf8c = 0x0;
    *(uint8_t*)0x7fff001fcf8b = 0x0;
    *(uint8_t*)0x7fff001fcf8a = 0x0;
    *(uint8_t*)0x7fff001fcf89 = 0x0;
    *(uint64_t*)0x7fff001fcf88 = v38865;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcf87 = 0x81;
    *(uint8_t*)0x7fff001fcf86 = 0xaf;
    *(uint8_t*)0x7fff001fcf85 = 0x6d;
    *(uint8_t*)0x7fff001fcf84 = 0xbf;
    *(uint8_t*)0x7fff001fcf83 = 0x49;
    *(uint8_t*)0x7fff001fcf82 = 0x21;
    *(uint8_t*)0x7fff001fcf81 = 0x46;
    *(uint64_t*)0x7fff001fcf80 = v38925;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcf5f = 0x0;
    *(uint8_t*)0x7fff001fcf5e = 0x0;
    *(uint8_t*)0x7fff001fcf5d = 0x0;
    *(uint8_t*)0x7fff001fcf5c = 0x1;
    *(uint8_t*)0x7fff001fcf5b = 0x80;
    *(uint8_t*)0x7fff001fcf5a = 0x3;
    *(uint8_t*)0x7fff001fcf59 = 0x2c;
    *(uint64_t*)0x7fff001fcf58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcf57 = 0x0;
    *(uint8_t*)0x7fff001fcf56 = 0x0;
    *(uint8_t*)0x7fff001fcf55 = 0x0;
    *(uint8_t*)0x7fff001fcf54 = 0x1;
    *(uint8_t*)0x7fff001fcf53 = 0x80;
    *(uint8_t*)0x7fff001fcf52 = 0x3;
    *(uint8_t*)0x7fff001fcf51 = 0x2b;
    *(uint64_t*)0x7fff001fcf50 = v39223;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcf4f = 0x0;
    *(uint8_t*)0x7fff001fcf4e = 0x0;
    *(uint8_t*)0x7fff001fcf4d = 0x0;
    *(uint8_t*)0x7fff001fcf4c = 0x0;
    *(uint8_t*)0x7fff001fcf4b = 0x0;
    *(uint8_t*)0x7fff001fcf4a = 0x0;
    *(uint8_t*)0x7fff001fcf49 = 0x0;
    *(uint64_t*)0x7fff001fcf48 = v39208;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcf47 = t839;
    *(uint8_t*)0x7fff001fcf46 = t840;
    *(uint8_t*)0x7fff001fcf45 = t841;
    *(uint8_t*)0x7fff001fcf44 = t842;
    *(uint8_t*)0x7fff001fcf43 = t843;
    *(uint8_t*)0x7fff001fcf42 = t844;
    *(uint8_t*)0x7fff001fcf41 = t845;
    *(uint64_t*)0x7fff001fcf40 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcf3f = 0x0;
    *(uint8_t*)0x7fff001fcf3e = 0x0;
    *(uint8_t*)0x7fff001fcf3d = 0x0;
    *(uint8_t*)0x7fff001fcf3c = 0x1;
    *(uint8_t*)0x7fff001fcf3b = 0x80;
    *(uint8_t*)0x7fff001fcf3a = 0x18;
    *(uint8_t*)0x7fff001fcf39 = 0x5f;
    *(uint64_t*)0x7fff001fcf38 = v39239;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcf37 = 0x3d;
    *(uint8_t*)0x7fff001fcf36 = 0xba;
    *(uint8_t*)0x7fff001fcf35 = 0xe1;
    *(uint8_t*)0x7fff001fcf34 = 0x58;
    *(uint8_t*)0x7fff001fcf33 = 0x2e;
    *(uint8_t*)0x7fff001fcf32 = 0x83;
    *(uint8_t*)0x7fff001fcf31 = 0x6;
    *(uint64_t*)0x7fff001fcf30 = v39087;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcf2f = 0x0;
    *(uint8_t*)0x7fff001fcf2e = 0x0;
    *(uint8_t*)0x7fff001fcf2d = 0x0;
    *(uint8_t*)0x7fff001fcf2c = 0x0;
    *(uint8_t*)0x7fff001fcf2b = 0x0;
    *(uint8_t*)0x7fff001fcf2a = 0x0;
    *(uint8_t*)0x7fff001fcf29 = 0x0;
    *(uint64_t*)0x7fff001fcf28 = v39133;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcf27 = 0x81;
    *(uint8_t*)0x7fff001fcf26 = 0xaf;
    *(uint8_t*)0x7fff001fcf25 = 0x6d;
    *(uint8_t*)0x7fff001fcf24 = 0xbf;
    *(uint8_t*)0x7fff001fcf23 = 0x49;
    *(uint8_t*)0x7fff001fcf22 = 0x21;
    *(uint8_t*)0x7fff001fcf21 = 0x46;
    *(uint64_t*)0x7fff001fcf20 = v39193;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fceff = 0x0;
    *(uint8_t*)0x7fff001fcefe = 0x0;
    *(uint8_t*)0x7fff001fcefd = 0x0;
    *(uint8_t*)0x7fff001fcefc = 0x1;
    *(uint8_t*)0x7fff001fcefb = 0x80;
    *(uint8_t*)0x7fff001fcefa = 0x3;
    *(uint8_t*)0x7fff001fcef9 = 0x2c;
    *(uint64_t*)0x7fff001fcef8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcef7 = 0x0;
    *(uint8_t*)0x7fff001fcef6 = 0x0;
    *(uint8_t*)0x7fff001fcef5 = 0x0;
    *(uint8_t*)0x7fff001fcef4 = 0x1;
    *(uint8_t*)0x7fff001fcef3 = 0x80;
    *(uint8_t*)0x7fff001fcef2 = 0x3;
    *(uint8_t*)0x7fff001fcef1 = 0x2b;
    *(uint64_t*)0x7fff001fcef0 = v39491;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fceef = 0x0;
    *(uint8_t*)0x7fff001fceee = 0x0;
    *(uint8_t*)0x7fff001fceed = 0x0;
    *(uint8_t*)0x7fff001fceec = 0x0;
    *(uint8_t*)0x7fff001fceeb = 0x0;
    *(uint8_t*)0x7fff001fceea = 0x0;
    *(uint8_t*)0x7fff001fcee9 = 0x0;
    *(uint64_t*)0x7fff001fcee8 = v39476;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcee7 = t839;
    *(uint8_t*)0x7fff001fcee6 = t840;
    *(uint8_t*)0x7fff001fcee5 = t841;
    *(uint8_t*)0x7fff001fcee4 = t842;
    *(uint8_t*)0x7fff001fcee3 = t843;
    *(uint8_t*)0x7fff001fcee2 = t844;
    *(uint8_t*)0x7fff001fcee1 = t845;
    *(uint64_t*)0x7fff001fcee0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcedf = 0x0;
    *(uint8_t*)0x7fff001fcede = 0x0;
    *(uint8_t*)0x7fff001fcedd = 0x0;
    *(uint8_t*)0x7fff001fcedc = 0x1;
    *(uint8_t*)0x7fff001fcedb = 0x80;
    *(uint8_t*)0x7fff001fceda = 0x18;
    *(uint8_t*)0x7fff001fced9 = 0x5f;
    *(uint64_t*)0x7fff001fced8 = v39507;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fced7 = 0x3d;
    *(uint8_t*)0x7fff001fced6 = 0xba;
    *(uint8_t*)0x7fff001fced5 = 0xe1;
    *(uint8_t*)0x7fff001fced4 = 0x58;
    *(uint8_t*)0x7fff001fced3 = 0x2e;
    *(uint8_t*)0x7fff001fced2 = 0x83;
    *(uint8_t*)0x7fff001fced1 = 0x6;
    *(uint64_t*)0x7fff001fced0 = v39355;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcecf = 0x0;
    *(uint8_t*)0x7fff001fcece = 0x0;
    *(uint8_t*)0x7fff001fcecd = 0x0;
    *(uint8_t*)0x7fff001fcecc = 0x0;
    *(uint8_t*)0x7fff001fcecb = 0x0;
    *(uint8_t*)0x7fff001fceca = 0x0;
    *(uint8_t*)0x7fff001fcec9 = 0x0;
    *(uint64_t*)0x7fff001fcec8 = v39401;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcec7 = 0x81;
    *(uint8_t*)0x7fff001fcec6 = 0xaf;
    *(uint8_t*)0x7fff001fcec5 = 0x6d;
    *(uint8_t*)0x7fff001fcec4 = 0xbf;
    *(uint8_t*)0x7fff001fcec3 = 0x49;
    *(uint8_t*)0x7fff001fcec2 = 0x21;
    *(uint8_t*)0x7fff001fcec1 = 0x46;
    *(uint64_t*)0x7fff001fcec0 = v39461;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fce9f = 0x0;
    *(uint8_t*)0x7fff001fce9e = 0x0;
    *(uint8_t*)0x7fff001fce9d = 0x0;
    *(uint8_t*)0x7fff001fce9c = 0x1;
    *(uint8_t*)0x7fff001fce9b = 0x80;
    *(uint8_t*)0x7fff001fce9a = 0x3;
    *(uint8_t*)0x7fff001fce99 = 0x2c;
    *(uint64_t*)0x7fff001fce98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fce97 = 0x0;
    *(uint8_t*)0x7fff001fce96 = 0x0;
    *(uint8_t*)0x7fff001fce95 = 0x0;
    *(uint8_t*)0x7fff001fce94 = 0x1;
    *(uint8_t*)0x7fff001fce93 = 0x80;
    *(uint8_t*)0x7fff001fce92 = 0x3;
    *(uint8_t*)0x7fff001fce91 = 0x2b;
    *(uint64_t*)0x7fff001fce90 = v39759;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fce8f = 0x0;
    *(uint8_t*)0x7fff001fce8e = 0x0;
    *(uint8_t*)0x7fff001fce8d = 0x0;
    *(uint8_t*)0x7fff001fce8c = 0x0;
    *(uint8_t*)0x7fff001fce8b = 0x0;
    *(uint8_t*)0x7fff001fce8a = 0x0;
    *(uint8_t*)0x7fff001fce89 = 0x0;
    *(uint64_t*)0x7fff001fce88 = v39744;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fce87 = t839;
    *(uint8_t*)0x7fff001fce86 = t840;
    *(uint8_t*)0x7fff001fce85 = t841;
    *(uint8_t*)0x7fff001fce84 = t842;
    *(uint8_t*)0x7fff001fce83 = t843;
    *(uint8_t*)0x7fff001fce82 = t844;
    *(uint8_t*)0x7fff001fce81 = t845;
    *(uint64_t*)0x7fff001fce80 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fce7f = 0x0;
    *(uint8_t*)0x7fff001fce7e = 0x0;
    *(uint8_t*)0x7fff001fce7d = 0x0;
    *(uint8_t*)0x7fff001fce7c = 0x1;
    *(uint8_t*)0x7fff001fce7b = 0x80;
    *(uint8_t*)0x7fff001fce7a = 0x18;
    *(uint8_t*)0x7fff001fce79 = 0x5f;
    *(uint64_t*)0x7fff001fce78 = v39775;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fce77 = 0x3d;
    *(uint8_t*)0x7fff001fce76 = 0xba;
    *(uint8_t*)0x7fff001fce75 = 0xe1;
    *(uint8_t*)0x7fff001fce74 = 0x58;
    *(uint8_t*)0x7fff001fce73 = 0x2e;
    *(uint8_t*)0x7fff001fce72 = 0x83;
    *(uint8_t*)0x7fff001fce71 = 0x6;
    *(uint64_t*)0x7fff001fce70 = v39623;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fce6f = 0x0;
    *(uint8_t*)0x7fff001fce6e = 0x0;
    *(uint8_t*)0x7fff001fce6d = 0x0;
    *(uint8_t*)0x7fff001fce6c = 0x0;
    *(uint8_t*)0x7fff001fce6b = 0x0;
    *(uint8_t*)0x7fff001fce6a = 0x0;
    *(uint8_t*)0x7fff001fce69 = 0x0;
    *(uint64_t*)0x7fff001fce68 = v39669;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fce67 = 0x81;
    *(uint8_t*)0x7fff001fce66 = 0xaf;
    *(uint8_t*)0x7fff001fce65 = 0x6d;
    *(uint8_t*)0x7fff001fce64 = 0xbf;
    *(uint8_t*)0x7fff001fce63 = 0x49;
    *(uint8_t*)0x7fff001fce62 = 0x21;
    *(uint8_t*)0x7fff001fce61 = 0x46;
    *(uint64_t*)0x7fff001fce60 = v39729;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fce3f = 0x0;
    *(uint8_t*)0x7fff001fce3e = 0x0;
    *(uint8_t*)0x7fff001fce3d = 0x0;
    *(uint8_t*)0x7fff001fce3c = 0x1;
    *(uint8_t*)0x7fff001fce3b = 0x80;
    *(uint8_t*)0x7fff001fce3a = 0x3;
    *(uint8_t*)0x7fff001fce39 = 0x2c;
    *(uint64_t*)0x7fff001fce38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fce37 = 0x0;
    *(uint8_t*)0x7fff001fce36 = 0x0;
    *(uint8_t*)0x7fff001fce35 = 0x0;
    *(uint8_t*)0x7fff001fce34 = 0x1;
    *(uint8_t*)0x7fff001fce33 = 0x80;
    *(uint8_t*)0x7fff001fce32 = 0x3;
    *(uint8_t*)0x7fff001fce31 = 0x2b;
    *(uint64_t*)0x7fff001fce30 = v40027;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fce2f = 0x0;
    *(uint8_t*)0x7fff001fce2e = 0x0;
    *(uint8_t*)0x7fff001fce2d = 0x0;
    *(uint8_t*)0x7fff001fce2c = 0x0;
    *(uint8_t*)0x7fff001fce2b = 0x0;
    *(uint8_t*)0x7fff001fce2a = 0x0;
    *(uint8_t*)0x7fff001fce29 = 0x0;
    *(uint64_t*)0x7fff001fce28 = v40012;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fce27 = t839;
    *(uint8_t*)0x7fff001fce26 = t840;
    *(uint8_t*)0x7fff001fce25 = t841;
    *(uint8_t*)0x7fff001fce24 = t842;
    *(uint8_t*)0x7fff001fce23 = t843;
    *(uint8_t*)0x7fff001fce22 = t844;
    *(uint8_t*)0x7fff001fce21 = t845;
    *(uint64_t*)0x7fff001fce20 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fce1f = 0x0;
    *(uint8_t*)0x7fff001fce1e = 0x0;
    *(uint8_t*)0x7fff001fce1d = 0x0;
    *(uint8_t*)0x7fff001fce1c = 0x1;
    *(uint8_t*)0x7fff001fce1b = 0x80;
    *(uint8_t*)0x7fff001fce1a = 0x18;
    *(uint8_t*)0x7fff001fce19 = 0x5f;
    *(uint64_t*)0x7fff001fce18 = v40043;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fce17 = 0x3d;
    *(uint8_t*)0x7fff001fce16 = 0xba;
    *(uint8_t*)0x7fff001fce15 = 0xe1;
    *(uint8_t*)0x7fff001fce14 = 0x58;
    *(uint8_t*)0x7fff001fce13 = 0x2e;
    *(uint8_t*)0x7fff001fce12 = 0x83;
    *(uint8_t*)0x7fff001fce11 = 0x6;
    *(uint64_t*)0x7fff001fce10 = v39891;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fce0f = 0x0;
    *(uint8_t*)0x7fff001fce0e = 0x0;
    *(uint8_t*)0x7fff001fce0d = 0x0;
    *(uint8_t*)0x7fff001fce0c = 0x0;
    *(uint8_t*)0x7fff001fce0b = 0x0;
    *(uint8_t*)0x7fff001fce0a = 0x0;
    *(uint8_t*)0x7fff001fce09 = 0x0;
    *(uint64_t*)0x7fff001fce08 = v39937;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fce07 = 0x81;
    *(uint8_t*)0x7fff001fce06 = 0xaf;
    *(uint8_t*)0x7fff001fce05 = 0x6d;
    *(uint8_t*)0x7fff001fce04 = 0xbf;
    *(uint8_t*)0x7fff001fce03 = 0x49;
    *(uint8_t*)0x7fff001fce02 = 0x21;
    *(uint8_t*)0x7fff001fce01 = 0x46;
    *(uint64_t*)0x7fff001fce00 = v39997;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcddf = 0x0;
    *(uint8_t*)0x7fff001fcdde = 0x0;
    *(uint8_t*)0x7fff001fcddd = 0x0;
    *(uint8_t*)0x7fff001fcddc = 0x1;
    *(uint8_t*)0x7fff001fcddb = 0x80;
    *(uint8_t*)0x7fff001fcdda = 0x3;
    *(uint8_t*)0x7fff001fcdd9 = 0x2c;
    *(uint64_t*)0x7fff001fcdd8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcdd7 = 0x0;
    *(uint8_t*)0x7fff001fcdd6 = 0x0;
    *(uint8_t*)0x7fff001fcdd5 = 0x0;
    *(uint8_t*)0x7fff001fcdd4 = 0x1;
    *(uint8_t*)0x7fff001fcdd3 = 0x80;
    *(uint8_t*)0x7fff001fcdd2 = 0x3;
    *(uint8_t*)0x7fff001fcdd1 = 0x2b;
    *(uint64_t*)0x7fff001fcdd0 = v40295;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcdcf = 0x0;
    *(uint8_t*)0x7fff001fcdce = 0x0;
    *(uint8_t*)0x7fff001fcdcd = 0x0;
    *(uint8_t*)0x7fff001fcdcc = 0x0;
    *(uint8_t*)0x7fff001fcdcb = 0x0;
    *(uint8_t*)0x7fff001fcdca = 0x0;
    *(uint8_t*)0x7fff001fcdc9 = 0x0;
    *(uint64_t*)0x7fff001fcdc8 = v40280;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcdc7 = t839;
    *(uint8_t*)0x7fff001fcdc6 = t840;
    *(uint8_t*)0x7fff001fcdc5 = t841;
    *(uint8_t*)0x7fff001fcdc4 = t842;
    *(uint8_t*)0x7fff001fcdc3 = t843;
    *(uint8_t*)0x7fff001fcdc2 = t844;
    *(uint8_t*)0x7fff001fcdc1 = t845;
    *(uint64_t*)0x7fff001fcdc0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcdbf = 0x0;
    *(uint8_t*)0x7fff001fcdbe = 0x0;
    *(uint8_t*)0x7fff001fcdbd = 0x0;
    *(uint8_t*)0x7fff001fcdbc = 0x1;
    *(uint8_t*)0x7fff001fcdbb = 0x80;
    *(uint8_t*)0x7fff001fcdba = 0x18;
    *(uint8_t*)0x7fff001fcdb9 = 0x5f;
    *(uint64_t*)0x7fff001fcdb8 = v40311;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcdb7 = 0x3d;
    *(uint8_t*)0x7fff001fcdb6 = 0xba;
    *(uint8_t*)0x7fff001fcdb5 = 0xe1;
    *(uint8_t*)0x7fff001fcdb4 = 0x58;
    *(uint8_t*)0x7fff001fcdb3 = 0x2e;
    *(uint8_t*)0x7fff001fcdb2 = 0x83;
    *(uint8_t*)0x7fff001fcdb1 = 0x6;
    *(uint64_t*)0x7fff001fcdb0 = v40159;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcdaf = 0x0;
    *(uint8_t*)0x7fff001fcdae = 0x0;
    *(uint8_t*)0x7fff001fcdad = 0x0;
    *(uint8_t*)0x7fff001fcdac = 0x0;
    *(uint8_t*)0x7fff001fcdab = 0x0;
    *(uint8_t*)0x7fff001fcdaa = 0x0;
    *(uint8_t*)0x7fff001fcda9 = 0x0;
    *(uint64_t*)0x7fff001fcda8 = v40205;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcda7 = 0x81;
    *(uint8_t*)0x7fff001fcda6 = 0xaf;
    *(uint8_t*)0x7fff001fcda5 = 0x6d;
    *(uint8_t*)0x7fff001fcda4 = 0xbf;
    *(uint8_t*)0x7fff001fcda3 = 0x49;
    *(uint8_t*)0x7fff001fcda2 = 0x21;
    *(uint8_t*)0x7fff001fcda1 = 0x46;
    *(uint64_t*)0x7fff001fcda0 = v40265;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcd7f = 0x0;
    *(uint8_t*)0x7fff001fcd7e = 0x0;
    *(uint8_t*)0x7fff001fcd7d = 0x0;
    *(uint8_t*)0x7fff001fcd7c = 0x1;
    *(uint8_t*)0x7fff001fcd7b = 0x80;
    *(uint8_t*)0x7fff001fcd7a = 0x3;
    *(uint8_t*)0x7fff001fcd79 = 0x2c;
    *(uint64_t*)0x7fff001fcd78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcd77 = 0x0;
    *(uint8_t*)0x7fff001fcd76 = 0x0;
    *(uint8_t*)0x7fff001fcd75 = 0x0;
    *(uint8_t*)0x7fff001fcd74 = 0x1;
    *(uint8_t*)0x7fff001fcd73 = 0x80;
    *(uint8_t*)0x7fff001fcd72 = 0x3;
    *(uint8_t*)0x7fff001fcd71 = 0x2b;
    *(uint64_t*)0x7fff001fcd70 = v40563;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcd6f = 0x0;
    *(uint8_t*)0x7fff001fcd6e = 0x0;
    *(uint8_t*)0x7fff001fcd6d = 0x0;
    *(uint8_t*)0x7fff001fcd6c = 0x0;
    *(uint8_t*)0x7fff001fcd6b = 0x0;
    *(uint8_t*)0x7fff001fcd6a = 0x0;
    *(uint8_t*)0x7fff001fcd69 = 0x0;
    *(uint64_t*)0x7fff001fcd68 = v40548;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcd67 = t839;
    *(uint8_t*)0x7fff001fcd66 = t840;
    *(uint8_t*)0x7fff001fcd65 = t841;
    *(uint8_t*)0x7fff001fcd64 = t842;
    *(uint8_t*)0x7fff001fcd63 = t843;
    *(uint8_t*)0x7fff001fcd62 = t844;
    *(uint8_t*)0x7fff001fcd61 = t845;
    *(uint64_t*)0x7fff001fcd60 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcd5f = 0x0;
    *(uint8_t*)0x7fff001fcd5e = 0x0;
    *(uint8_t*)0x7fff001fcd5d = 0x0;
    *(uint8_t*)0x7fff001fcd5c = 0x1;
    *(uint8_t*)0x7fff001fcd5b = 0x80;
    *(uint8_t*)0x7fff001fcd5a = 0x18;
    *(uint8_t*)0x7fff001fcd59 = 0x5f;
    *(uint64_t*)0x7fff001fcd58 = v40579;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcd57 = 0x3d;
    *(uint8_t*)0x7fff001fcd56 = 0xba;
    *(uint8_t*)0x7fff001fcd55 = 0xe1;
    *(uint8_t*)0x7fff001fcd54 = 0x58;
    *(uint8_t*)0x7fff001fcd53 = 0x2e;
    *(uint8_t*)0x7fff001fcd52 = 0x83;
    *(uint8_t*)0x7fff001fcd51 = 0x6;
    *(uint64_t*)0x7fff001fcd50 = v40427;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcd4f = 0x0;
    *(uint8_t*)0x7fff001fcd4e = 0x0;
    *(uint8_t*)0x7fff001fcd4d = 0x0;
    *(uint8_t*)0x7fff001fcd4c = 0x0;
    *(uint8_t*)0x7fff001fcd4b = 0x0;
    *(uint8_t*)0x7fff001fcd4a = 0x0;
    *(uint8_t*)0x7fff001fcd49 = 0x0;
    *(uint64_t*)0x7fff001fcd48 = v40473;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcd47 = 0x81;
    *(uint8_t*)0x7fff001fcd46 = 0xaf;
    *(uint8_t*)0x7fff001fcd45 = 0x6d;
    *(uint8_t*)0x7fff001fcd44 = 0xbf;
    *(uint8_t*)0x7fff001fcd43 = 0x49;
    *(uint8_t*)0x7fff001fcd42 = 0x21;
    *(uint8_t*)0x7fff001fcd41 = 0x46;
    *(uint64_t*)0x7fff001fcd40 = v40533;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcd1f = 0x0;
    *(uint8_t*)0x7fff001fcd1e = 0x0;
    *(uint8_t*)0x7fff001fcd1d = 0x0;
    *(uint8_t*)0x7fff001fcd1c = 0x1;
    *(uint8_t*)0x7fff001fcd1b = 0x80;
    *(uint8_t*)0x7fff001fcd1a = 0x3;
    *(uint8_t*)0x7fff001fcd19 = 0x2c;
    *(uint64_t*)0x7fff001fcd18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcd17 = 0x0;
    *(uint8_t*)0x7fff001fcd16 = 0x0;
    *(uint8_t*)0x7fff001fcd15 = 0x0;
    *(uint8_t*)0x7fff001fcd14 = 0x1;
    *(uint8_t*)0x7fff001fcd13 = 0x80;
    *(uint8_t*)0x7fff001fcd12 = 0x3;
    *(uint8_t*)0x7fff001fcd11 = 0x2b;
    *(uint64_t*)0x7fff001fcd10 = v40831;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcd0f = 0x0;
    *(uint8_t*)0x7fff001fcd0e = 0x0;
    *(uint8_t*)0x7fff001fcd0d = 0x0;
    *(uint8_t*)0x7fff001fcd0c = 0x0;
    *(uint8_t*)0x7fff001fcd0b = 0x0;
    *(uint8_t*)0x7fff001fcd0a = 0x0;
    *(uint8_t*)0x7fff001fcd09 = 0x0;
    *(uint64_t*)0x7fff001fcd08 = v40816;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcd07 = t839;
    *(uint8_t*)0x7fff001fcd06 = t840;
    *(uint8_t*)0x7fff001fcd05 = t841;
    *(uint8_t*)0x7fff001fcd04 = t842;
    *(uint8_t*)0x7fff001fcd03 = t843;
    *(uint8_t*)0x7fff001fcd02 = t844;
    *(uint8_t*)0x7fff001fcd01 = t845;
    *(uint64_t*)0x7fff001fcd00 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fccff = 0x0;
    *(uint8_t*)0x7fff001fccfe = 0x0;
    *(uint8_t*)0x7fff001fccfd = 0x0;
    *(uint8_t*)0x7fff001fccfc = 0x1;
    *(uint8_t*)0x7fff001fccfb = 0x80;
    *(uint8_t*)0x7fff001fccfa = 0x18;
    *(uint8_t*)0x7fff001fccf9 = 0x5f;
    *(uint64_t*)0x7fff001fccf8 = v40847;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fccf7 = 0x3d;
    *(uint8_t*)0x7fff001fccf6 = 0xba;
    *(uint8_t*)0x7fff001fccf5 = 0xe1;
    *(uint8_t*)0x7fff001fccf4 = 0x58;
    *(uint8_t*)0x7fff001fccf3 = 0x2e;
    *(uint8_t*)0x7fff001fccf2 = 0x83;
    *(uint8_t*)0x7fff001fccf1 = 0x6;
    *(uint64_t*)0x7fff001fccf0 = v40695;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fccef = 0x0;
    *(uint8_t*)0x7fff001fccee = 0x0;
    *(uint8_t*)0x7fff001fcced = 0x0;
    *(uint8_t*)0x7fff001fccec = 0x0;
    *(uint8_t*)0x7fff001fcceb = 0x0;
    *(uint8_t*)0x7fff001fccea = 0x0;
    *(uint8_t*)0x7fff001fcce9 = 0x0;
    *(uint64_t*)0x7fff001fcce8 = v40741;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcce7 = 0x81;
    *(uint8_t*)0x7fff001fcce6 = 0xaf;
    *(uint8_t*)0x7fff001fcce5 = 0x6d;
    *(uint8_t*)0x7fff001fcce4 = 0xbf;
    *(uint8_t*)0x7fff001fcce3 = 0x49;
    *(uint8_t*)0x7fff001fcce2 = 0x21;
    *(uint8_t*)0x7fff001fcce1 = 0x46;
    *(uint64_t*)0x7fff001fcce0 = v40801;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fccbf = 0x0;
    *(uint8_t*)0x7fff001fccbe = 0x0;
    *(uint8_t*)0x7fff001fccbd = 0x0;
    *(uint8_t*)0x7fff001fccbc = 0x1;
    *(uint8_t*)0x7fff001fccbb = 0x80;
    *(uint8_t*)0x7fff001fccba = 0x3;
    *(uint8_t*)0x7fff001fccb9 = 0x2c;
    *(uint64_t*)0x7fff001fccb8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fccb7 = 0x0;
    *(uint8_t*)0x7fff001fccb6 = 0x0;
    *(uint8_t*)0x7fff001fccb5 = 0x0;
    *(uint8_t*)0x7fff001fccb4 = 0x1;
    *(uint8_t*)0x7fff001fccb3 = 0x80;
    *(uint8_t*)0x7fff001fccb2 = 0x3;
    *(uint8_t*)0x7fff001fccb1 = 0x2b;
    *(uint64_t*)0x7fff001fccb0 = v41099;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fccaf = 0x0;
    *(uint8_t*)0x7fff001fccae = 0x0;
    *(uint8_t*)0x7fff001fccad = 0x0;
    *(uint8_t*)0x7fff001fccac = 0x0;
    *(uint8_t*)0x7fff001fccab = 0x0;
    *(uint8_t*)0x7fff001fccaa = 0x0;
    *(uint8_t*)0x7fff001fcca9 = 0x0;
    *(uint64_t*)0x7fff001fcca8 = v41084;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcca7 = t839;
    *(uint8_t*)0x7fff001fcca6 = t840;
    *(uint8_t*)0x7fff001fcca5 = t841;
    *(uint8_t*)0x7fff001fcca4 = t842;
    *(uint8_t*)0x7fff001fcca3 = t843;
    *(uint8_t*)0x7fff001fcca2 = t844;
    *(uint8_t*)0x7fff001fcca1 = t845;
    *(uint64_t*)0x7fff001fcca0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcc9f = 0x0;
    *(uint8_t*)0x7fff001fcc9e = 0x0;
    *(uint8_t*)0x7fff001fcc9d = 0x0;
    *(uint8_t*)0x7fff001fcc9c = 0x1;
    *(uint8_t*)0x7fff001fcc9b = 0x80;
    *(uint8_t*)0x7fff001fcc9a = 0x18;
    *(uint8_t*)0x7fff001fcc99 = 0x5f;
    *(uint64_t*)0x7fff001fcc98 = v41115;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcc97 = 0x3d;
    *(uint8_t*)0x7fff001fcc96 = 0xba;
    *(uint8_t*)0x7fff001fcc95 = 0xe1;
    *(uint8_t*)0x7fff001fcc94 = 0x58;
    *(uint8_t*)0x7fff001fcc93 = 0x2e;
    *(uint8_t*)0x7fff001fcc92 = 0x83;
    *(uint8_t*)0x7fff001fcc91 = 0x6;
    *(uint64_t*)0x7fff001fcc90 = v40963;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcc8f = 0x0;
    *(uint8_t*)0x7fff001fcc8e = 0x0;
    *(uint8_t*)0x7fff001fcc8d = 0x0;
    *(uint8_t*)0x7fff001fcc8c = 0x0;
    *(uint8_t*)0x7fff001fcc8b = 0x0;
    *(uint8_t*)0x7fff001fcc8a = 0x0;
    *(uint8_t*)0x7fff001fcc89 = 0x0;
    *(uint64_t*)0x7fff001fcc88 = v41009;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcc87 = 0x81;
    *(uint8_t*)0x7fff001fcc86 = 0xaf;
    *(uint8_t*)0x7fff001fcc85 = 0x6d;
    *(uint8_t*)0x7fff001fcc84 = 0xbf;
    *(uint8_t*)0x7fff001fcc83 = 0x49;
    *(uint8_t*)0x7fff001fcc82 = 0x21;
    *(uint8_t*)0x7fff001fcc81 = 0x46;
    *(uint64_t*)0x7fff001fcc80 = v41069;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcc5f = 0x0;
    *(uint8_t*)0x7fff001fcc5e = 0x0;
    *(uint8_t*)0x7fff001fcc5d = 0x0;
    *(uint8_t*)0x7fff001fcc5c = 0x1;
    *(uint8_t*)0x7fff001fcc5b = 0x80;
    *(uint8_t*)0x7fff001fcc5a = 0x3;
    *(uint8_t*)0x7fff001fcc59 = 0x2c;
    *(uint64_t*)0x7fff001fcc58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcc57 = 0x0;
    *(uint8_t*)0x7fff001fcc56 = 0x0;
    *(uint8_t*)0x7fff001fcc55 = 0x0;
    *(uint8_t*)0x7fff001fcc54 = 0x1;
    *(uint8_t*)0x7fff001fcc53 = 0x80;
    *(uint8_t*)0x7fff001fcc52 = 0x3;
    *(uint8_t*)0x7fff001fcc51 = 0x2b;
    *(uint64_t*)0x7fff001fcc50 = v41367;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcc4f = 0x0;
    *(uint8_t*)0x7fff001fcc4e = 0x0;
    *(uint8_t*)0x7fff001fcc4d = 0x0;
    *(uint8_t*)0x7fff001fcc4c = 0x0;
    *(uint8_t*)0x7fff001fcc4b = 0x0;
    *(uint8_t*)0x7fff001fcc4a = 0x0;
    *(uint8_t*)0x7fff001fcc49 = 0x0;
    *(uint64_t*)0x7fff001fcc48 = v41352;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcc47 = t839;
    *(uint8_t*)0x7fff001fcc46 = t840;
    *(uint8_t*)0x7fff001fcc45 = t841;
    *(uint8_t*)0x7fff001fcc44 = t842;
    *(uint8_t*)0x7fff001fcc43 = t843;
    *(uint8_t*)0x7fff001fcc42 = t844;
    *(uint8_t*)0x7fff001fcc41 = t845;
    *(uint64_t*)0x7fff001fcc40 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcc3f = 0x0;
    *(uint8_t*)0x7fff001fcc3e = 0x0;
    *(uint8_t*)0x7fff001fcc3d = 0x0;
    *(uint8_t*)0x7fff001fcc3c = 0x1;
    *(uint8_t*)0x7fff001fcc3b = 0x80;
    *(uint8_t*)0x7fff001fcc3a = 0x18;
    *(uint8_t*)0x7fff001fcc39 = 0x5f;
    *(uint64_t*)0x7fff001fcc38 = v41383;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcc37 = 0x3d;
    *(uint8_t*)0x7fff001fcc36 = 0xba;
    *(uint8_t*)0x7fff001fcc35 = 0xe1;
    *(uint8_t*)0x7fff001fcc34 = 0x58;
    *(uint8_t*)0x7fff001fcc33 = 0x2e;
    *(uint8_t*)0x7fff001fcc32 = 0x83;
    *(uint8_t*)0x7fff001fcc31 = 0x6;
    *(uint64_t*)0x7fff001fcc30 = v41231;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcc2f = 0x0;
    *(uint8_t*)0x7fff001fcc2e = 0x0;
    *(uint8_t*)0x7fff001fcc2d = 0x0;
    *(uint8_t*)0x7fff001fcc2c = 0x0;
    *(uint8_t*)0x7fff001fcc2b = 0x0;
    *(uint8_t*)0x7fff001fcc2a = 0x0;
    *(uint8_t*)0x7fff001fcc29 = 0x0;
    *(uint64_t*)0x7fff001fcc28 = v41277;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcc27 = 0x81;
    *(uint8_t*)0x7fff001fcc26 = 0xaf;
    *(uint8_t*)0x7fff001fcc25 = 0x6d;
    *(uint8_t*)0x7fff001fcc24 = 0xbf;
    *(uint8_t*)0x7fff001fcc23 = 0x49;
    *(uint8_t*)0x7fff001fcc22 = 0x21;
    *(uint8_t*)0x7fff001fcc21 = 0x46;
    *(uint64_t*)0x7fff001fcc20 = v41337;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcbff = 0x0;
    *(uint8_t*)0x7fff001fcbfe = 0x0;
    *(uint8_t*)0x7fff001fcbfd = 0x0;
    *(uint8_t*)0x7fff001fcbfc = 0x1;
    *(uint8_t*)0x7fff001fcbfb = 0x80;
    *(uint8_t*)0x7fff001fcbfa = 0x3;
    *(uint8_t*)0x7fff001fcbf9 = 0x2c;
    *(uint64_t*)0x7fff001fcbf8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcbf7 = 0x0;
    *(uint8_t*)0x7fff001fcbf6 = 0x0;
    *(uint8_t*)0x7fff001fcbf5 = 0x0;
    *(uint8_t*)0x7fff001fcbf4 = 0x1;
    *(uint8_t*)0x7fff001fcbf3 = 0x80;
    *(uint8_t*)0x7fff001fcbf2 = 0x3;
    *(uint8_t*)0x7fff001fcbf1 = 0x2b;
    *(uint64_t*)0x7fff001fcbf0 = v41635;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcbef = 0x0;
    *(uint8_t*)0x7fff001fcbee = 0x0;
    *(uint8_t*)0x7fff001fcbed = 0x0;
    *(uint8_t*)0x7fff001fcbec = 0x0;
    *(uint8_t*)0x7fff001fcbeb = 0x0;
    *(uint8_t*)0x7fff001fcbea = 0x0;
    *(uint8_t*)0x7fff001fcbe9 = 0x0;
    *(uint64_t*)0x7fff001fcbe8 = v41620;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcbe7 = t839;
    *(uint8_t*)0x7fff001fcbe6 = t840;
    *(uint8_t*)0x7fff001fcbe5 = t841;
    *(uint8_t*)0x7fff001fcbe4 = t842;
    *(uint8_t*)0x7fff001fcbe3 = t843;
    *(uint8_t*)0x7fff001fcbe2 = t844;
    *(uint8_t*)0x7fff001fcbe1 = t845;
    *(uint64_t*)0x7fff001fcbe0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcbdf = 0x0;
    *(uint8_t*)0x7fff001fcbde = 0x0;
    *(uint8_t*)0x7fff001fcbdd = 0x0;
    *(uint8_t*)0x7fff001fcbdc = 0x1;
    *(uint8_t*)0x7fff001fcbdb = 0x80;
    *(uint8_t*)0x7fff001fcbda = 0x18;
    *(uint8_t*)0x7fff001fcbd9 = 0x5f;
    *(uint64_t*)0x7fff001fcbd8 = v41651;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcbd7 = 0x3d;
    *(uint8_t*)0x7fff001fcbd6 = 0xba;
    *(uint8_t*)0x7fff001fcbd5 = 0xe1;
    *(uint8_t*)0x7fff001fcbd4 = 0x58;
    *(uint8_t*)0x7fff001fcbd3 = 0x2e;
    *(uint8_t*)0x7fff001fcbd2 = 0x83;
    *(uint8_t*)0x7fff001fcbd1 = 0x6;
    *(uint64_t*)0x7fff001fcbd0 = v41499;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcbcf = 0x0;
    *(uint8_t*)0x7fff001fcbce = 0x0;
    *(uint8_t*)0x7fff001fcbcd = 0x0;
    *(uint8_t*)0x7fff001fcbcc = 0x0;
    *(uint8_t*)0x7fff001fcbcb = 0x0;
    *(uint8_t*)0x7fff001fcbca = 0x0;
    *(uint8_t*)0x7fff001fcbc9 = 0x0;
    *(uint64_t*)0x7fff001fcbc8 = v41545;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcbc7 = 0x81;
    *(uint8_t*)0x7fff001fcbc6 = 0xaf;
    *(uint8_t*)0x7fff001fcbc5 = 0x6d;
    *(uint8_t*)0x7fff001fcbc4 = 0xbf;
    *(uint8_t*)0x7fff001fcbc3 = 0x49;
    *(uint8_t*)0x7fff001fcbc2 = 0x21;
    *(uint8_t*)0x7fff001fcbc1 = 0x46;
    *(uint64_t*)0x7fff001fcbc0 = v41605;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcb9f = 0x0;
    *(uint8_t*)0x7fff001fcb9e = 0x0;
    *(uint8_t*)0x7fff001fcb9d = 0x0;
    *(uint8_t*)0x7fff001fcb9c = 0x1;
    *(uint8_t*)0x7fff001fcb9b = 0x80;
    *(uint8_t*)0x7fff001fcb9a = 0x3;
    *(uint8_t*)0x7fff001fcb99 = 0x2c;
    *(uint64_t*)0x7fff001fcb98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcb97 = 0x0;
    *(uint8_t*)0x7fff001fcb96 = 0x0;
    *(uint8_t*)0x7fff001fcb95 = 0x0;
    *(uint8_t*)0x7fff001fcb94 = 0x1;
    *(uint8_t*)0x7fff001fcb93 = 0x80;
    *(uint8_t*)0x7fff001fcb92 = 0x3;
    *(uint8_t*)0x7fff001fcb91 = 0x2b;
    *(uint64_t*)0x7fff001fcb90 = v41903;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcb8f = 0x0;
    *(uint8_t*)0x7fff001fcb8e = 0x0;
    *(uint8_t*)0x7fff001fcb8d = 0x0;
    *(uint8_t*)0x7fff001fcb8c = 0x0;
    *(uint8_t*)0x7fff001fcb8b = 0x0;
    *(uint8_t*)0x7fff001fcb8a = 0x0;
    *(uint8_t*)0x7fff001fcb89 = 0x0;
    *(uint64_t*)0x7fff001fcb88 = v41888;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcb87 = t839;
    *(uint8_t*)0x7fff001fcb86 = t840;
    *(uint8_t*)0x7fff001fcb85 = t841;
    *(uint8_t*)0x7fff001fcb84 = t842;
    *(uint8_t*)0x7fff001fcb83 = t843;
    *(uint8_t*)0x7fff001fcb82 = t844;
    *(uint8_t*)0x7fff001fcb81 = t845;
    *(uint64_t*)0x7fff001fcb80 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcb7f = 0x0;
    *(uint8_t*)0x7fff001fcb7e = 0x0;
    *(uint8_t*)0x7fff001fcb7d = 0x0;
    *(uint8_t*)0x7fff001fcb7c = 0x1;
    *(uint8_t*)0x7fff001fcb7b = 0x80;
    *(uint8_t*)0x7fff001fcb7a = 0x18;
    *(uint8_t*)0x7fff001fcb79 = 0x5f;
    *(uint64_t*)0x7fff001fcb78 = v41919;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcb77 = 0x3d;
    *(uint8_t*)0x7fff001fcb76 = 0xba;
    *(uint8_t*)0x7fff001fcb75 = 0xe1;
    *(uint8_t*)0x7fff001fcb74 = 0x58;
    *(uint8_t*)0x7fff001fcb73 = 0x2e;
    *(uint8_t*)0x7fff001fcb72 = 0x83;
    *(uint8_t*)0x7fff001fcb71 = 0x6;
    *(uint64_t*)0x7fff001fcb70 = v41767;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcb6f = 0x0;
    *(uint8_t*)0x7fff001fcb6e = 0x0;
    *(uint8_t*)0x7fff001fcb6d = 0x0;
    *(uint8_t*)0x7fff001fcb6c = 0x0;
    *(uint8_t*)0x7fff001fcb6b = 0x0;
    *(uint8_t*)0x7fff001fcb6a = 0x0;
    *(uint8_t*)0x7fff001fcb69 = 0x0;
    *(uint64_t*)0x7fff001fcb68 = v41813;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcb67 = 0x81;
    *(uint8_t*)0x7fff001fcb66 = 0xaf;
    *(uint8_t*)0x7fff001fcb65 = 0x6d;
    *(uint8_t*)0x7fff001fcb64 = 0xbf;
    *(uint8_t*)0x7fff001fcb63 = 0x49;
    *(uint8_t*)0x7fff001fcb62 = 0x21;
    *(uint8_t*)0x7fff001fcb61 = 0x46;
    *(uint64_t*)0x7fff001fcb60 = v41873;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcb3f = 0x0;
    *(uint8_t*)0x7fff001fcb3e = 0x0;
    *(uint8_t*)0x7fff001fcb3d = 0x0;
    *(uint8_t*)0x7fff001fcb3c = 0x1;
    *(uint8_t*)0x7fff001fcb3b = 0x80;
    *(uint8_t*)0x7fff001fcb3a = 0x3;
    *(uint8_t*)0x7fff001fcb39 = 0x2c;
    *(uint64_t*)0x7fff001fcb38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcb37 = 0x0;
    *(uint8_t*)0x7fff001fcb36 = 0x0;
    *(uint8_t*)0x7fff001fcb35 = 0x0;
    *(uint8_t*)0x7fff001fcb34 = 0x1;
    *(uint8_t*)0x7fff001fcb33 = 0x80;
    *(uint8_t*)0x7fff001fcb32 = 0x3;
    *(uint8_t*)0x7fff001fcb31 = 0x2b;
    *(uint64_t*)0x7fff001fcb30 = v42171;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcb2f = 0x0;
    *(uint8_t*)0x7fff001fcb2e = 0x0;
    *(uint8_t*)0x7fff001fcb2d = 0x0;
    *(uint8_t*)0x7fff001fcb2c = 0x0;
    *(uint8_t*)0x7fff001fcb2b = 0x0;
    *(uint8_t*)0x7fff001fcb2a = 0x0;
    *(uint8_t*)0x7fff001fcb29 = 0x0;
    *(uint64_t*)0x7fff001fcb28 = v42156;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcb27 = t839;
    *(uint8_t*)0x7fff001fcb26 = t840;
    *(uint8_t*)0x7fff001fcb25 = t841;
    *(uint8_t*)0x7fff001fcb24 = t842;
    *(uint8_t*)0x7fff001fcb23 = t843;
    *(uint8_t*)0x7fff001fcb22 = t844;
    *(uint8_t*)0x7fff001fcb21 = t845;
    *(uint64_t*)0x7fff001fcb20 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcb1f = 0x0;
    *(uint8_t*)0x7fff001fcb1e = 0x0;
    *(uint8_t*)0x7fff001fcb1d = 0x0;
    *(uint8_t*)0x7fff001fcb1c = 0x1;
    *(uint8_t*)0x7fff001fcb1b = 0x80;
    *(uint8_t*)0x7fff001fcb1a = 0x18;
    *(uint8_t*)0x7fff001fcb19 = 0x5f;
    *(uint64_t*)0x7fff001fcb18 = v42187;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcb17 = 0x3d;
    *(uint8_t*)0x7fff001fcb16 = 0xba;
    *(uint8_t*)0x7fff001fcb15 = 0xe1;
    *(uint8_t*)0x7fff001fcb14 = 0x58;
    *(uint8_t*)0x7fff001fcb13 = 0x2e;
    *(uint8_t*)0x7fff001fcb12 = 0x83;
    *(uint8_t*)0x7fff001fcb11 = 0x6;
    *(uint64_t*)0x7fff001fcb10 = v42035;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcb0f = 0x0;
    *(uint8_t*)0x7fff001fcb0e = 0x0;
    *(uint8_t*)0x7fff001fcb0d = 0x0;
    *(uint8_t*)0x7fff001fcb0c = 0x0;
    *(uint8_t*)0x7fff001fcb0b = 0x0;
    *(uint8_t*)0x7fff001fcb0a = 0x0;
    *(uint8_t*)0x7fff001fcb09 = 0x0;
    *(uint64_t*)0x7fff001fcb08 = v42081;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcb07 = 0x81;
    *(uint8_t*)0x7fff001fcb06 = 0xaf;
    *(uint8_t*)0x7fff001fcb05 = 0x6d;
    *(uint8_t*)0x7fff001fcb04 = 0xbf;
    *(uint8_t*)0x7fff001fcb03 = 0x49;
    *(uint8_t*)0x7fff001fcb02 = 0x21;
    *(uint8_t*)0x7fff001fcb01 = 0x46;
    *(uint64_t*)0x7fff001fcb00 = v42141;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fcadf = 0x0;
    *(uint8_t*)0x7fff001fcade = 0x0;
    *(uint8_t*)0x7fff001fcadd = 0x0;
    *(uint8_t*)0x7fff001fcadc = 0x1;
    *(uint8_t*)0x7fff001fcadb = 0x80;
    *(uint8_t*)0x7fff001fcada = 0x3;
    *(uint8_t*)0x7fff001fcad9 = 0x2c;
    *(uint64_t*)0x7fff001fcad8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fcad7 = 0x0;
    *(uint8_t*)0x7fff001fcad6 = 0x0;
    *(uint8_t*)0x7fff001fcad5 = 0x0;
    *(uint8_t*)0x7fff001fcad4 = 0x1;
    *(uint8_t*)0x7fff001fcad3 = 0x80;
    *(uint8_t*)0x7fff001fcad2 = 0x3;
    *(uint8_t*)0x7fff001fcad1 = 0x2b;
    *(uint64_t*)0x7fff001fcad0 = v42439;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fcacf = 0x0;
    *(uint8_t*)0x7fff001fcace = 0x0;
    *(uint8_t*)0x7fff001fcacd = 0x0;
    *(uint8_t*)0x7fff001fcacc = 0x0;
    *(uint8_t*)0x7fff001fcacb = 0x0;
    *(uint8_t*)0x7fff001fcaca = 0x0;
    *(uint8_t*)0x7fff001fcac9 = 0x0;
    *(uint64_t*)0x7fff001fcac8 = v42424;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fcac7 = t839;
    *(uint8_t*)0x7fff001fcac6 = t840;
    *(uint8_t*)0x7fff001fcac5 = t841;
    *(uint8_t*)0x7fff001fcac4 = t842;
    *(uint8_t*)0x7fff001fcac3 = t843;
    *(uint8_t*)0x7fff001fcac2 = t844;
    *(uint8_t*)0x7fff001fcac1 = t845;
    *(uint64_t*)0x7fff001fcac0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fcabf = 0x0;
    *(uint8_t*)0x7fff001fcabe = 0x0;
    *(uint8_t*)0x7fff001fcabd = 0x0;
    *(uint8_t*)0x7fff001fcabc = 0x1;
    *(uint8_t*)0x7fff001fcabb = 0x80;
    *(uint8_t*)0x7fff001fcaba = 0x18;
    *(uint8_t*)0x7fff001fcab9 = 0x5f;
    *(uint64_t*)0x7fff001fcab8 = v42455;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fcab7 = 0x3d;
    *(uint8_t*)0x7fff001fcab6 = 0xba;
    *(uint8_t*)0x7fff001fcab5 = 0xe1;
    *(uint8_t*)0x7fff001fcab4 = 0x58;
    *(uint8_t*)0x7fff001fcab3 = 0x2e;
    *(uint8_t*)0x7fff001fcab2 = 0x83;
    *(uint8_t*)0x7fff001fcab1 = 0x6;
    *(uint64_t*)0x7fff001fcab0 = v42303;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fcaaf = 0x0;
    *(uint8_t*)0x7fff001fcaae = 0x0;
    *(uint8_t*)0x7fff001fcaad = 0x0;
    *(uint8_t*)0x7fff001fcaac = 0x0;
    *(uint8_t*)0x7fff001fcaab = 0x0;
    *(uint8_t*)0x7fff001fcaaa = 0x0;
    *(uint8_t*)0x7fff001fcaa9 = 0x0;
    *(uint64_t*)0x7fff001fcaa8 = v42349;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fcaa7 = 0x81;
    *(uint8_t*)0x7fff001fcaa6 = 0xaf;
    *(uint8_t*)0x7fff001fcaa5 = 0x6d;
    *(uint8_t*)0x7fff001fcaa4 = 0xbf;
    *(uint8_t*)0x7fff001fcaa3 = 0x49;
    *(uint8_t*)0x7fff001fcaa2 = 0x21;
    *(uint8_t*)0x7fff001fcaa1 = 0x46;
    *(uint64_t*)0x7fff001fcaa0 = v42409;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fca7f = 0x0;
    *(uint8_t*)0x7fff001fca7e = 0x0;
    *(uint8_t*)0x7fff001fca7d = 0x0;
    *(uint8_t*)0x7fff001fca7c = 0x1;
    *(uint8_t*)0x7fff001fca7b = 0x80;
    *(uint8_t*)0x7fff001fca7a = 0x3;
    *(uint8_t*)0x7fff001fca79 = 0x2c;
    *(uint64_t*)0x7fff001fca78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fca77 = 0x0;
    *(uint8_t*)0x7fff001fca76 = 0x0;
    *(uint8_t*)0x7fff001fca75 = 0x0;
    *(uint8_t*)0x7fff001fca74 = 0x1;
    *(uint8_t*)0x7fff001fca73 = 0x80;
    *(uint8_t*)0x7fff001fca72 = 0x3;
    *(uint8_t*)0x7fff001fca71 = 0x2b;
    *(uint64_t*)0x7fff001fca70 = v42707;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fca6f = 0x0;
    *(uint8_t*)0x7fff001fca6e = 0x0;
    *(uint8_t*)0x7fff001fca6d = 0x0;
    *(uint8_t*)0x7fff001fca6c = 0x0;
    *(uint8_t*)0x7fff001fca6b = 0x0;
    *(uint8_t*)0x7fff001fca6a = 0x0;
    *(uint8_t*)0x7fff001fca69 = 0x0;
    *(uint64_t*)0x7fff001fca68 = v42692;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fca67 = t839;
    *(uint8_t*)0x7fff001fca66 = t840;
    *(uint8_t*)0x7fff001fca65 = t841;
    *(uint8_t*)0x7fff001fca64 = t842;
    *(uint8_t*)0x7fff001fca63 = t843;
    *(uint8_t*)0x7fff001fca62 = t844;
    *(uint8_t*)0x7fff001fca61 = t845;
    *(uint64_t*)0x7fff001fca60 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fca5f = 0x0;
    *(uint8_t*)0x7fff001fca5e = 0x0;
    *(uint8_t*)0x7fff001fca5d = 0x0;
    *(uint8_t*)0x7fff001fca5c = 0x1;
    *(uint8_t*)0x7fff001fca5b = 0x80;
    *(uint8_t*)0x7fff001fca5a = 0x18;
    *(uint8_t*)0x7fff001fca59 = 0x5f;
    *(uint64_t*)0x7fff001fca58 = v42723;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fca57 = 0x3d;
    *(uint8_t*)0x7fff001fca56 = 0xba;
    *(uint8_t*)0x7fff001fca55 = 0xe1;
    *(uint8_t*)0x7fff001fca54 = 0x58;
    *(uint8_t*)0x7fff001fca53 = 0x2e;
    *(uint8_t*)0x7fff001fca52 = 0x83;
    *(uint8_t*)0x7fff001fca51 = 0x6;
    *(uint64_t*)0x7fff001fca50 = v42571;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fca4f = 0x0;
    *(uint8_t*)0x7fff001fca4e = 0x0;
    *(uint8_t*)0x7fff001fca4d = 0x0;
    *(uint8_t*)0x7fff001fca4c = 0x0;
    *(uint8_t*)0x7fff001fca4b = 0x0;
    *(uint8_t*)0x7fff001fca4a = 0x0;
    *(uint8_t*)0x7fff001fca49 = 0x0;
    *(uint64_t*)0x7fff001fca48 = v42617;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fca47 = 0x81;
    *(uint8_t*)0x7fff001fca46 = 0xaf;
    *(uint8_t*)0x7fff001fca45 = 0x6d;
    *(uint8_t*)0x7fff001fca44 = 0xbf;
    *(uint8_t*)0x7fff001fca43 = 0x49;
    *(uint8_t*)0x7fff001fca42 = 0x21;
    *(uint8_t*)0x7fff001fca41 = 0x46;
    *(uint64_t*)0x7fff001fca40 = v42677;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fca1f = 0x0;
    *(uint8_t*)0x7fff001fca1e = 0x0;
    *(uint8_t*)0x7fff001fca1d = 0x0;
    *(uint8_t*)0x7fff001fca1c = 0x1;
    *(uint8_t*)0x7fff001fca1b = 0x80;
    *(uint8_t*)0x7fff001fca1a = 0x3;
    *(uint8_t*)0x7fff001fca19 = 0x2c;
    *(uint64_t*)0x7fff001fca18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fca17 = 0x0;
    *(uint8_t*)0x7fff001fca16 = 0x0;
    *(uint8_t*)0x7fff001fca15 = 0x0;
    *(uint8_t*)0x7fff001fca14 = 0x1;
    *(uint8_t*)0x7fff001fca13 = 0x80;
    *(uint8_t*)0x7fff001fca12 = 0x3;
    *(uint8_t*)0x7fff001fca11 = 0x2b;
    *(uint64_t*)0x7fff001fca10 = v42975;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fca0f = 0x0;
    *(uint8_t*)0x7fff001fca0e = 0x0;
    *(uint8_t*)0x7fff001fca0d = 0x0;
    *(uint8_t*)0x7fff001fca0c = 0x0;
    *(uint8_t*)0x7fff001fca0b = 0x0;
    *(uint8_t*)0x7fff001fca0a = 0x0;
    *(uint8_t*)0x7fff001fca09 = 0x0;
    *(uint64_t*)0x7fff001fca08 = v42960;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fca07 = t839;
    *(uint8_t*)0x7fff001fca06 = t840;
    *(uint8_t*)0x7fff001fca05 = t841;
    *(uint8_t*)0x7fff001fca04 = t842;
    *(uint8_t*)0x7fff001fca03 = t843;
    *(uint8_t*)0x7fff001fca02 = t844;
    *(uint8_t*)0x7fff001fca01 = t845;
    *(uint64_t*)0x7fff001fca00 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc9ff = 0x0;
    *(uint8_t*)0x7fff001fc9fe = 0x0;
    *(uint8_t*)0x7fff001fc9fd = 0x0;
    *(uint8_t*)0x7fff001fc9fc = 0x1;
    *(uint8_t*)0x7fff001fc9fb = 0x80;
    *(uint8_t*)0x7fff001fc9fa = 0x18;
    *(uint8_t*)0x7fff001fc9f9 = 0x5f;
    *(uint64_t*)0x7fff001fc9f8 = v42991;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc9f7 = 0x3d;
    *(uint8_t*)0x7fff001fc9f6 = 0xba;
    *(uint8_t*)0x7fff001fc9f5 = 0xe1;
    *(uint8_t*)0x7fff001fc9f4 = 0x58;
    *(uint8_t*)0x7fff001fc9f3 = 0x2e;
    *(uint8_t*)0x7fff001fc9f2 = 0x83;
    *(uint8_t*)0x7fff001fc9f1 = 0x6;
    *(uint64_t*)0x7fff001fc9f0 = v42839;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc9ef = 0x0;
    *(uint8_t*)0x7fff001fc9ee = 0x0;
    *(uint8_t*)0x7fff001fc9ed = 0x0;
    *(uint8_t*)0x7fff001fc9ec = 0x0;
    *(uint8_t*)0x7fff001fc9eb = 0x0;
    *(uint8_t*)0x7fff001fc9ea = 0x0;
    *(uint8_t*)0x7fff001fc9e9 = 0x0;
    *(uint64_t*)0x7fff001fc9e8 = v42885;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc9e7 = 0x81;
    *(uint8_t*)0x7fff001fc9e6 = 0xaf;
    *(uint8_t*)0x7fff001fc9e5 = 0x6d;
    *(uint8_t*)0x7fff001fc9e4 = 0xbf;
    *(uint8_t*)0x7fff001fc9e3 = 0x49;
    *(uint8_t*)0x7fff001fc9e2 = 0x21;
    *(uint8_t*)0x7fff001fc9e1 = 0x46;
    *(uint64_t*)0x7fff001fc9e0 = v42945;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc9bf = 0x0;
    *(uint8_t*)0x7fff001fc9be = 0x0;
    *(uint8_t*)0x7fff001fc9bd = 0x0;
    *(uint8_t*)0x7fff001fc9bc = 0x1;
    *(uint8_t*)0x7fff001fc9bb = 0x80;
    *(uint8_t*)0x7fff001fc9ba = 0x3;
    *(uint8_t*)0x7fff001fc9b9 = 0x2c;
    *(uint64_t*)0x7fff001fc9b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc9b7 = 0x0;
    *(uint8_t*)0x7fff001fc9b6 = 0x0;
    *(uint8_t*)0x7fff001fc9b5 = 0x0;
    *(uint8_t*)0x7fff001fc9b4 = 0x1;
    *(uint8_t*)0x7fff001fc9b3 = 0x80;
    *(uint8_t*)0x7fff001fc9b2 = 0x3;
    *(uint8_t*)0x7fff001fc9b1 = 0x2b;
    *(uint64_t*)0x7fff001fc9b0 = v43243;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc9af = 0x0;
    *(uint8_t*)0x7fff001fc9ae = 0x0;
    *(uint8_t*)0x7fff001fc9ad = 0x0;
    *(uint8_t*)0x7fff001fc9ac = 0x0;
    *(uint8_t*)0x7fff001fc9ab = 0x0;
    *(uint8_t*)0x7fff001fc9aa = 0x0;
    *(uint8_t*)0x7fff001fc9a9 = 0x0;
    *(uint64_t*)0x7fff001fc9a8 = v43228;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc9a7 = t839;
    *(uint8_t*)0x7fff001fc9a6 = t840;
    *(uint8_t*)0x7fff001fc9a5 = t841;
    *(uint8_t*)0x7fff001fc9a4 = t842;
    *(uint8_t*)0x7fff001fc9a3 = t843;
    *(uint8_t*)0x7fff001fc9a2 = t844;
    *(uint8_t*)0x7fff001fc9a1 = t845;
    *(uint64_t*)0x7fff001fc9a0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc99f = 0x0;
    *(uint8_t*)0x7fff001fc99e = 0x0;
    *(uint8_t*)0x7fff001fc99d = 0x0;
    *(uint8_t*)0x7fff001fc99c = 0x1;
    *(uint8_t*)0x7fff001fc99b = 0x80;
    *(uint8_t*)0x7fff001fc99a = 0x18;
    *(uint8_t*)0x7fff001fc999 = 0x5f;
    *(uint64_t*)0x7fff001fc998 = v43259;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc997 = 0x3d;
    *(uint8_t*)0x7fff001fc996 = 0xba;
    *(uint8_t*)0x7fff001fc995 = 0xe1;
    *(uint8_t*)0x7fff001fc994 = 0x58;
    *(uint8_t*)0x7fff001fc993 = 0x2e;
    *(uint8_t*)0x7fff001fc992 = 0x83;
    *(uint8_t*)0x7fff001fc991 = 0x6;
    *(uint64_t*)0x7fff001fc990 = v43107;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc98f = 0x0;
    *(uint8_t*)0x7fff001fc98e = 0x0;
    *(uint8_t*)0x7fff001fc98d = 0x0;
    *(uint8_t*)0x7fff001fc98c = 0x0;
    *(uint8_t*)0x7fff001fc98b = 0x0;
    *(uint8_t*)0x7fff001fc98a = 0x0;
    *(uint8_t*)0x7fff001fc989 = 0x0;
    *(uint64_t*)0x7fff001fc988 = v43153;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc987 = 0x81;
    *(uint8_t*)0x7fff001fc986 = 0xaf;
    *(uint8_t*)0x7fff001fc985 = 0x6d;
    *(uint8_t*)0x7fff001fc984 = 0xbf;
    *(uint8_t*)0x7fff001fc983 = 0x49;
    *(uint8_t*)0x7fff001fc982 = 0x21;
    *(uint8_t*)0x7fff001fc981 = 0x46;
    *(uint64_t*)0x7fff001fc980 = v43213;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc95f = 0x0;
    *(uint8_t*)0x7fff001fc95e = 0x0;
    *(uint8_t*)0x7fff001fc95d = 0x0;
    *(uint8_t*)0x7fff001fc95c = 0x1;
    *(uint8_t*)0x7fff001fc95b = 0x80;
    *(uint8_t*)0x7fff001fc95a = 0x3;
    *(uint8_t*)0x7fff001fc959 = 0x2c;
    *(uint64_t*)0x7fff001fc958 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc957 = 0x0;
    *(uint8_t*)0x7fff001fc956 = 0x0;
    *(uint8_t*)0x7fff001fc955 = 0x0;
    *(uint8_t*)0x7fff001fc954 = 0x1;
    *(uint8_t*)0x7fff001fc953 = 0x80;
    *(uint8_t*)0x7fff001fc952 = 0x3;
    *(uint8_t*)0x7fff001fc951 = 0x2b;
    *(uint64_t*)0x7fff001fc950 = v43511;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc94f = 0x0;
    *(uint8_t*)0x7fff001fc94e = 0x0;
    *(uint8_t*)0x7fff001fc94d = 0x0;
    *(uint8_t*)0x7fff001fc94c = 0x0;
    *(uint8_t*)0x7fff001fc94b = 0x0;
    *(uint8_t*)0x7fff001fc94a = 0x0;
    *(uint8_t*)0x7fff001fc949 = 0x0;
    *(uint64_t*)0x7fff001fc948 = v43496;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc947 = t839;
    *(uint8_t*)0x7fff001fc946 = t840;
    *(uint8_t*)0x7fff001fc945 = t841;
    *(uint8_t*)0x7fff001fc944 = t842;
    *(uint8_t*)0x7fff001fc943 = t843;
    *(uint8_t*)0x7fff001fc942 = t844;
    *(uint8_t*)0x7fff001fc941 = t845;
    *(uint64_t*)0x7fff001fc940 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc93f = 0x0;
    *(uint8_t*)0x7fff001fc93e = 0x0;
    *(uint8_t*)0x7fff001fc93d = 0x0;
    *(uint8_t*)0x7fff001fc93c = 0x1;
    *(uint8_t*)0x7fff001fc93b = 0x80;
    *(uint8_t*)0x7fff001fc93a = 0x18;
    *(uint8_t*)0x7fff001fc939 = 0x5f;
    *(uint64_t*)0x7fff001fc938 = v43527;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc937 = 0x3d;
    *(uint8_t*)0x7fff001fc936 = 0xba;
    *(uint8_t*)0x7fff001fc935 = 0xe1;
    *(uint8_t*)0x7fff001fc934 = 0x58;
    *(uint8_t*)0x7fff001fc933 = 0x2e;
    *(uint8_t*)0x7fff001fc932 = 0x83;
    *(uint8_t*)0x7fff001fc931 = 0x6;
    *(uint64_t*)0x7fff001fc930 = v43375;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc92f = 0x0;
    *(uint8_t*)0x7fff001fc92e = 0x0;
    *(uint8_t*)0x7fff001fc92d = 0x0;
    *(uint8_t*)0x7fff001fc92c = 0x0;
    *(uint8_t*)0x7fff001fc92b = 0x0;
    *(uint8_t*)0x7fff001fc92a = 0x0;
    *(uint8_t*)0x7fff001fc929 = 0x0;
    *(uint64_t*)0x7fff001fc928 = v43421;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc927 = 0x81;
    *(uint8_t*)0x7fff001fc926 = 0xaf;
    *(uint8_t*)0x7fff001fc925 = 0x6d;
    *(uint8_t*)0x7fff001fc924 = 0xbf;
    *(uint8_t*)0x7fff001fc923 = 0x49;
    *(uint8_t*)0x7fff001fc922 = 0x21;
    *(uint8_t*)0x7fff001fc921 = 0x46;
    *(uint64_t*)0x7fff001fc920 = v43481;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc8ff = 0x0;
    *(uint8_t*)0x7fff001fc8fe = 0x0;
    *(uint8_t*)0x7fff001fc8fd = 0x0;
    *(uint8_t*)0x7fff001fc8fc = 0x1;
    *(uint8_t*)0x7fff001fc8fb = 0x80;
    *(uint8_t*)0x7fff001fc8fa = 0x3;
    *(uint8_t*)0x7fff001fc8f9 = 0x2c;
    *(uint64_t*)0x7fff001fc8f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc8f7 = 0x0;
    *(uint8_t*)0x7fff001fc8f6 = 0x0;
    *(uint8_t*)0x7fff001fc8f5 = 0x0;
    *(uint8_t*)0x7fff001fc8f4 = 0x1;
    *(uint8_t*)0x7fff001fc8f3 = 0x80;
    *(uint8_t*)0x7fff001fc8f2 = 0x3;
    *(uint8_t*)0x7fff001fc8f1 = 0x2b;
    *(uint64_t*)0x7fff001fc8f0 = v43779;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc8ef = 0x0;
    *(uint8_t*)0x7fff001fc8ee = 0x0;
    *(uint8_t*)0x7fff001fc8ed = 0x0;
    *(uint8_t*)0x7fff001fc8ec = 0x0;
    *(uint8_t*)0x7fff001fc8eb = 0x0;
    *(uint8_t*)0x7fff001fc8ea = 0x0;
    *(uint8_t*)0x7fff001fc8e9 = 0x0;
    *(uint64_t*)0x7fff001fc8e8 = v43764;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc8e7 = t839;
    *(uint8_t*)0x7fff001fc8e6 = t840;
    *(uint8_t*)0x7fff001fc8e5 = t841;
    *(uint8_t*)0x7fff001fc8e4 = t842;
    *(uint8_t*)0x7fff001fc8e3 = t843;
    *(uint8_t*)0x7fff001fc8e2 = t844;
    *(uint8_t*)0x7fff001fc8e1 = t845;
    *(uint64_t*)0x7fff001fc8e0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc8df = 0x0;
    *(uint8_t*)0x7fff001fc8de = 0x0;
    *(uint8_t*)0x7fff001fc8dd = 0x0;
    *(uint8_t*)0x7fff001fc8dc = 0x1;
    *(uint8_t*)0x7fff001fc8db = 0x80;
    *(uint8_t*)0x7fff001fc8da = 0x18;
    *(uint8_t*)0x7fff001fc8d9 = 0x5f;
    *(uint64_t*)0x7fff001fc8d8 = v43795;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc8d7 = 0x3d;
    *(uint8_t*)0x7fff001fc8d6 = 0xba;
    *(uint8_t*)0x7fff001fc8d5 = 0xe1;
    *(uint8_t*)0x7fff001fc8d4 = 0x58;
    *(uint8_t*)0x7fff001fc8d3 = 0x2e;
    *(uint8_t*)0x7fff001fc8d2 = 0x83;
    *(uint8_t*)0x7fff001fc8d1 = 0x6;
    *(uint64_t*)0x7fff001fc8d0 = v43643;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc8cf = 0x0;
    *(uint8_t*)0x7fff001fc8ce = 0x0;
    *(uint8_t*)0x7fff001fc8cd = 0x0;
    *(uint8_t*)0x7fff001fc8cc = 0x0;
    *(uint8_t*)0x7fff001fc8cb = 0x0;
    *(uint8_t*)0x7fff001fc8ca = 0x0;
    *(uint8_t*)0x7fff001fc8c9 = 0x0;
    *(uint64_t*)0x7fff001fc8c8 = v43689;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc8c7 = 0x81;
    *(uint8_t*)0x7fff001fc8c6 = 0xaf;
    *(uint8_t*)0x7fff001fc8c5 = 0x6d;
    *(uint8_t*)0x7fff001fc8c4 = 0xbf;
    *(uint8_t*)0x7fff001fc8c3 = 0x49;
    *(uint8_t*)0x7fff001fc8c2 = 0x21;
    *(uint8_t*)0x7fff001fc8c1 = 0x46;
    *(uint64_t*)0x7fff001fc8c0 = v43749;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc89f = 0x0;
    *(uint8_t*)0x7fff001fc89e = 0x0;
    *(uint8_t*)0x7fff001fc89d = 0x0;
    *(uint8_t*)0x7fff001fc89c = 0x1;
    *(uint8_t*)0x7fff001fc89b = 0x80;
    *(uint8_t*)0x7fff001fc89a = 0x3;
    *(uint8_t*)0x7fff001fc899 = 0x2c;
    *(uint64_t*)0x7fff001fc898 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc897 = 0x0;
    *(uint8_t*)0x7fff001fc896 = 0x0;
    *(uint8_t*)0x7fff001fc895 = 0x0;
    *(uint8_t*)0x7fff001fc894 = 0x1;
    *(uint8_t*)0x7fff001fc893 = 0x80;
    *(uint8_t*)0x7fff001fc892 = 0x3;
    *(uint8_t*)0x7fff001fc891 = 0x2b;
    *(uint64_t*)0x7fff001fc890 = v44047;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc88f = 0x0;
    *(uint8_t*)0x7fff001fc88e = 0x0;
    *(uint8_t*)0x7fff001fc88d = 0x0;
    *(uint8_t*)0x7fff001fc88c = 0x0;
    *(uint8_t*)0x7fff001fc88b = 0x0;
    *(uint8_t*)0x7fff001fc88a = 0x0;
    *(uint8_t*)0x7fff001fc889 = 0x0;
    *(uint64_t*)0x7fff001fc888 = v44032;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc887 = t839;
    *(uint8_t*)0x7fff001fc886 = t840;
    *(uint8_t*)0x7fff001fc885 = t841;
    *(uint8_t*)0x7fff001fc884 = t842;
    *(uint8_t*)0x7fff001fc883 = t843;
    *(uint8_t*)0x7fff001fc882 = t844;
    *(uint8_t*)0x7fff001fc881 = t845;
    *(uint64_t*)0x7fff001fc880 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc87f = 0x0;
    *(uint8_t*)0x7fff001fc87e = 0x0;
    *(uint8_t*)0x7fff001fc87d = 0x0;
    *(uint8_t*)0x7fff001fc87c = 0x1;
    *(uint8_t*)0x7fff001fc87b = 0x80;
    *(uint8_t*)0x7fff001fc87a = 0x18;
    *(uint8_t*)0x7fff001fc879 = 0x5f;
    *(uint64_t*)0x7fff001fc878 = v44063;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc877 = 0x3d;
    *(uint8_t*)0x7fff001fc876 = 0xba;
    *(uint8_t*)0x7fff001fc875 = 0xe1;
    *(uint8_t*)0x7fff001fc874 = 0x58;
    *(uint8_t*)0x7fff001fc873 = 0x2e;
    *(uint8_t*)0x7fff001fc872 = 0x83;
    *(uint8_t*)0x7fff001fc871 = 0x6;
    *(uint64_t*)0x7fff001fc870 = v43911;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc86f = 0x0;
    *(uint8_t*)0x7fff001fc86e = 0x0;
    *(uint8_t*)0x7fff001fc86d = 0x0;
    *(uint8_t*)0x7fff001fc86c = 0x0;
    *(uint8_t*)0x7fff001fc86b = 0x0;
    *(uint8_t*)0x7fff001fc86a = 0x0;
    *(uint8_t*)0x7fff001fc869 = 0x0;
    *(uint64_t*)0x7fff001fc868 = v43957;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc867 = 0x81;
    *(uint8_t*)0x7fff001fc866 = 0xaf;
    *(uint8_t*)0x7fff001fc865 = 0x6d;
    *(uint8_t*)0x7fff001fc864 = 0xbf;
    *(uint8_t*)0x7fff001fc863 = 0x49;
    *(uint8_t*)0x7fff001fc862 = 0x21;
    *(uint8_t*)0x7fff001fc861 = 0x46;
    *(uint64_t*)0x7fff001fc860 = v44017;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc83f = 0x0;
    *(uint8_t*)0x7fff001fc83e = 0x0;
    *(uint8_t*)0x7fff001fc83d = 0x0;
    *(uint8_t*)0x7fff001fc83c = 0x1;
    *(uint8_t*)0x7fff001fc83b = 0x80;
    *(uint8_t*)0x7fff001fc83a = 0x3;
    *(uint8_t*)0x7fff001fc839 = 0x2c;
    *(uint64_t*)0x7fff001fc838 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc837 = 0x0;
    *(uint8_t*)0x7fff001fc836 = 0x0;
    *(uint8_t*)0x7fff001fc835 = 0x0;
    *(uint8_t*)0x7fff001fc834 = 0x1;
    *(uint8_t*)0x7fff001fc833 = 0x80;
    *(uint8_t*)0x7fff001fc832 = 0x3;
    *(uint8_t*)0x7fff001fc831 = 0x2b;
    *(uint64_t*)0x7fff001fc830 = v44315;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc82f = 0x0;
    *(uint8_t*)0x7fff001fc82e = 0x0;
    *(uint8_t*)0x7fff001fc82d = 0x0;
    *(uint8_t*)0x7fff001fc82c = 0x0;
    *(uint8_t*)0x7fff001fc82b = 0x0;
    *(uint8_t*)0x7fff001fc82a = 0x0;
    *(uint8_t*)0x7fff001fc829 = 0x0;
    *(uint64_t*)0x7fff001fc828 = v44300;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc827 = t839;
    *(uint8_t*)0x7fff001fc826 = t840;
    *(uint8_t*)0x7fff001fc825 = t841;
    *(uint8_t*)0x7fff001fc824 = t842;
    *(uint8_t*)0x7fff001fc823 = t843;
    *(uint8_t*)0x7fff001fc822 = t844;
    *(uint8_t*)0x7fff001fc821 = t845;
    *(uint64_t*)0x7fff001fc820 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc81f = 0x0;
    *(uint8_t*)0x7fff001fc81e = 0x0;
    *(uint8_t*)0x7fff001fc81d = 0x0;
    *(uint8_t*)0x7fff001fc81c = 0x1;
    *(uint8_t*)0x7fff001fc81b = 0x80;
    *(uint8_t*)0x7fff001fc81a = 0x18;
    *(uint8_t*)0x7fff001fc819 = 0x5f;
    *(uint64_t*)0x7fff001fc818 = v44331;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc817 = 0x3d;
    *(uint8_t*)0x7fff001fc816 = 0xba;
    *(uint8_t*)0x7fff001fc815 = 0xe1;
    *(uint8_t*)0x7fff001fc814 = 0x58;
    *(uint8_t*)0x7fff001fc813 = 0x2e;
    *(uint8_t*)0x7fff001fc812 = 0x83;
    *(uint8_t*)0x7fff001fc811 = 0x6;
    *(uint64_t*)0x7fff001fc810 = v44179;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc80f = 0x0;
    *(uint8_t*)0x7fff001fc80e = 0x0;
    *(uint8_t*)0x7fff001fc80d = 0x0;
    *(uint8_t*)0x7fff001fc80c = 0x0;
    *(uint8_t*)0x7fff001fc80b = 0x0;
    *(uint8_t*)0x7fff001fc80a = 0x0;
    *(uint8_t*)0x7fff001fc809 = 0x0;
    *(uint64_t*)0x7fff001fc808 = v44225;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc807 = 0x81;
    *(uint8_t*)0x7fff001fc806 = 0xaf;
    *(uint8_t*)0x7fff001fc805 = 0x6d;
    *(uint8_t*)0x7fff001fc804 = 0xbf;
    *(uint8_t*)0x7fff001fc803 = 0x49;
    *(uint8_t*)0x7fff001fc802 = 0x21;
    *(uint8_t*)0x7fff001fc801 = 0x46;
    *(uint64_t*)0x7fff001fc800 = v44285;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc7df = 0x0;
    *(uint8_t*)0x7fff001fc7de = 0x0;
    *(uint8_t*)0x7fff001fc7dd = 0x0;
    *(uint8_t*)0x7fff001fc7dc = 0x1;
    *(uint8_t*)0x7fff001fc7db = 0x80;
    *(uint8_t*)0x7fff001fc7da = 0x3;
    *(uint8_t*)0x7fff001fc7d9 = 0x2c;
    *(uint64_t*)0x7fff001fc7d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc7d7 = 0x0;
    *(uint8_t*)0x7fff001fc7d6 = 0x0;
    *(uint8_t*)0x7fff001fc7d5 = 0x0;
    *(uint8_t*)0x7fff001fc7d4 = 0x1;
    *(uint8_t*)0x7fff001fc7d3 = 0x80;
    *(uint8_t*)0x7fff001fc7d2 = 0x3;
    *(uint8_t*)0x7fff001fc7d1 = 0x2b;
    *(uint64_t*)0x7fff001fc7d0 = v44583;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc7cf = 0x0;
    *(uint8_t*)0x7fff001fc7ce = 0x0;
    *(uint8_t*)0x7fff001fc7cd = 0x0;
    *(uint8_t*)0x7fff001fc7cc = 0x0;
    *(uint8_t*)0x7fff001fc7cb = 0x0;
    *(uint8_t*)0x7fff001fc7ca = 0x0;
    *(uint8_t*)0x7fff001fc7c9 = 0x0;
    *(uint64_t*)0x7fff001fc7c8 = v44568;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc7c7 = t839;
    *(uint8_t*)0x7fff001fc7c6 = t840;
    *(uint8_t*)0x7fff001fc7c5 = t841;
    *(uint8_t*)0x7fff001fc7c4 = t842;
    *(uint8_t*)0x7fff001fc7c3 = t843;
    *(uint8_t*)0x7fff001fc7c2 = t844;
    *(uint8_t*)0x7fff001fc7c1 = t845;
    *(uint64_t*)0x7fff001fc7c0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc7bf = 0x0;
    *(uint8_t*)0x7fff001fc7be = 0x0;
    *(uint8_t*)0x7fff001fc7bd = 0x0;
    *(uint8_t*)0x7fff001fc7bc = 0x1;
    *(uint8_t*)0x7fff001fc7bb = 0x80;
    *(uint8_t*)0x7fff001fc7ba = 0x18;
    *(uint8_t*)0x7fff001fc7b9 = 0x5f;
    *(uint64_t*)0x7fff001fc7b8 = v44599;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc7b7 = 0x3d;
    *(uint8_t*)0x7fff001fc7b6 = 0xba;
    *(uint8_t*)0x7fff001fc7b5 = 0xe1;
    *(uint8_t*)0x7fff001fc7b4 = 0x58;
    *(uint8_t*)0x7fff001fc7b3 = 0x2e;
    *(uint8_t*)0x7fff001fc7b2 = 0x83;
    *(uint8_t*)0x7fff001fc7b1 = 0x6;
    *(uint64_t*)0x7fff001fc7b0 = v44447;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc7af = 0x0;
    *(uint8_t*)0x7fff001fc7ae = 0x0;
    *(uint8_t*)0x7fff001fc7ad = 0x0;
    *(uint8_t*)0x7fff001fc7ac = 0x0;
    *(uint8_t*)0x7fff001fc7ab = 0x0;
    *(uint8_t*)0x7fff001fc7aa = 0x0;
    *(uint8_t*)0x7fff001fc7a9 = 0x0;
    *(uint64_t*)0x7fff001fc7a8 = v44493;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc7a7 = 0x81;
    *(uint8_t*)0x7fff001fc7a6 = 0xaf;
    *(uint8_t*)0x7fff001fc7a5 = 0x6d;
    *(uint8_t*)0x7fff001fc7a4 = 0xbf;
    *(uint8_t*)0x7fff001fc7a3 = 0x49;
    *(uint8_t*)0x7fff001fc7a2 = 0x21;
    *(uint8_t*)0x7fff001fc7a1 = 0x46;
    *(uint64_t*)0x7fff001fc7a0 = v44553;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc77f = 0x0;
    *(uint8_t*)0x7fff001fc77e = 0x0;
    *(uint8_t*)0x7fff001fc77d = 0x0;
    *(uint8_t*)0x7fff001fc77c = 0x1;
    *(uint8_t*)0x7fff001fc77b = 0x80;
    *(uint8_t*)0x7fff001fc77a = 0x3;
    *(uint8_t*)0x7fff001fc779 = 0x2c;
    *(uint64_t*)0x7fff001fc778 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc777 = 0x0;
    *(uint8_t*)0x7fff001fc776 = 0x0;
    *(uint8_t*)0x7fff001fc775 = 0x0;
    *(uint8_t*)0x7fff001fc774 = 0x1;
    *(uint8_t*)0x7fff001fc773 = 0x80;
    *(uint8_t*)0x7fff001fc772 = 0x3;
    *(uint8_t*)0x7fff001fc771 = 0x2b;
    *(uint64_t*)0x7fff001fc770 = v44851;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc76f = 0x0;
    *(uint8_t*)0x7fff001fc76e = 0x0;
    *(uint8_t*)0x7fff001fc76d = 0x0;
    *(uint8_t*)0x7fff001fc76c = 0x0;
    *(uint8_t*)0x7fff001fc76b = 0x0;
    *(uint8_t*)0x7fff001fc76a = 0x0;
    *(uint8_t*)0x7fff001fc769 = 0x0;
    *(uint64_t*)0x7fff001fc768 = v44836;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc767 = t839;
    *(uint8_t*)0x7fff001fc766 = t840;
    *(uint8_t*)0x7fff001fc765 = t841;
    *(uint8_t*)0x7fff001fc764 = t842;
    *(uint8_t*)0x7fff001fc763 = t843;
    *(uint8_t*)0x7fff001fc762 = t844;
    *(uint8_t*)0x7fff001fc761 = t845;
    *(uint64_t*)0x7fff001fc760 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc75f = 0x0;
    *(uint8_t*)0x7fff001fc75e = 0x0;
    *(uint8_t*)0x7fff001fc75d = 0x0;
    *(uint8_t*)0x7fff001fc75c = 0x1;
    *(uint8_t*)0x7fff001fc75b = 0x80;
    *(uint8_t*)0x7fff001fc75a = 0x18;
    *(uint8_t*)0x7fff001fc759 = 0x5f;
    *(uint64_t*)0x7fff001fc758 = v44867;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc757 = 0x3d;
    *(uint8_t*)0x7fff001fc756 = 0xba;
    *(uint8_t*)0x7fff001fc755 = 0xe1;
    *(uint8_t*)0x7fff001fc754 = 0x58;
    *(uint8_t*)0x7fff001fc753 = 0x2e;
    *(uint8_t*)0x7fff001fc752 = 0x83;
    *(uint8_t*)0x7fff001fc751 = 0x6;
    *(uint64_t*)0x7fff001fc750 = v44715;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc74f = 0x0;
    *(uint8_t*)0x7fff001fc74e = 0x0;
    *(uint8_t*)0x7fff001fc74d = 0x0;
    *(uint8_t*)0x7fff001fc74c = 0x0;
    *(uint8_t*)0x7fff001fc74b = 0x0;
    *(uint8_t*)0x7fff001fc74a = 0x0;
    *(uint8_t*)0x7fff001fc749 = 0x0;
    *(uint64_t*)0x7fff001fc748 = v44761;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc747 = 0x81;
    *(uint8_t*)0x7fff001fc746 = 0xaf;
    *(uint8_t*)0x7fff001fc745 = 0x6d;
    *(uint8_t*)0x7fff001fc744 = 0xbf;
    *(uint8_t*)0x7fff001fc743 = 0x49;
    *(uint8_t*)0x7fff001fc742 = 0x21;
    *(uint8_t*)0x7fff001fc741 = 0x46;
    *(uint64_t*)0x7fff001fc740 = v44821;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc71f = 0x0;
    *(uint8_t*)0x7fff001fc71e = 0x0;
    *(uint8_t*)0x7fff001fc71d = 0x0;
    *(uint8_t*)0x7fff001fc71c = 0x1;
    *(uint8_t*)0x7fff001fc71b = 0x80;
    *(uint8_t*)0x7fff001fc71a = 0x3;
    *(uint8_t*)0x7fff001fc719 = 0x2c;
    *(uint64_t*)0x7fff001fc718 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc717 = 0x0;
    *(uint8_t*)0x7fff001fc716 = 0x0;
    *(uint8_t*)0x7fff001fc715 = 0x0;
    *(uint8_t*)0x7fff001fc714 = 0x1;
    *(uint8_t*)0x7fff001fc713 = 0x80;
    *(uint8_t*)0x7fff001fc712 = 0x3;
    *(uint8_t*)0x7fff001fc711 = 0x2b;
    *(uint64_t*)0x7fff001fc710 = v45119;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc70f = 0x0;
    *(uint8_t*)0x7fff001fc70e = 0x0;
    *(uint8_t*)0x7fff001fc70d = 0x0;
    *(uint8_t*)0x7fff001fc70c = 0x0;
    *(uint8_t*)0x7fff001fc70b = 0x0;
    *(uint8_t*)0x7fff001fc70a = 0x0;
    *(uint8_t*)0x7fff001fc709 = 0x0;
    *(uint64_t*)0x7fff001fc708 = v45104;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc707 = t839;
    *(uint8_t*)0x7fff001fc706 = t840;
    *(uint8_t*)0x7fff001fc705 = t841;
    *(uint8_t*)0x7fff001fc704 = t842;
    *(uint8_t*)0x7fff001fc703 = t843;
    *(uint8_t*)0x7fff001fc702 = t844;
    *(uint8_t*)0x7fff001fc701 = t845;
    *(uint64_t*)0x7fff001fc700 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc6ff = 0x0;
    *(uint8_t*)0x7fff001fc6fe = 0x0;
    *(uint8_t*)0x7fff001fc6fd = 0x0;
    *(uint8_t*)0x7fff001fc6fc = 0x1;
    *(uint8_t*)0x7fff001fc6fb = 0x80;
    *(uint8_t*)0x7fff001fc6fa = 0x18;
    *(uint8_t*)0x7fff001fc6f9 = 0x5f;
    *(uint64_t*)0x7fff001fc6f8 = v45135;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc6f7 = 0x3d;
    *(uint8_t*)0x7fff001fc6f6 = 0xba;
    *(uint8_t*)0x7fff001fc6f5 = 0xe1;
    *(uint8_t*)0x7fff001fc6f4 = 0x58;
    *(uint8_t*)0x7fff001fc6f3 = 0x2e;
    *(uint8_t*)0x7fff001fc6f2 = 0x83;
    *(uint8_t*)0x7fff001fc6f1 = 0x6;
    *(uint64_t*)0x7fff001fc6f0 = v44983;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc6ef = 0x0;
    *(uint8_t*)0x7fff001fc6ee = 0x0;
    *(uint8_t*)0x7fff001fc6ed = 0x0;
    *(uint8_t*)0x7fff001fc6ec = 0x0;
    *(uint8_t*)0x7fff001fc6eb = 0x0;
    *(uint8_t*)0x7fff001fc6ea = 0x0;
    *(uint8_t*)0x7fff001fc6e9 = 0x0;
    *(uint64_t*)0x7fff001fc6e8 = v45029;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc6e7 = 0x81;
    *(uint8_t*)0x7fff001fc6e6 = 0xaf;
    *(uint8_t*)0x7fff001fc6e5 = 0x6d;
    *(uint8_t*)0x7fff001fc6e4 = 0xbf;
    *(uint8_t*)0x7fff001fc6e3 = 0x49;
    *(uint8_t*)0x7fff001fc6e2 = 0x21;
    *(uint8_t*)0x7fff001fc6e1 = 0x46;
    *(uint64_t*)0x7fff001fc6e0 = v45089;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc6bf = 0x0;
    *(uint8_t*)0x7fff001fc6be = 0x0;
    *(uint8_t*)0x7fff001fc6bd = 0x0;
    *(uint8_t*)0x7fff001fc6bc = 0x1;
    *(uint8_t*)0x7fff001fc6bb = 0x80;
    *(uint8_t*)0x7fff001fc6ba = 0x3;
    *(uint8_t*)0x7fff001fc6b9 = 0x2c;
    *(uint64_t*)0x7fff001fc6b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc6b7 = 0x0;
    *(uint8_t*)0x7fff001fc6b6 = 0x0;
    *(uint8_t*)0x7fff001fc6b5 = 0x0;
    *(uint8_t*)0x7fff001fc6b4 = 0x1;
    *(uint8_t*)0x7fff001fc6b3 = 0x80;
    *(uint8_t*)0x7fff001fc6b2 = 0x3;
    *(uint8_t*)0x7fff001fc6b1 = 0x2b;
    *(uint64_t*)0x7fff001fc6b0 = v45387;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc6af = 0x0;
    *(uint8_t*)0x7fff001fc6ae = 0x0;
    *(uint8_t*)0x7fff001fc6ad = 0x0;
    *(uint8_t*)0x7fff001fc6ac = 0x0;
    *(uint8_t*)0x7fff001fc6ab = 0x0;
    *(uint8_t*)0x7fff001fc6aa = 0x0;
    *(uint8_t*)0x7fff001fc6a9 = 0x0;
    *(uint64_t*)0x7fff001fc6a8 = v45372;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc6a7 = t839;
    *(uint8_t*)0x7fff001fc6a6 = t840;
    *(uint8_t*)0x7fff001fc6a5 = t841;
    *(uint8_t*)0x7fff001fc6a4 = t842;
    *(uint8_t*)0x7fff001fc6a3 = t843;
    *(uint8_t*)0x7fff001fc6a2 = t844;
    *(uint8_t*)0x7fff001fc6a1 = t845;
    *(uint64_t*)0x7fff001fc6a0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc69f = 0x0;
    *(uint8_t*)0x7fff001fc69e = 0x0;
    *(uint8_t*)0x7fff001fc69d = 0x0;
    *(uint8_t*)0x7fff001fc69c = 0x1;
    *(uint8_t*)0x7fff001fc69b = 0x80;
    *(uint8_t*)0x7fff001fc69a = 0x18;
    *(uint8_t*)0x7fff001fc699 = 0x5f;
    *(uint64_t*)0x7fff001fc698 = v45403;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc697 = 0x3d;
    *(uint8_t*)0x7fff001fc696 = 0xba;
    *(uint8_t*)0x7fff001fc695 = 0xe1;
    *(uint8_t*)0x7fff001fc694 = 0x58;
    *(uint8_t*)0x7fff001fc693 = 0x2e;
    *(uint8_t*)0x7fff001fc692 = 0x83;
    *(uint8_t*)0x7fff001fc691 = 0x6;
    *(uint64_t*)0x7fff001fc690 = v45251;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc68f = 0x0;
    *(uint8_t*)0x7fff001fc68e = 0x0;
    *(uint8_t*)0x7fff001fc68d = 0x0;
    *(uint8_t*)0x7fff001fc68c = 0x0;
    *(uint8_t*)0x7fff001fc68b = 0x0;
    *(uint8_t*)0x7fff001fc68a = 0x0;
    *(uint8_t*)0x7fff001fc689 = 0x0;
    *(uint64_t*)0x7fff001fc688 = v45297;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc687 = 0x81;
    *(uint8_t*)0x7fff001fc686 = 0xaf;
    *(uint8_t*)0x7fff001fc685 = 0x6d;
    *(uint8_t*)0x7fff001fc684 = 0xbf;
    *(uint8_t*)0x7fff001fc683 = 0x49;
    *(uint8_t*)0x7fff001fc682 = 0x21;
    *(uint8_t*)0x7fff001fc681 = 0x46;
    *(uint64_t*)0x7fff001fc680 = v45357;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc65f = 0x0;
    *(uint8_t*)0x7fff001fc65e = 0x0;
    *(uint8_t*)0x7fff001fc65d = 0x0;
    *(uint8_t*)0x7fff001fc65c = 0x1;
    *(uint8_t*)0x7fff001fc65b = 0x80;
    *(uint8_t*)0x7fff001fc65a = 0x3;
    *(uint8_t*)0x7fff001fc659 = 0x2c;
    *(uint64_t*)0x7fff001fc658 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc657 = 0x0;
    *(uint8_t*)0x7fff001fc656 = 0x0;
    *(uint8_t*)0x7fff001fc655 = 0x0;
    *(uint8_t*)0x7fff001fc654 = 0x1;
    *(uint8_t*)0x7fff001fc653 = 0x80;
    *(uint8_t*)0x7fff001fc652 = 0x3;
    *(uint8_t*)0x7fff001fc651 = 0x2b;
    *(uint64_t*)0x7fff001fc650 = v45655;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc64f = 0x0;
    *(uint8_t*)0x7fff001fc64e = 0x0;
    *(uint8_t*)0x7fff001fc64d = 0x0;
    *(uint8_t*)0x7fff001fc64c = 0x0;
    *(uint8_t*)0x7fff001fc64b = 0x0;
    *(uint8_t*)0x7fff001fc64a = 0x0;
    *(uint8_t*)0x7fff001fc649 = 0x0;
    *(uint64_t*)0x7fff001fc648 = v45640;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc647 = t839;
    *(uint8_t*)0x7fff001fc646 = t840;
    *(uint8_t*)0x7fff001fc645 = t841;
    *(uint8_t*)0x7fff001fc644 = t842;
    *(uint8_t*)0x7fff001fc643 = t843;
    *(uint8_t*)0x7fff001fc642 = t844;
    *(uint8_t*)0x7fff001fc641 = t845;
    *(uint64_t*)0x7fff001fc640 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc63f = 0x0;
    *(uint8_t*)0x7fff001fc63e = 0x0;
    *(uint8_t*)0x7fff001fc63d = 0x0;
    *(uint8_t*)0x7fff001fc63c = 0x1;
    *(uint8_t*)0x7fff001fc63b = 0x80;
    *(uint8_t*)0x7fff001fc63a = 0x18;
    *(uint8_t*)0x7fff001fc639 = 0x5f;
    *(uint64_t*)0x7fff001fc638 = v45671;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc637 = 0x3d;
    *(uint8_t*)0x7fff001fc636 = 0xba;
    *(uint8_t*)0x7fff001fc635 = 0xe1;
    *(uint8_t*)0x7fff001fc634 = 0x58;
    *(uint8_t*)0x7fff001fc633 = 0x2e;
    *(uint8_t*)0x7fff001fc632 = 0x83;
    *(uint8_t*)0x7fff001fc631 = 0x6;
    *(uint64_t*)0x7fff001fc630 = v45519;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc62f = 0x0;
    *(uint8_t*)0x7fff001fc62e = 0x0;
    *(uint8_t*)0x7fff001fc62d = 0x0;
    *(uint8_t*)0x7fff001fc62c = 0x0;
    *(uint8_t*)0x7fff001fc62b = 0x0;
    *(uint8_t*)0x7fff001fc62a = 0x0;
    *(uint8_t*)0x7fff001fc629 = 0x0;
    *(uint64_t*)0x7fff001fc628 = v45565;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc627 = 0x81;
    *(uint8_t*)0x7fff001fc626 = 0xaf;
    *(uint8_t*)0x7fff001fc625 = 0x6d;
    *(uint8_t*)0x7fff001fc624 = 0xbf;
    *(uint8_t*)0x7fff001fc623 = 0x49;
    *(uint8_t*)0x7fff001fc622 = 0x21;
    *(uint8_t*)0x7fff001fc621 = 0x46;
    *(uint64_t*)0x7fff001fc620 = v45625;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc5ff = 0x0;
    *(uint8_t*)0x7fff001fc5fe = 0x0;
    *(uint8_t*)0x7fff001fc5fd = 0x0;
    *(uint8_t*)0x7fff001fc5fc = 0x1;
    *(uint8_t*)0x7fff001fc5fb = 0x80;
    *(uint8_t*)0x7fff001fc5fa = 0x3;
    *(uint8_t*)0x7fff001fc5f9 = 0x2c;
    *(uint64_t*)0x7fff001fc5f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc5f7 = 0x0;
    *(uint8_t*)0x7fff001fc5f6 = 0x0;
    *(uint8_t*)0x7fff001fc5f5 = 0x0;
    *(uint8_t*)0x7fff001fc5f4 = 0x1;
    *(uint8_t*)0x7fff001fc5f3 = 0x80;
    *(uint8_t*)0x7fff001fc5f2 = 0x3;
    *(uint8_t*)0x7fff001fc5f1 = 0x2b;
    *(uint64_t*)0x7fff001fc5f0 = v45923;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc5ef = 0x0;
    *(uint8_t*)0x7fff001fc5ee = 0x0;
    *(uint8_t*)0x7fff001fc5ed = 0x0;
    *(uint8_t*)0x7fff001fc5ec = 0x0;
    *(uint8_t*)0x7fff001fc5eb = 0x0;
    *(uint8_t*)0x7fff001fc5ea = 0x0;
    *(uint8_t*)0x7fff001fc5e9 = 0x0;
    *(uint64_t*)0x7fff001fc5e8 = v45908;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc5e7 = t839;
    *(uint8_t*)0x7fff001fc5e6 = t840;
    *(uint8_t*)0x7fff001fc5e5 = t841;
    *(uint8_t*)0x7fff001fc5e4 = t842;
    *(uint8_t*)0x7fff001fc5e3 = t843;
    *(uint8_t*)0x7fff001fc5e2 = t844;
    *(uint8_t*)0x7fff001fc5e1 = t845;
    *(uint64_t*)0x7fff001fc5e0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc5df = 0x0;
    *(uint8_t*)0x7fff001fc5de = 0x0;
    *(uint8_t*)0x7fff001fc5dd = 0x0;
    *(uint8_t*)0x7fff001fc5dc = 0x1;
    *(uint8_t*)0x7fff001fc5db = 0x80;
    *(uint8_t*)0x7fff001fc5da = 0x18;
    *(uint8_t*)0x7fff001fc5d9 = 0x5f;
    *(uint64_t*)0x7fff001fc5d8 = v45939;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc5d7 = 0x3d;
    *(uint8_t*)0x7fff001fc5d6 = 0xba;
    *(uint8_t*)0x7fff001fc5d5 = 0xe1;
    *(uint8_t*)0x7fff001fc5d4 = 0x58;
    *(uint8_t*)0x7fff001fc5d3 = 0x2e;
    *(uint8_t*)0x7fff001fc5d2 = 0x83;
    *(uint8_t*)0x7fff001fc5d1 = 0x6;
    *(uint64_t*)0x7fff001fc5d0 = v45787;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc5cf = 0x0;
    *(uint8_t*)0x7fff001fc5ce = 0x0;
    *(uint8_t*)0x7fff001fc5cd = 0x0;
    *(uint8_t*)0x7fff001fc5cc = 0x0;
    *(uint8_t*)0x7fff001fc5cb = 0x0;
    *(uint8_t*)0x7fff001fc5ca = 0x0;
    *(uint8_t*)0x7fff001fc5c9 = 0x0;
    *(uint64_t*)0x7fff001fc5c8 = v45833;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc5c7 = 0x81;
    *(uint8_t*)0x7fff001fc5c6 = 0xaf;
    *(uint8_t*)0x7fff001fc5c5 = 0x6d;
    *(uint8_t*)0x7fff001fc5c4 = 0xbf;
    *(uint8_t*)0x7fff001fc5c3 = 0x49;
    *(uint8_t*)0x7fff001fc5c2 = 0x21;
    *(uint8_t*)0x7fff001fc5c1 = 0x46;
    *(uint64_t*)0x7fff001fc5c0 = v45893;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc59f = 0x0;
    *(uint8_t*)0x7fff001fc59e = 0x0;
    *(uint8_t*)0x7fff001fc59d = 0x0;
    *(uint8_t*)0x7fff001fc59c = 0x1;
    *(uint8_t*)0x7fff001fc59b = 0x80;
    *(uint8_t*)0x7fff001fc59a = 0x3;
    *(uint8_t*)0x7fff001fc599 = 0x2c;
    *(uint64_t*)0x7fff001fc598 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc597 = 0x0;
    *(uint8_t*)0x7fff001fc596 = 0x0;
    *(uint8_t*)0x7fff001fc595 = 0x0;
    *(uint8_t*)0x7fff001fc594 = 0x1;
    *(uint8_t*)0x7fff001fc593 = 0x80;
    *(uint8_t*)0x7fff001fc592 = 0x3;
    *(uint8_t*)0x7fff001fc591 = 0x2b;
    *(uint64_t*)0x7fff001fc590 = v46191;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc58f = 0x0;
    *(uint8_t*)0x7fff001fc58e = 0x0;
    *(uint8_t*)0x7fff001fc58d = 0x0;
    *(uint8_t*)0x7fff001fc58c = 0x0;
    *(uint8_t*)0x7fff001fc58b = 0x0;
    *(uint8_t*)0x7fff001fc58a = 0x0;
    *(uint8_t*)0x7fff001fc589 = 0x0;
    *(uint64_t*)0x7fff001fc588 = v46176;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc587 = t839;
    *(uint8_t*)0x7fff001fc586 = t840;
    *(uint8_t*)0x7fff001fc585 = t841;
    *(uint8_t*)0x7fff001fc584 = t842;
    *(uint8_t*)0x7fff001fc583 = t843;
    *(uint8_t*)0x7fff001fc582 = t844;
    *(uint8_t*)0x7fff001fc581 = t845;
    *(uint64_t*)0x7fff001fc580 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc57f = 0x0;
    *(uint8_t*)0x7fff001fc57e = 0x0;
    *(uint8_t*)0x7fff001fc57d = 0x0;
    *(uint8_t*)0x7fff001fc57c = 0x1;
    *(uint8_t*)0x7fff001fc57b = 0x80;
    *(uint8_t*)0x7fff001fc57a = 0x18;
    *(uint8_t*)0x7fff001fc579 = 0x5f;
    *(uint64_t*)0x7fff001fc578 = v46207;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc577 = 0x3d;
    *(uint8_t*)0x7fff001fc576 = 0xba;
    *(uint8_t*)0x7fff001fc575 = 0xe1;
    *(uint8_t*)0x7fff001fc574 = 0x58;
    *(uint8_t*)0x7fff001fc573 = 0x2e;
    *(uint8_t*)0x7fff001fc572 = 0x83;
    *(uint8_t*)0x7fff001fc571 = 0x6;
    *(uint64_t*)0x7fff001fc570 = v46055;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc56f = 0x0;
    *(uint8_t*)0x7fff001fc56e = 0x0;
    *(uint8_t*)0x7fff001fc56d = 0x0;
    *(uint8_t*)0x7fff001fc56c = 0x0;
    *(uint8_t*)0x7fff001fc56b = 0x0;
    *(uint8_t*)0x7fff001fc56a = 0x0;
    *(uint8_t*)0x7fff001fc569 = 0x0;
    *(uint64_t*)0x7fff001fc568 = v46101;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc567 = 0x81;
    *(uint8_t*)0x7fff001fc566 = 0xaf;
    *(uint8_t*)0x7fff001fc565 = 0x6d;
    *(uint8_t*)0x7fff001fc564 = 0xbf;
    *(uint8_t*)0x7fff001fc563 = 0x49;
    *(uint8_t*)0x7fff001fc562 = 0x21;
    *(uint8_t*)0x7fff001fc561 = 0x46;
    *(uint64_t*)0x7fff001fc560 = v46161;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc53f = 0x0;
    *(uint8_t*)0x7fff001fc53e = 0x0;
    *(uint8_t*)0x7fff001fc53d = 0x0;
    *(uint8_t*)0x7fff001fc53c = 0x1;
    *(uint8_t*)0x7fff001fc53b = 0x80;
    *(uint8_t*)0x7fff001fc53a = 0x3;
    *(uint8_t*)0x7fff001fc539 = 0x2c;
    *(uint64_t*)0x7fff001fc538 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc537 = 0x0;
    *(uint8_t*)0x7fff001fc536 = 0x0;
    *(uint8_t*)0x7fff001fc535 = 0x0;
    *(uint8_t*)0x7fff001fc534 = 0x1;
    *(uint8_t*)0x7fff001fc533 = 0x80;
    *(uint8_t*)0x7fff001fc532 = 0x3;
    *(uint8_t*)0x7fff001fc531 = 0x2b;
    *(uint64_t*)0x7fff001fc530 = v46459;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc52f = 0x0;
    *(uint8_t*)0x7fff001fc52e = 0x0;
    *(uint8_t*)0x7fff001fc52d = 0x0;
    *(uint8_t*)0x7fff001fc52c = 0x0;
    *(uint8_t*)0x7fff001fc52b = 0x0;
    *(uint8_t*)0x7fff001fc52a = 0x0;
    *(uint8_t*)0x7fff001fc529 = 0x0;
    *(uint64_t*)0x7fff001fc528 = v46444;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc527 = t839;
    *(uint8_t*)0x7fff001fc526 = t840;
    *(uint8_t*)0x7fff001fc525 = t841;
    *(uint8_t*)0x7fff001fc524 = t842;
    *(uint8_t*)0x7fff001fc523 = t843;
    *(uint8_t*)0x7fff001fc522 = t844;
    *(uint8_t*)0x7fff001fc521 = t845;
    *(uint64_t*)0x7fff001fc520 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc51f = 0x0;
    *(uint8_t*)0x7fff001fc51e = 0x0;
    *(uint8_t*)0x7fff001fc51d = 0x0;
    *(uint8_t*)0x7fff001fc51c = 0x1;
    *(uint8_t*)0x7fff001fc51b = 0x80;
    *(uint8_t*)0x7fff001fc51a = 0x18;
    *(uint8_t*)0x7fff001fc519 = 0x5f;
    *(uint64_t*)0x7fff001fc518 = v46475;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc517 = 0x3d;
    *(uint8_t*)0x7fff001fc516 = 0xba;
    *(uint8_t*)0x7fff001fc515 = 0xe1;
    *(uint8_t*)0x7fff001fc514 = 0x58;
    *(uint8_t*)0x7fff001fc513 = 0x2e;
    *(uint8_t*)0x7fff001fc512 = 0x83;
    *(uint8_t*)0x7fff001fc511 = 0x6;
    *(uint64_t*)0x7fff001fc510 = v46323;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc50f = 0x0;
    *(uint8_t*)0x7fff001fc50e = 0x0;
    *(uint8_t*)0x7fff001fc50d = 0x0;
    *(uint8_t*)0x7fff001fc50c = 0x0;
    *(uint8_t*)0x7fff001fc50b = 0x0;
    *(uint8_t*)0x7fff001fc50a = 0x0;
    *(uint8_t*)0x7fff001fc509 = 0x0;
    *(uint64_t*)0x7fff001fc508 = v46369;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc507 = 0x81;
    *(uint8_t*)0x7fff001fc506 = 0xaf;
    *(uint8_t*)0x7fff001fc505 = 0x6d;
    *(uint8_t*)0x7fff001fc504 = 0xbf;
    *(uint8_t*)0x7fff001fc503 = 0x49;
    *(uint8_t*)0x7fff001fc502 = 0x21;
    *(uint8_t*)0x7fff001fc501 = 0x46;
    *(uint64_t*)0x7fff001fc500 = v46429;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc4df = 0x0;
    *(uint8_t*)0x7fff001fc4de = 0x0;
    *(uint8_t*)0x7fff001fc4dd = 0x0;
    *(uint8_t*)0x7fff001fc4dc = 0x1;
    *(uint8_t*)0x7fff001fc4db = 0x80;
    *(uint8_t*)0x7fff001fc4da = 0x3;
    *(uint8_t*)0x7fff001fc4d9 = 0x2c;
    *(uint64_t*)0x7fff001fc4d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc4d7 = 0x0;
    *(uint8_t*)0x7fff001fc4d6 = 0x0;
    *(uint8_t*)0x7fff001fc4d5 = 0x0;
    *(uint8_t*)0x7fff001fc4d4 = 0x1;
    *(uint8_t*)0x7fff001fc4d3 = 0x80;
    *(uint8_t*)0x7fff001fc4d2 = 0x3;
    *(uint8_t*)0x7fff001fc4d1 = 0x2b;
    *(uint64_t*)0x7fff001fc4d0 = v46727;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc4cf = 0x0;
    *(uint8_t*)0x7fff001fc4ce = 0x0;
    *(uint8_t*)0x7fff001fc4cd = 0x0;
    *(uint8_t*)0x7fff001fc4cc = 0x0;
    *(uint8_t*)0x7fff001fc4cb = 0x0;
    *(uint8_t*)0x7fff001fc4ca = 0x0;
    *(uint8_t*)0x7fff001fc4c9 = 0x0;
    *(uint64_t*)0x7fff001fc4c8 = v46712;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc4c7 = t839;
    *(uint8_t*)0x7fff001fc4c6 = t840;
    *(uint8_t*)0x7fff001fc4c5 = t841;
    *(uint8_t*)0x7fff001fc4c4 = t842;
    *(uint8_t*)0x7fff001fc4c3 = t843;
    *(uint8_t*)0x7fff001fc4c2 = t844;
    *(uint8_t*)0x7fff001fc4c1 = t845;
    *(uint64_t*)0x7fff001fc4c0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc4bf = 0x0;
    *(uint8_t*)0x7fff001fc4be = 0x0;
    *(uint8_t*)0x7fff001fc4bd = 0x0;
    *(uint8_t*)0x7fff001fc4bc = 0x1;
    *(uint8_t*)0x7fff001fc4bb = 0x80;
    *(uint8_t*)0x7fff001fc4ba = 0x18;
    *(uint8_t*)0x7fff001fc4b9 = 0x5f;
    *(uint64_t*)0x7fff001fc4b8 = v46743;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc4b7 = 0x3d;
    *(uint8_t*)0x7fff001fc4b6 = 0xba;
    *(uint8_t*)0x7fff001fc4b5 = 0xe1;
    *(uint8_t*)0x7fff001fc4b4 = 0x58;
    *(uint8_t*)0x7fff001fc4b3 = 0x2e;
    *(uint8_t*)0x7fff001fc4b2 = 0x83;
    *(uint8_t*)0x7fff001fc4b1 = 0x6;
    *(uint64_t*)0x7fff001fc4b0 = v46591;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc4af = 0x0;
    *(uint8_t*)0x7fff001fc4ae = 0x0;
    *(uint8_t*)0x7fff001fc4ad = 0x0;
    *(uint8_t*)0x7fff001fc4ac = 0x0;
    *(uint8_t*)0x7fff001fc4ab = 0x0;
    *(uint8_t*)0x7fff001fc4aa = 0x0;
    *(uint8_t*)0x7fff001fc4a9 = 0x0;
    *(uint64_t*)0x7fff001fc4a8 = v46637;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc4a7 = 0x81;
    *(uint8_t*)0x7fff001fc4a6 = 0xaf;
    *(uint8_t*)0x7fff001fc4a5 = 0x6d;
    *(uint8_t*)0x7fff001fc4a4 = 0xbf;
    *(uint8_t*)0x7fff001fc4a3 = 0x49;
    *(uint8_t*)0x7fff001fc4a2 = 0x21;
    *(uint8_t*)0x7fff001fc4a1 = 0x46;
    *(uint64_t*)0x7fff001fc4a0 = v46697;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc47f = 0x0;
    *(uint8_t*)0x7fff001fc47e = 0x0;
    *(uint8_t*)0x7fff001fc47d = 0x0;
    *(uint8_t*)0x7fff001fc47c = 0x1;
    *(uint8_t*)0x7fff001fc47b = 0x80;
    *(uint8_t*)0x7fff001fc47a = 0x3;
    *(uint8_t*)0x7fff001fc479 = 0x2c;
    *(uint64_t*)0x7fff001fc478 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc477 = 0x0;
    *(uint8_t*)0x7fff001fc476 = 0x0;
    *(uint8_t*)0x7fff001fc475 = 0x0;
    *(uint8_t*)0x7fff001fc474 = 0x1;
    *(uint8_t*)0x7fff001fc473 = 0x80;
    *(uint8_t*)0x7fff001fc472 = 0x3;
    *(uint8_t*)0x7fff001fc471 = 0x2b;
    *(uint64_t*)0x7fff001fc470 = v46995;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc46f = 0x0;
    *(uint8_t*)0x7fff001fc46e = 0x0;
    *(uint8_t*)0x7fff001fc46d = 0x0;
    *(uint8_t*)0x7fff001fc46c = 0x0;
    *(uint8_t*)0x7fff001fc46b = 0x0;
    *(uint8_t*)0x7fff001fc46a = 0x0;
    *(uint8_t*)0x7fff001fc469 = 0x0;
    *(uint64_t*)0x7fff001fc468 = v46980;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc467 = t839;
    *(uint8_t*)0x7fff001fc466 = t840;
    *(uint8_t*)0x7fff001fc465 = t841;
    *(uint8_t*)0x7fff001fc464 = t842;
    *(uint8_t*)0x7fff001fc463 = t843;
    *(uint8_t*)0x7fff001fc462 = t844;
    *(uint8_t*)0x7fff001fc461 = t845;
    *(uint64_t*)0x7fff001fc460 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc45f = 0x0;
    *(uint8_t*)0x7fff001fc45e = 0x0;
    *(uint8_t*)0x7fff001fc45d = 0x0;
    *(uint8_t*)0x7fff001fc45c = 0x1;
    *(uint8_t*)0x7fff001fc45b = 0x80;
    *(uint8_t*)0x7fff001fc45a = 0x18;
    *(uint8_t*)0x7fff001fc459 = 0x5f;
    *(uint64_t*)0x7fff001fc458 = v47011;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc457 = 0x3d;
    *(uint8_t*)0x7fff001fc456 = 0xba;
    *(uint8_t*)0x7fff001fc455 = 0xe1;
    *(uint8_t*)0x7fff001fc454 = 0x58;
    *(uint8_t*)0x7fff001fc453 = 0x2e;
    *(uint8_t*)0x7fff001fc452 = 0x83;
    *(uint8_t*)0x7fff001fc451 = 0x6;
    *(uint64_t*)0x7fff001fc450 = v46859;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc44f = 0x0;
    *(uint8_t*)0x7fff001fc44e = 0x0;
    *(uint8_t*)0x7fff001fc44d = 0x0;
    *(uint8_t*)0x7fff001fc44c = 0x0;
    *(uint8_t*)0x7fff001fc44b = 0x0;
    *(uint8_t*)0x7fff001fc44a = 0x0;
    *(uint8_t*)0x7fff001fc449 = 0x0;
    *(uint64_t*)0x7fff001fc448 = v46905;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc447 = 0x81;
    *(uint8_t*)0x7fff001fc446 = 0xaf;
    *(uint8_t*)0x7fff001fc445 = 0x6d;
    *(uint8_t*)0x7fff001fc444 = 0xbf;
    *(uint8_t*)0x7fff001fc443 = 0x49;
    *(uint8_t*)0x7fff001fc442 = 0x21;
    *(uint8_t*)0x7fff001fc441 = 0x46;
    *(uint64_t*)0x7fff001fc440 = v46965;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc41f = 0x0;
    *(uint8_t*)0x7fff001fc41e = 0x0;
    *(uint8_t*)0x7fff001fc41d = 0x0;
    *(uint8_t*)0x7fff001fc41c = 0x1;
    *(uint8_t*)0x7fff001fc41b = 0x80;
    *(uint8_t*)0x7fff001fc41a = 0x3;
    *(uint8_t*)0x7fff001fc419 = 0x2c;
    *(uint64_t*)0x7fff001fc418 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc417 = 0x0;
    *(uint8_t*)0x7fff001fc416 = 0x0;
    *(uint8_t*)0x7fff001fc415 = 0x0;
    *(uint8_t*)0x7fff001fc414 = 0x1;
    *(uint8_t*)0x7fff001fc413 = 0x80;
    *(uint8_t*)0x7fff001fc412 = 0x3;
    *(uint8_t*)0x7fff001fc411 = 0x2b;
    *(uint64_t*)0x7fff001fc410 = v47263;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc40f = 0x0;
    *(uint8_t*)0x7fff001fc40e = 0x0;
    *(uint8_t*)0x7fff001fc40d = 0x0;
    *(uint8_t*)0x7fff001fc40c = 0x0;
    *(uint8_t*)0x7fff001fc40b = 0x0;
    *(uint8_t*)0x7fff001fc40a = 0x0;
    *(uint8_t*)0x7fff001fc409 = 0x0;
    *(uint64_t*)0x7fff001fc408 = v47248;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc407 = t839;
    *(uint8_t*)0x7fff001fc406 = t840;
    *(uint8_t*)0x7fff001fc405 = t841;
    *(uint8_t*)0x7fff001fc404 = t842;
    *(uint8_t*)0x7fff001fc403 = t843;
    *(uint8_t*)0x7fff001fc402 = t844;
    *(uint8_t*)0x7fff001fc401 = t845;
    *(uint64_t*)0x7fff001fc400 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc3ff = 0x0;
    *(uint8_t*)0x7fff001fc3fe = 0x0;
    *(uint8_t*)0x7fff001fc3fd = 0x0;
    *(uint8_t*)0x7fff001fc3fc = 0x1;
    *(uint8_t*)0x7fff001fc3fb = 0x80;
    *(uint8_t*)0x7fff001fc3fa = 0x18;
    *(uint8_t*)0x7fff001fc3f9 = 0x5f;
    *(uint64_t*)0x7fff001fc3f8 = v47279;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc3f7 = 0x3d;
    *(uint8_t*)0x7fff001fc3f6 = 0xba;
    *(uint8_t*)0x7fff001fc3f5 = 0xe1;
    *(uint8_t*)0x7fff001fc3f4 = 0x58;
    *(uint8_t*)0x7fff001fc3f3 = 0x2e;
    *(uint8_t*)0x7fff001fc3f2 = 0x83;
    *(uint8_t*)0x7fff001fc3f1 = 0x6;
    *(uint64_t*)0x7fff001fc3f0 = v47127;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc3ef = 0x0;
    *(uint8_t*)0x7fff001fc3ee = 0x0;
    *(uint8_t*)0x7fff001fc3ed = 0x0;
    *(uint8_t*)0x7fff001fc3ec = 0x0;
    *(uint8_t*)0x7fff001fc3eb = 0x0;
    *(uint8_t*)0x7fff001fc3ea = 0x0;
    *(uint8_t*)0x7fff001fc3e9 = 0x0;
    *(uint64_t*)0x7fff001fc3e8 = v47173;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc3e7 = 0x81;
    *(uint8_t*)0x7fff001fc3e6 = 0xaf;
    *(uint8_t*)0x7fff001fc3e5 = 0x6d;
    *(uint8_t*)0x7fff001fc3e4 = 0xbf;
    *(uint8_t*)0x7fff001fc3e3 = 0x49;
    *(uint8_t*)0x7fff001fc3e2 = 0x21;
    *(uint8_t*)0x7fff001fc3e1 = 0x46;
    *(uint64_t*)0x7fff001fc3e0 = v47233;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc3bf = 0x0;
    *(uint8_t*)0x7fff001fc3be = 0x0;
    *(uint8_t*)0x7fff001fc3bd = 0x0;
    *(uint8_t*)0x7fff001fc3bc = 0x1;
    *(uint8_t*)0x7fff001fc3bb = 0x80;
    *(uint8_t*)0x7fff001fc3ba = 0x3;
    *(uint8_t*)0x7fff001fc3b9 = 0x2c;
    *(uint64_t*)0x7fff001fc3b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc3b7 = 0x0;
    *(uint8_t*)0x7fff001fc3b6 = 0x0;
    *(uint8_t*)0x7fff001fc3b5 = 0x0;
    *(uint8_t*)0x7fff001fc3b4 = 0x1;
    *(uint8_t*)0x7fff001fc3b3 = 0x80;
    *(uint8_t*)0x7fff001fc3b2 = 0x3;
    *(uint8_t*)0x7fff001fc3b1 = 0x2b;
    *(uint64_t*)0x7fff001fc3b0 = v47531;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc3af = 0x0;
    *(uint8_t*)0x7fff001fc3ae = 0x0;
    *(uint8_t*)0x7fff001fc3ad = 0x0;
    *(uint8_t*)0x7fff001fc3ac = 0x0;
    *(uint8_t*)0x7fff001fc3ab = 0x0;
    *(uint8_t*)0x7fff001fc3aa = 0x0;
    *(uint8_t*)0x7fff001fc3a9 = 0x0;
    *(uint64_t*)0x7fff001fc3a8 = v47516;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc3a7 = t839;
    *(uint8_t*)0x7fff001fc3a6 = t840;
    *(uint8_t*)0x7fff001fc3a5 = t841;
    *(uint8_t*)0x7fff001fc3a4 = t842;
    *(uint8_t*)0x7fff001fc3a3 = t843;
    *(uint8_t*)0x7fff001fc3a2 = t844;
    *(uint8_t*)0x7fff001fc3a1 = t845;
    *(uint64_t*)0x7fff001fc3a0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc39f = 0x0;
    *(uint8_t*)0x7fff001fc39e = 0x0;
    *(uint8_t*)0x7fff001fc39d = 0x0;
    *(uint8_t*)0x7fff001fc39c = 0x1;
    *(uint8_t*)0x7fff001fc39b = 0x80;
    *(uint8_t*)0x7fff001fc39a = 0x18;
    *(uint8_t*)0x7fff001fc399 = 0x5f;
    *(uint64_t*)0x7fff001fc398 = v47547;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc397 = 0x3d;
    *(uint8_t*)0x7fff001fc396 = 0xba;
    *(uint8_t*)0x7fff001fc395 = 0xe1;
    *(uint8_t*)0x7fff001fc394 = 0x58;
    *(uint8_t*)0x7fff001fc393 = 0x2e;
    *(uint8_t*)0x7fff001fc392 = 0x83;
    *(uint8_t*)0x7fff001fc391 = 0x6;
    *(uint64_t*)0x7fff001fc390 = v47395;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc38f = 0x0;
    *(uint8_t*)0x7fff001fc38e = 0x0;
    *(uint8_t*)0x7fff001fc38d = 0x0;
    *(uint8_t*)0x7fff001fc38c = 0x0;
    *(uint8_t*)0x7fff001fc38b = 0x0;
    *(uint8_t*)0x7fff001fc38a = 0x0;
    *(uint8_t*)0x7fff001fc389 = 0x0;
    *(uint64_t*)0x7fff001fc388 = v47441;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc387 = 0x81;
    *(uint8_t*)0x7fff001fc386 = 0xaf;
    *(uint8_t*)0x7fff001fc385 = 0x6d;
    *(uint8_t*)0x7fff001fc384 = 0xbf;
    *(uint8_t*)0x7fff001fc383 = 0x49;
    *(uint8_t*)0x7fff001fc382 = 0x21;
    *(uint8_t*)0x7fff001fc381 = 0x46;
    *(uint64_t*)0x7fff001fc380 = v47501;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc35f = 0x0;
    *(uint8_t*)0x7fff001fc35e = 0x0;
    *(uint8_t*)0x7fff001fc35d = 0x0;
    *(uint8_t*)0x7fff001fc35c = 0x1;
    *(uint8_t*)0x7fff001fc35b = 0x80;
    *(uint8_t*)0x7fff001fc35a = 0x3;
    *(uint8_t*)0x7fff001fc359 = 0x2c;
    *(uint64_t*)0x7fff001fc358 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc357 = 0x0;
    *(uint8_t*)0x7fff001fc356 = 0x0;
    *(uint8_t*)0x7fff001fc355 = 0x0;
    *(uint8_t*)0x7fff001fc354 = 0x1;
    *(uint8_t*)0x7fff001fc353 = 0x80;
    *(uint8_t*)0x7fff001fc352 = 0x3;
    *(uint8_t*)0x7fff001fc351 = 0x2b;
    *(uint64_t*)0x7fff001fc350 = v47799;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc34f = 0x0;
    *(uint8_t*)0x7fff001fc34e = 0x0;
    *(uint8_t*)0x7fff001fc34d = 0x0;
    *(uint8_t*)0x7fff001fc34c = 0x0;
    *(uint8_t*)0x7fff001fc34b = 0x0;
    *(uint8_t*)0x7fff001fc34a = 0x0;
    *(uint8_t*)0x7fff001fc349 = 0x0;
    *(uint64_t*)0x7fff001fc348 = v47784;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc347 = t839;
    *(uint8_t*)0x7fff001fc346 = t840;
    *(uint8_t*)0x7fff001fc345 = t841;
    *(uint8_t*)0x7fff001fc344 = t842;
    *(uint8_t*)0x7fff001fc343 = t843;
    *(uint8_t*)0x7fff001fc342 = t844;
    *(uint8_t*)0x7fff001fc341 = t845;
    *(uint64_t*)0x7fff001fc340 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc33f = 0x0;
    *(uint8_t*)0x7fff001fc33e = 0x0;
    *(uint8_t*)0x7fff001fc33d = 0x0;
    *(uint8_t*)0x7fff001fc33c = 0x1;
    *(uint8_t*)0x7fff001fc33b = 0x80;
    *(uint8_t*)0x7fff001fc33a = 0x18;
    *(uint8_t*)0x7fff001fc339 = 0x5f;
    *(uint64_t*)0x7fff001fc338 = v47815;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc337 = 0x3d;
    *(uint8_t*)0x7fff001fc336 = 0xba;
    *(uint8_t*)0x7fff001fc335 = 0xe1;
    *(uint8_t*)0x7fff001fc334 = 0x58;
    *(uint8_t*)0x7fff001fc333 = 0x2e;
    *(uint8_t*)0x7fff001fc332 = 0x83;
    *(uint8_t*)0x7fff001fc331 = 0x6;
    *(uint64_t*)0x7fff001fc330 = v47663;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc32f = 0x0;
    *(uint8_t*)0x7fff001fc32e = 0x0;
    *(uint8_t*)0x7fff001fc32d = 0x0;
    *(uint8_t*)0x7fff001fc32c = 0x0;
    *(uint8_t*)0x7fff001fc32b = 0x0;
    *(uint8_t*)0x7fff001fc32a = 0x0;
    *(uint8_t*)0x7fff001fc329 = 0x0;
    *(uint64_t*)0x7fff001fc328 = v47709;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc327 = 0x81;
    *(uint8_t*)0x7fff001fc326 = 0xaf;
    *(uint8_t*)0x7fff001fc325 = 0x6d;
    *(uint8_t*)0x7fff001fc324 = 0xbf;
    *(uint8_t*)0x7fff001fc323 = 0x49;
    *(uint8_t*)0x7fff001fc322 = 0x21;
    *(uint8_t*)0x7fff001fc321 = 0x46;
    *(uint64_t*)0x7fff001fc320 = v47769;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc2ff = 0x0;
    *(uint8_t*)0x7fff001fc2fe = 0x0;
    *(uint8_t*)0x7fff001fc2fd = 0x0;
    *(uint8_t*)0x7fff001fc2fc = 0x1;
    *(uint8_t*)0x7fff001fc2fb = 0x80;
    *(uint8_t*)0x7fff001fc2fa = 0x3;
    *(uint8_t*)0x7fff001fc2f9 = 0x2c;
    *(uint64_t*)0x7fff001fc2f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc2f7 = 0x0;
    *(uint8_t*)0x7fff001fc2f6 = 0x0;
    *(uint8_t*)0x7fff001fc2f5 = 0x0;
    *(uint8_t*)0x7fff001fc2f4 = 0x1;
    *(uint8_t*)0x7fff001fc2f3 = 0x80;
    *(uint8_t*)0x7fff001fc2f2 = 0x3;
    *(uint8_t*)0x7fff001fc2f1 = 0x2b;
    *(uint64_t*)0x7fff001fc2f0 = v48067;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc2ef = 0x0;
    *(uint8_t*)0x7fff001fc2ee = 0x0;
    *(uint8_t*)0x7fff001fc2ed = 0x0;
    *(uint8_t*)0x7fff001fc2ec = 0x0;
    *(uint8_t*)0x7fff001fc2eb = 0x0;
    *(uint8_t*)0x7fff001fc2ea = 0x0;
    *(uint8_t*)0x7fff001fc2e9 = 0x0;
    *(uint64_t*)0x7fff001fc2e8 = v48052;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc2e7 = t839;
    *(uint8_t*)0x7fff001fc2e6 = t840;
    *(uint8_t*)0x7fff001fc2e5 = t841;
    *(uint8_t*)0x7fff001fc2e4 = t842;
    *(uint8_t*)0x7fff001fc2e3 = t843;
    *(uint8_t*)0x7fff001fc2e2 = t844;
    *(uint8_t*)0x7fff001fc2e1 = t845;
    *(uint64_t*)0x7fff001fc2e0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc2df = 0x0;
    *(uint8_t*)0x7fff001fc2de = 0x0;
    *(uint8_t*)0x7fff001fc2dd = 0x0;
    *(uint8_t*)0x7fff001fc2dc = 0x1;
    *(uint8_t*)0x7fff001fc2db = 0x80;
    *(uint8_t*)0x7fff001fc2da = 0x18;
    *(uint8_t*)0x7fff001fc2d9 = 0x5f;
    *(uint64_t*)0x7fff001fc2d8 = v48083;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc2d7 = 0x3d;
    *(uint8_t*)0x7fff001fc2d6 = 0xba;
    *(uint8_t*)0x7fff001fc2d5 = 0xe1;
    *(uint8_t*)0x7fff001fc2d4 = 0x58;
    *(uint8_t*)0x7fff001fc2d3 = 0x2e;
    *(uint8_t*)0x7fff001fc2d2 = 0x83;
    *(uint8_t*)0x7fff001fc2d1 = 0x6;
    *(uint64_t*)0x7fff001fc2d0 = v47931;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc2cf = 0x0;
    *(uint8_t*)0x7fff001fc2ce = 0x0;
    *(uint8_t*)0x7fff001fc2cd = 0x0;
    *(uint8_t*)0x7fff001fc2cc = 0x0;
    *(uint8_t*)0x7fff001fc2cb = 0x0;
    *(uint8_t*)0x7fff001fc2ca = 0x0;
    *(uint8_t*)0x7fff001fc2c9 = 0x0;
    *(uint64_t*)0x7fff001fc2c8 = v47977;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc2c7 = 0x81;
    *(uint8_t*)0x7fff001fc2c6 = 0xaf;
    *(uint8_t*)0x7fff001fc2c5 = 0x6d;
    *(uint8_t*)0x7fff001fc2c4 = 0xbf;
    *(uint8_t*)0x7fff001fc2c3 = 0x49;
    *(uint8_t*)0x7fff001fc2c2 = 0x21;
    *(uint8_t*)0x7fff001fc2c1 = 0x46;
    *(uint64_t*)0x7fff001fc2c0 = v48037;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc29f = 0x0;
    *(uint8_t*)0x7fff001fc29e = 0x0;
    *(uint8_t*)0x7fff001fc29d = 0x0;
    *(uint8_t*)0x7fff001fc29c = 0x1;
    *(uint8_t*)0x7fff001fc29b = 0x80;
    *(uint8_t*)0x7fff001fc29a = 0x3;
    *(uint8_t*)0x7fff001fc299 = 0x2c;
    *(uint64_t*)0x7fff001fc298 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc297 = 0x0;
    *(uint8_t*)0x7fff001fc296 = 0x0;
    *(uint8_t*)0x7fff001fc295 = 0x0;
    *(uint8_t*)0x7fff001fc294 = 0x1;
    *(uint8_t*)0x7fff001fc293 = 0x80;
    *(uint8_t*)0x7fff001fc292 = 0x3;
    *(uint8_t*)0x7fff001fc291 = 0x2b;
    *(uint64_t*)0x7fff001fc290 = v48335;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc28f = 0x0;
    *(uint8_t*)0x7fff001fc28e = 0x0;
    *(uint8_t*)0x7fff001fc28d = 0x0;
    *(uint8_t*)0x7fff001fc28c = 0x0;
    *(uint8_t*)0x7fff001fc28b = 0x0;
    *(uint8_t*)0x7fff001fc28a = 0x0;
    *(uint8_t*)0x7fff001fc289 = 0x0;
    *(uint64_t*)0x7fff001fc288 = v48320;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc287 = t839;
    *(uint8_t*)0x7fff001fc286 = t840;
    *(uint8_t*)0x7fff001fc285 = t841;
    *(uint8_t*)0x7fff001fc284 = t842;
    *(uint8_t*)0x7fff001fc283 = t843;
    *(uint8_t*)0x7fff001fc282 = t844;
    *(uint8_t*)0x7fff001fc281 = t845;
    *(uint64_t*)0x7fff001fc280 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc27f = 0x0;
    *(uint8_t*)0x7fff001fc27e = 0x0;
    *(uint8_t*)0x7fff001fc27d = 0x0;
    *(uint8_t*)0x7fff001fc27c = 0x1;
    *(uint8_t*)0x7fff001fc27b = 0x80;
    *(uint8_t*)0x7fff001fc27a = 0x18;
    *(uint8_t*)0x7fff001fc279 = 0x5f;
    *(uint64_t*)0x7fff001fc278 = v48351;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc277 = 0x3d;
    *(uint8_t*)0x7fff001fc276 = 0xba;
    *(uint8_t*)0x7fff001fc275 = 0xe1;
    *(uint8_t*)0x7fff001fc274 = 0x58;
    *(uint8_t*)0x7fff001fc273 = 0x2e;
    *(uint8_t*)0x7fff001fc272 = 0x83;
    *(uint8_t*)0x7fff001fc271 = 0x6;
    *(uint64_t*)0x7fff001fc270 = v48199;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc26f = 0x0;
    *(uint8_t*)0x7fff001fc26e = 0x0;
    *(uint8_t*)0x7fff001fc26d = 0x0;
    *(uint8_t*)0x7fff001fc26c = 0x0;
    *(uint8_t*)0x7fff001fc26b = 0x0;
    *(uint8_t*)0x7fff001fc26a = 0x0;
    *(uint8_t*)0x7fff001fc269 = 0x0;
    *(uint64_t*)0x7fff001fc268 = v48245;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc267 = 0x81;
    *(uint8_t*)0x7fff001fc266 = 0xaf;
    *(uint8_t*)0x7fff001fc265 = 0x6d;
    *(uint8_t*)0x7fff001fc264 = 0xbf;
    *(uint8_t*)0x7fff001fc263 = 0x49;
    *(uint8_t*)0x7fff001fc262 = 0x21;
    *(uint8_t*)0x7fff001fc261 = 0x46;
    *(uint64_t*)0x7fff001fc260 = v48305;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc23f = 0x0;
    *(uint8_t*)0x7fff001fc23e = 0x0;
    *(uint8_t*)0x7fff001fc23d = 0x0;
    *(uint8_t*)0x7fff001fc23c = 0x1;
    *(uint8_t*)0x7fff001fc23b = 0x80;
    *(uint8_t*)0x7fff001fc23a = 0x3;
    *(uint8_t*)0x7fff001fc239 = 0x2c;
    *(uint64_t*)0x7fff001fc238 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc237 = 0x0;
    *(uint8_t*)0x7fff001fc236 = 0x0;
    *(uint8_t*)0x7fff001fc235 = 0x0;
    *(uint8_t*)0x7fff001fc234 = 0x1;
    *(uint8_t*)0x7fff001fc233 = 0x80;
    *(uint8_t*)0x7fff001fc232 = 0x3;
    *(uint8_t*)0x7fff001fc231 = 0x2b;
    *(uint64_t*)0x7fff001fc230 = v48603;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc22f = 0x0;
    *(uint8_t*)0x7fff001fc22e = 0x0;
    *(uint8_t*)0x7fff001fc22d = 0x0;
    *(uint8_t*)0x7fff001fc22c = 0x0;
    *(uint8_t*)0x7fff001fc22b = 0x0;
    *(uint8_t*)0x7fff001fc22a = 0x0;
    *(uint8_t*)0x7fff001fc229 = 0x0;
    *(uint64_t*)0x7fff001fc228 = v48588;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc227 = t839;
    *(uint8_t*)0x7fff001fc226 = t840;
    *(uint8_t*)0x7fff001fc225 = t841;
    *(uint8_t*)0x7fff001fc224 = t842;
    *(uint8_t*)0x7fff001fc223 = t843;
    *(uint8_t*)0x7fff001fc222 = t844;
    *(uint8_t*)0x7fff001fc221 = t845;
    *(uint64_t*)0x7fff001fc220 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc21f = 0x0;
    *(uint8_t*)0x7fff001fc21e = 0x0;
    *(uint8_t*)0x7fff001fc21d = 0x0;
    *(uint8_t*)0x7fff001fc21c = 0x1;
    *(uint8_t*)0x7fff001fc21b = 0x80;
    *(uint8_t*)0x7fff001fc21a = 0x18;
    *(uint8_t*)0x7fff001fc219 = 0x5f;
    *(uint64_t*)0x7fff001fc218 = v48619;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc217 = 0x3d;
    *(uint8_t*)0x7fff001fc216 = 0xba;
    *(uint8_t*)0x7fff001fc215 = 0xe1;
    *(uint8_t*)0x7fff001fc214 = 0x58;
    *(uint8_t*)0x7fff001fc213 = 0x2e;
    *(uint8_t*)0x7fff001fc212 = 0x83;
    *(uint8_t*)0x7fff001fc211 = 0x6;
    *(uint64_t*)0x7fff001fc210 = v48467;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc20f = 0x0;
    *(uint8_t*)0x7fff001fc20e = 0x0;
    *(uint8_t*)0x7fff001fc20d = 0x0;
    *(uint8_t*)0x7fff001fc20c = 0x0;
    *(uint8_t*)0x7fff001fc20b = 0x0;
    *(uint8_t*)0x7fff001fc20a = 0x0;
    *(uint8_t*)0x7fff001fc209 = 0x0;
    *(uint64_t*)0x7fff001fc208 = v48513;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc207 = 0x81;
    *(uint8_t*)0x7fff001fc206 = 0xaf;
    *(uint8_t*)0x7fff001fc205 = 0x6d;
    *(uint8_t*)0x7fff001fc204 = 0xbf;
    *(uint8_t*)0x7fff001fc203 = 0x49;
    *(uint8_t*)0x7fff001fc202 = 0x21;
    *(uint8_t*)0x7fff001fc201 = 0x46;
    *(uint64_t*)0x7fff001fc200 = v48573;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc1df = 0x0;
    *(uint8_t*)0x7fff001fc1de = 0x0;
    *(uint8_t*)0x7fff001fc1dd = 0x0;
    *(uint8_t*)0x7fff001fc1dc = 0x1;
    *(uint8_t*)0x7fff001fc1db = 0x80;
    *(uint8_t*)0x7fff001fc1da = 0x3;
    *(uint8_t*)0x7fff001fc1d9 = 0x2c;
    *(uint64_t*)0x7fff001fc1d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc1d7 = 0x0;
    *(uint8_t*)0x7fff001fc1d6 = 0x0;
    *(uint8_t*)0x7fff001fc1d5 = 0x0;
    *(uint8_t*)0x7fff001fc1d4 = 0x1;
    *(uint8_t*)0x7fff001fc1d3 = 0x80;
    *(uint8_t*)0x7fff001fc1d2 = 0x3;
    *(uint8_t*)0x7fff001fc1d1 = 0x2b;
    *(uint64_t*)0x7fff001fc1d0 = v48871;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc1cf = 0x0;
    *(uint8_t*)0x7fff001fc1ce = 0x0;
    *(uint8_t*)0x7fff001fc1cd = 0x0;
    *(uint8_t*)0x7fff001fc1cc = 0x0;
    *(uint8_t*)0x7fff001fc1cb = 0x0;
    *(uint8_t*)0x7fff001fc1ca = 0x0;
    *(uint8_t*)0x7fff001fc1c9 = 0x0;
    *(uint64_t*)0x7fff001fc1c8 = v48856;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc1c7 = t839;
    *(uint8_t*)0x7fff001fc1c6 = t840;
    *(uint8_t*)0x7fff001fc1c5 = t841;
    *(uint8_t*)0x7fff001fc1c4 = t842;
    *(uint8_t*)0x7fff001fc1c3 = t843;
    *(uint8_t*)0x7fff001fc1c2 = t844;
    *(uint8_t*)0x7fff001fc1c1 = t845;
    *(uint64_t*)0x7fff001fc1c0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc1bf = 0x0;
    *(uint8_t*)0x7fff001fc1be = 0x0;
    *(uint8_t*)0x7fff001fc1bd = 0x0;
    *(uint8_t*)0x7fff001fc1bc = 0x1;
    *(uint8_t*)0x7fff001fc1bb = 0x80;
    *(uint8_t*)0x7fff001fc1ba = 0x18;
    *(uint8_t*)0x7fff001fc1b9 = 0x5f;
    *(uint64_t*)0x7fff001fc1b8 = v48887;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc1b7 = 0x3d;
    *(uint8_t*)0x7fff001fc1b6 = 0xba;
    *(uint8_t*)0x7fff001fc1b5 = 0xe1;
    *(uint8_t*)0x7fff001fc1b4 = 0x58;
    *(uint8_t*)0x7fff001fc1b3 = 0x2e;
    *(uint8_t*)0x7fff001fc1b2 = 0x83;
    *(uint8_t*)0x7fff001fc1b1 = 0x6;
    *(uint64_t*)0x7fff001fc1b0 = v48735;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc1af = 0x0;
    *(uint8_t*)0x7fff001fc1ae = 0x0;
    *(uint8_t*)0x7fff001fc1ad = 0x0;
    *(uint8_t*)0x7fff001fc1ac = 0x0;
    *(uint8_t*)0x7fff001fc1ab = 0x0;
    *(uint8_t*)0x7fff001fc1aa = 0x0;
    *(uint8_t*)0x7fff001fc1a9 = 0x0;
    *(uint64_t*)0x7fff001fc1a8 = v48781;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc1a7 = 0x81;
    *(uint8_t*)0x7fff001fc1a6 = 0xaf;
    *(uint8_t*)0x7fff001fc1a5 = 0x6d;
    *(uint8_t*)0x7fff001fc1a4 = 0xbf;
    *(uint8_t*)0x7fff001fc1a3 = 0x49;
    *(uint8_t*)0x7fff001fc1a2 = 0x21;
    *(uint8_t*)0x7fff001fc1a1 = 0x46;
    *(uint64_t*)0x7fff001fc1a0 = v48841;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc17f = 0x0;
    *(uint8_t*)0x7fff001fc17e = 0x0;
    *(uint8_t*)0x7fff001fc17d = 0x0;
    *(uint8_t*)0x7fff001fc17c = 0x1;
    *(uint8_t*)0x7fff001fc17b = 0x80;
    *(uint8_t*)0x7fff001fc17a = 0x3;
    *(uint8_t*)0x7fff001fc179 = 0x2c;
    *(uint64_t*)0x7fff001fc178 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc177 = 0x0;
    *(uint8_t*)0x7fff001fc176 = 0x0;
    *(uint8_t*)0x7fff001fc175 = 0x0;
    *(uint8_t*)0x7fff001fc174 = 0x1;
    *(uint8_t*)0x7fff001fc173 = 0x80;
    *(uint8_t*)0x7fff001fc172 = 0x3;
    *(uint8_t*)0x7fff001fc171 = 0x2b;
    *(uint64_t*)0x7fff001fc170 = v49139;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc16f = 0x0;
    *(uint8_t*)0x7fff001fc16e = 0x0;
    *(uint8_t*)0x7fff001fc16d = 0x0;
    *(uint8_t*)0x7fff001fc16c = 0x0;
    *(uint8_t*)0x7fff001fc16b = 0x0;
    *(uint8_t*)0x7fff001fc16a = 0x0;
    *(uint8_t*)0x7fff001fc169 = 0x0;
    *(uint64_t*)0x7fff001fc168 = v49124;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc167 = t839;
    *(uint8_t*)0x7fff001fc166 = t840;
    *(uint8_t*)0x7fff001fc165 = t841;
    *(uint8_t*)0x7fff001fc164 = t842;
    *(uint8_t*)0x7fff001fc163 = t843;
    *(uint8_t*)0x7fff001fc162 = t844;
    *(uint8_t*)0x7fff001fc161 = t845;
    *(uint64_t*)0x7fff001fc160 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc15f = 0x0;
    *(uint8_t*)0x7fff001fc15e = 0x0;
    *(uint8_t*)0x7fff001fc15d = 0x0;
    *(uint8_t*)0x7fff001fc15c = 0x1;
    *(uint8_t*)0x7fff001fc15b = 0x80;
    *(uint8_t*)0x7fff001fc15a = 0x18;
    *(uint8_t*)0x7fff001fc159 = 0x5f;
    *(uint64_t*)0x7fff001fc158 = v49155;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc157 = 0x3d;
    *(uint8_t*)0x7fff001fc156 = 0xba;
    *(uint8_t*)0x7fff001fc155 = 0xe1;
    *(uint8_t*)0x7fff001fc154 = 0x58;
    *(uint8_t*)0x7fff001fc153 = 0x2e;
    *(uint8_t*)0x7fff001fc152 = 0x83;
    *(uint8_t*)0x7fff001fc151 = 0x6;
    *(uint64_t*)0x7fff001fc150 = v49003;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc14f = 0x0;
    *(uint8_t*)0x7fff001fc14e = 0x0;
    *(uint8_t*)0x7fff001fc14d = 0x0;
    *(uint8_t*)0x7fff001fc14c = 0x0;
    *(uint8_t*)0x7fff001fc14b = 0x0;
    *(uint8_t*)0x7fff001fc14a = 0x0;
    *(uint8_t*)0x7fff001fc149 = 0x0;
    *(uint64_t*)0x7fff001fc148 = v49049;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc147 = 0x81;
    *(uint8_t*)0x7fff001fc146 = 0xaf;
    *(uint8_t*)0x7fff001fc145 = 0x6d;
    *(uint8_t*)0x7fff001fc144 = 0xbf;
    *(uint8_t*)0x7fff001fc143 = 0x49;
    *(uint8_t*)0x7fff001fc142 = 0x21;
    *(uint8_t*)0x7fff001fc141 = 0x46;
    *(uint64_t*)0x7fff001fc140 = v49109;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc11f = 0x0;
    *(uint8_t*)0x7fff001fc11e = 0x0;
    *(uint8_t*)0x7fff001fc11d = 0x0;
    *(uint8_t*)0x7fff001fc11c = 0x1;
    *(uint8_t*)0x7fff001fc11b = 0x80;
    *(uint8_t*)0x7fff001fc11a = 0x3;
    *(uint8_t*)0x7fff001fc119 = 0x2c;
    *(uint64_t*)0x7fff001fc118 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc117 = 0x0;
    *(uint8_t*)0x7fff001fc116 = 0x0;
    *(uint8_t*)0x7fff001fc115 = 0x0;
    *(uint8_t*)0x7fff001fc114 = 0x1;
    *(uint8_t*)0x7fff001fc113 = 0x80;
    *(uint8_t*)0x7fff001fc112 = 0x3;
    *(uint8_t*)0x7fff001fc111 = 0x2b;
    *(uint64_t*)0x7fff001fc110 = v49407;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc10f = 0x0;
    *(uint8_t*)0x7fff001fc10e = 0x0;
    *(uint8_t*)0x7fff001fc10d = 0x0;
    *(uint8_t*)0x7fff001fc10c = 0x0;
    *(uint8_t*)0x7fff001fc10b = 0x0;
    *(uint8_t*)0x7fff001fc10a = 0x0;
    *(uint8_t*)0x7fff001fc109 = 0x0;
    *(uint64_t*)0x7fff001fc108 = v49392;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc107 = t839;
    *(uint8_t*)0x7fff001fc106 = t840;
    *(uint8_t*)0x7fff001fc105 = t841;
    *(uint8_t*)0x7fff001fc104 = t842;
    *(uint8_t*)0x7fff001fc103 = t843;
    *(uint8_t*)0x7fff001fc102 = t844;
    *(uint8_t*)0x7fff001fc101 = t845;
    *(uint64_t*)0x7fff001fc100 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc0ff = 0x0;
    *(uint8_t*)0x7fff001fc0fe = 0x0;
    *(uint8_t*)0x7fff001fc0fd = 0x0;
    *(uint8_t*)0x7fff001fc0fc = 0x1;
    *(uint8_t*)0x7fff001fc0fb = 0x80;
    *(uint8_t*)0x7fff001fc0fa = 0x18;
    *(uint8_t*)0x7fff001fc0f9 = 0x5f;
    *(uint64_t*)0x7fff001fc0f8 = v49423;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc0f7 = 0x3d;
    *(uint8_t*)0x7fff001fc0f6 = 0xba;
    *(uint8_t*)0x7fff001fc0f5 = 0xe1;
    *(uint8_t*)0x7fff001fc0f4 = 0x58;
    *(uint8_t*)0x7fff001fc0f3 = 0x2e;
    *(uint8_t*)0x7fff001fc0f2 = 0x83;
    *(uint8_t*)0x7fff001fc0f1 = 0x6;
    *(uint64_t*)0x7fff001fc0f0 = v49271;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc0ef = 0x0;
    *(uint8_t*)0x7fff001fc0ee = 0x0;
    *(uint8_t*)0x7fff001fc0ed = 0x0;
    *(uint8_t*)0x7fff001fc0ec = 0x0;
    *(uint8_t*)0x7fff001fc0eb = 0x0;
    *(uint8_t*)0x7fff001fc0ea = 0x0;
    *(uint8_t*)0x7fff001fc0e9 = 0x0;
    *(uint64_t*)0x7fff001fc0e8 = v49317;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc0e7 = 0x81;
    *(uint8_t*)0x7fff001fc0e6 = 0xaf;
    *(uint8_t*)0x7fff001fc0e5 = 0x6d;
    *(uint8_t*)0x7fff001fc0e4 = 0xbf;
    *(uint8_t*)0x7fff001fc0e3 = 0x49;
    *(uint8_t*)0x7fff001fc0e2 = 0x21;
    *(uint8_t*)0x7fff001fc0e1 = 0x46;
    *(uint64_t*)0x7fff001fc0e0 = v49377;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc0bf = 0x0;
    *(uint8_t*)0x7fff001fc0be = 0x0;
    *(uint8_t*)0x7fff001fc0bd = 0x0;
    *(uint8_t*)0x7fff001fc0bc = 0x1;
    *(uint8_t*)0x7fff001fc0bb = 0x80;
    *(uint8_t*)0x7fff001fc0ba = 0x3;
    *(uint8_t*)0x7fff001fc0b9 = 0x2c;
    *(uint64_t*)0x7fff001fc0b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc0b7 = 0x0;
    *(uint8_t*)0x7fff001fc0b6 = 0x0;
    *(uint8_t*)0x7fff001fc0b5 = 0x0;
    *(uint8_t*)0x7fff001fc0b4 = 0x1;
    *(uint8_t*)0x7fff001fc0b3 = 0x80;
    *(uint8_t*)0x7fff001fc0b2 = 0x3;
    *(uint8_t*)0x7fff001fc0b1 = 0x2b;
    *(uint64_t*)0x7fff001fc0b0 = v49675;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc0af = 0x0;
    *(uint8_t*)0x7fff001fc0ae = 0x0;
    *(uint8_t*)0x7fff001fc0ad = 0x0;
    *(uint8_t*)0x7fff001fc0ac = 0x0;
    *(uint8_t*)0x7fff001fc0ab = 0x0;
    *(uint8_t*)0x7fff001fc0aa = 0x0;
    *(uint8_t*)0x7fff001fc0a9 = 0x0;
    *(uint64_t*)0x7fff001fc0a8 = v49660;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc0a7 = t839;
    *(uint8_t*)0x7fff001fc0a6 = t840;
    *(uint8_t*)0x7fff001fc0a5 = t841;
    *(uint8_t*)0x7fff001fc0a4 = t842;
    *(uint8_t*)0x7fff001fc0a3 = t843;
    *(uint8_t*)0x7fff001fc0a2 = t844;
    *(uint8_t*)0x7fff001fc0a1 = t845;
    *(uint64_t*)0x7fff001fc0a0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc09f = 0x0;
    *(uint8_t*)0x7fff001fc09e = 0x0;
    *(uint8_t*)0x7fff001fc09d = 0x0;
    *(uint8_t*)0x7fff001fc09c = 0x1;
    *(uint8_t*)0x7fff001fc09b = 0x80;
    *(uint8_t*)0x7fff001fc09a = 0x18;
    *(uint8_t*)0x7fff001fc099 = 0x5f;
    *(uint64_t*)0x7fff001fc098 = v49691;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc097 = 0x3d;
    *(uint8_t*)0x7fff001fc096 = 0xba;
    *(uint8_t*)0x7fff001fc095 = 0xe1;
    *(uint8_t*)0x7fff001fc094 = 0x58;
    *(uint8_t*)0x7fff001fc093 = 0x2e;
    *(uint8_t*)0x7fff001fc092 = 0x83;
    *(uint8_t*)0x7fff001fc091 = 0x6;
    *(uint64_t*)0x7fff001fc090 = v49539;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc08f = 0x0;
    *(uint8_t*)0x7fff001fc08e = 0x0;
    *(uint8_t*)0x7fff001fc08d = 0x0;
    *(uint8_t*)0x7fff001fc08c = 0x0;
    *(uint8_t*)0x7fff001fc08b = 0x0;
    *(uint8_t*)0x7fff001fc08a = 0x0;
    *(uint8_t*)0x7fff001fc089 = 0x0;
    *(uint64_t*)0x7fff001fc088 = v49585;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc087 = 0x81;
    *(uint8_t*)0x7fff001fc086 = 0xaf;
    *(uint8_t*)0x7fff001fc085 = 0x6d;
    *(uint8_t*)0x7fff001fc084 = 0xbf;
    *(uint8_t*)0x7fff001fc083 = 0x49;
    *(uint8_t*)0x7fff001fc082 = 0x21;
    *(uint8_t*)0x7fff001fc081 = 0x46;
    *(uint64_t*)0x7fff001fc080 = v49645;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fc05f = 0x0;
    *(uint8_t*)0x7fff001fc05e = 0x0;
    *(uint8_t*)0x7fff001fc05d = 0x0;
    *(uint8_t*)0x7fff001fc05c = 0x1;
    *(uint8_t*)0x7fff001fc05b = 0x80;
    *(uint8_t*)0x7fff001fc05a = 0x3;
    *(uint8_t*)0x7fff001fc059 = 0x2c;
    *(uint64_t*)0x7fff001fc058 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fc057 = 0x0;
    *(uint8_t*)0x7fff001fc056 = 0x0;
    *(uint8_t*)0x7fff001fc055 = 0x0;
    *(uint8_t*)0x7fff001fc054 = 0x1;
    *(uint8_t*)0x7fff001fc053 = 0x80;
    *(uint8_t*)0x7fff001fc052 = 0x3;
    *(uint8_t*)0x7fff001fc051 = 0x2b;
    *(uint64_t*)0x7fff001fc050 = v49943;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fc04f = 0x0;
    *(uint8_t*)0x7fff001fc04e = 0x0;
    *(uint8_t*)0x7fff001fc04d = 0x0;
    *(uint8_t*)0x7fff001fc04c = 0x0;
    *(uint8_t*)0x7fff001fc04b = 0x0;
    *(uint8_t*)0x7fff001fc04a = 0x0;
    *(uint8_t*)0x7fff001fc049 = 0x0;
    *(uint64_t*)0x7fff001fc048 = v49928;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fc047 = t839;
    *(uint8_t*)0x7fff001fc046 = t840;
    *(uint8_t*)0x7fff001fc045 = t841;
    *(uint8_t*)0x7fff001fc044 = t842;
    *(uint8_t*)0x7fff001fc043 = t843;
    *(uint8_t*)0x7fff001fc042 = t844;
    *(uint8_t*)0x7fff001fc041 = t845;
    *(uint64_t*)0x7fff001fc040 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fc03f = 0x0;
    *(uint8_t*)0x7fff001fc03e = 0x0;
    *(uint8_t*)0x7fff001fc03d = 0x0;
    *(uint8_t*)0x7fff001fc03c = 0x1;
    *(uint8_t*)0x7fff001fc03b = 0x80;
    *(uint8_t*)0x7fff001fc03a = 0x18;
    *(uint8_t*)0x7fff001fc039 = 0x5f;
    *(uint64_t*)0x7fff001fc038 = v49959;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fc037 = 0x3d;
    *(uint8_t*)0x7fff001fc036 = 0xba;
    *(uint8_t*)0x7fff001fc035 = 0xe1;
    *(uint8_t*)0x7fff001fc034 = 0x58;
    *(uint8_t*)0x7fff001fc033 = 0x2e;
    *(uint8_t*)0x7fff001fc032 = 0x83;
    *(uint8_t*)0x7fff001fc031 = 0x6;
    *(uint64_t*)0x7fff001fc030 = v49807;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fc02f = 0x0;
    *(uint8_t*)0x7fff001fc02e = 0x0;
    *(uint8_t*)0x7fff001fc02d = 0x0;
    *(uint8_t*)0x7fff001fc02c = 0x0;
    *(uint8_t*)0x7fff001fc02b = 0x0;
    *(uint8_t*)0x7fff001fc02a = 0x0;
    *(uint8_t*)0x7fff001fc029 = 0x0;
    *(uint64_t*)0x7fff001fc028 = v49853;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fc027 = 0x81;
    *(uint8_t*)0x7fff001fc026 = 0xaf;
    *(uint8_t*)0x7fff001fc025 = 0x6d;
    *(uint8_t*)0x7fff001fc024 = 0xbf;
    *(uint8_t*)0x7fff001fc023 = 0x49;
    *(uint8_t*)0x7fff001fc022 = 0x21;
    *(uint8_t*)0x7fff001fc021 = 0x46;
    *(uint64_t*)0x7fff001fc020 = v49913;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbfff = 0x0;
    *(uint8_t*)0x7fff001fbffe = 0x0;
    *(uint8_t*)0x7fff001fbffd = 0x0;
    *(uint8_t*)0x7fff001fbffc = 0x1;
    *(uint8_t*)0x7fff001fbffb = 0x80;
    *(uint8_t*)0x7fff001fbffa = 0x3;
    *(uint8_t*)0x7fff001fbff9 = 0x2c;
    *(uint64_t*)0x7fff001fbff8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbff7 = 0x0;
    *(uint8_t*)0x7fff001fbff6 = 0x0;
    *(uint8_t*)0x7fff001fbff5 = 0x0;
    *(uint8_t*)0x7fff001fbff4 = 0x1;
    *(uint8_t*)0x7fff001fbff3 = 0x80;
    *(uint8_t*)0x7fff001fbff2 = 0x3;
    *(uint8_t*)0x7fff001fbff1 = 0x2b;
    *(uint64_t*)0x7fff001fbff0 = v50211;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbfef = 0x0;
    *(uint8_t*)0x7fff001fbfee = 0x0;
    *(uint8_t*)0x7fff001fbfed = 0x0;
    *(uint8_t*)0x7fff001fbfec = 0x0;
    *(uint8_t*)0x7fff001fbfeb = 0x0;
    *(uint8_t*)0x7fff001fbfea = 0x0;
    *(uint8_t*)0x7fff001fbfe9 = 0x0;
    *(uint64_t*)0x7fff001fbfe8 = v50196;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbfe7 = t839;
    *(uint8_t*)0x7fff001fbfe6 = t840;
    *(uint8_t*)0x7fff001fbfe5 = t841;
    *(uint8_t*)0x7fff001fbfe4 = t842;
    *(uint8_t*)0x7fff001fbfe3 = t843;
    *(uint8_t*)0x7fff001fbfe2 = t844;
    *(uint8_t*)0x7fff001fbfe1 = t845;
    *(uint64_t*)0x7fff001fbfe0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbfdf = 0x0;
    *(uint8_t*)0x7fff001fbfde = 0x0;
    *(uint8_t*)0x7fff001fbfdd = 0x0;
    *(uint8_t*)0x7fff001fbfdc = 0x1;
    *(uint8_t*)0x7fff001fbfdb = 0x80;
    *(uint8_t*)0x7fff001fbfda = 0x18;
    *(uint8_t*)0x7fff001fbfd9 = 0x5f;
    *(uint64_t*)0x7fff001fbfd8 = v50227;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbfd7 = 0x3d;
    *(uint8_t*)0x7fff001fbfd6 = 0xba;
    *(uint8_t*)0x7fff001fbfd5 = 0xe1;
    *(uint8_t*)0x7fff001fbfd4 = 0x58;
    *(uint8_t*)0x7fff001fbfd3 = 0x2e;
    *(uint8_t*)0x7fff001fbfd2 = 0x83;
    *(uint8_t*)0x7fff001fbfd1 = 0x6;
    *(uint64_t*)0x7fff001fbfd0 = v50075;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbfcf = 0x0;
    *(uint8_t*)0x7fff001fbfce = 0x0;
    *(uint8_t*)0x7fff001fbfcd = 0x0;
    *(uint8_t*)0x7fff001fbfcc = 0x0;
    *(uint8_t*)0x7fff001fbfcb = 0x0;
    *(uint8_t*)0x7fff001fbfca = 0x0;
    *(uint8_t*)0x7fff001fbfc9 = 0x0;
    *(uint64_t*)0x7fff001fbfc8 = v50121;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbfc7 = 0x81;
    *(uint8_t*)0x7fff001fbfc6 = 0xaf;
    *(uint8_t*)0x7fff001fbfc5 = 0x6d;
    *(uint8_t*)0x7fff001fbfc4 = 0xbf;
    *(uint8_t*)0x7fff001fbfc3 = 0x49;
    *(uint8_t*)0x7fff001fbfc2 = 0x21;
    *(uint8_t*)0x7fff001fbfc1 = 0x46;
    *(uint64_t*)0x7fff001fbfc0 = v50181;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbf9f = 0x0;
    *(uint8_t*)0x7fff001fbf9e = 0x0;
    *(uint8_t*)0x7fff001fbf9d = 0x0;
    *(uint8_t*)0x7fff001fbf9c = 0x1;
    *(uint8_t*)0x7fff001fbf9b = 0x80;
    *(uint8_t*)0x7fff001fbf9a = 0x3;
    *(uint8_t*)0x7fff001fbf99 = 0x2c;
    *(uint64_t*)0x7fff001fbf98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbf97 = 0x0;
    *(uint8_t*)0x7fff001fbf96 = 0x0;
    *(uint8_t*)0x7fff001fbf95 = 0x0;
    *(uint8_t*)0x7fff001fbf94 = 0x1;
    *(uint8_t*)0x7fff001fbf93 = 0x80;
    *(uint8_t*)0x7fff001fbf92 = 0x3;
    *(uint8_t*)0x7fff001fbf91 = 0x2b;
    *(uint64_t*)0x7fff001fbf90 = v50479;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbf8f = 0x0;
    *(uint8_t*)0x7fff001fbf8e = 0x0;
    *(uint8_t*)0x7fff001fbf8d = 0x0;
    *(uint8_t*)0x7fff001fbf8c = 0x0;
    *(uint8_t*)0x7fff001fbf8b = 0x0;
    *(uint8_t*)0x7fff001fbf8a = 0x0;
    *(uint8_t*)0x7fff001fbf89 = 0x0;
    *(uint64_t*)0x7fff001fbf88 = v50464;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbf87 = t839;
    *(uint8_t*)0x7fff001fbf86 = t840;
    *(uint8_t*)0x7fff001fbf85 = t841;
    *(uint8_t*)0x7fff001fbf84 = t842;
    *(uint8_t*)0x7fff001fbf83 = t843;
    *(uint8_t*)0x7fff001fbf82 = t844;
    *(uint8_t*)0x7fff001fbf81 = t845;
    *(uint64_t*)0x7fff001fbf80 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbf7f = 0x0;
    *(uint8_t*)0x7fff001fbf7e = 0x0;
    *(uint8_t*)0x7fff001fbf7d = 0x0;
    *(uint8_t*)0x7fff001fbf7c = 0x1;
    *(uint8_t*)0x7fff001fbf7b = 0x80;
    *(uint8_t*)0x7fff001fbf7a = 0x18;
    *(uint8_t*)0x7fff001fbf79 = 0x5f;
    *(uint64_t*)0x7fff001fbf78 = v50495;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbf77 = 0x3d;
    *(uint8_t*)0x7fff001fbf76 = 0xba;
    *(uint8_t*)0x7fff001fbf75 = 0xe1;
    *(uint8_t*)0x7fff001fbf74 = 0x58;
    *(uint8_t*)0x7fff001fbf73 = 0x2e;
    *(uint8_t*)0x7fff001fbf72 = 0x83;
    *(uint8_t*)0x7fff001fbf71 = 0x6;
    *(uint64_t*)0x7fff001fbf70 = v50343;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbf6f = 0x0;
    *(uint8_t*)0x7fff001fbf6e = 0x0;
    *(uint8_t*)0x7fff001fbf6d = 0x0;
    *(uint8_t*)0x7fff001fbf6c = 0x0;
    *(uint8_t*)0x7fff001fbf6b = 0x0;
    *(uint8_t*)0x7fff001fbf6a = 0x0;
    *(uint8_t*)0x7fff001fbf69 = 0x0;
    *(uint64_t*)0x7fff001fbf68 = v50389;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbf67 = 0x81;
    *(uint8_t*)0x7fff001fbf66 = 0xaf;
    *(uint8_t*)0x7fff001fbf65 = 0x6d;
    *(uint8_t*)0x7fff001fbf64 = 0xbf;
    *(uint8_t*)0x7fff001fbf63 = 0x49;
    *(uint8_t*)0x7fff001fbf62 = 0x21;
    *(uint8_t*)0x7fff001fbf61 = 0x46;
    *(uint64_t*)0x7fff001fbf60 = v50449;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbf3f = 0x0;
    *(uint8_t*)0x7fff001fbf3e = 0x0;
    *(uint8_t*)0x7fff001fbf3d = 0x0;
    *(uint8_t*)0x7fff001fbf3c = 0x1;
    *(uint8_t*)0x7fff001fbf3b = 0x80;
    *(uint8_t*)0x7fff001fbf3a = 0x3;
    *(uint8_t*)0x7fff001fbf39 = 0x2c;
    *(uint64_t*)0x7fff001fbf38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbf37 = 0x0;
    *(uint8_t*)0x7fff001fbf36 = 0x0;
    *(uint8_t*)0x7fff001fbf35 = 0x0;
    *(uint8_t*)0x7fff001fbf34 = 0x1;
    *(uint8_t*)0x7fff001fbf33 = 0x80;
    *(uint8_t*)0x7fff001fbf32 = 0x3;
    *(uint8_t*)0x7fff001fbf31 = 0x2b;
    *(uint64_t*)0x7fff001fbf30 = v50747;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbf2f = 0x0;
    *(uint8_t*)0x7fff001fbf2e = 0x0;
    *(uint8_t*)0x7fff001fbf2d = 0x0;
    *(uint8_t*)0x7fff001fbf2c = 0x0;
    *(uint8_t*)0x7fff001fbf2b = 0x0;
    *(uint8_t*)0x7fff001fbf2a = 0x0;
    *(uint8_t*)0x7fff001fbf29 = 0x0;
    *(uint64_t*)0x7fff001fbf28 = v50732;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbf27 = t839;
    *(uint8_t*)0x7fff001fbf26 = t840;
    *(uint8_t*)0x7fff001fbf25 = t841;
    *(uint8_t*)0x7fff001fbf24 = t842;
    *(uint8_t*)0x7fff001fbf23 = t843;
    *(uint8_t*)0x7fff001fbf22 = t844;
    *(uint8_t*)0x7fff001fbf21 = t845;
    *(uint64_t*)0x7fff001fbf20 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbf1f = 0x0;
    *(uint8_t*)0x7fff001fbf1e = 0x0;
    *(uint8_t*)0x7fff001fbf1d = 0x0;
    *(uint8_t*)0x7fff001fbf1c = 0x1;
    *(uint8_t*)0x7fff001fbf1b = 0x80;
    *(uint8_t*)0x7fff001fbf1a = 0x18;
    *(uint8_t*)0x7fff001fbf19 = 0x5f;
    *(uint64_t*)0x7fff001fbf18 = v50763;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbf17 = 0x3d;
    *(uint8_t*)0x7fff001fbf16 = 0xba;
    *(uint8_t*)0x7fff001fbf15 = 0xe1;
    *(uint8_t*)0x7fff001fbf14 = 0x58;
    *(uint8_t*)0x7fff001fbf13 = 0x2e;
    *(uint8_t*)0x7fff001fbf12 = 0x83;
    *(uint8_t*)0x7fff001fbf11 = 0x6;
    *(uint64_t*)0x7fff001fbf10 = v50611;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbf0f = 0x0;
    *(uint8_t*)0x7fff001fbf0e = 0x0;
    *(uint8_t*)0x7fff001fbf0d = 0x0;
    *(uint8_t*)0x7fff001fbf0c = 0x0;
    *(uint8_t*)0x7fff001fbf0b = 0x0;
    *(uint8_t*)0x7fff001fbf0a = 0x0;
    *(uint8_t*)0x7fff001fbf09 = 0x0;
    *(uint64_t*)0x7fff001fbf08 = v50657;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbf07 = 0x81;
    *(uint8_t*)0x7fff001fbf06 = 0xaf;
    *(uint8_t*)0x7fff001fbf05 = 0x6d;
    *(uint8_t*)0x7fff001fbf04 = 0xbf;
    *(uint8_t*)0x7fff001fbf03 = 0x49;
    *(uint8_t*)0x7fff001fbf02 = 0x21;
    *(uint8_t*)0x7fff001fbf01 = 0x46;
    *(uint64_t*)0x7fff001fbf00 = v50717;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbedf = 0x0;
    *(uint8_t*)0x7fff001fbede = 0x0;
    *(uint8_t*)0x7fff001fbedd = 0x0;
    *(uint8_t*)0x7fff001fbedc = 0x1;
    *(uint8_t*)0x7fff001fbedb = 0x80;
    *(uint8_t*)0x7fff001fbeda = 0x3;
    *(uint8_t*)0x7fff001fbed9 = 0x2c;
    *(uint64_t*)0x7fff001fbed8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbed7 = 0x0;
    *(uint8_t*)0x7fff001fbed6 = 0x0;
    *(uint8_t*)0x7fff001fbed5 = 0x0;
    *(uint8_t*)0x7fff001fbed4 = 0x1;
    *(uint8_t*)0x7fff001fbed3 = 0x80;
    *(uint8_t*)0x7fff001fbed2 = 0x3;
    *(uint8_t*)0x7fff001fbed1 = 0x2b;
    *(uint64_t*)0x7fff001fbed0 = v51015;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbecf = 0x0;
    *(uint8_t*)0x7fff001fbece = 0x0;
    *(uint8_t*)0x7fff001fbecd = 0x0;
    *(uint8_t*)0x7fff001fbecc = 0x0;
    *(uint8_t*)0x7fff001fbecb = 0x0;
    *(uint8_t*)0x7fff001fbeca = 0x0;
    *(uint8_t*)0x7fff001fbec9 = 0x0;
    *(uint64_t*)0x7fff001fbec8 = v51000;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbec7 = t839;
    *(uint8_t*)0x7fff001fbec6 = t840;
    *(uint8_t*)0x7fff001fbec5 = t841;
    *(uint8_t*)0x7fff001fbec4 = t842;
    *(uint8_t*)0x7fff001fbec3 = t843;
    *(uint8_t*)0x7fff001fbec2 = t844;
    *(uint8_t*)0x7fff001fbec1 = t845;
    *(uint64_t*)0x7fff001fbec0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbebf = 0x0;
    *(uint8_t*)0x7fff001fbebe = 0x0;
    *(uint8_t*)0x7fff001fbebd = 0x0;
    *(uint8_t*)0x7fff001fbebc = 0x1;
    *(uint8_t*)0x7fff001fbebb = 0x80;
    *(uint8_t*)0x7fff001fbeba = 0x18;
    *(uint8_t*)0x7fff001fbeb9 = 0x5f;
    *(uint64_t*)0x7fff001fbeb8 = v51031;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbeb7 = 0x3d;
    *(uint8_t*)0x7fff001fbeb6 = 0xba;
    *(uint8_t*)0x7fff001fbeb5 = 0xe1;
    *(uint8_t*)0x7fff001fbeb4 = 0x58;
    *(uint8_t*)0x7fff001fbeb3 = 0x2e;
    *(uint8_t*)0x7fff001fbeb2 = 0x83;
    *(uint8_t*)0x7fff001fbeb1 = 0x6;
    *(uint64_t*)0x7fff001fbeb0 = v50879;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbeaf = 0x0;
    *(uint8_t*)0x7fff001fbeae = 0x0;
    *(uint8_t*)0x7fff001fbead = 0x0;
    *(uint8_t*)0x7fff001fbeac = 0x0;
    *(uint8_t*)0x7fff001fbeab = 0x0;
    *(uint8_t*)0x7fff001fbeaa = 0x0;
    *(uint8_t*)0x7fff001fbea9 = 0x0;
    *(uint64_t*)0x7fff001fbea8 = v50925;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbea7 = 0x81;
    *(uint8_t*)0x7fff001fbea6 = 0xaf;
    *(uint8_t*)0x7fff001fbea5 = 0x6d;
    *(uint8_t*)0x7fff001fbea4 = 0xbf;
    *(uint8_t*)0x7fff001fbea3 = 0x49;
    *(uint8_t*)0x7fff001fbea2 = 0x21;
    *(uint8_t*)0x7fff001fbea1 = 0x46;
    *(uint64_t*)0x7fff001fbea0 = v50985;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbe7f = 0x0;
    *(uint8_t*)0x7fff001fbe7e = 0x0;
    *(uint8_t*)0x7fff001fbe7d = 0x0;
    *(uint8_t*)0x7fff001fbe7c = 0x1;
    *(uint8_t*)0x7fff001fbe7b = 0x80;
    *(uint8_t*)0x7fff001fbe7a = 0x3;
    *(uint8_t*)0x7fff001fbe79 = 0x2c;
    *(uint64_t*)0x7fff001fbe78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbe77 = 0x0;
    *(uint8_t*)0x7fff001fbe76 = 0x0;
    *(uint8_t*)0x7fff001fbe75 = 0x0;
    *(uint8_t*)0x7fff001fbe74 = 0x1;
    *(uint8_t*)0x7fff001fbe73 = 0x80;
    *(uint8_t*)0x7fff001fbe72 = 0x3;
    *(uint8_t*)0x7fff001fbe71 = 0x2b;
    *(uint64_t*)0x7fff001fbe70 = v51283;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbe6f = 0x0;
    *(uint8_t*)0x7fff001fbe6e = 0x0;
    *(uint8_t*)0x7fff001fbe6d = 0x0;
    *(uint8_t*)0x7fff001fbe6c = 0x0;
    *(uint8_t*)0x7fff001fbe6b = 0x0;
    *(uint8_t*)0x7fff001fbe6a = 0x0;
    *(uint8_t*)0x7fff001fbe69 = 0x0;
    *(uint64_t*)0x7fff001fbe68 = v51268;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbe67 = t839;
    *(uint8_t*)0x7fff001fbe66 = t840;
    *(uint8_t*)0x7fff001fbe65 = t841;
    *(uint8_t*)0x7fff001fbe64 = t842;
    *(uint8_t*)0x7fff001fbe63 = t843;
    *(uint8_t*)0x7fff001fbe62 = t844;
    *(uint8_t*)0x7fff001fbe61 = t845;
    *(uint64_t*)0x7fff001fbe60 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbe5f = 0x0;
    *(uint8_t*)0x7fff001fbe5e = 0x0;
    *(uint8_t*)0x7fff001fbe5d = 0x0;
    *(uint8_t*)0x7fff001fbe5c = 0x1;
    *(uint8_t*)0x7fff001fbe5b = 0x80;
    *(uint8_t*)0x7fff001fbe5a = 0x18;
    *(uint8_t*)0x7fff001fbe59 = 0x5f;
    *(uint64_t*)0x7fff001fbe58 = v51299;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbe57 = 0x3d;
    *(uint8_t*)0x7fff001fbe56 = 0xba;
    *(uint8_t*)0x7fff001fbe55 = 0xe1;
    *(uint8_t*)0x7fff001fbe54 = 0x58;
    *(uint8_t*)0x7fff001fbe53 = 0x2e;
    *(uint8_t*)0x7fff001fbe52 = 0x83;
    *(uint8_t*)0x7fff001fbe51 = 0x6;
    *(uint64_t*)0x7fff001fbe50 = v51147;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbe4f = 0x0;
    *(uint8_t*)0x7fff001fbe4e = 0x0;
    *(uint8_t*)0x7fff001fbe4d = 0x0;
    *(uint8_t*)0x7fff001fbe4c = 0x0;
    *(uint8_t*)0x7fff001fbe4b = 0x0;
    *(uint8_t*)0x7fff001fbe4a = 0x0;
    *(uint8_t*)0x7fff001fbe49 = 0x0;
    *(uint64_t*)0x7fff001fbe48 = v51193;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbe47 = 0x81;
    *(uint8_t*)0x7fff001fbe46 = 0xaf;
    *(uint8_t*)0x7fff001fbe45 = 0x6d;
    *(uint8_t*)0x7fff001fbe44 = 0xbf;
    *(uint8_t*)0x7fff001fbe43 = 0x49;
    *(uint8_t*)0x7fff001fbe42 = 0x21;
    *(uint8_t*)0x7fff001fbe41 = 0x46;
    *(uint64_t*)0x7fff001fbe40 = v51253;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbe1f = 0x0;
    *(uint8_t*)0x7fff001fbe1e = 0x0;
    *(uint8_t*)0x7fff001fbe1d = 0x0;
    *(uint8_t*)0x7fff001fbe1c = 0x1;
    *(uint8_t*)0x7fff001fbe1b = 0x80;
    *(uint8_t*)0x7fff001fbe1a = 0x3;
    *(uint8_t*)0x7fff001fbe19 = 0x2c;
    *(uint64_t*)0x7fff001fbe18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbe17 = 0x0;
    *(uint8_t*)0x7fff001fbe16 = 0x0;
    *(uint8_t*)0x7fff001fbe15 = 0x0;
    *(uint8_t*)0x7fff001fbe14 = 0x1;
    *(uint8_t*)0x7fff001fbe13 = 0x80;
    *(uint8_t*)0x7fff001fbe12 = 0x3;
    *(uint8_t*)0x7fff001fbe11 = 0x2b;
    *(uint64_t*)0x7fff001fbe10 = v51551;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbe0f = 0x0;
    *(uint8_t*)0x7fff001fbe0e = 0x0;
    *(uint8_t*)0x7fff001fbe0d = 0x0;
    *(uint8_t*)0x7fff001fbe0c = 0x0;
    *(uint8_t*)0x7fff001fbe0b = 0x0;
    *(uint8_t*)0x7fff001fbe0a = 0x0;
    *(uint8_t*)0x7fff001fbe09 = 0x0;
    *(uint64_t*)0x7fff001fbe08 = v51536;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbe07 = t839;
    *(uint8_t*)0x7fff001fbe06 = t840;
    *(uint8_t*)0x7fff001fbe05 = t841;
    *(uint8_t*)0x7fff001fbe04 = t842;
    *(uint8_t*)0x7fff001fbe03 = t843;
    *(uint8_t*)0x7fff001fbe02 = t844;
    *(uint8_t*)0x7fff001fbe01 = t845;
    *(uint64_t*)0x7fff001fbe00 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbdff = 0x0;
    *(uint8_t*)0x7fff001fbdfe = 0x0;
    *(uint8_t*)0x7fff001fbdfd = 0x0;
    *(uint8_t*)0x7fff001fbdfc = 0x1;
    *(uint8_t*)0x7fff001fbdfb = 0x80;
    *(uint8_t*)0x7fff001fbdfa = 0x18;
    *(uint8_t*)0x7fff001fbdf9 = 0x5f;
    *(uint64_t*)0x7fff001fbdf8 = v51567;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbdf7 = 0x3d;
    *(uint8_t*)0x7fff001fbdf6 = 0xba;
    *(uint8_t*)0x7fff001fbdf5 = 0xe1;
    *(uint8_t*)0x7fff001fbdf4 = 0x58;
    *(uint8_t*)0x7fff001fbdf3 = 0x2e;
    *(uint8_t*)0x7fff001fbdf2 = 0x83;
    *(uint8_t*)0x7fff001fbdf1 = 0x6;
    *(uint64_t*)0x7fff001fbdf0 = v51415;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbdef = 0x0;
    *(uint8_t*)0x7fff001fbdee = 0x0;
    *(uint8_t*)0x7fff001fbded = 0x0;
    *(uint8_t*)0x7fff001fbdec = 0x0;
    *(uint8_t*)0x7fff001fbdeb = 0x0;
    *(uint8_t*)0x7fff001fbdea = 0x0;
    *(uint8_t*)0x7fff001fbde9 = 0x0;
    *(uint64_t*)0x7fff001fbde8 = v51461;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbde7 = 0x81;
    *(uint8_t*)0x7fff001fbde6 = 0xaf;
    *(uint8_t*)0x7fff001fbde5 = 0x6d;
    *(uint8_t*)0x7fff001fbde4 = 0xbf;
    *(uint8_t*)0x7fff001fbde3 = 0x49;
    *(uint8_t*)0x7fff001fbde2 = 0x21;
    *(uint8_t*)0x7fff001fbde1 = 0x46;
    *(uint64_t*)0x7fff001fbde0 = v51521;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbdbf = 0x0;
    *(uint8_t*)0x7fff001fbdbe = 0x0;
    *(uint8_t*)0x7fff001fbdbd = 0x0;
    *(uint8_t*)0x7fff001fbdbc = 0x1;
    *(uint8_t*)0x7fff001fbdbb = 0x80;
    *(uint8_t*)0x7fff001fbdba = 0x3;
    *(uint8_t*)0x7fff001fbdb9 = 0x2c;
    *(uint64_t*)0x7fff001fbdb8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbdb7 = 0x0;
    *(uint8_t*)0x7fff001fbdb6 = 0x0;
    *(uint8_t*)0x7fff001fbdb5 = 0x0;
    *(uint8_t*)0x7fff001fbdb4 = 0x1;
    *(uint8_t*)0x7fff001fbdb3 = 0x80;
    *(uint8_t*)0x7fff001fbdb2 = 0x3;
    *(uint8_t*)0x7fff001fbdb1 = 0x2b;
    *(uint64_t*)0x7fff001fbdb0 = v51819;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbdaf = 0x0;
    *(uint8_t*)0x7fff001fbdae = 0x0;
    *(uint8_t*)0x7fff001fbdad = 0x0;
    *(uint8_t*)0x7fff001fbdac = 0x0;
    *(uint8_t*)0x7fff001fbdab = 0x0;
    *(uint8_t*)0x7fff001fbdaa = 0x0;
    *(uint8_t*)0x7fff001fbda9 = 0x0;
    *(uint64_t*)0x7fff001fbda8 = v51804;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbda7 = t839;
    *(uint8_t*)0x7fff001fbda6 = t840;
    *(uint8_t*)0x7fff001fbda5 = t841;
    *(uint8_t*)0x7fff001fbda4 = t842;
    *(uint8_t*)0x7fff001fbda3 = t843;
    *(uint8_t*)0x7fff001fbda2 = t844;
    *(uint8_t*)0x7fff001fbda1 = t845;
    *(uint64_t*)0x7fff001fbda0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbd9f = 0x0;
    *(uint8_t*)0x7fff001fbd9e = 0x0;
    *(uint8_t*)0x7fff001fbd9d = 0x0;
    *(uint8_t*)0x7fff001fbd9c = 0x1;
    *(uint8_t*)0x7fff001fbd9b = 0x80;
    *(uint8_t*)0x7fff001fbd9a = 0x18;
    *(uint8_t*)0x7fff001fbd99 = 0x5f;
    *(uint64_t*)0x7fff001fbd98 = v51835;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbd97 = 0x3d;
    *(uint8_t*)0x7fff001fbd96 = 0xba;
    *(uint8_t*)0x7fff001fbd95 = 0xe1;
    *(uint8_t*)0x7fff001fbd94 = 0x58;
    *(uint8_t*)0x7fff001fbd93 = 0x2e;
    *(uint8_t*)0x7fff001fbd92 = 0x83;
    *(uint8_t*)0x7fff001fbd91 = 0x6;
    *(uint64_t*)0x7fff001fbd90 = v51683;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbd8f = 0x0;
    *(uint8_t*)0x7fff001fbd8e = 0x0;
    *(uint8_t*)0x7fff001fbd8d = 0x0;
    *(uint8_t*)0x7fff001fbd8c = 0x0;
    *(uint8_t*)0x7fff001fbd8b = 0x0;
    *(uint8_t*)0x7fff001fbd8a = 0x0;
    *(uint8_t*)0x7fff001fbd89 = 0x0;
    *(uint64_t*)0x7fff001fbd88 = v51729;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbd87 = 0x81;
    *(uint8_t*)0x7fff001fbd86 = 0xaf;
    *(uint8_t*)0x7fff001fbd85 = 0x6d;
    *(uint8_t*)0x7fff001fbd84 = 0xbf;
    *(uint8_t*)0x7fff001fbd83 = 0x49;
    *(uint8_t*)0x7fff001fbd82 = 0x21;
    *(uint8_t*)0x7fff001fbd81 = 0x46;
    *(uint64_t*)0x7fff001fbd80 = v51789;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbd5f = 0x0;
    *(uint8_t*)0x7fff001fbd5e = 0x0;
    *(uint8_t*)0x7fff001fbd5d = 0x0;
    *(uint8_t*)0x7fff001fbd5c = 0x1;
    *(uint8_t*)0x7fff001fbd5b = 0x80;
    *(uint8_t*)0x7fff001fbd5a = 0x3;
    *(uint8_t*)0x7fff001fbd59 = 0x2c;
    *(uint64_t*)0x7fff001fbd58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbd57 = 0x0;
    *(uint8_t*)0x7fff001fbd56 = 0x0;
    *(uint8_t*)0x7fff001fbd55 = 0x0;
    *(uint8_t*)0x7fff001fbd54 = 0x1;
    *(uint8_t*)0x7fff001fbd53 = 0x80;
    *(uint8_t*)0x7fff001fbd52 = 0x3;
    *(uint8_t*)0x7fff001fbd51 = 0x2b;
    *(uint64_t*)0x7fff001fbd50 = v52087;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbd4f = 0x0;
    *(uint8_t*)0x7fff001fbd4e = 0x0;
    *(uint8_t*)0x7fff001fbd4d = 0x0;
    *(uint8_t*)0x7fff001fbd4c = 0x0;
    *(uint8_t*)0x7fff001fbd4b = 0x0;
    *(uint8_t*)0x7fff001fbd4a = 0x0;
    *(uint8_t*)0x7fff001fbd49 = 0x0;
    *(uint64_t*)0x7fff001fbd48 = v52072;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbd47 = t839;
    *(uint8_t*)0x7fff001fbd46 = t840;
    *(uint8_t*)0x7fff001fbd45 = t841;
    *(uint8_t*)0x7fff001fbd44 = t842;
    *(uint8_t*)0x7fff001fbd43 = t843;
    *(uint8_t*)0x7fff001fbd42 = t844;
    *(uint8_t*)0x7fff001fbd41 = t845;
    *(uint64_t*)0x7fff001fbd40 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbd3f = 0x0;
    *(uint8_t*)0x7fff001fbd3e = 0x0;
    *(uint8_t*)0x7fff001fbd3d = 0x0;
    *(uint8_t*)0x7fff001fbd3c = 0x1;
    *(uint8_t*)0x7fff001fbd3b = 0x80;
    *(uint8_t*)0x7fff001fbd3a = 0x18;
    *(uint8_t*)0x7fff001fbd39 = 0x5f;
    *(uint64_t*)0x7fff001fbd38 = v52103;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbd37 = 0x3d;
    *(uint8_t*)0x7fff001fbd36 = 0xba;
    *(uint8_t*)0x7fff001fbd35 = 0xe1;
    *(uint8_t*)0x7fff001fbd34 = 0x58;
    *(uint8_t*)0x7fff001fbd33 = 0x2e;
    *(uint8_t*)0x7fff001fbd32 = 0x83;
    *(uint8_t*)0x7fff001fbd31 = 0x6;
    *(uint64_t*)0x7fff001fbd30 = v51951;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbd2f = 0x0;
    *(uint8_t*)0x7fff001fbd2e = 0x0;
    *(uint8_t*)0x7fff001fbd2d = 0x0;
    *(uint8_t*)0x7fff001fbd2c = 0x0;
    *(uint8_t*)0x7fff001fbd2b = 0x0;
    *(uint8_t*)0x7fff001fbd2a = 0x0;
    *(uint8_t*)0x7fff001fbd29 = 0x0;
    *(uint64_t*)0x7fff001fbd28 = v51997;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbd27 = 0x81;
    *(uint8_t*)0x7fff001fbd26 = 0xaf;
    *(uint8_t*)0x7fff001fbd25 = 0x6d;
    *(uint8_t*)0x7fff001fbd24 = 0xbf;
    *(uint8_t*)0x7fff001fbd23 = 0x49;
    *(uint8_t*)0x7fff001fbd22 = 0x21;
    *(uint8_t*)0x7fff001fbd21 = 0x46;
    *(uint64_t*)0x7fff001fbd20 = v52057;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbcff = 0x0;
    *(uint8_t*)0x7fff001fbcfe = 0x0;
    *(uint8_t*)0x7fff001fbcfd = 0x0;
    *(uint8_t*)0x7fff001fbcfc = 0x1;
    *(uint8_t*)0x7fff001fbcfb = 0x80;
    *(uint8_t*)0x7fff001fbcfa = 0x3;
    *(uint8_t*)0x7fff001fbcf9 = 0x2c;
    *(uint64_t*)0x7fff001fbcf8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbcf7 = 0x0;
    *(uint8_t*)0x7fff001fbcf6 = 0x0;
    *(uint8_t*)0x7fff001fbcf5 = 0x0;
    *(uint8_t*)0x7fff001fbcf4 = 0x1;
    *(uint8_t*)0x7fff001fbcf3 = 0x80;
    *(uint8_t*)0x7fff001fbcf2 = 0x3;
    *(uint8_t*)0x7fff001fbcf1 = 0x2b;
    *(uint64_t*)0x7fff001fbcf0 = v52355;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbcef = 0x0;
    *(uint8_t*)0x7fff001fbcee = 0x0;
    *(uint8_t*)0x7fff001fbced = 0x0;
    *(uint8_t*)0x7fff001fbcec = 0x0;
    *(uint8_t*)0x7fff001fbceb = 0x0;
    *(uint8_t*)0x7fff001fbcea = 0x0;
    *(uint8_t*)0x7fff001fbce9 = 0x0;
    *(uint64_t*)0x7fff001fbce8 = v52340;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbce7 = t839;
    *(uint8_t*)0x7fff001fbce6 = t840;
    *(uint8_t*)0x7fff001fbce5 = t841;
    *(uint8_t*)0x7fff001fbce4 = t842;
    *(uint8_t*)0x7fff001fbce3 = t843;
    *(uint8_t*)0x7fff001fbce2 = t844;
    *(uint8_t*)0x7fff001fbce1 = t845;
    *(uint64_t*)0x7fff001fbce0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbcdf = 0x0;
    *(uint8_t*)0x7fff001fbcde = 0x0;
    *(uint8_t*)0x7fff001fbcdd = 0x0;
    *(uint8_t*)0x7fff001fbcdc = 0x1;
    *(uint8_t*)0x7fff001fbcdb = 0x80;
    *(uint8_t*)0x7fff001fbcda = 0x18;
    *(uint8_t*)0x7fff001fbcd9 = 0x5f;
    *(uint64_t*)0x7fff001fbcd8 = v52371;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbcd7 = 0x3d;
    *(uint8_t*)0x7fff001fbcd6 = 0xba;
    *(uint8_t*)0x7fff001fbcd5 = 0xe1;
    *(uint8_t*)0x7fff001fbcd4 = 0x58;
    *(uint8_t*)0x7fff001fbcd3 = 0x2e;
    *(uint8_t*)0x7fff001fbcd2 = 0x83;
    *(uint8_t*)0x7fff001fbcd1 = 0x6;
    *(uint64_t*)0x7fff001fbcd0 = v52219;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbccf = 0x0;
    *(uint8_t*)0x7fff001fbcce = 0x0;
    *(uint8_t*)0x7fff001fbccd = 0x0;
    *(uint8_t*)0x7fff001fbccc = 0x0;
    *(uint8_t*)0x7fff001fbccb = 0x0;
    *(uint8_t*)0x7fff001fbcca = 0x0;
    *(uint8_t*)0x7fff001fbcc9 = 0x0;
    *(uint64_t*)0x7fff001fbcc8 = v52265;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbcc7 = 0x81;
    *(uint8_t*)0x7fff001fbcc6 = 0xaf;
    *(uint8_t*)0x7fff001fbcc5 = 0x6d;
    *(uint8_t*)0x7fff001fbcc4 = 0xbf;
    *(uint8_t*)0x7fff001fbcc3 = 0x49;
    *(uint8_t*)0x7fff001fbcc2 = 0x21;
    *(uint8_t*)0x7fff001fbcc1 = 0x46;
    *(uint64_t*)0x7fff001fbcc0 = v52325;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbc9f = 0x0;
    *(uint8_t*)0x7fff001fbc9e = 0x0;
    *(uint8_t*)0x7fff001fbc9d = 0x0;
    *(uint8_t*)0x7fff001fbc9c = 0x1;
    *(uint8_t*)0x7fff001fbc9b = 0x80;
    *(uint8_t*)0x7fff001fbc9a = 0x3;
    *(uint8_t*)0x7fff001fbc99 = 0x2c;
    *(uint64_t*)0x7fff001fbc98 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbc97 = 0x0;
    *(uint8_t*)0x7fff001fbc96 = 0x0;
    *(uint8_t*)0x7fff001fbc95 = 0x0;
    *(uint8_t*)0x7fff001fbc94 = 0x1;
    *(uint8_t*)0x7fff001fbc93 = 0x80;
    *(uint8_t*)0x7fff001fbc92 = 0x3;
    *(uint8_t*)0x7fff001fbc91 = 0x2b;
    *(uint64_t*)0x7fff001fbc90 = v52623;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbc8f = 0x0;
    *(uint8_t*)0x7fff001fbc8e = 0x0;
    *(uint8_t*)0x7fff001fbc8d = 0x0;
    *(uint8_t*)0x7fff001fbc8c = 0x0;
    *(uint8_t*)0x7fff001fbc8b = 0x0;
    *(uint8_t*)0x7fff001fbc8a = 0x0;
    *(uint8_t*)0x7fff001fbc89 = 0x0;
    *(uint64_t*)0x7fff001fbc88 = v52608;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbc87 = t839;
    *(uint8_t*)0x7fff001fbc86 = t840;
    *(uint8_t*)0x7fff001fbc85 = t841;
    *(uint8_t*)0x7fff001fbc84 = t842;
    *(uint8_t*)0x7fff001fbc83 = t843;
    *(uint8_t*)0x7fff001fbc82 = t844;
    *(uint8_t*)0x7fff001fbc81 = t845;
    *(uint64_t*)0x7fff001fbc80 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbc7f = 0x0;
    *(uint8_t*)0x7fff001fbc7e = 0x0;
    *(uint8_t*)0x7fff001fbc7d = 0x0;
    *(uint8_t*)0x7fff001fbc7c = 0x1;
    *(uint8_t*)0x7fff001fbc7b = 0x80;
    *(uint8_t*)0x7fff001fbc7a = 0x18;
    *(uint8_t*)0x7fff001fbc79 = 0x5f;
    *(uint64_t*)0x7fff001fbc78 = v52639;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbc77 = 0x3d;
    *(uint8_t*)0x7fff001fbc76 = 0xba;
    *(uint8_t*)0x7fff001fbc75 = 0xe1;
    *(uint8_t*)0x7fff001fbc74 = 0x58;
    *(uint8_t*)0x7fff001fbc73 = 0x2e;
    *(uint8_t*)0x7fff001fbc72 = 0x83;
    *(uint8_t*)0x7fff001fbc71 = 0x6;
    *(uint64_t*)0x7fff001fbc70 = v52487;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbc6f = 0x0;
    *(uint8_t*)0x7fff001fbc6e = 0x0;
    *(uint8_t*)0x7fff001fbc6d = 0x0;
    *(uint8_t*)0x7fff001fbc6c = 0x0;
    *(uint8_t*)0x7fff001fbc6b = 0x0;
    *(uint8_t*)0x7fff001fbc6a = 0x0;
    *(uint8_t*)0x7fff001fbc69 = 0x0;
    *(uint64_t*)0x7fff001fbc68 = v52533;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbc67 = 0x81;
    *(uint8_t*)0x7fff001fbc66 = 0xaf;
    *(uint8_t*)0x7fff001fbc65 = 0x6d;
    *(uint8_t*)0x7fff001fbc64 = 0xbf;
    *(uint8_t*)0x7fff001fbc63 = 0x49;
    *(uint8_t*)0x7fff001fbc62 = 0x21;
    *(uint8_t*)0x7fff001fbc61 = 0x46;
    *(uint64_t*)0x7fff001fbc60 = v52593;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbc3f = 0x0;
    *(uint8_t*)0x7fff001fbc3e = 0x0;
    *(uint8_t*)0x7fff001fbc3d = 0x0;
    *(uint8_t*)0x7fff001fbc3c = 0x1;
    *(uint8_t*)0x7fff001fbc3b = 0x80;
    *(uint8_t*)0x7fff001fbc3a = 0x3;
    *(uint8_t*)0x7fff001fbc39 = 0x2c;
    *(uint64_t*)0x7fff001fbc38 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbc37 = 0x0;
    *(uint8_t*)0x7fff001fbc36 = 0x0;
    *(uint8_t*)0x7fff001fbc35 = 0x0;
    *(uint8_t*)0x7fff001fbc34 = 0x1;
    *(uint8_t*)0x7fff001fbc33 = 0x80;
    *(uint8_t*)0x7fff001fbc32 = 0x3;
    *(uint8_t*)0x7fff001fbc31 = 0x2b;
    *(uint64_t*)0x7fff001fbc30 = v52891;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbc2f = 0x0;
    *(uint8_t*)0x7fff001fbc2e = 0x0;
    *(uint8_t*)0x7fff001fbc2d = 0x0;
    *(uint8_t*)0x7fff001fbc2c = 0x0;
    *(uint8_t*)0x7fff001fbc2b = 0x0;
    *(uint8_t*)0x7fff001fbc2a = 0x0;
    *(uint8_t*)0x7fff001fbc29 = 0x0;
    *(uint64_t*)0x7fff001fbc28 = v52876;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbc27 = t839;
    *(uint8_t*)0x7fff001fbc26 = t840;
    *(uint8_t*)0x7fff001fbc25 = t841;
    *(uint8_t*)0x7fff001fbc24 = t842;
    *(uint8_t*)0x7fff001fbc23 = t843;
    *(uint8_t*)0x7fff001fbc22 = t844;
    *(uint8_t*)0x7fff001fbc21 = t845;
    *(uint64_t*)0x7fff001fbc20 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbc1f = 0x0;
    *(uint8_t*)0x7fff001fbc1e = 0x0;
    *(uint8_t*)0x7fff001fbc1d = 0x0;
    *(uint8_t*)0x7fff001fbc1c = 0x1;
    *(uint8_t*)0x7fff001fbc1b = 0x80;
    *(uint8_t*)0x7fff001fbc1a = 0x18;
    *(uint8_t*)0x7fff001fbc19 = 0x5f;
    *(uint64_t*)0x7fff001fbc18 = v52907;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbc17 = 0x3d;
    *(uint8_t*)0x7fff001fbc16 = 0xba;
    *(uint8_t*)0x7fff001fbc15 = 0xe1;
    *(uint8_t*)0x7fff001fbc14 = 0x58;
    *(uint8_t*)0x7fff001fbc13 = 0x2e;
    *(uint8_t*)0x7fff001fbc12 = 0x83;
    *(uint8_t*)0x7fff001fbc11 = 0x6;
    *(uint64_t*)0x7fff001fbc10 = v52755;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbc0f = 0x0;
    *(uint8_t*)0x7fff001fbc0e = 0x0;
    *(uint8_t*)0x7fff001fbc0d = 0x0;
    *(uint8_t*)0x7fff001fbc0c = 0x0;
    *(uint8_t*)0x7fff001fbc0b = 0x0;
    *(uint8_t*)0x7fff001fbc0a = 0x0;
    *(uint8_t*)0x7fff001fbc09 = 0x0;
    *(uint64_t*)0x7fff001fbc08 = v52801;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbc07 = 0x81;
    *(uint8_t*)0x7fff001fbc06 = 0xaf;
    *(uint8_t*)0x7fff001fbc05 = 0x6d;
    *(uint8_t*)0x7fff001fbc04 = 0xbf;
    *(uint8_t*)0x7fff001fbc03 = 0x49;
    *(uint8_t*)0x7fff001fbc02 = 0x21;
    *(uint8_t*)0x7fff001fbc01 = 0x46;
    *(uint64_t*)0x7fff001fbc00 = v52861;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbbdf = 0x0;
    *(uint8_t*)0x7fff001fbbde = 0x0;
    *(uint8_t*)0x7fff001fbbdd = 0x0;
    *(uint8_t*)0x7fff001fbbdc = 0x1;
    *(uint8_t*)0x7fff001fbbdb = 0x80;
    *(uint8_t*)0x7fff001fbbda = 0x3;
    *(uint8_t*)0x7fff001fbbd9 = 0x2c;
    *(uint64_t*)0x7fff001fbbd8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbbd7 = 0x0;
    *(uint8_t*)0x7fff001fbbd6 = 0x0;
    *(uint8_t*)0x7fff001fbbd5 = 0x0;
    *(uint8_t*)0x7fff001fbbd4 = 0x1;
    *(uint8_t*)0x7fff001fbbd3 = 0x80;
    *(uint8_t*)0x7fff001fbbd2 = 0x3;
    *(uint8_t*)0x7fff001fbbd1 = 0x2b;
    *(uint64_t*)0x7fff001fbbd0 = v53159;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbbcf = 0x0;
    *(uint8_t*)0x7fff001fbbce = 0x0;
    *(uint8_t*)0x7fff001fbbcd = 0x0;
    *(uint8_t*)0x7fff001fbbcc = 0x0;
    *(uint8_t*)0x7fff001fbbcb = 0x0;
    *(uint8_t*)0x7fff001fbbca = 0x0;
    *(uint8_t*)0x7fff001fbbc9 = 0x0;
    *(uint64_t*)0x7fff001fbbc8 = v53144;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbbc7 = t839;
    *(uint8_t*)0x7fff001fbbc6 = t840;
    *(uint8_t*)0x7fff001fbbc5 = t841;
    *(uint8_t*)0x7fff001fbbc4 = t842;
    *(uint8_t*)0x7fff001fbbc3 = t843;
    *(uint8_t*)0x7fff001fbbc2 = t844;
    *(uint8_t*)0x7fff001fbbc1 = t845;
    *(uint64_t*)0x7fff001fbbc0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbbbf = 0x0;
    *(uint8_t*)0x7fff001fbbbe = 0x0;
    *(uint8_t*)0x7fff001fbbbd = 0x0;
    *(uint8_t*)0x7fff001fbbbc = 0x1;
    *(uint8_t*)0x7fff001fbbbb = 0x80;
    *(uint8_t*)0x7fff001fbbba = 0x18;
    *(uint8_t*)0x7fff001fbbb9 = 0x5f;
    *(uint64_t*)0x7fff001fbbb8 = v53175;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbbb7 = 0x3d;
    *(uint8_t*)0x7fff001fbbb6 = 0xba;
    *(uint8_t*)0x7fff001fbbb5 = 0xe1;
    *(uint8_t*)0x7fff001fbbb4 = 0x58;
    *(uint8_t*)0x7fff001fbbb3 = 0x2e;
    *(uint8_t*)0x7fff001fbbb2 = 0x83;
    *(uint8_t*)0x7fff001fbbb1 = 0x6;
    *(uint64_t*)0x7fff001fbbb0 = v53023;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbbaf = 0x0;
    *(uint8_t*)0x7fff001fbbae = 0x0;
    *(uint8_t*)0x7fff001fbbad = 0x0;
    *(uint8_t*)0x7fff001fbbac = 0x0;
    *(uint8_t*)0x7fff001fbbab = 0x0;
    *(uint8_t*)0x7fff001fbbaa = 0x0;
    *(uint8_t*)0x7fff001fbba9 = 0x0;
    *(uint64_t*)0x7fff001fbba8 = v53069;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbba7 = 0x81;
    *(uint8_t*)0x7fff001fbba6 = 0xaf;
    *(uint8_t*)0x7fff001fbba5 = 0x6d;
    *(uint8_t*)0x7fff001fbba4 = 0xbf;
    *(uint8_t*)0x7fff001fbba3 = 0x49;
    *(uint8_t*)0x7fff001fbba2 = 0x21;
    *(uint8_t*)0x7fff001fbba1 = 0x46;
    *(uint64_t*)0x7fff001fbba0 = v53129;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbb7f = 0x0;
    *(uint8_t*)0x7fff001fbb7e = 0x0;
    *(uint8_t*)0x7fff001fbb7d = 0x0;
    *(uint8_t*)0x7fff001fbb7c = 0x1;
    *(uint8_t*)0x7fff001fbb7b = 0x80;
    *(uint8_t*)0x7fff001fbb7a = 0x3;
    *(uint8_t*)0x7fff001fbb79 = 0x2c;
    *(uint64_t*)0x7fff001fbb78 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbb77 = 0x0;
    *(uint8_t*)0x7fff001fbb76 = 0x0;
    *(uint8_t*)0x7fff001fbb75 = 0x0;
    *(uint8_t*)0x7fff001fbb74 = 0x1;
    *(uint8_t*)0x7fff001fbb73 = 0x80;
    *(uint8_t*)0x7fff001fbb72 = 0x3;
    *(uint8_t*)0x7fff001fbb71 = 0x2b;
    *(uint64_t*)0x7fff001fbb70 = v53427;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbb6f = 0x0;
    *(uint8_t*)0x7fff001fbb6e = 0x0;
    *(uint8_t*)0x7fff001fbb6d = 0x0;
    *(uint8_t*)0x7fff001fbb6c = 0x0;
    *(uint8_t*)0x7fff001fbb6b = 0x0;
    *(uint8_t*)0x7fff001fbb6a = 0x0;
    *(uint8_t*)0x7fff001fbb69 = 0x0;
    *(uint64_t*)0x7fff001fbb68 = v53412;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbb67 = t839;
    *(uint8_t*)0x7fff001fbb66 = t840;
    *(uint8_t*)0x7fff001fbb65 = t841;
    *(uint8_t*)0x7fff001fbb64 = t842;
    *(uint8_t*)0x7fff001fbb63 = t843;
    *(uint8_t*)0x7fff001fbb62 = t844;
    *(uint8_t*)0x7fff001fbb61 = t845;
    *(uint64_t*)0x7fff001fbb60 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbb5f = 0x0;
    *(uint8_t*)0x7fff001fbb5e = 0x0;
    *(uint8_t*)0x7fff001fbb5d = 0x0;
    *(uint8_t*)0x7fff001fbb5c = 0x1;
    *(uint8_t*)0x7fff001fbb5b = 0x80;
    *(uint8_t*)0x7fff001fbb5a = 0x18;
    *(uint8_t*)0x7fff001fbb59 = 0x5f;
    *(uint64_t*)0x7fff001fbb58 = v53443;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbb57 = 0x3d;
    *(uint8_t*)0x7fff001fbb56 = 0xba;
    *(uint8_t*)0x7fff001fbb55 = 0xe1;
    *(uint8_t*)0x7fff001fbb54 = 0x58;
    *(uint8_t*)0x7fff001fbb53 = 0x2e;
    *(uint8_t*)0x7fff001fbb52 = 0x83;
    *(uint8_t*)0x7fff001fbb51 = 0x6;
    *(uint64_t*)0x7fff001fbb50 = v53291;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbb4f = 0x0;
    *(uint8_t*)0x7fff001fbb4e = 0x0;
    *(uint8_t*)0x7fff001fbb4d = 0x0;
    *(uint8_t*)0x7fff001fbb4c = 0x0;
    *(uint8_t*)0x7fff001fbb4b = 0x0;
    *(uint8_t*)0x7fff001fbb4a = 0x0;
    *(uint8_t*)0x7fff001fbb49 = 0x0;
    *(uint64_t*)0x7fff001fbb48 = v53337;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbb47 = 0x81;
    *(uint8_t*)0x7fff001fbb46 = 0xaf;
    *(uint8_t*)0x7fff001fbb45 = 0x6d;
    *(uint8_t*)0x7fff001fbb44 = 0xbf;
    *(uint8_t*)0x7fff001fbb43 = 0x49;
    *(uint8_t*)0x7fff001fbb42 = 0x21;
    *(uint8_t*)0x7fff001fbb41 = 0x46;
    *(uint64_t*)0x7fff001fbb40 = v53397;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbb1f = 0x0;
    *(uint8_t*)0x7fff001fbb1e = 0x0;
    *(uint8_t*)0x7fff001fbb1d = 0x0;
    *(uint8_t*)0x7fff001fbb1c = 0x1;
    *(uint8_t*)0x7fff001fbb1b = 0x80;
    *(uint8_t*)0x7fff001fbb1a = 0x3;
    *(uint8_t*)0x7fff001fbb19 = 0x2c;
    *(uint64_t*)0x7fff001fbb18 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbb17 = 0x0;
    *(uint8_t*)0x7fff001fbb16 = 0x0;
    *(uint8_t*)0x7fff001fbb15 = 0x0;
    *(uint8_t*)0x7fff001fbb14 = 0x1;
    *(uint8_t*)0x7fff001fbb13 = 0x80;
    *(uint8_t*)0x7fff001fbb12 = 0x3;
    *(uint8_t*)0x7fff001fbb11 = 0x2b;
    *(uint64_t*)0x7fff001fbb10 = v53695;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbb0f = 0x0;
    *(uint8_t*)0x7fff001fbb0e = 0x0;
    *(uint8_t*)0x7fff001fbb0d = 0x0;
    *(uint8_t*)0x7fff001fbb0c = 0x0;
    *(uint8_t*)0x7fff001fbb0b = 0x0;
    *(uint8_t*)0x7fff001fbb0a = 0x0;
    *(uint8_t*)0x7fff001fbb09 = 0x0;
    *(uint64_t*)0x7fff001fbb08 = v53680;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbb07 = t839;
    *(uint8_t*)0x7fff001fbb06 = t840;
    *(uint8_t*)0x7fff001fbb05 = t841;
    *(uint8_t*)0x7fff001fbb04 = t842;
    *(uint8_t*)0x7fff001fbb03 = t843;
    *(uint8_t*)0x7fff001fbb02 = t844;
    *(uint8_t*)0x7fff001fbb01 = t845;
    *(uint64_t*)0x7fff001fbb00 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fbaff = 0x0;
    *(uint8_t*)0x7fff001fbafe = 0x0;
    *(uint8_t*)0x7fff001fbafd = 0x0;
    *(uint8_t*)0x7fff001fbafc = 0x1;
    *(uint8_t*)0x7fff001fbafb = 0x80;
    *(uint8_t*)0x7fff001fbafa = 0x18;
    *(uint8_t*)0x7fff001fbaf9 = 0x5f;
    *(uint64_t*)0x7fff001fbaf8 = v53711;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fbaf7 = 0x3d;
    *(uint8_t*)0x7fff001fbaf6 = 0xba;
    *(uint8_t*)0x7fff001fbaf5 = 0xe1;
    *(uint8_t*)0x7fff001fbaf4 = 0x58;
    *(uint8_t*)0x7fff001fbaf3 = 0x2e;
    *(uint8_t*)0x7fff001fbaf2 = 0x83;
    *(uint8_t*)0x7fff001fbaf1 = 0x6;
    *(uint64_t*)0x7fff001fbaf0 = v53559;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fbaef = 0x0;
    *(uint8_t*)0x7fff001fbaee = 0x0;
    *(uint8_t*)0x7fff001fbaed = 0x0;
    *(uint8_t*)0x7fff001fbaec = 0x0;
    *(uint8_t*)0x7fff001fbaeb = 0x0;
    *(uint8_t*)0x7fff001fbaea = 0x0;
    *(uint8_t*)0x7fff001fbae9 = 0x0;
    *(uint64_t*)0x7fff001fbae8 = v53605;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fbae7 = 0x81;
    *(uint8_t*)0x7fff001fbae6 = 0xaf;
    *(uint8_t*)0x7fff001fbae5 = 0x6d;
    *(uint8_t*)0x7fff001fbae4 = 0xbf;
    *(uint8_t*)0x7fff001fbae3 = 0x49;
    *(uint8_t*)0x7fff001fbae2 = 0x21;
    *(uint8_t*)0x7fff001fbae1 = 0x46;
    *(uint64_t*)0x7fff001fbae0 = v53665;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fbabf = 0x0;
    *(uint8_t*)0x7fff001fbabe = 0x0;
    *(uint8_t*)0x7fff001fbabd = 0x0;
    *(uint8_t*)0x7fff001fbabc = 0x1;
    *(uint8_t*)0x7fff001fbabb = 0x80;
    *(uint8_t*)0x7fff001fbaba = 0x3;
    *(uint8_t*)0x7fff001fbab9 = 0x2c;
    *(uint64_t*)0x7fff001fbab8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fbab7 = 0x0;
    *(uint8_t*)0x7fff001fbab6 = 0x0;
    *(uint8_t*)0x7fff001fbab5 = 0x0;
    *(uint8_t*)0x7fff001fbab4 = 0x1;
    *(uint8_t*)0x7fff001fbab3 = 0x80;
    *(uint8_t*)0x7fff001fbab2 = 0x3;
    *(uint8_t*)0x7fff001fbab1 = 0x2b;
    *(uint64_t*)0x7fff001fbab0 = v53963;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fbaaf = 0x0;
    *(uint8_t*)0x7fff001fbaae = 0x0;
    *(uint8_t*)0x7fff001fbaad = 0x0;
    *(uint8_t*)0x7fff001fbaac = 0x0;
    *(uint8_t*)0x7fff001fbaab = 0x0;
    *(uint8_t*)0x7fff001fbaaa = 0x0;
    *(uint8_t*)0x7fff001fbaa9 = 0x0;
    *(uint64_t*)0x7fff001fbaa8 = v53948;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fbaa7 = t839;
    *(uint8_t*)0x7fff001fbaa6 = t840;
    *(uint8_t*)0x7fff001fbaa5 = t841;
    *(uint8_t*)0x7fff001fbaa4 = t842;
    *(uint8_t*)0x7fff001fbaa3 = t843;
    *(uint8_t*)0x7fff001fbaa2 = t844;
    *(uint8_t*)0x7fff001fbaa1 = t845;
    *(uint64_t*)0x7fff001fbaa0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fba9f = 0x0;
    *(uint8_t*)0x7fff001fba9e = 0x0;
    *(uint8_t*)0x7fff001fba9d = 0x0;
    *(uint8_t*)0x7fff001fba9c = 0x1;
    *(uint8_t*)0x7fff001fba9b = 0x80;
    *(uint8_t*)0x7fff001fba9a = 0x18;
    *(uint8_t*)0x7fff001fba99 = 0x5f;
    *(uint64_t*)0x7fff001fba98 = v53979;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fba97 = 0x3d;
    *(uint8_t*)0x7fff001fba96 = 0xba;
    *(uint8_t*)0x7fff001fba95 = 0xe1;
    *(uint8_t*)0x7fff001fba94 = 0x58;
    *(uint8_t*)0x7fff001fba93 = 0x2e;
    *(uint8_t*)0x7fff001fba92 = 0x83;
    *(uint8_t*)0x7fff001fba91 = 0x6;
    *(uint64_t*)0x7fff001fba90 = v53827;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fba8f = 0x0;
    *(uint8_t*)0x7fff001fba8e = 0x0;
    *(uint8_t*)0x7fff001fba8d = 0x0;
    *(uint8_t*)0x7fff001fba8c = 0x0;
    *(uint8_t*)0x7fff001fba8b = 0x0;
    *(uint8_t*)0x7fff001fba8a = 0x0;
    *(uint8_t*)0x7fff001fba89 = 0x0;
    *(uint64_t*)0x7fff001fba88 = v53873;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fba87 = 0x81;
    *(uint8_t*)0x7fff001fba86 = 0xaf;
    *(uint8_t*)0x7fff001fba85 = 0x6d;
    *(uint8_t*)0x7fff001fba84 = 0xbf;
    *(uint8_t*)0x7fff001fba83 = 0x49;
    *(uint8_t*)0x7fff001fba82 = 0x21;
    *(uint8_t*)0x7fff001fba81 = 0x46;
    *(uint64_t*)0x7fff001fba80 = v53933;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fba5f = 0x0;
    *(uint8_t*)0x7fff001fba5e = 0x0;
    *(uint8_t*)0x7fff001fba5d = 0x0;
    *(uint8_t*)0x7fff001fba5c = 0x1;
    *(uint8_t*)0x7fff001fba5b = 0x80;
    *(uint8_t*)0x7fff001fba5a = 0x3;
    *(uint8_t*)0x7fff001fba59 = 0x2c;
    *(uint64_t*)0x7fff001fba58 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fba57 = 0x0;
    *(uint8_t*)0x7fff001fba56 = 0x0;
    *(uint8_t*)0x7fff001fba55 = 0x0;
    *(uint8_t*)0x7fff001fba54 = 0x1;
    *(uint8_t*)0x7fff001fba53 = 0x80;
    *(uint8_t*)0x7fff001fba52 = 0x3;
    *(uint8_t*)0x7fff001fba51 = 0x2b;
    *(uint64_t*)0x7fff001fba50 = v54231;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fba4f = 0x0;
    *(uint8_t*)0x7fff001fba4e = 0x0;
    *(uint8_t*)0x7fff001fba4d = 0x0;
    *(uint8_t*)0x7fff001fba4c = 0x0;
    *(uint8_t*)0x7fff001fba4b = 0x0;
    *(uint8_t*)0x7fff001fba4a = 0x0;
    *(uint8_t*)0x7fff001fba49 = 0x0;
    *(uint64_t*)0x7fff001fba48 = v54216;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fba47 = t839;
    *(uint8_t*)0x7fff001fba46 = t840;
    *(uint8_t*)0x7fff001fba45 = t841;
    *(uint8_t*)0x7fff001fba44 = t842;
    *(uint8_t*)0x7fff001fba43 = t843;
    *(uint8_t*)0x7fff001fba42 = t844;
    *(uint8_t*)0x7fff001fba41 = t845;
    *(uint64_t*)0x7fff001fba40 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fba3f = 0x0;
    *(uint8_t*)0x7fff001fba3e = 0x0;
    *(uint8_t*)0x7fff001fba3d = 0x0;
    *(uint8_t*)0x7fff001fba3c = 0x1;
    *(uint8_t*)0x7fff001fba3b = 0x80;
    *(uint8_t*)0x7fff001fba3a = 0x18;
    *(uint8_t*)0x7fff001fba39 = 0x5f;
    *(uint64_t*)0x7fff001fba38 = v54247;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fba37 = 0x3d;
    *(uint8_t*)0x7fff001fba36 = 0xba;
    *(uint8_t*)0x7fff001fba35 = 0xe1;
    *(uint8_t*)0x7fff001fba34 = 0x58;
    *(uint8_t*)0x7fff001fba33 = 0x2e;
    *(uint8_t*)0x7fff001fba32 = 0x83;
    *(uint8_t*)0x7fff001fba31 = 0x6;
    *(uint64_t*)0x7fff001fba30 = v54095;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fba2f = 0x0;
    *(uint8_t*)0x7fff001fba2e = 0x0;
    *(uint8_t*)0x7fff001fba2d = 0x0;
    *(uint8_t*)0x7fff001fba2c = 0x0;
    *(uint8_t*)0x7fff001fba2b = 0x0;
    *(uint8_t*)0x7fff001fba2a = 0x0;
    *(uint8_t*)0x7fff001fba29 = 0x0;
    *(uint64_t*)0x7fff001fba28 = v54141;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fba27 = 0x81;
    *(uint8_t*)0x7fff001fba26 = 0xaf;
    *(uint8_t*)0x7fff001fba25 = 0x6d;
    *(uint8_t*)0x7fff001fba24 = 0xbf;
    *(uint8_t*)0x7fff001fba23 = 0x49;
    *(uint8_t*)0x7fff001fba22 = 0x21;
    *(uint8_t*)0x7fff001fba21 = 0x46;
    *(uint64_t*)0x7fff001fba20 = v54201;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb9ff = 0x0;
    *(uint8_t*)0x7fff001fb9fe = 0x0;
    *(uint8_t*)0x7fff001fb9fd = 0x0;
    *(uint8_t*)0x7fff001fb9fc = 0x1;
    *(uint8_t*)0x7fff001fb9fb = 0x80;
    *(uint8_t*)0x7fff001fb9fa = 0x3;
    *(uint8_t*)0x7fff001fb9f9 = 0x2c;
    *(uint64_t*)0x7fff001fb9f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb9f7 = 0x0;
    *(uint8_t*)0x7fff001fb9f6 = 0x0;
    *(uint8_t*)0x7fff001fb9f5 = 0x0;
    *(uint8_t*)0x7fff001fb9f4 = 0x1;
    *(uint8_t*)0x7fff001fb9f3 = 0x80;
    *(uint8_t*)0x7fff001fb9f2 = 0x3;
    *(uint8_t*)0x7fff001fb9f1 = 0x2b;
    *(uint64_t*)0x7fff001fb9f0 = v54499;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb9ef = 0x0;
    *(uint8_t*)0x7fff001fb9ee = 0x0;
    *(uint8_t*)0x7fff001fb9ed = 0x0;
    *(uint8_t*)0x7fff001fb9ec = 0x0;
    *(uint8_t*)0x7fff001fb9eb = 0x0;
    *(uint8_t*)0x7fff001fb9ea = 0x0;
    *(uint8_t*)0x7fff001fb9e9 = 0x0;
    *(uint64_t*)0x7fff001fb9e8 = v54484;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb9e7 = t839;
    *(uint8_t*)0x7fff001fb9e6 = t840;
    *(uint8_t*)0x7fff001fb9e5 = t841;
    *(uint8_t*)0x7fff001fb9e4 = t842;
    *(uint8_t*)0x7fff001fb9e3 = t843;
    *(uint8_t*)0x7fff001fb9e2 = t844;
    *(uint8_t*)0x7fff001fb9e1 = t845;
    *(uint64_t*)0x7fff001fb9e0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb9df = 0x0;
    *(uint8_t*)0x7fff001fb9de = 0x0;
    *(uint8_t*)0x7fff001fb9dd = 0x0;
    *(uint8_t*)0x7fff001fb9dc = 0x1;
    *(uint8_t*)0x7fff001fb9db = 0x80;
    *(uint8_t*)0x7fff001fb9da = 0x18;
    *(uint8_t*)0x7fff001fb9d9 = 0x5f;
    *(uint64_t*)0x7fff001fb9d8 = v54515;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb9d7 = 0x3d;
    *(uint8_t*)0x7fff001fb9d6 = 0xba;
    *(uint8_t*)0x7fff001fb9d5 = 0xe1;
    *(uint8_t*)0x7fff001fb9d4 = 0x58;
    *(uint8_t*)0x7fff001fb9d3 = 0x2e;
    *(uint8_t*)0x7fff001fb9d2 = 0x83;
    *(uint8_t*)0x7fff001fb9d1 = 0x6;
    *(uint64_t*)0x7fff001fb9d0 = v54363;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb9cf = 0x0;
    *(uint8_t*)0x7fff001fb9ce = 0x0;
    *(uint8_t*)0x7fff001fb9cd = 0x0;
    *(uint8_t*)0x7fff001fb9cc = 0x0;
    *(uint8_t*)0x7fff001fb9cb = 0x0;
    *(uint8_t*)0x7fff001fb9ca = 0x0;
    *(uint8_t*)0x7fff001fb9c9 = 0x0;
    *(uint64_t*)0x7fff001fb9c8 = v54409;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb9c7 = 0x81;
    *(uint8_t*)0x7fff001fb9c6 = 0xaf;
    *(uint8_t*)0x7fff001fb9c5 = 0x6d;
    *(uint8_t*)0x7fff001fb9c4 = 0xbf;
    *(uint8_t*)0x7fff001fb9c3 = 0x49;
    *(uint8_t*)0x7fff001fb9c2 = 0x21;
    *(uint8_t*)0x7fff001fb9c1 = 0x46;
    *(uint64_t*)0x7fff001fb9c0 = v54469;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb99f = 0x0;
    *(uint8_t*)0x7fff001fb99e = 0x0;
    *(uint8_t*)0x7fff001fb99d = 0x0;
    *(uint8_t*)0x7fff001fb99c = 0x1;
    *(uint8_t*)0x7fff001fb99b = 0x80;
    *(uint8_t*)0x7fff001fb99a = 0x3;
    *(uint8_t*)0x7fff001fb999 = 0x2c;
    *(uint64_t*)0x7fff001fb998 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb997 = 0x0;
    *(uint8_t*)0x7fff001fb996 = 0x0;
    *(uint8_t*)0x7fff001fb995 = 0x0;
    *(uint8_t*)0x7fff001fb994 = 0x1;
    *(uint8_t*)0x7fff001fb993 = 0x80;
    *(uint8_t*)0x7fff001fb992 = 0x3;
    *(uint8_t*)0x7fff001fb991 = 0x2b;
    *(uint64_t*)0x7fff001fb990 = v54767;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb98f = 0x0;
    *(uint8_t*)0x7fff001fb98e = 0x0;
    *(uint8_t*)0x7fff001fb98d = 0x0;
    *(uint8_t*)0x7fff001fb98c = 0x0;
    *(uint8_t*)0x7fff001fb98b = 0x0;
    *(uint8_t*)0x7fff001fb98a = 0x0;
    *(uint8_t*)0x7fff001fb989 = 0x0;
    *(uint64_t*)0x7fff001fb988 = v54752;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb987 = t839;
    *(uint8_t*)0x7fff001fb986 = t840;
    *(uint8_t*)0x7fff001fb985 = t841;
    *(uint8_t*)0x7fff001fb984 = t842;
    *(uint8_t*)0x7fff001fb983 = t843;
    *(uint8_t*)0x7fff001fb982 = t844;
    *(uint8_t*)0x7fff001fb981 = t845;
    *(uint64_t*)0x7fff001fb980 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb97f = 0x0;
    *(uint8_t*)0x7fff001fb97e = 0x0;
    *(uint8_t*)0x7fff001fb97d = 0x0;
    *(uint8_t*)0x7fff001fb97c = 0x1;
    *(uint8_t*)0x7fff001fb97b = 0x80;
    *(uint8_t*)0x7fff001fb97a = 0x18;
    *(uint8_t*)0x7fff001fb979 = 0x5f;
    *(uint64_t*)0x7fff001fb978 = v54783;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb977 = 0x3d;
    *(uint8_t*)0x7fff001fb976 = 0xba;
    *(uint8_t*)0x7fff001fb975 = 0xe1;
    *(uint8_t*)0x7fff001fb974 = 0x58;
    *(uint8_t*)0x7fff001fb973 = 0x2e;
    *(uint8_t*)0x7fff001fb972 = 0x83;
    *(uint8_t*)0x7fff001fb971 = 0x6;
    *(uint64_t*)0x7fff001fb970 = v54631;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb96f = 0x0;
    *(uint8_t*)0x7fff001fb96e = 0x0;
    *(uint8_t*)0x7fff001fb96d = 0x0;
    *(uint8_t*)0x7fff001fb96c = 0x0;
    *(uint8_t*)0x7fff001fb96b = 0x0;
    *(uint8_t*)0x7fff001fb96a = 0x0;
    *(uint8_t*)0x7fff001fb969 = 0x0;
    *(uint64_t*)0x7fff001fb968 = v54677;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb967 = 0x81;
    *(uint8_t*)0x7fff001fb966 = 0xaf;
    *(uint8_t*)0x7fff001fb965 = 0x6d;
    *(uint8_t*)0x7fff001fb964 = 0xbf;
    *(uint8_t*)0x7fff001fb963 = 0x49;
    *(uint8_t*)0x7fff001fb962 = 0x21;
    *(uint8_t*)0x7fff001fb961 = 0x46;
    *(uint64_t*)0x7fff001fb960 = v54737;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb93f = 0x0;
    *(uint8_t*)0x7fff001fb93e = 0x0;
    *(uint8_t*)0x7fff001fb93d = 0x0;
    *(uint8_t*)0x7fff001fb93c = 0x1;
    *(uint8_t*)0x7fff001fb93b = 0x80;
    *(uint8_t*)0x7fff001fb93a = 0x3;
    *(uint8_t*)0x7fff001fb939 = 0x2c;
    *(uint64_t*)0x7fff001fb938 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb937 = 0x0;
    *(uint8_t*)0x7fff001fb936 = 0x0;
    *(uint8_t*)0x7fff001fb935 = 0x0;
    *(uint8_t*)0x7fff001fb934 = 0x1;
    *(uint8_t*)0x7fff001fb933 = 0x80;
    *(uint8_t*)0x7fff001fb932 = 0x3;
    *(uint8_t*)0x7fff001fb931 = 0x2b;
    *(uint64_t*)0x7fff001fb930 = v55035;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb92f = 0x0;
    *(uint8_t*)0x7fff001fb92e = 0x0;
    *(uint8_t*)0x7fff001fb92d = 0x0;
    *(uint8_t*)0x7fff001fb92c = 0x0;
    *(uint8_t*)0x7fff001fb92b = 0x0;
    *(uint8_t*)0x7fff001fb92a = 0x0;
    *(uint8_t*)0x7fff001fb929 = 0x0;
    *(uint64_t*)0x7fff001fb928 = v55020;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb927 = t839;
    *(uint8_t*)0x7fff001fb926 = t840;
    *(uint8_t*)0x7fff001fb925 = t841;
    *(uint8_t*)0x7fff001fb924 = t842;
    *(uint8_t*)0x7fff001fb923 = t843;
    *(uint8_t*)0x7fff001fb922 = t844;
    *(uint8_t*)0x7fff001fb921 = t845;
    *(uint64_t*)0x7fff001fb920 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb91f = 0x0;
    *(uint8_t*)0x7fff001fb91e = 0x0;
    *(uint8_t*)0x7fff001fb91d = 0x0;
    *(uint8_t*)0x7fff001fb91c = 0x1;
    *(uint8_t*)0x7fff001fb91b = 0x80;
    *(uint8_t*)0x7fff001fb91a = 0x18;
    *(uint8_t*)0x7fff001fb919 = 0x5f;
    *(uint64_t*)0x7fff001fb918 = v55051;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb917 = 0x3d;
    *(uint8_t*)0x7fff001fb916 = 0xba;
    *(uint8_t*)0x7fff001fb915 = 0xe1;
    *(uint8_t*)0x7fff001fb914 = 0x58;
    *(uint8_t*)0x7fff001fb913 = 0x2e;
    *(uint8_t*)0x7fff001fb912 = 0x83;
    *(uint8_t*)0x7fff001fb911 = 0x6;
    *(uint64_t*)0x7fff001fb910 = v54899;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb90f = 0x0;
    *(uint8_t*)0x7fff001fb90e = 0x0;
    *(uint8_t*)0x7fff001fb90d = 0x0;
    *(uint8_t*)0x7fff001fb90c = 0x0;
    *(uint8_t*)0x7fff001fb90b = 0x0;
    *(uint8_t*)0x7fff001fb90a = 0x0;
    *(uint8_t*)0x7fff001fb909 = 0x0;
    *(uint64_t*)0x7fff001fb908 = v54945;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb907 = 0x81;
    *(uint8_t*)0x7fff001fb906 = 0xaf;
    *(uint8_t*)0x7fff001fb905 = 0x6d;
    *(uint8_t*)0x7fff001fb904 = 0xbf;
    *(uint8_t*)0x7fff001fb903 = 0x49;
    *(uint8_t*)0x7fff001fb902 = 0x21;
    *(uint8_t*)0x7fff001fb901 = 0x46;
    *(uint64_t*)0x7fff001fb900 = v55005;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb8df = 0x0;
    *(uint8_t*)0x7fff001fb8de = 0x0;
    *(uint8_t*)0x7fff001fb8dd = 0x0;
    *(uint8_t*)0x7fff001fb8dc = 0x1;
    *(uint8_t*)0x7fff001fb8db = 0x80;
    *(uint8_t*)0x7fff001fb8da = 0x3;
    *(uint8_t*)0x7fff001fb8d9 = 0x2c;
    *(uint64_t*)0x7fff001fb8d8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb8d7 = 0x0;
    *(uint8_t*)0x7fff001fb8d6 = 0x0;
    *(uint8_t*)0x7fff001fb8d5 = 0x0;
    *(uint8_t*)0x7fff001fb8d4 = 0x1;
    *(uint8_t*)0x7fff001fb8d3 = 0x80;
    *(uint8_t*)0x7fff001fb8d2 = 0x3;
    *(uint8_t*)0x7fff001fb8d1 = 0x2b;
    *(uint64_t*)0x7fff001fb8d0 = v55303;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb8cf = 0x0;
    *(uint8_t*)0x7fff001fb8ce = 0x0;
    *(uint8_t*)0x7fff001fb8cd = 0x0;
    *(uint8_t*)0x7fff001fb8cc = 0x0;
    *(uint8_t*)0x7fff001fb8cb = 0x0;
    *(uint8_t*)0x7fff001fb8ca = 0x0;
    *(uint8_t*)0x7fff001fb8c9 = 0x0;
    *(uint64_t*)0x7fff001fb8c8 = v55288;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb8c7 = t839;
    *(uint8_t*)0x7fff001fb8c6 = t840;
    *(uint8_t*)0x7fff001fb8c5 = t841;
    *(uint8_t*)0x7fff001fb8c4 = t842;
    *(uint8_t*)0x7fff001fb8c3 = t843;
    *(uint8_t*)0x7fff001fb8c2 = t844;
    *(uint8_t*)0x7fff001fb8c1 = t845;
    *(uint64_t*)0x7fff001fb8c0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb8bf = 0x0;
    *(uint8_t*)0x7fff001fb8be = 0x0;
    *(uint8_t*)0x7fff001fb8bd = 0x0;
    *(uint8_t*)0x7fff001fb8bc = 0x1;
    *(uint8_t*)0x7fff001fb8bb = 0x80;
    *(uint8_t*)0x7fff001fb8ba = 0x18;
    *(uint8_t*)0x7fff001fb8b9 = 0x5f;
    *(uint64_t*)0x7fff001fb8b8 = v55319;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb8b7 = 0x3d;
    *(uint8_t*)0x7fff001fb8b6 = 0xba;
    *(uint8_t*)0x7fff001fb8b5 = 0xe1;
    *(uint8_t*)0x7fff001fb8b4 = 0x58;
    *(uint8_t*)0x7fff001fb8b3 = 0x2e;
    *(uint8_t*)0x7fff001fb8b2 = 0x83;
    *(uint8_t*)0x7fff001fb8b1 = 0x6;
    *(uint64_t*)0x7fff001fb8b0 = v55167;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb8af = 0x0;
    *(uint8_t*)0x7fff001fb8ae = 0x0;
    *(uint8_t*)0x7fff001fb8ad = 0x0;
    *(uint8_t*)0x7fff001fb8ac = 0x0;
    *(uint8_t*)0x7fff001fb8ab = 0x0;
    *(uint8_t*)0x7fff001fb8aa = 0x0;
    *(uint8_t*)0x7fff001fb8a9 = 0x0;
    *(uint64_t*)0x7fff001fb8a8 = v55213;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb8a7 = 0x81;
    *(uint8_t*)0x7fff001fb8a6 = 0xaf;
    *(uint8_t*)0x7fff001fb8a5 = 0x6d;
    *(uint8_t*)0x7fff001fb8a4 = 0xbf;
    *(uint8_t*)0x7fff001fb8a3 = 0x49;
    *(uint8_t*)0x7fff001fb8a2 = 0x21;
    *(uint8_t*)0x7fff001fb8a1 = 0x46;
    *(uint64_t*)0x7fff001fb8a0 = v55273;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb87f = 0x0;
    *(uint8_t*)0x7fff001fb87e = 0x0;
    *(uint8_t*)0x7fff001fb87d = 0x0;
    *(uint8_t*)0x7fff001fb87c = 0x1;
    *(uint8_t*)0x7fff001fb87b = 0x80;
    *(uint8_t*)0x7fff001fb87a = 0x3;
    *(uint8_t*)0x7fff001fb879 = 0x2c;
    *(uint64_t*)0x7fff001fb878 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb877 = 0x0;
    *(uint8_t*)0x7fff001fb876 = 0x0;
    *(uint8_t*)0x7fff001fb875 = 0x0;
    *(uint8_t*)0x7fff001fb874 = 0x1;
    *(uint8_t*)0x7fff001fb873 = 0x80;
    *(uint8_t*)0x7fff001fb872 = 0x3;
    *(uint8_t*)0x7fff001fb871 = 0x2b;
    *(uint64_t*)0x7fff001fb870 = v55571;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb86f = 0x0;
    *(uint8_t*)0x7fff001fb86e = 0x0;
    *(uint8_t*)0x7fff001fb86d = 0x0;
    *(uint8_t*)0x7fff001fb86c = 0x0;
    *(uint8_t*)0x7fff001fb86b = 0x0;
    *(uint8_t*)0x7fff001fb86a = 0x0;
    *(uint8_t*)0x7fff001fb869 = 0x0;
    *(uint64_t*)0x7fff001fb868 = v55556;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb867 = t839;
    *(uint8_t*)0x7fff001fb866 = t840;
    *(uint8_t*)0x7fff001fb865 = t841;
    *(uint8_t*)0x7fff001fb864 = t842;
    *(uint8_t*)0x7fff001fb863 = t843;
    *(uint8_t*)0x7fff001fb862 = t844;
    *(uint8_t*)0x7fff001fb861 = t845;
    *(uint64_t*)0x7fff001fb860 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb85f = 0x0;
    *(uint8_t*)0x7fff001fb85e = 0x0;
    *(uint8_t*)0x7fff001fb85d = 0x0;
    *(uint8_t*)0x7fff001fb85c = 0x1;
    *(uint8_t*)0x7fff001fb85b = 0x80;
    *(uint8_t*)0x7fff001fb85a = 0x18;
    *(uint8_t*)0x7fff001fb859 = 0x5f;
    *(uint64_t*)0x7fff001fb858 = v55587;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb857 = 0x3d;
    *(uint8_t*)0x7fff001fb856 = 0xba;
    *(uint8_t*)0x7fff001fb855 = 0xe1;
    *(uint8_t*)0x7fff001fb854 = 0x58;
    *(uint8_t*)0x7fff001fb853 = 0x2e;
    *(uint8_t*)0x7fff001fb852 = 0x83;
    *(uint8_t*)0x7fff001fb851 = 0x6;
    *(uint64_t*)0x7fff001fb850 = v55435;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb84f = 0x0;
    *(uint8_t*)0x7fff001fb84e = 0x0;
    *(uint8_t*)0x7fff001fb84d = 0x0;
    *(uint8_t*)0x7fff001fb84c = 0x0;
    *(uint8_t*)0x7fff001fb84b = 0x0;
    *(uint8_t*)0x7fff001fb84a = 0x0;
    *(uint8_t*)0x7fff001fb849 = 0x0;
    *(uint64_t*)0x7fff001fb848 = v55481;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb847 = 0x81;
    *(uint8_t*)0x7fff001fb846 = 0xaf;
    *(uint8_t*)0x7fff001fb845 = 0x6d;
    *(uint8_t*)0x7fff001fb844 = 0xbf;
    *(uint8_t*)0x7fff001fb843 = 0x49;
    *(uint8_t*)0x7fff001fb842 = 0x21;
    *(uint8_t*)0x7fff001fb841 = 0x46;
    *(uint64_t*)0x7fff001fb840 = v55541;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb81f = 0x0;
    *(uint8_t*)0x7fff001fb81e = 0x0;
    *(uint8_t*)0x7fff001fb81d = 0x0;
    *(uint8_t*)0x7fff001fb81c = 0x1;
    *(uint8_t*)0x7fff001fb81b = 0x80;
    *(uint8_t*)0x7fff001fb81a = 0x3;
    *(uint8_t*)0x7fff001fb819 = 0x2c;
    *(uint64_t*)0x7fff001fb818 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb817 = 0x0;
    *(uint8_t*)0x7fff001fb816 = 0x0;
    *(uint8_t*)0x7fff001fb815 = 0x0;
    *(uint8_t*)0x7fff001fb814 = 0x1;
    *(uint8_t*)0x7fff001fb813 = 0x80;
    *(uint8_t*)0x7fff001fb812 = 0x3;
    *(uint8_t*)0x7fff001fb811 = 0x2b;
    *(uint64_t*)0x7fff001fb810 = v55839;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb80f = 0x0;
    *(uint8_t*)0x7fff001fb80e = 0x0;
    *(uint8_t*)0x7fff001fb80d = 0x0;
    *(uint8_t*)0x7fff001fb80c = 0x0;
    *(uint8_t*)0x7fff001fb80b = 0x0;
    *(uint8_t*)0x7fff001fb80a = 0x0;
    *(uint8_t*)0x7fff001fb809 = 0x0;
    *(uint64_t*)0x7fff001fb808 = v55824;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb807 = t839;
    *(uint8_t*)0x7fff001fb806 = t840;
    *(uint8_t*)0x7fff001fb805 = t841;
    *(uint8_t*)0x7fff001fb804 = t842;
    *(uint8_t*)0x7fff001fb803 = t843;
    *(uint8_t*)0x7fff001fb802 = t844;
    *(uint8_t*)0x7fff001fb801 = t845;
    *(uint64_t*)0x7fff001fb800 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb7ff = 0x0;
    *(uint8_t*)0x7fff001fb7fe = 0x0;
    *(uint8_t*)0x7fff001fb7fd = 0x0;
    *(uint8_t*)0x7fff001fb7fc = 0x1;
    *(uint8_t*)0x7fff001fb7fb = 0x80;
    *(uint8_t*)0x7fff001fb7fa = 0x18;
    *(uint8_t*)0x7fff001fb7f9 = 0x5f;
    *(uint64_t*)0x7fff001fb7f8 = v55855;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb7f7 = 0x3d;
    *(uint8_t*)0x7fff001fb7f6 = 0xba;
    *(uint8_t*)0x7fff001fb7f5 = 0xe1;
    *(uint8_t*)0x7fff001fb7f4 = 0x58;
    *(uint8_t*)0x7fff001fb7f3 = 0x2e;
    *(uint8_t*)0x7fff001fb7f2 = 0x83;
    *(uint8_t*)0x7fff001fb7f1 = 0x6;
    *(uint64_t*)0x7fff001fb7f0 = v55703;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb7ef = 0x0;
    *(uint8_t*)0x7fff001fb7ee = 0x0;
    *(uint8_t*)0x7fff001fb7ed = 0x0;
    *(uint8_t*)0x7fff001fb7ec = 0x0;
    *(uint8_t*)0x7fff001fb7eb = 0x0;
    *(uint8_t*)0x7fff001fb7ea = 0x0;
    *(uint8_t*)0x7fff001fb7e9 = 0x0;
    *(uint64_t*)0x7fff001fb7e8 = v55749;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb7e7 = 0x81;
    *(uint8_t*)0x7fff001fb7e6 = 0xaf;
    *(uint8_t*)0x7fff001fb7e5 = 0x6d;
    *(uint8_t*)0x7fff001fb7e4 = 0xbf;
    *(uint8_t*)0x7fff001fb7e3 = 0x49;
    *(uint8_t*)0x7fff001fb7e2 = 0x21;
    *(uint8_t*)0x7fff001fb7e1 = 0x46;
    *(uint64_t*)0x7fff001fb7e0 = v55809;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb7bf = 0x0;
    *(uint8_t*)0x7fff001fb7be = 0x0;
    *(uint8_t*)0x7fff001fb7bd = 0x0;
    *(uint8_t*)0x7fff001fb7bc = 0x1;
    *(uint8_t*)0x7fff001fb7bb = 0x80;
    *(uint8_t*)0x7fff001fb7ba = 0x3;
    *(uint8_t*)0x7fff001fb7b9 = 0x2c;
    *(uint64_t*)0x7fff001fb7b8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb7b7 = 0x0;
    *(uint8_t*)0x7fff001fb7b6 = 0x0;
    *(uint8_t*)0x7fff001fb7b5 = 0x0;
    *(uint8_t*)0x7fff001fb7b4 = 0x1;
    *(uint8_t*)0x7fff001fb7b3 = 0x80;
    *(uint8_t*)0x7fff001fb7b2 = 0x3;
    *(uint8_t*)0x7fff001fb7b1 = 0x2b;
    *(uint64_t*)0x7fff001fb7b0 = v56107;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb7af = 0x0;
    *(uint8_t*)0x7fff001fb7ae = 0x0;
    *(uint8_t*)0x7fff001fb7ad = 0x0;
    *(uint8_t*)0x7fff001fb7ac = 0x0;
    *(uint8_t*)0x7fff001fb7ab = 0x0;
    *(uint8_t*)0x7fff001fb7aa = 0x0;
    *(uint8_t*)0x7fff001fb7a9 = 0x0;
    *(uint64_t*)0x7fff001fb7a8 = v56092;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb7a7 = t839;
    *(uint8_t*)0x7fff001fb7a6 = t840;
    *(uint8_t*)0x7fff001fb7a5 = t841;
    *(uint8_t*)0x7fff001fb7a4 = t842;
    *(uint8_t*)0x7fff001fb7a3 = t843;
    *(uint8_t*)0x7fff001fb7a2 = t844;
    *(uint8_t*)0x7fff001fb7a1 = t845;
    *(uint64_t*)0x7fff001fb7a0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb79f = 0x0;
    *(uint8_t*)0x7fff001fb79e = 0x0;
    *(uint8_t*)0x7fff001fb79d = 0x0;
    *(uint8_t*)0x7fff001fb79c = 0x1;
    *(uint8_t*)0x7fff001fb79b = 0x80;
    *(uint8_t*)0x7fff001fb79a = 0x18;
    *(uint8_t*)0x7fff001fb799 = 0x5f;
    *(uint64_t*)0x7fff001fb798 = v56123;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb797 = 0x3d;
    *(uint8_t*)0x7fff001fb796 = 0xba;
    *(uint8_t*)0x7fff001fb795 = 0xe1;
    *(uint8_t*)0x7fff001fb794 = 0x58;
    *(uint8_t*)0x7fff001fb793 = 0x2e;
    *(uint8_t*)0x7fff001fb792 = 0x83;
    *(uint8_t*)0x7fff001fb791 = 0x6;
    *(uint64_t*)0x7fff001fb790 = v55971;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb78f = 0x0;
    *(uint8_t*)0x7fff001fb78e = 0x0;
    *(uint8_t*)0x7fff001fb78d = 0x0;
    *(uint8_t*)0x7fff001fb78c = 0x0;
    *(uint8_t*)0x7fff001fb78b = 0x0;
    *(uint8_t*)0x7fff001fb78a = 0x0;
    *(uint8_t*)0x7fff001fb789 = 0x0;
    *(uint64_t*)0x7fff001fb788 = v56017;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb787 = 0x81;
    *(uint8_t*)0x7fff001fb786 = 0xaf;
    *(uint8_t*)0x7fff001fb785 = 0x6d;
    *(uint8_t*)0x7fff001fb784 = 0xbf;
    *(uint8_t*)0x7fff001fb783 = 0x49;
    *(uint8_t*)0x7fff001fb782 = 0x21;
    *(uint8_t*)0x7fff001fb781 = 0x46;
    *(uint64_t*)0x7fff001fb780 = v56077;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb75f = 0x0;
    *(uint8_t*)0x7fff001fb75e = 0x0;
    *(uint8_t*)0x7fff001fb75d = 0x0;
    *(uint8_t*)0x7fff001fb75c = 0x1;
    *(uint8_t*)0x7fff001fb75b = 0x80;
    *(uint8_t*)0x7fff001fb75a = 0x3;
    *(uint8_t*)0x7fff001fb759 = 0x2c;
    *(uint64_t*)0x7fff001fb758 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb757 = 0x0;
    *(uint8_t*)0x7fff001fb756 = 0x0;
    *(uint8_t*)0x7fff001fb755 = 0x0;
    *(uint8_t*)0x7fff001fb754 = 0x1;
    *(uint8_t*)0x7fff001fb753 = 0x80;
    *(uint8_t*)0x7fff001fb752 = 0x3;
    *(uint8_t*)0x7fff001fb751 = 0x2b;
    *(uint64_t*)0x7fff001fb750 = v56375;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb74f = 0x0;
    *(uint8_t*)0x7fff001fb74e = 0x0;
    *(uint8_t*)0x7fff001fb74d = 0x0;
    *(uint8_t*)0x7fff001fb74c = 0x0;
    *(uint8_t*)0x7fff001fb74b = 0x0;
    *(uint8_t*)0x7fff001fb74a = 0x0;
    *(uint8_t*)0x7fff001fb749 = 0x0;
    *(uint64_t*)0x7fff001fb748 = v56360;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb747 = t839;
    *(uint8_t*)0x7fff001fb746 = t840;
    *(uint8_t*)0x7fff001fb745 = t841;
    *(uint8_t*)0x7fff001fb744 = t842;
    *(uint8_t*)0x7fff001fb743 = t843;
    *(uint8_t*)0x7fff001fb742 = t844;
    *(uint8_t*)0x7fff001fb741 = t845;
    *(uint64_t*)0x7fff001fb740 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb73f = 0x0;
    *(uint8_t*)0x7fff001fb73e = 0x0;
    *(uint8_t*)0x7fff001fb73d = 0x0;
    *(uint8_t*)0x7fff001fb73c = 0x1;
    *(uint8_t*)0x7fff001fb73b = 0x80;
    *(uint8_t*)0x7fff001fb73a = 0x18;
    *(uint8_t*)0x7fff001fb739 = 0x5f;
    *(uint64_t*)0x7fff001fb738 = v56391;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb737 = 0x3d;
    *(uint8_t*)0x7fff001fb736 = 0xba;
    *(uint8_t*)0x7fff001fb735 = 0xe1;
    *(uint8_t*)0x7fff001fb734 = 0x58;
    *(uint8_t*)0x7fff001fb733 = 0x2e;
    *(uint8_t*)0x7fff001fb732 = 0x83;
    *(uint8_t*)0x7fff001fb731 = 0x6;
    *(uint64_t*)0x7fff001fb730 = v56239;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb72f = 0x0;
    *(uint8_t*)0x7fff001fb72e = 0x0;
    *(uint8_t*)0x7fff001fb72d = 0x0;
    *(uint8_t*)0x7fff001fb72c = 0x0;
    *(uint8_t*)0x7fff001fb72b = 0x0;
    *(uint8_t*)0x7fff001fb72a = 0x0;
    *(uint8_t*)0x7fff001fb729 = 0x0;
    *(uint64_t*)0x7fff001fb728 = v56285;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb727 = 0x81;
    *(uint8_t*)0x7fff001fb726 = 0xaf;
    *(uint8_t*)0x7fff001fb725 = 0x6d;
    *(uint8_t*)0x7fff001fb724 = 0xbf;
    *(uint8_t*)0x7fff001fb723 = 0x49;
    *(uint8_t*)0x7fff001fb722 = 0x21;
    *(uint8_t*)0x7fff001fb721 = 0x46;
    *(uint64_t*)0x7fff001fb720 = v56345;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb6ff = 0x0;
    *(uint8_t*)0x7fff001fb6fe = 0x0;
    *(uint8_t*)0x7fff001fb6fd = 0x0;
    *(uint8_t*)0x7fff001fb6fc = 0x1;
    *(uint8_t*)0x7fff001fb6fb = 0x80;
    *(uint8_t*)0x7fff001fb6fa = 0x3;
    *(uint8_t*)0x7fff001fb6f9 = 0x2c;
    *(uint64_t*)0x7fff001fb6f8 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb6f7 = 0x0;
    *(uint8_t*)0x7fff001fb6f6 = 0x0;
    *(uint8_t*)0x7fff001fb6f5 = 0x0;
    *(uint8_t*)0x7fff001fb6f4 = 0x1;
    *(uint8_t*)0x7fff001fb6f3 = 0x80;
    *(uint8_t*)0x7fff001fb6f2 = 0x3;
    *(uint8_t*)0x7fff001fb6f1 = 0x2b;
    *(uint64_t*)0x7fff001fb6f0 = v56643;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb6ef = 0x0;
    *(uint8_t*)0x7fff001fb6ee = 0x0;
    *(uint8_t*)0x7fff001fb6ed = 0x0;
    *(uint8_t*)0x7fff001fb6ec = 0x0;
    *(uint8_t*)0x7fff001fb6eb = 0x0;
    *(uint8_t*)0x7fff001fb6ea = 0x0;
    *(uint8_t*)0x7fff001fb6e9 = 0x0;
    *(uint64_t*)0x7fff001fb6e8 = v56628;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb6e7 = t839;
    *(uint8_t*)0x7fff001fb6e6 = t840;
    *(uint8_t*)0x7fff001fb6e5 = t841;
    *(uint8_t*)0x7fff001fb6e4 = t842;
    *(uint8_t*)0x7fff001fb6e3 = t843;
    *(uint8_t*)0x7fff001fb6e2 = t844;
    *(uint8_t*)0x7fff001fb6e1 = t845;
    *(uint64_t*)0x7fff001fb6e0 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb6df = 0x0;
    *(uint8_t*)0x7fff001fb6de = 0x0;
    *(uint8_t*)0x7fff001fb6dd = 0x0;
    *(uint8_t*)0x7fff001fb6dc = 0x1;
    *(uint8_t*)0x7fff001fb6db = 0x80;
    *(uint8_t*)0x7fff001fb6da = 0x18;
    *(uint8_t*)0x7fff001fb6d9 = 0x5f;
    *(uint64_t*)0x7fff001fb6d8 = v56659;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb6d7 = 0x3d;
    *(uint8_t*)0x7fff001fb6d6 = 0xba;
    *(uint8_t*)0x7fff001fb6d5 = 0xe1;
    *(uint8_t*)0x7fff001fb6d4 = 0x58;
    *(uint8_t*)0x7fff001fb6d3 = 0x2e;
    *(uint8_t*)0x7fff001fb6d2 = 0x83;
    *(uint8_t*)0x7fff001fb6d1 = 0x6;
    *(uint64_t*)0x7fff001fb6d0 = v56507;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb6cf = 0x0;
    *(uint8_t*)0x7fff001fb6ce = 0x0;
    *(uint8_t*)0x7fff001fb6cd = 0x0;
    *(uint8_t*)0x7fff001fb6cc = 0x0;
    *(uint8_t*)0x7fff001fb6cb = 0x0;
    *(uint8_t*)0x7fff001fb6ca = 0x0;
    *(uint8_t*)0x7fff001fb6c9 = 0x0;
    *(uint64_t*)0x7fff001fb6c8 = v56553;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb6c7 = 0x81;
    *(uint8_t*)0x7fff001fb6c6 = 0xaf;
    *(uint8_t*)0x7fff001fb6c5 = 0x6d;
    *(uint8_t*)0x7fff001fb6c4 = 0xbf;
    *(uint8_t*)0x7fff001fb6c3 = 0x49;
    *(uint8_t*)0x7fff001fb6c2 = 0x21;
    *(uint8_t*)0x7fff001fb6c1 = 0x46;
    *(uint64_t*)0x7fff001fb6c0 = v56613;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb69f = 0x0;
    *(uint8_t*)0x7fff001fb69e = 0x0;
    *(uint8_t*)0x7fff001fb69d = 0x0;
    *(uint8_t*)0x7fff001fb69c = 0x1;
    *(uint8_t*)0x7fff001fb69b = 0x80;
    *(uint8_t*)0x7fff001fb69a = 0x3;
    *(uint8_t*)0x7fff001fb699 = 0x2c;
    *(uint64_t*)0x7fff001fb698 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb697 = 0x0;
    *(uint8_t*)0x7fff001fb696 = 0x0;
    *(uint8_t*)0x7fff001fb695 = 0x0;
    *(uint8_t*)0x7fff001fb694 = 0x1;
    *(uint8_t*)0x7fff001fb693 = 0x80;
    *(uint8_t*)0x7fff001fb692 = 0x3;
    *(uint8_t*)0x7fff001fb691 = 0x2b;
    *(uint64_t*)0x7fff001fb690 = v56911;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb68f = 0x0;
    *(uint8_t*)0x7fff001fb68e = 0x0;
    *(uint8_t*)0x7fff001fb68d = 0x0;
    *(uint8_t*)0x7fff001fb68c = 0x0;
    *(uint8_t*)0x7fff001fb68b = 0x0;
    *(uint8_t*)0x7fff001fb68a = 0x0;
    *(uint8_t*)0x7fff001fb689 = 0x0;
    *(uint64_t*)0x7fff001fb688 = v56896;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb687 = t839;
    *(uint8_t*)0x7fff001fb686 = t840;
    *(uint8_t*)0x7fff001fb685 = t841;
    *(uint8_t*)0x7fff001fb684 = t842;
    *(uint8_t*)0x7fff001fb683 = t843;
    *(uint8_t*)0x7fff001fb682 = t844;
    *(uint8_t*)0x7fff001fb681 = t845;
    *(uint64_t*)0x7fff001fb680 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb67f = 0x0;
    *(uint8_t*)0x7fff001fb67e = 0x0;
    *(uint8_t*)0x7fff001fb67d = 0x0;
    *(uint8_t*)0x7fff001fb67c = 0x1;
    *(uint8_t*)0x7fff001fb67b = 0x80;
    *(uint8_t*)0x7fff001fb67a = 0x18;
    *(uint8_t*)0x7fff001fb679 = 0x5f;
    *(uint64_t*)0x7fff001fb678 = v56927;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb677 = 0x3d;
    *(uint8_t*)0x7fff001fb676 = 0xba;
    *(uint8_t*)0x7fff001fb675 = 0xe1;
    *(uint8_t*)0x7fff001fb674 = 0x58;
    *(uint8_t*)0x7fff001fb673 = 0x2e;
    *(uint8_t*)0x7fff001fb672 = 0x83;
    *(uint8_t*)0x7fff001fb671 = 0x6;
    *(uint64_t*)0x7fff001fb670 = v56775;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb66f = 0x0;
    *(uint8_t*)0x7fff001fb66e = 0x0;
    *(uint8_t*)0x7fff001fb66d = 0x0;
    *(uint8_t*)0x7fff001fb66c = 0x0;
    *(uint8_t*)0x7fff001fb66b = 0x0;
    *(uint8_t*)0x7fff001fb66a = 0x0;
    *(uint8_t*)0x7fff001fb669 = 0x0;
    *(uint64_t*)0x7fff001fb668 = v56821;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb667 = 0x81;
    *(uint8_t*)0x7fff001fb666 = 0xaf;
    *(uint8_t*)0x7fff001fb665 = 0x6d;
    *(uint8_t*)0x7fff001fb664 = 0xbf;
    *(uint8_t*)0x7fff001fb663 = 0x49;
    *(uint8_t*)0x7fff001fb662 = 0x21;
    *(uint8_t*)0x7fff001fb661 = 0x46;
    *(uint64_t*)0x7fff001fb660 = v56881;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180032c71: call r15
    *(uint8_t*)0x7fff001fb63f = 0x0;
    *(uint8_t*)0x7fff001fb63e = 0x0;
    *(uint8_t*)0x7fff001fb63d = 0x0;
    *(uint8_t*)0x7fff001fb63c = 0x1;
    *(uint8_t*)0x7fff001fb63b = 0x80;
    *(uint8_t*)0x7fff001fb63a = 0x3;
    *(uint8_t*)0x7fff001fb639 = 0x2c;
    *(uint64_t*)0x7fff001fb638 = 0x180032c74;

    // 0x180032ba6: push r15
    *(uint8_t*)0x7fff001fb637 = 0x0;
    *(uint8_t*)0x7fff001fb636 = 0x0;
    *(uint8_t*)0x7fff001fb635 = 0x0;
    *(uint8_t*)0x7fff001fb634 = 0x1;
    *(uint8_t*)0x7fff001fb633 = 0x80;
    *(uint8_t*)0x7fff001fb632 = 0x3;
    *(uint8_t*)0x7fff001fb631 = 0x2b;
    *(uint64_t*)0x7fff001fb630 = v57179;

    // 0x180032ba8: push r14
    *(uint8_t*)0x7fff001fb62f = 0x0;
    *(uint8_t*)0x7fff001fb62e = 0x0;
    *(uint8_t*)0x7fff001fb62d = 0x0;
    *(uint8_t*)0x7fff001fb62c = 0x0;
    *(uint8_t*)0x7fff001fb62b = 0x0;
    *(uint8_t*)0x7fff001fb62a = 0x0;
    *(uint8_t*)0x7fff001fb629 = 0x0;
    *(uint64_t*)0x7fff001fb628 = v57164;

    // 0x180032baa: push r13
    *(uint8_t*)0x7fff001fb627 = t839;
    *(uint8_t*)0x7fff001fb626 = t840;
    *(uint8_t*)0x7fff001fb625 = t841;
    *(uint8_t*)0x7fff001fb624 = t842;
    *(uint8_t*)0x7fff001fb623 = t843;
    *(uint8_t*)0x7fff001fb622 = t844;
    *(uint8_t*)0x7fff001fb621 = t845;
    *(uint64_t*)0x7fff001fb620 = v15915;

    // 0x180032bac: push r12
    *(uint8_t*)0x7fff001fb61f = 0x0;
    *(uint8_t*)0x7fff001fb61e = 0x0;
    *(uint8_t*)0x7fff001fb61d = 0x0;
    *(uint8_t*)0x7fff001fb61c = 0x1;
    *(uint8_t*)0x7fff001fb61b = 0x80;
    *(uint8_t*)0x7fff001fb61a = 0x18;
    *(uint8_t*)0x7fff001fb619 = 0x5f;
    *(uint64_t*)0x7fff001fb618 = v57195;

    // 0x180032bae: push rsi
    *(uint8_t*)0x7fff001fb617 = 0x3d;
    *(uint8_t*)0x7fff001fb616 = 0xba;
    *(uint8_t*)0x7fff001fb615 = 0xe1;
    *(uint8_t*)0x7fff001fb614 = 0x58;
    *(uint8_t*)0x7fff001fb613 = 0x2e;
    *(uint8_t*)0x7fff001fb612 = 0x83;
    *(uint8_t*)0x7fff001fb611 = 0x6;
    *(uint64_t*)0x7fff001fb610 = v57043;

    // 0x180032baf: push rdi
    *(uint8_t*)0x7fff001fb60f = 0x0;
    *(uint8_t*)0x7fff001fb60e = 0x0;
    *(uint8_t*)0x7fff001fb60d = 0x0;
    *(uint8_t*)0x7fff001fb60c = 0x0;
    *(uint8_t*)0x7fff001fb60b = 0x0;
    *(uint8_t*)0x7fff001fb60a = 0x0;
    *(uint8_t*)0x7fff001fb609 = 0x0;
    *(uint64_t*)0x7fff001fb608 = v57089;

    // 0x180032bb0: push rbx
    *(uint8_t*)0x7fff001fb607 = 0x81;
    *(uint8_t*)0x7fff001fb606 = 0xaf;
    *(uint8_t*)0x7fff001fb605 = 0x6d;
    *(uint8_t*)0x7fff001fb604 = 0xbf;
    *(uint8_t*)0x7fff001fb603 = 0x49;
    *(uint8_t*)0x7fff001fb602 = 0x21;
    *(uint8_t*)0x7fff001fb601 = 0x46;
    *(uint64_t*)0x7fff001fb600 = v57149;

    // 0x180032bdd: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;
```
