# Devirtualized pseudocode — chain bdll_1803f63e1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f63e1` |
| seed | `0xc1e1e6fcf048f7d9` |
| insns_emulated | `3483` |
| expected_insns | `770` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa7399f14e77f592c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 785 |
| raw mem_writes | 6211 |
| stmts after lifting | 1874 |
| constant-only writes before fold | 1077 |
| constant-only writes after fold  | 1077 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 538 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x54662d56d77b21bb
   rcx = 0x0
   rdx = 0x9876f80622e138d3
   r12 = 0xf572c2a72dd636ba
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xa7399f14e77f592e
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
   t39 = concat(extract<63:8>(v2247), 0x93)
   t40 = (v4994 ^ v4990)
   t41 = (v4996 * v4990)
   t42 = (v5007 >> 0x3c)
   t43 = (v5016 >> 0x20)
   t44 = (v5018 >> (zext<64>(extract<7:0>(v5009)) & 0x3f))
   t45 = (v5025 ^ v5003)
   t46 = (v5032 * v4990)
   t47 = (v5039 ^ v3129)
   t48 = (v5149 + v5141)
   t49 = (v5210 * v5212)
   t50 = zext<?>(v5338)
   t51 = zext<?>(v5343)
   t52 = zext<?>(v5351)
   t53 = zext<?>(v5354)
   t54 = zext<?>(v5362)
   t55 = zext<?>(v5371)
   t56 = zext<?>(v5374)
   t57 = zext<?>(v5382)
   t58 = zext<?>(v5391)
   t59 = zext<?>(v5394)
   t60 = zext<?>(v5403)
   t61 = (v5411 >> 0x1f)
   t62 = zext<?>(v5420)
   t63 = zext<?>(v5423)
   t64 = (v5433 >> 0x1e)
   t65 = zext<?>(v5442)
   t66 = concat(0x0, (((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v5475)
   t68 = zext<?>(v5486)
   t69 = zext<?>(v5495)
   t70 = (v5496 << 0x1f)
   t71 = (v5404 | v5506)
   t72 = zext<?>(v5520)
   t73 = zext<?>(v5528)
   t74 = (v5536 >> 0x3e)
   t75 = (v5545 >> 0x3d)
   t76 = zext<?>(v5554)
   t77 = zext<?>(v5563)
   t78 = concat(extract<63:8>(v5564), ((v5577 == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, ((((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0)))
   t80 = concat(extract<63:8>(v5521), (((~(v5590) & ~(v5594)) == 1) ? 0x1 : 0x0))
   t81 = concat(extract<63:8>(v5521), ((((~(v5590) & ~(v5594)) == 1) ? 0x1 : 0x0) | ((((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0))))
   t82 = concat(extract<63:8>(v5521), (((((~(v5590) & ~(v5594)) == 1) ? 0x1 : 0x0) | ((((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5547)))
   t83 = concat(extract<63:8>(v5538), (extract<7:0>(v5538) + zext<?>(v5615)))
   t84 = concat(extract<63:8>(v5521), ~((((((~(v5590) & ~(v5594)) == 1) ? 0x1 : 0x0) | ((((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5547))))
   t85 = concat(extract<63:8>(v5521), (~((((((~(v5590) & ~(v5594)) == 1) ? 0x1 : 0x0) | ((((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5547))) + (extract<7:0>(v5538) + zext<?>(v5615))))
   t86 = (v5513 & v5639)
   t87 = zext<?>(v5649)
   t88 = (v5650 << 0x3e)
   t89 = (v5661 + v5652)
   t90 = (v5742 & v5740)
   t91 = (v5744 + v5744)
   t92 = (v5336 + v5740)
   t93 = (v5759 - v5751)
   t94 = (v5761 & v5771)
   t95 = (v5763 & v5771)
   t96 = (v5787 >> 0x24)
   t97 = (v5336 >> 0x23)
   t98 = zext<?>(v5803)
   t99 = concat(0x0, (((~(v5820) & ~(v5824)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v5828)
  t101 = zext<?>(v5844)
  t102 = zext<?>(v5853)
  t103 = zext<?>(v5862)
  t104 = (v5863 << 0x24)
  t105 = (v5871 | v5780)
  t106 = (v5885 * v5887)
  t107 = (v5887 - v5878)
  t108 = -(v5909)
  t109 = (v5889 - v5909)
  t110 = concat(extract<63:8>(v6118), 0x1)
  t111 = (v6328 + v5043)
  t112 = (v6767 * v6765)
  t113 = (v6773 >> 0x20)
  t114 = (v6782 >> 0x3c)
  t115 = (v6791 >> (zext<64>(extract<7:0>(v6784)) & 0x3f))
  t116 = (v6793 ^ v6769)
  t117 = (v6809 * v6765)
  t118 = (v6816 ^ v6761)
  t119 = (v6775 >> (zext<64>(extract<7:0>(v6784)) & 0x3f))
  t120 = (v6827 ^ v6769)
  t121 = (v6834 * v6765)
  t122 = (v6841 ^ v6761)
  t123 = (v6852 * v6845)
  t124 = (v6858 ^ v6761)
  t125 = (v6860 ^ v6854)
  t126 = (v6874 * v6845)
  t127 = (v6880 ^ v6876)
  t128 = (v6889 * v6820)
  t129 = (v6895 - v6891)
  t130 = (v6905 * v6820)
  t131 = (v6911 - v6907)
  t132 = extract<63:56>(v2059)
  t133 = extract<55:48>(v2059)
  t134 = extract<47:40>(v2059)
  t135 = extract<39:32>(v2059)
  t136 = extract<31:24>(v2059)
  t137 = extract<23:16>(v2059)
  t138 = extract<15:8>(v2059)
  t139 = extract<63:56>(v2050)
  t140 = extract<55:48>(v2050)
  t141 = extract<47:40>(v2050)
  t142 = extract<39:32>(v2050)
  t143 = extract<31:24>(v2050)
  t144 = extract<23:16>(v2050)
  t145 = extract<15:8>(v2050)
  t146 = extract<63:56>(v2056)
  t147 = extract<55:48>(v2056)
  t148 = extract<47:40>(v2056)
  t149 = extract<39:32>(v2056)
  t150 = extract<31:24>(v2056)
  t151 = extract<23:16>(v2056)
  t152 = extract<15:8>(v2056)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2049)
  t161 = extract<55:48>(v2049)
  t162 = extract<47:40>(v2049)
  t163 = extract<39:32>(v2049)
  t164 = extract<31:24>(v2049)
  t165 = extract<23:16>(v2049)
  t166 = extract<15:8>(v2049)
  t167 = extract<63:56>(v2055)
  t168 = extract<55:48>(v2055)
  t169 = extract<47:40>(v2055)
  t170 = extract<39:32>(v2055)
  t171 = extract<31:24>(v2055)
  t172 = extract<23:16>(v2055)
  t173 = extract<15:8>(v2055)
  t174 = extract<63:56>(v2054)
  t175 = extract<55:48>(v2054)
  t176 = extract<47:40>(v2054)
  t177 = extract<39:32>(v2054)
  t178 = extract<31:24>(v2054)
  t179 = extract<23:16>(v2054)
  t180 = extract<15:8>(v2054)
  t181 = extract<63:56>(v2051)
  t182 = extract<55:48>(v2051)
  t183 = extract<47:40>(v2051)
  t184 = extract<39:32>(v2051)
  t185 = extract<31:24>(v2051)
  t186 = extract<23:16>(v2051)
  t187 = extract<15:8>(v2051)
  t188 = extract<63:56>(v2247)
  t189 = extract<55:48>(v2247)
  t190 = extract<47:40>(v2247)
  t191 = extract<39:32>(v2247)
  t192 = extract<31:24>(v2247)
  t193 = extract<23:16>(v2247)
  t194 = extract<15:8>(v2247)
  t195 = extract<63:56>(v2058)
  t196 = extract<55:48>(v2058)
  t197 = extract<47:40>(v2058)
  t198 = extract<39:32>(v2058)
  t199 = extract<31:24>(v2058)
  t200 = extract<23:16>(v2058)
  t201 = extract<15:8>(v2058)
  t202 = extract<63:56>(v2053)
  t203 = extract<55:48>(v2053)
  t204 = extract<47:40>(v2053)
  t205 = extract<39:32>(v2053)
  t206 = extract<31:24>(v2053)
  t207 = extract<23:16>(v2053)
  t208 = extract<15:8>(v2053)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2792)
  t217 = extract<55:48>(v2792)
  t218 = extract<47:40>(v2792)
  t219 = extract<39:32>(v2792)
  t220 = extract<31:24>(v2792)
  t221 = extract<23:16>(v2792)
  t222 = extract<15:8>(v2792)
  t223 = (v3296 - v3303)
  t224 = extract<63:56>(v3389)
  t225 = extract<55:48>(v3389)
  t226 = extract<47:40>(v3389)
  t227 = extract<39:32>(v3389)
  t228 = extract<31:24>(v3389)
  t229 = extract<23:16>(v3389)
  t230 = extract<15:8>(v3389)
  t231 = extract<63:56>(v3404)
  t232 = extract<55:48>(v3404)
  t233 = extract<47:40>(v3404)
  t234 = extract<39:32>(v3404)
  t235 = extract<31:24>(v3404)
  t236 = extract<23:16>(v3404)
  t237 = extract<15:8>(v3404)
  t238 = extract<63:56>(v3430)
  t239 = extract<55:48>(v3430)
  t240 = extract<47:40>(v3430)
  t241 = extract<39:32>(v3430)
  t242 = extract<31:24>(v3430)
  t243 = extract<23:16>(v3430)
  t244 = extract<15:8>(v3430)
  t245 = extract<63:56>(v3443)
  t246 = extract<55:48>(v3443)
  t247 = extract<47:40>(v3443)
  t248 = extract<39:32>(v3443)
  t249 = extract<31:24>(v3443)
  t250 = extract<23:16>(v3443)
  t251 = extract<15:8>(v3443)
  t252 = extract<63:56>(v5043)
  t253 = extract<55:48>(v5043)
  t254 = extract<47:40>(v5043)
  t255 = extract<39:32>(v5043)
  t256 = extract<31:24>(v5043)
  t257 = extract<23:16>(v5043)
  t258 = extract<15:8>(v5043)
  t259 = extract<63:56>(v5313)
  t260 = extract<55:48>(v5313)
  t261 = extract<47:40>(v5313)
  t262 = extract<39:32>(v5313)
  t263 = extract<31:24>(v5313)
  t264 = extract<23:16>(v5313)
  t265 = extract<15:8>(v5313)
  t266 = extract<31:0>(v5336)
  t267 = (v5338 & 0x7fffffff)
  t268 = (v5351 & 0xd16def1)
  t269 = (v5354 + v5354)
  t270 = extract<31:0>((0x4d16def1 + v5336))
  t271 = (v5371 & 0x7fffffff)
  t272 = -(v5362)
  t273 = extract<31:0>((v5336 + v5383))
  t274 = (v5391 + 0x4d16def1)
  t275 = (v5394 & 0x7fffffff)
  t276 = extract<31:0>(v5413)
  t277 = (v5420 & 0x7fffffff)
  t278 = (extract<31:0>(v5435) & 0x57103ea3)
  t279 = (v5403 - v5374)
  t280 = (v5374 - v5343)
  t281 = ((extract<31:0>(v5413) + 0x6b881f51) + zext<?>(v5469))
  t282 = (v5475 - v5442)
  t283 = (v5486 - extract<31:0>(v5465))
  t284 = (v5495 & 0x7fffffff)
  t285 = (v5475 & 0x7fffffff)
  t286 = (v5442 + extract<31:0>(v5465))
  t287 = -(v5554)
  t288 = (v5563 & 0x7fffffff)
  t289 = (v5520 - v5528)
  t290 = (v5528 - v5423)
  t291 = (~((((((~(v5590) & ~(v5594)) == 1) ? 0x1 : 0x0) | ((((~(v5459) & ~(v5463)) == 1) ? 0x1 : 0x0) & ((v5577 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5547))) + (extract<7:0>(v5538) + zext<?>(v5615)))
  t292 = zext<?>(v5648)
  t293 = (extract<31:0>(v5796) & 0x30edf00)
  t294 = (v5780 - v5773)
  t295 = (extract<31:0>(v5826) | v5803)
  t296 = (v5773 - v5740)
  t297 = (extract<31:0>(v5789) + zext<?>(v5838))
  t298 = (v5844 - v5828)
  t299 = (v5853 + 0x9876f80)
  t300 = extract<63:56>(v5997)
  t301 = extract<55:48>(v5997)
  t302 = extract<47:40>(v5997)
  t303 = extract<39:32>(v5997)
  t304 = extract<31:24>(v5997)
  t305 = extract<23:16>(v5997)
  t306 = extract<15:8>(v5997)
  t307 = extract<63:56>(v6118)
  t308 = extract<55:48>(v6118)
  t309 = extract<47:40>(v6118)
  t310 = extract<39:32>(v6118)
  t311 = extract<31:24>(v6118)
  t312 = extract<23:16>(v6118)
  t313 = extract<15:8>(v6118)
  t314 = extract<63:56>(v6336)
  t315 = extract<55:48>(v6336)
  t316 = extract<47:40>(v6336)
  t317 = extract<39:32>(v6336)
  t318 = extract<31:24>(v6336)
  t319 = extract<23:16>(v6336)
  t320 = extract<15:8>(v6336)
  t321 = extract<63:56>(v6613)
  t322 = extract<55:48>(v6613)
  t323 = extract<47:40>(v6613)
  t324 = extract<39:32>(v6613)
  t325 = extract<31:24>(v6613)
  t326 = extract<23:16>(v6613)
  t327 = extract<15:8>(v6613)
  t328 = extract<63:56>(v6617)
  t329 = extract<55:48>(v6617)
  t330 = extract<47:40>(v6617)
  t331 = extract<39:32>(v6617)
  t332 = extract<31:24>(v6617)
  t333 = extract<23:16>(v6617)
  t334 = extract<15:8>(v6617)
  t335 = extract<63:56>(v6637)
  t336 = extract<55:48>(v6637)
  t337 = extract<47:40>(v6637)
  t338 = extract<39:32>(v6637)
  t339 = extract<31:24>(v6637)
  t340 = extract<23:16>(v6637)
  t341 = extract<15:8>(v6637)
  t342 = extract<63:56>(v6633)
  t343 = extract<55:48>(v6633)
  t344 = extract<47:40>(v6633)
  t345 = extract<39:32>(v6633)
  t346 = extract<31:24>(v6633)
  t347 = extract<23:16>(v6633)
  t348 = extract<15:8>(v6633)
  t349 = extract<63:56>(v6625)
  t350 = extract<55:48>(v6625)
  t351 = extract<47:40>(v6625)
  t352 = extract<39:32>(v6625)
  t353 = extract<31:24>(v6625)
  t354 = extract<23:16>(v6625)
  t355 = extract<15:8>(v6625)
  t356 = extract<7:0>(v6820)
  t357 = (0x2 * extract<7:0>(v6820))
  t358 = (0x3 * extract<7:0>(v6820))
  t359 = (0x4 * extract<7:0>(v6820))
  t360 = (0x5 * extract<7:0>(v6820))
  t361 = (0x6 * extract<7:0>(v6820))
  t362 = (0x7 * extract<7:0>(v6820))
  t363 = (0x8 * extract<7:0>(v6820))
  t364 = (0x9 * extract<7:0>(v6820))
  t365 = (0xa * extract<7:0>(v6820))
  t366 = (0xb * extract<7:0>(v6820))
  t367 = (0xc * extract<7:0>(v6820))
  t368 = (0xd * extract<7:0>(v6820))
  t369 = (0xe * extract<7:0>(v6820))
  t370 = (0xf * extract<7:0>(v6820))
  t371 = (0x10 * extract<7:0>(v6820))
  t372 = (0x11 * extract<7:0>(v6820))
  t373 = (0x12 * extract<7:0>(v6820))
  t374 = (0x13 * extract<7:0>(v6820))
  t375 = (0x14 * extract<7:0>(v6820))
  t376 = (0x15 * extract<7:0>(v6820))
  t377 = (0x16 * extract<7:0>(v6820))
  t378 = (0x17 * extract<7:0>(v6820))
  t379 = (0x18 * extract<7:0>(v6820))
  t380 = (0x19 * extract<7:0>(v6820))
  t381 = (0x1a * extract<7:0>(v6820))
  t382 = (0x1b * extract<7:0>(v6820))
  t383 = (0x1c * extract<7:0>(v6820))
  t384 = (0x1d * extract<7:0>(v6820))
  t385 = (0x1e * extract<7:0>(v6820))
  t386 = (0x1f * extract<7:0>(v6820))
  t387 = (0x20 * extract<7:0>(v6820))
  t388 = (0x21 * extract<7:0>(v6820))
  t389 = (0x22 * extract<7:0>(v6820))
  t390 = (0x23 * extract<7:0>(v6820))
  t391 = (0x24 * extract<7:0>(v6820))
  t392 = (0x25 * extract<7:0>(v6820))
  t393 = (0x26 * extract<7:0>(v6820))
  t394 = (0x27 * extract<7:0>(v6820))
  t395 = (0x28 * extract<7:0>(v6820))
  t396 = (0x29 * extract<7:0>(v6820))
  t397 = (0x2a * extract<7:0>(v6820))
  t398 = (0x2b * extract<7:0>(v6820))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18020581b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18137b2bc: mov rbp, rsp
    rbp = v2770;

    // 0x18137b2c6: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x18137b2ce: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18137b2d6: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18137b352: sub r8, rdi
    r8 = v2903;

    // 0x18137b36c: add rdx, rdi
    rdx = v2941;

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
    rdi = v4282;

    // 0x18137b87e: sub r10, rdi
    r10 = v4507;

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

    // 0x18137b953: sub rdx, rsi
    rdx = v4752;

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

    // 0x18137b9fa: sub r9, rsi
    r9 = v4948;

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
    rdi = v5088;

    // 0x18137ba65: sub rdi, rdx
    rdi = v5090;

    // 0x18137ba68: sub rdi, rax
    rdi = v5098;

    // 0x18137ba79: sub rax, rcx
    rax = v5116;

    // 0x18137ba84: sub rdi, rax
    rdi = v5106;

    // 0x18137ba91: add rdx, rdi
    rdx = t48;

    // 0x18137ba94: add rcx, qword ptr [rbp - 0x68]
    rcx = v3376;

    // 0x18137ba98: add rcx, rax
    rcx = v5159;

    // 0x18137baa8: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3319;

    // 0x18137bab0: add rax, rdx
    rax = v5177;

    // 0x18137bac1: mov rax, qword ptr [rbp - 0x90]
    rax = v3404;

    // 0x18137bac8: imul r11, rax
    r11 = t49;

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
    rcx = v5244;

    // 0x18137bae8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4077;

    // 0x18137baec: or rcx, rdi
    rcx = v5260;

    // 0x18137baf3: sub r11, r14
    r11 = v5214;

    // 0x18137baf6: sub r11, rcx
    r11 = v5273;

    // 0x18137baf9: add rcx, r14
    rcx = v5218;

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
    rcx = t50;

    // 0x18137bb21: and ecx, r10d
    rcx = t51;

    // 0x18137bb24: mov eax, r8d
    rax = t52;

    // 0x18137bb27: and eax, 0xd16def1
    rax = t53;

    // 0x18137bb2c: add eax, eax
    rax = t54;

    // 0x18137bb2e: lea r12d, [r8 + 0x4d16def1]
    r12 = t55;

    // 0x18137bb35: and r12d, r10d
    r12 = t56;

    // 0x18137bb38: neg eax
    rax = t57;

    // 0x18137bb3a: lea esi, [r8 + rax]
    rsi = t58;

    // 0x18137bb3e: add esi, 0x4d16def1
    rsi = t59;

    // 0x18137bb44: and esi, r10d
    rsi = t60;

    // 0x18137bb47: mov r15, r8
    r15 = v5336;

    // 0x18137bb4a: shr r15, 0x1f
    r15 = t61;

    // 0x18137bb4e: mov edx, r15d
    rdx = t62;

    // 0x18137bb51: and edx, r10d
    rdx = t63;

    // 0x18137bb5a: mov r10, r8
    r10 = v5336;

    // 0x18137bb5d: shr r10, 0x1e
    r10 = t64;

    // 0x18137bb61: and r10d, 0x57103ea3
    r10 = t65;

    // 0x18137bb6d: seta al
    rax = t66;

    // 0x18137bb73: adc r15d, 0x6b881f51
    r15 = t67;

    // 0x18137bb7a: mov r12d, r15d
    r12 = t67;

    // 0x18137bb7d: sub r12d, r10d
    r12 = t68;

    // 0x18137bb80: sub r12d, eax
    r12 = t69;

    // 0x18137bb83: mov ecx, r12d
    rcx = t69;

    // 0x18137bb86: shl r12, 0x1f
    r12 = t70;

    // 0x18137bb8a: or rsi, r12
    rsi = t71;

    // 0x18137bb8d: and ecx, r14d
    rcx = t72;

    // 0x18137bb90: and r15d, r14d
    r15 = t73;

    // 0x18137bb93: mov r12, r8
    r12 = v5336;

    // 0x18137bb96: shr r12, 0x3e
    r12 = t74;

    // 0x18137bb9a: mov r14, r8
    r14 = v5336;

    // 0x18137bb9d: shr r14, 0x3d
    r14 = t75;

    // 0x18137bba1: add r10d, eax
    r10 = t76;

    // 0x18137bba4: neg r10d
    r10 = t77;

    // 0x18137bbae: sete r10b
    r10 = t78;

    // 0x18137bbb2: and al, r10b
    rax = t79;

    // 0x18137bbb8: seta cl
    rcx = t80;

    // 0x18137bbbb: or cl, al
    rcx = t81;

    // 0x18137bbbd: add cl, r14b
    rcx = t82;

    // 0x18137bbc3: adc r12b, 0
    r12 = t83;

    // 0x18137bbc7: not cl
    rcx = t84;

    // 0x18137bbc9: add cl, r12b
    rcx = t85;

    // 0x18137bbd6: and rsi, rax
    rsi = t86;

    // 0x18137bbd9: movzx eax, cl
    rax = t87;

    // 0x18137bbdc: shl rax, 0x3e
    rax = t88;

    // 0x18137bbe0: mov r14, r9
    r14 = v5311;

    // 0x18137bbe3: sub rsi, r9
    rsi = v5641;

    // 0x18137bbe6: add rsi, rax
    rsi = t89;

    // 0x18137bbe9: sub rsi, rdi
    rsi = v5669;

    // 0x18137bbec: mov r10, qword ptr [rbp - 0x30]
    r10 = v5313;

    // 0x18137bbf0: sub r10, rdi
    r10 = v5685;

    // 0x18137bbfb: add rax, rsi
    rax = v5697;

    // 0x18137bbfe: sub r10, rsi
    r10 = v5687;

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
    rdx = t90;

    // 0x18137bc22: add rdx, rdx
    rdx = t91;

    // 0x18137bc25: lea rax, [r8 + rcx]
    rax = t92;

    // 0x18137bc29: mov rsi, rax
    rsi = v5759;

    // 0x18137bc2c: sub rax, rdx
    rax = t93;

    // 0x18137bc39: and rsi, rdx
    rsi = t94;

    // 0x18137bc3c: and rax, rdx
    rax = t95;

    // 0x18137bc3f: mov rdx, r8
    rdx = v5336;

    // 0x18137bc42: shr rdx, 0x24
    rdx = t96;

    // 0x18137bc46: shr r8, 0x23
    r8 = t97;

    // 0x18137bc4a: and r8d, 0x30edf00
    r8 = t98;

    // 0x18137bc56: seta dil
    rdi = t99;

    // 0x18137bc5a: or edi, r8d
    rdi = t100;

    // 0x18137bc60: adc edx, 0
    rdx = t101;

    // 0x18137bc63: sub edx, edi
    rdx = t102;

    // 0x18137bc65: add edx, 0x9876f80
    rdx = t103;

    // 0x18137bc6b: shl rdx, 0x24
    rdx = t104;

    // 0x18137bc6f: or rdx, rax
    rdx = t105;

    // 0x18137bc7c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3443;

    // 0x18137bc83: imul rax, rcx
    rax = t106;

    // 0x18137bc87: sub rcx, rdx
    rcx = t107;

    // 0x18137bc8a: mov r15, qword ptr [rbp - 0x38]
    r15 = v4077;

    // 0x18137bc8e: mov rsi, r15
    rsi = v5901;

    // 0x18137bc95: add rdx, rsi
    rdx = v5878;

    // 0x18137bc98: mov rdi, r14
    rdi = v5659;

    // 0x18137bc9b: sub rdi, rdx
    rdi = t108;

    // 0x18137bca2: add rsi, rdi
    rsi = v5927;

    // 0x18137bca5: sub rcx, rsi
    rcx = v5893;

    // 0x18137bca8: sub rax, rdx
    rax = t109;

    // 0x18137bcab: add rdx, rdi
    rdx = v5909;

    // 0x18137bcae: sub rax, rdi
    rax = v5947;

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

    // 0x18137bcf9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4414;

    // 0x18137bd01: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x18137bd08: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5191;

    // 0x18137bd2a: mov rax, qword ptr [rbp - 0xb8]
    rax = v3389;

    // 0x18137bd39: setne al
    rax = t110;

    // 0x18137bd3c: or al, bl
    rax = t110;

    // 0x18137bd3e: and al, sil
    rax = t110;

    // 0x18137bd44: or rax, r13
    rax = v6147;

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
    rax = t111;

    // 0x18137be06: add rcx, qword ptr [rbp - 0xc0]
    rcx = v3417;

    // 0x18137be25: add rax, rdx
    rax = v6375;

    // 0x18137be2d: sub rdx, rax
    rdx = v6371;

    // 0x18137be3a: add rsi, rdx
    rsi = v6397;

    // 0x18137be42: sub rdx, rsi
    rdx = v6389;

    // 0x18137be4f: add rdi, rdx
    rdi = v6419;

    // 0x18137be56: sub rdx, rdi
    rdx = v6411;

    // 0x18137be63: add r8, rdx
    r8 = v6441;

    // 0x18137be6b: sub rdx, r8
    rdx = v6433;

    // 0x18137be78: add r9, rdx
    r9 = v6463;

    // 0x18137be7f: sub rdx, r9
    rdx = v6455;

    // 0x18137be8c: add r10, rdx
    r10 = v6485;

    // 0x18137be93: add rax, rcx
    rax = v6361;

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

    // 0x1803eb438: mov rsp, r12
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

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180059de9: mov rsi, rdx
    rsi = v6607;

    // 0x180059dec: mov rdi, rcx
    rdi = v6605;

    // 0x180059def: movabs r8, 0x94d049bb133111eb
    r8 = 0x94d049bb133111eb;

    // 0x180059df9: mov r9, rdx
    r9 = v6607;

    // 0x180059dfc: imul r9, r8
    r9 = t112;

    // 0x180059e00: mov rdx, r9
    rdx = v6769;

    // 0x180059e03: shr rdx, 0x20
    rdx = t113;

    // 0x180059e07: mov rcx, r9
    rcx = v6769;

    // 0x180059e0a: shr rcx, 0x3c
    rcx = t114;

    // 0x180059e0e: mov rax, rdx
    rax = v6775;

    // 0x180059e11: shr rax, cl
    rax = t115;

    // 0x180059e1e: xor rax, r9
    rax = t116;

    // 0x180059e21: imul rax, r8
    rax = t117;

    // 0x180059e25: xor rax, rsi
    rax = t118;

    // 0x180059e28: shr rdx, cl
    rdx = t119;

    // 0x180059e2b: xor rdx, r9
    rdx = t120;

    // 0x180059e2e: imul rdx, r8
    rdx = t121;

    // 0x180059e32: xor rdx, rsi
    rdx = t122;

    // 0x180059e3f: imul rcx, rdx
    rcx = t123;

    // 0x180059e4d: xor rbx, rsi
    rbx = t124;

    // 0x180059e50: xor rbx, rcx
    rbx = t125;

    // 0x180059e5d: imul rcx, rdx
    rcx = t126;

    // 0x180059e6b: xor r14, rcx
    r14 = t127;

    // 0x180059e78: imul rcx, rax
    rcx = t128;

    // 0x180059e83: sub r15, rcx
    r15 = t129;

    // 0x180059e90: imul rcx, rax
    rcx = t130;

    // 0x180059e9b: sub r12, rcx
    r12 = t131;

    // 0x180059e9e: mov rcx, qword ptr [rdi + 0x10]
    rcx = 0x0;

    // 0x180059ea2: mov rdx, rsi
    rdx = v6761;

    // 0x180059ea5: call r15
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t132;
    *(uint8_t*)0x7fff001fee4e = t133;
    *(uint8_t*)0x7fff001fee4d = t134;
    *(uint8_t*)0x7fff001fee4c = t135;
    *(uint8_t*)0x7fff001fee4b = t136;
    *(uint8_t*)0x7fff001fee4a = t137;
    *(uint8_t*)0x7fff001fee49 = t138;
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
    *(uint8_t*)0x7fff001fee7f = t139;
    *(uint8_t*)0x7fff001fee7e = t140;
    *(uint8_t*)0x7fff001fee7d = t141;
    *(uint8_t*)0x7fff001fee7c = t142;
    *(uint8_t*)0x7fff001fee7b = t143;
    *(uint8_t*)0x7fff001fee7a = t144;
    *(uint8_t*)0x7fff001fee79 = t145;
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
    *(uint8_t*)0x7fff001fee27 = t146;
    *(uint8_t*)0x7fff001fee26 = t147;
    *(uint8_t*)0x7fff001fee25 = t148;
    *(uint8_t*)0x7fff001fee24 = t149;
    *(uint8_t*)0x7fff001fee23 = t150;
    *(uint8_t*)0x7fff001fee22 = t151;
    *(uint8_t*)0x7fff001fee21 = t152;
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
    *(uint8_t*)0x7fff001feebf = t153;
    *(uint8_t*)0x7fff001feebe = t154;
    *(uint8_t*)0x7fff001feebd = t155;
    *(uint8_t*)0x7fff001feebc = t156;
    *(uint8_t*)0x7fff001feebb = t157;
    *(uint8_t*)0x7fff001feeba = t158;
    *(uint8_t*)0x7fff001feeb9 = t159;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t160;
    *(uint8_t*)0x7fff001feec6 = t161;
    *(uint8_t*)0x7fff001feec5 = t162;
    *(uint8_t*)0x7fff001feec4 = t163;
    *(uint8_t*)0x7fff001feec3 = t164;
    *(uint8_t*)0x7fff001feec2 = t165;
    *(uint8_t*)0x7fff001feec1 = t166;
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
    *(uint8_t*)0x7fff001feee7 = t167;
    *(uint8_t*)0x7fff001feee6 = t168;
    *(uint8_t*)0x7fff001feee5 = t169;
    *(uint8_t*)0x7fff001feee4 = t170;
    *(uint8_t*)0x7fff001feee3 = t171;
    *(uint8_t*)0x7fff001feee2 = t172;
    *(uint8_t*)0x7fff001feee1 = t173;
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
    *(uint8_t*)0x7fff001feeff = t174;
    *(uint8_t*)0x7fff001feefe = t175;
    *(uint8_t*)0x7fff001feefd = t176;
    *(uint8_t*)0x7fff001feefc = t177;
    *(uint8_t*)0x7fff001feefb = t178;
    *(uint8_t*)0x7fff001feefa = t179;
    *(uint8_t*)0x7fff001feef9 = t180;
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
    *(uint8_t*)0x7fff001fef0f = t181;
    *(uint8_t*)0x7fff001fef0e = t182;
    *(uint8_t*)0x7fff001fef0d = t183;
    *(uint8_t*)0x7fff001fef0c = t184;
    *(uint8_t*)0x7fff001fef0b = t185;
    *(uint8_t*)0x7fff001fef0a = t186;
    *(uint8_t*)0x7fff001fef09 = t187;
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
    *(uint8_t*)0x7fff001fef37 = t188;
    *(uint8_t*)0x7fff001fef36 = t189;
    *(uint8_t*)0x7fff001fef35 = t190;
    *(uint8_t*)0x7fff001fef34 = t191;
    *(uint8_t*)0x7fff001fef33 = t192;
    *(uint8_t*)0x7fff001fef32 = t193;
    *(uint8_t*)0x7fff001fef31 = t194;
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
    *(uint8_t*)0x7fff001fef67 = t195;
    *(uint8_t*)0x7fff001fef66 = t196;
    *(uint8_t*)0x7fff001fef65 = t197;
    *(uint8_t*)0x7fff001fef64 = t198;
    *(uint8_t*)0x7fff001fef63 = t199;
    *(uint8_t*)0x7fff001fef62 = t200;
    *(uint8_t*)0x7fff001fef61 = t201;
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
    *(uint8_t*)0x7fff001fef7f = t202;
    *(uint8_t*)0x7fff001fef7e = t203;
    *(uint8_t*)0x7fff001fef7d = t204;
    *(uint8_t*)0x7fff001fef7c = t205;
    *(uint8_t*)0x7fff001fef7b = t206;
    *(uint8_t*)0x7fff001fef7a = t207;
    *(uint8_t*)0x7fff001fef79 = t208;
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
    *(uint8_t*)0x7fff001fefbf = t209;
    *(uint8_t*)0x7fff001fefbe = t210;
    *(uint8_t*)0x7fff001fefbd = t211;
    *(uint8_t*)0x7fff001fefbc = t212;
    *(uint8_t*)0x7fff001fefbb = t213;
    *(uint8_t*)0x7fff001fefba = t214;
    *(uint8_t*)0x7fff001fefb9 = t215;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f63f8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18020582c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18020583d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18137b2bb: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18137b2f5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdc6ce8ab77c9a14b;

    // 0x18137b2f8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18137b309: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdc6ce8ab77c9a14c;

    // 0x18137b33d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa57382d9593ed5da;

    // 0x18137b344: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2888;

    // 0x18137b372: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x18137b37d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x92;

    // 0x18137b38a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2b66a45d6c7d3d49;

    // 0x18137b39c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2b66a45d6c7d3d4a;

    // 0x18137b3a5: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18137b420: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t216;
    *(uint8_t*)0x7fff001fedae = t217;
    *(uint8_t*)0x7fff001fedad = t218;
    *(uint8_t*)0x7fff001fedac = t219;
    *(uint8_t*)0x7fff001fedab = t220;
    *(uint8_t*)0x7fff001fedaa = t221;
    *(uint8_t*)0x7fff001feda9 = t222;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x18137b498: cmp r9, rcx
    *(bytes<0>*)<sym> = t223;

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
    *(uint8_t*)0x7fff001fed7f = t224;
    *(uint8_t*)0x7fff001fed7e = t225;
    *(uint8_t*)0x7fff001fed7d = t226;
    *(uint8_t*)0x7fff001fed7c = t227;
    *(uint8_t*)0x7fff001fed7b = t228;
    *(uint8_t*)0x7fff001fed7a = t229;
    *(uint8_t*)0x7fff001fed79 = t230;
    *(uint64_t*)0x7fff001fed78 = v3389;

    // 0x18137b4f0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t231;
    *(uint8_t*)0x7fff001feda6 = t232;
    *(uint8_t*)0x7fff001feda5 = t233;
    *(uint8_t*)0x7fff001feda4 = t234;
    *(uint8_t*)0x7fff001feda3 = t235;
    *(uint8_t*)0x7fff001feda2 = t236;
    *(uint8_t*)0x7fff001feda1 = t237;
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
    *(uint8_t*)0x7fff001fee07 = t238;
    *(uint8_t*)0x7fff001fee06 = t239;
    *(uint8_t*)0x7fff001fee05 = t240;
    *(uint8_t*)0x7fff001fee04 = t241;
    *(uint8_t*)0x7fff001fee03 = t242;
    *(uint8_t*)0x7fff001fee02 = t243;
    *(uint8_t*)0x7fff001fee01 = t244;
    *(uint64_t*)0x7fff001fee00 = v3430;

    // 0x18137b514: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t245;
    *(uint8_t*)0x7fff001fed8e = t246;
    *(uint8_t*)0x7fff001fed8d = t247;
    *(uint8_t*)0x7fff001fed8c = t248;
    *(uint8_t*)0x7fff001fed8b = t249;
    *(uint8_t*)0x7fff001fed8a = t250;
    *(uint8_t*)0x7fff001fed89 = t251;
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
    *(uint8_t*)0x7fff001fee0f = t252;
    *(uint8_t*)0x7fff001fee0e = t253;
    *(uint8_t*)0x7fff001fee0d = t254;
    *(uint8_t*)0x7fff001fee0c = t255;
    *(uint8_t*)0x7fff001fee0b = t256;
    *(uint8_t*)0x7fff001fee0a = t257;
    *(uint8_t*)0x7fff001fee09 = t258;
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
    *(uint8_t*)0x7fff001fee27 = 0xb2;
    *(uint8_t*)0x7fff001fee26 = 0x1d;
    *(uint8_t*)0x7fff001fee25 = 0x50;
    *(uint8_t*)0x7fff001fee24 = 0xcd;
    *(uint8_t*)0x7fff001fee23 = 0x13;
    *(uint8_t*)0x7fff001fee22 = 0xa4;
    *(uint8_t*)0x7fff001fee21 = 0x8d;
    *(uint64_t*)0x7fff001fee20 = v5191;

    // 0x18137bb0d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t259;
    *(uint8_t*)0x7fff001fee06 = t260;
    *(uint8_t*)0x7fff001fee05 = t261;
    *(uint8_t*)0x7fff001fee04 = t262;
    *(uint8_t*)0x7fff001fee03 = t263;
    *(uint8_t*)0x7fff001fee02 = t264;
    *(uint8_t*)0x7fff001fee01 = t265;
    *(uint64_t*)0x7fff001fee00 = v5313;

    // 0x18137bb18: mov ecx, r8d
    *(bytes<0>*)<sym> = t266;

    // 0x18137bb21: and ecx, r10d
    *(bytes<0>*)<sym> = t267;

    // 0x18137bb24: mov eax, r8d
    *(bytes<0>*)<sym> = t266;

    // 0x18137bb27: and eax, 0xd16def1
    *(bytes<0>*)<sym> = t268;

    // 0x18137bb2c: add eax, eax
    *(bytes<0>*)<sym> = t269;

    // 0x18137bb2e: lea r12d, [r8 + 0x4d16def1]
    *(bytes<0>*)<sym> = t270;

    // 0x18137bb35: and r12d, r10d
    *(bytes<0>*)<sym> = t271;

    // 0x18137bb38: neg eax
    *(bytes<0>*)<sym> = t272;

    // 0x18137bb3a: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t273;

    // 0x18137bb3e: add esi, 0x4d16def1
    *(bytes<0>*)<sym> = t274;

    // 0x18137bb44: and esi, r10d
    *(bytes<0>*)<sym> = t275;

    // 0x18137bb4e: mov edx, r15d
    *(bytes<0>*)<sym> = t276;

    // 0x18137bb51: and edx, r10d
    *(bytes<0>*)<sym> = t277;

    // 0x18137bb61: and r10d, 0x57103ea3
    *(bytes<0>*)<sym> = t278;

    // 0x18137bb6a: cmp esi, r12d
    *(bytes<0>*)<sym> = t279;

    // 0x18137bb70: cmp r12d, ecx
    *(bytes<0>*)<sym> = t280;

    // 0x18137bb73: adc r15d, 0x6b881f51
    *(bytes<0>*)<sym> = t281;

    // 0x18137bb7d: sub r12d, r10d
    *(bytes<0>*)<sym> = t282;

    // 0x18137bb80: sub r12d, eax
    *(bytes<0>*)<sym> = t283;

    // 0x18137bb8d: and ecx, r14d
    *(bytes<0>*)<sym> = t284;

    // 0x18137bb90: and r15d, r14d
    *(bytes<0>*)<sym> = t285;

    // 0x18137bba1: add r10d, eax
    *(bytes<0>*)<sym> = t286;

    // 0x18137bba4: neg r10d
    *(bytes<0>*)<sym> = t287;

    // 0x18137bba7: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t288;

    // 0x18137bbb5: cmp ecx, r15d
    *(bytes<0>*)<sym> = t289;

    // 0x18137bbc0: cmp r15d, edx
    *(bytes<0>*)<sym> = t290;

    // 0x18137bbd9: movzx eax, cl
    *(bytes<0>*)<sym> = t291;
    *(bytes<0>*)<sym> = t292;

    // 0x18137bc4a: and r8d, 0x30edf00
    *(bytes<0>*)<sym> = t293;

    // 0x18137bc53: cmp rax, rsi
    *(bytes<0>*)<sym> = t294;

    // 0x18137bc5a: or edi, r8d
    *(bytes<0>*)<sym> = t295;

    // 0x18137bc5d: cmp rsi, rcx
    *(bytes<0>*)<sym> = t296;

    // 0x18137bc60: adc edx, 0
    *(bytes<0>*)<sym> = t297;

    // 0x18137bc63: sub edx, edi
    *(bytes<0>*)<sym> = t298;

    // 0x18137bc65: add edx, 0x9876f80
    *(bytes<0>*)<sym> = t299;

    // 0x18137bd0c: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0xb2;
    *(uint8_t*)0x7fff001fee46 = 0x1d;
    *(uint8_t*)0x7fff001fee45 = 0x50;
    *(uint8_t*)0x7fff001fee44 = 0xcd;
    *(uint8_t*)0x7fff001fee43 = 0x13;
    *(uint8_t*)0x7fff001fee42 = 0xa4;
    *(uint8_t*)0x7fff001fee41 = 0x8d;
    *(uint64_t*)0x7fff001fee40 = v6061;

    // 0x18137bd10: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5301;

    // 0x18137bd15: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v5732;

    // 0x18137bd1a: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t300;
    *(uint8_t*)0x7fff001feec6 = t301;
    *(uint8_t*)0x7fff001feec5 = t302;
    *(uint8_t*)0x7fff001feec4 = t303;
    *(uint8_t*)0x7fff001feec3 = t304;
    *(uint8_t*)0x7fff001feec2 = t305;
    *(uint8_t*)0x7fff001feec1 = t306;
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
    *(uint8_t*)0x7fff001fef37 = t307;
    *(uint8_t*)0x7fff001fef36 = t308;
    *(uint8_t*)0x7fff001fef35 = t309;
    *(uint8_t*)0x7fff001fef34 = t310;
    *(uint8_t*)0x7fff001fef33 = t311;
    *(uint8_t*)0x7fff001fef32 = t312;
    *(uint8_t*)0x7fff001fef31 = t313;
    *(uint64_t*)0x7fff001fef30 = v6118;

    // 0x18137bd69: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6194;

    // 0x18137bdd7: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6307;

    // 0x18137bdf0: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t314;
    *(uint8_t*)0x7fff001fefe6 = t315;
    *(uint8_t*)0x7fff001fefe5 = t316;
    *(uint8_t*)0x7fff001fefe4 = t317;
    *(uint8_t*)0x7fff001fefe3 = t318;
    *(uint8_t*)0x7fff001fefe2 = t319;
    *(uint8_t*)0x7fff001fefe1 = t320;
    *(uint64_t*)0x7fff001fefe0 = v6336;

    // 0x1803eb43b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x1803eb440;

    // 0x1803eb448: call 0x180059dda
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x1803eb44d;

    // 0x180059dda: push r15
    *(uint8_t*)0x7fff001feff7 = t321;
    *(uint8_t*)0x7fff001feff6 = t322;
    *(uint8_t*)0x7fff001feff5 = t323;
    *(uint8_t*)0x7fff001feff4 = t324;
    *(uint8_t*)0x7fff001feff3 = t325;
    *(uint8_t*)0x7fff001feff2 = t326;
    *(uint8_t*)0x7fff001feff1 = t327;
    *(uint64_t*)0x7fff001feff0 = v6613;

    // 0x180059ddc: push r14
    *(uint8_t*)0x7fff001fefef = t328;
    *(uint8_t*)0x7fff001fefee = t329;
    *(uint8_t*)0x7fff001fefed = t330;
    *(uint8_t*)0x7fff001fefec = t331;
    *(uint8_t*)0x7fff001fefeb = t332;
    *(uint8_t*)0x7fff001fefea = t333;
    *(uint8_t*)0x7fff001fefe9 = t334;
    *(uint64_t*)0x7fff001fefe8 = v6617;

    // 0x180059dde: push r13
    *(uint8_t*)0x7fff001fefe7 = t335;
    *(uint8_t*)0x7fff001fefe6 = t336;
    *(uint8_t*)0x7fff001fefe5 = t337;
    *(uint8_t*)0x7fff001fefe4 = t338;
    *(uint8_t*)0x7fff001fefe3 = t339;
    *(uint8_t*)0x7fff001fefe2 = t340;
    *(uint8_t*)0x7fff001fefe1 = t341;
    *(uint64_t*)0x7fff001fefe0 = v6637;

    // 0x180059de0: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6627;

    // 0x180059de2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t342;
    *(uint8_t*)0x7fff001fefd6 = t343;
    *(uint8_t*)0x7fff001fefd5 = t344;
    *(uint8_t*)0x7fff001fefd4 = t345;
    *(uint8_t*)0x7fff001fefd3 = t346;
    *(uint8_t*)0x7fff001fefd2 = t347;
    *(uint8_t*)0x7fff001fefd1 = t348;
    *(uint64_t*)0x7fff001fefd0 = v6633;

    // 0x180059de3: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v6591;

    // 0x180059de4: push rbx
    *(uint8_t*)0x7fff001fefc7 = t349;
    *(uint8_t*)0x7fff001fefc6 = t350;
    *(uint8_t*)0x7fff001fefc5 = t351;
    *(uint8_t*)0x7fff001fefc4 = t352;
    *(uint8_t*)0x7fff001fefc3 = t353;
    *(uint8_t*)0x7fff001fefc2 = t354;
    *(uint8_t*)0x7fff001fefc1 = t355;
    *(uint64_t*)0x7fff001fefc0 = v6625;

    // 0x180059e14: cmp byte ptr [rdi + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180059ea5: call r15
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x5;
    *(uint8_t*)0x7fff001fef99 = 0x9e;
    *(uint64_t*)0x7fff001fef98 = 0x180059ea8;

    // 0xa7399f14e77f44d6: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t356;
    *(uint8_t*)0x54662d56d77b21bb = t356;

    // 0xa7399f14e77f44d8: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t357;
    *(uint8_t*)0x54662d56d77b21bb = t357;

    // 0xa7399f14e77f44da: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t358;
    *(uint8_t*)0x54662d56d77b21bb = t358;

    // 0xa7399f14e77f44dc: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t359;
    *(uint8_t*)0x54662d56d77b21bb = t359;

    // 0xa7399f14e77f44de: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t360;
    *(uint8_t*)0x54662d56d77b21bb = t360;

    // 0xa7399f14e77f44e0: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t361;
    *(uint8_t*)0x54662d56d77b21bb = t361;

    // 0xa7399f14e77f44e2: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t362;
    *(uint8_t*)0x54662d56d77b21bb = t362;

    // 0xa7399f14e77f44e4: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t363;
    *(uint8_t*)0x54662d56d77b21bb = t363;

    // 0xa7399f14e77f44e6: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t364;
    *(uint8_t*)0x54662d56d77b21bb = t364;

    // 0xa7399f14e77f44e8: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t365;
    *(uint8_t*)0x54662d56d77b21bb = t365;

    // 0xa7399f14e77f44ea: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t366;
    *(uint8_t*)0x54662d56d77b21bb = t366;

    // 0xa7399f14e77f44ec: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t367;
    *(uint8_t*)0x54662d56d77b21bb = t367;

    // 0xa7399f14e77f44ee: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t368;
    *(uint8_t*)0x54662d56d77b21bb = t368;

    // 0xa7399f14e77f44f0: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t369;
    *(uint8_t*)0x54662d56d77b21bb = t369;

    // 0xa7399f14e77f44f2: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t370;
    *(uint8_t*)0x54662d56d77b21bb = t370;

    // 0xa7399f14e77f44f4: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t371;
    *(uint8_t*)0x54662d56d77b21bb = t371;

    // 0xa7399f14e77f44f6: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t372;
    *(uint8_t*)0x54662d56d77b21bb = t372;

    // 0xa7399f14e77f44f8: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t373;
    *(uint8_t*)0x54662d56d77b21bb = t373;

    // 0xa7399f14e77f44fa: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t374;
    *(uint8_t*)0x54662d56d77b21bb = t374;

    // 0xa7399f14e77f44fc: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t375;
    *(uint8_t*)0x54662d56d77b21bb = t375;

    // 0xa7399f14e77f44fe: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t376;
    *(uint8_t*)0x54662d56d77b21bb = t376;

    // 0xa7399f14e77f4500: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t377;
    *(uint8_t*)0x54662d56d77b21bb = t377;

    // 0xa7399f14e77f4502: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t378;
    *(uint8_t*)0x54662d56d77b21bb = t378;

    // 0xa7399f14e77f4504: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t379;
    *(uint8_t*)0x54662d56d77b21bb = t379;

    // 0xa7399f14e77f4506: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t380;
    *(uint8_t*)0x54662d56d77b21bb = t380;

    // 0xa7399f14e77f4508: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t381;
    *(uint8_t*)0x54662d56d77b21bb = t381;

    // 0xa7399f14e77f450a: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t382;
    *(uint8_t*)0x54662d56d77b21bb = t382;

    // 0xa7399f14e77f450c: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t383;
    *(uint8_t*)0x54662d56d77b21bb = t383;

    // 0xa7399f14e77f450e: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t384;
    *(uint8_t*)0x54662d56d77b21bb = t384;

    // 0xa7399f14e77f4510: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t385;
    *(uint8_t*)0x54662d56d77b21bb = t385;

    // 0xa7399f14e77f4512: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t386;
    *(uint8_t*)0x54662d56d77b21bb = t386;

    // 0xa7399f14e77f4514: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t387;
    *(uint8_t*)0x54662d56d77b21bb = t387;

    // 0xa7399f14e77f4516: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t388;
    *(uint8_t*)0x54662d56d77b21bb = t388;

    // 0xa7399f14e77f4518: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t389;
    *(uint8_t*)0x54662d56d77b21bb = t389;

    // 0xa7399f14e77f451a: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t390;
    *(uint8_t*)0x54662d56d77b21bb = t390;

    // 0xa7399f14e77f451c: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t391;
    *(uint8_t*)0x54662d56d77b21bb = t391;

    // 0xa7399f14e77f451e: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t392;
    *(uint8_t*)0x54662d56d77b21bb = t392;

    // 0xa7399f14e77f4520: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t393;
    *(uint8_t*)0x54662d56d77b21bb = t393;

    // 0xa7399f14e77f4522: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t394;
    *(uint8_t*)0x54662d56d77b21bb = t394;

    // 0xa7399f14e77f4524: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t395;
    *(uint8_t*)0x54662d56d77b21bb = t395;

    // 0xa7399f14e77f4526: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t396;
    *(uint8_t*)0x54662d56d77b21bb = t396;

    // 0xa7399f14e77f4528: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t397;
    *(uint8_t*)0x54662d56d77b21bb = t397;

    // 0xa7399f14e77f452a: add byte ptr [rax], al
    *(uint8_t*)0x54662d56d77b21bb = t398;
    *(uint8_t*)0x54662d56d77b21bb = t398;
```
