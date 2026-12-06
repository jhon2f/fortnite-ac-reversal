# Devirtualized pseudocode — chain bdll_180401518

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180401518` |
| seed | `0x5b10c83200466830` |
| insns_emulated | `4000` |
| expected_insns | `1919` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x181297e33` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3482 |
| raw mem_writes | 3546 |
| stmts after lifting | 7028 |
| constant-only writes before fold | 5085 |
| constant-only writes after fold  | 5085 |
| byte-stores coalesced | 388 |
| stmts killed by DCE | 3680 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x80000007ffffffe9
   rcx = 0x7fffffffffffffff
   rdx = 0x1
   r12 = 0x0
   r13 = 0x3c029e86692dc7bb
   rsp = 0x7fff001feb10
   rip = 0x181297e3a
```

## CSE common sub-expressions

```
    t1 = (v3046 + v3106)
    t2 = (v3486 - v3014)
    t3 = (v3488 - v3479)
    t4 = (v3504 + v3496)
    t5 = (v3479 + v3014)
    t6 = (v3580 - v3014)
    t7 = (v3593 + v3573)
    t8 = (v3601 - v3611)
    t9 = (v3628 + v3620)
   t10 = (v3611 + v3014)
   t11 = (v5560 - v5537)
   t12 = (v5600 - v5616)
   t13 = (v7997 ^ v7993)
   t14 = (v7999 * v7993)
   t15 = (v8010 >> 0x3c)
   t16 = (v8019 >> 0x20)
   t17 = zext<?>(v8032)
   t18 = (v8025 >> (zext<64>(extract<7:0>(v8012)) & 0x3f))
   t19 = (v8035 ^ v8006)
   t20 = (v8051 ^ v8049)
   t21 = (v8053 * v8049)
   t22 = (v8064 >> 0x3c)
   t23 = (v8073 >> 0x20)
   t24 = zext<?>(v8084)
   t25 = (v8077 >> (zext<64>(extract<7:0>(v8066)) & 0x3f))
   t26 = (v8042 * v7993)
   t27 = (v8087 ^ v8060)
   t28 = (v8098 * v8049)
   t29 = (v8105 ^ v8094)
   t30 = (v8118 ^ v8116)
   t31 = (v8120 * v8116)
   t32 = (v8131 >> 0x3c)
   t33 = (v8140 >> 0x20)
   t34 = zext<?>(v8151)
   t35 = (v8144 >> (zext<64>(extract<7:0>(v8133)) & 0x3f))
   t36 = (v8161 ^ v8109)
   t37 = (v8154 ^ v8127)
   t38 = (v8183 * v8116)
   t39 = (v8190 ^ v8094)
   t40 = (v8203 ^ v8201)
   t41 = (v8205 * v8201)
   t42 = (v8216 >> 0x3c)
   t43 = (v8225 >> 0x20)
   t44 = zext<?>(v8236)
   t45 = (v8229 >> (zext<64>(extract<7:0>(v8218)) & 0x3f))
   t46 = (v8246 ^ v8194)
   t47 = (v8239 ^ v8212)
   t48 = (v8266 * v8201)
   t49 = (v8273 ^ v8094)
   t50 = (v8284 ^ v8277)
   t51 = (v8248 | v8170)
   t52 = (v8332 | v8286)
   t53 = concat(0x0, ((v8344 == 1) ? 0x1 : 0x0))
   t54 = (v8350 ^ v8348)
   t55 = (v8352 * v8348)
   t56 = (v8363 >> 0x3c)
   t57 = (v8372 >> 0x28)
   t58 = zext<?>(v8385)
   t59 = (v8378 >> (zext<64>(extract<7:0>(v8365)) & 0x3f))
   t60 = (v7995 ^ v8395)
   t61 = (v8397 * v8395)
   t62 = (v8408 >> 0x3c)
   t63 = (v8417 >> 0x28)
   t64 = zext<?>(v8428)
   t65 = (v8421 >> (zext<64>(extract<7:0>(v8410)) & 0x3f))
   t66 = (v8388 ^ v8359)
   t67 = (v8438 * v8348)
   t68 = (v8431 ^ v8404)
   t69 = (v8449 * v8395)
   t70 = zext<?>(v8481)
   t71 = (v8445 ^ v8456)
   t72 = concat(0x0, ((v8640 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v8644)
   t74 = (v8658 ^ v8654)
   t75 = (v8660 * v8654)
   t76 = (v8671 >> 0x3c)
   t77 = (v8680 >> 0x28)
   t78 = zext<?>(v8693)
   t79 = (v8686 >> (zext<64>(extract<7:0>(v8673)) & 0x3f))
   t80 = (v8696 ^ v8667)
   t81 = (v8732 * v8654)
   t82 = (v8739 ^ v8456)
   t83 = concat(0x0, ((v8765 == 1) ? 0x1 : 0x0))
   t84 = (v8656 ^ v8776)
   t85 = (v8778 * v8776)
   t86 = (v8789 >> 0x3c)
   t87 = (v8798 >> 0x28)
   t88 = zext<?>(v8809)
   t89 = (v8802 >> (zext<64>(extract<7:0>(v8791)) & 0x3f))
   t90 = (v8812 ^ v8785)
   t91 = (v8819 * v8776)
   t92 = concat(extract<63:8>(v8830), (((v8640 == 1) ? 0x1 : 0x0) & ((v8765 == 1) ? 0x1 : 0x0)))
   t93 = concat(extract<63:8>(v8830), 0x0)
   t94 = (v8826 ^ v8456)
   t95 = concat(0x0, ((v8870 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v8880)
   t97 = (v8892 - v8899)
   t98 = (v8909 + v8901)
   t99 = (v8934 ^ v8955)
  t100 = (v8957 * v8955)
  t101 = (v8968 >> 0x3c)
  t102 = concat(extract<63:8>(v8936), 0x28)
  t103 = (v8977 >> 0x28)
  t104 = zext<?>(v8988)
  t105 = (v8981 >> (zext<64>(extract<7:0>(v8970)) & 0x3f))
  t106 = (v8991 ^ v8964)
  t107 = (v8998 * v8955)
  t108 = (v9005 ^ v8456)
  t109 = (v9055 + v9009)
  t110 = -(v9396)
  t111 = (v10081 * v10083)
  t112 = (v10089 * v10083)
  t113 = (v10122 ^ v3001)
  t114 = (v10085 + v10063)
  t115 = (v10091 + v10063)
  t116 = (v10063 + v10124)
  t117 = (v11265 - v11272)
  t118 = (v11443 - v11441)
  t119 = -(v11272)
  t120 = (v11477 + v11433)
  t121 = (v11493 * v11272)
  t122 = (v11580 - v11573)
  t123 = (v11590 + v11582)
  t124 = -(v11675)
  t125 = (v11900 | v8248)
  t126 = (v11902 | v8163)
  t127 = concat(0x0, ((v11921 == 0) ? 0x1 : 0x0))
  t128 = zext<?>(v12034)
  t129 = (v12044 * v12051)
  t130 = (v12061 - v12053)
  t131 = (v12051 - v12053)
  t132 = zext<?>(v12300)
  t133 = zext<?>(v12317)
  t134 = (v12325 * v3204)
  t135 = (v12332 + v10097)
  t136 = zext<?>(v12395)
  t137 = zext<?>(v12398)
  t138 = zext<?>(v12408)
  t139 = (v12525 + v9009)
  t140 = (v13251 - v12889)
  t141 = zext<?>(v15746)
  t142 = zext<?>(v15755)
  t143 = zext<?>(v15758)
  t144 = zext<?>(v15769)
  t145 = zext<?>(v15777)
  t146 = (v15809 >> 0x15)
  t147 = concat(0x0, ((v15830 == 0) ? 0x1 : 0x0))
  t148 = concat(0x0, (((~(v15843) & ~(v15847)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v15851)
  t150 = zext<?>(v15862)
  t151 = zext<?>(v15871)
  t152 = (v15872 << 0x15)
  t153 = (v15778 | v15882)
  t154 = zext<?>(v15896)
  t155 = zext<?>(v15905)
  t156 = zext<?>(v15913)
  t157 = (v15930 >> 0x2a)
  t158 = zext<?>(v15939)
  t159 = concat(0x0, ((v15960 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v15964)
  t161 = zext<?>(v15967)
  t162 = concat(0x0, (((~(v15984) & ~(v15988)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v15992)
  t164 = concat(0x0, ((v16019 == 0) ? 0x1 : 0x0))
  t165 = concat(0x0, ((v16019 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v16025)
  t167 = zext<?>(v16028)
  t168 = zext<?>(v16036)
  t169 = zext<?>(v16044)
  t170 = zext<?>(v16055)
  t171 = zext<?>(v16064)
  t172 = (v16065 << 0x2a)
  t173 = (v15889 & v16082)
  t174 = (v16084 | v16075)
  t175 = concat(0x0, (((v15960 == 1) ? 0x1 : 0x0) & (((~(v15843) & ~(v15847)) == 1) ? 0x1 : 0x0)))
  t176 = concat(0x0, ((((~(v15984) & ~(v15988)) == 1) ? 0x1 : 0x0) | (((v15960 == 1) ? 0x1 : 0x0) & (((~(v15843) & ~(v15847)) == 1) ? 0x1 : 0x0))))
  t177 = zext<?>(v16120)
  t178 = zext<?>(v16131)
  t179 = zext<?>(v16139)
  t180 = (v15744 >> 0x3f)
  t181 = zext<?>(v16174)
  t182 = concat(0x0, ((v16187 == 1) ? 0x1 : 0x0))
  t183 = concat(0x0, (((v16187 == 1) ? 0x1 : 0x0) & ((((~(v15984) & ~(v15988)) == 1) ? 0x1 : 0x0) | (((v15960 == 1) ? 0x1 : 0x0) & (((~(v15843) & ~(v15847)) == 1) ? 0x1 : 0x0)))))
  t184 = concat(0x0, (((~(v16200) & ~(v16204)) == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, (((v16019 == 1) ? 0x1 : 0x0) & ((v15830 == 0) ? 0x1 : 0x0)))
  t186 = concat(0x0, (((v16019 == 0) ? 0x1 : 0x0) | (((v16019 == 1) ? 0x1 : 0x0) & ((v15830 == 0) ? 0x1 : 0x0))))
  t187 = concat(0x0, ((((~(v16200) & ~(v16204)) == 1) ? 0x1 : 0x0) | (((v16187 == 1) ? 0x1 : 0x0) & ((((~(v15984) & ~(v15988)) == 1) ? 0x1 : 0x0) | (((v15960 == 1) ? 0x1 : 0x0) & (((~(v15843) & ~(v15847)) == 1) ? 0x1 : 0x0))))))
  t188 = concat(0x0, ((v16234 == 0) ? 0x1 : 0x0))
  t189 = concat(0x0, ((v16234 == 1) ? 0x1 : 0x0))
  t190 = concat(0x0, (((v16234 == 1) ? 0x1 : 0x0) & (((v16019 == 0) ? 0x1 : 0x0) | (((v16019 == 1) ? 0x1 : 0x0) & ((v15830 == 0) ? 0x1 : 0x0)))))
  t191 = concat(0x0, ((((v16234 == 1) ? 0x1 : 0x0) & (((v16019 == 0) ? 0x1 : 0x0) | (((v16019 == 1) ? 0x1 : 0x0) & ((v15830 == 0) ? 0x1 : 0x0)))) | ((v16234 == 0) ? 0x1 : 0x0)))
  t192 = concat(0x0, (((((v16234 == 1) ? 0x1 : 0x0) & (((v16019 == 0) ? 0x1 : 0x0) | (((v16019 == 1) ? 0x1 : 0x0) & ((v15830 == 0) ? 0x1 : 0x0)))) | ((v16234 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v16167)))
  t193 = concat(0x0, ((((((v16234 == 1) ? 0x1 : 0x0) & (((v16019 == 0) ? 0x1 : 0x0) | (((v16019 == 1) ? 0x1 : 0x0) & ((v15830 == 0) ? 0x1 : 0x0)))) | ((v16234 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v16167)) ^ ((((~(v16200) & ~(v16204)) == 1) ? 0x1 : 0x0) | (((v16187 == 1) ? 0x1 : 0x0) & ((((~(v15984) & ~(v15988)) == 1) ? 0x1 : 0x0) | (((v15960 == 1) ? 0x1 : 0x0) & (((~(v15843) & ~(v15847)) == 1) ? 0x1 : 0x0)))))))
  t194 = zext<?>(v16269)
  t195 = (v16270 << 0x3f)
  t196 = ((extract<0:0>((v16279 >> 0x3f)) == 0) ? v16279 : (v16279 & (v16279 - 0x8000000000000000)))
  t197 = (v16282 | v16272)
  t198 = (v16293 ^ v16291)
  t199 = (v16297 * v16291)
  t200 = (v16308 >> 0x3c)
  t201 = (v16336 >> 0x32)
  t202 = zext<?>(v16347)
  t203 = (v16340 >> (zext<64>(extract<7:0>(v16310)) & 0x3f))
  t204 = (v16359 ^ v16357)
  t205 = (v16361 * v16357)
  t206 = (v16372 >> 0x3c)
  t207 = (v16381 >> 0x32)
  t208 = zext<?>(v16392)
  t209 = (v16385 >> (zext<64>(extract<7:0>(v16374)) & 0x3f))
  t210 = (v16350 ^ v16304)
  t211 = (v16402 * v16291)
  t212 = (v16395 ^ v16368)
  t213 = (v16413 * v16357)
  t214 = (v16409 ^ v16420)
  t215 = concat(0x0, ((v16448 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v16452)
  t217 = (v16464 ^ v16462)
  t218 = (v16466 * v16462)
  t219 = (v16477 >> 0x3c)
  t220 = (v16486 >> 0x32)
  t221 = zext<?>(v16497)
  t222 = (v16490 >> (zext<64>(extract<7:0>(v16479)) & 0x3f))
  t223 = (v16500 ^ v16473)
  t224 = (v16507 * v16462)
  t225 = (v16514 ^ v16431)
  t226 = concat(0x0, ((v16553 == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v16557)
  t228 = (v16569 ^ v16567)
  t229 = (v16571 * v16567)
  t230 = (v16582 >> 0x3c)
  t231 = (v16591 >> 0x32)
  t232 = zext<?>(v16602)
  t233 = (v16595 >> (zext<64>(extract<7:0>(v16584)) & 0x3f))
  t234 = (v16605 ^ v16578)
  t235 = (v16612 * v16567)
  t236 = zext<?>(v16625)
  t237 = (v16619 ^ v16525)
  t238 = concat(0x0, ((v16657 == 1) ? 0x1 : 0x0))
  t239 = (v16687 ^ v16674)
  t240 = (v16689 * v16674)
  t241 = (v16700 >> 0x3c)
  t242 = (v16709 >> 0x32)
  t243 = zext<?>(v16724)
  t244 = (v16717 >> (zext<64>(extract<7:0>(v16702)) & 0x3f))
  t245 = zext<?>(v16734)
  t246 = zext<?>(v16742)
  t247 = (v16749 ^ v16747)
  t248 = (v16751 * v16747)
  t249 = (v16762 >> 0x3c)
  t250 = (v16771 >> 0x32)
  t251 = zext<?>(v16782)
  t252 = (v16775 >> (zext<64>(extract<7:0>(v16764)) & 0x3f))
  t253 = zext<?>(v16792)
  t254 = zext<?>(v16800)
  t255 = zext<?>(v16805)
  t256 = concat(extract<63:8>(v16806), (extract<7:0>(v16805) ^ 0xb6))
  t257 = concat(extract<63:8>(v16806), ((extract<7:0>(v16805) ^ 0xb6) + 0x6d))
  t258 = zext<?>(v16847)
  t259 = (v16824 << (zext<64>(((extract<7:0>(v16805) ^ 0xb6) + 0x6d)) & 0x3f))
  t260 = zext<?>(v16857)
  t261 = zext<?>(v16862)
  t262 = zext<?>(v16870)
  t263 = zext<?>(v16888)
  t264 = zext<?>(v16923)
  t265 = zext<?>(v16964)
  t266 = (v17059 >> 0x14)
  t267 = zext<?>(v17068)
  t268 = zext<?>(v17073)
  t269 = zext<?>(v17083)
  t270 = zext<?>(v17178)
  t271 = (v17529 >> 0x28)
  t272 = zext<?>(v17540)
  t273 = zext<?>(v17550)
  t274 = zext<?>(v17702)
  t275 = (v18624 >> 0x3c)
  t276 = (v19646 * v19654)
  t277 = (v19656 + v19660)
  t278 = (v19881 * v19654)
  t279 = (v19889 + v19660)
  t280 = (v20671 * v16965)
  t281 = (v20695 + v20703)
  t282 = (v21396 * v16965)
  t283 = (v21453 + v21501)
  t284 = (v22074 ^ v22072)
  t285 = (v22076 * v22072)
  t286 = (v22087 >> 0x3c)
  t287 = (v22096 >> 0x32)
  t288 = zext<?>(v22109)
  t289 = (v22102 >> (zext<64>(extract<7:0>(v22089)) & 0x3f))
  t290 = (v22112 ^ v22083)
  t291 = (v22129 * v22072)
  t292 = (v22136 ^ v16431)
  t293 = (v22208 + v22200)
  t294 = extract<63:56>(v2059)
  t295 = extract<55:48>(v2059)
  t296 = extract<47:40>(v2059)
  t297 = extract<39:32>(v2059)
  t298 = extract<31:24>(v2059)
  t299 = extract<23:16>(v2059)
  t300 = extract<15:8>(v2059)
  t301 = extract<63:56>(v2050)
  t302 = extract<55:48>(v2050)
  t303 = extract<47:40>(v2050)
  t304 = extract<39:32>(v2050)
  t305 = extract<31:24>(v2050)
  t306 = extract<23:16>(v2050)
  t307 = extract<15:8>(v2050)
  t308 = extract<63:56>(v2056)
  t309 = extract<55:48>(v2056)
  t310 = extract<47:40>(v2056)
  t311 = extract<39:32>(v2056)
  t312 = extract<31:24>(v2056)
  t313 = extract<23:16>(v2056)
  t314 = extract<15:8>(v2056)
  t315 = extract<63:56>(v2048)
  t316 = extract<55:48>(v2048)
  t317 = extract<47:40>(v2048)
  t318 = extract<39:32>(v2048)
  t319 = extract<31:24>(v2048)
  t320 = extract<23:16>(v2048)
  t321 = extract<15:8>(v2048)
  t322 = extract<63:56>(v2049)
  t323 = extract<55:48>(v2049)
  t324 = extract<47:40>(v2049)
  t325 = extract<39:32>(v2049)
  t326 = extract<31:24>(v2049)
  t327 = extract<23:16>(v2049)
  t328 = extract<15:8>(v2049)
  t329 = extract<63:56>(v2055)
  t330 = extract<55:48>(v2055)
  t331 = extract<47:40>(v2055)
  t332 = extract<39:32>(v2055)
  t333 = extract<31:24>(v2055)
  t334 = extract<23:16>(v2055)
  t335 = extract<15:8>(v2055)
  t336 = extract<63:56>(v2054)
  t337 = extract<55:48>(v2054)
  t338 = extract<47:40>(v2054)
  t339 = extract<39:32>(v2054)
  t340 = extract<31:24>(v2054)
  t341 = extract<23:16>(v2054)
  t342 = extract<15:8>(v2054)
  t343 = extract<63:56>(v2051)
  t344 = extract<55:48>(v2051)
  t345 = extract<47:40>(v2051)
  t346 = extract<39:32>(v2051)
  t347 = extract<31:24>(v2051)
  t348 = extract<23:16>(v2051)
  t349 = extract<15:8>(v2051)
  t350 = extract<63:56>(v2247)
  t351 = extract<55:48>(v2247)
  t352 = extract<47:40>(v2247)
  t353 = extract<39:32>(v2247)
  t354 = extract<31:24>(v2247)
  t355 = extract<23:16>(v2247)
  t356 = extract<15:8>(v2247)
  t357 = extract<63:56>(v2058)
  t358 = extract<55:48>(v2058)
  t359 = extract<47:40>(v2058)
  t360 = extract<39:32>(v2058)
  t361 = extract<31:24>(v2058)
  t362 = extract<23:16>(v2058)
  t363 = extract<15:8>(v2058)
  t364 = extract<63:56>(v2053)
  t365 = extract<55:48>(v2053)
  t366 = extract<47:40>(v2053)
  t367 = extract<39:32>(v2053)
  t368 = extract<31:24>(v2053)
  t369 = extract<23:16>(v2053)
  t370 = extract<15:8>(v2053)
  t371 = extract<63:56>(v2057)
  t372 = extract<55:48>(v2057)
  t373 = extract<47:40>(v2057)
  t374 = extract<39:32>(v2057)
  t375 = extract<31:24>(v2057)
  t376 = extract<23:16>(v2057)
  t377 = extract<15:8>(v2057)
  t378 = extract<63:56>(v2805)
  t379 = extract<55:48>(v2805)
  t380 = extract<47:40>(v2805)
  t381 = extract<39:32>(v2805)
  t382 = extract<31:24>(v2805)
  t383 = extract<23:16>(v2805)
  t384 = extract<15:8>(v2805)
  t385 = extract<63:56>(v2818)
  t386 = extract<55:48>(v2818)
  t387 = extract<47:40>(v2818)
  t388 = extract<39:32>(v2818)
  t389 = extract<31:24>(v2818)
  t390 = extract<23:16>(v2818)
  t391 = extract<15:8>(v2818)
  t392 = extract<63:56>(v2912)
  t393 = extract<55:48>(v2912)
  t394 = extract<47:40>(v2912)
  t395 = extract<39:32>(v2912)
  t396 = extract<31:24>(v2912)
  t397 = extract<23:16>(v2912)
  t398 = extract<15:8>(v2912)
  t399 = extract<63:56>(v2962)
  t400 = extract<55:48>(v2962)
  t401 = extract<47:40>(v2962)
  t402 = extract<39:32>(v2962)
  t403 = extract<31:24>(v2962)
  t404 = extract<23:16>(v2962)
  t405 = extract<15:8>(v2962)
  t406 = extract<63:56>(v2975)
  t407 = extract<55:48>(v2975)
  t408 = extract<47:40>(v2975)
  t409 = extract<39:32>(v2975)
  t410 = extract<31:24>(v2975)
  t411 = extract<23:16>(v2975)
  t412 = extract<15:8>(v2975)
  t413 = extract<63:56>(v2988)
  t414 = extract<55:48>(v2988)
  t415 = extract<47:40>(v2988)
  t416 = extract<39:32>(v2988)
  t417 = extract<31:24>(v2988)
  t418 = extract<23:16>(v2988)
  t419 = extract<15:8>(v2988)
  t420 = extract<63:56>(v3001)
  t421 = extract<55:48>(v3001)
  t422 = extract<47:40>(v3001)
  t423 = extract<39:32>(v3001)
  t424 = extract<31:24>(v3001)
  t425 = extract<23:16>(v3001)
  t426 = extract<15:8>(v3001)
  t427 = extract<63:56>(v3204)
  t428 = extract<55:48>(v3204)
  t429 = extract<47:40>(v3204)
  t430 = extract<39:32>(v3204)
  t431 = extract<31:24>(v3204)
  t432 = extract<23:16>(v3204)
  t433 = extract<15:8>(v3204)
  t434 = extract<63:56>(v3014)
  t435 = extract<55:48>(v3014)
  t436 = extract<47:40>(v3014)
  t437 = extract<39:32>(v3014)
  t438 = extract<31:24>(v3014)
  t439 = extract<23:16>(v3014)
  t440 = extract<15:8>(v3014)
  t441 = extract<63:56>(v5541)
  t442 = extract<55:48>(v5541)
  t443 = extract<47:40>(v5541)
  t444 = extract<39:32>(v5541)
  t445 = extract<31:24>(v5541)
  t446 = extract<23:16>(v5541)
  t447 = extract<15:8>(v5541)
  t448 = extract<63:56>(v5620)
  t449 = extract<55:48>(v5620)
  t450 = extract<47:40>(v5620)
  t451 = extract<39:32>(v5620)
  t452 = extract<31:24>(v5620)
  t453 = extract<23:16>(v5620)
  t454 = extract<15:8>(v5620)
  t455 = extract<31:0>(v8012)
  t456 = extract<31:0>(v8066)
  t457 = extract<31:0>(v8133)
  t458 = extract<63:56>(v8163)
  t459 = extract<55:48>(v8163)
  t460 = extract<47:40>(v8163)
  t461 = extract<39:32>(v8163)
  t462 = extract<31:24>(v8163)
  t463 = extract<23:16>(v8163)
  t464 = extract<15:8>(v8163)
  t465 = extract<31:0>(v8218)
  t466 = extract<63:56>(v8248)
  t467 = extract<55:48>(v8248)
  t468 = extract<47:40>(v8248)
  t469 = extract<39:32>(v8248)
  t470 = extract<31:24>(v8248)
  t471 = extract<23:16>(v8248)
  t472 = extract<15:8>(v8248)
  t473 = extract<63:56>(v8286)
  t474 = extract<55:48>(v8286)
  t475 = extract<47:40>(v8286)
  t476 = extract<39:32>(v8286)
  t477 = extract<31:24>(v8286)
  t478 = extract<23:16>(v8286)
  t479 = extract<15:8>(v8286)
  t480 = extract<31:0>(v8365)
  t481 = extract<31:0>(v8410)
  t482 = ((v8344 == 1) ? 0x1 : 0x0)
  t483 = zext<?>(v8480)
  t484 = (v8618 - v8625)
  t485 = extract<31:0>(v8642)
  t486 = extract<31:0>(v8673)
  t487 = (v8743 - v8750)
  t488 = extract<31:0>(v8767)
  t489 = extract<31:0>(v8791)
  t490 = (v8848 - v8855)
  t491 = extract<31:0>(v8878)
  t492 = extract<63:56>(v8936)
  t493 = extract<55:48>(v8936)
  t494 = extract<47:40>(v8936)
  t495 = extract<39:32>(v8936)
  t496 = extract<31:24>(v8936)
  t497 = extract<23:16>(v8936)
  t498 = extract<15:8>(v8936)
  t499 = extract<31:0>(v8970)
  t500 = extract<63:56>(v9009)
  t501 = extract<55:48>(v9009)
  t502 = extract<47:40>(v9009)
  t503 = extract<39:32>(v9009)
  t504 = extract<31:24>(v9009)
  t505 = extract<23:16>(v9009)
  t506 = extract<15:8>(v9009)
  t507 = extract<63:56>(v9716)
  t508 = extract<55:48>(v9716)
  t509 = extract<47:40>(v9716)
  t510 = extract<39:32>(v9716)
  t511 = extract<31:24>(v9716)
  t512 = extract<23:16>(v9716)
  t513 = extract<15:8>(v9716)
  t514 = extract<63:56>(v10124)
  t515 = extract<55:48>(v10124)
  t516 = extract<47:40>(v10124)
  t517 = extract<39:32>(v10124)
  t518 = extract<31:24>(v10124)
  t519 = extract<23:16>(v10124)
  t520 = extract<15:8>(v10124)
  t521 = extract<63:56>(v11938)
  t522 = extract<55:48>(v11938)
  t523 = extract<47:40>(v11938)
  t524 = extract<39:32>(v11938)
  t525 = extract<31:24>(v11938)
  t526 = extract<23:16>(v11938)
  t527 = extract<15:8>(v11938)
  t528 = extract<63:56>(v11951)
  t529 = extract<55:48>(v11951)
  t530 = extract<47:40>(v11951)
  t531 = extract<39:32>(v11951)
  t532 = extract<31:24>(v11951)
  t533 = extract<23:16>(v11951)
  t534 = extract<15:8>(v11951)
  t535 = extract<63:56>(v11561)
  t536 = extract<55:48>(v11561)
  t537 = extract<47:40>(v11561)
  t538 = extract<39:32>(v11561)
  t539 = extract<31:24>(v11561)
  t540 = extract<23:16>(v11561)
  t541 = extract<15:8>(v11561)
  t542 = extract<63:56>(v11748)
  t543 = extract<55:48>(v11748)
  t544 = extract<47:40>(v11748)
  t545 = extract<39:32>(v11748)
  t546 = extract<31:24>(v11748)
  t547 = extract<23:16>(v11748)
  t548 = extract<15:8>(v11748)
  t549 = (extract<31:0>(v12032) & 0x1)
  t550 = extract<63:56>(v12115)
  t551 = extract<55:48>(v12115)
  t552 = extract<47:40>(v12115)
  t553 = extract<39:32>(v12115)
  t554 = extract<31:24>(v12115)
  t555 = extract<23:16>(v12115)
  t556 = extract<15:8>(v12115)
  t557 = (v12034 | 0x1)
  t558 = (0x1 & v12300)
  t559 = extract<63:56>(v12336)
  t560 = extract<55:48>(v12336)
  t561 = extract<47:40>(v12336)
  t562 = extract<39:32>(v12336)
  t563 = extract<31:24>(v12336)
  t564 = extract<23:16>(v12336)
  t565 = extract<15:8>(v12336)
  t566 = (v12395 & extract<31:0>(v8878))
  t567 = extract<63:56>(v12772)
  t568 = extract<55:48>(v12772)
  t569 = extract<47:40>(v12772)
  t570 = extract<39:32>(v12772)
  t571 = extract<31:24>(v12772)
  t572 = extract<23:16>(v12772)
  t573 = extract<15:8>(v12772)
  t574 = extract<63:56>(v12814)
  t575 = extract<55:48>(v12814)
  t576 = extract<47:40>(v12814)
  t577 = extract<39:32>(v12814)
  t578 = extract<31:24>(v12814)
  t579 = extract<23:16>(v12814)
  t580 = extract<15:8>(v12814)
  t581 = extract<63:56>(v12977)
  t582 = extract<55:48>(v12977)
  t583 = extract<47:40>(v12977)
  t584 = extract<39:32>(v12977)
  t585 = extract<31:24>(v12977)
  t586 = extract<23:16>(v12977)
  t587 = extract<15:8>(v12977)
  t588 = extract<63:56>(v13003)
  t589 = extract<55:48>(v13003)
  t590 = extract<47:40>(v13003)
  t591 = extract<39:32>(v13003)
  t592 = extract<31:24>(v13003)
  t593 = extract<23:16>(v13003)
  t594 = extract<15:8>(v13003)
  t595 = extract<63:56>(v13020)
  t596 = extract<55:48>(v13020)
  t597 = extract<47:40>(v13020)
  t598 = extract<39:32>(v13020)
  t599 = extract<31:24>(v13020)
  t600 = extract<23:16>(v13020)
  t601 = extract<15:8>(v13020)
  t602 = extract<63:56>(v13033)
  t603 = extract<55:48>(v13033)
  t604 = extract<47:40>(v13033)
  t605 = extract<39:32>(v13033)
  t606 = extract<31:24>(v13033)
  t607 = extract<23:16>(v13033)
  t608 = extract<15:8>(v13033)
  t609 = extract<63:56>(v12812)
  t610 = extract<55:48>(v12812)
  t611 = extract<47:40>(v12812)
  t612 = extract<39:32>(v12812)
  t613 = extract<31:24>(v12812)
  t614 = extract<23:16>(v12812)
  t615 = extract<15:8>(v12812)
  t616 = extract<7:0>(v12812)
  t617 = extract<31:0>(v12812)
  t618 = -(extract<31:0>(v15744))
  t619 = extract<31:0>(v15744)
  t620 = -(v15755)
  t621 = (v15758 & 0x1fffff)
  t622 = (v15746 & 0x1fffff)
  t623 = (v15769 - v15777)
  t624 = (extract<31:0>(v15811) + extract<31:0>(v15832))
  t625 = -(v15851)
  t626 = (v15862 + extract<31:0>(v15849))
  t627 = (v15896 & 0x1fffff)
  t628 = (v15871 & 0x1fffff)
  t629 = extract<31:0>(v15849)
  t630 = (v15939 & 0x1fffff)
  t631 = extract<31:0>(v15962)
  t632 = (v15964 & extract<31:0>(v15849))
  t633 = (v15905 - v15913)
  t634 = (v15967 | extract<31:0>(v15990))
  t635 = extract<31:0>(v16023)
  t636 = (v16025 & extract<31:0>(v15832))
  t637 = (v16028 | extract<31:0>(v16021))
  t638 = (v16036 + extract<31:0>(v15932))
  t639 = -(v16044)
  t640 = (v16055 + v15992)
  t641 = (v16120 & 0x1fffff)
  t642 = (v16064 & 0x1fffff)
  t643 = extract<31:0>(v16167)
  t644 = (v15992 & 0x1fffff)
  t645 = (v16131 - v16139)
  t646 = ((((((v16234 == 1) ? 0x1 : 0x0) & (((v16019 == 0) ? 0x1 : 0x0) | (((v16019 == 1) ? 0x1 : 0x0) & ((v15830 == 0) ? 0x1 : 0x0)))) | ((v16234 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v16167)) ^ ((((~(v16200) & ~(v16204)) == 1) ? 0x1 : 0x0) | (((v16187 == 1) ? 0x1 : 0x0) & ((((~(v15984) & ~(v15988)) == 1) ? 0x1 : 0x0) | (((v15960 == 1) ? 0x1 : 0x0) & (((~(v15843) & ~(v15847)) == 1) ? 0x1 : 0x0))))))
  t647 = zext<?>(v16268)
  t648 = extract<31:0>(v16310)
  t649 = extract<31:0>(v16374)
  t650 = (v16424 - v16433)
  t651 = extract<31:0>(v16450)
  t652 = ((v16448 == 1) ? 0x1 : 0x0)
  t653 = extract<31:0>(v16479)
  t654 = extract<63:56>(v16431)
  t655 = extract<55:48>(v16431)
  t656 = extract<47:40>(v16431)
  t657 = extract<39:32>(v16431)
  t658 = extract<31:24>(v16431)
  t659 = extract<23:16>(v16431)
  t660 = extract<15:8>(v16431)
  t661 = (v16518 - v16538)
  t662 = extract<31:0>(v16555)
  t663 = extract<31:0>(v16584)
  t664 = (v16557 & v16452)
  t665 = (v16635 - v16642)
  t666 = extract<63:56>(v16295)
  t667 = extract<55:48>(v16295)
  t668 = extract<47:40>(v16295)
  t669 = extract<39:32>(v16295)
  t670 = extract<31:24>(v16295)
  t671 = extract<23:16>(v16295)
  t672 = extract<15:8>(v16295)
  t673 = extract<31:0>(v16702)
  t674 = (extract<31:0>(v16696) ^ extract<31:0>(v16727))
  t675 = (0xaea23919 * v16734)
  t676 = extract<31:0>(v16764)
  t677 = (extract<31:0>(v16758) ^ extract<31:0>(v16785))
  t678 = (0xa3a9ac55 * v16792)
  t679 = (v16800 ^ v16742)
  t680 = extract<31:0>(v16839)
  t681 = extract<31:0>(v16850)
  t682 = (v16857 & 0xffc00)
  t683 = extract<63:56>(v16850)
  t684 = extract<55:48>(v16850)
  t685 = extract<47:40>(v16850)
  t686 = extract<39:32>(v16850)
  t687 = extract<31:24>(v16850)
  t688 = extract<23:16>(v16850)
  t689 = extract<15:8>(v16850)
  t690 = (v16870 & 0x3ff)
  t691 = (v16862 >> 0xa)
  t692 = (v16625 & extract<31:0>(v16661))
  t693 = extract<63:56>(v16965)
  t694 = extract<55:48>(v16965)
  t695 = extract<47:40>(v16965)
  t696 = extract<39:32>(v16965)
  t697 = extract<31:24>(v16964)
  t698 = extract<23:16>(v16964)
  t699 = extract<15:8>(v16964)
  t700 = extract<31:24>(v16923)
  t701 = extract<23:16>(v16923)
  t702 = extract<15:8>(v16923)
  t703 = extract<31:24>(v16888)
  t704 = extract<23:16>(v16888)
  t705 = extract<15:8>(v16888)
  t706 = extract<31:0>(v17061)
  t707 = (v17068 & 0xffc00)
  t708 = (extract<31:0>(v17061) & 0x3ff)
  t709 = extract<63:56>(v17084)
  t710 = extract<55:48>(v17084)
  t711 = extract<47:40>(v17084)
  t712 = extract<39:32>(v17084)
  t713 = extract<31:24>(v17083)
  t714 = extract<23:16>(v17083)
  t715 = extract<15:8>(v17083)
  t716 = (v17073 >> 0xa)
  t717 = extract<31:24>(v17178)
  t718 = extract<23:16>(v17178)
  t719 = extract<15:8>(v17178)
  t720 = (0xffc00 & extract<31:0>(v17531))
  t721 = (extract<31:0>(v17531) & 0x3ff)
  t722 = (v17540 >> 0xa)
  t723 = extract<31:24>(v17702)
  t724 = extract<23:16>(v17702)
  t725 = extract<15:8>(v17702)
  t726 = extract<63:56>(v17551)
  t727 = extract<55:48>(v17551)
  t728 = extract<47:40>(v17551)
  t729 = extract<39:32>(v17551)
  t730 = extract<31:24>(v17550)
  t731 = extract<23:16>(v17550)
  t732 = extract<15:8>(v17550)
  t733 = extract<63:56>(v19678)
  t734 = extract<55:48>(v19678)
  t735 = extract<47:40>(v19678)
  t736 = extract<39:32>(v19678)
  t737 = extract<31:24>(v19678)
  t738 = extract<23:16>(v19678)
  t739 = extract<15:8>(v19678)
  t740 = extract<31:0>(v22089)
  t741 = extract<63:56>(v22140)
  t742 = extract<55:48>(v22140)
  t743 = extract<47:40>(v22140)
  t744 = extract<39:32>(v22140)
  t745 = extract<31:24>(v22140)
  t746 = extract<23:16>(v22140)
  t747 = extract<15:8>(v22140)
  t748 = extract<63:56>(v22945)
  t749 = extract<55:48>(v22945)
  t750 = extract<47:40>(v22945)
  t751 = extract<39:32>(v22945)
  t752 = extract<31:24>(v22945)
  t753 = extract<23:16>(v22945)
  t754 = extract<15:8>(v22945)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180096e46: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806ac78e: mov rbp, rsp
    rbp = v2770;

    // 0x1806ac798: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1806ac7a3: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1806ac7ac: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1806ac7b8: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1806ac7c4: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1806ac7cc: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1806ac7f4: mov r14, rsi
    r14 = v2874;

    // 0x1806ac7fe: mov rax, rdx
    rax = v2878;

    // 0x1806ac801: mov r15, rdx
    r15 = v2878;

    // 0x1806ac807: mov rdx, rax
    rdx = v2884;

    // 0x1806ac81a: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1806ac82d: add rcx, rsi
    rcx = v2929;

    // 0x1806ac83f: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1806ac84e: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1806ac85d: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1806ac86c: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1806ac87b: mov r13, qword ptr [r12 + 0x138]
    r13 = v2053;

    // 0x1806ac8a9: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1806ac8b1: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1806ac942: add r9, rdx
    r9 = v3065;

    // 0x1806ac94c: add r8, rbx
    r8 = t1;

    // 0x1806ac963: mov rdx, rax
    rdx = v2884;

    // 0x1806ac969: mov rsi, rcx
    rsi = v3225;

    // 0x1806ac984: mov rcx, rdx
    rcx = v3257;

    // 0x1806ac998: mov r8, rdi
    r8 = v2844;

    // 0x1806ac99e: mov r9, rdx
    r9 = v3294;

    // 0x1806aca0f: mov rsi, r8
    rsi = v3292;

    // 0x1806aca15: add rcx, rdx
    rcx = v3440;

    // 0x1806aca34: mov rcx, r15
    rcx = v2882;

    // 0x1806aca37: sub rcx, r13
    rcx = t2;

    // 0x1806aca3a: sub rcx, rax
    rcx = t3;

    // 0x1806aca47: add rdx, rcx
    rdx = t4;

    // 0x1806aca55: add rax, r13
    rax = t5;

    // 0x1806aca5f: add rax, rdx
    rax = v3529;

    // 0x1806aca84: mov rcx, r8
    rcx = v3292;

    // 0x1806aca8e: sub rcx, r13
    rcx = t6;

    // 0x1806aca91: add rcx, rax
    rcx = t7;

    // 0x1806acaa1: mov r9, r11
    r9 = v2846;

    // 0x1806acaa4: sub rcx, rax
    rcx = t8;

    // 0x1806acab1: add rdx, rcx
    rdx = t9;

    // 0x1806acab8: add rax, r13
    rax = t10;

    // 0x1806acabb: add rax, rdx
    rax = v3642;

    // 0x1806acaee: mov rsi, rcx
    rsi = v3684;

    // 0x1806acafe: mov r10, r8
    r10 = v3660;

    // 0x1806acb01: xor r10, rdi
    r10 = v3713;

    // 0x1806acb08: mov rdx, r10
    rdx = v3724;

    // 0x1806acb18: mov rax, r10
    rax = v3724;

    // 0x1806acb47: mov rdi, r8
    rdi = v3660;

    // 0x1806acb4a: xor rdi, rsi
    rdi = v3806;

    // 0x1806acb51: mov rdx, rdi
    rdx = v3817;

    // 0x1806acb58: mov r10, rdi
    r10 = v3817;

    // 0x1806acb86: mov r10, r8
    r10 = v3660;

    // 0x1806acb89: xor r10, rsi
    r10 = v3877;

    // 0x1806acb90: mov rdx, r10
    rdx = v3888;

    // 0x1806acb97: mov r11, r10
    r11 = v3888;

    // 0x1806acbcb: mov r10, r8
    r10 = v3660;

    // 0x1806acbce: xor r10, rdi
    r10 = v3959;

    // 0x1806acbd5: mov rdx, r10
    rdx = v3970;

    // 0x1806acbdc: mov r11, r10
    r11 = v3970;

    // 0x1806acc0a: mov rax, r8
    rax = v3660;

    // 0x1806acc11: mov rbx, r8
    rbx = v3660;

    // 0x1806acc7e: mov rax, r8
    rax = v3660;

    // 0x1806acca1: mov r15, qword ptr [rbp - 0x28]
    r15 = v3684;

    // 0x1806accb2: mov rsi, r8
    rsi = v3660;

    // 0x1806accb5: mov rdx, r8
    rdx = v3660;

    // 0x1806accb8: xor rsi, rdi
    rsi = v4331;

    // 0x1806accc6: mov r12, rsi
    r12 = v4344;

    // 0x1806accd8: mov r11, rsi
    r11 = v4344;

    // 0x1806acd05: mov rsi, rdx
    rsi = v4335;

    // 0x1806acd08: mov r9, rdx
    r9 = v4335;

    // 0x1806acd0b: xor rsi, rdi
    rsi = v4426;

    // 0x1806acd12: mov r12, rsi
    r12 = v4439;

    // 0x1806acd19: mov r15, rsi
    r15 = v4439;

    // 0x1806acd28: shr r15, cl
    r15 = v4458;

    // 0x1806acd4c: mov rsi, r9
    rsi = v4430;

    // 0x1806acd4f: xor rsi, r11
    rsi = v4501;

    // 0x1806acd56: mov r8, rsi
    r8 = v4512;

    // 0x1806acd5d: mov r12, rsi
    r12 = v4512;

    // 0x1806acd92: mov r8, r9
    r8 = v4430;

    // 0x1806acd9c: xor r8, rdi
    r8 = v4583;

    // 0x1806acda3: mov rsi, r8
    rsi = v4605;

    // 0x1806acdaa: mov r12, r8
    r12 = v4605;

    // 0x1806acdb4: shr r12, cl
    r12 = v4622;

    // 0x1806acdd6: mov r12, qword ptr [rbp - 0x150]
    r12 = v3618;

    // 0x1806acdf0: mov r8, qword ptr [rbp - 0x18]
    r8 = v4269;

    // 0x1806ace05: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3776;

    // 0x1806ace09: imul rdx, rax
    rdx = v4732;

    // 0x1806ace3f: mov rsi, r8
    rsi = v4703;

    // 0x1806ace5f: imul r13, rax
    r13 = v4407;

    // 0x1806ace63: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3664;

    // 0x1806ace80: mov r15, qword ptr [rbp - 0x178]
    r15 = v3292;

    // 0x1806ace8d: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2876;

    // 0x1806ace98: add rcx, rax
    rcx = v4953;

    // 0x1806ace9b: mov r8, rcx
    r8 = v4967;

    // 0x1806acea8: mov r11, qword ptr [rbp - 0x158]
    r11 = v3558;

    // 0x1806aceaf: mov rdi, r11
    rdi = v4979;

    // 0x1806aceb2: xor rdi, rdx
    rdi = v4977;

    // 0x1806aceb9: mov rsi, rdi
    rsi = v4990;

    // 0x1806acec0: mov rax, rdi
    rax = v4990;

    // 0x1806acee8: mov r10, r11
    r10 = v4979;

    // 0x1806aceeb: xor r10, r9
    r10 = v5029;

    // 0x1806acef2: mov rsi, r10
    rsi = v5040;

    // 0x1806acef9: mov r8, r10
    r8 = v5040;

    // 0x1806acf21: mov rdi, r11
    rdi = v4979;

    // 0x1806acf24: xor rdi, rdx
    rdi = v5102;

    // 0x1806acf2b: mov rsi, rdi
    rsi = v5113;

    // 0x1806acf32: mov r9, rdi
    r9 = v5113;

    // 0x1806acf70: mov r8, r11
    r8 = v4979;

    // 0x1806acf73: xor r8, rdi
    r8 = v5189;

    // 0x1806acf7a: mov rsi, r8
    rsi = v5200;

    // 0x1806acf81: mov r9, r8
    r9 = v5200;

    // 0x1806acfac: mov rax, r10
    rax = v5260;

    // 0x1806acfaf: sub rax, r14
    rax = v5262;

    // 0x1806acfb8: mov r8, r11
    r8 = v4979;

    // 0x1806acfbb: mov rdx, r11
    rdx = v4979;

    // 0x1806acfc2: mov r9, rdx
    r9 = v5285;

    // 0x1806acfeb: mov rsi, r8
    rsi = v5281;

    // 0x1806ad022: mov rsi, r8
    rsi = v5281;

    // 0x1806ad04e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3014;

    // 0x1806ad055: mov rdi, rdx
    rdi = v5537;

    // 0x1806ad058: sub rdi, r14
    rdi = v5539;

    // 0x1806ad062: mov rcx, r10
    rcx = v5260;

    // 0x1806ad065: sub rcx, rdx
    rcx = t11;

    // 0x1806ad06c: add rcx, rdi
    rcx = v5541;

    // 0x1806ad06f: sub rcx, rax
    rcx = v5574;

    // 0x1806ad079: sub rdx, r14
    rdx = v5590;

    // 0x1806ad07c: sub rdx, rax
    rdx = v5592;

    // 0x1806ad07f: add rax, r14
    rax = v5027;

    // 0x1806ad082: imul rcx, qword ptr [rbp - 0x88]
    rcx = v5582;

    // 0x1806ad08a: add rax, rcx
    rax = v5616;

    // 0x1806ad094: sub rdx, rcx
    rdx = t12;

    // 0x1806ad097: mov rdi, rdx
    rdi = v5639;

    // 0x1806ad09a: mov rax, qword ptr [rbp - 0x28]
    rax = v3684;

    // 0x1806ad0bd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3257;

    // 0x1806ad0c1: sub rdx, rax
    rdx = v5684;

    // 0x1806ad0c4: add rax, qword ptr [rbp - 0x10]
    rax = v3294;

    // 0x1806ad10f: mov rdi, r14
    rdi = v5027;

    // 0x1806ad130: mov r8, rdi
    r8 = v5843;

    // 0x1806ad13a: mov r8, r14
    r8 = v5027;

    // 0x1806ad176: mov rsi, rcx
    rsi = v5949;

    // 0x1806ad179: mov rdx, r10
    rdx = v5260;

    // 0x1806ad17f: sub rsi, rax
    rsi = v5960;

    // 0x1806ad189: add rax, r10
    rax = v5260;

    // 0x1806ad19d: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4430;

    // 0x1806ad1a4: mov rdi, rcx
    rdi = v6025;

    // 0x1806ad1c5: mov rsi, rdx
    rsi = v6062;

    // 0x1806ad1d4: mov r8, rsi
    r8 = v6069;

    // 0x1806ad1e8: mov rax, rcx
    rax = v6025;

    // 0x1806ad1f3: mov r14, rcx
    r14 = v6025;

    // 0x1806ad2bd: mov r8, qword ptr [rbp - 0x70]
    r8 = v6119;

    // 0x1806ad2d9: mov rax, qword ptr [rbp - 0x20]
    rax = v6126;

    // 0x1806ad2e3: mov rax, qword ptr [rbp - 0x10]
    rax = v6266;

    // 0x1806ad31c: mov rax, qword ptr [rbp - 0x18]
    rax = v6316;

    // 0x1806ad322: mov r15, qword ptr [rbp - 0x30]
    r15 = v6336;

    // 0x1806ad32f: mov r11, rcx
    r11 = v6539;

    // 0x1806ad376: mov r8, qword ptr [rbp - 0x190]
    r8 = v6364;

    // 0x1806ad3a2: mov r11, qword ptr [rbp - 0x10]
    r11 = v6520;

    // 0x1806ad3f5: mov r14, qword ptr [rbp - 0x110]
    r14 = v6135;

    // 0x1806ad461: mov r11, r15
    r11 = v6725;

    // 0x1806ad481: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6040;

    // 0x1806ad48b: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6153;

    // 0x1806ad498: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6069;

    // 0x1806ad4a2: mov r8, qword ptr [rbp - 0x20]
    r8 = v6126;

    // 0x1806ad4c5: mov r8, qword ptr [rbp - 0x18]
    r8 = v6316;

    // 0x1806ad4cd: mov r14, qword ptr [rbp - 0x70]
    r14 = v6119;

    // 0x1806ad4d5: mov r8, qword ptr [rbp - 0x90]
    r8 = v6205;

    // 0x1806ad57c: or r11, rdi
    r11 = v7583;

    // 0x1806ad590: or rdi, r10
    rdi = v7606;

    // 0x1806ad5a3: mov r10, rdi
    r10 = v7613;

    // 0x1806ad5a6: xor r10, r9
    r10 = v7634;

    // 0x1806ad5ad: mov rsi, r10
    rsi = v7645;

    // 0x1806ad5b4: mov r8, r10
    r8 = v7645;

    // 0x1806ad5dd: mov r9, rdi
    r9 = v7613;

    // 0x1806ad5e0: xor r9, rax
    r9 = v7707;

    // 0x1806ad5e7: mov rsi, r9
    rsi = v7718;

    // 0x1806ad5ee: mov r10, r9
    r10 = v7718;

    // 0x1806ad61d: mov r10, rdi
    r10 = v7613;

    // 0x1806ad620: xor r10, rax
    r10 = v7778;

    // 0x1806ad627: mov rsi, r10
    rsi = v7789;

    // 0x1806ad62e: mov r11, r10
    r11 = v7789;

    // 0x1806ad660: xor rdi, r9
    rdi = v7856;

    // 0x1806ad667: mov rsi, rdi
    rsi = v7865;

    // 0x1806ad66e: mov r10, rdi
    r10 = v7865;

    // 0x1806ad679: shr r10, cl
    r10 = v7882;

    // 0x1806ad6b4: imul rax, qword ptr [rbp - 0xf8]
    rax = v6006;

    // 0x1806ad6cd: mov r14, qword ptr [rbp - 0x60]
    r14 = v2805;

    // 0x1806ad6d1: mov r8, r14
    r8 = v7995;

    // 0x1806ad6d4: xor r8, rdi
    r8 = t13;

    // 0x1806ad6d7: imul r8, rdi
    r8 = t14;

    // 0x1806ad6db: mov rsi, r8
    rsi = v8006;

    // 0x1806ad6de: shr rsi, 0x3c
    rsi = t15;

    // 0x1806ad6e2: mov rdx, r8
    rdx = v8006;

    // 0x1806ad6ea: shr rdx, cl
    rdx = t16;

    // 0x1806ad6ed: mov ecx, esi
    rcx = t17;

    // 0x1806ad6ef: shr rdx, cl
    rdx = t18;

    // 0x1806ad6f2: xor rdx, r8
    rdx = t19;

    // 0x1806ad6ff: mov r10, r14
    r10 = v7995;

    // 0x1806ad702: xor r10, r9
    r10 = t20;

    // 0x1806ad705: imul r10, r9
    r10 = t21;

    // 0x1806ad709: mov rsi, r10
    rsi = v8060;

    // 0x1806ad70c: shr rsi, 0x3c
    rsi = t22;

    // 0x1806ad710: mov r8, r10
    r8 = v8060;

    // 0x1806ad715: shr r8, cl
    r8 = t23;

    // 0x1806ad718: mov ecx, esi
    rcx = t24;

    // 0x1806ad71a: shr r8, cl
    r8 = t25;

    // 0x1806ad71d: imul rdx, rdi
    rdx = t26;

    // 0x1806ad721: xor r8, r10
    r8 = t27;

    // 0x1806ad724: imul r8, r9
    r8 = t28;

    // 0x1806ad728: xor r8, rdx
    r8 = t29;

    // 0x1806ad735: mov r10, r14
    r10 = v7995;

    // 0x1806ad738: xor r10, r9
    r10 = t30;

    // 0x1806ad73b: imul r10, r9
    r10 = t31;

    // 0x1806ad73f: mov rsi, r10
    rsi = v8127;

    // 0x1806ad742: shr rsi, 0x3c
    rsi = t32;

    // 0x1806ad746: mov rdi, r10
    rdi = v8127;

    // 0x1806ad74b: shr rdi, cl
    rdi = t33;

    // 0x1806ad74e: mov ecx, esi
    rcx = t34;

    // 0x1806ad750: shr rdi, cl
    rdi = t35;

    // 0x1806ad75d: xor rcx, r8
    rcx = t36;

    // 0x1806ad760: mov r11, rcx
    r11 = v8163;

    // 0x1806ad76a: xor rdi, r10
    rdi = t37;

    // 0x1806ad76d: imul rdi, r9
    rdi = t38;

    // 0x1806ad771: xor rdi, rdx
    rdi = t39;

    // 0x1806ad77e: mov r9, r14
    r9 = v7995;

    // 0x1806ad781: xor r9, r8
    r9 = t40;

    // 0x1806ad784: imul r9, r8
    r9 = t41;

    // 0x1806ad788: mov rsi, r9
    rsi = v8212;

    // 0x1806ad78b: shr rsi, 0x3c
    rsi = t42;

    // 0x1806ad78f: mov r10, r9
    r10 = v8212;

    // 0x1806ad794: shr r10, cl
    r10 = t43;

    // 0x1806ad797: mov ecx, esi
    rcx = t44;

    // 0x1806ad799: shr r10, cl
    r10 = t45;

    // 0x1806ad7a6: xor rcx, rdi
    rcx = t46;

    // 0x1806ad7b0: xor r10, r9
    r10 = t47;

    // 0x1806ad7b3: imul r10, r8
    r10 = t48;

    // 0x1806ad7b7: xor r10, rdx
    r10 = t49;

    // 0x1806ad7c4: xor rdx, r10
    rdx = t50;

    // 0x1806ad7da: mov rax, qword ptr [rbp - 0x88]
    rax = v4719;

    // 0x1806ad7e3: mov r13, qword ptr [rbp - 0x168]
    r13 = v5531;

    // 0x1806ad7ed: or rcx, r11
    rcx = t51;

    // 0x1806ad7f0: or rcx, rdx
    rcx = t52;

    // 0x1806ad7f3: sete r15b
    r15 = t53;

    // 0x1806ad801: mov r9, r14
    r9 = v7995;

    // 0x1806ad804: xor r9, r12
    r9 = t54;

    // 0x1806ad807: imul r9, r12
    r9 = t55;

    // 0x1806ad80b: mov rsi, r9
    rsi = v8359;

    // 0x1806ad80e: shr rsi, 0x3c
    rsi = t56;

    // 0x1806ad812: mov r10, r9
    r10 = v8359;

    // 0x1806ad81c: shr r10, cl
    r10 = t57;

    // 0x1806ad81f: mov ecx, esi
    rcx = t58;

    // 0x1806ad821: shr r10, cl
    r10 = t59;

    // 0x1806ad82e: xor r14, r11
    r14 = t60;

    // 0x1806ad831: imul r14, r11
    r14 = t61;

    // 0x1806ad835: mov rsi, r14
    rsi = v8404;

    // 0x1806ad838: shr rsi, 0x3c
    rsi = t62;

    // 0x1806ad83c: mov rdi, r14
    rdi = v8404;

    // 0x1806ad842: shr rdi, cl
    rdi = t63;

    // 0x1806ad845: mov ecx, esi
    rcx = t64;

    // 0x1806ad847: shr rdi, cl
    rdi = t65;

    // 0x1806ad84a: xor r10, r9
    r10 = t66;

    // 0x1806ad84d: imul r10, r12
    r10 = t67;

    // 0x1806ad851: xor rdi, r14
    rdi = t68;

    // 0x1806ad854: imul rdi, r11
    rdi = t69;

    // 0x1806ad863: or r15b, cl
    r15 = t53;

    // 0x1806ad866: movzx ecx, r15b
    rcx = t70;

    // 0x1806ad877: or rcx, rax
    rcx = v8491;

    // 0x1806ad888: mov r15, rcx
    r15 = v8504;

    // 0x1806ad8b0: add r8, r9
    r8 = v8540;

    // 0x1806ad8b3: mov r14, qword ptr [rbp - 0x150]
    r14 = v3618;

    // 0x1806ad8bd: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2876;

    // 0x1806ad8d6: or rcx, rax
    rcx = v8556;

    // 0x1806ad8e1: xor r10, rdi
    r10 = t71;

    // 0x1806ad8f3: sete sil
    rsi = t72;

    // 0x1806ad8f7: mov r13d, esi
    r13 = t73;

    // 0x1806ad907: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x1806ad90b: mov r11, rdx
    r11 = v8656;

    // 0x1806ad90e: xor r11, r10
    r11 = t74;

    // 0x1806ad911: imul r11, r10
    r11 = t75;

    // 0x1806ad915: mov rsi, r11
    rsi = v8667;

    // 0x1806ad918: shr rsi, 0x3c
    rsi = t76;

    // 0x1806ad91c: mov rbx, r11
    rbx = v8667;

    // 0x1806ad926: shr rbx, cl
    rbx = t77;

    // 0x1806ad929: mov ecx, esi
    rcx = t78;

    // 0x1806ad92b: shr rbx, cl
    rbx = t79;

    // 0x1806ad92e: mov rax, qword ptr [rbp - 0xe0]
    rax = v5620;

    // 0x1806ad935: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5748;

    // 0x1806ad940: mov rax, qword ptr [rbp - 0x28]
    rax = v5694;

    // 0x1806ad944: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5763;

    // 0x1806ad94c: xor rbx, r11
    rbx = t80;

    // 0x1806ad94f: imul rbx, r10
    rbx = t81;

    // 0x1806ad953: xor rbx, rdi
    rbx = t82;

    // 0x1806ad965: sete al
    rax = t83;

    // 0x1806ad978: xor rdx, r10
    rdx = t84;

    // 0x1806ad97b: imul rdx, r10
    rdx = t85;

    // 0x1806ad97f: mov rsi, rdx
    rsi = v8785;

    // 0x1806ad982: shr rsi, 0x3c
    rsi = t86;

    // 0x1806ad986: mov rbx, rdx
    rbx = v8785;

    // 0x1806ad98c: shr rbx, cl
    rbx = t87;

    // 0x1806ad98f: mov ecx, esi
    rcx = t88;

    // 0x1806ad991: shr rbx, cl
    rbx = t89;

    // 0x1806ad994: xor rbx, rdx
    rbx = t90;

    // 0x1806ad997: imul rbx, r10
    rbx = t91;

    // 0x1806ad99b: mov r10d, r13d
    r10 = t73;

    // 0x1806ad99e: and r10b, al
    r10 = t92;

    // 0x1806ad9a1: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2876;

    // 0x1806ad9a8: and r10b, r12b
    r10 = t93;

    // 0x1806ad9ab: xor rbx, rdi
    rbx = t94;

    // 0x1806ad9bd: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5987;

    // 0x1806ad9c4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8304;

    // 0x1806ad9cc: sete al
    rax = t95;

    // 0x1806ad9cf: mov r13d, eax
    r13 = t96;

    // 0x1806ad9e5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2805;

    // 0x1806ad9e9: sub rax, rsi
    rax = t97;

    // 0x1806ad9f6: add rcx, rax
    rcx = t98;

    // 0x1806ad9f9: mov rax, qword ptr [rbp - 0x78]
    rax = v4890;

    // 0x1806ada08: mov rax, rsi
    rax = v8899;

    // 0x1806ada0b: add rcx, rsi
    rcx = v8899;

    // 0x1806ada1c: xor rax, r11
    rax = t99;

    // 0x1806ada1f: imul rax, r11
    rax = t100;

    // 0x1806ada23: mov rsi, rax
    rsi = v8964;

    // 0x1806ada26: shr rsi, 0x3c
    rsi = t101;

    // 0x1806ada2a: mov r14, rax
    r14 = v8964;

    // 0x1806ada2d: mov cl, byte ptr [rbp - 0x38]
    rcx = t102;

    // 0x1806ada30: shr r14, cl
    r14 = t103;

    // 0x1806ada33: mov ecx, esi
    rcx = t104;

    // 0x1806ada35: shr r14, cl
    r14 = t105;

    // 0x1806ada38: xor r14, rax
    r14 = t106;

    // 0x1806ada3b: imul r14, r11
    r14 = t107;

    // 0x1806ada3f: xor r14, rdi
    r14 = t108;

    // 0x1806ada54: sub r9, r8
    r9 = v8536;

    // 0x1806ada61: add rax, r14
    rax = t109;

    // 0x1806ada64: add rax, r9
    rax = v9057;

    // 0x1806ada6b: sub r9, rax
    r9 = v9047;

    // 0x1806ada78: add rcx, r9
    rcx = v9085;

    // 0x1806ada7b: add r15, qword ptr [rbp - 0x188]
    r15 = v2792;

    // 0x1806ada82: add r15, r8
    r15 = v9095;

    // 0x1806ada85: add r15, rax
    r15 = v9103;

    // 0x1806ada99: add rax, rcx
    rax = v9121;

    // 0x1806adaa0: mov rdi, rdx
    rdi = v8876;

    // 0x1806adac8: mov r13, rdi
    r13 = v9152;

    // 0x1806adaeb: mov rax, r8
    rax = v9256;

    // 0x1806adaf2: or rdx, rax
    rdx = v9266;

    // 0x1806adaf5: mov r15, r13
    r15 = v9209;

    // 0x1806adb3f: mov r10, qword ptr [rbp - 0x130]
    r10 = v2818;

    // 0x1806adb46: sub rdx, r10
    rdx = t110;

    // 0x1806adb49: add rdx, r8
    rdx = v9398;

    // 0x1806adb51: mov r9, qword ptr [rbp - 0x80]
    r9 = v5027;

    // 0x1806adb84: mov r8, rdi
    r8 = v9499;

    // 0x1806adb8b: or rax, r8
    rax = v9509;

    // 0x1806adb8e: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5806;

    // 0x1806adb9f: mov r14, r9
    r14 = v9525;

    // 0x1806adbcd: mov rdi, r10
    rdi = v9396;

    // 0x1806adbd0: sub rax, r10
    rax = t110;

    // 0x1806adbd3: add rax, rsi
    rax = v9627;

    // 0x1806adbd6: sub rax, rdx
    rax = v9635;

    // 0x1806adbde: add rax, rdx
    rax = v9414;

    // 0x1806adbe1: add rdi, rax
    rdi = v9625;

    // 0x1806adbe8: mov rdx, r12
    rdx = v8928;

    // 0x1806adbeb: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9029;

    // 0x1806adbef: or rdx, rbx
    rdx = v9684;

    // 0x1806adc00: add rax, rdi
    rax = v9663;

    // 0x1806adc48: mov r8, r13
    r8 = v9209;

    // 0x1806adc4b: mov rdi, r13
    rdi = v9209;

    // 0x1806adc8c: mov rcx, r13
    rcx = v9209;

    // 0x1806adce5: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3106;

    // 0x1806adcfc: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2912;

    // 0x1806add03: imul rax, rdx
    rax = t111;

    // 0x1806add11: imul rcx, rdx
    rcx = t112;

    // 0x1806add26: mov r8, rdx
    r8 = v10097;

    // 0x1806add32: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3014;

    // 0x1806add39: xor rsi, qword ptr [rbp - 0x180]
    rsi = t113;

    // 0x1806add47: add rax, rdi
    rax = t114;

    // 0x1806add4a: add rcx, rdi
    rcx = t115;

    // 0x1806add4d: lea rdx, [rdi + rsi]
    rdx = t116;

    // 0x1806add51: sub rdx, r14
    rdx = v10158;

    // 0x1806add59: sub rax, r14
    rax = v10142;

    // 0x1806add5c: sub rax, rdx
    rax = v10172;

    // 0x1806add5f: sub rcx, r14
    rcx = v10150;

    // 0x1806add62: sub rcx, rdx
    rcx = v10188;

    // 0x1806add65: add r14, r8
    r14 = v10105;

    // 0x1806add68: add r14, rdx
    r14 = v10204;

    // 0x1806add6f: sub rcx, rax
    rcx = v10196;

    // 0x1806add72: add r14, rax
    r14 = v10212;

    // 0x1806add79: add r14, rcx
    r14 = v10232;

    // 0x1806add83: mov rax, qword ptr [rbp - 0x158]
    rax = v3558;

    // 0x1806add98: mov r11, rcx
    r11 = v10278;

    // 0x1806addb8: mov rdx, qword ptr [rbp - 0x198]
    rdx = v5352;

    // 0x1806added: mov r14, rcx
    r14 = v10393;

    // 0x1806ade20: mov r8, rsi
    r8 = v10479;

    // 0x1806ade72: mov rax, qword ptr [rbp - 0x98]
    rax = v5453;

    // 0x1806ade82: mov rax, r14
    rax = v10405;

    // 0x1806ade89: or rbx, rax
    rbx = v10377;

    // 0x1806ade8f: mov rax, r13
    rax = v10690;

    // 0x1806ade99: or rbx, rax
    rbx = v10707;

    // 0x1806adea6: mov rsi, rbx
    rsi = v10714;

    // 0x1806adeb0: mov rdx, rsi
    rdx = v10732;

    // 0x1806adeb7: mov r15, rsi
    r15 = v10732;

    // 0x1806adeda: mov r10, rbx
    r10 = v10714;

    // 0x1806adee4: mov rdx, r10
    rdx = v10789;

    // 0x1806adeeb: mov rsi, r10
    rsi = v10789;

    // 0x1806adf1a: mov r8, rbx
    r8 = v10714;

    // 0x1806adf24: mov rdx, r8
    rdx = v10860;

    // 0x1806adf2b: mov rsi, r8
    rsi = v10860;

    // 0x1806adf5a: mov r9, rbx
    r9 = v10714;

    // 0x1806adf64: mov rdx, r9
    rdx = v10931;

    // 0x1806adf6b: mov r8, r9
    r8 = v10931;

    // 0x1806adfa4: mov r15, qword ptr [rbp - 0x98]
    r15 = v5453;

    // 0x1806adfe0: mov rsi, qword ptr [rbp - 0x138]
    rsi = v10393;

    // 0x1806ae003: mov rsi, rax
    rsi = v11159;

    // 0x1806ae00a: or rcx, rsi
    rcx = v11136;

    // 0x1806ae049: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v2962;

    // 0x1806ae050: sub rcx, r9
    rcx = t117;

    // 0x1806ae053: add rcx, rsi
    rcx = v11274;

    // 0x1806ae056: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7329;

    // 0x1806ae05d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7379;

    // 0x1806ae079: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7470;

    // 0x1806ae089: or rdi, rsi
    rdi = v11310;

    // 0x1806ae0a3: or rdi, rax
    rdi = v11374;

    // 0x1806ae0a6: mov rsi, qword ptr [rbp - 0x120]
    rsi = v7530;

    // 0x1806ae0b1: mov rax, qword ptr [rbp - 0x128]
    rax = v7436;

    // 0x1806ae0b8: or rax, rsi
    rax = v11406;

    // 0x1806ae0d0: add rsi, rax
    rsi = v11417;

    // 0x1806ae0d3: lea rax, [r9 + rcx]
    rax = v11272;

    // 0x1806ae0d7: mov rdx, rdi
    rdx = v11390;

    // 0x1806ae0da: sub rdx, rax
    rdx = t118;

    // 0x1806ae0dd: mov r13, qword ptr [rbp - 0x20]
    r13 = v8556;

    // 0x1806ae0e5: add rcx, rdx
    rcx = v11455;

    // 0x1806ae0eb: mov r8, rcx
    r8 = v11467;

    // 0x1806ae0ee: sub r8, r9
    r8 = t119;

    // 0x1806ae0f1: add r8, rsi
    r8 = t120;

    // 0x1806ae0fe: imul rsi, r9
    rsi = t121;

    // 0x1806ae102: add rdx, rax
    rdx = v11441;

    // 0x1806ae105: mov r9, qword ptr [rbp - 0x10]
    r9 = v8583;

    // 0x1806ae10d: sub rcx, r8
    rcx = v11467;

    // 0x1806ae110: add rdx, r8
    rdx = v11499;

    // 0x1806ae113: add rsi, rcx
    rsi = v11495;

    // 0x1806ae11b: sub rsi, rcx
    rsi = v11529;

    // 0x1806ae11e: add rdx, rcx
    rdx = v11521;

    // 0x1806ae126: add rdx, rsi
    rdx = v11549;

    // 0x1806ae133: mov rax, qword ptr [rbp - 0x150]
    rax = v3618;

    // 0x1806ae13d: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v2975;

    // 0x1806ae144: sub rsi, rcx
    rsi = t122;

    // 0x1806ae151: add r14, rsi
    r14 = t123;

    // 0x1806ae16b: mov rcx, rax
    rcx = v11571;

    // 0x1806ae171: mov r10, qword ptr [rbp - 0xd8]
    r10 = v9686;

    // 0x1806ae178: mov r11, r10
    r11 = v11621;

    // 0x1806ae17b: or r11, r13
    r11 = v11453;

    // 0x1806ae17e: or r11, r9
    r11 = v11507;

    // 0x1806ae187: mov rax, qword ptr [rbp - 0xb8]
    rax = v9209;

    // 0x1806ae195: add r15, r14
    r15 = v11602;

    // 0x1806ae198: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v2988;

    // 0x1806ae19f: sub rax, r8
    rax = t124;

    // 0x1806ae1a2: mov r14, qword ptr [rbp - 0x80]
    r14 = v5027;

    // 0x1806ae1ad: sub r14, r8
    r14 = t124;

    // 0x1806ae1b0: sub r14, rax
    r14 = v11698;

    // 0x1806ae1b7: add r14, rax
    r14 = v11694;

    // 0x1806ae1ba: add r8, r14
    r8 = v11675;

    // 0x1806ae1c4: mov r13, r10
    r13 = v11621;

    // 0x1806ae1c7: add r14, r8
    r14 = v11726;

    // 0x1806ae1da: imul r12, rcx
    r12 = v11766;

    // 0x1806ae1de: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10097;

    // 0x1806ae1f0: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3147;

    // 0x1806ae1fa: add rsi, r12
    rsi = v11774;

    // 0x1806ae1fd: add rsi, rcx
    rsi = v11810;

    // 0x1806ae200: mov r10, qword ptr [rbp - 0x18]
    r10 = v8504;

    // 0x1806ae208: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3166;

    // 0x1806ae20f: sub rcx, rsi
    rcx = v11832;

    // 0x1806ae212: add rsi, qword ptr [rbp - 0x1d8]
    rsi = v3127;

    // 0x1806ae219: mov r8, rsi
    r8 = v11842;

    // 0x1806ae22d: add rsi, rcx
    rsi = v11854;

    // 0x1806ae230: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3001;

    // 0x1806ae237: mov rax, qword ptr [rbp - 0x158]
    rax = v3558;

    // 0x1806ae23e: sub rcx, rax
    rcx = v11874;

    // 0x1806ae245: add rcx, rax
    rcx = v11876;

    // 0x1806ae248: mov r8, rcx
    r8 = v11890;

    // 0x1806ae24b: mov r9, qword ptr [rbp - 0xe8]
    r9 = v8286;

    // 0x1806ae252: or r9, qword ptr [rbp - 0xf0]
    r9 = t125;

    // 0x1806ae25b: or r9, qword ptr [rbp - 0xf8]
    r9 = t126;

    // 0x1806ae262: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v2673;

    // 0x1806ae269: mov rax, qword ptr [rbp - 0x38]
    rax = v9133;

    // 0x1806ae271: mov rax, qword ptr [rbp - 0x68]
    rax = v8936;

    // 0x1806ae27a: mov rax, qword ptr [rbp - 0x130]
    rax = v9716;

    // 0x1806ae286: mov rax, qword ptr [rbp - 0xa8]
    rax = v10244;

    // 0x1806ae2ba: setne cl
    rcx = t127;

    // 0x1806ae2bd: and ecx, dword ptr [rbp - 0x88]
    rcx = t128;

    // 0x1806ae2c3: mov rax, rcx
    rax = v12035;

    // 0x1806ae2c6: or rax, qword ptr [rbp - 0xd0]
    rax = v12042;

    // 0x1806ae2cd: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v5541;

    // 0x1806ae2d4: imul rax, r9
    rax = t129;

    // 0x1806ae2d8: mov r8, qword ptr [rbp - 0xb0]
    r8 = v10124;

    // 0x1806ae2df: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5027;

    // 0x1806ae2e3: sub r8, rdx
    r8 = v12057;

    // 0x1806ae2e6: lea rsi, [rax + rdx]
    rsi = v12053;

    // 0x1806ae2ea: sub r8, rax
    r8 = t130;

    // 0x1806ae2ed: sub r9, rax
    r9 = t131;

    // 0x1806ae2f0: mov rax, r9
    rax = v12079;

    // 0x1806ae2f3: mov r9, qword ptr [rbp - 0x30]
    r9 = v8596;

    // 0x1806ae2fb: add rsi, r8
    rsi = v12069;

    // 0x1806ae2fe: sub rax, r8
    rax = v12087;

    // 0x1806ae305: add rax, rsi
    rax = v12095;

    // 0x1806ae322: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v3065;

    // 0x1806ae32f: add r8, qword ptr [rbp - 0x170]
    r8 = v12140;

    // 0x1806ae33a: mov r14, r10
    r14 = v11826;

    // 0x1806ae33d: sub rdi, rbx
    rdi = v12150;

    // 0x1806ae340: mov r10, qword ptr [rbp - 0x20]
    r10 = v8556;

    // 0x1806ae348: sub r8, rbx
    r8 = v12158;

    // 0x1806ae34b: sub r8, rdi
    r8 = v12186;

    // 0x1806ae353: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v3185;

    // 0x1806ae35a: sub rsi, rbx
    rsi = v12206;

    // 0x1806ae35d: sub rsi, rdi
    rsi = v12208;

    // 0x1806ae360: sub rsi, r8
    rsi = v12216;

    // 0x1806ae367: add rbx, rax
    rbx = v12136;

    // 0x1806ae36a: add rbx, rdi
    rbx = v12236;

    // 0x1806ae36d: add rbx, r8
    rbx = v12244;

    // 0x1806ae37d: add rax, rsi
    rax = v12262;

    // 0x1806ae388: mov rax, qword ptr [rbp - 0x168]
    rax = v5531;

    // 0x1806ae394: or ecx, eax
    rcx = t132;

    // 0x1806ae39f: and eax, ecx
    rax = t133;

    // 0x1806ae3a1: or rax, r11
    rax = v12318;

    // 0x1806ae3a4: imul rax, qword ptr [rbp - 0x200]
    rax = t134;

    // 0x1806ae3ac: add rax, qword ptr [rbp - 0x60]
    rax = t135;

    // 0x1806ae3b0: mov rdi, qword ptr [rbp - 0x218]
    rdi = v3029;

    // 0x1806ae3c8: mov rsi, qword ptr [rbp - 0x220]
    rsi = v3016;

    // 0x1806ae3ea: mov edi, dword ptr [rbp - 0xe0]
    rdi = t136;

    // 0x1806ae3f0: and edi, dword ptr [rbp - 0xc0]
    rdi = t137;

    // 0x1806ae3f6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2876;

    // 0x1806ae3fd: mov eax, dword ptr [rbp - 0x40]
    rax = t138;

    // 0x1806ae409: mov rax, qword ptr [rbp - 0x78]
    rax = v4890;

    // 0x1806ae40f: mov rdi, rdx
    rdi = v12406;

    // 0x1806ae414: mov rdx, rax
    rdx = v12445;

    // 0x1806ae426: add rdx, rsi
    rdx = v12470;

    // 0x1806ae429: add rax, qword ptr [rbp - 0x208]
    rax = v3344;

    // 0x1806ae451: add rax, qword ptr [rbp - 0xc8]
    rax = t139;

    // 0x1806ae458: mov r8, qword ptr [rbp - 0x28]
    r8 = v9029;

    // 0x1806ae460: mov rsi, qword ptr [rbp - 0x188]
    rsi = v2792;

    // 0x1806ae467: add rax, rsi
    rax = v12541;

    // 0x1806ae484: mov r11, qword ptr [rbp - 0x58]
    r11 = v8928;

    // 0x1806ae48c: add rdx, rcx
    rdx = v12563;

    // 0x1806ae4cc: add rax, qword ptr [rbp - 0x228]
    rax = v2831;

    // 0x1806ae4d3: mov rdi, rax
    rdi = v12636;

    // 0x1806ae4f6: add rax, rdx
    rax = v12662;

    // 0x1806ae4fd: sub rdx, rax
    rdx = v12658;

    // 0x1806ae50a: add rcx, rdx
    rcx = v12684;

    // 0x1806ae511: sub rdx, rcx
    rdx = v12676;

    // 0x1806ae514: mov rsi, rdx
    rsi = v12698;

    // 0x1806ae521: add rdx, rsi
    rdx = v12708;

    // 0x1806ae528: add rax, rdi
    rax = v12644;

    // 0x1806ae52b: add rax, rcx
    rax = v12722;

    // 0x1806ae52e: add rax, rdx
    rax = v12730;

    // 0x1806ae549: pop rbp
    rbp = v2057;

    // 0x181295d10: mov rbp, rsp
    rbp = v12777;

    // 0x181295d13: sub rsp, 0x320
    rsp = 0x7fff001feb10;

    // 0x181295d1a: mov rax, qword ptr [r12]
    rax = v11925;

    // 0x181295d25: mov r13, qword ptr [r12 + 8]
    r13 = v11938;

    // 0x181295d2a: mov rax, qword ptr [r12 + 0x38]
    rax = v11951;

    // 0x181295d36: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x181295d3e: mov r9, qword ptr [r12 + 0x198]
    r9 = v12577;

    // 0x181295d88: mov rcx, rbx
    rcx = v12889;

    // 0x181295d8e: mov rdx, rcx
    rdx = v12893;

    // 0x181295da1: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x181295dbc: add rax, rsi
    rax = v12931;

    // 0x181295dd9: mov rdx, qword ptr [r12 + 0x78]
    rdx = v11964;

    // 0x181295de5: mov rdx, qword ptr [r12 + 0x80]
    rdx = v11561;

    // 0x181295df4: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v11667;

    // 0x181295e03: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v11748;

    // 0x181295e12: mov r11, qword ptr [r12 + 0xf8]
    r11 = v11866;

    // 0x181295e1a: mov r8, qword ptr [r12 + 0x120]
    r8 = v11898;

    // 0x181295e22: mov rdx, qword ptr [r12 + 0x138]
    rdx = v12115;

    // 0x181295e31: mov rdx, qword ptr [r12 + 0x178]
    rdx = v12336;

    // 0x181295e40: mov rdx, qword ptr [r12 + 0x188]
    rdx = v12495;

    // 0x181295e4f: mov rdx, qword ptr [r12 + 0x180]
    rdx = v12487;

    // 0x181295e88: mov rdx, rcx
    rdx = v12893;

    // 0x181295ea2: add rax, rsi
    rax = v13131;

    // 0x181295eb3: mov r10, r8
    r10 = v13018;

    // 0x181295ef5: add rax, rsi
    rax = v13224;

    // 0x181295eff: mov rdx, r13
    rdx = v12812;

    // 0x181295f02: sub rdx, rbx
    rdx = t140;

    // 0x181295f09: mov rdx, qword ptr [rdx + rbx]
    rdx = v3016;

    // 0x181295f22: add rdx, r11
    rdx = v13016;

    // 0x181295f40: mov rdx, rcx
    rdx = v12893;

    // 0x181295f5a: add rax, rsi
    rax = v13355;

    // 0x181295f78: mov r11, r9
    r11 = v12829;

    // 0x181295f7b: mov rdx, rcx
    rdx = v12893;

    // 0x181295f95: add rax, rsi
    rax = v13415;

    // 0x181295fb3: mov rdx, rcx
    rdx = v12893;

    // 0x181295fcd: mov r13, r15
    r13 = v12827;

    // 0x181295fd0: add rax, rsi
    rax = v13485;

    // 0x181295fe0: mov rsi, rcx
    rsi = v12893;

    // 0x181295fe6: mov r8, rdx
    r8 = v13505;

    // 0x181296004: mov rdx, rsi
    rdx = v13537;

    // 0x18129601b: mov r15, rsi
    r15 = v13572;

    // 0x18129606a: movq xmm1, r9
    zmm1 = 0x0;

    // 0x1812960a4: add rax, rdx
    rax = v13732;

    // 0x1812960c3: mov rdx, rdi
    rdx = v12921;

    // 0x1812960cd: mov rcx, rdi
    rcx = v12921;

    // 0x181296128: add rcx, rsi
    rcx = v13897;

    // 0x18129612f: mov rdx, qword ptr [rax + rbx]
    rdx = v3016;

    // 0x1812961cd: mov rcx, rdx
    rcx = v13917;

    // 0x1812961d4: mov rax, r14
    rax = v13936;

    // 0x18129628f: mov r13, qword ptr [rbp - 0x70]
    r13 = v13921;

    // 0x181296304: mov r10, qword ptr [rbp - 0xc8]
    r10 = v13917;

    // 0x181296313: mov r8, r14
    r8 = v13936;

    // 0x1812963fe: mov rsi, qword ptr [rbp - 0x30]
    rsi = v14461;

    // 0x181296402: mov r15, qword ptr [rbp - 0x18]
    r15 = v14512;

    // 0x181296420: or rdi, rsi
    rdi = v15024;

    // 0x18129643d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v13921;

    // 0x181296475: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v13917;

    // 0x181296533: mov rdx, rcx
    rdx = v15452;

    // 0x181296545: mov rcx, qword ptr [rbp - 0x38]
    rcx = v15078;

    // 0x181296554: mov rcx, r8
    rcx = v15499;

    // 0x181296565: mov rdi, qword ptr [rbp - 0x120]
    rdi = v15031;

    // 0x18129656f: or rdi, rcx
    rdi = v15514;

    // 0x18129657c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v13921;

    // 0x1812965b5: btr rdi, 0x3f
    rdi = v15532;

    // 0x1812965ba: mov rcx, qword ptr [rbp - 0x48]
    rcx = v13974;

    // 0x1812965c8: mov rdx, rcx
    rdx = v15645;

    // 0x1812965e6: add rcx, rax
    rcx = v15665;

    // 0x1812965f1: add rcx, rdx
    rcx = v15661;

    // 0x18129661a: mov rax, rcx
    rax = v15715;

    // 0x181296620: mov r12, qword ptr [rbp - 0x88]
    r12 = v13003;

    // 0x181296627: sub r15d, r12d
    r15 = t141;

    // 0x18129662a: mov esi, r12d
    rsi = t142;

    // 0x18129662d: neg esi
    rsi = t143;

    // 0x181296634: and esi, ecx
    rsi = t144;

    // 0x181296636: and r15d, ecx
    r15 = t145;

    // 0x18129663e: mov rdx, rax
    rdx = v15740;

    // 0x181296641: mov r8, rax
    r8 = v15740;

    // 0x18129664f: mov r9, r12
    r9 = v15744;

    // 0x181296652: shr r9, 0x15
    r9 = t146;

    // 0x18129665a: setne al
    rax = t147;

    // 0x181296662: seta cl
    rcx = t148;

    // 0x181296665: add r9d, eax
    r9 = t149;

    // 0x18129666a: sub esi, r9d
    rsi = t150;

    // 0x18129666d: add esi, ecx
    rsi = t151;

    // 0x18129666f: mov edi, esi
    rdi = t151;

    // 0x181296671: shl rsi, 0x15
    rsi = t152;

    // 0x181296675: or r15, rsi
    r15 = t153;

    // 0x181296678: neg r9d
    r9 = t154;

    // 0x18129667b: and r9d, ebx
    r9 = t155;

    // 0x18129667e: and edi, ebx
    rdi = t156;

    // 0x181296680: mov rsi, r8
    rsi = v15789;

    // 0x181296687: mov r11, r12
    r11 = v15744;

    // 0x18129668a: shr r11, 0x2a
    r11 = t157;

    // 0x18129668e: add edx, ecx
    rdx = t158;

    // 0x181296699: sete r10b
    r10 = t159;

    // 0x18129669d: mov r8d, r10d
    r8 = t160;

    // 0x1812966a0: and r8d, ecx
    r8 = t161;

    // 0x1812966a8: seta bl
    rbx = t162;

    // 0x1812966ab: or r8d, ebx
    r8 = t163;

    // 0x1812966b5: setne dl
    rdx = t164;

    // 0x1812966b8: sete dil
    rdi = t165;

    // 0x1812966bc: mov r9d, edi
    r9 = t166;

    // 0x1812966bf: and r9d, eax
    r9 = t167;

    // 0x1812966c2: or r9d, edx
    r9 = t168;

    // 0x1812966c5: add r9d, r11d
    r9 = t169;

    // 0x1812966cb: sub r14d, r9d
    r14 = t170;

    // 0x1812966ce: add r14d, r8d
    r14 = t171;

    // 0x1812966d1: mov r11d, r14d
    r11 = t171;

    // 0x1812966d4: shl r14, 0x2a
    r14 = t172;

    // 0x1812966e2: and r15, r13
    r15 = t173;

    // 0x1812966e5: or r15, r14
    r15 = t174;

    // 0x1812966e8: and r10b, cl
    r10 = t175;

    // 0x1812966eb: or bl, r10b
    rbx = t176;

    // 0x1812966ee: add r8d, esi
    r8 = t163;

    // 0x1812966f1: neg r9d
    r9 = t177;

    // 0x1812966f9: and r9d, ecx
    r9 = t178;

    // 0x1812966fc: and r11d, ecx
    r11 = t179;

    // 0x1812966ff: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v15740;

    // 0x181296711: shr r12, 0x3f
    r12 = t180;

    // 0x181296715: xor r12d, ecx
    r12 = t181;

    // 0x18129671f: sete cl
    rcx = t182;

    // 0x181296722: and cl, bl
    rcx = t183;

    // 0x181296727: seta bl
    rbx = t184;

    // 0x18129672a: and dil, al
    rdi = t185;

    // 0x18129672d: or dl, dil
    rdx = t186;

    // 0x181296730: or bl, cl
    rbx = t187;

    // 0x181296735: setne al
    rax = t188;

    // 0x181296738: sete cl
    rcx = t189;

    // 0x18129673b: and cl, dl
    rcx = t190;

    // 0x18129673d: or cl, al
    rcx = t191;

    // 0x18129673f: xor cl, r12b
    rcx = t192;

    // 0x181296742: xor cl, bl
    rcx = t193;

    // 0x181296744: movzx eax, cl
    rax = t194;

    // 0x181296747: shl rax, 0x3f
    rax = t195;

    // 0x18129674b: mov rcx, r15
    rcx = v16091;

    // 0x18129674e: btr rcx, 0x3f
    rcx = t196;

    // 0x181296753: or rcx, rax
    rcx = t197;

    // 0x181296760: mov rsi, rcx
    rsi = v16284;

    // 0x181296763: mov r11, rcx
    r11 = v16284;

    // 0x181296766: xor rsi, rdx
    rsi = t198;

    // 0x181296769: imul rsi, rdx
    rsi = t199;

    // 0x18129676d: mov rax, rsi
    rax = v16304;

    // 0x181296770: shr rax, 0x3c
    rax = t200;

    // 0x181296774: mov r14, qword ptr [rbp - 0xe8]
    r14 = v13389;

    // 0x181296786: mov rdi, rsi
    rdi = v16304;

    // 0x18129678c: shr rdi, cl
    rdi = t201;

    // 0x18129678f: mov ecx, eax
    rcx = t202;

    // 0x181296791: shr rdi, cl
    rdi = t203;

    // 0x18129679e: mov r9, r11
    r9 = v16295;

    // 0x1812967a1: xor r9, r8
    r9 = t204;

    // 0x1812967a4: imul r9, r8
    r9 = t205;

    // 0x1812967a8: mov rax, r9
    rax = v16368;

    // 0x1812967ab: shr rax, 0x3c
    rax = t206;

    // 0x1812967af: mov rbx, r9
    rbx = v16368;

    // 0x1812967b5: shr rbx, cl
    rbx = t207;

    // 0x1812967b8: mov ecx, eax
    rcx = t208;

    // 0x1812967ba: shr rbx, cl
    rbx = t209;

    // 0x1812967bd: xor rdi, rsi
    rdi = t210;

    // 0x1812967c0: imul rdi, rdx
    rdi = t211;

    // 0x1812967c4: xor rbx, r9
    rbx = t212;

    // 0x1812967c7: imul rbx, r8
    rbx = t213;

    // 0x1812967cb: xor rdi, rbx
    rdi = t214;

    // 0x1812967ce: mov r8, rbx
    r8 = v16420;

    // 0x1812967e0: sete cl
    rcx = t215;

    // 0x1812967e3: mov ebx, ecx
    rbx = t216;

    // 0x1812967f5: mov rsi, r11
    rsi = v16295;

    // 0x1812967f8: xor rsi, rdx
    rsi = t217;

    // 0x1812967fb: imul rsi, rdx
    rsi = t218;

    // 0x1812967ff: mov rax, rsi
    rax = v16473;

    // 0x181296802: shr rax, 0x3c
    rax = t219;

    // 0x181296806: mov rdi, rsi
    rdi = v16473;

    // 0x18129680c: shr rdi, cl
    rdi = t220;

    // 0x18129680f: mov ecx, eax
    rcx = t221;

    // 0x181296811: shr rdi, cl
    rdi = t222;

    // 0x181296814: xor rdi, rsi
    rdi = t223;

    // 0x181296817: imul rdi, rdx
    rdi = t224;

    // 0x18129681b: xor rdi, r8
    rdi = t225;

    // 0x18129681e: mov r9, r8
    r9 = v16431;

    // 0x181296837: sete cl
    rcx = t226;

    // 0x18129683a: mov r8d, ecx
    r8 = t227;

    // 0x18129684d: mov rsi, r11
    rsi = v16295;

    // 0x181296850: xor rsi, rdx
    rsi = t228;

    // 0x181296853: imul rsi, rdx
    rsi = t229;

    // 0x181296857: mov rax, rsi
    rax = v16578;

    // 0x18129685a: shr rax, 0x3c
    rax = t230;

    // 0x18129685e: mov rdi, rsi
    rdi = v16578;

    // 0x181296864: shr rdi, cl
    rdi = t231;

    // 0x181296867: mov ecx, eax
    rcx = t232;

    // 0x181296869: shr rdi, cl
    rdi = t233;

    // 0x18129686c: xor rdi, rsi
    rdi = t234;

    // 0x18129686f: imul rdi, rdx
    rdi = t235;

    // 0x181296873: mov eax, r8d
    rax = t227;

    // 0x181296876: and eax, ebx
    rax = t236;

    // 0x181296878: mov r12, rax
    r12 = v16626;

    // 0x18129687b: xor rdi, r9
    rdi = t237;

    // 0x18129688d: sete cl
    rcx = t238;

    // 0x181296890: mov r9, rcx
    r9 = v16659;

    // 0x1812968ab: mov rdx, r11
    rdx = v16295;

    // 0x1812968ae: xor rdx, rax
    rdx = t239;

    // 0x1812968b1: imul rdx, rax
    rdx = t240;

    // 0x1812968b5: mov rsi, rdx
    rsi = v16696;

    // 0x1812968b8: shr rsi, 0x3c
    rsi = t241;

    // 0x1812968bc: mov rdi, rdx
    rdi = v16696;

    // 0x1812968c6: shr rdi, cl
    rdi = t242;

    // 0x1812968c9: mov ecx, esi
    rcx = t243;

    // 0x1812968cb: shr rdi, cl
    rdi = t244;

    // 0x1812968ce: xor edx, edi
    rdx = t245;

    // 0x1812968d0: imul eax, edx
    rax = t246;

    // 0x1812968dd: mov rdx, r11
    rdx = v16295;

    // 0x1812968e0: xor rdx, rsi
    rdx = t247;

    // 0x1812968e3: imul rdx, rsi
    rdx = t248;

    // 0x1812968e7: mov rdi, rdx
    rdi = v16758;

    // 0x1812968ea: shr rdi, 0x3c
    rdi = t249;

    // 0x1812968ee: mov r8, rdx
    r8 = v16758;

    // 0x1812968f4: shr r8, cl
    r8 = t250;

    // 0x1812968f7: mov ecx, edi
    rcx = t251;

    // 0x1812968f9: shr r8, cl
    r8 = t252;

    // 0x1812968fc: xor edx, r8d
    rdx = t253;

    // 0x1812968ff: imul esi, edx
    rsi = t254;

    // 0x181296902: xor esi, eax
    rsi = t255;

    // 0x18129691e: xor sil, 0xb6
    rsi = t256;

    // 0x181296922: add sil, 0x6d
    rsi = t257;

    // 0x181296926: mov ecx, esi
    rcx = t258;

    // 0x181296928: shl rdx, cl
    rdx = t259;

    // 0x18129692b: mov ebx, edx
    rbx = t260;

    // 0x181296932: and ebx, eax
    rbx = t261;

    // 0x181296934: mov esi, edx
    rsi = t262;

    // 0x181296936: mov r15, rdx
    r15 = v16850;

    // 0x181296942: and esi, eax
    rsi = t263;

    // 0x181296944: mov r11d, esi
    r11 = t263;

    // 0x18129694e: mov edi, esi
    rdi = t263;

    // 0x18129695d: mov edx, ebx
    rdx = t261;

    // 0x18129695f: shr edx, 0xa
    rdx = t264;

    // 0x181296962: mov r13d, edx
    r13 = t264;

    // 0x181296976: and r12d, r9d
    r12 = t265;

    // 0x18129698d: mov r14d, edx
    r14 = t264;

    // 0x181296996: mov r8d, edx
    r8 = t264;

    // 0x1812969a0: mov r10d, esi
    r10 = t263;

    // 0x1812969a6: mov eax, esi
    rax = t263;

    // 0x1812969b9: mov r12, r15
    r12 = v16873;

    // 0x1812969bc: shr r12, 0x14
    r12 = t266;

    // 0x1812969c0: mov eax, r12d
    rax = t267;

    // 0x1812969c8: and eax, esi
    rax = t268;

    // 0x1812969cf: and r12d, esi
    r12 = t269;

    // 0x1812969d2: mov r15d, r12d
    r15 = t269;

    // 0x1812969f8: mov esi, r10d
    rsi = t263;

    // 0x181296a11: shr eax, 0xa
    rax = t270;

    // 0x181296a14: mov r10d, eax
    r10 = t270;

    // 0x181296a17: mov esi, eax
    rsi = t270;

    // 0x181296a36: mov eax, r14d
    rax = t264;

    // 0x181296a65: mov r11, qword ptr [rbp - 0x120]
    r11 = v16992;

    // 0x181296a8d: mov rax, qword ptr [rbp - 0x148]
    rax = v17106;

    // 0x181296ac3: mov rax, qword ptr [rbp - 0x70]
    rax = v13921;

    // 0x181296aea: mov rdi, rax
    rdi = v17514;

    // 0x181296af4: mov r9, qword ptr [rbp - 0x20]
    r9 = v16850;

    // 0x181296af8: shr r9, 0x28
    r9 = t271;

    // 0x181296b01: and ecx, r9d
    rcx = t272;

    // 0x181296b09: and r9d, ebx
    r9 = t273;

    // 0x181296b0c: mov rax, qword ptr [rbp - 0x30]
    rax = v14461;

    // 0x181296b20: mov edx, esi
    rdx = t270;

    // 0x181296b2c: mov edi, dword ptr [rbp - 0x18]
    rdi = t263;

    // 0x181296b2f: mov eax, edi
    rax = t263;

    // 0x181296b43: mov ebx, dword ptr [rbp - 0x88]
    rbx = t264;

    // 0x181296b49: mov r15d, ebx
    r15 = t264;

    // 0x181296b57: mov rsi, qword ptr [rbp - 0x50]
    rsi = v17084;

    // 0x181296b5b: mov r8d, esi
    r8 = t269;

    // 0x181296b7a: mov edx, r9d
    rdx = t273;

    // 0x181296b8a: shr ecx, 0xa
    rcx = t274;

    // 0x181296ba6: mov rax, qword ptr [rbp - 0x48]
    rax = v17197;

    // 0x181296bb1: mov ecx, esi
    rcx = t269;

    // 0x181296bc5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v17147;

    // 0x181296bfe: mov ecx, r9d
    rcx = t273;

    // 0x181296c17: mov ecx, dword ptr [rbp - 0x40]
    rcx = t270;

    // 0x181296c30: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v17239;

    // 0x181296c72: mov r9, qword ptr [rbp - 0x148]
    r9 = v17106;

    // 0x181296cf7: mov rcx, qword ptr [rbp - 0x158]
    rcx = v17687;

    // 0x181296d03: mov r11, qword ptr [rbp - 0x1d8]
    r11 = v17854;

    // 0x181296d0f: mov rdx, qword ptr [rbp - 0x150]
    rdx = v17728;

    // 0x181296d16: mov rsi, qword ptr [rbp - 0x48]
    rsi = v17748;

    // 0x181296d1e: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v17783;

    // 0x181296d25: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v17898;

    // 0x181296d2e: mov r10, qword ptr [rbp - 0x1d0]
    r10 = v17931;

    // 0x181296d62: mov rsi, rdx
    rsi = v18367;

    // 0x181296d75: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17560;

    // 0x181296d7b: mov r9, rax
    r9 = v18397;

    // 0x181296dbd: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v17514;

    // 0x181296ddc: mov rax, qword ptr [rbp - 0x50]
    rax = v17084;

    // 0x181296deb: mov rax, qword ptr [rbp - 0x78]
    rax = v17551;

    // 0x181296df7: mov eax, dword ptr [rbp - 0xe0]
    rax = t274;

    // 0x181296e07: mov eax, dword ptr [rbp - 0x40]
    rax = t270;

    // 0x181296e14: mov eax, dword ptr [rbp - 0x88]
    rax = t264;

    // 0x181296e27: mov eax, dword ptr [rbp - 0x18]
    rax = t263;

    // 0x181296e34: mov rax, qword ptr [rbp - 0x20]
    rax = v16850;

    // 0x181296e38: shr rax, 0x3c
    rax = t275;

    // 0x181296e4e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v15078;

    // 0x181296e76: mov rax, qword ptr [rbp - 0x68]
    rax = v17768;

    // 0x181296e8f: mov rcx, qword ptr [rbp - 0x228]
    rcx = v17614;

    // 0x181296eb4: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v17643;

    // 0x181296ecb: mov r10, qword ptr [rbp - 0x150]
    r10 = v17728;

    // 0x181296ed2: mov rdi, qword ptr [rbp - 0x158]
    rdi = v17687;

    // 0x181296ef8: mov r14, qword ptr [rbp - 0x1f0]
    r14 = v17783;

    // 0x181296f24: mov rsi, qword ptr [rbp - 0x80]
    rsi = v17803;

    // 0x181296f38: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v17951;

    // 0x181296f66: mov r9, qword ptr [rbp - 0x48]
    r9 = v17748;

    // 0x181296fe8: mov r8, qword ptr [rbp - 0x78]
    r8 = v18557;

    // 0x181297010: mov rcx, qword ptr [rbp - 0x68]
    rcx = v18744;

    // 0x181297065: mov rsi, rcx
    rsi = v19458;

    // 0x181297072: mov r14, qword ptr [rbp - 0x38]
    r14 = v18671;

    // 0x18129708a: mov r9, qword ptr [rbp - 0x118]
    r9 = v18430;

    // 0x181297094: or r9, rcx
    r9 = v19502;

    // 0x1812970df: mov rdx, rcx
    rdx = v19620;

    // 0x1812970e6: mov rbx, r9
    rbx = v19520;

    // 0x1812970e9: btr rbx, 0x3f
    rbx = v19631;

    // 0x1812970f8: add rbx, rdx
    rbx = v19638;

    // 0x1812970fb: mov r11, qword ptr [rbp - 0x58]
    r11 = v16965;

    // 0x1812970ff: imul rbx, r11
    rbx = t276;

    // 0x181297103: mov r13, qword ptr [rbp - 0x240]
    r13 = v15721;

    // 0x18129710a: add rbx, r13
    rbx = t277;

    // 0x18129710d: mov r12, qword ptr [rbp - 0xf0]
    r12 = v12887;

    // 0x18129711f: mov r10, qword ptr [rbp - 0x290]
    r10 = v12812;

    // 0x18129712a: mov rdx, qword ptr [rbp - 0x238]
    rdx = v17438;

    // 0x181297131: mov rsi, qword ptr [rbp - 0x230]
    rsi = v17458;

    // 0x181297148: mov rbx, qword ptr [rbp - 0x30]
    rbx = v17560;

    // 0x181297154: mov rdi, rbx
    rdi = v19745;

    // 0x18129715b: or rdx, rdi
    rdx = v19711;

    // 0x18129717a: or rdx, rdi
    rdx = v19822;

    // 0x181297193: btr rdx, 0x3f
    rdx = v19829;

    // 0x1812971a2: add rdx, rax
    rdx = v19873;

    // 0x1812971a5: imul rdx, r11
    rdx = t278;

    // 0x1812971a9: add rdx, r13
    rdx = t279;

    // 0x1812971be: mov r8, qword ptr [rbp - 0xe8]
    r8 = v13389;

    // 0x1812971e0: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v15740;

    // 0x1812971e7: mov r9, rsi
    r9 = v19956;

    // 0x1812971ee: mov rax, rsi
    rax = v19956;

    // 0x181297206: sub rcx, rsi
    rcx = v19986;

    // 0x181297231: mov rbx, rsi
    rbx = v19956;

    // 0x181297234: mov r14, rsi
    r14 = v19956;

    // 0x181297237: xor rbx, r11
    rbx = v20057;

    // 0x18129723e: mov rsi, rbx
    rsi = v20070;

    // 0x181297250: mov r10, rbx
    r10 = v20070;

    // 0x18129725e: mov r13, qword ptr [rbp - 0x248]
    r13 = v16149;

    // 0x18129727f: mov rbx, r14
    rbx = v20061;

    // 0x181297282: xor rbx, r11
    rbx = v20149;

    // 0x181297289: mov rsi, rbx
    rsi = v20160;

    // 0x181297290: mov r9, rbx
    r9 = v20160;

    // 0x1812972bf: mov rbx, r14
    rbx = v20061;

    // 0x1812972c2: mov r12, r14
    r12 = v20061;

    // 0x1812972c5: xor rbx, r10
    rbx = v20220;

    // 0x1812972cc: mov rsi, rbx
    rsi = v20233;

    // 0x1812972d3: mov r14, rbx
    r14 = v20233;

    // 0x181297305: mov rbx, r12
    rbx = v20224;

    // 0x181297308: xor rbx, r11
    rbx = v20300;

    // 0x18129730f: mov rsi, rbx
    rsi = v20311;

    // 0x181297316: mov r14, rbx
    r14 = v20311;

    // 0x181297321: shr r14, cl
    r14 = v20328;

    // 0x181297345: mov r11, r8
    r11 = v19918;

    // 0x181297355: mov rsi, qword ptr [rbp - 0x288]
    rsi = v14431;

    // 0x18129735c: mov r9, qword ptr [rbp - 0x280]
    r9 = v14411;

    // 0x181297372: mov rax, qword ptr [rbp - 8]
    rax = v19927;

    // 0x181297379: imul rcx, rax
    rcx = v20465;

    // 0x18129738c: mov r10, qword ptr [rbp - 0x270]
    r10 = v14984;

    // 0x18129739d: mov r9, r10
    r9 = v20513;

    // 0x1812973a4: or rsi, r9
    rsi = v20479;

    // 0x1812973d3: or rsi, r9
    rsi = v20584;

    // 0x1812973e4: mov r8, qword ptr [rbp - 0x250]
    r8 = v15673;

    // 0x1812973f6: btr rsi, 0x3f
    rsi = v20591;

    // 0x1812973fb: or rsi, r9
    rsi = v20633;

    // 0x18129740b: mov r11, qword ptr [rbp - 0xd0]
    r11 = v13493;

    // 0x18129742e: imul r10, qword ptr [rbp - 0x58]
    r10 = t280;

    // 0x181297433: add rdi, r10
    rdi = t281;

    // 0x181297458: mov rcx, qword ptr [rdi + rcx]
    rcx = v3363;

    // 0x18129746a: sub rdi, rcx
    rdi = v20769;

    // 0x18129746d: mov r13, qword ptr [rbp - 0x70]
    r13 = v13921;

    // 0x181297471: mov rsi, r13
    rsi = v20779;

    // 0x181297486: lea rcx, [r8 + r13]
    rcx = v20801;

    // 0x1812974a5: mov r12, qword ptr [rbp - 0x90]
    r12 = v15552;

    // 0x1812974c0: mov r10, r13
    r10 = v20779;

    // 0x1812974c3: xor r10, r9
    r10 = v20871;

    // 0x1812974ca: mov rsi, r10
    rsi = v20882;

    // 0x1812974d1: mov r11, r10
    r11 = v20882;

    // 0x1812974f0: mov rbx, r13
    rbx = v20779;

    // 0x1812974f3: xor rbx, r10
    rbx = v20926;

    // 0x1812974fa: mov rsi, rbx
    rsi = v20937;

    // 0x181297501: mov r9, rbx
    r9 = v20937;

    // 0x181297533: mov rbx, r13
    rbx = v20779;

    // 0x181297536: xor rbx, r11
    rbx = v20999;

    // 0x18129753d: mov rsi, rbx
    rsi = v21010;

    // 0x181297544: mov r14, rbx
    r14 = v21010;

    // 0x181297573: mov r14, r13
    r14 = v20779;

    // 0x181297576: xor r14, rbx
    r14 = v21070;

    // 0x18129757d: mov rsi, r14
    rsi = v21081;

    // 0x181297584: mov r15, r14
    r15 = v21081;

    // 0x1812975c9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v20725;

    // 0x1812975d0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v20756;

    // 0x1812975d7: sub rcx, rsi
    rcx = v21200;

    // 0x1812975da: add rcx, rax
    rcx = v21204;

    // 0x1812975e1: sub rcx, rdi
    rcx = v21212;

    // 0x1812975e4: add rdi, rsi
    rdi = v21202;

    // 0x1812975e7: imul rcx, qword ptr [rbp - 0x30]
    rcx = v21224;

    // 0x1812975f3: sub r14, rdi
    r14 = v21244;

    // 0x1812975f6: add rdi, rcx
    rdi = v21240;

    // 0x181297600: mov rcx, qword ptr [rbp - 8]
    rcx = v19927;

    // 0x18129761c: mov r10, qword ptr [rbp - 0x128]
    r10 = v13537;

    // 0x181297623: sub r10, rcx
    r10 = v21305;

    // 0x181297626: add rcx, qword ptr [rbp - 0x298]
    rcx = v13572;

    // 0x18129763b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v13389;

    // 0x181297645: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v13493;

    // 0x181297673: mov r9, qword ptr [rbp - 0x2a8]
    r9 = v13184;

    // 0x181297691: add r11, rsi
    r11 = v21347;

    // 0x181297698: sub rax, rsi
    rax = v21404;

    // 0x1812976a8: mov rbx, rcx
    rbx = v21445;

    // 0x1812976b5: mov rdi, r13
    rdi = v20779;

    // 0x1812976b8: mov r11, r13
    r11 = v20779;

    // 0x1812976bb: xor r11, r9
    r11 = v21455;

    // 0x1812976c2: mov rsi, r11
    rsi = v21468;

    // 0x1812976c9: mov rax, r11
    rax = v21468;

    // 0x1812976d7: imul rdx, qword ptr [rbp - 0x58]
    rdx = t282;

    // 0x1812976dc: add rbx, rdx
    rbx = t283;

    // 0x1812976df: mov r15, rbx
    r15 = v21505;

    // 0x1812976f3: mov r9, r13
    r9 = v20779;

    // 0x1812976f6: xor r9, rdx
    r9 = v21526;

    // 0x1812976fd: mov rsi, r9
    rsi = v21537;

    // 0x181297704: mov r11, r9
    r11 = v21537;

    // 0x181297733: mov r11, r13
    r11 = v20779;

    // 0x181297736: xor r11, rdx
    r11 = v21597;

    // 0x18129773d: mov rsi, r11
    rsi = v21608;

    // 0x181297744: mov rbx, r11
    rbx = v21608;

    // 0x181297769: mov rsi, rcx
    rsi = v21661;

    // 0x18129776c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12887;

    // 0x181297794: mov r13, r12
    r13 = v21194;

    // 0x1812977b1: mov r11, rdi
    r11 = v21457;

    // 0x1812977b4: xor r11, r9
    r11 = v21741;

    // 0x1812977bb: mov rsi, r11
    rsi = v21752;

    // 0x1812977c2: mov rbx, r11
    rbx = v21752;

    // 0x1812977f7: mov r10, rcx
    r10 = v21834;

    // 0x181297804: xor rdi, r9
    rdi = v21838;

    // 0x18129780b: mov rsi, rdi
    rsi = v21847;

    // 0x181297812: mov rbx, rdi
    rbx = v21847;

    // 0x181297820: mov rcx, qword ptr [rbp - 0x28]
    rcx = v21254;

    // 0x181297824: movdqu xmm0, xmmword ptr [r14 + rcx]
    zmm0 = 0x0;

    // 0x18129782a: mov rsi, r10
    rsi = v21836;

    // 0x181297865: add rdx, r15
    rdx = v21924;

    // 0x181297873: sub r15, rdx
    r15 = v21949;

    // 0x181297876: mov rdx, r15
    rdx = v21976;

    // 0x181297879: mov rax, qword ptr [rbp - 0x30]
    rax = v20450;

    // 0x18129788d: mov rdi, r15
    rdi = v21976;

    // 0x181297890: sub rdi, rdx
    rdi = v22012;

    // 0x1812978a4: add rax, rdi
    rax = v22035;

    // 0x1812978ab: mov r11, rdi
    r11 = v22014;

    // 0x1812978ae: sub r11, rax
    r11 = v22049;

    // 0x1812978b1: mov rdx, rax
    rdx = v22045;

    // 0x1812978c5: mov rax, qword ptr [rbp - 0x260]
    rax = v16295;

    // 0x1812978cc: xor rax, rbx
    rax = t284;

    // 0x1812978cf: imul rax, rbx
    rax = t285;

    // 0x1812978d3: mov rsi, rax
    rsi = v22083;

    // 0x1812978d6: shr rsi, 0x3c
    rsi = t286;

    // 0x1812978da: mov r14, rax
    r14 = v22083;

    // 0x1812978e4: shr r14, cl
    r14 = t287;

    // 0x1812978e7: mov ecx, esi
    rcx = t288;

    // 0x1812978e9: shr r14, cl
    r14 = t289;

    // 0x1812978f6: add r10, r11
    r10 = v22119;

    // 0x1812978f9: xor r14, rax
    r14 = t290;

    // 0x1812978fc: imul r14, rbx
    r14 = t291;

    // 0x181297900: xor r14, qword ptr [rbp - 0x278]
    r14 = t292;

    // 0x18129790e: mov rax, qword ptr [rbp - 0xe8]
    rax = v13389;

    // 0x181297915: mov r8, qword ptr [rbp - 0xf0]
    r8 = v12887;

    // 0x181297927: add rdi, r14
    rdi = v22140;

    // 0x18129792a: sub rdi, rdx
    rdi = v22184;

    // 0x18129792d: sub rdi, r10
    rdi = v22192;

    // 0x18129793a: add r12, rdi
    r12 = t293;

    // 0x181297947: mov rdx, qword ptr [rbp - 0x70]
    rdx = v13921;

    // 0x18129794b: mov rbx, rdx
    rbx = v22220;

    // 0x18129794e: xor rbx, r11
    rbx = v22218;

    // 0x181297955: mov rsi, rbx
    rsi = v22231;

    // 0x18129795c: mov rdi, rbx
    rdi = v22231;

    // 0x18129796a: xor rdi, rbx
    rdi = v22231;

    // 0x18129797b: mov rsi, rdx
    rsi = v22220;

    // 0x18129797e: xor rsi, r11
    rsi = v22275;

    // 0x181297985: mov r14, rsi
    r14 = v22286;

    // 0x18129798c: mov rbx, rsi
    rbx = v22286;

    // 0x181297998: shr rbx, cl
    rbx = v22303;

    // 0x1812979a2: mov rax, qword ptr [rbp - 0x58]
    rax = v16965;

    // 0x1812979d2: mov rsi, rdx
    rsi = v22220;

    // 0x1812979d5: xor rsi, rbx
    rsi = v22380;

    // 0x1812979dc: mov rax, rsi
    rax = v22391;

    // 0x1812979e3: mov r14, rsi
    r14 = v22391;

    // 0x1812979ee: shr r14, cl
    r14 = v22408;

    // 0x1812979f1: mov rax, qword ptr [rbp - 8]
    rax = v21315;

    // 0x1812979f5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v21676;

    // 0x181297a29: mov rbx, rdx
    rbx = v22220;

    // 0x181297a2c: xor rbx, rax
    rbx = v22484;

    // 0x181297a33: mov rsi, rbx
    rsi = v22495;

    // 0x181297a3a: mov r14, rbx
    r14 = v22495;

    // 0x181297a48: xor r14, rbx
    r14 = v22495;

    // 0x181297a66: mov rax, qword ptr [rbp - 0x48]
    rax = v21416;

    // 0x181297a6a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v21691;

    // 0x181297a6e: mov rax, qword ptr [rcx + rax]
    rax = v3363;

    // 0x181297a84: mov rbx, rax
    rbx = v22584;

    // 0x181297a91: xor rdx, rax
    rdx = v22593;

    // 0x181297a98: mov rsi, rdx
    rsi = v22602;

    // 0x181297a9f: mov r14, rdx
    r14 = v22602;

    // 0x181297ab0: xor r14, rdx
    r14 = v22602;

    // 0x181297ac1: add r15, r14
    r15 = v22653;

    // 0x181297ac4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v21988;

    // 0x181297acb: sub r15, rcx
    r15 = v22671;

    // 0x181297ace: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v22045;

    // 0x181297ad5: sub r15, rdx
    r15 = v22681;

    // 0x181297ad8: sub r15, r10
    r15 = v22691;

    // 0x181297adb: sub r15, r12
    r15 = v22699;

    // 0x181297aeb: add r13, qword ptr [rbp - 0x200]
    r13 = v12799;

    // 0x181297af2: add r13, qword ptr [rbp - 0xb0]
    r13 = v22725;

    // 0x181297af9: add r13, rcx
    r13 = v22733;

    // 0x181297afc: add r13, rdx
    r13 = v22741;

    // 0x181297aff: add r13, r10
    r13 = v22749;

    // 0x181297b02: add r13, r12
    r13 = v22757;

    // 0x181297b1a: add rcx, rax
    rcx = v22775;

    // 0x181297b21: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v12814;

    // 0x181297b28: mov r8, qword ptr [rbp - 0x128]
    r8 = v22567;

    // 0x181297b2f: sub rdx, r8
    rdx = v22817;

    // 0x181297b40: mov rsi, qword ptr [rbp - 0x58]
    rsi = v22332;

    // 0x181297b44: or rsi, rbx
    rsi = v22635;

    // 0x181297b47: mov rcx, qword ptr [rbp - 0x130]
    rcx = v12857;

    // 0x181297b4e: or rcx, rax
    rcx = v22858;

    // 0x181297b51: or rcx, rsi
    rcx = v22860;

    // 0x181297b54: mov r11, rsi
    r11 = v22851;

    // 0x181297b5b: imul rcx, rdx
    rcx = v22821;

    // 0x181297b5f: mov rdi, rcx
    rdi = v22887;

    // 0x181297b62: mov rsi, r8
    rsi = v22819;

    // 0x181297b65: mov rcx, r8
    rcx = v22819;

    // 0x181297b68: mov r8, qword ptr [rbp - 0x168]
    r8 = v12990;

    // 0x181297b76: lea rax, [rsi + r8]
    rax = v22897;

    // 0x181297b7a: mov r10, rsi
    r10 = v22893;

    // 0x181297b7d: mov rcx, rax
    rcx = v22908;

    // 0x181297b80: sub rax, rdx
    rax = v22908;

    // 0x181297b83: mov rdx, r8
    rdx = v22897;

    // 0x181297b90: add rdi, r10
    rdi = v22891;

    // 0x181297b9a: mov rsi, r8
    rsi = v22897;

    // 0x181297bad: mov rdi, r8
    rdi = v22897;

    // 0x181297bcb: or r10, rax
    r10 = 0x35139097fb820e86;

    // 0x181297bce: mov rax, r10
    rax = v23044;

    // 0x181297bd1: mov rsi, qword ptr [rbp - 0x190]
    rsi = v12964;

    // 0x181297bdb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v21816;

    // 0x181297be9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v21194;

    // 0x181297bef: mov rdx, qword ptr [rbp - 0x30]
    rdx = v20450;

    // 0x181297bfe: or rdx, qword ptr [rbp - 0x50]
    rdx = v22022;

    // 0x181297c26: sub rdx, rax
    rdx = v23137;

    // 0x181297c2e: add rdx, rax
    rdx = v23125;

    // 0x181297c31: lea rax, [rdx + rsi]
    rax = v23053;

    // 0x181297c3c: add rdx, rax
    rdx = v23165;

    // 0x181297c43: mov rsi, qword ptr [rbp - 0x70]
    rsi = v13921;

    // 0x181297c4c: sub rax, rsi
    rax = v23202;

    // 0x181297c68: add rax, rdx
    rax = v23232;

    // 0x181297c82: mov rdi, rax
    rdi = v23234;

    // 0x181297c8c: mov r9, r11
    r9 = v23244;

    // 0x181297ca3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v20783;

    // 0x181297cb3: sub r12d, edx
    r12 = 0x0;

    // 0x181297cb6: mov r8, rdx
    r8 = v23318;

    // 0x181297cd3: mov rdx, qword ptr [rbp - 0x90]
    rdx = v15552;

    // 0x181297d05: mov r13, rbx
    r13 = v23452;

    // 0x181297d0f: mov rdx, r13
    rdx = v23471;

    // 0x181297d16: mov r8, r13
    r8 = v23471;

    // 0x181297d19: mov r15b, byte ptr [rbp - 0xb8]
    r15 = 0xfd0febc4bc265d20;

    // 0x181297d3c: mov rdx, rbx
    rdx = v23452;

    // 0x181297d46: mov rdi, rdx
    rdi = v23528;

    // 0x181297d4d: mov r13, rdx
    r13 = v23528;

    // 0x181297d5e: imul r13, rsi
    r13 = 0x3c029e86692dc7bb;

    // 0x181297d6f: xor rdi, r8
    rdi = 0x5380565a121501ef;

    // 0x181297d7c: mov rdx, rbx
    rdx = v23452;

    // 0x181297d8a: mov rsi, rdx
    rsi = v23610;

    // 0x181297d91: mov r8, rdx
    r8 = v23610;

    // 0x181297dc3: imul rbx, r14
    rbx = 0x824d59875323368a;

    // 0x181297dc7: mov r8, rbx
    r8 = v23679;

    // 0x181297dca: shr r8, 0x3c
    r8 = 0x8;

    // 0x181297dce: mov r9, rbx
    r9 = v23679;

    // 0x181297de7: xor r9, r13
    r9 = 0x8083963edac6bedc;

    // 0x181297dfa: not r11b
    r11 = 0xff;

    // 0x181297e03: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v22829;

    // 0x181297e0c: mov r14, qword ptr [rbp - 0x90]
    r14 = v15552;

    // 0x181297e18: movzx edx, dl
    rdx = 0x1;

    // 0x181297e1b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v23217;

    // 0x181297e22: imul rsi, rdx
    rsi = v23791;

    // 0x181297e26: mov rcx, qword ptr [rbp - 0x190]
    rcx = v12964;

    // 0x181297e30: sub rax, rsi
    rax = 0x80000007ffffffe9;

    // 0x181297e33: add rsi, qword ptr [rbp - 0x160]
    rsi = v23793;

    // 0x180401520: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x180401525;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t294;
    *(uint8_t*)0x7fff001fee4e = t295;
    *(uint8_t*)0x7fff001fee4d = t296;
    *(uint8_t*)0x7fff001fee4c = t297;
    *(uint8_t*)0x7fff001fee4b = t298;
    *(uint8_t*)0x7fff001fee4a = t299;
    *(uint8_t*)0x7fff001fee49 = t300;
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
    *(uint8_t*)0x7fff001fee7f = t301;
    *(uint8_t*)0x7fff001fee7e = t302;
    *(uint8_t*)0x7fff001fee7d = t303;
    *(uint8_t*)0x7fff001fee7c = t304;
    *(uint8_t*)0x7fff001fee7b = t305;
    *(uint8_t*)0x7fff001fee7a = t306;
    *(uint8_t*)0x7fff001fee79 = t307;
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
    *(uint8_t*)0x7fff001fee27 = t308;
    *(uint8_t*)0x7fff001fee26 = t309;
    *(uint8_t*)0x7fff001fee25 = t310;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint8_t*)0x7fff001fee23 = t312;
    *(uint8_t*)0x7fff001fee22 = t313;
    *(uint8_t*)0x7fff001fee21 = t314;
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
    *(uint8_t*)0x7fff001feebf = t315;
    *(uint8_t*)0x7fff001feebe = t316;
    *(uint8_t*)0x7fff001feebd = t317;
    *(uint8_t*)0x7fff001feebc = t318;
    *(uint8_t*)0x7fff001feebb = t319;
    *(uint8_t*)0x7fff001feeba = t320;
    *(uint8_t*)0x7fff001feeb9 = t321;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t322;
    *(uint8_t*)0x7fff001feec6 = t323;
    *(uint8_t*)0x7fff001feec5 = t324;
    *(uint8_t*)0x7fff001feec4 = t325;
    *(uint8_t*)0x7fff001feec3 = t326;
    *(uint8_t*)0x7fff001feec2 = t327;
    *(uint8_t*)0x7fff001feec1 = t328;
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
    *(uint8_t*)0x7fff001feee7 = t329;
    *(uint8_t*)0x7fff001feee6 = t330;
    *(uint8_t*)0x7fff001feee5 = t331;
    *(uint8_t*)0x7fff001feee4 = t332;
    *(uint8_t*)0x7fff001feee3 = t333;
    *(uint8_t*)0x7fff001feee2 = t334;
    *(uint8_t*)0x7fff001feee1 = t335;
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
    *(uint8_t*)0x7fff001feeff = t336;
    *(uint8_t*)0x7fff001feefe = t337;
    *(uint8_t*)0x7fff001feefd = t338;
    *(uint8_t*)0x7fff001feefc = t339;
    *(uint8_t*)0x7fff001feefb = t340;
    *(uint8_t*)0x7fff001feefa = t341;
    *(uint8_t*)0x7fff001feef9 = t342;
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
    *(uint8_t*)0x7fff001fef0f = t343;
    *(uint8_t*)0x7fff001fef0e = t344;
    *(uint8_t*)0x7fff001fef0d = t345;
    *(uint8_t*)0x7fff001fef0c = t346;
    *(uint8_t*)0x7fff001fef0b = t347;
    *(uint8_t*)0x7fff001fef0a = t348;
    *(uint8_t*)0x7fff001fef09 = t349;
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
    *(uint8_t*)0x7fff001fef37 = t350;
    *(uint8_t*)0x7fff001fef36 = t351;
    *(uint8_t*)0x7fff001fef35 = t352;
    *(uint8_t*)0x7fff001fef34 = t353;
    *(uint8_t*)0x7fff001fef33 = t354;
    *(uint8_t*)0x7fff001fef32 = t355;
    *(uint8_t*)0x7fff001fef31 = t356;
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
    *(uint8_t*)0x7fff001fef67 = t357;
    *(uint8_t*)0x7fff001fef66 = t358;
    *(uint8_t*)0x7fff001fef65 = t359;
    *(uint8_t*)0x7fff001fef64 = t360;
    *(uint8_t*)0x7fff001fef63 = t361;
    *(uint8_t*)0x7fff001fef62 = t362;
    *(uint8_t*)0x7fff001fef61 = t363;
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
    *(uint8_t*)0x7fff001fef7f = t364;
    *(uint8_t*)0x7fff001fef7e = t365;
    *(uint8_t*)0x7fff001fef7d = t366;
    *(uint8_t*)0x7fff001fef7c = t367;
    *(uint8_t*)0x7fff001fef7b = t368;
    *(uint8_t*)0x7fff001fef7a = t369;
    *(uint8_t*)0x7fff001fef79 = t370;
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
    *(uint8_t*)0x7fff001fefbf = t371;
    *(uint8_t*)0x7fff001fefbe = t372;
    *(uint8_t*)0x7fff001fefbd = t373;
    *(uint8_t*)0x7fff001fefbc = t374;
    *(uint8_t*)0x7fff001fefbb = t375;
    *(uint8_t*)0x7fff001fefba = t376;
    *(uint8_t*)0x7fff001fefb9 = t377;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x18040152f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180096e57: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180096e68: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806ac78d: push rbp
    *(uint8_t*)0x7fff001fee37 = t371;
    *(uint8_t*)0x7fff001fee36 = t372;
    *(uint8_t*)0x7fff001fee35 = t373;
    *(uint8_t*)0x7fff001fee34 = t374;
    *(uint8_t*)0x7fff001fee33 = t375;
    *(uint8_t*)0x7fff001fee32 = t376;
    *(uint8_t*)0x7fff001fee31 = t377;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806ac79c: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v2792;

    // 0x1806ac7a8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t378;
    *(uint8_t*)0x7fff001fedd6 = t379;
    *(uint8_t*)0x7fff001fedd5 = t380;
    *(uint8_t*)0x7fff001fedd4 = t381;
    *(uint8_t*)0x7fff001fedd3 = t382;
    *(uint8_t*)0x7fff001fedd2 = t383;
    *(uint8_t*)0x7fff001fedd1 = t384;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x1806ac7b1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t385;
    *(uint8_t*)0x7fff001fed06 = t386;
    *(uint8_t*)0x7fff001fed05 = t387;
    *(uint8_t*)0x7fff001fed04 = t388;
    *(uint8_t*)0x7fff001fed03 = t389;
    *(uint8_t*)0x7fff001fed02 = t390;
    *(uint8_t*)0x7fff001fed01 = t391;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x1806ac7bd: mov qword ptr [rbp - 0x228], rax
    *(uint64_t*)0x7fff001fec08 = v2831;

    // 0x1806ac7ed: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc0736e5fca994066;

    // 0x1806ac81f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t392;
    *(uint8_t*)0x7fff001fecee = t393;
    *(uint8_t*)0x7fff001feced = t394;
    *(uint8_t*)0x7fff001fecec = t395;
    *(uint8_t*)0x7fff001feceb = t396;
    *(uint8_t*)0x7fff001fecea = t397;
    *(uint8_t*)0x7fff001fece9 = t398;
    *(uint64_t*)0x7fff001fece8 = v2912;

    // 0x1806ac847: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t399;
    *(uint8_t*)0x7fff001fec7e = t400;
    *(uint8_t*)0x7fff001fec7d = t401;
    *(uint8_t*)0x7fff001fec7c = t402;
    *(uint8_t*)0x7fff001fec7b = t403;
    *(uint8_t*)0x7fff001fec7a = t404;
    *(uint8_t*)0x7fff001fec79 = t405;
    *(uint64_t*)0x7fff001fec78 = v2962;

    // 0x1806ac856: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = t406;
    *(uint8_t*)0x7fff001fec76 = t407;
    *(uint8_t*)0x7fff001fec75 = t408;
    *(uint8_t*)0x7fff001fec74 = t409;
    *(uint8_t*)0x7fff001fec73 = t410;
    *(uint8_t*)0x7fff001fec72 = t411;
    *(uint8_t*)0x7fff001fec71 = t412;
    *(uint64_t*)0x7fff001fec70 = v2975;

    // 0x1806ac865: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = t413;
    *(uint8_t*)0x7fff001fec56 = t414;
    *(uint8_t*)0x7fff001fec55 = t415;
    *(uint8_t*)0x7fff001fec54 = t416;
    *(uint8_t*)0x7fff001fec53 = t417;
    *(uint8_t*)0x7fff001fec52 = t418;
    *(uint8_t*)0x7fff001fec51 = t419;
    *(uint64_t*)0x7fff001fec50 = v2988;

    // 0x1806ac874: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t420;
    *(uint8_t*)0x7fff001fecb6 = t421;
    *(uint8_t*)0x7fff001fecb5 = t422;
    *(uint8_t*)0x7fff001fecb4 = t423;
    *(uint8_t*)0x7fff001fecb3 = t424;
    *(uint8_t*)0x7fff001fecb2 = t425;
    *(uint8_t*)0x7fff001fecb1 = t426;
    *(uint64_t*)0x7fff001fecb0 = v3001;

    // 0x1806ac88b: mov qword ptr [rbp - 0x220], rsi
    *(uint64_t*)0x7fff001fec10 = v3016;

    // 0x1806ac89a: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3029;

    // 0x1806ac8c3: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x2;
    *(uint32_t*)0x7fff001ff090 = 0x2;

    // 0x1806ac8e1: mov qword ptr [rbp - 0x1e8], rdx
    *(uint64_t*)0x7fff001fec48 = v3065;

    // 0x1806ac8f5: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3086;

    // 0x1806ac909: mov qword ptr [rbp - 0x138], rbx
    *(uint64_t*)0x7fff001fecf8 = v3106;

    // 0x1806ac91d: mov qword ptr [rbp - 0x1d8], rcx
    *(uint64_t*)0x7fff001fec58 = v3127;

    // 0x1806ac931: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6b = 0xff;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xff;
    *(uint64_t*)0x7fff001fec68 = v3147;

    // 0x1806ac93b: mov qword ptr [rbp - 0x1d0], r10
    *(uint64_t*)0x7fff001fec60 = v3166;

    // 0x1806ac945: mov qword ptr [rbp - 0x1f0], r9
    *(uint64_t*)0x7fff001fec40 = v3185;

    // 0x1806ac94f: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = t427;
    *(uint8_t*)0x7fff001fec36 = t428;
    *(uint8_t*)0x7fff001fec35 = t429;
    *(uint8_t*)0x7fff001fec34 = t430;
    *(uint8_t*)0x7fff001fec33 = t431;
    *(uint8_t*)0x7fff001fec32 = t432;
    *(uint8_t*)0x7fff001fec31 = t433;
    *(uint64_t*)0x7fff001fec30 = v3204;

    // 0x1806ac96c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3225;

    // 0x1806ac980: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3257;

    // 0x1806ac9a1: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3294;

    // 0x1806ac9b2: mov qword ptr [rbp - 0x1f8], rdi
    *(uint64_t*)0x7fff001fec38 = v3317;

    // 0x1806ac9c8: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3344;

    // 0x1806ac9d3: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3363;

    // 0x1806aca22: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x1806aca4e: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v2876;

    // 0x1806aca58: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t434;
    *(uint8_t*)0x7fff001fed86 = t435;
    *(uint8_t*)0x7fff001fed85 = t436;
    *(uint8_t*)0x7fff001fed84 = t437;
    *(uint8_t*)0x7fff001fed83 = t438;
    *(uint8_t*)0x7fff001fed82 = t439;
    *(uint8_t*)0x7fff001fed81 = t440;
    *(uint64_t*)0x7fff001fed80 = v3014;

    // 0x1806aca70: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v3558;

    // 0x1806aca87: mov qword ptr [rbp - 0x178], r8
    *(uint64_t*)0x7fff001fecb8 = v3292;

    // 0x1806acad9: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3664;

    // 0x1806acaea: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3684;

    // 0x1806acb32: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3776;

    // 0x1806acc43: cmp esi, edi
    *(bytes<0>*)<sym> = 0x10;

    // 0x1806acc58: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806acc6c: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806acc85: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4269;

    // 0x1806acc97: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v3618;

    // 0x1806accbf: mov qword ptr [rbp - 0x1b0], r12
    *(uint64_t*)0x7fff001fec80 = v2673;

    // 0x1806acd95: mov qword ptr [rbp - 0x170], r9
    *(uint64_t*)0x7fff001fecc0 = v4430;

    // 0x1806acdfe: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4719;

    // 0x1806ace22: cmp ecx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x8;

    // 0x1806ace2c: cmp ebx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ace5b: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4890;

    // 0x1806acfc5: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v5285;

    // 0x1806acfe5: cmp edx, esi
    *(bytes<0>*)<sym> = 0xfe00000f;

    // 0x1806acff2: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v5352;

    // 0x1806ad00b: cmp edx, esi
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x1806ad029: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5453;

    // 0x1806ad05b: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t441;
    *(uint8_t*)0x7fff001fec8e = t442;
    *(uint8_t*)0x7fff001fec8d = t443;
    *(uint8_t*)0x7fff001fec8c = t444;
    *(uint8_t*)0x7fff001fec8b = t445;
    *(uint8_t*)0x7fff001fec8a = t446;
    *(uint8_t*)0x7fff001fec89 = t447;
    *(uint64_t*)0x7fff001fec88 = v5541;

    // 0x1806ad08d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t448;
    *(uint8_t*)0x7fff001fed56 = t449;
    *(uint8_t*)0x7fff001fed55 = t450;
    *(uint8_t*)0x7fff001fed54 = t451;
    *(uint8_t*)0x7fff001fed53 = t452;
    *(uint8_t*)0x7fff001fed52 = t453;
    *(uint8_t*)0x7fff001fed51 = t454;
    *(uint64_t*)0x7fff001fed50 = v5620;

    // 0x1806ad0b6: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v5531;

    // 0x1806ad0c8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5694;

    // 0x1806ad0f0: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v5748;

    // 0x1806ad0fb: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5763;

    // 0x1806ad112: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v5027;

    // 0x1806ad11a: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v5806;

    // 0x1806ad123: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad143: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad152: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad182: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v5968;

    // 0x1806ad18c: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v5987;

    // 0x1806ad196: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v6006;

    // 0x1806ad1b9: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v6040;

    // 0x1806ad1d7: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v6069;

    // 0x1806ad1fa: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v6135;

    // 0x1806ad204: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v6153;

    // 0x1806ad223: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6205;

    // 0x1806ad22a: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v6119;

    // 0x1806ad23b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6126;

    // 0x1806ad244: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6266;

    // 0x1806ad252: mov dword ptr [rbp - 0xe8], r10d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1806ad25c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6316;

    // 0x1806ad267: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6336;

    // 0x1806ad273: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v6364;

    // 0x1806ad27f: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1806ad2a2: mov dword ptr [rbp - 0x15c], r11d
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x1806ad2d0: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad2e9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6520;

    // 0x1806ad30c: mov dword ptr [rbp - 0xd0], ebx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1806ad314: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad339: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1806ad35c: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad36f: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad396: cmp dword ptr [rbp - 0x30], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad421: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad428: cmp dword ptr [rbp - 0x30], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad42f: cmp eax, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad472: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xffe;

    // 0x1806ad47a: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad4be: cmp dword ptr [rbp - 0x4c], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad4e6: cmp r14d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad4f6: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad502: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v7379;

    // 0x1806ad509: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v7329;

    // 0x1806ad518: mov dword ptr [rbp - 0x44], edx
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1806ad524: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v7436;

    // 0x1806ad538: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v7470;

    // 0x1806ad542: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1806ad558: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x2;

    // 0x1806ad560: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v7530;

    // 0x1806ad56a: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ad575: mov dword ptr [rbp - 0x4c], ecx
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x1806ad6ed: mov ecx, esi
    *(bytes<0>*)<sym> = t455;

    // 0x1806ad718: mov ecx, esi
    *(bytes<0>*)<sym> = t456;

    // 0x1806ad74e: mov ecx, esi
    *(bytes<0>*)<sym> = t457;

    // 0x1806ad763: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t458;
    *(uint8_t*)0x7fff001fed3e = t459;
    *(uint8_t*)0x7fff001fed3d = t460;
    *(uint8_t*)0x7fff001fed3c = t461;
    *(uint8_t*)0x7fff001fed3b = t462;
    *(uint8_t*)0x7fff001fed3a = t463;
    *(uint8_t*)0x7fff001fed39 = t464;
    *(uint64_t*)0x7fff001fed38 = v8163;

    // 0x1806ad797: mov ecx, esi
    *(bytes<0>*)<sym> = t465;

    // 0x1806ad7a9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t466;
    *(uint8_t*)0x7fff001fed46 = t467;
    *(uint8_t*)0x7fff001fed45 = t468;
    *(uint8_t*)0x7fff001fed44 = t469;
    *(uint8_t*)0x7fff001fed43 = t470;
    *(uint8_t*)0x7fff001fed42 = t471;
    *(uint8_t*)0x7fff001fed41 = t472;
    *(uint64_t*)0x7fff001fed40 = v8248;

    // 0x1806ad7c7: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t473;
    *(uint8_t*)0x7fff001fed4e = t474;
    *(uint8_t*)0x7fff001fed4d = t475;
    *(uint8_t*)0x7fff001fed4c = t476;
    *(uint8_t*)0x7fff001fed4b = t477;
    *(uint8_t*)0x7fff001fed4a = t478;
    *(uint8_t*)0x7fff001fed49 = t479;
    *(uint64_t*)0x7fff001fed48 = v8286;

    // 0x1806ad7d6: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v8304;

    // 0x1806ad81f: mov ecx, esi
    *(bytes<0>*)<sym> = t480;

    // 0x1806ad845: mov ecx, esi
    *(bytes<0>*)<sym> = t481;

    // 0x1806ad866: movzx ecx, r15b
    *(bytes<0>*)<sym> = t482;
    *(bytes<0>*)<sym> = t483;

    // 0x1806ad870: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v8491;

    // 0x1806ad87a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8504;

    // 0x1806ad8c6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8556;

    // 0x1806ad8d2: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8583;

    // 0x1806ad8d9: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8596;

    // 0x1806ad8f0: cmp r10, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x1806ad8f7: mov r13d, esi
    *(bytes<0>*)<sym> = t485;

    // 0x1806ad8fa: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = t485;

    // 0x1806ad929: mov ecx, esi
    *(bytes<0>*)<sym> = t486;

    // 0x1806ad948: movups xmmword ptr [rcx + rax], xmm0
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

    // 0x1806ad962: cmp rbx, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x1806ad968: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = t488;

    // 0x1806ad98f: mov ecx, esi
    *(bytes<0>*)<sym> = t489;

    // 0x1806ad9ba: cmp rbx, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x1806ad9cf: mov r13d, eax
    *(bytes<0>*)<sym> = t491;

    // 0x1806ad9d2: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = t491;

    // 0x1806ada0e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t492;
    *(uint8_t*)0x7fff001fedce = t493;
    *(uint8_t*)0x7fff001fedcd = t494;
    *(uint8_t*)0x7fff001fedcc = t495;
    *(uint8_t*)0x7fff001fedcb = t496;
    *(uint8_t*)0x7fff001fedca = t497;
    *(uint8_t*)0x7fff001fedc9 = t498;
    *(uint64_t*)0x7fff001fedc8 = v8936;

    // 0x1806ada33: mov ecx, esi
    *(bytes<0>*)<sym> = t499;

    // 0x1806ada42: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t500;
    *(uint8_t*)0x7fff001fed6e = t501;
    *(uint8_t*)0x7fff001fed6d = t502;
    *(uint8_t*)0x7fff001fed6c = t503;
    *(uint8_t*)0x7fff001fed6b = t504;
    *(uint8_t*)0x7fff001fed6a = t505;
    *(uint8_t*)0x7fff001fed69 = t506;
    *(uint64_t*)0x7fff001fed68 = v9009;

    // 0x1806ada50: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v9029;

    // 0x1806ada9c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9133;

    // 0x1806adad6: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1806adadf: cmp edx, r8d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1806adb09: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806adb23: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806adb71: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806adb79: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1806adbac: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806adbe4: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v8928;

    // 0x1806adbf2: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v9686;

    // 0x1806adc03: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t507;
    *(uint8_t*)0x7fff001fed06 = t508;
    *(uint8_t*)0x7fff001fed05 = t509;
    *(uint8_t*)0x7fff001fed04 = t510;
    *(uint8_t*)0x7fff001fed03 = t511;
    *(uint8_t*)0x7fff001fed02 = t512;
    *(uint8_t*)0x7fff001fed01 = t513;
    *(uint64_t*)0x7fff001fed00 = v9716;

    // 0x1806adc1a: mov dword ptr [rbp - 0x3c], eax
    *(uint32_t*)0x7fff001fedf4 = 0x22;

    // 0x1806adc4e: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9209;

    // 0x1806adc63: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806adc6a: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x1820e86;

    // 0x1806adca3: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806adcb2: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806adcc5: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x1c84bfd;

    // 0x1806add29: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v10097;

    // 0x1806add40: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t514;
    *(uint8_t*)0x7fff001fed86 = t515;
    *(uint8_t*)0x7fff001fed85 = t516;
    *(uint8_t*)0x7fff001fed84 = t517;
    *(uint8_t*)0x7fff001fed83 = t518;
    *(uint8_t*)0x7fff001fed82 = t519;
    *(uint8_t*)0x7fff001fed81 = t520;
    *(uint64_t*)0x7fff001fed80 = v10124;

    // 0x1806add7c: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v10244;

    // 0x1806add9b: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v10278;

    // 0x1806addb2: cmp eax, 0xf
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806addda: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806addf0: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v10393;

    // 0x1806addfc: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ade1e: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfe000017;

    // 0x1806ade2d: test r8d, r8d
    *(bytes<0>*)<sym> = 0x1fffff1;

    // 0x1806ade4a: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x1806ade59: test edx, edx
    *(bytes<0>*)<sym> = 0x1ffffff;

    // 0x1806adffc: test ecx, ecx
    *(bytes<0>*)<sym> = 0x17;

    // 0x1806ae02a: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ae076: cmp edi, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = 0x29;

    // 0x1806ae08c: cmp edx, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ae26d: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x57;
    *(uint8_t*)0x7fff001fee46 = 0xae;
    *(uint8_t*)0x7fff001fee45 = 0x79;
    *(uint8_t*)0x7fff001fee44 = 0x60;
    *(uint8_t*)0x7fff001fee43 = 0x48;
    *(uint8_t*)0x7fff001fee42 = 0x4c;
    *(uint8_t*)0x7fff001fee41 = 0x4c;
    *(uint64_t*)0x7fff001fee40 = v11925;

    // 0x1806ae275: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t521;
    *(uint8_t*)0x7fff001fee4e = t522;
    *(uint8_t*)0x7fff001fee4d = t523;
    *(uint8_t*)0x7fff001fee4c = t524;
    *(uint8_t*)0x7fff001fee4b = t525;
    *(uint8_t*)0x7fff001fee4a = t526;
    *(uint8_t*)0x7fff001fee49 = t527;
    *(uint64_t*)0x7fff001fee48 = v11938;

    // 0x1806ae281: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t528;
    *(uint8_t*)0x7fff001fee7e = t529;
    *(uint8_t*)0x7fff001fee7d = t530;
    *(uint8_t*)0x7fff001fee7c = t531;
    *(uint8_t*)0x7fff001fee7b = t532;
    *(uint8_t*)0x7fff001fee7a = t533;
    *(uint8_t*)0x7fff001fee79 = t534;
    *(uint64_t*)0x7fff001fee78 = v11951;

    // 0x1806ae28d: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x7f;
    *(uint8_t*)0x7fff001feebe = 0xff;
    *(uint8_t*)0x7fff001feebd = 0xff;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0xff;
    *(uint8_t*)0x7fff001feeba = 0xff;
    *(uint8_t*)0x7fff001feeb9 = 0xff;
    *(uint64_t*)0x7fff001feeb8 = v11964;

    // 0x1806ae292: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t535;
    *(uint8_t*)0x7fff001feec6 = t536;
    *(uint8_t*)0x7fff001feec5 = t537;
    *(uint8_t*)0x7fff001feec4 = t538;
    *(uint8_t*)0x7fff001feec3 = t539;
    *(uint8_t*)0x7fff001feec2 = t540;
    *(uint8_t*)0x7fff001feec1 = t541;
    *(uint64_t*)0x7fff001feec0 = v11561;

    // 0x1806ae29a: mov qword ptr [r12 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = 0x35;
    *(uint8_t*)0x7fff001feee6 = 0x13;
    *(uint8_t*)0x7fff001feee5 = 0x90;
    *(uint8_t*)0x7fff001feee4 = 0x97;
    *(uint8_t*)0x7fff001feee3 = 0xfb;
    *(uint8_t*)0x7fff001feee2 = 0x82;
    *(uint8_t*)0x7fff001feee1 = 0xe;
    *(uint64_t*)0x7fff001feee0 = v11667;

    // 0x1806ae2a2: mov qword ptr [r12 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t542;
    *(uint8_t*)0x7fff001fef0e = t543;
    *(uint8_t*)0x7fff001fef0d = t544;
    *(uint8_t*)0x7fff001fef0c = t545;
    *(uint8_t*)0x7fff001fef0b = t546;
    *(uint8_t*)0x7fff001fef0a = t547;
    *(uint8_t*)0x7fff001fef09 = t548;
    *(uint64_t*)0x7fff001fef08 = v11748;

    // 0x1806ae2aa: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v11866;

    // 0x1806ae2b2: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v11898;

    // 0x1806ae2bd: and ecx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t549;

    // 0x1806ae308: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t550;
    *(uint8_t*)0x7fff001fef7e = t551;
    *(uint8_t*)0x7fff001fef7d = t552;
    *(uint8_t*)0x7fff001fef7c = t553;
    *(uint8_t*)0x7fff001fef7b = t554;
    *(uint8_t*)0x7fff001fef7a = t555;
    *(uint8_t*)0x7fff001fef79 = t556;
    *(uint64_t*)0x7fff001fef78 = v12115;

    // 0x1806ae380: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x31;
    *(uint8_t*)0x7fff001fefb6 = 0x97;
    *(uint8_t*)0x7fff001fefb5 = 0x80;
    *(uint8_t*)0x7fff001fefb4 = 0xcc;
    *(uint8_t*)0x7fff001fefb3 = 0x76;
    *(uint8_t*)0x7fff001fefb2 = 0x74;
    *(uint8_t*)0x7fff001fefb1 = 0x75;
    *(uint64_t*)0x7fff001fefb0 = v12270;

    // 0x1806ae394: or ecx, eax
    *(bytes<0>*)<sym> = t557;

    // 0x1806ae39f: and eax, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x1806ae3e2: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t559;
    *(uint8_t*)0x7fff001fefbe = t560;
    *(uint8_t*)0x7fff001fefbd = t561;
    *(uint8_t*)0x7fff001fefbc = t562;
    *(uint8_t*)0x7fff001fefbb = t563;
    *(uint8_t*)0x7fff001fefba = t564;
    *(uint8_t*)0x7fff001fefb9 = t565;
    *(uint64_t*)0x7fff001fefb8 = v12336;

    // 0x1806ae3ea: mov edi, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t488;

    // 0x1806ae3f0: and edi, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t566;

    // 0x1806ae3fd: mov eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t485;

    // 0x1806ae437: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v12495;

    // 0x1806ae43f: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v12487;

    // 0x1806ae48f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x9;
    *(uint8_t*)0x7fff001fefde = 0x33;
    *(uint8_t*)0x7fff001fefdd = 0x4;
    *(uint8_t*)0x7fff001fefdc = 0xdb;
    *(uint8_t*)0x7fff001fefdb = 0x17;
    *(uint8_t*)0x7fff001fefda = 0x53;
    *(uint8_t*)0x7fff001fefd9 = 0x97;
    *(uint64_t*)0x7fff001fefd8 = v12577;

    // 0x1806ae4a1: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd9;
    *(uint8_t*)0x7fff001fefe6 = 0xc;
    *(uint8_t*)0x7fff001fefe5 = 0xdc;
    *(uint8_t*)0x7fff001fefe4 = 0xa2;
    *(uint8_t*)0x7fff001fefe3 = 0xb2;
    *(uint8_t*)0x7fff001fefe2 = 0xbe;
    *(uint8_t*)0x7fff001fefe1 = 0x44;
    *(uint64_t*)0x7fff001fefe0 = v12596;

    // 0x1806ae4b6: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x97;
    *(uint8_t*)0x7fff001fefee = 0xc3;
    *(uint8_t*)0x7fff001fefed = 0xf6;
    *(uint8_t*)0x7fff001fefec = 0x5b;
    *(uint8_t*)0x7fff001fefeb = 0xb7;
    *(uint8_t*)0x7fff001fefea = 0x8c;
    *(uint8_t*)0x7fff001fefe9 = 0x8d;
    *(uint64_t*)0x7fff001fefe8 = v12611;

    // 0x181295d0f: push rbp
    *(uint8_t*)0x7fff001fee37 = t567;
    *(uint8_t*)0x7fff001fee36 = t568;
    *(uint8_t*)0x7fff001fee35 = t569;
    *(uint8_t*)0x7fff001fee34 = t570;
    *(uint8_t*)0x7fff001fee33 = t571;
    *(uint8_t*)0x7fff001fee32 = t572;
    *(uint8_t*)0x7fff001fee31 = t573;
    *(uint64_t*)0x7fff001fee30 = v12772;

    // 0x181295d1e: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x57;
    *(uint8_t*)0x7fff001fec36 = 0xae;
    *(uint8_t*)0x7fff001fec35 = 0x79;
    *(uint8_t*)0x7fff001fec34 = 0x60;
    *(uint8_t*)0x7fff001fec33 = 0x48;
    *(uint8_t*)0x7fff001fec32 = 0x4c;
    *(uint8_t*)0x7fff001fec31 = 0x4c;
    *(uint64_t*)0x7fff001fec30 = v12799;

    // 0x181295d2f: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = t574;
    *(uint8_t*)0x7fff001feb76 = t575;
    *(uint8_t*)0x7fff001feb75 = t576;
    *(uint8_t*)0x7fff001feb74 = t577;
    *(uint8_t*)0x7fff001feb73 = t578;
    *(uint8_t*)0x7fff001feb72 = t579;
    *(uint8_t*)0x7fff001feb71 = t580;
    *(uint64_t*)0x7fff001feb70 = v12814;

    // 0x181295d5f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa2bd0067246303fb;

    // 0x181295d66: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v12857;

    // 0x181295d7a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa2bd0067246303fc;

    // 0x181295dd2: mov qword ptr [rbp - 0x308], rdx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x7f;
    *(uint8_t*)0x7fff001feb2c = 0xff;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x1f;
    *(uint8_t*)0x7fff001feb29 = 0xf0;
    *(uint64_t*)0x7fff001feb28 = v12949;

    // 0x181295dde: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x7f;
    *(uint8_t*)0x7fff001feca6 = 0xff;
    *(uint8_t*)0x7fff001feca5 = 0xff;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0xff;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xff;
    *(uint64_t*)0x7fff001feca0 = v12964;

    // 0x181295ded: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = t581;
    *(uint8_t*)0x7fff001feb5e = t582;
    *(uint8_t*)0x7fff001feb5d = t583;
    *(uint8_t*)0x7fff001feb5c = t584;
    *(uint8_t*)0x7fff001feb5b = t585;
    *(uint8_t*)0x7fff001feb5a = t586;
    *(uint8_t*)0x7fff001feb59 = t587;
    *(uint64_t*)0x7fff001feb58 = v12977;

    // 0x181295dfc: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x35;
    *(uint8_t*)0x7fff001fecce = 0x13;
    *(uint8_t*)0x7fff001feccd = 0x90;
    *(uint8_t*)0x7fff001feccc = 0x97;
    *(uint8_t*)0x7fff001feccb = 0xfb;
    *(uint8_t*)0x7fff001fecca = 0x82;
    *(uint8_t*)0x7fff001fecc9 = 0xe;
    *(uint64_t*)0x7fff001fecc8 = v12990;

    // 0x181295e0b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t588;
    *(uint8_t*)0x7fff001fedae = t589;
    *(uint8_t*)0x7fff001fedad = t590;
    *(uint8_t*)0x7fff001fedac = t591;
    *(uint8_t*)0x7fff001fedab = t592;
    *(uint8_t*)0x7fff001fedaa = t593;
    *(uint8_t*)0x7fff001feda9 = t594;
    *(uint64_t*)0x7fff001feda8 = v13003;

    // 0x181295e2a: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t595;
    *(uint8_t*)0x7fff001fec96 = t596;
    *(uint8_t*)0x7fff001fec95 = t597;
    *(uint8_t*)0x7fff001fec94 = t598;
    *(uint8_t*)0x7fff001fec93 = t599;
    *(uint8_t*)0x7fff001fec92 = t600;
    *(uint8_t*)0x7fff001fec91 = t601;
    *(uint64_t*)0x7fff001fec90 = v13020;

    // 0x181295e39: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t602;
    *(uint8_t*)0x7fff001fec9e = t603;
    *(uint8_t*)0x7fff001fec9d = t604;
    *(uint8_t*)0x7fff001fec9c = t605;
    *(uint8_t*)0x7fff001fec9b = t606;
    *(uint8_t*)0x7fff001fec9a = t607;
    *(uint8_t*)0x7fff001fec99 = t608;
    *(uint64_t*)0x7fff001fec98 = v13033;

    // 0x181295e48: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v13046;

    // 0x181295e57: mov qword ptr [rbp - 0x310], rdx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v13059;

    // 0x181295e66: mov qword ptr [rbp - 0x320], rdx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v13072;

    // 0x181295e77: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v13018;

    // 0x181295eaf: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v13018;

    // 0x181295eb6: mov qword ptr [rbp - 0x2f0], r8
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v13018;

    // 0x181295ed7: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = 0xf0;
    *(uint8_t*)0x7fff001feb8e = 0x53;
    *(uint8_t*)0x7fff001feb8d = 0xe3;
    *(uint8_t*)0x7fff001feb8c = 0x10;
    *(uint8_t*)0x7fff001feb8b = 0xf5;
    *(uint8_t*)0x7fff001feb8a = 0xda;
    *(uint8_t*)0x7fff001feb89 = 0x64;
    *(uint64_t*)0x7fff001feb88 = v13184;

    // 0x181295ef8: mov qword ptr [rbp - 0x290], r13
    *(uint8_t*)0x7fff001feba7 = t609;
    *(uint8_t*)0x7fff001feba6 = t610;
    *(uint8_t*)0x7fff001feba5 = t611;
    *(uint8_t*)0x7fff001feba4 = t612;
    *(uint8_t*)0x7fff001feba3 = t613;
    *(uint8_t*)0x7fff001feba2 = t614;
    *(uint8_t*)0x7fff001feba1 = t615;
    *(uint64_t*)0x7fff001feba0 = v12812;

    // 0x181295f0d: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v13265;

    // 0x181295f14: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v13016;

    // 0x181295f2f: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint64_t*)0x7fff001ff0b0 = v13301;

    // 0x181295f67: mov dword ptr [rdx + rax], r13d
    *(uint8_t*)0x7fff001ff0bb = t613;
    *(uint8_t*)0x7fff001ff0ba = t614;
    *(uint8_t*)0x7fff001ff0b9 = t615;
    *(uint8_t*)0x7fff001ff0b8 = t616;
    *(uint32_t*)0x7fff001ff0b8 = t617;

    // 0x181295fa2: movups xmmword ptr [rdx + rax], xmm1
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint8_t*)0x7fff001ff0c8 = 0x0;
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
    *(uint128_t*)0x7fff001ff0bc = 0x0;

    // 0x181295fe9: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = 0x2b;
    *(uint8_t*)0x7fff001feb96 = 0x72;
    *(uint8_t*)0x7fff001feb95 = 0x7e;
    *(uint8_t*)0x7fff001feb94 = 0x55;
    *(uint8_t*)0x7fff001feb93 = 0x76;
    *(uint8_t*)0x7fff001feb92 = 0xa9;
    *(uint8_t*)0x7fff001feb91 = 0x1e;
    *(uint64_t*)0x7fff001feb90 = v13505;

    // 0x181295ffd: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v13537;

    // 0x18129601e: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x7f;
    *(uint8_t*)0x7fff001feb9c = 0xff;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x1f;
    *(uint8_t*)0x7fff001feb99 = 0xf0;
    *(uint64_t*)0x7fff001feb98 = v13572;

    // 0x18129603f: mov qword ptr [rbp - 0x2f8], r8
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v13604;

    // 0x181296050: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v13625;

    // 0x181296061: movups xmmword ptr [rsi + rax], xmm0
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint8_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint128_t*)0x7fff001ff0cc = 0x0;

    // 0x18129609a: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v13493;

    // 0x1812960b1: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint8_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint128_t*)0x7fff001ff0f0 = 0x0;

    // 0x1812960c6: mov qword ptr [rbp - 0x318], rdi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x1;
    *(uint8_t*)0x7fff001feb1b = 0x7f;
    *(uint8_t*)0x7fff001feb1a = 0xff;
    *(uint8_t*)0x7fff001feb19 = 0xb6;
    *(uint64_t*)0x7fff001feb18 = v12921;

    // 0x181296103: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x9;
    *(uint8_t*)0x7fff001fed4e = 0x33;
    *(uint8_t*)0x7fff001fed4d = 0x4;
    *(uint8_t*)0x7fff001fed4c = 0xdb;
    *(uint8_t*)0x7fff001fed4b = 0x17;
    *(uint8_t*)0x7fff001fed4a = 0x53;
    *(uint8_t*)0x7fff001fed49 = 0x97;
    *(uint64_t*)0x7fff001fed48 = v13389;

    // 0x18129611a: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12887;

    // 0x181296141: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13921;

    // 0x18129615c: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v13917;

    // 0x181296174: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v13974;

    // 0x18129617f: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1812961e0: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1812961eb: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812961f4: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1812961f9: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812961ff: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x181296265: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296268: mov qword ptr [rbp - 0x2e0], r8
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v14348;

    // 0x181296273: mov qword ptr [rbp - 0x2e8], r11
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v14381;

    // 0x181296288: mov qword ptr [rbp - 0x280], r11
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v14411;

    // 0x181296297: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v14431;

    // 0x1812962ae: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v14461;

    // 0x1812962c8: cmp dword ptr [rbp - 0x68], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812962cf: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v14512;

    // 0x1812962e8: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812962ef: mov dword ptr [rbp - 0x120], r8d
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1812962f6: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v11923;

    // 0x18129630f: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v14601;

    // 0x181296331: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18129633b: mov dword ptr [rbp - 0x78], r10d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x181296347: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18129635b: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296363: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x181296373: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812963af: mov dword ptr [rbp - 0xd8], r9d
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1812963cb: and dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1812963e0: cmp esi, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812963ef: mov qword ptr [rbp - 0x2d0], rdx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v14944;

    // 0x181296409: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v14984;

    // 0x181296413: mov qword ptr [rbp - 0x268], r9
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v14972;

    // 0x181296423: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v15031;

    // 0x181296433: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x181296445: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v15078;

    // 0x18129644d: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x181296455: cmp dword ptr [rbp - 0xb0], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18129646c: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812964ae: cmp dword ptr [rbp - 0xe0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812964c4: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812964d5: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812964f4: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296523: cmp dword ptr [rbp - 0xd8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18129652c: cmp dword ptr [rbp - 0x20], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296536: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v15452;

    // 0x18129654d: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v15499;

    // 0x181296584: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v15552;

    // 0x181296591: cmp dword ptr [rbp - 0xb8], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812965a6: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812965db: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v15673;

    // 0x181296613: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v15721;

    // 0x181296627: sub r15d, r12d
    *(bytes<0>*)<sym> = t618;

    // 0x18129662a: mov esi, r12d
    *(bytes<0>*)<sym> = t619;

    // 0x18129662d: neg esi
    *(bytes<0>*)<sym> = t620;

    // 0x181296634: and esi, ecx
    *(bytes<0>*)<sym> = t621;

    // 0x181296636: and r15d, ecx
    *(bytes<0>*)<sym> = t622;

    // 0x181296644: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15740;

    // 0x181296658: test esi, esi
    *(bytes<0>*)<sym> = v15769;

    // 0x18129665f: cmp esi, r15d
    *(bytes<0>*)<sym> = t623;

    // 0x181296665: add r9d, eax
    *(bytes<0>*)<sym> = t624;

    // 0x18129666a: sub esi, r9d
    *(bytes<0>*)<sym> = t625;

    // 0x18129666d: add esi, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x181296678: neg r9d
    *(bytes<0>*)<sym> = t625;

    // 0x18129667b: and r9d, ebx
    *(bytes<0>*)<sym> = t627;

    // 0x18129667e: and edi, ebx
    *(bytes<0>*)<sym> = t628;

    // 0x18129668e: add edx, ecx
    *(bytes<0>*)<sym> = t629;

    // 0x181296693: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t630;

    // 0x18129669d: mov r8d, r10d
    *(bytes<0>*)<sym> = t631;

    // 0x1812966a0: and r8d, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x1812966a5: cmp r9d, edi
    *(bytes<0>*)<sym> = t633;

    // 0x1812966ab: or r8d, ebx
    *(bytes<0>*)<sym> = t634;

    // 0x1812966b2: test r9d, r9d
    *(bytes<0>*)<sym> = v15905;

    // 0x1812966bc: mov r9d, edi
    *(bytes<0>*)<sym> = t635;

    // 0x1812966bf: and r9d, eax
    *(bytes<0>*)<sym> = t636;

    // 0x1812966c2: or r9d, edx
    *(bytes<0>*)<sym> = t637;

    // 0x1812966c5: add r9d, r11d
    *(bytes<0>*)<sym> = t638;

    // 0x1812966cb: sub r14d, r9d
    *(bytes<0>*)<sym> = t639;

    // 0x1812966ce: add r14d, r8d
    *(bytes<0>*)<sym> = t640;

    // 0x1812966f1: neg r9d
    *(bytes<0>*)<sym> = t639;

    // 0x1812966f9: and r9d, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x1812966fc: and r11d, ecx
    *(bytes<0>*)<sym> = t642;

    // 0x18129670a: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v16149;

    // 0x181296715: xor r12d, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x181296718: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t644;

    // 0x181296724: cmp r9d, r11d
    *(bytes<0>*)<sym> = t645;

    // 0x181296732: test r9d, r9d
    *(bytes<0>*)<sym> = v16131;

    // 0x181296744: movzx eax, cl
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x18129678f: mov ecx, eax
    *(bytes<0>*)<sym> = t648;

    // 0x1812967b8: mov ecx, eax
    *(bytes<0>*)<sym> = t649;

    // 0x1812967dd: cmp rdi, rax
    *(bytes<0>*)<sym> = t650;

    // 0x1812967e3: mov ebx, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x1812967e5: mov dword ptr [rbp - 0x1c4], ecx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = t652;
    *(uint32_t*)0x7fff001fec6c = t651;

    // 0x18129680f: mov ecx, eax
    *(bytes<0>*)<sym> = t653;

    // 0x181296821: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = t654;
    *(uint8_t*)0x7fff001febbe = t655;
    *(uint8_t*)0x7fff001febbd = t656;
    *(uint8_t*)0x7fff001febbc = t657;
    *(uint8_t*)0x7fff001febbb = t658;
    *(uint8_t*)0x7fff001febba = t659;
    *(uint8_t*)0x7fff001febb9 = t660;
    *(uint64_t*)0x7fff001febb8 = v16431;

    // 0x181296834: cmp rdi, rax
    *(bytes<0>*)<sym> = t661;

    // 0x18129683a: mov r8d, ecx
    *(bytes<0>*)<sym> = t662;

    // 0x18129683d: mov dword ptr [rbp - 0x1c0], ecx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = t662;

    // 0x181296867: mov ecx, eax
    *(bytes<0>*)<sym> = t663;

    // 0x181296876: and eax, ebx
    *(bytes<0>*)<sym> = t664;

    // 0x18129688a: cmp rdi, rax
    *(bytes<0>*)<sym> = t665;

    // 0x181296893: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v16659;

    // 0x1812968a4: mov qword ptr [rbp - 0x260], r11
    *(uint8_t*)0x7fff001febd7 = t666;
    *(uint8_t*)0x7fff001febd6 = t667;
    *(uint8_t*)0x7fff001febd5 = t668;
    *(uint8_t*)0x7fff001febd4 = t669;
    *(uint8_t*)0x7fff001febd3 = t670;
    *(uint8_t*)0x7fff001febd2 = t671;
    *(uint8_t*)0x7fff001febd1 = t672;
    *(uint64_t*)0x7fff001febd0 = v16295;

    // 0x1812968bf: mov byte ptr [rbp - 9], r10b
    *(uint8_t*)0x7fff001fee27 = 0x32;

    // 0x1812968c9: mov ecx, esi
    *(bytes<0>*)<sym> = t673;

    // 0x1812968ce: xor edx, edi
    *(bytes<0>*)<sym> = t674;

    // 0x1812968d0: imul eax, edx
    *(bytes<0>*)<sym> = t675;

    // 0x1812968f7: mov ecx, edi
    *(bytes<0>*)<sym> = t676;

    // 0x1812968fc: xor edx, r8d
    *(bytes<0>*)<sym> = t677;

    // 0x1812968ff: imul esi, edx
    *(bytes<0>*)<sym> = t678;

    // 0x181296902: xor esi, eax
    *(bytes<0>*)<sym> = t679;

    // 0x181296926: mov ecx, esi
    *(bytes<0>*)<sym> = t680;

    // 0x18129692b: mov ebx, edx
    *(bytes<0>*)<sym> = t681;

    // 0x181296932: and ebx, eax
    *(bytes<0>*)<sym> = t682;

    // 0x181296934: mov esi, edx
    *(bytes<0>*)<sym> = t681;

    // 0x181296939: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t683;
    *(uint8_t*)0x7fff001fee16 = t684;
    *(uint8_t*)0x7fff001fee15 = t685;
    *(uint8_t*)0x7fff001fee14 = t686;
    *(uint8_t*)0x7fff001fee13 = t687;
    *(uint8_t*)0x7fff001fee12 = t688;
    *(uint8_t*)0x7fff001fee11 = t689;
    *(uint64_t*)0x7fff001fee10 = v16850;

    // 0x181296942: and esi, eax
    *(bytes<0>*)<sym> = t690;

    // 0x18129695f: shr edx, 0xa
    *(bytes<0>*)<sym> = t691;

    // 0x181296976: and r12d, r9d
    *(bytes<0>*)<sym> = t692;

    // 0x181296979: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t693;
    *(uint8_t*)0x7fff001fedde = t694;
    *(uint8_t*)0x7fff001feddd = t695;
    *(uint8_t*)0x7fff001feddc = t696;
    *(uint8_t*)0x7fff001feddb = t697;
    *(uint8_t*)0x7fff001fedda = t698;
    *(uint8_t*)0x7fff001fedd9 = t699;
    *(uint64_t*)0x7fff001fedd8 = v16965;

    // 0x181296986: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v16992;

    // 0x181296990: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = t700;
    *(uint8_t*)0x7fff001fedaa = t701;
    *(uint8_t*)0x7fff001feda9 = t702;
    *(uint32_t*)0x7fff001feda8 = v16923;

    // 0x1812969a3: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = t703;
    *(uint8_t*)0x7fff001fee1a = t704;
    *(uint8_t*)0x7fff001fee19 = t705;
    *(uint32_t*)0x7fff001fee18 = v16888;

    // 0x1812969b0: mov dword ptr [rbp - 0x180], eax
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1812969c0: mov eax, r12d
    *(bytes<0>*)<sym> = t706;

    // 0x1812969c8: and eax, esi
    *(bytes<0>*)<sym> = t707;

    // 0x1812969cf: and r12d, esi
    *(bytes<0>*)<sym> = t708;

    // 0x1812969d5: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t709;
    *(uint8_t*)0x7fff001fede6 = t710;
    *(uint8_t*)0x7fff001fede5 = t711;
    *(uint8_t*)0x7fff001fede4 = t712;
    *(uint8_t*)0x7fff001fede3 = t713;
    *(uint8_t*)0x7fff001fede2 = t714;
    *(uint8_t*)0x7fff001fede1 = t715;
    *(uint64_t*)0x7fff001fede0 = v17084;

    // 0x1812969e0: mov qword ptr [rbp - 0x148], r15
    *(uint64_t*)0x7fff001fece8 = v17106;

    // 0x1812969f1: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v17127;

    // 0x181296a02: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v17147;

    // 0x181296a11: shr eax, 0xa
    *(bytes<0>*)<sym> = t716;

    // 0x181296a19: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = t717;
    *(uint8_t*)0x7fff001fedf2 = t718;
    *(uint8_t*)0x7fff001fedf1 = t719;
    *(uint32_t*)0x7fff001fedf0 = v17178;

    // 0x181296a20: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v17197;

    // 0x181296a3d: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v17239;

    // 0x181296a54: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296a6c: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296aa1: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v17399;

    // 0x181296ab1: mov dword ptr [rbp - 0x1b4], edx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x181296abc: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v17438;

    // 0x181296aca: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v17458;

    // 0x181296adb: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v17481;

    // 0x181296ae4: cmp dword ptr [rbp - 0x68], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296aed: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v17514;

    // 0x181296b01: and ecx, r9d
    *(bytes<0>*)<sym> = t720;

    // 0x181296b09: and r9d, ebx
    *(bytes<0>*)<sym> = t721;

    // 0x181296b12: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v17560;

    // 0x181296b26: mov dword ptr [rbp - 0x1bc], edx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x181296b3c: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v17614;

    // 0x181296b62: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v17643;

    // 0x181296b73: mov dword ptr [rbp - 0x13c], r14d
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x181296b83: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17687;

    // 0x181296b8a: shr ecx, 0xa
    *(bytes<0>*)<sym> = t722;

    // 0x181296b8d: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = t723;
    *(uint8_t*)0x7fff001fed52 = t724;
    *(uint8_t*)0x7fff001fed51 = t725;
    *(uint32_t*)0x7fff001fed50 = v17702;

    // 0x181296b9f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v17728;

    // 0x181296bad: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v17748;

    // 0x181296bb7: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v17768;

    // 0x181296bbe: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v17783;

    // 0x181296bcc: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v17803;

    // 0x181296bf3: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v17854;

    // 0x181296bfa: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t726;
    *(uint8_t*)0x7fff001fedbe = t727;
    *(uint8_t*)0x7fff001fedbd = t728;
    *(uint8_t*)0x7fff001fedbc = t729;
    *(uint8_t*)0x7fff001fedbb = t730;
    *(uint8_t*)0x7fff001fedba = t731;
    *(uint8_t*)0x7fff001fedb9 = t732;
    *(uint64_t*)0x7fff001fedb8 = v17551;

    // 0x181296c10: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v17898;

    // 0x181296c29: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v17931;

    // 0x181296c3a: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v17951;

    // 0x181296c60: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296c66: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x181296c83: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296c8a: mov dword ptr [rbp - 0xfc], r14d
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x181296c9c: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296ca2: mov dword ptr [rbp - 0x178], r9d
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x181296cbc: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296cc4: mov dword ptr [rbp - 0x1b8], ecx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x181296cdd: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296ce8: cmp ebx, dword ptr [rbp - 0x1b4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296cf1: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x181296d57: mov dword ptr [rbp - 0xf4], r13d
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x181296d65: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v18367;

    // 0x181296d7e: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v18397;

    // 0x181296d8b: add qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v18430;

    // 0x181296d9d: mov dword ptr [rbp - 0xf8], eax
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x181296dac: cmp dword ptr [rbp - 0xb0], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296db7: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x181296dca: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296dd6: mov dword ptr [rbp - 0x104], eax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x181296de7: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v18540;

    // 0x181296df3: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v18557;

    // 0x181296e01: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x181296e11: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x181296e21: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x181296e31: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x181296e40: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v18633;

    // 0x181296e4a: mov dword ptr [rbp - 0x28], r13d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x181296e55: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v18671;

    // 0x181296e5e: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x181296e61: shr dword ptr [rbp - 0x138], 0xa
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x181296e68: shr dword ptr [rbp - 0x140], 0xa
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x181296e6f: shr dword ptr [rbp - 0x134], 0xa
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x181296e7d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v18744;

    // 0x181296e81: shr dword ptr [rbp - 0x110], 0xa
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x181296e88: shr dword ptr [rbp - 0x160], 0xa
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x181296ea3: mov dword ptr [rbp - 0xc0], esi
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x181296eab: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296eb1: mov dword ptr [rbp - 0x60], edi
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x181296ec5: mov dword ptr [rbp - 0x108], esi
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x181296ee2: mov dword ptr [rbp - 0xa8], r9d
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x181296eeb: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296ef2: mov dword ptr [rbp - 0xa0], esi
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x181296f05: mov dword ptr [rbp - 0x158], esi
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x181296f0d: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296f14: mov dword ptr [rbp - 0x150], edi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x181296f5d: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181296fd9: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18129702e: cmp edx, dword ptr [rbp - 0x1f8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181297037: cmp r13d, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181297044: cmp r10d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181297051: cmp ebx, dword ptr [rbp - 0x158]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18129705a: cmp dword ptr [rbp - 0xf8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181297068: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19458;

    // 0x1812970a9: cmp dword ptr [rbp - 0xb8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812970cc: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181297126: mov qword ptr [rbx + r9], r10
    *(uint8_t*)0x7fff001fec17 = t733;
    *(uint8_t*)0x7fff001fec16 = t734;
    *(uint8_t*)0x7fff001fec15 = t735;
    *(uint8_t*)0x7fff001fec14 = t736;
    *(uint8_t*)0x7fff001fec13 = t737;
    *(uint8_t*)0x7fff001fec12 = t738;
    *(uint8_t*)0x7fff001fec11 = t739;
    *(uint64_t*)0x7fff001fec10 = v19678;

    // 0x181297141: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181297160: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18129717d: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812971b0: mov qword ptr [rdx + r9], r10
    *(uint8_t*)0x7fff001fec17 = t733;
    *(uint8_t*)0x7fff001fec16 = t734;
    *(uint8_t*)0x7fff001fec15 = t735;
    *(uint8_t*)0x7fff001fec14 = t736;
    *(uint8_t*)0x7fff001fec13 = t737;
    *(uint8_t*)0x7fff001fec12 = t738;
    *(uint8_t*)0x7fff001fec11 = t739;
    *(uint64_t*)0x7fff001fec10 = v19678;

    // 0x1812971cf: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v19927;

    // 0x18129720c: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181297214: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18129736e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v20450;

    // 0x181297386: cmp esi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812973aa: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812973d6: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181297446: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v20725;

    // 0x18129745c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20756;

    // 0x181297478: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v20783;

    // 0x181297497: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812975f9: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v21254;

    // 0x18129762d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v21315;

    // 0x181297694: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v21416;

    // 0x18129777b: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v21676;

    // 0x181297786: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v21691;

    // 0x1812977a0: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v21721;

    // 0x1812977f0: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x8f;
    *(uint8_t*)0x7fff001fedbe = 0x83;
    *(uint8_t*)0x7fff001fedbd = 0x65;
    *(uint8_t*)0x7fff001fedbc = 0xe2;
    *(uint8_t*)0x7fff001fedbb = 0x4d;
    *(uint8_t*)0x7fff001fedba = 0xcb;
    *(uint8_t*)0x7fff001fedb9 = 0x57;
    *(uint64_t*)0x7fff001fedb8 = v21816;

    // 0x18129782f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21886;

    // 0x18129785d: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21194;

    // 0x18129786c: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v21961;

    // 0x181297881: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v21988;

    // 0x181297896: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22022;

    // 0x1812978b4: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v22045;

    // 0x1812978e7: mov ecx, esi
    *(bytes<0>*)<sym> = t740;

    // 0x181297907: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t741;
    *(uint8_t*)0x7fff001fed56 = t742;
    *(uint8_t*)0x7fff001fed55 = t743;
    *(uint8_t*)0x7fff001fed54 = t744;
    *(uint8_t*)0x7fff001fed53 = t745;
    *(uint8_t*)0x7fff001fed52 = t746;
    *(uint8_t*)0x7fff001fed51 = t747;
    *(uint64_t*)0x7fff001fed50 = v22140;

    // 0x18129791f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22162;

    // 0x1812979a9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22332;

    // 0x1812979c1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7e90520848efe13c;

    // 0x1812979fc: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint128_t*)0x7fff001ff0e0 = 0x0;

    // 0x181297a18: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6486ae2c0d606069;

    // 0x181297a63: cmp r14, rax
    *(bytes<0>*)<sym> = 0x51ef45a8255e489b;

    // 0x181297a72: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v22567;

    // 0x181297aba: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0xfd;
    *(uint8_t*)0x7fff001fed5e = 0xf;
    *(uint8_t*)0x7fff001fed5d = 0xeb;
    *(uint8_t*)0x7fff001fed5c = 0xc4;
    *(uint8_t*)0x7fff001fed5b = 0xbc;
    *(uint8_t*)0x7fff001fed5a = 0x26;
    *(uint8_t*)0x7fff001fed59 = 0x5d;
    *(uint64_t*)0x7fff001fed58 = v22653;

    // 0x181297b12: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22635;

    // 0x181297b1d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x6b;
    *(uint8_t*)0x7fff001fedee = 0xd5;
    *(uint8_t*)0x7fff001feded = 0xa5;
    *(uint8_t*)0x7fff001fedec = 0x71;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xa1;
    *(uint8_t*)0x7fff001fede9 = 0x70;
    *(uint64_t*)0x7fff001fede8 = v22798;

    // 0x181297b36: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v22829;

    // 0x181297b57: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v22851;

    // 0x181297b93: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t748;
    *(uint8_t*)0x7fff001fed06 = t749;
    *(uint8_t*)0x7fff001fed05 = t750;
    *(uint8_t*)0x7fff001fed04 = t751;
    *(uint8_t*)0x7fff001fed03 = t752;
    *(uint8_t*)0x7fff001fed02 = t753;
    *(uint8_t*)0x7fff001fed01 = t754;
    *(uint64_t*)0x7fff001fed00 = v22945;

    // 0x181297bb8: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181297bc1: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181297c02: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v23107;

    // 0x181297c3f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x7f;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v23179;

    // 0x181297c53: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v23217;

    // 0x181297c8f: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v23244;

    // 0x181297c98: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181297c9f: cmp rdx, 0xf
    *(bytes<0>*)<sym> = 0x0;

    // 0x181297cad: mov dword ptr [rbp - 0x118], esi
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x181297cb9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23318;

    // 0x181297cbd: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xfffffff800000017;

    // 0x181297cc6: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x7fffffff0;

    // 0x181297ce8: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v23424;

    // 0x181297d7f: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v23452;
```
