# Devirtualized pseudocode — chain driver_1403d3bc9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d3bc9` |
| seed | `0x51b3a20aa85f43de` |
| insns_emulated | `4000` |
| expected_insns | `12296` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14080e5a5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3483 |
| raw mem_writes | 3796 |
| stmts after lifting | 7279 |
| constant-only writes before fold | 5222 |
| constant-only writes after fold  | 5222 |
| byte-stores coalesced | 378 |
| stmts killed by DCE | 3107 |
| CSE duplicate RHS avoided | 40 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x1a74e2c6e88d746f
   rcx = 0x603cc8e6a73ac821
   rdx = 0x3bad3
   r12 = 0x413b55f
   r13 = 0x413b55f85f204939
   rsp = 0x7fff001fe780
   rip = 0x14080e5a8
```

## CSE common sub-expressions

```
    t1 = (v3064 - v2995)
    t2 = (v4047 - v4049)
    t3 = (v4051 - v4040)
    t4 = (v4067 + v4059)
    t5 = (v5075 ^ v5073)
    t6 = (v5077 * v5073)
    t7 = (v5088 >> 0x3c)
    t8 = (v5097 >> 0x20)
    t9 = (v5099 >> (zext<64>(extract<7:0>(v5090)) & 0x3f))
   t10 = (v5106 ^ v5084)
   t11 = (v5133 * v5073)
   t12 = (v5146 ^ v5144)
   t13 = (v5148 * v5144)
   t14 = (v5159 >> 0x3c)
   t15 = (v5168 >> 0x20)
   t16 = (v5170 >> (zext<64>(extract<7:0>(v5161)) & 0x3f))
   t17 = (v5177 ^ v5155)
   t18 = (v5184 * v5144)
   t19 = (v5191 ^ v5140)
   t20 = (v5202 ^ v5195)
   t21 = (v5213 ^ v5211)
   t22 = (v5215 * v5211)
   t23 = (v5226 >> 0x3c)
   t24 = (v5235 >> 0x20)
   t25 = (v5237 >> (zext<64>(extract<7:0>(v5228)) & 0x3f))
   t26 = (v5244 ^ v5222)
   t27 = (v5251 * v5211)
   t28 = (v5258 ^ v5140)
   t29 = (v5269 ^ v5262)
   t30 = (v5271 | v5204)
   t31 = concat(0x0, ((v5331 == 1) ? 0x1 : 0x0))
   t32 = (v5348 ^ v5346)
   t33 = (v5361 * v5346)
   t34 = (v5372 >> 0x3c)
   t35 = (v5381 >> 0x20)
   t36 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
   t37 = (v5390 ^ v5368)
   t38 = (v5397 * v5346)
   t39 = (v5404 ^ v5140)
   t40 = (v5422 ^ v5415)
   t41 = concat(0x0, ((v5436 == 1) ? 0x1 : 0x0))
   t42 = (v5457 ^ v5455)
   t43 = (v5459 * v5455)
   t44 = (v5470 >> 0x3c)
   t45 = (v5479 >> 0x20)
   t46 = (v5481 >> (zext<64>(extract<7:0>(v5472)) & 0x3f))
   t47 = (v5488 ^ v5466)
   t48 = (v5513 * v5455)
   t49 = (v5520 ^ v5140)
   t50 = (v5560 + v5552)
   t51 = (v5586 ^ v5582)
   t52 = (v5588 * v5582)
   t53 = (v5599 >> 0x3c)
   t54 = (v5608 >> 0x20)
   t55 = (v5610 >> (zext<64>(extract<7:0>(v5601)) & 0x3f))
   t56 = (v5617 ^ v5595)
   t57 = (v5633 ^ v5631)
   t58 = (v5635 * v5631)
   t59 = (v5646 >> 0x3c)
   t60 = (v5655 >> 0x20)
   t61 = (v5657 >> (zext<64>(extract<7:0>(v5648)) & 0x3f))
   t62 = (v5624 * v5582)
   t63 = (v5664 ^ v5642)
   t64 = (v5675 * v5631)
   t65 = (v5671 ^ v5682)
   t66 = (v5695 ^ v5693)
   t67 = (v5697 * v5693)
   t68 = (v5708 >> 0x3c)
   t69 = (v5717 >> 0x20)
   t70 = (v5719 >> (zext<64>(extract<7:0>(v5710)) & 0x3f))
   t71 = (v5733 ^ v5686)
   t72 = (v5726 ^ v5704)
   t73 = (v5742 * v5693)
   t74 = (v5749 ^ v5682)
   t75 = (v5760 ^ v5753)
   t76 = (v5762 | v5735)
   t77 = concat(0xdbeee1, ((v5812 == 1) ? 0x1 : 0x0))
   t78 = (v5825 ^ v5823)
   t79 = (v5827 * v5823)
   t80 = (v5838 >> 0x3c)
   t81 = (v5847 >> 0x20)
   t82 = (v5849 >> (zext<64>(extract<7:0>(v5840)) & 0x3f))
   t83 = (v5856 ^ v5834)
   t84 = (v5863 * v5823)
   t85 = (v5870 ^ v5682)
   t86 = concat(0x0, ((v5896 == 1) ? 0x1 : 0x0))
   t87 = (v5902 ^ v5900)
   t88 = (v5904 * v5900)
   t89 = (v5915 >> 0x3c)
   t90 = (v5924 >> 0x20)
   t91 = (v5926 >> (zext<64>(extract<7:0>(v5917)) & 0x3f))
   t92 = (v5933 ^ v5911)
   t93 = (v5949 * v5900)
   t94 = (v5956 ^ v5682)
   t95 = (v6000 ^ v5996)
   t96 = (v6002 * v5996)
   t97 = (v6013 >> 0x3c)
   t98 = (v6022 >> 0x20)
   t99 = (v6024 >> (zext<64>(extract<7:0>(v6015)) & 0x3f))
  t100 = (v6038 + v5988)
  t101 = (v6031 ^ v6009)
  t102 = (v6048 * v5996)
  t103 = (v6061 ^ v6059)
  t104 = (v6063 * v6059)
  t105 = (v6074 >> 0x3c)
  t106 = (v6083 >> 0x20)
  t107 = (v6085 >> (zext<64>(extract<7:0>(v6076)) & 0x3f))
  t108 = (v6092 ^ v6070)
  t109 = (v6099 * v6059)
  t110 = (v6055 ^ v6106)
  t111 = (v6117 ^ v6110)
  t112 = (v6128 ^ v6126)
  t113 = (v6130 * v6126)
  t114 = (v6141 >> 0x3c)
  t115 = (v6150 >> 0x20)
  t116 = (v6152 >> (zext<64>(extract<7:0>(v6143)) & 0x3f))
  t117 = (v6159 ^ v6137)
  t118 = (v6166 * v6126)
  t119 = (v6173 ^ v6106)
  t120 = (v6186 ^ v6184)
  t121 = (v6188 * v6184)
  t122 = (v6199 >> 0x3c)
  t123 = (v6208 >> 0x20)
  t124 = (v6210 >> (zext<64>(extract<7:0>(v6201)) & 0x3f))
  t125 = (v6224 ^ v6177)
  t126 = (v6226 | v6119)
  t127 = (v6217 ^ v6195)
  t128 = (v6240 * v6184)
  t129 = (v6247 ^ v6106)
  t130 = (v6258 ^ v6251)
  t131 = (v6260 | v6233)
  t132 = concat(0x0, ((v6355 == 1) ? 0x1 : 0x0))
  t133 = (v6361 ^ v6359)
  t134 = (v6363 * v6359)
  t135 = (v6374 >> 0x3c)
  t136 = (v6383 >> 0x20)
  t137 = (v6385 >> (zext<64>(extract<7:0>(v6376)) & 0x3f))
  t138 = (v6392 ^ v6370)
  t139 = (v6406 * v6359)
  t140 = (v6413 ^ v6106)
  t141 = (v6469 + v6461)
  t142 = (v6582 | v5326)
  t143 = concat(extract<63:8>(v6584), ((v6589 == 0) ? 0x1 : 0x0))
  t144 = concat(extract<63:8>(v6584), (((v6589 == 0) ? 0x1 : 0x0) | 0x1))
  t145 = concat(0x0, (0xbd & (((v6589 == 0) ? 0x1 : 0x0) | 0x1)))
  t146 = zext<?>(v6608)
  t147 = (v6541 + v6618)
  t148 = (v6620 * v6611)
  t149 = (v6541 + v3796)
  t150 = (v6637 - v6622)
  t151 = (v6622 + v6532)
  t152 = (v6661 + v6653)
  t153 = (v6705 - v6707)
  t154 = (v6709 * v6611)
  t155 = (v6723 - v6707)
  t156 = (v6725 - v6717)
  t157 = (v6717 + v6707)
  t158 = (v6772 * v6774)
  t159 = (v6774 - v6721)
  t160 = (v6799 - v6721)
  t161 = (v6809 - v6795)
  t162 = (v6776 - v6721)
  t163 = (v6819 - v6795)
  t164 = (v6795 + v6721)
  t165 = (v6897 - v6707)
  t166 = (v6911 - v6707)
  t167 = (v6801 * v7082)
  t168 = (v7097 - v6721)
  t169 = (v7105 - v7084)
  t170 = (v7121 + v7113)
  t171 = (v7084 + v6721)
  t172 = (v7286 - v7288)
  t173 = (v7302 - v7288)
  t174 = (v7371 - v7373)
  t175 = (v7375 * v7082)
  t176 = (v7383 + v7373)
  t177 = (v7373 - v7406)
  t178 = zext<?>(v7443)
  t179 = zext<?>(v7446)
  t180 = zext<?>(v7456)
  t181 = zext<?>(v7459)
  t182 = zext<?>(v7467)
  t183 = zext<?>(v7476)
  t184 = zext<?>(v7485)
  t185 = zext<?>(v7493)
  t186 = zext<?>(v7502)
  t187 = zext<?>(v7505)
  t188 = zext<?>(v7514)
  t189 = (v7522 >> 0x15)
  t190 = zext<?>(v7531)
  t191 = zext<?>(v7534)
  t192 = (v7542 >> 0x14)
  t193 = zext<?>(v7551)
  t194 = concat(0x0, (((~(v7568) & ~(v7572)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v7584)
  t196 = zext<?>(v7618)
  t197 = zext<?>(v7627)
  t198 = (v7628 << 0x15)
  t199 = (v7515 | v7638)
  t200 = zext<?>(v7652)
  t201 = (v7660 >> 0x2a)
  t202 = zext<?>(v7669)
  t203 = zext<?>(v7672)
  t204 = (v7680 >> 0x29)
  t205 = zext<?>(v7689)
  t206 = zext<?>(v7697)
  t207 = concat(0x0, (((~(v7714) & ~(v7718)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v7722)
  t209 = zext<?>(v7730)
  t210 = concat(0x0, ((v7751 == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v7755)
  t212 = zext<?>(v7758)
  t213 = zext<?>(v7766)
  t214 = zext<?>(v7782)
  t215 = (v7814 & v7645)
  t216 = zext<?>(v7825)
  t217 = zext<?>(v7834)
  t218 = (v7835 << 0x2a)
  t219 = (v7816 | v7845)
  t220 = (v7859 >> 0x3e)
  t221 = (v7441 >> 0x3f)
  t222 = zext<?>(v7875)
  t223 = zext<?>(v7883)
  t224 = zext<?>(v7891)
  t225 = concat(extract<63:8>(v7876), (extract<7:0>(v7875) ^ 0xbc))
  t226 = concat(extract<63:8>(v7861), (((~(v7908) & ~(v7912)) == 1) ? 0x1 : 0x0))
  t227 = concat(extract<63:8>(v7861), ((((~(v7908) & ~(v7912)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v7875) ^ 0xbc)))
  t228 = concat(0x0, (((v7751 == 1) ? 0x1 : 0x0) & (((~(v7568) & ~(v7572)) == 1) ? 0x1 : 0x0)))
  t229 = concat(0x0, ((((~(v7714) & ~(v7718)) == 1) ? 0x1 : 0x0) | (((v7751 == 1) ? 0x1 : 0x0) & (((~(v7568) & ~(v7572)) == 1) ? 0x1 : 0x0))))
  t230 = zext<?>(v7960)
  t231 = zext<?>(v7968)
  t232 = concat(extract<63:8>(v7969), ((v7982 == 1) ? 0x1 : 0x0))
  t233 = concat(extract<63:8>(v7969), (((v7982 == 1) ? 0x1 : 0x0) & ((((~(v7714) & ~(v7718)) == 1) ? 0x1 : 0x0) | (((v7751 == 1) ? 0x1 : 0x0) & (((~(v7568) & ~(v7572)) == 1) ? 0x1 : 0x0)))))
  t234 = concat(extract<63:8>(v7892), (((~(v7995) & ~(v7999)) == 1) ? 0x1 : 0x0))
  t235 = concat(extract<63:8>(v7892), ((((~(v7995) & ~(v7999)) == 1) ? 0x1 : 0x0) | (((v7982 == 1) ? 0x1 : 0x0) & ((((~(v7714) & ~(v7718)) == 1) ? 0x1 : 0x0) | (((v7751 == 1) ? 0x1 : 0x0) & (((~(v7568) & ~(v7572)) == 1) ? 0x1 : 0x0))))))
  t236 = concat(extract<63:8>(v7892), (((((~(v7995) & ~(v7999)) == 1) ? 0x1 : 0x0) | (((v7982 == 1) ? 0x1 : 0x0) & ((((~(v7714) & ~(v7718)) == 1) ? 0x1 : 0x0) | (((v7751 == 1) ? 0x1 : 0x0) & (((~(v7568) & ~(v7572)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v7908) & ~(v7912)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v7875) ^ 0xbc))))
  t237 = concat(extract<63:8>(v7892), ~((((((~(v7995) & ~(v7999)) == 1) ? 0x1 : 0x0) | (((v7982 == 1) ? 0x1 : 0x0) & ((((~(v7714) & ~(v7718)) == 1) ? 0x1 : 0x0) | (((v7751 == 1) ? 0x1 : 0x0) & (((~(v7568) & ~(v7572)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v7908) & ~(v7912)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v7875) ^ 0xbc)))))
  t238 = zext<?>(v8148)
  t239 = (v8149 << 0x3f)
  t240 = ((extract<0:0>((v7852 >> 0x3f)) == 0) ? v7852 : (v7852 & (v7852 - 0x8000000000000000)))
  t241 = (v8159 - v8161)
  t242 = (v8163 + v8151)
  t243 = (v8298 + v8290)
  t244 = (v8397 - v8395)
  t245 = (v8407 + v8399)
  t246 = (v8395 + v8230)
  t247 = (v8427 + v8425)
  t248 = (v24078 ^ v24074)
  t249 = (v24080 * v24074)
  t250 = (v24091 >> 0x3c)
  t251 = (v24100 >> 0x20)
  t252 = (v24102 >> (zext<64>(extract<7:0>(v24093)) & 0x3f))
  t253 = (v24118 ^ v24116)
  t254 = (v24120 * v24116)
  t255 = (v24131 >> 0x3c)
  t256 = (v24140 >> 0x20)
  t257 = (v24142 >> (zext<64>(extract<7:0>(v24133)) & 0x3f))
  t258 = (v24158 ^ v24156)
  t259 = (v24160 * v24156)
  t260 = (v24171 >> 0x3c)
  t261 = (v24180 >> 0x20)
  t262 = (v24182 >> (zext<64>(extract<7:0>(v24173)) & 0x3f))
  t263 = (v24076 ^ v24196)
  t264 = (v24198 * v24196)
  t265 = extract<63:56>(v2048)
  t266 = extract<55:48>(v2048)
  t267 = extract<47:40>(v2048)
  t268 = extract<39:32>(v2048)
  t269 = extract<31:24>(v2048)
  t270 = extract<23:16>(v2048)
  t271 = extract<15:8>(v2048)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2054)
  t280 = extract<55:48>(v2054)
  t281 = extract<47:40>(v2054)
  t282 = extract<39:32>(v2054)
  t283 = extract<31:24>(v2054)
  t284 = extract<23:16>(v2054)
  t285 = extract<15:8>(v2054)
  t286 = extract<63:56>(v2058)
  t287 = extract<55:48>(v2058)
  t288 = extract<47:40>(v2058)
  t289 = extract<39:32>(v2058)
  t290 = extract<31:24>(v2058)
  t291 = extract<23:16>(v2058)
  t292 = extract<15:8>(v2058)
  t293 = extract<63:56>(v2056)
  t294 = extract<55:48>(v2056)
  t295 = extract<47:40>(v2056)
  t296 = extract<39:32>(v2056)
  t297 = extract<31:24>(v2056)
  t298 = extract<23:16>(v2056)
  t299 = extract<15:8>(v2056)
  t300 = extract<63:56>(v2051)
  t301 = extract<55:48>(v2051)
  t302 = extract<47:40>(v2051)
  t303 = extract<39:32>(v2051)
  t304 = extract<31:24>(v2051)
  t305 = extract<23:16>(v2051)
  t306 = extract<15:8>(v2051)
  t307 = extract<63:56>(v2053)
  t308 = extract<55:48>(v2053)
  t309 = extract<47:40>(v2053)
  t310 = extract<39:32>(v2053)
  t311 = extract<31:24>(v2053)
  t312 = extract<23:16>(v2053)
  t313 = extract<15:8>(v2053)
  t314 = extract<63:56>(v2055)
  t315 = extract<55:48>(v2055)
  t316 = extract<47:40>(v2055)
  t317 = extract<39:32>(v2055)
  t318 = extract<31:24>(v2055)
  t319 = extract<23:16>(v2055)
  t320 = extract<15:8>(v2055)
  t321 = extract<63:56>(v2057)
  t322 = extract<55:48>(v2057)
  t323 = extract<47:40>(v2057)
  t324 = extract<39:32>(v2057)
  t325 = extract<31:24>(v2057)
  t326 = extract<23:16>(v2057)
  t327 = extract<15:8>(v2057)
  t328 = extract<63:56>(v2403)
  t329 = extract<55:48>(v2403)
  t330 = extract<47:40>(v2403)
  t331 = extract<39:32>(v2403)
  t332 = extract<31:24>(v2403)
  t333 = extract<23:16>(v2403)
  t334 = extract<15:8>(v2403)
  t335 = extract<63:56>(v2059)
  t336 = extract<55:48>(v2059)
  t337 = extract<47:40>(v2059)
  t338 = extract<39:32>(v2059)
  t339 = extract<31:24>(v2059)
  t340 = extract<23:16>(v2059)
  t341 = extract<15:8>(v2059)
  t342 = extract<63:56>(v2049)
  t343 = extract<55:48>(v2049)
  t344 = extract<47:40>(v2049)
  t345 = extract<39:32>(v2049)
  t346 = extract<31:24>(v2049)
  t347 = extract<23:16>(v2049)
  t348 = extract<15:8>(v2049)
  t349 = extract<63:56>(v2805)
  t350 = extract<55:48>(v2805)
  t351 = extract<47:40>(v2805)
  t352 = extract<39:32>(v2805)
  t353 = extract<31:24>(v2805)
  t354 = extract<23:16>(v2805)
  t355 = extract<15:8>(v2805)
  t356 = extract<63:56>(v2937)
  t357 = extract<55:48>(v2937)
  t358 = extract<47:40>(v2937)
  t359 = extract<39:32>(v2937)
  t360 = extract<31:24>(v2937)
  t361 = extract<23:16>(v2937)
  t362 = extract<15:8>(v2937)
  t363 = extract<63:56>(v2997)
  t364 = extract<55:48>(v2997)
  t365 = extract<47:40>(v2997)
  t366 = extract<39:32>(v2997)
  t367 = extract<31:24>(v2997)
  t368 = extract<23:16>(v2997)
  t369 = extract<15:8>(v2997)
  t370 = extract<63:56>(v3023)
  t371 = extract<55:48>(v3023)
  t372 = extract<47:40>(v3023)
  t373 = extract<39:32>(v3023)
  t374 = extract<31:24>(v3023)
  t375 = extract<23:16>(v3023)
  t376 = extract<15:8>(v3023)
  t377 = extract<63:56>(v3051)
  t378 = extract<55:48>(v3051)
  t379 = extract<47:40>(v3051)
  t380 = extract<39:32>(v3051)
  t381 = extract<31:24>(v3051)
  t382 = extract<23:16>(v3051)
  t383 = extract<15:8>(v3051)
  t384 = extract<63:56>(v3066)
  t385 = extract<55:48>(v3066)
  t386 = extract<47:40>(v3066)
  t387 = extract<39:32>(v3066)
  t388 = extract<31:24>(v3066)
  t389 = extract<23:16>(v3066)
  t390 = extract<15:8>(v3066)
  t391 = extract<63:56>(v3079)
  t392 = extract<55:48>(v3079)
  t393 = extract<47:40>(v3079)
  t394 = extract<39:32>(v3079)
  t395 = extract<31:24>(v3079)
  t396 = extract<23:16>(v3079)
  t397 = extract<15:8>(v3079)
  t398 = extract<63:56>(v3092)
  t399 = extract<55:48>(v3092)
  t400 = extract<47:40>(v3092)
  t401 = extract<39:32>(v3092)
  t402 = extract<31:24>(v3092)
  t403 = extract<23:16>(v3092)
  t404 = extract<15:8>(v3092)
  t405 = extract<63:56>(v2995)
  t406 = extract<55:48>(v2995)
  t407 = extract<47:40>(v2995)
  t408 = extract<39:32>(v2995)
  t409 = extract<31:24>(v2995)
  t410 = extract<23:16>(v2995)
  t411 = extract<15:8>(v2995)
  t412 = extract<63:56>(v3049)
  t413 = extract<55:48>(v3049)
  t414 = extract<47:40>(v3049)
  t415 = extract<39:32>(v3049)
  t416 = extract<31:24>(v3049)
  t417 = extract<23:16>(v3049)
  t418 = extract<15:8>(v3049)
  t419 = extract<63:56>(v3624)
  t420 = extract<55:48>(v3624)
  t421 = extract<47:40>(v3624)
  t422 = extract<39:32>(v3624)
  t423 = extract<31:24>(v3624)
  t424 = extract<23:16>(v3624)
  t425 = extract<15:8>(v3624)
  t426 = extract<63:56>(v3781)
  t427 = extract<55:48>(v3781)
  t428 = extract<47:40>(v3781)
  t429 = extract<39:32>(v3781)
  t430 = extract<31:24>(v3781)
  t431 = extract<23:16>(v3781)
  t432 = extract<15:8>(v3781)
  t433 = extract<63:56>(v3796)
  t434 = extract<55:48>(v3796)
  t435 = extract<47:40>(v3796)
  t436 = extract<39:32>(v3796)
  t437 = extract<31:24>(v3796)
  t438 = extract<23:16>(v3796)
  t439 = extract<15:8>(v3796)
  t440 = extract<63:56>(v5326)
  t441 = extract<55:48>(v5326)
  t442 = extract<47:40>(v5326)
  t443 = extract<39:32>(v5326)
  t444 = extract<31:24>(v5326)
  t445 = extract<23:16>(v5326)
  t446 = extract<15:8>(v5326)
  t447 = extract<63:56>(v3907)
  t448 = extract<55:48>(v3907)
  t449 = extract<47:40>(v3907)
  t450 = extract<39:32>(v3907)
  t451 = extract<31:24>(v3907)
  t452 = extract<23:16>(v3907)
  t453 = extract<15:8>(v3907)
  t454 = extract<63:56>(v5431)
  t455 = extract<55:48>(v5431)
  t456 = extract<47:40>(v5431)
  t457 = extract<39:32>(v5431)
  t458 = extract<31:24>(v5431)
  t459 = extract<23:16>(v5431)
  t460 = extract<15:8>(v5431)
  t461 = extract<63:56>(v5524)
  t462 = extract<55:48>(v5524)
  t463 = extract<47:40>(v5524)
  t464 = extract<39:32>(v5524)
  t465 = extract<31:24>(v5524)
  t466 = extract<23:16>(v5524)
  t467 = extract<15:8>(v5524)
  t468 = (v5874 - v5881)
  t469 = extract<63:56>(v5960)
  t470 = extract<55:48>(v5960)
  t471 = extract<47:40>(v5960)
  t472 = extract<39:32>(v5960)
  t473 = extract<31:24>(v5960)
  t474 = extract<23:16>(v5960)
  t475 = extract<15:8>(v5960)
  t476 = extract<63:56>(v6417)
  t477 = extract<55:48>(v6417)
  t478 = extract<47:40>(v6417)
  t479 = extract<39:32>(v6417)
  t480 = extract<31:24>(v6417)
  t481 = extract<23:16>(v6417)
  t482 = extract<15:8>(v6417)
  t483 = (0xbd & (((v6589 == 0) ? 0x1 : 0x0) | 0x1))
  t484 = zext<?>(v6607)
  t485 = extract<63:56>(v6611)
  t486 = extract<55:48>(v6611)
  t487 = extract<47:40>(v6611)
  t488 = extract<39:32>(v6611)
  t489 = extract<31:24>(v6608)
  t490 = extract<23:16>(v6608)
  t491 = extract<15:8>(v6608)
  t492 = extract<63:56>(v6686)
  t493 = extract<55:48>(v6686)
  t494 = extract<47:40>(v6686)
  t495 = extract<39:32>(v6686)
  t496 = extract<31:24>(v6686)
  t497 = extract<23:16>(v6686)
  t498 = extract<15:8>(v6686)
  t499 = extract<63:56>(v6753)
  t500 = extract<55:48>(v6753)
  t501 = extract<47:40>(v6753)
  t502 = extract<39:32>(v6753)
  t503 = extract<31:24>(v6753)
  t504 = extract<23:16>(v6753)
  t505 = extract<15:8>(v6753)
  t506 = extract<63:56>(v6878)
  t507 = extract<55:48>(v6878)
  t508 = extract<47:40>(v6878)
  t509 = extract<39:32>(v6878)
  t510 = extract<31:24>(v6878)
  t511 = extract<23:16>(v6878)
  t512 = extract<15:8>(v6878)
  t513 = extract<63:56>(v7143)
  t514 = extract<55:48>(v7143)
  t515 = extract<47:40>(v7143)
  t516 = extract<39:32>(v7143)
  t517 = extract<31:24>(v7143)
  t518 = extract<23:16>(v7143)
  t519 = extract<15:8>(v7143)
  t520 = extract<63:56>(v7352)
  t521 = extract<55:48>(v7352)
  t522 = extract<47:40>(v7352)
  t523 = extract<39:32>(v7352)
  t524 = extract<31:24>(v7352)
  t525 = extract<23:16>(v7352)
  t526 = extract<15:8>(v7352)
  t527 = extract<63:56>(v7387)
  t528 = extract<55:48>(v7387)
  t529 = extract<47:40>(v7387)
  t530 = extract<39:32>(v7387)
  t531 = extract<31:24>(v7387)
  t532 = extract<23:16>(v7387)
  t533 = extract<15:8>(v7387)
  t534 = extract<63:56>(v7420)
  t535 = extract<55:48>(v7420)
  t536 = extract<47:40>(v7420)
  t537 = extract<39:32>(v7420)
  t538 = extract<31:24>(v7420)
  t539 = extract<23:16>(v7420)
  t540 = extract<15:8>(v7420)
  t541 = extract<31:0>(v7441)
  t542 = (v7443 & 0x1fffff)
  t543 = (v7456 & 0x2de97)
  t544 = (v7459 + v7459)
  t545 = (0x2de97 + extract<31:0>(v7441))
  t546 = (v7476 & 0x1fffff)
  t547 = -(v7467)
  t548 = extract<31:0>((v7441 + v7494))
  t549 = (v7502 + 0x2de97)
  t550 = (v7505 & 0x1fffff)
  t551 = extract<31:0>(v7524)
  t552 = (v7531 & 0x1fffff)
  t553 = (extract<31:0>(v7544) & 0x90a7c)
  t554 = (v7514 - v7485)
  t555 = (v7485 - v7446)
  t556 = ((extract<31:0>(v7524) + 0x4853e) + zext<?>(v7578))
  t557 = (v7584 - v7551)
  t558 = (v7618 - extract<31:0>(v7574))
  t559 = (v7627 & 0x1fffff)
  t560 = extract<31:0>(v7662)
  t561 = (v7669 & 0x1fffff)
  t562 = (extract<31:0>(v7682) & 0x1aba1c)
  t563 = (v7584 & 0x1fffff)
  t564 = (v7652 - v7697)
  t565 = (v7551 | extract<31:0>(v7574))
  t566 = -(v7722)
  t567 = (v7730 & 0x1fffff)
  t568 = extract<31:0>(v7753)
  t569 = (v7755 & extract<31:0>(v7574))
  t570 = (v7758 | extract<31:0>(v7720))
  t571 = (v7697 - v7534)
  t572 = ((extract<31:0>(v7662) + 0x1d5d0e) + zext<?>(v7776))
  t573 = (v7782 - v7689)
  t574 = (v7825 - v7766)
  t575 = (extract<31:0>(v7868) ^ extract<31:0>(v7861))
  t576 = (v7834 & 0x1fffff)
  t577 = (v7782 & 0x1fffff)
  t578 = (v7672 - v7891)
  t579 = (v7766 | v7689)
  t580 = -(v7960)
  t581 = (v7968 & 0x1fffff)
  t582 = (v7883 - v7891)
  t583 = extract<63:56>(v8016)
  t584 = extract<55:48>(v8016)
  t585 = extract<47:40>(v8016)
  t586 = extract<39:32>(v8016)
  t587 = extract<31:24>(v8016)
  t588 = extract<23:16>(v8016)
  t589 = extract<15:8>(v8016)
  t590 = extract<63:56>(v8029)
  t591 = extract<55:48>(v8029)
  t592 = extract<47:40>(v8029)
  t593 = extract<39:32>(v8029)
  t594 = extract<31:24>(v8029)
  t595 = extract<23:16>(v8029)
  t596 = extract<15:8>(v8029)
  t597 = extract<63:56>(v8042)
  t598 = extract<55:48>(v8042)
  t599 = extract<47:40>(v8042)
  t600 = extract<39:32>(v8042)
  t601 = extract<31:24>(v8042)
  t602 = extract<23:16>(v8042)
  t603 = extract<15:8>(v8042)
  t604 = extract<63:56>(v6976)
  t605 = extract<55:48>(v6976)
  t606 = extract<47:40>(v6976)
  t607 = extract<39:32>(v6976)
  t608 = extract<31:24>(v6976)
  t609 = extract<23:16>(v6976)
  t610 = extract<15:8>(v6976)
  t611 = extract<63:56>(v8079)
  t612 = extract<55:48>(v8079)
  t613 = extract<47:40>(v8079)
  t614 = extract<39:32>(v8079)
  t615 = extract<31:24>(v8079)
  t616 = extract<23:16>(v8079)
  t617 = extract<15:8>(v8079)
  t618 = extract<63:56>(v8103)
  t619 = extract<55:48>(v8103)
  t620 = extract<47:40>(v8103)
  t621 = extract<39:32>(v8103)
  t622 = extract<31:24>(v8103)
  t623 = extract<23:16>(v8103)
  t624 = extract<15:8>(v8103)
  t625 = extract<63:56>(v8116)
  t626 = extract<55:48>(v8116)
  t627 = extract<47:40>(v8116)
  t628 = extract<39:32>(v8116)
  t629 = extract<31:24>(v8116)
  t630 = extract<23:16>(v8116)
  t631 = extract<15:8>(v8116)
  t632 = ~((((((~(v7995) & ~(v7999)) == 1) ? 0x1 : 0x0) | (((v7982 == 1) ? 0x1 : 0x0) & ((((~(v7714) & ~(v7718)) == 1) ? 0x1 : 0x0) | (((v7751 == 1) ? 0x1 : 0x0) & (((~(v7568) & ~(v7572)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v7908) & ~(v7912)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v7875) ^ 0xbc))))
  t633 = zext<?>(v8147)
  t634 = extract<63:56>(v8183)
  t635 = extract<55:48>(v8183)
  t636 = extract<47:40>(v8183)
  t637 = extract<39:32>(v8183)
  t638 = extract<31:24>(v8183)
  t639 = extract<23:16>(v8183)
  t640 = extract<15:8>(v8183)
  t641 = extract<63:56>(v8441)
  t642 = extract<55:48>(v8441)
  t643 = extract<47:40>(v8441)
  t644 = extract<39:32>(v8441)
  t645 = extract<31:24>(v8441)
  t646 = extract<23:16>(v8441)
  t647 = extract<15:8>(v8441)
  t648 = extract<63:56>(v8592)
  t649 = extract<55:48>(v8592)
  t650 = extract<47:40>(v8592)
  t651 = extract<39:32>(v8592)
  t652 = extract<31:24>(v8592)
  t653 = extract<23:16>(v8592)
  t654 = extract<15:8>(v8592)
  t655 = extract<63:56>(v9617)
  t656 = extract<55:48>(v9617)
  t657 = extract<47:40>(v9617)
  t658 = extract<39:32>(v9617)
  t659 = extract<31:24>(v9617)
  t660 = extract<23:16>(v9617)
  t661 = extract<15:8>(v9617)
  t662 = extract<63:56>(v9656)
  t663 = extract<55:48>(v9656)
  t664 = extract<47:40>(v9656)
  t665 = extract<39:32>(v9656)
  t666 = extract<31:24>(v9656)
  t667 = extract<23:16>(v9656)
  t668 = extract<15:8>(v9656)
  t669 = extract<63:56>(v9669)
  t670 = extract<55:48>(v9669)
  t671 = extract<47:40>(v9669)
  t672 = extract<39:32>(v9669)
  t673 = extract<31:24>(v9669)
  t674 = extract<23:16>(v9669)
  t675 = extract<15:8>(v9669)
  t676 = extract<63:56>(v9682)
  t677 = extract<55:48>(v9682)
  t678 = extract<47:40>(v9682)
  t679 = extract<39:32>(v9682)
  t680 = extract<31:24>(v9682)
  t681 = extract<23:16>(v9682)
  t682 = extract<15:8>(v9682)
  t683 = extract<63:56>(v9708)
  t684 = extract<55:48>(v9708)
  t685 = extract<47:40>(v9708)
  t686 = extract<39:32>(v9708)
  t687 = extract<31:24>(v9708)
  t688 = extract<23:16>(v9708)
  t689 = extract<15:8>(v9708)
  t690 = extract<63:56>(v9734)
  t691 = extract<55:48>(v9734)
  t692 = extract<47:40>(v9734)
  t693 = extract<39:32>(v9734)
  t694 = extract<31:24>(v9734)
  t695 = extract<23:16>(v9734)
  t696 = extract<15:8>(v9734)
  t697 = extract<63:56>(v9773)
  t698 = extract<55:48>(v9773)
  t699 = extract<47:40>(v9773)
  t700 = extract<39:32>(v9773)
  t701 = extract<31:24>(v9773)
  t702 = extract<23:16>(v9773)
  t703 = extract<15:8>(v9773)
  t704 = extract<63:56>(v9801)
  t705 = extract<55:48>(v9801)
  t706 = extract<47:40>(v9801)
  t707 = extract<39:32>(v9801)
  t708 = extract<31:24>(v9801)
  t709 = extract<23:16>(v9801)
  t710 = extract<15:8>(v9801)
  t711 = extract<63:56>(v9840)
  t712 = extract<55:48>(v9840)
  t713 = extract<47:40>(v9840)
  t714 = extract<39:32>(v9840)
  t715 = extract<31:24>(v9840)
  t716 = extract<23:16>(v9840)
  t717 = extract<15:8>(v9840)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142890288: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ab8056: mov rbp, rsp
    rbp = v2770;

    // 0x140ab8060: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140ab806b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140ab8074: movups xmm4, xmmword ptr [r12 + 0x20]
    zmm4 = 0x0;

    // 0x140ab807a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140ab80a1: mov rsi, rcx
    rsi = v2848;

    // 0x140ab80be: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140ab80e0: mov rdx, r15
    rdx = v2909;

    // 0x140ab80f3: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140ab80ff: movups xmm3, xmmword ptr [r12 + 0x38]
    zmm3 = 0x0;

    // 0x140ab810b: imul rdi, rdx
    rdi = v2929;

    // 0x140ab8132: movups xmm6, xmmword ptr [r12 + 0x110]
    zmm6 = 0x0;

    // 0x140ab813b: movups xmm5, xmmword ptr [r12 + 0x140]
    zmm5 = 0x0;

    // 0x140ab8144: movups xmm7, xmmword ptr [r12 + 0x188]
    zmm7 = 0x0;

    // 0x140ab814d: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x140ab8152: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140ab815e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140ab816a: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140ab8176: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140ab8185: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x140ab818d: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140ab8199: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x140ab81a1: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140ab81ad: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140ab81bc: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x140ab81e3: mov r14, r15
    r14 = v2909;

    // 0x140ab81fd: imul r12, rdx
    r12 = v3150;

    // 0x140ab8222: mov r14, r15
    r14 = v2909;

    // 0x140ab8235: imul r12, rdx
    r12 = v3212;

    // 0x140ab825a: mov r11, r15
    r11 = v2909;

    // 0x140ab826d: imul r14, rdx
    r14 = v3274;

    // 0x140ab8292: mov r10, r15
    r10 = v2909;

    // 0x140ab82a5: imul r11, rdx
    r11 = v3336;

    // 0x140ab82ca: mov r10, r15
    r10 = v2909;

    // 0x140ab82dd: imul r11, rdx
    r11 = v3398;

    // 0x140ab8320: mov r8, r9
    r8 = v2893;

    // 0x140ab835e: sub r10, r14
    r10 = v3537;

    // 0x140ab836e: mov rcx, qword ptr [rbp - 8]
    rcx = v2880;

    // 0x140ab8376: add r12, r14
    r12 = v3524;

    // 0x140ab8379: lea r10, [r12 + rbp]
    r10 = v2782;

    // 0x140ab8387: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2848;

    // 0x140ab8396: sub rdi, r13
    rdi = t1;

    // 0x140ab839d: add rdi, r13
    rdi = v2995;

    // 0x140ab83ce: mov r14, r15
    r14 = v2909;

    // 0x140ab83e8: imul r12, r14
    r12 = v3691;

    // 0x140ab8416: add r10, rax
    r10 = v3755;

    // 0x140ab8424: mov rax, qword ptr [rdi + r11]
    rax = v3624;

    // 0x140ab8439: mov rax, qword ptr [rax + r10]
    rax = v3624;

    // 0x140ab8451: mov rax, r15
    rax = v2909;

    // 0x140ab8464: imul r10, r14
    r10 = v3830;

    // 0x140ab8492: add rdi, r14
    rdi = v3885;

    // 0x140ab849f: mov r13, qword ptr [rax + rdi]
    r13 = v3624;

    // 0x140ab84d5: sub rax, rdi
    rax = v3949;

    // 0x140ab84f5: add r11, rdi
    r11 = v3779;

    // 0x140ab84f8: sub rax, rdi
    rax = v3984;

    // 0x140ab84ff: add r11, r10
    r11 = v3992;

    // 0x140ab8502: sub rax, r10
    rax = v4000;

    // 0x140ab851f: mov rax, qword ptr [rbp - 0x20]
    rax = v3066;

    // 0x140ab8523: mov r12, qword ptr [rbp - 0x70]
    r12 = v3010;

    // 0x140ab8527: sub rax, r12
    rax = t2;

    // 0x140ab852a: sub rax, r8
    rax = t3;

    // 0x140ab8537: add r10, rax
    r10 = t4;

    // 0x140ab854e: sub rax, r10
    rax = v4090;

    // 0x140ab8561: add r8, r10
    r8 = v4116;

    // 0x140ab8575: add rax, r14
    rax = v4134;

    // 0x140ab858d: mov rsi, r15
    rsi = v2909;

    // 0x140ab85a0: imul rdi, rdx
    rdi = v4190;

    // 0x140ab85c5: mov rsi, r15
    rsi = v2909;

    // 0x140ab85d8: imul rdi, rdx
    rdi = v4260;

    // 0x140ab85fd: mov rsi, r15
    rsi = v2909;

    // 0x140ab8610: imul rdi, rdx
    rdi = v4330;

    // 0x140ab8635: mov rsi, r15
    rsi = v2909;

    // 0x140ab8648: imul rdi, rdx
    rdi = v4400;

    // 0x140ab866d: mov rax, r15
    rax = v2909;

    // 0x140ab8680: imul rdi, rdx
    rdi = v4470;

    // 0x140ab8697: mov rax, r15
    rax = v2909;

    // 0x140ab86aa: imul rdi, rdx
    rdi = v4519;

    // 0x140ab86c8: mov rax, r15
    rax = v2909;

    // 0x140ab86db: imul rdi, rdx
    rdi = v4579;

    // 0x140ab8710: imul rax, rdx
    rax = v4648;

    // 0x140ab872b: mov r10, qword ptr [rbp - 0x90]
    r10 = v3036;

    // 0x140ab8732: mov rax, r10
    rax = v4689;

    // 0x140ab8735: xor rax, rdx
    rax = v4687;

    // 0x140ab873c: mov rcx, rax
    rcx = v4700;

    // 0x140ab8743: mov r8, rax
    r8 = v4700;

    // 0x140ab875a: mov rdi, r10
    rdi = v4689;

    // 0x140ab875d: mov r15, r10
    r15 = v4689;

    // 0x140ab8760: xor rdi, rax
    rdi = v4736;

    // 0x140ab8767: mov rcx, rdi
    rcx = v4749;

    // 0x140ab876e: mov r10, rdi
    r10 = v4749;

    // 0x140ab8783: mov r14, r10
    r14 = v4789;

    // 0x140ab8790: mov rdx, r15
    rdx = v4740;

    // 0x140ab8793: xor rdx, rax
    rdx = v4795;

    // 0x140ab879a: mov rcx, rdx
    rcx = v4806;

    // 0x140ab87a1: mov rdi, rdx
    rdi = v4806;

    // 0x140ab87cc: mov rdx, r15
    rdx = v4740;

    // 0x140ab87cf: xor rdx, rax
    rdx = v4862;

    // 0x140ab87d6: mov rcx, rdx
    rcx = v4873;

    // 0x140ab87dd: mov rdi, rdx
    rdi = v4873;

    // 0x140ab8828: mov r10, r15
    r10 = v4740;

    // 0x140ab882b: xor r10, rax
    r10 = v4973;

    // 0x140ab8832: mov rcx, r10
    rcx = v4984;

    // 0x140ab8839: mov r14, r10
    r14 = v4984;

    // 0x140ab886d: mov r10, rcx
    r10 = v5069;

    // 0x140ab887a: mov r8, r13
    r8 = v3907;

    // 0x140ab887d: xor r8, rax
    r8 = t5;

    // 0x140ab8880: imul r8, rax
    r8 = t6;

    // 0x140ab8884: mov rcx, r8
    rcx = v5084;

    // 0x140ab8887: shr rcx, 0x3c
    rcx = t7;

    // 0x140ab888b: mov rsi, r8
    rsi = v5084;

    // 0x140ab888e: shr rsi, 0x20
    rsi = t8;

    // 0x140ab8892: shr rsi, cl
    rsi = t9;

    // 0x140ab8898: mov r15, r10
    r15 = v5113;

    // 0x140ab88a2: xor rsi, r8
    rsi = t10;

    // 0x140ab88a5: imul rsi, rax
    rsi = t11;

    // 0x140ab88b3: mov rdi, r13
    rdi = v3907;

    // 0x140ab88b6: xor rdi, rax
    rdi = t12;

    // 0x140ab88b9: imul rdi, rax
    rdi = t13;

    // 0x140ab88bd: mov rcx, rdi
    rcx = v5155;

    // 0x140ab88c0: shr rcx, 0x3c
    rcx = t14;

    // 0x140ab88c4: mov r8, rdi
    r8 = v5155;

    // 0x140ab88c7: shr r8, 0x20
    r8 = t15;

    // 0x140ab88cb: shr r8, cl
    r8 = t16;

    // 0x140ab88ce: xor r8, rdi
    r8 = t17;

    // 0x140ab88d1: imul r8, rax
    r8 = t18;

    // 0x140ab88d5: xor r8, rsi
    r8 = t19;

    // 0x140ab88e2: xor r10, r8
    r10 = t20;

    // 0x140ab88ef: mov rdi, r13
    rdi = v3907;

    // 0x140ab88f2: xor rdi, rax
    rdi = t21;

    // 0x140ab88f5: imul rdi, rax
    rdi = t22;

    // 0x140ab88f9: mov rcx, rdi
    rcx = v5222;

    // 0x140ab88fc: shr rcx, 0x3c
    rcx = t23;

    // 0x140ab8900: mov r14, rdi
    r14 = v5222;

    // 0x140ab8903: shr r14, 0x20
    r14 = t24;

    // 0x140ab8907: shr r14, cl
    r14 = t25;

    // 0x140ab890a: xor r14, rdi
    r14 = t26;

    // 0x140ab890d: imul r14, rax
    r14 = t27;

    // 0x140ab8911: xor r14, rsi
    r14 = t28;

    // 0x140ab891e: xor rcx, r14
    rcx = t29;

    // 0x140ab8927: mov r9, qword ptr [rbp - 0x18]
    r9 = v3459;

    // 0x140ab893f: sub rdi, rdx
    rdi = v5304;

    // 0x140ab894d: or rcx, r10
    rcx = t30;

    // 0x140ab8954: sete al
    rax = t31;

    // 0x140ab8961: mov r14, r13
    r14 = v3907;

    // 0x140ab8968: xor r14, r10
    r14 = t32;

    // 0x140ab896b: imul r14, r10
    r14 = t33;

    // 0x140ab896f: mov rcx, r14
    rcx = v5368;

    // 0x140ab8972: shr rcx, 0x3c
    rcx = t34;

    // 0x140ab8976: mov r12, r14
    r12 = v5368;

    // 0x140ab8979: shr r12, 0x20
    r12 = t35;

    // 0x140ab897d: shr r12, cl
    r12 = t36;

    // 0x140ab8980: xor r12, r14
    r12 = t37;

    // 0x140ab8983: imul r12, r10
    r12 = t38;

    // 0x140ab898a: xor r12, rsi
    r12 = t39;

    // 0x140ab8999: xor rcx, r12
    rcx = t40;

    // 0x140ab89a0: sete al
    rax = t41;

    // 0x140ab89a3: mov r15, rax
    r15 = v5449;

    // 0x140ab89b4: mov r11, r13
    r11 = v3907;

    // 0x140ab89b7: xor r11, r10
    r11 = t42;

    // 0x140ab89ba: imul r11, r10
    r11 = t43;

    // 0x140ab89be: mov rcx, r11
    rcx = v5466;

    // 0x140ab89c1: shr rcx, 0x3c
    rcx = t44;

    // 0x140ab89c5: mov r14, r11
    r14 = v5466;

    // 0x140ab89c8: shr r14, 0x20
    r14 = t45;

    // 0x140ab89cc: shr r14, cl
    r14 = t46;

    // 0x140ab89d6: xor r14, r11
    r14 = t47;

    // 0x140ab89d9: imul r14, r10
    r14 = t48;

    // 0x140ab89dd: xor r14, rsi
    r14 = t49;

    // 0x140ab89e7: add rdi, rdx
    rdi = v5278;

    // 0x140ab89ea: mov rax, r14
    rax = v5524;

    // 0x140ab89ed: sub rax, rdi
    rax = v5550;

    // 0x140ab89fa: add r13, rax
    r13 = t50;

    // 0x140ab8a01: add r13, rdi
    r13 = v5542;

    // 0x140ab8a0e: mov r12, qword ptr [rbp - 0x28]
    r12 = v3092;

    // 0x140ab8a12: mov rax, r12
    rax = v5584;

    // 0x140ab8a15: xor rax, rdi
    rax = t51;

    // 0x140ab8a18: imul rax, rdi
    rax = t52;

    // 0x140ab8a1c: mov rcx, rax
    rcx = v5595;

    // 0x140ab8a1f: shr rcx, 0x3c
    rcx = t53;

    // 0x140ab8a23: mov rdx, rax
    rdx = v5595;

    // 0x140ab8a26: shr rdx, 0x20
    rdx = t54;

    // 0x140ab8a2a: shr rdx, cl
    rdx = t55;

    // 0x140ab8a2d: xor rdx, rax
    rdx = t56;

    // 0x140ab8a3a: mov r10, r12
    r10 = v5584;

    // 0x140ab8a3d: xor r10, rax
    r10 = t57;

    // 0x140ab8a40: imul r10, rax
    r10 = t58;

    // 0x140ab8a44: mov rcx, r10
    rcx = v5642;

    // 0x140ab8a47: shr rcx, 0x3c
    rcx = t59;

    // 0x140ab8a4b: mov rsi, r10
    rsi = v5642;

    // 0x140ab8a4e: shr rsi, 0x20
    rsi = t60;

    // 0x140ab8a52: shr rsi, cl
    rsi = t61;

    // 0x140ab8a55: imul rdx, rdi
    rdx = t62;

    // 0x140ab8a59: xor rsi, r10
    rsi = t63;

    // 0x140ab8a5c: imul rsi, rax
    rsi = t64;

    // 0x140ab8a60: xor rdx, rsi
    rdx = t65;

    // 0x140ab8a6d: mov rdi, r12
    rdi = v5584;

    // 0x140ab8a70: xor rdi, rax
    rdi = t66;

    // 0x140ab8a73: imul rdi, rax
    rdi = t67;

    // 0x140ab8a77: mov rcx, rdi
    rcx = v5704;

    // 0x140ab8a7a: shr rcx, 0x3c
    rcx = t68;

    // 0x140ab8a7e: mov r10, rdi
    r10 = v5704;

    // 0x140ab8a81: shr r10, 0x20
    r10 = t69;

    // 0x140ab8a85: shr r10, cl
    r10 = t70;

    // 0x140ab8a92: xor rcx, rdx
    rcx = t71;

    // 0x140ab8a95: xor r10, rdi
    r10 = t72;

    // 0x140ab8a98: imul r10, rax
    r10 = t73;

    // 0x140ab8a9c: xor r10, rsi
    r10 = t74;

    // 0x140ab8aa9: xor rax, r10
    rax = t75;

    // 0x140ab8aae: mov r8, qword ptr [rbp - 8]
    r8 = v2880;

    // 0x140ab8abf: sub r9, r13
    r9 = v5780;

    // 0x140ab8ace: or rax, rcx
    rax = t76;

    // 0x140ab8ad1: sete dil
    rdi = t77;

    // 0x140ab8ae2: mov r10, r12
    r10 = v5584;

    // 0x140ab8ae5: xor r10, rax
    r10 = t78;

    // 0x140ab8ae8: imul r10, rax
    r10 = t79;

    // 0x140ab8aec: mov rcx, r10
    rcx = v5834;

    // 0x140ab8aef: shr rcx, 0x3c
    rcx = t80;

    // 0x140ab8af3: mov r11, r10
    r11 = v5834;

    // 0x140ab8af6: shr r11, 0x20
    r11 = t81;

    // 0x140ab8afa: shr r11, cl
    r11 = t82;

    // 0x140ab8afd: xor r11, r10
    r11 = t83;

    // 0x140ab8b00: imul r11, rax
    r11 = t84;

    // 0x140ab8b04: xor r11, rsi
    r11 = t85;

    // 0x140ab8b17: sete r8b
    r8 = t86;

    // 0x140ab8b25: mov r10, r12
    r10 = v5584;

    // 0x140ab8b28: xor r10, rax
    r10 = t87;

    // 0x140ab8b2b: imul r10, rax
    r10 = t88;

    // 0x140ab8b2f: mov rcx, r10
    rcx = v5911;

    // 0x140ab8b32: shr rcx, 0x3c
    rcx = t89;

    // 0x140ab8b36: mov r14, r10
    r14 = v5911;

    // 0x140ab8b39: shr r14, 0x20
    r14 = t90;

    // 0x140ab8b3d: shr r14, cl
    r14 = t91;

    // 0x140ab8b47: xor r14, r10
    r14 = t92;

    // 0x140ab8b4a: imul r14, rax
    r14 = t93;

    // 0x140ab8b4e: xor r14, rsi
    r14 = t94;

    // 0x140ab8b58: mov rdi, r14
    rdi = v5960;

    // 0x140ab8b5b: sub rdi, r13
    rdi = v5978;

    // 0x140ab8b5e: sub rdi, r9
    rdi = v5980;

    // 0x140ab8b6b: mov r12, qword ptr [rbp - 0x40]
    r12 = v3051;

    // 0x140ab8b6f: mov r11, r12
    r11 = v5998;

    // 0x140ab8b72: xor r11, rax
    r11 = t95;

    // 0x140ab8b75: imul r11, rax
    r11 = t96;

    // 0x140ab8b79: mov rcx, r11
    rcx = v6009;

    // 0x140ab8b7c: shr rcx, 0x3c
    rcx = t97;

    // 0x140ab8b80: mov r10, r11
    r10 = v6009;

    // 0x140ab8b83: shr r10, 0x20
    r10 = t98;

    // 0x140ab8b87: shr r10, cl
    r10 = t99;

    // 0x140ab8b94: add rsi, rdi
    rsi = t100;

    // 0x140ab8b97: xor r10, r11
    r10 = t101;

    // 0x140ab8b9a: imul r10, rax
    r10 = t102;

    // 0x140ab8ba8: mov rdi, r12
    rdi = v5998;

    // 0x140ab8bab: xor rdi, rax
    rdi = t103;

    // 0x140ab8bae: imul rdi, rax
    rdi = t104;

    // 0x140ab8bb2: mov rcx, rdi
    rcx = v6070;

    // 0x140ab8bb5: shr rcx, 0x3c
    rcx = t105;

    // 0x140ab8bb9: mov r15, rdi
    r15 = v6070;

    // 0x140ab8bbc: shr r15, 0x20
    r15 = t106;

    // 0x140ab8bc0: shr r15, cl
    r15 = t107;

    // 0x140ab8bc3: xor r15, rdi
    r15 = t108;

    // 0x140ab8bc6: imul r15, rax
    r15 = t109;

    // 0x140ab8bca: xor r10, r15
    r10 = t110;

    // 0x140ab8bd7: xor rdi, r10
    rdi = t111;

    // 0x140ab8be4: mov r11, r12
    r11 = v5998;

    // 0x140ab8be7: xor r11, rax
    r11 = t112;

    // 0x140ab8bea: imul r11, rax
    r11 = t113;

    // 0x140ab8bee: mov rcx, r11
    rcx = v6137;

    // 0x140ab8bf1: shr rcx, 0x3c
    rcx = t114;

    // 0x140ab8bf5: mov r10, r11
    r10 = v6137;

    // 0x140ab8bf8: shr r10, 0x20
    r10 = t115;

    // 0x140ab8bfc: shr r10, cl
    r10 = t116;

    // 0x140ab8bff: xor r10, r11
    r10 = t117;

    // 0x140ab8c02: imul r10, rax
    r10 = t118;

    // 0x140ab8c06: xor r10, r15
    r10 = t119;

    // 0x140ab8c13: mov r11, r12
    r11 = v5998;

    // 0x140ab8c16: xor r11, rax
    r11 = t120;

    // 0x140ab8c19: imul r11, rax
    r11 = t121;

    // 0x140ab8c1d: mov rcx, r11
    rcx = v6195;

    // 0x140ab8c20: shr rcx, 0x3c
    rcx = t122;

    // 0x140ab8c24: mov r14, r11
    r14 = v6195;

    // 0x140ab8c27: shr r14, 0x20
    r14 = t123;

    // 0x140ab8c2b: shr r14, cl
    r14 = t124;

    // 0x140ab8c38: xor rcx, r10
    rcx = t125;

    // 0x140ab8c3b: or rcx, rdi
    rcx = t126;

    // 0x140ab8c3e: xor r14, r11
    r14 = t127;

    // 0x140ab8c41: imul r14, rax
    r14 = t128;

    // 0x140ab8c45: xor r14, r15
    r14 = t129;

    // 0x140ab8c52: xor rax, r14
    rax = t130;

    // 0x140ab8c68: mov r14, qword ptr [rbp - 0x10]
    r14 = v2848;

    // 0x140ab8c73: add rdi, r13
    rdi = v5574;

    // 0x140ab8c80: sub r10, rdi
    r10 = v6316;

    // 0x140ab8c94: or rax, rcx
    rax = t131;

    // 0x140ab8c97: sete dl
    rdx = t132;

    // 0x140ab8ca4: mov r11, r12
    r11 = v5998;

    // 0x140ab8ca7: xor r11, rax
    r11 = t133;

    // 0x140ab8caa: imul r11, rax
    r11 = t134;

    // 0x140ab8cae: mov rcx, r11
    rcx = v6370;

    // 0x140ab8cb1: shr rcx, 0x3c
    rcx = t135;

    // 0x140ab8cb5: mov r12, r11
    r12 = v6370;

    // 0x140ab8cb8: shr r12, 0x20
    r12 = t136;

    // 0x140ab8cbc: shr r12, cl
    r12 = t137;

    // 0x140ab8cc2: xor r12, r11
    r12 = t138;

    // 0x140ab8cc5: imul r12, rax
    r12 = t139;

    // 0x140ab8cc9: xor r12, r15
    r12 = t140;

    // 0x140ab8cd0: mov rax, r12
    rax = v6417;

    // 0x140ab8cd3: sub rax, r13
    rax = v6435;

    // 0x140ab8cd6: sub rax, r9
    rax = v6437;

    // 0x140ab8cd9: sub rax, rsi
    rax = v6445;

    // 0x140ab8cdc: sub rax, r10
    rax = v6453;

    // 0x140ab8ce9: add rcx, rax
    rcx = t141;

    // 0x140ab8cec: add rdi, qword ptr [rbp - 0xb0]
    rdi = v2792;

    // 0x140ab8cf3: add rdi, r10
    rdi = v6479;

    // 0x140ab8d03: mov r9, rdx
    r9 = v6399;

    // 0x140ab8d0a: add rax, rcx
    rax = v6497;

    // 0x140ab8d2e: mov r13, qword ptr [rbp - 0x80]
    r13 = v5790;

    // 0x140ab8d32: or r8, r13
    r8 = v6549;

    // 0x140ab8d35: mov r15, r8
    r15 = v6551;

    // 0x140ab8d4a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5431;

    // 0x140ab8d4e: or rdi, qword ptr [rbp - 0x38]
    rdi = t142;

    // 0x140ab8d52: setne dil
    rdi = t143;

    // 0x140ab8d56: or dil, r10b
    rdi = t144;

    // 0x140ab8d59: and al, dil
    rax = t145;

    // 0x140ab8d5c: movzx eax, al
    rax = t146;

    // 0x140ab8d5f: or rax, r8
    rax = v6609;

    // 0x140ab8d62: mov r8, qword ptr [rbp - 0x60]
    r8 = v2805;

    // 0x140ab8d66: lea rdi, [rdx + r8]
    rdi = t147;

    // 0x140ab8d6a: imul rdi, rax
    rdi = t148;

    // 0x140ab8d75: add rdx, qword ptr [rbp - 0x98]
    rdx = t149;

    // 0x140ab8d7c: sub rdx, rdi
    rdx = t150;

    // 0x140ab8d7f: add rdi, rsi
    rdi = t151;

    // 0x140ab8d8c: add r10, rdi
    r10 = t152;

    // 0x140ab8d8f: mov rsi, r9
    rsi = v6505;

    // 0x140ab8d92: mov r12, qword ptr [rbp - 0x88]
    r12 = v6326;

    // 0x140ab8d99: or rsi, r12
    rsi = v6673;

    // 0x140ab8da0: add r10, rdx
    r10 = v6663;

    // 0x140ab8da7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2937;

    // 0x140ab8dae: mov r10, qword ptr [rbp - 0x50]
    r10 = v2997;

    // 0x140ab8db2: sub rdx, r10
    rdx = t153;

    // 0x140ab8db5: imul rdx, rax
    rdx = t154;

    // 0x140ab8db9: mov r14, qword ptr [rbp - 0x68]
    r14 = v3907;

    // 0x140ab8dbd: mov rdi, r14
    rdi = v6721;

    // 0x140ab8dc0: sub rdi, r10
    rdi = t155;

    // 0x140ab8dc3: sub rdi, rdx
    rdi = t156;

    // 0x140ab8dc6: add rdx, r10
    rdx = t157;

    // 0x140ab8dcd: add rdi, rdx
    rdi = v6741;

    // 0x140ab8dde: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2995;

    // 0x140ab8de5: imul r11, rdx
    r11 = t158;

    // 0x140ab8de9: sub rdx, r14
    rdx = t159;

    // 0x140ab8dec: or rcx, qword ptr [rbp - 0x18]
    rcx = v6575;

    // 0x140ab8df0: imul rcx, rdx
    rcx = v6780;

    // 0x140ab8df4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3023;

    // 0x140ab8df8: sub rdi, r14
    rdi = t160;

    // 0x140ab8dfb: mov rdx, rdi
    rdx = v6801;

    // 0x140ab8dfe: sub rdx, rcx
    rdx = t161;

    // 0x140ab8e01: sub r11, r14
    r11 = t162;

    // 0x140ab8e04: sub r11, rcx
    r11 = t163;

    // 0x140ab8e07: add rcx, r14
    rcx = t164;

    // 0x140ab8e12: add rcx, rdx
    rcx = v6835;

    // 0x140ab8e15: sub r11, rdx
    r11 = v6827;

    // 0x140ab8e1c: add r11, rcx
    r11 = v6858;

    // 0x140ab8e23: mov rcx, r8
    rcx = v6618;

    // 0x140ab8e26: sub rcx, r10
    rcx = t165;

    // 0x140ab8e2d: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3781;

    // 0x140ab8e34: sub r15, r10
    r15 = t166;

    // 0x140ab8e37: sub r15, rcx
    r15 = v6913;

    // 0x140ab8e3e: mov r11, r12
    r11 = v6673;

    // 0x140ab8e41: add r15, rcx
    r15 = v6907;

    // 0x140ab8e44: add r10, r15
    r10 = v6707;

    // 0x140ab8e4a: mov r12, r9
    r12 = v6505;

    // 0x140ab8e58: add r15, r10
    r15 = v6943;

    // 0x140ab8e65: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2893;

    // 0x140ab8e7d: mov r10, r13
    r10 = v6549;

    // 0x140ab8e91: sub rcx, rdx
    rcx = v7010;

    // 0x140ab8ea1: mov r13, qword ptr [rbp - 0x78]
    r13 = v5942;

    // 0x140ab8ea9: add rax, rdx
    rax = v7004;

    // 0x140ab8eac: lea rcx, [rax + r9]
    rcx = v6986;

    // 0x140ab8eb7: add rax, rcx
    rax = v7049;

    // 0x140ab8ebe: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6611;

    // 0x140ab8ec5: imul rdi, r8
    rdi = t167;

    // 0x140ab8eda: sub rcx, r14
    rcx = t168;

    // 0x140ab8edd: sub rcx, rdi
    rcx = t169;

    // 0x140ab8eea: add rax, rcx
    rax = t170;

    // 0x140ab8eed: add rdi, r14
    rdi = t171;

    // 0x140ab8ef4: add rax, rdi
    rax = v7131;

    // 0x140ab8f09: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3036;

    // 0x140ab8f10: sub rcx, rdi
    rcx = v7164;

    // 0x140ab8f2d: sub r9, rdi
    r9 = v6986;

    // 0x140ab8f37: sub r9, rdx
    r9 = v7205;

    // 0x140ab8f4b: add r10, rdx
    r10 = v7213;

    // 0x140ab8f4e: add rdi, r10
    rdi = v7239;

    // 0x140ab8f5c: add r10, rdi
    r10 = v7247;

    // 0x140ab8f5f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2937;

    // 0x140ab8f66: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3066;

    // 0x140ab8f6a: sub rcx, rdx
    rcx = t172;

    // 0x140ab8f72: mov rax, r14
    rax = v6721;

    // 0x140ab8f75: sub rax, rdx
    rax = t173;

    // 0x140ab8f78: sub rax, rcx
    rax = v7304;

    // 0x140ab8f7f: add rax, rcx
    rax = v7298;

    // 0x140ab8f82: add rdx, rax
    rdx = v7288;

    // 0x140ab8f8c: add rax, rdx
    rax = v7332;

    // 0x140ab8f93: mov rax, qword ptr [rbp - 0x28]
    rax = v3092;

    // 0x140ab8f97: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3796;

    // 0x140ab8f9e: sub rax, rdx
    rax = t174;

    // 0x140ab8fa1: imul rax, r8
    rax = t175;

    // 0x140ab8fa5: add rax, rdx
    rax = t176;

    // 0x140ab8fac: mov rax, qword ptr [rbp - 0x130]
    rax = v3079;

    // 0x140ab8fb3: sub rdx, rax
    rdx = t177;

    // 0x140ab8fba: add rdx, rax
    rdx = v7406;

    // 0x140ab8fc7: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3781;

    // 0x140ab8fce: mov ecx, edi
    rcx = t178;

    // 0x140ab8fd0: and ecx, r12d
    rcx = t179;

    // 0x140ab8fd8: mov eax, edi
    rax = t180;

    // 0x140ab8fda: and eax, esi
    rax = t181;

    // 0x140ab8fdc: add eax, eax
    rax = t182;

    // 0x140ab8fde: add esi, edi
    rsi = t183;

    // 0x140ab8fe0: and esi, r12d
    rsi = t184;

    // 0x140ab8fe3: neg eax
    rax = t185;

    // 0x140ab8fe5: lea r9d, [rdi + rax]
    r9 = t186;

    // 0x140ab8fe9: add r9d, 0x2de97
    r9 = t187;

    // 0x140ab8ff0: and r9d, r12d
    r9 = t188;

    // 0x140ab8ff3: mov rax, rdi
    rax = v7441;

    // 0x140ab8ff6: shr rax, 0x15
    rax = t189;

    // 0x140ab8ffa: mov r14d, eax
    r14 = t190;

    // 0x140ab8ffd: and r14d, r12d
    r14 = t191;

    // 0x140ab9000: mov rdx, rdi
    rdx = v7441;

    // 0x140ab9003: shr rdx, 0x14
    rdx = t192;

    // 0x140ab9007: and edx, 0x90a7c
    rdx = t193;

    // 0x140ab9013: seta r11b
    r11 = t194;

    // 0x140ab9019: adc eax, 0x4853e
    rax = t195;

    // 0x140ab9028: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4539;

    // 0x140ab9033: mov ecx, eax
    rcx = t195;

    // 0x140ab9035: sub ecx, edx
    rcx = t196;

    // 0x140ab9037: sub ecx, r11d
    rcx = t197;

    // 0x140ab903a: mov esi, ecx
    rsi = t197;

    // 0x140ab903c: shl rcx, 0x15
    rcx = t198;

    // 0x140ab9040: or r9, rcx
    r9 = t199;

    // 0x140ab9043: and esi, r12d
    rsi = t200;

    // 0x140ab9046: mov rcx, rdi
    rcx = v7441;

    // 0x140ab9049: shr rcx, 0x2a
    rcx = t201;

    // 0x140ab904d: mov r13d, ecx
    r13 = t202;

    // 0x140ab9050: and r13d, r12d
    r13 = t203;

    // 0x140ab9053: mov r8, rdi
    r8 = v7441;

    // 0x140ab9056: shr r8, 0x29
    r8 = t204;

    // 0x140ab905a: and r8d, 0x1aba1c
    r8 = t205;

    // 0x140ab9061: and eax, r12d
    rax = t206;

    // 0x140ab9068: seta bl
    rbx = t207;

    // 0x140ab906b: or edx, r11d
    rdx = t208;

    // 0x140ab906e: neg edx
    rdx = t209;

    // 0x140ab9078: sete sil
    rsi = t210;

    // 0x140ab907c: mov edx, esi
    rdx = t211;

    // 0x140ab907e: and edx, r11d
    rdx = t212;

    // 0x140ab9081: or edx, ebx
    rdx = t213;

    // 0x140ab9086: adc ecx, 0x1d5d0e
    rcx = t214;

    // 0x140ab9096: mov r14, qword ptr [rbp - 0x118]
    r14 = v4610;

    // 0x140ab90ac: and rax, r9
    rax = t215;

    // 0x140ab90af: mov r14d, ecx
    r14 = t214;

    // 0x140ab90b2: sub r14d, r8d
    r14 = t216;

    // 0x140ab90b5: sub r14d, edx
    r14 = t217;

    // 0x140ab90b8: mov r9d, r14d
    r9 = t217;

    // 0x140ab90bb: shl r14, 0x2a
    r14 = t218;

    // 0x140ab90bf: or rax, r14
    rax = t219;

    // 0x140ab90c2: mov r14, rdi
    r14 = v7441;

    // 0x140ab90c5: shr r14, 0x3e
    r14 = t220;

    // 0x140ab90c9: shr rdi, 0x3f
    rdi = t221;

    // 0x140ab90cd: xor edi, r14d
    rdi = t222;

    // 0x140ab90d0: and r9d, r12d
    r9 = t223;

    // 0x140ab90d3: and ecx, r12d
    rcx = t224;

    // 0x140ab90d6: xor dil, byte ptr [rbp - 8]
    rdi = t225;

    // 0x140ab90dd: seta r14b
    r14 = t226;

    // 0x140ab90eb: mov r12, qword ptr [rbp - 0x128]
    r12 = v4668;

    // 0x140ab90f8: xor r14b, dil
    r14 = t227;

    // 0x140ab90fb: and sil, r11b
    rsi = t228;

    // 0x140ab90fe: or bl, sil
    rbx = t229;

    // 0x140ab9101: or edx, r8d
    rdx = t230;

    // 0x140ab9104: neg edx
    rdx = t231;

    // 0x140ab910c: sete dl
    rdx = t232;

    // 0x140ab910f: and dl, bl
    rdx = t233;

    // 0x140ab9114: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x140ab911b: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6511;

    // 0x140ab9126: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6686;

    // 0x140ab912f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6753;

    // 0x140ab9138: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6878;

    // 0x140ab9149: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7063;

    // 0x140ab9155: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7143;

    // 0x140ab9169: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7352;

    // 0x140ab9175: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7420;

    // 0x140ab9181: seta cl
    rcx = t234;

    // 0x140ab9184: or cl, dl
    rcx = t235;

    // 0x140ab9186: xor cl, r14b
    rcx = t236;

    // 0x140ab9189: not cl
    rcx = t237;

    // 0x140ab918b: movzx ecx, cl
    rcx = t238;

    // 0x140ab918e: shl rcx, 0x3f
    rcx = t239;

    // 0x140ab9192: btr rax, 0x3f
    rax = t240;

    // 0x140ab9197: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7387;

    // 0x140ab919b: sub rax, rdx
    rax = t241;

    // 0x140ab919e: add rax, rcx
    rax = t242;

    // 0x140ab91a6: add rax, rdx
    rax = v8161;

    // 0x140ab91d4: mov rbx, qword ptr [rbp - 0x100]
    rbx = v5286;

    // 0x140ab91ed: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2792;

    // 0x140ab91f4: lea rdi, [r11 + rax]
    rdi = v8230;

    // 0x140ab920f: lea rdx, [rbx + rsi]
    rdx = v8244;

    // 0x140ab9213: mov r9, qword ptr [rbp - 0x18]
    r9 = v5495;

    // 0x140ab921f: add rax, r9
    rax = v8254;

    // 0x140ab922c: sub r10, rax
    r10 = v8266;

    // 0x140ab9234: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5960;

    // 0x140ab923b: sub r14, rax
    r14 = v8280;

    // 0x140ab923e: sub r14, r10
    r14 = v8282;

    // 0x140ab924b: add rax, r14
    rax = t243;

    // 0x140ab9253: sub r8, r9
    r8 = v8236;

    // 0x140ab9256: add r9, rdi
    r9 = v8232;

    // 0x140ab9259: sub r8, r10
    r8 = v8312;

    // 0x140ab925c: add r9, r10
    r9 = v8320;

    // 0x140ab925f: sub r8, rax
    r8 = v8328;

    // 0x140ab9262: add r9, rax
    r9 = v8336;

    // 0x140ab9272: mov r9, qword ptr [rbp - 0xd0]
    r9 = v6505;

    // 0x140ab927d: add rax, r8
    rax = v8362;

    // 0x140ab9288: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5524;

    // 0x140ab928f: mov r8, qword ptr [rbp - 0x40]
    r8 = v6417;

    // 0x140ab9293: sub r8, rdi
    r8 = t244;

    // 0x140ab92a0: add rax, r8
    rax = t245;

    // 0x140ab92a3: add rdi, r11
    rdi = t246;

    // 0x140ab92a6: mov r8, rdi
    r8 = v8417;

    // 0x140ab92b3: add rdi, r8
    rdi = t247;

    // 0x140ab92ba: add rdi, rax
    rdi = v8429;

    // 0x140ab92c5: mov r8, rbx
    r8 = v8226;

    // 0x140ab92c8: sub r8, rdx
    r8 = v8460;

    // 0x140ab92d5: add rax, r8
    rax = v8470;

    // 0x140ab92dd: sub r8, rax
    r8 = v8462;

    // 0x140ab92ea: add rdi, r8
    rdi = v8492;

    // 0x140ab92f5: sub r8, rdi
    r8 = v8484;

    // 0x140ab92f8: add r8, rsi
    r8 = v8244;

    // 0x140ab92ff: add rcx, qword ptr [rbp - 0x70]
    rcx = v3010;

    // 0x140ab9303: add rcx, rdx
    rcx = v8526;

    // 0x140ab9306: add rcx, rax
    rcx = v8534;

    // 0x140ab9309: add rcx, rdi
    rcx = v8542;

    // 0x140ab930c: add rcx, r8
    rcx = v8550;

    // 0x140ab9326: pop rbp
    rbp = v2057;

    // 0x14080b69d: mov rbp, rsp
    rbp = v8597;

    // 0x14080b6a0: sub rsp, 0x6b0
    rsp = 0x7fff001fe780;

    // 0x14080b6ac: mov r15, qword ptr [r12 + 0xa8]
    r15 = v8066;

    // 0x14080b6b4: mov rdx, qword ptr [r12 + 0x198]
    rdx = v8376;

    // 0x14080b737: mov rax, r14
    rax = v8619;

    // 0x14080b74d: mov rdx, r10
    rdx = v8829;

    // 0x14080b76a: mov rcx, r10
    rcx = v8829;

    // 0x14080b784: mov rcx, r10
    rcx = v8829;

    // 0x14080b79f: mov rcx, r14
    rcx = v8619;

    // 0x14080b7b1: or rax, rcx
    rax = v8980;

    // 0x14080b7ce: or rax, rcx
    rax = v8996;

    // 0x14080b7d1: mov rcx, r10
    rcx = v8829;

    // 0x14080b7df: mov rdx, rcx
    rdx = v9021;

    // 0x14080b7e6: or rdx, rax
    rdx = v9012;

    // 0x14080b7e9: mov rcx, r10
    rcx = v8829;

    // 0x14080b7f0: mov rax, rcx
    rax = v9057;

    // 0x14080b7f3: mov r8, rcx
    r8 = v9057;

    // 0x14080b80e: or rdx, rax
    rdx = v9079;

    // 0x14080b81b: mov rsi, rdx
    rsi = v9095;

    // 0x14080b81e: mov r9, rdx
    r9 = v9095;

    // 0x14080b821: xor rsi, rax
    rsi = v9102;

    // 0x14080b828: mov rcx, rsi
    rcx = v9115;

    // 0x14080b82f: mov rdx, rsi
    rdx = v9115;

    // 0x14080b846: mov rdi, r9
    rdi = v9106;

    // 0x14080b849: mov r13, r9
    r13 = v9106;

    // 0x14080b853: xor rdi, rsi
    rdi = v9151;

    // 0x14080b85a: mov rcx, rdi
    rcx = v9175;

    // 0x14080b861: mov r9, rdi
    r9 = v9175;

    // 0x14080b876: mov rax, r11
    rax = v8764;

    // 0x14080b899: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8666;

    // 0x14080b8c5: mov rbx, rcx
    rbx = v9301;

    // 0x14080b8cf: mov rcx, r14
    rcx = v8619;

    // 0x14080b8dd: mov rcx, r10
    rcx = v8829;

    // 0x14080b8f0: mov rsi, r8
    rsi = v9066;

    // 0x14080b926: mov rsi, r13
    rsi = v9155;

    // 0x14080b929: xor rsi, rdx
    rsi = v9419;

    // 0x14080b930: mov rcx, rsi
    rcx = v9430;

    // 0x14080b937: mov r8, rsi
    r8 = v9430;

    // 0x14080b94b: mov r15, r9
    r15 = v9215;

    // 0x14080b97a: mov rsi, r13
    rsi = v9155;

    // 0x14080b97d: xor rsi, rdx
    rsi = v9518;

    // 0x14080b984: mov rcx, rsi
    rcx = v9529;

    // 0x14080b98b: mov r9, rsi
    r9 = v9529;

    // 0x14080b9b4: movups xmm0, xmmword ptr [r12 + 0xd8]
    zmm0 = 0x0;

    // 0x14080b9bd: mov rcx, qword ptr [r12]
    rcx = v8003;

    // 0x14080b9c8: mov rcx, qword ptr [r12 + 8]
    rcx = v8016;

    // 0x14080b9e9: mov rcx, qword ptr [r12 + 0x30]
    rcx = v8029;

    // 0x14080b9f5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v8042;

    // 0x14080ba01: mov rcx, qword ptr [r12 + 0x88]
    rcx = v6976;

    // 0x14080ba10: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14080ba1f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v8079;

    // 0x14080ba2e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7278;

    // 0x14080ba3d: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14080ba67: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14080ba8d: mov rcx, qword ptr [r12 + 0x158]
    rcx = v8116;

    // 0x14080baba: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8183;

    // 0x14080bae7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8703;

    // 0x14080bb00: mov rax, r14
    rax = v8619;

    // 0x14080bb11: mov rdx, r10
    rdx = v8829;

    // 0x14080bb25: mov rcx, r10
    rcx = v8829;

    // 0x14080bb46: mov rcx, r10
    rcx = v8829;

    // 0x14080bb5e: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x14080bb67: mov rcx, r8
    rcx = v9799;

    // 0x14080bb73: mov rax, rsi
    rax = v10062;

    // 0x14080bb81: mov rcx, rdx
    rcx = v10083;

    // 0x14080bb8f: or r11, rcx
    r11 = v10098;

    // 0x14080bba1: mov r10, rsi
    r10 = v10062;

    // 0x14080bbda: or r11, rax
    r11 = v10221;

    // 0x14080bbe6: mov rax, rcx
    rax = v10254;

    // 0x14080bbe9: mov rdx, rcx
    rdx = v10254;

    // 0x14080bbfd: or r11, rax
    r11 = v10260;

    // 0x14080bc57: or r11, rax
    r11 = v10409;

    // 0x14080bc60: mov rax, qword ptr [rbp - 0x30]
    rax = v8623;

    // 0x14080bc96: or r11, rcx
    r11 = v10498;

    // 0x14080bcd3: or r11, rax
    r11 = v10589;

    // 0x14080bcd6: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9786;

    // 0x14080bd00: mov rcx, rdi
    rcx = v10648;

    // 0x14080bd14: or r11, rcx
    r11 = v10665;

    // 0x14080bd33: mov rdi, rsi
    rdi = v10062;

    // 0x14080bd3e: mov rdi, rdx
    rdi = v10629;

    // 0x14080bd69: or r11, rax
    r11 = v10796;

    // 0x14080bd76: mov r10, r11
    r10 = v10812;

    // 0x14080bd79: mov r15, r11
    r15 = v10812;

    // 0x14080bd7c: xor r10, rdi
    r10 = v10819;

    // 0x14080bd83: mov rcx, r10
    rcx = v10832;

    // 0x14080bd8a: mov rax, r10
    rax = v10832;

    // 0x14080bda1: mov r14, r11
    r14 = v10812;

    // 0x14080bda4: xor r14, r10
    r14 = v10868;

    // 0x14080bdab: mov rcx, r14
    rcx = v10879;

    // 0x14080bdb2: mov r9, r14
    r9 = v10879;

    // 0x14080bdca: mov r11, r9
    r11 = v10919;

    // 0x14080bdfa: mov rdi, r15
    rdi = v10823;

    // 0x14080bdfd: xor rdi, rax
    rdi = v10960;

    // 0x14080be04: mov rcx, rdi
    rcx = v10982;

    // 0x14080be0b: mov r10, rdi
    r10 = v10982;

    // 0x14080be4e: mov rdi, r15
    rdi = v10823;

    // 0x14080be51: xor rdi, rax
    rdi = v11075;

    // 0x14080be58: mov rcx, rdi
    rcx = v11086;

    // 0x14080be5f: mov r10, rdi
    r10 = v11086;

    // 0x14080be99: mov r13, r8
    r13 = v10612;

    // 0x14080be9c: mov rax, r8
    rax = v10612;

    // 0x14080beaa: mov r10, rsi
    r10 = v10062;

    // 0x14080beb1: mov rcx, rdx
    rcx = v10629;

    // 0x14080beca: mov rdi, rsi
    rdi = v10062;

    // 0x14080bed8: mov rdi, rdx
    rdi = v10629;

    // 0x14080bf03: mov rcx, r13
    rcx = v11174;

    // 0x14080bf17: mov r9, rsi
    r9 = v10062;

    // 0x14080bf1e: mov rdi, rdx
    rdi = v10629;

    // 0x14080bf47: mov r11, rsi
    r11 = v10062;

    // 0x14080bf55: mov r12, rdx
    r12 = v10629;

    // 0x14080bf92: mov r14, qword ptr [rbp - 0x40]
    r14 = v9799;

    // 0x14080bfe9: mov rax, r14
    rax = v11558;

    // 0x14080c011: mov rax, r14
    rax = v11558;

    // 0x14080c054: mov rcx, r8
    rcx = v11875;

    // 0x14080c062: or rbx, rcx
    rbx = v11890;

    // 0x14080c0ae: or rbx, rax
    rbx = v12010;

    // 0x14080c0b1: mov rcx, r13
    rcx = v11174;

    // 0x14080c0b8: mov rax, rdx
    rax = v10629;

    // 0x14080c0c4: mov rcx, rdi
    rcx = v12059;

    // 0x14080c0c7: mov r8, rdi
    r8 = v12059;

    // 0x14080c0e2: or rbx, rcx
    rbx = v12076;

    // 0x14080c0e5: mov r12, rsi
    r12 = v10062;

    // 0x14080c0f0: mov rcx, r14
    rcx = v11558;

    // 0x14080c0f8: mov r9, rdx
    r9 = v10629;

    // 0x14080c0ff: mov rdi, rsi
    rdi = v10062;

    // 0x14080c13d: or rbx, rax
    rbx = v12218;

    // 0x14080c148: mov rax, rcx
    rax = v12251;

    // 0x14080c14b: mov r8, rcx
    r8 = v12251;

    // 0x14080c166: or rbx, rax
    rbx = v12268;

    // 0x14080c1b8: or rbx, rax
    rbx = v12399;

    // 0x14080c1cc: mov rcx, r8
    rcx = v12448;

    // 0x14080c1e7: or rbx, rcx
    rbx = v12463;

    // 0x14080c21e: mov rcx, rbx
    rcx = v12479;

    // 0x14080c22e: or rcx, rax
    rcx = v12583;

    // 0x14080c23b: mov r8, rcx
    r8 = v12601;

    // 0x14080c23e: mov rbx, rcx
    rbx = v12601;

    // 0x14080c241: xor r8, r9
    r8 = v12608;

    // 0x14080c248: mov rcx, r8
    rcx = v12621;

    // 0x14080c24f: mov rax, r8
    rax = v12621;

    // 0x14080c266: mov r15, rbx
    r15 = v12612;

    // 0x14080c269: xor r15, r8
    r15 = v12657;

    // 0x14080c270: mov rcx, r15
    rcx = v12668;

    // 0x14080c277: mov rsi, r15
    rsi = v12668;

    // 0x14080c2bb: mov r8, rbx
    r8 = v12612;

    // 0x14080c2be: xor r8, rax
    r8 = v12749;

    // 0x14080c2c5: mov rcx, r8
    rcx = v12771;

    // 0x14080c2cc: mov r9, r8
    r9 = v12771;

    // 0x14080c309: mov r8, rbx
    r8 = v12612;

    // 0x14080c30c: xor r8, rax
    r8 = v12855;

    // 0x14080c313: mov rcx, r8
    rcx = v12866;

    // 0x14080c31a: mov r9, r8
    r9 = v12866;

    // 0x14080c349: mov rcx, r14
    rcx = v11558;

    // 0x14080c38a: mov rcx, r14
    rcx = v11558;

    // 0x14080c3c0: mov rdi, r13
    rdi = v11174;

    // 0x14080c3f8: mov rcx, rdx
    rcx = v10629;

    // 0x14080c40a: mov r8, rcx
    r8 = v13206;

    // 0x14080c42d: mov rdi, rdx
    rdi = v10629;

    // 0x14080c4ab: mov r12, qword ptr [rbp - 0xd8]
    r12 = v8619;

    // 0x14080c4b8: mov r8, qword ptr [rbp - 0x178]
    r8 = v9881;

    // 0x14080c4ca: mov rcx, rsi
    rcx = v13507;

    // 0x14080c4d8: or r10, rcx
    r10 = v13522;

    // 0x14080c4e8: mov rbx, r8
    rbx = v13488;

    // 0x14080c518: or r10, rax
    r10 = v13637;

    // 0x14080c545: or r10, rsi
    r10 = v13686;

    // 0x14080c57b: or r10, rax
    r10 = v13773;

    // 0x14080c590: mov rcx, rsi
    rcx = v13824;

    // 0x14080c5ab: or r10, rcx
    r10 = v13839;

    // 0x14080c5c9: mov rdx, r12
    rdx = v13884;

    // 0x14080c5f1: or r10, rax
    r10 = v13966;

    // 0x14080c5fe: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10690;

    // 0x14080c623: or r10, rcx
    r10 = v14019;

    // 0x14080c64a: mov rcx, r10
    rcx = v14035;

    // 0x14080c65a: or rcx, rax
    rcx = v14099;

    // 0x14080c667: mov rdx, rcx
    rdx = v14117;

    // 0x14080c66a: mov rdi, rcx
    rdi = v14117;

    // 0x14080c66d: xor rdx, rax
    rdx = v14124;

    // 0x14080c674: mov rcx, rdx
    rcx = v14137;

    // 0x14080c67b: mov rsi, rdx
    rsi = v14137;

    // 0x14080c688: mov r10, rsi
    r10 = v14166;

    // 0x14080c695: mov rsi, rdi
    rsi = v14128;

    // 0x14080c698: mov rbx, rdi
    rbx = v14128;

    // 0x14080c69b: xor rsi, rdx
    rsi = v14175;

    // 0x14080c6a2: mov rcx, rsi
    rcx = v14188;

    // 0x14080c6a9: mov rdi, rsi
    rdi = v14188;

    // 0x14080c6e5: mov rdx, rbx
    rdx = v14179;

    // 0x14080c6e8: mov r13, rbx
    r13 = v14179;

    // 0x14080c6f2: xor rdx, rax
    rdx = v14267;

    // 0x14080c6f9: mov rcx, rdx
    rcx = v14291;

    // 0x14080c700: mov rsi, rdx
    rsi = v14291;

    // 0x14080c73f: mov rdx, r13
    rdx = v14271;

    // 0x14080c742: xor rdx, rax
    rdx = v14377;

    // 0x14080c749: mov rcx, rdx
    rcx = v14388;

    // 0x14080c750: mov rsi, rdx
    rsi = v14388;

    // 0x14080c79d: mov r13, qword ptr [rbp - 0xf0]
    r13 = v8783;

    // 0x14080c7a4: imul r13, rax
    r13 = v14504;

    // 0x14080c7a8: mov rcx, rax
    rcx = v14497;

    // 0x14080c7af: mov r11, qword ptr [rbp - 0x78]
    r11 = v8764;

    // 0x14080c7ba: mov rax, qword ptr [rbp - 8]
    rax = v8724;

    // 0x14080c7d2: imul rax, rcx
    rax = v14553;

    // 0x14080c7d6: mov r10, qword ptr [rbp - 0x80]
    r10 = v9268;

    // 0x14080c7e4: mov r12, qword ptr [rbp - 0x18]
    r12 = v9760;

    // 0x14080c7e8: mov rcx, r12
    rcx = v14583;

    // 0x14080c7f6: mov rdx, r12
    rdx = v14583;

    // 0x14080c806: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v9747;

    // 0x14080c80d: mov rdx, rbx
    rdx = v14639;

    // 0x14080c827: mov rsi, r12
    rsi = v14583;

    // 0x14080c840: mov r14, r12
    r14 = v14583;

    // 0x14080c847: or r14, rcx
    r14 = v14718;

    // 0x14080c84a: mov rcx, r12
    rcx = v14583;

    // 0x14080c869: or r14, rcx
    r14 = v14761;

    // 0x14080c86c: mov rcx, rbx
    rcx = v14639;

    // 0x14080c881: or r14, rcx
    r14 = v14804;

    // 0x14080c884: mov rdx, r12
    rdx = v14583;

    // 0x14080c88b: mov rcx, rdx
    rcx = v14827;

    // 0x14080c88e: mov r9, rdx
    r9 = v14827;

    // 0x14080c89f: or r14, rcx
    r14 = v14849;

    // 0x14080c8ac: mov rdi, r14
    rdi = v14863;

    // 0x14080c8af: xor rdi, rsi
    rdi = v14870;

    // 0x14080c8b6: mov rcx, rdi
    rcx = v14881;

    // 0x14080c8bd: mov rdx, rdi
    rdx = v14881;

    // 0x14080c8d4: mov rdi, r14
    rdi = v14863;

    // 0x14080c8d7: mov r15, r14
    r15 = v14863;

    // 0x14080c8da: xor rdi, r8
    rdi = v14917;

    // 0x14080c8e1: mov rcx, rdi
    rcx = v14930;

    // 0x14080c8e8: mov r14, rdi
    r14 = v14930;

    // 0x14080c8f9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8662;

    // 0x14080c92e: mov rcx, r12
    rcx = v14583;

    // 0x14080c93d: mov rcx, r9
    rcx = v14836;

    // 0x14080c971: mov r9, rsi
    r9 = v15104;

    // 0x14080c98c: mov rsi, r15
    rsi = v14921;

    // 0x14080c98f: xor rsi, rdx
    rsi = v15119;

    // 0x14080c996: mov rcx, rsi
    rcx = v15141;

    // 0x14080c99d: mov r8, rsi
    r8 = v15141;

    // 0x14080c9a4: shr r8, cl
    r8 = v15156;

    // 0x14080c9d0: mov rsi, rcx
    rsi = v15218;

    // 0x14080c9e4: mov rax, r15
    rax = v14921;

    // 0x14080c9e7: xor rax, r8
    rax = v15233;

    // 0x14080c9ee: mov rcx, rax
    rcx = v15244;

    // 0x14080c9f5: mov rdx, rax
    rdx = v15244;

    // 0x14080ca02: or rsi, r9
    rsi = v15106;

    // 0x14080ca05: mov rdi, rsi
    rdi = v15280;

    // 0x14080ca28: mov rdx, rcx
    rdx = v15328;

    // 0x14080ca32: mov rcx, rbx
    rcx = v14639;

    // 0x14080ca40: mov rax, rbx
    rax = v14639;

    // 0x14080ca43: mov r11, rbx
    r11 = v14639;

    // 0x14080ca65: mov rax, r12
    rax = v14583;

    // 0x14080ca99: mov r9, rsi
    r9 = v15496;

    // 0x14080ca9c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9643;

    // 0x14080caa3: mov rcx, r8
    rcx = v15505;

    // 0x14080cabb: mov rcx, r12
    rcx = v15524;

    // 0x14080cacf: mov rsi, rcx
    rsi = v15535;

    // 0x14080cad2: mov rcx, r10
    rcx = v15543;

    // 0x14080cad9: or r9, rcx
    r9 = v15560;

    // 0x14080cadc: pshufd xmm1, xmm1, 0xee
    zmm1 = 0x0;

    // 0x14080cae1: or rdi, rdx
    rdi = v15330;

    // 0x14080cae4: mov r15, rdi
    r15 = v15576;

    // 0x14080caec: mov rcx, r14
    rcx = v15585;

    // 0x14080cb0a: mov rdx, r14
    rdx = v15585;

    // 0x14080cb15: mov rdx, r12
    rdx = v15524;

    // 0x14080cb3f: or r9, rax
    r9 = v15699;

    // 0x14080cb64: mov rdx, rsi
    rdx = v15756;

    // 0x14080cb78: or r9, rdx
    r9 = v15773;

    // 0x14080cbc2: or r9, rax
    r9 = v15887;

    // 0x14080cbc5: mov rsi, r11
    rsi = v15365;

    // 0x14080cbcd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v15091;

    // 0x14080cbde: mov rcx, r10
    rcx = v15942;

    // 0x14080cbe1: mov r11, r10
    r11 = v15942;

    // 0x14080cbfc: or r9, rcx
    r9 = v15959;

    // 0x14080cc06: mov rcx, rsi
    rcx = v15910;

    // 0x14080cc4b: or r9, rax
    r9 = v16088;

    // 0x14080cc4e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9630;

    // 0x14080cc52: mov rcx, rsi
    rcx = v16111;

    // 0x14080cc5e: mov r10, r14
    r10 = v15585;

    // 0x14080cc76: mov r11, r10
    r11 = v16139;

    // 0x14080cc79: mov r10, rbx
    r10 = v16147;

    // 0x14080cc8d: or r9, r10
    r9 = v16164;

    // 0x14080cc9e: mov r10, r14
    r10 = v15585;

    // 0x14080cca1: mov r13, r14
    r13 = v15585;

    // 0x14080cccc: or r9, rax
    r9 = v16259;

    // 0x14080ccd9: mov r10, r9
    r10 = v16275;

    // 0x14080ccdc: xor r10, rax
    r10 = v16282;

    // 0x14080cce3: mov rcx, r10
    rcx = v16293;

    // 0x14080ccea: mov rdi, r10
    rdi = v16293;

    // 0x14080cd01: mov r10, r9
    r10 = v16275;

    // 0x14080cd04: xor r10, rbx
    r10 = v16329;

    // 0x14080cd0b: mov rcx, r10
    rcx = v16340;

    // 0x14080cd12: mov r11, r10
    r11 = v16340;

    // 0x14080cd3c: mov rbx, rcx
    rbx = v16408;

    // 0x14080cd57: mov r10, r9
    r10 = v16275;

    // 0x14080cd5a: xor r10, rax
    r10 = v16423;

    // 0x14080cd61: mov rcx, r10
    rcx = v16445;

    // 0x14080cd68: mov r11, r10
    r11 = v16445;

    // 0x14080cd79: or r15, rbx
    r15 = v16410;

    // 0x14080cda2: mov r11, r9
    r11 = v16275;

    // 0x14080cda5: xor r11, r10
    r11 = v16529;

    // 0x14080cdac: mov rcx, r11
    rcx = v16540;

    // 0x14080cdb3: mov rbx, r11
    rbx = v16540;

    // 0x14080cddc: or rcx, rax
    rcx = v16527;

    // 0x14080cde6: or r15, rcx
    r15 = v16601;

    // 0x14080ce2b: mov r15, qword ptr [rbp - 0xa8]
    r15 = v9643;

    // 0x14080ce45: mov r9, rsi
    r9 = v16791;

    // 0x14080ce52: mov r10, rcx
    r10 = v16808;

    // 0x14080ceb7: mov rcx, r15
    rcx = v16762;

    // 0x14080cebe: mov rax, r12
    rax = v15524;

    // 0x14080cecc: mov r11, rdx
    r11 = v16999;

    // 0x14080cee4: mov rcx, r13
    rcx = v16214;

    // 0x14080ceef: mov rsi, r15
    rsi = v16762;

    // 0x14080cef6: mov rdx, r13
    rdx = v16214;

    // 0x14080cef9: mov r8, r13
    r8 = v16214;

    // 0x14080cf00: mov r10, r12
    r10 = v15524;

    // 0x14080cf35: mov r9, qword ptr [rbp - 0x68]
    r9 = v9630;

    // 0x14080cf39: mov rsi, r9
    rsi = v17181;

    // 0x14080cf40: mov rax, r13
    rax = v16214;

    // 0x14080cf51: mov r11, r10
    r11 = v17209;

    // 0x14080cf6d: mov rsi, r9
    rsi = v17181;

    // 0x14080cf70: mov rdi, r9
    rdi = v17181;

    // 0x14080cf77: mov r10, r13
    r10 = v16214;

    // 0x14080cfaf: mov rsi, r15
    rsi = v16762;

    // 0x14080cfc3: mov rsi, r12
    rsi = v15524;

    // 0x14080cfe1: mov r10, rsi
    r10 = v17429;

    // 0x14080cff6: or r14, r11
    r14 = v17449;

    // 0x14080cff9: mov rsi, r12
    rsi = v15524;

    // 0x14080d02b: or r14, rax
    r14 = v17519;

    // 0x14080d03c: mov r13, qword ptr [rbp - 0x58]
    r13 = v15091;

    // 0x14080d06d: or r14, r11
    r14 = v17590;

    // 0x14080d0a1: or r14, rax
    r14 = v17669;

    // 0x14080d0a4: mov r10, rdi
    r10 = v17266;

    // 0x14080d0a7: mov rax, rdi
    rax = v17266;

    // 0x14080d0b3: mov rax, rsi
    rax = v17722;

    // 0x14080d0ce: or r14, rax
    r14 = v17737;

    // 0x14080d0d6: mov rax, r10
    rax = v17703;

    // 0x14080d10b: or r14, rax
    r14 = v17850;

    // 0x14080d10e: mov rcx, r15
    rcx = v16762;

    // 0x14080d11a: mov rdx, r12
    rdx = v15524;

    // 0x14080d130: mov rsi, rdx
    rsi = v17899;

    // 0x14080d133: mov rdx, r10
    rdx = v17907;

    // 0x14080d147: or r14, rdx
    r14 = v17924;

    // 0x14080d158: mov rdx, r8
    rdx = v17074;

    // 0x14080d176: mov rcx, r14
    rcx = v17940;

    // 0x14080d186: or rcx, rax
    rcx = v18017;

    // 0x14080d193: mov rdx, rcx
    rdx = v18035;

    // 0x14080d196: mov rbx, rcx
    rbx = v18035;

    // 0x14080d199: xor rdx, rax
    rdx = v18042;

    // 0x14080d1a0: mov rcx, rdx
    rcx = v18055;

    // 0x14080d1a7: mov rsi, rdx
    rsi = v18055;

    // 0x14080d1b4: mov r11, rsi
    r11 = v18084;

    // 0x14080d1c1: mov rsi, rbx
    rsi = v18046;

    // 0x14080d1c4: xor rsi, rdx
    rsi = v18093;

    // 0x14080d1cb: mov rcx, rsi
    rcx = v18104;

    // 0x14080d1d2: mov r10, rsi
    r10 = v18104;

    // 0x14080d214: mov rdx, rbx
    rdx = v18046;

    // 0x14080d217: xor rdx, rax
    rdx = v18185;

    // 0x14080d21e: mov rcx, rdx
    rcx = v18207;

    // 0x14080d225: mov rsi, rdx
    rsi = v18207;

    // 0x14080d260: mov rdx, rbx
    rdx = v18046;

    // 0x14080d263: xor rdx, rax
    rdx = v18295;

    // 0x14080d26a: mov rcx, rdx
    rcx = v18306;

    // 0x14080d271: mov rsi, rdx
    rsi = v18306;

    // 0x14080d2ed: mov r11, qword ptr [rbp - 0xd0]
    r11 = v9747;

    // 0x14080d379: mov rsi, r8
    rsi = v17074;

    // 0x14080d3c2: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9630;

    // 0x14080d3c6: mov rax, rbx
    rax = v18865;

    // 0x14080d3cd: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v15589;

    // 0x14080d3f2: mov rax, rdx
    rax = v18876;

    // 0x14080d3f9: mov rdx, rax
    rdx = v18934;

    // 0x14080d3fc: mov rax, rbx
    rax = v18865;

    // 0x14080d3ff: mov r15, rbx
    r15 = v18865;

    // 0x14080d44e: or rcx, r8
    rcx = v19079;

    // 0x14080d482: or rcx, rax
    rcx = v19152;

    // 0x14080d491: mov rax, rsi
    rax = v19192;

    // 0x14080d4ac: or rcx, rax
    rcx = v19207;

    // 0x14080d4ed: or rcx, rax
    rcx = v19320;

    // 0x14080d532: or rcx, rsi
    rcx = v19409;

    // 0x14080d551: mov rsi, rdx
    rsi = v19473;

    // 0x14080d56c: or rcx, rsi
    rcx = v19494;

    // 0x14080d56f: mov r12, qword ptr [rbp - 0x70]
    r12 = v17074;

    // 0x14080d57d: mov rdx, r9
    rdx = v19540;

    // 0x14080d598: or rcx, rdx
    rcx = v19555;

    // 0x14080d5b6: mov rax, rdx
    rax = v19626;

    // 0x14080d5b9: mov r10, rdx
    r10 = v19626;

    // 0x14080d5d4: or rcx, rax
    rcx = v19643;

    // 0x14080d5e1: mov rsi, rcx
    rsi = v19659;

    // 0x14080d5e4: mov r14, rcx
    r14 = v19659;

    // 0x14080d5e7: xor rsi, rdx
    rsi = v19666;

    // 0x14080d5ee: mov rcx, rsi
    rcx = v19679;

    // 0x14080d5f5: mov rax, rsi
    rax = v19679;

    // 0x14080d609: mov r8, r14
    r8 = v19670;

    // 0x14080d60c: mov r15, r14
    r15 = v19670;

    // 0x14080d60f: xor r8, rdi
    r8 = v19708;

    // 0x14080d616: mov rcx, r8
    rcx = v19721;

    // 0x14080d61d: mov r14, r8
    r14 = v19721;

    // 0x14080d638: mov r8, r14
    r8 = v19768;

    // 0x14080d64d: mov rdi, rdx
    rdi = v19798;

    // 0x14080d661: mov r14, r15
    r14 = v19712;

    // 0x14080d66b: mov rdx, r15
    rdx = v19712;

    // 0x14080d66e: xor rdx, rax
    rdx = v19813;

    // 0x14080d675: mov rcx, rdx
    rcx = v19837;

    // 0x14080d67c: mov rsi, rdx
    rsi = v19837;

    // 0x14080d690: mov r15, r8
    r15 = v19779;

    // 0x14080d6ac: mov r8, rcx
    r8 = v19914;

    // 0x14080d6c0: mov rdx, r14
    rdx = v19815;

    // 0x14080d6c3: xor rdx, rax
    rdx = v19929;

    // 0x14080d6ca: mov rcx, rdx
    rcx = v19940;

    // 0x14080d6d1: mov rsi, rdx
    rsi = v19940;

    // 0x14080d701: mov rcx, qword ptr [rbp - 0x60]
    rcx = v16619;

    // 0x14080d705: or rcx, rdi
    rcx = v19800;

    // 0x14080d708: or r8, rax
    r8 = v19999;

    // 0x14080d70f: or rcx, r8
    rcx = v20021;

    // 0x14080d712: or rcx, qword ptr [rbp - 0x138]
    rcx = v18172;

    // 0x14080d719: mov rax, qword ptr [rbp - 0x48]
    rax = v18282;

    // 0x14080d71d: or rax, qword ptr [rbp - 0x3a8]
    rax = v18370;

    // 0x14080d728: or rcx, rax
    rcx = v20055;

    // 0x14080d72f: mov rax, rcx
    rax = v20073;

    // 0x14080d732: or rax, qword ptr [rbp - 0x50]
    rax = v14497;

    // 0x14080d736: mov rdx, qword ptr [rbp - 0x168]
    rdx = v15002;

    // 0x14080d73d: mov rcx, qword ptr [rbp - 8]
    rcx = v8724;

    // 0x14080d744: imul rax, rcx
    rax = v20104;

    // 0x14080d74f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14982;

    // 0x14080d765: add rcx, rdx
    rcx = v20142;

    // 0x14080d786: mov rax, qword ptr [rbp - 0x190]
    rax = v15460;

    // 0x14080d790: mov rcx, qword ptr [rbp - 0x108]
    rcx = v14827;

    // 0x14080d7af: mov rax, qword ptr [rbp - 0x130]
    rax = v15367;

    // 0x14080d7ba: or rcx, rax
    rcx = v20249;

    // 0x14080d7bd: mov rax, qword ptr [rbp - 0x198]
    rax = v14614;

    // 0x14080d7d5: or rcx, rax
    rcx = v20265;

    // 0x14080d7d8: mov r11, qword ptr [rbp - 0x40]
    r11 = v14587;

    // 0x14080d7e0: or r11, rcx
    r11 = v20281;

    // 0x14080d7e3: mov rax, qword ptr [rbp - 0x170]
    rax = v15023;

    // 0x14080d7f5: mov rdx, rbx
    rdx = v19562;

    // 0x14080d7fb: or r11, rax
    r11 = v20317;

    // 0x14080d808: mov rbx, r11
    rbx = v20333;

    // 0x14080d80b: xor rbx, rax
    rbx = v20340;

    // 0x14080d819: mov rcx, rbx
    rcx = v20351;

    // 0x14080d838: mov rbx, r11
    rbx = v20333;

    // 0x14080d83b: xor rbx, rax
    rbx = v20400;

    // 0x14080d849: mov rcx, rbx
    rcx = v20411;

    // 0x14080d868: mov rbx, r11
    rbx = v20333;

    // 0x14080d86b: xor rbx, rax
    rbx = v20460;

    // 0x14080d879: mov rcx, rbx
    rcx = v20471;

    // 0x14080d898: xor r11, rax
    r11 = v20520;

    // 0x14080d8a6: mov rcx, r11
    rcx = v20529;

    // 0x14080d8bb: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9760;

    // 0x14080d8c2: mov rax, qword ptr [rbp - 0x208]
    rax = v14786;

    // 0x14080d8da: mov rax, qword ptr [rbp - 0xa0]
    rax = v14743;

    // 0x14080d8ef: mov rax, qword ptr [rbp - 0x200]
    rax = v15345;

    // 0x14080d903: add rbx, qword ptr [rbp - 0x290]
    rbx = v17449;

    // 0x14080d917: add rbx, qword ptr [rbp - 0x278]
    rbx = v17519;

    // 0x14080d925: mov rdi, rsi
    rdi = v20272;

    // 0x14080d928: or rbx, r9
    rbx = v20689;

    // 0x14080d92b: mov rax, r10
    rax = v19630;

    // 0x14080d93f: or rbx, rax
    rbx = v20714;

    // 0x14080d942: mov rax, qword ptr [rbp - 0x378]
    rax = v19192;

    // 0x14080d95a: or rbx, rax
    rbx = v20739;

    // 0x14080d95d: mov rax, qword ptr [rbp - 0xd8]
    rax = v19307;

    // 0x14080d975: or rbx, rax
    rbx = v20764;

    // 0x14080d978: mov rax, qword ptr [rbp - 0x1d8]
    rax = v17722;

    // 0x14080d986: or rbx, rax
    rbx = v20789;

    // 0x14080d989: mov rax, qword ptr [rbp - 0xe8]
    rax = v17837;

    // 0x14080d994: mov r14, r12
    r14 = v19650;

    // 0x14080d99a: or rbx, rax
    rbx = v20812;

    // 0x14080d9a7: mov r15, rbx
    r15 = v20828;

    // 0x14080d9aa: xor r15, rax
    r15 = v20835;

    // 0x14080d9b8: mov rcx, r15
    rcx = v20846;

    // 0x14080d9d7: mov r15, rbx
    r15 = v20828;

    // 0x14080d9da: xor r15, rax
    r15 = v20895;

    // 0x14080d9e8: mov rcx, r15
    rcx = v20906;

    // 0x14080da07: mov r15, rbx
    r15 = v20828;

    // 0x14080da0a: xor r15, rax
    r15 = v20955;

    // 0x14080da18: mov rcx, r15
    rcx = v20966;

    // 0x14080da37: xor rbx, rax
    rbx = v21015;

    // 0x14080da3e: mov rcx, rbx
    rcx = v21024;

    // 0x14080da45: mov rax, rbx
    rax = v21024;

    // 0x14080da56: mov rax, qword ptr [rbp - 0x388]
    rax = v16075;

    // 0x14080da70: mov r15, qword ptr [rbp - 0x180]
    r15 = v15756;

    // 0x14080da82: mov rax, qword ptr [rbp - 0x3e8]
    rax = v15874;

    // 0x14080daa5: mov rcx, qword ptr [rbp - 0x380]
    rcx = v17907;

    // 0x14080dab4: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v18004;

    // 0x14080dac9: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v16147;

    // 0x14080dad8: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v16246;

    // 0x14080daff: or rax, rcx
    rax = v21259;

    // 0x14080db17: or rax, rcx
    rax = v21286;

    // 0x14080db1d: add rax, qword ptr [rbp - 0x270]
    rax = v17590;

    // 0x14080db27: add rax, qword ptr [rbp - 0x268]
    rax = v17669;

    // 0x14080db31: add rax, qword ptr [rbp - 0x4c8]
    rax = v19409;

    // 0x14080db3b: add rax, qword ptr [rbp - 0x4c0]
    rax = v19494;

    // 0x14080db42: mov rcx, qword ptr [rbp - 0x148]
    rcx = v16791;

    // 0x14080db50: or rax, rcx
    rax = v21369;

    // 0x14080db53: mov rcx, qword ptr [rbp - 0x3c8]
    rcx = v16915;

    // 0x14080db61: or rax, rcx
    rax = v21392;

    // 0x14080db6e: mov r11, rax
    r11 = v21406;

    // 0x14080db71: xor r11, rcx
    r11 = v21413;

    // 0x14080db7f: mov rcx, r11
    rcx = v21424;

    // 0x14080db97: mov r10, rax
    r10 = v21406;

    // 0x14080db9a: xor r10, rcx
    r10 = v21462;

    // 0x14080dba8: mov rcx, r10
    rcx = v21473;

    // 0x14080dbc0: mov r12, rax
    r12 = v21406;

    // 0x14080dbc3: xor r12, rcx
    r12 = v21511;

    // 0x14080dbca: mov rcx, r12
    rcx = v21522;

    // 0x14080dbd1: mov r14, r12
    r14 = v21522;

    // 0x14080dbe5: xor rax, rcx
    rax = v21551;

    // 0x14080dbec: mov rcx, rax
    rcx = v21560;

    // 0x14080dbf3: mov r8, rax
    r8 = v21560;

    // 0x14080dc07: mov rdx, qword ptr [rbp - 0x38]
    rdx = v20154;

    // 0x14080dc19: mov r9, qword ptr [rbp - 0x30]
    r9 = v8623;

    // 0x14080dc20: mov r15, qword ptr [rbp - 0xb0]
    r15 = v8621;

    // 0x14080dc27: mov rcx, r15
    rcx = v21623;

    // 0x14080dc55: mov rcx, qword ptr [rbp - 8]
    rcx = v8724;

    // 0x14080dc7f: lea rsi, [rdi + rcx]
    rsi = v21668;

    // 0x14080dc93: imul rcx, qword ptr [rbp - 0x50]
    rcx = v21731;

    // 0x14080dc98: mov r13, qword ptr [rbp - 0x10]
    r13 = v8666;

    // 0x14080dcca: sub rdx, r13
    rdx = v21792;

    // 0x14080dcdd: add rdi, qword ptr [rbp - 8]
    rdi = v21818;

    // 0x14080dce4: add rdi, r13
    rdi = v21834;

    // 0x14080dce7: mov r13, qword ptr [rbp - 0xd0]
    r13 = v20190;

    // 0x14080dcf2: add rdi, rsi
    rdi = v21842;

    // 0x14080dd2b: mov rcx, qword ptr [rbp - 0x168]
    rcx = v20382;

    // 0x14080dd47: mov rsi, qword ptr [rbp - 0x4b0]
    rsi = v20442;

    // 0x14080dd66: mov rdx, rcx
    rdx = v21964;

    // 0x14080dd76: mov rdx, qword ptr [rbp - 0x4a0]
    rdx = v20502;

    // 0x14080dd95: mov rdi, rdx
    rdi = v21997;

    // 0x14080dda5: or rdx, rcx
    rdx = v21975;

    // 0x14080dda8: mov rcx, qword ptr [rbp - 0x490]
    rcx = v20560;

    // 0x14080ddc7: mov rsi, rcx
    rsi = v22037;

    // 0x14080ddd7: or rcx, rdx
    rcx = v22015;

    // 0x14080ddda: mov rdx, qword ptr [rbp - 0x480]
    rdx = v20877;

    // 0x14080ddf6: mov rdi, qword ptr [rbp - 0x470]
    rdi = v20937;

    // 0x14080de15: mov rsi, rdx
    rsi = v22092;

    // 0x14080de25: or rdx, rcx
    rdx = v22055;

    // 0x14080de28: mov rcx, qword ptr [rbp - 0x460]
    rcx = v20997;

    // 0x14080de47: mov rsi, rcx
    rsi = v22132;

    // 0x14080de57: mov rsi, qword ptr [rbp - 0x458]
    rsi = v21046;

    // 0x14080de7f: or rbx, rcx
    rbx = v22143;

    // 0x14080de82: or rbx, rdx
    rbx = v22110;

    // 0x14080def4: mov r14, qword ptr [rbp - 0x38]
    r14 = v21647;

    // 0x14080df31: mov rdi, qword ptr [rbp - 0x188]
    rdi = v15543;

    // 0x14080df4c: mov rax, qword ptr [rbp - 0x3f8]
    rax = v15686;

    // 0x14080dfb1: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v17209;

    // 0x14080dfbc: or rax, rcx
    rax = v22517;

    // 0x14080dfcc: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v17337;

    // 0x14080dfd7: or rax, rcx
    rax = v22542;

    // 0x14080dfda: mov rcx, qword ptr [rbp - 0x390]
    rcx = v16999;

    // 0x14080dff2: or rax, rcx
    rax = v22558;

    // 0x14080e002: mov rcx, qword ptr [rbp - 0x78]
    rcx = v17145;

    // 0x14080e00a: or rax, rcx
    rax = v22592;

    // 0x14080e00d: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v18886;

    // 0x14080e025: or rax, rcx
    rax = v22608;

    // 0x14080e035: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v19007;

    // 0x14080e040: or rax, rcx
    rax = v22642;

    // 0x14080e043: mov rcx, qword ptr [rbp - 0x398]
    rcx = v19066;

    // 0x14080e05b: or rax, rcx
    rax = v22658;

    // 0x14080e06b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v19139;

    // 0x14080e073: or rax, rcx
    rax = v22692;

    // 0x14080e080: mov r11, rax
    r11 = v22699;

    // 0x14080e083: xor r11, r8
    r11 = v22706;

    // 0x14080e08a: mov rcx, r11
    rcx = v22717;

    // 0x14080e091: mov rdx, r11
    rdx = v22717;

    // 0x14080e0a5: mov r10, rax
    r10 = v22699;

    // 0x14080e0a8: xor r10, rdi
    r10 = v22746;

    // 0x14080e0af: mov rcx, r10
    rcx = v22757;

    // 0x14080e0b6: mov r12, r10
    r12 = v22757;

    // 0x14080e0de: or r8, rbx
    r8 = v22188;

    // 0x14080e0eb: mov r10, rax
    r10 = v22699;

    // 0x14080e0ee: xor r10, rdi
    r10 = v22831;

    // 0x14080e0f5: mov rcx, r10
    rcx = v22842;

    // 0x14080e0fc: mov r11, r10
    r11 = v22842;

    // 0x14080e127: xor rax, r10
    rax = v22898;

    // 0x14080e12e: mov rcx, rax
    rcx = v22907;

    // 0x14080e135: mov r11, rax
    r11 = v22907;

    // 0x14080e156: or rax, rdi
    rax = v22891;

    // 0x14080e159: or rax, r8
    rax = v22824;

    // 0x14080e15c: or rax, r9
    rax = v22230;

    // 0x14080e161: or rax, r15
    rax = v22259;

    // 0x14080e169: mov rdi, qword ptr [rbp - 0x50]
    rdi = v14497;

    // 0x14080e16f: imul rsi, qword ptr [rbp - 0x10]
    rsi = v21915;

    // 0x14080e17e: mov r8, qword ptr [rbp - 0x30]
    r8 = v8623;

    // 0x14080e1b1: sub rax, rdx
    rax = v23031;

    // 0x14080e1c4: mov r9, rsi
    r9 = v23094;

    // 0x14080e1c7: add rdx, rcx
    rdx = v23056;

    // 0x14080e1fb: imul rsi, rdi
    rsi = v23151;

    // 0x14080e236: mov rdi, rcx
    rdi = v23216;

    // 0x14080e247: mov r8, qword ptr [rbp - 0x1f8]
    r8 = v14921;

    // 0x14080e24e: xor r8, rsi
    r8 = v23230;

    // 0x14080e255: mov rcx, r8
    rcx = v23241;

    // 0x14080e25c: mov rax, r8
    rax = v23241;

    // 0x14080e266: add rdi, rdx
    rdi = v23224;

    // 0x14080e288: mov rdi, qword ptr [rbp - 0x2a8]
    rdi = v16275;

    // 0x14080e28f: xor rdi, rsi
    rdi = v23307;

    // 0x14080e296: mov rcx, rdi
    rcx = v23318;

    // 0x14080e29d: mov rdx, rdi
    rdx = v23318;

    // 0x14080e2b8: mov r8, qword ptr [rbp - 0x298]
    r8 = v18046;

    // 0x14080e2bf: xor r8, rdi
    r8 = v23358;

    // 0x14080e2c6: mov rcx, r8
    rcx = v23369;

    // 0x14080e2cd: mov rsi, r8
    rsi = v23369;

    // 0x14080e2f6: mov r8, qword ptr [rbp - 0x260]
    r8 = v19712;

    // 0x14080e2fd: xor r8, rdi
    r8 = v23423;

    // 0x14080e304: mov rcx, r8
    rcx = v23434;

    // 0x14080e30b: mov r11, r8
    r11 = v23434;

    // 0x14080e335: mov rbx, r11
    rbx = v23509;

    // 0x14080e346: mov r11, qword ptr [rbp - 0x178]
    r11 = v9881;

    // 0x14080e34d: mov rsi, r11
    rsi = v23532;

    // 0x14080e350: xor rsi, rdx
    rsi = v23530;

    // 0x14080e357: mov rcx, rsi
    rcx = v23543;

    // 0x14080e35e: mov rax, rsi
    rax = v23543;

    // 0x14080e375: mov rdi, r11
    rdi = v23532;

    // 0x14080e378: xor rdi, rsi
    rdi = v23579;

    // 0x14080e37f: mov rcx, rdi
    rcx = v23590;

    // 0x14080e386: mov r8, rdi
    r8 = v23590;

    // 0x14080e3cc: mov r8, rdx
    r8 = v23694;

    // 0x14080e3e0: mov rsi, r11
    rsi = v23532;

    // 0x14080e3e3: xor rsi, rdx
    rsi = v23709;

    // 0x14080e3ea: mov rcx, rsi
    rcx = v23720;

    // 0x14080e3f1: mov rdi, rsi
    rdi = v23720;

    // 0x14080e425: mov rdi, r11
    rdi = v23532;

    // 0x14080e428: xor rdi, rdx
    rdi = v23783;

    // 0x14080e42f: mov rcx, rdi
    rcx = v23794;

    // 0x14080e436: mov rsi, rdi
    rsi = v23794;

    // 0x14080e471: mov r9, qword ptr [rbp - 0x90]
    r9 = v9106;

    // 0x14080e478: xor r9, rcx
    r9 = v23876;

    // 0x14080e486: mov rcx, r9
    rcx = v23887;

    // 0x14080e491: shr r9, cl
    r9 = 0x6750d26;

    // 0x14080e49e: mov r15, qword ptr [rbp - 0xc0]
    r15 = v10823;

    // 0x14080e4a5: xor r15, rcx
    r15 = v23925;

    // 0x14080e4b3: mov rcx, r15
    rcx = v23936;

    // 0x14080e4be: shr r15, cl
    r15 = 0x4c766c1;

    // 0x14080e4cb: mov r11, qword ptr [rbp - 0xb8]
    r11 = v12612;

    // 0x14080e4d2: xor r11, rcx
    r11 = v23974;

    // 0x14080e4e0: mov rcx, r11
    rcx = v23985;

    // 0x14080e4eb: shr r11, cl
    r11 = 0x973c67c;

    // 0x14080e4ee: movzx ebx, al
    rbx = 0x0;

    // 0x14080e4fb: mov r14, qword ptr [rbp - 0x88]
    r14 = v14179;

    // 0x14080e502: xor r14, rcx
    r14 = v24025;

    // 0x14080e510: mov rcx, r14
    rcx = v24036;

    // 0x14080e51b: shr r14, cl
    r14 = 0x19c15f6;

    // 0x14080e528: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v9669;

    // 0x14080e52f: mov r13, rsi
    r13 = v24076;

    // 0x14080e532: xor r13, rcx
    r13 = t248;

    // 0x14080e535: imul r13, rcx
    r13 = t249;

    // 0x14080e539: mov rcx, r13
    rcx = v24087;

    // 0x14080e53c: shr rcx, 0x3c
    rcx = t250;

    // 0x14080e540: mov r12, r13
    r12 = v24087;

    // 0x14080e543: shr r12, 0x20
    r12 = t251;

    // 0x14080e547: shr r12, cl
    r12 = t252;

    // 0x14080e554: mov r10, rsi
    r10 = v24076;

    // 0x14080e557: xor r10, rcx
    r10 = t253;

    // 0x14080e55a: imul r10, rcx
    r10 = t254;

    // 0x14080e55e: mov rcx, r10
    rcx = v24127;

    // 0x14080e561: shr rcx, 0x3c
    rcx = t255;

    // 0x14080e565: mov rdi, r10
    rdi = v24127;

    // 0x14080e568: shr rdi, 0x20
    rdi = t256;

    // 0x14080e56c: shr rdi, cl
    rdi = t257;

    // 0x14080e579: mov r8, rsi
    r8 = v24076;

    // 0x14080e57c: xor r8, rax
    r8 = t258;

    // 0x14080e57f: imul r8, rax
    r8 = t259;

    // 0x14080e583: mov rcx, r8
    rcx = v24167;

    // 0x14080e586: shr rcx, 0x3c
    rcx = t260;

    // 0x14080e58a: mov rdx, r8
    rdx = v24167;

    // 0x14080e58d: shr rdx, 0x20
    rdx = t261;

    // 0x14080e591: shr rdx, cl
    rdx = t262;

    // 0x14080e594: movabs rax, 0x1a74e2c6e88d746f
    rax = 0x1a74e2c6e88d746f;

    // 0x14080e59e: xor rsi, rax
    rsi = t263;

    // 0x14080e5a1: imul rsi, rax
    rsi = t264;

    // 0x14080e5a5: mov rcx, rsi
    rcx = v24205;

    // 0x1403d3bd1: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x1403d3bd6;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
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
    *(uint8_t*)0x7fff001fee77 = t272;
    *(uint8_t*)0x7fff001fee76 = t273;
    *(uint8_t*)0x7fff001fee75 = t274;
    *(uint8_t*)0x7fff001fee74 = t275;
    *(uint8_t*)0x7fff001fee73 = t276;
    *(uint8_t*)0x7fff001fee72 = t277;
    *(uint8_t*)0x7fff001fee71 = t278;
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
    *(uint8_t*)0x7fff001fee97 = t279;
    *(uint8_t*)0x7fff001fee96 = t280;
    *(uint8_t*)0x7fff001fee95 = t281;
    *(uint8_t*)0x7fff001fee94 = t282;
    *(uint8_t*)0x7fff001fee93 = t283;
    *(uint8_t*)0x7fff001fee92 = t284;
    *(uint8_t*)0x7fff001fee91 = t285;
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
    *(uint8_t*)0x7fff001feecf = t286;
    *(uint8_t*)0x7fff001feece = t287;
    *(uint8_t*)0x7fff001feecd = t288;
    *(uint8_t*)0x7fff001feecc = t289;
    *(uint8_t*)0x7fff001feecb = t290;
    *(uint8_t*)0x7fff001feeca = t291;
    *(uint8_t*)0x7fff001feec9 = t292;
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
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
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
    *(uint8_t*)0x7fff001fef2f = t300;
    *(uint8_t*)0x7fff001fef2e = t301;
    *(uint8_t*)0x7fff001fef2d = t302;
    *(uint8_t*)0x7fff001fef2c = t303;
    *(uint8_t*)0x7fff001fef2b = t304;
    *(uint8_t*)0x7fff001fef2a = t305;
    *(uint8_t*)0x7fff001fef29 = t306;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t307;
    *(uint8_t*)0x7fff001fef3e = t308;
    *(uint8_t*)0x7fff001fef3d = t309;
    *(uint8_t*)0x7fff001fef3c = t310;
    *(uint8_t*)0x7fff001fef3b = t311;
    *(uint8_t*)0x7fff001fef3a = t312;
    *(uint8_t*)0x7fff001fef39 = t313;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t314;
    *(uint8_t*)0x7fff001fef46 = t315;
    *(uint8_t*)0x7fff001fef45 = t316;
    *(uint8_t*)0x7fff001fef44 = t317;
    *(uint8_t*)0x7fff001fef43 = t318;
    *(uint8_t*)0x7fff001fef42 = t319;
    *(uint8_t*)0x7fff001fef41 = t320;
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
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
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
    *(uint8_t*)0x7fff001fef97 = t328;
    *(uint8_t*)0x7fff001fef96 = t329;
    *(uint8_t*)0x7fff001fef95 = t330;
    *(uint8_t*)0x7fff001fef94 = t331;
    *(uint8_t*)0x7fff001fef93 = t332;
    *(uint8_t*)0x7fff001fef92 = t333;
    *(uint8_t*)0x7fff001fef91 = t334;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t335;
    *(uint8_t*)0x7fff001fef9e = t336;
    *(uint8_t*)0x7fff001fef9d = t337;
    *(uint8_t*)0x7fff001fef9c = t338;
    *(uint8_t*)0x7fff001fef9b = t339;
    *(uint8_t*)0x7fff001fef9a = t340;
    *(uint8_t*)0x7fff001fef99 = t341;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t342;
    *(uint8_t*)0x7fff001fefb6 = t343;
    *(uint8_t*)0x7fff001fefb5 = t344;
    *(uint8_t*)0x7fff001fefb4 = t345;
    *(uint8_t*)0x7fff001fefb3 = t346;
    *(uint8_t*)0x7fff001fefb2 = t347;
    *(uint8_t*)0x7fff001fefb1 = t348;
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

    // 0x1403d3be0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142890299: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428902aa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ab8055: push rbp
    *(uint8_t*)0x7fff001fee37 = t321;
    *(uint8_t*)0x7fff001fee36 = t322;
    *(uint8_t*)0x7fff001fee35 = t323;
    *(uint8_t*)0x7fff001fee34 = t324;
    *(uint8_t*)0x7fff001fee33 = t325;
    *(uint8_t*)0x7fff001fee32 = t326;
    *(uint8_t*)0x7fff001fee31 = t327;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ab8064: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x140ab8070: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t349;
    *(uint8_t*)0x7fff001fedd6 = t350;
    *(uint8_t*)0x7fff001fedd5 = t351;
    *(uint8_t*)0x7fff001fedd4 = t352;
    *(uint8_t*)0x7fff001fedd3 = t353;
    *(uint8_t*)0x7fff001fedd2 = t354;
    *(uint8_t*)0x7fff001fedd1 = t355;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x140ab809b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9cb1fd41c6eea81a;

    // 0x140ab80a4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2848;

    // 0x140ab80b4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa4491d93adb29362;

    // 0x140ab80ba: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2880;

    // 0x140ab80d0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa4491d93adb29361;

    // 0x140ab80f8: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t356;
    *(uint8_t*)0x7fff001fed8e = t357;
    *(uint8_t*)0x7fff001fed8d = t358;
    *(uint8_t*)0x7fff001fed8c = t359;
    *(uint8_t*)0x7fff001fed8b = t360;
    *(uint8_t*)0x7fff001fed8a = t361;
    *(uint8_t*)0x7fff001fed89 = t362;
    *(uint64_t*)0x7fff001fed88 = v2937;

    // 0x140ab815a: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t363;
    *(uint8_t*)0x7fff001fede6 = t364;
    *(uint8_t*)0x7fff001fede5 = t365;
    *(uint8_t*)0x7fff001fede4 = t366;
    *(uint8_t*)0x7fff001fede3 = t367;
    *(uint8_t*)0x7fff001fede2 = t368;
    *(uint8_t*)0x7fff001fede1 = t369;
    *(uint64_t*)0x7fff001fede0 = v2997;

    // 0x140ab8166: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3010;

    // 0x140ab8172: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t370;
    *(uint8_t*)0x7fff001fedde = t371;
    *(uint8_t*)0x7fff001feddd = t372;
    *(uint8_t*)0x7fff001feddc = t373;
    *(uint8_t*)0x7fff001feddb = t374;
    *(uint8_t*)0x7fff001fedda = t375;
    *(uint8_t*)0x7fff001fedd9 = t376;
    *(uint64_t*)0x7fff001fedd8 = v3023;

    // 0x140ab817e: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3036;

    // 0x140ab8195: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t377;
    *(uint8_t*)0x7fff001fedf6 = t378;
    *(uint8_t*)0x7fff001fedf5 = t379;
    *(uint8_t*)0x7fff001fedf4 = t380;
    *(uint8_t*)0x7fff001fedf3 = t381;
    *(uint8_t*)0x7fff001fedf2 = t382;
    *(uint8_t*)0x7fff001fedf1 = t383;
    *(uint64_t*)0x7fff001fedf0 = v3051;

    // 0x140ab81a9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t384;
    *(uint8_t*)0x7fff001fee16 = t385;
    *(uint8_t*)0x7fff001fee15 = t386;
    *(uint8_t*)0x7fff001fee14 = t387;
    *(uint8_t*)0x7fff001fee13 = t388;
    *(uint8_t*)0x7fff001fee12 = t389;
    *(uint8_t*)0x7fff001fee11 = t390;
    *(uint64_t*)0x7fff001fee10 = v3066;

    // 0x140ab81b5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t391;
    *(uint8_t*)0x7fff001fed06 = t392;
    *(uint8_t*)0x7fff001fed05 = t393;
    *(uint8_t*)0x7fff001fed04 = t394;
    *(uint8_t*)0x7fff001fed03 = t395;
    *(uint8_t*)0x7fff001fed02 = t396;
    *(uint8_t*)0x7fff001fed01 = t397;
    *(uint64_t*)0x7fff001fed00 = v3079;

    // 0x140ab81c4: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t398;
    *(uint8_t*)0x7fff001fee0e = t399;
    *(uint8_t*)0x7fff001fee0d = t400;
    *(uint8_t*)0x7fff001fee0c = t401;
    *(uint8_t*)0x7fff001fee0b = t402;
    *(uint8_t*)0x7fff001fee0a = t403;
    *(uint8_t*)0x7fff001fee09 = t404;
    *(uint64_t*)0x7fff001fee08 = v3092;

    // 0x140ab81d2: mov qword ptr [r14 + r10], rcx
    *(uint8_t*)0x7fff001fed77 = t377;
    *(uint8_t*)0x7fff001fed76 = t378;
    *(uint8_t*)0x7fff001fed75 = t379;
    *(uint8_t*)0x7fff001fed74 = t380;
    *(uint8_t*)0x7fff001fed73 = t381;
    *(uint8_t*)0x7fff001fed72 = t382;
    *(uint8_t*)0x7fff001fed71 = t383;
    *(uint64_t*)0x7fff001fed70 = v3051;

    // 0x140ab81e9: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x140ab8211: mov qword ptr [r14 + r10], r13
    *(uint8_t*)0x7fff001fed77 = t405;
    *(uint8_t*)0x7fff001fed76 = t406;
    *(uint8_t*)0x7fff001fed75 = t407;
    *(uint8_t*)0x7fff001fed74 = t408;
    *(uint8_t*)0x7fff001fed73 = t409;
    *(uint8_t*)0x7fff001fed72 = t410;
    *(uint8_t*)0x7fff001fed71 = t411;
    *(uint64_t*)0x7fff001fed70 = v2995;

    // 0x140ab8249: mov qword ptr [r14 + r10], r11
    *(uint8_t*)0x7fff001fed77 = t412;
    *(uint8_t*)0x7fff001fed76 = t413;
    *(uint8_t*)0x7fff001fed75 = t414;
    *(uint8_t*)0x7fff001fed74 = t415;
    *(uint8_t*)0x7fff001fed73 = t416;
    *(uint8_t*)0x7fff001fed72 = t417;
    *(uint8_t*)0x7fff001fed71 = t418;
    *(uint64_t*)0x7fff001fed70 = v3049;

    // 0x140ab8281: mov qword ptr [r11 + r10], r8
    *(uint64_t*)0x7fff001fed70 = v2981;

    // 0x140ab82b9: mov qword ptr [r10 + r8], rsi
    *(uint8_t*)0x7fff001fed77 = t363;
    *(uint8_t*)0x7fff001fed76 = t364;
    *(uint8_t*)0x7fff001fed75 = t365;
    *(uint8_t*)0x7fff001fed74 = t366;
    *(uint8_t*)0x7fff001fed73 = t367;
    *(uint8_t*)0x7fff001fed72 = t368;
    *(uint8_t*)0x7fff001fed71 = t369;
    *(uint64_t*)0x7fff001fed70 = v2997;

    // 0x140ab82f1: cmp rbx, r10
    *(bytes<0>*)<sym> = 0xce4e69d36de62f15;

    // 0x140ab8308: cmp rbx, r10
    *(bytes<0>*)<sym> = 0xce4e69d36de62f16;

    // 0x140ab830e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3459;

    // 0x140ab831c: mov qword ptr [r10 + r8], rax
    *(uint8_t*)0x7fff001fed77 = t391;
    *(uint8_t*)0x7fff001fed76 = t392;
    *(uint8_t*)0x7fff001fed75 = t393;
    *(uint8_t*)0x7fff001fed74 = t394;
    *(uint8_t*)0x7fff001fed73 = t395;
    *(uint8_t*)0x7fff001fed72 = t396;
    *(uint8_t*)0x7fff001fed71 = t397;
    *(uint64_t*)0x7fff001fed70 = v3079;

    // 0x140ab838f: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t405;
    *(uint8_t*)0x7fff001fed16 = t406;
    *(uint8_t*)0x7fff001fed15 = t407;
    *(uint8_t*)0x7fff001fed14 = t408;
    *(uint8_t*)0x7fff001fed13 = t409;
    *(uint8_t*)0x7fff001fed12 = t410;
    *(uint8_t*)0x7fff001fed11 = t411;
    *(uint64_t*)0x7fff001fed10 = v2995;

    // 0x140ab83a0: mov qword ptr [r12 + r10], rdi
    *(uint8_t*)0x7fff001fed77 = t419;
    *(uint8_t*)0x7fff001fed76 = t420;
    *(uint8_t*)0x7fff001fed75 = t421;
    *(uint8_t*)0x7fff001fed74 = t422;
    *(uint8_t*)0x7fff001fed73 = t423;
    *(uint8_t*)0x7fff001fed72 = t424;
    *(uint8_t*)0x7fff001fed71 = t425;
    *(uint64_t*)0x7fff001fed70 = v3624;

    // 0x140ab8428: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t426;
    *(uint8_t*)0x7fff001fed96 = t427;
    *(uint8_t*)0x7fff001fed95 = t428;
    *(uint8_t*)0x7fff001fed94 = t429;
    *(uint8_t*)0x7fff001fed93 = t430;
    *(uint8_t*)0x7fff001fed92 = t431;
    *(uint8_t*)0x7fff001fed91 = t432;
    *(uint64_t*)0x7fff001fed90 = v3781;

    // 0x140ab843d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t433;
    *(uint8_t*)0x7fff001fed9e = t434;
    *(uint8_t*)0x7fff001fed9d = t435;
    *(uint8_t*)0x7fff001fed9c = t436;
    *(uint8_t*)0x7fff001fed9b = t437;
    *(uint8_t*)0x7fff001fed9a = t438;
    *(uint8_t*)0x7fff001fed99 = t439;
    *(uint64_t*)0x7fff001fed98 = v3796;

    // 0x140ab857c: mov qword ptr [rdi + r11], rax
    *(uint64_t*)0x7fff001fed70 = v4146;

    // 0x140ab86b4: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v4539;

    // 0x140ab86e2: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v2893;

    // 0x140ab86ec: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v4610;

    // 0x140ab871a: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v4668;

    // 0x140ab8801: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v4929;

    // 0x140ab8867: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf39f5acfd5afb03f;

    // 0x140ab889b: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v5113;

    // 0x140ab892e: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5286;

    // 0x140ab8950: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t440;
    *(uint8_t*)0x7fff001fedfe = t441;
    *(uint8_t*)0x7fff001fedfd = t442;
    *(uint8_t*)0x7fff001fedfc = t443;
    *(uint8_t*)0x7fff001fedfb = t444;
    *(uint8_t*)0x7fff001fedfa = t445;
    *(uint8_t*)0x7fff001fedf9 = t446;
    *(uint64_t*)0x7fff001fedf8 = v5326;

    // 0x140ab8964: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t447;
    *(uint8_t*)0x7fff001fedce = t448;
    *(uint8_t*)0x7fff001fedcd = t449;
    *(uint8_t*)0x7fff001fedcc = t450;
    *(uint8_t*)0x7fff001fedcb = t451;
    *(uint8_t*)0x7fff001fedca = t452;
    *(uint8_t*)0x7fff001fedc9 = t453;
    *(uint64_t*)0x7fff001fedc8 = v3907;

    // 0x140ab899c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t454;
    *(uint8_t*)0x7fff001fee06 = t455;
    *(uint8_t*)0x7fff001fee05 = t456;
    *(uint8_t*)0x7fff001fee04 = t457;
    *(uint8_t*)0x7fff001fee03 = t458;
    *(uint8_t*)0x7fff001fee02 = t459;
    *(uint8_t*)0x7fff001fee01 = t460;
    *(uint64_t*)0x7fff001fee00 = v5431;

    // 0x140ab89d2: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v5495;

    // 0x140ab89e0: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t461;
    *(uint8_t*)0x7fff001fed3e = t462;
    *(uint8_t*)0x7fff001fed3d = t463;
    *(uint8_t*)0x7fff001fed3c = t464;
    *(uint8_t*)0x7fff001fed3b = t465;
    *(uint8_t*)0x7fff001fed3a = t466;
    *(uint8_t*)0x7fff001fed39 = t467;
    *(uint64_t*)0x7fff001fed38 = v5524;

    // 0x140ab8ac6: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5790;

    // 0x140ab8b14: cmp r11, rax
    *(bytes<0>*)<sym> = t468;

    // 0x140ab8b51: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t469;
    *(uint8_t*)0x7fff001fed4e = t470;
    *(uint8_t*)0x7fff001fed4d = t471;
    *(uint8_t*)0x7fff001fed4c = t472;
    *(uint8_t*)0x7fff001fed4b = t473;
    *(uint8_t*)0x7fff001fed4a = t474;
    *(uint8_t*)0x7fff001fed49 = t475;
    *(uint64_t*)0x7fff001fed48 = v5960;

    // 0x140ab8c55: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5942;

    // 0x140ab8c87: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v6326;

    // 0x140ab8ccc: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t476;
    *(uint8_t*)0x7fff001fedf6 = t477;
    *(uint8_t*)0x7fff001fedf5 = t478;
    *(uint8_t*)0x7fff001fedf4 = t479;
    *(uint8_t*)0x7fff001fedf3 = t480;
    *(uint8_t*)0x7fff001fedf2 = t481;
    *(uint8_t*)0x7fff001fedf1 = t482;
    *(uint64_t*)0x7fff001fedf0 = v6417;

    // 0x140ab8d0d: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v6511;

    // 0x140ab8d5c: movzx eax, al
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t484;

    // 0x140ab8d6e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t485;
    *(uint8_t*)0x7fff001fed6e = t486;
    *(uint8_t*)0x7fff001fed6d = t487;
    *(uint8_t*)0x7fff001fed6c = t488;
    *(uint8_t*)0x7fff001fed6b = t489;
    *(uint8_t*)0x7fff001fed6a = t490;
    *(uint8_t*)0x7fff001fed69 = t491;
    *(uint64_t*)0x7fff001fed68 = v6611;

    // 0x140ab8da3: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t492;
    *(uint8_t*)0x7fff001fedee = t493;
    *(uint8_t*)0x7fff001feded = t494;
    *(uint8_t*)0x7fff001fedec = t495;
    *(uint8_t*)0x7fff001fedeb = t496;
    *(uint8_t*)0x7fff001fedea = t497;
    *(uint8_t*)0x7fff001fede9 = t498;
    *(uint64_t*)0x7fff001fede8 = v6686;

    // 0x140ab8dd0: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t499;
    *(uint8_t*)0x7fff001fedfe = t500;
    *(uint8_t*)0x7fff001fedfd = t501;
    *(uint8_t*)0x7fff001fedfc = t502;
    *(uint8_t*)0x7fff001fedfb = t503;
    *(uint8_t*)0x7fff001fedfa = t504;
    *(uint8_t*)0x7fff001fedf9 = t505;
    *(uint64_t*)0x7fff001fedf8 = v6753;

    // 0x140ab8e0a: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v6558;

    // 0x140ab8e1f: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t506;
    *(uint8_t*)0x7fff001fedde = t507;
    *(uint8_t*)0x7fff001feddd = t508;
    *(uint8_t*)0x7fff001feddc = t509;
    *(uint8_t*)0x7fff001feddb = t510;
    *(uint8_t*)0x7fff001fedda = t511;
    *(uint8_t*)0x7fff001fedd9 = t512;
    *(uint64_t*)0x7fff001fedd8 = v6878;

    // 0x140ab8e4d: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v6505;

    // 0x140ab8eba: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7063;

    // 0x140ab8ef7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t513;
    *(uint8_t*)0x7fff001fede6 = t514;
    *(uint8_t*)0x7fff001fede5 = t515;
    *(uint8_t*)0x7fff001fede4 = t516;
    *(uint8_t*)0x7fff001fede3 = t517;
    *(uint8_t*)0x7fff001fede2 = t518;
    *(uint8_t*)0x7fff001fede1 = t519;
    *(uint64_t*)0x7fff001fede0 = v7143;

    // 0x140ab8f54: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6675;

    // 0x140ab8f8f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t520;
    *(uint8_t*)0x7fff001fedce = t521;
    *(uint8_t*)0x7fff001fedcd = t522;
    *(uint8_t*)0x7fff001fedcc = t523;
    *(uint8_t*)0x7fff001fedcb = t524;
    *(uint8_t*)0x7fff001fedca = t525;
    *(uint8_t*)0x7fff001fedc9 = t526;
    *(uint64_t*)0x7fff001fedc8 = v7352;

    // 0x140ab8fa8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t527;
    *(uint8_t*)0x7fff001fee0e = t528;
    *(uint8_t*)0x7fff001fee0d = t529;
    *(uint8_t*)0x7fff001fee0c = t530;
    *(uint8_t*)0x7fff001fee0b = t531;
    *(uint8_t*)0x7fff001fee0a = t532;
    *(uint8_t*)0x7fff001fee09 = t533;
    *(uint64_t*)0x7fff001fee08 = v7387;

    // 0x140ab8fbd: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t534;
    *(uint8_t*)0x7fff001fee16 = t535;
    *(uint8_t*)0x7fff001fee15 = t536;
    *(uint8_t*)0x7fff001fee14 = t537;
    *(uint8_t*)0x7fff001fee13 = t538;
    *(uint8_t*)0x7fff001fee12 = t539;
    *(uint8_t*)0x7fff001fee11 = t540;
    *(uint64_t*)0x7fff001fee10 = v7420;

    // 0x140ab8fce: mov ecx, edi
    *(bytes<0>*)<sym> = t541;

    // 0x140ab8fd0: and ecx, r12d
    *(bytes<0>*)<sym> = t542;

    // 0x140ab8fd8: mov eax, edi
    *(bytes<0>*)<sym> = t541;

    // 0x140ab8fda: and eax, esi
    *(bytes<0>*)<sym> = t543;

    // 0x140ab8fdc: add eax, eax
    *(bytes<0>*)<sym> = t544;

    // 0x140ab8fde: add esi, edi
    *(bytes<0>*)<sym> = t545;

    // 0x140ab8fe0: and esi, r12d
    *(bytes<0>*)<sym> = t546;

    // 0x140ab8fe3: neg eax
    *(bytes<0>*)<sym> = t547;

    // 0x140ab8fe5: lea r9d, [rdi + rax]
    *(bytes<0>*)<sym> = t548;

    // 0x140ab8fe9: add r9d, 0x2de97
    *(bytes<0>*)<sym> = t549;

    // 0x140ab8ff0: and r9d, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x140ab8ffa: mov r14d, eax
    *(bytes<0>*)<sym> = t551;

    // 0x140ab8ffd: and r14d, r12d
    *(bytes<0>*)<sym> = t552;

    // 0x140ab9007: and edx, 0x90a7c
    *(bytes<0>*)<sym> = t553;

    // 0x140ab9010: cmp r9d, esi
    *(bytes<0>*)<sym> = t554;

    // 0x140ab9017: cmp esi, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x140ab9019: adc eax, 0x4853e
    *(bytes<0>*)<sym> = t556;

    // 0x140ab9035: sub ecx, edx
    *(bytes<0>*)<sym> = t557;

    // 0x140ab9037: sub ecx, r11d
    *(bytes<0>*)<sym> = t558;

    // 0x140ab9043: and esi, r12d
    *(bytes<0>*)<sym> = t559;

    // 0x140ab904d: mov r13d, ecx
    *(bytes<0>*)<sym> = t560;

    // 0x140ab9050: and r13d, r12d
    *(bytes<0>*)<sym> = t561;

    // 0x140ab905a: and r8d, 0x1aba1c
    *(bytes<0>*)<sym> = t562;

    // 0x140ab9061: and eax, r12d
    *(bytes<0>*)<sym> = t563;

    // 0x140ab9066: cmp esi, eax
    *(bytes<0>*)<sym> = t564;

    // 0x140ab906b: or edx, r11d
    *(bytes<0>*)<sym> = t565;

    // 0x140ab906e: neg edx
    *(bytes<0>*)<sym> = t566;

    // 0x140ab9072: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t567;

    // 0x140ab907c: mov edx, esi
    *(bytes<0>*)<sym> = t568;

    // 0x140ab907e: and edx, r11d
    *(bytes<0>*)<sym> = t569;

    // 0x140ab9081: or edx, ebx
    *(bytes<0>*)<sym> = t570;

    // 0x140ab9083: cmp eax, r14d
    *(bytes<0>*)<sym> = t571;

    // 0x140ab9086: adc ecx, 0x1d5d0e
    *(bytes<0>*)<sym> = t572;

    // 0x140ab90b2: sub r14d, r8d
    *(bytes<0>*)<sym> = t573;

    // 0x140ab90b5: sub r14d, edx
    *(bytes<0>*)<sym> = t574;

    // 0x140ab90cd: xor edi, r14d
    *(bytes<0>*)<sym> = t575;

    // 0x140ab90d0: and r9d, r12d
    *(bytes<0>*)<sym> = t576;

    // 0x140ab90d3: and ecx, r12d
    *(bytes<0>*)<sym> = t577;

    // 0x140ab90da: cmp r13d, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x140ab90f2: movups xmmword ptr [r13 + r12], xmm0
    *(uint128_t*)0x7fff001fed70 = 0x0;

    // 0x140ab9101: or edx, r8d
    *(bytes<0>*)<sym> = t579;

    // 0x140ab9104: neg edx
    *(bytes<0>*)<sym> = t580;

    // 0x140ab9106: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t581;

    // 0x140ab9111: cmp r9d, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x140ab9122: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0x2e;
    *(uint8_t*)0x7fff001fee46 = 0x85;
    *(uint8_t*)0x7fff001fee45 = 0x8d;
    *(uint8_t*)0x7fff001fee44 = 0x79;
    *(uint8_t*)0x7fff001fee43 = 0x35;
    *(uint8_t*)0x7fff001fee42 = 0xba;
    *(uint8_t*)0x7fff001fee41 = 0x79;
    *(uint64_t*)0x7fff001fee40 = v8003;

    // 0x140ab912a: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t583;
    *(uint8_t*)0x7fff001fee4e = t584;
    *(uint8_t*)0x7fff001fee4d = t585;
    *(uint8_t*)0x7fff001fee4c = t586;
    *(uint8_t*)0x7fff001fee4b = t587;
    *(uint8_t*)0x7fff001fee4a = t588;
    *(uint8_t*)0x7fff001fee49 = t589;
    *(uint64_t*)0x7fff001fee48 = v8016;

    // 0x140ab9133: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t590;
    *(uint8_t*)0x7fff001fee76 = t591;
    *(uint8_t*)0x7fff001fee75 = t592;
    *(uint8_t*)0x7fff001fee74 = t593;
    *(uint8_t*)0x7fff001fee73 = t594;
    *(uint8_t*)0x7fff001fee72 = t595;
    *(uint8_t*)0x7fff001fee71 = t596;
    *(uint64_t*)0x7fff001fee70 = v8029;

    // 0x140ab913c: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t597;
    *(uint8_t*)0x7fff001fee96 = t598;
    *(uint8_t*)0x7fff001fee95 = t599;
    *(uint8_t*)0x7fff001fee94 = t600;
    *(uint8_t*)0x7fff001fee93 = t601;
    *(uint8_t*)0x7fff001fee92 = t602;
    *(uint8_t*)0x7fff001fee91 = t603;
    *(uint64_t*)0x7fff001fee90 = v8042;

    // 0x140ab9141: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t604;
    *(uint8_t*)0x7fff001feece = t605;
    *(uint8_t*)0x7fff001feecd = t606;
    *(uint8_t*)0x7fff001feecc = t607;
    *(uint8_t*)0x7fff001feecb = t608;
    *(uint8_t*)0x7fff001feeca = t609;
    *(uint8_t*)0x7fff001feec9 = t610;
    *(uint64_t*)0x7fff001feec8 = v6976;

    // 0x140ab914d: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8066;

    // 0x140ab9159: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t611;
    *(uint8_t*)0x7fff001fef2e = t612;
    *(uint8_t*)0x7fff001fef2d = t613;
    *(uint8_t*)0x7fff001fef2c = t614;
    *(uint8_t*)0x7fff001fef2b = t615;
    *(uint8_t*)0x7fff001fef2a = t616;
    *(uint8_t*)0x7fff001fef29 = t617;
    *(uint64_t*)0x7fff001fef28 = v8079;

    // 0x140ab9161: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7278;

    // 0x140ab916d: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t618;
    *(uint8_t*)0x7fff001fef96 = t619;
    *(uint8_t*)0x7fff001fef95 = t620;
    *(uint8_t*)0x7fff001fef94 = t621;
    *(uint8_t*)0x7fff001fef93 = t622;
    *(uint8_t*)0x7fff001fef92 = t623;
    *(uint8_t*)0x7fff001fef91 = t624;
    *(uint64_t*)0x7fff001fef90 = v8103;

    // 0x140ab9179: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t625;
    *(uint8_t*)0x7fff001fef9e = t626;
    *(uint8_t*)0x7fff001fef9d = t627;
    *(uint8_t*)0x7fff001fef9c = t628;
    *(uint8_t*)0x7fff001fef9b = t629;
    *(uint8_t*)0x7fff001fef9a = t630;
    *(uint8_t*)0x7fff001fef99 = t631;
    *(uint64_t*)0x7fff001fef98 = v8116;

    // 0x140ab918b: movzx ecx, cl
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x140ab91a9: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t634;
    *(uint8_t*)0x7fff001fefb6 = t635;
    *(uint8_t*)0x7fff001fefb5 = t636;
    *(uint8_t*)0x7fff001fefb4 = t637;
    *(uint8_t*)0x7fff001fefb3 = t638;
    *(uint8_t*)0x7fff001fefb2 = t639;
    *(uint8_t*)0x7fff001fefb1 = t640;
    *(uint64_t*)0x7fff001fefb0 = v8183;

    // 0x140ab9280: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x38;
    *(uint8_t*)0x7fff001fefde = 0x66;
    *(uint8_t*)0x7fff001fefdd = 0xc4;
    *(uint8_t*)0x7fff001fefdc = 0x30;
    *(uint8_t*)0x7fff001fefdb = 0x91;
    *(uint8_t*)0x7fff001fefda = 0xed;
    *(uint8_t*)0x7fff001fefd9 = 0x57;
    *(uint64_t*)0x7fff001fefd8 = v8376;

    // 0x140ab92bd: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t641;
    *(uint8_t*)0x7fff001fefe6 = t642;
    *(uint8_t*)0x7fff001fefe5 = t643;
    *(uint8_t*)0x7fff001fefe4 = t644;
    *(uint8_t*)0x7fff001fefe3 = t645;
    *(uint8_t*)0x7fff001fefe2 = t646;
    *(uint8_t*)0x7fff001fefe1 = t647;
    *(uint64_t*)0x7fff001fefe0 = v8441;

    // 0x14080b69c: push rbp
    *(uint8_t*)0x7fff001fee37 = t648;
    *(uint8_t*)0x7fff001fee36 = t649;
    *(uint8_t*)0x7fff001fee35 = t650;
    *(uint8_t*)0x7fff001fee34 = t651;
    *(uint8_t*)0x7fff001fee33 = t652;
    *(uint8_t*)0x7fff001fee32 = t653;
    *(uint8_t*)0x7fff001fee31 = t654;
    *(uint64_t*)0x7fff001fee30 = v8592;

    // 0x14080b6bc: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x38;
    *(uint8_t*)0x7fff001fee06 = 0x66;
    *(uint8_t*)0x7fff001fee05 = 0xc4;
    *(uint8_t*)0x7fff001fee04 = 0x30;
    *(uint8_t*)0x7fff001fee03 = 0x91;
    *(uint8_t*)0x7fff001fee02 = 0xed;
    *(uint8_t*)0x7fff001fee01 = 0x57;
    *(uint64_t*)0x7fff001fee00 = v8623;

    // 0x14080b6d9: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa419157873032cd0;

    // 0x14080b6e9: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v8666;

    // 0x14080b700: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8703;

    // 0x14080b70e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8724;

    // 0x14080b712: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v8621;

    // 0x14080b729: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v8764;

    // 0x14080b730: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v8783;

    // 0x14080b73e: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v8804;

    // 0x14080b754: mov qword ptr [rbp - 0x620], rdx
    *(uint8_t*)0x7fff001fe817 = 0x0;
    *(uint8_t*)0x7fff001fe816 = 0x0;
    *(uint8_t*)0x7fff001fe815 = 0x0;
    *(uint8_t*)0x7fff001fe814 = 0x0;
    *(uint8_t*)0x7fff001fe813 = 0x0;
    *(uint8_t*)0x7fff001fe812 = 0x0;
    *(uint8_t*)0x7fff001fe811 = 0x0;
    *(uint64_t*)0x7fff001fe810 = v8833;

    // 0x14080b762: mov dword ptr [rbp - 0x32c], edx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint32_t*)0x7fff001feb04 = 0x0;

    // 0x14080b771: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v8876;

    // 0x14080b78c: mov qword ptr [rbp - 0x608], rcx
    *(uint8_t*)0x7fff001fe82f = 0x0;
    *(uint8_t*)0x7fff001fe82e = 0x0;
    *(uint8_t*)0x7fff001fe82d = 0x0;
    *(uint8_t*)0x7fff001fe82c = 0x0;
    *(uint8_t*)0x7fff001fe82b = 0x0;
    *(uint8_t*)0x7fff001fe82a = 0x0;
    *(uint8_t*)0x7fff001fe829 = 0x0;
    *(uint64_t*)0x7fff001fe828 = v8919;

    // 0x14080b7a6: mov qword ptr [rbp - 0x3f0], rcx
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v8962;

    // 0x14080b7d8: mov qword ptr [rbp - 0x400], rcx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v9021;

    // 0x14080b7f6: mov qword ptr [rbp - 0x5c0], rcx
    *(uint8_t*)0x7fff001fe877 = 0x0;
    *(uint8_t*)0x7fff001fe876 = 0x0;
    *(uint8_t*)0x7fff001fe875 = 0x0;
    *(uint8_t*)0x7fff001fe874 = 0x0;
    *(uint8_t*)0x7fff001fe873 = 0x0;
    *(uint8_t*)0x7fff001fe872 = 0x0;
    *(uint8_t*)0x7fff001fe871 = 0x0;
    *(uint64_t*)0x7fff001fe870 = v9057;

    // 0x14080b84c: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v9106;

    // 0x14080b879: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8662;

    // 0x14080b892: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v9238;

    // 0x14080b8ad: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v9268;

    // 0x14080b8c8: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v9301;

    // 0x14080b8d6: mov qword ptr [rbp - 0x598], rcx
    *(uint8_t*)0x7fff001fe89f = 0x0;
    *(uint8_t*)0x7fff001fe89e = 0x0;
    *(uint8_t*)0x7fff001fe89d = 0x0;
    *(uint8_t*)0x7fff001fe89c = 0x0;
    *(uint8_t*)0x7fff001fe89b = 0x0;
    *(uint8_t*)0x7fff001fe89a = 0x0;
    *(uint8_t*)0x7fff001fe899 = 0x0;
    *(uint64_t*)0x7fff001fe898 = v9324;

    // 0x14080b8e4: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v9344;

    // 0x14080b8f6: mov qword ptr [rbp - 0x628], rsi
    *(uint8_t*)0x7fff001fe80f = 0x0;
    *(uint8_t*)0x7fff001fe80e = 0x0;
    *(uint8_t*)0x7fff001fe80d = 0x0;
    *(uint8_t*)0x7fff001fe80c = 0x0;
    *(uint8_t*)0x7fff001fe80b = 0x0;
    *(uint8_t*)0x7fff001fe80a = 0x0;
    *(uint8_t*)0x7fff001fe809 = 0x0;
    *(uint64_t*)0x7fff001fe808 = v9366;

    // 0x14080b90c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080b916: mov dword ptr [rbp - 0x350], esi
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint8_t*)0x7fff001feae0 = 0x1;
    *(uint32_t*)0x7fff001feae0 = 0x1;

    // 0x14080b94e: mov qword ptr [rbp - 0x2d8], r9
    *(uint8_t*)0x7fff001feb5f = 0x98;
    *(uint8_t*)0x7fff001feb5e = 0x35;
    *(uint8_t*)0x7fff001feb5d = 0xb1;
    *(uint8_t*)0x7fff001feb5c = 0x46;
    *(uint8_t*)0x7fff001feb5b = 0xc5;
    *(uint8_t*)0x7fff001feb5a = 0x86;
    *(uint8_t*)0x7fff001feb59 = 0x2d;
    *(uint64_t*)0x7fff001feb58 = v9215;

    // 0x14080b961: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080b96a: mov dword ptr [rbp - 0x354], edx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x1;
    *(uint32_t*)0x7fff001feadc = 0x1;

    // 0x14080b9b1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080b9c1: mov qword ptr [rbp - 0x448], rcx
    *(uint8_t*)0x7fff001fe9ef = 0x2e;
    *(uint8_t*)0x7fff001fe9ee = 0x85;
    *(uint8_t*)0x7fff001fe9ed = 0x8d;
    *(uint8_t*)0x7fff001fe9ec = 0x79;
    *(uint8_t*)0x7fff001fe9eb = 0x35;
    *(uint8_t*)0x7fff001fe9ea = 0xba;
    *(uint8_t*)0x7fff001fe9e9 = 0x79;
    *(uint64_t*)0x7fff001fe9e8 = v9604;

    // 0x14080b9cd: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = t655;
    *(uint8_t*)0x7fff001feb76 = t656;
    *(uint8_t*)0x7fff001feb75 = t657;
    *(uint8_t*)0x7fff001feb74 = t658;
    *(uint8_t*)0x7fff001feb73 = t659;
    *(uint8_t*)0x7fff001feb72 = t660;
    *(uint8_t*)0x7fff001feb71 = t661;
    *(uint64_t*)0x7fff001feb70 = v9617;

    // 0x14080b9d9: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v9630;

    // 0x14080b9e2: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v9643;

    // 0x14080b9ee: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = t662;
    *(uint8_t*)0x7fff001feb7e = t663;
    *(uint8_t*)0x7fff001feb7d = t664;
    *(uint8_t*)0x7fff001feb7c = t665;
    *(uint8_t*)0x7fff001feb7b = t666;
    *(uint8_t*)0x7fff001feb7a = t667;
    *(uint8_t*)0x7fff001feb79 = t668;
    *(uint64_t*)0x7fff001feb78 = v9656;

    // 0x14080b9fa: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t669;
    *(uint8_t*)0x7fff001fed6e = t670;
    *(uint8_t*)0x7fff001fed6d = t671;
    *(uint8_t*)0x7fff001fed6c = t672;
    *(uint8_t*)0x7fff001fed6b = t673;
    *(uint8_t*)0x7fff001fed6a = t674;
    *(uint8_t*)0x7fff001fed69 = t675;
    *(uint64_t*)0x7fff001fed68 = v9669;

    // 0x14080ba09: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = t676;
    *(uint8_t*)0x7fff001fea96 = t677;
    *(uint8_t*)0x7fff001fea95 = t678;
    *(uint8_t*)0x7fff001fea94 = t679;
    *(uint8_t*)0x7fff001fea93 = t680;
    *(uint8_t*)0x7fff001fea92 = t681;
    *(uint8_t*)0x7fff001fea91 = t682;
    *(uint64_t*)0x7fff001fea90 = v9682;

    // 0x14080ba18: mov qword ptr [rbp - 0x450], rcx
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x1;
    *(uint8_t*)0x7fff001fe9e3 = 0x40;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x3d;
    *(uint64_t*)0x7fff001fe9e0 = v9695;

    // 0x14080ba27: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t683;
    *(uint8_t*)0x7fff001fec86 = t684;
    *(uint8_t*)0x7fff001fec85 = t685;
    *(uint8_t*)0x7fff001fec84 = t686;
    *(uint8_t*)0x7fff001fec83 = t687;
    *(uint8_t*)0x7fff001fec82 = t688;
    *(uint8_t*)0x7fff001fec81 = t689;
    *(uint64_t*)0x7fff001fec80 = v9708;

    // 0x14080ba36: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v9721;

    // 0x14080ba45: mov qword ptr [rbp - 0x5d0], rcx
    *(uint8_t*)0x7fff001fe867 = t690;
    *(uint8_t*)0x7fff001fe866 = t691;
    *(uint8_t*)0x7fff001fe865 = t692;
    *(uint8_t*)0x7fff001fe864 = t693;
    *(uint8_t*)0x7fff001fe863 = t694;
    *(uint8_t*)0x7fff001fe862 = t695;
    *(uint8_t*)0x7fff001fe861 = t696;
    *(uint64_t*)0x7fff001fe860 = v9734;

    // 0x14080ba54: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v9747;

    // 0x14080ba63: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9760;

    // 0x14080ba6f: mov qword ptr [rbp - 0x5d8], rcx
    *(uint8_t*)0x7fff001fe85f = t697;
    *(uint8_t*)0x7fff001fe85e = t698;
    *(uint8_t*)0x7fff001fe85d = t699;
    *(uint8_t*)0x7fff001fe85c = t700;
    *(uint8_t*)0x7fff001fe85b = t701;
    *(uint8_t*)0x7fff001fe85a = t702;
    *(uint8_t*)0x7fff001fe859 = t703;
    *(uint64_t*)0x7fff001fe858 = v9773;

    // 0x14080ba7e: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v9786;

    // 0x14080ba95: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t704;
    *(uint8_t*)0x7fff001fed36 = t705;
    *(uint8_t*)0x7fff001fed35 = t706;
    *(uint8_t*)0x7fff001fed34 = t707;
    *(uint8_t*)0x7fff001fed33 = t708;
    *(uint8_t*)0x7fff001fed32 = t709;
    *(uint8_t*)0x7fff001fed31 = t710;
    *(uint64_t*)0x7fff001fed30 = v9801;

    // 0x14080baa4: mov qword ptr [rbp - 0x638], rcx
    *(uint8_t*)0x7fff001fe7ff = 0x0;
    *(uint8_t*)0x7fff001fe7fe = 0x0;
    *(uint8_t*)0x7fff001fe7fd = 0x0;
    *(uint8_t*)0x7fff001fe7fc = 0x0;
    *(uint8_t*)0x7fff001fe7fb = 0x0;
    *(uint8_t*)0x7fff001fe7fa = 0x0;
    *(uint8_t*)0x7fff001fe7f9 = 0x0;
    *(uint64_t*)0x7fff001fe7f8 = v9814;

    // 0x14080bab3: mov qword ptr [rbp - 0x630], rcx
    *(uint8_t*)0x7fff001fe807 = 0x0;
    *(uint8_t*)0x7fff001fe806 = 0x0;
    *(uint8_t*)0x7fff001fe805 = 0x0;
    *(uint8_t*)0x7fff001fe804 = 0x0;
    *(uint8_t*)0x7fff001fe803 = 0x0;
    *(uint8_t*)0x7fff001fe802 = 0x0;
    *(uint8_t*)0x7fff001fe801 = 0x0;
    *(uint64_t*)0x7fff001fe800 = v9827;

    // 0x14080bac2: mov qword ptr [rbp - 0x640], rcx
    *(uint8_t*)0x7fff001fe7f7 = t711;
    *(uint8_t*)0x7fff001fe7f6 = t712;
    *(uint8_t*)0x7fff001fe7f5 = t713;
    *(uint8_t*)0x7fff001fe7f4 = t714;
    *(uint8_t*)0x7fff001fe7f3 = t715;
    *(uint8_t*)0x7fff001fe7f2 = t716;
    *(uint8_t*)0x7fff001fe7f1 = t717;
    *(uint64_t*)0x7fff001fe7f0 = v9840;

    // 0x14080bad1: mov qword ptr [rbp - 0x688], rcx
    *(uint8_t*)0x7fff001fe7af = 0x0;
    *(uint8_t*)0x7fff001fe7ae = 0x0;
    *(uint8_t*)0x7fff001fe7ad = 0x0;
    *(uint8_t*)0x7fff001fe7ac = 0x0;
    *(uint8_t*)0x7fff001fe7ab = 0x0;
    *(uint8_t*)0x7fff001fe7aa = 0x0;
    *(uint8_t*)0x7fff001fe7a9 = 0x0;
    *(uint64_t*)0x7fff001fe7a8 = v9853;

    // 0x14080bae0: mov qword ptr [rbp - 0x680], rcx
    *(uint8_t*)0x7fff001fe7b7 = 0x0;
    *(uint8_t*)0x7fff001fe7b6 = 0x0;
    *(uint8_t*)0x7fff001fe7b5 = 0x0;
    *(uint8_t*)0x7fff001fe7b4 = 0x0;
    *(uint8_t*)0x7fff001fe7b3 = 0x0;
    *(uint8_t*)0x7fff001fe7b2 = 0x0;
    *(uint8_t*)0x7fff001fe7b1 = 0x0;
    *(uint64_t*)0x7fff001fe7b0 = v9866;

    // 0x14080bafa: mov dword ptr [rbp - 0x34c], edx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x1;
    *(uint32_t*)0x7fff001feae4 = 0x1;

    // 0x14080bb07: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v9898;

    // 0x14080bb1d: mov dword ptr [rbp - 0x320], ecx
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint8_t*)0x7fff001feb10 = 0x0;
    *(uint32_t*)0x7fff001feb10 = 0x0;

    // 0x14080bb28: mov qword ptr [rbp - 0x600], r10
    *(uint8_t*)0x7fff001fe837 = 0x0;
    *(uint8_t*)0x7fff001fe836 = 0x0;
    *(uint8_t*)0x7fff001fe835 = 0x0;
    *(uint8_t*)0x7fff001fe834 = 0x0;
    *(uint8_t*)0x7fff001fe833 = 0x0;
    *(uint8_t*)0x7fff001fe832 = 0x0;
    *(uint8_t*)0x7fff001fe831 = 0x0;
    *(uint64_t*)0x7fff001fe830 = v8829;

    // 0x14080bb33: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v9963;

    // 0x14080bb4d: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v10006;

    // 0x14080bb63: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v9799;

    // 0x14080bb84: mov qword ptr [rbp - 0x5a8], rdx
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint8_t*)0x7fff001fe88b = 0x0;
    *(uint8_t*)0x7fff001fe88a = 0x0;
    *(uint8_t*)0x7fff001fe889 = 0x0;
    *(uint64_t*)0x7fff001fe888 = v10083;

    // 0x14080bbab: mov byte ptr [rbp - 0x27], dl
    *(uint8_t*)0x7fff001fee09 = 0x0;

    // 0x14080bbae: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bbb5: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080bbc2: mov qword ptr [rbp - 0x440], rax
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v10208;

    // 0x14080bc10: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v8619;

    // 0x14080bc24: mov qword ptr [rbp - 0x538], rdx
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint64_t*)0x7fff001fe8f8 = v10338;

    // 0x14080bc2b: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bc31: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080bc3f: mov qword ptr [rbp - 0x530], rax
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint64_t*)0x7fff001fe900 = v10396;

    // 0x14080bc70: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9881;

    // 0x14080bca2: mov dword ptr [rbp - 0x314], r9d
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint32_t*)0x7fff001feb1c = 0x0;

    // 0x14080bcb2: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bcbb: mov qword ptr [rbp - 0x548], rax
    *(uint8_t*)0x7fff001fe8ef = 0x0;
    *(uint8_t*)0x7fff001fe8ee = 0x0;
    *(uint8_t*)0x7fff001fe8ed = 0x0;
    *(uint8_t*)0x7fff001fe8ec = 0x0;
    *(uint8_t*)0x7fff001fe8eb = 0x0;
    *(uint8_t*)0x7fff001fe8ea = 0x0;
    *(uint8_t*)0x7fff001fe8e9 = 0x0;
    *(uint64_t*)0x7fff001fe8e8 = v10576;

    // 0x14080bcf6: mov qword ptr [rbp - 0x540], rdi
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint64_t*)0x7fff001fe8f0 = v10648;

    // 0x14080bd1c: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v10690;

    // 0x14080bd2c: mov dword ptr [rbp - 0x360], r9d
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x14080bd3a: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v10733;

    // 0x14080bd48: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bd51: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v10783;

    // 0x14080bdd9: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bde3: mov dword ptr [rbp - 0x348], edi
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x1;
    *(uint32_t*)0x7fff001feae8 = 0x1;

    // 0x14080bdf3: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v10823;

    // 0x14080be22: mov qword ptr [rbp - 0x2d0], r11
    *(uint8_t*)0x7fff001feb67 = 0x1f;
    *(uint8_t*)0x7fff001feb66 = 0xa8;
    *(uint8_t*)0x7fff001feb65 = 0xd;
    *(uint8_t*)0x7fff001feb64 = 0xe;
    *(uint8_t*)0x7fff001feb63 = 0x13;
    *(uint8_t*)0x7fff001feb62 = 0x93;
    *(uint8_t*)0x7fff001feb61 = 0x16;
    *(uint64_t*)0x7fff001feb60 = v10930;

    // 0x14080be35: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080be3e: mov dword ptr [rbp - 0x344], ecx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x1;
    *(uint32_t*)0x7fff001feaec = 0x1;

    // 0x14080be7d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080be88: mov dword ptr [rbp - 0x340], eax
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x1;
    *(uint32_t*)0x7fff001feaf0 = 0x1;

    // 0x14080beba: mov qword ptr [rbp - 0x570], rax
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v11212;

    // 0x14080bed1: mov qword ptr [rbp - 0x1a0], rdi
    *(uint64_t*)0x7fff001fec90 = v11255;

    // 0x14080bee1: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bee8: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080bef2: mov qword ptr [rbp - 0x568], r8
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v11321;

    // 0x14080bf35: mov qword ptr [rbp - 0x658], rdi
    *(uint8_t*)0x7fff001fe7df = 0x0;
    *(uint8_t*)0x7fff001fe7de = 0x0;
    *(uint8_t*)0x7fff001fe7dd = 0x0;
    *(uint8_t*)0x7fff001fe7dc = 0x0;
    *(uint8_t*)0x7fff001fe7db = 0x0;
    *(uint8_t*)0x7fff001fe7da = 0x0;
    *(uint8_t*)0x7fff001fe7d9 = 0x0;
    *(uint64_t*)0x7fff001fe7d8 = v11414;

    // 0x14080bf40: mov qword ptr [rbp - 0x550], r8
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint64_t*)0x7fff001fe8e0 = v11432;

    // 0x14080bf4e: mov qword ptr [rbp - 0x678], r12
    *(uint8_t*)0x7fff001fe7bf = 0x0;
    *(uint8_t*)0x7fff001fe7be = 0x0;
    *(uint8_t*)0x7fff001fe7bd = 0x7f;
    *(uint8_t*)0x7fff001fe7bc = 0xff;
    *(uint8_t*)0x7fff001fe7bb = 0x0;
    *(uint8_t*)0x7fff001fe7ba = 0x1f;
    *(uint8_t*)0x7fff001fe7b9 = 0xee;
    *(uint64_t*)0x7fff001fe7b8 = v8001;

    // 0x14080bf5f: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bf68: mov dword ptr [rbp - 0x364], ecx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint32_t*)0x7fff001feacc = 0x0;

    // 0x14080bf71: mov dword ptr [rbp - 0x318], ecx
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint8_t*)0x7fff001feb18 = 0x0;
    *(uint32_t*)0x7fff001feb18 = 0x0;

    // 0x14080bf7b: mov qword ptr [rbp - 0x660], rax
    *(uint8_t*)0x7fff001fe7d7 = 0x0;
    *(uint8_t*)0x7fff001fe7d6 = 0x0;
    *(uint8_t*)0x7fff001fe7d5 = 0x0;
    *(uint8_t*)0x7fff001fe7d4 = 0x0;
    *(uint8_t*)0x7fff001fe7d3 = 0x0;
    *(uint8_t*)0x7fff001fe7d2 = 0x0;
    *(uint8_t*)0x7fff001fe7d1 = 0x0;
    *(uint64_t*)0x7fff001fe7d0 = v11525;

    // 0x14080bfa1: mov qword ptr [rbp - 0x580], rcx
    *(uint8_t*)0x7fff001fe8b7 = 0x0;
    *(uint8_t*)0x7fff001fe8b6 = 0x0;
    *(uint8_t*)0x7fff001fe8b5 = 0x0;
    *(uint8_t*)0x7fff001fe8b4 = 0x0;
    *(uint8_t*)0x7fff001fe8b3 = 0x0;
    *(uint8_t*)0x7fff001fe8b2 = 0x0;
    *(uint8_t*)0x7fff001fe8b1 = 0x0;
    *(uint64_t*)0x7fff001fe8b0 = v11566;

    // 0x14080bfbd: mov dword ptr [rbp - 0x36c], r12d
    *(uint8_t*)0x7fff001feac7 = 0x91;
    *(uint8_t*)0x7fff001feac6 = 0xed;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint32_t*)0x7fff001feac4 = 0x91ed0000;

    // 0x14080bfce: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080bfd7: mov dword ptr [rbp - 0x1bc], eax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x14080bff8: mov dword ptr [rbp - 0x328], ecx
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint8_t*)0x7fff001feb08 = 0x0;
    *(uint32_t*)0x7fff001feb08 = 0x0;

    // 0x14080c01b: mov byte ptr [rbp - 0x26], cl
    *(uint8_t*)0x7fff001fee0a = 0x0;

    // 0x14080c01e: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c023: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c02f: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x14080c057: mov qword ptr [rbp - 0x588], r8
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint64_t*)0x7fff001fe8a8 = v11875;

    // 0x14080c081: mov byte ptr [rbp - 0x25], r15b
    *(uint8_t*)0x7fff001fee0b = 0x0;

    // 0x14080c085: cmp r15b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c08b: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c096: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v11997;

    // 0x14080c0ca: mov qword ptr [rbp - 0x560], rdi
    *(uint8_t*)0x7fff001fe8d7 = 0x0;
    *(uint8_t*)0x7fff001fe8d6 = 0x0;
    *(uint8_t*)0x7fff001fe8d5 = 0x0;
    *(uint8_t*)0x7fff001fe8d4 = 0x0;
    *(uint8_t*)0x7fff001fe8d3 = 0x0;
    *(uint8_t*)0x7fff001fe8d2 = 0x0;
    *(uint8_t*)0x7fff001fe8d1 = 0x0;
    *(uint64_t*)0x7fff001fe8d0 = v12059;

    // 0x14080c10d: mov byte ptr [rbp - 0x23], r15b
    *(uint8_t*)0x7fff001fee0d = 0x0;

    // 0x14080c111: cmp r15b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c117: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c125: mov qword ptr [rbp - 0x428], rax
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v12205;

    // 0x14080c14e: mov qword ptr [rbp - 0x528], rcx
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v12251;

    // 0x14080c187: mov byte ptr [rbp - 0x22], r8b
    *(uint8_t*)0x7fff001fee0e = 0x0;

    // 0x14080c18b: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c192: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c1a0: mov qword ptr [rbp - 0x410], rax
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v12386;

    // 0x14080c1cf: mov qword ptr [rbp - 0x578], r8
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x0;
    *(uint8_t*)0x7fff001fe8bc = 0x0;
    *(uint8_t*)0x7fff001fe8bb = 0x0;
    *(uint8_t*)0x7fff001fe8ba = 0x0;
    *(uint8_t*)0x7fff001fe8b9 = 0x0;
    *(uint64_t*)0x7fff001fe8b8 = v12448;

    // 0x14080c1fe: mov byte ptr [rbp - 0x24], r9b
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x14080c202: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c208: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c213: mov qword ptr [rbp - 0x430], rax
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v12570;

    // 0x14080c29c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c2a3: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v12736;

    // 0x14080c2b4: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v12612;

    // 0x14080c2e0: mov qword ptr [rbp - 0x2c8], rsi
    *(uint8_t*)0x7fff001feb6f = 0xb;
    *(uint8_t*)0x7fff001feb6e = 0xe9;
    *(uint8_t*)0x7fff001feb6d = 0x34;
    *(uint8_t*)0x7fff001feb6c = 0x37;
    *(uint8_t*)0x7fff001feb6b = 0xdf;
    *(uint8_t*)0x7fff001feb6a = 0x8;
    *(uint8_t*)0x7fff001feb69 = 0x67;
    *(uint64_t*)0x7fff001feb68 = v12708;

    // 0x14080c2f3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c2f9: mov dword ptr [rbp - 0x238], ecx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x1;
    *(uint32_t*)0x7fff001febf8 = 0x1;

    // 0x14080c33b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c342: mov dword ptr [rbp - 0x330], r15d
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint8_t*)0x7fff001feb00 = 0x1;
    *(uint32_t*)0x7fff001feb00 = 0x1;

    // 0x14080c360: mov dword ptr [rbp - 0x31c], ecx
    *(uint8_t*)0x7fff001feb17 = 0xe6;
    *(uint8_t*)0x7fff001feb16 = 0x31;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint32_t*)0x7fff001feb14 = 0xe6310000;

    // 0x14080c370: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c379: mov qword ptr [rbp - 0x590], rax
    *(uint8_t*)0x7fff001fe8a7 = 0x0;
    *(uint8_t*)0x7fff001fe8a6 = 0x0;
    *(uint8_t*)0x7fff001fe8a5 = 0x0;
    *(uint8_t*)0x7fff001fe8a4 = 0x0;
    *(uint8_t*)0x7fff001fe8a3 = 0xe6;
    *(uint8_t*)0x7fff001fe8a2 = 0x31;
    *(uint8_t*)0x7fff001fe8a1 = 0x0;
    *(uint64_t*)0x7fff001fe8a0 = v12994;

    // 0x14080c3a5: mov qword ptr [rbp - 0x670], r12
    *(uint8_t*)0x7fff001fe7c7 = 0x0;
    *(uint8_t*)0x7fff001fe7c6 = 0x0;
    *(uint8_t*)0x7fff001fe7c5 = 0x0;
    *(uint8_t*)0x7fff001fe7c4 = 0x0;
    *(uint8_t*)0x7fff001fe7c3 = 0x0;
    *(uint8_t*)0x7fff001fe7c2 = 0x0;
    *(uint8_t*)0x7fff001fe7c1 = 0x0;
    *(uint64_t*)0x7fff001fe7c0 = v13063;

    // 0x14080c3b0: mov qword ptr [rbp - 0x5a0], r10
    *(uint8_t*)0x7fff001fe897 = 0x0;
    *(uint8_t*)0x7fff001fe896 = 0x0;
    *(uint8_t*)0x7fff001fe895 = 0x0;
    *(uint8_t*)0x7fff001fe894 = 0x0;
    *(uint8_t*)0x7fff001fe893 = 0x0;
    *(uint8_t*)0x7fff001fe892 = 0x0;
    *(uint8_t*)0x7fff001fe891 = 0x0;
    *(uint64_t*)0x7fff001fe890 = v13081;

    // 0x14080c3ba: cmp r12b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c3d0: mov dword ptr [rbp - 0x370], edi
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint8_t*)0x7fff001feac0 = 0x0;
    *(uint32_t*)0x7fff001feac0 = 0x0;

    // 0x14080c3d9: mov dword ptr [rbp - 0x324], edi
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint32_t*)0x7fff001feb0c = 0x0;

    // 0x14080c3e3: mov qword ptr [rbp - 0x668], rcx
    *(uint8_t*)0x7fff001fe7cf = 0x0;
    *(uint8_t*)0x7fff001fe7ce = 0x0;
    *(uint8_t*)0x7fff001fe7cd = 0x0;
    *(uint8_t*)0x7fff001fe7cc = 0x0;
    *(uint8_t*)0x7fff001fe7cb = 0x0;
    *(uint8_t*)0x7fff001fe7ca = 0x0;
    *(uint8_t*)0x7fff001fe7c9 = 0x0;
    *(uint64_t*)0x7fff001fe7c8 = v13160;

    // 0x14080c404: mov dword ptr [rbp - 0x30c], esi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint32_t*)0x7fff001feb24 = 0x0;

    // 0x14080c426: mov qword ptr [rbp - 0x650], r8
    *(uint8_t*)0x7fff001fe7e7 = 0x0;
    *(uint8_t*)0x7fff001fe7e6 = 0x0;
    *(uint8_t*)0x7fff001fe7e5 = 0x0;
    *(uint8_t*)0x7fff001fe7e4 = 0x0;
    *(uint8_t*)0x7fff001fe7e3 = 0x0;
    *(uint8_t*)0x7fff001fe7e2 = 0x0;
    *(uint8_t*)0x7fff001fe7e1 = 0x0;
    *(uint64_t*)0x7fff001fe7e0 = v13259;

    // 0x14080c437: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c440: mov dword ptr [rbp - 0x1b8], eax
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x14080c480: mov dword ptr [rbp - 0x304], esi
    *(uint8_t*)0x7fff001feb2f = 0xe6;
    *(uint8_t*)0x7fff001feb2e = 0x31;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint32_t*)0x7fff001feb2c = 0xe6310000;

    // 0x14080c48e: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c497: mov dword ptr [rbp - 0x300], eax
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint8_t*)0x7fff001feb30 = 0x0;
    *(uint32_t*)0x7fff001feb30 = 0x0;

    // 0x14080c4cd: mov qword ptr [rbp - 0x510], rsi
    *(uint8_t*)0x7fff001fe927 = 0x0;
    *(uint8_t*)0x7fff001fe926 = 0x0;
    *(uint8_t*)0x7fff001fe925 = 0x0;
    *(uint8_t*)0x7fff001fe924 = 0x0;
    *(uint8_t*)0x7fff001fe923 = 0x0;
    *(uint8_t*)0x7fff001fe922 = 0x0;
    *(uint8_t*)0x7fff001fe921 = 0x0;
    *(uint64_t*)0x7fff001fe920 = v13507;

    // 0x14080c4f5: mov byte ptr [rbp - 0x1a], r8b
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x14080c4f9: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c4ff: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c50a: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v13624;

    // 0x14080c54f: mov dword ptr [rbp - 0x308], edi
    *(uint8_t*)0x7fff001feb2b = 0xe6;
    *(uint8_t*)0x7fff001feb2a = 0x31;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x0;
    *(uint32_t*)0x7fff001feb28 = 0xe6310000;

    // 0x14080c55b: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c563: mov qword ptr [rbp - 0x520], rax
    *(uint8_t*)0x7fff001fe917 = 0x0;
    *(uint8_t*)0x7fff001fe916 = 0x0;
    *(uint8_t*)0x7fff001fe915 = 0x0;
    *(uint8_t*)0x7fff001fe914 = 0x0;
    *(uint8_t*)0x7fff001fe913 = 0x0;
    *(uint8_t*)0x7fff001fe912 = 0x0;
    *(uint8_t*)0x7fff001fe911 = 0x0;
    *(uint64_t*)0x7fff001fe910 = v13760;

    // 0x14080c593: mov qword ptr [rbp - 0x518], rsi
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x0;
    *(uint64_t*)0x7fff001fe918 = v13824;

    // 0x14080c5c2: mov byte ptr [rbp - 0x1b], sil
    *(uint8_t*)0x7fff001fee15 = 0x0;

    // 0x14080c5c6: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c5cf: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080c5d9: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v13953;

    // 0x14080c60b: mov qword ptr [rbp - 0x558], rcx
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x0;
    *(uint8_t*)0x7fff001fe8db = 0x0;
    *(uint8_t*)0x7fff001fe8da = 0x0;
    *(uint8_t*)0x7fff001fe8d9 = 0x0;
    *(uint64_t*)0x7fff001fe8d8 = v14006;

    // 0x14080c62d: mov dword ptr [rbp - 0x368], edx
    *(uint8_t*)0x7fff001feacb = 0xe6;
    *(uint8_t*)0x7fff001feaca = 0x31;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint8_t*)0x7fff001feac8 = 0x0;
    *(uint32_t*)0x7fff001feac8 = 0xe6310000;

    // 0x14080c636: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c63f: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v14086;

    // 0x14080c6cd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c6d5: mov dword ptr [rbp - 0x33c], ecx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x1;
    *(uint32_t*)0x7fff001feaf4 = 0x1;

    // 0x14080c6eb: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v14179;

    // 0x14080c714: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0xda;
    *(uint8_t*)0x7fff001fecd6 = 0xea;
    *(uint8_t*)0x7fff001fecd5 = 0x73;
    *(uint8_t*)0x7fff001fecd4 = 0x26;
    *(uint8_t*)0x7fff001fecd3 = 0x23;
    *(uint8_t*)0x7fff001fecd2 = 0x31;
    *(uint8_t*)0x7fff001fecd1 = 0xa4;
    *(uint64_t*)0x7fff001fecd0 = v14217;

    // 0x14080c727: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c72f: mov dword ptr [rbp - 0x338], ecx
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x1;
    *(uint32_t*)0x7fff001feaf8 = 0x1;

    // 0x14080c76e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c779: mov dword ptr [rbp - 0x334], ecx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x1;
    *(uint32_t*)0x7fff001feafc = 0x1;

    // 0x14080c7ab: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14497;

    // 0x14080c7ef: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14587;

    // 0x14080c7fd: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v14614;

    // 0x14080c814: mov qword ptr [rbp - 0x508], rdx
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint64_t*)0x7fff001fe928 = v14643;

    // 0x14080c82e: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v14686;

    // 0x14080c838: mov dword ptr [rbp - 0x118], esi
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x14080c851: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14743;

    // 0x14080c873: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v14786;

    // 0x14080c891: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v14827;

    // 0x14080c916: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v14982;

    // 0x14080c927: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v15002;

    // 0x14080c936: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v15023;

    // 0x14080c948: mov qword ptr [rbp - 0x5c8], rcx
    *(uint8_t*)0x7fff001fe86f = 0x0;
    *(uint8_t*)0x7fff001fe86e = 0x0;
    *(uint8_t*)0x7fff001fe86d = 0x0;
    *(uint8_t*)0x7fff001fe86c = 0x0;
    *(uint8_t*)0x7fff001fe86b = 0x0;
    *(uint8_t*)0x7fff001fe86a = 0x0;
    *(uint8_t*)0x7fff001fe869 = 0x0;
    *(uint64_t*)0x7fff001fe868 = v15045;

    // 0x14080c962: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c969: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v15091;

    // 0x14080c974: mov qword ptr [rbp - 0x5e0], rsi
    *(uint8_t*)0x7fff001fe857 = 0x0;
    *(uint8_t*)0x7fff001fe856 = 0x0;
    *(uint8_t*)0x7fff001fe855 = 0x0;
    *(uint8_t*)0x7fff001fe854 = 0x0;
    *(uint8_t*)0x7fff001fe853 = 0x0;
    *(uint8_t*)0x7fff001fe852 = 0x0;
    *(uint8_t*)0x7fff001fe851 = 0x0;
    *(uint64_t*)0x7fff001fe850 = v15104;

    // 0x14080c985: mov qword ptr [rbp - 0x1f8], r15
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint64_t*)0x7fff001fec38 = v14921;

    // 0x14080c9b7: mov qword ptr [rbp - 0x2e0], r14
    *(uint64_t*)0x7fff001feb50 = v15063;

    // 0x14080c9ca: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080c9d3: mov qword ptr [rbp - 0x5e8], rcx
    *(uint8_t*)0x7fff001fe84f = 0x0;
    *(uint8_t*)0x7fff001fe84e = 0x0;
    *(uint8_t*)0x7fff001fe84d = 0x0;
    *(uint8_t*)0x7fff001fe84c = 0x0;
    *(uint8_t*)0x7fff001fe84b = 0x0;
    *(uint8_t*)0x7fff001fe84a = 0x0;
    *(uint8_t*)0x7fff001fe849 = 0x0;
    *(uint64_t*)0x7fff001fe848 = v15218;

    // 0x14080ca08: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v15280;

    // 0x14080ca22: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080ca2b: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v15328;

    // 0x14080ca39: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v15345;

    // 0x14080ca4a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v15367;

    // 0x14080ca5d: mov dword ptr [rbp - 0x2fc], ecx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint32_t*)0x7fff001feb34 = 0x0;

    // 0x14080ca6c: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v15419;

    // 0x14080ca83: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v15460;

    // 0x14080cac8: mov qword ptr [rbp - 0x188], r10
    *(uint64_t*)0x7fff001feca8 = v15543;

    // 0x14080caf3: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v15589;

    // 0x14080cb03: mov qword ptr [rbp - 0x610], rsi
    *(uint8_t*)0x7fff001fe827 = 0x0;
    *(uint8_t*)0x7fff001fe826 = 0x0;
    *(uint8_t*)0x7fff001fe825 = 0x0;
    *(uint8_t*)0x7fff001fe824 = 0x0;
    *(uint8_t*)0x7fff001fe823 = 0x0;
    *(uint8_t*)0x7fff001fe822 = 0x0;
    *(uint8_t*)0x7fff001fe821 = 0x0;
    *(uint64_t*)0x7fff001fe820 = v15616;

    // 0x14080cb11: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v15636;

    // 0x14080cb1f: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cb27: mov qword ptr [rbp - 0x3f8], rax
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v15686;

    // 0x14080cb5a: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v15756;

    // 0x14080cb89: mov dword ptr [rbp - 0x358], r10d
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint8_t*)0x7fff001fead8 = 0x0;
    *(uint32_t*)0x7fff001fead8 = 0x0;

    // 0x14080cb96: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14080cba2: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cbaa: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v15874;

    // 0x14080cbe4: mov qword ptr [rbp - 0x500], r10
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x0;
    *(uint8_t*)0x7fff001fe933 = 0x0;
    *(uint8_t*)0x7fff001fe932 = 0x0;
    *(uint8_t*)0x7fff001fe931 = 0x0;
    *(uint64_t*)0x7fff001fe930 = v15942;

    // 0x14080cc22: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cc28: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080cc33: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v16075;

    // 0x14080cc6f: mov qword ptr [rbp - 0x1e8], rbx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v16147;

    // 0x14080cc97: mov qword ptr [rbp - 0x648], r11
    *(uint8_t*)0x7fff001fe7ef = 0x0;
    *(uint8_t*)0x7fff001fe7ee = 0x0;
    *(uint8_t*)0x7fff001fe7ed = 0x0;
    *(uint8_t*)0x7fff001fe7ec = 0x0;
    *(uint8_t*)0x7fff001fe7eb = 0x0;
    *(uint8_t*)0x7fff001fe7ea = 0x0;
    *(uint8_t*)0x7fff001fe7e9 = 0x0;
    *(uint64_t*)0x7fff001fe7e8 = v16194;

    // 0x14080ccab: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080ccb4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v16246;

    // 0x14080cd36: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cd3f: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v16408;

    // 0x14080cd50: mov qword ptr [rbp - 0x2a8], r9
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v16275;

    // 0x14080cd7f: mov qword ptr [rbp - 0x2b0], rdi
    *(uint8_t*)0x7fff001feb87 = 0x3d;
    *(uint8_t*)0x7fff001feb86 = 0x4f;
    *(uint8_t*)0x7fff001feb85 = 0x39;
    *(uint8_t*)0x7fff001feb84 = 0x8;
    *(uint8_t*)0x7fff001feb83 = 0xce;
    *(uint8_t*)0x7fff001feb82 = 0xd5;
    *(uint8_t*)0x7fff001feb81 = 0xfc;
    *(uint64_t*)0x7fff001feb80 = v16369;

    // 0x14080cd92: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cdd1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cddf: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v16601;

    // 0x14080cde9: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v16619;

    // 0x14080cdf9: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x14080ce0c: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080ce12: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080ce1e: mov dword ptr [rbp - 0xf4], esi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x14080ce48: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v16791;

    // 0x14080ce55: mov qword ptr [rbp - 0x4f0], rcx
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v16808;

    // 0x14080ce68: mov dword ptr [rbp - 0x120], esi
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x14080ce7a: mov byte ptr [rbp - 0x1c], bl
    *(uint8_t*)0x7fff001fee14 = 0x0;

    // 0x14080ce7d: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080ce82: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080ce8e: mov qword ptr [rbp - 0x3c8], rcx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v16915;

    // 0x14080ce98: mov dword ptr [rbp - 0x2f8], ecx
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint8_t*)0x7fff001feb38 = 0x0;
    *(uint32_t*)0x7fff001feb38 = 0x0;

    // 0x14080cea1: mov qword ptr [rbp - 0x618], rax
    *(uint8_t*)0x7fff001fe81f = 0x0;
    *(uint8_t*)0x7fff001fe81e = 0x0;
    *(uint8_t*)0x7fff001fe81d = 0x0;
    *(uint8_t*)0x7fff001fe81c = 0x0;
    *(uint8_t*)0x7fff001fe81b = 0x0;
    *(uint8_t*)0x7fff001fe81a = 0x0;
    *(uint8_t*)0x7fff001fe819 = 0x0;
    *(uint64_t*)0x7fff001fe818 = v16942;

    // 0x14080cecf: mov qword ptr [rbp - 0x390], rdx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v16999;

    // 0x14080cf0d: mov byte ptr [rbp - 0x1e], bl
    *(uint8_t*)0x7fff001fee12 = 0x0;

    // 0x14080cf10: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cf16: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080cf23: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v17145;

    // 0x14080cf54: mov qword ptr [rbp - 0x1d0], r10
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v17209;

    // 0x14080cf87: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080cf8d: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080cf9a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17337;

    // 0x14080cfd6: mov qword ptr [rbp - 0x4f8], r11
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v17416;

    // 0x14080cfe4: mov qword ptr [rbp - 0x5f0], rsi
    *(uint8_t*)0x7fff001fe847 = 0x0;
    *(uint8_t*)0x7fff001fe846 = 0x0;
    *(uint8_t*)0x7fff001fe845 = 0x0;
    *(uint8_t*)0x7fff001fe844 = 0x0;
    *(uint8_t*)0x7fff001fe843 = 0x0;
    *(uint8_t*)0x7fff001fe842 = 0x0;
    *(uint8_t*)0x7fff001fe841 = 0x0;
    *(uint64_t*)0x7fff001fe840 = v17429;

    // 0x14080cfef: mov qword ptr [rbp - 0x290], r11
    *(uint64_t*)0x7fff001feba0 = v17449;

    // 0x14080d003: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d00c: mov qword ptr [rbp - 0x3d0], rax
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v17506;

    // 0x14080d017: mov qword ptr [rbp - 0x278], rax
    *(uint64_t*)0x7fff001febb8 = v17519;

    // 0x14080d04f: mov dword ptr [rbp - 0x280], esi
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x14080d059: mov qword ptr [rbp - 0x270], r11
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v17590;

    // 0x14080d079: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d082: mov qword ptr [rbp - 0x4d8], rax
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v17656;

    // 0x14080d08d: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v17669;

    // 0x14080d0b6: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v17722;

    // 0x14080d0e2: mov byte ptr [rbp - 0x21], bl
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x14080d0e5: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d0e9: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080d0f3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17837;

    // 0x14080d129: mov qword ptr [rbp - 0x380], r10
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v17907;

    // 0x14080d151: mov qword ptr [rbp - 0x5f8], rsi
    *(uint8_t*)0x7fff001fe83f = 0x0;
    *(uint8_t*)0x7fff001fe83e = 0x0;
    *(uint8_t*)0x7fff001fe83d = 0x0;
    *(uint8_t*)0x7fff001fe83c = 0x0;
    *(uint8_t*)0x7fff001fe83b = 0x0;
    *(uint8_t*)0x7fff001fe83a = 0x0;
    *(uint8_t*)0x7fff001fe839 = 0x0;
    *(uint64_t*)0x7fff001fe838 = v17954;

    // 0x14080d163: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d16b: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v18004;

    // 0x14080d1f6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d1fc: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v18172;

    // 0x14080d20d: mov qword ptr [rbp - 0x298], rbx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v18046;

    // 0x14080d236: mov qword ptr [rbp - 0x2a0], r11
    *(uint8_t*)0x7fff001feb97 = 0xfb;
    *(uint8_t*)0x7fff001feb96 = 0xb0;
    *(uint8_t*)0x7fff001feb95 = 0xd6;
    *(uint8_t*)0x7fff001feb94 = 0x70;
    *(uint8_t*)0x7fff001feb93 = 0xf0;
    *(uint8_t*)0x7fff001feb92 = 0x8c;
    *(uint8_t*)0x7fff001feb91 = 0x99;
    *(uint64_t*)0x7fff001feb90 = v18133;

    // 0x14080d24c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d252: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v18282;

    // 0x14080d291: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d297: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v18370;

    // 0x14080d2c0: mov dword ptr [rbp - 0x140], esi
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x14080d2db: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d2e0: mov byte ptr [rbp - 0x288], al
    *(uint8_t*)0x7fff001feba8 = 0x0;

    // 0x14080d2fe: mov qword ptr [rbp - 0x3c0], r10
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v18523;

    // 0x14080d323: mov dword ptr [rbp - 0x2ec], esi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint32_t*)0x7fff001feb44 = 0x0;

    // 0x14080d338: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d340: mov dword ptr [rbp - 0x2e8], eax
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x14080d367: mov dword ptr [rbp - 0x2e4], ebx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint32_t*)0x7fff001feb4c = 0x0;

    // 0x14080d37c: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v17074;

    // 0x14080d39a: mov byte ptr [rbp - 0x19], bl
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x14080d39d: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d3a3: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080d3b0: mov dword ptr [rbp - 0x1b4], eax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x14080d3dd: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v18886;

    // 0x14080d40c: mov byte ptr [rbp - 0x1f], bl
    *(uint8_t*)0x7fff001fee11 = 0x0;

    // 0x14080d40f: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d413: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080d41e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19007;

    // 0x14080d443: mov qword ptr [rbp - 0x398], r8
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v19066;

    // 0x14080d45a: mov dword ptr [rbp - 0x35c], r10d
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint32_t*)0x7fff001fead4 = 0x0;

    // 0x14080d464: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d46d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19139;

    // 0x14080d494: mov qword ptr [rbp - 0x378], rsi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v19192;

    // 0x14080d4c1: mov byte ptr [rbp - 0x1d], bl
    *(uint8_t*)0x7fff001fee13 = 0x0;

    // 0x14080d4c4: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d4c9: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14080d4d5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19307;

    // 0x14080d50a: mov qword ptr [rbp - 0x4d0], rsi
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v19382;

    // 0x14080d514: mov dword ptr [rbp - 0x310], edx
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint8_t*)0x7fff001feb20 = 0x0;
    *(uint32_t*)0x7fff001feb20 = 0x0;

    // 0x14080d51e: mov qword ptr [rbp - 0x4c8], rsi
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x0;
    *(uint64_t*)0x7fff001fe968 = v19409;

    // 0x14080d53c: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d544: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v19473;

    // 0x14080d558: mov qword ptr [rbp - 0x4c0], rsi
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v19494;

    // 0x14080d580: mov qword ptr [rbp - 0x4e0], r9
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v19540;

    // 0x14080d5a3: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19585;

    // 0x14080d5aa: cmp r12b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d5bc: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v19626;

    // 0x14080d647: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d650: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v19798;

    // 0x14080d664: mov qword ptr [rbp - 0x260], r15
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v19712;

    // 0x14080d693: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = 0x6;
    *(uint8_t*)0x7fff001febde = 0x3e;
    *(uint8_t*)0x7fff001febdd = 0x3d;
    *(uint8_t*)0x7fff001febdc = 0x2c;
    *(uint8_t*)0x7fff001febdb = 0xfd;
    *(uint8_t*)0x7fff001febda = 0x32;
    *(uint8_t*)0x7fff001febd9 = 0xf1;
    *(uint64_t*)0x7fff001febd8 = v19779;

    // 0x14080d6a6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d6af: mov qword ptr [rbp - 0x5b8], rcx
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x0;
    *(uint8_t*)0x7fff001fe87b = 0x0;
    *(uint8_t*)0x7fff001fe87a = 0x0;
    *(uint8_t*)0x7fff001fe879 = 0x0;
    *(uint64_t*)0x7fff001fe878 = v19914;

    // 0x14080d6ef: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080d6fa: mov qword ptr [rbp - 0x5b0], rax
    *(uint8_t*)0x7fff001fe887 = 0x0;
    *(uint8_t*)0x7fff001fe886 = 0x0;
    *(uint8_t*)0x7fff001fe885 = 0x0;
    *(uint8_t*)0x7fff001fe884 = 0x0;
    *(uint8_t*)0x7fff001fe883 = 0x0;
    *(uint8_t*)0x7fff001fe882 = 0x0;
    *(uint8_t*)0x7fff001fe881 = 0x0;
    *(uint64_t*)0x7fff001fe880 = v19999;

    // 0x14080d70b: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v20021;

    // 0x14080d724: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v20055;

    // 0x14080d72b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20073;

    // 0x14080d768: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v20154;

    // 0x14080d778: cmp qword ptr [rbp - 0x30], rax
    *(bytes<0>*)<sym> = 0x784993bd48b0a29a;

    // 0x14080d77f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v20190;

    // 0x14080d7ea: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v20304;

    // 0x14080d812: mov qword ptr [rbp - 0x170], rbx
    *(uint64_t*)0x7fff001fecc0 = v20351;

    // 0x14080d827: mov qword ptr [rbp - 0x168], rbx
    *(uint64_t*)0x7fff001fecc8 = v20382;

    // 0x14080d842: mov qword ptr [rbp - 0x4b8], rbx
    *(uint8_t*)0x7fff001fe97f = 0xee;
    *(uint8_t*)0x7fff001fe97e = 0x82;
    *(uint8_t*)0x7fff001fe97d = 0x6;
    *(uint8_t*)0x7fff001fe97c = 0xa5;
    *(uint8_t*)0x7fff001fe97b = 0xe6;
    *(uint8_t*)0x7fff001fe97a = 0xc1;
    *(uint8_t*)0x7fff001fe979 = 0x5f;
    *(uint64_t*)0x7fff001fe978 = v20411;

    // 0x14080d857: mov qword ptr [rbp - 0x4b0], rbx
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x3;
    *(uint8_t*)0x7fff001fe981 = 0xba;
    *(uint64_t*)0x7fff001fe980 = v20442;

    // 0x14080d872: mov qword ptr [rbp - 0x4a8], rbx
    *(uint8_t*)0x7fff001fe98f = 0x6b;
    *(uint8_t*)0x7fff001fe98e = 0xba;
    *(uint8_t*)0x7fff001fe98d = 0x1a;
    *(uint8_t*)0x7fff001fe98c = 0x4c;
    *(uint8_t*)0x7fff001fe98b = 0x1;
    *(uint8_t*)0x7fff001fe98a = 0x91;
    *(uint8_t*)0x7fff001fe989 = 0x89;
    *(uint64_t*)0x7fff001fe988 = v20471;

    // 0x14080d887: mov qword ptr [rbp - 0x4a0], rbx
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x1;
    *(uint8_t*)0x7fff001fe992 = 0xae;
    *(uint8_t*)0x7fff001fe991 = 0xe8;
    *(uint64_t*)0x7fff001fe990 = v20502;

    // 0x14080d89f: mov qword ptr [rbp - 0x498], r11
    *(uint8_t*)0x7fff001fe99f = 0x71;
    *(uint8_t*)0x7fff001fe99e = 0x52;
    *(uint8_t*)0x7fff001fe99d = 0xc5;
    *(uint8_t*)0x7fff001fe99c = 0xf1;
    *(uint8_t*)0x7fff001fe99b = 0x3;
    *(uint8_t*)0x7fff001fe99a = 0x91;
    *(uint8_t*)0x7fff001fe999 = 0xaf;
    *(uint64_t*)0x7fff001fe998 = v20529;

    // 0x14080d8b4: mov qword ptr [rbp - 0x490], r11
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0xe2;
    *(uint8_t*)0x7fff001fe9a1 = 0xa5;
    *(uint64_t*)0x7fff001fe9a0 = v20560;

    // 0x14080d8d2: mov dword ptr [rbp - 0x2f4], ecx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint32_t*)0x7fff001feb3c = 0x0;

    // 0x14080d9b1: mov qword ptr [rbp - 0x488], r15
    *(uint8_t*)0x7fff001fe9af = 0x14;
    *(uint8_t*)0x7fff001fe9ae = 0x8;
    *(uint8_t*)0x7fff001fe9ad = 0xc2;
    *(uint8_t*)0x7fff001fe9ac = 0xae;
    *(uint8_t*)0x7fff001fe9ab = 0xd4;
    *(uint8_t*)0x7fff001fe9aa = 0x4f;
    *(uint8_t*)0x7fff001fe9a9 = 0x70;
    *(uint64_t*)0x7fff001fe9a8 = v20846;

    // 0x14080d9c6: mov qword ptr [rbp - 0x480], r15
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0xa;
    *(uint8_t*)0x7fff001fe9b2 = 0x4;
    *(uint8_t*)0x7fff001fe9b1 = 0x61;
    *(uint64_t*)0x7fff001fe9b0 = v20877;

    // 0x14080d9e1: mov qword ptr [rbp - 0x478], r15
    *(uint8_t*)0x7fff001fe9bf = 0x45;
    *(uint8_t*)0x7fff001fe9be = 0xfb;
    *(uint8_t*)0x7fff001fe9bd = 0xc1;
    *(uint8_t*)0x7fff001fe9bc = 0xe3;
    *(uint8_t*)0x7fff001fe9bb = 0x44;
    *(uint8_t*)0x7fff001fe9ba = 0x9e;
    *(uint8_t*)0x7fff001fe9b9 = 0xf9;
    *(uint64_t*)0x7fff001fe9b8 = v20906;

    // 0x14080d9f6: mov qword ptr [rbp - 0x470], r15
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x4;
    *(uint8_t*)0x7fff001fe9c2 = 0x5f;
    *(uint8_t*)0x7fff001fe9c1 = 0xbc;
    *(uint64_t*)0x7fff001fe9c0 = v20937;

    // 0x14080da11: mov qword ptr [rbp - 0x468], r15
    *(uint8_t*)0x7fff001fe9cf = 0x16;
    *(uint8_t*)0x7fff001fe9ce = 0x9d;
    *(uint8_t*)0x7fff001fe9cd = 0x65;
    *(uint8_t*)0x7fff001fe9cc = 0xe2;
    *(uint8_t*)0x7fff001fe9cb = 0xad;
    *(uint8_t*)0x7fff001fe9ca = 0x84;
    *(uint8_t*)0x7fff001fe9c9 = 0x4;
    *(uint64_t*)0x7fff001fe9c8 = v20966;

    // 0x14080da26: mov qword ptr [rbp - 0x460], r15
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0xb;
    *(uint8_t*)0x7fff001fe9d2 = 0x4e;
    *(uint8_t*)0x7fff001fe9d1 = 0xb2;
    *(uint64_t*)0x7fff001fe9d0 = v20997;

    // 0x14080da4f: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x2;
    *(uint8_t*)0x7fff001fe9da = 0x98;
    *(uint8_t*)0x7fff001fe9d9 = 0x5;
    *(uint64_t*)0x7fff001fe9d8 = v21046;

    // 0x14080da69: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v21081;

    // 0x14080da7b: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v21096;

    // 0x14080da90: mov dword ptr [rbp - 0x2f0], r12d
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x14080daf4: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v21246;

    // 0x14080db09: mov qword ptr [rbp - 0x4e8], rcx
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v21273;

    // 0x14080db78: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v21424;

    // 0x14080dba1: mov qword ptr [rbp - 0x150], r10
    *(uint64_t*)0x7fff001fece0 = v21473;

    // 0x14080dc0b: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fe79f = 0x0;
    *(uint8_t*)0x7fff001fe79e = 0x0;
    *(uint8_t*)0x7fff001fe79d = 0x0;
    *(uint8_t*)0x7fff001fe79c = 0x0;
    *(uint8_t*)0x7fff001fe79b = 0x0;
    *(uint8_t*)0x7fff001fe79a = 0x0;
    *(uint8_t*)0x7fff001fe799 = 0x0;
    *(uint8_t*)0x7fff001fe798 = 0x0;
    *(uint8_t*)0x7fff001fe797 = 0x0;
    *(uint8_t*)0x7fff001fe796 = 0x0;
    *(uint8_t*)0x7fff001fe795 = 0x0;
    *(uint8_t*)0x7fff001fe794 = 0x0;
    *(uint8_t*)0x7fff001fe793 = 0x0;
    *(uint8_t*)0x7fff001fe792 = 0x0;
    *(uint8_t*)0x7fff001fe791 = 0x0;
    *(uint128_t*)0x7fff001fe790 = 0x0;

    // 0x14080dc44: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xa1;
    *(uint8_t*)0x7fff001fedfe = 0xfa;
    *(uint8_t*)0x7fff001fedfd = 0x9;
    *(uint8_t*)0x7fff001fedfc = 0xc8;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x4c;
    *(uint8_t*)0x7fff001fedf9 = 0xaf;
    *(uint64_t*)0x7fff001fedf8 = v21647;

    // 0x14080dc6e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v21695;

    // 0x14080dcf5: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x1c;
    *(uint8_t*)0x7fff001fecee = 0xcf;
    *(uint8_t*)0x7fff001feced = 0x76;
    *(uint8_t*)0x7fff001fecec = 0x89;
    *(uint8_t*)0x7fff001feceb = 0x18;
    *(uint8_t*)0x7fff001fecea = 0xb4;
    *(uint8_t*)0x7fff001fece9 = 0xda;
    *(uint64_t*)0x7fff001fece8 = v21856;

    // 0x14080dd06: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v21877;

    // 0x14080dd27: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v21915;

    // 0x14080df01: and qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = 0x0;

    // 0x14080df14: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080df3b: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v22350;

    // 0x14080df45: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v22368;

    // 0x14080df5a: mov dword ptr [rbp - 0x270], r8d
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x14080e194: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v23041;

    // 0x14080e1ca: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf0;
    *(uint64_t*)0x7fff001fecc0 = v23104;

    // 0x14080e269: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x6;
    *(uint8_t*)0x7fff001fecc9 = 0x7e;
    *(uint64_t*)0x7fff001fecc8 = v23270;

    // 0x14080e338: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0xaa;
    *(uint8_t*)0x7fff001fee2e = 0xd3;
    *(uint8_t*)0x7fff001fee2d = 0x4;
    *(uint8_t*)0x7fff001fee2c = 0xe0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x64;
    *(uint8_t*)0x7fff001fee29 = 0xec;
    *(uint64_t*)0x7fff001fee28 = v23509;

    // 0x14080e39f: mov qword ptr [rbp - 0x2e0], r9
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v23634;

    // 0x14080e3b3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xf8;
    *(uint8_t*)0x7fff001fee26 = 0xfd;
    *(uint8_t*)0x7fff001fee25 = 0xf4;
    *(uint8_t*)0x7fff001fee24 = 0xe2;
    *(uint8_t*)0x7fff001fee23 = 0xb6;
    *(uint8_t*)0x7fff001fee22 = 0x96;
    *(uint8_t*)0x7fff001fee21 = 0x35;
    *(uint64_t*)0x7fff001fee20 = v23651;

    // 0x14080e3c6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd09813fdc8082c0a;

    // 0x14080e3cf: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v23694;

    // 0x14080e40f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x12d3d03eb7dbb3f2;

    // 0x14080e415: mov byte ptr [rbp - 0xf4], bl
    *(uint8_t*)0x7fff001fed3c = 0x0;

    // 0x14080e45b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9eab26b83cac13f5;

    // 0x14080e461: mov dword ptr [rbp - 0x1f8], edx
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x14080e47f: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x33;
    *(uint8_t*)0x7fff001feda6 = 0xa8;
    *(uint8_t*)0x7fff001feda5 = 0x69;
    *(uint8_t*)0x7fff001feda4 = 0x36;
    *(uint8_t*)0x7fff001feda3 = 0xd7;
    *(uint8_t*)0x7fff001feda2 = 0x5d;
    *(uint8_t*)0x7fff001feda1 = 0xf5;
    *(uint64_t*)0x7fff001feda0 = v23887;

    // 0x14080e4ac: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x4c;
    *(uint8_t*)0x7fff001fed76 = 0x76;
    *(uint8_t*)0x7fff001fed75 = 0x6c;
    *(uint8_t*)0x7fff001fed74 = 0x11;
    *(uint8_t*)0x7fff001fed73 = 0xe1;
    *(uint8_t*)0x7fff001fed72 = 0x5e;
    *(uint8_t*)0x7fff001fed71 = 0x7d;
    *(uint64_t*)0x7fff001fed70 = v23936;

    // 0x14080e4d9: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x25;
    *(uint8_t*)0x7fff001fed7e = 0xcf;
    *(uint8_t*)0x7fff001fed7d = 0x19;
    *(uint8_t*)0x7fff001fed7c = 0xf0;
    *(uint8_t*)0x7fff001fed7b = 0x5b;
    *(uint8_t*)0x7fff001fed7a = 0xdc;
    *(uint8_t*)0x7fff001fed79 = 0xb3;
    *(uint64_t*)0x7fff001fed78 = v23985;

    // 0x14080e509: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x67;
    *(uint8_t*)0x7fff001fedae = 0x5;
    *(uint8_t*)0x7fff001fedad = 0x7d;
    *(uint8_t*)0x7fff001fedac = 0xb8;
    *(uint8_t*)0x7fff001fedab = 0x2d;
    *(uint8_t*)0x7fff001fedaa = 0x4d;
    *(uint8_t*)0x7fff001feda9 = 0x3;
    *(uint64_t*)0x7fff001feda8 = v24036;
```
