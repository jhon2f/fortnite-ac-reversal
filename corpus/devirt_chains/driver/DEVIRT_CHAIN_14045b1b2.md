# Devirtualized pseudocode — chain driver_14045b1b2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045b1b2` |
| seed | `0xe37ffedb6ab950d2` |
| insns_emulated | `3790` |
| expected_insns | `1131` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7d08dd05468977f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1060 |
| raw mem_writes | 6475 |
| stmts after lifting | 2425 |
| constant-only writes before fold | 1080 |
| constant-only writes after fold  | 1080 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 580 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x7d08dd05468963aa
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7d08dd05468977f6
```

## CSE common sub-expressions

```
    t1 = (v2824 - v2818)
    t2 = concat(extract<63:8>(v2403), 0x0)
    t3 = (v2970 * v2805)
    t4 = (v3215 - v3202)
    t5 = (v3553 * v3013)
    t6 = concat(v3111, v3112, v3113, v3114, v3659, v3660, v3661, v3662)
    t7 = (v4169 - v4019)
    t8 = (v4785 ^ v4781)
    t9 = (v4787 * v4781)
   t10 = (v4798 >> 0x3c)
   t11 = (v4807 >> 0x20)
   t12 = (v4809 >> (zext<64>(extract<7:0>(v4800)) & 0x3f))
   t13 = (v4816 ^ v4794)
   t14 = (v4832 ^ v4830)
   t15 = (v4834 * v4830)
   t16 = (v4845 >> 0x3c)
   t17 = (v4854 >> 0x20)
   t18 = (v4856 >> (zext<64>(extract<7:0>(v4847)) & 0x3f))
   t19 = (v4823 * v4781)
   t20 = (v4863 ^ v4841)
   t21 = (v4874 * v4830)
   t22 = (v4870 ^ v4881)
   t23 = (v4894 ^ v4892)
   t24 = (v4898 * v4892)
   t25 = (v4909 >> 0x3c)
   t26 = (v4918 >> 0x20)
   t27 = (v4920 >> (zext<64>(extract<7:0>(v4911)) & 0x3f))
   t28 = (v4934 + v4885)
   t29 = (v4927 ^ v4905)
   t30 = (v4944 * v4892)
   t31 = (v4951 ^ v4881)
   t32 = (v4962 ^ v4955)
   t33 = (v4973 ^ v4971)
   t34 = (v4975 * v4971)
   t35 = (v4986 >> 0x3c)
   t36 = (v4995 >> 0x20)
   t37 = (v4997 >> (zext<64>(extract<7:0>(v4988)) & 0x3f))
   t38 = (v5004 ^ v4982)
   t39 = (v5011 * v4971)
   t40 = (v5018 ^ v4881)
   t41 = (v5029 ^ v5022)
   t42 = (v5031 | v4964)
   t43 = concat(0x0, ((v5050 == 1) ? 0x1 : 0x0))
   t44 = (v5056 ^ v5054)
   t45 = (v5058 * v5054)
   t46 = (v5069 >> 0x3c)
   t47 = (v5078 >> 0x20)
   t48 = (v5080 >> (zext<64>(extract<7:0>(v5071)) & 0x3f))
   t49 = (v5087 ^ v5065)
   t50 = (v5094 * v5054)
   t51 = (v5101 ^ v4881)
   t52 = concat(0x0, ((v5120 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v5126)
   t54 = (v5151 ^ v5147)
   t55 = (v5153 * v5147)
   t56 = (v5164 >> 0x3c)
   t57 = (v5173 >> 0x20)
   t58 = (v5175 >> (zext<64>(extract<7:0>(v5166)) & 0x3f))
   t59 = (v5182 ^ v5160)
   t60 = (v5198 ^ v5196)
   t61 = (v5202 * v5196)
   t62 = (v5213 >> 0x3c)
   t63 = (v5222 >> 0x20)
   t64 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
   t65 = (v5189 * v5147)
   t66 = (v5231 ^ v5209)
   t67 = (v5242 * v5196)
   t68 = (v5238 ^ v5249)
   t69 = (v5262 ^ v5260)
   t70 = (v5264 * v5260)
   t71 = (v5275 >> 0x3c)
   t72 = (v5284 >> 0x20)
   t73 = (v5286 >> (zext<64>(extract<7:0>(v5277)) & 0x3f))
   t74 = (v5300 ^ v5253)
   t75 = (v5293 ^ v5271)
   t76 = (v5322 * v5260)
   t77 = (v5329 ^ v5249)
   t78 = (v5340 ^ v5333)
   t79 = (v4936 * v5134)
   t80 = (v5388 - v5360)
   t81 = (v5402 | v5342)
   t82 = concat(extract<63:8>(v5309), ((v5409 == 1) ? 0x1 : 0x0))
   t83 = (v5415 ^ v5413)
   t84 = (v5417 * v5413)
   t85 = (v5428 >> 0x3c)
   t86 = (v5437 >> 0x20)
   t87 = (v5439 >> (zext<64>(extract<7:0>(v5430)) & 0x3f))
   t88 = (v5446 ^ v5424)
   t89 = (v5453 * v5413)
   t90 = concat(0x0, (0x1 & ((v5409 == 1) ? 0x1 : 0x0)))
   t91 = (v5460 ^ v5249)
   t92 = (v5480 ^ v5473)
   t93 = concat(0x0, ((v5487 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v5505)
   t95 = zext<?>(v5508)
   t96 = (v5531 ^ v5529)
   t97 = (v5533 * v5529)
   t98 = (v5544 >> 0x3c)
   t99 = (v5553 >> 0x20)
  t100 = (v5555 >> (zext<64>(extract<7:0>(v5546)) & 0x3f))
  t101 = (v5562 ^ v5540)
  t102 = (v5569 * v5529)
  t103 = (v5576 ^ v5249)
  t104 = (v5398 + v5360)
  t105 = (v5580 - v5587)
  t106 = (v5603 + v5595)
  t107 = (v5605 * v5516)
  t108 = (v5878 + v5587)
  t109 = (v6042 - v5925)
  t110 = (v6056 - v5925)
  t111 = (v6058 - v6052)
  t112 = (v6078 ^ v6074)
  t113 = (v6080 * v6074)
  t114 = (v6091 >> 0x3c)
  t115 = (v6100 >> 0x20)
  t116 = (v6102 >> (zext<64>(extract<7:0>(v6093)) & 0x3f))
  t117 = (v6116 + v6066)
  t118 = (v6109 ^ v6087)
  t119 = (v6126 * v6074)
  t120 = (v6139 ^ v6137)
  t121 = (v6141 * v6137)
  t122 = (v6152 >> 0x3c)
  t123 = (v6161 >> 0x20)
  t124 = (v6163 >> (zext<64>(extract<7:0>(v6154)) & 0x3f))
  t125 = (v6170 ^ v6148)
  t126 = (v6177 * v6137)
  t127 = (v6184 ^ v6133)
  t128 = (v6195 ^ v6188)
  t129 = (v6206 ^ v6204)
  t130 = (v6208 * v6204)
  t131 = (v6219 >> 0x3c)
  t132 = (v6228 >> 0x20)
  t133 = (v6230 >> (zext<64>(extract<7:0>(v6221)) & 0x3f))
  t134 = (v6237 ^ v6215)
  t135 = (v6244 * v6204)
  t136 = (v6251 ^ v6133)
  t137 = (v6262 ^ v6255)
  t138 = (v6052 + v6271)
  t139 = (v6286 + v5925)
  t140 = (v6296 - v6288)
  t141 = (v6264 | v6197)
  t142 = concat(extract<63:8>(v6197), ((v6328 == 1) ? 0x1 : 0x0))
  t143 = (v6334 ^ v6332)
  t144 = (v6336 * v6332)
  t145 = (v6347 >> 0x3c)
  t146 = (v6356 >> 0x20)
  t147 = (v6358 >> (zext<64>(extract<7:0>(v6349)) & 0x3f))
  t148 = concat(extract<63:8>(v6197), (((v6328 == 1) ? 0x1 : 0x0) & 0x1))
  t149 = (v6365 ^ v6343)
  t150 = (v6379 * v6332)
  t151 = (v6386 ^ v6133)
  t152 = concat(0x0, ((v6412 == 1) ? 0x1 : 0x0))
  t153 = (v6076 ^ v6416)
  t154 = (v6418 * v6416)
  t155 = (v6429 >> 0x3c)
  t156 = (v6438 >> 0x20)
  t157 = (v6440 >> (zext<64>(extract<7:0>(v6431)) & 0x3f))
  t158 = zext<?>(v6455)
  t159 = zext<?>(v6458)
  t160 = (v6447 ^ v6425)
  t161 = (v6468 * v6416)
  t162 = (v6475 ^ v6133)
  t163 = (v6497 - v5925)
  t164 = (v6499 - v6052)
  t165 = (v6507 - v6271)
  t166 = (v6515 - v6319)
  t167 = (v6531 + v6523)
  t168 = (v6288 + v2792)
  t169 = (v6541 + v6319)
  t170 = (v6557 + v6549)
  t171 = (v6588 >> 0x4)
  t172 = (v6533 * v6466)
  t173 = (v6567 + v6610)
  t174 = (v6590 - v6633)
  t175 = (v6662 >> 0x1a)
  t176 = (v6673 | v5370)
  t177 = (v6635 * v6675)
  t178 = (v6633 + v6682)
  t179 = (v6666 - v6699)
  t180 = (v6682 + v6711)
  t181 = (v6725 - v6699)
  t182 = (v6727 - v6711)
  t183 = (v6711 + v6699)
  t184 = -(v6715)
  t185 = (v6735 - v6761)
  t186 = (v6743 + v6761)
  t187 = (v6597 | v6306)
  t188 = (v6765 * v6781)
  t189 = (v6773 + v6788)
  t190 = (v6815 - v6817)
  t191 = (v6827 | v6759)
  t192 = (v6882 | v5302)
  t193 = (v6884 | v5342)
  t194 = concat(extract<63:8>(v6891), ((v6896 == 0) ? 0x1 : 0x0))
  t195 = concat(extract<63:8>(v6891), (((v6896 == 0) ? 0x1 : 0x0) & 0xe2))
  t196 = zext<?>(v6915)
  t197 = (v6951 * v6819)
  t198 = (v6958 + v6817)
  t199 = (v6983 - v6981)
  t200 = (v6993 | v5127)
  t201 = (v6995 * v6985)
  t202 = -(v6981)
  t203 = (v7008 - v7002)
  t204 = (v6985 - v7002)
  t205 = (v7002 + v6981)
  t206 = (v7032 + v7044)
  t207 = (v7024 - v7044)
  t208 = (v7064 * v6938)
  t209 = (v7066 + v7048)
  t210 = zext<?>(v7091)
  t211 = (v7092 * v7110)
  t212 = (v7118 * v7116)
  t213 = (v7120 + v3555)
  t214 = (v7112 * v7132)
  t215 = (v7138 * v7110)
  t216 = (v7110 * v7116)
  t217 = (v7140 + v7134)
  t218 = (v7144 + v7134)
  t219 = (v7124 + v7166)
  t220 = (v7164 - v7166)
  t221 = (v7178 * v6781)
  t222 = (v7186 + v7170)
  t223 = zext<?>(v7211)
  t224 = zext<?>(v7216)
  t225 = zext<?>(v7224)
  t226 = zext<?>(v7229)
  t227 = zext<?>(v7240)
  t228 = zext<?>(v7243)
  t229 = zext<?>(v7251)
  t230 = zext<?>(v7259)
  t231 = (v7267 >> 0x1c)
  t232 = zext<?>(v7276)
  t233 = zext<?>(v7279)
  t234 = (v7287 >> 0x1c)
  t235 = zext<?>(v7296)
  t236 = zext<?>(v7299)
  t237 = concat(0x0, (((~(v7316) & ~(v7320)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v7341)
  t239 = concat(0x0, (((~(v7333) & ~(v7337)) == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v7374)
  t241 = zext<?>(v7385)
  t242 = zext<?>(v7393)
  t243 = zext<?>(v7402)
  t244 = zext<?>(v7411)
  t245 = (v7403 << 0x1c)
  t246 = (v7260 | v7419)
  t247 = (v7433 >> 0x38)
  t248 = (v7442 >> 0x38)
  t249 = zext<?>(v7451)
  t250 = concat(extract<63:8>(v7452), (extract<7:0>(v7444) | extract<7:0>(v7435)))
  t251 = concat(extract<63:8>(v7280), (((~(v7463) & ~(v7467)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v7471)
  t253 = concat(extract<63:8>(v7472), ((v7485 == 1) ? 0x1 : 0x0))
  t254 = concat(0x0, ((((~(v7316) & ~(v7320)) == 1) ? 0x1 : 0x0) & ((v7485 == 1) ? 0x1 : 0x0)))
  t255 = concat(0x0, (((((~(v7316) & ~(v7320)) == 1) ? 0x1 : 0x0) & ((v7485 == 1) ? 0x1 : 0x0)) | (((~(v7463) & ~(v7467)) == 1) ? 0x1 : 0x0)))
  t256 = concat(extract<63:8>(v7472), (((~(v7505) & ~(v7509)) == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v7578)
  t258 = zext<?>(v7587)
  t259 = concat(extract<63:8>(v7588), ((v7601 == 1) ? 0x1 : 0x0))
  t260 = concat(extract<63:8>(v7444), (extract<7:0>(v7444) + extract<7:0>(v7435)))
  t261 = concat(extract<63:8>(v7444), ((extract<7:0>(v7444) + extract<7:0>(v7435)) + (((((~(v7316) & ~(v7320)) == 1) ? 0x1 : 0x0) & ((v7485 == 1) ? 0x1 : 0x0)) | (((~(v7463) & ~(v7467)) == 1) ? 0x1 : 0x0))))
  t262 = concat(0x0, ((((~(v7333) & ~(v7337)) == 1) ? 0x1 : 0x0) & ((v7601 == 1) ? 0x1 : 0x0)))
  t263 = concat(0x0, (((((~(v7333) & ~(v7337)) == 1) ? 0x1 : 0x0) & ((v7601 == 1) ? 0x1 : 0x0)) | (((~(v7505) & ~(v7509)) == 1) ? 0x1 : 0x0)))
  t264 = concat(0x0, ((((((~(v7333) & ~(v7337)) == 1) ? 0x1 : 0x0) & ((v7601 == 1) ? 0x1 : 0x0)) | (((~(v7505) & ~(v7509)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7444) | extract<7:0>(v7435))))
  t265 = concat(extract<63:8>(v7444), (((extract<7:0>(v7444) + extract<7:0>(v7435)) + (((((~(v7316) & ~(v7320)) == 1) ? 0x1 : 0x0) & ((v7485 == 1) ? 0x1 : 0x0)) | (((~(v7463) & ~(v7467)) == 1) ? 0x1 : 0x0))) - ((((((~(v7333) & ~(v7337)) == 1) ? 0x1 : 0x0) & ((v7601 == 1) ? 0x1 : 0x0)) | (((~(v7505) & ~(v7509)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7444) | extract<7:0>(v7435)))))
  t266 = (v7651 & v7426)
  t267 = zext<?>(v7661)
  t268 = (v7662 << 0x38)
  t269 = (v7653 - v7671)
  t270 = (v7673 + v7664)
  t271 = (v7689 | v7214)
  t272 = (v7214 + v6664)
  t273 = (v7698 - v7691)
  t274 = (v7681 * v6675)
  t275 = (v7714 & v7716)
  t276 = (v7700 & v7716)
  t277 = (v6664 >> 0x24)
  t278 = (v7214 >> 0x24)
  t279 = zext<?>(v7746)
  t280 = zext<?>(v7749)
  t281 = zext<?>(v7765)
  t282 = (v7702 & v7716)
  t283 = zext<?>(v7789)
  t284 = (v7790 << 0x24)
  t285 = (v7774 - v7671)
  t286 = (v7807 + v7798)
  t287 = (v7815 - v7710)
  t288 = (v7833 + v7710)
  t289 = (v7805 + v7837)
  t290 = -(v7837)
  t291 = (v7853 * v7861)
  t292 = (v7863 + v7845)
  t293 = (v7886 * v7888)
  t294 = (v7894 * v7888)
  t295 = (v7910 * v7912)
  t296 = (v7918 + v7914)
  t297 = (v7936 | v7861)
  t298 = (v7943 | v7950)
  t299 = (v7952 | v7912)
  t300 = (v7966 * v7912)
  t301 = (v7912 * v7902)
  t302 = (v7896 - v7972)
  t303 = (v7984 + v7976)
  t304 = (v7986 * v6675)
  t305 = (v7972 + v7994)
  t306 = (v7890 + v7998)
  t307 = (v7902 - v7998)
  t308 = (v7914 - v7930)
  t309 = (v8030 + v8022)
  t310 = (v8032 * v7950)
  t311 = (v8022 - v8040)
  t312 = (v8052 + v8044)
  t313 = (v7976 + v4694)
  t314 = (v8079 - v7994)
  t315 = (v8006 + v8075)
  t316 = (v8087 - v8075)
  t317 = (v8103 * v8111)
  t318 = (v8113 + v8095)
  t319 = (v8138 | v7861)
  t320 = (v8147 * v8140)
  t321 = (v8155 + v8149)
  t322 = (v8157 * v3045)
  t323 = (v8180 * v7959)
  t324 = (v8186 + v8182)
  t325 = (v8188 * v3071)
  t326 = (v8211 * v2805)
  t327 = (v8213 + v2818)
  t328 = (v8217 * v8153)
  t329 = (v8225 + v2972)
  t330 = (v8248 - v8250)
  t331 = (v8275 - v8250)
  t332 = (v8250 + v8269)
  t333 = (v8282 - v8269)
  t334 = (v8306 + v8298)
  t335 = (v8308 * v8111)
  t336 = (v8316 + v8290)
  t337 = (v8353 - v8349)
  t338 = (v8363 + v8355)
  t339 = (v8365 * v8391)
  t340 = (v8383 + v8393)
  t341 = (v8044 - v8062)
  t342 = (v8424 + v8416)
  t343 = (v8416 - v8434)
  t344 = (v8446 + v8438)
  t345 = (v8438 - v8456)
  t346 = (v8468 + v8460)
  t347 = (v8470 * v8391)
  t348 = (v7968 + v3028)
  t349 = (v8482 + v7930)
  t350 = (v8490 + v8040)
  t351 = (v8498 + v8062)
  t352 = (v8506 + v8434)
  t353 = (v8514 + v8456)
  t354 = (v8522 + v8478)
  t355 = (v8538 + v8530)
  t356 = (v8540 + v6614)
  t357 = extract<63:56>(v2048)
  t358 = extract<55:48>(v2048)
  t359 = extract<47:40>(v2048)
  t360 = extract<39:32>(v2048)
  t361 = extract<31:24>(v2048)
  t362 = extract<23:16>(v2048)
  t363 = extract<15:8>(v2048)
  t364 = extract<63:56>(v2050)
  t365 = extract<55:48>(v2050)
  t366 = extract<47:40>(v2050)
  t367 = extract<39:32>(v2050)
  t368 = extract<31:24>(v2050)
  t369 = extract<23:16>(v2050)
  t370 = extract<15:8>(v2050)
  t371 = extract<63:56>(v2054)
  t372 = extract<55:48>(v2054)
  t373 = extract<47:40>(v2054)
  t374 = extract<39:32>(v2054)
  t375 = extract<31:24>(v2054)
  t376 = extract<23:16>(v2054)
  t377 = extract<15:8>(v2054)
  t378 = extract<63:56>(v2058)
  t379 = extract<55:48>(v2058)
  t380 = extract<47:40>(v2058)
  t381 = extract<39:32>(v2058)
  t382 = extract<31:24>(v2058)
  t383 = extract<23:16>(v2058)
  t384 = extract<15:8>(v2058)
  t385 = extract<63:56>(v2056)
  t386 = extract<55:48>(v2056)
  t387 = extract<47:40>(v2056)
  t388 = extract<39:32>(v2056)
  t389 = extract<31:24>(v2056)
  t390 = extract<23:16>(v2056)
  t391 = extract<15:8>(v2056)
  t392 = extract<63:56>(v2051)
  t393 = extract<55:48>(v2051)
  t394 = extract<47:40>(v2051)
  t395 = extract<39:32>(v2051)
  t396 = extract<31:24>(v2051)
  t397 = extract<23:16>(v2051)
  t398 = extract<15:8>(v2051)
  t399 = extract<63:56>(v2053)
  t400 = extract<55:48>(v2053)
  t401 = extract<47:40>(v2053)
  t402 = extract<39:32>(v2053)
  t403 = extract<31:24>(v2053)
  t404 = extract<23:16>(v2053)
  t405 = extract<15:8>(v2053)
  t406 = extract<63:56>(v2055)
  t407 = extract<55:48>(v2055)
  t408 = extract<47:40>(v2055)
  t409 = extract<39:32>(v2055)
  t410 = extract<31:24>(v2055)
  t411 = extract<23:16>(v2055)
  t412 = extract<15:8>(v2055)
  t413 = extract<63:56>(v2057)
  t414 = extract<55:48>(v2057)
  t415 = extract<47:40>(v2057)
  t416 = extract<39:32>(v2057)
  t417 = extract<31:24>(v2057)
  t418 = extract<23:16>(v2057)
  t419 = extract<15:8>(v2057)
  t420 = extract<63:56>(v2403)
  t421 = extract<55:48>(v2403)
  t422 = extract<47:40>(v2403)
  t423 = extract<39:32>(v2403)
  t424 = extract<31:24>(v2403)
  t425 = extract<23:16>(v2403)
  t426 = extract<15:8>(v2403)
  t427 = extract<63:56>(v2059)
  t428 = extract<55:48>(v2059)
  t429 = extract<47:40>(v2059)
  t430 = extract<39:32>(v2059)
  t431 = extract<31:24>(v2059)
  t432 = extract<23:16>(v2059)
  t433 = extract<15:8>(v2059)
  t434 = extract<63:56>(v2049)
  t435 = extract<55:48>(v2049)
  t436 = extract<47:40>(v2049)
  t437 = extract<39:32>(v2049)
  t438 = extract<31:24>(v2049)
  t439 = extract<23:16>(v2049)
  t440 = extract<15:8>(v2049)
  t441 = extract<63:56>(v2805)
  t442 = extract<55:48>(v2805)
  t443 = extract<47:40>(v2805)
  t444 = extract<39:32>(v2805)
  t445 = extract<31:24>(v2805)
  t446 = extract<23:16>(v2805)
  t447 = extract<15:8>(v2805)
  t448 = extract<63:56>(v2818)
  t449 = extract<55:48>(v2818)
  t450 = extract<47:40>(v2818)
  t451 = extract<39:32>(v2818)
  t452 = extract<31:24>(v2818)
  t453 = extract<23:16>(v2818)
  t454 = extract<15:8>(v2818)
  t455 = extract<63:56>(v2972)
  t456 = extract<55:48>(v2972)
  t457 = extract<47:40>(v2972)
  t458 = extract<39:32>(v2972)
  t459 = extract<31:24>(v2972)
  t460 = extract<23:16>(v2972)
  t461 = extract<15:8>(v2972)
  t462 = extract<63:56>(v2987)
  t463 = extract<55:48>(v2987)
  t464 = extract<47:40>(v2987)
  t465 = extract<39:32>(v2987)
  t466 = extract<31:24>(v2987)
  t467 = extract<23:16>(v2987)
  t468 = extract<15:8>(v2987)
  t469 = extract<63:56>(v3013)
  t470 = extract<55:48>(v3013)
  t471 = extract<47:40>(v3013)
  t472 = extract<39:32>(v3013)
  t473 = extract<31:24>(v3013)
  t474 = extract<23:16>(v3013)
  t475 = extract<15:8>(v3013)
  t476 = extract<63:56>(v3030)
  t477 = extract<55:48>(v3030)
  t478 = extract<47:40>(v3030)
  t479 = extract<39:32>(v3030)
  t480 = extract<31:24>(v3030)
  t481 = extract<23:16>(v3030)
  t482 = extract<15:8>(v3030)
  t483 = extract<63:56>(v3045)
  t484 = extract<55:48>(v3045)
  t485 = extract<47:40>(v3045)
  t486 = extract<39:32>(v3045)
  t487 = extract<31:24>(v3045)
  t488 = extract<23:16>(v3045)
  t489 = extract<15:8>(v3045)
  t490 = extract<63:56>(v3058)
  t491 = extract<55:48>(v3058)
  t492 = extract<47:40>(v3058)
  t493 = extract<39:32>(v3058)
  t494 = extract<31:24>(v3058)
  t495 = extract<23:16>(v3058)
  t496 = extract<15:8>(v3058)
  t497 = extract<63:56>(v3071)
  t498 = extract<55:48>(v3071)
  t499 = extract<47:40>(v3071)
  t500 = extract<39:32>(v3071)
  t501 = extract<31:24>(v3071)
  t502 = extract<23:16>(v3071)
  t503 = extract<15:8>(v3071)
  t504 = extract<63:56>(v3084)
  t505 = extract<55:48>(v3084)
  t506 = extract<47:40>(v3084)
  t507 = extract<39:32>(v3084)
  t508 = extract<31:24>(v3084)
  t509 = extract<23:16>(v3084)
  t510 = extract<15:8>(v3084)
  t511 = extract<63:56>(v3097)
  t512 = extract<55:48>(v3097)
  t513 = extract<47:40>(v3097)
  t514 = extract<39:32>(v3097)
  t515 = extract<31:24>(v3097)
  t516 = extract<23:16>(v3097)
  t517 = extract<15:8>(v3097)
  t518 = extract<63:56>(v3202)
  t519 = extract<55:48>(v3202)
  t520 = extract<47:40>(v3202)
  t521 = extract<39:32>(v3202)
  t522 = extract<31:24>(v3202)
  t523 = extract<23:16>(v3202)
  t524 = extract<15:8>(v3202)
  t525 = extract<63:56>(v3555)
  t526 = extract<55:48>(v3555)
  t527 = extract<47:40>(v3555)
  t528 = extract<39:32>(v3555)
  t529 = extract<31:24>(v3555)
  t530 = extract<23:16>(v3555)
  t531 = extract<15:8>(v3555)
  t532 = extract<31:0>(v3555)
  t533 = extract<63:56>(v4422)
  t534 = extract<55:48>(v4422)
  t535 = extract<47:40>(v4422)
  t536 = extract<39:32>(v4422)
  t537 = extract<31:24>(v4422)
  t538 = extract<23:16>(v4422)
  t539 = extract<15:8>(v4422)
  t540 = (v5105 - v5112)
  t541 = (extract<31:0>(v5124) & extract<31:0>(v5052))
  t542 = extract<63:56>(v5127)
  t543 = extract<55:48>(v5127)
  t544 = extract<47:40>(v5127)
  t545 = extract<39:32>(v5127)
  t546 = extract<31:24>(v5126)
  t547 = extract<23:16>(v5126)
  t548 = extract<15:8>(v5126)
  t549 = extract<63:56>(v5302)
  t550 = extract<55:48>(v5302)
  t551 = extract<47:40>(v5302)
  t552 = extract<39:32>(v5302)
  t553 = extract<31:24>(v5302)
  t554 = extract<23:16>(v5302)
  t555 = extract<15:8>(v5302)
  t556 = extract<63:56>(v5342)
  t557 = extract<55:48>(v5342)
  t558 = extract<47:40>(v5342)
  t559 = extract<39:32>(v5342)
  t560 = extract<31:24>(v5342)
  t561 = extract<23:16>(v5342)
  t562 = extract<15:8>(v5342)
  t563 = extract<63:56>(v5482)
  t564 = extract<55:48>(v5482)
  t565 = extract<47:40>(v5482)
  t566 = extract<39:32>(v5482)
  t567 = extract<31:24>(v5482)
  t568 = extract<23:16>(v5482)
  t569 = extract<15:8>(v5482)
  t570 = (0x1 & ((v5409 == 1) ? 0x1 : 0x0))
  t571 = zext<?>(v5504)
  t572 = (extract<31:0>(v5502) & v5505)
  t573 = extract<63:56>(v5509)
  t574 = extract<55:48>(v5509)
  t575 = extract<47:40>(v5509)
  t576 = extract<39:32>(v5509)
  t577 = extract<31:24>(v5508)
  t578 = extract<23:16>(v5508)
  t579 = extract<15:8>(v5508)
  t580 = (v6390 - v6397)
  t581 = (((v6328 == 1) ? 0x1 : 0x0) & 0x1)
  t582 = zext<?>(v6454)
  t583 = (extract<31:0>(v6414) & v6455)
  t584 = extract<63:56>(v6479)
  t585 = extract<55:48>(v6479)
  t586 = extract<47:40>(v6479)
  t587 = extract<39:32>(v6479)
  t588 = extract<31:24>(v6479)
  t589 = extract<23:16>(v6479)
  t590 = extract<15:8>(v6479)
  t591 = extract<63:56>(v6466)
  t592 = extract<55:48>(v6466)
  t593 = extract<47:40>(v6466)
  t594 = extract<39:32>(v6466)
  t595 = extract<31:24>(v6458)
  t596 = extract<23:16>(v6458)
  t597 = extract<15:8>(v6458)
  t598 = extract<63:56>(v6614)
  t599 = extract<55:48>(v6614)
  t600 = extract<47:40>(v6614)
  t601 = extract<39:32>(v6614)
  t602 = extract<31:24>(v6614)
  t603 = extract<23:16>(v6614)
  t604 = extract<15:8>(v6614)
  t605 = extract<63:56>(v6675)
  t606 = extract<55:48>(v6675)
  t607 = extract<47:40>(v6675)
  t608 = extract<39:32>(v6675)
  t609 = extract<31:24>(v6675)
  t610 = extract<23:16>(v6675)
  t611 = extract<15:8>(v6675)
  t612 = extract<63:56>(v6781)
  t613 = extract<55:48>(v6781)
  t614 = extract<47:40>(v6781)
  t615 = extract<39:32>(v6781)
  t616 = extract<31:24>(v6781)
  t617 = extract<23:16>(v6781)
  t618 = extract<15:8>(v6781)
  t619 = (((v6896 == 0) ? 0x1 : 0x0) & 0xe2)
  t620 = zext<?>(v6914)
  t621 = extract<63:56>(v6836)
  t622 = extract<55:48>(v6836)
  t623 = extract<47:40>(v6836)
  t624 = extract<39:32>(v6836)
  t625 = extract<31:24>(v6836)
  t626 = extract<23:16>(v6836)
  t627 = extract<15:8>(v6836)
  t628 = extract<63:56>(v6962)
  t629 = extract<55:48>(v6962)
  t630 = extract<47:40>(v6962)
  t631 = extract<39:32>(v6962)
  t632 = extract<31:24>(v6962)
  t633 = extract<23:16>(v6962)
  t634 = extract<15:8>(v6962)
  t635 = extract<63:56>(v7070)
  t636 = extract<55:48>(v7070)
  t637 = extract<47:40>(v7070)
  t638 = extract<39:32>(v7070)
  t639 = extract<31:24>(v7070)
  t640 = extract<23:16>(v7070)
  t641 = extract<15:8>(v7070)
  t642 = (0x1 | v6915)
  t643 = extract<63:56>(v7092)
  t644 = extract<55:48>(v7092)
  t645 = extract<47:40>(v7092)
  t646 = extract<39:32>(v7092)
  t647 = extract<31:24>(v7091)
  t648 = extract<23:16>(v7091)
  t649 = extract<15:8>(v7091)
  t650 = extract<63:56>(v7190)
  t651 = extract<55:48>(v7190)
  t652 = extract<47:40>(v7190)
  t653 = extract<39:32>(v7190)
  t654 = extract<31:24>(v7190)
  t655 = extract<23:16>(v7190)
  t656 = extract<15:8>(v7190)
  t657 = extract<31:0>(v7209)
  t658 = (v7211 | extract<31:0>(v7214))
  t659 = extract<31:0>((v7214 + v6664))
  t660 = (v7224 - v7216)
  t661 = (v7240 & 0xfffffff)
  t662 = (v7224 & 0xfffffff)
  t663 = (v7229 & 0xfffffff)
  t664 = extract<31:0>(v7269)
  t665 = (v7276 & 0xfffffff)
  t666 = extract<31:0>((v7269 + v7289))
  t667 = (extract<31:0>(v7269) | extract<31:0>(v7289))
  t668 = (v7243 - v7251)
  t669 = (v7259 - v7251)
  t670 = extract<63:56>(v7342)
  t671 = extract<55:48>(v7342)
  t672 = extract<47:40>(v7342)
  t673 = extract<39:32>(v7342)
  t674 = (v7296 + extract<31:0>(v7322))
  t675 = (v7374 & 0xfffffff)
  t676 = (v7374 - v7299)
  t677 = (v7393 - extract<31:0>(v7355))
  t678 = (0xfffffff & v7402)
  t679 = extract<31:0>(v7444)
  t680 = (v7279 - v7385)
  t681 = (extract<31:0>(v7289) + extract<31:0>(v7322))
  t682 = (v7471 & 0xfffffff)
  t683 = (v7411 - v7385)
  t684 = extract<63:56>(v7513)
  t685 = extract<55:48>(v7513)
  t686 = extract<47:40>(v7513)
  t687 = extract<39:32>(v7513)
  t688 = extract<31:24>(v7513)
  t689 = extract<23:16>(v7513)
  t690 = extract<15:8>(v7513)
  t691 = extract<63:56>(v6803)
  t692 = extract<55:48>(v6803)
  t693 = extract<47:40>(v6803)
  t694 = extract<39:32>(v6803)
  t695 = extract<31:24>(v6803)
  t696 = extract<23:16>(v6803)
  t697 = extract<15:8>(v6803)
  t698 = extract<63:56>(v7537)
  t699 = extract<55:48>(v7537)
  t700 = extract<47:40>(v7537)
  t701 = extract<39:32>(v7537)
  t702 = extract<31:24>(v7537)
  t703 = extract<23:16>(v7537)
  t704 = extract<15:8>(v7537)
  t705 = extract<63:56>(v7550)
  t706 = extract<55:48>(v7550)
  t707 = extract<47:40>(v7550)
  t708 = extract<39:32>(v7550)
  t709 = extract<31:24>(v7550)
  t710 = extract<23:16>(v7550)
  t711 = extract<15:8>(v7550)
  t712 = extract<63:56>(v7563)
  t713 = extract<55:48>(v7563)
  t714 = extract<47:40>(v7563)
  t715 = extract<39:32>(v7563)
  t716 = extract<31:24>(v7563)
  t717 = extract<23:16>(v7563)
  t718 = extract<15:8>(v7563)
  t719 = (v7299 + extract<31:0>(v7355))
  t720 = -(v7578)
  t721 = (v7587 & 0xfffffff)
  t722 = (((extract<7:0>(v7444) + extract<7:0>(v7435)) + (((((~(v7316) & ~(v7320)) == 1) ? 0x1 : 0x0) & ((v7485 == 1) ? 0x1 : 0x0)) | (((~(v7463) & ~(v7467)) == 1) ? 0x1 : 0x0))) - ((((((~(v7333) & ~(v7337)) == 1) ? 0x1 : 0x0) & ((v7601 == 1) ? 0x1 : 0x0)) | (((~(v7505) & ~(v7509)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7444) | extract<7:0>(v7435))))
  t723 = zext<?>(v7660)
  t724 = extract<31:0>(v7732)
  t725 = (v7746 | extract<31:0>(v7739))
  t726 = (v7725 - v7718)
  t727 = ((extract<31:0>(v7732) + extract<31:0>(v7739)) + zext<?>(v7759))
  t728 = (v7725 - v7774)
  t729 = (v7765 - (v7749 + zext<?>(v7783)))
  t730 = extract<63:56>(v7867)
  t731 = extract<55:48>(v7867)
  t732 = extract<47:40>(v7867)
  t733 = extract<39:32>(v7867)
  t734 = extract<31:24>(v7867)
  t735 = extract<23:16>(v7867)
  t736 = extract<15:8>(v7867)
  t737 = extract<63:56>(v8117)
  t738 = extract<55:48>(v8117)
  t739 = extract<47:40>(v8117)
  t740 = extract<39:32>(v8117)
  t741 = extract<31:24>(v8117)
  t742 = extract<23:16>(v8117)
  t743 = extract<15:8>(v8117)
  t744 = extract<63:56>(v8165)
  t745 = extract<55:48>(v8165)
  t746 = extract<47:40>(v8165)
  t747 = extract<39:32>(v8165)
  t748 = extract<31:24>(v8165)
  t749 = extract<23:16>(v8165)
  t750 = extract<15:8>(v8165)
  t751 = extract<63:56>(v8196)
  t752 = extract<55:48>(v8196)
  t753 = extract<47:40>(v8196)
  t754 = extract<39:32>(v8196)
  t755 = extract<31:24>(v8196)
  t756 = extract<23:16>(v8196)
  t757 = extract<15:8>(v8196)
  t758 = extract<63:56>(v8229)
  t759 = extract<55:48>(v8229)
  t760 = extract<47:40>(v8229)
  t761 = extract<39:32>(v8229)
  t762 = extract<31:24>(v8229)
  t763 = extract<23:16>(v8229)
  t764 = extract<15:8>(v8229)
  t765 = extract<63:56>(v8320)
  t766 = extract<55:48>(v8320)
  t767 = extract<47:40>(v8320)
  t768 = extract<39:32>(v8320)
  t769 = extract<31:24>(v8320)
  t770 = extract<23:16>(v8320)
  t771 = extract<15:8>(v8320)
  t772 = extract<63:56>(v8397)
  t773 = extract<55:48>(v8397)
  t774 = extract<47:40>(v8397)
  t775 = extract<39:32>(v8397)
  t776 = extract<31:24>(v8397)
  t777 = extract<23:16>(v8397)
  t778 = extract<15:8>(v8397)
  t779 = extract<7:0>(v8614)
  t780 = (0x2 * extract<7:0>(v8614))
  t781 = (0x3 * extract<7:0>(v8614))
  t782 = (0x4 * extract<7:0>(v8614))
  t783 = (0x5 * extract<7:0>(v8614))
  t784 = (0x6 * extract<7:0>(v8614))
  t785 = (0x7 * extract<7:0>(v8614))
  t786 = (0x8 * extract<7:0>(v8614))
  t787 = (0x9 * extract<7:0>(v8614))
  t788 = (0xa * extract<7:0>(v8614))
  t789 = (0xb * extract<7:0>(v8614))
  t790 = (0xc * extract<7:0>(v8614))
  t791 = (0xd * extract<7:0>(v8614))
  t792 = (0xe * extract<7:0>(v8614))
  t793 = (0xf * extract<7:0>(v8614))
  t794 = (0x10 * extract<7:0>(v8614))
  t795 = (0x11 * extract<7:0>(v8614))
  t796 = (0x12 * extract<7:0>(v8614))
  t797 = (0x13 * extract<7:0>(v8614))
  t798 = (0x14 * extract<7:0>(v8614))
  t799 = (0x15 * extract<7:0>(v8614))
  t800 = (0x16 * extract<7:0>(v8614))
  t801 = (0x17 * extract<7:0>(v8614))
  t802 = (0x18 * extract<7:0>(v8614))
  t803 = (0x19 * extract<7:0>(v8614))
  t804 = (0x1a * extract<7:0>(v8614))
  t805 = (0x1b * extract<7:0>(v8614))
  t806 = (0x1c * extract<7:0>(v8614))
  t807 = (0x1d * extract<7:0>(v8614))
  t808 = (0x1e * extract<7:0>(v8614))
  t809 = (0x1f * extract<7:0>(v8614))
  t810 = (0x20 * extract<7:0>(v8614))
  t811 = (0x21 * extract<7:0>(v8614))
  t812 = (0x22 * extract<7:0>(v8614))
  t813 = (0x23 * extract<7:0>(v8614))
  t814 = (0x24 * extract<7:0>(v8614))
  t815 = (0x25 * extract<7:0>(v8614))
  t816 = (0x26 * extract<7:0>(v8614))
  t817 = (0x27 * extract<7:0>(v8614))
  t818 = (0x28 * extract<7:0>(v8614))
  t819 = (0x29 * extract<7:0>(v8614))
  t820 = (0x2a * extract<7:0>(v8614))
  t821 = (0x2b * extract<7:0>(v8614))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401d8371: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bba2a1: mov rbp, rsp
    rbp = v2770;

    // 0x142bba2ab: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142bba2b6: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x142bba2c2: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142bba2ca: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x142bba2d9: mov rax, rdx
    rax = v2822;

    // 0x142bba2dc: mov r10, rdx
    r10 = v2822;

    // 0x142bba2df: sub rax, rcx
    rax = t1;

    // 0x142bba2e2: mov rdx, rcx
    rdx = v2818;

    // 0x142bba33e: setb bl
    rbx = t2;

    // 0x142bba34b: imul rax, rcx
    rax = v2828;

    // 0x142bba359: imul rdi, r8
    rdi = t3;

    // 0x142bba364: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x142bba376: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x142bba37f: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x142bba387: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x142bba38f: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x142bba39e: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x142bba3a6: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x142bba3b5: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x142bba3c1: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x142bba3d0: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x142bba3df: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142bba3ff: mov rdx, r10
    rdx = v2826;

    // 0x142bba41d: imul r8, rcx
    r8 = v3172;

    // 0x142bba431: mov rax, qword ptr [rdx + rax]
    rax = v2972;

    // 0x142bba43c: mov rbx, r10
    rbx = v2826;

    // 0x142bba43f: sub rbx, rax
    rbx = t4;

    // 0x142bba442: imul rbx, rcx
    rbx = v3217;

    // 0x142bba446: mov rcx, r9
    rcx = v3028;

    // 0x142bba450: mov rdx, r9
    rdx = v3028;

    // 0x142bba48e: mov r11, r10
    r11 = v3301;

    // 0x142bba4a5: mov r8, r14
    r8 = v3043;

    // 0x142bba4a8: mov r12, r14
    r12 = v3043;

    // 0x142bba4ab: xor r12, r15
    r12 = v3319;

    // 0x142bba4b2: mov rcx, r12
    rcx = v3343;

    // 0x142bba4b9: mov rdx, r12
    rdx = v3343;

    // 0x142bba4e1: mov r15, r8
    r15 = v3332;

    // 0x142bba4e4: xor r15, r11
    r15 = v3393;

    // 0x142bba4eb: mov rcx, r15
    rcx = v3404;

    // 0x142bba4f2: mov rsi, r15
    rsi = v3404;

    // 0x142bba51d: mov r15, r8
    r15 = v3332;

    // 0x142bba524: xor r15, rdx
    r15 = v3460;

    // 0x142bba52b: mov rcx, r15
    rcx = v3482;

    // 0x142bba532: mov r12, r15
    r12 = v3482;

    // 0x142bba546: mov rdi, rsi
    rdi = v3440;

    // 0x142bba568: imul rsi, qword ptr [rbp - 0x48]
    rsi = t5;

    // 0x142bba574: imul r9, qword ptr [rbp - 0x10]
    r9 = v3282;

    // 0x142bba57b: or rcx, r11
    rcx = v3453;

    // 0x142bba58b: xor r8, r11
    r8 = v3590;

    // 0x142bba592: mov rcx, r8
    rcx = v3599;

    // 0x142bba599: mov r12, r8
    r12 = v3599;

    // 0x142bba5ba: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3202;

    // 0x142bba5ce: mov rdx, rcx
    rdx = v3669;

    // 0x142bba5e5: imul r14, rdx
    r14 = v3374;

    // 0x142bba5e9: mov rsi, rdx
    rsi = v3676;

    // 0x142bba5ef: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2896;

    // 0x142bba5f3: imul rcx, rbx
    rcx = v3710;

    // 0x142bba619: imul rcx, rdx
    rcx = v3761;

    // 0x142bba61d: mov r14, rdx
    r14 = v3749;

    // 0x142bba624: mov rax, qword ptr [rcx + rax]
    rax = t6;

    // 0x142bba649: mov r9, qword ptr [rbp - 0x88]
    r9 = v3028;

    // 0x142bba650: mov r15, qword ptr [rbp - 0x18]
    r15 = v3026;

    // 0x142bba68a: mov r8, rsi
    r8 = v3708;

    // 0x142bba691: imul r11, rsi
    r11 = v3874;

    // 0x142bba69b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2926;

    // 0x142bba69f: imul rax, rdi
    rax = v3847;

    // 0x142bba6b6: imul r9, rbx
    r9 = v3939;

    // 0x142bba6ba: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3143;

    // 0x142bba6c4: mov rdx, rcx
    rdx = v3969;

    // 0x142bba6da: imul rcx, r14
    rcx = v3981;

    // 0x142bba6eb: mov rax, qword ptr [rcx + rax]
    rax = t6;

    // 0x142bba700: mov r9, r15
    r9 = v3819;

    // 0x142bba737: mov r10, rdx
    r10 = v4090;

    // 0x142bba747: imul rdx, r8
    rdx = v4102;

    // 0x142bba751: imul rax, rdi
    rax = v4073;

    // 0x142bba775: mov r15, rsi
    r15 = v4053;

    // 0x142bba77e: imul rdx, rbx
    rdx = v4144;

    // 0x142bba7cf: mov r14, qword ptr [rbp - 0x38]
    r14 = v3332;

    // 0x142bba7d3: mov r12, r14
    r12 = v4277;

    // 0x142bba7d9: mov rcx, r14
    rcx = v4277;

    // 0x142bba7ea: mov r9, r13
    r9 = v4304;

    // 0x142bba7fc: add r9, rax
    r9 = v4317;

    // 0x142bba806: mov rax, r10
    rax = v4340;

    // 0x142bba80d: add rax, r9
    rax = v4332;

    // 0x142bba82a: mov rsi, rax
    rsi = v4353;

    // 0x142bba830: add rsi, rsi
    rsi = v4381;

    // 0x142bba833: add rax, rbx
    rax = v4377;

    // 0x142bba836: mov rbx, rax
    rbx = v4396;

    // 0x142bba839: sub rax, rsi
    rax = v4396;

    // 0x142bba83c: sub r15, qword ptr [rbp - 0x28]
    r15 = t7;

    // 0x142bba840: imul r15, qword ptr [rbp - 0x10]
    r15 = v4414;

    // 0x142bba84c: imul r8, qword ptr [rbp - 8]
    r8 = v4220;

    // 0x142bba858: imul r11, qword ptr [rbp - 0x20]
    r11 = v4267;

    // 0x142bba8a5: mov r15, rdi
    r15 = v4370;

    // 0x142bba905: mov rax, r15
    rax = v4694;

    // 0x142bba925: imul rcx, qword ptr [rbp - 8]
    rcx = v4740;

    // 0x142bba93e: mov r9, qword ptr [rbp - 0x28]
    r9 = v4019;

    // 0x142bba942: mov rax, r9
    rax = v4783;

    // 0x142bba945: xor rax, rsi
    rax = t8;

    // 0x142bba948: imul rax, rsi
    rax = t9;

    // 0x142bba94c: mov rcx, rax
    rcx = v4794;

    // 0x142bba94f: shr rcx, 0x3c
    rcx = t10;

    // 0x142bba953: mov rdx, rax
    rdx = v4794;

    // 0x142bba956: shr rdx, 0x20
    rdx = t11;

    // 0x142bba95a: shr rdx, cl
    rdx = t12;

    // 0x142bba95d: xor rdx, rax
    rdx = t13;

    // 0x142bba96a: mov r8, r9
    r8 = v4783;

    // 0x142bba96d: xor r8, rdi
    r8 = t14;

    // 0x142bba970: imul r8, rdi
    r8 = t15;

    // 0x142bba974: mov rcx, r8
    rcx = v4841;

    // 0x142bba977: shr rcx, 0x3c
    rcx = t16;

    // 0x142bba97b: mov rax, r8
    rax = v4841;

    // 0x142bba97e: shr rax, 0x20
    rax = t17;

    // 0x142bba982: shr rax, cl
    rax = t18;

    // 0x142bba985: imul rdx, rsi
    rdx = t19;

    // 0x142bba989: xor rax, r8
    rax = t20;

    // 0x142bba98c: imul rax, rdi
    rax = t21;

    // 0x142bba990: xor rdx, rax
    rdx = t22;

    // 0x142bba99d: mov r8, r9
    r8 = v4783;

    // 0x142bba9a0: mov r10, r9
    r10 = v4783;

    // 0x142bba9a3: xor r8, rdi
    r8 = t23;

    // 0x142bba9a6: imul r8, rdi
    r8 = t24;

    // 0x142bba9aa: mov rcx, r8
    rcx = v4905;

    // 0x142bba9ad: shr rcx, 0x3c
    rcx = t25;

    // 0x142bba9b1: mov r9, r8
    r9 = v4905;

    // 0x142bba9b4: shr r9, 0x20
    r9 = t26;

    // 0x142bba9b8: shr r9, cl
    r9 = t27;

    // 0x142bba9c5: add rsi, rdx
    rsi = t28;

    // 0x142bba9c8: xor r9, r8
    r9 = t29;

    // 0x142bba9cb: imul r9, rdi
    r9 = t30;

    // 0x142bba9cf: xor r9, rax
    r9 = t31;

    // 0x142bba9dc: xor rdi, r9
    rdi = t32;

    // 0x142bba9e9: mov r8, r10
    r8 = v4896;

    // 0x142bba9ec: xor r8, rdx
    r8 = t33;

    // 0x142bba9ef: imul r8, rdx
    r8 = t34;

    // 0x142bba9f3: mov rcx, r8
    rcx = v4982;

    // 0x142bba9f6: shr rcx, 0x3c
    rcx = t35;

    // 0x142bba9fa: mov r9, r8
    r9 = v4982;

    // 0x142bba9fd: shr r9, 0x20
    r9 = t36;

    // 0x142bbaa01: shr r9, cl
    r9 = t37;

    // 0x142bbaa04: xor r9, r8
    r9 = t38;

    // 0x142bbaa07: imul r9, rdx
    r9 = t39;

    // 0x142bbaa0b: xor r9, rax
    r9 = t40;

    // 0x142bbaa18: xor rcx, r9
    rcx = t41;

    // 0x142bbaa1d: or rcx, rdi
    rcx = t42;

    // 0x142bbaa20: sete dl
    rdx = t43;

    // 0x142bbaa2d: mov r8, r10
    r8 = v4896;

    // 0x142bbaa30: xor r8, rdi
    r8 = t44;

    // 0x142bbaa33: imul r8, rdi
    r8 = t45;

    // 0x142bbaa37: mov rcx, r8
    rcx = v5065;

    // 0x142bbaa3a: shr rcx, 0x3c
    rcx = t46;

    // 0x142bbaa3e: mov r9, r8
    r9 = v5065;

    // 0x142bbaa41: shr r9, 0x20
    r9 = t47;

    // 0x142bbaa45: shr r9, cl
    r9 = t48;

    // 0x142bbaa48: xor r9, r8
    r9 = t49;

    // 0x142bbaa4b: imul r9, rdi
    r9 = t50;

    // 0x142bbaa4f: xor r9, rax
    r9 = t51;

    // 0x142bbaa64: sete al
    rax = t52;

    // 0x142bbaa67: and eax, edx
    rax = t53;

    // 0x142bbaa69: mov r10, rax
    r10 = v5127;

    // 0x142bbaa7a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3786;

    // 0x142bbaa81: mov rax, r11
    rax = v5149;

    // 0x142bbaa84: xor rax, rdi
    rax = t54;

    // 0x142bbaa87: imul rax, rdi
    rax = t55;

    // 0x142bbaa8b: mov rcx, rax
    rcx = v5160;

    // 0x142bbaa8e: shr rcx, 0x3c
    rcx = t56;

    // 0x142bbaa92: mov rdx, rax
    rdx = v5160;

    // 0x142bbaa95: shr rdx, 0x20
    rdx = t57;

    // 0x142bbaa99: shr rdx, cl
    rdx = t58;

    // 0x142bbaa9c: xor rdx, rax
    rdx = t59;

    // 0x142bbaaa9: mov r9, r11
    r9 = v5149;

    // 0x142bbaaac: mov r14, r11
    r14 = v5149;

    // 0x142bbaaaf: xor r9, r8
    r9 = t60;

    // 0x142bbaab2: imul r9, r8
    r9 = t61;

    // 0x142bbaab6: mov rcx, r9
    rcx = v5209;

    // 0x142bbaab9: shr rcx, 0x3c
    rcx = t62;

    // 0x142bbaabd: mov rax, r9
    rax = v5209;

    // 0x142bbaac0: shr rax, 0x20
    rax = t63;

    // 0x142bbaac4: shr rax, cl
    rax = t64;

    // 0x142bbaac7: imul rdx, rdi
    rdx = t65;

    // 0x142bbaacb: xor rax, r9
    rax = t66;

    // 0x142bbaace: imul rax, r8
    rax = t67;

    // 0x142bbaad2: xor rdx, rax
    rdx = t68;

    // 0x142bbaadf: mov r8, r11
    r8 = v5149;

    // 0x142bbaae2: xor r8, rdi
    r8 = t69;

    // 0x142bbaae5: imul r8, rdi
    r8 = t70;

    // 0x142bbaae9: mov rcx, r8
    rcx = v5271;

    // 0x142bbaaec: shr rcx, 0x3c
    rcx = t71;

    // 0x142bbaaf0: mov r9, r8
    r9 = v5271;

    // 0x142bbaaf3: shr r9, 0x20
    r9 = t72;

    // 0x142bbaaf7: shr r9, cl
    r9 = t73;

    // 0x142bbab04: xor rcx, rdx
    rcx = t74;

    // 0x142bbab07: mov rdx, rcx
    rdx = v5302;

    // 0x142bbab11: xor r9, r8
    r9 = t75;

    // 0x142bbab14: imul r9, rdi
    r9 = t76;

    // 0x142bbab18: xor r9, rax
    r9 = t77;

    // 0x142bbab25: xor rdi, r9
    rdi = t78;

    // 0x142bbab2c: imul rsi, r10
    rsi = t79;

    // 0x142bbab30: mov r12, qword ptr [rbp - 0x70]
    r12 = v2820;

    // 0x142bbab37: mov r11, qword ptr [rbp - 0x10]
    r11 = v2926;

    // 0x142bbab4f: sub r10, rsi
    r10 = t80;

    // 0x142bbab52: imul r10, rcx
    r10 = v5390;

    // 0x142bbab56: mov rcx, rdx
    rcx = v5309;

    // 0x142bbab59: or rcx, rdi
    rcx = t81;

    // 0x142bbab5c: sete dl
    rdx = t82;

    // 0x142bbab69: mov r8, r14
    r8 = v5200;

    // 0x142bbab6c: xor r8, rdi
    r8 = t83;

    // 0x142bbab6f: imul r8, rdi
    r8 = t84;

    // 0x142bbab73: mov rcx, r8
    rcx = v5424;

    // 0x142bbab76: shr rcx, 0x3c
    rcx = t85;

    // 0x142bbab7a: mov r9, r8
    r9 = v5424;

    // 0x142bbab7d: shr r9, 0x20
    r9 = t86;

    // 0x142bbab81: shr r9, cl
    r9 = t87;

    // 0x142bbab84: xor r9, r8
    r9 = t88;

    // 0x142bbab87: imul r9, rdi
    r9 = t89;

    // 0x142bbab8b: mov rcx, r11
    rcx = v5368;

    // 0x142bbab8e: and cl, dl
    rcx = t90;

    // 0x142bbab90: xor r9, rax
    r9 = t91;

    // 0x142bbab9d: xor rdx, r9
    rdx = t92;

    // 0x142bbabac: sete dl
    rdx = t93;

    // 0x142bbabaf: movzx ecx, cl
    rcx = t94;

    // 0x142bbabb2: and edx, ecx
    rdx = t95;

    // 0x142bbabb4: mov r11, rdx
    r11 = v5509;

    // 0x142bbabc5: mov rdi, r14
    rdi = v5200;

    // 0x142bbabc8: xor rdi, rdx
    rdi = t96;

    // 0x142bbabcb: imul rdi, rdx
    rdi = t97;

    // 0x142bbabcf: mov rcx, rdi
    rcx = v5540;

    // 0x142bbabd2: shr rcx, 0x3c
    rcx = t98;

    // 0x142bbabd6: mov r8, rdi
    r8 = v5540;

    // 0x142bbabd9: shr r8, 0x20
    r8 = t99;

    // 0x142bbabdd: shr r8, cl
    r8 = t100;

    // 0x142bbabe0: xor r8, rdi
    r8 = t101;

    // 0x142bbabe3: imul r8, rdx
    r8 = t102;

    // 0x142bbabe7: xor r8, rax
    r8 = t103;

    // 0x142bbabea: add r10, rsi
    r10 = t104;

    // 0x142bbabed: sub r8, r10
    r8 = t105;

    // 0x142bbabfa: add r13, r8
    r13 = t106;

    // 0x142bbac07: mov r9, qword ptr [rbp - 0x38]
    r9 = v3332;

    // 0x142bbac0b: mov rsi, r9
    rsi = v5615;

    // 0x142bbac0e: xor rsi, rdx
    rsi = v5613;

    // 0x142bbac15: mov rcx, rsi
    rcx = v5626;

    // 0x142bbac1c: mov rax, rsi
    rax = v5626;

    // 0x142bbac33: mov r8, r9
    r8 = v5615;

    // 0x142bbac36: xor r8, rdi
    r8 = v5662;

    // 0x142bbac3d: mov rcx, r8
    rcx = v5673;

    // 0x142bbac44: mov rsi, r8
    rsi = v5673;

    // 0x142bbac66: mov rdi, r9
    rdi = v5615;

    // 0x142bbac69: xor rdi, rdx
    rdi = v5724;

    // 0x142bbac70: mov rcx, rdi
    rcx = v5735;

    // 0x142bbac77: mov r8, rdi
    r8 = v5735;

    // 0x142bbaca8: mov rdi, rdx
    rdi = v5800;

    // 0x142bbacbc: mov rsi, r9
    rsi = v5615;

    // 0x142bbacbf: xor rsi, rdx
    rsi = v5820;

    // 0x142bbacc6: mov rcx, rsi
    rcx = v5831;

    // 0x142bbaccd: mov r8, rsi
    r8 = v5831;

    // 0x142bbace1: imul r13, r11
    r13 = t107;

    // 0x142bbad05: mov rdi, rcx
    rdi = v5921;

    // 0x142bbad08: add r13, r10
    r13 = t108;

    // 0x142bbad15: mov rdx, r9
    rdx = v5615;

    // 0x142bbad18: xor rdx, rax
    rdx = v5933;

    // 0x142bbad1f: mov rcx, rdx
    rcx = v5944;

    // 0x142bbad26: mov rsi, rdx
    rsi = v5944;

    // 0x142bbad30: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2896;

    // 0x142bbad3d: mov r15, qword ptr [rbp - 0x40]
    r15 = v3708;

    // 0x142bbad64: sub rbx, r13
    rbx = t109;

    // 0x142bbad67: imul rbx, rdi
    rbx = v6044;

    // 0x142bbad6b: mov rdx, rsi
    rdx = v6024;

    // 0x142bbad6e: sub rdx, r13
    rdx = t110;

    // 0x142bbad71: sub rdx, rbx
    rdx = t111;

    // 0x142bbad7e: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3084;

    // 0x142bbad85: mov r9, rdi
    r9 = v6076;

    // 0x142bbad88: xor r9, r8
    r9 = t112;

    // 0x142bbad8b: imul r9, r8
    r9 = t113;

    // 0x142bbad8f: mov rcx, r9
    rcx = v6087;

    // 0x142bbad92: shr rcx, 0x3c
    rcx = t114;

    // 0x142bbad96: mov rax, r9
    rax = v6087;

    // 0x142bbad99: shr rax, 0x20
    rax = t115;

    // 0x142bbad9d: shr rax, cl
    rax = t116;

    // 0x142bbadaa: add r11, rdx
    r11 = t117;

    // 0x142bbadad: xor rax, r9
    rax = t118;

    // 0x142bbadb0: imul rax, r8
    rax = t119;

    // 0x142bbadbe: mov r8, rdi
    r8 = v6076;

    // 0x142bbadc1: xor r8, rdx
    r8 = t120;

    // 0x142bbadc4: imul r8, rdx
    r8 = t121;

    // 0x142bbadc8: mov rcx, r8
    rcx = v6148;

    // 0x142bbadcb: shr rcx, 0x3c
    rcx = t122;

    // 0x142bbadcf: mov r10, r8
    r10 = v6148;

    // 0x142bbadd2: shr r10, 0x20
    r10 = t123;

    // 0x142bbadd6: shr r10, cl
    r10 = t124;

    // 0x142bbadd9: xor r10, r8
    r10 = t125;

    // 0x142bbaddc: imul r10, rdx
    r10 = t126;

    // 0x142bbade0: xor r10, rax
    r10 = t127;

    // 0x142bbaded: xor r9, r10
    r9 = t128;

    // 0x142bbadfa: mov r8, rdi
    r8 = v6076;

    // 0x142bbadfd: xor r8, rdx
    r8 = t129;

    // 0x142bbae00: imul r8, rdx
    r8 = t130;

    // 0x142bbae04: mov rcx, r8
    rcx = v6215;

    // 0x142bbae07: shr rcx, 0x3c
    rcx = t131;

    // 0x142bbae0b: mov r10, r8
    r10 = v6215;

    // 0x142bbae0e: shr r10, 0x20
    r10 = t132;

    // 0x142bbae12: shr r10, cl
    r10 = t133;

    // 0x142bbae15: xor r10, r8
    r10 = t134;

    // 0x142bbae18: imul r10, rdx
    r10 = t135;

    // 0x142bbae1c: xor r10, rax
    r10 = t136;

    // 0x142bbae29: xor rcx, r10
    rcx = t137;

    // 0x142bbae2c: imul r11, r15
    r11 = v6118;

    // 0x142bbae33: mov rsi, qword ptr [rbp - 8]
    rsi = v3749;

    // 0x142bbae3a: lea r8, [rbx + r11]
    r8 = t138;

    // 0x142bbae3e: add r8, r13
    r8 = t139;

    // 0x142bbae4b: sub rdx, r8
    rdx = t140;

    // 0x142bbae56: imul rdx, r10
    rdx = v6298;

    // 0x142bbae5a: or rcx, r9
    rcx = t141;

    // 0x142bbae5d: sete r9b
    r9 = t142;

    // 0x142bbae6b: mov r15, rdi
    r15 = v6076;

    // 0x142bbae6e: xor r15, r10
    r15 = t143;

    // 0x142bbae71: imul r15, r10
    r15 = t144;

    // 0x142bbae75: mov rcx, r15
    rcx = v6343;

    // 0x142bbae78: shr rcx, 0x3c
    rcx = t145;

    // 0x142bbae7c: mov r12, r15
    r12 = v6343;

    // 0x142bbae7f: shr r12, 0x20
    r12 = t146;

    // 0x142bbae83: shr r12, cl
    r12 = t147;

    // 0x142bbae86: and r9b, sil
    r9 = t148;

    // 0x142bbae89: xor r12, r15
    r12 = t149;

    // 0x142bbae8c: imul r12, r10
    r12 = t150;

    // 0x142bbae90: xor r12, rax
    r12 = t151;

    // 0x142bbaea2: sete sil
    rsi = t152;

    // 0x142bbaeb0: xor rdi, r10
    rdi = t153;

    // 0x142bbaeb3: imul rdi, r10
    rdi = t154;

    // 0x142bbaeb7: mov rcx, rdi
    rcx = v6425;

    // 0x142bbaeba: shr rcx, 0x3c
    rcx = t155;

    // 0x142bbaebe: mov r12, rdi
    r12 = v6425;

    // 0x142bbaec1: shr r12, 0x20
    r12 = t156;

    // 0x142bbaec5: shr r12, cl
    r12 = t157;

    // 0x142bbaec8: movzx ecx, r9b
    rcx = t158;

    // 0x142bbaecc: and esi, ecx
    rsi = t159;

    // 0x142bbaece: mov r9, rsi
    r9 = v6459;

    // 0x142bbaed1: xor r12, rdi
    r12 = t160;

    // 0x142bbaed4: imul r12, r10
    r12 = t161;

    // 0x142bbaed8: xor r12, rax
    r12 = t162;

    // 0x142bbaee2: mov rax, r12
    rax = v6479;

    // 0x142bbaee5: sub rax, r13
    rax = t163;

    // 0x142bbaee8: sub rax, rbx
    rax = t164;

    // 0x142bbaeeb: sub rax, r11
    rax = t165;

    // 0x142bbaeee: sub rax, rdx
    rax = t166;

    // 0x142bbaefb: add rsi, rax
    rsi = t167;

    // 0x142bbaefe: add r8, qword ptr [rbp - 0xd0]
    r8 = t168;

    // 0x142bbaf05: add r8, rdx
    r8 = t169;

    // 0x142bbaf12: add rax, r8
    rax = t170;

    // 0x142bbaf15: mov rdx, rax
    rdx = v6559;

    // 0x142bbaf18: mov r8, qword ptr [rbp - 0x70]
    r8 = v2820;

    // 0x142bbaf25: mov rax, r14
    rax = v5200;

    // 0x142bbaf28: shr rax, cl
    rax = t171;

    // 0x142bbaf2b: mov rdi, r9
    rdi = v6466;

    // 0x142bbaf35: imul rsi, r9
    rsi = t172;

    // 0x142bbaf39: add rdx, rsi
    rdx = t173;

    // 0x142bbaf40: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2805;

    // 0x142bbaf47: sub rax, rdx
    rax = t174;

    // 0x142bbaf4d: mov rsi, r8
    rsi = v6569;

    // 0x142bbaf56: mov r9, r14
    r9 = v5200;

    // 0x142bbaf59: mov r13, r14
    r13 = v5200;

    // 0x142bbaf5c: shr r9, cl
    r9 = t175;

    // 0x142bbaf5f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5509;

    // 0x142bbaf63: or rcx, qword ptr [rbp - 0xa8]
    rcx = t176;

    // 0x142bbaf6a: imul rax, rcx
    rax = t177;

    // 0x142bbaf6e: mov r15, rcx
    r15 = v6675;

    // 0x142bbaf78: lea rcx, [rdx + rax]
    rcx = t178;

    // 0x142bbaf7c: sub r9, rcx
    r9 = t179;

    // 0x142bbaf7f: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5975;

    // 0x142bbaf86: imul r9, rbx
    r9 = v6701;

    // 0x142bbaf8a: add rax, r9
    rax = t180;

    // 0x142bbaf8d: mov r8, qword ptr [rbp - 0x78]
    r8 = v3000;

    // 0x142bbaf91: mov rdx, r8
    rdx = v6723;

    // 0x142bbaf94: sub rdx, rcx
    rdx = t181;

    // 0x142bbaf97: sub rdx, r9
    rdx = t182;

    // 0x142bbaf9a: add r9, rcx
    r9 = t183;

    // 0x142bbaf9d: neg rax
    rax = t184;

    // 0x142bbafa0: mov r14, qword ptr [rbp - 0x40]
    r14 = v5995;

    // 0x142bbafa4: imul rax, r14
    rax = v6751;

    // 0x142bbafa8: sub rdx, rax
    rdx = t185;

    // 0x142bbafab: add r9, rax
    r9 = t186;

    // 0x142bbafae: or rdi, qword ptr [rbp - 0x20]
    rdi = t187;

    // 0x142bbafb2: imul rdx, rdi
    rdx = t188;

    // 0x142bbafba: add r9, rdx
    r9 = t189;

    // 0x142bbafc1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2987;

    // 0x142bbafc5: mov r11, qword ptr [rbp - 0x58]
    r11 = v3058;

    // 0x142bbafc9: sub rsi, r11
    rsi = t190;

    // 0x142bbafcc: mov rdx, rdi
    rdx = v6781;

    // 0x142bbafcf: or rdx, r14
    rdx = t191;

    // 0x142bbafd2: mov rdi, rdx
    rdi = v6829;

    // 0x142bbaff3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2866;

    // 0x142bbaffa: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5482;

    // 0x142bbb001: or rcx, qword ptr [rbp - 0xf8]
    rcx = t192;

    // 0x142bbb008: or rcx, qword ptr [rbp - 0x50]
    rcx = t193;

    // 0x142bbb00c: setne cl
    rcx = t194;

    // 0x142bbb00f: or cl, r10b
    rcx = t194;

    // 0x142bbb012: and cl, al
    rcx = t195;

    // 0x142bbb014: movzx eax, cl
    rax = t196;

    // 0x142bbb017: mov r12, rdx
    r12 = v6875;

    // 0x142bbb021: mov r10, rdi
    r10 = v6836;

    // 0x142bbb028: or r12, rdi
    r12 = v6836;

    // 0x142bbb02b: imul r12, rsi
    r12 = t197;

    // 0x142bbb02f: add r12, r11
    r12 = t198;

    // 0x142bbb036: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4019;

    // 0x142bbb03a: mov rdi, r8
    rdi = v6723;

    // 0x142bbb03d: sub rdi, rsi
    rdi = t199;

    // 0x142bbb040: mov rcx, r15
    rcx = v6686;

    // 0x142bbb043: or rcx, qword ptr [rbp - 0x18]
    rcx = t200;

    // 0x142bbb047: imul rcx, rdi
    rcx = t201;

    // 0x142bbb04b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3332;

    // 0x142bbb04f: sub rdx, rsi
    rdx = t202;

    // 0x142bbb052: sub rdx, rcx
    rdx = t203;

    // 0x142bbb055: sub rdi, rcx
    rdi = t204;

    // 0x142bbb058: add rcx, rsi
    rcx = t205;

    // 0x142bbb05b: mov r15, rsi
    r15 = v6981;

    // 0x142bbb05e: mov rsi, rbx
    rsi = v6709;

    // 0x142bbb061: imul rdx, rbx
    rdx = v7016;

    // 0x142bbb065: add rcx, rdx
    rcx = t206;

    // 0x142bbb068: sub rdi, rdx
    rdi = t207;

    // 0x142bbb06b: mov rdx, rdi
    rdx = v7056;

    // 0x142bbb06e: imul rdx, r10
    rdx = t208;

    // 0x142bbb072: add rdx, rcx
    rdx = t209;

    // 0x142bbb07b: or ecx, eax
    rcx = t210;

    // 0x142bbb081: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3013;

    // 0x142bbb085: imul rcx, rdi
    rcx = t211;

    // 0x142bbb093: mov rax, rcx
    rax = v7112;

    // 0x142bbb096: imul rax, rdx
    rax = t212;

    // 0x142bbb09a: add rax, qword ptr [rbp - 0x138]
    rax = t213;

    // 0x142bbb0ab: imul rcx, rsi
    rcx = t214;

    // 0x142bbb0b9: imul rsi, rdi
    rsi = t215;

    // 0x142bbb0bd: imul rdi, rdx
    rdi = t216;

    // 0x142bbb0c1: add rsi, rcx
    rsi = t217;

    // 0x142bbb0c4: add rdi, rcx
    rdi = t218;

    // 0x142bbb0c7: mov rcx, rdi
    rcx = v7156;

    // 0x142bbb0ca: imul rsi, r14
    rsi = v7148;

    // 0x142bbb0ce: add rax, rsi
    rax = t219;

    // 0x142bbb0d1: sub rcx, rsi
    rcx = t220;

    // 0x142bbb0d4: imul rcx, qword ptr [rbp - 0x30]
    rcx = t221;

    // 0x142bbb0d9: add rcx, rax
    rcx = t222;

    // 0x142bbb0e0: mov rdx, r13
    rdx = v6664;

    // 0x142bbb0e3: mov eax, edx
    rax = t223;

    // 0x142bbb0e5: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3084;

    // 0x142bbb0ec: or eax, r12d
    rax = t224;

    // 0x142bbb0ef: lea r14d, [r12 + r13]
    r14 = t225;

    // 0x142bbb0f3: mov ebx, r14d
    rbx = t225;

    // 0x142bbb0f6: sub r14d, eax
    r14 = t226;

    // 0x142bbb0fe: mov ecx, edx
    rcx = t227;

    // 0x142bbb100: and ecx, edi
    rcx = t228;

    // 0x142bbb102: and ebx, edi
    rbx = t229;

    // 0x142bbb104: and r14d, edi
    r14 = t230;

    // 0x142bbb107: mov rax, r13
    rax = v6664;

    // 0x142bbb10a: shr rax, 0x1c
    rax = t231;

    // 0x142bbb10e: mov r11d, eax
    r11 = t232;

    // 0x142bbb111: and r11d, edi
    r11 = t233;

    // 0x142bbb114: mov rdx, r12
    rdx = v7214;

    // 0x142bbb117: shr rdx, 0x1c
    rdx = t234;

    // 0x142bbb11b: lea r8d, [rax + rdx]
    r8 = t235;

    // 0x142bbb11f: or eax, edx
    rax = t236;

    // 0x142bbb125: seta sil
    rsi = t237;

    // 0x142bbb12e: mov r10, qword ptr [rbp - 0x120]
    r10 = v4422;

    // 0x142bbb135: mov r10d, dword ptr [r10 + r15]
    r10 = t238;

    // 0x142bbb13d: seta cl
    rcx = t239;

    // 0x142bbb140: mov r10, qword ptr [rbp - 0x130]
    r10 = v4191;

    // 0x142bbb147: mov rbx, qword ptr [rbp - 0x128]
    rbx = v4437;

    // 0x142bbb14e: mov r15, qword ptr [rbp - 0x118]
    r15 = v4762;

    // 0x142bbb159: add r8d, esi
    r8 = t240;

    // 0x142bbb15c: mov ebx, r8d
    rbx = t240;

    // 0x142bbb15f: and ebx, edi
    rbx = t241;

    // 0x142bbb161: sub r8d, eax
    r8 = t242;

    // 0x142bbb164: sub r8d, ecx
    r8 = t243;

    // 0x142bbb167: and edi, r8d
    rdi = t244;

    // 0x142bbb16a: shl r8, 0x1c
    r8 = t245;

    // 0x142bbb16e: or r14, r8
    r14 = t246;

    // 0x142bbb171: mov r8, r12
    r8 = v7214;

    // 0x142bbb174: shr r8, 0x38
    r8 = t247;

    // 0x142bbb178: mov r15, r13
    r15 = v6664;

    // 0x142bbb17b: shr r15, 0x38
    r15 = t248;

    // 0x142bbb17f: mov r10d, r15d
    r10 = t249;

    // 0x142bbb182: or r10b, r8b
    r10 = t250;

    // 0x142bbb188: seta r11b
    r11 = t251;

    // 0x142bbb18c: add edx, esi
    rdx = t252;

    // 0x142bbb194: sete dl
    rdx = t253;

    // 0x142bbb197: and sil, dl
    rsi = t254;

    // 0x142bbb19a: or sil, r11b
    rsi = t255;

    // 0x142bbb19f: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2673;

    // 0x142bbb1a6: mov rdi, qword ptr [rbp - 8]
    rdi = v6614;

    // 0x142bbb1b1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6962;

    // 0x142bbb1b9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7070;

    // 0x142bbb1c1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7190;

    // 0x142bbb1c9: seta dl
    rdx = t256;

    // 0x142bbb1cc: add eax, ecx
    rax = t257;

    // 0x142bbb1ce: neg eax
    rax = t258;

    // 0x142bbb1d5: sete al
    rax = t259;

    // 0x142bbb1d8: add r15b, r8b
    r15 = t260;

    // 0x142bbb1db: add r15b, sil
    r15 = t261;

    // 0x142bbb1de: and cl, al
    rcx = t262;

    // 0x142bbb1e0: or cl, dl
    rcx = t263;

    // 0x142bbb1e2: add cl, r10b
    rcx = t264;

    // 0x142bbb1e5: sub r15b, cl
    r15 = t265;

    // 0x142bbb1f2: and rax, r14
    rax = t266;

    // 0x142bbb1f5: movzx ecx, r15b
    rcx = t267;

    // 0x142bbb1f9: shl rcx, 0x38
    rcx = t268;

    // 0x142bbb1fd: mov r8, qword ptr [rbp - 0x148]
    r8 = v3030;

    // 0x142bbb204: sub rax, r8
    rax = t269;

    // 0x142bbb207: add rax, rcx
    rax = t270;

    // 0x142bbb20a: mov rdx, r13
    rdx = v6664;

    // 0x142bbb20d: or rdx, r12
    rdx = t271;

    // 0x142bbb210: lea rcx, [r12 + r13]
    rcx = t272;

    // 0x142bbb214: mov rsi, rcx
    rsi = v7698;

    // 0x142bbb217: sub rcx, rdx
    rcx = t273;

    // 0x142bbb21a: imul rax, qword ptr [rbp - 0xa0]
    rax = t274;

    // 0x142bbb222: mov rdx, r12
    rdx = v7214;

    // 0x142bbb22f: and rdx, r11
    rdx = t275;

    // 0x142bbb232: and rsi, r11
    rsi = t276;

    // 0x142bbb235: shr r13, 0x24
    r13 = t277;

    // 0x142bbb239: shr r12, 0x24
    r12 = t278;

    // 0x142bbb23d: mov edi, r13d
    rdi = t279;

    // 0x142bbb240: or edi, r12d
    rdi = t280;

    // 0x142bbb246: adc r13d, r12d
    r13 = t281;

    // 0x142bbb249: and rcx, r11
    rcx = t282;

    // 0x142bbb24f: sbb r13d, edi
    r13 = t283;

    // 0x142bbb252: shl r13, 0x24
    r13 = t284;

    // 0x142bbb256: mov rdx, r8
    rdx = v7671;

    // 0x142bbb259: sub rcx, r8
    rcx = t285;

    // 0x142bbb25c: add rcx, r13
    rcx = t286;

    // 0x142bbb25f: sub rcx, rax
    rcx = t287;

    // 0x142bbb262: mov r8, qword ptr [rbp - 0x98]
    r8 = v5975;

    // 0x142bbb269: imul rcx, r8
    rcx = v7823;

    // 0x142bbb26d: add rcx, rax
    rcx = t288;

    // 0x142bbb270: add rdx, rcx
    rdx = t289;

    // 0x142bbb273: neg rcx
    rcx = t290;

    // 0x142bbb276: mov r13, qword ptr [rbp - 0x60]
    r13 = v6836;

    // 0x142bbb27a: imul rcx, r13
    rcx = t291;

    // 0x142bbb27e: add rcx, rdx
    rcx = t292;

    // 0x142bbb292: mov rax, qword ptr [rbp - 0x58]
    rax = v7342;

    // 0x142bbb296: imul r12, rax
    r12 = t293;

    // 0x142bbb2a4: imul rdi, rax
    rdi = t294;

    // 0x142bbb2a8: mov r15, qword ptr [rbp - 0x38]
    r15 = v3332;

    // 0x142bbb2ac: add r15, rdi
    r15 = v7896;

    // 0x142bbb2b9: mov rax, qword ptr [rbp - 0x18]
    rax = v5127;

    // 0x142bbb2bd: imul r14, rax
    r14 = t295;

    // 0x142bbb2cb: add rbx, r14
    rbx = t296;

    // 0x142bbb2ce: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5370;

    // 0x142bbb2d5: imul rbx, rcx
    rbx = v7920;

    // 0x142bbb2d9: mov rdx, r8
    rdx = v7831;

    // 0x142bbb2dc: or rcx, r8
    rcx = v7928;

    // 0x142bbb2df: or rcx, r13
    rcx = t297;

    // 0x142bbb2e2: mov r10, qword ptr [rbp - 0x10]
    r10 = v5509;

    // 0x142bbb2e6: or rcx, r10
    rcx = t298;

    // 0x142bbb2e9: or rcx, rax
    rcx = t299;

    // 0x142bbb2f6: imul r9, rax
    r9 = t300;

    // 0x142bbb2fa: imul rax, r15
    rax = t301;

    // 0x142bbb2fe: sub rdi, rax
    rdi = t302;

    // 0x142bbb301: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3202;

    // 0x142bbb308: add rsi, rdi
    rsi = t303;

    // 0x142bbb30b: imul rsi, qword ptr [rbp - 0xa0]
    rsi = t304;

    // 0x142bbb313: add rax, rsi
    rax = t305;

    // 0x142bbb316: add r12, rax
    r12 = t306;

    // 0x142bbb319: sub r15, rax
    r15 = t307;

    // 0x142bbb31c: sub r14, rbx
    r14 = t308;

    // 0x142bbb329: add r11, r14
    r11 = t309;

    // 0x142bbb32c: imul r11, r10
    r11 = t310;

    // 0x142bbb330: sub r14, r11
    r14 = t311;

    // 0x142bbb33d: add rax, r14
    rax = t312;

    // 0x142bbb340: imul rax, r8
    rax = v8054;

    // 0x142bbb344: mov r10, qword ptr [rbp - 0x40]
    r10 = v5995;

    // 0x142bbb34b: imul r15, rdx
    r15 = v8014;

    // 0x142bbb34f: add rdi, qword ptr [rbp - 0x140]
    rdi = t313;

    // 0x142bbb356: sub rdi, rsi
    rdi = t314;

    // 0x142bbb359: add r12, r15
    r12 = t315;

    // 0x142bbb35c: sub rdi, r15
    rdi = t316;

    // 0x142bbb35f: mov r8, qword ptr [rbp - 0x30]
    r8 = v6781;

    // 0x142bbb363: imul rdi, r8
    rdi = t317;

    // 0x142bbb367: add rdi, r12
    rdi = t318;

    // 0x142bbb36a: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x142bbb379: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7092;

    // 0x142bbb37d: or rsi, r13
    rsi = t319;

    // 0x142bbb38a: imul rdx, rsi
    rdx = t320;

    // 0x142bbb38e: mov rdi, rsi
    rdi = v8140;

    // 0x142bbb39b: add rsi, rdx
    rsi = t321;

    // 0x142bbb39e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t322;

    // 0x142bbb3b8: imul rdx, rcx
    rdx = t323;

    // 0x142bbb3c6: add rcx, rdx
    rcx = t324;

    // 0x142bbb3c9: imul rcx, qword ptr [rbp - 0x158]
    rcx = t325;

    // 0x142bbb3e3: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t326;

    // 0x142bbb3eb: add rcx, qword ptr [rbp - 0x160]
    rcx = t327;

    // 0x142bbb3f2: imul rcx, rdi
    rcx = t328;

    // 0x142bbb3f6: add rcx, qword ptr [rbp - 0x168]
    rcx = t329;

    // 0x142bbb405: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3097;

    // 0x142bbb40c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4019;

    // 0x142bbb410: sub rcx, rdx
    rcx = t330;

    // 0x142bbb413: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6920;

    // 0x142bbb417: or rsi, r10
    rsi = v8066;

    // 0x142bbb41a: imul rsi, rcx
    rsi = v8252;

    // 0x142bbb42c: sub rcx, rdx
    rcx = t331;

    // 0x142bbb42f: add rdx, rsi
    rdx = t332;

    // 0x142bbb432: sub rcx, rsi
    rcx = t333;

    // 0x142bbb43f: add rsi, rcx
    rsi = t334;

    // 0x142bbb442: imul rsi, r8
    rsi = t335;

    // 0x142bbb446: add rsi, rdx
    rsi = t336;

    // 0x142bbb462: imul rcx, r10
    rcx = v8341;

    // 0x142bbb466: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6479;

    // 0x142bbb46d: sub rsi, rcx
    rsi = t337;

    // 0x142bbb47a: add rdx, rsi
    rdx = t338;

    // 0x142bbb491: mov r8, qword ptr [rbp - 0x100]
    r8 = v6466;

    // 0x142bbb498: imul rdx, r8
    rdx = t339;

    // 0x142bbb49c: add rsi, rdx
    rsi = t340;

    // 0x142bbb4a7: sub r14, rax
    r14 = t341;

    // 0x142bbb4b4: add rcx, r14
    rcx = t342;

    // 0x142bbb4b7: imul rcx, r10
    rcx = v8426;

    // 0x142bbb4bb: sub r14, rcx
    r14 = t343;

    // 0x142bbb4c8: add rdx, r14
    rdx = t344;

    // 0x142bbb4cb: imul rdx, qword ptr [rbp - 0x20]
    rdx = v8448;

    // 0x142bbb4d0: sub r14, rdx
    r14 = t345;

    // 0x142bbb4dd: add rsi, r14
    rsi = t346;

    // 0x142bbb4e0: imul rsi, r8
    rsi = t347;

    // 0x142bbb4e4: add r9, qword ptr [rbp - 0x88]
    r9 = t348;

    // 0x142bbb4eb: add r9, rbx
    r9 = t349;

    // 0x142bbb4ee: add r9, r11
    r9 = t350;

    // 0x142bbb4f1: add r9, rax
    r9 = t351;

    // 0x142bbb4f4: add r9, rcx
    r9 = t352;

    // 0x142bbb4f7: add r9, rdx
    r9 = t353;

    // 0x142bbb4fa: add r9, rsi
    r9 = t354;

    // 0x142bbb507: add rax, r9
    rax = t355;

    // 0x142bbb50a: add rax, qword ptr [rbp - 8]
    rax = t356;

    // 0x142bbb515: pop rbp
    rbp = v2057;

    // 0x1403f3d90: mov rsp, r12
    rsp = v8125;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6803;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7537;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7550;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7563;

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
    r9 = v7867;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8117;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8165;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8196;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8229;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8320;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f3da0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t357;
    *(uint8_t*)0x7fff001fee4e = t358;
    *(uint8_t*)0x7fff001fee4d = t359;
    *(uint8_t*)0x7fff001fee4c = t360;
    *(uint8_t*)0x7fff001fee4b = t361;
    *(uint8_t*)0x7fff001fee4a = t362;
    *(uint8_t*)0x7fff001fee49 = t363;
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
    *(uint8_t*)0x7fff001fee77 = t364;
    *(uint8_t*)0x7fff001fee76 = t365;
    *(uint8_t*)0x7fff001fee75 = t366;
    *(uint8_t*)0x7fff001fee74 = t367;
    *(uint8_t*)0x7fff001fee73 = t368;
    *(uint8_t*)0x7fff001fee72 = t369;
    *(uint8_t*)0x7fff001fee71 = t370;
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
    *(uint8_t*)0x7fff001fee97 = t371;
    *(uint8_t*)0x7fff001fee96 = t372;
    *(uint8_t*)0x7fff001fee95 = t373;
    *(uint8_t*)0x7fff001fee94 = t374;
    *(uint8_t*)0x7fff001fee93 = t375;
    *(uint8_t*)0x7fff001fee92 = t376;
    *(uint8_t*)0x7fff001fee91 = t377;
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
    *(uint8_t*)0x7fff001feecf = t378;
    *(uint8_t*)0x7fff001feece = t379;
    *(uint8_t*)0x7fff001feecd = t380;
    *(uint8_t*)0x7fff001feecc = t381;
    *(uint8_t*)0x7fff001feecb = t382;
    *(uint8_t*)0x7fff001feeca = t383;
    *(uint8_t*)0x7fff001feec9 = t384;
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
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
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
    *(uint8_t*)0x7fff001fee27 = t385;
    *(uint8_t*)0x7fff001fee26 = t386;
    *(uint8_t*)0x7fff001fee25 = t387;
    *(uint8_t*)0x7fff001fee24 = t388;
    *(uint8_t*)0x7fff001fee23 = t389;
    *(uint8_t*)0x7fff001fee22 = t390;
    *(uint8_t*)0x7fff001fee21 = t391;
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
    *(uint8_t*)0x7fff001fef2f = t392;
    *(uint8_t*)0x7fff001fef2e = t393;
    *(uint8_t*)0x7fff001fef2d = t394;
    *(uint8_t*)0x7fff001fef2c = t395;
    *(uint8_t*)0x7fff001fef2b = t396;
    *(uint8_t*)0x7fff001fef2a = t397;
    *(uint8_t*)0x7fff001fef29 = t398;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t399;
    *(uint8_t*)0x7fff001fef3e = t400;
    *(uint8_t*)0x7fff001fef3d = t401;
    *(uint8_t*)0x7fff001fef3c = t402;
    *(uint8_t*)0x7fff001fef3b = t403;
    *(uint8_t*)0x7fff001fef3a = t404;
    *(uint8_t*)0x7fff001fef39 = t405;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t406;
    *(uint8_t*)0x7fff001fef46 = t407;
    *(uint8_t*)0x7fff001fef45 = t408;
    *(uint8_t*)0x7fff001fef44 = t409;
    *(uint8_t*)0x7fff001fef43 = t410;
    *(uint8_t*)0x7fff001fef42 = t411;
    *(uint8_t*)0x7fff001fef41 = t412;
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
    *(uint8_t*)0x7fff001fef67 = t413;
    *(uint8_t*)0x7fff001fef66 = t414;
    *(uint8_t*)0x7fff001fef65 = t415;
    *(uint8_t*)0x7fff001fef64 = t416;
    *(uint8_t*)0x7fff001fef63 = t417;
    *(uint8_t*)0x7fff001fef62 = t418;
    *(uint8_t*)0x7fff001fef61 = t419;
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
    *(uint8_t*)0x7fff001fef97 = t420;
    *(uint8_t*)0x7fff001fef96 = t421;
    *(uint8_t*)0x7fff001fef95 = t422;
    *(uint8_t*)0x7fff001fef94 = t423;
    *(uint8_t*)0x7fff001fef93 = t424;
    *(uint8_t*)0x7fff001fef92 = t425;
    *(uint8_t*)0x7fff001fef91 = t426;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t427;
    *(uint8_t*)0x7fff001fef9e = t428;
    *(uint8_t*)0x7fff001fef9d = t429;
    *(uint8_t*)0x7fff001fef9c = t430;
    *(uint8_t*)0x7fff001fef9b = t431;
    *(uint8_t*)0x7fff001fef9a = t432;
    *(uint8_t*)0x7fff001fef99 = t433;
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
    *(uint8_t*)0x7fff001fefb7 = t434;
    *(uint8_t*)0x7fff001fefb6 = t435;
    *(uint8_t*)0x7fff001fefb5 = t436;
    *(uint8_t*)0x7fff001fefb4 = t437;
    *(uint8_t*)0x7fff001fefb3 = t438;
    *(uint8_t*)0x7fff001fefb2 = t439;
    *(uint8_t*)0x7fff001fefb1 = t440;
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

    // 0x14045b1c9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401d8382: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401d8393: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bba2a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t413;
    *(uint8_t*)0x7fff001fee36 = t414;
    *(uint8_t*)0x7fff001fee35 = t415;
    *(uint8_t*)0x7fff001fee34 = t416;
    *(uint8_t*)0x7fff001fee33 = t417;
    *(uint8_t*)0x7fff001fee32 = t418;
    *(uint8_t*)0x7fff001fee31 = t419;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bba2af: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xd6;
    *(uint8_t*)0x7fff001fed66 = 0x4d;
    *(uint8_t*)0x7fff001fed65 = 0xd9;
    *(uint8_t*)0x7fff001fed64 = 0x90;
    *(uint8_t*)0x7fff001fed63 = 0xa4;
    *(uint8_t*)0x7fff001fed62 = 0x35;
    *(uint8_t*)0x7fff001fed61 = 0x6f;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x142bba2bb: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t441;
    *(uint8_t*)0x7fff001fed7e = t442;
    *(uint8_t*)0x7fff001fed7d = t443;
    *(uint8_t*)0x7fff001fed7c = t444;
    *(uint8_t*)0x7fff001fed7b = t445;
    *(uint8_t*)0x7fff001fed7a = t446;
    *(uint8_t*)0x7fff001fed79 = t447;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x142bba2e5: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t448;
    *(uint8_t*)0x7fff001fecd6 = t449;
    *(uint8_t*)0x7fff001fecd5 = t450;
    *(uint8_t*)0x7fff001fecd4 = t451;
    *(uint8_t*)0x7fff001fecd3 = t452;
    *(uint8_t*)0x7fff001fecd2 = t453;
    *(uint8_t*)0x7fff001fecd1 = t454;
    *(uint64_t*)0x7fff001fecd0 = v2818;

    // 0x142bba2f8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa6fd8e8fd6b83607;

    // 0x142bba2ff: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v2866;

    // 0x142bba30f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa6fd8e8fd6b83608;

    // 0x142bba316: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2896;

    // 0x142bba326: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb9e8fe157fdc88b0;

    // 0x142bba32d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2926;

    // 0x142bba33b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb9e8fe157fdc88af;

    // 0x142bba35d: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t455;
    *(uint8_t*)0x7fff001fecce = t456;
    *(uint8_t*)0x7fff001feccd = t457;
    *(uint8_t*)0x7fff001feccc = t458;
    *(uint8_t*)0x7fff001feccb = t459;
    *(uint8_t*)0x7fff001fecca = t460;
    *(uint8_t*)0x7fff001fecc9 = t461;
    *(uint64_t*)0x7fff001fecc8 = v2972;

    // 0x142bba369: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t462;
    *(uint8_t*)0x7fff001fedd6 = t463;
    *(uint8_t*)0x7fff001fedd5 = t464;
    *(uint8_t*)0x7fff001fedd4 = t465;
    *(uint8_t*)0x7fff001fedd3 = t466;
    *(uint8_t*)0x7fff001fedd2 = t467;
    *(uint8_t*)0x7fff001fedd1 = t468;
    *(uint64_t*)0x7fff001fedd0 = v2987;

    // 0x142bba372: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3000;

    // 0x142bba37b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t469;
    *(uint8_t*)0x7fff001fedee = t470;
    *(uint8_t*)0x7fff001feded = t471;
    *(uint8_t*)0x7fff001fedec = t472;
    *(uint8_t*)0x7fff001fedeb = t473;
    *(uint8_t*)0x7fff001fedea = t474;
    *(uint8_t*)0x7fff001fede9 = t475;
    *(uint64_t*)0x7fff001fede8 = v3013;

    // 0x142bba397: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t476;
    *(uint8_t*)0x7fff001fecee = t477;
    *(uint8_t*)0x7fff001feced = t478;
    *(uint8_t*)0x7fff001fecec = t479;
    *(uint8_t*)0x7fff001feceb = t480;
    *(uint8_t*)0x7fff001fecea = t481;
    *(uint8_t*)0x7fff001fece9 = t482;
    *(uint64_t*)0x7fff001fece8 = v3030;

    // 0x142bba3ae: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t483;
    *(uint8_t*)0x7fff001fece6 = t484;
    *(uint8_t*)0x7fff001fece5 = t485;
    *(uint8_t*)0x7fff001fece4 = t486;
    *(uint8_t*)0x7fff001fece3 = t487;
    *(uint8_t*)0x7fff001fece2 = t488;
    *(uint8_t*)0x7fff001fece1 = t489;
    *(uint64_t*)0x7fff001fece0 = v3045;

    // 0x142bba3bd: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t490;
    *(uint8_t*)0x7fff001fedde = t491;
    *(uint8_t*)0x7fff001feddd = t492;
    *(uint8_t*)0x7fff001feddc = t493;
    *(uint8_t*)0x7fff001feddb = t494;
    *(uint8_t*)0x7fff001fedda = t495;
    *(uint8_t*)0x7fff001fedd9 = t496;
    *(uint64_t*)0x7fff001fedd8 = v3058;

    // 0x142bba3c9: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t497;
    *(uint8_t*)0x7fff001fecde = t498;
    *(uint8_t*)0x7fff001fecdd = t499;
    *(uint8_t*)0x7fff001fecdc = t500;
    *(uint8_t*)0x7fff001fecdb = t501;
    *(uint8_t*)0x7fff001fecda = t502;
    *(uint8_t*)0x7fff001fecd9 = t503;
    *(uint64_t*)0x7fff001fecd8 = v3071;

    // 0x142bba3d8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t504;
    *(uint8_t*)0x7fff001fed86 = t505;
    *(uint8_t*)0x7fff001fed85 = t506;
    *(uint8_t*)0x7fff001fed84 = t507;
    *(uint8_t*)0x7fff001fed83 = t508;
    *(uint8_t*)0x7fff001fed82 = t509;
    *(uint8_t*)0x7fff001fed81 = t510;
    *(uint64_t*)0x7fff001fed80 = v3084;

    // 0x142bba3e7: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t511;
    *(uint8_t*)0x7fff001fecc6 = t512;
    *(uint8_t*)0x7fff001fecc5 = t513;
    *(uint8_t*)0x7fff001fecc4 = t514;
    *(uint8_t*)0x7fff001fecc3 = t515;
    *(uint8_t*)0x7fff001fecc2 = t516;
    *(uint8_t*)0x7fff001fecc1 = t517;
    *(uint64_t*)0x7fff001fecc0 = v3097;

    // 0x142bba3ee: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x7fff001fed5f = t455;
    *(uint8_t*)0x7fff001fed5e = t456;
    *(uint8_t*)0x7fff001fed5d = t457;
    *(uint8_t*)0x7fff001fed5c = t458;
    *(uint8_t*)0x7fff001fed5b = t459;
    *(uint8_t*)0x7fff001fed5a = t460;
    *(uint8_t*)0x7fff001fed59 = t461;
    *(uint64_t*)0x7fff001fed58 = v2972;

    // 0x142bba402: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3026;

    // 0x142bba409: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3143;

    // 0x142bba435: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t518;
    *(uint8_t*)0x7fff001fed6e = t519;
    *(uint8_t*)0x7fff001fed6d = t520;
    *(uint8_t*)0x7fff001fed6c = t521;
    *(uint8_t*)0x7fff001fed6b = t522;
    *(uint8_t*)0x7fff001fed6a = t523;
    *(uint8_t*)0x7fff001fed69 = t524;
    *(uint64_t*)0x7fff001fed68 = v3202;

    // 0x142bba449: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3028;

    // 0x142bba456: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3244;

    // 0x142bba49e: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x142bba520: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3332;

    // 0x142bba549: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3440;

    // 0x142bba56d: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t525;
    *(uint8_t*)0x7fff001fecfe = t526;
    *(uint8_t*)0x7fff001fecfd = t527;
    *(uint8_t*)0x7fff001fecfc = t528;
    *(uint8_t*)0x7fff001fecfb = t529;
    *(uint8_t*)0x7fff001fecfa = t530;
    *(uint8_t*)0x7fff001fecf9 = t531;
    *(uint64_t*)0x7fff001fecf8 = v3555;

    // 0x142bba5b7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bba5c1: mov dword ptr [rbx + rcx], esi
    *(uint8_t*)0x7fff001fed5b = t529;
    *(uint8_t*)0x7fff001fed5a = t530;
    *(uint8_t*)0x7fff001fed59 = t531;
    *(uint32_t*)0x7fff001fed58 = t532;

    // 0x142bba606: cmp r13, rax
    *(bytes<0>*)<sym> = 0x23d84c62a4ffb428;

    // 0x142bba620: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3749;

    // 0x142bba628: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = v3111;
    *(uint8_t*)0x7fff001fed4e = v3112;
    *(uint8_t*)0x7fff001fed4d = v3113;
    *(uint8_t*)0x7fff001fed4c = v3114;
    *(uint8_t*)0x7fff001fed4b = v3659;
    *(uint8_t*)0x7fff001fed4a = v3660;
    *(uint8_t*)0x7fff001fed49 = v3661;
    *(uint64_t*)0x7fff001fed48 = v3786;

    // 0x142bba68d: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3708;

    // 0x142bba6ef: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = v3111;
    *(uint8_t*)0x7fff001fee0e = v3112;
    *(uint8_t*)0x7fff001fee0d = v3113;
    *(uint8_t*)0x7fff001fee0c = v3114;
    *(uint8_t*)0x7fff001fee0b = v3659;
    *(uint8_t*)0x7fff001fee0a = v3660;
    *(uint8_t*)0x7fff001fee09 = v3661;
    *(uint64_t*)0x7fff001fee08 = v4019;

    // 0x142bba785: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xec;
    *(uint64_t*)0x7fff001fed00 = v4191;

    // 0x142bba7a6: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0xf8;
    *(uint8_t*)0x7fff001fedc6 = 0xf8;
    *(uint8_t*)0x7fff001fedc5 = 0xe7;
    *(uint8_t*)0x7fff001fedc4 = 0x74;
    *(uint8_t*)0x7fff001fedc3 = 0x75;
    *(uint8_t*)0x7fff001fedc2 = 0x99;
    *(uint8_t*)0x7fff001fedc1 = 0x6d;
    *(uint64_t*)0x7fff001fedc0 = v2820;

    // 0x142bba7f8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4317;

    // 0x142bba845: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = t533;
    *(uint8_t*)0x7fff001fed16 = t534;
    *(uint8_t*)0x7fff001fed15 = t535;
    *(uint8_t*)0x7fff001fed14 = t536;
    *(uint8_t*)0x7fff001fed13 = t537;
    *(uint8_t*)0x7fff001fed12 = t538;
    *(uint8_t*)0x7fff001fed11 = t539;
    *(uint64_t*)0x7fff001fed10 = v4422;

    // 0x142bba851: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3;
    *(uint64_t*)0x7fff001fed08 = v4437;

    // 0x142bba86f: cmp rax, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bba8ae: cmp qword ptr [rbp - 0x18], r9
    *(bytes<0>*)<sym> = v4317;

    // 0x142bba8b5: cmp rdi, r9
    *(bytes<0>*)<sym> = v4370;

    // 0x142bba8dd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bba8f4: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x7d;
    *(uint8_t*)0x7fff001fecf6 = 0x8;
    *(uint8_t*)0x7fff001fecf5 = 0xdd;
    *(uint8_t*)0x7fff001fecf4 = 0x5;
    *(uint8_t*)0x7fff001fecf3 = 0x46;
    *(uint8_t*)0x7fff001fecf2 = 0x89;
    *(uint8_t*)0x7fff001fecf1 = 0x63;
    *(uint64_t*)0x7fff001fecf0 = v4694;

    // 0x142bba92d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x7d;
    *(uint8_t*)0x7fff001fed1e = 0x8;
    *(uint8_t*)0x7fff001fed1d = 0xdd;
    *(uint8_t*)0x7fff001fed1c = 0x5;
    *(uint8_t*)0x7fff001fed1b = 0x46;
    *(uint8_t*)0x7fff001fed1a = 0x89;
    *(uint8_t*)0x7fff001fed19 = 0x63;
    *(uint64_t*)0x7fff001fed18 = v4762;

    // 0x142bbaa5c: cmp r9, rax
    *(bytes<0>*)<sym> = t540;

    // 0x142bbaa67: and eax, edx
    *(bytes<0>*)<sym> = t541;

    // 0x142bbaa6c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t542;
    *(uint8_t*)0x7fff001fee1e = t543;
    *(uint8_t*)0x7fff001fee1d = t544;
    *(uint8_t*)0x7fff001fee1c = t545;
    *(uint8_t*)0x7fff001fee1b = t546;
    *(uint8_t*)0x7fff001fee1a = t547;
    *(uint8_t*)0x7fff001fee19 = t548;
    *(uint64_t*)0x7fff001fee18 = v5127;

    // 0x142bbab0a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t549;
    *(uint8_t*)0x7fff001fed3e = t550;
    *(uint8_t*)0x7fff001fed3d = t551;
    *(uint8_t*)0x7fff001fed3c = t552;
    *(uint8_t*)0x7fff001fed3b = t553;
    *(uint8_t*)0x7fff001fed3a = t554;
    *(uint8_t*)0x7fff001fed39 = t555;
    *(uint64_t*)0x7fff001fed38 = v5302;

    // 0x142bbab28: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t556;
    *(uint8_t*)0x7fff001fede6 = t557;
    *(uint8_t*)0x7fff001fede5 = t558;
    *(uint8_t*)0x7fff001fede4 = t559;
    *(uint8_t*)0x7fff001fede3 = t560;
    *(uint8_t*)0x7fff001fede2 = t561;
    *(uint8_t*)0x7fff001fede1 = t562;
    *(uint64_t*)0x7fff001fede0 = v5342;

    // 0x142bbab3e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5370;

    // 0x142bbaba0: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t563;
    *(uint8_t*)0x7fff001fed46 = t564;
    *(uint8_t*)0x7fff001fed45 = t565;
    *(uint8_t*)0x7fff001fed44 = t566;
    *(uint8_t*)0x7fff001fed43 = t567;
    *(uint8_t*)0x7fff001fed42 = t568;
    *(uint8_t*)0x7fff001fed41 = t569;
    *(uint64_t*)0x7fff001fed40 = v5482;

    // 0x142bbabaf: movzx ecx, cl
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x142bbabb2: and edx, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x142bbabb7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t573;
    *(uint8_t*)0x7fff001fee26 = t574;
    *(uint8_t*)0x7fff001fee25 = t575;
    *(uint8_t*)0x7fff001fee24 = t576;
    *(uint8_t*)0x7fff001fee23 = t577;
    *(uint8_t*)0x7fff001fee22 = t578;
    *(uint8_t*)0x7fff001fee21 = t579;
    *(uint64_t*)0x7fff001fee20 = v5509;

    // 0x142bbacab: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x6b;
    *(uint8_t*)0x7fff001fed56 = 0xf3;
    *(uint8_t*)0x7fff001fed55 = 0x6d;
    *(uint8_t*)0x7fff001fed54 = 0x72;
    *(uint8_t*)0x7fff001fed53 = 0xfb;
    *(uint8_t*)0x7fff001fed52 = 0xeb;
    *(uint8_t*)0x7fff001fed51 = 0xbb;
    *(uint64_t*)0x7fff001fed50 = v5800;

    // 0x142bbacf7: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x142bbad36: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5975;

    // 0x142bbad44: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5995;

    // 0x142bbad53: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x9d;
    *(uint8_t*)0x7fff001fed26 = 0x54;
    *(uint8_t*)0x7fff001fed25 = 0xba;
    *(uint8_t*)0x7fff001fed24 = 0x60;
    *(uint8_t*)0x7fff001fed23 = 0x47;
    *(uint8_t*)0x7fff001fed22 = 0x8f;
    *(uint8_t*)0x7fff001fed21 = 0x27;
    *(uint64_t*)0x7fff001fed20 = v6024;

    // 0x142bbae52: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6306;

    // 0x142bbae9f: cmp r12, rcx
    *(bytes<0>*)<sym> = t580;

    // 0x142bbaec8: movzx ecx, r9b
    *(bytes<0>*)<sym> = t581;
    *(bytes<0>*)<sym> = t582;

    // 0x142bbaecc: and esi, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x142bbaedb: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t584;
    *(uint8_t*)0x7fff001fed2e = t585;
    *(uint8_t*)0x7fff001fed2d = t586;
    *(uint8_t*)0x7fff001fed2c = t587;
    *(uint8_t*)0x7fff001fed2b = t588;
    *(uint8_t*)0x7fff001fed2a = t589;
    *(uint8_t*)0x7fff001fed29 = t590;
    *(uint64_t*)0x7fff001fed28 = v6479;

    // 0x142bbaf2e: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t591;
    *(uint8_t*)0x7fff001fed36 = t592;
    *(uint8_t*)0x7fff001fed35 = t593;
    *(uint8_t*)0x7fff001fed34 = t594;
    *(uint8_t*)0x7fff001fed33 = t595;
    *(uint8_t*)0x7fff001fed32 = t596;
    *(uint8_t*)0x7fff001fed31 = t597;
    *(uint64_t*)0x7fff001fed30 = v6466;

    // 0x142bbaf3c: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t598;
    *(uint8_t*)0x7fff001fee2e = t599;
    *(uint8_t*)0x7fff001fee2d = t600;
    *(uint8_t*)0x7fff001fee2c = t601;
    *(uint8_t*)0x7fff001fee2b = t602;
    *(uint8_t*)0x7fff001fee2a = t603;
    *(uint8_t*)0x7fff001fee29 = t604;
    *(uint64_t*)0x7fff001fee28 = v6614;

    // 0x142bbaf71: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t605;
    *(uint8_t*)0x7fff001fed96 = t606;
    *(uint8_t*)0x7fff001fed95 = t607;
    *(uint8_t*)0x7fff001fed94 = t608;
    *(uint8_t*)0x7fff001fed93 = t609;
    *(uint8_t*)0x7fff001fed92 = t610;
    *(uint8_t*)0x7fff001fed91 = t611;
    *(uint64_t*)0x7fff001fed90 = v6675;

    // 0x142bbafb6: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t612;
    *(uint8_t*)0x7fff001fee06 = t613;
    *(uint8_t*)0x7fff001fee05 = t614;
    *(uint8_t*)0x7fff001fee04 = t615;
    *(uint8_t*)0x7fff001fee03 = t616;
    *(uint8_t*)0x7fff001fee02 = t617;
    *(uint8_t*)0x7fff001fee01 = t618;
    *(uint64_t*)0x7fff001fee00 = v6781;

    // 0x142bbafde: cmp qword ptr [rbp - 0xe0], 0
    *(bytes<0>*)<sym> = v5800;

    // 0x142bbb014: movzx eax, cl
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x142bbb01d: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6920;

    // 0x142bbb024: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t621;
    *(uint8_t*)0x7fff001fedd6 = t622;
    *(uint8_t*)0x7fff001fedd5 = t623;
    *(uint8_t*)0x7fff001fedd4 = t624;
    *(uint8_t*)0x7fff001fedd3 = t625;
    *(uint8_t*)0x7fff001fedd2 = t626;
    *(uint8_t*)0x7fff001fedd1 = t627;
    *(uint64_t*)0x7fff001fedd0 = v6836;

    // 0x142bbb032: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t628;
    *(uint8_t*)0x7fff001fede6 = t629;
    *(uint8_t*)0x7fff001fede5 = t630;
    *(uint8_t*)0x7fff001fede4 = t631;
    *(uint8_t*)0x7fff001fede3 = t632;
    *(uint8_t*)0x7fff001fede2 = t633;
    *(uint8_t*)0x7fff001fede1 = t634;
    *(uint64_t*)0x7fff001fede0 = v6962;

    // 0x142bbb075: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t635;
    *(uint8_t*)0x7fff001fedbe = t636;
    *(uint8_t*)0x7fff001fedbd = t637;
    *(uint8_t*)0x7fff001fedbc = t638;
    *(uint8_t*)0x7fff001fedbb = t639;
    *(uint8_t*)0x7fff001fedba = t640;
    *(uint8_t*)0x7fff001fedb9 = t641;
    *(uint64_t*)0x7fff001fedb8 = v7070;

    // 0x142bbb07b: or ecx, eax
    *(bytes<0>*)<sym> = t642;

    // 0x142bbb07d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t643;
    *(uint8_t*)0x7fff001fedce = t644;
    *(uint8_t*)0x7fff001fedcd = t645;
    *(uint8_t*)0x7fff001fedcc = t646;
    *(uint8_t*)0x7fff001fedcb = t647;
    *(uint8_t*)0x7fff001fedca = t648;
    *(uint8_t*)0x7fff001fedc9 = t649;
    *(uint64_t*)0x7fff001fedc8 = v7092;

    // 0x142bbb0dc: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t650;
    *(uint8_t*)0x7fff001fedee = t651;
    *(uint8_t*)0x7fff001feded = t652;
    *(uint8_t*)0x7fff001fedec = t653;
    *(uint8_t*)0x7fff001fedeb = t654;
    *(uint8_t*)0x7fff001fedea = t655;
    *(uint8_t*)0x7fff001fede9 = t656;
    *(uint64_t*)0x7fff001fede8 = v7190;

    // 0x142bbb0e3: mov eax, edx
    *(bytes<0>*)<sym> = t657;

    // 0x142bbb0ec: or eax, r12d
    *(bytes<0>*)<sym> = t658;

    // 0x142bbb0ef: lea r14d, [r12 + r13]
    *(bytes<0>*)<sym> = t659;

    // 0x142bbb0f6: sub r14d, eax
    *(bytes<0>*)<sym> = t660;

    // 0x142bbb0fe: mov ecx, edx
    *(bytes<0>*)<sym> = t657;

    // 0x142bbb100: and ecx, edi
    *(bytes<0>*)<sym> = t661;

    // 0x142bbb102: and ebx, edi
    *(bytes<0>*)<sym> = t662;

    // 0x142bbb104: and r14d, edi
    *(bytes<0>*)<sym> = t663;

    // 0x142bbb10e: mov r11d, eax
    *(bytes<0>*)<sym> = t664;

    // 0x142bbb111: and r11d, edi
    *(bytes<0>*)<sym> = t665;

    // 0x142bbb11b: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t666;

    // 0x142bbb11f: or eax, edx
    *(bytes<0>*)<sym> = t667;

    // 0x142bbb123: cmp ecx, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x142bbb12b: cmp r14d, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x142bbb135: mov r10d, dword ptr [r10 + r15]
    *(bytes<0>*)<sym> = t532;

    // 0x142bbb139: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t670;
    *(uint8_t*)0x7fff001fedde = t671;
    *(uint8_t*)0x7fff001feddd = t672;
    *(uint8_t*)0x7fff001feddc = t673;
    *(uint8_t*)0x7fff001feddb = t529;
    *(uint8_t*)0x7fff001fedda = t530;
    *(uint8_t*)0x7fff001fedd9 = t531;
    *(uint64_t*)0x7fff001fedd8 = v7342;

    // 0x142bbb155: mov qword ptr [rbx + r10], r15
    *(uint8_t*)0x7fff001ff00f = 0x7d;
    *(uint8_t*)0x7fff001ff00e = 0x8;
    *(uint8_t*)0x7fff001ff00d = 0xdd;
    *(uint8_t*)0x7fff001ff00c = 0x5;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x89;
    *(uint8_t*)0x7fff001ff009 = 0x63;
    *(uint64_t*)0x7fff001ff008 = v7361;

    // 0x142bbb159: add r8d, esi
    *(bytes<0>*)<sym> = t674;

    // 0x142bbb15f: and ebx, edi
    *(bytes<0>*)<sym> = t675;

    // 0x142bbb161: sub r8d, eax
    *(bytes<0>*)<sym> = t676;

    // 0x142bbb164: sub r8d, ecx
    *(bytes<0>*)<sym> = t677;

    // 0x142bbb167: and edi, r8d
    *(bytes<0>*)<sym> = t678;

    // 0x142bbb17f: mov r10d, r15d
    *(bytes<0>*)<sym> = t679;

    // 0x142bbb185: cmp r11d, ebx
    *(bytes<0>*)<sym> = t680;

    // 0x142bbb18c: add edx, esi
    *(bytes<0>*)<sym> = t681;

    // 0x142bbb18e: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t682;

    // 0x142bbb19d: cmp edi, ebx
    *(bytes<0>*)<sym> = t683;

    // 0x142bbb1aa: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee47 = t684;
    *(uint8_t*)0x7fff001fee46 = t685;
    *(uint8_t*)0x7fff001fee45 = t686;
    *(uint8_t*)0x7fff001fee44 = t687;
    *(uint8_t*)0x7fff001fee43 = t688;
    *(uint8_t*)0x7fff001fee42 = t689;
    *(uint8_t*)0x7fff001fee41 = t690;
    *(uint64_t*)0x7fff001fee40 = v7513;

    // 0x142bbb1ad: mov qword ptr [rbx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t691;
    *(uint8_t*)0x7fff001fee4e = t692;
    *(uint8_t*)0x7fff001fee4d = t693;
    *(uint8_t*)0x7fff001fee4c = t694;
    *(uint8_t*)0x7fff001fee4b = t695;
    *(uint8_t*)0x7fff001fee4a = t696;
    *(uint8_t*)0x7fff001fee49 = t697;
    *(uint64_t*)0x7fff001fee48 = v6803;

    // 0x142bbb1b5: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t698;
    *(uint8_t*)0x7fff001fee76 = t699;
    *(uint8_t*)0x7fff001fee75 = t700;
    *(uint8_t*)0x7fff001fee74 = t701;
    *(uint8_t*)0x7fff001fee73 = t702;
    *(uint8_t*)0x7fff001fee72 = t703;
    *(uint8_t*)0x7fff001fee71 = t704;
    *(uint64_t*)0x7fff001fee70 = v7537;

    // 0x142bbb1bd: mov qword ptr [rbx + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t705;
    *(uint8_t*)0x7fff001fee8e = t706;
    *(uint8_t*)0x7fff001fee8d = t707;
    *(uint8_t*)0x7fff001fee8c = t708;
    *(uint8_t*)0x7fff001fee8b = t709;
    *(uint8_t*)0x7fff001fee8a = t710;
    *(uint8_t*)0x7fff001fee89 = t711;
    *(uint64_t*)0x7fff001fee88 = v7550;

    // 0x142bbb1c5: mov qword ptr [rbx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t712;
    *(uint8_t*)0x7fff001fee96 = t713;
    *(uint8_t*)0x7fff001fee95 = t714;
    *(uint8_t*)0x7fff001fee94 = t715;
    *(uint8_t*)0x7fff001fee93 = t716;
    *(uint8_t*)0x7fff001fee92 = t717;
    *(uint8_t*)0x7fff001fee91 = t718;
    *(uint64_t*)0x7fff001fee90 = v7563;

    // 0x142bbb1cc: add eax, ecx
    *(bytes<0>*)<sym> = t719;

    // 0x142bbb1ce: neg eax
    *(bytes<0>*)<sym> = t720;

    // 0x142bbb1d0: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t721;

    // 0x142bbb1f5: movzx ecx, r15b
    *(bytes<0>*)<sym> = t722;
    *(bytes<0>*)<sym> = t723;

    // 0x142bbb23d: mov edi, r13d
    *(bytes<0>*)<sym> = t724;

    // 0x142bbb240: or edi, r12d
    *(bytes<0>*)<sym> = t725;

    // 0x142bbb243: cmp rsi, rdx
    *(bytes<0>*)<sym> = t726;

    // 0x142bbb246: adc r13d, r12d
    *(bytes<0>*)<sym> = t727;

    // 0x142bbb24c: cmp rsi, rcx
    *(bytes<0>*)<sym> = t728;

    // 0x142bbb24f: sbb r13d, edi
    *(bytes<0>*)<sym> = t729;

    // 0x142bbb281: mov qword ptr [rbx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t730;
    *(uint8_t*)0x7fff001fef2e = t731;
    *(uint8_t*)0x7fff001fef2d = t732;
    *(uint8_t*)0x7fff001fef2c = t733;
    *(uint8_t*)0x7fff001fef2b = t734;
    *(uint8_t*)0x7fff001fef2a = t735;
    *(uint8_t*)0x7fff001fef29 = t736;
    *(uint64_t*)0x7fff001fef28 = v7867;

    // 0x142bbb371: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t737;
    *(uint8_t*)0x7fff001fef36 = t738;
    *(uint8_t*)0x7fff001fef35 = t739;
    *(uint8_t*)0x7fff001fef34 = t740;
    *(uint8_t*)0x7fff001fef33 = t741;
    *(uint8_t*)0x7fff001fef32 = t742;
    *(uint8_t*)0x7fff001fef31 = t743;
    *(uint64_t*)0x7fff001fef30 = v8117;

    // 0x142bbb3a6: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t744;
    *(uint8_t*)0x7fff001fef3e = t745;
    *(uint8_t*)0x7fff001fef3d = t746;
    *(uint8_t*)0x7fff001fef3c = t747;
    *(uint8_t*)0x7fff001fef3b = t748;
    *(uint8_t*)0x7fff001fef3a = t749;
    *(uint8_t*)0x7fff001fef39 = t750;
    *(uint64_t*)0x7fff001fef38 = v8165;

    // 0x142bbb3d1: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t751;
    *(uint8_t*)0x7fff001fef66 = t752;
    *(uint8_t*)0x7fff001fef65 = t753;
    *(uint8_t*)0x7fff001fef64 = t754;
    *(uint8_t*)0x7fff001fef63 = t755;
    *(uint8_t*)0x7fff001fef62 = t756;
    *(uint8_t*)0x7fff001fef61 = t757;
    *(uint64_t*)0x7fff001fef60 = v8196;

    // 0x142bbb3fd: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t758;
    *(uint8_t*)0x7fff001fef96 = t759;
    *(uint8_t*)0x7fff001fef95 = t760;
    *(uint8_t*)0x7fff001fef94 = t761;
    *(uint8_t*)0x7fff001fef93 = t762;
    *(uint8_t*)0x7fff001fef92 = t763;
    *(uint8_t*)0x7fff001fef91 = t764;
    *(uint64_t*)0x7fff001fef90 = v8229;

    // 0x142bbb449: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t765;
    *(uint8_t*)0x7fff001fefb6 = t766;
    *(uint8_t*)0x7fff001fefb5 = t767;
    *(uint8_t*)0x7fff001fefb4 = t768;
    *(uint8_t*)0x7fff001fefb3 = t769;
    *(uint8_t*)0x7fff001fefb2 = t770;
    *(uint8_t*)0x7fff001fefb1 = t771;
    *(uint64_t*)0x7fff001fefb0 = v8320;

    // 0x142bbb49f: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t772;
    *(uint8_t*)0x7fff001fefde = t773;
    *(uint8_t*)0x7fff001fefdd = t774;
    *(uint8_t*)0x7fff001fefdc = t775;
    *(uint8_t*)0x7fff001fefdb = t776;
    *(uint8_t*)0x7fff001fefda = t777;
    *(uint8_t*)0x7fff001fefd9 = t778;
    *(uint64_t*)0x7fff001fefd8 = v8397;

    // 0x1403f3d93: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x3d;
    *(uint64_t*)0x7fff001fee38 = 0x1403f3d98;

    // 0x1403f3da0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x3d;
    *(uint64_t*)0x7fff001feff8 = 0x1403f3da4;

    // 0x7d08dd05468963aa: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t779;
    *(uint8_t*)0x7d08dd05468963aa = t779;

    // 0x7d08dd05468963ac: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t780;
    *(uint8_t*)0x7d08dd05468963aa = t780;

    // 0x7d08dd05468963ae: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t781;
    *(uint8_t*)0x7d08dd05468963aa = t781;

    // 0x7d08dd05468963b0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t782;
    *(uint8_t*)0x7d08dd05468963aa = t782;

    // 0x7d08dd05468963b2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t783;
    *(uint8_t*)0x7d08dd05468963aa = t783;

    // 0x7d08dd05468963b4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t784;
    *(uint8_t*)0x7d08dd05468963aa = t784;

    // 0x7d08dd05468963b6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t785;
    *(uint8_t*)0x7d08dd05468963aa = t785;

    // 0x7d08dd05468963b8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t786;
    *(uint8_t*)0x7d08dd05468963aa = t786;

    // 0x7d08dd05468963ba: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t787;
    *(uint8_t*)0x7d08dd05468963aa = t787;

    // 0x7d08dd05468963bc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t788;
    *(uint8_t*)0x7d08dd05468963aa = t788;

    // 0x7d08dd05468963be: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t789;
    *(uint8_t*)0x7d08dd05468963aa = t789;

    // 0x7d08dd05468963c0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t790;
    *(uint8_t*)0x7d08dd05468963aa = t790;

    // 0x7d08dd05468963c2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t791;
    *(uint8_t*)0x7d08dd05468963aa = t791;

    // 0x7d08dd05468963c4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t792;
    *(uint8_t*)0x7d08dd05468963aa = t792;

    // 0x7d08dd05468963c6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t793;
    *(uint8_t*)0x7d08dd05468963aa = t793;

    // 0x7d08dd05468963c8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t794;
    *(uint8_t*)0x7d08dd05468963aa = t794;

    // 0x7d08dd05468963ca: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t795;
    *(uint8_t*)0x7d08dd05468963aa = t795;

    // 0x7d08dd05468963cc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t796;
    *(uint8_t*)0x7d08dd05468963aa = t796;

    // 0x7d08dd05468963ce: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t797;
    *(uint8_t*)0x7d08dd05468963aa = t797;

    // 0x7d08dd05468963d0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t798;
    *(uint8_t*)0x7d08dd05468963aa = t798;

    // 0x7d08dd05468963d2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t799;
    *(uint8_t*)0x7d08dd05468963aa = t799;

    // 0x7d08dd05468963d4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t800;
    *(uint8_t*)0x7d08dd05468963aa = t800;

    // 0x7d08dd05468963d6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t801;
    *(uint8_t*)0x7d08dd05468963aa = t801;

    // 0x7d08dd05468963d8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t802;
    *(uint8_t*)0x7d08dd05468963aa = t802;

    // 0x7d08dd05468963da: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t803;
    *(uint8_t*)0x7d08dd05468963aa = t803;

    // 0x7d08dd05468963dc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t804;
    *(uint8_t*)0x7d08dd05468963aa = t804;

    // 0x7d08dd05468963de: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t805;
    *(uint8_t*)0x7d08dd05468963aa = t805;

    // 0x7d08dd05468963e0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t806;
    *(uint8_t*)0x7d08dd05468963aa = t806;

    // 0x7d08dd05468963e2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t807;
    *(uint8_t*)0x7d08dd05468963aa = t807;

    // 0x7d08dd05468963e4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t808;
    *(uint8_t*)0x7d08dd05468963aa = t808;

    // 0x7d08dd05468963e6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t809;
    *(uint8_t*)0x7d08dd05468963aa = t809;

    // 0x7d08dd05468963e8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t810;
    *(uint8_t*)0x7d08dd05468963aa = t810;

    // 0x7d08dd05468963ea: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t811;
    *(uint8_t*)0x7d08dd05468963aa = t811;

    // 0x7d08dd05468963ec: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t812;
    *(uint8_t*)0x7d08dd05468963aa = t812;

    // 0x7d08dd05468963ee: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t813;
    *(uint8_t*)0x7d08dd05468963aa = t813;

    // 0x7d08dd05468963f0: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t814;
    *(uint8_t*)0x7d08dd05468963aa = t814;

    // 0x7d08dd05468963f2: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t815;
    *(uint8_t*)0x7d08dd05468963aa = t815;

    // 0x7d08dd05468963f4: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t816;
    *(uint8_t*)0x7d08dd05468963aa = t816;

    // 0x7d08dd05468963f6: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t817;
    *(uint8_t*)0x7d08dd05468963aa = t817;

    // 0x7d08dd05468963f8: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t818;
    *(uint8_t*)0x7d08dd05468963aa = t818;

    // 0x7d08dd05468963fa: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t819;
    *(uint8_t*)0x7d08dd05468963aa = t819;

    // 0x7d08dd05468963fc: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t820;
    *(uint8_t*)0x7d08dd05468963aa = t820;

    // 0x7d08dd05468963fe: add byte ptr [rax], al
    *(uint8_t*)0x7d08dd05468963aa = t821;
    *(uint8_t*)0x7d08dd05468963aa = t821;
```
