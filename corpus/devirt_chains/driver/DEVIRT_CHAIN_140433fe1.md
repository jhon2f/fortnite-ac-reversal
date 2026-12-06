# Devirtualized pseudocode — chain driver_140433fe1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140433fe1` |
| seed | `0x2e8105749f4564ac` |
| insns_emulated | `3928` |
| expected_insns | `1356` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ce2f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1282 |
| raw mem_writes | 6266 |
| stmts after lifting | 2612 |
| constant-only writes before fold | 1479 |
| constant-only writes after fold  | 1479 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 820 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ce31
```

## CSE common sub-expressions

```
    t1 = (v2835 * v2820)
    t2 = (v2841 & v2837)
    t3 = (v2837 + v2818)
    t4 = (v2850 & v2852)
    t5 = (v2861 + 0x8)
    t6 = (v2837 >> 0x28)
    t7 = zext<?>(v2885)
    t8 = concat(0x0, (((~(v2903) & ~(v2907)) == 1) ? 0x1 : 0x0))
    t9 = (v2863 & v2852)
   t10 = zext<?>(v2926)
   t11 = (v2927 << 0x28)
   t12 = (v2935 | v2911)
   t13 = (v3048 - v2942)
   t14 = (v4042 - v3859)
   t15 = (v5780 ^ v5776)
   t16 = (v5782 * v5776)
   t17 = (v5793 >> 0x3c)
   t18 = (v5802 >> 0x20)
   t19 = (v5804 >> (zext<64>(extract<7:0>(v5795)) & 0x3f))
   t20 = (v5820 ^ v5818)
   t21 = (v5824 * v5818)
   t22 = (v5835 >> 0x3c)
   t23 = (v5844 >> 0x20)
   t24 = (v5846 >> (zext<64>(extract<7:0>(v5837)) & 0x3f))
   t25 = (v5811 ^ v5789)
   t26 = (v5860 * v5776)
   t27 = (v5853 ^ v5831)
   t28 = (v5871 * v5818)
   t29 = (v5867 ^ v5878)
   t30 = (v5889 + v5882)
   t31 = (v5901 ^ v5899)
   t32 = (v5903 * v5899)
   t33 = (v5914 >> 0x3c)
   t34 = (v5923 >> 0x20)
   t35 = (v5925 >> (zext<64>(extract<7:0>(v5916)) & 0x3f))
   t36 = (v5932 ^ v5910)
   t37 = (v5939 * v5899)
   t38 = (v5946 ^ v5878)
   t39 = (v5957 ^ v5950)
   t40 = (v5968 ^ v5966)
   t41 = (v5970 * v5966)
   t42 = (v5981 >> 0x3c)
   t43 = (v5990 >> 0x20)
   t44 = (v5992 >> (zext<64>(extract<7:0>(v5983)) & 0x3f))
   t45 = (v5999 ^ v5977)
   t46 = (v6006 * v5966)
   t47 = (v6013 ^ v5878)
   t48 = (v6024 ^ v6017)
   t49 = (v6026 | v5959)
   t50 = concat(0x0, ((v6045 == 1) ? 0x1 : 0x0))
   t51 = (v6051 ^ v6049)
   t52 = (v6053 * v6049)
   t53 = (v6064 >> 0x3c)
   t54 = (v6073 >> 0x20)
   t55 = (v6075 >> (zext<64>(extract<7:0>(v6066)) & 0x3f))
   t56 = (v6082 ^ v6060)
   t57 = (v6089 * v6049)
   t58 = (v6096 ^ v5878)
   t59 = concat(0x0, ((v6122 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v6166)
   t61 = (v5891 * v6167)
   t62 = (v6240 - v6214)
   t63 = (v6262 - v6254)
   t64 = (v6272 + v6264)
   t65 = (v6714 - v6706)
   t66 = (v6724 + v6716)
   t67 = (v6961 - v6749)
   t68 = (v7165 - v7163)
   t69 = (v7215 + v7167)
   t70 = (v7256 - v7163)
   t71 = (v7296 + v7288)
   t72 = (v6749 + v2792)
   t73 = (v7330 + v7322)
   t74 = (v7363 - v7365)
   t75 = (v7375 * v7367)
   t76 = (v7413 + v7377)
   t77 = -(v7415)
   t78 = (v7381 - v7446)
   t79 = zext<?>(v7503)
   t80 = zext<?>(v7506)
   t81 = zext<?>(v7514)
   t82 = zext<?>(v7523)
   t83 = zext<?>(v7528)
   t84 = zext<?>(v7536)
   t85 = zext<?>(v7545)
   t86 = zext<?>(v7548)
   t87 = zext<?>(v7557)
   t88 = (v7565 >> 0x1d)
   t89 = (v7574 >> 0x1c)
   t90 = zext<?>(v7583)
   t91 = concat(0x0, ((v7600 == 1) ? 0x1 : 0x0))
   t92 = concat(0x0, (((~(v7617) & ~(v7621)) == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v7625)
   t94 = zext<?>(v7636)
   t95 = zext<?>(v7641)
   t96 = zext<?>(v7649)
   t97 = zext<?>(v7658)
   t98 = zext<?>(v7667)
   t99 = (v7659 << 0x1d)
  t100 = (v7558 | v7675)
  t101 = (v7689 >> 0x3a)
  t102 = (v7501 >> 0x39)
  t103 = concat(extract<63:8>(v7698), (extract<7:0>(v7698) & 0x11))
  t104 = concat(0x1da73d, ((v7714 == 1) ? 0x1 : 0x0))
  t105 = concat(extract<63:8>(v7626), ((v7727 == 1) ? 0x1 : 0x0))
  t106 = concat(0x0, (((v7600 == 1) ? 0x1 : 0x0) & ((v7727 == 1) ? 0x1 : 0x0)))
  t107 = concat(0x0, ((((v7600 == 1) ? 0x1 : 0x0) & ((v7727 == 1) ? 0x1 : 0x0)) | ((v7714 == 1) ? 0x1 : 0x0)))
  t108 = concat(extract<63:8>(v7626), (((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v7755)
  t110 = zext<?>(v7763)
  t111 = concat(extract<63:8>(v7764), ((v7777 == 1) ? 0x1 : 0x0))
  t112 = concat(0x0, ((((~(v7617) & ~(v7621)) == 1) ? 0x1 : 0x0) & ((v7777 == 1) ? 0x1 : 0x0)))
  t113 = concat(0x0, (((((~(v7617) & ~(v7621)) == 1) ? 0x1 : 0x0) & ((v7777 == 1) ? 0x1 : 0x0)) | (((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0)))
  t114 = concat(0x0, ((((((~(v7617) & ~(v7621)) == 1) ? 0x1 : 0x0) & ((v7777 == 1) ? 0x1 : 0x0)) | (((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7698) & 0x11)))
  t115 = concat(0x0, (((((v7600 == 1) ? 0x1 : 0x0) & ((v7727 == 1) ? 0x1 : 0x0)) | ((v7714 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7691)))
  t116 = concat(0x0, ((((((v7600 == 1) ? 0x1 : 0x0) & ((v7727 == 1) ? 0x1 : 0x0)) | ((v7714 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7691)) - ((((((~(v7617) & ~(v7621)) == 1) ? 0x1 : 0x0) & ((v7777 == 1) ? 0x1 : 0x0)) | (((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7698) & 0x11))))
  t117 = (v7819 & v7682)
  t118 = (v7821 - v7415)
  t119 = concat(0x0, (((((((v7600 == 1) ? 0x1 : 0x0) & ((v7727 == 1) ? 0x1 : 0x0)) | ((v7714 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7691)) - ((((((~(v7617) & ~(v7621)) == 1) ? 0x1 : 0x0) & ((v7777 == 1) ? 0x1 : 0x0)) | (((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7698) & 0x11))) + 0x8))
  t120 = zext<?>(v7845)
  t121 = (v7846 << 0x3a)
  t122 = (v7828 + v7848)
  t123 = (v7928 - v7930)
  t124 = (v7987 + v7930)
  t125 = (v8069 * v8059)
  t126 = -(v8051)
  t127 = (v8071 - v8087)
  t128 = -(v8087)
  t129 = (v8372 & v8384)
  t130 = (v8361 >> 0x28)
  t131 = zext<?>(v8416)
  t132 = zext<?>(v8432)
  t133 = zext<?>(v8456)
  t134 = (v8457 << 0x28)
  t135 = (v8479 - v8472)
  t136 = (v8489 + v8472)
  t137 = (v8526 * v6167)
  t138 = (v8516 + v8528)
  t139 = -(v8532)
  t140 = (v8518 - v8602)
  t141 = zext<?>(v8980)
  t142 = zext<?>(v8983)
  t143 = zext<?>(v8998)
  t144 = zext<?>(v9001)
  t145 = zext<?>(v9020)
  t146 = zext<?>(v9028)
  t147 = zext<?>(v9031)
  t148 = zext<?>(v9041)
  t149 = concat(0x0, (((~(v9067) & ~(v9071)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v9075)
  t151 = zext<?>(v9084)
  t152 = zext<?>(v9093)
  t153 = zext<?>(v9101)
  t154 = zext<?>(v9109)
  t155 = zext<?>(v9117)
  t156 = zext<?>(v9120)
  t157 = concat(0x0, extract<7:0>(v9120))
  t158 = concat(0x7fff001fee, (((~(v9145) & ~(v9149)) == 1) ? 0x1 : 0x0))
  t159 = concat(extract<63:8>(v8751), ((v9247 == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, ((((~(v9067) & ~(v9071)) == 1) ? 0x1 : 0x0) & ((v9247 == 1) ? 0x1 : 0x0)))
  t161 = concat(0x0, (((((~(v9067) & ~(v9071)) == 1) ? 0x1 : 0x0) & ((v9247 == 1) ? 0x1 : 0x0)) | (((~(v9145) & ~(v9149)) == 1) ? 0x1 : 0x0)))
  t162 = concat(0x0, ((((((~(v9067) & ~(v9071)) == 1) ? 0x1 : 0x0) & ((v9247 == 1) ? 0x1 : 0x0)) | (((~(v9145) & ~(v9149)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9120)))
  t163 = zext<?>(v9274)
  t164 = zext<?>(v9277)
  t165 = zext<?>(v9285)
  t166 = zext<?>(v9293)
  t167 = (v9301 * v9294)
  t168 = (v9307 * v9294)
  t169 = (v9309 + v8978)
  t170 = (v9351 + v9303)
  t171 = -(v9386)
  t172 = (v9566 * v9568)
  t173 = (v9574 * v9568)
  t174 = (v9580 + v9576)
  t175 = (v9602 + v9594)
  t176 = (v9624 + v9616)
  t177 = (v9646 + v9638)
  t178 = (v9668 + v9660)
  t179 = (v9570 + v3116)
  t180 = (v9730 + v9722)
  t181 = (v9732 + v7344)
  t182 = extract<63:56>(v2048)
  t183 = extract<55:48>(v2048)
  t184 = extract<47:40>(v2048)
  t185 = extract<39:32>(v2048)
  t186 = extract<31:24>(v2048)
  t187 = extract<23:16>(v2048)
  t188 = extract<15:8>(v2048)
  t189 = extract<63:56>(v2050)
  t190 = extract<55:48>(v2050)
  t191 = extract<47:40>(v2050)
  t192 = extract<39:32>(v2050)
  t193 = extract<31:24>(v2050)
  t194 = extract<23:16>(v2050)
  t195 = extract<15:8>(v2050)
  t196 = extract<63:56>(v2054)
  t197 = extract<55:48>(v2054)
  t198 = extract<47:40>(v2054)
  t199 = extract<39:32>(v2054)
  t200 = extract<31:24>(v2054)
  t201 = extract<23:16>(v2054)
  t202 = extract<15:8>(v2054)
  t203 = extract<63:56>(v2058)
  t204 = extract<55:48>(v2058)
  t205 = extract<47:40>(v2058)
  t206 = extract<39:32>(v2058)
  t207 = extract<31:24>(v2058)
  t208 = extract<23:16>(v2058)
  t209 = extract<15:8>(v2058)
  t210 = extract<63:56>(v2056)
  t211 = extract<55:48>(v2056)
  t212 = extract<47:40>(v2056)
  t213 = extract<39:32>(v2056)
  t214 = extract<31:24>(v2056)
  t215 = extract<23:16>(v2056)
  t216 = extract<15:8>(v2056)
  t217 = extract<63:56>(v2051)
  t218 = extract<55:48>(v2051)
  t219 = extract<47:40>(v2051)
  t220 = extract<39:32>(v2051)
  t221 = extract<31:24>(v2051)
  t222 = extract<23:16>(v2051)
  t223 = extract<15:8>(v2051)
  t224 = extract<63:56>(v2053)
  t225 = extract<55:48>(v2053)
  t226 = extract<47:40>(v2053)
  t227 = extract<39:32>(v2053)
  t228 = extract<31:24>(v2053)
  t229 = extract<23:16>(v2053)
  t230 = extract<15:8>(v2053)
  t231 = extract<63:56>(v2055)
  t232 = extract<55:48>(v2055)
  t233 = extract<47:40>(v2055)
  t234 = extract<39:32>(v2055)
  t235 = extract<31:24>(v2055)
  t236 = extract<23:16>(v2055)
  t237 = extract<15:8>(v2055)
  t238 = extract<63:56>(v2057)
  t239 = extract<55:48>(v2057)
  t240 = extract<47:40>(v2057)
  t241 = extract<39:32>(v2057)
  t242 = extract<31:24>(v2057)
  t243 = extract<23:16>(v2057)
  t244 = extract<15:8>(v2057)
  t245 = extract<63:56>(v2403)
  t246 = extract<55:48>(v2403)
  t247 = extract<47:40>(v2403)
  t248 = extract<39:32>(v2403)
  t249 = extract<31:24>(v2403)
  t250 = extract<23:16>(v2403)
  t251 = extract<15:8>(v2403)
  t252 = extract<63:56>(v2059)
  t253 = extract<55:48>(v2059)
  t254 = extract<47:40>(v2059)
  t255 = extract<39:32>(v2059)
  t256 = extract<31:24>(v2059)
  t257 = extract<23:16>(v2059)
  t258 = extract<15:8>(v2059)
  t259 = extract<63:56>(v2049)
  t260 = extract<55:48>(v2049)
  t261 = extract<47:40>(v2049)
  t262 = extract<39:32>(v2049)
  t263 = extract<31:24>(v2049)
  t264 = extract<23:16>(v2049)
  t265 = extract<15:8>(v2049)
  t266 = extract<63:56>(v2805)
  t267 = extract<55:48>(v2805)
  t268 = extract<47:40>(v2805)
  t269 = extract<39:32>(v2805)
  t270 = extract<31:24>(v2805)
  t271 = extract<23:16>(v2805)
  t272 = extract<15:8>(v2805)
  t273 = extract<63:56>(v2820)
  t274 = extract<55:48>(v2820)
  t275 = extract<47:40>(v2820)
  t276 = extract<39:32>(v2820)
  t277 = extract<31:24>(v2820)
  t278 = extract<23:16>(v2820)
  t279 = extract<15:8>(v2820)
  t280 = (extract<31:0>(v2878) + 0x60)
  t281 = (v2843 - v2854)
  t282 = (v2911 - 0x8)
  t283 = ((extract<31:0>(v2909) + v2885) + zext<?>(v2920))
  t284 = extract<63:56>(v3064)
  t285 = extract<55:48>(v3064)
  t286 = extract<47:40>(v3064)
  t287 = extract<39:32>(v3064)
  t288 = extract<31:24>(v3064)
  t289 = extract<23:16>(v3064)
  t290 = extract<15:8>(v3064)
  t291 = extract<63:56>(v3077)
  t292 = extract<55:48>(v3077)
  t293 = extract<47:40>(v3077)
  t294 = extract<39:32>(v3077)
  t295 = extract<31:24>(v3077)
  t296 = extract<23:16>(v3077)
  t297 = extract<15:8>(v3077)
  t298 = extract<63:56>(v3090)
  t299 = extract<55:48>(v3090)
  t300 = extract<47:40>(v3090)
  t301 = extract<39:32>(v3090)
  t302 = extract<31:24>(v3090)
  t303 = extract<23:16>(v3090)
  t304 = extract<15:8>(v3090)
  t305 = extract<63:56>(v3118)
  t306 = extract<55:48>(v3118)
  t307 = extract<47:40>(v3118)
  t308 = extract<39:32>(v3118)
  t309 = extract<31:24>(v3118)
  t310 = extract<23:16>(v3118)
  t311 = extract<15:8>(v3118)
  t312 = extract<63:56>(v3144)
  t313 = extract<55:48>(v3144)
  t314 = extract<47:40>(v3144)
  t315 = extract<39:32>(v3144)
  t316 = extract<31:24>(v3144)
  t317 = extract<23:16>(v3144)
  t318 = extract<15:8>(v3144)
  t319 = extract<63:56>(v3157)
  t320 = extract<55:48>(v3157)
  t321 = extract<47:40>(v3157)
  t322 = extract<39:32>(v3157)
  t323 = extract<31:24>(v3157)
  t324 = extract<23:16>(v3157)
  t325 = extract<15:8>(v3157)
  t326 = extract<63:56>(v3170)
  t327 = extract<55:48>(v3170)
  t328 = extract<47:40>(v3170)
  t329 = extract<39:32>(v3170)
  t330 = extract<31:24>(v3170)
  t331 = extract<23:16>(v3170)
  t332 = extract<15:8>(v3170)
  t333 = extract<63:56>(v3183)
  t334 = extract<55:48>(v3183)
  t335 = extract<47:40>(v3183)
  t336 = extract<39:32>(v3183)
  t337 = extract<31:24>(v3183)
  t338 = extract<23:16>(v3183)
  t339 = extract<15:8>(v3183)
  t340 = extract<63:56>(v3196)
  t341 = extract<55:48>(v3196)
  t342 = extract<47:40>(v3196)
  t343 = extract<39:32>(v3196)
  t344 = extract<31:24>(v3196)
  t345 = extract<23:16>(v3196)
  t346 = extract<15:8>(v3196)
  t347 = (v6100 - v6107)
  t348 = (extract<31:0>(v6124) & extract<31:0>(v6047))
  t349 = extract<63:56>(v6167)
  t350 = extract<55:48>(v6167)
  t351 = extract<47:40>(v6167)
  t352 = extract<39:32>(v6167)
  t353 = extract<31:24>(v6166)
  t354 = extract<23:16>(v6166)
  t355 = extract<15:8>(v6166)
  t356 = extract<63:56>(v7344)
  t357 = extract<55:48>(v7344)
  t358 = extract<47:40>(v7344)
  t359 = extract<39:32>(v7344)
  t360 = extract<31:24>(v7344)
  t361 = extract<23:16>(v7344)
  t362 = extract<15:8>(v7344)
  t363 = extract<63:56>(v7415)
  t364 = extract<55:48>(v7415)
  t365 = extract<47:40>(v7415)
  t366 = extract<39:32>(v7415)
  t367 = extract<31:24>(v7415)
  t368 = extract<23:16>(v7415)
  t369 = extract<15:8>(v7415)
  t370 = extract<31:0>(v7501)
  t371 = (v7503 & 0x5254fdf)
  t372 = (v7506 + v7506)
  t373 = extract<31:0>((v7501 + v7499))
  t374 = (v7523 & 0x1fffffff)
  t375 = -(v7514)
  t376 = extract<31:0>((v7501 + v7537))
  t377 = (v7545 + 0x5254fdf)
  t378 = (v7548 & 0x1fffffff)
  t379 = (extract<31:0>(v7576) & 0x1b4e7b62)
  t380 = (v7528 - 0x5254fdf)
  t381 = (v7557 - v7528)
  t382 = (extract<31:0>(v7567) + extract<31:0>(v7606))
  t383 = extract<31:0>((v7626 + v7634))
  t384 = (v7636 & 0x1fffffff)
  t385 = (v7636 - v7583)
  t386 = (v7649 - extract<31:0>(v7623))
  t387 = (0x1fffffff & v7658)
  t388 = (v7641 - 0x1da73db1)
  t389 = (v7625 & 0x1fffffff)
  t390 = (v7667 - v7641)
  t391 = (v7583 | extract<31:0>(v7623))
  t392 = -(v7755)
  t393 = (v7763 & 0x1fffffff)
  t394 = (((((((v7600 == 1) ? 0x1 : 0x0) & ((v7727 == 1) ? 0x1 : 0x0)) | ((v7714 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7691)) - ((((((~(v7617) & ~(v7621)) == 1) ? 0x1 : 0x0) & ((v7777 == 1) ? 0x1 : 0x0)) | (((~(v7747) & ~(v7751)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7698) & 0x11))) + 0x8)
  t395 = zext<?>(v7844)
  t396 = extract<63:56>(v7991)
  t397 = extract<55:48>(v7991)
  t398 = extract<47:40>(v7991)
  t399 = extract<39:32>(v7991)
  t400 = extract<31:24>(v7991)
  t401 = extract<23:16>(v7991)
  t402 = extract<15:8>(v7991)
  t403 = extract<63:56>(v8338)
  t404 = extract<55:48>(v8338)
  t405 = extract<47:40>(v8338)
  t406 = extract<39:32>(v8338)
  t407 = extract<31:24>(v8338)
  t408 = extract<23:16>(v8338)
  t409 = extract<15:8>(v8338)
  t410 = extract<31:0>(v8407)
  t411 = (extract<31:0>(v8407) + zext<?>(v8426))
  t412 = (v8432 - (v8416 + zext<?>(v8450)))
  t413 = extract<63:56>(v8493)
  t414 = extract<55:48>(v8493)
  t415 = extract<47:40>(v8493)
  t416 = extract<39:32>(v8493)
  t417 = extract<31:24>(v8493)
  t418 = extract<23:16>(v8493)
  t419 = extract<15:8>(v8493)
  t420 = extract<31:0>(v8978)
  t421 = (v8980 & 0x3fff)
  t422 = extract<31:0>((v8991 + v8978))
  t423 = (v8998 + 0x73d34e5c)
  t424 = (v9001 & 0x3fff)
  t425 = (v9028 >> 0xe)
  t426 = (v9031 & 0x3fff)
  t427 = (extract<15:0>(v8983) - extract<15:0>(v9020))
  t428 = extract<31:0>(v9073)
  t429 = (v9031 + v9075)
  t430 = (0x3fff & v9084)
  t431 = (v9084 << 0xe)
  t432 = (v9101 | v9020)
  t433 = (v9117 >> 0x1c)
  t434 = (extract<15:0>(v9041) - extract<15:0>(v9093))
  t435 = extract<63:56>(v9153)
  t436 = extract<55:48>(v9153)
  t437 = extract<47:40>(v9153)
  t438 = extract<39:32>(v9153)
  t439 = extract<31:24>(v9153)
  t440 = extract<23:16>(v9153)
  t441 = extract<15:8>(v9153)
  t442 = extract<63:56>(v7885)
  t443 = extract<55:48>(v7885)
  t444 = extract<47:40>(v7885)
  t445 = extract<39:32>(v7885)
  t446 = extract<31:24>(v7885)
  t447 = extract<23:16>(v7885)
  t448 = extract<15:8>(v7885)
  t449 = extract<63:56>(v9177)
  t450 = extract<55:48>(v9177)
  t451 = extract<47:40>(v9177)
  t452 = extract<39:32>(v9177)
  t453 = extract<31:24>(v9177)
  t454 = extract<23:16>(v9177)
  t455 = extract<15:8>(v9177)
  t456 = extract<63:56>(v9190)
  t457 = extract<55:48>(v9190)
  t458 = extract<47:40>(v9190)
  t459 = extract<39:32>(v9190)
  t460 = extract<31:24>(v9190)
  t461 = extract<23:16>(v9190)
  t462 = extract<15:8>(v9190)
  t463 = extract<63:56>(v9203)
  t464 = extract<55:48>(v9203)
  t465 = extract<47:40>(v9203)
  t466 = extract<39:32>(v9203)
  t467 = extract<31:24>(v9203)
  t468 = extract<23:16>(v9203)
  t469 = extract<15:8>(v9203)
  t470 = extract<63:56>(v8751)
  t471 = extract<55:48>(v8751)
  t472 = extract<47:40>(v8751)
  t473 = extract<39:32>(v8751)
  t474 = extract<31:24>(v8751)
  t475 = extract<23:16>(v8751)
  t476 = extract<15:8>(v8751)
  t477 = extract<63:56>(v8865)
  t478 = extract<55:48>(v8865)
  t479 = extract<47:40>(v8865)
  t480 = extract<39:32>(v8865)
  t481 = extract<31:24>(v8865)
  t482 = extract<23:16>(v8865)
  t483 = extract<15:8>(v8865)
  t484 = (v9075 & 0x3fff)
  t485 = ((((((~(v9067) & ~(v9071)) == 1) ? 0x1 : 0x0) & ((v9247 == 1) ? 0x1 : 0x0)) | (((~(v9145) & ~(v9149)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9120))
  t486 = zext<?>(v9273)
  t487 = (v9274 << 0x1c)
  t488 = (v9109 & 0xfffffff)
  t489 = (v9285 | v9277)
  t490 = extract<63:56>(v9355)
  t491 = extract<55:48>(v9355)
  t492 = extract<47:40>(v9355)
  t493 = extract<39:32>(v9355)
  t494 = extract<31:24>(v9355)
  t495 = extract<23:16>(v9355)
  t496 = extract<15:8>(v9355)
  t497 = extract<63:56>(v9418)
  t498 = extract<55:48>(v9418)
  t499 = extract<47:40>(v9418)
  t500 = extract<39:32>(v9418)
  t501 = extract<31:24>(v9418)
  t502 = extract<23:16>(v9418)
  t503 = extract<15:8>(v9418)
  t504 = extract<7:0>(v9806)
  t505 = (0x2 * extract<7:0>(v9806))
  t506 = (0x3 * extract<7:0>(v9806))
  t507 = (0x4 * extract<7:0>(v9806))
  t508 = (0x5 * extract<7:0>(v9806))
  t509 = (0x6 * extract<7:0>(v9806))
  t510 = (0x7 * extract<7:0>(v9806))
  t511 = (0x8 * extract<7:0>(v9806))
  t512 = (0x9 * extract<7:0>(v9806))
  t513 = (0xa * extract<7:0>(v9806))
  t514 = (0xb * extract<7:0>(v9806))
  t515 = (0xc * extract<7:0>(v9806))
  t516 = (0xd * extract<7:0>(v9806))
  t517 = (0xe * extract<7:0>(v9806))
  t518 = (0xf * extract<7:0>(v9806))
  t519 = (0x10 * extract<7:0>(v9806))
  t520 = (0x11 * extract<7:0>(v9806))
  t521 = (0x12 * extract<7:0>(v9806))
  t522 = (0x13 * extract<7:0>(v9806))
  t523 = (0x14 * extract<7:0>(v9806))
  t524 = (0x15 * extract<7:0>(v9806))
  t525 = (0x16 * extract<7:0>(v9806))
  t526 = (0x17 * extract<7:0>(v9806))
  t527 = (0x18 * extract<7:0>(v9806))
  t528 = (0x19 * extract<7:0>(v9806))
  t529 = (0x1a * extract<7:0>(v9806))
  t530 = (0x1b * extract<7:0>(v9806))
  t531 = (0x1c * extract<7:0>(v9806))
  t532 = (0x1d * extract<7:0>(v9806))
  t533 = (0x1e * extract<7:0>(v9806))
  t534 = (0x1f * extract<7:0>(v9806))
  t535 = (0x20 * extract<7:0>(v9806))
  t536 = (0x21 * extract<7:0>(v9806))
  t537 = (0x22 * extract<7:0>(v9806))
  t538 = (0x23 * extract<7:0>(v9806))
  t539 = (0x24 * extract<7:0>(v9806))
  t540 = (0x25 * extract<7:0>(v9806))
  t541 = (0x26 * extract<7:0>(v9806))
  t542 = (0x27 * extract<7:0>(v9806))
  t543 = (0x28 * extract<7:0>(v9806))
  t544 = (0x29 * extract<7:0>(v9806))
  t545 = (0x2a * extract<7:0>(v9806))
  t546 = (0x2b * extract<7:0>(v9806))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f40708: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14294412c: mov rbp, rsp
    rbp = v2770;

    // 0x142944136: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142944141: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14294414f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14294415e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142944170: imul rdx, rcx
    rdx = t1;

    // 0x14294417e: and rsi, rdx
    rsi = t2;

    // 0x142944181: lea rdi, [rdx + rax]
    rdi = t3;

    // 0x14294418f: and rdi, r11
    rdi = t4;

    // 0x142944192: lea r8, [rdx + rax]
    r8 = t3;

    // 0x142944196: add r8, 8
    r8 = t5;

    // 0x14294419e: shr rdx, 0x28
    rdx = t6;

    // 0x1429441a2: add edx, eax
    rdx = t7;

    // 0x1429441a9: seta cl
    rcx = t8;

    // 0x1429441ac: and r8, r11
    r8 = t9;

    // 0x1429441b3: adc ecx, edx
    rcx = t10;

    // 0x1429441b5: shl rcx, 0x28
    rcx = t11;

    // 0x1429441b9: or rcx, r8
    rcx = t12;

    // 0x142944203: or rsi, rdx
    rsi = v3026;

    // 0x14294420d: mov rdi, rax
    rdi = v3046;

    // 0x142944210: mov r10, rax
    r10 = v3046;

    // 0x142944213: sub rdi, rcx
    rdi = t13;

    // 0x142944216: imul rdi, rsi
    rdi = v3052;

    // 0x14294421a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142944223: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14294422c: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14294423b: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142944247: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14294424f: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14294425b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142944267: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x142944276: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x142944285: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x142944291: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1429442a0: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1429442c7: mov rdi, r10
    rdi = v3050;

    // 0x1429442dd: imul r8, rsi
    r8 = v3251;

    // 0x1429442f5: mov rdi, rax
    rdi = v3209;

    // 0x14294430e: or rdi, r8
    rdi = v3294;

    // 0x142944311: mov r8, r10
    r8 = v3050;

    // 0x142944317: imul r8, rsi
    r8 = v3333;

    // 0x142944333: mov r8, rdi
    r8 = v3356;

    // 0x142944346: mov r10, r13
    r10 = v3345;

    // 0x142944349: mov rax, r11
    rax = v2852;

    // 0x14294434f: mov r11, rcx
    r11 = v3281;

    // 0x142944358: mov r15, r13
    r15 = v3345;

    // 0x14294435b: sub r15, rcx
    r15 = v3406;

    // 0x142944374: mov rax, r13
    rax = v3445;

    // 0x142944380: or rax, r15
    rax = v3430;

    // 0x14294438d: mov r10, rax
    r10 = v3486;

    // 0x142944390: xor r10, r15
    r10 = v3493;

    // 0x142944397: mov rcx, r10
    rcx = v3504;

    // 0x14294439e: mov r11, r10
    r11 = v3504;

    // 0x1429443bc: mov r13, rax
    r13 = v3486;

    // 0x1429443bf: xor r13, r12
    r13 = v3551;

    // 0x1429443c6: mov rcx, r13
    rcx = v3562;

    // 0x1429443cd: mov r10, r13
    r10 = v3562;

    // 0x142944408: mov r12, rax
    r12 = v3486;

    // 0x142944412: xor r12, r11
    r12 = v3642;

    // 0x142944419: mov rcx, r12
    rcx = v3664;

    // 0x142944420: mov r13, r12
    r13 = v3664;

    // 0x142944452: or rcx, r15
    rcx = v3622;

    // 0x142944463: xor rax, r15
    rax = v3756;

    // 0x14294446a: mov rcx, rax
    rcx = v3765;

    // 0x142944471: mov r13, rax
    r13 = v3765;

    // 0x1429444b1: imul rcx, r15
    rcx = v3853;

    // 0x1429444bc: mov r11, r12
    r11 = v3859;

    // 0x1429444d5: imul rbx, rsi
    rbx = v3879;

    // 0x142944511: imul r8, r15
    r8 = v3960;

    // 0x14294451c: imul r9, rsi
    r9 = v3991;

    // 0x14294453e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3077;

    // 0x142944542: sub rcx, r12
    rcx = t14;

    // 0x14294455b: mov r8, qword ptr [rbp - 0x18]
    r8 = v3103;

    // 0x14294455f: mov rsi, r8
    rsi = v4067;

    // 0x142944565: mov rdx, rdi
    rdx = v3356;

    // 0x14294456b: mov rdi, rdx
    rdi = v4081;

    // 0x1429445a6: imul r8, r15
    r8 = v4101;

    // 0x1429445d7: mov r11, rbx
    r11 = v4197;

    // 0x1429445da: xor r11, rsi
    r11 = v4199;

    // 0x1429445e1: mov rcx, r11
    rcx = v4210;

    // 0x1429445e8: mov r9, r11
    r9 = v4210;

    // 0x1429445ff: mov r15, rbx
    r15 = v4197;

    // 0x142944602: xor r15, r11
    r15 = v4246;

    // 0x142944609: mov rcx, r15
    rcx = v4257;

    // 0x142944610: mov r12, r15
    r12 = v4257;

    // 0x142944632: mov r13, rbx
    r13 = v4197;

    // 0x142944635: xor r13, r15
    r13 = v4308;

    // 0x14294463c: mov rcx, r13
    rcx = v4319;

    // 0x142944643: mov r11, r13
    r11 = v4319;

    // 0x14294466e: xor rbx, r15
    rbx = v4375;

    // 0x142944675: mov rcx, rbx
    rcx = v4384;

    // 0x14294467c: mov r13, rbx
    r13 = v4384;

    // 0x1429446b4: mov r14, rax
    r14 = v4056;

    // 0x1429446b7: mov r15, rax
    r15 = v4056;

    // 0x1429446ba: xor r15, r11
    r15 = v4449;

    // 0x1429446c1: mov rcx, r15
    rcx = v4462;

    // 0x1429446c8: mov r12, r15
    r12 = v4462;

    // 0x1429446df: xor rax, r13
    rax = v4498;

    // 0x1429446e6: mov rcx, rax
    rcx = v4507;

    // 0x1429446ed: mov r15, rax
    r15 = v4507;

    // 0x14294470f: mov r11, r14
    r11 = v4451;

    // 0x142944719: xor r11, rax
    r11 = v4558;

    // 0x142944720: mov rcx, r11
    rcx = v4580;

    // 0x142944727: mov r13, r11
    r13 = v4580;

    // 0x142944755: or r11, rcx
    r11 = v4611;

    // 0x142944762: mov r15, r14
    r15 = v4451;

    // 0x142944765: xor r15, rax
    r15 = v4652;

    // 0x14294476c: mov rcx, r15
    rcx = v4663;

    // 0x142944773: mov r13, r15
    r13 = v4663;

    // 0x142944799: or rax, r11
    rax = v4645;

    // 0x1429447dd: mov r9, rcx
    r9 = v4840;

    // 0x1429447e0: mov r11, rcx
    r11 = v4840;

    // 0x1429447e3: xor r9, rax
    r9 = v4842;

    // 0x1429447ea: mov rcx, r9
    rcx = v4855;

    // 0x1429447f1: mov rsi, r9
    rsi = v4855;

    // 0x14294480c: mov r9, r11
    r9 = v4846;

    // 0x14294480f: xor r9, rax
    r9 = v4895;

    // 0x142944816: mov rcx, r9
    rcx = v4906;

    // 0x14294481d: mov r13, r9
    r13 = v4906;

    // 0x142944848: mov r9, r11
    r9 = v4846;

    // 0x14294484b: mov rbx, r11
    rbx = v4846;

    // 0x142944852: xor r9, rsi
    r9 = v4962;

    // 0x142944859: mov rcx, r9
    rcx = v4986;

    // 0x142944860: mov r11, r9
    r11 = v4986;

    // 0x142944894: mov r9, rbx
    r9 = v4966;

    // 0x142944897: xor r9, rax
    r9 = v5058;

    // 0x14294489e: mov rcx, r9
    rcx = v5069;

    // 0x1429448a5: mov r11, r9
    r11 = v5069;

    // 0x1429448e2: add rax, r8
    rax = v5152;

    // 0x1429448e5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4122;

    // 0x1429448ec: sub rdx, rdi
    rdx = v5164;

    // 0x1429448f6: add rcx, rdi
    rcx = v5188;

    // 0x1429448f9: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2966;

    // 0x142944901: add rcx, rax
    rcx = v5196;

    // 0x142944912: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3131;

    // 0x142944927: mov rax, rdi
    rax = v5240;

    // 0x14294492d: mov r8, rax
    r8 = v5251;

    // 0x142944930: mov r9, rdx
    r9 = v5252;

    // 0x142944944: mov rax, rcx
    rax = v5233;

    // 0x14294494d: add rax, r8
    rax = v5256;

    // 0x14294497f: mov rsi, rax
    rsi = v5286;

    // 0x14294498b: mov r9, rax
    r9 = v5286;

    // 0x1429449c2: mov r15, rax
    r15 = v5286;

    // 0x142944a27: mov rdx, rax
    rdx = v5643;

    // 0x142944a34: mov r15, qword ptr [rbp - 0xd0]
    r15 = v2833;

    // 0x142944a4b: mov rax, qword ptr [rbp - 0xc0]
    rax = v3116;

    // 0x142944a55: mov rdi, rdx
    rdi = v5650;

    // 0x142944a72: mov r12, qword ptr [rbp - 8]
    r12 = v2996;

    // 0x142944a7a: sub rdx, rcx
    rdx = v5713;

    // 0x142944a8e: add rsi, rdi
    rsi = v5683;

    // 0x142944a91: add rsi, rcx
    rsi = v5749;

    // 0x142944aa5: mov rax, qword ptr [rbp - 0x40]
    rax = v3077;

    // 0x142944aa9: mov rdi, rax
    rdi = v5778;

    // 0x142944aac: xor rdi, rdx
    rdi = t15;

    // 0x142944aaf: imul rdi, rdx
    rdi = t16;

    // 0x142944ab3: mov rcx, rdi
    rcx = v5789;

    // 0x142944ab6: shr rcx, 0x3c
    rcx = t17;

    // 0x142944aba: mov rsi, rdi
    rsi = v5789;

    // 0x142944abd: shr rsi, 0x20
    rsi = t18;

    // 0x142944ac1: shr rsi, cl
    rsi = t19;

    // 0x142944ace: mov r9, rax
    r9 = v5778;

    // 0x142944ad1: mov r11, rax
    r11 = v5778;

    // 0x142944ad4: xor r9, r8
    r9 = t20;

    // 0x142944ad7: imul r9, r8
    r9 = t21;

    // 0x142944adb: mov rcx, r9
    rcx = v5831;

    // 0x142944ade: shr rcx, 0x3c
    rcx = t22;

    // 0x142944ae2: mov rax, r9
    rax = v5831;

    // 0x142944ae5: shr rax, 0x20
    rax = t23;

    // 0x142944ae9: shr rax, cl
    rax = t24;

    // 0x142944aec: xor rsi, rdi
    rsi = t25;

    // 0x142944aef: imul rsi, rdx
    rsi = t26;

    // 0x142944af3: xor rax, r9
    rax = t27;

    // 0x142944af6: imul rax, r8
    rax = t28;

    // 0x142944afa: xor rsi, rax
    rsi = t29;

    // 0x142944b07: add rdx, rsi
    rdx = t30;

    // 0x142944b14: mov rdi, r11
    rdi = v5822;

    // 0x142944b17: xor rdi, rsi
    rdi = t31;

    // 0x142944b1a: imul rdi, rsi
    rdi = t32;

    // 0x142944b1e: mov rcx, rdi
    rcx = v5910;

    // 0x142944b21: shr rcx, 0x3c
    rcx = t33;

    // 0x142944b25: mov r8, rdi
    r8 = v5910;

    // 0x142944b28: shr r8, 0x20
    r8 = t34;

    // 0x142944b2c: shr r8, cl
    r8 = t35;

    // 0x142944b2f: xor r8, rdi
    r8 = t36;

    // 0x142944b32: imul r8, rsi
    r8 = t37;

    // 0x142944b36: xor r8, rax
    r8 = t38;

    // 0x142944b43: xor rdi, r8
    rdi = t39;

    // 0x142944b50: mov r8, r11
    r8 = v5822;

    // 0x142944b53: xor r8, rsi
    r8 = t40;

    // 0x142944b56: imul r8, rsi
    r8 = t41;

    // 0x142944b5a: mov rcx, r8
    rcx = v5977;

    // 0x142944b5d: shr rcx, 0x3c
    rcx = t42;

    // 0x142944b61: mov r9, r8
    r9 = v5977;

    // 0x142944b64: shr r9, 0x20
    r9 = t43;

    // 0x142944b68: shr r9, cl
    r9 = t44;

    // 0x142944b6b: xor r9, r8
    r9 = t45;

    // 0x142944b6e: imul r9, rsi
    r9 = t46;

    // 0x142944b72: xor r9, rax
    r9 = t47;

    // 0x142944b7f: xor rcx, r9
    rcx = t48;

    // 0x142944b84: or rcx, rdi
    rcx = t49;

    // 0x142944b87: sete sil
    rsi = t50;

    // 0x142944b95: mov r8, r11
    r8 = v5822;

    // 0x142944b98: xor r8, rdi
    r8 = t51;

    // 0x142944b9b: imul r8, rdi
    r8 = t52;

    // 0x142944b9f: mov rcx, r8
    rcx = v6060;

    // 0x142944ba2: shr rcx, 0x3c
    rcx = t53;

    // 0x142944ba6: mov r9, r8
    r9 = v6060;

    // 0x142944ba9: shr r9, 0x20
    r9 = t54;

    // 0x142944bad: shr r9, cl
    r9 = t55;

    // 0x142944bb0: xor r9, r8
    r9 = t56;

    // 0x142944bb3: imul r9, rdi
    r9 = t57;

    // 0x142944bb7: xor r9, rax
    r9 = t58;

    // 0x142944bca: sete r8b
    r8 = t59;

    // 0x142944bd8: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3486;

    // 0x142944bdf: xor rdi, rax
    rdi = v6126;

    // 0x142944be6: mov rcx, rdi
    rcx = v6137;

    // 0x142944bed: mov r9, rdi
    r9 = v6137;

    // 0x142944bf7: and r8d, esi
    r8 = t60;

    // 0x142944c0f: imul rdx, r8
    rdx = t61;

    // 0x142944c16: mov r14, r15
    r14 = v5654;

    // 0x142944c2a: sub rax, rdx
    rax = t62;

    // 0x142944c31: add rax, rdx
    rax = v6214;

    // 0x142944c34: mov rcx, r9
    rcx = v6196;

    // 0x142944c37: sub rcx, rax
    rcx = t63;

    // 0x142944c44: add rdi, rcx
    rdi = t64;

    // 0x142944c51: mov r11, qword ptr [rbp - 0x90]
    r11 = v4029;

    // 0x142944c58: mov r8, r11
    r8 = v6284;

    // 0x142944c5b: xor r8, rdx
    r8 = v6282;

    // 0x142944c62: mov rcx, r8
    rcx = v6295;

    // 0x142944c69: mov rsi, r8
    rsi = v6295;

    // 0x142944c80: mov r10, r11
    r10 = v6284;

    // 0x142944c83: xor r10, r9
    r10 = v6331;

    // 0x142944c8a: mov rcx, r10
    rcx = v6342;

    // 0x142944c91: mov r8, r10
    r8 = v6342;

    // 0x142944cb3: mov r9, r11
    r9 = v6284;

    // 0x142944cb6: mov rdx, r11
    rdx = v6284;

    // 0x142944cb9: xor r9, rbx
    r9 = v6393;

    // 0x142944cc0: mov rcx, r9
    rcx = v6406;

    // 0x142944cc7: mov r10, r9
    r10 = v6406;

    // 0x142944cde: mov r8, rcx
    r8 = v6437;

    // 0x142944d06: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3846;

    // 0x142944d0a: mov r11, r12
    r11 = v5721;

    // 0x142944d18: mov rcx, r8
    rcx = v6444;

    // 0x142944d2b: mov r9, rdx
    r9 = v6397;

    // 0x142944d2e: mov r12, rdx
    r12 = v6397;

    // 0x142944d31: xor r9, r8
    r9 = v6532;

    // 0x142944d38: mov rcx, r9
    rcx = v6545;

    // 0x142944d3f: mov r10, r9
    r10 = v6545;

    // 0x142944d7b: mov r8, r12
    r8 = v6536;

    // 0x142944d7e: xor r8, rdx
    r8 = v6628;

    // 0x142944d85: mov rcx, r8
    rcx = v6639;

    // 0x142944d8c: mov r10, r8
    r10 = v6639;

    // 0x142944dae: add rdi, rax
    rdi = v6254;

    // 0x142944db1: mov rcx, r10
    rcx = v6688;

    // 0x142944db4: sub rcx, rdi
    rcx = t65;

    // 0x142944dc1: add rax, rcx
    rax = t66;

    // 0x142944dcc: add rax, rdi
    rax = v6706;

    // 0x142944dd9: mov r10, qword ptr [rbp - 0x88]
    r10 = v4451;

    // 0x142944de0: mov rdi, r10
    rdi = v6759;

    // 0x142944de3: xor rdi, rsi
    rdi = v6757;

    // 0x142944dea: mov rcx, rdi
    rcx = v6770;

    // 0x142944df1: mov rdx, rdi
    rdx = v6770;

    // 0x142944df8: shr rdx, cl
    rdx = v6785;

    // 0x142944e05: mov r9, r10
    r9 = v6759;

    // 0x142944e08: mov r11, r10
    r11 = v6759;

    // 0x142944e0b: xor r9, r8
    r9 = v6799;

    // 0x142944e12: mov rcx, r9
    rcx = v6812;

    // 0x142944e19: mov r10, r9
    r10 = v6812;

    // 0x142944e4b: mov r10, r11
    r10 = v6803;

    // 0x142944e4e: mov r8, r11
    r8 = v6803;

    // 0x142944e51: xor r8, rsi
    r8 = v6879;

    // 0x142944e58: mov rcx, r8
    rcx = v6892;

    // 0x142944e5f: mov r9, r8
    r9 = v6892;

    // 0x142944e80: mov r11, qword ptr [rbp - 0x10]
    r11 = v2966;

    // 0x142944e87: mov rbx, r14
    rbx = v6220;

    // 0x142944e97: sub rsi, rax
    rsi = t67;

    // 0x142944eb7: mov r9, r10
    r9 = v6881;

    // 0x142944eba: mov r12, r10
    r12 = v6881;

    // 0x142944ebd: xor r9, r8
    r9 = v6997;

    // 0x142944ec4: mov rcx, r9
    rcx = v7010;

    // 0x142944ecb: mov r10, r9
    r10 = v7010;

    // 0x142944ed2: shr r10, cl
    r10 = v7025;

    // 0x142944ef6: mov r10, r8
    r10 = v7081;

    // 0x142944f03: mov r9, r12
    r9 = v7001;

    // 0x142944f06: xor r9, r8
    r9 = v7085;

    // 0x142944f0d: mov rcx, r9
    rcx = v7096;

    // 0x142944f14: mov r12, r9
    r12 = v7096;

    // 0x142944f36: lea rdx, [rax + rsi]
    rdx = v6749;

    // 0x142944f3a: mov rdi, r12
    rdi = v7145;

    // 0x142944f3d: sub rdi, rdx
    rdi = t68;

    // 0x142944f4a: mov r12, qword ptr [rbp - 0x48]
    r12 = v4846;

    // 0x142944f4e: xor r12, r8
    r12 = v7175;

    // 0x142944f55: mov rcx, r12
    rcx = v7186;

    // 0x142944f5c: mov r9, r12
    r9 = v7186;

    // 0x142944f70: add rcx, rdi
    rcx = t69;

    // 0x142944f73: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5130;

    // 0x142944f88: sub r9, rdx
    r9 = t70;

    // 0x142944f8b: mov r11, r10
    r11 = v7127;

    // 0x142944f96: sub r9, rcx
    r9 = v7263;

    // 0x142944fa3: add rdx, r9
    rdx = t71;

    // 0x142944fa6: add rax, qword ptr [rbp - 0xc8]
    rax = t72;

    // 0x142944fad: add rax, rsi
    rax = v7306;

    // 0x142944fb0: add rax, rcx
    rax = v7314;

    // 0x142944fbd: add rcx, rax
    rcx = t73;

    // 0x142944fc4: add rcx, rdx
    rcx = v7332;

    // 0x142944fcb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2805;

    // 0x142944fcf: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3170;

    // 0x142944fd3: sub rcx, rsi
    rcx = t74;

    // 0x142944fd6: mov rax, qword ptr [rbp - 0x18]
    rax = v6167;

    // 0x142944fda: imul rax, rcx
    rax = t75;

    // 0x142944fde: mov rdx, rcx
    rdx = v7367;

    // 0x142944fe1: mov rcx, rbx
    rcx = v6952;

    // 0x142944fed: mov r10, qword ptr [rbp - 0x98]
    r10 = v3928;

    // 0x142944ff7: mov rcx, rsi
    rcx = v7365;

    // 0x142944ffa: add rcx, rax
    rcx = t76;

    // 0x142944ffd: sub r10, rcx
    r10 = t77;

    // 0x142945009: add rax, r10
    rax = v7377;

    // 0x14294500c: sub rdx, rax
    rdx = t78;

    // 0x14294500f: or r11, r15
    r11 = v6670;

    // 0x142945012: mov rbx, r14
    rbx = v6971;

    // 0x142945015: or rbx, qword ptr [rbp - 0x20]
    rbx = v6499;

    // 0x142945019: or rbx, r11
    rbx = v7462;

    // 0x142945020: lea r15, [rcx + r10]
    r15 = v7415;

    // 0x142945024: add r15, rbx
    r15 = v7489;

    // 0x14294502c: mov r12, qword ptr [rbp - 0x120]
    r12 = v3090;

    // 0x142945033: mov ecx, r12d
    rcx = t79;

    // 0x142945036: and ecx, eax
    rcx = t80;

    // 0x142945038: add ecx, ecx
    rcx = t81;

    // 0x14294503a: lea esi, [r12 + rax]
    rsi = t82;

    // 0x142945043: and esi, edi
    rsi = t83;

    // 0x142945045: neg ecx
    rcx = t84;

    // 0x142945047: lea r13d, [r12 + rcx]
    r13 = t85;

    // 0x14294504b: add r13d, 0x5254fdf
    r13 = t86;

    // 0x142945052: and r13d, edi
    r13 = t87;

    // 0x142945055: mov rdx, r12
    rdx = v7501;

    // 0x142945058: shr rdx, 0x1d
    rdx = t88;

    // 0x14294505c: mov rcx, r12
    rcx = v7501;

    // 0x14294505f: shr rcx, 0x1c
    rcx = t89;

    // 0x142945063: and ecx, 0x1b4e7b62
    rcx = t90;

    // 0x14294506e: setb r9b
    r9 = t91;

    // 0x142945077: seta al
    rax = t92;

    // 0x14294507a: add edx, r9d
    rdx = t93;

    // 0x142945083: lea r8d, [rdx + r14]
    r8 = t94;

    // 0x142945087: mov esi, r8d
    rsi = t94;

    // 0x14294508a: and esi, edi
    rsi = t95;

    // 0x14294508c: sub r8d, ecx
    r8 = t96;

    // 0x14294508f: sub r8d, eax
    r8 = t97;

    // 0x142945092: and edi, r8d
    rdi = t98;

    // 0x142945095: shl r8, 0x1d
    r8 = t99;

    // 0x142945099: or r13, r8
    r13 = t100;

    // 0x14294509c: mov r8, r12
    r8 = v7501;

    // 0x14294509f: shr r8, 0x3a
    r8 = t101;

    // 0x1429450a3: shr r12, 0x39
    r12 = t102;

    // 0x1429450a7: and r12b, 0x11
    r12 = t103;

    // 0x1429450ae: setb r14b
    r14 = t104;

    // 0x1429450b8: sete dl
    rdx = t105;

    // 0x1429450bb: and r9b, dl
    r9 = t106;

    // 0x1429450be: or r9b, r14b
    r9 = t107;

    // 0x1429450c3: seta dl
    rdx = t108;

    // 0x1429450c6: or ecx, eax
    rcx = t109;

    // 0x1429450c8: neg ecx
    rcx = t110;

    // 0x1429450d0: sete cl
    rcx = t111;

    // 0x1429450d3: and al, cl
    rax = t112;

    // 0x1429450d5: or al, dl
    rax = t113;

    // 0x1429450d7: add al, r12b
    rax = t114;

    // 0x1429450da: add r9b, r8b
    r9 = t115;

    // 0x1429450dd: sub r9b, al
    r9 = t116;

    // 0x1429450ea: and r12, r13
    r12 = t117;

    // 0x1429450ed: sub r12, qword ptr [rbp - 0x30]
    r12 = t118;

    // 0x1429450f1: add r9b, 8
    r9 = t119;

    // 0x1429450f5: movzx eax, r9b
    rax = t120;

    // 0x1429450f9: shl rax, 0x3a
    rax = t121;

    // 0x1429450fd: add r12, rax
    r12 = t122;

    // 0x142945100: sub r12, r10
    r12 = v7855;

    // 0x142945103: sub r12, rbx
    r12 = v7863;

    // 0x142945106: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7227;

    // 0x14294510e: add r12, r15
    r12 = v7491;

    // 0x142945111: mov r8, qword ptr [rbp - 0x58]
    r8 = v6971;

    // 0x142945115: mov rcx, r8
    rcx = v7893;

    // 0x142945118: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3026;

    // 0x14294511f: or rcx, r9
    rcx = v7897;

    // 0x142945122: or rcx, r11
    rcx = v7899;

    // 0x14294512e: mov rax, qword ptr [rbp - 0x78]
    rax = v3064;

    // 0x142945132: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3144;

    // 0x142945139: sub rax, rdx
    rax = t123;

    // 0x142945144: mov r10, r14
    r10 = v7942;

    // 0x142945147: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6499;

    // 0x14294514b: or r10, rdi
    r10 = v7951;

    // 0x14294514e: or r10, rcx
    r10 = v7906;

    // 0x142945155: mov rcx, rsi
    rcx = v7879;

    // 0x142945158: or rcx, r10
    rcx = v7960;

    // 0x14294515b: imul rax, rcx
    rax = v7932;

    // 0x14294515f: add rax, rdx
    rax = t124;

    // 0x142945166: mov r10, qword ptr [rbp - 0x40]
    r10 = v3077;

    // 0x14294516a: mov rax, r10
    rax = v8010;

    // 0x14294516d: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3209;

    // 0x142945174: sub rax, rdx
    rax = v8012;

    // 0x142945177: or r14, r9
    r14 = v7897;

    // 0x14294517a: mov rsi, rdi
    rsi = v7951;

    // 0x14294517d: or rsi, r14
    rsi = v8024;

    // 0x142945180: or rsi, qword ptr [rbp - 0x60]
    rsi = v8033;

    // 0x142945184: imul rsi, rax
    rsi = v8016;

    // 0x142945188: add rsi, rdx
    rsi = v8047;

    // 0x142945195: mov r11, qword ptr [rbp - 0x88]
    r11 = v4451;

    // 0x14294519c: mov rax, r11
    rax = v8061;

    // 0x1429451a3: mov rdx, r10
    rdx = v8010;

    // 0x1429451a6: imul rdx, rdi
    rdx = t125;

    // 0x1429451aa: sub rax, rsi
    rax = t126;

    // 0x1429451b1: add rax, rsi
    rax = v8051;

    // 0x1429451b4: sub rdx, rax
    rdx = t127;

    // 0x1429451d7: mov rsi, r11
    rsi = v8061;

    // 0x142945228: mov r15, qword ptr [rbp - 0x70]
    r15 = v5210;

    // 0x14294522c: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v5757;

    // 0x142945256: mov rdi, r13
    rdi = v8299;

    // 0x142945259: sub rdi, rax
    rdi = t128;

    // 0x14294525c: sub rdi, rdx
    rdi = v8308;

    // 0x14294525f: add rdx, rax
    rdx = v8087;

    // 0x142945262: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7227;

    // 0x14294526a: add rdx, rdi
    rdx = v8324;

    // 0x142945271: mov r11, qword ptr [rbp - 0x98]
    r11 = v3928;

    // 0x142945278: mov rax, r11
    rax = v8357;

    // 0x14294527b: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3183;

    // 0x142945282: or rax, rsi
    rax = v8361;

    // 0x142945285: lea rdi, [r11 + rsi]
    rdi = v8361;

    // 0x142945289: mov r8, rdi
    r8 = v8370;

    // 0x14294528f: mov rax, r11
    rax = v8357;

    // 0x14294529f: and r8, rdx
    r8 = t129;

    // 0x1429452a6: shr rsi, 0x28
    rsi = t130;

    // 0x1429452ad: or r10d, esi
    r10 = t131;

    // 0x1429452b3: adc r11d, esi
    r11 = t132;

    // 0x1429452bc: sbb r11d, r10d
    r11 = t133;

    // 0x1429452bf: shl r11, 0x28
    r11 = t134;

    // 0x1429452c3: or r11, rdi
    r11 = v8465;

    // 0x1429452c6: mov rax, qword ptr [rbp - 0x80]
    rax = v3118;

    // 0x1429452ca: sub rax, r11
    rax = t135;

    // 0x1429452cd: imul rax, rcx
    rax = v8481;

    // 0x1429452d1: add rax, r11
    rax = t136;

    // 0x1429452d8: mov rax, qword ptr [rbp - 0x28]
    rax = v3131;

    // 0x1429452dc: mov rcx, rax
    rcx = v8512;

    // 0x1429452df: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5650;

    // 0x1429452e9: mov r10, rcx
    r10 = v8518;

    // 0x1429452ec: imul r10, qword ptr [rbp - 0x18]
    r10 = t137;

    // 0x1429452f1: add rsi, r10
    rsi = t138;

    // 0x142945302: sub r8, rsi
    r8 = t139;

    // 0x142945305: mov rdi, r8
    rdi = v8546;

    // 0x14294531b: sub rdx, rsi
    rdx = t139;

    // 0x14294531e: sub rdx, rdi
    rdx = v8566;

    // 0x142945326: sub r8, rdi
    r8 = v8546;

    // 0x142945329: sub r8, rdx
    r8 = v8586;

    // 0x14294532c: add r10, rdi
    r10 = v8528;

    // 0x14294532f: sub rcx, r10
    rcx = t140;

    // 0x142945338: sub rax, rsi
    rax = t139;

    // 0x14294533b: add rax, qword ptr [rbp - 0x118]
    rax = v8625;

    // 0x142945342: lea r10, [rsi + rdi]
    r10 = v8532;

    // 0x142945346: sub rax, rdi
    rax = v8633;

    // 0x14294534e: sub rcx, r8
    rcx = v8610;

    // 0x142945351: sub rcx, rdx
    rcx = v8655;

    // 0x142945354: sub rax, r8
    rax = v8643;

    // 0x142945357: sub rax, rdx
    rax = v8671;

    // 0x14294535a: add rdx, r10
    rdx = v8641;

    // 0x14294535d: add rdx, r8
    rdx = v8687;

    // 0x142945360: mov rsi, qword ptr [rbp - 8]
    rsi = v7127;

    // 0x142945364: or rsi, qword ptr [rbp - 0x58]
    rsi = v6971;

    // 0x14294536c: mov r8, rsi
    r8 = v8705;

    // 0x142945373: sub rax, rcx
    rax = v8679;

    // 0x142945376: add rdx, rcx
    rdx = v8695;

    // 0x142945379: mov rsi, rbx
    rsi = v8332;

    // 0x142945380: add rdx, rax
    rdx = v8737;

    // 0x142945383: mov rax, qword ptr [rbp - 0xd8]
    rax = v6608;

    // 0x14294539b: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3026;

    // 0x1429453a5: mov rax, qword ptr [rbp - 0xb8]
    rax = v3727;

    // 0x1429453b1: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3629;

    // 0x1429453d1: mov rcx, r8
    rcx = v8716;

    // 0x1429453d4: or rcx, rsi
    rcx = v8745;

    // 0x1429453d7: or rcx, rdi
    rcx = v8826;

    // 0x1429453e4: imul rdi, rcx
    rdi = v8849;

    // 0x1429453f5: imul r15, qword ptr [rbp - 0x158]
    r15 = v2820;

    // 0x142945407: mov rax, qword ptr [rbp - 0xa8]
    rax = v3486;

    // 0x14294540e: mov r10, rax
    r10 = v8871;

    // 0x142945411: xor r10, rdi
    r10 = v8869;

    // 0x142945418: mov rcx, r10
    rcx = v8882;

    // 0x14294541f: mov r11, r10
    r11 = v8882;

    // 0x14294543a: xor rax, r10
    rax = v8922;

    // 0x142945441: mov rcx, rax
    rcx = v8931;

    // 0x142945448: mov r11, rax
    r11 = v8931;

    // 0x14294545c: mov r8, qword ptr [rbp - 0x150]
    r8 = v3157;

    // 0x142945463: mov esi, r8d
    rsi = t141;

    // 0x142945466: and esi, r9d
    rsi = t142;

    // 0x142945470: lea eax, [r10 + r8]
    rax = t143;

    // 0x142945474: add eax, 0x73d34e5c
    rax = t144;

    // 0x142945482: and eax, r9d
    rax = t145;

    // 0x142945485: mov ecx, r8d
    rcx = t146;

    // 0x142945488: shr ecx, 0xe
    rcx = t147;

    // 0x14294548b: mov r10d, ecx
    r10 = t147;

    // 0x14294548e: and r10d, r9d
    r10 = t148;

    // 0x14294549e: seta r11b
    r11 = t149;

    // 0x1429454a2: add r14d, r11d
    r14 = t150;

    // 0x1429454a5: add ecx, r14d
    rcx = t151;

    // 0x1429454a8: and r9d, ecx
    r9 = t152;

    // 0x1429454ab: shl ecx, 0xe
    rcx = t153;

    // 0x1429454ae: or ecx, eax
    rcx = t154;

    // 0x1429454b0: mov eax, r8d
    rax = t155;

    // 0x1429454b3: shr eax, 0x1c
    rax = t156;

    // 0x1429454b9: add dil, al
    rdi = t157;

    // 0x1429454c0: mov rax, qword ptr [rbp - 0x148]
    rax = v2673;

    // 0x1429454c7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7344;

    // 0x1429454d2: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7991;

    // 0x1429454da: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8338;

    // 0x1429454e2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8493;

    // 0x1429454fb: mov r12, rax
    r12 = v9151;

    // 0x1429454fe: seta al
    rax = t158;

    // 0x142945508: sete dl
    rdx = t159;

    // 0x14294550b: and r11b, dl
    r11 = t160;

    // 0x14294550e: or r11b, al
    r11 = t161;

    // 0x142945511: add r11b, dil
    r11 = t162;

    // 0x142945514: movzx eax, r11b
    rax = t163;

    // 0x142945518: shl eax, 0x1c
    rax = t164;

    // 0x14294551b: and ecx, 0xfffffff
    rcx = t165;

    // 0x142945521: or ecx, eax
    rcx = t166;

    // 0x14294552d: imul rax, rcx
    rax = t167;

    // 0x14294553b: imul rdx, rcx
    rdx = t168;

    // 0x14294553f: add rdx, r8
    rdx = t169;

    // 0x142945542: or rbx, qword ptr [rbp - 0xb0]
    rbx = v3829;

    // 0x142945549: or rbx, qword ptr [rbp - 0xb8]
    rbx = v3727;

    // 0x142945550: mov r10, qword ptr [rbp - 0x38]
    r10 = v7227;

    // 0x142945554: or rbx, r10
    rbx = v9335;

    // 0x142945557: or rbx, qword ptr [rbp - 0x50]
    rbx = v7906;

    // 0x14294555b: imul rbx, rdx
    rbx = v9313;

    // 0x14294555f: add rbx, rax
    rbx = t170;

    // 0x14294556a: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3196;

    // 0x142945571: mov rax, qword ptr [rbp - 0x90]
    rax = v4029;

    // 0x142945578: sub rcx, rax
    rcx = v9374;

    // 0x14294557b: imul rcx, qword ptr [rbp - 0x30]
    rcx = v9378;

    // 0x142945580: sub r13, rax
    r13 = v8299;

    // 0x142945583: add rax, rcx
    rax = v9386;

    // 0x142945586: sub r13, rcx
    r13 = t171;

    // 0x14294558d: add r13, rax
    r13 = v9398;

    // 0x142945598: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6196;

    // 0x14294559f: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6688;

    // 0x1429455b6: mov r8, qword ptr [rbp - 0x60]
    r8 = v6670;

    // 0x1429455be: add rax, rcx
    rax = v9437;

    // 0x1429455d3: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7145;

    // 0x1429455dd: sub rdx, rcx
    rdx = v9489;

    // 0x1429455e0: mov rsi, rdx
    rsi = v9497;

    // 0x1429455fc: add rax, rcx
    rax = v9521;

    // 0x14294560c: add rcx, rdx
    rcx = v9539;

    // 0x142945621: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6167;

    // 0x142945625: imul rax, rcx
    rax = t172;

    // 0x142945633: imul rdx, rcx
    rdx = t173;

    // 0x142945641: add rcx, rdx
    rcx = t174;

    // 0x142945649: sub rdx, rcx
    rdx = v9576;

    // 0x142945656: add rsi, rdx
    rsi = t175;

    // 0x14294565e: sub rdx, rsi
    rdx = v9594;

    // 0x14294566b: add rdi, rdx
    rdi = t176;

    // 0x142945672: sub rdx, rdi
    rdx = v9616;

    // 0x14294567f: add r9, rdx
    r9 = t177;

    // 0x142945687: sub rdx, r9
    rdx = v9638;

    // 0x142945694: add r8, rdx
    r8 = t178;

    // 0x14294569b: add rax, qword ptr [rbp - 0xc0]
    rax = t179;

    // 0x1429456a2: add rax, rcx
    rax = v9682;

    // 0x1429456a5: add rax, rsi
    rax = v9690;

    // 0x1429456a8: add rax, rdi
    rax = v9698;

    // 0x1429456ab: add rax, r9
    rax = v9706;

    // 0x1429456ae: add rax, r8
    rax = v9714;

    // 0x1429456bb: add rcx, rax
    rcx = t180;

    // 0x1429456be: add rcx, qword ptr [rbp - 0x10]
    rcx = t181;

    // 0x1429456c9: pop rbp
    rbp = v2057;

    // 0x1403ab3b2: mov rsp, r12
    rsp = v9238;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7885;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9177;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9190;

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
    r9 = v9203;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8751;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8865;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9355;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9418;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ab3c2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t182;
    *(uint8_t*)0x7fff001fee4e = t183;
    *(uint8_t*)0x7fff001fee4d = t184;
    *(uint8_t*)0x7fff001fee4c = t185;
    *(uint8_t*)0x7fff001fee4b = t186;
    *(uint8_t*)0x7fff001fee4a = t187;
    *(uint8_t*)0x7fff001fee49 = t188;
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
    *(uint8_t*)0x7fff001fee77 = t189;
    *(uint8_t*)0x7fff001fee76 = t190;
    *(uint8_t*)0x7fff001fee75 = t191;
    *(uint8_t*)0x7fff001fee74 = t192;
    *(uint8_t*)0x7fff001fee73 = t193;
    *(uint8_t*)0x7fff001fee72 = t194;
    *(uint8_t*)0x7fff001fee71 = t195;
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
    *(uint8_t*)0x7fff001fee97 = t196;
    *(uint8_t*)0x7fff001fee96 = t197;
    *(uint8_t*)0x7fff001fee95 = t198;
    *(uint8_t*)0x7fff001fee94 = t199;
    *(uint8_t*)0x7fff001fee93 = t200;
    *(uint8_t*)0x7fff001fee92 = t201;
    *(uint8_t*)0x7fff001fee91 = t202;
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
    *(uint8_t*)0x7fff001feecf = t203;
    *(uint8_t*)0x7fff001feece = t204;
    *(uint8_t*)0x7fff001feecd = t205;
    *(uint8_t*)0x7fff001feecc = t206;
    *(uint8_t*)0x7fff001feecb = t207;
    *(uint8_t*)0x7fff001feeca = t208;
    *(uint8_t*)0x7fff001feec9 = t209;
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
    *(uint8_t*)0x7fff001fee27 = t210;
    *(uint8_t*)0x7fff001fee26 = t211;
    *(uint8_t*)0x7fff001fee25 = t212;
    *(uint8_t*)0x7fff001fee24 = t213;
    *(uint8_t*)0x7fff001fee23 = t214;
    *(uint8_t*)0x7fff001fee22 = t215;
    *(uint8_t*)0x7fff001fee21 = t216;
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
    *(uint8_t*)0x7fff001fef2f = t217;
    *(uint8_t*)0x7fff001fef2e = t218;
    *(uint8_t*)0x7fff001fef2d = t219;
    *(uint8_t*)0x7fff001fef2c = t220;
    *(uint8_t*)0x7fff001fef2b = t221;
    *(uint8_t*)0x7fff001fef2a = t222;
    *(uint8_t*)0x7fff001fef29 = t223;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t224;
    *(uint8_t*)0x7fff001fef3e = t225;
    *(uint8_t*)0x7fff001fef3d = t226;
    *(uint8_t*)0x7fff001fef3c = t227;
    *(uint8_t*)0x7fff001fef3b = t228;
    *(uint8_t*)0x7fff001fef3a = t229;
    *(uint8_t*)0x7fff001fef39 = t230;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t231;
    *(uint8_t*)0x7fff001fef46 = t232;
    *(uint8_t*)0x7fff001fef45 = t233;
    *(uint8_t*)0x7fff001fef44 = t234;
    *(uint8_t*)0x7fff001fef43 = t235;
    *(uint8_t*)0x7fff001fef42 = t236;
    *(uint8_t*)0x7fff001fef41 = t237;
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
    *(uint8_t*)0x7fff001fef67 = t238;
    *(uint8_t*)0x7fff001fef66 = t239;
    *(uint8_t*)0x7fff001fef65 = t240;
    *(uint8_t*)0x7fff001fef64 = t241;
    *(uint8_t*)0x7fff001fef63 = t242;
    *(uint8_t*)0x7fff001fef62 = t243;
    *(uint8_t*)0x7fff001fef61 = t244;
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
    *(uint8_t*)0x7fff001fef97 = t245;
    *(uint8_t*)0x7fff001fef96 = t246;
    *(uint8_t*)0x7fff001fef95 = t247;
    *(uint8_t*)0x7fff001fef94 = t248;
    *(uint8_t*)0x7fff001fef93 = t249;
    *(uint8_t*)0x7fff001fef92 = t250;
    *(uint8_t*)0x7fff001fef91 = t251;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t252;
    *(uint8_t*)0x7fff001fef9e = t253;
    *(uint8_t*)0x7fff001fef9d = t254;
    *(uint8_t*)0x7fff001fef9c = t255;
    *(uint8_t*)0x7fff001fef9b = t256;
    *(uint8_t*)0x7fff001fef9a = t257;
    *(uint8_t*)0x7fff001fef99 = t258;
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
    *(uint8_t*)0x7fff001fefb7 = t259;
    *(uint8_t*)0x7fff001fefb6 = t260;
    *(uint8_t*)0x7fff001fefb5 = t261;
    *(uint8_t*)0x7fff001fefb4 = t262;
    *(uint8_t*)0x7fff001fefb3 = t263;
    *(uint8_t*)0x7fff001fefb2 = t264;
    *(uint8_t*)0x7fff001fefb1 = t265;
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

    // 0x140433ff8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f40719: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f4072a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14294412b: push rbp
    *(uint8_t*)0x7fff001fee37 = t238;
    *(uint8_t*)0x7fff001fee36 = t239;
    *(uint8_t*)0x7fff001fee35 = t240;
    *(uint8_t*)0x7fff001fee34 = t241;
    *(uint8_t*)0x7fff001fee33 = t242;
    *(uint8_t*)0x7fff001fee32 = t243;
    *(uint8_t*)0x7fff001fee31 = t244;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14294413a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x50;
    *(uint8_t*)0x7fff001fed6e = 0xcc;
    *(uint8_t*)0x7fff001fed6d = 0x7;
    *(uint8_t*)0x7fff001fed6c = 0xdd;
    *(uint8_t*)0x7fff001fed6b = 0x1d;
    *(uint8_t*)0x7fff001fed6a = 0x96;
    *(uint8_t*)0x7fff001fed69 = 0xf9;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x142944146: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t266;
    *(uint8_t*)0x7fff001fede6 = t267;
    *(uint8_t*)0x7fff001fede5 = t268;
    *(uint8_t*)0x7fff001fede4 = t269;
    *(uint8_t*)0x7fff001fede3 = t270;
    *(uint8_t*)0x7fff001fede2 = t271;
    *(uint8_t*)0x7fff001fede1 = t272;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x142944157: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t273;
    *(uint8_t*)0x7fff001fecde = t274;
    *(uint8_t*)0x7fff001fecdd = t275;
    *(uint8_t*)0x7fff001fecdc = t276;
    *(uint8_t*)0x7fff001fecdb = t277;
    *(uint8_t*)0x7fff001fecda = t278;
    *(uint8_t*)0x7fff001fecd9 = t279;
    *(uint64_t*)0x7fff001fecd8 = v2820;

    // 0x1429441a2: add edx, eax
    *(bytes<0>*)<sym> = t280;

    // 0x1429441a6: cmp rsi, rdi
    *(bytes<0>*)<sym> = t281;

    // 0x1429441af: cmp r8, 8
    *(bytes<0>*)<sym> = t282;

    // 0x1429441b3: adc ecx, edx
    *(bytes<0>*)<sym> = t283;

    // 0x1429441c8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x723853335270fd7a;

    // 0x1429441ce: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2966;

    // 0x1429441de: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe566e65135bd2644;

    // 0x1429441e5: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2996;

    // 0x1429441f5: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe566e65135bd2643;

    // 0x1429441fc: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3026;

    // 0x14294421f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t284;
    *(uint8_t*)0x7fff001fedbe = t285;
    *(uint8_t*)0x7fff001fedbd = t286;
    *(uint8_t*)0x7fff001fedbc = t287;
    *(uint8_t*)0x7fff001fedbb = t288;
    *(uint8_t*)0x7fff001fedba = t289;
    *(uint8_t*)0x7fff001fedb9 = t290;
    *(uint64_t*)0x7fff001fedb8 = v3064;

    // 0x142944228: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t291;
    *(uint8_t*)0x7fff001fedf6 = t292;
    *(uint8_t*)0x7fff001fedf5 = t293;
    *(uint8_t*)0x7fff001fedf4 = t294;
    *(uint8_t*)0x7fff001fedf3 = t295;
    *(uint8_t*)0x7fff001fedf2 = t296;
    *(uint8_t*)0x7fff001fedf1 = t297;
    *(uint64_t*)0x7fff001fedf0 = v3077;

    // 0x142944234: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t298;
    *(uint8_t*)0x7fff001fed16 = t299;
    *(uint8_t*)0x7fff001fed15 = t300;
    *(uint8_t*)0x7fff001fed14 = t301;
    *(uint8_t*)0x7fff001fed13 = t302;
    *(uint8_t*)0x7fff001fed12 = t303;
    *(uint8_t*)0x7fff001fed11 = t304;
    *(uint64_t*)0x7fff001fed10 = v3090;

    // 0x142944243: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3103;

    // 0x142944257: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t305;
    *(uint8_t*)0x7fff001fedb6 = t306;
    *(uint8_t*)0x7fff001fedb5 = t307;
    *(uint8_t*)0x7fff001fedb4 = t308;
    *(uint8_t*)0x7fff001fedb3 = t309;
    *(uint8_t*)0x7fff001fedb2 = t310;
    *(uint8_t*)0x7fff001fedb1 = t311;
    *(uint64_t*)0x7fff001fedb0 = v3118;

    // 0x142944263: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3131;

    // 0x14294426f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t312;
    *(uint8_t*)0x7fff001fed06 = t313;
    *(uint8_t*)0x7fff001fed05 = t314;
    *(uint8_t*)0x7fff001fed04 = t315;
    *(uint8_t*)0x7fff001fed03 = t316;
    *(uint8_t*)0x7fff001fed02 = t317;
    *(uint8_t*)0x7fff001fed01 = t318;
    *(uint64_t*)0x7fff001fed00 = v3144;

    // 0x14294427e: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t319;
    *(uint8_t*)0x7fff001fece6 = t320;
    *(uint8_t*)0x7fff001fece5 = t321;
    *(uint8_t*)0x7fff001fece4 = t322;
    *(uint8_t*)0x7fff001fece3 = t323;
    *(uint8_t*)0x7fff001fece2 = t324;
    *(uint8_t*)0x7fff001fece1 = t325;
    *(uint64_t*)0x7fff001fece0 = v3157;

    // 0x14294428d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t326;
    *(uint8_t*)0x7fff001fee06 = t327;
    *(uint8_t*)0x7fff001fee05 = t328;
    *(uint8_t*)0x7fff001fee04 = t329;
    *(uint8_t*)0x7fff001fee03 = t330;
    *(uint8_t*)0x7fff001fee02 = t331;
    *(uint8_t*)0x7fff001fee01 = t332;
    *(uint64_t*)0x7fff001fee00 = v3170;

    // 0x142944299: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t333;
    *(uint8_t*)0x7fff001fecfe = t334;
    *(uint8_t*)0x7fff001fecfd = t335;
    *(uint8_t*)0x7fff001fecfc = t336;
    *(uint8_t*)0x7fff001fecfb = t337;
    *(uint8_t*)0x7fff001fecfa = t338;
    *(uint8_t*)0x7fff001fecf9 = t339;
    *(uint64_t*)0x7fff001fecf8 = v3183;

    // 0x1429442a8: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t340;
    *(uint8_t*)0x7fff001fecd6 = t341;
    *(uint8_t*)0x7fff001fecd5 = t342;
    *(uint8_t*)0x7fff001fecd4 = t343;
    *(uint8_t*)0x7fff001fecd3 = t344;
    *(uint8_t*)0x7fff001fecd2 = t345;
    *(uint8_t*)0x7fff001fecd1 = t346;
    *(uint64_t*)0x7fff001fecd0 = v3196;

    // 0x1429442b3: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3209;

    // 0x142944303: cmp r8, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142944369: cmp r15, r10
    *(bytes<0>*)<sym> = v3430;

    // 0x142944370: cmp r11, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1429443ab: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1429443f7: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3629;

    // 0x14294440b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3486;

    // 0x142944448: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3727;

    // 0x142944492: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142944499: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3829;

    // 0x1429444cb: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3116;

    // 0x1429444ea: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3928;

    // 0x142944515: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3846;

    // 0x142944537: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4029;

    // 0x142944588: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x19;
    *(uint8_t*)0x7fff001fed66 = 0x36;
    *(uint8_t*)0x7fff001fed65 = 0x70;
    *(uint8_t*)0x7fff001fed64 = 0xc3;
    *(uint8_t*)0x7fff001fed63 = 0xad;
    *(uint8_t*)0x7fff001fed62 = 0x95;
    *(uint8_t*)0x7fff001fed61 = 0x50;
    *(uint64_t*)0x7fff001fed60 = v2833;

    // 0x142944592: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4122;

    // 0x142944712: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4451;

    // 0x1429447ab: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4753;

    // 0x1429447bd: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429447c3: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294484e: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4846;

    // 0x1429448c3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x602c9c891d403627;

    // 0x1429448d0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5130;

    // 0x142944904: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xe9;
    *(uint8_t*)0x7fff001fedc6 = 0x8e;
    *(uint8_t*)0x7fff001fedc5 = 0xcc;
    *(uint8_t*)0x7fff001fedc4 = 0xdd;
    *(uint8_t*)0x7fff001fedc3 = 0xb5;
    *(uint8_t*)0x7fff001fedc2 = 0xed;
    *(uint8_t*)0x7fff001fedc1 = 0x12;
    *(uint64_t*)0x7fff001fedc0 = v5210;

    // 0x14294499c: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429449a3: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x48ba93;

    // 0x1429449e1: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429449f1: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142944a05: cmp esi, edi
    *(bytes<0>*)<sym> = 0x5cf58f;

    // 0x142944a58: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xb4;
    *(uint8_t*)0x7fff001fed2e = 0x73;
    *(uint8_t*)0x7fff001fed2d = 0xee;
    *(uint8_t*)0x7fff001fed2c = 0x7a;
    *(uint8_t*)0x7fff001fed2b = 0xc7;
    *(uint8_t*)0x7fff001fed2a = 0xc8;
    *(uint8_t*)0x7fff001fed29 = 0xba;
    *(uint64_t*)0x7fff001fed28 = v5650;

    // 0x142944a94: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xb4;
    *(uint8_t*)0x7fff001fed3e = 0x73;
    *(uint8_t*)0x7fff001fed3d = 0xee;
    *(uint8_t*)0x7fff001fed3c = 0x7a;
    *(uint8_t*)0x7fff001fed3b = 0xc7;
    *(uint8_t*)0x7fff001fed3a = 0xc8;
    *(uint8_t*)0x7fff001fed39 = 0xba;
    *(uint64_t*)0x7fff001fed38 = v5757;

    // 0x142944bc7: cmp r9, rax
    *(bytes<0>*)<sym> = t347;

    // 0x142944bf7: and r8d, esi
    *(bytes<0>*)<sym> = t348;

    // 0x142944bfa: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t349;
    *(uint8_t*)0x7fff001fee1e = t350;
    *(uint8_t*)0x7fff001fee1d = t351;
    *(uint8_t*)0x7fff001fee1c = t352;
    *(uint8_t*)0x7fff001fee1b = t353;
    *(uint8_t*)0x7fff001fee1a = t354;
    *(uint8_t*)0x7fff001fee19 = t355;
    *(uint64_t*)0x7fff001fee18 = v6167;

    // 0x142944c08: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x16;
    *(uint8_t*)0x7fff001fed26 = 0xa;
    *(uint8_t*)0x7fff001fed25 = 0x75;
    *(uint8_t*)0x7fff001fed24 = 0x67;
    *(uint8_t*)0x7fff001fed23 = 0x84;
    *(uint8_t*)0x7fff001fed22 = 0x3;
    *(uint8_t*)0x7fff001fed21 = 0xa0;
    *(uint64_t*)0x7fff001fed20 = v6196;

    // 0x142944c1c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6222;

    // 0x142944ce1: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x53;
    *(uint8_t*)0x7fff001fed56 = 0x40;
    *(uint8_t*)0x7fff001fed55 = 0x31;
    *(uint8_t*)0x7fff001fed54 = 0x2d;
    *(uint8_t*)0x7fff001fed53 = 0xe4;
    *(uint8_t*)0x7fff001fed52 = 0x80;
    *(uint8_t*)0x7fff001fed51 = 0x39;
    *(uint64_t*)0x7fff001fed50 = v6437;

    // 0x142944cff: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x86;
    *(uint8_t*)0x7fff001fed4e = 0xb4;
    *(uint8_t*)0x7fff001fed4d = 0x58;
    *(uint8_t*)0x7fff001fed4c = 0x2;
    *(uint8_t*)0x7fff001fed4b = 0xac;
    *(uint8_t*)0x7fff001fed4a = 0xb6;
    *(uint8_t*)0x7fff001fed49 = 0x9;
    *(uint64_t*)0x7fff001fed48 = v6477;

    // 0x142944d10: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6499;

    // 0x142944d66: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x2f;
    *(uint8_t*)0x7fff001fed5e = 0xfb;
    *(uint8_t*)0x7fff001fed5d = 0x21;
    *(uint8_t*)0x7fff001fed5c = 0x65;
    *(uint8_t*)0x7fff001fed5b = 0xea;
    *(uint8_t*)0x7fff001fed5a = 0xbb;
    *(uint8_t*)0x7fff001fed59 = 0x92;
    *(uint64_t*)0x7fff001fed58 = v6608;

    // 0x142944da7: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0xfd;
    *(uint8_t*)0x7fff001fed36 = 0x2b;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xa6;
    *(uint8_t*)0x7fff001fed33 = 0x60;
    *(uint8_t*)0x7fff001fed32 = 0x52;
    *(uint8_t*)0x7fff001fed31 = 0x1e;
    *(uint64_t*)0x7fff001fed30 = v6688;

    // 0x142944dc8: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6670;

    // 0x142944ea2: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6971;

    // 0x142944eef: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x74849611aba9f80b;

    // 0x142944f2f: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0xfc;
    *(uint8_t*)0x7fff001fed46 = 0x4d;
    *(uint8_t*)0x7fff001fed45 = 0xf4;
    *(uint8_t*)0x7fff001fed44 = 0xd6;
    *(uint8_t*)0x7fff001fed43 = 0xc1;
    *(uint8_t*)0x7fff001fed42 = 0x8c;
    *(uint8_t*)0x7fff001fed41 = 0x6f;
    *(uint64_t*)0x7fff001fed40 = v7145;

    // 0x142944f7a: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7227;

    // 0x142944f8e: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7127;

    // 0x142944fc7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t356;
    *(uint8_t*)0x7fff001fee26 = t357;
    *(uint8_t*)0x7fff001fee25 = t358;
    *(uint8_t*)0x7fff001fee24 = t359;
    *(uint8_t*)0x7fff001fee23 = t360;
    *(uint8_t*)0x7fff001fee22 = t361;
    *(uint8_t*)0x7fff001fee21 = t362;
    *(uint64_t*)0x7fff001fee20 = v7344;

    // 0x142945000: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t363;
    *(uint8_t*)0x7fff001fee06 = t364;
    *(uint8_t*)0x7fff001fee05 = t365;
    *(uint8_t*)0x7fff001fee04 = t366;
    *(uint8_t*)0x7fff001fee03 = t367;
    *(uint8_t*)0x7fff001fee02 = t368;
    *(uint8_t*)0x7fff001fee01 = t369;
    *(uint64_t*)0x7fff001fee00 = v7415;

    // 0x142945033: mov ecx, r12d
    *(bytes<0>*)<sym> = t370;

    // 0x142945036: and ecx, eax
    *(bytes<0>*)<sym> = t371;

    // 0x142945038: add ecx, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x14294503a: lea esi, [r12 + rax]
    *(bytes<0>*)<sym> = t373;

    // 0x142945043: and esi, edi
    *(bytes<0>*)<sym> = t374;

    // 0x142945045: neg ecx
    *(bytes<0>*)<sym> = t375;

    // 0x142945047: lea r13d, [r12 + rcx]
    *(bytes<0>*)<sym> = t376;

    // 0x14294504b: add r13d, 0x5254fdf
    *(bytes<0>*)<sym> = t377;

    // 0x142945052: and r13d, edi
    *(bytes<0>*)<sym> = t378;

    // 0x142945063: and ecx, 0x1b4e7b62
    *(bytes<0>*)<sym> = t379;

    // 0x14294506c: cmp esi, eax
    *(bytes<0>*)<sym> = t380;

    // 0x142945074: cmp r13d, esi
    *(bytes<0>*)<sym> = t381;

    // 0x14294507a: add edx, r9d
    *(bytes<0>*)<sym> = t382;

    // 0x142945083: lea r8d, [rdx + r14]
    *(bytes<0>*)<sym> = t383;

    // 0x14294508a: and esi, edi
    *(bytes<0>*)<sym> = t384;

    // 0x14294508c: sub r8d, ecx
    *(bytes<0>*)<sym> = t385;

    // 0x14294508f: sub r8d, eax
    *(bytes<0>*)<sym> = t386;

    // 0x142945092: and edi, r8d
    *(bytes<0>*)<sym> = t387;

    // 0x1429450ab: cmp esi, r14d
    *(bytes<0>*)<sym> = t388;

    // 0x1429450b2: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t389;

    // 0x1429450c1: cmp edi, esi
    *(bytes<0>*)<sym> = t390;

    // 0x1429450c6: or ecx, eax
    *(bytes<0>*)<sym> = t391;

    // 0x1429450c8: neg ecx
    *(bytes<0>*)<sym> = t392;

    // 0x1429450ca: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t393;

    // 0x1429450f5: movzx eax, r9b
    *(bytes<0>*)<sym> = t394;
    *(bytes<0>*)<sym> = t395;

    // 0x142945125: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7906;

    // 0x142945151: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7960;

    // 0x142945162: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t396;
    *(uint8_t*)0x7fff001fedbe = t397;
    *(uint8_t*)0x7fff001fedbd = t398;
    *(uint8_t*)0x7fff001fedbc = t399;
    *(uint8_t*)0x7fff001fedbb = t400;
    *(uint8_t*)0x7fff001fedba = t401;
    *(uint8_t*)0x7fff001fedb9 = t402;
    *(uint64_t*)0x7fff001fedb8 = v7991;

    // 0x1429451fa: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142945216: cmp r11w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142945233: mov qword ptr [r11 + r15], rbx
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v8239;

    // 0x14294523d: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14294526d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t403;
    *(uint8_t*)0x7fff001fedf6 = t404;
    *(uint8_t*)0x7fff001fedf5 = t405;
    *(uint8_t*)0x7fff001fedf4 = t406;
    *(uint8_t*)0x7fff001fedf3 = t407;
    *(uint8_t*)0x7fff001fedf2 = t408;
    *(uint8_t*)0x7fff001fedf1 = t409;
    *(uint64_t*)0x7fff001fedf0 = v8338;

    // 0x1429452ad: or r10d, esi
    *(bytes<0>*)<sym> = t410;

    // 0x1429452b0: cmp r8, rax
    *(bytes<0>*)<sym> = v8393;

    // 0x1429452b3: adc r11d, esi
    *(bytes<0>*)<sym> = t411;

    // 0x1429452b9: cmp r8, rdi
    *(bytes<0>*)<sym> = v8393;

    // 0x1429452bc: sbb r11d, r10d
    *(bytes<0>*)<sym> = t412;

    // 0x1429452d4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t413;
    *(uint8_t*)0x7fff001fedb6 = t414;
    *(uint8_t*)0x7fff001fedb5 = t415;
    *(uint8_t*)0x7fff001fedb4 = t416;
    *(uint8_t*)0x7fff001fedb3 = t417;
    *(uint8_t*)0x7fff001fedb2 = t418;
    *(uint8_t*)0x7fff001fedb1 = t419;
    *(uint64_t*)0x7fff001fedb0 = v8493;

    // 0x14294536f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8705;

    // 0x142945463: mov esi, r8d
    *(bytes<0>*)<sym> = t420;

    // 0x142945466: and esi, r9d
    *(bytes<0>*)<sym> = t421;

    // 0x142945470: lea eax, [r10 + r8]
    *(bytes<0>*)<sym> = t422;

    // 0x142945474: add eax, 0x73d34e5c
    *(bytes<0>*)<sym> = t423;

    // 0x142945482: and eax, r9d
    *(bytes<0>*)<sym> = t424;

    // 0x142945485: mov ecx, r8d
    *(bytes<0>*)<sym> = t420;

    // 0x142945488: shr ecx, 0xe
    *(bytes<0>*)<sym> = t425;

    // 0x14294548e: and r10d, r9d
    *(bytes<0>*)<sym> = t426;

    // 0x14294549b: cmp si, ax
    *(bytes<0>*)<sym> = t427;

    // 0x1429454a2: add r14d, r11d
    *(bytes<0>*)<sym> = t428;

    // 0x1429454a5: add ecx, r14d
    *(bytes<0>*)<sym> = t429;

    // 0x1429454a8: and r9d, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x1429454ab: shl ecx, 0xe
    *(bytes<0>*)<sym> = t431;

    // 0x1429454ae: or ecx, eax
    *(bytes<0>*)<sym> = t432;

    // 0x1429454b0: mov eax, r8d
    *(bytes<0>*)<sym> = t420;

    // 0x1429454b3: shr eax, 0x1c
    *(bytes<0>*)<sym> = t433;

    // 0x1429454bc: cmp r10w, r9w
    *(bytes<0>*)<sym> = t434;

    // 0x1429454cb: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t435;
    *(uint8_t*)0x7fff001fee46 = t436;
    *(uint8_t*)0x7fff001fee45 = t437;
    *(uint8_t*)0x7fff001fee44 = t438;
    *(uint8_t*)0x7fff001fee43 = t439;
    *(uint8_t*)0x7fff001fee42 = t440;
    *(uint8_t*)0x7fff001fee41 = t441;
    *(uint64_t*)0x7fff001fee40 = v9153;

    // 0x1429454ce: mov qword ptr [rax + 8], r12
    *(uint8_t*)0x7fff001fee4f = t442;
    *(uint8_t*)0x7fff001fee4e = t443;
    *(uint8_t*)0x7fff001fee4d = t444;
    *(uint8_t*)0x7fff001fee4c = t445;
    *(uint8_t*)0x7fff001fee4b = t446;
    *(uint8_t*)0x7fff001fee4a = t447;
    *(uint8_t*)0x7fff001fee49 = t448;
    *(uint64_t*)0x7fff001fee48 = v7885;

    // 0x1429454d6: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t449;
    *(uint8_t*)0x7fff001fee76 = t450;
    *(uint8_t*)0x7fff001fee75 = t451;
    *(uint8_t*)0x7fff001fee74 = t452;
    *(uint8_t*)0x7fff001fee73 = t453;
    *(uint8_t*)0x7fff001fee72 = t454;
    *(uint8_t*)0x7fff001fee71 = t455;
    *(uint64_t*)0x7fff001fee70 = v9177;

    // 0x1429454de: mov qword ptr [rax + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t456;
    *(uint8_t*)0x7fff001fee96 = t457;
    *(uint8_t*)0x7fff001fee95 = t458;
    *(uint8_t*)0x7fff001fee94 = t459;
    *(uint8_t*)0x7fff001fee93 = t460;
    *(uint8_t*)0x7fff001fee92 = t461;
    *(uint8_t*)0x7fff001fee91 = t462;
    *(uint64_t*)0x7fff001fee90 = v9190;

    // 0x1429454e6: mov qword ptr [rax + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t463;
    *(uint8_t*)0x7fff001fef2e = t464;
    *(uint8_t*)0x7fff001fef2d = t465;
    *(uint8_t*)0x7fff001fef2c = t466;
    *(uint8_t*)0x7fff001fef2b = t467;
    *(uint8_t*)0x7fff001fef2a = t468;
    *(uint8_t*)0x7fff001fef29 = t469;
    *(uint64_t*)0x7fff001fef28 = v9203;

    // 0x1429454ed: mov qword ptr [rax + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t470;
    *(uint8_t*)0x7fff001fef36 = t471;
    *(uint8_t*)0x7fff001fef35 = t472;
    *(uint8_t*)0x7fff001fef34 = t473;
    *(uint8_t*)0x7fff001fef33 = t474;
    *(uint8_t*)0x7fff001fef32 = t475;
    *(uint8_t*)0x7fff001fef31 = t476;
    *(uint64_t*)0x7fff001fef30 = v8751;

    // 0x1429454f4: mov qword ptr [rax + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t477;
    *(uint8_t*)0x7fff001fef3e = t478;
    *(uint8_t*)0x7fff001fef3d = t479;
    *(uint8_t*)0x7fff001fef3c = t480;
    *(uint8_t*)0x7fff001fef3b = t481;
    *(uint8_t*)0x7fff001fef3a = t482;
    *(uint8_t*)0x7fff001fef39 = t483;
    *(uint64_t*)0x7fff001fef38 = v8865;

    // 0x142945501: test r14d, 0x3fff
    *(bytes<0>*)<sym> = t484;

    // 0x142945514: movzx eax, r11b
    *(bytes<0>*)<sym> = t485;
    *(bytes<0>*)<sym> = t486;

    // 0x142945518: shl eax, 0x1c
    *(bytes<0>*)<sym> = t487;

    // 0x14294551b: and ecx, 0xfffffff
    *(bytes<0>*)<sym> = t488;

    // 0x142945521: or ecx, eax
    *(bytes<0>*)<sym> = t489;

    // 0x142945562: mov qword ptr [r12 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t490;
    *(uint8_t*)0x7fff001fef66 = t491;
    *(uint8_t*)0x7fff001fef65 = t492;
    *(uint8_t*)0x7fff001fef64 = t493;
    *(uint8_t*)0x7fff001fef63 = t494;
    *(uint8_t*)0x7fff001fef62 = t495;
    *(uint8_t*)0x7fff001fef61 = t496;
    *(uint64_t*)0x7fff001fef60 = v9355;

    // 0x142945590: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t497;
    *(uint8_t*)0x7fff001fefb6 = t498;
    *(uint8_t*)0x7fff001fefb5 = t499;
    *(uint8_t*)0x7fff001fefb4 = t500;
    *(uint8_t*)0x7fff001fefb3 = t501;
    *(uint8_t*)0x7fff001fefb2 = t502;
    *(uint8_t*)0x7fff001fefb1 = t503;
    *(uint64_t*)0x7fff001fefb0 = v9418;

    // 0x14294560f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xa4;
    *(uint8_t*)0x7fff001fefde = 0xa0;
    *(uint8_t*)0x7fff001fefdd = 0xc0;
    *(uint8_t*)0x7fff001fefdc = 0x6e;
    *(uint8_t*)0x7fff001fefdb = 0xc5;
    *(uint8_t*)0x7fff001fefda = 0x81;
    *(uint8_t*)0x7fff001fefd9 = 0x71;
    *(uint64_t*)0x7fff001fefd8 = v9547;

    // 0x1403ab3b5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x1403ab3ba;

    // 0x1403ab3c2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x1403ab3c6;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t504;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t504;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t505;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t505;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t506;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t506;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t507;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t507;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t508;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t508;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t509;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t509;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t510;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t510;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t511;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t511;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t512;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t512;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t513;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t513;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t514;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t514;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t515;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t515;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t516;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t516;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t517;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t517;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t518;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t518;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t519;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t519;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t520;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t520;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t521;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t521;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t522;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t522;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t523;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t523;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t524;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t524;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t525;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t525;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t526;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t526;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t527;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t527;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t528;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t528;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t529;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t529;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t530;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t530;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t531;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t531;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t532;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t532;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t533;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t533;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t534;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t534;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t535;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t535;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t536;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t536;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t537;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t537;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;
```
