# Devirtualized pseudocode — chain driver_14040d4f7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040d4f7` |
| seed | `0x909299abf841fabb` |
| insns_emulated | `4000` |
| expected_insns | `1002` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x16f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 943 |
| raw mem_writes | 7101 |
| stmts after lifting | 8044 |
| constant-only writes before fold | 7122 |
| constant-only writes after fold  | 7122 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 6545 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x3
   r12 = 0x600000000400
   r13 = 0x7fff001ff0b0
   rsp = 0x7fff001feff8
   rip = 0x16f2
```

## CSE common sub-expressions

```
    t1 = (v3068 * v3081)
    t2 = (v3098 + v3083)
    t3 = zext<?>(v3255)
    t4 = (v3315 - v3269)
    t5 = (v3521 - v3269)
    t6 = (v4041 - v4043)
    t7 = (v3269 - v4043)
    t8 = (v4053 - v4061)
    t9 = (v4639 + v2782)
   t10 = (v4641 + 0xfffffffffffffff0)
   t11 = -(v4639)
   t12 = (v4847 ^ v4843)
   t13 = (v4849 * v4843)
   t14 = (v4860 >> 0x3c)
   t15 = (v4869 >> 0x20)
   t16 = zext<?>(v4882)
   t17 = (v4875 >> (zext<64>(extract<7:0>(v4862)) & 0x3f))
   t18 = (v4885 ^ v4856)
   t19 = (v4921 * v4843)
   t20 = (v4934 ^ v4932)
   t21 = (v4936 * v4932)
   t22 = (v4947 >> 0x3c)
   t23 = (v4956 >> 0x20)
   t24 = zext<?>(v4969)
   t25 = (v4962 >> (zext<64>(extract<7:0>(v4949)) & 0x3f))
   t26 = (v4972 ^ v4943)
   t27 = (v4979 * v4932)
   t28 = (v4986 ^ v4928)
   t29 = (v4997 ^ v4990)
   t30 = (v5008 ^ v5006)
   t31 = (v5010 * v5006)
   t32 = (v5021 >> 0x3c)
   t33 = (v5030 >> 0x20)
   t34 = zext<?>(v5041)
   t35 = (v5034 >> (zext<64>(extract<7:0>(v5023)) & 0x3f))
   t36 = (v5044 ^ v5017)
   t37 = (v5051 * v5006)
   t38 = (v5058 ^ v4928)
   t39 = (v5069 ^ v5062)
   t40 = (v5071 | v4999)
   t41 = concat(extract<63:8>(v5124), ((v5129 == 1) ? 0x1 : 0x0))
   t42 = (v5135 ^ v5133)
   t43 = (v5137 * v5133)
   t44 = (v5148 >> 0x3c)
   t45 = (v5157 >> 0x20)
   t46 = zext<?>(v5168)
   t47 = (v5161 >> (zext<64>(extract<7:0>(v5150)) & 0x3f))
   t48 = (v5171 ^ v5144)
   t49 = (v5178 * v5133)
   t50 = concat(0x0, (0x1 & ((v5129 == 1) ? 0x1 : 0x0)))
   t51 = (v5185 ^ v4928)
   t52 = concat(0x0, ((v5213 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v5220)
   t54 = zext<?>(v5223)
   t55 = (v5244 ^ v5242)
   t56 = (v5246 * v5242)
   t57 = (v5257 >> 0x3c)
   t58 = (v5266 >> 0x20)
   t59 = zext<?>(v5279)
   t60 = (v5272 >> (zext<64>(extract<7:0>(v5259)) & 0x3f))
   t61 = (v5282 ^ v5268)
   t62 = (v5289 * v5242)
   t63 = (v5296 ^ v4928)
   t64 = (v5339 - v5120)
   t65 = (v5412 + v5341)
   t66 = (v5414 * v5224)
   t67 = (v5601 + v5575)
   t68 = (v5611 - v5603)
   t69 = (v5816 - v5621)
   t70 = (v5861 + v5853)
   t71 = (v5899 - v5621)
   t72 = (v5921 ^ v5917)
   t73 = (v5923 * v5917)
   t74 = (v5934 >> 0x3c)
   t75 = (v5960 >> 0x2)
   t76 = zext<?>(v5971)
   t77 = (v5964 >> (zext<64>(extract<7:0>(v5936)) & 0x3f))
   t78 = (v5974 ^ v5930)
   t79 = (v5990 ^ v5988)
   t80 = (v5992 * v5988)
   t81 = (v6003 >> 0x3c)
   t82 = (v6012 >> 0x2)
   t83 = zext<?>(v6023)
   t84 = (v6016 >> (zext<64>(extract<7:0>(v6005)) & 0x3f))
   t85 = (v5981 * v5917)
   t86 = (v6026 ^ v5999)
   t87 = (v6037 * v5988)
   t88 = (v6044 ^ v6033)
   t89 = (v6057 ^ v6055)
   t90 = (v6059 * v6055)
   t91 = (v6070 >> 0x3c)
   t92 = (v6079 >> 0x2)
   t93 = zext<?>(v6090)
   t94 = (v6083 >> (zext<64>(extract<7:0>(v6072)) & 0x3f))
   t95 = (v6100 ^ v6048)
   t96 = (v6093 ^ v6066)
   t97 = (v6109 * v6055)
   t98 = (v6116 ^ v6033)
   t99 = (v6127 ^ v6120)
  t100 = (v6129 | v6102)
  t101 = concat(0xacc65516276293, ((v6169 == 1) ? 0x1 : 0x0))
  t102 = (v6181 ^ v6179)
  t103 = (v6183 * v6179)
  t104 = (v6194 >> 0x3c)
  t105 = (v6203 >> 0x2)
  t106 = zext<?>(v6214)
  t107 = (v6207 >> (zext<64>(extract<7:0>(v6196)) & 0x3f))
  t108 = (v6217 ^ v6190)
  t109 = (v6246 * v6179)
  t110 = (v6253 ^ v6033)
  t111 = concat(0x0, ((v6279 == 1) ? 0x1 : 0x0))
  t112 = (v5919 ^ v6285)
  t113 = (v6287 * v6285)
  t114 = (v6298 >> 0x3c)
  t115 = (v6307 >> 0x2)
  t116 = zext<?>(v6318)
  t117 = (v6311 >> (zext<64>(extract<7:0>(v6300)) & 0x3f))
  t118 = (v6321 ^ v6294)
  t119 = (v6348 * v6285)
  t120 = (v6355 ^ v6033)
  t121 = (v6366 + v6359)
  t122 = (v6359 - v5621)
  t123 = (v6419 + v6411)
  t124 = (v6452 + v5575)
  t125 = (v6484 + v6476)
  t126 = (v6517 * v6519)
  t127 = (v6527 * v6519)
  t128 = (v6521 + v6542)
  t129 = (v6534 - v6542)
  t130 = (v6573 + v3164)
  t131 = (v6575 - v6542)
  t132 = (v6660 + v5307)
  t133 = (v6685 | v6540)
  t134 = (v6725 | v6683)
  t135 = (v6662 * v6683)
  t136 = (v6766 * v6683)
  t137 = (v6683 * v6789)
  t138 = (v6546 + v6791)
  t139 = (v6583 - v6791)
  t140 = (v6789 - v6791)
  t141 = (v6907 - v6909)
  t142 = (v6919 * v6911)
  t143 = (v6909 + v6921)
  t144 = (v6927 - v6921)
  t145 = (v6911 - v6921)
  t146 = (v7004 * v6848)
  t147 = (v7010 + v7006)
  t148 = (v7012 * v7020)
  t149 = (v7045 - v7037)
  t150 = (v7047 + v7055)
  t151 = (v7065 * v7057)
  t152 = (v7075 - v7067)
  t153 = (v7091 + v7083)
  t154 = (v7057 - v7067)
  t155 = (v7067 + v7123)
  t156 = (v7170 - v7037)
  t157 = (v7172 + v7180)
  t158 = (v6855 * v7182)
  t159 = (v7190 + v7123)
  t160 = (v7213 * v7215)
  t161 = (v7215 * v7221)
  t162 = (v7221 * v7227)
  t163 = (v7229 + v7217)
  t164 = (v7245 + v7217)
  t165 = (v7255 + v7227)
  t166 = (v6687 * v7263)
  t167 = (v7271 + v7287)
  t168 = (v7279 - v7287)
  t169 = (v7263 - v7287)
  t170 = (v7358 - v7360)
  t171 = (v7370 + v7362)
  t172 = (v6739 * v7372)
  t173 = (v7386 - v7380)
  t174 = (v7404 + v7402)
  t175 = (v7372 - v7380)
  t176 = (v7380 + v7360)
  t177 = (v7454 + v7446)
  t178 = (v7485 - v6760)
  t179 = (v7495 - v7493)
  t180 = (v7511 + v7503)
  t181 = (v6760 + v6433)
  t182 = (v7529 + v7521)
  t183 = (v7622 - v7624)
  t184 = (v7634 + v7626)
  t185 = (v7656 + v7648)
  t186 = (v7680 + v7678)
  t187 = (v7694 + v7624)
  t188 = (v7734 + v7726)
  t189 = (v7736 + v6498)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v3068)
  t275 = extract<55:48>(v3068)
  t276 = extract<47:40>(v3068)
  t277 = extract<39:32>(v3068)
  t278 = extract<31:24>(v3068)
  t279 = extract<23:16>(v3068)
  t280 = extract<15:8>(v3068)
  t281 = extract<63:56>(v3083)
  t282 = extract<55:48>(v3083)
  t283 = extract<47:40>(v3083)
  t284 = extract<39:32>(v3083)
  t285 = extract<31:24>(v3083)
  t286 = extract<23:16>(v3083)
  t287 = extract<15:8>(v3083)
  t288 = extract<63:56>(v3100)
  t289 = extract<55:48>(v3100)
  t290 = extract<47:40>(v3100)
  t291 = extract<39:32>(v3100)
  t292 = extract<31:24>(v3100)
  t293 = extract<23:16>(v3100)
  t294 = extract<15:8>(v3100)
  t295 = extract<63:56>(v3151)
  t296 = extract<55:48>(v3151)
  t297 = extract<47:40>(v3151)
  t298 = extract<39:32>(v3151)
  t299 = extract<31:24>(v3151)
  t300 = extract<23:16>(v3151)
  t301 = extract<15:8>(v3151)
  t302 = extract<63:56>(v3177)
  t303 = extract<55:48>(v3177)
  t304 = extract<47:40>(v3177)
  t305 = extract<39:32>(v3177)
  t306 = extract<31:24>(v3177)
  t307 = extract<23:16>(v3177)
  t308 = extract<15:8>(v3177)
  t309 = extract<63:56>(v3203)
  t310 = extract<55:48>(v3203)
  t311 = extract<47:40>(v3203)
  t312 = extract<39:32>(v3203)
  t313 = extract<31:24>(v3203)
  t314 = extract<23:16>(v3203)
  t315 = extract<15:8>(v3203)
  t316 = extract<63:56>(v3229)
  t317 = extract<55:48>(v3229)
  t318 = extract<47:40>(v3229)
  t319 = extract<39:32>(v3229)
  t320 = extract<31:24>(v3229)
  t321 = extract<23:16>(v3229)
  t322 = extract<15:8>(v3229)
  t323 = extract<63:56>(v3242)
  t324 = extract<55:48>(v3242)
  t325 = extract<47:40>(v3242)
  t326 = extract<39:32>(v3242)
  t327 = extract<31:24>(v3242)
  t328 = extract<23:16>(v3242)
  t329 = extract<15:8>(v3242)
  t330 = extract<31:0>(v2057)
  t331 = extract<63:56>(v3256)
  t332 = extract<55:48>(v3256)
  t333 = extract<47:40>(v3256)
  t334 = extract<39:32>(v3256)
  t335 = extract<63:56>(v3271)
  t336 = extract<55:48>(v3271)
  t337 = extract<47:40>(v3271)
  t338 = extract<39:32>(v3271)
  t339 = extract<31:24>(v3271)
  t340 = extract<23:16>(v3271)
  t341 = extract<15:8>(v3271)
  t342 = extract<31:24>(v3269)
  t343 = extract<23:16>(v3269)
  t344 = extract<15:8>(v3269)
  t345 = extract<7:0>(v3269)
  t346 = extract<31:0>(v3269)
  t347 = extract<63:56>(v3329)
  t348 = extract<55:48>(v3329)
  t349 = extract<47:40>(v3329)
  t350 = extract<39:32>(v3329)
  t351 = extract<31:24>(v3329)
  t352 = extract<23:16>(v3329)
  t353 = extract<15:8>(v3329)
  t354 = extract<63:56>(v3535)
  t355 = extract<55:48>(v3535)
  t356 = extract<47:40>(v3535)
  t357 = extract<39:32>(v3535)
  t358 = extract<31:24>(v3535)
  t359 = extract<23:16>(v3535)
  t360 = extract<15:8>(v3535)
  t361 = extract<63:56>(v4090)
  t362 = extract<55:48>(v4090)
  t363 = extract<47:40>(v4090)
  t364 = extract<39:32>(v4090)
  t365 = extract<31:24>(v4090)
  t366 = extract<23:16>(v4090)
  t367 = extract<15:8>(v4090)
  t368 = extract<63:56>(v4643)
  t369 = extract<55:48>(v4643)
  t370 = extract<47:40>(v4643)
  t371 = extract<39:32>(v4643)
  t372 = extract<31:24>(v4643)
  t373 = extract<23:16>(v4643)
  t374 = extract<15:8>(v4643)
  t375 = extract<31:0>(v4862)
  t376 = extract<31:0>(v4949)
  t377 = extract<31:0>(v5023)
  t378 = extract<31:0>(v5150)
  t379 = (v5198 - v5205)
  t380 = (0x1 & ((v5129 == 1) ? 0x1 : 0x0))
  t381 = zext<?>(v5219)
  t382 = (extract<31:0>(v5217) & v5220)
  t383 = extract<63:56>(v5224)
  t384 = extract<55:48>(v5224)
  t385 = extract<47:40>(v5224)
  t386 = extract<39:32>(v5224)
  t387 = extract<31:24>(v5223)
  t388 = extract<23:16>(v5223)
  t389 = extract<15:8>(v5223)
  t390 = extract<31:0>(v5259)
  t391 = extract<63:56>(v5307)
  t392 = extract<55:48>(v5307)
  t393 = extract<47:40>(v5307)
  t394 = extract<39:32>(v5307)
  t395 = extract<31:24>(v5307)
  t396 = extract<23:16>(v5307)
  t397 = extract<15:8>(v5307)
  t398 = extract<63:56>(v5575)
  t399 = extract<55:48>(v5575)
  t400 = extract<47:40>(v5575)
  t401 = extract<39:32>(v5575)
  t402 = extract<31:24>(v5575)
  t403 = extract<23:16>(v5575)
  t404 = extract<15:8>(v5575)
  t405 = extract<63:56>(v5621)
  t406 = extract<55:48>(v5621)
  t407 = extract<47:40>(v5621)
  t408 = extract<39:32>(v5621)
  t409 = extract<31:24>(v5621)
  t410 = extract<23:16>(v5621)
  t411 = extract<15:8>(v5621)
  t412 = extract<31:0>(v5936)
  t413 = extract<31:0>(v6005)
  t414 = extract<31:0>(v6072)
  t415 = extract<31:0>(v6196)
  t416 = (v6257 - v6264)
  t417 = extract<31:0>(v6300)
  t418 = extract<63:56>(v6368)
  t419 = extract<55:48>(v6368)
  t420 = extract<47:40>(v6368)
  t421 = extract<39:32>(v6368)
  t422 = extract<31:24>(v6368)
  t423 = extract<23:16>(v6368)
  t424 = extract<15:8>(v6368)
  t425 = extract<63:56>(v6498)
  t426 = extract<55:48>(v6498)
  t427 = extract<47:40>(v6498)
  t428 = extract<39:32>(v6498)
  t429 = extract<31:24>(v6498)
  t430 = extract<23:16>(v6498)
  t431 = extract<15:8>(v6498)
  t432 = extract<63:56>(v6554)
  t433 = extract<55:48>(v6554)
  t434 = extract<47:40>(v6554)
  t435 = extract<39:32>(v6554)
  t436 = extract<31:24>(v6554)
  t437 = extract<23:16>(v6554)
  t438 = extract<15:8>(v6554)
  t439 = extract<63:56>(v6774)
  t440 = extract<55:48>(v6774)
  t441 = extract<47:40>(v6774)
  t442 = extract<39:32>(v6774)
  t443 = extract<31:24>(v6774)
  t444 = extract<23:16>(v6774)
  t445 = extract<15:8>(v6774)
  t446 = extract<63:56>(v6883)
  t447 = extract<55:48>(v6883)
  t448 = extract<47:40>(v6883)
  t449 = extract<39:32>(v6883)
  t450 = extract<31:24>(v6883)
  t451 = extract<23:16>(v6883)
  t452 = extract<15:8>(v6883)
  t453 = extract<63:56>(v6873)
  t454 = extract<55:48>(v6873)
  t455 = extract<47:40>(v6873)
  t456 = extract<39:32>(v6873)
  t457 = extract<31:24>(v6873)
  t458 = extract<23:16>(v6873)
  t459 = extract<15:8>(v6873)
  t460 = extract<63:56>(v6985)
  t461 = extract<55:48>(v6985)
  t462 = extract<47:40>(v6985)
  t463 = extract<39:32>(v6985)
  t464 = extract<31:24>(v6985)
  t465 = extract<23:16>(v6985)
  t466 = extract<15:8>(v6985)
  t467 = extract<63:56>(v7022)
  t468 = extract<55:48>(v7022)
  t469 = extract<47:40>(v7022)
  t470 = extract<39:32>(v7022)
  t471 = extract<31:24>(v7022)
  t472 = extract<23:16>(v7022)
  t473 = extract<15:8>(v7022)
  t474 = extract<63:56>(v7151)
  t475 = extract<55:48>(v7151)
  t476 = extract<47:40>(v7151)
  t477 = extract<39:32>(v7151)
  t478 = extract<31:24>(v7151)
  t479 = extract<23:16>(v7151)
  t480 = extract<15:8>(v7151)
  t481 = extract<63:56>(v7194)
  t482 = extract<55:48>(v7194)
  t483 = extract<47:40>(v7194)
  t484 = extract<39:32>(v7194)
  t485 = extract<31:24>(v7194)
  t486 = extract<23:16>(v7194)
  t487 = extract<15:8>(v7194)
  t488 = extract<63:56>(v7339)
  t489 = extract<55:48>(v7339)
  t490 = extract<47:40>(v7339)
  t491 = extract<39:32>(v7339)
  t492 = extract<31:24>(v7339)
  t493 = extract<23:16>(v7339)
  t494 = extract<15:8>(v7339)
  t495 = extract<63:56>(v7464)
  t496 = extract<55:48>(v7464)
  t497 = extract<47:40>(v7464)
  t498 = extract<39:32>(v7464)
  t499 = extract<31:24>(v7464)
  t500 = extract<23:16>(v7464)
  t501 = extract<15:8>(v7464)
  t502 = extract<63:56>(v7556)
  t503 = extract<55:48>(v7556)
  t504 = extract<47:40>(v7556)
  t505 = extract<39:32>(v7556)
  t506 = extract<31:24>(v7556)
  t507 = extract<23:16>(v7556)
  t508 = extract<15:8>(v7556)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424f779f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e24e3a: mov rbp, rsp
    rbp = v2770;

    // 0x140e24e44: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140e24e4c: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140e24e85: mov rdx, rdi
    rdx = v2836;

    // 0x140e24e9b: mov rbx, rdi
    rbx = v2857;

    // 0x140e24ebc: mov rsi, rdi
    rsi = v2889;

    // 0x140e24ebf: or rsi, rdx
    rsi = v2838;

    // 0x140e24ec2: mov r15, rdx
    r15 = v2838;

    // 0x140e24ec9: mov rdx, rax
    rdx = v2913;

    // 0x140e24ed3: mov rcx, rdx
    rcx = v2917;

    // 0x140e24eed: mov rdx, r8
    rdx = v2792;

    // 0x140e24ef0: add r9, r10
    r9 = v2960;

    // 0x140e24f00: mov rcx, r8
    rcx = v2792;

    // 0x140e24f16: imul r11, rbx
    r11 = v3007;

    // 0x140e24f3e: mov rax, r15
    rax = v2911;

    // 0x140e24f41: add r10, r11
    r10 = v3015;

    // 0x140e24f44: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140e24f57: imul r8, rbx
    r8 = t1;

    // 0x140e24f62: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x140e24f6a: add r11, r8
    r11 = t2;

    // 0x140e24f87: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x140e24f92: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x140e24faa: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x140e24fb3: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140e24fc2: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x140e24fd1: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140e24fdd: mov r15, qword ptr [r12 + 0xf8]
    r15 = v2053;

    // 0x140e24fec: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x140e24ffb: mov r8d, dword ptr [r12 + 0x120]
    r8 = t3;

    // 0x140e2500a: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x140e25012: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x140e2503e: mov r11, rbx
    r11 = v3242;

    // 0x140e25041: sub r11, r13
    r11 = t4;

    // 0x140e25048: add r11, r13
    r11 = v3269;

    // 0x140e2505c: mov r10, qword ptr [rbp - 0x18]
    r10 = v2917;

    // 0x140e25077: mov r8, rdx
    r8 = v2968;

    // 0x140e25081: add r9, r11
    r9 = v3381;

    // 0x140e250af: mov r11, qword ptr [rbp - 0x28]
    r11 = v2857;

    // 0x140e250b3: imul r9, r11
    r9 = v3438;

    // 0x140e250db: add r10, r9
    r10 = v3448;

    // 0x140e250ed: mov r9, r15
    r9 = v3229;

    // 0x140e250f0: sub r9, r13
    r9 = t5;

    // 0x140e250f7: add r9, r13
    r9 = v3269;

    // 0x140e2511b: imul r9, r11
    r9 = v3573;

    // 0x140e2511f: mov r15, r11
    r15 = v3446;

    // 0x140e25146: add r10, r9
    r10 = v3581;

    // 0x140e251a8: imul r10, r15
    r10 = v3741;

    // 0x140e251d0: add r11, r10
    r11 = v3749;

    // 0x140e251f5: mov rsi, rax
    rsi = v3058;

    // 0x140e25226: mov rax, qword ptr [rbp - 0x18]
    rax = v2917;

    // 0x140e25243: imul r9, rdx
    r9 = v3911;

    // 0x140e2526e: imul r9, r15
    r9 = v3980;

    // 0x140e25292: mov rax, rsi
    rax = v3838;

    // 0x140e25299: add r10, r9
    r10 = v3988;

    // 0x140e2529c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3242;

    // 0x140e252a7: sub rdx, rsi
    rdx = t6;

    // 0x140e252aa: sub r13, rsi
    r13 = t7;

    // 0x140e252ad: imul rdx, r15
    rdx = v4045;

    // 0x140e252b1: sub r13, rdx
    r13 = t8;

    // 0x140e252b8: mov rdi, rax
    rdi = v4027;

    // 0x140e252bf: add r13, rdx
    r13 = v4061;

    // 0x140e252fa: imul r12, r15
    r12 = v4139;

    // 0x140e2531c: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3164;

    // 0x140e25323: mov r13, r15
    r13 = v4192;

    // 0x140e2532d: mov rax, r13
    rax = v4203;

    // 0x140e2533d: mov r11, r13
    r11 = v4203;

    // 0x140e2534a: add r9, r12
    r9 = v4164;

    // 0x140e25357: mov rax, r15
    rax = v4192;

    // 0x140e25361: mov rbx, rax
    rbx = v4272;

    // 0x140e25368: mov r12, rax
    r12 = v4272;

    // 0x140e25390: mov r8, r15
    r8 = v4192;

    // 0x140e2539a: mov rax, r8
    rax = v4345;

    // 0x140e253a1: mov rbx, r8
    rbx = v4345;

    // 0x140e253d3: mov r8, r15
    r8 = v4192;

    // 0x140e253dd: mov rax, r8
    rax = v4428;

    // 0x140e253e4: mov r12, r8
    r12 = v4428;

    // 0x140e25415: mov rax, qword ptr [rbp - 0x50]
    rax = v3658;

    // 0x140e25459: mov r12, qword ptr [rbp - 0x20]
    r12 = v3136;

    // 0x140e25481: mov r8, qword ptr [rbp - 8]
    r8 = v4090;

    // 0x140e25485: lea rax, [r8 + rbp]
    rax = t9;

    // 0x140e25489: add rax, -0x10
    rax = t10;

    // 0x140e25494: neg r8
    r8 = t11;

    // 0x140e254d1: mov r8, r15
    r8 = v4754;

    // 0x140e254d8: mov rsi, r15
    rsi = v4754;

    // 0x140e254f0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3942;

    // 0x140e2551c: mov r8, rcx
    r8 = v4839;

    // 0x140e25529: mov r14, qword ptr [rbp - 0x48]
    r14 = v3177;

    // 0x140e2552d: mov rdi, r14
    rdi = v4845;

    // 0x140e25530: xor rdi, rax
    rdi = t12;

    // 0x140e25533: imul rdi, rax
    rdi = t13;

    // 0x140e25537: mov rdx, rdi
    rdx = v4856;

    // 0x140e2553a: shr rdx, 0x3c
    rdx = t14;

    // 0x140e2553e: mov r11, rdi
    r11 = v4856;

    // 0x140e25546: shr r11, cl
    r11 = t15;

    // 0x140e25549: mov ecx, edx
    rcx = t16;

    // 0x140e2554b: shr r11, cl
    r11 = t17;

    // 0x140e2554e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4568;

    // 0x140e25556: mov r9, r8
    r9 = v4841;

    // 0x140e25560: xor r11, rdi
    r11 = t18;

    // 0x140e25563: imul r11, rax
    r11 = t19;

    // 0x140e25571: mov rsi, r14
    rsi = v4845;

    // 0x140e25574: xor rsi, rax
    rsi = t20;

    // 0x140e25577: imul rsi, rax
    rsi = t21;

    // 0x140e2557b: mov rdx, rsi
    rdx = v4943;

    // 0x140e2557e: shr rdx, 0x3c
    rdx = t22;

    // 0x140e25582: mov r8, rsi
    r8 = v4943;

    // 0x140e2558a: shr r8, cl
    r8 = t23;

    // 0x140e2558d: mov ecx, edx
    rcx = t24;

    // 0x140e2558f: shr r8, cl
    r8 = t25;

    // 0x140e25592: xor r8, rsi
    r8 = t26;

    // 0x140e25595: imul r8, rax
    r8 = t27;

    // 0x140e25599: xor r8, r11
    r8 = t28;

    // 0x140e255a6: xor rdi, r8
    rdi = t29;

    // 0x140e255b3: mov rsi, r14
    rsi = v4845;

    // 0x140e255b6: xor rsi, rax
    rsi = t30;

    // 0x140e255b9: imul rsi, rax
    rsi = t31;

    // 0x140e255bd: mov rdx, rsi
    rdx = v5017;

    // 0x140e255c0: shr rdx, 0x3c
    rdx = t32;

    // 0x140e255c4: mov r8, rsi
    r8 = v5017;

    // 0x140e255ca: shr r8, cl
    r8 = t33;

    // 0x140e255cd: mov ecx, edx
    rcx = t34;

    // 0x140e255cf: shr r8, cl
    r8 = t35;

    // 0x140e255d2: xor r8, rsi
    r8 = t36;

    // 0x140e255d5: imul r8, rax
    r8 = t37;

    // 0x140e255d9: xor r8, r11
    r8 = t38;

    // 0x140e255e6: xor rax, r8
    rax = t39;

    // 0x140e255e9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4380;

    // 0x140e255f1: mov r10, qword ptr [rbp - 0x38]
    r10 = v2794;

    // 0x140e255f8: mov r15, qword ptr [rbp - 0x28]
    r15 = v2857;

    // 0x140e2560d: sub r13, rcx
    r13 = v5108;

    // 0x140e25610: mov r9, rcx
    r9 = v5080;

    // 0x140e25613: imul r13, rdx
    r13 = v5110;

    // 0x140e25617: or rax, rdi
    rax = t40;

    // 0x140e2561a: sete al
    rax = t41;

    // 0x140e25627: mov r8, r14
    r8 = v4845;

    // 0x140e2562a: xor r8, rdi
    r8 = t42;

    // 0x140e2562d: imul r8, rdi
    r8 = t43;

    // 0x140e25631: mov rdx, r8
    rdx = v5144;

    // 0x140e25634: shr rdx, 0x3c
    rdx = t44;

    // 0x140e25638: mov rbx, r8
    rbx = v5144;

    // 0x140e2563e: shr rbx, cl
    rbx = t45;

    // 0x140e25641: mov ecx, edx
    rcx = t46;

    // 0x140e25643: shr rbx, cl
    rbx = t47;

    // 0x140e25646: xor rbx, r8
    rbx = t48;

    // 0x140e25649: imul rbx, rdi
    rbx = t49;

    // 0x140e2564d: mov rcx, r15
    rcx = v5088;

    // 0x140e25650: and cl, al
    rcx = t50;

    // 0x140e25652: xor rbx, r11
    rbx = t51;

    // 0x140e25667: sete dl
    rdx = t52;

    // 0x140e2566a: movzx eax, cl
    rax = t53;

    // 0x140e2566d: and edx, eax
    rdx = t54;

    // 0x140e2567d: mov rcx, r14
    rcx = v4845;

    // 0x140e25680: xor rcx, rax
    rcx = t55;

    // 0x140e25683: imul rcx, rax
    rcx = t56;

    // 0x140e25687: mov rdx, rcx
    rdx = v5253;

    // 0x140e2568a: shr rdx, 0x3c
    rdx = t57;

    // 0x140e2568e: mov rsi, rcx
    rsi = v5253;

    // 0x140e25691: mov rdi, rcx
    rdi = v5253;

    // 0x140e25697: shr rsi, cl
    rsi = t58;

    // 0x140e2569a: mov ecx, edx
    rcx = t59;

    // 0x140e2569c: shr rsi, cl
    rsi = t60;

    // 0x140e2569f: xor rsi, rdi
    rsi = t61;

    // 0x140e256a2: imul rsi, rax
    rsi = t62;

    // 0x140e256a6: xor rsi, r11
    rsi = t63;

    // 0x140e256a9: sub rsi, r9
    rsi = v5300;

    // 0x140e256b3: mov r15, r9
    r15 = v5118;

    // 0x140e256ba: mov rdi, rsi
    rdi = v5307;

    // 0x140e256bd: sub rdi, r13
    rdi = t64;

    // 0x140e256ca: mov r12, qword ptr [rbp - 0x40]
    r12 = v3216;

    // 0x140e256ce: mov r9, r12
    r9 = v5351;

    // 0x140e256d1: xor r9, r8
    r9 = v5349;

    // 0x140e256d8: mov rdx, r9
    rdx = v5362;

    // 0x140e256e6: mov r11, r9
    r11 = v5362;

    // 0x140e256fd: add rsi, rdi
    rsi = t65;

    // 0x140e25711: mov r9, r12
    r9 = v5351;

    // 0x140e25714: xor r9, rdi
    r9 = v5433;

    // 0x140e2571b: mov rdx, r9
    rdx = v5444;

    // 0x140e25722: mov r8, r9
    r8 = v5444;

    // 0x140e25750: mov r11, r12
    r11 = v5351;

    // 0x140e25753: xor r11, r9
    r11 = v5504;

    // 0x140e2575a: mov rdx, r11
    rdx = v5515;

    // 0x140e25761: mov rbx, r11
    rbx = v5515;

    // 0x140e25785: imul rsi, qword ptr [rbp - 0x28]
    rsi = t66;

    // 0x140e2578e: mov r9, qword ptr [rbp - 0x30]
    r9 = v4027;

    // 0x140e25798: lea r11, [r15 + r13]
    r11 = v5120;

    // 0x140e2579c: add r11, rsi
    r11 = t67;

    // 0x140e257a9: sub rsi, r11
    rsi = t68;

    // 0x140e257ac: mov r15, r11
    r15 = v5603;

    // 0x140e257ce: mov r11, r12
    r11 = v5351;

    // 0x140e257d1: xor r11, r9
    r11 = v5656;

    // 0x140e257d8: mov rdx, r11
    rdx = v5667;

    // 0x140e257df: mov rbx, r11
    rbx = v5667;

    // 0x140e25808: mov r14, rdx
    r14 = v5735;

    // 0x140e25815: mov rcx, r12
    rcx = v5351;

    // 0x140e25818: xor rcx, r9
    rcx = v5739;

    // 0x140e2581f: mov rdx, rcx
    rdx = v5750;

    // 0x140e25826: mov r11, rcx
    r11 = v5750;

    // 0x140e25829: mov rbx, rcx
    rbx = v5750;

    // 0x140e25852: sub r11, r15
    r11 = t69;

    // 0x140e2585c: sub r11, rsi
    r11 = v5834;

    // 0x140e25869: add rax, r11
    rax = t70;

    // 0x140e2588c: sub r12, r15
    r12 = t71;

    // 0x140e2588f: sub r12, rcx
    r12 = v5901;

    // 0x140e2589c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3151;

    // 0x140e258a3: mov r11, r9
    r11 = v5919;

    // 0x140e258a6: xor r11, rdi
    r11 = t72;

    // 0x140e258a9: imul r11, rdi
    r11 = t73;

    // 0x140e258ad: mov rdx, r11
    rdx = v5930;

    // 0x140e258b0: shr rdx, 0x3c
    rdx = t74;

    // 0x140e258bb: mov r8, r11
    r8 = v5930;

    // 0x140e258c0: shr r8, cl
    r8 = t75;

    // 0x140e258c3: mov ecx, edx
    rcx = t76;

    // 0x140e258c5: shr r8, cl
    r8 = t77;

    // 0x140e258c8: xor r8, r11
    r8 = t78;

    // 0x140e258d5: mov r14, r9
    r14 = v5919;

    // 0x140e258d8: xor r14, rbx
    r14 = t79;

    // 0x140e258db: imul r14, rbx
    r14 = t80;

    // 0x140e258df: mov rdx, r14
    rdx = v5999;

    // 0x140e258e2: shr rdx, 0x3c
    rdx = t81;

    // 0x140e258e6: mov r11, r14
    r11 = v5999;

    // 0x140e258eb: shr r11, cl
    r11 = t82;

    // 0x140e258ee: mov ecx, edx
    rcx = t83;

    // 0x140e258f0: shr r11, cl
    r11 = t84;

    // 0x140e258f3: imul r8, rdi
    r8 = t85;

    // 0x140e258f7: xor r11, r14
    r11 = t86;

    // 0x140e258fa: imul r11, rbx
    r11 = t87;

    // 0x140e258fe: xor r11, r8
    r11 = t88;

    // 0x140e2590b: mov rbx, r9
    rbx = v5919;

    // 0x140e2590e: xor rbx, rdi
    rbx = t89;

    // 0x140e25911: imul rbx, rdi
    rbx = t90;

    // 0x140e25915: mov rdx, rbx
    rdx = v6066;

    // 0x140e25918: shr rdx, 0x3c
    rdx = t91;

    // 0x140e2591c: mov r14, rbx
    r14 = v6066;

    // 0x140e25921: shr r14, cl
    r14 = t92;

    // 0x140e25924: mov ecx, edx
    rcx = t93;

    // 0x140e25926: shr r14, cl
    r14 = t94;

    // 0x140e25933: xor rcx, r11
    rcx = t95;

    // 0x140e25936: xor r14, rbx
    r14 = t96;

    // 0x140e25939: imul r14, rdi
    r14 = t97;

    // 0x140e2593d: xor r14, r8
    r14 = t98;

    // 0x140e2594a: xor rdx, r14
    rdx = t99;

    // 0x140e2594d: mov r11, qword ptr [rbp - 0x20]
    r11 = v3136;

    // 0x140e25962: or rdx, rcx
    rdx = t100;

    // 0x140e25965: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4643;

    // 0x140e2596c: mov rdx, qword ptr [rbp - 8]
    rdx = v4670;

    // 0x140e25974: sete dil
    rdi = t101;

    // 0x140e25982: mov r14, r9
    r14 = v5919;

    // 0x140e25985: xor r14, rbx
    r14 = t102;

    // 0x140e25988: imul r14, rbx
    r14 = t103;

    // 0x140e2598c: mov rdx, r14
    rdx = v6190;

    // 0x140e2598f: shr rdx, 0x3c
    rdx = t104;

    // 0x140e25993: mov r15, r14
    r15 = v6190;

    // 0x140e25998: shr r15, cl
    r15 = t105;

    // 0x140e2599b: mov ecx, edx
    rcx = t106;

    // 0x140e2599d: shr r15, cl
    r15 = t107;

    // 0x140e259a0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4687;

    // 0x140e259a4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4714;

    // 0x140e259af: xor r15, r14
    r15 = t108;

    // 0x140e259b2: imul r15, rbx
    r15 = t109;

    // 0x140e259b6: xor r15, r8
    r15 = t110;

    // 0x140e259c8: sete dl
    rdx = t111;

    // 0x140e259cb: mov rsi, rdx
    rsi = v6281;

    // 0x140e259d8: xor r9, r11
    r9 = t112;

    // 0x140e259db: imul r9, r11
    r9 = t113;

    // 0x140e259df: mov rdx, r9
    rdx = v6294;

    // 0x140e259e2: shr rdx, 0x3c
    rdx = t114;

    // 0x140e259e6: mov r14, r9
    r14 = v6294;

    // 0x140e259eb: shr r14, cl
    r14 = t115;

    // 0x140e259ee: mov ecx, edx
    rcx = t116;

    // 0x140e259f0: shr r14, cl
    r14 = t117;

    // 0x140e259fd: xor r14, r9
    r14 = t118;

    // 0x140e25a00: imul r14, r11
    r14 = t119;

    // 0x140e25a04: xor r14, r8
    r14 = t120;

    // 0x140e25a11: add rax, r14
    rax = t121;

    // 0x140e25a18: sub r14, qword ptr [rbp - 0xc8]
    r14 = t122;

    // 0x140e25a1f: sub r14, qword ptr [rbp - 0xd0]
    r14 = v6387;

    // 0x140e25a26: sub r14, qword ptr [rbp - 0xd8]
    r14 = v6395;

    // 0x140e25a2d: sub r14, r12
    r14 = v6403;

    // 0x140e25a3a: add rax, r14
    rax = t123;

    // 0x140e25a3d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3138;

    // 0x140e25a44: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5118;

    // 0x140e25a48: add rcx, rdx
    rcx = v6429;

    // 0x140e25a52: add r13, qword ptr [rbp - 0x68]
    r13 = t124;

    // 0x140e25a56: add r13, qword ptr [rbp - 0xe0]
    r13 = v6460;

    // 0x140e25a5d: add r13, r12
    r13 = v6468;

    // 0x140e25a6a: add rcx, r13
    rcx = t125;

    // 0x140e25a71: add rcx, rax
    rcx = v6486;

    // 0x140e25a82: mov rax, qword ptr [rbp - 0x80]
    rax = v3068;

    // 0x140e25a86: imul r12, rax
    r12 = t126;

    // 0x140e25a97: imul rcx, rax
    rcx = t127;

    // 0x140e25a9b: mov rax, qword ptr [rbp - 0x88]
    rax = v3100;

    // 0x140e25aa2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5090;

    // 0x140e25aa6: imul rax, rsi
    rax = v6538;

    // 0x140e25aaa: add r12, rax
    r12 = t128;

    // 0x140e25aad: sub rcx, rax
    rcx = t129;

    // 0x140e25ab4: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3083;

    // 0x140e25abb: add rcx, qword ptr [rbp - 0xa0]
    rcx = t130;

    // 0x140e25ac2: sub rcx, rax
    rcx = t131;

    // 0x140e25acf: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x140e25b06: or rbx, qword ptr [rbp - 0x98]
    rbx = v2889;

    // 0x140e25b17: add r15, qword ptr [rbp - 0xc0]
    r15 = t132;

    // 0x140e25b1e: mov r9, qword ptr [rbp - 0x48]
    r9 = v5623;

    // 0x140e25b22: mov r13, r9
    r13 = v6670;

    // 0x140e25b25: mov r14, qword ptr [rbp - 0x40]
    r14 = v6147;

    // 0x140e25b29: or r13, r14
    r13 = v6674;

    // 0x140e25b2c: mov r10, qword ptr [rbp - 0x28]
    r10 = v5224;

    // 0x140e25b30: mov r11, r10
    r11 = v6683;

    // 0x140e25b33: or r11, rsi
    r11 = t133;

    // 0x140e25b40: imul r8, rsi
    r8 = v6694;

    // 0x140e25b55: imul rdx, rsi
    rdx = v6702;

    // 0x140e25b5d: or rsi, r13
    rsi = v6540;

    // 0x140e25b60: or r13, rbx
    r13 = v6653;

    // 0x140e25b63: or rbx, r10
    rbx = v6683;

    // 0x140e25b66: or rsi, r10
    rsi = t134;

    // 0x140e25b69: or r13, r10
    r13 = v6683;

    // 0x140e25b6c: imul r15, r10
    r15 = t135;

    // 0x140e25b7d: imul rax, r10
    rax = t136;

    // 0x140e25b88: mov rax, qword ptr [rbp - 0x80]
    rax = v6554;

    // 0x140e25b8c: imul r10, rax
    r10 = t137;

    // 0x140e25b90: add r12, r10
    r12 = t138;

    // 0x140e25b93: sub rcx, r10
    rcx = t139;

    // 0x140e25b96: sub rax, r10
    rax = t140;

    // 0x140e25b9d: add r12, rcx
    r12 = v6795;

    // 0x140e25ba0: sub rax, rcx
    rax = v6811;

    // 0x140e25ba3: mov r10, qword ptr [rbp - 0x20]
    r10 = v6330;

    // 0x140e25ba7: or r10, qword ptr [rbp - 0x30]
    r10 = v5787;

    // 0x140e25bab: or rsi, r10
    rsi = v6746;

    // 0x140e25bae: or r13, r10
    r13 = v6753;

    // 0x140e25bb1: or r10, r14
    r10 = v6674;

    // 0x140e25bb8: add rax, r12
    rax = v6823;

    // 0x140e25bbb: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2673;

    // 0x140e25bc2: mov rcx, qword ptr [rbp - 8]
    rcx = v6498;

    // 0x140e25bcd: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3151;

    // 0x140e25bd4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3164;

    // 0x140e25bdb: sub rcx, rdx
    rcx = t141;

    // 0x140e25bde: mov r12, rbx
    r12 = v6739;

    // 0x140e25be1: imul r12, rcx
    r12 = t142;

    // 0x140e25be5: mov rax, qword ptr [rbp - 0x50]
    rax = v4547;

    // 0x140e25bec: add rdx, r12
    rdx = t143;

    // 0x140e25bef: sub rax, r12
    rax = t144;

    // 0x140e25bf2: sub rcx, r12
    rcx = t145;

    // 0x140e25bf5: mov r14, qword ptr [rbp - 0x48]
    r14 = v5623;

    // 0x140e25bfd: add rdx, rax
    rdx = v6935;

    // 0x140e25c00: sub rcx, rax
    rcx = v6951;

    // 0x140e25c07: add rcx, rdx
    rcx = v6965;

    // 0x140e25c18: imul rax, rsi
    rax = t146;

    // 0x140e25c26: add rcx, rax
    rcx = t147;

    // 0x140e25c29: mov rax, qword ptr [rbp - 0x100]
    rax = v2968;

    // 0x140e25c30: imul rcx, rax
    rcx = t148;

    // 0x140e25c3e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3203;

    // 0x140e25c45: sub rdx, rdi
    rdx = t149;

    // 0x140e25c52: add rdx, rax
    rdx = t150;

    // 0x140e25c55: mov rcx, rbx
    rcx = v6739;

    // 0x140e25c58: imul rcx, rdx
    rcx = t151;

    // 0x140e25c5c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4527;

    // 0x140e25c63: mov rax, rsi
    rax = v7071;

    // 0x140e25c69: sub rax, rcx
    rax = t152;

    // 0x140e25c76: add r12, rax
    r12 = t153;

    // 0x140e25c7d: sub rdx, rcx
    rdx = t154;

    // 0x140e25c80: sub rdx, r12
    rdx = v7105;

    // 0x140e25c90: add rcx, rax
    rcx = t155;

    // 0x140e25c93: add rcx, r12
    rcx = v7131;

    // 0x140e25c9a: add rcx, rdx
    rcx = v7139;

    // 0x140e25ca4: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3229;

    // 0x140e25cab: sub rcx, rdi
    rcx = t156;

    // 0x140e25cb8: add rcx, rdx
    rcx = t157;

    // 0x140e25cbb: imul r13, rcx
    r13 = t158;

    // 0x140e25cbf: add r13, rax
    r13 = t159;

    // 0x140e25cd3: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3256;

    // 0x140e25cda: imul rax, rcx
    rax = t160;

    // 0x140e25ce8: imul rcx, rdx
    rcx = t161;

    // 0x140e25cec: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3242;

    // 0x140e25cf3: imul rdx, rdi
    rdx = t162;

    // 0x140e25cf7: add rdx, rax
    rdx = t163;

    // 0x140e25cff: mov r12, qword ptr [rbp - 0x50]
    r12 = v4547;

    // 0x140e25d03: add r12, rax
    r12 = t164;

    // 0x140e25d06: sub rax, rdx
    rax = v7217;

    // 0x140e25d09: add rax, rdi
    rax = t165;

    // 0x140e25d0c: add rcx, rdx
    rcx = v7223;

    // 0x140e25d0f: sub r12, rdx
    r12 = v7247;

    // 0x140e25d12: imul r11, rax
    r11 = t166;

    // 0x140e25d16: add rcx, r11
    rcx = t167;

    // 0x140e25d19: sub r12, r11
    r12 = t168;

    // 0x140e25d1c: sub rax, r11
    rax = t169;

    // 0x140e25d23: add rcx, r12
    rcx = v7291;

    // 0x140e25d26: sub rax, r12
    rax = v7307;

    // 0x140e25d2d: add rax, rcx
    rax = v7319;

    // 0x140e25d37: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3271;

    // 0x140e25d3e: mov r11, qword ptr [rbp - 0x88]
    r11 = v6604;

    // 0x140e25d45: sub rcx, r11
    rcx = t170;

    // 0x140e25d52: add rax, rcx
    rax = t171;

    // 0x140e25d55: imul rbx, rax
    rbx = t172;

    // 0x140e25d59: mov rcx, rsi
    rcx = v7071;

    // 0x140e25d5f: sub rcx, rbx
    rcx = t173;

    // 0x140e25d62: mov rdx, rcx
    rdx = v7394;

    // 0x140e25d6f: add rcx, rdx
    rcx = t174;

    // 0x140e25d76: sub rax, rbx
    rax = t175;

    // 0x140e25d79: sub rax, rcx
    rax = v7418;

    // 0x140e25d80: add rbx, r11
    rbx = t176;

    // 0x140e25d83: add rbx, rcx
    rbx = v7438;

    // 0x140e25d90: add rcx, rbx
    rcx = t177;

    // 0x140e25d93: add rcx, rax
    rcx = v7456;

    // 0x140e25d9d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6624;

    // 0x140e25da4: sub rcx, qword ptr [rbp - 0x18]
    rcx = v7483;

    // 0x140e25da8: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3138;

    // 0x140e25daf: sub rcx, r15
    rcx = t178;

    // 0x140e25db2: sub rcx, rdx
    rcx = t179;

    // 0x140e25dbf: add rax, rcx
    rax = t180;

    // 0x140e25dc2: add r15, qword ptr [rbp - 0x58]
    r15 = t181;

    // 0x140e25dd0: add rcx, r15
    rcx = t182;

    // 0x140e25dd3: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6147;

    // 0x140e25dd7: mov r11, qword ptr [rbp - 0x20]
    r11 = v6330;

    // 0x140e25ddb: or rdi, r11
    rdi = v7541;

    // 0x140e25de2: mov r10, rdi
    r10 = v7543;

    // 0x140e25de5: add rcx, rax
    rcx = v7531;

    // 0x140e25def: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6368;

    // 0x140e25df7: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3190;

    // 0x140e25dfe: mov rcx, rdx
    rcx = v7493;

    // 0x140e25e11: add rax, rbx
    rax = v7595;

    // 0x140e25e1b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6710;

    // 0x140e25e1f: mov r11, qword ptr [rbp - 0x98]
    r11 = v6774;

    // 0x140e25e26: sub rdx, r11
    rdx = t183;

    // 0x140e25e33: add rax, rdx
    rax = t184;

    // 0x140e25e3a: sub rdx, rax
    rdx = v7626;

    // 0x140e25e47: add rcx, rdx
    rcx = t185;

    // 0x140e25e4f: sub rdx, rcx
    rdx = v7648;

    // 0x140e25e52: mov rsi, rdx
    rsi = v7670;

    // 0x140e25e5f: add rdx, rsi
    rdx = t186;

    // 0x140e25e69: add r8, r11
    r8 = t187;

    // 0x140e25e6c: add r8, rax
    r8 = v7702;

    // 0x140e25e6f: add r8, rcx
    r8 = v7710;

    // 0x140e25e72: add r8, rdx
    r8 = v7718;

    // 0x140e25e7f: add rax, r8
    rax = t188;

    // 0x140e25e82: add rax, qword ptr [rbp - 8]
    rax = t189;

    // 0x140e25e86: mov r12, r9
    r12 = v6881;

    // 0x140e25e90: pop rbp
    rbp = v2057;

    // 0x1403c5a9f: mov rsp, r12
    rsp = v7752;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6873;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6985;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v7151;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7194;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7339;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v7464;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c5aaf: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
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
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x14040d50e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424f77b0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424f77c1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e24e39: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e24e6b: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf6ad13b01b8d52cd;

    // 0x140e24e7e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf6ad13b01b8d52ce;

    // 0x140e24e94: cmp r14, rax
    *(bytes<0>*)<sym> = 0x373a7890d772ad54;

    // 0x140e24e9e: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2857;

    // 0x140e24eae: cmp r14, rax
    *(bytes<0>*)<sym> = 0x373a7890d772ad53;

    // 0x140e24eb5: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v2889;

    // 0x140e24ecf: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2917;

    // 0x140e24f49: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t274;
    *(uint8_t*)0x7fff001fedb6 = t275;
    *(uint8_t*)0x7fff001fedb5 = t276;
    *(uint8_t*)0x7fff001fedb4 = t277;
    *(uint8_t*)0x7fff001fedb3 = t278;
    *(uint8_t*)0x7fff001fedb2 = t279;
    *(uint8_t*)0x7fff001fedb1 = t280;
    *(uint64_t*)0x7fff001fedb0 = v3068;

    // 0x140e24f5b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t281;
    *(uint8_t*)0x7fff001feda6 = t282;
    *(uint8_t*)0x7fff001feda5 = t283;
    *(uint8_t*)0x7fff001feda4 = t284;
    *(uint8_t*)0x7fff001feda3 = t285;
    *(uint8_t*)0x7fff001feda2 = t286;
    *(uint8_t*)0x7fff001feda1 = t287;
    *(uint64_t*)0x7fff001feda0 = v3083;

    // 0x140e24f6d: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t288;
    *(uint8_t*)0x7fff001fedae = t289;
    *(uint8_t*)0x7fff001fedad = t290;
    *(uint8_t*)0x7fff001fedac = t291;
    *(uint8_t*)0x7fff001fedab = t292;
    *(uint8_t*)0x7fff001fedaa = t293;
    *(uint8_t*)0x7fff001feda9 = t294;
    *(uint64_t*)0x7fff001feda8 = v3100;

    // 0x140e24f80: cmp r14, r11
    *(bytes<0>*)<sym> = 0xb3867521f1079f38;

    // 0x140e24f8b: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x39;
    *(uint8_t*)0x7fff001fed7e = 0xb1;
    *(uint8_t*)0x7fff001fed7d = 0x2b;
    *(uint8_t*)0x7fff001fed7c = 0x23;
    *(uint8_t*)0x7fff001fed7b = 0xd9;
    *(uint8_t*)0x7fff001fed7a = 0xd9;
    *(uint8_t*)0x7fff001fed79 = 0xbc;
    *(uint64_t*)0x7fff001fed78 = v3138;

    // 0x140e24f97: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t295;
    *(uint8_t*)0x7fff001fed8e = t296;
    *(uint8_t*)0x7fff001fed8d = t297;
    *(uint8_t*)0x7fff001fed8c = t298;
    *(uint8_t*)0x7fff001fed8b = t299;
    *(uint8_t*)0x7fff001fed8a = t300;
    *(uint8_t*)0x7fff001fed89 = t301;
    *(uint64_t*)0x7fff001fed88 = v3151;

    // 0x140e24fa3: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3164;

    // 0x140e24faf: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t302;
    *(uint8_t*)0x7fff001fedee = t303;
    *(uint8_t*)0x7fff001feded = t304;
    *(uint8_t*)0x7fff001fedec = t305;
    *(uint8_t*)0x7fff001fedeb = t306;
    *(uint8_t*)0x7fff001fedea = t307;
    *(uint8_t*)0x7fff001fede9 = t308;
    *(uint64_t*)0x7fff001fede8 = v3177;

    // 0x140e24fbb: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3190;

    // 0x140e24fca: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t309;
    *(uint8_t*)0x7fff001fed26 = t310;
    *(uint8_t*)0x7fff001fed25 = t311;
    *(uint8_t*)0x7fff001fed24 = t312;
    *(uint8_t*)0x7fff001fed23 = t313;
    *(uint8_t*)0x7fff001fed22 = t314;
    *(uint8_t*)0x7fff001fed21 = t315;
    *(uint64_t*)0x7fff001fed20 = v3203;

    // 0x140e24fd9: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3216;

    // 0x140e24fe5: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t316;
    *(uint8_t*)0x7fff001fed2e = t317;
    *(uint8_t*)0x7fff001fed2d = t318;
    *(uint8_t*)0x7fff001fed2c = t319;
    *(uint8_t*)0x7fff001fed2b = t320;
    *(uint8_t*)0x7fff001fed2a = t321;
    *(uint8_t*)0x7fff001fed29 = t322;
    *(uint64_t*)0x7fff001fed28 = v3229;

    // 0x140e24ff4: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t323;
    *(uint8_t*)0x7fff001fed86 = t324;
    *(uint8_t*)0x7fff001fed85 = t325;
    *(uint8_t*)0x7fff001fed84 = t326;
    *(uint8_t*)0x7fff001fed83 = t327;
    *(uint8_t*)0x7fff001fed82 = t328;
    *(uint8_t*)0x7fff001fed81 = t329;
    *(uint64_t*)0x7fff001fed80 = v3242;

    // 0x140e24ffb: mov r8d, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t330;

    // 0x140e25003: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t331;
    *(uint8_t*)0x7fff001fed1e = t332;
    *(uint8_t*)0x7fff001fed1d = t333;
    *(uint8_t*)0x7fff001fed1c = t334;
    *(uint8_t*)0x7fff001fed1b = t250;
    *(uint8_t*)0x7fff001fed1a = t251;
    *(uint8_t*)0x7fff001fed19 = t252;
    *(uint64_t*)0x7fff001fed18 = v3256;

    // 0x140e2501a: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t335;
    *(uint8_t*)0x7fff001fed16 = t336;
    *(uint8_t*)0x7fff001fed15 = t337;
    *(uint8_t*)0x7fff001fed14 = t338;
    *(uint8_t*)0x7fff001fed13 = t339;
    *(uint8_t*)0x7fff001fed12 = t340;
    *(uint8_t*)0x7fff001fed11 = t341;
    *(uint64_t*)0x7fff001fed10 = v3271;

    // 0x140e2502b: mov dword ptr [r11 + r9], r13d
    *(uint8_t*)0x7fff001ff053 = t342;
    *(uint8_t*)0x7fff001ff052 = t343;
    *(uint8_t*)0x7fff001ff051 = t344;
    *(uint8_t*)0x7fff001ff050 = t345;
    *(uint32_t*)0x7fff001ff050 = t346;

    // 0x140e2504b: mov qword ptr [r10 + r9], r11
    *(uint8_t*)0x7fff001ff04f = t347;
    *(uint8_t*)0x7fff001ff04e = t348;
    *(uint8_t*)0x7fff001ff04d = t349;
    *(uint8_t*)0x7fff001ff04c = t350;
    *(uint8_t*)0x7fff001ff04b = t351;
    *(uint8_t*)0x7fff001ff04a = t352;
    *(uint8_t*)0x7fff001ff049 = t353;
    *(uint64_t*)0x7fff001ff048 = v3329;

    // 0x140e2507a: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2968;

    // 0x140e2508e: mov dword ptr [rsi + r9], r13d
    *(uint8_t*)0x7fff001ff02b = t342;
    *(uint8_t*)0x7fff001ff02a = t343;
    *(uint8_t*)0x7fff001ff029 = t344;
    *(uint8_t*)0x7fff001ff028 = t345;
    *(uint32_t*)0x7fff001ff028 = t346;

    // 0x140e250fa: mov qword ptr [r10 + rsi], r9
    *(uint8_t*)0x7fff001ff027 = t354;
    *(uint8_t*)0x7fff001ff026 = t355;
    *(uint8_t*)0x7fff001ff025 = t356;
    *(uint8_t*)0x7fff001ff024 = t357;
    *(uint8_t*)0x7fff001ff023 = t358;
    *(uint8_t*)0x7fff001ff022 = t359;
    *(uint8_t*)0x7fff001ff021 = t360;
    *(uint64_t*)0x7fff001ff020 = v3535;

    // 0x140e2516e: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3658;

    // 0x140e25187: mov dword ptr [r10 + r9], ebx
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x20;
    *(uint32_t*)0x7fff001ff040 = 0x20;

    // 0x140e2520d: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3136;

    // 0x140e25215: mov dword ptr [r11 + r9], ebx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x140e2524d: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3942;

    // 0x140e252bb: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4027;

    // 0x140e252c2: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t361;
    *(uint8_t*)0x7fff001fee2e = t362;
    *(uint8_t*)0x7fff001fee2d = t363;
    *(uint8_t*)0x7fff001fee2c = t364;
    *(uint8_t*)0x7fff001fee2b = t365;
    *(uint8_t*)0x7fff001fee2a = t366;
    *(uint8_t*)0x7fff001fee29 = t367;
    *(uint64_t*)0x7fff001fee28 = v4090;

    // 0x140e252d6: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x140e253bb: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4380;

    // 0x140e2541e: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x20;

    // 0x140e2542b: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x140e25432: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x65;
    *(uint8_t*)0x7fff001fed46 = 0x4;
    *(uint8_t*)0x7fff001fed45 = 0x6e;
    *(uint8_t*)0x7fff001fed44 = 0xe5;
    *(uint8_t*)0x7fff001fed43 = 0xae;
    *(uint8_t*)0x7fff001fed42 = 0x65;
    *(uint8_t*)0x7fff001fed41 = 0xcc;
    *(uint64_t*)0x7fff001fed40 = v4527;

    // 0x140e25446: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0xd8;
    *(uint8_t*)0x7fff001fede6 = 0x2b;
    *(uint8_t*)0x7fff001fede5 = 0x4b;
    *(uint8_t*)0x7fff001fede4 = 0x4e;
    *(uint8_t*)0x7fff001fede3 = 0x7f;
    *(uint8_t*)0x7fff001fede2 = 0x6b;
    *(uint8_t*)0x7fff001fede1 = 0x23;
    *(uint64_t*)0x7fff001fede0 = v4547;

    // 0x140e25452: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4568;

    // 0x140e2548d: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t368;
    *(uint8_t*)0x7fff001fed4e = t369;
    *(uint8_t*)0x7fff001fed4d = t370;
    *(uint8_t*)0x7fff001fed4c = t371;
    *(uint8_t*)0x7fff001fed4b = t372;
    *(uint8_t*)0x7fff001fed4a = t373;
    *(uint8_t*)0x7fff001fed49 = t374;
    *(uint64_t*)0x7fff001fed48 = v4643;

    // 0x140e2549b: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4670;

    // 0x140e254a7: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4687;

    // 0x140e254b2: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4714;

    // 0x140e254f4: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001fee27 = 0xd8;
    *(uint8_t*)0x7fff001fee26 = 0x2b;
    *(uint8_t*)0x7fff001fee25 = 0x4b;
    *(uint8_t*)0x7fff001fee24 = 0x4e;
    *(uint8_t*)0x7fff001fee23 = 0x7f;
    *(uint8_t*)0x7fff001fee22 = 0x6b;
    *(uint8_t*)0x7fff001fee21 = 0x23;
    *(uint64_t*)0x7fff001fee20 = v4547;

    // 0x140e2550e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xde7803cfeb5ab3b9;

    // 0x140e25549: mov ecx, edx
    *(bytes<0>*)<sym> = t375;

    // 0x140e25552: mov dword ptr [r10 + rcx], esi
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x3;
    *(uint32_t*)0x7fff001ff030 = 0x3;

    // 0x140e2555c: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4903;

    // 0x140e2558d: mov ecx, edx
    *(bytes<0>*)<sym> = t376;

    // 0x140e255cd: mov ecx, edx
    *(bytes<0>*)<sym> = t377;

    // 0x140e255ff: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5090;

    // 0x140e25641: mov ecx, edx
    *(bytes<0>*)<sym> = t378;

    // 0x140e2565f: cmp rbx, rax
    *(bytes<0>*)<sym> = t379;

    // 0x140e2566a: movzx eax, cl
    *(bytes<0>*)<sym> = t380;
    *(bytes<0>*)<sym> = t381;

    // 0x140e2566d: and edx, eax
    *(bytes<0>*)<sym> = t382;

    // 0x140e2566f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t383;
    *(uint8_t*)0x7fff001fee0e = t384;
    *(uint8_t*)0x7fff001fee0d = t385;
    *(uint8_t*)0x7fff001fee0c = t386;
    *(uint8_t*)0x7fff001fee0b = t387;
    *(uint8_t*)0x7fff001fee0a = t388;
    *(uint8_t*)0x7fff001fee09 = t389;
    *(uint64_t*)0x7fff001fee08 = v5224;

    // 0x140e2569a: mov ecx, edx
    *(bytes<0>*)<sym> = t390;

    // 0x140e256ac: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t391;
    *(uint8_t*)0x7fff001fed76 = t392;
    *(uint8_t*)0x7fff001fed75 = t393;
    *(uint8_t*)0x7fff001fed74 = t394;
    *(uint8_t*)0x7fff001fed73 = t395;
    *(uint8_t*)0x7fff001fed72 = t396;
    *(uint8_t*)0x7fff001fed71 = t397;
    *(uint64_t*)0x7fff001fed70 = v5307;

    // 0x140e256b6: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5118;

    // 0x140e2578a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t398;
    *(uint8_t*)0x7fff001fedce = t399;
    *(uint8_t*)0x7fff001fedcd = t400;
    *(uint8_t*)0x7fff001fedcc = t401;
    *(uint8_t*)0x7fff001fedcb = t402;
    *(uint8_t*)0x7fff001fedca = t403;
    *(uint8_t*)0x7fff001fedc9 = t404;
    *(uint64_t*)0x7fff001fedc8 = v5575;

    // 0x140e257b2: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5623;

    // 0x140e25802: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7a48e8402f3afbce;

    // 0x140e2583d: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5787;

    // 0x140e2584b: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t405;
    *(uint8_t*)0x7fff001fed6e = t406;
    *(uint8_t*)0x7fff001fed6d = t407;
    *(uint8_t*)0x7fff001fed6c = t408;
    *(uint8_t*)0x7fff001fed6b = t409;
    *(uint8_t*)0x7fff001fed6a = t410;
    *(uint8_t*)0x7fff001fed69 = t411;
    *(uint64_t*)0x7fff001fed68 = v5621;

    // 0x140e25855: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5636;

    // 0x140e25870: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5871;

    // 0x140e2587b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5886;

    // 0x140e258c3: mov ecx, edx
    *(bytes<0>*)<sym> = t412;

    // 0x140e258ee: mov ecx, edx
    *(bytes<0>*)<sym> = t413;

    // 0x140e25924: mov ecx, edx
    *(bytes<0>*)<sym> = t414;

    // 0x140e2595a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6147;

    // 0x140e2599b: mov ecx, edx
    *(bytes<0>*)<sym> = t415;

    // 0x140e259a8: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6175;

    // 0x140e259c5: cmp r15, rcx
    *(bytes<0>*)<sym> = t416;

    // 0x140e259ee: mov ecx, edx
    *(bytes<0>*)<sym> = t417;

    // 0x140e259f9: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6330;

    // 0x140e25a14: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t418;
    *(uint8_t*)0x7fff001fedd6 = t419;
    *(uint8_t*)0x7fff001fedd5 = t420;
    *(uint8_t*)0x7fff001fedd4 = t421;
    *(uint8_t*)0x7fff001fedd3 = t422;
    *(uint8_t*)0x7fff001fedd2 = t423;
    *(uint8_t*)0x7fff001fedd1 = t424;
    *(uint64_t*)0x7fff001fedd0 = v6368;

    // 0x140e25a4b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x39;
    *(uint8_t*)0x7fff001fedde = 0xb1;
    *(uint8_t*)0x7fff001feddd = 0x2b;
    *(uint8_t*)0x7fff001feddc = 0x23;
    *(uint8_t*)0x7fff001feddb = 0xd9;
    *(uint8_t*)0x7fff001fedda = 0xd9;
    *(uint8_t*)0x7fff001fedd9 = 0xbc;
    *(uint64_t*)0x7fff001fedd8 = v6433;

    // 0x140e25a74: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t425;
    *(uint8_t*)0x7fff001fee2e = t426;
    *(uint8_t*)0x7fff001fee2d = t427;
    *(uint8_t*)0x7fff001fee2c = t428;
    *(uint8_t*)0x7fff001fee2b = t429;
    *(uint8_t*)0x7fff001fee2a = t430;
    *(uint8_t*)0x7fff001fee29 = t431;
    *(uint64_t*)0x7fff001fee28 = v6498;

    // 0x140e25ab0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t432;
    *(uint8_t*)0x7fff001fedb6 = t433;
    *(uint8_t*)0x7fff001fedb5 = t434;
    *(uint8_t*)0x7fff001fedb4 = t435;
    *(uint8_t*)0x7fff001fedb3 = t436;
    *(uint8_t*)0x7fff001fedb2 = t437;
    *(uint8_t*)0x7fff001fedb1 = t438;
    *(uint64_t*)0x7fff001fedb0 = v6554;

    // 0x140e25ae3: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xda;
    *(uint8_t*)0x7fff001fedae = 0x2d;
    *(uint8_t*)0x7fff001fedad = 0x30;
    *(uint8_t*)0x7fff001fedac = 0xc9;
    *(uint8_t*)0x7fff001fedab = 0x16;
    *(uint8_t*)0x7fff001fedaa = 0xb8;
    *(uint8_t*)0x7fff001feda9 = 0x81;
    *(uint64_t*)0x7fff001feda8 = v6604;

    // 0x140e25af7: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x59;
    *(uint8_t*)0x7fff001feda6 = 0x44;
    *(uint8_t*)0x7fff001feda5 = 0x4a;
    *(uint8_t*)0x7fff001feda4 = 0x36;
    *(uint8_t*)0x7fff001feda3 = 0xb5;
    *(uint8_t*)0x7fff001feda2 = 0xdc;
    *(uint8_t*)0x7fff001feda1 = 0x9c;
    *(uint64_t*)0x7fff001feda0 = v6624;

    // 0x140e25b59: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x12;
    *(uint8_t*)0x7fff001fedfe = 0xdb;
    *(uint8_t*)0x7fff001fedfd = 0xd1;
    *(uint8_t*)0x7fff001fedfc = 0xb0;
    *(uint8_t*)0x7fff001fedfb = 0x3e;
    *(uint8_t*)0x7fff001fedfa = 0xd8;
    *(uint8_t*)0x7fff001fedf9 = 0x4b;
    *(uint64_t*)0x7fff001fedf8 = v6710;

    // 0x140e25b81: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t439;
    *(uint8_t*)0x7fff001fed9e = t440;
    *(uint8_t*)0x7fff001fed9d = t441;
    *(uint8_t*)0x7fff001fed9c = t442;
    *(uint8_t*)0x7fff001fed9b = t443;
    *(uint8_t*)0x7fff001fed9a = t444;
    *(uint8_t*)0x7fff001fed99 = t445;
    *(uint64_t*)0x7fff001fed98 = v6774;

    // 0x140e25bc6: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t446;
    *(uint8_t*)0x7fff001fee46 = t447;
    *(uint8_t*)0x7fff001fee45 = t448;
    *(uint8_t*)0x7fff001fee44 = t449;
    *(uint8_t*)0x7fff001fee43 = t450;
    *(uint8_t*)0x7fff001fee42 = t451;
    *(uint8_t*)0x7fff001fee41 = t452;
    *(uint64_t*)0x7fff001fee40 = v6883;

    // 0x140e25bc9: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t453;
    *(uint8_t*)0x7fff001fee4e = t454;
    *(uint8_t*)0x7fff001fee4d = t455;
    *(uint8_t*)0x7fff001fee4c = t456;
    *(uint8_t*)0x7fff001fee4b = t457;
    *(uint8_t*)0x7fff001fee4a = t458;
    *(uint8_t*)0x7fff001fee49 = t459;
    *(uint64_t*)0x7fff001fee48 = v6873;

    // 0x140e25c0a: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t460;
    *(uint8_t*)0x7fff001fee76 = t461;
    *(uint8_t*)0x7fff001fee75 = t462;
    *(uint8_t*)0x7fff001fee74 = t463;
    *(uint8_t*)0x7fff001fee73 = t464;
    *(uint8_t*)0x7fff001fee72 = t465;
    *(uint8_t*)0x7fff001fee71 = t466;
    *(uint64_t*)0x7fff001fee70 = v6985;

    // 0x140e25c34: mov qword ptr [r9 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t467;
    *(uint8_t*)0x7fff001feeee = t468;
    *(uint8_t*)0x7fff001feeed = t469;
    *(uint8_t*)0x7fff001feeec = t470;
    *(uint8_t*)0x7fff001feeeb = t471;
    *(uint8_t*)0x7fff001feeea = t472;
    *(uint8_t*)0x7fff001feee9 = t473;
    *(uint64_t*)0x7fff001feee8 = v7022;

    // 0x140e25c9d: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t474;
    *(uint8_t*)0x7fff001fef2e = t475;
    *(uint8_t*)0x7fff001fef2d = t476;
    *(uint8_t*)0x7fff001fef2c = t477;
    *(uint8_t*)0x7fff001fef2b = t478;
    *(uint8_t*)0x7fff001fef2a = t479;
    *(uint8_t*)0x7fff001fef29 = t480;
    *(uint64_t*)0x7fff001fef28 = v7151;

    // 0x140e25cc2: mov qword ptr [r9 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t481;
    *(uint8_t*)0x7fff001fef3e = t482;
    *(uint8_t*)0x7fff001fef3d = t483;
    *(uint8_t*)0x7fff001fef3c = t484;
    *(uint8_t*)0x7fff001fef3b = t485;
    *(uint8_t*)0x7fff001fef3a = t486;
    *(uint8_t*)0x7fff001fef39 = t487;
    *(uint64_t*)0x7fff001fef38 = v7194;

    // 0x140e25d30: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t488;
    *(uint8_t*)0x7fff001fef46 = t489;
    *(uint8_t*)0x7fff001fef45 = t490;
    *(uint8_t*)0x7fff001fef44 = t491;
    *(uint8_t*)0x7fff001fef43 = t492;
    *(uint8_t*)0x7fff001fef42 = t493;
    *(uint8_t*)0x7fff001fef41 = t494;
    *(uint64_t*)0x7fff001fef40 = v7339;

    // 0x140e25d96: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t495;
    *(uint8_t*)0x7fff001fefb6 = t496;
    *(uint8_t*)0x7fff001fefb5 = t497;
    *(uint8_t*)0x7fff001fefb4 = t498;
    *(uint8_t*)0x7fff001fefb3 = t499;
    *(uint8_t*)0x7fff001fefb2 = t500;
    *(uint8_t*)0x7fff001fefb1 = t501;
    *(uint64_t*)0x7fff001fefb0 = v7464;

    // 0x140e25de8: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t502;
    *(uint8_t*)0x7fff001fefde = t503;
    *(uint8_t*)0x7fff001fefdd = t504;
    *(uint8_t*)0x7fff001fefdc = t505;
    *(uint8_t*)0x7fff001fefdb = t506;
    *(uint8_t*)0x7fff001fefda = t507;
    *(uint8_t*)0x7fff001fefd9 = t508;
    *(uint64_t*)0x7fff001fefd8 = v7556;

    // 0x140e25e14: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x48;
    *(uint8_t*)0x7fff001fefe1 = 0x86;
    *(uint64_t*)0x7fff001fefe0 = v7603;

    // 0x1403c5aa2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x5a;
    *(uint64_t*)0x7fff001fee38 = 0x1403c5aa7;

    // 0x1403c5aaf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x5a;
    *(uint64_t*)0x7fff001feff8 = 0x1403c5ab3;

    // 0x16f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
