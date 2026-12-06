# Devirtualized pseudocode — chain bdll_18040a03c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040a03c` |
| seed | `0x26b658cc1f4add3f` |
| insns_emulated | `4000` |
| expected_insns | `7265` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180498980` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3620 |
| raw mem_writes | 2199 |
| stmts after lifting | 5819 |
| constant-only writes before fold | 4538 |
| constant-only writes after fold  | 4538 |
| byte-stores coalesced | 275 |
| stmts killed by DCE | 3348 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0xfbc7fe7dfffdafff
   rcx = 0x1
   rdx = 0x6306c01972e9af01
   r12 = 0xc714f9ece2463341
   r13 = 0xff
   rsp = 0x7fff001feac0
   rip = 0x180498983
```

## CSE common sub-expressions

```
    t1 = (v2868 * v2792)
    t2 = (v2875 - v2893)
    t3 = (v2895 + v2885)
    t4 = (v2911 + v2903)
    t5 = (v2951 ^ v2949)
    t6 = (v2953 * v2949)
    t7 = (v2964 >> 0x3c)
    t8 = (v2973 >> 0x20)
    t9 = zext<?>(v2984)
   t10 = (v2977 >> (zext<64>(extract<7:0>(v2966)) & 0x3f))
   t11 = (v2987 ^ v2960)
   t12 = (v2994 * v2949)
   t13 = (v3009 ^ v3007)
   t14 = (v3013 * v3007)
   t15 = (v3024 >> 0x3c)
   t16 = (v3033 >> 0x20)
   t17 = zext<?>(v3044)
   t18 = (v3037 >> (zext<64>(extract<7:0>(v3026)) & 0x3f))
   t19 = (v3047 ^ v3020)
   t20 = (v3054 * v3007)
   t21 = (v3061 ^ v3005)
   t22 = (v3074 ^ v3065)
   t23 = (v3085 ^ v3083)
   t24 = (v3100 * v3083)
   t25 = (v3111 >> 0x3c)
   t26 = (v3120 >> 0x20)
   t27 = zext<?>(v3135)
   t28 = (v3128 >> (zext<64>(extract<7:0>(v3113)) & 0x3f))
   t29 = (v3138 ^ v3107)
   t30 = (v3145 * v3083)
   t31 = (v3152 ^ v3072)
   t32 = (v3174 ^ v3156)
   t33 = (v3176 | v3076)
   t34 = concat(0x0, ((v3210 == 1) ? 0x1 : 0x0))
   t35 = (v3216 ^ v3214)
   t36 = (v3218 * v3214)
   t37 = (v3229 >> 0x3c)
   t38 = (v3238 >> 0x20)
   t39 = zext<?>(v3249)
   t40 = (v3242 >> (zext<64>(extract<7:0>(v3231)) & 0x3f))
   t41 = (v3252 ^ v3225)
   t42 = (v3259 * v3214)
   t43 = (v3266 ^ v3072)
   t44 = concat(0x0, ((v3285 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3291)
   t46 = (v3310 * v3292)
   t47 = (v3312 + v2234)
   t48 = (v17505 * v2792)
   t49 = (v17511 * v17513)
   t50 = zext<?>(v17521)
   t51 = zext<?>(v17524)
   t52 = zext<?>(v17532)
   t53 = zext<?>(v17535)
   t54 = (v17543 >> 0x1c)
   t55 = zext<?>(v17552)
   t56 = zext<?>(v17555)
   t57 = (v17565 >> 0x1c)
   t58 = concat(0x0, (((~(v17583) & ~(v17587)) == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v17591)
   t60 = zext<?>(v17600)
   t61 = (v17601 << 0x1c)
   t62 = (v17536 | v17611)
   t63 = (v17515 >> 0x38)
   t64 = (v17632 >> 0x38)
   t65 = concat(extract<63:8>(v17634), (extract<7:0>(v17634) + extract<7:0>(v17625)))
   t66 = zext<?>(v17649)
   t67 = concat(extract<63:8>(v17625), (((~(v17659) & ~(v17663)) == 1) ? 0x1 : 0x0))
   t68 = concat(extract<63:8>(v17556), ((v17672 == 1) ? 0x1 : 0x0))
   t69 = concat(0x0, ((((~(v17583) & ~(v17587)) == 1) ? 0x1 : 0x0) & ((v17672 == 1) ? 0x1 : 0x0)))
   t70 = concat(0x0, (((((~(v17583) & ~(v17587)) == 1) ? 0x1 : 0x0) & ((v17672 == 1) ? 0x1 : 0x0)) | (((~(v17659) & ~(v17663)) == 1) ? 0x1 : 0x0)))
   t71 = concat(0x0, ((((((~(v17583) & ~(v17587)) == 1) ? 0x1 : 0x0) & ((v17672 == 1) ? 0x1 : 0x0)) | (((~(v17659) & ~(v17663)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v17634) + extract<7:0>(v17625))))
   t72 = zext<?>(v17714)
   t73 = (v17715 << 0x38)
   t74 = (v17618 & v17724)
   t75 = (v17726 | v17717)
   t76 = (v17762 - v17733)
   t77 = (v17983 ^ v17981)
   t78 = (v17985 * v17981)
   t79 = (v17996 >> 0x3c)
   t80 = (v18005 >> 0x20)
   t81 = zext<?>(v18016)
   t82 = (v18009 >> (zext<64>(extract<7:0>(v17998)) & 0x3f))
   t83 = (v18019 ^ v17992)
   t84 = (v18038 * v17981)
   t85 = (v18045 ^ v3072)
   t86 = (v18067 + v18049)
   t87 = (v18069 * v3292)
   t88 = (v18101 - v18077)
   t89 = (v18164 * v17513)
   t90 = zext<?>(v18194)
   t91 = zext<?>(v18197)
   t92 = (v18205 >> 0x1c)
   t93 = concat(0x0, (((~(v18241) & ~(v18245)) == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v18249)
   t95 = (v18258 << 0x1c)
   t96 = (v18198 | v18268)
   t97 = (v18166 >> 0x38)
   t98 = zext<?>(v18304)
   t99 = concat(0x0, (((~(v18314) & ~(v18318)) == 1) ? 0x1 : 0x0))
  t100 = concat(extract<63:8>(v18250), ((v18327 == 1) ? 0x1 : 0x0))
  t101 = concat(0x0, ((((~(v18241) & ~(v18245)) == 1) ? 0x1 : 0x0) & ((v18327 == 1) ? 0x1 : 0x0)))
  t102 = concat(0x0, (((((~(v18241) & ~(v18245)) == 1) ? 0x1 : 0x0) & ((v18327 == 1) ? 0x1 : 0x0)) | (((~(v18314) & ~(v18318)) == 1) ? 0x1 : 0x0)))
  t103 = concat(0x0, ((((((~(v18241) & ~(v18245)) == 1) ? 0x1 : 0x0) & ((v18327 == 1) ? 0x1 : 0x0)) | (((~(v18314) & ~(v18318)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v18296)))
  t104 = zext<?>(v18354)
  t105 = (v18355 << 0x38)
  t106 = (v18364 & v17724)
  t107 = (v18366 | v18357)
  t108 = (v18382 ^ v18380)
  t109 = (v18386 * v18380)
  t110 = (v18397 >> 0x3c)
  t111 = (v18425 >> 0x2e)
  t112 = zext<?>(v18436)
  t113 = (v18429 >> (zext<64>(extract<7:0>(v18399)) & 0x3f))
  t114 = (v18439 ^ v18393)
  t115 = (v18446 * v18380)
  t116 = (v18459 ^ v18457)
  t117 = (v18461 * v18457)
  t118 = (v18472 >> 0x3c)
  t119 = (v18481 >> 0x2e)
  t120 = zext<?>(v18492)
  t121 = (v18485 >> (zext<64>(extract<7:0>(v18474)) & 0x3f))
  t122 = (v18495 ^ v18468)
  t123 = (v18502 * v18457)
  t124 = (v18509 ^ v18453)
  t125 = (v18513 - v18115)
  t126 = (v18528 + v18520)
  t127 = (v18540 ^ v18538)
  t128 = (v18542 * v18538)
  t129 = (v18553 >> 0x3c)
  t130 = (v18562 >> 0x2e)
  t131 = zext<?>(v18575)
  t132 = (v18568 >> (zext<64>(extract<7:0>(v18555)) & 0x3f))
  t133 = (v18578 ^ v18549)
  t134 = (v18585 * v18538)
  t135 = (v18592 ^ v18453)
  t136 = (v18603 ^ v18596)
  t137 = (v18625 ^ v18612)
  t138 = (v18627 * v18612)
  t139 = (v18638 >> 0x3c)
  t140 = (v18647 >> 0x2e)
  t141 = zext<?>(v18658)
  t142 = (v18651 >> (zext<64>(extract<7:0>(v18640)) & 0x3f))
  t143 = (v18661 ^ v18634)
  t144 = (v18668 * v18612)
  t145 = (v18675 ^ v18453)
  t146 = (v18686 ^ v18679)
  t147 = (v18688 | v18605)
  t148 = concat(extract<63:8>(v18695), ((v18700 == 1) ? 0x1 : 0x0))
  t149 = (v18706 ^ v18704)
  t150 = (v18708 * v18704)
  t151 = (v18719 >> 0x2e)
  t152 = (v18730 >> 0x3c)
  t153 = (v18723 >> (zext<64>(extract<7:0>(v18732)) & 0x3f))
  t154 = (v18739 ^ v18715)
  t155 = (v18746 * v18704)
  t156 = (v18753 ^ v18453)
  t157 = concat(extract<63:8>(v18695), 0x0)
  t158 = concat(0x0, ((v18781 == 1) ? 0x1 : 0x0))
  t159 = (v18811 ^ v18809)
  t160 = (v18813 * v18809)
  t161 = (v18824 >> 0x3c)
  t162 = (v18833 >> 0x2e)
  t163 = zext<?>(v18844)
  t164 = (v18837 >> (zext<64>(extract<7:0>(v18826)) & 0x3f))
  t165 = (v18847 ^ v18820)
  t166 = (v18863 ^ v18861)
  t167 = (v18865 * v18861)
  t168 = (v18876 >> 0x3c)
  t169 = (v18885 >> 0x2e)
  t170 = zext<?>(v18896)
  t171 = (v18889 >> (zext<64>(extract<7:0>(v18878)) & 0x3f))
  t172 = (v18854 * v18809)
  t173 = (v18899 ^ v18872)
  t174 = (v18910 * v18861)
  t175 = (v18917 ^ v18906)
  t176 = (v18932 ^ v18925)
  t177 = concat(0x0, ((v18946 == 0) ? 0x1 : 0x0))
  t178 = (v18963 ^ v18961)
  t179 = (v18965 * v18961)
  t180 = (v18976 >> 0x3c)
  t181 = (v18985 >> 0x2e)
  t182 = zext<?>(v18996)
  t183 = (v18989 >> (zext<64>(extract<7:0>(v18978)) & 0x3f))
  t184 = (v18999 ^ v18972)
  t185 = (v19006 * v18961)
  t186 = (v19013 ^ v18906)
  t187 = (v19024 ^ v19017)
  t188 = concat(0x0, ((v19038 == 0) ? 0x1 : 0x0))
  t189 = (v19033 | v18941)
  t190 = concat(extract<63:8>(v19053), ((v19058 == 1) ? 0x1 : 0x0))
  t191 = (v19064 ^ v19062)
  t192 = (v19066 * v19062)
  t193 = (v19077 >> 0x2e)
  t194 = (v19094 >> 0x3c)
  t195 = (v19087 >> (zext<64>(extract<7:0>(v19096)) & 0x3f))
  t196 = concat(extract<63:8>(v19053), 0x0)
  t197 = (v19103 ^ v19073)
  t198 = (v19117 * v19062)
  t199 = (v19124 ^ v18906)
  t200 = concat(0x0, ((v19150 == 0) ? 0x1 : 0x0))
  t201 = concat(0x0, ((v19150 == 1) ? 0x1 : 0x0))
  t202 = (v17507 ^ v19191)
  t203 = (v19193 * v19191)
  t204 = (v19204 >> 0x3c)
  t205 = (v19213 >> 0x2e)
  t206 = zext<?>(v19224)
  t207 = (v19217 >> (zext<64>(extract<7:0>(v19206)) & 0x3f))
  t208 = (v19227 ^ v19200)
  t209 = (v19234 * v19191)
  t210 = (v19241 ^ v18906)
  t211 = (v19263 - v19265)
  t212 = (v19283 + v19275)
  t213 = concat(extract<63:8>(v19245), 0xd6)
  t214 = zext<?>(v19321)
  t215 = (v19394 - v19386)
  t216 = (v19351 - v19265)
  t217 = (v19464 + v19456)
  t218 = zext<?>(v19502)
  t219 = zext<?>(v19558)
  t220 = zext<?>(v19666)
  t221 = zext<?>(v19748)
  t222 = zext<?>(v19857)
  t223 = zext<?>(v19860)
  t224 = (v19890 - v18115)
  t225 = (v19939 + v19931)
  t226 = (v19386 + v3359)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2048)
  t249 = extract<55:48>(v2048)
  t250 = extract<47:40>(v2048)
  t251 = extract<39:32>(v2048)
  t252 = extract<31:24>(v2048)
  t253 = extract<23:16>(v2048)
  t254 = extract<15:8>(v2048)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2054)
  t270 = extract<55:48>(v2054)
  t271 = extract<47:40>(v2054)
  t272 = extract<39:32>(v2054)
  t273 = extract<31:24>(v2054)
  t274 = extract<23:16>(v2054)
  t275 = extract<15:8>(v2054)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2247)
  t284 = extract<55:48>(v2247)
  t285 = extract<47:40>(v2247)
  t286 = extract<39:32>(v2247)
  t287 = extract<31:24>(v2247)
  t288 = extract<23:16>(v2247)
  t289 = extract<15:8>(v2247)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2053)
  t298 = extract<55:48>(v2053)
  t299 = extract<47:40>(v2053)
  t300 = extract<39:32>(v2053)
  t301 = extract<31:24>(v2053)
  t302 = extract<23:16>(v2053)
  t303 = extract<15:8>(v2053)
  t304 = extract<63:56>(v2057)
  t305 = extract<55:48>(v2057)
  t306 = extract<47:40>(v2057)
  t307 = extract<39:32>(v2057)
  t308 = extract<31:24>(v2057)
  t309 = extract<23:16>(v2057)
  t310 = extract<15:8>(v2057)
  t311 = extract<63:56>(v2792)
  t312 = extract<55:48>(v2792)
  t313 = extract<47:40>(v2792)
  t314 = extract<39:32>(v2792)
  t315 = extract<31:24>(v2792)
  t316 = extract<23:16>(v2792)
  t317 = extract<15:8>(v2792)
  t318 = extract<31:0>(v2966)
  t319 = extract<31:0>(v3026)
  t320 = extract<63:56>(v3011)
  t321 = extract<55:48>(v3011)
  t322 = extract<47:40>(v3011)
  t323 = extract<39:32>(v3011)
  t324 = extract<31:24>(v3011)
  t325 = extract<23:16>(v3011)
  t326 = extract<15:8>(v3011)
  t327 = extract<31:0>(v3113)
  t328 = extract<63:56>(v3072)
  t329 = extract<55:48>(v3072)
  t330 = extract<47:40>(v3072)
  t331 = extract<39:32>(v3072)
  t332 = extract<31:24>(v3072)
  t333 = extract<23:16>(v3072)
  t334 = extract<15:8>(v3072)
  t335 = extract<31:0>(v3231)
  t336 = (v3270 - v3277)
  t337 = (extract<31:0>(v3289) & extract<31:0>(v3212))
  t338 = extract<63:56>(v3292)
  t339 = extract<55:48>(v3292)
  t340 = extract<47:40>(v3292)
  t341 = extract<39:32>(v3292)
  t342 = extract<31:24>(v3291)
  t343 = extract<23:16>(v3291)
  t344 = extract<15:8>(v3291)
  t345 = extract<63:56>(v3327)
  t346 = extract<55:48>(v3327)
  t347 = extract<47:40>(v3327)
  t348 = extract<39:32>(v3327)
  t349 = extract<31:24>(v3327)
  t350 = extract<23:16>(v3327)
  t351 = extract<15:8>(v3327)
  t352 = extract<63:56>(v3385)
  t353 = extract<55:48>(v3385)
  t354 = extract<47:40>(v3385)
  t355 = extract<39:32>(v3385)
  t356 = extract<31:24>(v3385)
  t357 = extract<23:16>(v3385)
  t358 = extract<15:8>(v3385)
  t359 = extract<63:56>(v3398)
  t360 = extract<55:48>(v3398)
  t361 = extract<47:40>(v3398)
  t362 = extract<39:32>(v3398)
  t363 = extract<31:24>(v3398)
  t364 = extract<23:16>(v3398)
  t365 = extract<15:8>(v3398)
  t366 = extract<63:56>(v3411)
  t367 = extract<55:48>(v3411)
  t368 = extract<47:40>(v3411)
  t369 = extract<39:32>(v3411)
  t370 = extract<31:24>(v3411)
  t371 = extract<23:16>(v3411)
  t372 = extract<15:8>(v3411)
  t373 = extract<63:56>(v3437)
  t374 = extract<55:48>(v3437)
  t375 = extract<47:40>(v3437)
  t376 = extract<39:32>(v3437)
  t377 = extract<31:24>(v3437)
  t378 = extract<23:16>(v3437)
  t379 = extract<15:8>(v3437)
  t380 = extract<63:56>(v3450)
  t381 = extract<55:48>(v3450)
  t382 = extract<47:40>(v3450)
  t383 = extract<39:32>(v3450)
  t384 = extract<31:24>(v3450)
  t385 = extract<23:16>(v3450)
  t386 = extract<15:8>(v3450)
  t387 = extract<63:56>(v3476)
  t388 = extract<55:48>(v3476)
  t389 = extract<47:40>(v3476)
  t390 = extract<39:32>(v3476)
  t391 = extract<31:24>(v3476)
  t392 = extract<23:16>(v3476)
  t393 = extract<15:8>(v3476)
  t394 = extract<63:56>(v3515)
  t395 = extract<55:48>(v3515)
  t396 = extract<47:40>(v3515)
  t397 = extract<39:32>(v3515)
  t398 = extract<31:24>(v3515)
  t399 = extract<23:16>(v3515)
  t400 = extract<15:8>(v3515)
  t401 = extract<31:0>(v17515)
  t402 = (v17521 & 0xfffffff)
  t403 = extract<31:0>((v17507 + v17515))
  t404 = (v17532 & 0xfffffff)
  t405 = extract<31:0>(v17545)
  t406 = (v17552 & 0xfffffff)
  t407 = (v17524 - v17535)
  t408 = (extract<31:0>(v17567) + extract<31:0>(v17589))
  t409 = (extract<31:0>(v17545) + v17591)
  t410 = (v17600 & 0xfffffff)
  t411 = (v17555 - v17649)
  t412 = (v17591 & 0xfffffff)
  t413 = ((((((~(v17583) & ~(v17587)) == 1) ? 0x1 : 0x0) & ((v17672 == 1) ? 0x1 : 0x0)) | (((~(v17659) & ~(v17663)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v17634) + extract<7:0>(v17625)))
  t414 = zext<?>(v17713)
  t415 = extract<63:56>(v17733)
  t416 = extract<55:48>(v17733)
  t417 = extract<47:40>(v17733)
  t418 = extract<39:32>(v17733)
  t419 = extract<31:24>(v17733)
  t420 = extract<23:16>(v17733)
  t421 = extract<15:8>(v17733)
  t422 = extract<63:56>(v17774)
  t423 = extract<55:48>(v17774)
  t424 = extract<47:40>(v17774)
  t425 = extract<39:32>(v17774)
  t426 = extract<31:24>(v17774)
  t427 = extract<23:16>(v17774)
  t428 = extract<15:8>(v17774)
  t429 = extract<31:0>(v17998)
  t430 = extract<63:56>(v18049)
  t431 = extract<55:48>(v18049)
  t432 = extract<47:40>(v18049)
  t433 = extract<39:32>(v18049)
  t434 = extract<31:24>(v18049)
  t435 = extract<23:16>(v18049)
  t436 = extract<15:8>(v18049)
  t437 = extract<63:56>(v18115)
  t438 = extract<55:48>(v18115)
  t439 = extract<47:40>(v18115)
  t440 = extract<39:32>(v18115)
  t441 = extract<31:24>(v18115)
  t442 = extract<23:16>(v18115)
  t443 = extract<15:8>(v18115)
  t444 = extract<31:0>(v18166)
  t445 = (v18194 & 0xfffffff)
  t446 = -(v18197)
  t447 = (extract<31:0>(v18207) + extract<31:0>(v18247))
  t448 = (v18249 & 0xfffffff)
  t449 = -(v18304)
  t450 = ((((((~(v18241) & ~(v18245)) == 1) ? 0x1 : 0x0) & ((v18327 == 1) ? 0x1 : 0x0)) | (((~(v18314) & ~(v18318)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v18296))
  t451 = zext<?>(v18353)
  t452 = extract<31:0>(v18399)
  t453 = extract<31:0>(v18474)
  t454 = extract<31:0>(v18555)
  t455 = extract<63:56>(v18384)
  t456 = extract<55:48>(v18384)
  t457 = extract<47:40>(v18384)
  t458 = extract<39:32>(v18384)
  t459 = extract<31:24>(v18384)
  t460 = extract<23:16>(v18384)
  t461 = extract<15:8>(v18384)
  t462 = extract<31:0>(v18640)
  t463 = (v18757 - v18773)
  t464 = extract<31:0>(v18826)
  t465 = extract<31:0>(v18878)
  t466 = extract<31:0>(v18978)
  t467 = (v19128 - v19135)
  t468 = extract<31:0>(v19206)
  t469 = extract<63:56>(v19245)
  t470 = extract<55:48>(v19245)
  t471 = extract<47:40>(v19245)
  t472 = extract<39:32>(v19245)
  t473 = extract<31:24>(v19245)
  t474 = extract<23:16>(v19245)
  t475 = extract<15:8>(v19245)
  t476 = extract<31:0>(v19319)
  t477 = extract<63:56>(v20025)
  t478 = extract<55:48>(v20025)
  t479 = extract<47:40>(v20025)
  t480 = extract<39:32>(v20025)
  t481 = extract<31:24>(v20025)
  t482 = extract<23:16>(v20025)
  t483 = extract<15:8>(v20025)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180026e5e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180494f82: mov rbp, rsp
    rbp = v2770;

    // 0x180494f85: sub rsp, 0x370
    rsp = 0x7fff001feac0;

    // 0x180494f8c: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180494f98: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x180494fa0: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180494faf: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180494fda: mov r13, rcx
    r13 = v2853;

    // 0x180494ff7: imul rcx, rdx
    rcx = t1;

    // 0x180495009: add rdx, rax
    rdx = v2859;

    // 0x180495013: sub rcx, r15
    rcx = t2;

    // 0x180495016: add rcx, rdx
    rcx = t3;

    // 0x180495023: add rdx, rcx
    rdx = t4;

    // 0x180495042: mov rdi, r8
    rdi = v2805;

    // 0x180495045: xor rdi, rsi
    rdi = t5;

    // 0x180495048: imul rdi, rsi
    rdi = t6;

    // 0x18049504c: mov rax, rdi
    rax = v2960;

    // 0x18049504f: shr rax, 0x3c
    rax = t7;

    // 0x180495053: mov r9, rdi
    r9 = v2960;

    // 0x180495059: shr r9, cl
    r9 = t8;

    // 0x18049505c: mov ecx, eax
    rcx = t9;

    // 0x18049505e: shr r9, cl
    r9 = t10;

    // 0x180495061: xor r9, rdi
    r9 = t11;

    // 0x180495064: imul r9, rsi
    r9 = t12;

    // 0x180495068: mov r11, r9
    r11 = v3001;

    // 0x180495075: mov rdi, r8
    rdi = v2805;

    // 0x180495078: mov r9, r8
    r9 = v2805;

    // 0x18049507b: xor rdi, rsi
    rdi = t13;

    // 0x18049507e: imul rdi, rsi
    rdi = t14;

    // 0x180495082: mov rax, rdi
    rax = v3020;

    // 0x180495085: shr rax, 0x3c
    rax = t15;

    // 0x180495089: mov r8, rdi
    r8 = v3020;

    // 0x18049508f: shr r8, cl
    r8 = t16;

    // 0x180495092: mov ecx, eax
    rcx = t17;

    // 0x180495094: shr r8, cl
    r8 = t18;

    // 0x180495097: xor r8, rdi
    r8 = t19;

    // 0x18049509a: imul r8, rsi
    r8 = t20;

    // 0x18049509e: xor r8, r11
    r8 = t21;

    // 0x1804950a1: mov rbx, r11
    rbx = v3005;

    // 0x1804950ae: xor rdi, r8
    rdi = t22;

    // 0x1804950bb: mov r8, r9
    r8 = v3011;

    // 0x1804950be: mov r11, r9
    r11 = v3011;

    // 0x1804950c8: xor r8, rsi
    r8 = t23;

    // 0x1804950cb: imul r8, rsi
    r8 = t24;

    // 0x1804950cf: mov rax, r8
    rax = v3107;

    // 0x1804950d2: shr rax, 0x3c
    rax = t25;

    // 0x1804950d6: mov r9, r8
    r9 = v3107;

    // 0x1804950e3: shr r9, cl
    r9 = t26;

    // 0x1804950e6: mov ecx, eax
    rcx = t27;

    // 0x1804950e8: shr r9, cl
    r9 = t28;

    // 0x1804950eb: xor r9, r8
    r9 = t29;

    // 0x1804950ee: imul r9, rsi
    r9 = t30;

    // 0x1804950f2: xor r9, rbx
    r9 = t31;

    // 0x180495106: xor rax, r9
    rax = t32;

    // 0x180495116: or rax, rdi
    rax = t33;

    // 0x180495119: sete sil
    rsi = t34;

    // 0x180495127: mov rdi, r11
    rdi = v3087;

    // 0x18049512a: xor rdi, r9
    rdi = t35;

    // 0x18049512d: imul rdi, r9
    rdi = t36;

    // 0x180495131: mov rax, rdi
    rax = v3225;

    // 0x180495134: shr rax, 0x3c
    rax = t37;

    // 0x180495138: mov r8, rdi
    r8 = v3225;

    // 0x18049513e: shr r8, cl
    r8 = t38;

    // 0x180495141: mov ecx, eax
    rcx = t39;

    // 0x180495143: shr r8, cl
    r8 = t40;

    // 0x180495146: xor r8, rdi
    r8 = t41;

    // 0x180495149: imul r8, r9
    r8 = t42;

    // 0x18049514d: xor r8, rbx
    r8 = t43;

    // 0x180495162: sete cl
    rcx = t44;

    // 0x180495165: and ecx, esi
    rcx = t45;

    // 0x180495178: imul rax, rcx
    rax = t46;

    // 0x180495183: add rax, qword ptr [r12 + 0x50]
    rax = t47;

    // 0x18049519b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1804951b2: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1804951be: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1804951cd: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1804951dc: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1804951eb: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1804951fa: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180495218: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180495245: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18049528b: mov rsi, rcx
    rsi = v3556;

    // 0x1804952a8: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x1804952cc: add rsi, rax
    rsi = v3634;

    // 0x180495333: mov r15, r9
    r15 = v3801;

    // 0x1804953ba: mov r9, qword ptr [rbp - 0x100]
    r9 = v2820;

    // 0x180495466: mov r8, rsi
    r8 = v4336;

    // 0x180495469: xor r8, rdi
    r8 = v4343;

    // 0x180495470: mov rax, r8
    rax = v4354;

    // 0x18049547a: mov r14, r9
    r14 = v4067;

    // 0x180495485: mov rdx, r8
    rdx = v4354;

    // 0x1804954a4: mov r9, rsi
    r9 = v4336;

    // 0x1804954a7: xor r9, r8
    r9 = v4417;

    // 0x1804954ae: mov rax, r9
    rax = v4428;

    // 0x1804954b5: mov rdi, r9
    rdi = v4428;

    // 0x1804954e4: mov r9, rsi
    r9 = v4336;

    // 0x1804954e7: xor r9, rdx
    r9 = v4488;

    // 0x1804954ee: mov rax, r9
    rax = v4499;

    // 0x1804954f5: mov r10, r9
    r10 = v4499;

    // 0x18049552b: xor rsi, r8
    rsi = v4570;

    // 0x180495532: mov rax, rsi
    rax = v4579;

    // 0x180495539: mov r9, rsi
    r9 = v4579;

    // 0x180495599: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4014;

    // 0x1804955ab: mov rdi, r12
    rdi = v3577;

    // 0x1804955ae: mov r8, r12
    r8 = v3577;

    // 0x1804955b5: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v3541;

    // 0x1804955bc: mov r14, r9
    r14 = v4782;

    // 0x1804955ea: mov r10, qword ptr [rbp - 0x30]
    r10 = v3699;

    // 0x1804955ee: mov rax, r10
    rax = v4868;

    // 0x1804956cd: mov r8, rax
    r8 = v5223;

    // 0x1804956e5: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5049;

    // 0x180495702: mov rax, r9
    rax = v4782;

    // 0x180495709: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3699;

    // 0x180495718: mov r10, rdi
    r10 = v4771;

    // 0x18049571f: mov r13, rdi
    r13 = v4771;

    // 0x1804957aa: mov rsi, r11
    rsi = v5567;

    // 0x1804957ad: xor rsi, r14
    rsi = v5574;

    // 0x1804957b4: mov rax, rsi
    rax = v5585;

    // 0x1804957bb: mov r12, rsi
    r12 = v5585;

    // 0x1804957d8: mov r13, r11
    r13 = v5567;

    // 0x1804957db: xor r13, r10
    r13 = v5627;

    // 0x1804957e2: mov rax, r13
    rax = v5638;

    // 0x1804957e9: mov rdi, r13
    rdi = v5638;

    // 0x180495811: mov r13, r11
    r13 = v5567;

    // 0x180495814: xor r13, r10
    r13 = v5700;

    // 0x18049581b: mov rax, r13
    rax = v5711;

    // 0x180495822: mov rdx, r13
    rdx = v5711;

    // 0x180495850: xor r11, rdi
    r11 = v5771;

    // 0x180495857: mov rax, r11
    rax = v5780;

    // 0x18049585e: mov r10, r11
    r10 = v5780;

    // 0x1804958b8: mov rax, qword ptr [rbp - 0x100]
    rax = v2820;

    // 0x1804958f2: mov r13, r9
    r13 = v5542;

    // 0x180495929: mov rax, qword ptr [rbp - 0x50]
    rax = v5028;

    // 0x180495944: mov rdi, rax
    rdi = v6122;

    // 0x18049594b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4717;

    // 0x180495983: mov rdi, r8
    rdi = v6216;

    // 0x180495986: xor rdi, rsi
    rdi = v6223;

    // 0x18049598d: mov rax, rdi
    rax = v6234;

    // 0x180495994: mov rdx, rdi
    rdx = v6234;

    // 0x1804959b7: mov rdi, r8
    rdi = v6216;

    // 0x1804959ba: xor rdi, rsi
    rdi = v6280;

    // 0x1804959c1: mov rax, rdi
    rax = v6291;

    // 0x1804959c8: mov r9, rdi
    r9 = v6291;

    // 0x1804959f7: mov rdi, r8
    rdi = v6216;

    // 0x1804959fa: xor rdi, rdx
    rdi = v6351;

    // 0x180495a01: mov rax, rdi
    rax = v6362;

    // 0x180495a08: mov r11, rdi
    r11 = v6362;

    // 0x180495a3a: xor r8, rdx
    r8 = v6429;

    // 0x180495a41: mov rax, r8
    rax = v6438;

    // 0x180495a48: mov rsi, r8
    rsi = v6438;

    // 0x180495ae4: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3541;

    // 0x180495aeb: mov rax, rsi
    rax = v6718;

    // 0x180495af2: mov r10, qword ptr [rbp - 0x30]
    r10 = v3699;

    // 0x180495af6: mov rcx, r10
    rcx = v6729;

    // 0x180495b04: mov r9, qword ptr [rbp - 0x68]
    r9 = v4771;

    // 0x180495b08: mov rcx, r9
    rcx = v6751;

    // 0x180495b36: mov r8, r10
    r8 = v6729;

    // 0x180495b39: mov r14, r10
    r14 = v6729;

    // 0x180495b47: mov r8, r9
    r8 = v6751;

    // 0x180495b4a: mov r12, r9
    r12 = v6751;

    // 0x180495b5c: mov r10, rsi
    r10 = v6718;

    // 0x180495b71: mov r10, r8
    r10 = v6889;

    // 0x180495b95: mov rdi, rsi
    rdi = v6718;

    // 0x180495b9c: mov r8, r12
    r8 = v6845;

    // 0x180495bed: mov rdx, r14
    rdx = v6823;

    // 0x180495c63: mov rdx, r10
    rdx = v7246;

    // 0x180495c66: xor rdx, rax
    rdx = v7253;

    // 0x180495c6d: mov rax, rdx
    rax = v7264;

    // 0x180495c74: mov r8, rdx
    r8 = v7264;

    // 0x180495c8f: mov rbx, r10
    rbx = v7246;

    // 0x180495c92: xor rbx, rax
    rbx = v7299;

    // 0x180495c99: mov rax, rbx
    rax = v7310;

    // 0x180495ca0: mov r14, rbx
    r14 = v7310;

    // 0x180495cbc: mov r9, r10
    r9 = v7246;

    // 0x180495cbf: xor r9, r15
    r9 = v7350;

    // 0x180495cc6: mov rax, r9
    rax = v7361;

    // 0x180495ccd: mov r13, r9
    r13 = v7361;

    // 0x180495ce9: xor r10, r12
    r10 = v7401;

    // 0x180495cf0: mov rax, r10
    rax = v7410;

    // 0x180495cf7: mov rdi, r10
    rdi = v7410;

    // 0x180495d05: mov r11, qword ptr [rbp - 0x128]
    r11 = v5524;

    // 0x180495da4: mov rax, qword ptr [rbp - 0x50]
    rax = v7051;

    // 0x180495dd2: mov r11, qword ptr [rbp - 0x68]
    r11 = v4771;

    // 0x180495dd6: mov rcx, r11
    rcx = v7717;

    // 0x180495ddd: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v3541;

    // 0x180495de4: mov rax, r9
    rax = v7728;

    // 0x180495dfd: mov r13, qword ptr [rbp - 0x30]
    r13 = v3699;

    // 0x180495e01: mov rdx, r13
    rdx = v7767;

    // 0x180495e2d: mov rdx, r13
    rdx = v7767;

    // 0x180495e3b: mov rdx, r11
    rdx = v7717;

    // 0x180495e48: mov rsi, r9
    rsi = v7728;

    // 0x180495e4b: mov r12, r9
    r12 = v7728;

    // 0x180495e97: mov r9, qword ptr [rbp - 0x68]
    r9 = v4771;

    // 0x180495e9b: mov r13, r9
    r13 = v7987;

    // 0x180495ea2: mov r8, r12
    r8 = v7869;

    // 0x180495f0d: mov rdi, rdx
    rdi = v8194;

    // 0x180495f17: mov r12, qword ptr [rbp - 0x130]
    r12 = v3528;

    // 0x180495f1e: mov rdx, r12
    rdx = v8215;

    // 0x180495f21: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v3541;

    // 0x180495f2d: mov r8, qword ptr [rbp - 0x30]
    r8 = v3699;

    // 0x180495f31: mov rcx, r8
    rcx = v8228;

    // 0x180495f42: mov r9, r8
    r9 = v8228;

    // 0x180495f45: mov r14, r8
    r14 = v8228;

    // 0x180495fa9: mov r9, r8
    r9 = v8396;

    // 0x180495fac: xor r9, rax
    r9 = v8403;

    // 0x180495fb3: mov r11, r9
    r11 = v8414;

    // 0x180495fbe: mov rcx, r9
    rcx = v8414;

    // 0x180495fd2: mov rdi, r8
    rdi = v8396;

    // 0x180495fd5: xor rdi, rcx
    rdi = v8447;

    // 0x180495fdc: mov r15, rdi
    r15 = v8458;

    // 0x180495fe4: mov rcx, rdi
    rcx = v8458;

    // 0x180495ff8: mov rsi, r8
    rsi = v8396;

    // 0x180495ffb: xor rsi, rcx
    rsi = v8489;

    // 0x180496002: mov rdx, rsi
    rdx = v8500;

    // 0x18049600a: mov rcx, rsi
    rcx = v8500;

    // 0x18049601e: xor r8, rcx
    r8 = v8531;

    // 0x180496025: mov r10, r8
    r10 = v8540;

    // 0x18049602d: mov rcx, r8
    rcx = v8540;

    // 0x180496037: mov rax, r12
    rax = v8215;

    // 0x18049603f: mov rcx, r14
    rcx = v8254;

    // 0x180496042: mov r12, qword ptr [rbp - 0x68]
    r12 = v4771;

    // 0x180496059: mov r12, rax
    r12 = v8591;

    // 0x1804960df: mov rcx, r12
    rcx = v8628;

    // 0x180496123: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4771;

    // 0x180496131: mov r9, rsi
    r9 = v8872;

    // 0x18049614a: mov rdi, qword ptr [rbp - 0x198]
    rdi = v6869;

    // 0x180496162: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6999;

    // 0x18049617b: mov r8, qword ptr [rbp - 0x150]
    r8 = v6889;

    // 0x1804961b3: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v7020;

    // 0x18049623c: mov rax, qword ptr [rbp - 0x168]
    rax = v7925;

    // 0x18049624c: mov rcx, qword ptr [rbp - 0x220]
    rcx = v8130;

    // 0x18049625f: mov rsi, rax
    rsi = v9308;

    // 0x180496296: mov r10, r9
    r10 = v9385;

    // 0x180496299: xor r10, rax
    r10 = v9392;

    // 0x1804962a0: mov r8, r10
    r8 = v9403;

    // 0x1804962ab: mov rcx, r10
    rcx = v9403;

    // 0x1804962b2: shr r8, cl
    r8 = v9413;

    // 0x1804962bf: mov rbx, r9
    rbx = v9385;

    // 0x1804962c2: xor rbx, rcx
    rbx = v9436;

    // 0x1804962c9: mov r14, rbx
    r14 = v9447;

    // 0x1804962d1: mov rcx, rbx
    rcx = v9447;

    // 0x1804962e5: mov rdi, r9
    rdi = v9385;

    // 0x1804962e8: xor rdi, rcx
    rdi = v9478;

    // 0x1804962ef: mov rsi, rdi
    rsi = v9489;

    // 0x1804962f7: mov rcx, rdi
    rcx = v9489;

    // 0x18049630b: xor r9, rax
    r9 = v9520;

    // 0x180496312: mov rax, r9
    rax = v9529;

    // 0x18049631a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5524;

    // 0x18049632d: mov r13, rcx
    r13 = v9546;

    // 0x18049633d: mov rcx, r9
    rcx = v9529;

    // 0x1804963f3: mov r15, qword ptr [rbp - 0x30]
    r15 = v3699;

    // 0x1804963f7: mov rax, r15
    rax = v9803;

    // 0x18049641f: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v7698;

    // 0x180496438: mov rax, rdx
    rax = v9893;

    // 0x180496448: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v7020;

    // 0x18049645f: mov r14, qword ptr [rbp - 0x50]
    r14 = v7051;

    // 0x18049649d: mov rax, qword ptr [rbp - 0xf8]
    rax = v8946;

    // 0x1804964a7: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9041;

    // 0x1804964f4: mov rdi, r15
    rdi = v9803;

    // 0x1804964f9: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3528;

    // 0x180496506: mov r13, r15
    r13 = v9803;

    // 0x180496509: mov r10, rcx
    r10 = v10162;

    // 0x18049651f: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v3502;

    // 0x18049652b: mov rdi, rdx
    rdi = v10217;

    // 0x180496578: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3703;

    // 0x1804965b6: mov r11, r9
    r11 = v10435;

    // 0x1804965ee: mov rsi, r14
    rsi = v10366;

    // 0x180496623: mov r15, r10
    r15 = v10175;

    // 0x18049662c: mov rax, qword ptr [rbp - 0x138]
    rax = v4104;

    // 0x180496665: mov r11, r13
    r11 = v10173;

    // 0x1804966b7: mov rdi, rdx
    rdi = v10842;

    // 0x1804966ba: xor rdi, rax
    rdi = v10849;

    // 0x1804966c1: mov r8, rdi
    r8 = v10860;

    // 0x1804966cc: mov rcx, rdi
    rcx = v10860;

    // 0x1804966e0: mov rbx, rdx
    rbx = v10842;

    // 0x1804966e3: xor rbx, rcx
    rbx = v10893;

    // 0x1804966ea: mov r9, rbx
    r9 = v10904;

    // 0x1804966f2: mov rcx, rbx
    rcx = v10904;

    // 0x180496706: mov r10, rdx
    r10 = v10842;

    // 0x180496709: xor r10, rcx
    r10 = v10935;

    // 0x180496710: mov r14, r10
    r14 = v10946;

    // 0x180496718: mov rcx, r10
    rcx = v10946;

    // 0x18049672c: xor rdx, r13
    rdx = v10977;

    // 0x180496733: mov r12, rdx
    r12 = v10986;

    // 0x18049673b: mov rcx, rdx
    rcx = v10986;

    // 0x1804967f4: mov rdi, r15
    rdi = v10636;

    // 0x1804967f7: mov rdx, r15
    rdx = v10636;

    // 0x180496805: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v4872;

    // 0x180496837: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v10618;

    // 0x18049683e: mov rax, qword ptr [rbp - 0x18]
    rax = v4717;

    // 0x180496882: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4932;

    // 0x180496891: mov r10, rdi
    r10 = v11232;

    // 0x1804968ce: mov r8, r10
    r8 = v11459;

    // 0x1804968f7: mov rdi, r12
    rdi = v11470;

    // 0x180496930: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5331;

    // 0x180496956: mov rsi, qword ptr [rbp - 0x160]
    rsi = v11236;

    // 0x1804969c0: mov rbx, r12
    rbx = v11932;

    // 0x1804969c3: xor rbx, rax
    rbx = v11939;

    // 0x1804969ca: mov r11, rbx
    r11 = v11950;

    // 0x1804969d5: mov rcx, rbx
    rcx = v11950;

    // 0x1804969e9: mov r10, r12
    r10 = v11932;

    // 0x1804969ec: xor r10, rcx
    r10 = v11983;

    // 0x1804969f3: mov rdx, r10
    rdx = v11994;

    // 0x1804969fb: mov rcx, r10
    rcx = v11994;

    // 0x180496a0f: mov r9, r12
    r9 = v11932;

    // 0x180496a12: xor r9, rcx
    r9 = v12025;

    // 0x180496a19: mov rsi, r9
    rsi = v12036;

    // 0x180496a21: mov rcx, r9
    rcx = v12036;

    // 0x180496a35: xor r12, r13
    r12 = v12067;

    // 0x180496a3c: mov r8, r12
    r8 = v12076;

    // 0x180496a44: mov rcx, r12
    rcx = v12076;

    // 0x180496a56: mov r15, qword ptr [rbp - 0x30]
    r15 = v3699;

    // 0x180496b09: mov rdi, qword ptr [rbp - 0x198]
    rdi = v9611;

    // 0x180496bc9: mov r15, r10
    r15 = v12615;

    // 0x180496bcc: xor r15, rsi
    r15 = v12622;

    // 0x180496bd3: mov r11, r15
    r11 = v12633;

    // 0x180496bde: mov rcx, r15
    rcx = v12633;

    // 0x180496bf2: mov r14, r10
    r14 = v12615;

    // 0x180496bf5: xor r14, rcx
    r14 = v12666;

    // 0x180496bfc: mov r13, r14
    r13 = v12677;

    // 0x180496c04: mov rcx, r14
    rcx = v12677;

    // 0x180496c0b: shr r13, cl
    r13 = v12685;

    // 0x180496c18: mov r9, r10
    r9 = v12615;

    // 0x180496c1b: xor r9, rcx
    r9 = v12708;

    // 0x180496c22: mov rdx, r9
    rdx = v12719;

    // 0x180496c2a: mov rcx, r9
    rcx = v12719;

    // 0x180496c3e: xor r10, rcx
    r10 = v12750;

    // 0x180496c45: mov r8, r10
    r8 = v12759;

    // 0x180496c89: mov rcx, r10
    rcx = v12759;

    // 0x180496d18: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11334;

    // 0x180496d2e: mov rax, rcx
    rax = v13082;

    // 0x180496d40: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3528;

    // 0x180496d47: mov rcx, rsi
    rcx = v13105;

    // 0x180496d4e: mov r8, qword ptr [rbp - 0x158]
    r8 = v6733;

    // 0x180496d6e: mov rdx, rsi
    rdx = v13105;

    // 0x180496d75: mov rax, qword ptr [rbp - 0x148]
    rax = v7085;

    // 0x180496e22: mov rdx, r9
    rdx = v13399;

    // 0x180496e25: xor rdx, rax
    rdx = v13406;

    // 0x180496e2c: mov r10, rdx
    r10 = v13417;

    // 0x180496e37: mov rcx, rdx
    rcx = v13417;

    // 0x180496e4b: mov r14, r9
    r14 = v13399;

    // 0x180496e4e: xor r14, rcx
    r14 = v13450;

    // 0x180496e55: mov r11, r14
    r11 = v13461;

    // 0x180496e5d: mov rcx, r14
    rcx = v13461;

    // 0x180496e71: mov r12, r9
    r12 = v13399;

    // 0x180496e74: xor r12, r15
    r12 = v13492;

    // 0x180496e7b: mov r13, r12
    r13 = v13503;

    // 0x180496e83: mov rcx, r12
    rcx = v13503;

    // 0x180496e97: xor r9, rbx
    r9 = v13534;

    // 0x180496e9e: mov rsi, r9
    rsi = v13543;

    // 0x180496ea6: mov rcx, r9
    rcx = v13543;

    // 0x180496eb8: mov r8, qword ptr [rbp - 0x30]
    r8 = v12123;

    // 0x180496f89: mov r8, qword ptr [rbp - 0x130]
    r8 = v3528;

    // 0x180496f90: mov rax, r8
    rax = v13866;

    // 0x180496f97: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v7771;

    // 0x180496fcb: mov rcx, r8
    rcx = v13866;

    // 0x180496fce: mov r12, r8
    r12 = v13866;

    // 0x180496fda: mov r14, qword ptr [rbp - 0x110]
    r14 = v7831;

    // 0x18049701e: mov rsi, r12
    rsi = v13949;

    // 0x180497021: mov r13, r12
    r13 = v13949;

    // 0x180497028: mov r12, qword ptr [rbp - 0x48]
    r12 = v7969;

    // 0x180497060: mov rdx, r12
    rdx = v14071;

    // 0x18049708e: mov r8, rdx
    r8 = v14262;

    // 0x18049709d: mov rdx, r13
    rdx = v14062;

    // 0x1804970a4: mov r9, qword ptr [rbp - 0x228]
    r9 = v8256;

    // 0x180497116: mov r8, r14
    r8 = v14444;

    // 0x180497119: xor r8, rax
    r8 = v14451;

    // 0x180497120: mov rsi, r8
    rsi = v14462;

    // 0x18049712b: mov rcx, r8
    rcx = v14462;

    // 0x18049713f: mov rdi, r14
    rdi = v14444;

    // 0x180497142: xor rdi, rcx
    rdi = v14495;

    // 0x180497149: mov r13, rdi
    r13 = v14506;

    // 0x180497151: mov rcx, rdi
    rcx = v14506;

    // 0x180497165: mov rdx, r14
    rdx = v14444;

    // 0x180497168: xor rdx, r15
    rdx = v14537;

    // 0x18049716f: mov r12, rdx
    r12 = v14548;

    // 0x180497177: mov rcx, rdx
    rcx = v14548;

    // 0x18049718b: xor r14, rbx
    r14 = v14579;

    // 0x180497192: mov r11, r14
    r11 = v14588;

    // 0x18049719a: mov rcx, r14
    rcx = v14588;

    // 0x1804971ac: mov r10, qword ptr [rbp - 0x30]
    r10 = v12123;

    // 0x180497259: mov r12, qword ptr [rbp - 0x190]
    r12 = v6825;

    // 0x180497266: mov r8, qword ptr [rbp - 0x130]
    r8 = v3528;

    // 0x18049726d: mov rcx, r8
    rcx = v14863;

    // 0x1804972c0: mov r9, qword ptr [rbp - 0x38]
    r9 = v8852;

    // 0x1804972e4: mov rdi, r12
    rdi = v14876;

    // 0x1804972fe: mov rax, r9
    rax = v14976;

    // 0x180497341: mov rdi, qword ptr [rbp - 0x198]
    rdi = v9611;

    // 0x180497358: mov r15, rdi
    r15 = v15216;

    // 0x18049735d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v14635;

    // 0x180497386: mov rax, qword ptr [rbp - 0x1e0]
    rax = v14016;

    // 0x180497396: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14198;

    // 0x1804973a6: mov rdx, rax
    rdx = v15358;

    // 0x1804973db: mov r12, r11
    r12 = v15441;

    // 0x1804973de: xor r12, rax
    r12 = v15448;

    // 0x1804973e5: mov r8, r12
    r8 = v15459;

    // 0x1804973f0: mov rcx, r12
    rcx = v15459;

    // 0x180497404: mov rbx, r11
    rbx = v15441;

    // 0x180497407: xor rbx, rcx
    rbx = v15492;

    // 0x18049740e: mov r9, rbx
    r9 = v15503;

    // 0x180497416: mov rcx, rbx
    rcx = v15503;

    // 0x18049742a: mov rdi, r11
    rdi = v15441;

    // 0x18049742d: xor rdi, rcx
    rdi = v15534;

    // 0x180497434: mov rdx, rdi
    rdx = v15545;

    // 0x18049743c: mov rcx, rdi
    rcx = v15545;

    // 0x180497450: xor r11, rcx
    r11 = v15576;

    // 0x180497457: mov r10, r11
    r10 = v15585;

    // 0x18049745f: mov rcx, r11
    rcx = v15585;

    // 0x180497474: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3528;

    // 0x18049748c: mov rsi, r15
    rsi = v15247;

    // 0x1804974a0: mov rcx, r15
    rcx = v15247;

    // 0x180497576: mov rax, qword ptr [rbp - 0x140]
    rax = v13590;

    // 0x180497593: mov r10, qword ptr [rbp - 0x200]
    r10 = v13847;

    // 0x1804975af: mov rax, r10
    rax = v16027;

    // 0x1804975d0: mov rax, qword ptr [rbp - 0xf8]
    rax = v8946;

    // 0x1804975d9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9041;

    // 0x180497632: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v13181;

    // 0x180497639: mov rsi, qword ptr [rbp - 0x10]
    rsi = v15616;

    // 0x180497666: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3502;

    // 0x1804976b1: mov rdi, qword ptr [rbp - 0x110]
    rdi = v14932;

    // 0x1804976bd: mov r8, qword ptr [rbp - 0x38]
    r8 = v15105;

    // 0x18049776a: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v3502;

    // 0x180497771: mov rdx, rcx
    rdx = v16697;

    // 0x180497784: mov rdx, rcx
    rdx = v16697;

    // 0x1804977f9: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2820;

    // 0x18049782e: mov rsi, rdx
    rsi = v16969;

    // 0x18049783f: mov r14, qword ptr [rbp - 0x40]
    r14 = v3611;

    // 0x180497843: mov r9, r14
    r9 = v16986;

    // 0x180497846: xor r9, rdi
    r9 = v16984;

    // 0x18049784d: mov rax, r9
    rax = v16997;

    // 0x180497854: mov rdx, r9
    rdx = v16997;

    // 0x180497861: shr rdx, cl
    rdx = v17016;

    // 0x180497871: mov r11, r14
    r11 = v16986;

    // 0x180497874: mov r12, r14
    r12 = v16986;

    // 0x180497877: xor r11, r9
    r11 = v17039;

    // 0x18049787e: mov rax, r11
    rax = v17052;

    // 0x180497885: mov r14, r11
    r14 = v17052;

    // 0x1804978a7: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3424;

    // 0x1804978d1: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3556;

    // 0x180497907: mov r15, r12
    r15 = v17043;

    // 0x18049790a: mov rsi, r12
    rsi = v17043;

    // 0x18049790d: xor r15, r14
    r15 = v17202;

    // 0x180497914: mov rax, r15
    rax = v17215;

    // 0x18049791b: mov r12, r15
    r12 = v17215;

    // 0x180497962: xor rsi, r14
    rsi = v17315;

    // 0x180497969: mov rax, rsi
    rax = v17324;

    // 0x180497970: mov r12, rsi
    r12 = v17324;

    // 0x1804979ca: sub r9, r11
    r9 = v17451;

    // 0x1804979cd: add r9, rdi
    r9 = v17459;

    // 0x1804979d7: add r8, r11
    r8 = v17475;

    // 0x1804979da: mov rdx, qword ptr [rbp - 0x230]
    rdx = v2855;

    // 0x1804979e5: add r8, r9
    r8 = v17483;

    // 0x1804979f2: imul r9, qword ptr [rbp - 0x1d8]
    r9 = t48;

    // 0x180497a04: mov r13, qword ptr [rbp - 0x238]
    r13 = v3385;

    // 0x180497a0b: imul rax, r13
    rax = t49;

    // 0x180497a14: mov r15d, eax
    r15 = t50;

    // 0x180497a17: and r15d, ecx
    r15 = t51;

    // 0x180497a1a: lea esi, [r9 + rax]
    rsi = t52;

    // 0x180497a1e: and esi, ecx
    rsi = t53;

    // 0x180497a20: mov r12, rax
    r12 = v17515;

    // 0x180497a23: shr r12, 0x1c
    r12 = t54;

    // 0x180497a27: mov r11d, r12d
    r11 = t55;

    // 0x180497a2a: and r11d, ecx
    r11 = t56;

    // 0x180497a32: mov r14, r9
    r14 = v17507;

    // 0x180497a35: shr r14, 0x1c
    r14 = t57;

    // 0x180497a3e: seta cl
    rcx = t58;

    // 0x180497a41: add r14d, ecx
    r14 = t59;

    // 0x180497a44: add r12d, r14d
    r12 = t60;

    // 0x180497a47: mov r15d, r12d
    r15 = t60;

    // 0x180497a4a: shl r12, 0x1c
    r12 = t61;

    // 0x180497a4e: or rsi, r12
    rsi = t62;

    // 0x180497a51: shr rax, 0x38
    rax = t63;

    // 0x180497a55: mov r12, r9
    r12 = v17507;

    // 0x180497a58: shr r12, 0x38
    r12 = t64;

    // 0x180497a5c: add r12b, al
    r12 = t65;

    // 0x180497a5f: and r15d, edi
    r15 = t66;

    // 0x180497a65: seta al
    rax = t67;

    // 0x180497a6f: sete r11b
    r11 = t68;

    // 0x180497a73: and cl, r11b
    rcx = t69;

    // 0x180497a7d: mov r14, qword ptr [rbp - 0x178]
    r14 = v3650;

    // 0x180497a96: or cl, al
    rcx = t70;

    // 0x180497a98: add cl, r12b
    rcx = t71;

    // 0x180497a9b: movzx eax, cl
    rax = t72;

    // 0x180497a9e: shl rax, 0x38
    rax = t73;

    // 0x180497aac: and rsi, r12
    rsi = t74;

    // 0x180497aaf: or rsi, rax
    rsi = t75;

    // 0x180497ab9: mov rax, qword ptr [rbp - 0x1b0]
    rax = v16939;

    // 0x180497ac2: mov r14, rdx
    r14 = v17491;

    // 0x180497ac5: mov rdx, r11
    rdx = v17683;

    // 0x180497ac8: sub rdx, rsi
    rdx = t76;

    // 0x180497ace: imul rdx, rax
    rdx = v17764;

    // 0x180497ad9: mov r8, rbx
    r8 = v17441;

    // 0x180497ae8: mov rdx, r10
    rdx = v17696;

    // 0x180497b01: mov r11, r10
    r11 = v17845;

    // 0x180497b08: or rax, r11
    rax = v17801;

    // 0x180497b0b: mov r11, rdx
    r11 = v17808;

    // 0x180497b3a: add rdx, rax
    rdx = v17911;

    // 0x180497b47: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2820;

    // 0x180497b62: mov r15, qword ptr [rbp - 0x38]
    r15 = v17419;

    // 0x180497b6a: add rdx, r8
    rdx = v17791;

    // 0x180497b6d: mov rbx, rdx
    rbx = v17971;

    // 0x180497b7a: mov r10, qword ptr [rbp - 0x2b0]
    r10 = v3011;

    // 0x180497b81: xor r10, rdi
    r10 = t77;

    // 0x180497b84: imul r10, rdi
    r10 = t78;

    // 0x180497b88: mov rax, r10
    rax = v17992;

    // 0x180497b8b: shr rax, 0x3c
    rax = t79;

    // 0x180497b8f: mov rdx, r10
    rdx = v17992;

    // 0x180497b98: shr rdx, cl
    rdx = t80;

    // 0x180497b9b: mov ecx, eax
    rcx = t81;

    // 0x180497b9d: shr rdx, cl
    rdx = t82;

    // 0x180497ba4: add r11, r8
    r11 = v17791;

    // 0x180497ba7: xor rdx, r10
    rdx = t83;

    // 0x180497baa: imul rdx, rdi
    rdx = t84;

    // 0x180497bae: xor rdx, qword ptr [rbp - 0x188]
    rdx = t85;

    // 0x180497bc6: add rax, rdx
    rax = t86;

    // 0x180497bc9: imul rax, qword ptr [rbp - 0x2b8]
    rax = t87;

    // 0x180497be7: sub rdx, rax
    rdx = t88;

    // 0x180497bee: add rdx, rax
    rdx = v18077;

    // 0x180497c15: imul rax, r13
    rax = t89;

    // 0x180497c39: lea r13d, [rax + rcx]
    r13 = t90;

    // 0x180497c3d: and r13d, edi
    r13 = t91;

    // 0x180497c40: mov r10, rax
    r10 = v18166;

    // 0x180497c43: shr r10, 0x1c
    r10 = t92;

    // 0x180497c47: mov r14, rcx
    r14 = v18179;

    // 0x180497c59: seta bl
    rbx = t93;

    // 0x180497c5c: add r10d, ebx
    r10 = t94;

    // 0x180497c5f: add r14d, r10d
    r14 = t94;

    // 0x180497c62: mov r11d, r14d
    r11 = t94;

    // 0x180497c65: shl r14, 0x1c
    r14 = t95;

    // 0x180497c69: or r13, r14
    r13 = t96;

    // 0x180497c70: shr rax, 0x38
    rax = t97;

    // 0x180497c74: add al, cl
    rax = v18289;

    // 0x180497c76: and r11d, edi
    r11 = t98;

    // 0x180497c7c: seta cl
    rcx = t99;

    // 0x180497c86: sete r10b
    r10 = t100;

    // 0x180497c8a: and bl, r10b
    rbx = t101;

    // 0x180497c8d: or bl, cl
    rbx = t102;

    // 0x180497c8f: add bl, al
    rbx = t103;

    // 0x180497c91: movzx eax, bl
    rax = t104;

    // 0x180497c94: shl rax, 0x38
    rax = t105;

    // 0x180497c98: mov rcx, r13
    rcx = v18275;

    // 0x180497c9b: and rcx, r12
    rcx = t106;

    // 0x180497c9e: or rcx, rax
    rcx = t107;

    // 0x180497cab: mov rbx, rcx
    rbx = v18373;

    // 0x180497cae: mov rdi, rcx
    rdi = v18373;

    // 0x180497cb1: xor rbx, r10
    rbx = t108;

    // 0x180497cb4: imul rbx, r10
    rbx = t109;

    // 0x180497cb8: mov rax, rbx
    rax = v18393;

    // 0x180497cbb: shr rax, 0x3c
    rax = t110;

    // 0x180497cc1: mov r13, rsi
    r13 = v17938;

    // 0x180497cca: mov r11, rbx
    r11 = v18393;

    // 0x180497ccf: shr r11, cl
    r11 = t111;

    // 0x180497cd2: mov ecx, eax
    rcx = t112;

    // 0x180497cd4: shr r11, cl
    r11 = t113;

    // 0x180497cd7: xor r11, rbx
    r11 = t114;

    // 0x180497cda: imul r11, r10
    r11 = t115;

    // 0x180497ce8: mov rbx, rdi
    rbx = v18384;

    // 0x180497ceb: xor rbx, r10
    rbx = t116;

    // 0x180497cee: imul rbx, r10
    rbx = t117;

    // 0x180497cf2: mov rax, rbx
    rax = v18468;

    // 0x180497cf5: shr rax, 0x3c
    rax = t118;

    // 0x180497cf9: mov r14, rbx
    r14 = v18468;

    // 0x180497cfe: shr r14, cl
    r14 = t119;

    // 0x180497d01: mov ecx, eax
    rcx = t120;

    // 0x180497d03: shr r14, cl
    r14 = t121;

    // 0x180497d06: xor r14, rbx
    r14 = t122;

    // 0x180497d09: imul r14, r10
    r14 = t123;

    // 0x180497d0d: xor r14, r11
    r14 = t124;

    // 0x180497d10: sub r14, rdx
    r14 = t125;

    // 0x180497d1d: add rdx, r14
    rdx = t126;

    // 0x180497d2a: mov r14, rdi
    r14 = v18384;

    // 0x180497d2d: xor r14, rbx
    r14 = t127;

    // 0x180497d30: imul r14, rbx
    r14 = t128;

    // 0x180497d34: mov rax, r14
    rax = v18549;

    // 0x180497d37: shr rax, 0x3c
    rax = t129;

    // 0x180497d3b: mov r15, r14
    r15 = v18549;

    // 0x180497d43: shr r15, cl
    r15 = t130;

    // 0x180497d46: mov ecx, eax
    rcx = t131;

    // 0x180497d48: shr r15, cl
    r15 = t132;

    // 0x180497d4b: xor r15, r14
    r15 = t133;

    // 0x180497d4e: imul r15, rbx
    r15 = t134;

    // 0x180497d52: xor r15, r11
    r15 = t135;

    // 0x180497d5f: xor rbx, r15
    rbx = t136;

    // 0x180497d73: mov r15, rdi
    r15 = v18384;

    // 0x180497d76: xor r15, r14
    r15 = t137;

    // 0x180497d79: imul r15, r14
    r15 = t138;

    // 0x180497d7d: mov rax, r15
    rax = v18634;

    // 0x180497d80: shr rax, 0x3c
    rax = t139;

    // 0x180497d84: mov r12, r15
    r12 = v18634;

    // 0x180497d89: shr r12, cl
    r12 = t140;

    // 0x180497d8c: mov ecx, eax
    rcx = t141;

    // 0x180497d8e: shr r12, cl
    r12 = t142;

    // 0x180497d91: xor r12, r15
    r12 = t143;

    // 0x180497d94: imul r12, r14
    r12 = t144;

    // 0x180497d98: xor r12, r11
    r12 = t145;

    // 0x180497da5: xor rax, r12
    rax = t146;

    // 0x180497da8: or rax, rbx
    rax = t147;

    // 0x180497dab: sete al
    rax = t148;

    // 0x180497db8: mov r14, rdi
    r14 = v18384;

    // 0x180497dbb: xor r14, rbx
    r14 = t149;

    // 0x180497dbe: imul r14, rbx
    r14 = t150;

    // 0x180497dc2: mov r15, r14
    r15 = v18715;

    // 0x180497dc7: shr r15, cl
    r15 = t151;

    // 0x180497dca: mov rcx, r14
    rcx = v18715;

    // 0x180497dcd: shr rcx, 0x3c
    rcx = t152;

    // 0x180497dd1: shr r15, cl
    r15 = t153;

    // 0x180497dd4: xor r15, r14
    r15 = t154;

    // 0x180497dd7: imul r15, rbx
    r15 = t155;

    // 0x180497ddb: xor r15, r11
    r15 = t156;

    // 0x180497dde: mov r8, qword ptr [rbp - 0x10]
    r8 = v16969;

    // 0x180497de2: and al, r8b
    rax = t157;

    // 0x180497df7: sete cl
    rcx = t158;

    // 0x180497dff: mov rsi, rcx
    rsi = v18789;

    // 0x180497e13: mov r14, r9
    r14 = v17507;

    // 0x180497e16: xor r14, rbx
    r14 = t159;

    // 0x180497e19: imul r14, rbx
    r14 = t160;

    // 0x180497e1d: mov rax, r14
    rax = v18820;

    // 0x180497e20: shr rax, 0x3c
    rax = t161;

    // 0x180497e24: mov r11, r14
    r11 = v18820;

    // 0x180497e2a: shr r11, cl
    r11 = t162;

    // 0x180497e2d: mov ecx, eax
    rcx = t163;

    // 0x180497e2f: shr r11, cl
    r11 = t164;

    // 0x180497e32: xor r11, r14
    r11 = t165;

    // 0x180497e3f: mov r15, r9
    r15 = v17507;

    // 0x180497e42: xor r15, r14
    r15 = t166;

    // 0x180497e45: imul r15, r14
    r15 = t167;

    // 0x180497e49: mov rax, r15
    rax = v18872;

    // 0x180497e4c: shr rax, 0x3c
    rax = t168;

    // 0x180497e50: mov r12, r15
    r12 = v18872;

    // 0x180497e56: shr r12, cl
    r12 = t169;

    // 0x180497e59: mov ecx, eax
    rcx = t170;

    // 0x180497e5b: shr r12, cl
    r12 = t171;

    // 0x180497e5e: imul r11, rbx
    r11 = t172;

    // 0x180497e62: xor r12, r15
    r12 = t173;

    // 0x180497e65: imul r12, r14
    r12 = t174;

    // 0x180497e6d: xor r12, r11
    r12 = t175;

    // 0x180497e7c: xor rbx, r12
    rbx = t176;

    // 0x180497e7f: setne al
    rax = t177;

    // 0x180497e93: mov r15, r9
    r15 = v17507;

    // 0x180497e96: xor r15, r14
    r15 = t178;

    // 0x180497e99: imul r15, r14
    r15 = t179;

    // 0x180497e9d: mov rax, r15
    rax = v18972;

    // 0x180497ea0: shr rax, 0x3c
    rax = t180;

    // 0x180497ea4: mov r12, r15
    r12 = v18972;

    // 0x180497eaa: shr r12, cl
    r12 = t181;

    // 0x180497ead: mov ecx, eax
    rcx = t182;

    // 0x180497eaf: shr r12, cl
    r12 = t183;

    // 0x180497eb2: xor r12, r15
    r12 = t184;

    // 0x180497eb5: imul r12, r14
    r12 = t185;

    // 0x180497eb9: xor r12, r11
    r12 = t186;

    // 0x180497ec8: xor rax, r12
    rax = t187;

    // 0x180497ecb: setne cl
    rcx = t188;

    // 0x180497ed5: or rax, rbx
    rax = t189;

    // 0x180497ed8: sete al
    rax = t190;

    // 0x180497ee5: mov r14, r9
    r14 = v17507;

    // 0x180497ee8: xor r14, rbx
    r14 = t191;

    // 0x180497eeb: imul r14, rbx
    r14 = t192;

    // 0x180497eef: mov r15, r14
    r15 = v19073;

    // 0x180497efc: shr r15, cl
    r15 = t193;

    // 0x180497eff: mov rcx, r14
    rcx = v19073;

    // 0x180497f02: shr rcx, 0x3c
    rcx = t194;

    // 0x180497f06: shr r15, cl
    r15 = t195;

    // 0x180497f09: and al, r8b
    rax = t196;

    // 0x180497f0c: xor r15, r14
    r15 = t197;

    // 0x180497f0f: imul r15, rbx
    r15 = t198;

    // 0x180497f13: xor r15, r11
    r15 = t199;

    // 0x180497f25: setne sil
    rsi = t200;

    // 0x180497f35: sete cl
    rcx = t201;

    // 0x180497f3d: mov r10, rcx
    r10 = v19171;

    // 0x180497f51: xor r9, rbx
    r9 = t202;

    // 0x180497f54: imul r9, rbx
    r9 = t203;

    // 0x180497f58: mov rax, r9
    rax = v19200;

    // 0x180497f5b: shr rax, 0x3c
    rax = t204;

    // 0x180497f5f: mov rsi, r9
    rsi = v19200;

    // 0x180497f64: shr rsi, cl
    rsi = t205;

    // 0x180497f67: mov ecx, eax
    rcx = t206;

    // 0x180497f69: shr rsi, cl
    rsi = t207;

    // 0x180497f6c: xor rsi, r9
    rsi = t208;

    // 0x180497f6f: imul rsi, rbx
    rsi = t209;

    // 0x180497f73: xor rsi, r11
    rsi = t210;

    // 0x180497f7d: mov rax, rsi
    rax = v19245;

    // 0x180497f80: mov r8, qword ptr [rbp - 0x18]
    r8 = v18115;

    // 0x180497f84: sub rax, r8
    rax = t211;

    // 0x180497f87: sub rax, rdx
    rax = v19267;

    // 0x180497f94: add rdi, rax
    rdi = t212;

    // 0x180497fa1: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3611;

    // 0x180497fa5: xor rbx, r11
    rbx = v19293;

    // 0x180497fac: mov rax, rbx
    rax = v19304;

    // 0x180497fb3: mov r9, rbx
    r9 = v19304;

    // 0x180497fb6: mov sil, byte ptr [rbp - 0x20]
    rsi = t213;

    // 0x180497fba: mov ecx, esi
    rcx = t214;

    // 0x180497fd6: mov r15, qword ptr [rbp - 0x230]
    r15 = v2855;

    // 0x180497fe8: add r10, r8
    r10 = v19265;

    // 0x180497ff5: sub rcx, r10
    rcx = t215;

    // 0x18049800a: sub r9, r8
    r9 = t216;

    // 0x18049800d: sub r9, rdx
    r9 = v19432;

    // 0x180498010: sub r9, rdi
    r9 = v19440;

    // 0x180498013: sub r9, rcx
    r9 = v19448;

    // 0x180498020: add rdx, r9
    rdx = t217;

    // 0x18049802d: mov r8, qword ptr [rbp - 0xb8]
    r8 = v17696;

    // 0x180498034: mov rbx, r8
    rbx = v19476;

    // 0x180498037: xor rbx, r11
    rbx = v19474;

    // 0x18049803e: mov rax, rbx
    rax = v19487;

    // 0x180498045: mov r9, rbx
    r9 = v19487;

    // 0x180498048: mov ecx, esi
    rcx = t218;

    // 0x180498063: mov rbx, r8
    rbx = v19476;

    // 0x180498066: xor rbx, r11
    rbx = v19532;

    // 0x18049806d: mov rax, rbx
    rax = v19543;

    // 0x180498074: mov r14, rbx
    r14 = v19543;

    // 0x180498077: mov ecx, esi
    rcx = t219;

    // 0x180498088: mov rax, qword ptr [rbp - 0x38]
    rax = v17419;

    // 0x180498093: mov r13, r15
    r13 = v19364;

    // 0x1804980b9: mov r14, r8
    r14 = v19476;

    // 0x1804980bc: xor r14, r11
    r14 = v19640;

    // 0x1804980c3: mov rax, r14
    rax = v19651;

    // 0x1804980ca: mov r15, r14
    r15 = v19651;

    // 0x1804980cd: mov ecx, esi
    rcx = t220;

    // 0x1804980ff: mov r15, r8
    r15 = v19476;

    // 0x180498102: xor r15, r14
    r15 = v19722;

    // 0x180498109: mov rax, r15
    rax = v19733;

    // 0x180498110: mov r12, r15
    r12 = v19733;

    // 0x180498113: mov ecx, esi
    rcx = t221;

    // 0x180498144: mov r15, rax
    r15 = v19813;

    // 0x180498158: xor r8, r11
    r8 = v19833;

    // 0x18049815f: mov rax, r8
    rax = v19842;

    // 0x180498166: mov r14, r8
    r14 = v19842;

    // 0x180498169: mov ecx, esi
    rcx = t222;

    // 0x18049816b: mov ebx, esi
    rbx = t223;

    // 0x18049817f: sub r14, qword ptr [rbp - 0x18]
    r14 = t224;

    // 0x180498183: sub r14, qword ptr [rbp - 0x48]
    r14 = v19897;

    // 0x180498187: sub r14, rdi
    r14 = v19905;

    // 0x18049818a: mov rax, qword ptr [rbp - 0x10]
    rax = v19417;

    // 0x18049818e: sub r14, rax
    r14 = v19913;

    // 0x180498191: sub r14, rdx
    r14 = v19923;

    // 0x18049819e: add r8, r14
    r8 = t225;

    // 0x1804981a1: add r10, qword ptr [rbp - 0x2c0]
    r10 = t226;

    // 0x1804981a8: add r10, rax
    r10 = v19949;

    // 0x1804981ab: add r10, rdx
    r10 = v19957;

    // 0x1804981bc: mov r11, qword ptr [rbp - 0x40]
    r11 = v3611;

    // 0x1804981c0: mov rsi, r11
    rsi = v19979;

    // 0x1804981c3: xor rsi, rdx
    rsi = v19977;

    // 0x1804981ca: mov rax, rsi
    rax = v19990;

    // 0x1804981d1: mov rdi, rsi
    rdi = v19990;

    // 0x1804981d4: mov r15d, ebx
    r15 = t223;

    // 0x1804981d7: mov ecx, ebx
    rcx = t223;

    // 0x1804981e1: add r10, r8
    r10 = v19965;

    // 0x1804981f7: mov rcx, r11
    rcx = v19979;

    // 0x1804981fa: xor rcx, r9
    rcx = v20051;

    // 0x180498201: mov rax, rcx
    rax = v20062;

    // 0x180498208: mov rdi, rcx
    rdi = v20062;

    // 0x18049820b: mov r8, rcx
    r8 = v20062;

    // 0x18049820e: mov ecx, ebx
    rcx = t223;

    // 0x180498261: mov rdi, rax
    rdi = v20207;

    // 0x180498274: mov rax, qword ptr [rbp - 0x170]
    rax = v4180;

    // 0x180498282: mov rsi, rax
    rsi = v20255;

    // 0x1804982a8: mov rdi, rax
    rdi = v20298;

    // 0x1804982b2: mov rsi, rdi
    rsi = v20318;

    // 0x1804982b5: mov ecx, r15d
    rcx = t223;

    // 0x1804982bb: mov rcx, rdi
    rcx = v20318;

    // 0x1804982cf: mov r9, rax
    r9 = v20298;

    // 0x1804982d9: mov r10, r9
    r10 = v20360;

    // 0x1804982dc: mov ecx, r15d
    rcx = t223;

    // 0x1804982e2: mov rcx, r9
    rcx = v20360;

    // 0x1804982f6: mov rbx, rax
    rbx = v20298;

    // 0x180498300: mov r14, rbx
    r14 = v20402;

    // 0x180498303: mov ecx, r15d
    rcx = t223;

    // 0x180498309: mov rcx, rbx
    rcx = v20402;

    // 0x180498324: mov r12, rax
    r12 = v20442;

    // 0x180498327: mov ecx, r15d
    rcx = t223;

    // 0x18049832d: mov rcx, rax
    rcx = v20442;

    // 0x1804983fe: mov rax, qword ptr [rbp - 0x50]
    rax = v20112;

    // 0x180498408: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4014;

    // 0x18049843c: mov rax, qword ptr [rbp - 0x28]
    rax = v20139;

    // 0x180498451: mov rax, qword ptr [rbp - 0x328]
    rax = v5231;

    // 0x18049848d: mov rsi, r8
    rsi = v20890;

    // 0x180498497: mov r11, rsi
    r11 = v20908;

    // 0x18049849a: mov edx, r15d
    rdx = t223;

    // 0x18049849d: mov ecx, r15d
    rcx = t223;

    // 0x1804984a3: mov rcx, rsi
    rcx = v20908;

    // 0x1804984b7: mov r15, r8
    r15 = v20890;

    // 0x1804984c1: mov rbx, r15
    rbx = v20952;

    // 0x1804984c4: mov ecx, edx
    rcx = t223;

    // 0x1804984c9: mov rcx, r15
    rcx = v20952;

    // 0x1804984dd: mov r12, r8
    r12 = v20890;

    // 0x1804984e7: mov r13, r12
    r13 = v20994;

    // 0x1804984ea: mov ecx, edx
    rcx = t223;

    // 0x1804984ef: mov rcx, r12
    rcx = v20994;

    // 0x18049850a: mov rax, r8
    rax = v21034;

    // 0x18049850d: mov ecx, edx
    rcx = t223;

    // 0x180498512: mov rcx, r8
    rcx = v21034;

    // 0x180498524: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5542;

    // 0x1804985c0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v20715;

    // 0x1804985d8: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5289;

    // 0x1804985e1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v20207;

    // 0x1804985f8: mov rbx, qword ptr [rbp - 0x28]
    rbx = v20139;

    // 0x180498653: mov r9, r15
    r9 = v21483;

    // 0x18049865d: mov r13, r9
    r13 = v21501;

    // 0x180498668: mov rcx, r9
    rcx = v21501;

    // 0x18049867c: mov r8, r15
    r8 = v21483;

    // 0x180498686: mov rdx, r8
    rdx = v21545;

    // 0x18049868e: mov rcx, r8
    rcx = v21545;

    // 0x1804986a2: mov rdi, r15
    rdi = v21483;

    // 0x1804986ac: mov rsi, rdi
    rsi = v21587;

    // 0x1804986b4: mov rcx, rdi
    rcx = v21587;

    // 0x1804986cf: mov r10, r15
    r10 = v21627;

    // 0x1804986d7: mov rcx, r15
    rcx = v21627;

    // 0x1804987c6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v20112;

    // 0x18049880f: mov rax, qword ptr [rbp - 0x28]
    rax = v20139;

    // 0x18049881f: mov rax, qword ptr [rbp - 0x320]
    rax = v7148;

    // 0x180498834: mov rcx, rax
    rcx = v22079;

    // 0x180498859: mov rdi, rax
    rdi = v22124;

    // 0x180498863: mov rsi, rdi
    rsi = v22142;

    // 0x180498870: mov rcx, rdi
    rcx = v22142;

    // 0x180498884: mov r9, rax
    r9 = v22124;

    // 0x18049888a: imul r9, rcx
    r9 = 0x5207352947ca7b12;

    // 0x18049888e: mov r11, r9
    r11 = v22186;

    // 0x180498897: mov rcx, r9
    rcx = v22186;

    // 0x1804988a1: movabs r10, 0x4b198a25a49272af
    r10 = 0x4b198a25a49272af;

    // 0x1804988ab: mov rbx, rax
    rbx = v22124;

    // 0x1804988b1: imul rbx, r10
    rbx = 0x30b68928fad34886;

    // 0x1804988b5: mov r14, rbx
    r14 = v22228;

    // 0x1804988be: mov rcx, rbx
    rcx = v22228;

    // 0x1804988c8: movabs r15, 0x268c4dd91c992e75
    r15 = 0x268c4dd91c992e75;

    // 0x1804988d9: mov r12, rax
    r12 = v22268;

    // 0x1804988e2: mov rcx, rax
    rcx = v22268;

    // 0x1804988f2: mov r8, qword ptr [rbp - 0x240]
    r8 = v7445;

    // 0x1804988fc: xor cl, byte ptr [rbp - 0x10]
    rcx = 0x1;

    // 0x180498918: imul rsi, rdx
    rsi = 0x21250c47b2fb1860;

    // 0x18049892d: xor r11, rsi
    r11 = 0xe9245f9d54def42e;

    // 0x180498944: xor r14, rsi
    r14 = 0x71932ce058a6cdf5;

    // 0x180498954: or rdi, rdx
    rdi = 0x7bc7fe197ff9afff;

    // 0x18049895e: xor r12, rsi
    r12 = 0xc714f9ece2463341;

    // 0x18049896e: or rax, rdi
    rax = 0xfbc7fe7dfffdafff;

    // 0x180498971: not r13b
    r13 = 0xff;

    // 0x180498977: and dl, r13b
    rdx = 0x6306c01972e9af01;

    // 0x180498980: xor r8b, dl
    r8 = 0x0;

    // 0x18040a044: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x18040a049;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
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
    *(uint8_t*)0x7fff001fee7f = t234;
    *(uint8_t*)0x7fff001fee7e = t235;
    *(uint8_t*)0x7fff001fee7d = t236;
    *(uint8_t*)0x7fff001fee7c = t237;
    *(uint8_t*)0x7fff001fee7b = t238;
    *(uint8_t*)0x7fff001fee7a = t239;
    *(uint8_t*)0x7fff001fee79 = t240;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001feebf = t248;
    *(uint8_t*)0x7fff001feebe = t249;
    *(uint8_t*)0x7fff001feebd = t250;
    *(uint8_t*)0x7fff001feebc = t251;
    *(uint8_t*)0x7fff001feebb = t252;
    *(uint8_t*)0x7fff001feeba = t253;
    *(uint8_t*)0x7fff001feeb9 = t254;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t255;
    *(uint8_t*)0x7fff001feec6 = t256;
    *(uint8_t*)0x7fff001feec5 = t257;
    *(uint8_t*)0x7fff001feec4 = t258;
    *(uint8_t*)0x7fff001feec3 = t259;
    *(uint8_t*)0x7fff001feec2 = t260;
    *(uint8_t*)0x7fff001feec1 = t261;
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
    *(uint8_t*)0x7fff001feee7 = t262;
    *(uint8_t*)0x7fff001feee6 = t263;
    *(uint8_t*)0x7fff001feee5 = t264;
    *(uint8_t*)0x7fff001feee4 = t265;
    *(uint8_t*)0x7fff001feee3 = t266;
    *(uint8_t*)0x7fff001feee2 = t267;
    *(uint8_t*)0x7fff001feee1 = t268;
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
    *(uint8_t*)0x7fff001feeff = t269;
    *(uint8_t*)0x7fff001feefe = t270;
    *(uint8_t*)0x7fff001feefd = t271;
    *(uint8_t*)0x7fff001feefc = t272;
    *(uint8_t*)0x7fff001feefb = t273;
    *(uint8_t*)0x7fff001feefa = t274;
    *(uint8_t*)0x7fff001feef9 = t275;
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
    *(uint8_t*)0x7fff001fef0f = t276;
    *(uint8_t*)0x7fff001fef0e = t277;
    *(uint8_t*)0x7fff001fef0d = t278;
    *(uint8_t*)0x7fff001fef0c = t279;
    *(uint8_t*)0x7fff001fef0b = t280;
    *(uint8_t*)0x7fff001fef0a = t281;
    *(uint8_t*)0x7fff001fef09 = t282;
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
    *(uint8_t*)0x7fff001fef37 = t283;
    *(uint8_t*)0x7fff001fef36 = t284;
    *(uint8_t*)0x7fff001fef35 = t285;
    *(uint8_t*)0x7fff001fef34 = t286;
    *(uint8_t*)0x7fff001fef33 = t287;
    *(uint8_t*)0x7fff001fef32 = t288;
    *(uint8_t*)0x7fff001fef31 = t289;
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
    *(uint8_t*)0x7fff001fef67 = t290;
    *(uint8_t*)0x7fff001fef66 = t291;
    *(uint8_t*)0x7fff001fef65 = t292;
    *(uint8_t*)0x7fff001fef64 = t293;
    *(uint8_t*)0x7fff001fef63 = t294;
    *(uint8_t*)0x7fff001fef62 = t295;
    *(uint8_t*)0x7fff001fef61 = t296;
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
    *(uint8_t*)0x7fff001fef7f = t297;
    *(uint8_t*)0x7fff001fef7e = t298;
    *(uint8_t*)0x7fff001fef7d = t299;
    *(uint8_t*)0x7fff001fef7c = t300;
    *(uint8_t*)0x7fff001fef7b = t301;
    *(uint8_t*)0x7fff001fef7a = t302;
    *(uint8_t*)0x7fff001fef79 = t303;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t304;
    *(uint8_t*)0x7fff001fefbe = t305;
    *(uint8_t*)0x7fff001fefbd = t306;
    *(uint8_t*)0x7fff001fefbc = t307;
    *(uint8_t*)0x7fff001fefbb = t308;
    *(uint8_t*)0x7fff001fefba = t309;
    *(uint8_t*)0x7fff001fefb9 = t310;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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

    // 0x18040a053: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180026e6f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x91;
    *(uint8_t*)0x7fff001fee46 = 0xef;
    *(uint8_t*)0x7fff001fee45 = 0x68;
    *(uint8_t*)0x7fff001fee44 = 0xad;
    *(uint8_t*)0x7fff001fee43 = 0x93;
    *(uint8_t*)0x7fff001fee42 = 0x55;
    *(uint8_t*)0x7fff001fee41 = 0xe5;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180026e80: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x21;
    *(uint8_t*)0x7fff001fefde = 0xfd;
    *(uint8_t*)0x7fff001fefdd = 0xcf;
    *(uint8_t*)0x7fff001fefdc = 0xdd;
    *(uint8_t*)0x7fff001fefdb = 0x22;
    *(uint8_t*)0x7fff001fefda = 0x87;
    *(uint8_t*)0x7fff001fefd9 = 0x8c;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180494f81: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180494f91: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t311;
    *(uint8_t*)0x7fff001fec5e = t312;
    *(uint8_t*)0x7fff001fec5d = t313;
    *(uint8_t*)0x7fff001fec5c = t314;
    *(uint8_t*)0x7fff001fec5b = t315;
    *(uint8_t*)0x7fff001fec5a = t316;
    *(uint8_t*)0x7fff001fec59 = t317;
    *(uint64_t*)0x7fff001fec58 = v2792;

    // 0x180494fa8: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v2807;

    // 0x180494fc1: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb5e0869ab8665421;

    // 0x180494fc4: setb byte ptr [rbp - 0x74]
    *(uint8_t*)0x7fff001fedbc = 0x1;

    // 0x180494fd4: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb5e0869ab8665422;

    // 0x180495029: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x21;
    *(uint8_t*)0x7fff001fed36 = 0xfd;
    *(uint8_t*)0x7fff001fed35 = 0xcf;
    *(uint8_t*)0x7fff001fed34 = 0xdd;
    *(uint8_t*)0x7fff001fed33 = 0x22;
    *(uint8_t*)0x7fff001fed32 = 0x87;
    *(uint8_t*)0x7fff001fed31 = 0x8c;
    *(uint64_t*)0x7fff001fed30 = v2820;

    // 0x18049505c: mov ecx, eax
    *(bytes<0>*)<sym> = t318;

    // 0x180495092: mov ecx, eax
    *(bytes<0>*)<sym> = t319;

    // 0x1804950c1: mov qword ptr [rbp - 0x2b0], r9
    *(uint8_t*)0x7fff001feb87 = t320;
    *(uint8_t*)0x7fff001feb86 = t321;
    *(uint8_t*)0x7fff001feb85 = t322;
    *(uint8_t*)0x7fff001feb84 = t323;
    *(uint8_t*)0x7fff001feb83 = t324;
    *(uint8_t*)0x7fff001feb82 = t325;
    *(uint8_t*)0x7fff001feb81 = t326;
    *(uint64_t*)0x7fff001feb80 = v3011;

    // 0x1804950e6: mov ecx, eax
    *(bytes<0>*)<sym> = t327;

    // 0x1804950f5: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = t328;
    *(uint8_t*)0x7fff001fecae = t329;
    *(uint8_t*)0x7fff001fecad = t330;
    *(uint8_t*)0x7fff001fecac = t331;
    *(uint8_t*)0x7fff001fecab = t332;
    *(uint8_t*)0x7fff001fecaa = t333;
    *(uint8_t*)0x7fff001feca9 = t334;
    *(uint64_t*)0x7fff001feca8 = v3072;

    // 0x18049510d: mov qword ptr [rbp - 0x230], r13
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v2855;

    // 0x180495141: mov ecx, eax
    *(bytes<0>*)<sym> = t335;

    // 0x18049515a: cmp r8, rax
    *(bytes<0>*)<sym> = t336;

    // 0x180495165: and ecx, esi
    *(bytes<0>*)<sym> = t337;

    // 0x180495167: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = t338;
    *(uint8_t*)0x7fff001feb7e = t339;
    *(uint8_t*)0x7fff001feb7d = t340;
    *(uint8_t*)0x7fff001feb7c = t341;
    *(uint8_t*)0x7fff001feb7b = t342;
    *(uint8_t*)0x7fff001feb7a = t343;
    *(uint8_t*)0x7fff001feb79 = t344;
    *(uint64_t*)0x7fff001feb78 = v3292;

    // 0x18049517c: mov qword ptr [rbp - 0x338], r12
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x7f;
    *(uint8_t*)0x7fff001feafc = 0xff;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x1f;
    *(uint8_t*)0x7fff001feaf9 = 0xee;
    *(uint64_t*)0x7fff001feaf8 = v2673;

    // 0x180495188: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = t345;
    *(uint8_t*)0x7fff001fead6 = t346;
    *(uint8_t*)0x7fff001fead5 = t347;
    *(uint8_t*)0x7fff001fead4 = t348;
    *(uint8_t*)0x7fff001fead3 = t349;
    *(uint8_t*)0x7fff001fead2 = t350;
    *(uint8_t*)0x7fff001fead1 = t351;
    *(uint64_t*)0x7fff001fead0 = v3327;

    // 0x180495194: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3346;

    // 0x18049519f: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x91;
    *(uint8_t*)0x7fff001feb76 = 0xef;
    *(uint8_t*)0x7fff001feb75 = 0x68;
    *(uint8_t*)0x7fff001feb74 = 0xad;
    *(uint8_t*)0x7fff001feb73 = 0x93;
    *(uint8_t*)0x7fff001feb72 = 0x55;
    *(uint8_t*)0x7fff001feb71 = 0xe5;
    *(uint64_t*)0x7fff001feb70 = v3359;

    // 0x1804951ab: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3372;

    // 0x1804951b7: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = t352;
    *(uint8_t*)0x7fff001febfe = t353;
    *(uint8_t*)0x7fff001febfd = t354;
    *(uint8_t*)0x7fff001febfc = t355;
    *(uint8_t*)0x7fff001febfb = t356;
    *(uint8_t*)0x7fff001febfa = t357;
    *(uint8_t*)0x7fff001febf9 = t358;
    *(uint64_t*)0x7fff001febf8 = v3385;

    // 0x1804951c6: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = t359;
    *(uint8_t*)0x7fff001feb96 = t360;
    *(uint8_t*)0x7fff001feb95 = t361;
    *(uint8_t*)0x7fff001feb94 = t362;
    *(uint8_t*)0x7fff001feb93 = t363;
    *(uint8_t*)0x7fff001feb92 = t364;
    *(uint8_t*)0x7fff001feb91 = t365;
    *(uint64_t*)0x7fff001feb90 = v3398;

    // 0x1804951d5: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = t366;
    *(uint8_t*)0x7fff001feaf6 = t367;
    *(uint8_t*)0x7fff001feaf5 = t368;
    *(uint8_t*)0x7fff001feaf4 = t369;
    *(uint8_t*)0x7fff001feaf3 = t370;
    *(uint8_t*)0x7fff001feaf2 = t371;
    *(uint8_t*)0x7fff001feaf1 = t372;
    *(uint64_t*)0x7fff001feaf0 = v3411;

    // 0x1804951e4: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x7f;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1f;
    *(uint8_t*)0x7fff001fec69 = 0xf0;
    *(uint64_t*)0x7fff001fec68 = v3424;

    // 0x1804951f3: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = t373;
    *(uint8_t*)0x7fff001feb8e = t374;
    *(uint8_t*)0x7fff001feb8d = t375;
    *(uint8_t*)0x7fff001feb8c = t376;
    *(uint8_t*)0x7fff001feb8b = t377;
    *(uint8_t*)0x7fff001feb8a = t378;
    *(uint8_t*)0x7fff001feb89 = t379;
    *(uint64_t*)0x7fff001feb88 = v3437;

    // 0x180495202: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = t380;
    *(uint8_t*)0x7fff001feaee = t381;
    *(uint8_t*)0x7fff001feaed = t382;
    *(uint8_t*)0x7fff001feaec = t383;
    *(uint8_t*)0x7fff001feaeb = t384;
    *(uint8_t*)0x7fff001feaea = t385;
    *(uint8_t*)0x7fff001feae9 = t386;
    *(uint64_t*)0x7fff001feae8 = v3450;

    // 0x180495211: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x60;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x4;
    *(uint64_t*)0x7fff001feae0 = v3463;

    // 0x180495220: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = t387;
    *(uint8_t*)0x7fff001feb9e = t388;
    *(uint8_t*)0x7fff001feb9d = t389;
    *(uint8_t*)0x7fff001feb9c = t390;
    *(uint8_t*)0x7fff001feb9b = t391;
    *(uint8_t*)0x7fff001feb9a = t392;
    *(uint8_t*)0x7fff001feb99 = t393;
    *(uint64_t*)0x7fff001feb98 = v3476;

    // 0x18049522f: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v3489;

    // 0x18049523e: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3502;

    // 0x18049524d: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = t394;
    *(uint8_t*)0x7fff001feade = t395;
    *(uint8_t*)0x7fff001feadd = t396;
    *(uint8_t*)0x7fff001feadc = t397;
    *(uint8_t*)0x7fff001feadb = t398;
    *(uint8_t*)0x7fff001feada = t399;
    *(uint8_t*)0x7fff001fead9 = t400;
    *(uint64_t*)0x7fff001fead8 = v3515;

    // 0x18049525c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3528;

    // 0x18049528e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xb4;
    *(uint8_t*)0x7fff001fed5e = 0x93;
    *(uint8_t*)0x7fff001fed5d = 0xd;
    *(uint8_t*)0x7fff001fed5c = 0xa1;
    *(uint8_t*)0x7fff001fed5b = 0x52;
    *(uint8_t*)0x7fff001fed5a = 0x9e;
    *(uint8_t*)0x7fff001fed59 = 0x26;
    *(uint64_t*)0x7fff001fed58 = v3556;

    // 0x1804952c2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3611;

    // 0x1804952d3: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v3650;

    // 0x1804952fa: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v3703;

    // 0x18049530e: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495318: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495341: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3699;

    // 0x180495348: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180495361: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049536a: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495378: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495382: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804953a0: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4014;

    // 0x1804953d9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4104;

    // 0x1804953f2: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804953fd: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3541;

    // 0x180495406: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4180;

    // 0x18049541d: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495422: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495428: mov dword ptr [rbp - 0xac], esi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1804954fb: mov byte ptr [rbp - 0x20], r11b
    *(uint8_t*)0x7fff001fee10 = 0xd6;

    // 0x180495592: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4717;

    // 0x1804955d3: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1804955e0: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1804955f5: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v4872;

    // 0x18049561c: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4932;

    // 0x18049563f: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495646: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495659: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5028;

    // 0x180495666: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v5049;

    // 0x18049568f: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495699: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804956a7: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804956b6: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804956f3: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5289;

    // 0x180495711: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v5331;

    // 0x18049571b: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4771;

    // 0x180495737: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049573d: mov qword ptr [rbp - 0x328], r8
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v5231;

    // 0x18049574e: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049575e: cmp cx, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x180495765: mov dword ptr [rbp - 0x284], ecx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x180495784: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v5524;

    // 0x1804958f5: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5542;

    // 0x180495903: mov byte ptr [rbp - 0x71], bl
    *(uint8_t*)0x7fff001fedbf = 0x0;

    // 0x180495924: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495952: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x22;
    *(uint8_t*)0x7fff001fedd2 = 0x87;
    *(uint8_t*)0x7fff001fedd1 = 0x8c;
    *(uint32_t*)0x7fff001fedd0 = 0x22878c06;

    // 0x180495a76: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x180495a88: mov byte ptr [rbp - 0x72], cl
    *(uint8_t*)0x7fff001fedbe = 0xf2;

    // 0x180495afd: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6733;

    // 0x180495b17: mov dword ptr [rbp - 0x288], edi
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x180495b28: mov qword ptr [rbp - 0x330], r8
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v6791;

    // 0x180495b32: mov byte ptr [rbp - 0x73], dil
    *(uint8_t*)0x7fff001fedbd = 0x0;

    // 0x180495b40: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6825;

    // 0x180495b63: mov qword ptr [rbp - 0x198], r10
    *(uint64_t*)0x7fff001fec98 = v6869;

    // 0x180495b74: mov qword ptr [rbp - 0x150], r8
    *(uint64_t*)0x7fff001fece0 = v6889;

    // 0x180495b7b: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495b8a: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495bb9: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v6999;

    // 0x180495bcb: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v7020;

    // 0x180495be1: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7051;

    // 0x180495bf4: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v7085;

    // 0x180495c0d: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495c19: mov qword ptr [rbp - 0x320], r8
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v7148;

    // 0x180495c30: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495c37: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495c3d: mov dword ptr [rbp - 0x280], eax
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x180495d91: mov qword ptr [rbp - 0x240], r11
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v7445;

    // 0x180495db3: mov byte ptr [rbp - 0x6c], cl
    *(uint8_t*)0x7fff001fedc4 = 0x0;

    // 0x180495dcb: mov qword ptr [rbp - 0x1b8], rsi
    *(uint64_t*)0x7fff001fec78 = v7698;

    // 0x180495df7: mov dword ptr [rbp - 0x108], esi
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180495e08: mov qword ptr [rbp - 0x1b0], rdx
    *(uint64_t*)0x7fff001fec80 = v7771;

    // 0x180495e34: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v7831;

    // 0x180495e59: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495e60: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495e72: mov qword ptr [rbp - 0x168], r9
    *(uint64_t*)0x7fff001fecc8 = v7925;

    // 0x180495e93: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v7969;

    // 0x180495eaf: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495eb9: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495ec7: cmp r15b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495ed2: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495ee9: mov qword ptr [rbp - 0x220], r13
    *(uint64_t*)0x7fff001fec10 = v8130;

    // 0x180495efd: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8165;

    // 0x180495f10: mov qword ptr [rbp - 0x318], rdx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v8194;

    // 0x180495f4c: mov qword ptr [rbp - 0x228], r9
    *(uint64_t*)0x7fff001fec08 = v8256;

    // 0x180495f63: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495f6d: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495f7d: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180495f82: mov dword ptr [rbp - 0x27c], eax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint32_t*)0x7fff001febb4 = 0x0;

    // 0x180496109: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8628;

    // 0x180496113: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18049611f: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v8852;

    // 0x18049613e: cmp byte ptr [rbp - 1], r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180496154: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049616d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8946;

    // 0x180496174: cmp sil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049618f: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804961a9: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9041;

    // 0x1804961da: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9078;

    // 0x180496236: cmp dx, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x18049632a: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xf2;

    // 0x180496330: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9546;

    // 0x18049634e: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9611;

    // 0x1804963fe: mov qword ptr [rbp - 0x208], rax
    *(uint64_t*)0x7fff001fec28 = v9807;

    // 0x180496534: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v10238;

    // 0x18049654b: mov dword ptr [rbp - 0x218], ebx
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x180496553: mov dword ptr [rbp - 0x210], esi
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x18049655c: mov dword ptr [rbp - 0x118], r9d
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x180496568: mov dword ptr [rbp - 0xf0], edx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180496592: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049659b: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804965d4: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804965dd: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804965e8: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804965f7: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049661c: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10618;

    // 0x18049665b: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049666d: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10731;

    // 0x180496681: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180496688: cmp cx, di
    *(bytes<0>*)<sym> = 0x101;

    // 0x18049668b: mov dword ptr [rbp - 0x274], edi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x180496695: mov dword ptr [rbp - 0x278], eax
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x1804967eb: mov dword ptr [rbp - 0x270], r11d
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x1804967fe: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v11236;

    // 0x18049681d: mov dword ptr [rbp - 0x104], esi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180496834: mov byte ptr [rbp - 0x70], bl
    *(uint8_t*)0x7fff001fedc0 = 0x0;

    // 0x180496849: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11334;

    // 0x18049685e: mov dword ptr [rbp - 0x140], ecx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x18049689e: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804968a4: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804968de: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804968e6: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804968f1: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180496900: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180496918: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x180496925: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11717;

    // 0x180496965: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180496972: mov qword ptr [rbp - 0x310], rdx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v11821;

    // 0x180496986: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049698d: cmp ax, si
    *(bytes<0>*)<sym> = 0x101;

    // 0x180496990: mov dword ptr [rbp - 0x268], esi
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x18049699a: mov dword ptr [rbp - 0x26c], eax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x180496a61: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v12123;

    // 0x180496b25: mov qword ptr [rbp - 0x1a0], r15
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v12141;

    // 0x180496b4a: mov byte ptr [rbp - 0x6e], bl
    *(uint8_t*)0x7fff001fedc2 = 0x0;

    // 0x180496b5d: mov dword ptr [rbp - 0xb8], r9d
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180496b74: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180496c56: mov dword ptr [rbp - 0x138], eax
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x180496c60: mov byte ptr [rbp - 0x6f], cl
    *(uint8_t*)0x7fff001fedc1 = 0xf2;

    // 0x180496d88: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v13181;

    // 0x180496dca: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180496dd7: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v13301;

    // 0x180496dee: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180496df5: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180496dfc: mov dword ptr [rbp - 0x264], eax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x180496f41: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v13590;

    // 0x180496f82: mov qword ptr [rbp - 0x200], rsi
    *(uint64_t*)0x7fff001fec30 = v13847;

    // 0x180496fac: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180496fe8: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180496fef: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180497001: mov qword ptr [rbp - 0x1e0], r11
    *(uint64_t*)0x7fff001fec50 = v14016;

    // 0x180497032: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049703b: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180497049: cmp r10b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180497053: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049706b: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v14198;

    // 0x18049707b: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14233;

    // 0x1804970ba: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804970c0: mov qword ptr [rbp - 0x300], r8
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v14270;

    // 0x1804970d1: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804970e3: cmp ax, cx
    *(bytes<0>*)<sym> = 0x101;

    // 0x1804970e6: mov dword ptr [rbp - 0x25c], ecx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x1804970f0: mov dword ptr [rbp - 0x260], eax
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x180497236: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14635;

    // 0x180497281: cmp byte ptr [rbp - 0x98], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049728f: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804972a4: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v14932;

    // 0x1804972ca: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804972d3: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804972de: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804972ed: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180497309: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v15105;

    // 0x18049731e: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v15138;

    // 0x180497381: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180497470: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v15616;

    // 0x180497485: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v15638;

    // 0x1804975e7: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v16108;

    // 0x180497690: cmp word ptr [rbp - 0x218], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049769e: cmp word ptr [rbp - 0x118], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049778b: cmp word ptr [rbp - 0x10], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049779c: test ecx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804977ac: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804977ba: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049780f: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xb905c12dc3e82a03;

    // 0x180497815: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v16939;

    // 0x180497828: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xb905c12dc3e82a04;

    // 0x180497831: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v16969;

    // 0x1804978cd: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v17130;

    // 0x1804978ed: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0xdf;
    *(uint8_t*)0x7fff001fec56 = 0x47;
    *(uint8_t*)0x7fff001fec55 = 0x44;
    *(uint8_t*)0x7fff001fec54 = 0xc2;
    *(uint8_t*)0x7fff001fec53 = 0xb4;
    *(uint8_t*)0x7fff001fec52 = 0xb1;
    *(uint8_t*)0x7fff001fec51 = 0xf7;
    *(uint64_t*)0x7fff001fec50 = v17175;

    // 0x1804978f7: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x180497932: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v17085;

    // 0x180497945: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x23;
    *(uint8_t*)0x7fff001feb3e = 0xeb;
    *(uint8_t*)0x7fff001feb3d = 0x63;
    *(uint8_t*)0x7fff001feb3c = 0xc9;
    *(uint8_t*)0x7fff001feb3b = 0xb5;
    *(uint8_t*)0x7fff001feb3a = 0xa4;
    *(uint8_t*)0x7fff001feb39 = 0x41;
    *(uint64_t*)0x7fff001feb38 = v17286;

    // 0x180497952: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x18049799d: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0xe8;
    *(uint8_t*)0x7fff001feb4e = 0x96;
    *(uint8_t*)0x7fff001feb4d = 0xdb;
    *(uint8_t*)0x7fff001feb4c = 0x49;
    *(uint8_t*)0x7fff001feb4b = 0xe4;
    *(uint8_t*)0x7fff001feb4a = 0xa5;
    *(uint8_t*)0x7fff001feb49 = 0xac;
    *(uint64_t*)0x7fff001feb48 = v17386;

    // 0x1804979ac: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v17406;

    // 0x1804979b5: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v17419;

    // 0x180497a14: mov r15d, eax
    *(bytes<0>*)<sym> = t401;

    // 0x180497a17: and r15d, ecx
    *(bytes<0>*)<sym> = t402;

    // 0x180497a1a: lea esi, [r9 + rax]
    *(bytes<0>*)<sym> = t403;

    // 0x180497a1e: and esi, ecx
    *(bytes<0>*)<sym> = t404;

    // 0x180497a27: mov r11d, r12d
    *(bytes<0>*)<sym> = t405;

    // 0x180497a2a: and r11d, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x180497a3b: cmp r15d, esi
    *(bytes<0>*)<sym> = t407;

    // 0x180497a41: add r14d, ecx
    *(bytes<0>*)<sym> = t408;

    // 0x180497a44: add r12d, r14d
    *(bytes<0>*)<sym> = t409;

    // 0x180497a5f: and r15d, edi
    *(bytes<0>*)<sym> = t410;

    // 0x180497a62: cmp r11d, r15d
    *(bytes<0>*)<sym> = t411;

    // 0x180497a68: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = t412;

    // 0x180497a84: mov dword ptr [r14 + r11], r10d
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint8_t*)0x7fff001feb60 = 0x0;
    *(uint32_t*)0x7fff001feb60 = 0x0;

    // 0x180497a9b: movzx eax, cl
    *(bytes<0>*)<sym> = t413;
    *(bytes<0>*)<sym> = t414;

    // 0x180497ab2: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t415;
    *(uint8_t*)0x7fff001fec46 = t416;
    *(uint8_t*)0x7fff001fec45 = t417;
    *(uint8_t*)0x7fff001fec44 = t418;
    *(uint8_t*)0x7fff001fec43 = t419;
    *(uint8_t*)0x7fff001fec42 = t420;
    *(uint8_t*)0x7fff001fec41 = t421;
    *(uint64_t*)0x7fff001fec40 = v17733;

    // 0x180497ad2: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t422;
    *(uint8_t*)0x7fff001fec4e = t423;
    *(uint8_t*)0x7fff001fec4d = t424;
    *(uint8_t*)0x7fff001fec4c = t425;
    *(uint8_t*)0x7fff001fec4b = t426;
    *(uint8_t*)0x7fff001fec4a = t427;
    *(uint8_t*)0x7fff001fec49 = t428;
    *(uint64_t*)0x7fff001fec48 = v17774;

    // 0x180497aeb: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v17696;

    // 0x180497af8: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180497b12: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180497b9b: mov ecx, eax
    *(bytes<0>*)<sym> = t429;

    // 0x180497bb5: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t430;
    *(uint8_t*)0x7fff001fecce = t431;
    *(uint8_t*)0x7fff001feccd = t432;
    *(uint8_t*)0x7fff001feccc = t433;
    *(uint8_t*)0x7fff001feccb = t434;
    *(uint8_t*)0x7fff001fecca = t435;
    *(uint8_t*)0x7fff001fecc9 = t436;
    *(uint64_t*)0x7fff001fecc8 = v18049;

    // 0x180497bd6: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v18083;

    // 0x180497bf1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t437;
    *(uint8_t*)0x7fff001fee1e = t438;
    *(uint8_t*)0x7fff001fee1d = t439;
    *(uint8_t*)0x7fff001fee1c = t440;
    *(uint8_t*)0x7fff001fee1b = t441;
    *(uint8_t*)0x7fff001fee1a = t442;
    *(uint8_t*)0x7fff001fee19 = t443;
    *(uint64_t*)0x7fff001fee18 = v18115;

    // 0x180497bf9: mov qword ptr [rbp - 0x200], rbx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v18134;

    // 0x180497c04: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v18149;

    // 0x180497c39: lea r13d, [rax + rcx]
    *(bytes<0>*)<sym> = t444;

    // 0x180497c3d: and r13d, edi
    *(bytes<0>*)<sym> = t445;

    // 0x180497c56: cmp r11d, r13d
    *(bytes<0>*)<sym> = t446;

    // 0x180497c5c: add r10d, ebx
    *(bytes<0>*)<sym> = t447;

    // 0x180497c76: and r11d, edi
    *(bytes<0>*)<sym> = t448;

    // 0x180497c79: cmp r15d, r11d
    *(bytes<0>*)<sym> = t449;

    // 0x180497c7f: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t448;

    // 0x180497c91: movzx eax, bl
    *(bytes<0>*)<sym> = t450;
    *(bytes<0>*)<sym> = t451;

    // 0x180497cd2: mov ecx, eax
    *(bytes<0>*)<sym> = t452;

    // 0x180497d01: mov ecx, eax
    *(bytes<0>*)<sym> = t453;

    // 0x180497d46: mov ecx, eax
    *(bytes<0>*)<sym> = t454;

    // 0x180497d6c: mov qword ptr [rbp - 0x2d8], rdi
    *(uint8_t*)0x7fff001feb5f = t455;
    *(uint8_t*)0x7fff001feb5e = t456;
    *(uint8_t*)0x7fff001feb5d = t457;
    *(uint8_t*)0x7fff001feb5c = t458;
    *(uint8_t*)0x7fff001feb5b = t459;
    *(uint8_t*)0x7fff001feb5a = t460;
    *(uint8_t*)0x7fff001feb59 = t461;
    *(uint64_t*)0x7fff001feb58 = v18384;

    // 0x180497d8c: mov ecx, eax
    *(bytes<0>*)<sym> = t462;

    // 0x180497def: cmp r15, rcx
    *(bytes<0>*)<sym> = t463;

    // 0x180497e02: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v18789;

    // 0x180497e2d: mov ecx, eax
    *(bytes<0>*)<sym> = t464;

    // 0x180497e59: mov ecx, eax
    *(bytes<0>*)<sym> = t465;

    // 0x180497e82: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v18948;

    // 0x180497ead: mov ecx, eax
    *(bytes<0>*)<sym> = t466;

    // 0x180497ece: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v19040;

    // 0x180497ef5: mov byte ptr [rbp - 0x6d], r10b
    *(uint8_t*)0x7fff001fedc3 = 0xee;

    // 0x180497f22: cmp r15, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x180497f29: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v19152;

    // 0x180497f40: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v19171;

    // 0x180497f67: mov ecx, eax
    *(bytes<0>*)<sym> = t468;

    // 0x180497f76: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = t469;
    *(uint8_t*)0x7fff001fec26 = t470;
    *(uint8_t*)0x7fff001fec25 = t471;
    *(uint8_t*)0x7fff001fec24 = t472;
    *(uint8_t*)0x7fff001fec23 = t473;
    *(uint8_t*)0x7fff001fec22 = t474;
    *(uint8_t*)0x7fff001fec21 = t475;
    *(uint64_t*)0x7fff001fec20 = v19245;

    // 0x180497fba: mov ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x180497fe0: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v18921;

    // 0x180497ffb: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v19404;

    // 0x180498006: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v19417;

    // 0x180498048: mov ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x180498077: mov ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x18049808f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v19590;

    // 0x1804980a9: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc86cc53344a0581d;

    // 0x1804980cd: mov ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x1804980ee: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7772eabe0415d380;

    // 0x180498113: mov ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x180498134: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbffafdcc44391bfc;

    // 0x180498147: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v19813;

    // 0x180498169: mov ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x18049816b: mov ebx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x1804981e4: mov qword ptr [rbp - 0x2e0], r10
    *(uint8_t*)0x7fff001feb57 = t477;
    *(uint8_t*)0x7fff001feb56 = t478;
    *(uint8_t*)0x7fff001feb55 = t479;
    *(uint8_t*)0x7fff001feb54 = t480;
    *(uint8_t*)0x7fff001feb53 = t481;
    *(uint8_t*)0x7fff001feb52 = t482;
    *(uint8_t*)0x7fff001feb51 = t483;
    *(uint64_t*)0x7fff001feb50 = v20025;

    // 0x180498225: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0xfa;
    *(uint8_t*)0x7fff001fede2 = 0x8e;
    *(uint8_t*)0x7fff001fede1 = 0x36;
    *(uint64_t*)0x7fff001fede0 = v20112;

    // 0x180498230: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0xfa;
    *(uint8_t*)0x7fff001fee0a = 0x8e;
    *(uint8_t*)0x7fff001fee09 = 0x36;
    *(uint64_t*)0x7fff001fee08 = v20139;

    // 0x180498252: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0xfa;
    *(uint8_t*)0x7fff001fee1a = 0x8e;
    *(uint8_t*)0x7fff001fee19 = 0x4b;
    *(uint32_t*)0x7fff001fee18 = 0xfa8e4bf5;

    // 0x180498264: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v20207;

    // 0x180498271: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x1;
    *(uint32_t*)0x7fff001fede8 = 0x1f5;

    // 0x18049827f: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049834e: mov dword ptr [rbp - 0x10], r8d
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x180498404: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0xfa;
    *(uint8_t*)0x7fff001fedda = 0x8e;
    *(uint8_t*)0x7fff001fedd9 = 0x36;
    *(uint64_t*)0x7fff001fedd8 = v20715;

    // 0x180498425: mov byte ptr [rbp - 0xac], al
    *(uint8_t*)0x7fff001fed84 = 0x0;

    // 0x180498442: mov byte ptr [rbp - 0x60], al
    *(uint8_t*)0x7fff001fedd0 = 0x5d;

    // 0x180498462: cmp ax, word ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804985cb: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0xfa;
    *(uint8_t*)0x7fff001feda2 = 0x8e;
    *(uint8_t*)0x7fff001feda1 = 0x37;
    *(uint32_t*)0x7fff001feda0 = 0xfa8e3724;

    // 0x1804985d3: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x12;

    // 0x18049861a: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180498630: cmp ax, cx
    *(bytes<0>*)<sym> = 0x1f5;

    // 0x1804986e6: mov byte ptr [rbp - 0x7c], cl
    *(uint8_t*)0x7fff001fedb4 = 0x1;

    // 0x180498819: mov byte ptr [rbp - 0xd0], al
    *(uint8_t*)0x7fff001fed60 = 0xbb;

    // 0x180498830: cmp ax, word ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;
```
