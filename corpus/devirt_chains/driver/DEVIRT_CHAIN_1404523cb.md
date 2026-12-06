# Devirtualized pseudocode — chain driver_1404523cb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404523cb` |
| seed | `0x7c4b1b2c6d9ad69f` |
| insns_emulated | `3093` |
| expected_insns | `3032` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403928e8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2731 |
| raw mem_writes | 2881 |
| stmts after lifting | 5612 |
| constant-only writes before fold | 3545 |
| constant-only writes after fold  | 3545 |
| byte-stores coalesced | 296 |
| stmts killed by DCE | 2651 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0c0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4814 ^ v4810)
    t2 = (v4816 * v4810)
    t3 = (v4827 >> 0x3c)
    t4 = (v4836 >> 0x20)
    t5 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
    t6 = (v4845 ^ v4823)
    t7 = (v4862 * v4810)
    t8 = (v4875 ^ v4873)
    t9 = (v4877 * v4873)
   t10 = (v4888 >> 0x3c)
   t11 = (v4897 >> 0x20)
   t12 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t13 = (v4906 ^ v4884)
   t14 = (v4913 * v4873)
   t15 = (v4920 ^ v4869)
   t16 = (v5015 ^ v5008)
   t17 = concat(0x0, ((v5029 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v5044)
   t19 = (v5056 ^ v5054)
   t20 = (v5060 * v5054)
   t21 = (v5071 >> 0x3c)
   t22 = (v5080 >> 0x20)
   t23 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
   t24 = (v5089 ^ v5067)
   t25 = (v5096 * v5054)
   t26 = (v5103 ^ v4869)
   t27 = (v5123 ^ v5116)
   t28 = concat(0x0, ((v5137 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v5152)
   t30 = (v5164 ^ v5162)
   t31 = (v5166 * v5162)
   t32 = (v5177 >> 0x3c)
   t33 = (v5186 >> 0x20)
   t34 = (v5188 >> (zext<64>(extract<7:0>(v5179)) & 0x3f))
   t35 = (v5195 ^ v5173)
   t36 = (v5219 * v5162)
   t37 = (v5226 ^ v4869)
   t38 = (v5237 ^ v5230)
   t39 = concat(0x0, ((v5244 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v5270)
   t41 = (v5058 ^ v5298)
   t42 = (v5300 * v5298)
   t43 = (v5311 >> 0x3c)
   t44 = (v5320 >> 0x20)
   t45 = (v5322 >> (zext<64>(extract<7:0>(v5313)) & 0x3f))
   t46 = (v5329 ^ v5307)
   t47 = (v5336 * v5298)
   t48 = (v5343 ^ v4869)
   t49 = (v5396 + v5388)
   t50 = (v5940 * v5942)
   t51 = (v5996 * v5942)
   t52 = (v6002 + v5998)
   t53 = (v6018 + v6010)
   t54 = (v6028 * v5967)
   t55 = (v6119 - v6117)
   t56 = (v6137 - v6117)
   t57 = (v6346 * v6348)
   t58 = (v6378 * v6348)
   t59 = (v6380 * v6358)
   t60 = (v6382 + v6135)
   t61 = concat(extract<63:8>(v6418), 0x1)
   t62 = concat(extract<63:8>(v6418), 0x81)
   t63 = (v6624 * v6626)
   t64 = (v6778 * v6626)
   t65 = (v6792 + v6784)
   t66 = (v6794 + v6771)
   t67 = (v6638 * v6626)
   t68 = (v6834 * v6626)
   t69 = concat(extract<63:8>(v6626), 0x80)
   t70 = (v6965 - v3171)
   t71 = (v6975 + v6967)
   t72 = (v6985 | v5132)
   t73 = concat(extract<63:8>(v6626), 0x81)
   t74 = (v6987 | v5024)
   t75 = concat(0x0, ((v7008 == 0) ? 0x1 : 0x0))
   t76 = concat(0x0, (((v7008 == 0) ? 0x1 : 0x0) | 0x1))
   t77 = concat(0x0, ((((v7008 == 0) ? 0x1 : 0x0) | 0x1) & 0x81))
   t78 = zext<?>(v7125)
   t79 = (v7128 * v6977)
   t80 = (v7135 + v3191)
   t81 = zext<?>(v7197)
   t82 = zext<?>(v7207)
   t83 = zext<?>(v7210)
   t84 = (v7229 + v5347)
   t85 = zext<?>(v7302)
   t86 = zext<?>(v7313)
   t87 = (v7237 >> 0x20)
   t88 = zext<?>(v7443)
   t89 = zext<?>(v7452)
   t90 = (v9797 * v7062)
   t91 = (v9835 + v7139)
   t92 = (v12163 * v12165)
   t93 = (v12218 * v12165)
   t94 = (v12165 * v12177)
   t95 = (v12228 ^ v9951)
   t96 = (v12220 + v12230)
   t97 = (v11932 + v9884)
   t98 = (v12394 + v11926)
   t99 = (v12568 * v12570)
  t100 = zext<?>(v12586)
  t101 = -(v12587)
  t102 = (v12206 - v12601)
  t103 = -(v12601)
  t104 = (v12613 - v12601)
  t105 = (v12617 - v12601)
  t106 = (v12619 - v12601)
  t107 = (v12818 * v12816)
  t108 = (v12824 * v12570)
  t109 = (v12835 * v12570)
  t110 = (v12570 & 0xffffffffffffff00)
  t111 = (v12848 | v12841)
  t112 = (v12857 * v12850)
  t113 = (v12859 + v12820)
  t114 = (v13154 + v13150)
  t115 = zext<?>(v13690)
  t116 = zext<?>(v13901)
  t117 = zext<?>(v13932)
  t118 = zext<?>(v13963)
  t119 = zext<?>(v14294)
  t120 = zext<?>(v14385)
  t121 = concat(v13944, v13945, v13946, v13947, v13948, v13949, v13950, v13951)
  t122 = (v14813 >> 0x22)
  t123 = (v14824 * v14822)
  t124 = extract<127:64>((zext<?>(v14824) * 0x397e310400000000))
  t125 = (v14811 & v14660)
  t126 = (v14815 + (v14815 * 0x4))
  t127 = (v14840 + (v14840 * 0x2))
  t128 = zext<?>(v14844)
  t129 = (v14855 * v14853)
  t130 = extract<127:64>((zext<?>(v14855) * 0x2d56dd7fce5f8c41))
  t131 = (v14862 + v14831)
  t132 = zext<?>(v14872)
  t133 = zext<?>(v14881)
  t134 = zext<?>(v14904)
  t135 = zext<?>(v14907)
  t136 = zext<?>(v14915)
  t137 = zext<?>(v14924)
  t138 = zext<?>(v14929)
  t139 = zext<?>(v14937)
  t140 = zext<?>(v14946)
  t141 = zext<?>(v14949)
  t142 = zext<?>(v14958)
  t143 = (v14966 >> 0x15)
  t144 = (v14975 >> 0x14)
  t145 = zext<?>(v14984)
  t146 = concat(0x0, ((v15001 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, (((~(v15018) & ~(v15022)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v15026)
  t149 = zext<?>(v15036)
  t150 = zext<?>(v15054)
  t151 = zext<?>(v15059)
  t152 = zext<?>(v15068)
  t153 = (v15069 << 0x15)
  t154 = (v14959 | v15079)
  t155 = (v15093 >> 0x2a)
  t156 = zext<?>(v15104)
  t157 = zext<?>(v15112)
  t158 = zext<?>(v15120)
  t159 = zext<?>(v15128)
  t160 = (v15136 >> 0x29)
  t161 = zext<?>(v15145)
  t162 = concat(0x0, ((v15165 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v15169)
  t164 = zext<?>(v15172)
  t165 = concat(0x0, ((v15200 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v15208)
  t167 = concat(0x0, (((~(v15225) & ~(v15229)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v15233)
  t169 = zext<?>(v15236)
  t170 = zext<?>(v15244)
  t171 = concat(0x0, ((v15265 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v15269)
  t173 = (v15278 & v15086)
  t174 = zext<?>(v15287)
  t175 = zext<?>(v15290)
  t176 = zext<?>(v15298)
  t177 = zext<?>(v15308)
  t178 = zext<?>(v15313)
  t179 = zext<?>(v15321)
  t180 = zext<?>(v15330)
  t181 = zext<?>(v15339)
  t182 = (v15331 << 0x2a)
  t183 = (v15280 | v15347)
  t184 = (v14864 >> 0x3f)
  t185 = zext<?>(v15370)
  t186 = concat(0x788, ((v15375 == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, (((v15165 == 1) ? 0x1 : 0x0) & v15049))
  t188 = concat(0x0, (((v15200 == 1) ? 0x1 : 0x0) | (((v15165 == 1) ? 0x1 : 0x0) & v15049)))
  t189 = concat(extract<63:8>(v15270), ((v15402 == 1) ? 0x1 : 0x0))
  t190 = concat(extract<63:8>(v15270), (((v15402 == 1) ? 0x1 : 0x0) & (((v15200 == 1) ? 0x1 : 0x0) | (((v15165 == 1) ? 0x1 : 0x0) & v15049))))
  t191 = concat(extract<63:8>(v15270), ((((v15402 == 1) ? 0x1 : 0x0) & (((v15200 == 1) ? 0x1 : 0x0) | (((v15165 == 1) ? 0x1 : 0x0) & v15049))) | ((v15375 == 1) ? 0x1 : 0x0)))
  t192 = concat(extract<63:8>(v15270), (((((v15402 == 1) ? 0x1 : 0x0) & (((v15200 == 1) ? 0x1 : 0x0) | (((v15165 == 1) ? 0x1 : 0x0) & v15049))) | ((v15375 == 1) ? 0x1 : 0x0)) ^ extract<7:0>((v15361 + (v15368 * 0x2)))))
  t193 = concat(0x0, (((v15265 == 1) ? 0x1 : 0x0) & (((~(v15018) & ~(v15022)) == 1) ? 0x1 : 0x0)))
  t194 = concat(0x0, ((((~(v15225) & ~(v15229)) == 1) ? 0x1 : 0x0) | (((v15265 == 1) ? 0x1 : 0x0) & (((~(v15018) & ~(v15022)) == 1) ? 0x1 : 0x0))))
  t195 = zext<?>(v15441)
  t196 = zext<?>(v15450)
  t197 = concat(0x788, ((v15464 == 1) ? 0x1 : 0x0))
  t198 = concat(0x788, (((v15464 == 1) ? 0x1 : 0x0) & ((((~(v15225) & ~(v15229)) == 1) ? 0x1 : 0x0) | (((v15265 == 1) ? 0x1 : 0x0) & (((~(v15018) & ~(v15022)) == 1) ? 0x1 : 0x0)))))
  t199 = concat(0x0, (((~(v15477) & ~(v15481)) == 1) ? 0x1 : 0x0))
  t200 = concat(0x0, ((((~(v15477) & ~(v15481)) == 1) ? 0x1 : 0x0) | (((v15464 == 1) ? 0x1 : 0x0) & ((((~(v15225) & ~(v15229)) == 1) ? 0x1 : 0x0) | (((v15265 == 1) ? 0x1 : 0x0) & (((~(v15018) & ~(v15022)) == 1) ? 0x1 : 0x0))))))
  t201 = concat(0x0, (((((~(v15477) & ~(v15481)) == 1) ? 0x1 : 0x0) | (((v15464 == 1) ? 0x1 : 0x0) & ((((~(v15225) & ~(v15229)) == 1) ? 0x1 : 0x0) | (((v15265 == 1) ? 0x1 : 0x0) & (((~(v15018) & ~(v15022)) == 1) ? 0x1 : 0x0))))) ^ (((((v15402 == 1) ? 0x1 : 0x0) & (((v15200 == 1) ? 0x1 : 0x0) | (((v15165 == 1) ? 0x1 : 0x0) & v15049))) | ((v15375 == 1) ? 0x1 : 0x0)) ^ extract<7:0>((v15361 + (v15368 * 0x2))))))
  t202 = zext<?>(v15515)
  t203 = (v15516 << 0x3f)
  t204 = ((extract<0:0>((v15354 >> 0x3f)) == 0) ? v15354 : (v15354 & (v15354 - 0x8000000000000000)))
  t205 = (v15526 | v15518)
  t206 = (v15556 - v15528)
  t207 = (v15548 + v15558)
  t208 = (v15587 + v15558)
  t209 = (v15614 + v15606)
  t210 = concat(extract<63:8>(v15234), 0x0)
  t211 = (v16587 * v16311)
  t212 = (v16595 ^ v16593)
  t213 = (v16599 * v16593)
  t214 = (v16610 >> 0x3c)
  t215 = (v16619 >> 0x20)
  t216 = (v16621 >> (zext<64>(extract<7:0>(v16612)) & 0x3f))
  t217 = (v16628 ^ v16606)
  t218 = (v16644 ^ v16642)
  t219 = (v16646 * v16642)
  t220 = (v16657 >> 0x3c)
  t221 = (v16666 >> 0x20)
  t222 = (v16668 >> (zext<64>(extract<7:0>(v16659)) & 0x3f))
  t223 = (v16635 * v16593)
  t224 = (v16675 ^ v16653)
  t225 = (v16686 * v16642)
  t226 = (v16682 ^ v16693)
  t227 = (v16706 ^ v16704)
  t228 = (v16708 * v16704)
  t229 = (v16719 >> 0x3c)
  t230 = (v16728 >> 0x20)
  t231 = (v16730 >> (zext<64>(extract<7:0>(v16721)) & 0x3f))
  t232 = (v16744 ^ v16697)
  t233 = (v16737 ^ v16715)
  t234 = (v16753 * v16704)
  t235 = (v16760 ^ v16693)
  t236 = (v16771 ^ v16764)
  t237 = (v16773 | v16746)
  t238 = (v16789 ^ v16787)
  t239 = (v16802 * v16787)
  t240 = (v16813 >> 0x3c)
  t241 = (v16822 >> 0x20)
  t242 = (v16824 >> (zext<64>(extract<7:0>(v16815)) & 0x3f))
  t243 = (v16831 ^ v16809)
  t244 = (v16838 * v16787)
  t245 = (v16845 ^ v16693)
  t246 = (v16856 ^ v16849)
  t247 = (v16858 | v16780)
  t248 = concat(0x0, ((v16910 == 1) ? 0x1 : 0x0))
  t249 = (v16938 ^ v16936)
  t250 = (v16940 * v16936)
  t251 = (v16951 >> 0x3c)
  t252 = (v16960 >> 0x20)
  t253 = (v16962 >> (zext<64>(extract<7:0>(v16953)) & 0x3f))
  t254 = (v16969 ^ v16947)
  t255 = (v16976 * v16936)
  t256 = (v16983 ^ v16693)
  t257 = (v17058 + v17002)
  t258 = (v17623 - v17621)
  t259 = (v17621 + v17655)
  t260 = (v17661 - v17668)
  t261 = (v17625 - v17690)
  t262 = (v17987 - v17668)
  t263 = (v18087 * v18089)
  t264 = (v18095 * v18089)
  t265 = (v18089 - v15528)
  t266 = (v18115 + v18134)
  t267 = (v18136 - v17594)
  t268 = (v18150 - v18152)
  t269 = (v18154 + v18162)
  t270 = (v18176 - v18172)
  t271 = (v18178 - v18152)
  t272 = (v18186 + v18162)
  t273 = (v18172 + v18152)
  t274 = (v18238 + v18230)
  t275 = (v18335 - v18333)
  t276 = (v18337 - v18345)
  t277 = (v18357 + v18355)
  t278 = (v18399 + v18385)
  t279 = (v18109 + v15528)
  t280 = (v18091 - v18426)
  t281 = (v18097 - v18426)
  t282 = (v18542 * v18544)
  t283 = (v18546 + v18550)
  t284 = (v18552 - v18560)
  t285 = (v18562 - v18146)
  t286 = (v18582 * v18544)
  t287 = (v18584 + v18550)
  t288 = (v18588 - v18560)
  t289 = (v18596 - v18146)
  t290 = (v18624 + v18146)
  t291 = (v18648 + v18640)
  t292 = extract<63:56>(v2048)
  t293 = extract<55:48>(v2048)
  t294 = extract<47:40>(v2048)
  t295 = extract<39:32>(v2048)
  t296 = extract<31:24>(v2048)
  t297 = extract<23:16>(v2048)
  t298 = extract<15:8>(v2048)
  t299 = extract<63:56>(v2050)
  t300 = extract<55:48>(v2050)
  t301 = extract<47:40>(v2050)
  t302 = extract<39:32>(v2050)
  t303 = extract<31:24>(v2050)
  t304 = extract<23:16>(v2050)
  t305 = extract<15:8>(v2050)
  t306 = extract<63:56>(v2054)
  t307 = extract<55:48>(v2054)
  t308 = extract<47:40>(v2054)
  t309 = extract<39:32>(v2054)
  t310 = extract<31:24>(v2054)
  t311 = extract<23:16>(v2054)
  t312 = extract<15:8>(v2054)
  t313 = extract<63:56>(v2058)
  t314 = extract<55:48>(v2058)
  t315 = extract<47:40>(v2058)
  t316 = extract<39:32>(v2058)
  t317 = extract<31:24>(v2058)
  t318 = extract<23:16>(v2058)
  t319 = extract<15:8>(v2058)
  t320 = extract<63:56>(v2056)
  t321 = extract<55:48>(v2056)
  t322 = extract<47:40>(v2056)
  t323 = extract<39:32>(v2056)
  t324 = extract<31:24>(v2056)
  t325 = extract<23:16>(v2056)
  t326 = extract<15:8>(v2056)
  t327 = extract<63:56>(v2051)
  t328 = extract<55:48>(v2051)
  t329 = extract<47:40>(v2051)
  t330 = extract<39:32>(v2051)
  t331 = extract<31:24>(v2051)
  t332 = extract<23:16>(v2051)
  t333 = extract<15:8>(v2051)
  t334 = extract<63:56>(v2053)
  t335 = extract<55:48>(v2053)
  t336 = extract<47:40>(v2053)
  t337 = extract<39:32>(v2053)
  t338 = extract<31:24>(v2053)
  t339 = extract<23:16>(v2053)
  t340 = extract<15:8>(v2053)
  t341 = extract<63:56>(v2055)
  t342 = extract<55:48>(v2055)
  t343 = extract<47:40>(v2055)
  t344 = extract<39:32>(v2055)
  t345 = extract<31:24>(v2055)
  t346 = extract<23:16>(v2055)
  t347 = extract<15:8>(v2055)
  t348 = extract<63:56>(v2057)
  t349 = extract<55:48>(v2057)
  t350 = extract<47:40>(v2057)
  t351 = extract<39:32>(v2057)
  t352 = extract<31:24>(v2057)
  t353 = extract<23:16>(v2057)
  t354 = extract<15:8>(v2057)
  t355 = extract<63:56>(v2403)
  t356 = extract<55:48>(v2403)
  t357 = extract<47:40>(v2403)
  t358 = extract<39:32>(v2403)
  t359 = extract<31:24>(v2403)
  t360 = extract<23:16>(v2403)
  t361 = extract<15:8>(v2403)
  t362 = extract<63:56>(v2059)
  t363 = extract<55:48>(v2059)
  t364 = extract<47:40>(v2059)
  t365 = extract<39:32>(v2059)
  t366 = extract<31:24>(v2059)
  t367 = extract<23:16>(v2059)
  t368 = extract<15:8>(v2059)
  t369 = extract<63:56>(v2049)
  t370 = extract<55:48>(v2049)
  t371 = extract<47:40>(v2049)
  t372 = extract<39:32>(v2049)
  t373 = extract<31:24>(v2049)
  t374 = extract<23:16>(v2049)
  t375 = extract<15:8>(v2049)
  t376 = extract<63:56>(v4227)
  t377 = extract<55:48>(v4227)
  t378 = extract<47:40>(v4227)
  t379 = extract<39:32>(v4227)
  t380 = extract<31:24>(v4227)
  t381 = extract<23:16>(v4227)
  t382 = extract<15:8>(v4227)
  t383 = extract<63:56>(v4240)
  t384 = extract<55:48>(v4240)
  t385 = extract<47:40>(v4240)
  t386 = extract<39:32>(v4240)
  t387 = extract<31:24>(v4240)
  t388 = extract<23:16>(v4240)
  t389 = extract<15:8>(v4240)
  t390 = extract<63:56>(v4266)
  t391 = extract<55:48>(v4266)
  t392 = extract<47:40>(v4266)
  t393 = extract<39:32>(v4266)
  t394 = extract<31:24>(v4266)
  t395 = extract<23:16>(v4266)
  t396 = extract<15:8>(v4266)
  t397 = extract<63:56>(v4279)
  t398 = extract<55:48>(v4279)
  t399 = extract<47:40>(v4279)
  t400 = extract<39:32>(v4279)
  t401 = extract<31:24>(v4279)
  t402 = extract<23:16>(v4279)
  t403 = extract<15:8>(v4279)
  t404 = extract<63:56>(v4292)
  t405 = extract<55:48>(v4292)
  t406 = extract<47:40>(v4292)
  t407 = extract<39:32>(v4292)
  t408 = extract<31:24>(v4292)
  t409 = extract<23:16>(v4292)
  t410 = extract<15:8>(v4292)
  t411 = extract<63:56>(v4305)
  t412 = extract<55:48>(v4305)
  t413 = extract<47:40>(v4305)
  t414 = extract<39:32>(v4305)
  t415 = extract<31:24>(v4305)
  t416 = extract<23:16>(v4305)
  t417 = extract<15:8>(v4305)
  t418 = extract<63:56>(v4318)
  t419 = extract<55:48>(v4318)
  t420 = extract<47:40>(v4318)
  t421 = extract<39:32>(v4318)
  t422 = extract<31:24>(v4318)
  t423 = extract<23:16>(v4318)
  t424 = extract<15:8>(v4318)
  t425 = extract<63:56>(v5024)
  t426 = extract<55:48>(v5024)
  t427 = extract<47:40>(v5024)
  t428 = extract<39:32>(v5024)
  t429 = extract<31:24>(v5024)
  t430 = extract<23:16>(v5024)
  t431 = extract<15:8>(v5024)
  t432 = extract<31:0>(v5042)
  t433 = ((v5029 == 1) ? 0x1 : 0x0)
  t434 = extract<63:56>(v5132)
  t435 = extract<55:48>(v5132)
  t436 = extract<47:40>(v5132)
  t437 = extract<39:32>(v5132)
  t438 = extract<31:24>(v5132)
  t439 = extract<23:16>(v5132)
  t440 = extract<15:8>(v5132)
  t441 = extract<31:0>(v5150)
  t442 = extract<63:56>(v5239)
  t443 = extract<55:48>(v5239)
  t444 = extract<47:40>(v5239)
  t445 = extract<39:32>(v5239)
  t446 = extract<31:24>(v5239)
  t447 = extract<23:16>(v5239)
  t448 = extract<15:8>(v5239)
  t449 = ((v5244 == 1) ? 0x1 : 0x0)
  t450 = extract<31:0>(v5259)
  t451 = (v5152 & extract<31:0>(v5259))
  t452 = extract<63:56>(v5347)
  t453 = extract<55:48>(v5347)
  t454 = extract<47:40>(v5347)
  t455 = extract<39:32>(v5347)
  t456 = extract<31:24>(v5347)
  t457 = extract<23:16>(v5347)
  t458 = extract<15:8>(v5347)
  t459 = extract<63:56>(v6098)
  t460 = extract<55:48>(v6098)
  t461 = extract<47:40>(v6098)
  t462 = extract<39:32>(v6098)
  t463 = extract<31:24>(v6098)
  t464 = extract<23:16>(v6098)
  t465 = extract<15:8>(v6098)
  t466 = extract<63:56>(v6438)
  t467 = extract<55:48>(v6438)
  t468 = extract<47:40>(v6438)
  t469 = extract<39:32>(v6438)
  t470 = extract<31:24>(v6438)
  t471 = extract<23:16>(v6438)
  t472 = extract<15:8>(v6438)
  t473 = extract<63:56>(v7025)
  t474 = extract<55:48>(v7025)
  t475 = extract<47:40>(v7025)
  t476 = extract<39:32>(v7025)
  t477 = extract<31:24>(v7025)
  t478 = extract<23:16>(v7025)
  t479 = extract<15:8>(v7025)
  t480 = extract<63:56>(v6200)
  t481 = extract<55:48>(v6200)
  t482 = extract<47:40>(v6200)
  t483 = extract<39:32>(v6200)
  t484 = extract<31:24>(v6200)
  t485 = extract<23:16>(v6200)
  t486 = extract<15:8>(v6200)
  t487 = extract<63:56>(v7062)
  t488 = extract<55:48>(v7062)
  t489 = extract<47:40>(v7062)
  t490 = extract<39:32>(v7062)
  t491 = extract<31:24>(v7062)
  t492 = extract<23:16>(v7062)
  t493 = extract<15:8>(v7062)
  t494 = extract<63:56>(v6910)
  t495 = extract<55:48>(v6910)
  t496 = extract<47:40>(v6910)
  t497 = extract<39:32>(v6910)
  t498 = extract<31:24>(v6910)
  t499 = extract<23:16>(v6910)
  t500 = extract<15:8>(v6910)
  t501 = extract<63:56>(v6961)
  t502 = extract<55:48>(v6961)
  t503 = extract<47:40>(v6961)
  t504 = extract<39:32>(v6961)
  t505 = extract<31:24>(v6961)
  t506 = extract<23:16>(v6961)
  t507 = extract<15:8>(v6961)
  t508 = ((((v7008 == 0) ? 0x1 : 0x0) | 0x1) & 0x81)
  t509 = zext<?>(v7124)
  t510 = extract<63:56>(v7139)
  t511 = extract<55:48>(v7139)
  t512 = extract<47:40>(v7139)
  t513 = extract<39:32>(v7139)
  t514 = extract<31:24>(v7139)
  t515 = extract<23:16>(v7139)
  t516 = extract<15:8>(v7139)
  t517 = (v7207 & extract<31:0>(v5150))
  t518 = extract<31:0>(v7237)
  t519 = (v7302 + 0x88dc6fe8)
  t520 = extract<31:0>(v7436)
  t521 = (v7443 + 0x5cf27731)
  t522 = extract<63:56>(v7881)
  t523 = extract<55:48>(v7881)
  t524 = extract<47:40>(v7881)
  t525 = extract<39:32>(v7881)
  t526 = extract<31:24>(v7881)
  t527 = extract<23:16>(v7881)
  t528 = extract<15:8>(v7881)
  t529 = extract<63:56>(v9805)
  t530 = extract<55:48>(v9805)
  t531 = extract<47:40>(v9805)
  t532 = extract<39:32>(v9805)
  t533 = extract<31:24>(v9805)
  t534 = extract<23:16>(v9805)
  t535 = extract<15:8>(v9805)
  t536 = extract<63:56>(v9839)
  t537 = extract<55:48>(v9839)
  t538 = extract<47:40>(v9839)
  t539 = extract<39:32>(v9839)
  t540 = extract<31:24>(v9839)
  t541 = extract<23:16>(v9839)
  t542 = extract<15:8>(v9839)
  t543 = extract<63:56>(v9871)
  t544 = extract<55:48>(v9871)
  t545 = extract<47:40>(v9871)
  t546 = extract<39:32>(v9871)
  t547 = extract<31:24>(v9871)
  t548 = extract<23:16>(v9871)
  t549 = extract<15:8>(v9871)
  t550 = extract<63:56>(v9884)
  t551 = extract<55:48>(v9884)
  t552 = extract<47:40>(v9884)
  t553 = extract<39:32>(v9884)
  t554 = extract<31:24>(v9884)
  t555 = extract<23:16>(v9884)
  t556 = extract<15:8>(v9884)
  t557 = extract<63:56>(v9897)
  t558 = extract<55:48>(v9897)
  t559 = extract<47:40>(v9897)
  t560 = extract<39:32>(v9897)
  t561 = extract<31:24>(v9897)
  t562 = extract<23:16>(v9897)
  t563 = extract<15:8>(v9897)
  t564 = extract<63:56>(v9910)
  t565 = extract<55:48>(v9910)
  t566 = extract<47:40>(v9910)
  t567 = extract<39:32>(v9910)
  t568 = extract<31:24>(v9910)
  t569 = extract<23:16>(v9910)
  t570 = extract<15:8>(v9910)
  t571 = extract<63:56>(v9925)
  t572 = extract<55:48>(v9925)
  t573 = extract<47:40>(v9925)
  t574 = extract<39:32>(v9925)
  t575 = extract<31:24>(v9925)
  t576 = extract<23:16>(v9925)
  t577 = extract<15:8>(v9925)
  t578 = extract<63:56>(v9938)
  t579 = extract<55:48>(v9938)
  t580 = extract<47:40>(v9938)
  t581 = extract<39:32>(v9938)
  t582 = extract<31:24>(v9938)
  t583 = extract<23:16>(v9938)
  t584 = extract<15:8>(v9938)
  t585 = extract<63:56>(v9951)
  t586 = extract<55:48>(v9951)
  t587 = extract<47:40>(v9951)
  t588 = extract<39:32>(v9951)
  t589 = extract<31:24>(v9951)
  t590 = extract<23:16>(v9951)
  t591 = extract<15:8>(v9951)
  t592 = extract<63:56>(v9964)
  t593 = extract<55:48>(v9964)
  t594 = extract<47:40>(v9964)
  t595 = extract<39:32>(v9964)
  t596 = extract<31:24>(v9964)
  t597 = extract<23:16>(v9964)
  t598 = extract<15:8>(v9964)
  t599 = extract<63:56>(v12296)
  t600 = extract<55:48>(v12296)
  t601 = extract<47:40>(v12296)
  t602 = extract<39:32>(v12296)
  t603 = extract<31:24>(v12296)
  t604 = extract<23:16>(v12296)
  t605 = extract<15:8>(v12296)
  t606 = extract<63:56>(v12398)
  t607 = extract<55:48>(v12398)
  t608 = extract<47:40>(v12398)
  t609 = extract<39:32>(v12398)
  t610 = extract<31:24>(v12398)
  t611 = extract<23:16>(v12398)
  t612 = extract<15:8>(v12398)
  t613 = extract<63:56>(v12555)
  t614 = extract<55:48>(v12555)
  t615 = extract<47:40>(v12555)
  t616 = extract<39:32>(v12555)
  t617 = extract<31:24>(v12555)
  t618 = extract<23:16>(v12555)
  t619 = extract<15:8>(v12555)
  t620 = extract<31:0>(v12572)
  t621 = extract<63:56>(v12797)
  t622 = extract<55:48>(v12797)
  t623 = extract<47:40>(v12797)
  t624 = extract<39:32>(v12797)
  t625 = extract<31:24>(v12572)
  t626 = extract<23:16>(v12572)
  t627 = extract<15:8>(v12572)
  t628 = extract<63:56>(v12925)
  t629 = extract<55:48>(v12925)
  t630 = extract<47:40>(v12925)
  t631 = extract<39:32>(v12925)
  t632 = extract<31:24>(v12925)
  t633 = extract<23:16>(v12925)
  t634 = extract<15:8>(v12925)
  t635 = extract<63:56>(v13158)
  t636 = extract<55:48>(v13158)
  t637 = extract<47:40>(v13158)
  t638 = extract<39:32>(v13158)
  t639 = extract<31:24>(v13158)
  t640 = extract<23:16>(v13158)
  t641 = extract<15:8>(v13158)
  t642 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v13167, v13168, v13169, v13170, v13171, v13172, v13173, v13174)
  t643 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v12934, v12935, v12936, v12937, v12938, v12939, v12940, v12941)
  t644 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v12806, v12807, v12808, v12809, v12810, v12811, v12812, v12813)
  t645 = concat(v12558, v12559, v12560, v12561, v12562, v12563, v12564, v12565, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t646 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v12409, v12410, v12411, v12412, v12413, v12414, v12415, v12416)
  t647 = concat(v12318, v12319, v12320, v12321, v12322, v12323, v12324, v12325, v12307, v12308, v12309, v12310, v12311, v12312, v12313, v12314)
  t648 = extract<63:56>(v13600)
  t649 = extract<55:48>(v13600)
  t650 = extract<47:40>(v13600)
  t651 = extract<39:32>(v13600)
  t652 = extract<31:24>(v13600)
  t653 = extract<23:16>(v13600)
  t654 = extract<15:8>(v13600)
  t655 = (extract<31:0>(v14842) + extract<95:64>((zext<?>(v14824) * 0x397e310400000000)))
  t656 = ((extract<95:64>((zext<?>(v14855) * 0x2d56dd7fce5f8c41)) + v14844) + zext<?>(v14866))
  t657 = (v14872 & 0xf)
  t658 = extract<63:56>(v14882)
  t659 = extract<55:48>(v14882)
  t660 = extract<47:40>(v14882)
  t661 = extract<39:32>(v14882)
  t662 = extract<31:24>(v14881)
  t663 = extract<23:16>(v14881)
  t664 = extract<15:8>(v14881)
  t665 = extract<31:0>(v14864)
  t666 = (v14904 & 0xe07bf)
  t667 = (v14907 + v14907)
  t668 = extract<31:0>((v14864 + v14902))
  t669 = (v14924 & 0x1fffff)
  t670 = -(v14915)
  t671 = extract<31:0>((v14864 + v14938))
  t672 = (v14946 + 0xe07bf)
  t673 = (v14949 & 0x1fffff)
  t674 = (extract<31:0>(v14977) & 0x1c3fe6)
  t675 = (v14929 - 0xe07bf)
  t676 = (v14958 - v14929)
  t677 = extract<31:0>(v15024)
  t678 = (extract<31:0>(v14968) + extract<31:0>(v15007))
  t679 = extract<31:0>(v15007)
  t680 = extract<31:0>((v15037 + v15052))
  t681 = (v15054 - v14984)
  t682 = (v15059 - v15026)
  t683 = (v14881 << 0x16)
  t684 = (v15104 | extract<31:0>(v15095))
  t685 = (v15054 & 0x1fffff)
  t686 = (v15068 & 0x1fffff)
  t687 = (extract<31:0>(v15138) & 0xf116f)
  t688 = (v15036 & 0x1fffff)
  t689 = extract<31:0>(v15167)
  t690 = (v15169 & extract<31:0>(v15007))
  t691 = (v15120 - 0x1e1ff3)
  t692 = (v15172 | extract<31:0>(v15206))
  t693 = (v15128 - v15120)
  t694 = (v14984 | v15233)
  t695 = -(v15236)
  t696 = (v15244 & 0x1fffff)
  t697 = (v15208 + v15112)
  t698 = extract<31:0>(v15267)
  t699 = (v15287 & v15233)
  t700 = (v15290 | extract<31:0>(v15231))
  t701 = extract<31:0>((v15270 + v15306))
  t702 = (v15308 & 0x1fffff)
  t703 = (v15308 - v15145)
  t704 = (v15321 - v15298)
  t705 = (0x1fffff & v15330)
  t706 = extract<31:0>((v15361 + (v15368 * 0x2)))
  t707 = (v15313 - 0x788b7)
  t708 = (v15269 & 0x1fffff)
  t709 = (v15298 + v15145)
  t710 = -(v15441)
  t711 = (v15450 & 0x1fffff)
  t712 = (v15339 - v15313)
  t713 = (((((~(v15477) & ~(v15481)) == 1) ? 0x1 : 0x0) | (((v15464 == 1) ? 0x1 : 0x0) & ((((~(v15225) & ~(v15229)) == 1) ? 0x1 : 0x0) | (((v15265 == 1) ? 0x1 : 0x0) & (((~(v15018) & ~(v15022)) == 1) ? 0x1 : 0x0))))) ^ (((((v15402 == 1) ? 0x1 : 0x0) & (((v15200 == 1) ? 0x1 : 0x0) | (((v15165 == 1) ? 0x1 : 0x0) & v15049))) | ((v15375 == 1) ? 0x1 : 0x0)) ^ extract<7:0>((v15361 + (v15368 * 0x2)))))
  t714 = zext<?>(v15514)
  t715 = extract<63:56>(v15528)
  t716 = extract<55:48>(v15528)
  t717 = extract<47:40>(v15528)
  t718 = extract<39:32>(v15528)
  t719 = extract<31:24>(v15528)
  t720 = extract<23:16>(v15528)
  t721 = extract<15:8>(v15528)
  t722 = extract<63:56>(v16298)
  t723 = extract<55:48>(v16298)
  t724 = extract<47:40>(v16298)
  t725 = extract<39:32>(v16298)
  t726 = extract<31:24>(v16298)
  t727 = extract<23:16>(v16298)
  t728 = extract<15:8>(v16298)
  t729 = extract<63:56>(v16311)
  t730 = extract<55:48>(v16311)
  t731 = extract<47:40>(v16311)
  t732 = extract<39:32>(v16311)
  t733 = extract<31:24>(v16311)
  t734 = extract<23:16>(v16311)
  t735 = extract<15:8>(v16311)
  t736 = extract<63:56>(v16337)
  t737 = extract<55:48>(v16337)
  t738 = extract<47:40>(v16337)
  t739 = extract<39:32>(v16337)
  t740 = extract<31:24>(v16337)
  t741 = extract<23:16>(v16337)
  t742 = extract<15:8>(v16337)
  t743 = extract<63:56>(v16350)
  t744 = extract<55:48>(v16350)
  t745 = extract<47:40>(v16350)
  t746 = extract<39:32>(v16350)
  t747 = extract<31:24>(v16350)
  t748 = extract<23:16>(v16350)
  t749 = extract<15:8>(v16350)
  t750 = extract<63:56>(v16376)
  t751 = extract<55:48>(v16376)
  t752 = extract<47:40>(v16376)
  t753 = extract<39:32>(v16376)
  t754 = extract<31:24>(v16376)
  t755 = extract<23:16>(v16376)
  t756 = extract<15:8>(v16376)
  t757 = extract<63:56>(v15636)
  t758 = extract<55:48>(v15636)
  t759 = extract<47:40>(v15636)
  t760 = extract<39:32>(v15636)
  t761 = extract<31:24>(v15636)
  t762 = extract<23:16>(v15636)
  t763 = extract<15:8>(v15636)
  t764 = extract<63:56>(v16597)
  t765 = extract<55:48>(v16597)
  t766 = extract<47:40>(v16597)
  t767 = extract<39:32>(v16597)
  t768 = extract<31:24>(v16597)
  t769 = extract<23:16>(v16597)
  t770 = extract<15:8>(v16597)
  t771 = extract<63:56>(v17698)
  t772 = extract<55:48>(v17698)
  t773 = extract<47:40>(v17698)
  t774 = extract<39:32>(v17698)
  t775 = extract<31:24>(v17698)
  t776 = extract<23:16>(v17698)
  t777 = extract<15:8>(v17698)
  t778 = extract<63:56>(v18046)
  t779 = extract<55:48>(v18046)
  t780 = extract<47:40>(v18046)
  t781 = extract<39:32>(v18046)
  t782 = extract<31:24>(v18046)
  t783 = extract<23:16>(v18046)
  t784 = extract<15:8>(v18046)
  t785 = extract<63:56>(v18252)
  t786 = extract<55:48>(v18252)
  t787 = extract<47:40>(v18252)
  t788 = extract<39:32>(v18252)
  t789 = extract<31:24>(v18252)
  t790 = extract<23:16>(v18252)
  t791 = extract<15:8>(v18252)
  t792 = extract<63:56>(v18407)
  t793 = extract<55:48>(v18407)
  t794 = extract<47:40>(v18407)
  t795 = extract<39:32>(v18407)
  t796 = extract<31:24>(v18407)
  t797 = extract<23:16>(v18407)
  t798 = extract<15:8>(v18407)
  t799 = extract<63:56>(v18474)
  t800 = extract<55:48>(v18474)
  t801 = extract<47:40>(v18474)
  t802 = extract<39:32>(v18474)
  t803 = extract<31:24>(v18474)
  t804 = extract<23:16>(v18474)
  t805 = extract<15:8>(v18474)
  t806 = extract<63:56>(v18658)
  t807 = extract<55:48>(v18658)
  t808 = extract<47:40>(v18658)
  t809 = extract<39:32>(v18658)
  t810 = extract<31:24>(v18658)
  t811 = extract<23:16>(v18658)
  t812 = extract<15:8>(v18658)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416edf1b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140732f13: mov rbp, rsp
    rbp = v2770;

    // 0x140732f1d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140732f25: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140732f2d: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140732f4c: mov rax, rcx
    rax = v2809;

    // 0x140732fb5: imul rdx, rax
    rdx = v2829;

    // 0x140732fe8: imul rdx, rax
    rdx = v3000;

    // 0x140732ffb: mov r9, r8
    r9 = v2794;

    // 0x140733013: mov r13, rdx
    r13 = v3075;

    // 0x140733028: add r13, r12
    r13 = v3099;

    // 0x140733032: mov r15, rbx
    r15 = v3111;

    // 0x140733039: add r15, r13
    r15 = v3103;

    // 0x140733049: add rax, rax
    rax = v3134;

    // 0x140733056: add rcx, r15
    rcx = v3149;

    // 0x140733059: mov rdi, rcx
    rdi = v3151;

    // 0x14073305c: sub rcx, rax
    rcx = v3151;

    // 0x1407330a4: mov r14, r11
    r14 = v3219;

    // 0x1407330ab: mov rax, qword ptr [rbp - 0x40]
    rax = v2794;

    // 0x14073314a: mov r12, qword ptr [rbp - 0x40]
    r12 = v2794;

    // 0x14073314e: mov rdx, r12
    rdx = v3492;

    // 0x140733151: xor rdx, rax
    rdx = v3490;

    // 0x140733158: mov rcx, rdx
    rcx = v3503;

    // 0x14073315f: mov rdi, rdx
    rdi = v3503;

    // 0x140733176: mov r8, r12
    r8 = v3492;

    // 0x140733179: xor r8, rsi
    r8 = v3539;

    // 0x140733180: mov rcx, r8
    rcx = v3550;

    // 0x140733187: mov rdx, r8
    rdx = v3550;

    // 0x1407331a9: mov rsi, r12
    rsi = v3492;

    // 0x1407331ac: xor rsi, rax
    rsi = v3601;

    // 0x1407331b3: mov rcx, rsi
    rcx = v3612;

    // 0x1407331ba: mov r9, rsi
    r9 = v3612;

    // 0x1407331f2: mov rdi, r12
    rdi = v3492;

    // 0x1407331f5: xor rdi, rax
    rdi = v3678;

    // 0x1407331fc: mov rcx, rdi
    rcx = v3689;

    // 0x140733203: mov r9, rdi
    r9 = v3689;

    // 0x140733236: mov rdi, r12
    rdi = v3492;

    // 0x140733239: xor rdi, rsi
    rdi = v3761;

    // 0x140733240: mov rcx, rdi
    rcx = v3772;

    // 0x140733247: mov r9, rdi
    r9 = v3772;

    // 0x140733280: mov r9, qword ptr [rbp - 0x18]
    r9 = v2796;

    // 0x1407332a9: mov rsi, r12
    rsi = v3492;

    // 0x1407332ac: xor rsi, rax
    rsi = v3884;

    // 0x1407332b3: mov rcx, rsi
    rcx = v3895;

    // 0x1407332ba: mov rdx, rsi
    rdx = v3895;

    // 0x1407332d5: mov rsi, r12
    rsi = v3492;

    // 0x1407332d8: xor rsi, rax
    rsi = v3935;

    // 0x1407332df: mov rcx, rsi
    rcx = v3946;

    // 0x1407332e6: mov r8, rsi
    r8 = v3946;

    // 0x140733317: sub r14, r11
    r14 = v4029;

    // 0x14073334c: mov rsi, r12
    rsi = v3492;

    // 0x14073334f: xor rsi, rax
    rsi = v4086;

    // 0x140733356: mov rcx, rsi
    rcx = v4097;

    // 0x14073335d: mov r8, rsi
    r8 = v4097;

    // 0x140733396: mov rsi, r12
    rsi = v3492;

    // 0x140733399: xor rsi, rax
    rsi = v4172;

    // 0x1407333a0: mov rcx, rsi
    rcx = v4183;

    // 0x1407333a7: mov r8, rsi
    r8 = v4183;

    // 0x1407333b1: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x1407333b8: mov r15, qword ptr [rcx]
    r15 = v2710;

    // 0x1407333c2: mov rdi, qword ptr [rcx + 8]
    rdi = v2048;

    // 0x1407333ca: mov rdi, qword ptr [rcx + 0x30]
    rdi = v2050;

    // 0x1407333d5: mov rdi, qword ptr [rcx + 0xc0]
    rdi = v2390;

    // 0x1407333e3: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v2051;

    // 0x1407333ee: mov rdi, qword ptr [rcx + 0x100]
    rdi = v2055;

    // 0x1407333fc: mov rdi, qword ptr [rcx + 0x150]
    rdi = v2403;

    // 0x14073340a: mov rdi, qword ptr [rcx + 0x158]
    rdi = v2059;

    // 0x140733418: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x140733430: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3191;

    // 0x140733434: mov r10, qword ptr [rbp - 0x10]
    r10 = v2951;

    // 0x14073346f: mov r8, rdi
    r8 = v4403;

    // 0x140733472: xor r8, rax
    r8 = v4405;

    // 0x140733479: mov rcx, r8
    rcx = v4416;

    // 0x140733480: mov rsi, r8
    rsi = v4416;

    // 0x140733497: mov r10, rdi
    r10 = v4403;

    // 0x14073349a: xor r10, r9
    r10 = v4452;

    // 0x1407334a1: mov rcx, r10
    rcx = v4463;

    // 0x1407334a8: mov r8, r10
    r8 = v4463;

    // 0x1407334ca: mov r9, rdi
    r9 = v4403;

    // 0x1407334cd: xor r9, rax
    r9 = v4514;

    // 0x1407334d4: mov rcx, r9
    rcx = v4525;

    // 0x1407334db: mov r10, r9
    r10 = v4525;

    // 0x140733512: or r8, rcx
    r8 = v4556;

    // 0x140733522: mov r8, rdi
    r8 = v4403;

    // 0x14073352c: xor r8, rdx
    r8 = v4615;

    // 0x140733533: mov rcx, r8
    rcx = v4637;

    // 0x14073353a: mov r9, r8
    r9 = v4637;

    // 0x140733572: xor rdi, rax
    rdi = v4712;

    // 0x140733579: mov rcx, rdi
    rcx = v4721;

    // 0x140733580: mov r8, rdi
    r8 = v4721;

    // 0x14073359b: lea rax, [r11 + r15]
    rax = v4214;

    // 0x1407335a6: add r11, r14
    r11 = v4047;

    // 0x1407335a9: mov rax, r8
    rax = v4761;

    // 0x1407335ac: sub rax, r11
    rax = v4800;

    // 0x1407335b9: mov r9, qword ptr [rbp - 0x98]
    r9 = v4305;

    // 0x1407335c0: mov rsi, r9
    rsi = v4812;

    // 0x1407335c3: xor rsi, rdx
    rsi = t1;

    // 0x1407335c6: imul rsi, rdx
    rsi = t2;

    // 0x1407335ca: mov rcx, rsi
    rcx = v4823;

    // 0x1407335cd: shr rcx, 0x3c
    rcx = t3;

    // 0x1407335d1: mov r8, rsi
    r8 = v4823;

    // 0x1407335d4: shr r8, 0x20
    r8 = t4;

    // 0x1407335d8: shr r8, cl
    r8 = t5;

    // 0x1407335e8: xor r8, rsi
    r8 = t6;

    // 0x1407335eb: imul r8, rdx
    r8 = t7;

    // 0x1407335f9: mov rdx, r9
    rdx = v4812;

    // 0x1407335fc: xor rdx, rax
    rdx = t8;

    // 0x1407335ff: imul rdx, rax
    rdx = t9;

    // 0x140733603: mov rcx, rdx
    rcx = v4884;

    // 0x140733606: shr rcx, 0x3c
    rcx = t10;

    // 0x14073360a: mov rsi, rdx
    rsi = v4884;

    // 0x14073360d: shr rsi, 0x20
    rsi = t11;

    // 0x140733611: shr rsi, cl
    rsi = t12;

    // 0x140733614: xor rsi, rdx
    rsi = t13;

    // 0x140733617: imul rsi, rax
    rsi = t14;

    // 0x14073363c: add r11, r15
    r11 = v4949;

    // 0x140733649: sub r15, r11
    r15 = v4994;

    // 0x140733650: xor rsi, r8
    rsi = t15;

    // 0x14073365f: xor rcx, rsi
    rcx = t16;

    // 0x140733669: sete al
    rax = t17;

    // 0x14073366c: mov ebx, eax
    rbx = t18;

    // 0x14073367b: mov rdx, r9
    rdx = v4812;

    // 0x14073367e: mov r10, r9
    r10 = v4812;

    // 0x140733681: xor rdx, rax
    rdx = t19;

    // 0x140733684: imul rdx, rax
    rdx = t20;

    // 0x140733688: mov rcx, rdx
    rcx = v5067;

    // 0x14073368b: shr rcx, 0x3c
    rcx = t21;

    // 0x14073368f: mov rsi, rdx
    rsi = v5067;

    // 0x140733692: shr rsi, 0x20
    rsi = t22;

    // 0x140733696: shr rsi, cl
    rsi = t23;

    // 0x140733699: xor rsi, rdx
    rsi = t24;

    // 0x14073369c: imul rsi, rax
    rsi = t25;

    // 0x1407336a0: mov edx, ebx
    rdx = t18;

    // 0x1407336a4: xor rsi, r8
    rsi = t26;

    // 0x1407336b3: xor rcx, rsi
    rcx = t27;

    // 0x1407336bd: sete al
    rax = t28;

    // 0x1407336c0: mov ebx, eax
    rbx = t29;

    // 0x1407336cf: mov rsi, r9
    rsi = v4812;

    // 0x1407336d2: xor rsi, rax
    rsi = t30;

    // 0x1407336d5: imul rsi, rax
    rsi = t31;

    // 0x1407336d9: mov rcx, rsi
    rcx = v5173;

    // 0x1407336dc: shr rcx, 0x3c
    rcx = t32;

    // 0x1407336e0: mov r9, rsi
    r9 = v5173;

    // 0x1407336e3: shr r9, 0x20
    r9 = t33;

    // 0x1407336e7: shr r9, cl
    r9 = t34;

    // 0x1407336f4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3472;

    // 0x1407336fb: mov r13, qword ptr [rbp - 0x30]
    r13 = v3020;

    // 0x140733703: xor r9, rsi
    r9 = t35;

    // 0x140733706: imul r9, rax
    r9 = t36;

    // 0x14073370a: xor r9, r8
    r9 = t37;

    // 0x140733717: xor rax, r9
    rax = t38;

    // 0x140733726: sete cl
    rcx = t39;

    // 0x14073372c: mov eax, ebx
    rax = t29;

    // 0x14073372e: and eax, ecx
    rax = t40;

    // 0x140733732: mov rsi, rax
    rsi = v5278;

    // 0x140733743: xor r10, rax
    r10 = t41;

    // 0x140733746: imul r10, rax
    r10 = t42;

    // 0x14073374a: mov rcx, r10
    rcx = v5307;

    // 0x14073374d: shr rcx, 0x3c
    rcx = t43;

    // 0x140733751: mov rdi, r10
    rdi = v5307;

    // 0x140733754: shr rdi, 0x20
    rdi = t44;

    // 0x140733758: shr rdi, cl
    rdi = t45;

    // 0x14073375b: xor rdi, r10
    rdi = t46;

    // 0x14073375e: imul rdi, rax
    rdi = t47;

    // 0x140733762: xor rdi, r8
    rdi = t48;

    // 0x14073376c: mov rax, rdi
    rax = v5347;

    // 0x14073376f: mov rdi, r11
    rdi = v4986;

    // 0x140733779: sub rax, r11
    rax = v5365;

    // 0x14073377c: sub rax, r15
    rax = v5380;

    // 0x140733789: add r11, rax
    r11 = t49;

    // 0x140733796: mov rdx, r12
    rdx = v3492;

    // 0x140733799: xor rdx, rax
    rdx = v5406;

    // 0x1407337a0: mov rcx, rdx
    rcx = v5417;

    // 0x1407337a7: mov r8, rdx
    r8 = v5417;

    // 0x1407337c3: sub r9, rdi
    r9 = v5452;

    // 0x1407337c6: sub r9, rbx
    r9 = v5454;

    // 0x1407337da: mov r13, r12
    r13 = v3492;

    // 0x1407337dd: mov rsi, r12
    rsi = v3492;

    // 0x1407337e0: xor r13, rax
    r13 = v5481;

    // 0x1407337e7: mov rcx, r13
    rcx = v5494;

    // 0x1407337ee: mov rdx, r13
    rdx = v5494;

    // 0x1407337ff: mov rax, qword ptr [rbp - 0x18]
    rax = v2796;

    // 0x140733843: mov rax, r12
    rax = v3492;

    // 0x140733846: xor rax, rdi
    rax = v5603;

    // 0x14073384d: mov rcx, rax
    rcx = v5614;

    // 0x140733854: mov r8, rax
    r8 = v5614;

    // 0x140733887: xor r12, r10
    r12 = v5687;

    // 0x14073388e: mov rcx, r12
    rcx = v5696;

    // 0x140733895: mov r8, r12
    r8 = v5696;

    // 0x1407338c0: mov r10, rcx
    r10 = v5757;

    // 0x1407338cd: xor rsi, rax
    rsi = v5766;

    // 0x1407338d4: mov rcx, rsi
    rcx = v5775;

    // 0x1407338db: mov r8, rsi
    r8 = v5775;

    // 0x1407338f2: sub r8, qword ptr [rbp - 0xd0]
    r8 = v5822;

    // 0x1407338f9: sub r8, r15
    r8 = v5829;

    // 0x1407338fc: sub r8, r11
    r8 = v5837;

    // 0x1407338ff: sub r8, r9
    r8 = v5845;

    // 0x14073390f: add r14, qword ptr [rbp - 0xb0]
    r14 = v4779;

    // 0x140733916: add r14, qword ptr [rbp - 0x38]
    r14 = v5871;

    // 0x14073391a: add r14, rbx
    r14 = v5879;

    // 0x14073391d: add r14, r9
    r14 = v5887;

    // 0x140733931: mov rbx, r10
    rbx = v5804;

    // 0x140733934: add rcx, rax
    rcx = v5905;

    // 0x140733949: mov r9, qword ptr [rbp - 0x48]
    r9 = v4227;

    // 0x14073394d: imul r8, r9
    r8 = t50;

    // 0x140733951: mov r11, qword ptr [rbp - 0x10]
    r11 = v4931;

    // 0x140733955: mov rax, r11
    rax = v5948;

    // 0x140733958: mov r10, qword ptr [rbp - 0x50]
    r10 = v4011;

    // 0x14073395c: or rax, r10
    rax = v5952;

    // 0x14073395f: mov rdx, rax
    rdx = v5954;

    // 0x140733970: mov rcx, rdx
    rcx = v5963;

    // 0x140733977: add rcx, r8
    rcx = v5944;

    // 0x140733990: imul rdi, r9
    rdi = t51;

    // 0x14073399b: add r8, rdi
    r8 = t52;

    // 0x1407339a8: add rdi, r8
    rdi = t53;

    // 0x1407339ab: mov r8, r9
    r8 = v5942;

    // 0x1407339ae: imul r8, rsi
    r8 = t54;

    // 0x1407339b2: add rdi, rdx
    rdi = v6020;

    // 0x1407339b5: add r8, rdx
    r8 = v6030;

    // 0x1407339b8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5278;

    // 0x1407339bc: or rdx, qword ptr [rbp - 0xa0]
    rdx = v4968;

    // 0x1407339c7: add rcx, rdi
    rcx = v5975;

    // 0x1407339ca: sub r8, rdi
    r8 = v6042;

    // 0x1407339cd: mov rsi, rbx
    rsi = v5917;

    // 0x1407339d0: mov r12, rbx
    r12 = v5917;

    // 0x1407339d3: mov r9, qword ptr [rbp - 0x90]
    r9 = v5560;

    // 0x1407339da: or rsi, r9
    rsi = v6083;

    // 0x1407339e1: mov rbx, rsi
    rbx = v6085;

    // 0x1407339e4: add r8, rcx
    r8 = v6063;

    // 0x1407339eb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4240;

    // 0x1407339f2: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4292;

    // 0x1407339f9: sub rdi, rsi
    rdi = t55;

    // 0x1407339fc: mov rcx, r11
    rcx = v5948;

    // 0x140733a03: mov r11, qword ptr [rbp - 0x60]
    r11 = v3191;

    // 0x140733a07: mov r14, r11
    r14 = v6135;

    // 0x140733a0a: sub r14, rsi
    r14 = t56;

    // 0x140733a0d: sub r14, rdi
    r14 = v6139;

    // 0x140733a14: add r14, rdi
    r14 = v6131;

    // 0x140733a17: add rsi, r14
    rsi = v6117;

    // 0x140733a21: mov r15, rbx
    r15 = v6096;

    // 0x140733a28: add r14, rsi
    r14 = v6167;

    // 0x140733a39: mov r13, qword ptr [rbp - 0x68]
    r13 = v2792;

    // 0x140733a41: mov r8, rdx
    r8 = v6052;

    // 0x140733a44: or r8, r10
    r8 = v5952;

    // 0x140733a47: or r8, rcx
    r8 = v6129;

    // 0x140733a58: mov rcx, r8
    rcx = v6234;

    // 0x140733a5f: add rcx, rdi
    rcx = v6214;

    // 0x140733a78: add rsi, r8
    rsi = v6260;

    // 0x140733a7b: add r13, r8
    r13 = v6264;

    // 0x140733a82: mov rbx, r9
    rbx = v6083;

    // 0x140733a85: add rcx, rsi
    rcx = v6246;

    // 0x140733a88: mov rdi, r13
    rdi = v6276;

    // 0x140733a8b: sub rdi, rsi
    rdi = v6298;

    // 0x140733a92: mov r9, r12
    r9 = v6081;

    // 0x140733a9c: add rdi, rcx
    rdi = v6290;

    // 0x140733ab1: mov r13, qword ptr [rbp - 0x58]
    r13 = v4266;

    // 0x140733ab5: imul rdi, r13
    rdi = t57;

    // 0x140733ac7: mov rcx, rax
    rcx = v6354;

    // 0x140733ace: add rcx, rdi
    rcx = v6350;

    // 0x140733ad9: mov rdi, r13
    rdi = v6348;

    // 0x140733adc: imul rsi, r13
    rsi = t58;

    // 0x140733ae0: imul rdi, r8
    rdi = t59;

    // 0x140733ae4: add rsi, r11
    rsi = t60;

    // 0x140733ae7: add rsi, rax
    rsi = v6390;

    // 0x140733aea: add rdi, rax
    rdi = v6386;

    // 0x140733af1: add rcx, rsi
    rcx = v6366;

    // 0x140733af4: sub rdi, rsi
    rdi = v6406;

    // 0x140733afb: add rdi, rcx
    rdi = v6418;

    // 0x140733b10: mov r10, qword ptr [rbp - 0x40]
    r10 = v2794;

    // 0x140733b18: mov cl, byte ptr [rbp - 2]
    rcx = t61;

    // 0x140733b1b: or cl, byte ptr [rbp - 1]
    rcx = t62;

    // 0x140733b24: mov r13, qword ptr [rbp - 0x10]
    r13 = v4931;

    // 0x140733b28: or rcx, r13
    rcx = v6478;

    // 0x140733b39: mov rsi, rcx
    rsi = v6494;

    // 0x140733b40: add rsi, rdi
    rsi = v6463;

    // 0x140733b4f: add rax, qword ptr [rbp - 0xb8]
    rax = v3472;

    // 0x140733b68: add rax, rcx
    rax = v6524;

    // 0x140733b6f: sub rcx, rax
    rcx = v6514;

    // 0x140733b72: add rdi, rcx
    rdi = v6554;

    // 0x140733b75: add r10, rcx
    r10 = v6554;

    // 0x140733b78: mov rcx, r10
    rcx = v6570;

    // 0x140733b7b: add rax, rsi
    rax = v6506;

    // 0x140733b82: mov r12, rbx
    r12 = v6288;

    // 0x140733b85: sub rcx, rdi
    rcx = v6578;

    // 0x140733b88: add rax, rdi
    rax = v6588;

    // 0x140733b8f: add rax, rcx
    rax = v6610;

    // 0x140733ba0: mov r9, qword ptr [rbp - 0x110]
    r9 = v4279;

    // 0x140733ba7: imul rsi, r9
    rsi = t63;

    // 0x140733bab: mov r15, qword ptr [rbp - 0x50]
    r15 = v4011;

    // 0x140733bbd: mov r11, r15
    r11 = v6634;

    // 0x140733bc4: add r11, rsi
    r11 = v6628;

    // 0x140733bd5: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4403;

    // 0x140733bdc: mov r8, rbx
    r8 = v6660;

    // 0x140733bdf: xor r8, rsi
    r8 = v6658;

    // 0x140733be6: mov rcx, r8
    rcx = v6671;

    // 0x140733bed: mov r10, r8
    r10 = v6671;

    // 0x140733c08: xor rbx, r8
    rbx = v6711;

    // 0x140733c0f: mov rcx, rbx
    rcx = v6720;

    // 0x140733c16: mov rsi, rbx
    rsi = v6720;

    // 0x140733c27: mov rcx, r10
    rcx = v6707;

    // 0x140733c3e: imul rcx, r9
    rcx = t64;

    // 0x140733c42: add rcx, r15
    rcx = v6780;

    // 0x140733c4f: add rbx, rcx
    rbx = t65;

    // 0x140733c52: add rbx, r8
    rbx = t66;

    // 0x140733c59: add r11, rbx
    r11 = v6646;

    // 0x140733c5c: sub r15, rbx
    r15 = v6654;

    // 0x140733c5f: imul rdi, r9
    rdi = t67;

    // 0x140733c6d: imul rcx, r9
    rcx = t68;

    // 0x140733c71: add rdi, r15
    rdi = v6830;

    // 0x140733c74: add rcx, r15
    rcx = v6836;

    // 0x140733c7b: add r11, rdx
    r11 = v6814;

    // 0x140733c7e: sub rcx, rdx
    rcx = v6848;

    // 0x140733c81: sub rdi, rdx
    rdi = v6840;

    // 0x140733c88: add r11, rcx
    r11 = v6860;

    // 0x140733c8b: sub rdi, rcx
    rdi = v6876;

    // 0x140733c8e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6081;

    // 0x140733c99: add rdi, r11
    rdi = v6888;

    // 0x140733c9f: mov r9b, byte ptr [rbp - 1]
    r9 = t69;

    // 0x140733cac: or rcx, r12
    rcx = v6931;

    // 0x140733cb9: imul rdx, rcx
    rdx = v6945;

    // 0x140733cca: imul rcx, qword ptr [rbp - 0x98]
    rcx = v4305;

    // 0x140733cd2: mov r8, qword ptr [rbp - 0x120]
    r8 = v4318;

    // 0x140733cd9: sub r8, qword ptr [rbp - 0x130]
    r8 = t70;

    // 0x140733cea: add rdx, r8
    rdx = t71;

    // 0x140733ced: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5239;

    // 0x140733cf4: or r8, qword ptr [rbp - 0xf0]
    r8 = t72;

    // 0x140733cfe: or r9b, bl
    r9 = t73;

    // 0x140733d01: or r8, qword ptr [rbp - 0x108]
    r8 = t74;

    // 0x140733d08: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2673;

    // 0x140733d0f: mov r13, qword ptr [rbp - 0x38]
    r13 = v5919;

    // 0x140733d16: mov r8, qword ptr [rbp - 0x48]
    r8 = v6098;

    // 0x140733d22: mov r8, qword ptr [rbp - 0x68]
    r8 = v6325;

    // 0x140733d2d: mov r8, qword ptr [rbp - 0x58]
    r8 = v6438;

    // 0x140733d4d: setne al
    rax = t75;

    // 0x140733d50: or al, bl
    rax = t76;

    // 0x140733d52: and al, r9b
    rax = t77;

    // 0x140733d55: movzx eax, al
    rax = t78;

    // 0x140733d58: or rax, qword ptr [rbp - 0x18]
    rax = v7126;

    // 0x140733d5c: imul rax, rdx
    rax = t79;

    // 0x140733d60: add rax, qword ptr [rbp - 0x60]
    rax = t80;

    // 0x140733d89: mov eax, dword ptr [rbp - 0x6c]
    rax = t81;

    // 0x140733d8f: mov r10d, dword ptr [rbp - 0x74]
    r10 = t82;

    // 0x140733d93: and r10d, dword ptr [rbp - 0x70]
    r10 = t83;

    // 0x140733da4: mov r15, qword ptr [rbp - 0x118]
    r15 = v4214;

    // 0x140733dae: add rax, qword ptr [rbp - 0x100]
    rax = t84;

    // 0x140733dca: mov r8, qword ptr [rbp - 0x50]
    r8 = v4011;

    // 0x140733de8: mov edi, eax
    rdi = t85;

    // 0x140733dea: sub edi, ebx
    rdi = t85;

    // 0x140733dec: add edi, edx
    rdi = t86;

    // 0x140733e39: shr rax, 0x20
    rax = t87;

    // 0x140733e3d: sub eax, esi
    rax = t88;

    // 0x140733e3f: add eax, edx
    rax = t89;

    // 0x140733e60: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4253;

    // 0x140733efc: mov rcx, r8
    rcx = v7259;

    // 0x140733f1b: add rcx, r8
    rcx = v7701;

    // 0x140733f23: sub r8, rcx
    r8 = v7697;

    // 0x140733f30: add rdx, r8
    rdx = v7723;

    // 0x140733f3b: sub r8, rdx
    r8 = v7715;

    // 0x140733f48: add rsi, r8
    rsi = v7745;

    // 0x140733f50: sub r8, rsi
    r8 = v7737;

    // 0x140733f5d: add rdi, r8
    rdi = v7767;

    // 0x140733f68: sub r8, rdi
    r8 = v7759;

    // 0x140733f6b: mov r9, r8
    r9 = v7781;

    // 0x140733f78: add r8, r9
    r8 = v7791;

    // 0x140733f7f: add rax, r10
    rax = v7510;

    // 0x140733f82: add rax, rcx
    rax = v7805;

    // 0x140733f85: add rax, rdx
    rax = v7813;

    // 0x140733f88: add rax, rsi
    rax = v7821;

    // 0x140733f8b: add rax, rdi
    rax = v7829;

    // 0x140733f8e: add rax, r8
    rax = v7837;

    // 0x140733fa1: mov r12, r11
    r12 = v7010;

    // 0x140733fab: pop rbp
    rbp = v2057;

    // 0x141f7cab0: mov rbp, rsp
    rbp = v7886;

    // 0x141f7caba: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6614;

    // 0x141f7cac9: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v7668;

    // 0x141f7caf1: mov rsi, rcx
    rsi = v7934;

    // 0x141f7caf4: mov r10, rcx
    r10 = v7934;

    // 0x141f7caf7: xor rsi, rax
    rsi = v7941;

    // 0x141f7cafe: mov rcx, rsi
    rcx = v7954;

    // 0x141f7cb05: mov rbx, rsi
    rbx = v7954;

    // 0x141f7cb19: mov r8, r10
    r8 = v7945;

    // 0x141f7cb1c: mov r15, r10
    r15 = v7945;

    // 0x141f7cb1f: xor r8, rdi
    r8 = v7983;

    // 0x141f7cb26: mov rcx, r8
    rcx = v7996;

    // 0x141f7cb2d: mov r10, r8
    r10 = v7996;

    // 0x141f7cb34: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141f7cb67: mov r8, r15
    r8 = v7987;

    // 0x141f7cb6a: mov r13, r15
    r13 = v7987;

    // 0x141f7cb71: xor r8, rdi
    r8 = v8065;

    // 0x141f7cb78: mov rcx, r8
    rcx = v8089;

    // 0x141f7cb7f: mov r10, r8
    r10 = v8089;

    // 0x141f7cbab: mov r15, rbx
    r15 = v8034;

    // 0x141f7cbcb: or rcx, rax
    rcx = v8058;

    // 0x141f7cbdb: mov r8, r13
    r8 = v8069;

    // 0x141f7cbde: xor r8, rax
    r8 = v8207;

    // 0x141f7cbe5: mov rcx, r8
    rcx = v8218;

    // 0x141f7cbec: mov r10, r8
    r10 = v8218;

    // 0x141f7cc17: imul rdi, rax
    rdi = v8183;

    // 0x141f7cc1b: mov r13, rax
    r13 = v8279;

    // 0x141f7cc4f: mov r15, rax
    r15 = v8350;

    // 0x141f7cc8c: imul rsi, rcx
    rsi = v8410;

    // 0x141f7ccac: mov r10, rcx
    r10 = v8459;

    // 0x141f7ccaf: mov rbx, rcx
    rbx = v8459;

    // 0x141f7ccb9: mov rcx, r10
    rcx = v8474;

    // 0x141f7ccc0: mov rsi, r10
    rsi = v8474;

    // 0x141f7ccd7: mov r11, rbx
    r11 = v8465;

    // 0x141f7cce1: mov rcx, r11
    rcx = v8521;

    // 0x141f7cce8: mov rax, r11
    rax = v8521;

    // 0x141f7cd0a: mov r10, rbx
    r10 = v8465;

    // 0x141f7cd1b: mov rcx, r10
    rcx = v8594;

    // 0x141f7cd22: mov r11, r10
    r11 = v8594;

    // 0x141f7cd64: mov r10, rbx
    r10 = v8465;

    // 0x141f7cd6e: mov rcx, r10
    rcx = v8688;

    // 0x141f7cd75: mov r11, r10
    r11 = v8688;

    // 0x141f7cd7c: shr r11, cl
    r11 = v8703;

    // 0x141f7cd96: mov rdx, r14
    rdx = v7921;

    // 0x141f7cdba: mov r14, r8
    r14 = v8371;

    // 0x141f7cde4: mov rdi, rax
    rdi = v8847;

    // 0x141f7cde7: mov r11, rax
    r11 = v8847;

    // 0x141f7cdf1: mov rcx, rdi
    rcx = v8862;

    // 0x141f7cdf8: mov rax, rdi
    rax = v8862;

    // 0x141f7ce13: mov r10, r11
    r10 = v8853;

    // 0x141f7ce1d: mov rcx, r10
    rcx = v8913;

    // 0x141f7ce24: mov rsi, r10
    rsi = v8913;

    // 0x141f7ce42: mov r10, r11
    r10 = v8853;

    // 0x141f7ce45: mov r8, r11
    r8 = v8853;

    // 0x141f7ce53: mov rcx, r10
    rcx = v8984;

    // 0x141f7ce5a: mov r11, r10
    r11 = v8984;

    // 0x141f7ce61: shr r11, cl
    r11 = v8999;

    // 0x141f7ceac: mov r10, r8
    r10 = v8964;

    // 0x141f7ceb6: mov rcx, r10
    rcx = v9107;

    // 0x141f7cebd: mov r11, r10
    r11 = v9107;

    // 0x141f7cf12: mov r10, r9
    r10 = v9208;

    // 0x141f7cf1c: mov rcx, r10
    rcx = v9226;

    // 0x141f7cf23: mov rsi, r10
    rsi = v9226;

    // 0x141f7cf3a: mov r14, r9
    r14 = v9208;

    // 0x141f7cf44: mov rcx, r14
    rcx = v9273;

    // 0x141f7cf4b: mov r10, r14
    r10 = v9273;

    // 0x141f7cf6d: mov r11, r9
    r11 = v9208;

    // 0x141f7cf77: mov rcx, r11
    rcx = v9335;

    // 0x141f7cf7e: mov r14, r11
    r14 = v9335;

    // 0x141f7cfc0: mov rcx, r9
    rcx = v9416;

    // 0x141f7cfc7: mov r11, r9
    r11 = v9416;

    // 0x141f7d063: mov rsi, rcx
    rsi = v9677;

    // 0x141f7d077: or r8, rcx
    r8 = v9697;

    // 0x141f7d081: or r8, r13
    r8 = v9060;

    // 0x141f7d08b: or r8, qword ptr [rbp - 0x88]
    r8 = v8800;

    // 0x141f7d099: or r8, qword ptr [rbp - 0x28]
    r8 = v8780;

    // 0x141f7d09d: or r8, rsi
    r8 = v9684;

    // 0x141f7d0bf: add rax, rcx
    rax = v9795;

    // 0x141f7d0c2: imul rax, qword ptr [r12 + 0xe8]
    rax = t90;

    // 0x141f7d0ef: add rcx, qword ptr [r12 + 0x170]
    rcx = t91;

    // 0x141f7d0fe: mov rax, qword ptr [r12]
    rax = v7012;

    // 0x141f7d109: mov rax, qword ptr [r12 + 8]
    rax = v7025;

    // 0x141f7d115: mov rax, qword ptr [r12 + 0x30]
    rax = v6200;

    // 0x141f7d121: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141f7d12d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141f7d13c: mov r8, qword ptr [r12 + 0xa8]
    r8 = v7049;

    // 0x141f7d144: mov rax, qword ptr [r12 + 0x100]
    rax = v6910;

    // 0x141f7d153: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141f7d162: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141f7d171: mov rax, qword ptr [r12 + 0x158]
    rax = v6961;

    // 0x141f7d18d: mov rax, qword ptr [rbp - 0x10]
    rax = v8440;

    // 0x141f7d1bf: mov r11, r15
    r11 = v9989;

    // 0x141f7d1dc: mov r10, r9
    r10 = v10073;

    // 0x141f7d1e6: mov rdi, r15
    rdi = v9989;

    // 0x141f7d212: or rdx, r10
    rdx = v10140;

    // 0x141f7d21f: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7921;

    // 0x141f7d229: mov r9, r8
    r9 = v9923;

    // 0x141f7d246: imul rsi, qword ptr [rbp - 0x60]
    rsi = v10187;

    // 0x141f7d251: mov r14, qword ptr [rbp - 0x58]
    r14 = v8371;

    // 0x141f7d260: mov rax, rcx
    rax = v10221;

    // 0x141f7d266: add rdx, rsi
    rdx = v10147;

    // 0x141f7d26d: sub rax, rsi
    rax = v10225;

    // 0x141f7d2bb: mov rax, r14
    rax = v10215;

    // 0x141f7d2be: add rsi, r8
    rsi = v10329;

    // 0x141f7d2db: mov rbx, rdx
    rbx = v10371;

    // 0x141f7d30d: or r8, rbx
    r8 = v10440;

    // 0x141f7d356: or r14, r10
    r14 = v10556;

    // 0x141f7d364: mov rdi, rbx
    rdi = v10581;

    // 0x141f7d37c: mov rdx, r15
    rdx = v9989;

    // 0x141f7d394: mov r12, r10
    r12 = v10638;

    // 0x141f7d3af: mov r14, qword ptr [rbp - 0xf0]
    r14 = v10093;

    // 0x141f7d3ca: or r9, r12
    r9 = v10709;

    // 0x141f7d3d1: mov r10, rbx
    r10 = v10581;

    // 0x141f7d3d7: mov r9, rax
    r9 = v10333;

    // 0x141f7d40d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10233;

    // 0x141f7d411: mov rax, qword ptr [rbp - 0x30]
    rax = v10260;

    // 0x141f7d424: or rbx, rax
    rbx = v10853;

    // 0x141f7d427: mov rax, r10
    rax = v10734;

    // 0x141f7d42a: mov rcx, r10
    rcx = v10734;

    // 0x141f7d438: mov r12, r9
    r12 = v10744;

    // 0x141f7d454: mov r15, rax
    r15 = v10924;

    // 0x141f7d477: or r10, r15
    r10 = v10980;

    // 0x141f7d47a: mov rsi, rcx
    rsi = v10869;

    // 0x141f7d47d: mov rax, rcx
    rax = v10869;

    // 0x141f7d4d6: or r9, rax
    r9 = v11115;

    // 0x141f7d4d9: mov r15, rsi
    r15 = v10994;

    // 0x141f7d4ff: mov rax, qword ptr [rbp - 0xf8]
    rax = v10462;

    // 0x141f7d524: or rsi, rcx
    rsi = v11211;

    // 0x141f7d535: mov r12, rax
    r12 = v11244;

    // 0x141f7d542: mov r14, rdx
    r14 = v11199;

    // 0x141f7d545: mov r8, rdx
    r8 = v11199;

    // 0x141f7d548: xor r8, r13
    r8 = v11250;

    // 0x141f7d54f: mov rcx, r8
    rcx = v11263;

    // 0x141f7d556: mov rdi, r8
    rdi = v11263;

    // 0x141f7d56a: xor rdx, r11
    rdx = v11292;

    // 0x141f7d571: mov rcx, rdx
    rcx = v11301;

    // 0x141f7d578: mov rax, rdx
    rax = v11301;

    // 0x141f7d5aa: mov rdx, r14
    rdx = v11252;

    // 0x141f7d5ad: xor rdx, rax
    rdx = v11369;

    // 0x141f7d5b4: mov rcx, rdx
    rcx = v11380;

    // 0x141f7d5bb: mov r8, rdx
    r8 = v11380;

    // 0x141f7d5e6: mov r8, r14
    r8 = v11252;

    // 0x141f7d5ed: xor r8, rax
    r8 = v11436;

    // 0x141f7d5f4: mov rcx, r8
    rcx = v11458;

    // 0x141f7d5fb: mov r13, r8
    r13 = v11458;

    // 0x141f7d602: shr r13, cl
    r13 = v11473;

    // 0x141f7d62e: xor r14, rdx
    r14 = v11530;

    // 0x141f7d635: mov rcx, r14
    rcx = v11539;

    // 0x141f7d63c: mov r13, r14
    r13 = v11539;

    // 0x141f7d660: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10563;

    // 0x141f7d664: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10593;

    // 0x141f7d670: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10716;

    // 0x141f7d674: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10746;

    // 0x141f7d680: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10879;

    // 0x141f7d68c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11006;

    // 0x141f7d6bd: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7987;

    // 0x141f7d6c1: xor rdx, rax
    rdx = v11706;

    // 0x141f7d6c8: mov rcx, rdx
    rcx = v11717;

    // 0x141f7d6cf: mov rsi, rdx
    rsi = v11717;

    // 0x141f7d6d6: shr rsi, cl
    rsi = v11732;

    // 0x141f7d6ee: sub r11, r8
    r11 = v11764;

    // 0x141f7d6f1: mov r13, qword ptr [rbp - 0x28]
    r13 = v8780;

    // 0x141f7d6f9: mov rax, qword ptr [rbp - 0xd8]
    rax = v9858;

    // 0x141f7d700: lea rdx, [r8 + rax]
    rdx = v11780;

    // 0x141f7d708: add r8, r11
    r8 = v11776;

    // 0x141f7d70b: sub rsi, r8
    rsi = v11757;

    // 0x141f7d725: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v8465;

    // 0x141f7d733: mov rcx, rdi
    rcx = v11832;

    // 0x141f7d73a: mov rax, rdi
    rax = v11832;

    // 0x141f7d752: mov r9, qword ptr [rbp - 0x88]
    r9 = v8800;

    // 0x141f7d75d: add r8, rbx
    r8 = v11881;

    // 0x141f7d771: sub rax, r8
    rax = v11872;

    // 0x141f7d77e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8853;

    // 0x141f7d7a5: mov rcx, rsi
    rcx = v11945;

    // 0x141f7d7ac: mov r12, rsi
    r12 = v11945;

    // 0x141f7d7d6: add r8, rcx
    r8 = v12002;

    // 0x141f7d7e3: sub rax, r8
    rax = v12014;

    // 0x141f7d7ee: add r8, rax
    r8 = v12024;

    // 0x141f7d7f1: sub r12, r8
    r12 = v11995;

    // 0x141f7d801: add r11, rdx
    r11 = v11782;

    // 0x141f7d804: add r11, rbx
    r11 = v12054;

    // 0x141f7d807: add r11, rcx
    r11 = v12062;

    // 0x141f7d80a: add r11, rax
    r11 = v12070;

    // 0x141f7d80d: mov r12, qword ptr [rbp - 0xb0]
    r12 = v9188;

    // 0x141f7d81b: sub r8, rsi
    r8 = v12092;

    // 0x141f7d81e: add r11, rsi
    r11 = v12078;

    // 0x141f7d838: add r8, rax
    r8 = v12126;

    // 0x141f7d83b: mov rax, qword ptr [rbp - 0xa8]
    rax = v9677;

    // 0x141f7d846: add rdx, r8
    rdx = v12118;

    // 0x141f7d85b: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9871;

    // 0x141f7d862: imul rsi, rdi
    rsi = t92;

    // 0x141f7d866: mov r11, r13
    r11 = v11774;

    // 0x141f7d877: mov r15, r11
    r15 = v12173;

    // 0x141f7d87e: add r15, rsi
    r15 = v12167;

    // 0x141f7d88b: mov r13, qword ptr [rbp - 0xa0]
    r13 = v7921;

    // 0x141f7d8aa: imul rcx, rdi
    rcx = t93;

    // 0x141f7d8ae: imul rdi, rbx
    rdi = t94;

    // 0x141f7d8b2: mov rsi, r8
    rsi = v12206;

    // 0x141f7d8b5: xor rsi, qword ptr [rbp - 0xc8]
    rsi = t95;

    // 0x141f7d8bc: add rcx, rsi
    rcx = t96;

    // 0x141f7d8bf: add rcx, r11
    rcx = v12237;

    // 0x141f7d8c2: add rdi, r11
    rdi = v12224;

    // 0x141f7d8c9: add r15, rcx
    r15 = v12185;

    // 0x141f7d8cc: sub rdi, rcx
    rdi = v12253;

    // 0x141f7d8cf: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9728;

    // 0x141f7d8d6: or rcx, rax
    rcx = v12136;

    // 0x141f7d8d9: mov r9, rax
    r9 = v12136;

    // 0x141f7d8e0: add rcx, r15
    rcx = v12265;

    // 0x141f7d8e3: mov rax, qword ptr [rbp - 0x60]
    rax = v7871;

    // 0x141f7d90c: mov rdi, qword ptr [rbp - 0x180]
    rdi = v8320;

    // 0x141f7d913: or rdi, r12
    rdi = v12361;

    // 0x141f7d916: mov rdx, r12
    rdx = v12086;

    // 0x141f7d919: or rdi, r11
    rdi = v12363;

    // 0x141f7d91c: add r14, qword ptr [rbp - 0xd0]
    r14 = t97;

    // 0x141f7d923: or rdi, r9
    rdi = v12372;

    // 0x141f7d926: imul r14, rdi
    r14 = v12379;

    // 0x141f7d92a: add r14, r10
    r14 = t98;

    // 0x141f7d92d: mov r13, rax
    r13 = v12304;

    // 0x141f7d934: mov r10, qword ptr [rbp - 0xe8]
    r10 = v8465;

    // 0x141f7d93b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11654;

    // 0x141f7d93f: sub r10, rcx
    r10 = v12419;

    // 0x141f7d942: mov rax, qword ptr [rbp - 0xb8]
    rax = v9771;

    // 0x141f7d94d: add r10, rcx
    r10 = v12421;

    // 0x141f7d954: mov rcx, qword ptr [rbp - 0x128]
    rcx = v9897;

    // 0x141f7d95b: mov r10, qword ptr [rbp - 0x48]
    r10 = v11667;

    // 0x141f7d95f: sub rcx, r10
    rcx = v12456;

    // 0x141f7d966: add rcx, r10
    rcx = v12458;

    // 0x141f7d96d: mov rcx, qword ptr [rbp - 0x130]
    rcx = v9910;

    // 0x141f7d974: mov r10, qword ptr [rbp - 0x50]
    r10 = v11639;

    // 0x141f7d978: sub rcx, r10
    rcx = v12491;

    // 0x141f7d97f: add rcx, r10
    rcx = v12493;

    // 0x141f7d99f: add r10, qword ptr [rbp - 0x100]
    r10 = v10612;

    // 0x141f7d9ad: mov rax, qword ptr [rbp - 0x140]
    rax = v9805;

    // 0x141f7d9c5: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9925;

    // 0x141f7d9cc: imul r10, rcx
    r10 = t99;

    // 0x141f7d9da: mov r12, qword ptr [rbp - 0x188]
    r12 = v7908;

    // 0x141f7d9e1: mov rbx, r12
    rbx = v12578;

    // 0x141f7d9e8: mov r14d, r10d
    r14 = t100;

    // 0x141f7d9eb: sub rbx, r14
    rbx = t101;

    // 0x141f7d9f3: add rbx, r14
    rbx = v12587;

    // 0x141f7da00: mov r15, qword ptr [rbp - 0x150]
    r15 = v9206;

    // 0x141f7da0b: mov rax, r15
    rax = v12611;

    // 0x141f7da12: sub r8, rbx
    r8 = t102;

    // 0x141f7da15: mov r9, qword ptr [rbp - 0x88]
    r9 = v8800;

    // 0x141f7da20: sub r12, rbx
    r12 = t103;

    // 0x141f7da23: sub r14, rbx
    r14 = t104;

    // 0x141f7da26: sub rax, rbx
    rax = t105;

    // 0x141f7da29: sub r15, rbx
    r15 = t106;

    // 0x141f7da2c: lea r11, [rbx + r8]
    r11 = v12601;

    // 0x141f7da30: mov rbx, r12
    rbx = v12637;

    // 0x141f7da33: sub rbx, r8
    rbx = v12671;

    // 0x141f7da36: sub r14, r8
    r14 = v12645;

    // 0x141f7da39: sub rax, r8
    rax = v12653;

    // 0x141f7da3c: sub r15, r8
    r15 = v12661;

    // 0x141f7da3f: mov r12, qword ptr [rbp - 0xc0]
    r12 = v9060;

    // 0x141f7da4a: add r11, rbx
    r11 = v12669;

    // 0x141f7da4d: sub r14, rbx
    r14 = v12681;

    // 0x141f7da50: sub rax, rbx
    rax = v12689;

    // 0x141f7da53: sub r15, rbx
    r15 = v12697;

    // 0x141f7da5e: add r11, r14
    r11 = v12711;

    // 0x141f7da61: sub rax, r14
    rax = v12727;

    // 0x141f7da64: sub r15, r14
    r15 = v12735;

    // 0x141f7da6b: add r11, rax
    r11 = v12747;

    // 0x141f7da6e: sub r15, rax
    r15 = v12763;

    // 0x141f7da71: mov rax, qword ptr [rbp - 0xa8]
    rax = v9677;

    // 0x141f7da7c: add r15, r11
    r15 = v12775;

    // 0x141f7da90: mov r11, rcx
    r11 = v12570;

    // 0x141f7da93: imul r11, r8
    r11 = t107;

    // 0x141f7da9a: imul r8, rcx
    r8 = t108;

    // 0x141f7daa8: imul rbx, rcx
    rbx = t109;

    // 0x141f7daac: and rcx, 0xffffffffffffff00
    rcx = t110;

    // 0x141f7dab8: or r15, rcx
    r15 = t111;

    // 0x141f7dac5: imul r14, r15
    r14 = t112;

    // 0x141f7dac9: add r14, r11
    r14 = t113;

    // 0x141f7dacc: mov r11, qword ptr [rbp - 0x28]
    r11 = v8780;

    // 0x141f7dad4: sub r8, r14
    r8 = v12831;

    // 0x141f7dadf: add r10, r14
    r10 = v12572;

    // 0x141f7dae2: sub rbx, r14
    rbx = v12837;

    // 0x141f7dae5: add r10, r8
    r10 = v12889;

    // 0x141f7dae8: sub rbx, r8
    rbx = v12897;

    // 0x141f7daef: add rbx, r10
    rbx = v12905;

    // 0x141f7daf9: mov rdx, qword ptr [rbp - 0x148]
    rdx = v9938;

    // 0x141f7db00: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11607;

    // 0x141f7db04: sub rdx, rcx
    rdx = v12944;

    // 0x141f7db07: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9771;

    // 0x141f7db12: add rdx, rcx
    rdx = v12946;

    // 0x141f7db1c: mov r10, qword ptr [rbp - 0xc8]
    r10 = v9951;

    // 0x141f7db23: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11252;

    // 0x141f7db27: sub r10, rcx
    r10 = v12981;

    // 0x141f7db2a: mov r8, r10
    r8 = v12985;

    // 0x141f7db31: mov r14, r11
    r14 = v12871;

    // 0x141f7db34: add rcx, r8
    rcx = v12995;

    // 0x141f7db37: sub rsi, rcx
    rsi = v12230;

    // 0x141f7db3a: mov rbx, r9
    rbx = v12631;

    // 0x141f7db41: add r8, rsi
    r8 = v13019;

    // 0x141f7db44: sub r10, r8
    r10 = v12985;

    // 0x141f7db47: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9884;

    // 0x141f7db4e: sub rdx, rcx
    rdx = v13039;

    // 0x141f7db55: sub rdx, rsi
    rdx = v13041;

    // 0x141f7db5c: add r8, r10
    r8 = v13059;

    // 0x141f7db5f: sub rdx, r10
    rdx = v13051;

    // 0x141f7db62: mov rsi, rdx
    rsi = v13071;

    // 0x141f7db65: mov rdx, qword ptr [rbp - 0x178]
    rdx = v9710;

    // 0x141f7db6c: or rdx, rax
    rdx = v12791;

    // 0x141f7db73: add rdx, r8
    rdx = v13063;

    // 0x141f7db7d: mov rdx, qword ptr [rbp - 0x160]
    rdx = v9964;

    // 0x141f7db84: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11624;

    // 0x141f7db88: sub rdx, rcx
    rdx = v13113;

    // 0x141f7db8f: add rdx, rcx
    rdx = v13115;

    // 0x141f7dbab: imul rdi, qword ptr [rbp - 0x168]
    rdi = v9839;

    // 0x141f7dbb3: add rdi, rsi
    rdi = t114;

    // 0x141f7dbbd: mov r9, qword ptr [rbp - 0xd8]
    r9 = v9858;

    // 0x141f7dbc4: mov rsi, r9
    rsi = v13177;

    // 0x141f7dbc7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11680;

    // 0x141f7dbcb: sub rsi, rcx
    rsi = v13179;

    // 0x141f7dbdb: mov r10, r8
    r10 = v13193;

    // 0x141f7dbe2: sub rsi, r10
    rsi = v13183;

    // 0x141f7dbe5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11895;

    // 0x141f7dbec: add rcx, r10
    rcx = v13203;

    // 0x141f7dbef: sub r8, r10
    r8 = v13193;

    // 0x141f7dbf6: add rcx, rdx
    rcx = v13241;

    // 0x141f7dbf9: sub r8, rdx
    r8 = v13233;

    // 0x141f7dc06: sub rsi, rcx
    rsi = v13261;

    // 0x141f7dc09: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9697;

    // 0x141f7dc14: add rcx, rsi
    rcx = v13273;

    // 0x141f7dc17: sub r8, rsi
    r8 = v13253;

    // 0x141f7dc1e: add r8, rcx
    r8 = v13277;

    // 0x141f7dc28: mov rcx, r9
    rcx = v13177;

    // 0x141f7dc2b: mov r8, qword ptr [rbp - 0x78]
    r8 = v12330;

    // 0x141f7dc50: add rdi, rsi
    rdi = v13340;

    // 0x141f7dc64: mov r11, qword ptr [rbp - 0xe0]
    r11 = v8018;

    // 0x141f7dc83: mov rcx, r14
    rcx = v12999;

    // 0x141f7dc9b: add rsi, r15
    rsi = v13418;

    // 0x141f7dca2: sub r15, rsi
    r15 = v13403;

    // 0x141f7dcaf: add rdi, r15
    rdi = v13440;

    // 0x141f7dcb6: sub r15, rdi
    r15 = v13432;

    // 0x141f7dcc3: add r8, r15
    r8 = v13462;

    // 0x141f7dcca: sub r15, r8
    r15 = v13454;

    // 0x141f7dcd7: add r9, r15
    r9 = v13484;

    // 0x141f7dcf0: sub r15, r9
    r15 = v13476;

    // 0x141f7dcf3: add r15, r10
    r15 = v13498;

    // 0x141f7dcfa: add rcx, r11
    rcx = v13373;

    // 0x141f7dcfd: add rcx, rsi
    rcx = v13524;

    // 0x141f7dd00: add rcx, rdi
    rcx = v13532;

    // 0x141f7dd03: add rcx, r8
    rcx = v13540;

    // 0x141f7dd06: add rcx, r9
    rcx = v13548;

    // 0x141f7dd09: add rcx, r15
    rcx = v13556;

    // 0x141f7dd1d: mov r12, r13
    r12 = v12406;

    // 0x141f7dd27: pop rbp
    rbp = v7881;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v13352;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v13383;

    // 0x14038d65a: mov rsp, r12
    rsp = v13590;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t115;
    zmm0 = t116;
    zmm0 = t117;
    zmm0 = t118;
    zmm0 = t119;
    zmm0 = t120;

    // 0x14038d691: mov r12, rsp
    r12 = v14408;

    // 0x14231319f: mov rbp, rsp
    rbp = v14500;

    // 0x1423131b1: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v14461;

    // 0x142313210: add rdi, rdx
    rdi = v14590;

    // 0x14231322a: mov r8, qword ptr [r12 + 0xf0]
    r8 = t121;

    // 0x142313246: sub rax, rdx
    rax = v14592;

    // 0x14231325d: add rdi, rdx
    rdi = v14622;

    // 0x14231328b: sub rcx, rdx
    rcx = v14770;

    // 0x1423132ad: mov rsi, r8
    rsi = v14660;

    // 0x1423132b0: shr rsi, 0x22
    rsi = t122;

    // 0x1423132be: mov rax, rsi
    rax = v14815;

    // 0x1423132c1: mul rdx
    rax = t123;
    rdx = t124;

    // 0x1423132c4: mov rdi, rax
    rdi = v14826;

    // 0x1423132c7: and rcx, r8
    rcx = t125;

    // 0x1423132ca: lea rax, [rsi + rsi*4]
    rax = t126;

    // 0x1423132ce: lea r8, [rax + rax*2]
    r8 = t127;

    // 0x1423132d2: add r8d, edx
    r8 = t128;

    // 0x1423132df: mov rax, rcx
    rax = v14833;

    // 0x1423132e2: mul rdx
    rax = t129;
    rdx = t130;

    // 0x1423132e5: mov rsi, rax
    rsi = v14857;

    // 0x1423132e8: add rsi, rdi
    rsi = t131;

    // 0x1423132eb: adc edx, r8d
    rdx = t132;

    // 0x1423132ee: and edx, 0xf
    rdx = t133;

    // 0x1423132f1: mov r9, rdx
    r9 = v14882;

    // 0x1423132fd: mov eax, esi
    rax = t134;

    // 0x1423132ff: and eax, ecx
    rax = t135;

    // 0x142313301: add eax, eax
    rax = t136;

    // 0x142313303: lea edx, [rsi + rcx]
    rdx = t137;

    // 0x14231330c: and edx, r13d
    rdx = t138;

    // 0x14231330f: neg eax
    rax = t139;

    // 0x142313311: lea r10d, [rsi + rax]
    r10 = t140;

    // 0x142313315: add r10d, 0xe07bf
    r10 = t141;

    // 0x14231331c: and r10d, r13d
    r10 = t142;

    // 0x14231331f: mov rax, rsi
    rax = v14864;

    // 0x142313322: shr rax, 0x15
    rax = t143;

    // 0x142313326: mov r11, rsi
    r11 = v14864;

    // 0x142313329: shr r11, 0x14
    r11 = t144;

    // 0x14231332d: and r11d, 0x1c3fe6
    r11 = t145;

    // 0x142313338: setb bl
    rbx = t146;

    // 0x142313340: seta cl
    rcx = t147;

    // 0x142313343: mov r8d, ecx
    r8 = t148;

    // 0x142313349: add eax, ebx
    rax = t149;

    // 0x142313354: lea ecx, [rax + r14]
    rcx = t150;

    // 0x142313358: mov edx, ecx
    rdx = t150;

    // 0x14231335a: sub ecx, r11d
    rcx = t151;

    // 0x14231335d: sub ecx, r8d
    rcx = t152;

    // 0x142313360: mov edi, ecx
    rdi = t152;

    // 0x142313362: shl rcx, 0x15
    rcx = t153;

    // 0x142313366: or r10, rcx
    r10 = t154;

    // 0x142313369: mov r8, rsi
    r8 = v14864;

    // 0x14231336c: shr r8, 0x2a
    r8 = t155;

    // 0x142313370: mov ecx, r9d
    rcx = t133;

    // 0x142313373: shl ecx, 0x16
    rcx = t156;

    // 0x142313376: or ecx, r8d
    rcx = t157;

    // 0x142313379: and edx, r13d
    rdx = t158;

    // 0x14231337c: and edi, r13d
    rdi = t159;

    // 0x14231337f: mov r9, rsi
    r9 = v14864;

    // 0x142313382: shr r9, 0x29
    r9 = t160;

    // 0x142313386: and r9d, 0xf116f
    r9 = t161;

    // 0x142313395: sete r15b
    r15 = t162;

    // 0x142313399: mov eax, r15d
    rax = t163;

    // 0x14231339c: and eax, ebx
    rax = t164;

    // 0x1423133a8: setb r12b
    r12 = t165;

    // 0x1423133ac: or eax, r12d
    rax = t166;

    // 0x1423133b4: seta r14b
    r14 = t167;

    // 0x1423133b8: mov ebx, dword ptr [rbp - 0x38]
    rbx = t168;

    // 0x1423133bb: or r11d, ebx
    r11 = t169;

    // 0x1423133be: neg r11d
    r11 = t170;

    // 0x1423133ca: sete dl
    rdx = t171;

    // 0x1423133cd: add eax, ecx
    rax = t172;

    // 0x1423133d9: and r8, r10
    r8 = t173;

    // 0x1423133dc: mov r10d, edx
    r10 = t174;

    // 0x1423133df: and r10d, ebx
    r10 = t175;

    // 0x1423133e2: or r10d, r14d
    r10 = t176;

    // 0x1423133ea: lea edi, [rax + rcx]
    rdi = t177;

    // 0x1423133ed: mov r11d, edi
    r11 = t177;

    // 0x1423133f0: and r11d, r13d
    r11 = t178;

    // 0x1423133f3: sub edi, r9d
    rdi = t179;

    // 0x1423133f6: sub edi, r10d
    rdi = t180;

    // 0x1423133f9: and r13d, edi
    r13 = t181;

    // 0x1423133fc: shl rdi, 0x2a
    rdi = t182;

    // 0x142313400: or r8, rdi
    r8 = t183;

    // 0x142313403: shr rsi, 0x3f
    rsi = t184;

    // 0x142313407: mov rdi, qword ptr [rbp - 8]
    rdi = v14882;

    // 0x14231340b: lea esi, [rsi + rdi*2]
    rsi = t185;

    // 0x142313411: setb cl
    rcx = t186;

    // 0x142313414: and r15b, byte ptr [rbp - 0x40]
    r15 = t187;

    // 0x142313418: or r12b, r15b
    r12 = t188;

    // 0x142313420: sete al
    rax = t189;

    // 0x142313423: and al, r12b
    rax = t190;

    // 0x142313426: or al, cl
    rax = t191;

    // 0x142313428: xor al, sil
    rax = t192;

    // 0x14231342b: and dl, bl
    rdx = t193;

    // 0x14231342d: or r14b, dl
    r14 = t194;

    // 0x142313430: add r10d, r9d
    r10 = t195;

    // 0x142313433: neg r10d
    r10 = t196;

    // 0x14231343d: sete cl
    rcx = t197;

    // 0x142313440: and cl, r14b
    rcx = t198;

    // 0x142313446: mov r14, qword ptr [rbp - 0x68]
    r14 = v14417;

    // 0x142313455: seta dl
    rdx = t199;

    // 0x142313458: or dl, cl
    rdx = t200;

    // 0x14231345a: xor dl, al
    rdx = t201;

    // 0x14231345c: movzx eax, dl
    rax = t202;

    // 0x14231345f: shl rax, 0x3f
    rax = t203;

    // 0x142313463: btr r8, 0x3f
    r8 = t204;

    // 0x142313468: or r8, rax
    r8 = t205;

    // 0x142313475: mov r13, qword ptr [rbp - 0x20]
    r13 = v14524;

    // 0x142313489: mov rax, rsi
    rax = v15485;

    // 0x14231348c: sub rax, r8
    rax = t206;

    // 0x142313493: add rcx, rax
    rcx = t207;

    // 0x1423134a3: add rdx, rax
    rdx = t208;

    // 0x1423134ab: sub rdx, rcx
    rdx = v15594;

    // 0x1423134b8: add r12, rdx
    r12 = t209;

    // 0x1423134bb: add rcx, r8
    rcx = v15528;

    // 0x1423134c3: add r12, rcx
    r12 = v15624;

    // 0x1423134d4: mov rdi, rcx
    rdi = v15644;

    // 0x1423134d7: mov r11, rcx
    r11 = v15644;

    // 0x1423134da: xor rdi, rsi
    rdi = v15646;

    // 0x1423134e1: mov rcx, rdi
    rcx = v15659;

    // 0x1423134e8: mov rdx, rdi
    rdx = v15659;

    // 0x1423134fc: mov r9, r11
    r9 = v15650;

    // 0x1423134ff: xor r9, r8
    r9 = v15688;

    // 0x142313506: mov rcx, r9
    rcx = v15699;

    // 0x14231350d: mov r10, r9
    r10 = v15699;

    // 0x142313514: shr r10, cl
    r10 = v15714;

    // 0x14231353f: mov r8, r11
    r8 = v15650;

    // 0x142313542: xor r8, rdi
    r8 = v15767;

    // 0x142313549: mov rcx, r8
    rcx = v15778;

    // 0x142313550: mov r9, r8
    r9 = v15778;

    // 0x14231357b: mov r9, r11
    r9 = v15650;

    // 0x142313585: xor r9, rdi
    r9 = v15834;

    // 0x14231358c: mov rcx, r9
    rcx = v15856;

    // 0x142313593: mov r10, r9
    r10 = v15856;

    // 0x1423135c7: mov r9, r11
    r9 = v15650;

    // 0x1423135ca: xor r9, r8
    r9 = v15928;

    // 0x1423135d1: mov rcx, r9
    rcx = v15939;

    // 0x1423135d8: mov r10, r9
    r10 = v15939;

    // 0x142313615: mov rdi, rsi
    rdi = v16016;

    // 0x142313618: xor rdi, r9
    rdi = v16018;

    // 0x14231361f: mov rcx, rdi
    rcx = v16029;

    // 0x142313626: mov r8, rdi
    r8 = v16029;

    // 0x14231363d: mov r11, rsi
    r11 = v16016;

    // 0x142313640: xor r11, r10
    r11 = v16065;

    // 0x142313647: mov rcx, r11
    rcx = v16076;

    // 0x14231364e: mov rdi, r11
    rdi = v16076;

    // 0x142313670: mov r10, rsi
    r10 = v16016;

    // 0x142313673: xor r10, r9
    r10 = v16127;

    // 0x14231367a: mov rcx, r10
    rcx = v16138;

    // 0x142313681: mov r11, r10
    r11 = v16138;

    // 0x1423136af: mov rax, qword ptr [rbp - 0x28]
    rax = v14557;

    // 0x1423136c0: sub r10, rdx
    r10 = v16212;

    // 0x1423136d1: sete bl
    rbx = t210;

    // 0x1423136de: mov r9, rsi
    r9 = v16016;

    // 0x1423136e1: xor r9, r8
    r9 = v16243;

    // 0x1423136e8: mov rcx, r9
    rcx = v16254;

    // 0x1423136ef: mov r11, r9
    r11 = v16254;

    // 0x1423136f9: mov rcx, r14
    rcx = v15483;

    // 0x1423136fc: mov r14, qword ptr [r14]
    r14 = v14440;

    // 0x142313703: mov r14, qword ptr [rcx + 8]
    r14 = v12296;

    // 0x14231370b: mov r15, qword ptr [rcx + 0x30]
    r15 = v12398;

    // 0x14231371e: mov r14, qword ptr [rcx + 0xe8]
    r14 = v12555;

    // 0x14231372c: mov r14, qword ptr [rcx + 0x100]
    r14 = v12925;

    // 0x142313745: mov r14, qword ptr [rcx + 0x170]
    r14 = v13158;

    // 0x14231375e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14712;

    // 0x142313762: mov r14, qword ptr [rbp - 0x48]
    r14 = v14796;

    // 0x142313771: mov r8, rax
    r8 = v16203;

    // 0x142313795: mov r9, rcx
    r9 = v16460;

    // 0x1423137a6: xor rsi, rax
    rsi = v16480;

    // 0x1423137ad: mov rcx, rsi
    rcx = v16489;

    // 0x1423137b4: mov r8, rsi
    r8 = v16489;

    // 0x1423137cc: add r10, rdx
    r10 = v16012;

    // 0x1423137cf: mov rcx, r8
    rcx = v16529;

    // 0x1423137d2: sub rcx, r10
    rcx = v16555;

    // 0x1423137e6: add rax, r10
    rax = v16547;

    // 0x1423137f3: imul rcx, r15
    rcx = t211;

    // 0x142313801: mov rdx, rcx
    rdx = v16589;

    // 0x142313804: mov r10, rcx
    r10 = v16589;

    // 0x142313807: xor rdx, rdi
    rdx = t212;

    // 0x14231380a: imul rdx, rdi
    rdx = t213;

    // 0x14231380e: mov rcx, rdx
    rcx = v16606;

    // 0x142313811: shr rcx, 0x3c
    rcx = t214;

    // 0x142313815: mov rsi, rdx
    rsi = v16606;

    // 0x142313818: shr rsi, 0x20
    rsi = t215;

    // 0x14231381c: shr rsi, cl
    rsi = t216;

    // 0x14231381f: xor rsi, rdx
    rsi = t217;

    // 0x14231382c: mov r9, r10
    r9 = v16597;

    // 0x14231382f: xor r9, r8
    r9 = t218;

    // 0x142313832: imul r9, r8
    r9 = t219;

    // 0x142313836: mov rcx, r9
    rcx = v16653;

    // 0x142313839: shr rcx, 0x3c
    rcx = t220;

    // 0x14231383d: mov rdx, r9
    rdx = v16653;

    // 0x142313840: shr rdx, 0x20
    rdx = t221;

    // 0x142313844: shr rdx, cl
    rdx = t222;

    // 0x142313847: imul rsi, rdi
    rsi = t223;

    // 0x14231384b: xor rdx, r9
    rdx = t224;

    // 0x14231384e: imul rdx, r8
    rdx = t225;

    // 0x142313852: xor rsi, rdx
    rsi = t226;

    // 0x14231385f: mov r8, r10
    r8 = v16597;

    // 0x142313862: xor r8, rdi
    r8 = t227;

    // 0x142313865: imul r8, rdi
    r8 = t228;

    // 0x142313869: mov rcx, r8
    rcx = v16715;

    // 0x14231386c: shr rcx, 0x3c
    rcx = t229;

    // 0x142313870: mov r9, r8
    r9 = v16715;

    // 0x142313873: shr r9, 0x20
    r9 = t230;

    // 0x142313877: shr r9, cl
    r9 = t231;

    // 0x142313884: xor rcx, rsi
    rcx = t232;

    // 0x142313887: xor r9, r8
    r9 = t233;

    // 0x14231388a: imul r9, rdi
    r9 = t234;

    // 0x14231388e: xor r9, rdx
    r9 = t235;

    // 0x14231389b: xor rsi, r9
    rsi = t236;

    // 0x14231389e: or rsi, rcx
    rsi = t237;

    // 0x1423138ab: mov r8, r10
    r8 = v16597;

    // 0x1423138b2: xor r8, rdi
    r8 = t238;

    // 0x1423138b5: imul r8, rdi
    r8 = t239;

    // 0x1423138b9: mov rcx, r8
    rcx = v16809;

    // 0x1423138bc: shr rcx, 0x3c
    rcx = t240;

    // 0x1423138c0: mov r9, r8
    r9 = v16809;

    // 0x1423138c3: shr r9, 0x20
    r9 = t241;

    // 0x1423138c7: shr r9, cl
    r9 = t242;

    // 0x1423138ca: xor r9, r8
    r9 = t243;

    // 0x1423138cd: imul r9, rdi
    r9 = t244;

    // 0x1423138d1: xor r9, rdx
    r9 = t245;

    // 0x1423138de: xor rcx, r9
    rcx = t246;

    // 0x1423138e1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v14647;

    // 0x1423138e7: mov r15, qword ptr [rbp - 0x20]
    r15 = v14524;

    // 0x1423138f8: sub r8, rax
    r8 = v16878;

    // 0x14231390a: or rcx, rsi
    rcx = t247;

    // 0x142313912: sete cl
    rcx = t248;

    // 0x142313917: mov r12, rcx
    r12 = v16916;

    // 0x14231392b: mov rdi, r10
    rdi = v16597;

    // 0x14231392e: xor rdi, rsi
    rdi = t249;

    // 0x142313931: imul rdi, rsi
    rdi = t250;

    // 0x142313935: mov rcx, rdi
    rcx = v16947;

    // 0x142313938: shr rcx, 0x3c
    rcx = t251;

    // 0x14231393c: mov r10, rdi
    r10 = v16947;

    // 0x14231393f: shr r10, 0x20
    r10 = t252;

    // 0x142313943: shr r10, cl
    r10 = t253;

    // 0x142313946: xor r10, rdi
    r10 = t254;

    // 0x142313949: imul r10, rsi
    r10 = t255;

    // 0x14231394d: xor r10, rdx
    r10 = t256;

    // 0x142313950: sub r10, rax
    r10 = v16987;

    // 0x142313953: sub r10, r8
    r10 = v16994;

    // 0x142313973: mov r11, rsi
    r11 = v17014;

    // 0x142313976: xor r11, rdx
    r11 = v17018;

    // 0x14231397d: mov rcx, r11
    rcx = v17029;

    // 0x142313984: mov r9, r11
    r9 = v17029;

    // 0x142313998: add rdi, r10
    rdi = t257;

    // 0x1423139ac: mov r10, rsi
    r10 = v17014;

    // 0x1423139af: xor r10, rdx
    r10 = v17079;

    // 0x1423139b6: mov rcx, r10
    rcx = v17090;

    // 0x1423139bd: mov r11, r10
    r11 = v17090;

    // 0x1423139e8: mov rbx, rsi
    rbx = v17014;

    // 0x1423139eb: xor rbx, r11
    rbx = v17146;

    // 0x1423139f2: mov rcx, rbx
    rcx = v17157;

    // 0x1423139f9: mov r10, rbx
    r10 = v17157;

    // 0x142313a17: mov rbx, rsi
    rbx = v17014;

    // 0x142313a1a: xor rbx, r11
    rbx = v17204;

    // 0x142313a21: mov rcx, rbx
    rcx = v17215;

    // 0x142313a28: mov r14, rbx
    r14 = v17215;

    // 0x142313a5d: mov r14, qword ptr [rbp - 0x18]
    r14 = v14748;

    // 0x142313a6b: add r10, rax
    r10 = v16579;

    // 0x142313a78: sub r11, r10
    r11 = v17312;

    // 0x142313aa0: xor rsi, rbx
    rsi = v17362;

    // 0x142313aa7: mov rcx, rsi
    rcx = v17371;

    // 0x142313aae: mov rdx, rsi
    rdx = v17371;

    // 0x142313ac2: mov rcx, rdx
    rcx = v17411;

    // 0x142313ac5: sub rcx, rax
    rcx = v17418;

    // 0x142313ac8: sub rcx, r8
    rcx = v17420;

    // 0x142313acb: sub rcx, rdi
    rcx = v17428;

    // 0x142313ace: sub rcx, r11
    rcx = v17436;

    // 0x142313ade: add r10, qword ptr [rbp - 0x78]
    r10 = v16285;

    // 0x142313ae2: add r10, r11
    r10 = v17462;

    // 0x142313af6: add rcx, rax
    rcx = v17480;

    // 0x142313b2b: mov rcx, r15
    rcx = v16869;

    // 0x142313b6c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v16350;

    // 0x142313b70: mov rdi, qword ptr [rbp - 8]
    rdi = v16298;

    // 0x142313b74: sub rdi, rsi
    rdi = t258;

    // 0x142313b7d: mov r8, qword ptr [rbp - 0x28]
    r8 = v16460;

    // 0x142313b81: mov r14, r8
    r14 = v17642;

    // 0x142313b84: or r14, rbx
    r14 = v17635;

    // 0x142313b87: mov rcx, r14
    rcx = v17646;

    // 0x142313b8a: imul rcx, rdi
    rcx = v17625;

    // 0x142313b8e: mov r10, qword ptr [rbp - 0xd8]
    r10 = v16363;

    // 0x142313b95: xor rax, r10
    rax = v17522;

    // 0x142313b98: add rsi, rcx
    rsi = t259;

    // 0x142313b9b: sub rax, rsi
    rax = t260;

    // 0x142313b9e: mov r11, qword ptr [rbp - 0xd0]
    r11 = v16888;

    // 0x142313ba9: add rcx, rax
    rcx = v17655;

    // 0x142313bac: sub rdi, rcx
    rdi = t261;

    // 0x142313bc4: mov rdx, rcx
    rdx = v17727;

    // 0x142313bd5: mov r15, r13
    r15 = v16205;

    // 0x142313bf0: add rcx, r13
    rcx = v17751;

    // 0x142313bfb: sub r13, rcx
    r13 = v17747;

    // 0x142313c08: add rcx, r13
    rcx = v17784;

    // 0x142313c0b: mov rdi, r11
    rdi = v17684;

    // 0x142313c16: sub r13, rcx
    r13 = v17776;

    // 0x142313c23: add rcx, r13
    rcx = v17819;

    // 0x142313c26: mov r8, qword ptr [rbp - 0xc8]
    r8 = v16916;

    // 0x142313c38: sub r13, rcx
    r13 = v17811;

    // 0x142313c45: add r11, r13
    r11 = v17854;

    // 0x142313c48: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v17322;

    // 0x142313c5a: sub r13, r11
    r13 = v17846;

    // 0x142313c67: add r11, r13
    r11 = v17889;

    // 0x142313c6a: or rbx, rcx
    rbx = v17635;

    // 0x142313c6d: or rbx, r12
    rbx = v17899;

    // 0x142313c74: or r15, rcx
    r15 = v17864;

    // 0x142313c77: or r15, r12
    r15 = v17355;

    // 0x142313c90: mov r13, r12
    r13 = v17355;

    // 0x142313c93: or r13, rcx
    r13 = v17864;

    // 0x142313ca7: xor rcx, r10
    rcx = v17979;

    // 0x142313caa: sub rcx, rsi
    rcx = t262;

    // 0x142313cad: sub rcx, rax
    rcx = v17994;

    // 0x142313cb0: add rax, rsi
    rax = v17668;

    // 0x142313cb3: mov rdx, qword ptr [rbp - 8]
    rdx = v17698;

    // 0x142313cbb: mov r11, r8
    r11 = v17829;

    // 0x142313cbe: sub rcx, rdx
    rcx = v18002;

    // 0x142313cc1: add rax, rdx
    rax = v18010;

    // 0x142313cc8: add rax, rcx
    rax = v18034;

    // 0x142313ccb: mov rbx, qword ptr [rbp - 0x68]
    rbx = v14417;

    // 0x142313ccf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v17492;

    // 0x142313cda: or r11, rdi
    r11 = v17794;

    // 0x142313ce7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v14660;

    // 0x142313cee: imul r8, rdx
    r8 = t263;

    // 0x142313cfc: imul rsi, rdx
    rsi = t264;

    // 0x142313d00: sub rdx, qword ptr [rbp - 0x40]
    rdx = t265;

    // 0x142313d04: imul rdx, r14
    rdx = v18101;

    // 0x142313d1a: mov r10, qword ptr [rbp - 0x70]
    r10 = v16376;

    // 0x142313d1e: lea r12, [rax + r10]
    r12 = t266;

    // 0x142313d22: sub r12, qword ptr [rbp - 0x18]
    r12 = t267;

    // 0x142313d26: imul r12, r14
    r12 = v18138;

    // 0x142313d2a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v16311;

    // 0x142313d31: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v17554;

    // 0x142313d38: sub rcx, rdi
    rcx = t268;

    // 0x142313d45: add rcx, r10
    rcx = t269;

    // 0x142313d48: imul r14, rcx
    r14 = v18164;

    // 0x142313d4c: mov rax, qword ptr [rbp - 0x48]
    rax = v16597;

    // 0x142313d50: sub rax, r14
    rax = t270;

    // 0x142313d53: sub rax, rdi
    rax = t271;

    // 0x142313d56: add rax, r10
    rax = t272;

    // 0x142313d5d: sub rcx, rax
    rcx = v18164;

    // 0x142313d63: add r14, rdi
    r14 = t273;

    // 0x142313d66: add r14, rax
    r14 = v18222;

    // 0x142313d73: add r10, r14
    r10 = t274;

    // 0x142313d7a: add r10, rcx
    r10 = v18240;

    // 0x142313d81: mov r10, qword ptr [rbp - 0x58]
    r10 = v16324;

    // 0x142313d97: add rax, r10
    rax = v18271;

    // 0x142313da8: mov r14, qword ptr [rbp - 0xf8]
    r14 = v15650;

    // 0x142313db7: add r10, r14
    r10 = v18304;

    // 0x142313dbe: mov r14, qword ptr [rbp - 0x38]
    r14 = v15485;

    // 0x142313dc2: mov r10, qword ptr [rbp - 0xe8]
    r10 = v16337;

    // 0x142313dc9: sub r10, r14
    r10 = t275;

    // 0x142313dcc: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v17574;

    // 0x142313dd3: sub r10, rcx
    r10 = t276;

    // 0x142313dd6: mov rax, r10
    rax = v18347;

    // 0x142313de3: add r10, rax
    r10 = t277;

    // 0x142313de6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v17906;

    // 0x142313dea: or rdi, r11
    rdi = v18367;

    // 0x142313ded: mov rax, qword ptr [rbp - 0x28]
    rax = v16460;

    // 0x142313df1: or rdi, rax
    rdi = v18369;

    // 0x142313df4: imul rdi, r10
    rdi = v18359;

    // 0x142313e08: add r10, rdi
    r10 = t278;

    // 0x142313e12: add rdx, qword ptr [rbp - 0x40]
    rdx = t279;

    // 0x142313e16: sub r8, rdx
    r8 = t280;

    // 0x142313e1d: sub rsi, rdx
    rsi = t281;

    // 0x142313e20: add rdx, r8
    rdx = v18426;

    // 0x142313e23: sub rsi, r8
    rsi = v18446;

    // 0x142313e2a: add rsi, rdx
    rsi = v18454;

    // 0x142313e34: or r15, r11
    r15 = v18080;

    // 0x142313e37: or r15, rax
    r15 = v18376;

    // 0x142313e3a: mov rax, qword ptr [rbp - 0xf0]
    rax = v16389;

    // 0x142313e41: mov rcx, qword ptr [rbp - 0x60]
    rcx = v16350;

    // 0x142313e45: sub rcx, rax
    rcx = v18509;

    // 0x142313e4c: add r15, rax
    r15 = v18507;

    // 0x142313e60: mov rdx, qword ptr [rbp - 0x70]
    rdx = v16376;

    // 0x142313e64: imul rax, rdx
    rax = t282;

    // 0x142313e68: mov rdi, qword ptr [rbp - 8]
    rdi = v18115;

    // 0x142313e6c: add rax, rdi
    rax = t283;

    // 0x142313e6f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v17594;

    // 0x142313e73: sub rax, rsi
    rax = t284;

    // 0x142313e76: sub rax, r12
    rax = t285;

    // 0x142313e87: imul rcx, rdx
    rcx = t286;

    // 0x142313e8b: add rcx, rdi
    rcx = t287;

    // 0x142313e8e: sub rcx, rsi
    rcx = t288;

    // 0x142313e91: sub rcx, r12
    rcx = t289;

    // 0x142313e94: sub rcx, rax
    rcx = v18604;

    // 0x142313e9e: add rsi, r12
    rsi = t290;

    // 0x142313ea1: add rsi, rax
    rsi = v18632;

    // 0x142313eae: add rax, rsi
    rax = t291;

    // 0x142313eb1: add rax, rcx
    rax = v18650;

    // 0x142313ebb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v16529;

    // 0x142313ed0: add rax, qword ptr [rbp - 0x88]
    rax = v18689;

    // 0x142313ede: add r9, r14
    r9 = v18333;

    // 0x142313ee1: add r9, qword ptr [rbp - 0x20]
    r9 = v18716;

    // 0x142313ee5: add r9, qword ptr [rbp - 0x50]
    r9 = v18724;

    // 0x142313ee9: add r9, qword ptr [rbp - 0xa0]
    r9 = v18732;

    // 0x142313ef0: add r9, qword ptr [rbp - 0x98]
    r9 = v18740;

    // 0x142313ef7: add r9, qword ptr [rbp - 0x90]
    r9 = v18748;

    // 0x142313f0f: mov r12, rbx
    r12 = v18054;

    // 0x142313f19: pop rbp
    rbp = v13600;

    // 0x1403928d8: mov rsp, r12
    rsp = v18782;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v18046;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v18252;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v18283;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v18314;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v18407;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v18474;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v18523;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v18658;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403928e8: ret
    rsp = 0x7fff001ff0c0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t292;
    *(uint8_t*)0x7fff001fee4e = t293;
    *(uint8_t*)0x7fff001fee4d = t294;
    *(uint8_t*)0x7fff001fee4c = t295;
    *(uint8_t*)0x7fff001fee4b = t296;
    *(uint8_t*)0x7fff001fee4a = t297;
    *(uint8_t*)0x7fff001fee49 = t298;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t299;
    *(uint8_t*)0x7fff001fee76 = t300;
    *(uint8_t*)0x7fff001fee75 = t301;
    *(uint8_t*)0x7fff001fee74 = t302;
    *(uint8_t*)0x7fff001fee73 = t303;
    *(uint8_t*)0x7fff001fee72 = t304;
    *(uint8_t*)0x7fff001fee71 = t305;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t306;
    *(uint8_t*)0x7fff001fee96 = t307;
    *(uint8_t*)0x7fff001fee95 = t308;
    *(uint8_t*)0x7fff001fee94 = t309;
    *(uint8_t*)0x7fff001fee93 = t310;
    *(uint8_t*)0x7fff001fee92 = t311;
    *(uint8_t*)0x7fff001fee91 = t312;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t313;
    *(uint8_t*)0x7fff001feece = t314;
    *(uint8_t*)0x7fff001feecd = t315;
    *(uint8_t*)0x7fff001feecc = t316;
    *(uint8_t*)0x7fff001feecb = t317;
    *(uint8_t*)0x7fff001feeca = t318;
    *(uint8_t*)0x7fff001feec9 = t319;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t320;
    *(uint8_t*)0x7fff001fee26 = t321;
    *(uint8_t*)0x7fff001fee25 = t322;
    *(uint8_t*)0x7fff001fee24 = t323;
    *(uint8_t*)0x7fff001fee23 = t324;
    *(uint8_t*)0x7fff001fee22 = t325;
    *(uint8_t*)0x7fff001fee21 = t326;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t327;
    *(uint8_t*)0x7fff001fef2e = t328;
    *(uint8_t*)0x7fff001fef2d = t329;
    *(uint8_t*)0x7fff001fef2c = t330;
    *(uint8_t*)0x7fff001fef2b = t331;
    *(uint8_t*)0x7fff001fef2a = t332;
    *(uint8_t*)0x7fff001fef29 = t333;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t334;
    *(uint8_t*)0x7fff001fef3e = t335;
    *(uint8_t*)0x7fff001fef3d = t336;
    *(uint8_t*)0x7fff001fef3c = t337;
    *(uint8_t*)0x7fff001fef3b = t338;
    *(uint8_t*)0x7fff001fef3a = t339;
    *(uint8_t*)0x7fff001fef39 = t340;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t341;
    *(uint8_t*)0x7fff001fef46 = t342;
    *(uint8_t*)0x7fff001fef45 = t343;
    *(uint8_t*)0x7fff001fef44 = t344;
    *(uint8_t*)0x7fff001fef43 = t345;
    *(uint8_t*)0x7fff001fef42 = t346;
    *(uint8_t*)0x7fff001fef41 = t347;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t348;
    *(uint8_t*)0x7fff001fef66 = t349;
    *(uint8_t*)0x7fff001fef65 = t350;
    *(uint8_t*)0x7fff001fef64 = t351;
    *(uint8_t*)0x7fff001fef63 = t352;
    *(uint8_t*)0x7fff001fef62 = t353;
    *(uint8_t*)0x7fff001fef61 = t354;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t355;
    *(uint8_t*)0x7fff001fef96 = t356;
    *(uint8_t*)0x7fff001fef95 = t357;
    *(uint8_t*)0x7fff001fef94 = t358;
    *(uint8_t*)0x7fff001fef93 = t359;
    *(uint8_t*)0x7fff001fef92 = t360;
    *(uint8_t*)0x7fff001fef91 = t361;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t362;
    *(uint8_t*)0x7fff001fef9e = t363;
    *(uint8_t*)0x7fff001fef9d = t364;
    *(uint8_t*)0x7fff001fef9c = t365;
    *(uint8_t*)0x7fff001fef9b = t366;
    *(uint8_t*)0x7fff001fef9a = t367;
    *(uint8_t*)0x7fff001fef99 = t368;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t369;
    *(uint8_t*)0x7fff001fefb6 = t370;
    *(uint8_t*)0x7fff001fefb5 = t371;
    *(uint8_t*)0x7fff001fefb4 = t372;
    *(uint8_t*)0x7fff001fefb3 = t373;
    *(uint8_t*)0x7fff001fefb2 = t374;
    *(uint8_t*)0x7fff001fefb1 = t375;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1404523e2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416edf2c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416edf3d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140732f12: push rbp
    *(uint8_t*)0x7fff001fee37 = t348;
    *(uint8_t*)0x7fff001fee36 = t349;
    *(uint8_t*)0x7fff001fee35 = t350;
    *(uint8_t*)0x7fff001fee34 = t351;
    *(uint8_t*)0x7fff001fee33 = t352;
    *(uint8_t*)0x7fff001fee32 = t353;
    *(uint8_t*)0x7fff001fee31 = t354;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140732f69: cmp r10, rax
    *(bytes<0>*)<sym> = 0x57de6d5d2f9f9239;

    // 0x140732f7c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x57de6d5d2f9f923a;

    // 0x140732f83: mov dword ptr [rbp - 0x24], esi
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x140732f92: cmp r10, rax
    *(bytes<0>*)<sym> = 0xadc0dbbcbd4eaf5a;

    // 0x140732f99: mov dword ptr [rbp - 0x1c], edi
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140732fa6: cmp r10, rax
    *(bytes<0>*)<sym> = 0xadc0dbbcbd4eaf59;

    // 0x140732fb9: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x140732fc3: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2951;

    // 0x140732fd4: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x140732ff2: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3020;

    // 0x140732ffe: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x14073301a: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14073306c: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v3171;

    // 0x140733080: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3191;

    // 0x1407330d0: cmp r12, r13
    *(bytes<0>*)<sym> = v3099;

    // 0x1407330f7: cmp r11, r13
    *(bytes<0>*)<sym> = v3219;

    // 0x140733112: cmp rdi, r15
    *(bytes<0>*)<sym> = v3235;

    // 0x140733125: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140733139: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v3472;

    // 0x140733268: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa2de88fa9c17764c;

    // 0x140733284: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfa7908dfe15a0b75;

    // 0x140733298: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfa7908dfe15a0b76;

    // 0x140733303: mov dword ptr [rbp - 0x7c], r13d
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x140733309: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4011;

    // 0x140733334: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbe52bc299020c775;

    // 0x14073333c: mov dword ptr [rbp - 0x84], ecx
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x14073337d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5473f00a7f09f5b1;

    // 0x140733386: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1407333bb: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v4214;

    // 0x1407333c6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t376;
    *(uint8_t*)0x7fff001fedee = t377;
    *(uint8_t*)0x7fff001feded = t378;
    *(uint8_t*)0x7fff001fedec = t379;
    *(uint8_t*)0x7fff001fedeb = t380;
    *(uint8_t*)0x7fff001fedea = t381;
    *(uint8_t*)0x7fff001fede9 = t382;
    *(uint64_t*)0x7fff001fede8 = v4227;

    // 0x1407333ce: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t383;
    *(uint8_t*)0x7fff001fed56 = t384;
    *(uint8_t*)0x7fff001fed55 = t385;
    *(uint8_t*)0x7fff001fed54 = t386;
    *(uint8_t*)0x7fff001fed53 = t387;
    *(uint8_t*)0x7fff001fed52 = t388;
    *(uint8_t*)0x7fff001fed51 = t389;
    *(uint64_t*)0x7fff001fed50 = v4240;

    // 0x1407333dc: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v4253;

    // 0x1407333ea: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t390;
    *(uint8_t*)0x7fff001fedde = t391;
    *(uint8_t*)0x7fff001feddd = t392;
    *(uint8_t*)0x7fff001feddc = t393;
    *(uint8_t*)0x7fff001feddb = t394;
    *(uint8_t*)0x7fff001fedda = t395;
    *(uint8_t*)0x7fff001fedd9 = t396;
    *(uint64_t*)0x7fff001fedd8 = v4266;

    // 0x1407333f5: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t397;
    *(uint8_t*)0x7fff001fed26 = t398;
    *(uint8_t*)0x7fff001fed25 = t399;
    *(uint8_t*)0x7fff001fed24 = t400;
    *(uint8_t*)0x7fff001fed23 = t401;
    *(uint8_t*)0x7fff001fed22 = t402;
    *(uint8_t*)0x7fff001fed21 = t403;
    *(uint64_t*)0x7fff001fed20 = v4279;

    // 0x140733403: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t404;
    *(uint8_t*)0x7fff001fed5e = t405;
    *(uint8_t*)0x7fff001fed5d = t406;
    *(uint8_t*)0x7fff001fed5c = t407;
    *(uint8_t*)0x7fff001fed5b = t408;
    *(uint8_t*)0x7fff001fed5a = t409;
    *(uint8_t*)0x7fff001fed59 = t410;
    *(uint64_t*)0x7fff001fed58 = v4292;

    // 0x140733411: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t411;
    *(uint8_t*)0x7fff001fed9e = t412;
    *(uint8_t*)0x7fff001fed9d = t413;
    *(uint8_t*)0x7fff001fed9c = t414;
    *(uint8_t*)0x7fff001fed9b = t415;
    *(uint8_t*)0x7fff001fed9a = t416;
    *(uint8_t*)0x7fff001fed99 = t417;
    *(uint64_t*)0x7fff001fed98 = v4305;

    // 0x14073341f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t418;
    *(uint8_t*)0x7fff001fed16 = t419;
    *(uint8_t*)0x7fff001fed15 = t420;
    *(uint8_t*)0x7fff001fed14 = t421;
    *(uint8_t*)0x7fff001fed13 = t422;
    *(uint8_t*)0x7fff001fed12 = t423;
    *(uint8_t*)0x7fff001fed11 = t424;
    *(uint64_t*)0x7fff001fed10 = v4318;

    // 0x140733438: mov qword ptr [rcx + r10], rdi
    *(uint64_t*)0x7fff001fecf8 = v4333;

    // 0x140733457: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd0315d7a83b3b524;

    // 0x14073345f: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140733525: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v4403;

    // 0x140733558: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140733565: mov dword ptr [rbp - 0x78], ebx
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x140733594: mov qword ptr [rbp - 0x128], r8
    *(uint64_t*)0x7fff001fed08 = v4761;

    // 0x14073359f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4779;

    // 0x140733621: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4931;

    // 0x140733629: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4949;

    // 0x140733635: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4968;

    // 0x140733662: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t425;
    *(uint8_t*)0x7fff001fed2e = t426;
    *(uint8_t*)0x7fff001fed2d = t427;
    *(uint8_t*)0x7fff001fed2c = t428;
    *(uint8_t*)0x7fff001fed2b = t429;
    *(uint8_t*)0x7fff001fed2a = t430;
    *(uint8_t*)0x7fff001fed29 = t431;
    *(uint64_t*)0x7fff001fed28 = v5024;

    // 0x14073366c: mov ebx, eax
    *(bytes<0>*)<sym> = t432;

    // 0x14073366e: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbc = t433;
    *(uint32_t*)0x7fff001fedbc = t432;

    // 0x1407336b6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t434;
    *(uint8_t*)0x7fff001fed46 = t435;
    *(uint8_t*)0x7fff001fed45 = t436;
    *(uint8_t*)0x7fff001fed44 = t437;
    *(uint8_t*)0x7fff001fed43 = t438;
    *(uint8_t*)0x7fff001fed42 = t439;
    *(uint8_t*)0x7fff001fed41 = t440;
    *(uint64_t*)0x7fff001fed40 = v5132;

    // 0x1407336c0: mov ebx, eax
    *(bytes<0>*)<sym> = t441;

    // 0x1407336c2: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = t441;

    // 0x1407336ff: mov qword ptr [rcx + r13], rdi
    *(uint64_t*)0x7fff001fecf8 = v5204;

    // 0x14073371a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t442;
    *(uint8_t*)0x7fff001fed4e = t443;
    *(uint8_t*)0x7fff001fed4d = t444;
    *(uint8_t*)0x7fff001fed4c = t445;
    *(uint8_t*)0x7fff001fed4b = t446;
    *(uint8_t*)0x7fff001fed4a = t447;
    *(uint8_t*)0x7fff001fed49 = t448;
    *(uint64_t*)0x7fff001fed48 = v5239;

    // 0x140733729: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc4 = t449;
    *(uint32_t*)0x7fff001fedc4 = t450;

    // 0x14073372e: and eax, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x140733735: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5278;

    // 0x140733765: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t452;
    *(uint8_t*)0x7fff001fed36 = t453;
    *(uint8_t*)0x7fff001fed35 = t454;
    *(uint8_t*)0x7fff001fed34 = t455;
    *(uint8_t*)0x7fff001fed33 = t456;
    *(uint8_t*)0x7fff001fed32 = t457;
    *(uint8_t*)0x7fff001fed31 = t458;
    *(uint64_t*)0x7fff001fed30 = v5347;

    // 0x140733772: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v4986;

    // 0x140733817: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5560;

    // 0x140733832: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5b40085ac6791b68;

    // 0x140733877: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe6b0786af3264c45;

    // 0x1407338b3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6841dd218631fa49;

    // 0x140733937: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5919;

    // 0x1407339e7: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t459;
    *(uint8_t*)0x7fff001fedee = t460;
    *(uint8_t*)0x7fff001feded = t461;
    *(uint8_t*)0x7fff001fedec = t462;
    *(uint8_t*)0x7fff001fedeb = t463;
    *(uint8_t*)0x7fff001fedea = t464;
    *(uint8_t*)0x7fff001fede9 = t465;
    *(uint64_t*)0x7fff001fede8 = v6098;

    // 0x140733a24: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v6096;

    // 0x140733a95: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v6081;

    // 0x140733a9f: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v6325;

    // 0x140733afe: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t466;
    *(uint8_t*)0x7fff001fedde = t467;
    *(uint8_t*)0x7fff001feddd = t468;
    *(uint8_t*)0x7fff001feddc = t469;
    *(uint8_t*)0x7fff001feddb = t470;
    *(uint8_t*)0x7fff001fedda = t471;
    *(uint8_t*)0x7fff001fedd9 = t472;
    *(uint64_t*)0x7fff001fedd8 = v6438;

    // 0x140733d13: mov qword ptr [r11], r13
    *(uint64_t*)0x7fff001fee40 = v7012;

    // 0x140733d1a: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
    *(uint64_t*)0x7fff001fee48 = v7025;

    // 0x140733d1e: mov qword ptr [r11 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t480;
    *(uint8_t*)0x7fff001fee76 = t481;
    *(uint8_t*)0x7fff001fee75 = t482;
    *(uint8_t*)0x7fff001fee74 = t483;
    *(uint8_t*)0x7fff001fee73 = t484;
    *(uint8_t*)0x7fff001fee72 = t485;
    *(uint8_t*)0x7fff001fee71 = t486;
    *(uint64_t*)0x7fff001fee70 = v6200;

    // 0x140733d26: mov qword ptr [r11 + 0xa8], r8
    *(uint64_t*)0x7fff001feee8 = v7049;

    // 0x140733d31: mov qword ptr [r11 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t487;
    *(uint8_t*)0x7fff001fef2e = t488;
    *(uint8_t*)0x7fff001fef2d = t489;
    *(uint8_t*)0x7fff001fef2c = t490;
    *(uint8_t*)0x7fff001fef2b = t491;
    *(uint8_t*)0x7fff001fef2a = t492;
    *(uint8_t*)0x7fff001fef29 = t493;
    *(uint64_t*)0x7fff001fef28 = v7062;

    // 0x140733d38: mov qword ptr [r11 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6614;

    // 0x140733d3f: mov qword ptr [r11 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t494;
    *(uint8_t*)0x7fff001fef46 = t495;
    *(uint8_t*)0x7fff001fef45 = t496;
    *(uint8_t*)0x7fff001fef44 = t497;
    *(uint8_t*)0x7fff001fef43 = t498;
    *(uint8_t*)0x7fff001fef42 = t499;
    *(uint8_t*)0x7fff001fef41 = t500;
    *(uint64_t*)0x7fff001fef40 = v6910;

    // 0x140733d46: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t501;
    *(uint8_t*)0x7fff001fef9e = t502;
    *(uint8_t*)0x7fff001fef9d = t503;
    *(uint8_t*)0x7fff001fef9c = t504;
    *(uint8_t*)0x7fff001fef9b = t505;
    *(uint8_t*)0x7fff001fef9a = t506;
    *(uint8_t*)0x7fff001fef99 = t507;
    *(uint64_t*)0x7fff001fef98 = v6961;

    // 0x140733d55: movzx eax, al
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x140733d64: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t510;
    *(uint8_t*)0x7fff001fefb6 = t511;
    *(uint8_t*)0x7fff001fefb5 = t512;
    *(uint8_t*)0x7fff001fefb4 = t513;
    *(uint8_t*)0x7fff001fefb3 = t514;
    *(uint8_t*)0x7fff001fefb2 = t515;
    *(uint8_t*)0x7fff001fefb1 = t516;
    *(uint64_t*)0x7fff001fefb0 = v7139;

    // 0x140733d89: mov eax, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t450;

    // 0x140733d8f: mov r10d, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t432;

    // 0x140733d93: and r10d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t517;

    // 0x140733de8: mov edi, eax
    *(bytes<0>*)<sym> = t518;

    // 0x140733dec: add edi, edx
    *(bytes<0>*)<sym> = t519;

    // 0x140733e0f: mov dword ptr [r11 + 0x198], edx
    *(uint32_t*)0x7fff001fefd8 = 0x77239018;

    // 0x140733e3d: sub eax, esi
    *(bytes<0>*)<sym> = t520;

    // 0x140733e3f: add eax, edx
    *(bytes<0>*)<sym> = t521;

    // 0x140733e59: mov dword ptr [r11 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0xa30d88cf;

    // 0x140733eaa: mov dword ptr [r11 + 0x1a0], edx
    *(uint32_t*)0x7fff001fefe0 = 0xb3f9607e;

    // 0x140733ed3: mov dword ptr [r11 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x13bd12f1;

    // 0x140733eeb: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7668;

    // 0x141f7caaf: push rbp
    *(uint8_t*)0x7fff001fee37 = t522;
    *(uint8_t*)0x7fff001fee36 = t523;
    *(uint8_t*)0x7fff001fee35 = t524;
    *(uint8_t*)0x7fff001fee34 = t525;
    *(uint8_t*)0x7fff001fee33 = t526;
    *(uint8_t*)0x7fff001fee32 = t527;
    *(uint8_t*)0x7fff001fee31 = t528;
    *(uint64_t*)0x7fff001fee30 = v7881;

    // 0x141f7cac2: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v7908;

    // 0x141f7cb6d: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v7987;

    // 0x141f7cb96: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v8018;

    // 0x141f7cbae: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v8034;

    // 0x141f7cc0a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7cc1e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8279;

    // 0x141f7cc2f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xce77c6e09941c0cd;

    // 0x141f7cc36: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8320;

    // 0x141f7cc49: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xce77c6e09941c0ce;

    // 0x141f7cc5f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeb6800e703e81a1a;

    // 0x141f7cc70: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeb6800e703e81a19;

    // 0x141f7cc99: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8440;

    // 0x141f7cd0d: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v8465;

    // 0x141f7cd43: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xd4;
    *(uint8_t*)0x7fff001fed2e = 0x24;
    *(uint8_t*)0x7fff001fed2d = 0x9f;
    *(uint8_t*)0x7fff001fed2c = 0x4f;
    *(uint8_t*)0x7fff001fed2b = 0x3c;
    *(uint8_t*)0x7fff001fed2a = 0x2e;
    *(uint8_t*)0x7fff001fed29 = 0x56;
    *(uint64_t*)0x7fff001fed28 = v8561;

    // 0x141f7cda6: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x16;
    *(uint8_t*)0x7fff001fed96 = 0x97;
    *(uint8_t*)0x7fff001fed95 = 0x1a;
    *(uint8_t*)0x7fff001fed94 = 0x4a;
    *(uint8_t*)0x7fff001fed93 = 0x2b;
    *(uint8_t*)0x7fff001fed92 = 0xd0;
    *(uint8_t*)0x7fff001fed91 = 0xdf;
    *(uint64_t*)0x7fff001fed90 = v7921;

    // 0x141f7cdb0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8780;

    // 0x141f7cdbd: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v8371;

    // 0x141f7cdc1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8800;

    // 0x141f7ce48: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v8853;

    // 0x141f7ce7b: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8898;

    // 0x141f7ce8f: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9060;

    // 0x141f7ced1: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v8352;

    // 0x141f7cee2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1a2a6c7d5d54f7c;

    // 0x141f7cef6: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9188;

    // 0x141f7cffe: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x77;
    *(uint8_t*)0x7fff001fece2 = 0x23;
    *(uint8_t*)0x7fff001fece1 = 0x90;
    *(uint64_t*)0x7fff001fece0 = v9206;

    // 0x141f7d009: cmp r9b, 6
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7d018: cmp dil, 7
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141f7d020: test dil, dil
    *(bytes<0>*)<sym> = 0x3;

    // 0x141f7d066: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9677;

    // 0x141f7d070: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9697;

    // 0x141f7d07a: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9710;

    // 0x141f7d084: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9728;

    // 0x141f7d092: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9746;

    // 0x141f7d0a0: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9771;

    // 0x141f7d0cb: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t529;
    *(uint8_t*)0x7fff001fecf6 = t530;
    *(uint8_t*)0x7fff001fecf5 = t531;
    *(uint8_t*)0x7fff001fecf4 = t532;
    *(uint8_t*)0x7fff001fecf3 = t533;
    *(uint8_t*)0x7fff001fecf2 = t534;
    *(uint8_t*)0x7fff001fecf1 = t535;
    *(uint64_t*)0x7fff001fecf0 = v9805;

    // 0x141f7d0da: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x13;
    *(uint8_t*)0x7fff001fecc2 = 0xbd;
    *(uint8_t*)0x7fff001fecc1 = 0x12;
    *(uint64_t*)0x7fff001fecc0 = v9820;

    // 0x141f7d0f7: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t536;
    *(uint8_t*)0x7fff001fecce = t537;
    *(uint8_t*)0x7fff001feccd = t538;
    *(uint8_t*)0x7fff001feccc = t539;
    *(uint8_t*)0x7fff001feccb = t540;
    *(uint8_t*)0x7fff001fecca = t541;
    *(uint8_t*)0x7fff001fecc9 = t542;
    *(uint64_t*)0x7fff001fecc8 = v9839;

    // 0x141f7d102: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x7f;
    *(uint8_t*)0x7fff001fed5e = 0x63;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0x2e;
    *(uint8_t*)0x7fff001fed5b = 0xa2;
    *(uint8_t*)0x7fff001fed5a = 0xb3;
    *(uint8_t*)0x7fff001fed59 = 0x54;
    *(uint64_t*)0x7fff001fed58 = v9858;

    // 0x141f7d10e: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t543;
    *(uint8_t*)0x7fff001fed26 = t544;
    *(uint8_t*)0x7fff001fed25 = t545;
    *(uint8_t*)0x7fff001fed24 = t546;
    *(uint8_t*)0x7fff001fed23 = t547;
    *(uint8_t*)0x7fff001fed22 = t548;
    *(uint8_t*)0x7fff001fed21 = t549;
    *(uint64_t*)0x7fff001fed20 = v9871;

    // 0x141f7d11a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t550;
    *(uint8_t*)0x7fff001fed66 = t551;
    *(uint8_t*)0x7fff001fed65 = t552;
    *(uint8_t*)0x7fff001fed64 = t553;
    *(uint8_t*)0x7fff001fed63 = t554;
    *(uint8_t*)0x7fff001fed62 = t555;
    *(uint8_t*)0x7fff001fed61 = t556;
    *(uint64_t*)0x7fff001fed60 = v9884;

    // 0x141f7d126: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t557;
    *(uint8_t*)0x7fff001fed0e = t558;
    *(uint8_t*)0x7fff001fed0d = t559;
    *(uint8_t*)0x7fff001fed0c = t560;
    *(uint8_t*)0x7fff001fed0b = t561;
    *(uint8_t*)0x7fff001fed0a = t562;
    *(uint8_t*)0x7fff001fed09 = t563;
    *(uint64_t*)0x7fff001fed08 = v9897;

    // 0x141f7d135: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t564;
    *(uint8_t*)0x7fff001fed06 = t565;
    *(uint8_t*)0x7fff001fed05 = t566;
    *(uint8_t*)0x7fff001fed04 = t567;
    *(uint8_t*)0x7fff001fed03 = t568;
    *(uint8_t*)0x7fff001fed02 = t569;
    *(uint8_t*)0x7fff001fed01 = t570;
    *(uint64_t*)0x7fff001fed00 = v9910;

    // 0x141f7d14c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t571;
    *(uint8_t*)0x7fff001fecfe = t572;
    *(uint8_t*)0x7fff001fecfd = t573;
    *(uint8_t*)0x7fff001fecfc = t574;
    *(uint8_t*)0x7fff001fecfb = t575;
    *(uint8_t*)0x7fff001fecfa = t576;
    *(uint8_t*)0x7fff001fecf9 = t577;
    *(uint64_t*)0x7fff001fecf8 = v9925;

    // 0x141f7d15b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t578;
    *(uint8_t*)0x7fff001fecee = t579;
    *(uint8_t*)0x7fff001feced = t580;
    *(uint8_t*)0x7fff001fecec = t581;
    *(uint8_t*)0x7fff001feceb = t582;
    *(uint8_t*)0x7fff001fecea = t583;
    *(uint8_t*)0x7fff001fece9 = t584;
    *(uint64_t*)0x7fff001fece8 = v9938;

    // 0x141f7d16a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t585;
    *(uint8_t*)0x7fff001fed6e = t586;
    *(uint8_t*)0x7fff001fed6d = t587;
    *(uint8_t*)0x7fff001fed6c = t588;
    *(uint8_t*)0x7fff001fed6b = t589;
    *(uint8_t*)0x7fff001fed6a = t590;
    *(uint8_t*)0x7fff001fed69 = t591;
    *(uint64_t*)0x7fff001fed68 = v9951;

    // 0x141f7d179: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t592;
    *(uint8_t*)0x7fff001fecd6 = t593;
    *(uint8_t*)0x7fff001fecd5 = t594;
    *(uint8_t*)0x7fff001fecd4 = t595;
    *(uint8_t*)0x7fff001fecd3 = t596;
    *(uint8_t*)0x7fff001fecd2 = t597;
    *(uint8_t*)0x7fff001fecd1 = t598;
    *(uint64_t*)0x7fff001fecd0 = v9964;

    // 0x141f7d1a2: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x85;
    *(uint8_t*)0x7fff001fed1e = 0x5c;
    *(uint8_t*)0x7fff001fed1d = 0x90;
    *(uint8_t*)0x7fff001fed1c = 0xe3;
    *(uint8_t*)0x7fff001fed1b = 0xb6;
    *(uint8_t*)0x7fff001fed1a = 0xbd;
    *(uint8_t*)0x7fff001fed19 = 0x90;
    *(uint64_t*)0x7fff001fed18 = v9923;

    // 0x141f7d1b5: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x1ff000;

    // 0x141f7d1cc: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x3fff80;

    // 0x141f7d1d1: cmp edx, 0x78
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x141f7d1f0: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x141f7d269: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v10233;

    // 0x141f7d275: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10260;

    // 0x141f7d2d0: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x141f7d2e7: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x141f7d2f3: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10093;

    // 0x141f7d317: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10462;

    // 0x141f7d328: cmp r14d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x88;

    // 0x141f7d343: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7d359: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v10563;

    // 0x141f7d36e: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v10593;

    // 0x141f7d385: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x141f7d390: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v7871;

    // 0x141f7d3a1: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x141f7d3cd: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v10716;

    // 0x141f7d3de: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v10746;

    // 0x141f7d3eb: cmp ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x98;

    // 0x141f7d402: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7d415: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001ff078 = v10335;

    // 0x141f7d434: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10879;

    // 0x141f7d449: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x141f7d461: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x141f7d487: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11006;

    // 0x141f7d492: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v10612;

    // 0x141f7d49f: cmp r9d, edi
    *(bytes<0>*)<sym> = 0xa8;

    // 0x141f7d4b8: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7d4ec: cmp esi, edi
    *(bytes<0>*)<sym> = 0xb0;

    // 0x141f7d4fc: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f7d5e9: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v11252;

    // 0x141f7d65d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3de55cf343dbdf88;

    // 0x141f7d66c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v11607;

    // 0x141f7d67c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11624;

    // 0x141f7d688: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v11639;

    // 0x141f7d694: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v11654;

    // 0x141f7d69c: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v11667;

    // 0x141f7d6a4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11680;

    // 0x141f7d704: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x7f;
    *(uint8_t*)0x7fff001fedc6 = 0x63;
    *(uint8_t*)0x7fff001fedc5 = 0xe4;
    *(uint8_t*)0x7fff001fedc4 = 0x2e;
    *(uint8_t*)0x7fff001fedc3 = 0xa2;
    *(uint8_t*)0x7fff001fedc2 = 0xb3;
    *(uint8_t*)0x7fff001fedc1 = 0x54;
    *(uint64_t*)0x7fff001fedc0 = v11782;

    // 0x141f7d76d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x3;
    *(uint8_t*)0x7fff001fedce = 0x67;
    *(uint8_t*)0x7fff001fedcd = 0x36;
    *(uint8_t*)0x7fff001fedcc = 0x84;
    *(uint8_t*)0x7fff001fedcb = 0xf6;
    *(uint8_t*)0x7fff001fedca = 0x7e;
    *(uint8_t*)0x7fff001fedc9 = 0x7a;
    *(uint64_t*)0x7fff001fedc8 = v11895;

    // 0x141f7d849: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x97;
    *(uint8_t*)0x7fff001fedb6 = 0x69;
    *(uint8_t*)0x7fff001fedb5 = 0x6f;
    *(uint8_t*)0x7fff001fedb4 = 0x3b;
    *(uint8_t*)0x7fff001fedb3 = 0x13;
    *(uint8_t*)0x7fff001fedb2 = 0x3c;
    *(uint8_t*)0x7fff001fedb1 = 0x53;
    *(uint64_t*)0x7fff001fedb0 = v12142;

    // 0x141f7d8e7: mov qword ptr [rax], rdx
    *(uint64_t*)0x7fff001fee40 = v12142;

    // 0x141f7d8ea: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t599;
    *(uint8_t*)0x7fff001fee4e = t600;
    *(uint8_t*)0x7fff001fee4d = t601;
    *(uint8_t*)0x7fff001fee4c = t602;
    *(uint8_t*)0x7fff001fee4b = t603;
    *(uint8_t*)0x7fff001fee4a = t604;
    *(uint8_t*)0x7fff001fee49 = t605;
    *(uint64_t*)0x7fff001fee48 = v12296;

    // 0x141f7d8fb: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xad;
    *(uint8_t*)0x7fff001fedbe = 0x6f;
    *(uint8_t*)0x7fff001fedbd = 0xdd;
    *(uint8_t*)0x7fff001fedbc = 0xe3;
    *(uint8_t*)0x7fff001fedbb = 0x52;
    *(uint8_t*)0x7fff001fedba = 0xf1;
    *(uint8_t*)0x7fff001fedb9 = 0xd3;
    *(uint64_t*)0x7fff001fedb8 = v12330;

    // 0x141f7d930: mov qword ptr [rax + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t606;
    *(uint8_t*)0x7fff001fee76 = t607;
    *(uint8_t*)0x7fff001fee75 = t608;
    *(uint8_t*)0x7fff001fee74 = t609;
    *(uint8_t*)0x7fff001fee73 = t610;
    *(uint8_t*)0x7fff001fee72 = t611;
    *(uint8_t*)0x7fff001fee71 = t612;
    *(uint64_t*)0x7fff001fee70 = v12398;

    // 0x141f7d950: mov qword ptr [r13 + 0x48], r10
    *(uint64_t*)0x7fff001fee88 = v12437;

    // 0x141f7d969: mov qword ptr [r13 + 0x50], rcx
    *(uint64_t*)0x7fff001fee90 = v12472;

    // 0x141f7d982: mov qword ptr [r13 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v12507;

    // 0x141f7d9a6: mov qword ptr [r13 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v12536;

    // 0x141f7d9b4: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t613;
    *(uint8_t*)0x7fff001fef2e = t614;
    *(uint8_t*)0x7fff001fef2d = t615;
    *(uint8_t*)0x7fff001fef2c = t616;
    *(uint8_t*)0x7fff001fef2b = t617;
    *(uint8_t*)0x7fff001fef2a = t618;
    *(uint8_t*)0x7fff001fef29 = t619;
    *(uint64_t*)0x7fff001fef28 = v12555;

    // 0x141f7d9e8: mov r14d, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x141f7da7f: mov qword ptr [r13 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t621;
    *(uint8_t*)0x7fff001fef36 = t622;
    *(uint8_t*)0x7fff001fef35 = t623;
    *(uint8_t*)0x7fff001fef34 = t624;
    *(uint8_t*)0x7fff001fef33 = t625;
    *(uint8_t*)0x7fff001fef32 = t626;
    *(uint8_t*)0x7fff001fef31 = t627;
    *(uint64_t*)0x7fff001fef30 = v12797;

    // 0x141f7daf2: mov qword ptr [r13 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t628;
    *(uint8_t*)0x7fff001fef46 = t629;
    *(uint8_t*)0x7fff001fef45 = t630;
    *(uint8_t*)0x7fff001fef44 = t631;
    *(uint8_t*)0x7fff001fef43 = t632;
    *(uint8_t*)0x7fff001fef42 = t633;
    *(uint8_t*)0x7fff001fef41 = t634;
    *(uint64_t*)0x7fff001fef40 = v12925;

    // 0x141f7db15: mov qword ptr [r13 + 0x120], rdx
    *(uint64_t*)0x7fff001fef60 = v12962;

    // 0x141f7db76: mov qword ptr [r13 + 0x150], rdx
    *(uint64_t*)0x7fff001fef90 = v13094;

    // 0x141f7db92: mov qword ptr [r13 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v13129;

    // 0x141f7dbb6: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t635;
    *(uint8_t*)0x7fff001fefb6 = t636;
    *(uint8_t*)0x7fff001fefb5 = t637;
    *(uint8_t*)0x7fff001fefb4 = t638;
    *(uint8_t*)0x7fff001fefb3 = t639;
    *(uint8_t*)0x7fff001fefb2 = t640;
    *(uint8_t*)0x7fff001fefb1 = t641;
    *(uint64_t*)0x7fff001fefb0 = v13158;

    // 0x141f7dc21: mov qword ptr [r13 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v13297;

    // 0x141f7dc53: mov qword ptr [r13 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v13352;

    // 0x141f7dc8a: mov qword ptr [r13 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v13383;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v13604;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t642;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v2644;
    *(uint8_t*)0x7fff001ff076 = v2645;
    *(uint8_t*)0x7fff001ff075 = v2646;
    *(uint8_t*)0x7fff001ff074 = v2647;
    *(uint8_t*)0x7fff001ff073 = v2648;
    *(uint8_t*)0x7fff001ff072 = v2649;
    *(uint8_t*)0x7fff001ff071 = v2650;
    *(uint8_t*)0x7fff001ff070 = v2651;
    *(uint8_t*)0x7fff001ff06f = v13167;
    *(uint8_t*)0x7fff001ff06e = v13168;
    *(uint8_t*)0x7fff001ff06d = v13169;
    *(uint8_t*)0x7fff001ff06c = v13170;
    *(uint8_t*)0x7fff001ff06b = v13171;
    *(uint8_t*)0x7fff001ff06a = v13172;
    *(uint8_t*)0x7fff001ff069 = v13173;
    *(uint128_t*)0x7fff001ff068 = v13690;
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
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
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
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t643;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2494;
    *(uint8_t*)0x7fff001ff006 = v2495;
    *(uint8_t*)0x7fff001ff005 = v2496;
    *(uint8_t*)0x7fff001ff004 = v2497;
    *(uint8_t*)0x7fff001ff003 = v2498;
    *(uint8_t*)0x7fff001ff002 = v2499;
    *(uint8_t*)0x7fff001ff001 = v2500;
    *(uint8_t*)0x7fff001ff000 = v2501;
    *(uint8_t*)0x7fff001fefff = v12934;
    *(uint8_t*)0x7fff001feffe = v12935;
    *(uint8_t*)0x7fff001feffd = v12936;
    *(uint8_t*)0x7fff001feffc = v12937;
    *(uint8_t*)0x7fff001feffb = v12938;
    *(uint8_t*)0x7fff001feffa = v12939;
    *(uint8_t*)0x7fff001feff9 = v12940;
    *(uint128_t*)0x7fff001feff8 = v13901;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t644;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2472;
    *(uint8_t*)0x7fff001feff6 = v2473;
    *(uint8_t*)0x7fff001feff5 = v2474;
    *(uint8_t*)0x7fff001feff4 = v2475;
    *(uint8_t*)0x7fff001feff3 = v2476;
    *(uint8_t*)0x7fff001feff2 = v2477;
    *(uint8_t*)0x7fff001feff1 = v2478;
    *(uint8_t*)0x7fff001feff0 = v2479;
    *(uint8_t*)0x7fff001fefef = v12806;
    *(uint8_t*)0x7fff001fefee = v12807;
    *(uint8_t*)0x7fff001fefed = v12808;
    *(uint8_t*)0x7fff001fefec = v12809;
    *(uint8_t*)0x7fff001fefeb = v12810;
    *(uint8_t*)0x7fff001fefea = v12811;
    *(uint8_t*)0x7fff001fefe9 = v12812;
    *(uint128_t*)0x7fff001fefe8 = v13932;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t645;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v12558;
    *(uint8_t*)0x7fff001fefe6 = v12559;
    *(uint8_t*)0x7fff001fefe5 = v12560;
    *(uint8_t*)0x7fff001fefe4 = v12561;
    *(uint8_t*)0x7fff001fefe3 = v12562;
    *(uint8_t*)0x7fff001fefe2 = v12563;
    *(uint8_t*)0x7fff001fefe1 = v12564;
    *(uint8_t*)0x7fff001fefdf = v2431;
    *(uint8_t*)0x7fff001fefde = v2432;
    *(uint8_t*)0x7fff001fefdd = v2433;
    *(uint8_t*)0x7fff001fefdc = v2434;
    *(uint8_t*)0x7fff001fefdb = v2435;
    *(uint8_t*)0x7fff001fefda = v2436;
    *(uint8_t*)0x7fff001fefd9 = v2437;
    *(uint128_t*)0x7fff001fefd8 = v13963;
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
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x3d;
    *(uint128_t*)0x7fff001fefb8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x7f;
    *(uint8_t*)0x7fff001fefa4 = 0xff;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x1f;
    *(uint8_t*)0x7fff001fefa1 = 0xf0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x2;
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
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t646;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2143;
    *(uint8_t*)0x7fff001fef36 = v2144;
    *(uint8_t*)0x7fff001fef35 = v2145;
    *(uint8_t*)0x7fff001fef34 = v2146;
    *(uint8_t*)0x7fff001fef33 = v2147;
    *(uint8_t*)0x7fff001fef32 = v2148;
    *(uint8_t*)0x7fff001fef31 = v2149;
    *(uint8_t*)0x7fff001fef2f = v12409;
    *(uint8_t*)0x7fff001fef2e = v12410;
    *(uint8_t*)0x7fff001fef2d = v12411;
    *(uint8_t*)0x7fff001fef2c = v12412;
    *(uint8_t*)0x7fff001fef2b = v12413;
    *(uint8_t*)0x7fff001fef2a = v12414;
    *(uint8_t*)0x7fff001fef29 = v12415;
    *(uint128_t*)0x7fff001fef28 = v14294;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t647;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v12318;
    *(uint8_t*)0x7fff001fef06 = v12319;
    *(uint8_t*)0x7fff001fef05 = v12320;
    *(uint8_t*)0x7fff001fef04 = v12321;
    *(uint8_t*)0x7fff001fef03 = v12322;
    *(uint8_t*)0x7fff001fef02 = v12323;
    *(uint8_t*)0x7fff001fef01 = v12324;
    *(uint8_t*)0x7fff001feeff = v12307;
    *(uint8_t*)0x7fff001feefe = v12308;
    *(uint8_t*)0x7fff001feefd = v12309;
    *(uint8_t*)0x7fff001feefc = v12310;
    *(uint8_t*)0x7fff001feefb = v12311;
    *(uint8_t*)0x7fff001feefa = v12312;
    *(uint8_t*)0x7fff001feef9 = v12313;
    *(uint128_t*)0x7fff001feef8 = v14385;

    // 0x14190068c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feef8 = v14440;

    // 0x14190069d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff09f = 0x31;
    *(uint8_t*)0x7fff001ff09e = 0x3c;
    *(uint8_t*)0x7fff001ff09d = 0xe6;
    *(uint8_t*)0x7fff001ff09c = 0x1c;
    *(uint8_t*)0x7fff001ff09b = 0x4c;
    *(uint8_t*)0x7fff001ff09a = 0x44;
    *(uint8_t*)0x7fff001ff099 = 0x6d;
    *(uint64_t*)0x7fff001ff098 = v14461;

    // 0x14231319e: push rbp
    *(uint8_t*)0x7fff001feee7 = t648;
    *(uint8_t*)0x7fff001feee6 = t649;
    *(uint8_t*)0x7fff001feee5 = t650;
    *(uint8_t*)0x7fff001feee4 = t651;
    *(uint8_t*)0x7fff001feee3 = t652;
    *(uint8_t*)0x7fff001feee2 = t653;
    *(uint8_t*)0x7fff001feee1 = t654;
    *(uint64_t*)0x7fff001feee0 = v13600;

    // 0x1423131c3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf7f0ed84fcdf50ad;

    // 0x1423131d6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf7f0ed84fcdf50ae;

    // 0x1423131dd: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001feeb8 = v14557;

    // 0x1423131ee: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001feec0 = v14524;

    // 0x14231321f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x69c57d888914e78a;

    // 0x142313226: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001feed0 = v14647;

    // 0x142313232: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fede7 = v13944;
    *(uint8_t*)0x7fff001fede6 = v13945;
    *(uint8_t*)0x7fff001fede5 = v13946;
    *(uint8_t*)0x7fff001fede4 = v13947;
    *(uint8_t*)0x7fff001fede3 = v13948;
    *(uint8_t*)0x7fff001fede2 = v13949;
    *(uint8_t*)0x7fff001fede1 = v13950;
    *(uint64_t*)0x7fff001fede0 = v14660;

    // 0x142313260: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001feeb0 = v14712;

    // 0x142313270: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5983b893e4a3f3ba;

    // 0x142313277: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001feec8 = v14748;

    // 0x14231329f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fee98 = v14796;

    // 0x1423132d2: add r8d, edx
    *(bytes<0>*)<sym> = t655;

    // 0x1423132eb: adc edx, r8d
    *(bytes<0>*)<sym> = t656;

    // 0x1423132ee: and edx, 0xf
    *(bytes<0>*)<sym> = t657;

    // 0x1423132f4: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001feedf = t658;
    *(uint8_t*)0x7fff001feede = t659;
    *(uint8_t*)0x7fff001feedd = t660;
    *(uint8_t*)0x7fff001feedc = t661;
    *(uint8_t*)0x7fff001feedb = t662;
    *(uint8_t*)0x7fff001feeda = t663;
    *(uint8_t*)0x7fff001feed9 = t664;
    *(uint64_t*)0x7fff001feed8 = v14882;

    // 0x1423132fd: mov eax, esi
    *(bytes<0>*)<sym> = t665;

    // 0x1423132ff: and eax, ecx
    *(bytes<0>*)<sym> = t666;

    // 0x142313301: add eax, eax
    *(bytes<0>*)<sym> = t667;

    // 0x142313303: lea edx, [rsi + rcx]
    *(bytes<0>*)<sym> = t668;

    // 0x14231330c: and edx, r13d
    *(bytes<0>*)<sym> = t669;

    // 0x14231330f: neg eax
    *(bytes<0>*)<sym> = t670;

    // 0x142313311: lea r10d, [rsi + rax]
    *(bytes<0>*)<sym> = t671;

    // 0x142313315: add r10d, 0xe07bf
    *(bytes<0>*)<sym> = t672;

    // 0x14231331c: and r10d, r13d
    *(bytes<0>*)<sym> = t673;

    // 0x14231332d: and r11d, 0x1c3fe6
    *(bytes<0>*)<sym> = t674;

    // 0x142313336: cmp edx, ecx
    *(bytes<0>*)<sym> = t675;

    // 0x14231333d: cmp r10d, edx
    *(bytes<0>*)<sym> = t676;

    // 0x142313343: mov r8d, ecx
    *(bytes<0>*)<sym> = t677;

    // 0x142313346: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001feea8 = t677;

    // 0x142313349: add eax, ebx
    *(bytes<0>*)<sym> = t678;

    // 0x14231334b: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001feea0 = t679;

    // 0x142313354: lea ecx, [rax + r14]
    *(bytes<0>*)<sym> = t680;

    // 0x14231335a: sub ecx, r11d
    *(bytes<0>*)<sym> = t681;

    // 0x14231335d: sub ecx, r8d
    *(bytes<0>*)<sym> = t682;

    // 0x142313373: shl ecx, 0x16
    *(bytes<0>*)<sym> = t683;

    // 0x142313376: or ecx, r8d
    *(bytes<0>*)<sym> = t684;

    // 0x142313379: and edx, r13d
    *(bytes<0>*)<sym> = t685;

    // 0x14231337c: and edi, r13d
    *(bytes<0>*)<sym> = t686;

    // 0x142313386: and r9d, 0xf116f
    *(bytes<0>*)<sym> = t687;

    // 0x142313390: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t688;

    // 0x142313399: mov eax, r15d
    *(bytes<0>*)<sym> = t689;

    // 0x14231339c: and eax, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x14231339e: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x7f;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1f;
    *(uint8_t*)0x7fff001fee79 = 0xee;
    *(uint64_t*)0x7fff001fee78 = v14417;

    // 0x1423133a5: cmp edx, r14d
    *(bytes<0>*)<sym> = t691;

    // 0x1423133ac: or eax, r12d
    *(bytes<0>*)<sym> = t692;

    // 0x1423133b2: cmp edi, edx
    *(bytes<0>*)<sym> = t693;

    // 0x1423133b8: mov ebx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t677;

    // 0x1423133bb: or r11d, ebx
    *(bytes<0>*)<sym> = t694;

    // 0x1423133be: neg r11d
    *(bytes<0>*)<sym> = t695;

    // 0x1423133c3: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t696;

    // 0x1423133cd: add eax, ecx
    *(bytes<0>*)<sym> = t697;

    // 0x1423133dc: mov r10d, edx
    *(bytes<0>*)<sym> = t698;

    // 0x1423133df: and r10d, ebx
    *(bytes<0>*)<sym> = t699;

    // 0x1423133e2: or r10d, r14d
    *(bytes<0>*)<sym> = t700;

    // 0x1423133ea: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t701;

    // 0x1423133f0: and r11d, r13d
    *(bytes<0>*)<sym> = t702;

    // 0x1423133f3: sub edi, r9d
    *(bytes<0>*)<sym> = t703;

    // 0x1423133f6: sub edi, r10d
    *(bytes<0>*)<sym> = t704;

    // 0x1423133f9: and r13d, edi
    *(bytes<0>*)<sym> = t705;

    // 0x14231340b: lea esi, [rsi + rdi*2]
    *(bytes<0>*)<sym> = t706;

    // 0x14231340e: cmp r11d, ecx
    *(bytes<0>*)<sym> = t707;

    // 0x14231341b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t708;

    // 0x142313430: add r10d, r9d
    *(bytes<0>*)<sym> = t709;

    // 0x142313433: neg r10d
    *(bytes<0>*)<sym> = t710;

    // 0x142313436: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = t711;

    // 0x142313443: cmp r13d, r11d
    *(bytes<0>*)<sym> = t712;

    // 0x142313451: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x1;
    *(uint8_t*)0x7fff001feeab = 0x40;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x3d;
    *(uint64_t*)0x7fff001feea8 = v15485;

    // 0x14231345c: movzx eax, dl
    *(bytes<0>*)<sym> = t713;
    *(bytes<0>*)<sym> = t714;

    // 0x14231348f: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001feea7 = t715;
    *(uint8_t*)0x7fff001feea6 = t716;
    *(uint8_t*)0x7fff001feea5 = t717;
    *(uint8_t*)0x7fff001feea4 = t718;
    *(uint8_t*)0x7fff001feea3 = t719;
    *(uint8_t*)0x7fff001feea2 = t720;
    *(uint8_t*)0x7fff001feea1 = t721;
    *(uint64_t*)0x7fff001feea0 = v15528;

    // 0x14231357e: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15650;

    // 0x1423135f8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x65b158e551f104f4;

    // 0x1423136ff: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fee6f = 0x93;
    *(uint8_t*)0x7fff001fee6e = 0x73;
    *(uint8_t*)0x7fff001fee6d = 0xa;
    *(uint8_t*)0x7fff001fee6c = 0x73;
    *(uint8_t*)0x7fff001fee6b = 0x77;
    *(uint8_t*)0x7fff001fee6a = 0x2f;
    *(uint8_t*)0x7fff001fee69 = 0xb0;
    *(uint64_t*)0x7fff001fee68 = v16285;

    // 0x142313707: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001feedf = t722;
    *(uint8_t*)0x7fff001feede = t723;
    *(uint8_t*)0x7fff001feedd = t724;
    *(uint8_t*)0x7fff001feedc = t725;
    *(uint8_t*)0x7fff001feedb = t726;
    *(uint8_t*)0x7fff001feeda = t727;
    *(uint8_t*)0x7fff001feed9 = t728;
    *(uint64_t*)0x7fff001feed8 = v16298;

    // 0x14231370f: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fee07 = t729;
    *(uint8_t*)0x7fff001fee06 = t730;
    *(uint8_t*)0x7fff001fee05 = t731;
    *(uint8_t*)0x7fff001fee04 = t732;
    *(uint8_t*)0x7fff001fee03 = t733;
    *(uint8_t*)0x7fff001fee02 = t734;
    *(uint8_t*)0x7fff001fee01 = t735;
    *(uint64_t*)0x7fff001fee00 = v16311;

    // 0x14231371a: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v16324;

    // 0x142313725: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fedff = t736;
    *(uint8_t*)0x7fff001fedfe = t737;
    *(uint8_t*)0x7fff001fedfd = t738;
    *(uint8_t*)0x7fff001fedfc = t739;
    *(uint8_t*)0x7fff001fedfb = t740;
    *(uint8_t*)0x7fff001fedfa = t741;
    *(uint8_t*)0x7fff001fedf9 = t742;
    *(uint64_t*)0x7fff001fedf8 = v16337;

    // 0x142313733: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fee87 = t743;
    *(uint8_t*)0x7fff001fee86 = t744;
    *(uint8_t*)0x7fff001fee85 = t745;
    *(uint8_t*)0x7fff001fee84 = t746;
    *(uint8_t*)0x7fff001fee83 = t747;
    *(uint8_t*)0x7fff001fee82 = t748;
    *(uint8_t*)0x7fff001fee81 = t749;
    *(uint64_t*)0x7fff001fee80 = v16350;

    // 0x14231373e: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16363;

    // 0x14231374c: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fee77 = t750;
    *(uint8_t*)0x7fff001fee76 = t751;
    *(uint8_t*)0x7fff001fee75 = t752;
    *(uint8_t*)0x7fff001fee74 = t753;
    *(uint8_t*)0x7fff001fee73 = t754;
    *(uint8_t*)0x7fff001fee72 = t755;
    *(uint8_t*)0x7fff001fee71 = t756;
    *(uint64_t*)0x7fff001fee70 = v16376;

    // 0x142313757: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16389;

    // 0x142313766: mov qword ptr [r14 + rcx], r12
    *(uint8_t*)0x7fff001feddf = t757;
    *(uint8_t*)0x7fff001fedde = t758;
    *(uint8_t*)0x7fff001feddd = t759;
    *(uint8_t*)0x7fff001feddc = t760;
    *(uint8_t*)0x7fff001feddb = t761;
    *(uint8_t*)0x7fff001fedda = t762;
    *(uint8_t*)0x7fff001fedd9 = t763;
    *(uint64_t*)0x7fff001fedd8 = v15636;

    // 0x142313784: cmp r11, rax
    *(bytes<0>*)<sym> = 0x551f6f075d4bc350;

    // 0x142313798: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v16460;

    // 0x1423137c8: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001feeb7 = 0x43;
    *(uint8_t*)0x7fff001feeb6 = 0x68;
    *(uint8_t*)0x7fff001feeb5 = 0x2e;
    *(uint8_t*)0x7fff001feeb4 = 0x9a;
    *(uint8_t*)0x7fff001feeb3 = 0xd2;
    *(uint8_t*)0x7fff001feeb2 = 0x65;
    *(uint8_t*)0x7fff001feeb1 = 0xb5;
    *(uint64_t*)0x7fff001feeb0 = v16529;

    // 0x1423138ae: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fee9f = t764;
    *(uint8_t*)0x7fff001fee9e = t765;
    *(uint8_t*)0x7fff001fee9d = t766;
    *(uint8_t*)0x7fff001fee9c = t767;
    *(uint8_t*)0x7fff001fee9b = t768;
    *(uint8_t*)0x7fff001fee9a = t769;
    *(uint8_t*)0x7fff001fee99 = t770;
    *(uint64_t*)0x7fff001fee98 = v16597;

    // 0x1423138ff: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v16888;

    // 0x14231391a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16916;

    // 0x142313a7e: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17322;

    // 0x142313af9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001feed7 = 0xc1;
    *(uint8_t*)0x7fff001feed6 = 0x6;
    *(uint8_t*)0x7fff001feed5 = 0x7e;
    *(uint8_t*)0x7fff001feed4 = 0x4f;
    *(uint8_t*)0x7fff001feed3 = 0x70;
    *(uint8_t*)0x7fff001feed2 = 0x4d;
    *(uint8_t*)0x7fff001feed1 = 0x5b;
    *(uint64_t*)0x7fff001feed0 = v17492;

    // 0x142313b24: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fee37 = 0xe8;
    *(uint8_t*)0x7fff001fee36 = 0x61;
    *(uint8_t*)0x7fff001fee35 = 0xb4;
    *(uint8_t*)0x7fff001fee34 = 0x6a;
    *(uint8_t*)0x7fff001fee33 = 0xda;
    *(uint8_t*)0x7fff001fee32 = 0x49;
    *(uint8_t*)0x7fff001fee31 = 0xc5;
    *(uint64_t*)0x7fff001fee30 = v17532;

    // 0x142313b3b: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x9a;
    *(uint8_t*)0x7fff001fee2e = 0x5d;
    *(uint8_t*)0x7fff001fee2d = 0x7;
    *(uint8_t*)0x7fff001fee2c = 0xc0;
    *(uint8_t*)0x7fff001fee2b = 0x66;
    *(uint8_t*)0x7fff001fee2a = 0x97;
    *(uint8_t*)0x7fff001fee29 = 0x90;
    *(uint64_t*)0x7fff001fee28 = v17554;

    // 0x142313b4f: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fee3f = 0x8e;
    *(uint8_t*)0x7fff001fee3e = 0xe0;
    *(uint8_t*)0x7fff001fee3d = 0x95;
    *(uint8_t*)0x7fff001fee3c = 0x2c;
    *(uint8_t*)0x7fff001fee3b = 0xb3;
    *(uint8_t*)0x7fff001fee3a = 0x91;
    *(uint8_t*)0x7fff001fee39 = 0x1b;
    *(uint64_t*)0x7fff001fee38 = v17574;

    // 0x142313b63: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001feecf = 0x45;
    *(uint8_t*)0x7fff001feece = 0x12;
    *(uint8_t*)0x7fff001feecd = 0x25;
    *(uint8_t*)0x7fff001feecc = 0x43;
    *(uint8_t*)0x7fff001feecb = 0x18;
    *(uint8_t*)0x7fff001feeca = 0x3e;
    *(uint8_t*)0x7fff001feec9 = 0x7c;
    *(uint64_t*)0x7fff001feec8 = v17594;

    // 0x142313baf: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001feedf = t771;
    *(uint8_t*)0x7fff001feede = t772;
    *(uint8_t*)0x7fff001feedd = t773;
    *(uint8_t*)0x7fff001feedc = t774;
    *(uint8_t*)0x7fff001feedb = t775;
    *(uint8_t*)0x7fff001feeda = t776;
    *(uint8_t*)0x7fff001feed9 = t777;
    *(uint64_t*)0x7fff001feed8 = v17698;

    // 0x142313bf7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v17761;

    // 0x142313c12: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v17796;

    // 0x142313c31: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v17831;

    // 0x142313c53: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v17866;

    // 0x142313c70: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v17906;

    // 0x142313c7e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v17938;

    // 0x142313c89: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v17953;

    // 0x142313cd3: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001feeff = 0xc1;
    *(uint8_t*)0x7fff001feefe = 0x6;
    *(uint8_t*)0x7fff001feefd = 0x7e;
    *(uint8_t*)0x7fff001feefc = 0x4f;
    *(uint8_t*)0x7fff001feefb = 0x70;
    *(uint8_t*)0x7fff001feefa = 0x4d;
    *(uint8_t*)0x7fff001feef9 = 0x5b;
    *(uint64_t*)0x7fff001feef8 = v18056;

    // 0x142313cd6: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fef07 = t778;
    *(uint8_t*)0x7fff001fef06 = t779;
    *(uint8_t*)0x7fff001fef05 = t780;
    *(uint8_t*)0x7fff001fef04 = t781;
    *(uint8_t*)0x7fff001fef03 = t782;
    *(uint8_t*)0x7fff001fef02 = t783;
    *(uint8_t*)0x7fff001fef01 = t784;
    *(uint64_t*)0x7fff001fef00 = v18046;

    // 0x142313d16: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001feedf = 0x15;
    *(uint8_t*)0x7fff001feede = 0x1b;
    *(uint8_t*)0x7fff001feedd = 0x15;
    *(uint8_t*)0x7fff001feedc = 0x67;
    *(uint8_t*)0x7fff001feedb = 0x25;
    *(uint8_t*)0x7fff001feeda = 0x4;
    *(uint8_t*)0x7fff001feed9 = 0x60;
    *(uint64_t*)0x7fff001feed8 = v18115;

    // 0x142313d7d: mov qword ptr [rbx + 0x30], r10
    *(uint8_t*)0x7fff001fef2f = t785;
    *(uint8_t*)0x7fff001fef2e = t786;
    *(uint8_t*)0x7fff001fef2d = t787;
    *(uint8_t*)0x7fff001fef2c = t788;
    *(uint8_t*)0x7fff001fef2b = t789;
    *(uint8_t*)0x7fff001fef2a = t790;
    *(uint8_t*)0x7fff001fef29 = t791;
    *(uint64_t*)0x7fff001fef28 = v18252;

    // 0x142313d9a: mov qword ptr [rbx + 0x48], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v18283;

    // 0x142313dba: mov qword ptr [rbx + 0x50], r10
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v18314;

    // 0x142313e0b: mov qword ptr [rbx + 0xe8], r10
    *(uint8_t*)0x7fff001fefe7 = t792;
    *(uint8_t*)0x7fff001fefe6 = t793;
    *(uint8_t*)0x7fff001fefe5 = t794;
    *(uint8_t*)0x7fff001fefe4 = t795;
    *(uint8_t*)0x7fff001fefe3 = t796;
    *(uint8_t*)0x7fff001fefe2 = t797;
    *(uint8_t*)0x7fff001fefe1 = t798;
    *(uint64_t*)0x7fff001fefe0 = v18407;

    // 0x142313e2d: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fefef = t799;
    *(uint8_t*)0x7fff001fefee = t800;
    *(uint8_t*)0x7fff001fefed = t801;
    *(uint8_t*)0x7fff001fefec = t802;
    *(uint8_t*)0x7fff001fefeb = t803;
    *(uint8_t*)0x7fff001fefea = t804;
    *(uint8_t*)0x7fff001fefe9 = t805;
    *(uint64_t*)0x7fff001fefe8 = v18474;

    // 0x142313e4f: mov qword ptr [rbx + 0x100], r15
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = v18523;

    // 0x142313eb4: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001ff06f = t806;
    *(uint8_t*)0x7fff001ff06e = t807;
    *(uint8_t*)0x7fff001ff06d = t808;
    *(uint8_t*)0x7fff001ff06c = t809;
    *(uint8_t*)0x7fff001ff06b = t810;
    *(uint8_t*)0x7fff001ff06a = t811;
    *(uint8_t*)0x7fff001ff069 = t812;
    *(uint64_t*)0x7fff001ff068 = v18658;

    // 0x142313ed7: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001ff097 = 0x52;
    *(uint8_t*)0x7fff001ff096 = 0x9a;
    *(uint8_t*)0x7fff001ff095 = 0xcb;
    *(uint8_t*)0x7fff001ff094 = 0xb6;
    *(uint8_t*)0x7fff001ff093 = 0x33;
    *(uint8_t*)0x7fff001ff092 = 0x99;
    *(uint8_t*)0x7fff001ff091 = 0x5c;
    *(uint64_t*)0x7fff001ff090 = v18697;

    // 0x1403928db: call 0x14038d18e
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x40;
    *(uint8_t*)0x7fff001feef2 = 0x39;
    *(uint8_t*)0x7fff001feef1 = 0x28;
    *(uint64_t*)0x7fff001feef0 = 0x1403928e0;
```
