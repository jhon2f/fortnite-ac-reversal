# Devirtualized pseudocode — chain bdll_18039e4ac

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039e4ac` |
| seed | `0x40fbb32abfc4170b` |
| insns_emulated | `3254` |
| expected_insns | `770` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x42424d1fffd7363c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 807 |
| raw mem_writes | 5760 |
| stmts after lifting | 1959 |
| constant-only writes before fold | 1070 |
| constant-only writes after fold  | 1070 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 604 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x1b869b5fe8204f60
   rcx = 0xf5c40fa8cd16def1
   rdx = 0x0
   r12 = 0x4e1967d655a9fde7
   r13 = 0x0
   rsp = 0x7fff001fef58
   rip = 0x42424d1fffd7363e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = (v3033 ^ v3031)
    t3 = (v3035 * v3031)
    t4 = (v3046 >> 0x3c)
    t5 = (v3055 >> 0x20)
    t6 = (v3057 >> (zext<64>(extract<7:0>(v3048)) & 0x3f))
    t7 = (v3064 ^ v3042)
    t8 = (v3071 * v3031)
    t9 = (v3084 ^ v3082)
   t10 = (v3086 * v3082)
   t11 = (v3097 >> 0x3c)
   t12 = (v3106 >> 0x20)
   t13 = (v3108 >> (zext<64>(extract<7:0>(v3099)) & 0x3f))
   t14 = (v3115 ^ v3093)
   t15 = (v3122 * v3082)
   t16 = (v3078 ^ v3129)
   t17 = (v3140 ^ v3133)
   t18 = (v3151 ^ v3149)
   t19 = (v3166 * v3149)
   t20 = (v3177 >> 0x3c)
   t21 = (v3186 >> 0x20)
   t22 = (v3188 >> (zext<64>(extract<7:0>(v3179)) & 0x3f))
   t23 = (v3195 ^ v3173)
   t24 = (v3202 * v3149)
   t25 = (v3209 ^ v3129)
   t26 = (v3220 ^ v3213)
   t27 = (v3222 | v3142)
   t28 = concat(extract<63:8>(v3229), ((v3234 == 1) ? 0x1 : 0x0))
   t29 = (v3240 ^ v3238)
   t30 = (v3242 * v3238)
   t31 = (v3253 >> 0x3c)
   t32 = (v3262 >> 0x20)
   t33 = (v3264 >> (zext<64>(extract<7:0>(v3255)) & 0x3f))
   t34 = (v3271 ^ v3249)
   t35 = concat(extract<63:8>(v3229), 0x0)
   t36 = (v3278 * v3238)
   t37 = (v3292 ^ v3129)
   t38 = concat(0x0, ((v3311 == 1) ? 0x1 : 0x0))
   t39 = concat(extract<63:8>(v2247), 0x35)
   t40 = (v4994 ^ v4990)
   t41 = (v4996 * v4990)
   t42 = (v5007 >> 0x3c)
   t43 = (v5016 >> 0x20)
   t44 = (v5018 >> (zext<64>(extract<7:0>(v5009)) & 0x3f))
   t45 = (v5025 ^ v5003)
   t46 = (v5032 * v4990)
   t47 = (v5039 ^ v3129)
   t48 = (v5088 - v4544)
   t49 = (v5149 + v5141)
   t50 = (v5210 * v5212)
   t51 = (v5273 - v5269)
   t52 = zext<?>(v5338)
   t53 = zext<?>(v5343)
   t54 = zext<?>(v5351)
   t55 = zext<?>(v5354)
   t56 = zext<?>(v5362)
   t57 = zext<?>(v5371)
   t58 = zext<?>(v5374)
   t59 = zext<?>(v5382)
   t60 = zext<?>(v5391)
   t61 = zext<?>(v5394)
   t62 = zext<?>(v5403)
   t63 = (v5411 >> 0x1f)
   t64 = zext<?>(v5420)
   t65 = zext<?>(v5423)
   t66 = (v5433 >> 0x1e)
   t67 = zext<?>(v5442)
   t68 = concat(0x0, (((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v5475)
   t70 = zext<?>(v5486)
   t71 = zext<?>(v5495)
   t72 = (v5496 << 0x1f)
   t73 = (v5404 | v5506)
   t74 = zext<?>(v5520)
   t75 = zext<?>(v5528)
   t76 = (v5536 >> 0x3e)
   t77 = (v5545 >> 0x3d)
   t78 = zext<?>(v5554)
   t79 = zext<?>(v5563)
   t80 = concat(extract<63:8>(v5564), ((v5577 == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, ((((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0)))
   t82 = concat(extract<63:8>(v5521), (((~(v5590) & ~(v5594)) == 1) ? 0x1 : 0x0))
   t83 = concat(extract<63:8>(v5521), ((((~(v5590) & ~(v5594)) == 1) ? 0x1 : 0x0) | ((((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0))))
   t84 = concat(extract<63:8>(v5521), (((((~(v5590) & ~(v5594)) == 1) ? 0x1 : 0x0) | ((((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5547)))
   t85 = concat(extract<63:8>(v5538), (extract<7:0>(v5538) + zext<?>(v5615)))
   t86 = concat(extract<63:8>(v5521), ~((((((~(v5590) & ~(v5594)) == 1) ? 0x1 : 0x0) | ((((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5547))))
   t87 = concat(extract<63:8>(v5521), (~((((((~(v5590) & ~(v5594)) == 1) ? 0x1 : 0x0) | ((((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5547))) + (extract<7:0>(v5538) + zext<?>(v5615))))
   t88 = (v5513 & v5639)
   t89 = zext<?>(v5649)
   t90 = (v5650 << 0x3e)
   t91 = (v5661 + v5652)
   t92 = (v5687 - v5697)
   t93 = (v5742 & v5740)
   t94 = (v5744 + v5744)
   t95 = (v5336 + v5740)
   t96 = (v5759 - v5751)
   t97 = (v5761 & v5771)
   t98 = (v5763 & v5771)
   t99 = (v5787 >> 0x24)
  t100 = (v5336 >> 0x23)
  t101 = zext<?>(v5803)
  t102 = concat(0x0, (((~(v5820) & ~(v5824)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v5828)
  t104 = zext<?>(v5844)
  t105 = zext<?>(v5853)
  t106 = zext<?>(v5862)
  t107 = (v5863 << 0x24)
  t108 = (v5871 | v5780)
  t109 = (v5885 * v5887)
  t110 = (v5887 - v5878)
  t111 = -(v5909)
  t112 = (v5893 - v5931)
  t113 = (v5889 - v5909)
  t114 = (v5909 + v5927)
  t115 = (v5947 - v5927)
  t116 = concat(extract<63:8>(v5931), 0x34)
  t117 = concat(extract<63:8>(v6118), 0x1)
  t118 = concat(extract<63:8>(v6118), 0x0)
  t119 = (v6328 + v5043)
  t120 = (v6786 * v6773)
  t121 = (v6792 >> 0x20)
  t122 = (v6801 >> 0x3c)
  t123 = (v6810 >> (zext<64>(extract<7:0>(v6803)) & 0x3f))
  t124 = (v6812 ^ v6788)
  t125 = (v6830 * v6773)
  t126 = (v6837 ^ v6841)
  t127 = (v6794 >> (zext<64>(extract<7:0>(v6803)) & 0x3f))
  t128 = (v6850 ^ v6788)
  t129 = (v6857 * v6773)
  t130 = (v6864 ^ v6841)
  t131 = (v6875 * v6868)
  t132 = (v6881 ^ v6841)
  t133 = (v6883 ^ v6877)
  t134 = (v6908 * v6868)
  t135 = (v6914 ^ v6841)
  t136 = (v6916 ^ v6910)
  t137 = (v6930 * v6868)
  t138 = (v6936 ^ v6932)
  t139 = (v6945 * v6868)
  t140 = (v6951 ^ v6841)
  t141 = (v6953 ^ v6947)
  t142 = (v6978 * v6843)
  t143 = (v6984 - v6980)
  t144 = (v7005 * v6843)
  t145 = (v7011 - v7007)
  t146 = (v7032 * v6843)
  t147 = (v7038 - v7034)
  t148 = (v7059 * v6843)
  t149 = (v7065 - v7061)
  t150 = (v7075 - v7034)
  t151 = extract<63:56>(v2059)
  t152 = extract<55:48>(v2059)
  t153 = extract<47:40>(v2059)
  t154 = extract<39:32>(v2059)
  t155 = extract<31:24>(v2059)
  t156 = extract<23:16>(v2059)
  t157 = extract<15:8>(v2059)
  t158 = extract<63:56>(v2050)
  t159 = extract<55:48>(v2050)
  t160 = extract<47:40>(v2050)
  t161 = extract<39:32>(v2050)
  t162 = extract<31:24>(v2050)
  t163 = extract<23:16>(v2050)
  t164 = extract<15:8>(v2050)
  t165 = extract<63:56>(v2056)
  t166 = extract<55:48>(v2056)
  t167 = extract<47:40>(v2056)
  t168 = extract<39:32>(v2056)
  t169 = extract<31:24>(v2056)
  t170 = extract<23:16>(v2056)
  t171 = extract<15:8>(v2056)
  t172 = extract<63:56>(v2048)
  t173 = extract<55:48>(v2048)
  t174 = extract<47:40>(v2048)
  t175 = extract<39:32>(v2048)
  t176 = extract<31:24>(v2048)
  t177 = extract<23:16>(v2048)
  t178 = extract<15:8>(v2048)
  t179 = extract<63:56>(v2049)
  t180 = extract<55:48>(v2049)
  t181 = extract<47:40>(v2049)
  t182 = extract<39:32>(v2049)
  t183 = extract<31:24>(v2049)
  t184 = extract<23:16>(v2049)
  t185 = extract<15:8>(v2049)
  t186 = extract<63:56>(v2055)
  t187 = extract<55:48>(v2055)
  t188 = extract<47:40>(v2055)
  t189 = extract<39:32>(v2055)
  t190 = extract<31:24>(v2055)
  t191 = extract<23:16>(v2055)
  t192 = extract<15:8>(v2055)
  t193 = extract<63:56>(v2054)
  t194 = extract<55:48>(v2054)
  t195 = extract<47:40>(v2054)
  t196 = extract<39:32>(v2054)
  t197 = extract<31:24>(v2054)
  t198 = extract<23:16>(v2054)
  t199 = extract<15:8>(v2054)
  t200 = extract<63:56>(v2051)
  t201 = extract<55:48>(v2051)
  t202 = extract<47:40>(v2051)
  t203 = extract<39:32>(v2051)
  t204 = extract<31:24>(v2051)
  t205 = extract<23:16>(v2051)
  t206 = extract<15:8>(v2051)
  t207 = extract<63:56>(v2247)
  t208 = extract<55:48>(v2247)
  t209 = extract<47:40>(v2247)
  t210 = extract<39:32>(v2247)
  t211 = extract<31:24>(v2247)
  t212 = extract<23:16>(v2247)
  t213 = extract<15:8>(v2247)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2053)
  t222 = extract<55:48>(v2053)
  t223 = extract<47:40>(v2053)
  t224 = extract<39:32>(v2053)
  t225 = extract<31:24>(v2053)
  t226 = extract<23:16>(v2053)
  t227 = extract<15:8>(v2053)
  t228 = extract<63:56>(v2057)
  t229 = extract<55:48>(v2057)
  t230 = extract<47:40>(v2057)
  t231 = extract<39:32>(v2057)
  t232 = extract<31:24>(v2057)
  t233 = extract<23:16>(v2057)
  t234 = extract<15:8>(v2057)
  t235 = extract<63:56>(v2792)
  t236 = extract<55:48>(v2792)
  t237 = extract<47:40>(v2792)
  t238 = extract<39:32>(v2792)
  t239 = extract<31:24>(v2792)
  t240 = extract<23:16>(v2792)
  t241 = extract<15:8>(v2792)
  t242 = (v3296 - v3303)
  t243 = extract<63:56>(v3389)
  t244 = extract<55:48>(v3389)
  t245 = extract<47:40>(v3389)
  t246 = extract<39:32>(v3389)
  t247 = extract<31:24>(v3389)
  t248 = extract<23:16>(v3389)
  t249 = extract<15:8>(v3389)
  t250 = extract<63:56>(v3404)
  t251 = extract<55:48>(v3404)
  t252 = extract<47:40>(v3404)
  t253 = extract<39:32>(v3404)
  t254 = extract<31:24>(v3404)
  t255 = extract<23:16>(v3404)
  t256 = extract<15:8>(v3404)
  t257 = extract<63:56>(v3430)
  t258 = extract<55:48>(v3430)
  t259 = extract<47:40>(v3430)
  t260 = extract<39:32>(v3430)
  t261 = extract<31:24>(v3430)
  t262 = extract<23:16>(v3430)
  t263 = extract<15:8>(v3430)
  t264 = extract<63:56>(v3443)
  t265 = extract<55:48>(v3443)
  t266 = extract<47:40>(v3443)
  t267 = extract<39:32>(v3443)
  t268 = extract<31:24>(v3443)
  t269 = extract<23:16>(v3443)
  t270 = extract<15:8>(v3443)
  t271 = extract<63:56>(v5043)
  t272 = extract<55:48>(v5043)
  t273 = extract<47:40>(v5043)
  t274 = extract<39:32>(v5043)
  t275 = extract<31:24>(v5043)
  t276 = extract<23:16>(v5043)
  t277 = extract<15:8>(v5043)
  t278 = extract<63:56>(v5313)
  t279 = extract<55:48>(v5313)
  t280 = extract<47:40>(v5313)
  t281 = extract<39:32>(v5313)
  t282 = extract<31:24>(v5313)
  t283 = extract<23:16>(v5313)
  t284 = extract<15:8>(v5313)
  t285 = extract<31:0>(v5336)
  t286 = (v5338 & 0x7fffffff)
  t287 = (v5351 & 0xd16def1)
  t288 = (v5354 + v5354)
  t289 = extract<31:0>((0x4d16def1 + v5336))
  t290 = (v5371 & 0x7fffffff)
  t291 = -(v5362)
  t292 = extract<31:0>((v5336 + v5383))
  t293 = (v5391 + 0x4d16def1)
  t294 = (v5394 & 0x7fffffff)
  t295 = extract<31:0>(v5413)
  t296 = (v5420 & 0x7fffffff)
  t297 = (extract<31:0>(v5435) & 0x57103ea3)
  t298 = (v5403 - v5374)
  t299 = (v5374 - v5343)
  t300 = ((extract<31:0>(v5413) + 0x6b881f51) + zext<?>(v5469))
  t301 = (v5475 - v5442)
  t302 = (v5486 - extract<31:0>(v5465))
  t303 = (v5495 & 0x7fffffff)
  t304 = (v5475 & 0x7fffffff)
  t305 = (v5442 + extract<31:0>(v5465))
  t306 = -(v5554)
  t307 = (v5563 & 0x7fffffff)
  t308 = (v5520 - v5528)
  t309 = (v5528 - v5423)
  t310 = (~((((((~(v5590) & ~(v5594)) == 1) ? 0x1 : 0x0) | ((((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5547))) + (extract<7:0>(v5538) + zext<?>(v5615)))
  t311 = zext<?>(v5648)
  t312 = (extract<31:0>(v5796) & 0x30edf00)
  t313 = (v5780 - v5773)
  t314 = (extract<31:0>(v5826) | v5803)
  t315 = (v5773 - v5740)
  t316 = (extract<31:0>(v5789) + zext<?>(v5838))
  t317 = (v5844 - v5828)
  t318 = (v5853 + 0x9876f80)
  t319 = extract<63:56>(v5301)
  t320 = extract<55:48>(v5301)
  t321 = extract<47:40>(v5301)
  t322 = extract<39:32>(v5301)
  t323 = extract<31:24>(v5301)
  t324 = extract<23:16>(v5301)
  t325 = extract<15:8>(v5301)
  t326 = extract<63:56>(v5732)
  t327 = extract<55:48>(v5732)
  t328 = extract<47:40>(v5732)
  t329 = extract<39:32>(v5732)
  t330 = extract<31:24>(v5732)
  t331 = extract<23:16>(v5732)
  t332 = extract<15:8>(v5732)
  t333 = extract<63:56>(v5997)
  t334 = extract<55:48>(v5997)
  t335 = extract<47:40>(v5997)
  t336 = extract<39:32>(v5997)
  t337 = extract<31:24>(v5997)
  t338 = extract<23:16>(v5997)
  t339 = extract<15:8>(v5997)
  t340 = extract<63:56>(v6118)
  t341 = extract<55:48>(v6118)
  t342 = extract<47:40>(v6118)
  t343 = extract<39:32>(v6118)
  t344 = extract<31:24>(v6118)
  t345 = extract<23:16>(v6118)
  t346 = extract<15:8>(v6118)
  t347 = extract<63:56>(v6336)
  t348 = extract<55:48>(v6336)
  t349 = extract<47:40>(v6336)
  t350 = extract<39:32>(v6336)
  t351 = extract<31:24>(v6336)
  t352 = extract<23:16>(v6336)
  t353 = extract<15:8>(v6336)
  t354 = extract<63:56>(v6613)
  t355 = extract<55:48>(v6613)
  t356 = extract<47:40>(v6613)
  t357 = extract<39:32>(v6613)
  t358 = extract<31:24>(v6613)
  t359 = extract<23:16>(v6613)
  t360 = extract<15:8>(v6613)
  t361 = extract<63:56>(v6617)
  t362 = extract<55:48>(v6617)
  t363 = extract<47:40>(v6617)
  t364 = extract<39:32>(v6617)
  t365 = extract<31:24>(v6617)
  t366 = extract<23:16>(v6617)
  t367 = extract<15:8>(v6617)
  t368 = extract<63:56>(v6637)
  t369 = extract<55:48>(v6637)
  t370 = extract<47:40>(v6637)
  t371 = extract<39:32>(v6637)
  t372 = extract<31:24>(v6637)
  t373 = extract<23:16>(v6637)
  t374 = extract<15:8>(v6637)
  t375 = extract<63:56>(v6633)
  t376 = extract<55:48>(v6633)
  t377 = extract<47:40>(v6633)
  t378 = extract<39:32>(v6633)
  t379 = extract<31:24>(v6633)
  t380 = extract<23:16>(v6633)
  t381 = extract<15:8>(v6633)
  t382 = extract<63:56>(v6591)
  t383 = extract<55:48>(v6591)
  t384 = extract<47:40>(v6591)
  t385 = extract<39:32>(v6591)
  t386 = extract<31:24>(v6591)
  t387 = extract<23:16>(v6591)
  t388 = extract<15:8>(v6591)
  t389 = extract<63:56>(v6647)
  t390 = extract<55:48>(v6647)
  t391 = extract<47:40>(v6647)
  t392 = extract<39:32>(v6647)
  t393 = extract<31:24>(v6647)
  t394 = extract<23:16>(v6647)
  t395 = extract<15:8>(v6647)
  t396 = extract<63:56>(v6625)
  t397 = extract<55:48>(v6625)
  t398 = extract<47:40>(v6625)
  t399 = extract<39:32>(v6625)
  t400 = extract<31:24>(v6625)
  t401 = extract<23:16>(v6625)
  t402 = extract<15:8>(v6625)
  t403 = extract<63:56>(v6605)
  t404 = extract<55:48>(v6605)
  t405 = extract<47:40>(v6605)
  t406 = extract<39:32>(v6605)
  t407 = extract<31:24>(v6605)
  t408 = extract<23:16>(v6605)
  t409 = extract<15:8>(v6605)
  t410 = extract<63:56>(v6890)
  t411 = extract<55:48>(v6890)
  t412 = extract<47:40>(v6890)
  t413 = extract<39:32>(v6890)
  t414 = extract<31:24>(v6890)
  t415 = extract<23:16>(v6890)
  t416 = extract<15:8>(v6890)
  t417 = extract<63:56>(v6960)
  t418 = extract<55:48>(v6960)
  t419 = extract<47:40>(v6960)
  t420 = extract<39:32>(v6960)
  t421 = extract<31:24>(v6960)
  t422 = extract<23:16>(v6960)
  t423 = extract<15:8>(v6960)
  t424 = extract<63:56>(v6986)
  t425 = extract<55:48>(v6986)
  t426 = extract<47:40>(v6986)
  t427 = extract<39:32>(v6986)
  t428 = extract<31:24>(v6986)
  t429 = extract<23:16>(v6986)
  t430 = extract<15:8>(v6986)
  t431 = extract<63:56>(v7013)
  t432 = extract<55:48>(v7013)
  t433 = extract<47:40>(v7013)
  t434 = extract<39:32>(v7013)
  t435 = extract<31:24>(v7013)
  t436 = extract<23:16>(v7013)
  t437 = extract<15:8>(v7013)
  t438 = extract<63:56>(v7040)
  t439 = extract<55:48>(v7040)
  t440 = extract<47:40>(v7040)
  t441 = extract<39:32>(v7040)
  t442 = extract<31:24>(v7040)
  t443 = extract<23:16>(v7040)
  t444 = extract<15:8>(v7040)
  t445 = extract<7:0>(v6843)
  t446 = (0x2 * extract<7:0>(v6843))
  t447 = (0x3 * extract<7:0>(v6843))
  t448 = (0x4 * extract<7:0>(v6843))
  t449 = (0x5 * extract<7:0>(v6843))
  t450 = (0x6 * extract<7:0>(v6843))
  t451 = (0x7 * extract<7:0>(v6843))
  t452 = (0x8 * extract<7:0>(v6843))
  t453 = (0x9 * extract<7:0>(v6843))
  t454 = (0xa * extract<7:0>(v6843))
  t455 = (0xb * extract<7:0>(v6843))
  t456 = (0xc * extract<7:0>(v6843))
  t457 = (0xd * extract<7:0>(v6843))
  t458 = (0xe * extract<7:0>(v6843))
  t459 = (0xf * extract<7:0>(v6843))
  t460 = (0x10 * extract<7:0>(v6843))
  t461 = (0x11 * extract<7:0>(v6843))
  t462 = (0x12 * extract<7:0>(v6843))
  t463 = (0x13 * extract<7:0>(v6843))
  t464 = (0x14 * extract<7:0>(v6843))
  t465 = (0x15 * extract<7:0>(v6843))
  t466 = (0x16 * extract<7:0>(v6843))
  t467 = (0x17 * extract<7:0>(v6843))
  t468 = (0x18 * extract<7:0>(v6843))
  t469 = (0x19 * extract<7:0>(v6843))
  t470 = (0x1a * extract<7:0>(v6843))
  t471 = (0x1b * extract<7:0>(v6843))
  t472 = (0x1c * extract<7:0>(v6843))
  t473 = (0x1d * extract<7:0>(v6843))
  t474 = (0x1e * extract<7:0>(v6843))
  t475 = (0x1f * extract<7:0>(v6843))
  t476 = (0x20 * extract<7:0>(v6843))
  t477 = (0x21 * extract<7:0>(v6843))
  t478 = (0x22 * extract<7:0>(v6843))
  t479 = (0x23 * extract<7:0>(v6843))
  t480 = (0x24 * extract<7:0>(v6843))
  t481 = (0x25 * extract<7:0>(v6843))
  t482 = (0x26 * extract<7:0>(v6843))
  t483 = (0x27 * extract<7:0>(v6843))
  t484 = (0x28 * extract<7:0>(v6843))
  t485 = (0x29 * extract<7:0>(v6843))
  t486 = (0x2a * extract<7:0>(v6843))
  t487 = (0x2b * extract<7:0>(v6843))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181580f8e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18137b2bc: mov rbp, rsp
    rbp = v2770;

    // 0x18137b2c6: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x18137b2ce: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18137b2d6: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18137b32d: imul rdi, r15
    rdi = v2859;

    // 0x18137b36f: add rdx, rcx
    rdx = v2949;

    // 0x18137b38d: setb bl
    rbx = t1;

    // 0x18137b3b2: mov r8, r9
    r8 = v2792;

    // 0x18137b3b5: xor r8, rdi
    r8 = t2;

    // 0x18137b3b8: imul r8, rdi
    r8 = t3;

    // 0x18137b3bc: mov rcx, r8
    rcx = v3042;

    // 0x18137b3bf: shr rcx, 0x3c
    rcx = t4;

    // 0x18137b3c3: mov rax, r8
    rax = v3042;

    // 0x18137b3c6: shr rax, 0x20
    rax = t5;

    // 0x18137b3ca: shr rax, cl
    rax = t6;

    // 0x18137b3cd: xor rax, r8
    rax = t7;

    // 0x18137b3d0: imul rax, rdi
    rax = t8;

    // 0x18137b3de: mov r8, r9
    r8 = v2792;

    // 0x18137b3e1: xor r8, rdi
    r8 = t9;

    // 0x18137b3e4: imul r8, rdi
    r8 = t10;

    // 0x18137b3e8: mov rcx, r8
    rcx = v3093;

    // 0x18137b3eb: shr rcx, 0x3c
    rcx = t11;

    // 0x18137b3ef: mov r13, r8
    r13 = v3093;

    // 0x18137b3f2: shr r13, 0x20
    r13 = t12;

    // 0x18137b3f6: shr r13, cl
    r13 = t13;

    // 0x18137b3f9: xor r13, r8
    r13 = t14;

    // 0x18137b3fc: imul r13, rdi
    r13 = t15;

    // 0x18137b400: xor rax, r13
    rax = t16;

    // 0x18137b40d: xor rdi, rax
    rdi = t17;

    // 0x18137b41a: mov r8, r9
    r8 = v2792;

    // 0x18137b41d: mov r10, r9
    r10 = v2792;

    // 0x18137b427: xor r8, rax
    r8 = t18;

    // 0x18137b42a: imul r8, rax
    r8 = t19;

    // 0x18137b42e: mov rcx, r8
    rcx = v3173;

    // 0x18137b431: shr rcx, 0x3c
    rcx = t20;

    // 0x18137b435: mov r9, r8
    r9 = v3173;

    // 0x18137b438: shr r9, 0x20
    r9 = t21;

    // 0x18137b43c: shr r9, cl
    r9 = t22;

    // 0x18137b43f: xor r9, r8
    r9 = t23;

    // 0x18137b442: imul r9, rax
    r9 = t24;

    // 0x18137b446: xor r9, r13
    r9 = t25;

    // 0x18137b453: xor rax, r9
    rax = t26;

    // 0x18137b456: or rax, rdi
    rax = t27;

    // 0x18137b459: sete al
    rax = t28;

    // 0x18137b466: mov r8, r10
    r8 = v3153;

    // 0x18137b469: xor r8, rdi
    r8 = t29;

    // 0x18137b46c: imul r8, rdi
    r8 = t30;

    // 0x18137b470: mov rcx, r8
    rcx = v3249;

    // 0x18137b473: shr rcx, 0x3c
    rcx = t31;

    // 0x18137b477: mov r9, r8
    r9 = v3249;

    // 0x18137b47a: shr r9, 0x20
    r9 = t32;

    // 0x18137b47e: shr r9, cl
    r9 = t33;

    // 0x18137b481: xor r9, r8
    r9 = t34;

    // 0x18137b484: and al, r11b
    rax = t35;

    // 0x18137b487: imul r9, rdi
    r9 = t36;

    // 0x18137b48b: xor r9, r13
    r9 = t37;

    // 0x18137b4a0: sete cl
    rcx = t38;

    // 0x18137b4ac: or bl, sil
    rbx = t39;

    // 0x18137b4b5: or rax, rcx
    rax = v3346;

    // 0x18137b4c2: imul rcx, rax
    rcx = v3360;

    // 0x18137b4d3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18137b4db: imul rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18137b4eb: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18137b4f7: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18137b503: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18137b50c: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18137b52a: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x18137b54a: mov rax, rdx
    rax = v3473;

    // 0x18137b557: mov r14, rdx
    r14 = v3473;

    // 0x18137b569: or r14, rcx
    r14 = v3488;

    // 0x18137b578: mov rax, rdx
    rax = v3473;

    // 0x18137b57b: mov rdi, rdx
    rdi = v3473;

    // 0x18137b58d: mov rdx, rax
    rdx = v3573;

    // 0x18137b594: or r11, rdx
    r11 = v3538;

    // 0x18137b597: mov rdx, rdi
    rdx = v3547;

    // 0x18137b5c1: add r11, rax
    r11 = v3632;

    // 0x18137b5ce: mov r8, rdi
    r8 = v3547;

    // 0x18137b5d1: xor r8, rsi
    r8 = v3664;

    // 0x18137b5d8: mov rcx, r8
    rcx = v3675;

    // 0x18137b5df: mov rax, r8
    rax = v3675;

    // 0x18137b5f3: mov rbx, rdi
    rbx = v3547;

    // 0x18137b5f6: xor rbx, r10
    rbx = v3704;

    // 0x18137b5fd: mov rcx, rbx
    rcx = v3715;

    // 0x18137b604: mov rdx, rbx
    rdx = v3715;

    // 0x18137b615: mov rsi, rax
    rsi = v3751;

    // 0x18137b629: mov r10, rdi
    r10 = v3547;

    // 0x18137b62c: xor r10, r8
    r10 = v3768;

    // 0x18137b633: mov rcx, r10
    rcx = v3779;

    // 0x18137b63a: mov rax, r10
    rax = v3779;

    // 0x18137b658: mov r10, rdi
    r10 = v3547;

    // 0x18137b65f: xor r10, r8
    r10 = v3826;

    // 0x18137b666: mov rcx, r10
    rcx = v3848;

    // 0x18137b66d: mov rbx, r10
    rbx = v3848;

    // 0x18137b6a9: sub rax, r11
    rax = v3919;

    // 0x18137b6e5: mov r12, rdi
    r12 = v3547;

    // 0x18137b6e8: xor r12, r8
    r12 = v3994;

    // 0x18137b6ef: mov rcx, r12
    rcx = v4016;

    // 0x18137b6f6: mov r10, r12
    r10 = v4016;

    // 0x18137b721: mov rdi, rcx
    rdi = v4077;

    // 0x18137b732: mov r10, r9
    r10 = v3469;

    // 0x18137b735: xor r10, r8
    r10 = v4097;

    // 0x18137b73c: mov rcx, r10
    rcx = v4108;

    // 0x18137b743: mov rax, r10
    rax = v4108;

    // 0x18137b757: mov rdx, r9
    rdx = v3469;

    // 0x18137b75a: xor rdx, r12
    rdx = v4137;

    // 0x18137b761: mov rcx, rdx
    rcx = v4148;

    // 0x18137b768: mov rsi, rdx
    rsi = v4148;

    // 0x18137b79a: mov rdx, r9
    rdx = v3469;

    // 0x18137b79d: xor rdx, rax
    rdx = v4215;

    // 0x18137b7a4: mov rcx, rdx
    rcx = v4226;

    // 0x18137b7ab: mov r10, rdx
    r10 = v4226;

    // 0x18137b7d0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2796;

    // 0x18137b7e5: sub rdi, rbx
    rdi = v4306;

    // 0x18137b7e8: imul rdi, rcx
    rdi = v4308;

    // 0x18137b800: mov r10, r9
    r10 = v3469;

    // 0x18137b803: xor r10, r8
    r10 = v4340;

    // 0x18137b80a: mov rcx, r10
    rcx = v4351;

    // 0x18137b811: mov r12, r10
    r12 = v4351;

    // 0x18137b83e: mov r12, rcx
    r12 = v4432;

    // 0x18137b84b: mov r8, r9
    r8 = v3469;

    // 0x18137b84e: xor r8, rdx
    r8 = v4436;

    // 0x18137b855: mov rcx, r8
    rcx = v4447;

    // 0x18137b85c: mov r10, r8
    r10 = v4447;

    // 0x18137b87b: add rdi, rbx
    rdi = v4316;

    // 0x18137b892: add rsi, rdi
    rsi = v4514;

    // 0x18137b89f: mov r8, r9
    r8 = v3469;

    // 0x18137b8a2: xor r8, rdx
    r8 = v4552;

    // 0x18137b8a9: mov rcx, r8
    rcx = v4563;

    // 0x18137b8b0: mov rax, r8
    rax = v4563;

    // 0x18137b8c7: mov rbx, r9
    rbx = v3469;

    // 0x18137b8ca: xor rbx, r10
    rbx = v4599;

    // 0x18137b8d1: mov rcx, rbx
    rcx = v4610;

    // 0x18137b8d8: mov r8, rbx
    r8 = v4610;

    // 0x18137b8fa: mov r10, r9
    r10 = v3469;

    // 0x18137b8fd: mov r12, r9
    r12 = v3469;

    // 0x18137b900: xor r10, rdx
    r10 = v4661;

    // 0x18137b907: mov rcx, r10
    rcx = v4674;

    // 0x18137b90e: mov rbx, r10
    rbx = v4674;

    // 0x18137b93c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2888;

    // 0x18137b942: mov r15, qword ptr [rbp - 0x18]
    r15 = v2796;

    // 0x18137b975: mov r9, r12
    r9 = v4665;

    // 0x18137b97c: mov r10, r12
    r10 = v4665;

    // 0x18137b97f: xor r10, r8
    r10 = v4795;

    // 0x18137b986: mov rcx, r10
    rcx = v4819;

    // 0x18137b98d: mov r12, r10
    r12 = v4819;

    // 0x18137b9ae: lea rcx, [r11 + r14]
    rcx = v3527;

    // 0x18137b9b2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3935;

    // 0x18137b9c8: mov r11, rdi
    r11 = v4888;

    // 0x18137b9d5: mov r8, r9
    r8 = v4797;

    // 0x18137b9d8: xor r8, rdi
    r8 = v4897;

    // 0x18137b9df: mov rcx, r8
    rcx = v4908;

    // 0x18137b9e6: mov r9, r8
    r9 = v4908;

    // 0x18137b9fd: sub r9, rdx
    r9 = v4955;

    // 0x18137ba1d: mov r10, qword ptr [rbp - 0x88]
    r10 = v2792;

    // 0x18137ba24: mov r8, r10
    r8 = v4992;

    // 0x18137ba27: xor r8, rdi
    r8 = t40;

    // 0x18137ba2a: imul r8, rdi
    r8 = t41;

    // 0x18137ba2e: mov rcx, r8
    rcx = v5003;

    // 0x18137ba31: shr rcx, 0x3c
    rcx = t42;

    // 0x18137ba35: mov r9, r8
    r9 = v5003;

    // 0x18137ba38: shr r9, 0x20
    r9 = t43;

    // 0x18137ba3c: shr r9, cl
    r9 = t44;

    // 0x18137ba3f: xor r9, r8
    r9 = t45;

    // 0x18137ba42: imul r9, rdi
    r9 = t46;

    // 0x18137ba46: xor r9, r13
    r9 = t47;

    // 0x18137ba4d: mov r8, r11
    r8 = v4895;

    // 0x18137ba5c: add rcx, rsi
    rcx = v4544;

    // 0x18137ba5f: mov rdi, r9
    rdi = v5043;

    // 0x18137ba62: sub rdi, rsi
    rdi = t48;

    // 0x18137ba65: sub rdi, rdx
    rdi = v5090;

    // 0x18137ba68: sub rdi, rax
    rdi = v5098;

    // 0x18137ba84: sub rdi, rax
    rdi = v5106;

    // 0x18137ba91: add rdx, rdi
    rdx = t49;

    // 0x18137ba98: add rcx, rax
    rcx = v5159;

    // 0x18137baa8: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3319;

    // 0x18137bab0: add rax, rdx
    rax = v5177;

    // 0x18137bac1: mov rax, qword ptr [rbp - 0x90]
    rax = v3404;

    // 0x18137bac8: imul r11, rax
    r11 = t50;

    // 0x18137bacc: mov r14, qword ptr [rbp - 0x40]
    r14 = v3547;

    // 0x18137bad0: sub rax, r14
    rax = v5212;

    // 0x18137bad3: or r13, qword ptr [rbp - 0x48]
    r13 = v4762;

    // 0x18137bad7: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4478;

    // 0x18137badb: or rbx, qword ptr [rbp - 0x60]
    rbx = v4288;

    // 0x18137badf: or r13, r8
    r13 = v5061;

    // 0x18137bae2: mov rcx, rbx
    rcx = v5237;

    // 0x18137bae5: or rcx, r13
    rcx = v5251;

    // 0x18137bae8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4077;

    // 0x18137baec: or rcx, rdi
    rcx = v5253;

    // 0x18137baef: imul rcx, rax
    rcx = v5220;

    // 0x18137baf3: sub r11, r14
    r11 = v5214;

    // 0x18137baf6: sub r11, rcx
    r11 = t51;

    // 0x18137baf9: add rcx, r14
    rcx = v5269;

    // 0x18137bb00: add r11, rcx
    r11 = v5289;

    // 0x18137bb03: mov rax, qword ptr [rbp - 0x30]
    rax = v3430;

    // 0x18137bb07: mov r9, r12
    r9 = v4880;

    // 0x18137bb0a: sub rax, r12
    rax = v5309;

    // 0x18137bb15: mov r8, r10
    r8 = v4992;

    // 0x18137bb18: mov ecx, r8d
    rcx = t52;

    // 0x18137bb21: and ecx, r10d
    rcx = t53;

    // 0x18137bb24: mov eax, r8d
    rax = t54;

    // 0x18137bb27: and eax, 0xd16def1
    rax = t55;

    // 0x18137bb2c: add eax, eax
    rax = t56;

    // 0x18137bb2e: lea r12d, [r8 + 0x4d16def1]
    r12 = t57;

    // 0x18137bb35: and r12d, r10d
    r12 = t58;

    // 0x18137bb38: neg eax
    rax = t59;

    // 0x18137bb3a: lea esi, [r8 + rax]
    rsi = t60;

    // 0x18137bb3e: add esi, 0x4d16def1
    rsi = t61;

    // 0x18137bb44: and esi, r10d
    rsi = t62;

    // 0x18137bb47: mov r15, r8
    r15 = v5336;

    // 0x18137bb4a: shr r15, 0x1f
    r15 = t63;

    // 0x18137bb4e: mov edx, r15d
    rdx = t64;

    // 0x18137bb51: and edx, r10d
    rdx = t65;

    // 0x18137bb5a: mov r10, r8
    r10 = v5336;

    // 0x18137bb5d: shr r10, 0x1e
    r10 = t66;

    // 0x18137bb61: and r10d, 0x57103ea3
    r10 = t67;

    // 0x18137bb6d: seta al
    rax = t68;

    // 0x18137bb73: adc r15d, 0x6b881f51
    r15 = t69;

    // 0x18137bb7a: mov r12d, r15d
    r12 = t69;

    // 0x18137bb7d: sub r12d, r10d
    r12 = t70;

    // 0x18137bb80: sub r12d, eax
    r12 = t71;

    // 0x18137bb83: mov ecx, r12d
    rcx = t71;

    // 0x18137bb86: shl r12, 0x1f
    r12 = t72;

    // 0x18137bb8a: or rsi, r12
    rsi = t73;

    // 0x18137bb8d: and ecx, r14d
    rcx = t74;

    // 0x18137bb90: and r15d, r14d
    r15 = t75;

    // 0x18137bb93: mov r12, r8
    r12 = v5336;

    // 0x18137bb96: shr r12, 0x3e
    r12 = t76;

    // 0x18137bb9a: mov r14, r8
    r14 = v5336;

    // 0x18137bb9d: shr r14, 0x3d
    r14 = t77;

    // 0x18137bba1: add r10d, eax
    r10 = t78;

    // 0x18137bba4: neg r10d
    r10 = t79;

    // 0x18137bbae: sete r10b
    r10 = t80;

    // 0x18137bbb2: and al, r10b
    rax = t81;

    // 0x18137bbb8: seta cl
    rcx = t82;

    // 0x18137bbbb: or cl, al
    rcx = t83;

    // 0x18137bbbd: add cl, r14b
    rcx = t84;

    // 0x18137bbc3: adc r12b, 0
    r12 = t85;

    // 0x18137bbc7: not cl
    rcx = t86;

    // 0x18137bbc9: add cl, r12b
    rcx = t87;

    // 0x18137bbd6: and rsi, rax
    rsi = t88;

    // 0x18137bbd9: movzx eax, cl
    rax = t89;

    // 0x18137bbdc: shl rax, 0x3e
    rax = t90;

    // 0x18137bbe0: mov r14, r9
    r14 = v5311;

    // 0x18137bbe3: sub rsi, r9
    rsi = v5641;

    // 0x18137bbe6: add rsi, rax
    rsi = t91;

    // 0x18137bbe9: sub rsi, rdi
    rsi = v5669;

    // 0x18137bbec: mov r10, qword ptr [rbp - 0x30]
    r10 = v5313;

    // 0x18137bbf0: sub r10, rdi
    r10 = v5685;

    // 0x18137bbf7: imul rsi, rbx
    rsi = v5677;

    // 0x18137bbfb: add rax, rsi
    rax = v5697;

    // 0x18137bbfe: sub r10, rsi
    r10 = t92;

    // 0x18137bc01: mov rcx, r13
    rcx = v5244;

    // 0x18137bc04: mov r9, qword ptr [rbp - 0x58]
    r9 = v3319;

    // 0x18137bc08: or rcx, r9
    rcx = v5719;

    // 0x18137bc0f: add r10, rax
    r10 = v5701;

    // 0x18137bc1c: mov rdx, r8
    rdx = v5336;

    // 0x18137bc1f: and rdx, rcx
    rdx = t93;

    // 0x18137bc22: add rdx, rdx
    rdx = t94;

    // 0x18137bc25: lea rax, [r8 + rcx]
    rax = t95;

    // 0x18137bc29: mov rsi, rax
    rsi = v5759;

    // 0x18137bc2c: sub rax, rdx
    rax = t96;

    // 0x18137bc39: and rsi, rdx
    rsi = t97;

    // 0x18137bc3c: and rax, rdx
    rax = t98;

    // 0x18137bc3f: mov rdx, r8
    rdx = v5336;

    // 0x18137bc42: shr rdx, 0x24
    rdx = t99;

    // 0x18137bc46: shr r8, 0x23
    r8 = t100;

    // 0x18137bc4a: and r8d, 0x30edf00
    r8 = t101;

    // 0x18137bc56: seta dil
    rdi = t102;

    // 0x18137bc5a: or edi, r8d
    rdi = t103;

    // 0x18137bc60: adc edx, 0
    rdx = t104;

    // 0x18137bc63: sub edx, edi
    rdx = t105;

    // 0x18137bc65: add edx, 0x9876f80
    rdx = t106;

    // 0x18137bc6b: shl rdx, 0x24
    rdx = t107;

    // 0x18137bc6f: or rdx, rax
    rdx = t108;

    // 0x18137bc7c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3443;

    // 0x18137bc83: imul rax, rcx
    rax = t109;

    // 0x18137bc87: sub rcx, rdx
    rcx = t110;

    // 0x18137bc8a: mov r15, qword ptr [rbp - 0x38]
    r15 = v4077;

    // 0x18137bc8e: mov rsi, r15
    rsi = v5901;

    // 0x18137bc95: add rdx, rsi
    rdx = v5878;

    // 0x18137bc98: mov rdi, r14
    rdi = v5659;

    // 0x18137bc9b: sub rdi, rdx
    rdi = t111;

    // 0x18137bc9e: imul rdi, rbx
    rdi = v5919;

    // 0x18137bca2: add rsi, rdi
    rsi = v5927;

    // 0x18137bca5: sub rcx, rsi
    rcx = t112;

    // 0x18137bca8: sub rax, rdx
    rax = t113;

    // 0x18137bcab: add rdx, rdi
    rdx = t114;

    // 0x18137bcae: sub rax, rdi
    rax = t115;

    // 0x18137bcb5: add rdx, rcx
    rdx = v5955;

    // 0x18137bcb8: sub rax, rcx
    rax = v5963;

    // 0x18137bcbb: mov r14, r9
    r14 = v5719;

    // 0x18137bcc2: add rax, rdx
    rax = v5975;

    // 0x18137bccf: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3456;

    // 0x18137bcde: add rcx, rdx
    rcx = v6007;

    // 0x18137bce1: mov r8, qword ptr [rbp - 0x70]
    r8 = v4665;

    // 0x18137bce5: mov rdx, r8
    rdx = v6025;

    // 0x18137bce8: mov r9, qword ptr [rbp - 0x40]
    r9 = v3547;

    // 0x18137bcec: sub rdx, r9
    rdx = v6027;

    // 0x18137bcf2: mov sil, byte ptr [rbp - 1]
    rsi = t116;

    // 0x18137bcf6: or sil, bl
    rsi = t116;

    // 0x18137bcf9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4414;

    // 0x18137bd01: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x18137bd08: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5191;

    // 0x18137bd2a: mov rax, qword ptr [rbp - 0xb8]
    rax = v3389;

    // 0x18137bd39: setne al
    rax = t117;

    // 0x18137bd3c: or al, bl
    rax = t117;

    // 0x18137bd3e: and al, sil
    rax = t118;

    // 0x18137bd44: or rax, r13
    rax = v5244;

    // 0x18137bd59: sub rcx, r9
    rcx = v6162;

    // 0x18137bd5c: sub rcx, rax
    rcx = v6166;

    // 0x18137bd63: add rcx, rax
    rcx = v6156;

    // 0x18137bd66: add rcx, r9
    rcx = v6029;

    // 0x18137bd7b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3950;

    // 0x18137bd85: mov r8, qword ptr [rbp - 0x48]
    r8 = v4762;

    // 0x18137bd8d: add rax, rcx
    rax = v6215;

    // 0x18137bd9d: mov r10, qword ptr [rbp - 0x18]
    r10 = v5114;

    // 0x18137bda5: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3376;

    // 0x18137bda9: lea rdx, [rcx + rdi]
    rdx = v6255;

    // 0x18137bdc0: add rax, rcx
    rax = v6277;

    // 0x18137bdd4: add rcx, rsi
    rcx = v6295;

    // 0x18137bdec: add rax, qword ptr [rbp - 0x28]
    rax = t119;

    // 0x18137be06: add rcx, qword ptr [rbp - 0xc0]
    rcx = v3417;

    // 0x18137be25: add rax, rdx
    rax = v6375;

    // 0x18137be28: imul rax, qword ptr [rbp - 0x60]
    rax = v6377;

    // 0x18137be42: sub rdx, rsi
    rdx = v6389;

    // 0x18137be56: sub rdx, rdi
    rdx = v6411;

    // 0x18137be6b: sub rdx, r8
    rdx = v6433;

    // 0x18137be7f: sub rdx, r9
    rdx = v6455;

    // 0x18137be96: add rax, rsi
    rax = v6499;

    // 0x18137be99: add rax, rdi
    rax = v6507;

    // 0x18137be9c: add rax, r8
    rax = v6515;

    // 0x18137be9f: add rax, r9
    rax = v6523;

    // 0x18137bea2: add rax, r10
    rax = v6531;

    // 0x18137bebd: pop rbp
    rbp = v2057;

    // 0x180401442: mov rsp, r12
    rsp = v6059;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5301;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5732;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5997;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6017;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6118;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v6194;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180059c21: mov r10, rcx
    r10 = v6605;

    // 0x180059c24: imul r10, r9
    r10 = t120;

    // 0x180059c28: mov r8, r10
    r8 = v6788;

    // 0x180059c2b: shr r8, 0x20
    r8 = t121;

    // 0x180059c2f: mov rcx, r10
    rcx = v6788;

    // 0x180059c32: shr rcx, 0x3c
    rcx = t122;

    // 0x180059c36: mov rax, r8
    rax = v6794;

    // 0x180059c39: shr rax, cl
    rax = t123;

    // 0x180059c46: mov rdi, rdx
    rdi = v6607;

    // 0x180059c49: xor rax, r10
    rax = t124;

    // 0x180059c4c: imul rax, r9
    rax = t125;

    // 0x180059c50: mov rdx, qword ptr [rsp + 0x28]
    rdx = v6605;

    // 0x180059c55: xor rax, rdx
    rax = t126;

    // 0x180059c58: shr r8, cl
    r8 = t127;

    // 0x180059c5b: xor r8, r10
    r8 = t128;

    // 0x180059c5e: imul r8, r9
    r8 = t129;

    // 0x180059c62: xor r8, rdx
    r8 = t130;

    // 0x180059c6f: imul rcx, r8
    rcx = t131;

    // 0x180059c7d: xor r9, rdx
    r9 = t132;

    // 0x180059c80: xor r9, rcx
    r9 = t133;

    // 0x180059c92: imul rcx, r8
    rcx = t134;

    // 0x180059ca0: xor r14, rdx
    r14 = t135;

    // 0x180059ca3: xor r14, rcx
    r14 = t136;

    // 0x180059cb0: imul rcx, r8
    rcx = t137;

    // 0x180059cbe: xor r15, rcx
    r15 = t138;

    // 0x180059ccb: imul rcx, r8
    rcx = t139;

    // 0x180059cd9: xor r8, rdx
    r8 = t140;

    // 0x180059cdc: xor r8, rcx
    r8 = t141;

    // 0x180059cee: imul rcx, rax
    rcx = t142;

    // 0x180059cf9: sub rdx, rcx
    rdx = t143;

    // 0x180059d0b: imul rcx, rax
    rcx = t144;

    // 0x180059d16: sub rdx, rcx
    rdx = t145;

    // 0x180059d28: imul rcx, rax
    rcx = t146;

    // 0x180059d33: sub rdx, rcx
    rdx = t147;

    // 0x180059d45: imul rdx, rax
    rdx = t148;

    // 0x180059d50: sub r12, rdx
    r12 = t149;

    // 0x180059d5a: sub rbp, rcx
    rbp = t150;

    // 0x180059d5d: mov esi, 0x1ff
    rsi = 0x1ff;

    // 0x180059d62: mov rdx, qword ptr [rdi + 0x10]
    rdx = 0x0;

    // 0x180059d66: mov rcx, qword ptr [rsp + 0x28]
    rcx = v6605;

    // 0x180059d6b: call qword ptr [rsp + 0x40]
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t151;
    *(uint8_t*)0x7fff001fee4e = t152;
    *(uint8_t*)0x7fff001fee4d = t153;
    *(uint8_t*)0x7fff001fee4c = t154;
    *(uint8_t*)0x7fff001fee4b = t155;
    *(uint8_t*)0x7fff001fee4a = t156;
    *(uint8_t*)0x7fff001fee49 = t157;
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
    *(uint8_t*)0x7fff001fee7f = t158;
    *(uint8_t*)0x7fff001fee7e = t159;
    *(uint8_t*)0x7fff001fee7d = t160;
    *(uint8_t*)0x7fff001fee7c = t161;
    *(uint8_t*)0x7fff001fee7b = t162;
    *(uint8_t*)0x7fff001fee7a = t163;
    *(uint8_t*)0x7fff001fee79 = t164;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t165;
    *(uint8_t*)0x7fff001fee26 = t166;
    *(uint8_t*)0x7fff001fee25 = t167;
    *(uint8_t*)0x7fff001fee24 = t168;
    *(uint8_t*)0x7fff001fee23 = t169;
    *(uint8_t*)0x7fff001fee22 = t170;
    *(uint8_t*)0x7fff001fee21 = t171;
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
    *(uint8_t*)0x7fff001feebf = t172;
    *(uint8_t*)0x7fff001feebe = t173;
    *(uint8_t*)0x7fff001feebd = t174;
    *(uint8_t*)0x7fff001feebc = t175;
    *(uint8_t*)0x7fff001feebb = t176;
    *(uint8_t*)0x7fff001feeba = t177;
    *(uint8_t*)0x7fff001feeb9 = t178;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t179;
    *(uint8_t*)0x7fff001feec6 = t180;
    *(uint8_t*)0x7fff001feec5 = t181;
    *(uint8_t*)0x7fff001feec4 = t182;
    *(uint8_t*)0x7fff001feec3 = t183;
    *(uint8_t*)0x7fff001feec2 = t184;
    *(uint8_t*)0x7fff001feec1 = t185;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t186;
    *(uint8_t*)0x7fff001feee6 = t187;
    *(uint8_t*)0x7fff001feee5 = t188;
    *(uint8_t*)0x7fff001feee4 = t189;
    *(uint8_t*)0x7fff001feee3 = t190;
    *(uint8_t*)0x7fff001feee2 = t191;
    *(uint8_t*)0x7fff001feee1 = t192;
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
    *(uint8_t*)0x7fff001feeff = t193;
    *(uint8_t*)0x7fff001feefe = t194;
    *(uint8_t*)0x7fff001feefd = t195;
    *(uint8_t*)0x7fff001feefc = t196;
    *(uint8_t*)0x7fff001feefb = t197;
    *(uint8_t*)0x7fff001feefa = t198;
    *(uint8_t*)0x7fff001feef9 = t199;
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
    *(uint8_t*)0x7fff001fef0f = t200;
    *(uint8_t*)0x7fff001fef0e = t201;
    *(uint8_t*)0x7fff001fef0d = t202;
    *(uint8_t*)0x7fff001fef0c = t203;
    *(uint8_t*)0x7fff001fef0b = t204;
    *(uint8_t*)0x7fff001fef0a = t205;
    *(uint8_t*)0x7fff001fef09 = t206;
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
    *(uint8_t*)0x7fff001fef37 = t207;
    *(uint8_t*)0x7fff001fef36 = t208;
    *(uint8_t*)0x7fff001fef35 = t209;
    *(uint8_t*)0x7fff001fef34 = t210;
    *(uint8_t*)0x7fff001fef33 = t211;
    *(uint8_t*)0x7fff001fef32 = t212;
    *(uint8_t*)0x7fff001fef31 = t213;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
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
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t214;
    *(uint8_t*)0x7fff001fef66 = t215;
    *(uint8_t*)0x7fff001fef65 = t216;
    *(uint8_t*)0x7fff001fef64 = t217;
    *(uint8_t*)0x7fff001fef63 = t218;
    *(uint8_t*)0x7fff001fef62 = t219;
    *(uint8_t*)0x7fff001fef61 = t220;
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
    *(uint8_t*)0x7fff001fef7f = t221;
    *(uint8_t*)0x7fff001fef7e = t222;
    *(uint8_t*)0x7fff001fef7d = t223;
    *(uint8_t*)0x7fff001fef7c = t224;
    *(uint8_t*)0x7fff001fef7b = t225;
    *(uint8_t*)0x7fff001fef7a = t226;
    *(uint8_t*)0x7fff001fef79 = t227;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t228;
    *(uint8_t*)0x7fff001fefbe = t229;
    *(uint8_t*)0x7fff001fefbd = t230;
    *(uint8_t*)0x7fff001fefbc = t231;
    *(uint8_t*)0x7fff001fefbb = t232;
    *(uint8_t*)0x7fff001fefba = t233;
    *(uint8_t*)0x7fff001fefb9 = t234;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039e4c3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181580f9f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181580fb0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18137b2bb: push rbp
    *(uint8_t*)0x7fff001fee37 = t228;
    *(uint8_t*)0x7fff001fee36 = t229;
    *(uint8_t*)0x7fff001fee35 = t230;
    *(uint8_t*)0x7fff001fee34 = t231;
    *(uint8_t*)0x7fff001fee33 = t232;
    *(uint8_t*)0x7fff001fee32 = t233;
    *(uint8_t*)0x7fff001fee31 = t234;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18137b2f5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x46c02ff39645eed;

    // 0x18137b2f8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18137b309: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x46c02ff39645eee;

    // 0x18137b33d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcd729d2d1ad9937c;

    // 0x18137b344: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2888;

    // 0x18137b372: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x18137b37d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x34;

    // 0x18137b38a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5365beb12e17faeb;

    // 0x18137b39c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5365beb12e17faec;

    // 0x18137b3a5: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18137b420: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t235;
    *(uint8_t*)0x7fff001fedae = t236;
    *(uint8_t*)0x7fff001fedad = t237;
    *(uint8_t*)0x7fff001fedac = t238;
    *(uint8_t*)0x7fff001fedab = t239;
    *(uint8_t*)0x7fff001fedaa = t240;
    *(uint8_t*)0x7fff001feda9 = t241;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x18137b498: cmp r9, rcx
    *(bytes<0>*)<sym> = t242;

    // 0x18137b4a8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3319;

    // 0x18137b4d7: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x78;
    *(uint8_t*)0x7fff001fedce = 0x7f;
    *(uint8_t*)0x7fff001fedcd = 0xfb;
    *(uint8_t*)0x7fff001fedcc = 0xfb;
    *(uint8_t*)0x7fff001fedcb = 0x38;
    *(uint8_t*)0x7fff001fedca = 0x16;
    *(uint8_t*)0x7fff001fedc9 = 0xbb;
    *(uint64_t*)0x7fff001fedc8 = v3376;

    // 0x18137b4e4: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t243;
    *(uint8_t*)0x7fff001fed7e = t244;
    *(uint8_t*)0x7fff001fed7d = t245;
    *(uint8_t*)0x7fff001fed7c = t246;
    *(uint8_t*)0x7fff001fed7b = t247;
    *(uint8_t*)0x7fff001fed7a = t248;
    *(uint8_t*)0x7fff001fed79 = t249;
    *(uint64_t*)0x7fff001fed78 = v3389;

    // 0x18137b4f0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t250;
    *(uint8_t*)0x7fff001feda6 = t251;
    *(uint8_t*)0x7fff001feda5 = t252;
    *(uint8_t*)0x7fff001feda4 = t253;
    *(uint8_t*)0x7fff001feda3 = t254;
    *(uint8_t*)0x7fff001feda2 = t255;
    *(uint8_t*)0x7fff001feda1 = t256;
    *(uint64_t*)0x7fff001feda0 = v3404;

    // 0x18137b4fc: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v3417;

    // 0x18137b508: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t257;
    *(uint8_t*)0x7fff001fee06 = t258;
    *(uint8_t*)0x7fff001fee05 = t259;
    *(uint8_t*)0x7fff001fee04 = t260;
    *(uint8_t*)0x7fff001fee03 = t261;
    *(uint8_t*)0x7fff001fee02 = t262;
    *(uint8_t*)0x7fff001fee01 = t263;
    *(uint64_t*)0x7fff001fee00 = v3430;

    // 0x18137b514: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t264;
    *(uint8_t*)0x7fff001fed8e = t265;
    *(uint8_t*)0x7fff001fed8d = t266;
    *(uint8_t*)0x7fff001fed8c = t267;
    *(uint8_t*)0x7fff001fed8b = t268;
    *(uint8_t*)0x7fff001fed8a = t269;
    *(uint8_t*)0x7fff001fed89 = t270;
    *(uint64_t*)0x7fff001fed88 = v3443;

    // 0x18137b523: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3456;

    // 0x18137b55e: cmp rcx, rax
    *(bytes<0>*)<sym> = v3488;

    // 0x18137b584: cmp r11d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18137b59e: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18137b65b: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3547;

    // 0x18137b6b1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3935;

    // 0x18137b6b8: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x84;
    *(uint8_t*)0x7fff001fed96 = 0xe1;
    *(uint8_t*)0x7fff001fed95 = 0xa2;
    *(uint8_t*)0x7fff001fed94 = 0xe5;
    *(uint8_t*)0x7fff001fed93 = 0xf3;
    *(uint8_t*)0x7fff001fed92 = 0x9a;
    *(uint8_t*)0x7fff001fed91 = 0x73;
    *(uint64_t*)0x7fff001fed90 = v3950;

    // 0x18137b6de: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x18137b714: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb76d835a2165f785;

    // 0x18137b724: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4077;

    // 0x18137b7d7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4288;

    // 0x18137b7ef: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xf3;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0x35;
    *(uint8_t*)0x7fff001fedb4 = 0xc7;
    *(uint8_t*)0x7fff001fedb3 = 0x7f;
    *(uint8_t*)0x7fff001fedb2 = 0x6a;
    *(uint8_t*)0x7fff001fedb1 = 0x6f;
    *(uint64_t*)0x7fff001fedb0 = v4320;

    // 0x18137b837: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x84;
    *(uint8_t*)0x7fff001fedbe = 0xfd;
    *(uint8_t*)0x7fff001fedbd = 0xd1;
    *(uint8_t*)0x7fff001fedbc = 0x20;
    *(uint8_t*)0x7fff001fedbb = 0x89;
    *(uint8_t*)0x7fff001fedba = 0x6b;
    *(uint8_t*)0x7fff001fedb9 = 0x8d;
    *(uint64_t*)0x7fff001fedb8 = v4414;

    // 0x18137b86d: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4478;

    // 0x18137b95a: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4762;

    // 0x18137b978: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4665;

    // 0x18137b9ab: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3c4492fbdd6f0eb4;

    // 0x18137ba49: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t271;
    *(uint8_t*)0x7fff001fee0e = t272;
    *(uint8_t*)0x7fff001fee0d = t273;
    *(uint8_t*)0x7fff001fee0c = t274;
    *(uint8_t*)0x7fff001fee0b = t275;
    *(uint8_t*)0x7fff001fee0a = t276;
    *(uint8_t*)0x7fff001fee09 = t277;
    *(uint64_t*)0x7fff001fee08 = v5043;

    // 0x18137ba50: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4895;

    // 0x18137ba80: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5114;

    // 0x18137bab3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x28;
    *(uint8_t*)0x7fff001fee26 = 0xcf;
    *(uint8_t*)0x7fff001fee25 = 0x1c;
    *(uint8_t*)0x7fff001fee24 = 0x2d;
    *(uint8_t*)0x7fff001fee23 = 0xb6;
    *(uint8_t*)0x7fff001fee22 = 0xe6;
    *(uint8_t*)0x7fff001fee21 = 0xe;
    *(uint64_t*)0x7fff001fee20 = v5191;

    // 0x18137bb0d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t278;
    *(uint8_t*)0x7fff001fee06 = t279;
    *(uint8_t*)0x7fff001fee05 = t280;
    *(uint8_t*)0x7fff001fee04 = t281;
    *(uint8_t*)0x7fff001fee03 = t282;
    *(uint8_t*)0x7fff001fee02 = t283;
    *(uint8_t*)0x7fff001fee01 = t284;
    *(uint64_t*)0x7fff001fee00 = v5313;

    // 0x18137bb18: mov ecx, r8d
    *(bytes<0>*)<sym> = t285;

    // 0x18137bb21: and ecx, r10d
    *(bytes<0>*)<sym> = t286;

    // 0x18137bb24: mov eax, r8d
    *(bytes<0>*)<sym> = t285;

    // 0x18137bb27: and eax, 0xd16def1
    *(bytes<0>*)<sym> = t287;

    // 0x18137bb2c: add eax, eax
    *(bytes<0>*)<sym> = t288;

    // 0x18137bb2e: lea r12d, [r8 + 0x4d16def1]
    *(bytes<0>*)<sym> = t289;

    // 0x18137bb35: and r12d, r10d
    *(bytes<0>*)<sym> = t290;

    // 0x18137bb38: neg eax
    *(bytes<0>*)<sym> = t291;

    // 0x18137bb3a: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t292;

    // 0x18137bb3e: add esi, 0x4d16def1
    *(bytes<0>*)<sym> = t293;

    // 0x18137bb44: and esi, r10d
    *(bytes<0>*)<sym> = t294;

    // 0x18137bb4e: mov edx, r15d
    *(bytes<0>*)<sym> = t295;

    // 0x18137bb51: and edx, r10d
    *(bytes<0>*)<sym> = t296;

    // 0x18137bb61: and r10d, 0x57103ea3
    *(bytes<0>*)<sym> = t297;

    // 0x18137bb6a: cmp esi, r12d
    *(bytes<0>*)<sym> = t298;

    // 0x18137bb70: cmp r12d, ecx
    *(bytes<0>*)<sym> = t299;

    // 0x18137bb73: adc r15d, 0x6b881f51
    *(bytes<0>*)<sym> = t300;

    // 0x18137bb7d: sub r12d, r10d
    *(bytes<0>*)<sym> = t301;

    // 0x18137bb80: sub r12d, eax
    *(bytes<0>*)<sym> = t302;

    // 0x18137bb8d: and ecx, r14d
    *(bytes<0>*)<sym> = t303;

    // 0x18137bb90: and r15d, r14d
    *(bytes<0>*)<sym> = t304;

    // 0x18137bba1: add r10d, eax
    *(bytes<0>*)<sym> = t305;

    // 0x18137bba4: neg r10d
    *(bytes<0>*)<sym> = t306;

    // 0x18137bba7: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t307;

    // 0x18137bbb5: cmp ecx, r15d
    *(bytes<0>*)<sym> = t308;

    // 0x18137bbc0: cmp r15d, edx
    *(bytes<0>*)<sym> = t309;

    // 0x18137bbd9: movzx eax, cl
    *(bytes<0>*)<sym> = t310;
    *(bytes<0>*)<sym> = t311;

    // 0x18137bc4a: and r8d, 0x30edf00
    *(bytes<0>*)<sym> = t312;

    // 0x18137bc53: cmp rax, rsi
    *(bytes<0>*)<sym> = t313;

    // 0x18137bc5a: or edi, r8d
    *(bytes<0>*)<sym> = t314;

    // 0x18137bc5d: cmp rsi, rcx
    *(bytes<0>*)<sym> = t315;

    // 0x18137bc60: adc edx, 0
    *(bytes<0>*)<sym> = t316;

    // 0x18137bc63: sub edx, edi
    *(bytes<0>*)<sym> = t317;

    // 0x18137bc65: add edx, 0x9876f80
    *(bytes<0>*)<sym> = t318;

    // 0x18137bd0c: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x28;
    *(uint8_t*)0x7fff001fee46 = 0xcf;
    *(uint8_t*)0x7fff001fee45 = 0x1c;
    *(uint8_t*)0x7fff001fee44 = 0x2d;
    *(uint8_t*)0x7fff001fee43 = 0xb6;
    *(uint8_t*)0x7fff001fee42 = 0xe6;
    *(uint8_t*)0x7fff001fee41 = 0xe;
    *(uint64_t*)0x7fff001fee40 = v6061;

    // 0x18137bd10: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
    *(uint64_t*)0x7fff001fee48 = v5301;

    // 0x18137bd15: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t326;
    *(uint8_t*)0x7fff001feebe = t327;
    *(uint8_t*)0x7fff001feebd = t328;
    *(uint8_t*)0x7fff001feebc = t329;
    *(uint8_t*)0x7fff001feebb = t330;
    *(uint8_t*)0x7fff001feeba = t331;
    *(uint8_t*)0x7fff001feeb9 = t332;
    *(uint64_t*)0x7fff001feeb8 = v5732;

    // 0x18137bd1a: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t333;
    *(uint8_t*)0x7fff001feec6 = t334;
    *(uint8_t*)0x7fff001feec5 = t335;
    *(uint8_t*)0x7fff001feec4 = t336;
    *(uint8_t*)0x7fff001feec3 = t337;
    *(uint8_t*)0x7fff001feec2 = t338;
    *(uint8_t*)0x7fff001feec1 = t339;
    *(uint64_t*)0x7fff001feec0 = v5997;

    // 0x18137bd22: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6017;

    // 0x18137bd31: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t340;
    *(uint8_t*)0x7fff001fef36 = t341;
    *(uint8_t*)0x7fff001fef35 = t342;
    *(uint8_t*)0x7fff001fef34 = t343;
    *(uint8_t*)0x7fff001fef33 = t344;
    *(uint8_t*)0x7fff001fef32 = t345;
    *(uint8_t*)0x7fff001fef31 = t346;
    *(uint64_t*)0x7fff001fef30 = v6118;

    // 0x18137bd69: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v6194;

    // 0x18137bdd7: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6307;

    // 0x18137bdf0: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t347;
    *(uint8_t*)0x7fff001fefe6 = t348;
    *(uint8_t*)0x7fff001fefe5 = t349;
    *(uint8_t*)0x7fff001fefe4 = t350;
    *(uint8_t*)0x7fff001fefe3 = t351;
    *(uint8_t*)0x7fff001fefe2 = t352;
    *(uint8_t*)0x7fff001fefe1 = t353;
    *(uint64_t*)0x7fff001fefe0 = v6336;

    // 0x180401445: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x14;
    *(uint64_t*)0x7fff001fee38 = 0x18040144a;

    // 0x180401452: call 0x180059c02
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x14;
    *(uint64_t*)0x7fff001feff8 = 0x180401457;

    // 0x180059c02: push r15
    *(uint8_t*)0x7fff001feff7 = t354;
    *(uint8_t*)0x7fff001feff6 = t355;
    *(uint8_t*)0x7fff001feff5 = t356;
    *(uint8_t*)0x7fff001feff4 = t357;
    *(uint8_t*)0x7fff001feff3 = t358;
    *(uint8_t*)0x7fff001feff2 = t359;
    *(uint8_t*)0x7fff001feff1 = t360;
    *(uint64_t*)0x7fff001feff0 = v6613;

    // 0x180059c04: push r14
    *(uint8_t*)0x7fff001fefef = t361;
    *(uint8_t*)0x7fff001fefee = t362;
    *(uint8_t*)0x7fff001fefed = t363;
    *(uint8_t*)0x7fff001fefec = t364;
    *(uint8_t*)0x7fff001fefeb = t365;
    *(uint8_t*)0x7fff001fefea = t366;
    *(uint8_t*)0x7fff001fefe9 = t367;
    *(uint64_t*)0x7fff001fefe8 = v6617;

    // 0x180059c06: push r13
    *(uint8_t*)0x7fff001fefe7 = t368;
    *(uint8_t*)0x7fff001fefe6 = t369;
    *(uint8_t*)0x7fff001fefe5 = t370;
    *(uint8_t*)0x7fff001fefe4 = t371;
    *(uint8_t*)0x7fff001fefe3 = t372;
    *(uint8_t*)0x7fff001fefe2 = t373;
    *(uint8_t*)0x7fff001fefe1 = t374;
    *(uint64_t*)0x7fff001fefe0 = v6637;

    // 0x180059c08: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6627;

    // 0x180059c0a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t375;
    *(uint8_t*)0x7fff001fefd6 = t376;
    *(uint8_t*)0x7fff001fefd5 = t377;
    *(uint8_t*)0x7fff001fefd4 = t378;
    *(uint8_t*)0x7fff001fefd3 = t379;
    *(uint8_t*)0x7fff001fefd2 = t380;
    *(uint8_t*)0x7fff001fefd1 = t381;
    *(uint64_t*)0x7fff001fefd0 = v6633;

    // 0x180059c0b: push rdi
    *(uint8_t*)0x7fff001fefcf = t382;
    *(uint8_t*)0x7fff001fefce = t383;
    *(uint8_t*)0x7fff001fefcd = t384;
    *(uint8_t*)0x7fff001fefcc = t385;
    *(uint8_t*)0x7fff001fefcb = t386;
    *(uint8_t*)0x7fff001fefca = t387;
    *(uint8_t*)0x7fff001fefc9 = t388;
    *(uint64_t*)0x7fff001fefc8 = v6591;

    // 0x180059c0c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t389;
    *(uint8_t*)0x7fff001fefc6 = t390;
    *(uint8_t*)0x7fff001fefc5 = t391;
    *(uint8_t*)0x7fff001fefc4 = t392;
    *(uint8_t*)0x7fff001fefc3 = t393;
    *(uint8_t*)0x7fff001fefc2 = t394;
    *(uint8_t*)0x7fff001fefc1 = t395;
    *(uint64_t*)0x7fff001fefc0 = v6647;

    // 0x180059c0d: push rbx
    *(uint8_t*)0x7fff001fefbf = t396;
    *(uint8_t*)0x7fff001fefbe = t397;
    *(uint8_t*)0x7fff001fefbd = t398;
    *(uint8_t*)0x7fff001fefbc = t399;
    *(uint8_t*)0x7fff001fefbb = t400;
    *(uint8_t*)0x7fff001fefba = t401;
    *(uint8_t*)0x7fff001fefb9 = t402;
    *(uint64_t*)0x7fff001fefb8 = v6625;

    // 0x180059c1c: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fef8f = t403;
    *(uint8_t*)0x7fff001fef8e = t404;
    *(uint8_t*)0x7fff001fef8d = t405;
    *(uint8_t*)0x7fff001fef8c = t406;
    *(uint8_t*)0x7fff001fef8b = t407;
    *(uint8_t*)0x7fff001fef8a = t408;
    *(uint8_t*)0x7fff001fef89 = t409;
    *(uint64_t*)0x7fff001fef88 = v6605;

    // 0x180059c3c: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180059c83: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
    *(uint64_t*)0x7fff001fefb0 = v6890;

    // 0x180059cdf: mov qword ptr [rsp + 0x48], r8
    *(uint8_t*)0x7fff001fefaf = t417;
    *(uint8_t*)0x7fff001fefae = t418;
    *(uint8_t*)0x7fff001fefad = t419;
    *(uint8_t*)0x7fff001fefac = t420;
    *(uint8_t*)0x7fff001fefab = t421;
    *(uint8_t*)0x7fff001fefaa = t422;
    *(uint8_t*)0x7fff001fefa9 = t423;
    *(uint64_t*)0x7fff001fefa8 = v6960;

    // 0x180059cfc: mov qword ptr [rsp + 0x40], rdx
    *(uint8_t*)0x7fff001fefa7 = t424;
    *(uint8_t*)0x7fff001fefa6 = t425;
    *(uint8_t*)0x7fff001fefa5 = t426;
    *(uint8_t*)0x7fff001fefa4 = t427;
    *(uint8_t*)0x7fff001fefa3 = t428;
    *(uint8_t*)0x7fff001fefa2 = t429;
    *(uint8_t*)0x7fff001fefa1 = t430;
    *(uint64_t*)0x7fff001fefa0 = v6986;

    // 0x180059d19: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fef9f = t431;
    *(uint8_t*)0x7fff001fef9e = t432;
    *(uint8_t*)0x7fff001fef9d = t433;
    *(uint8_t*)0x7fff001fef9c = t434;
    *(uint8_t*)0x7fff001fef9b = t435;
    *(uint8_t*)0x7fff001fef9a = t436;
    *(uint8_t*)0x7fff001fef99 = t437;
    *(uint64_t*)0x7fff001fef98 = v7013;

    // 0x180059d36: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef97 = t438;
    *(uint8_t*)0x7fff001fef96 = t439;
    *(uint8_t*)0x7fff001fef95 = t440;
    *(uint8_t*)0x7fff001fef94 = t441;
    *(uint8_t*)0x7fff001fef93 = t442;
    *(uint8_t*)0x7fff001fef92 = t443;
    *(uint8_t*)0x7fff001fef91 = t444;
    *(uint64_t*)0x7fff001fef90 = v7040;

    // 0x180059d6b: call qword ptr [rsp + 0x40]
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x5;
    *(uint8_t*)0x7fff001fef59 = 0x9d;
    *(uint64_t*)0x7fff001fef58 = 0x180059d6f;

    // 0x42424d1fffd723e8: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t445;
    *(uint8_t*)0x1b869b5fe8204f60 = t445;

    // 0x42424d1fffd723ea: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t446;
    *(uint8_t*)0x1b869b5fe8204f60 = t446;

    // 0x42424d1fffd723ec: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t447;
    *(uint8_t*)0x1b869b5fe8204f60 = t447;

    // 0x42424d1fffd723ee: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t448;
    *(uint8_t*)0x1b869b5fe8204f60 = t448;

    // 0x42424d1fffd723f0: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t449;
    *(uint8_t*)0x1b869b5fe8204f60 = t449;

    // 0x42424d1fffd723f2: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t450;
    *(uint8_t*)0x1b869b5fe8204f60 = t450;

    // 0x42424d1fffd723f4: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t451;
    *(uint8_t*)0x1b869b5fe8204f60 = t451;

    // 0x42424d1fffd723f6: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t452;
    *(uint8_t*)0x1b869b5fe8204f60 = t452;

    // 0x42424d1fffd723f8: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t453;
    *(uint8_t*)0x1b869b5fe8204f60 = t453;

    // 0x42424d1fffd723fa: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t454;
    *(uint8_t*)0x1b869b5fe8204f60 = t454;

    // 0x42424d1fffd723fc: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t455;
    *(uint8_t*)0x1b869b5fe8204f60 = t455;

    // 0x42424d1fffd723fe: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t456;
    *(uint8_t*)0x1b869b5fe8204f60 = t456;

    // 0x42424d1fffd72400: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t457;
    *(uint8_t*)0x1b869b5fe8204f60 = t457;

    // 0x42424d1fffd72402: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t458;
    *(uint8_t*)0x1b869b5fe8204f60 = t458;

    // 0x42424d1fffd72404: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t459;
    *(uint8_t*)0x1b869b5fe8204f60 = t459;

    // 0x42424d1fffd72406: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t460;
    *(uint8_t*)0x1b869b5fe8204f60 = t460;

    // 0x42424d1fffd72408: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t461;
    *(uint8_t*)0x1b869b5fe8204f60 = t461;

    // 0x42424d1fffd7240a: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t462;
    *(uint8_t*)0x1b869b5fe8204f60 = t462;

    // 0x42424d1fffd7240c: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t463;
    *(uint8_t*)0x1b869b5fe8204f60 = t463;

    // 0x42424d1fffd7240e: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t464;
    *(uint8_t*)0x1b869b5fe8204f60 = t464;

    // 0x42424d1fffd72410: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t465;
    *(uint8_t*)0x1b869b5fe8204f60 = t465;

    // 0x42424d1fffd72412: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t466;
    *(uint8_t*)0x1b869b5fe8204f60 = t466;

    // 0x42424d1fffd72414: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t467;
    *(uint8_t*)0x1b869b5fe8204f60 = t467;

    // 0x42424d1fffd72416: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t468;
    *(uint8_t*)0x1b869b5fe8204f60 = t468;

    // 0x42424d1fffd72418: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t469;
    *(uint8_t*)0x1b869b5fe8204f60 = t469;

    // 0x42424d1fffd7241a: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t470;
    *(uint8_t*)0x1b869b5fe8204f60 = t470;

    // 0x42424d1fffd7241c: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t471;
    *(uint8_t*)0x1b869b5fe8204f60 = t471;

    // 0x42424d1fffd7241e: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t472;
    *(uint8_t*)0x1b869b5fe8204f60 = t472;

    // 0x42424d1fffd72420: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t473;
    *(uint8_t*)0x1b869b5fe8204f60 = t473;

    // 0x42424d1fffd72422: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t474;
    *(uint8_t*)0x1b869b5fe8204f60 = t474;

    // 0x42424d1fffd72424: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t475;
    *(uint8_t*)0x1b869b5fe8204f60 = t475;

    // 0x42424d1fffd72426: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t476;
    *(uint8_t*)0x1b869b5fe8204f60 = t476;

    // 0x42424d1fffd72428: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t477;
    *(uint8_t*)0x1b869b5fe8204f60 = t477;

    // 0x42424d1fffd7242a: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t478;
    *(uint8_t*)0x1b869b5fe8204f60 = t478;

    // 0x42424d1fffd7242c: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t479;
    *(uint8_t*)0x1b869b5fe8204f60 = t479;

    // 0x42424d1fffd7242e: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t480;
    *(uint8_t*)0x1b869b5fe8204f60 = t480;

    // 0x42424d1fffd72430: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t481;
    *(uint8_t*)0x1b869b5fe8204f60 = t481;

    // 0x42424d1fffd72432: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t482;
    *(uint8_t*)0x1b869b5fe8204f60 = t482;

    // 0x42424d1fffd72434: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t483;
    *(uint8_t*)0x1b869b5fe8204f60 = t483;

    // 0x42424d1fffd72436: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t484;
    *(uint8_t*)0x1b869b5fe8204f60 = t484;

    // 0x42424d1fffd72438: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t485;
    *(uint8_t*)0x1b869b5fe8204f60 = t485;

    // 0x42424d1fffd7243a: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t486;
    *(uint8_t*)0x1b869b5fe8204f60 = t486;

    // 0x42424d1fffd7243c: add byte ptr [rax], al
    *(uint8_t*)0x1b869b5fe8204f60 = t487;
    *(uint8_t*)0x1b869b5fe8204f60 = t487;
```
