# Devirtualized pseudocode — chain driver_14040bf04

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040bf04` |
| seed | `0x6d40fbcebd245666` |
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
| constant-only writes before fold | 7096 |
| constant-only writes after fold  | 7096 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 6535 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x16f2
```

## CSE common sub-expressions

```
    t1 = (v3068 * v3081)
    t2 = (v3098 + v3083)
    t3 = zext<?>(v3255)
    t4 = (v3315 - v3269)
    t5 = (v3325 + v3269)
    t6 = (v3521 - v3269)
    t7 = (v3531 + v3269)
    t8 = (v4041 - v4043)
    t9 = (v3269 - v4043)
   t10 = (v4053 - v4061)
   t11 = (v4073 + v4061)
   t12 = (v4639 + v2782)
   t13 = (v4641 + 0xfffffffffffffff0)
   t14 = -(v4639)
   t15 = (v4847 ^ v4843)
   t16 = (v4849 * v4843)
   t17 = (v4860 >> 0x3c)
   t18 = (v4869 >> 0x22)
   t19 = zext<?>(v4882)
   t20 = (v4875 >> (zext<64>(extract<7:0>(v4862)) & 0x3f))
   t21 = (v4885 ^ v4856)
   t22 = (v4921 * v4843)
   t23 = (v4934 ^ v4932)
   t24 = (v4936 * v4932)
   t25 = (v4947 >> 0x3c)
   t26 = (v4956 >> 0x22)
   t27 = zext<?>(v4969)
   t28 = (v4962 >> (zext<64>(extract<7:0>(v4949)) & 0x3f))
   t29 = (v4972 ^ v4943)
   t30 = (v4979 * v4932)
   t31 = (v4986 ^ v4928)
   t32 = (v4997 ^ v4990)
   t33 = (v5008 ^ v5006)
   t34 = (v5010 * v5006)
   t35 = (v5021 >> 0x3c)
   t36 = (v5030 >> 0x22)
   t37 = zext<?>(v5041)
   t38 = (v5034 >> (zext<64>(extract<7:0>(v5023)) & 0x3f))
   t39 = (v5044 ^ v5017)
   t40 = (v5051 * v5006)
   t41 = (v5058 ^ v4928)
   t42 = (v5069 ^ v5062)
   t43 = (v5071 | v4999)
   t44 = concat(extract<63:8>(v5124), ((v5129 == 1) ? 0x1 : 0x0))
   t45 = (v5135 ^ v5133)
   t46 = (v5137 * v5133)
   t47 = (v5148 >> 0x3c)
   t48 = (v5157 >> 0x22)
   t49 = zext<?>(v5168)
   t50 = (v5161 >> (zext<64>(extract<7:0>(v5150)) & 0x3f))
   t51 = (v5171 ^ v5144)
   t52 = (v5178 * v5133)
   t53 = concat(0x0, (0x1 & ((v5129 == 1) ? 0x1 : 0x0)))
   t54 = (v5185 ^ v4928)
   t55 = concat(0x0, ((v5213 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v5220)
   t57 = zext<?>(v5223)
   t58 = (v5244 ^ v5242)
   t59 = (v5246 * v5242)
   t60 = (v5257 >> 0x3c)
   t61 = (v5266 >> 0x22)
   t62 = zext<?>(v5279)
   t63 = (v5272 >> (zext<64>(extract<7:0>(v5259)) & 0x3f))
   t64 = (v5282 ^ v5268)
   t65 = (v5289 * v5242)
   t66 = (v5296 ^ v4928)
   t67 = (v5339 - v5120)
   t68 = (v5412 + v5341)
   t69 = (v5414 * v5224)
   t70 = (v5601 + v5575)
   t71 = (v5611 - v5603)
   t72 = (v5816 - v5621)
   t73 = (v5834 - v5636)
   t74 = (v5861 + v5853)
   t75 = (v5899 - v5621)
   t76 = (v5901 - v5886)
   t77 = (v5921 ^ v5917)
   t78 = (v5923 * v5917)
   t79 = (v5934 >> 0x3c)
   t80 = (v5960 >> 0x8)
   t81 = zext<?>(v5971)
   t82 = (v5964 >> (zext<64>(extract<7:0>(v5936)) & 0x3f))
   t83 = (v5974 ^ v5930)
   t84 = (v5990 ^ v5988)
   t85 = (v5992 * v5988)
   t86 = (v6003 >> 0x3c)
   t87 = (v6012 >> 0x8)
   t88 = zext<?>(v6023)
   t89 = (v6016 >> (zext<64>(extract<7:0>(v6005)) & 0x3f))
   t90 = (v5981 * v5917)
   t91 = (v6026 ^ v5999)
   t92 = (v6037 * v5988)
   t93 = (v6044 ^ v6033)
   t94 = (v6057 ^ v6055)
   t95 = (v6059 * v6055)
   t96 = (v6070 >> 0x3c)
   t97 = (v6079 >> 0x8)
   t98 = zext<?>(v6090)
   t99 = (v6083 >> (zext<64>(extract<7:0>(v6072)) & 0x3f))
  t100 = (v6100 ^ v6048)
  t101 = (v6093 ^ v6066)
  t102 = (v6109 * v6055)
  t103 = (v6116 ^ v6033)
  t104 = (v6127 ^ v6120)
  t105 = (v6129 | v6102)
  t106 = concat(0xacc65516276293, ((v6169 == 1) ? 0x1 : 0x0))
  t107 = (v6181 ^ v6179)
  t108 = (v6183 * v6179)
  t109 = (v6194 >> 0x3c)
  t110 = (v6203 >> 0x8)
  t111 = zext<?>(v6214)
  t112 = (v6207 >> (zext<64>(extract<7:0>(v6196)) & 0x3f))
  t113 = (v6217 ^ v6190)
  t114 = (v6246 * v6179)
  t115 = (v6253 ^ v6033)
  t116 = concat(0x0, ((v6279 == 1) ? 0x1 : 0x0))
  t117 = (v5919 ^ v6285)
  t118 = (v6287 * v6285)
  t119 = (v6298 >> 0x3c)
  t120 = (v6307 >> 0x8)
  t121 = zext<?>(v6318)
  t122 = (v6311 >> (zext<64>(extract<7:0>(v6300)) & 0x3f))
  t123 = (v6321 ^ v6294)
  t124 = (v6348 * v6285)
  t125 = (v6355 ^ v6033)
  t126 = (v6366 + v6359)
  t127 = (v6359 - v5621)
  t128 = (v6387 - v5636)
  t129 = (v6419 + v6411)
  t130 = (v6452 + v5575)
  t131 = (v6460 + v5886)
  t132 = (v6484 + v6476)
  t133 = (v6517 * v6519)
  t134 = (v6527 * v6519)
  t135 = (v6521 + v6542)
  t136 = (v6534 - v6542)
  t137 = (v6573 + v3164)
  t138 = (v6575 - v6542)
  t139 = (v6660 + v5307)
  t140 = (v6685 | v6540)
  t141 = (v6725 | v6683)
  t142 = (v6732 | v6683)
  t143 = (v6662 * v6683)
  t144 = (v6766 * v6683)
  t145 = (v6683 * v6789)
  t146 = (v6546 + v6791)
  t147 = (v6583 - v6791)
  t148 = (v6789 - v6791)
  t149 = (v6795 + v6819)
  t150 = (v6811 - v6819)
  t151 = (v6907 - v6909)
  t152 = (v6919 * v6911)
  t153 = (v6909 + v6921)
  t154 = (v6927 - v6921)
  t155 = (v6911 - v6921)
  t156 = (v6935 + v6961)
  t157 = (v6951 - v6961)
  t158 = (v7004 * v6848)
  t159 = (v7010 + v7006)
  t160 = (v7012 * v7020)
  t161 = (v7045 - v7037)
  t162 = (v7047 + v7055)
  t163 = (v7065 * v7057)
  t164 = (v7075 - v7067)
  t165 = (v7091 + v7083)
  t166 = (v7057 - v7067)
  t167 = (v7105 - v7101)
  t168 = (v7067 + v7123)
  t169 = (v7131 + v7101)
  t170 = (v7170 - v7037)
  t171 = (v7172 + v7180)
  t172 = (v6855 * v7182)
  t173 = (v7190 + v7123)
  t174 = (v7213 * v7215)
  t175 = (v7215 * v7221)
  t176 = (v7221 * v7227)
  t177 = (v7229 + v7217)
  t178 = (v7255 + v7227)
  t179 = (v6687 * v7263)
  t180 = (v7271 + v7287)
  t181 = (v7279 - v7287)
  t182 = (v7263 - v7287)
  t183 = (v7291 + v7315)
  t184 = (v7307 - v7315)
  t185 = (v7358 - v7360)
  t186 = (v7370 + v7362)
  t187 = (v6739 * v7372)
  t188 = (v7386 - v7380)
  t189 = (v7404 + v7402)
  t190 = (v7372 - v7380)
  t191 = (v7418 - v7414)
  t192 = (v7380 + v7360)
  t193 = (v7438 + v7414)
  t194 = (v7454 + v7446)
  t195 = (v7485 - v6760)
  t196 = (v7495 - v7493)
  t197 = (v7511 + v7503)
  t198 = (v6760 + v6433)
  t199 = (v7529 + v7521)
  t200 = (v7622 - v7624)
  t201 = (v7634 + v7626)
  t202 = (v7626 - v7644)
  t203 = (v7656 + v7648)
  t204 = (v7680 + v7678)
  t205 = (v7694 + v7624)
  t206 = (v7702 + v7644)
  t207 = (v7734 + v7726)
  t208 = (v7736 + v6498)
  t209 = extract<63:56>(v2048)
  t210 = extract<55:48>(v2048)
  t211 = extract<47:40>(v2048)
  t212 = extract<39:32>(v2048)
  t213 = extract<31:24>(v2048)
  t214 = extract<23:16>(v2048)
  t215 = extract<15:8>(v2048)
  t216 = extract<63:56>(v2050)
  t217 = extract<55:48>(v2050)
  t218 = extract<47:40>(v2050)
  t219 = extract<39:32>(v2050)
  t220 = extract<31:24>(v2050)
  t221 = extract<23:16>(v2050)
  t222 = extract<15:8>(v2050)
  t223 = extract<63:56>(v2054)
  t224 = extract<55:48>(v2054)
  t225 = extract<47:40>(v2054)
  t226 = extract<39:32>(v2054)
  t227 = extract<31:24>(v2054)
  t228 = extract<23:16>(v2054)
  t229 = extract<15:8>(v2054)
  t230 = extract<63:56>(v2058)
  t231 = extract<55:48>(v2058)
  t232 = extract<47:40>(v2058)
  t233 = extract<39:32>(v2058)
  t234 = extract<31:24>(v2058)
  t235 = extract<23:16>(v2058)
  t236 = extract<15:8>(v2058)
  t237 = extract<63:56>(v2056)
  t238 = extract<55:48>(v2056)
  t239 = extract<47:40>(v2056)
  t240 = extract<39:32>(v2056)
  t241 = extract<31:24>(v2056)
  t242 = extract<23:16>(v2056)
  t243 = extract<15:8>(v2056)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2053)
  t252 = extract<55:48>(v2053)
  t253 = extract<47:40>(v2053)
  t254 = extract<39:32>(v2053)
  t255 = extract<31:24>(v2053)
  t256 = extract<23:16>(v2053)
  t257 = extract<15:8>(v2053)
  t258 = extract<63:56>(v2055)
  t259 = extract<55:48>(v2055)
  t260 = extract<47:40>(v2055)
  t261 = extract<39:32>(v2055)
  t262 = extract<31:24>(v2055)
  t263 = extract<23:16>(v2055)
  t264 = extract<15:8>(v2055)
  t265 = extract<63:56>(v2057)
  t266 = extract<55:48>(v2057)
  t267 = extract<47:40>(v2057)
  t268 = extract<39:32>(v2057)
  t269 = extract<31:24>(v2057)
  t270 = extract<23:16>(v2057)
  t271 = extract<15:8>(v2057)
  t272 = extract<63:56>(v2403)
  t273 = extract<55:48>(v2403)
  t274 = extract<47:40>(v2403)
  t275 = extract<39:32>(v2403)
  t276 = extract<31:24>(v2403)
  t277 = extract<23:16>(v2403)
  t278 = extract<15:8>(v2403)
  t279 = extract<63:56>(v2059)
  t280 = extract<55:48>(v2059)
  t281 = extract<47:40>(v2059)
  t282 = extract<39:32>(v2059)
  t283 = extract<31:24>(v2059)
  t284 = extract<23:16>(v2059)
  t285 = extract<15:8>(v2059)
  t286 = extract<63:56>(v2049)
  t287 = extract<55:48>(v2049)
  t288 = extract<47:40>(v2049)
  t289 = extract<39:32>(v2049)
  t290 = extract<31:24>(v2049)
  t291 = extract<23:16>(v2049)
  t292 = extract<15:8>(v2049)
  t293 = extract<63:56>(v3068)
  t294 = extract<55:48>(v3068)
  t295 = extract<47:40>(v3068)
  t296 = extract<39:32>(v3068)
  t297 = extract<31:24>(v3068)
  t298 = extract<23:16>(v3068)
  t299 = extract<15:8>(v3068)
  t300 = extract<63:56>(v3083)
  t301 = extract<55:48>(v3083)
  t302 = extract<47:40>(v3083)
  t303 = extract<39:32>(v3083)
  t304 = extract<31:24>(v3083)
  t305 = extract<23:16>(v3083)
  t306 = extract<15:8>(v3083)
  t307 = extract<63:56>(v3100)
  t308 = extract<55:48>(v3100)
  t309 = extract<47:40>(v3100)
  t310 = extract<39:32>(v3100)
  t311 = extract<31:24>(v3100)
  t312 = extract<23:16>(v3100)
  t313 = extract<15:8>(v3100)
  t314 = extract<63:56>(v3151)
  t315 = extract<55:48>(v3151)
  t316 = extract<47:40>(v3151)
  t317 = extract<39:32>(v3151)
  t318 = extract<31:24>(v3151)
  t319 = extract<23:16>(v3151)
  t320 = extract<15:8>(v3151)
  t321 = extract<63:56>(v3177)
  t322 = extract<55:48>(v3177)
  t323 = extract<47:40>(v3177)
  t324 = extract<39:32>(v3177)
  t325 = extract<31:24>(v3177)
  t326 = extract<23:16>(v3177)
  t327 = extract<15:8>(v3177)
  t328 = extract<63:56>(v3203)
  t329 = extract<55:48>(v3203)
  t330 = extract<47:40>(v3203)
  t331 = extract<39:32>(v3203)
  t332 = extract<31:24>(v3203)
  t333 = extract<23:16>(v3203)
  t334 = extract<15:8>(v3203)
  t335 = extract<63:56>(v3229)
  t336 = extract<55:48>(v3229)
  t337 = extract<47:40>(v3229)
  t338 = extract<39:32>(v3229)
  t339 = extract<31:24>(v3229)
  t340 = extract<23:16>(v3229)
  t341 = extract<15:8>(v3229)
  t342 = extract<63:56>(v3242)
  t343 = extract<55:48>(v3242)
  t344 = extract<47:40>(v3242)
  t345 = extract<39:32>(v3242)
  t346 = extract<31:24>(v3242)
  t347 = extract<23:16>(v3242)
  t348 = extract<15:8>(v3242)
  t349 = extract<31:0>(v2057)
  t350 = extract<63:56>(v3256)
  t351 = extract<55:48>(v3256)
  t352 = extract<47:40>(v3256)
  t353 = extract<39:32>(v3256)
  t354 = extract<63:56>(v3271)
  t355 = extract<55:48>(v3271)
  t356 = extract<47:40>(v3271)
  t357 = extract<39:32>(v3271)
  t358 = extract<31:24>(v3271)
  t359 = extract<23:16>(v3271)
  t360 = extract<15:8>(v3271)
  t361 = extract<31:24>(v3269)
  t362 = extract<23:16>(v3269)
  t363 = extract<15:8>(v3269)
  t364 = extract<31:0>(v3269)
  t365 = extract<63:56>(v3329)
  t366 = extract<55:48>(v3329)
  t367 = extract<47:40>(v3329)
  t368 = extract<39:32>(v3329)
  t369 = extract<31:24>(v3329)
  t370 = extract<23:16>(v3329)
  t371 = extract<15:8>(v3329)
  t372 = extract<63:56>(v3535)
  t373 = extract<55:48>(v3535)
  t374 = extract<47:40>(v3535)
  t375 = extract<39:32>(v3535)
  t376 = extract<31:24>(v3535)
  t377 = extract<23:16>(v3535)
  t378 = extract<15:8>(v3535)
  t379 = extract<63:56>(v4090)
  t380 = extract<55:48>(v4090)
  t381 = extract<47:40>(v4090)
  t382 = extract<39:32>(v4090)
  t383 = extract<31:24>(v4090)
  t384 = extract<23:16>(v4090)
  t385 = extract<15:8>(v4090)
  t386 = extract<63:56>(v4643)
  t387 = extract<55:48>(v4643)
  t388 = extract<47:40>(v4643)
  t389 = extract<39:32>(v4643)
  t390 = extract<31:24>(v4643)
  t391 = extract<23:16>(v4643)
  t392 = extract<15:8>(v4643)
  t393 = extract<31:0>(v4862)
  t394 = extract<31:0>(v4949)
  t395 = extract<31:0>(v5023)
  t396 = extract<31:0>(v5150)
  t397 = (v5198 - v5205)
  t398 = (0x1 & ((v5129 == 1) ? 0x1 : 0x0))
  t399 = zext<?>(v5219)
  t400 = (extract<31:0>(v5217) & v5220)
  t401 = extract<63:56>(v5224)
  t402 = extract<55:48>(v5224)
  t403 = extract<47:40>(v5224)
  t404 = extract<39:32>(v5224)
  t405 = extract<31:24>(v5223)
  t406 = extract<23:16>(v5223)
  t407 = extract<15:8>(v5223)
  t408 = extract<31:0>(v5259)
  t409 = extract<63:56>(v5307)
  t410 = extract<55:48>(v5307)
  t411 = extract<47:40>(v5307)
  t412 = extract<39:32>(v5307)
  t413 = extract<31:24>(v5307)
  t414 = extract<23:16>(v5307)
  t415 = extract<15:8>(v5307)
  t416 = extract<63:56>(v5575)
  t417 = extract<55:48>(v5575)
  t418 = extract<47:40>(v5575)
  t419 = extract<39:32>(v5575)
  t420 = extract<31:24>(v5575)
  t421 = extract<23:16>(v5575)
  t422 = extract<15:8>(v5575)
  t423 = extract<63:56>(v5621)
  t424 = extract<55:48>(v5621)
  t425 = extract<47:40>(v5621)
  t426 = extract<39:32>(v5621)
  t427 = extract<31:24>(v5621)
  t428 = extract<23:16>(v5621)
  t429 = extract<15:8>(v5621)
  t430 = extract<63:56>(v5636)
  t431 = extract<55:48>(v5636)
  t432 = extract<47:40>(v5636)
  t433 = extract<39:32>(v5636)
  t434 = extract<31:24>(v5636)
  t435 = extract<23:16>(v5636)
  t436 = extract<15:8>(v5636)
  t437 = extract<63:56>(v5886)
  t438 = extract<55:48>(v5886)
  t439 = extract<47:40>(v5886)
  t440 = extract<39:32>(v5886)
  t441 = extract<31:24>(v5886)
  t442 = extract<23:16>(v5886)
  t443 = extract<15:8>(v5886)
  t444 = extract<31:0>(v5936)
  t445 = extract<31:0>(v6005)
  t446 = extract<31:0>(v6072)
  t447 = extract<31:0>(v6196)
  t448 = (v6257 - v6264)
  t449 = extract<31:0>(v6300)
  t450 = extract<63:56>(v6368)
  t451 = extract<55:48>(v6368)
  t452 = extract<47:40>(v6368)
  t453 = extract<39:32>(v6368)
  t454 = extract<31:24>(v6368)
  t455 = extract<23:16>(v6368)
  t456 = extract<15:8>(v6368)
  t457 = extract<63:56>(v6498)
  t458 = extract<55:48>(v6498)
  t459 = extract<47:40>(v6498)
  t460 = extract<39:32>(v6498)
  t461 = extract<31:24>(v6498)
  t462 = extract<23:16>(v6498)
  t463 = extract<15:8>(v6498)
  t464 = extract<63:56>(v6554)
  t465 = extract<55:48>(v6554)
  t466 = extract<47:40>(v6554)
  t467 = extract<39:32>(v6554)
  t468 = extract<31:24>(v6554)
  t469 = extract<23:16>(v6554)
  t470 = extract<15:8>(v6554)
  t471 = extract<63:56>(v6774)
  t472 = extract<55:48>(v6774)
  t473 = extract<47:40>(v6774)
  t474 = extract<39:32>(v6774)
  t475 = extract<31:24>(v6774)
  t476 = extract<23:16>(v6774)
  t477 = extract<15:8>(v6774)
  t478 = extract<63:56>(v6883)
  t479 = extract<55:48>(v6883)
  t480 = extract<47:40>(v6883)
  t481 = extract<39:32>(v6883)
  t482 = extract<31:24>(v6883)
  t483 = extract<23:16>(v6883)
  t484 = extract<15:8>(v6883)
  t485 = extract<63:56>(v6873)
  t486 = extract<55:48>(v6873)
  t487 = extract<47:40>(v6873)
  t488 = extract<39:32>(v6873)
  t489 = extract<31:24>(v6873)
  t490 = extract<23:16>(v6873)
  t491 = extract<15:8>(v6873)
  t492 = extract<63:56>(v6985)
  t493 = extract<55:48>(v6985)
  t494 = extract<47:40>(v6985)
  t495 = extract<39:32>(v6985)
  t496 = extract<31:24>(v6985)
  t497 = extract<23:16>(v6985)
  t498 = extract<15:8>(v6985)
  t499 = extract<63:56>(v7022)
  t500 = extract<55:48>(v7022)
  t501 = extract<47:40>(v7022)
  t502 = extract<39:32>(v7022)
  t503 = extract<31:24>(v7022)
  t504 = extract<23:16>(v7022)
  t505 = extract<15:8>(v7022)
  t506 = extract<63:56>(v7151)
  t507 = extract<55:48>(v7151)
  t508 = extract<47:40>(v7151)
  t509 = extract<39:32>(v7151)
  t510 = extract<31:24>(v7151)
  t511 = extract<23:16>(v7151)
  t512 = extract<15:8>(v7151)
  t513 = extract<63:56>(v7194)
  t514 = extract<55:48>(v7194)
  t515 = extract<47:40>(v7194)
  t516 = extract<39:32>(v7194)
  t517 = extract<31:24>(v7194)
  t518 = extract<23:16>(v7194)
  t519 = extract<15:8>(v7194)
  t520 = extract<63:56>(v7339)
  t521 = extract<55:48>(v7339)
  t522 = extract<47:40>(v7339)
  t523 = extract<39:32>(v7339)
  t524 = extract<31:24>(v7339)
  t525 = extract<23:16>(v7339)
  t526 = extract<15:8>(v7339)
  t527 = extract<63:56>(v7464)
  t528 = extract<55:48>(v7464)
  t529 = extract<47:40>(v7464)
  t530 = extract<39:32>(v7464)
  t531 = extract<31:24>(v7464)
  t532 = extract<23:16>(v7464)
  t533 = extract<15:8>(v7464)
  t534 = extract<63:56>(v7556)
  t535 = extract<55:48>(v7556)
  t536 = extract<47:40>(v7556)
  t537 = extract<39:32>(v7556)
  t538 = extract<31:24>(v7556)
  t539 = extract<23:16>(v7556)
  t540 = extract<15:8>(v7556)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140193f2a: mov rax, qword ptr [r12]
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

    // 0x140e24ee6: imul r10, rsi
    r10 = v2948;

    // 0x140e24eed: mov rdx, r8
    rdx = v2792;

    // 0x140e24f00: mov rcx, r8
    rcx = v2792;

    // 0x140e24f16: imul r11, rbx
    r11 = v3007;

    // 0x140e24f3a: imul r10, r15
    r10 = v3046;

    // 0x140e24f3e: mov rax, r15
    rax = v2911;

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

    // 0x140e25044: imul r11, rax
    r11 = v3317;

    // 0x140e25048: add r11, r13
    r11 = t5;

    // 0x140e2505c: mov r10, qword ptr [rbp - 0x18]
    r10 = v2917;

    // 0x140e25070: imul r11, rsi
    r11 = v3369;

    // 0x140e25077: mov r8, rdx
    r8 = v2968;

    // 0x140e250af: mov r11, qword ptr [rbp - 0x28]
    r11 = v2857;

    // 0x140e250b3: imul r9, r11
    r9 = v3438;

    // 0x140e250d7: imul r10, rax
    r10 = v3479;

    // 0x140e250ed: mov r9, r15
    r9 = v3229;

    // 0x140e250f0: sub r9, r13
    r9 = t6;

    // 0x140e250f3: imul r9, rax
    r9 = v3523;

    // 0x140e250f7: add r9, r13
    r9 = t7;

    // 0x140e2511b: imul r9, r11
    r9 = v3573;

    // 0x140e2511f: mov r15, r11
    r15 = v3446;

    // 0x140e25142: imul r10, rax
    r10 = v3614;

    // 0x140e251a8: imul r10, r15
    r10 = v3741;

    // 0x140e251cc: imul r11, rax
    r11 = v3780;

    // 0x140e251f5: mov rsi, rax
    rsi = v3058;

    // 0x140e25226: mov rax, qword ptr [rbp - 0x18]
    rax = v2917;

    // 0x140e2524a: add r10, r9
    r10 = v3934;

    // 0x140e2526e: imul r9, r15
    r9 = v3980;

    // 0x140e25292: mov rax, rsi
    rax = v3838;

    // 0x140e25295: imul r10, rsi
    r10 = v4019;

    // 0x140e2529c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3242;

    // 0x140e252a7: sub rdx, rsi
    rdx = t8;

    // 0x140e252aa: sub r13, rsi
    r13 = t9;

    // 0x140e252ad: imul rdx, r15
    rdx = v4045;

    // 0x140e252b1: sub r13, rdx
    r13 = t10;

    // 0x140e252b4: imul r13, rax
    r13 = v4065;

    // 0x140e252b8: mov rdi, rax
    rdi = v4027;

    // 0x140e252bf: add r13, rdx
    r13 = t11;

    // 0x140e252fa: imul r12, r15
    r12 = v4139;

    // 0x140e2530e: imul r9, rdi
    r9 = v4178;

    // 0x140e2531c: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3164;

    // 0x140e25323: mov r13, r15
    r13 = v4192;

    // 0x140e2532d: mov rax, r13
    rax = v4203;

    // 0x140e2533d: mov r11, r13
    r11 = v4203;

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
    rax = t12;

    // 0x140e25489: add rax, -0x10
    rax = t13;

    // 0x140e25494: neg r8
    r8 = t14;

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
    rdi = t15;

    // 0x140e25533: imul rdi, rax
    rdi = t16;

    // 0x140e25537: mov rdx, rdi
    rdx = v4856;

    // 0x140e2553a: shr rdx, 0x3c
    rdx = t17;

    // 0x140e2553e: mov r11, rdi
    r11 = v4856;

    // 0x140e25546: shr r11, cl
    r11 = t18;

    // 0x140e25549: mov ecx, edx
    rcx = t19;

    // 0x140e2554b: shr r11, cl
    r11 = t20;

    // 0x140e2554e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4568;

    // 0x140e25556: mov r9, r8
    r9 = v4841;

    // 0x140e25560: xor r11, rdi
    r11 = t21;

    // 0x140e25563: imul r11, rax
    r11 = t22;

    // 0x140e25571: mov rsi, r14
    rsi = v4845;

    // 0x140e25574: xor rsi, rax
    rsi = t23;

    // 0x140e25577: imul rsi, rax
    rsi = t24;

    // 0x140e2557b: mov rdx, rsi
    rdx = v4943;

    // 0x140e2557e: shr rdx, 0x3c
    rdx = t25;

    // 0x140e25582: mov r8, rsi
    r8 = v4943;

    // 0x140e2558a: shr r8, cl
    r8 = t26;

    // 0x140e2558d: mov ecx, edx
    rcx = t27;

    // 0x140e2558f: shr r8, cl
    r8 = t28;

    // 0x140e25592: xor r8, rsi
    r8 = t29;

    // 0x140e25595: imul r8, rax
    r8 = t30;

    // 0x140e25599: xor r8, r11
    r8 = t31;

    // 0x140e255a6: xor rdi, r8
    rdi = t32;

    // 0x140e255b3: mov rsi, r14
    rsi = v4845;

    // 0x140e255b6: xor rsi, rax
    rsi = t33;

    // 0x140e255b9: imul rsi, rax
    rsi = t34;

    // 0x140e255bd: mov rdx, rsi
    rdx = v5017;

    // 0x140e255c0: shr rdx, 0x3c
    rdx = t35;

    // 0x140e255c4: mov r8, rsi
    r8 = v5017;

    // 0x140e255ca: shr r8, cl
    r8 = t36;

    // 0x140e255cd: mov ecx, edx
    rcx = t37;

    // 0x140e255cf: shr r8, cl
    r8 = t38;

    // 0x140e255d2: xor r8, rsi
    r8 = t39;

    // 0x140e255d5: imul r8, rax
    r8 = t40;

    // 0x140e255d9: xor r8, r11
    r8 = t41;

    // 0x140e255e6: xor rax, r8
    rax = t42;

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
    rax = t43;

    // 0x140e2561a: sete al
    rax = t44;

    // 0x140e25627: mov r8, r14
    r8 = v4845;

    // 0x140e2562a: xor r8, rdi
    r8 = t45;

    // 0x140e2562d: imul r8, rdi
    r8 = t46;

    // 0x140e25631: mov rdx, r8
    rdx = v5144;

    // 0x140e25634: shr rdx, 0x3c
    rdx = t47;

    // 0x140e25638: mov rbx, r8
    rbx = v5144;

    // 0x140e2563e: shr rbx, cl
    rbx = t48;

    // 0x140e25641: mov ecx, edx
    rcx = t49;

    // 0x140e25643: shr rbx, cl
    rbx = t50;

    // 0x140e25646: xor rbx, r8
    rbx = t51;

    // 0x140e25649: imul rbx, rdi
    rbx = t52;

    // 0x140e2564d: mov rcx, r15
    rcx = v5088;

    // 0x140e25650: and cl, al
    rcx = t53;

    // 0x140e25652: xor rbx, r11
    rbx = t54;

    // 0x140e25667: sete dl
    rdx = t55;

    // 0x140e2566a: movzx eax, cl
    rax = t56;

    // 0x140e2566d: and edx, eax
    rdx = t57;

    // 0x140e2567d: mov rcx, r14
    rcx = v4845;

    // 0x140e25680: xor rcx, rax
    rcx = t58;

    // 0x140e25683: imul rcx, rax
    rcx = t59;

    // 0x140e25687: mov rdx, rcx
    rdx = v5253;

    // 0x140e2568a: shr rdx, 0x3c
    rdx = t60;

    // 0x140e2568e: mov rsi, rcx
    rsi = v5253;

    // 0x140e25691: mov rdi, rcx
    rdi = v5253;

    // 0x140e25697: shr rsi, cl
    rsi = t61;

    // 0x140e2569a: mov ecx, edx
    rcx = t62;

    // 0x140e2569c: shr rsi, cl
    rsi = t63;

    // 0x140e2569f: xor rsi, rdi
    rsi = t64;

    // 0x140e256a2: imul rsi, rax
    rsi = t65;

    // 0x140e256a6: xor rsi, r11
    rsi = t66;

    // 0x140e256a9: sub rsi, r9
    rsi = v5300;

    // 0x140e256b3: mov r15, r9
    r15 = v5118;

    // 0x140e256ba: mov rdi, rsi
    rdi = v5307;

    // 0x140e256bd: sub rdi, r13
    rdi = t67;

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
    rsi = t68;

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
    rsi = t69;

    // 0x140e2578e: mov r9, qword ptr [rbp - 0x30]
    r9 = v4027;

    // 0x140e25798: lea r11, [r15 + r13]
    r11 = v5120;

    // 0x140e2579c: add r11, rsi
    r11 = t70;

    // 0x140e257a9: sub rsi, r11
    rsi = t71;

    // 0x140e257ac: mov r15, r11
    r15 = v5603;

    // 0x140e257b6: imul rsi, rdx
    rsi = v5613;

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
    r11 = t72;

    // 0x140e2585c: sub r11, rsi
    r11 = t73;

    // 0x140e25869: add rax, r11
    rax = t74;

    // 0x140e25877: lea rcx, [rsi + rax]
    rcx = v5636;

    // 0x140e2588c: sub r12, r15
    r12 = t75;

    // 0x140e2588f: sub r12, rcx
    r12 = t76;

    // 0x140e2589c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3151;

    // 0x140e258a3: mov r11, r9
    r11 = v5919;

    // 0x140e258a6: xor r11, rdi
    r11 = t77;

    // 0x140e258a9: imul r11, rdi
    r11 = t78;

    // 0x140e258ad: mov rdx, r11
    rdx = v5930;

    // 0x140e258b0: shr rdx, 0x3c
    rdx = t79;

    // 0x140e258bb: mov r8, r11
    r8 = v5930;

    // 0x140e258c0: shr r8, cl
    r8 = t80;

    // 0x140e258c3: mov ecx, edx
    rcx = t81;

    // 0x140e258c5: shr r8, cl
    r8 = t82;

    // 0x140e258c8: xor r8, r11
    r8 = t83;

    // 0x140e258d5: mov r14, r9
    r14 = v5919;

    // 0x140e258d8: xor r14, rbx
    r14 = t84;

    // 0x140e258db: imul r14, rbx
    r14 = t85;

    // 0x140e258df: mov rdx, r14
    rdx = v5999;

    // 0x140e258e2: shr rdx, 0x3c
    rdx = t86;

    // 0x140e258e6: mov r11, r14
    r11 = v5999;

    // 0x140e258eb: shr r11, cl
    r11 = t87;

    // 0x140e258ee: mov ecx, edx
    rcx = t88;

    // 0x140e258f0: shr r11, cl
    r11 = t89;

    // 0x140e258f3: imul r8, rdi
    r8 = t90;

    // 0x140e258f7: xor r11, r14
    r11 = t91;

    // 0x140e258fa: imul r11, rbx
    r11 = t92;

    // 0x140e258fe: xor r11, r8
    r11 = t93;

    // 0x140e2590b: mov rbx, r9
    rbx = v5919;

    // 0x140e2590e: xor rbx, rdi
    rbx = t94;

    // 0x140e25911: imul rbx, rdi
    rbx = t95;

    // 0x140e25915: mov rdx, rbx
    rdx = v6066;

    // 0x140e25918: shr rdx, 0x3c
    rdx = t96;

    // 0x140e2591c: mov r14, rbx
    r14 = v6066;

    // 0x140e25921: shr r14, cl
    r14 = t97;

    // 0x140e25924: mov ecx, edx
    rcx = t98;

    // 0x140e25926: shr r14, cl
    r14 = t99;

    // 0x140e25933: xor rcx, r11
    rcx = t100;

    // 0x140e25936: xor r14, rbx
    r14 = t101;

    // 0x140e25939: imul r14, rdi
    r14 = t102;

    // 0x140e2593d: xor r14, r8
    r14 = t103;

    // 0x140e2594a: xor rdx, r14
    rdx = t104;

    // 0x140e2594d: mov r11, qword ptr [rbp - 0x20]
    r11 = v3136;

    // 0x140e25962: or rdx, rcx
    rdx = t105;

    // 0x140e25965: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4643;

    // 0x140e2596c: mov rdx, qword ptr [rbp - 8]
    rdx = v4670;

    // 0x140e25974: sete dil
    rdi = t106;

    // 0x140e25982: mov r14, r9
    r14 = v5919;

    // 0x140e25985: xor r14, rbx
    r14 = t107;

    // 0x140e25988: imul r14, rbx
    r14 = t108;

    // 0x140e2598c: mov rdx, r14
    rdx = v6190;

    // 0x140e2598f: shr rdx, 0x3c
    rdx = t109;

    // 0x140e25993: mov r15, r14
    r15 = v6190;

    // 0x140e25998: shr r15, cl
    r15 = t110;

    // 0x140e2599b: mov ecx, edx
    rcx = t111;

    // 0x140e2599d: shr r15, cl
    r15 = t112;

    // 0x140e259a0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4687;

    // 0x140e259a4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4714;

    // 0x140e259af: xor r15, r14
    r15 = t113;

    // 0x140e259b2: imul r15, rbx
    r15 = t114;

    // 0x140e259b6: xor r15, r8
    r15 = t115;

    // 0x140e259c8: sete dl
    rdx = t116;

    // 0x140e259cb: mov rsi, rdx
    rsi = v6281;

    // 0x140e259d8: xor r9, r11
    r9 = t117;

    // 0x140e259db: imul r9, r11
    r9 = t118;

    // 0x140e259df: mov rdx, r9
    rdx = v6294;

    // 0x140e259e2: shr rdx, 0x3c
    rdx = t119;

    // 0x140e259e6: mov r14, r9
    r14 = v6294;

    // 0x140e259eb: shr r14, cl
    r14 = t120;

    // 0x140e259ee: mov ecx, edx
    rcx = t121;

    // 0x140e259f0: shr r14, cl
    r14 = t122;

    // 0x140e259fd: xor r14, r9
    r14 = t123;

    // 0x140e25a00: imul r14, r11
    r14 = t124;

    // 0x140e25a04: xor r14, r8
    r14 = t125;

    // 0x140e25a11: add rax, r14
    rax = t126;

    // 0x140e25a18: sub r14, qword ptr [rbp - 0xc8]
    r14 = t127;

    // 0x140e25a1f: sub r14, qword ptr [rbp - 0xd0]
    r14 = t128;

    // 0x140e25a26: sub r14, qword ptr [rbp - 0xd8]
    r14 = v6395;

    // 0x140e25a2d: sub r14, r12
    r14 = v6403;

    // 0x140e25a3a: add rax, r14
    rax = t129;

    // 0x140e25a3d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3138;

    // 0x140e25a44: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5118;

    // 0x140e25a48: add rcx, rdx
    rcx = v6429;

    // 0x140e25a52: add r13, qword ptr [rbp - 0x68]
    r13 = t130;

    // 0x140e25a56: add r13, qword ptr [rbp - 0xe0]
    r13 = t131;

    // 0x140e25a5d: add r13, r12
    r13 = v6468;

    // 0x140e25a6a: add rcx, r13
    rcx = t132;

    // 0x140e25a71: add rcx, rax
    rcx = v6486;

    // 0x140e25a82: mov rax, qword ptr [rbp - 0x80]
    rax = v3068;

    // 0x140e25a86: imul r12, rax
    r12 = t133;

    // 0x140e25a97: imul rcx, rax
    rcx = t134;

    // 0x140e25a9b: mov rax, qword ptr [rbp - 0x88]
    rax = v3100;

    // 0x140e25aa2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5090;

    // 0x140e25aa6: imul rax, rsi
    rax = v6538;

    // 0x140e25aaa: add r12, rax
    r12 = t135;

    // 0x140e25aad: sub rcx, rax
    rcx = t136;

    // 0x140e25ab4: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3083;

    // 0x140e25abb: add rcx, qword ptr [rbp - 0xa0]
    rcx = t137;

    // 0x140e25ac2: sub rcx, rax
    rcx = t138;

    // 0x140e25acf: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x140e25b06: or rbx, qword ptr [rbp - 0x98]
    rbx = v2889;

    // 0x140e25b17: add r15, qword ptr [rbp - 0xc0]
    r15 = t139;

    // 0x140e25b1e: mov r9, qword ptr [rbp - 0x48]
    r9 = v5623;

    // 0x140e25b22: mov r13, r9
    r13 = v6670;

    // 0x140e25b25: mov r14, qword ptr [rbp - 0x40]
    r14 = v6147;

    // 0x140e25b29: or r13, r14
    r13 = v6672;

    // 0x140e25b2c: mov r10, qword ptr [rbp - 0x28]
    r10 = v5224;

    // 0x140e25b30: mov r11, r10
    r11 = v6683;

    // 0x140e25b33: or r11, rsi
    r11 = t140;

    // 0x140e25b40: imul r8, rsi
    r8 = v6694;

    // 0x140e25b55: imul rdx, rsi
    rdx = v6702;

    // 0x140e25b60: or r13, rbx
    r13 = v6676;

    // 0x140e25b63: or rbx, r10
    rbx = v6683;

    // 0x140e25b66: or rsi, r10
    rsi = t141;

    // 0x140e25b69: or r13, r10
    r13 = t142;

    // 0x140e25b6c: imul r15, r10
    r15 = t143;

    // 0x140e25b7d: imul rax, r10
    rax = t144;

    // 0x140e25b88: mov rax, qword ptr [rbp - 0x80]
    rax = v6554;

    // 0x140e25b8c: imul r10, rax
    r10 = t145;

    // 0x140e25b90: add r12, r10
    r12 = t146;

    // 0x140e25b93: sub rcx, r10
    rcx = t147;

    // 0x140e25b96: sub rax, r10
    rax = t148;

    // 0x140e25b99: imul rcx, r9
    rcx = v6803;

    // 0x140e25b9d: add r12, rcx
    r12 = t149;

    // 0x140e25ba0: sub rax, rcx
    rax = t150;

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
    rcx = t151;

    // 0x140e25bde: mov r12, rbx
    r12 = v6739;

    // 0x140e25be1: imul r12, rcx
    r12 = t152;

    // 0x140e25be5: mov rax, qword ptr [rbp - 0x50]
    rax = v4547;

    // 0x140e25bec: add rdx, r12
    rdx = t153;

    // 0x140e25bef: sub rax, r12
    rax = t154;

    // 0x140e25bf2: sub rcx, r12
    rcx = t155;

    // 0x140e25bf5: mov r14, qword ptr [rbp - 0x48]
    r14 = v5623;

    // 0x140e25bf9: imul rax, r14
    rax = v6943;

    // 0x140e25bfd: add rdx, rax
    rdx = t156;

    // 0x140e25c00: sub rcx, rax
    rcx = t157;

    // 0x140e25c07: add rcx, rdx
    rcx = v6965;

    // 0x140e25c18: imul rax, rsi
    rax = t158;

    // 0x140e25c26: add rcx, rax
    rcx = t159;

    // 0x140e25c29: mov rax, qword ptr [rbp - 0x100]
    rax = v2968;

    // 0x140e25c30: imul rcx, rax
    rcx = t160;

    // 0x140e25c3e: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3203;

    // 0x140e25c45: sub rdx, rdi
    rdx = t161;

    // 0x140e25c52: add rdx, rax
    rdx = t162;

    // 0x140e25c55: mov rcx, rbx
    rcx = v6739;

    // 0x140e25c58: imul rcx, rdx
    rcx = t163;

    // 0x140e25c5c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4527;

    // 0x140e25c63: mov rax, rsi
    rax = v7071;

    // 0x140e25c69: sub rax, rcx
    rax = t164;

    // 0x140e25c76: add r12, rax
    r12 = t165;

    // 0x140e25c79: imul r12, r14
    r12 = v7093;

    // 0x140e25c7d: sub rdx, rcx
    rdx = t166;

    // 0x140e25c80: sub rdx, r12
    rdx = t167;

    // 0x140e25c90: add rcx, rax
    rcx = t168;

    // 0x140e25c93: add rcx, r12
    rcx = t169;

    // 0x140e25c9a: add rcx, rdx
    rcx = v7139;

    // 0x140e25ca4: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3229;

    // 0x140e25cab: sub rcx, rdi
    rcx = t170;

    // 0x140e25cb8: add rcx, rdx
    rcx = t171;

    // 0x140e25cbb: imul r13, rcx
    r13 = t172;

    // 0x140e25cbf: add r13, rax
    r13 = t173;

    // 0x140e25cd3: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3256;

    // 0x140e25cda: imul rax, rcx
    rax = t174;

    // 0x140e25ce8: imul rcx, rdx
    rcx = t175;

    // 0x140e25cec: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3242;

    // 0x140e25cf3: imul rdx, rdi
    rdx = t176;

    // 0x140e25cf7: add rdx, rax
    rdx = t177;

    // 0x140e25cff: mov r12, qword ptr [rbp - 0x50]
    r12 = v4547;

    // 0x140e25d03: add r12, rax
    r12 = v7217;

    // 0x140e25d06: sub rax, rdx
    rax = v7217;

    // 0x140e25d09: add rax, rdi
    rax = t178;

    // 0x140e25d0c: add rcx, rdx
    rcx = v7223;

    // 0x140e25d0f: sub r12, rdx
    r12 = v7247;

    // 0x140e25d12: imul r11, rax
    r11 = t179;

    // 0x140e25d16: add rcx, r11
    rcx = t180;

    // 0x140e25d19: sub r12, r11
    r12 = t181;

    // 0x140e25d1c: sub rax, r11
    rax = t182;

    // 0x140e25d1f: imul r12, r14
    r12 = v7299;

    // 0x140e25d23: add rcx, r12
    rcx = t183;

    // 0x140e25d26: sub rax, r12
    rax = t184;

    // 0x140e25d2d: add rax, rcx
    rax = v7319;

    // 0x140e25d37: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3271;

    // 0x140e25d3e: mov r11, qword ptr [rbp - 0x88]
    r11 = v6604;

    // 0x140e25d45: sub rcx, r11
    rcx = t185;

    // 0x140e25d52: add rax, rcx
    rax = t186;

    // 0x140e25d55: imul rbx, rax
    rbx = t187;

    // 0x140e25d59: mov rcx, rsi
    rcx = v7071;

    // 0x140e25d5f: sub rcx, rbx
    rcx = t188;

    // 0x140e25d62: mov rdx, rcx
    rdx = v7394;

    // 0x140e25d6f: add rcx, rdx
    rcx = t189;

    // 0x140e25d72: imul rcx, r14
    rcx = v7406;

    // 0x140e25d76: sub rax, rbx
    rax = t190;

    // 0x140e25d79: sub rax, rcx
    rax = t191;

    // 0x140e25d80: add rbx, r11
    rbx = t192;

    // 0x140e25d83: add rbx, rcx
    rbx = t193;

    // 0x140e25d90: add rcx, rbx
    rcx = t194;

    // 0x140e25d93: add rcx, rax
    rcx = v7456;

    // 0x140e25d9d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6624;

    // 0x140e25da4: sub rcx, qword ptr [rbp - 0x18]
    rcx = v7483;

    // 0x140e25da8: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3138;

    // 0x140e25daf: sub rcx, r15
    rcx = t195;

    // 0x140e25db2: sub rcx, rdx
    rcx = t196;

    // 0x140e25dbf: add rax, rcx
    rax = t197;

    // 0x140e25dc2: add r15, qword ptr [rbp - 0x58]
    r15 = t198;

    // 0x140e25dd0: add rcx, r15
    rcx = t199;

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
    rdx = t200;

    // 0x140e25e33: add rax, rdx
    rax = t201;

    // 0x140e25e36: imul rax, r14
    rax = v7636;

    // 0x140e25e3a: sub rdx, rax
    rdx = t202;

    // 0x140e25e47: add rcx, rdx
    rcx = t203;

    // 0x140e25e4f: sub rdx, rcx
    rdx = v7648;

    // 0x140e25e52: mov rsi, rdx
    rsi = v7670;

    // 0x140e25e5f: add rdx, rsi
    rdx = t204;

    // 0x140e25e69: add r8, r11
    r8 = t205;

    // 0x140e25e6c: add r8, rax
    r8 = t206;

    // 0x140e25e6f: add r8, rcx
    r8 = v7710;

    // 0x140e25e72: add r8, rdx
    r8 = v7718;

    // 0x140e25e7f: add rax, r8
    rax = t207;

    // 0x140e25e82: add rax, qword ptr [rbp - 8]
    rax = t208;

    // 0x140e25e86: mov r12, r9
    r12 = v6881;

    // 0x140e25e90: pop rbp
    rbp = v2057;

    // 0x14043cf9b: mov rsp, r12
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

    // 0x14043cfab: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t209;
    *(uint8_t*)0x7fff001fee4e = t210;
    *(uint8_t*)0x7fff001fee4d = t211;
    *(uint8_t*)0x7fff001fee4c = t212;
    *(uint8_t*)0x7fff001fee4b = t213;
    *(uint8_t*)0x7fff001fee4a = t214;
    *(uint8_t*)0x7fff001fee49 = t215;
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
    *(uint8_t*)0x7fff001fee77 = t216;
    *(uint8_t*)0x7fff001fee76 = t217;
    *(uint8_t*)0x7fff001fee75 = t218;
    *(uint8_t*)0x7fff001fee74 = t219;
    *(uint8_t*)0x7fff001fee73 = t220;
    *(uint8_t*)0x7fff001fee72 = t221;
    *(uint8_t*)0x7fff001fee71 = t222;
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
    *(uint8_t*)0x7fff001fee97 = t223;
    *(uint8_t*)0x7fff001fee96 = t224;
    *(uint8_t*)0x7fff001fee95 = t225;
    *(uint8_t*)0x7fff001fee94 = t226;
    *(uint8_t*)0x7fff001fee93 = t227;
    *(uint8_t*)0x7fff001fee92 = t228;
    *(uint8_t*)0x7fff001fee91 = t229;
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
    *(uint8_t*)0x7fff001feecf = t230;
    *(uint8_t*)0x7fff001feece = t231;
    *(uint8_t*)0x7fff001feecd = t232;
    *(uint8_t*)0x7fff001feecc = t233;
    *(uint8_t*)0x7fff001feecb = t234;
    *(uint8_t*)0x7fff001feeca = t235;
    *(uint8_t*)0x7fff001feec9 = t236;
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
    *(uint8_t*)0x7fff001fee27 = t237;
    *(uint8_t*)0x7fff001fee26 = t238;
    *(uint8_t*)0x7fff001fee25 = t239;
    *(uint8_t*)0x7fff001fee24 = t240;
    *(uint8_t*)0x7fff001fee23 = t241;
    *(uint8_t*)0x7fff001fee22 = t242;
    *(uint8_t*)0x7fff001fee21 = t243;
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
    *(uint8_t*)0x7fff001fef2f = t244;
    *(uint8_t*)0x7fff001fef2e = t245;
    *(uint8_t*)0x7fff001fef2d = t246;
    *(uint8_t*)0x7fff001fef2c = t247;
    *(uint8_t*)0x7fff001fef2b = t248;
    *(uint8_t*)0x7fff001fef2a = t249;
    *(uint8_t*)0x7fff001fef29 = t250;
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
    *(uint8_t*)0x7fff001fef3f = t251;
    *(uint8_t*)0x7fff001fef3e = t252;
    *(uint8_t*)0x7fff001fef3d = t253;
    *(uint8_t*)0x7fff001fef3c = t254;
    *(uint8_t*)0x7fff001fef3b = t255;
    *(uint8_t*)0x7fff001fef3a = t256;
    *(uint8_t*)0x7fff001fef39 = t257;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t258;
    *(uint8_t*)0x7fff001fef46 = t259;
    *(uint8_t*)0x7fff001fef45 = t260;
    *(uint8_t*)0x7fff001fef44 = t261;
    *(uint8_t*)0x7fff001fef43 = t262;
    *(uint8_t*)0x7fff001fef42 = t263;
    *(uint8_t*)0x7fff001fef41 = t264;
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
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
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
    *(uint8_t*)0x7fff001fef97 = t272;
    *(uint8_t*)0x7fff001fef96 = t273;
    *(uint8_t*)0x7fff001fef95 = t274;
    *(uint8_t*)0x7fff001fef94 = t275;
    *(uint8_t*)0x7fff001fef93 = t276;
    *(uint8_t*)0x7fff001fef92 = t277;
    *(uint8_t*)0x7fff001fef91 = t278;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t279;
    *(uint8_t*)0x7fff001fef9e = t280;
    *(uint8_t*)0x7fff001fef9d = t281;
    *(uint8_t*)0x7fff001fef9c = t282;
    *(uint8_t*)0x7fff001fef9b = t283;
    *(uint8_t*)0x7fff001fef9a = t284;
    *(uint8_t*)0x7fff001fef99 = t285;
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
    *(uint8_t*)0x7fff001fefb7 = t286;
    *(uint8_t*)0x7fff001fefb6 = t287;
    *(uint8_t*)0x7fff001fefb5 = t288;
    *(uint8_t*)0x7fff001fefb4 = t289;
    *(uint8_t*)0x7fff001fefb3 = t290;
    *(uint8_t*)0x7fff001fefb2 = t291;
    *(uint8_t*)0x7fff001fefb1 = t292;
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

    // 0x14040bf1b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140193f3b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140193f4c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e24e39: push rbp
    *(uint8_t*)0x7fff001fee37 = t265;
    *(uint8_t*)0x7fff001fee36 = t266;
    *(uint8_t*)0x7fff001fee35 = t267;
    *(uint8_t*)0x7fff001fee34 = t268;
    *(uint8_t*)0x7fff001fee33 = t269;
    *(uint8_t*)0x7fff001fee32 = t270;
    *(uint8_t*)0x7fff001fee31 = t271;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e24e6b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1e01c8fe9af8afd3;

    // 0x140e24e7e: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1e01c8fe9af8afd4;

    // 0x140e24e94: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5e8f2ddf56de0a5a;

    // 0x140e24e9e: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2857;

    // 0x140e24eae: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5e8f2ddf56de0a59;

    // 0x140e24eb5: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v2889;

    // 0x140e24ecf: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2917;

    // 0x140e24f49: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t293;
    *(uint8_t*)0x7fff001fedb6 = t294;
    *(uint8_t*)0x7fff001fedb5 = t295;
    *(uint8_t*)0x7fff001fedb4 = t296;
    *(uint8_t*)0x7fff001fedb3 = t297;
    *(uint8_t*)0x7fff001fedb2 = t298;
    *(uint8_t*)0x7fff001fedb1 = t299;
    *(uint64_t*)0x7fff001fedb0 = v3068;

    // 0x140e24f5b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t300;
    *(uint8_t*)0x7fff001feda6 = t301;
    *(uint8_t*)0x7fff001feda5 = t302;
    *(uint8_t*)0x7fff001feda4 = t303;
    *(uint8_t*)0x7fff001feda3 = t304;
    *(uint8_t*)0x7fff001feda2 = t305;
    *(uint8_t*)0x7fff001feda1 = t306;
    *(uint64_t*)0x7fff001feda0 = v3083;

    // 0x140e24f6d: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t307;
    *(uint8_t*)0x7fff001fedae = t308;
    *(uint8_t*)0x7fff001fedad = t309;
    *(uint8_t*)0x7fff001fedac = t310;
    *(uint8_t*)0x7fff001fedab = t311;
    *(uint8_t*)0x7fff001fedaa = t312;
    *(uint8_t*)0x7fff001feda9 = t313;
    *(uint64_t*)0x7fff001feda8 = v3100;

    // 0x140e24f80: cmp r14, r11
    *(bytes<0>*)<sym> = 0xdadb2a707072fc3e;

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
    *(uint8_t*)0x7fff001fed8f = t314;
    *(uint8_t*)0x7fff001fed8e = t315;
    *(uint8_t*)0x7fff001fed8d = t316;
    *(uint8_t*)0x7fff001fed8c = t317;
    *(uint8_t*)0x7fff001fed8b = t318;
    *(uint8_t*)0x7fff001fed8a = t319;
    *(uint8_t*)0x7fff001fed89 = t320;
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
    *(uint8_t*)0x7fff001fedef = t321;
    *(uint8_t*)0x7fff001fedee = t322;
    *(uint8_t*)0x7fff001feded = t323;
    *(uint8_t*)0x7fff001fedec = t324;
    *(uint8_t*)0x7fff001fedeb = t325;
    *(uint8_t*)0x7fff001fedea = t326;
    *(uint8_t*)0x7fff001fede9 = t327;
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
    *(uint8_t*)0x7fff001fed27 = t328;
    *(uint8_t*)0x7fff001fed26 = t329;
    *(uint8_t*)0x7fff001fed25 = t330;
    *(uint8_t*)0x7fff001fed24 = t331;
    *(uint8_t*)0x7fff001fed23 = t332;
    *(uint8_t*)0x7fff001fed22 = t333;
    *(uint8_t*)0x7fff001fed21 = t334;
    *(uint64_t*)0x7fff001fed20 = v3203;

    // 0x140e24fd9: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3216;

    // 0x140e24fe5: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t335;
    *(uint8_t*)0x7fff001fed2e = t336;
    *(uint8_t*)0x7fff001fed2d = t337;
    *(uint8_t*)0x7fff001fed2c = t338;
    *(uint8_t*)0x7fff001fed2b = t339;
    *(uint8_t*)0x7fff001fed2a = t340;
    *(uint8_t*)0x7fff001fed29 = t341;
    *(uint64_t*)0x7fff001fed28 = v3229;

    // 0x140e24ff4: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t342;
    *(uint8_t*)0x7fff001fed86 = t343;
    *(uint8_t*)0x7fff001fed85 = t344;
    *(uint8_t*)0x7fff001fed84 = t345;
    *(uint8_t*)0x7fff001fed83 = t346;
    *(uint8_t*)0x7fff001fed82 = t347;
    *(uint8_t*)0x7fff001fed81 = t348;
    *(uint64_t*)0x7fff001fed80 = v3242;

    // 0x140e24ffb: mov r8d, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t349;

    // 0x140e25003: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t350;
    *(uint8_t*)0x7fff001fed1e = t351;
    *(uint8_t*)0x7fff001fed1d = t352;
    *(uint8_t*)0x7fff001fed1c = t353;
    *(uint8_t*)0x7fff001fed1b = t269;
    *(uint8_t*)0x7fff001fed1a = t270;
    *(uint8_t*)0x7fff001fed19 = t271;
    *(uint64_t*)0x7fff001fed18 = v3256;

    // 0x140e2501a: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t354;
    *(uint8_t*)0x7fff001fed16 = t355;
    *(uint8_t*)0x7fff001fed15 = t356;
    *(uint8_t*)0x7fff001fed14 = t357;
    *(uint8_t*)0x7fff001fed13 = t358;
    *(uint8_t*)0x7fff001fed12 = t359;
    *(uint8_t*)0x7fff001fed11 = t360;
    *(uint64_t*)0x7fff001fed10 = v3271;

    // 0x140e2502b: mov dword ptr [r11 + r9], r13d
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
    *(uint32_t*)0x7fff001fee20 = t364;

    // 0x140e2504b: mov qword ptr [r10 + r9], r11
    *(uint8_t*)0x7fff001ff047 = t365;
    *(uint8_t*)0x7fff001ff046 = t366;
    *(uint8_t*)0x7fff001ff045 = t367;
    *(uint8_t*)0x7fff001ff044 = t368;
    *(uint8_t*)0x7fff001ff043 = t369;
    *(uint8_t*)0x7fff001ff042 = t370;
    *(uint8_t*)0x7fff001ff041 = t371;
    *(uint64_t*)0x7fff001ff040 = v3329;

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
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
    *(uint32_t*)0x7fff001fee20 = t364;

    // 0x140e250fa: mov qword ptr [r10 + rsi], r9
    *(uint8_t*)0x7fff001ff027 = t372;
    *(uint8_t*)0x7fff001ff026 = t373;
    *(uint8_t*)0x7fff001ff025 = t374;
    *(uint8_t*)0x7fff001ff024 = t375;
    *(uint8_t*)0x7fff001ff023 = t376;
    *(uint8_t*)0x7fff001ff022 = t377;
    *(uint8_t*)0x7fff001ff021 = t378;
    *(uint64_t*)0x7fff001ff020 = v3535;

    // 0x140e2516e: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3658;

    // 0x140e25187: mov dword ptr [r10 + r9], ebx
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x40;
    *(uint32_t*)0x7fff001ff048 = 0x40;

    // 0x140e2520d: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3136;

    // 0x140e25215: mov dword ptr [r11 + r9], ebx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint32_t*)0x7fff001ff038 = 0x0;

    // 0x140e2524d: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3942;

    // 0x140e252bb: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4027;

    // 0x140e252c2: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t379;
    *(uint8_t*)0x7fff001fee2e = t380;
    *(uint8_t*)0x7fff001fee2d = t381;
    *(uint8_t*)0x7fff001fee2c = t382;
    *(uint8_t*)0x7fff001fee2b = t383;
    *(uint8_t*)0x7fff001fee2a = t384;
    *(uint8_t*)0x7fff001fee29 = t385;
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
    *(uint32_t*)0x7fff001fedc8 = 0x7f68db22;

    // 0x140e2542b: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x140e25432: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x8c;
    *(uint8_t*)0x7fff001fed46 = 0xd9;
    *(uint8_t*)0x7fff001fed45 = 0x23;
    *(uint8_t*)0x7fff001fed44 = 0x97;
    *(uint8_t*)0x7fff001fed43 = 0x2e;
    *(uint8_t*)0x7fff001fed42 = 0xfa;
    *(uint8_t*)0x7fff001fed41 = 0xa9;
    *(uint64_t*)0x7fff001fed40 = v4527;

    // 0x140e25446: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4547;

    // 0x140e25452: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4568;

    // 0x140e2548d: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t386;
    *(uint8_t*)0x7fff001fed4e = t387;
    *(uint8_t*)0x7fff001fed4d = t388;
    *(uint8_t*)0x7fff001fed4c = t389;
    *(uint8_t*)0x7fff001fed4b = t390;
    *(uint8_t*)0x7fff001fed4a = t391;
    *(uint8_t*)0x7fff001fed49 = t392;
    *(uint64_t*)0x7fff001fed48 = v4643;

    // 0x140e2549b: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4670;

    // 0x140e254a7: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4687;

    // 0x140e254b2: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v4714;

    // 0x140e254f4: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4547;

    // 0x140e2550e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x630b79257a6d3c8b;

    // 0x140e25549: mov ecx, edx
    *(bytes<0>*)<sym> = t393;

    // 0x140e25552: mov dword ptr [r10 + rcx], esi
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x9;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0xf4;
    *(uint32_t*)0x7fff001ff028 = 0x900f4;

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
    *(bytes<0>*)<sym> = t394;

    // 0x140e255cd: mov ecx, edx
    *(bytes<0>*)<sym> = t395;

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
    *(bytes<0>*)<sym> = t396;

    // 0x140e2565f: cmp rbx, rax
    *(bytes<0>*)<sym> = t397;

    // 0x140e2566a: movzx eax, cl
    *(bytes<0>*)<sym> = t398;
    *(bytes<0>*)<sym> = t399;

    // 0x140e2566d: and edx, eax
    *(bytes<0>*)<sym> = t400;

    // 0x140e2566f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t401;
    *(uint8_t*)0x7fff001fee0e = t402;
    *(uint8_t*)0x7fff001fee0d = t403;
    *(uint8_t*)0x7fff001fee0c = t404;
    *(uint8_t*)0x7fff001fee0b = t405;
    *(uint8_t*)0x7fff001fee0a = t406;
    *(uint8_t*)0x7fff001fee09 = t407;
    *(uint64_t*)0x7fff001fee08 = v5224;

    // 0x140e2569a: mov ecx, edx
    *(bytes<0>*)<sym> = t408;

    // 0x140e256ac: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t409;
    *(uint8_t*)0x7fff001fed76 = t410;
    *(uint8_t*)0x7fff001fed75 = t411;
    *(uint8_t*)0x7fff001fed74 = t412;
    *(uint8_t*)0x7fff001fed73 = t413;
    *(uint8_t*)0x7fff001fed72 = t414;
    *(uint8_t*)0x7fff001fed71 = t415;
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
    *(uint8_t*)0x7fff001fedcf = t416;
    *(uint8_t*)0x7fff001fedce = t417;
    *(uint8_t*)0x7fff001fedcd = t418;
    *(uint8_t*)0x7fff001fedcc = t419;
    *(uint8_t*)0x7fff001fedcb = t420;
    *(uint8_t*)0x7fff001fedca = t421;
    *(uint8_t*)0x7fff001fedc9 = t422;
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
    *(bytes<0>*)<sym> = 0x154bf8de4f4db40c;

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
    *(uint8_t*)0x7fff001fed6f = t423;
    *(uint8_t*)0x7fff001fed6e = t424;
    *(uint8_t*)0x7fff001fed6d = t425;
    *(uint8_t*)0x7fff001fed6c = t426;
    *(uint8_t*)0x7fff001fed6b = t427;
    *(uint8_t*)0x7fff001fed6a = t428;
    *(uint8_t*)0x7fff001fed69 = t429;
    *(uint64_t*)0x7fff001fed68 = v5621;

    // 0x140e25855: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t430;
    *(uint8_t*)0x7fff001fed66 = t431;
    *(uint8_t*)0x7fff001fed65 = t432;
    *(uint8_t*)0x7fff001fed64 = t433;
    *(uint8_t*)0x7fff001fed63 = t434;
    *(uint8_t*)0x7fff001fed62 = t435;
    *(uint8_t*)0x7fff001fed61 = t436;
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
    *(uint8_t*)0x7fff001fed57 = t437;
    *(uint8_t*)0x7fff001fed56 = t438;
    *(uint8_t*)0x7fff001fed55 = t439;
    *(uint8_t*)0x7fff001fed54 = t440;
    *(uint8_t*)0x7fff001fed53 = t441;
    *(uint8_t*)0x7fff001fed52 = t442;
    *(uint8_t*)0x7fff001fed51 = t443;
    *(uint64_t*)0x7fff001fed50 = v5886;

    // 0x140e258c3: mov ecx, edx
    *(bytes<0>*)<sym> = t444;

    // 0x140e258ee: mov ecx, edx
    *(bytes<0>*)<sym> = t445;

    // 0x140e25924: mov ecx, edx
    *(bytes<0>*)<sym> = t446;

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
    *(bytes<0>*)<sym> = t447;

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
    *(bytes<0>*)<sym> = t448;

    // 0x140e259ee: mov ecx, edx
    *(bytes<0>*)<sym> = t449;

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
    *(uint8_t*)0x7fff001fedd7 = t450;
    *(uint8_t*)0x7fff001fedd6 = t451;
    *(uint8_t*)0x7fff001fedd5 = t452;
    *(uint8_t*)0x7fff001fedd4 = t453;
    *(uint8_t*)0x7fff001fedd3 = t454;
    *(uint8_t*)0x7fff001fedd2 = t455;
    *(uint8_t*)0x7fff001fedd1 = t456;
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
    *(uint8_t*)0x7fff001fee2f = t457;
    *(uint8_t*)0x7fff001fee2e = t458;
    *(uint8_t*)0x7fff001fee2d = t459;
    *(uint8_t*)0x7fff001fee2c = t460;
    *(uint8_t*)0x7fff001fee2b = t461;
    *(uint8_t*)0x7fff001fee2a = t462;
    *(uint8_t*)0x7fff001fee29 = t463;
    *(uint64_t*)0x7fff001fee28 = v6498;

    // 0x140e25ab0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t464;
    *(uint8_t*)0x7fff001fedb6 = t465;
    *(uint8_t*)0x7fff001fedb5 = t466;
    *(uint8_t*)0x7fff001fedb4 = t467;
    *(uint8_t*)0x7fff001fedb3 = t468;
    *(uint8_t*)0x7fff001fedb2 = t469;
    *(uint8_t*)0x7fff001fedb1 = t470;
    *(uint64_t*)0x7fff001fedb0 = v6554;

    // 0x140e25ae3: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x33;
    *(uint8_t*)0x7fff001fedae = 0xf0;
    *(uint8_t*)0x7fff001fedad = 0x7d;
    *(uint8_t*)0x7fff001fedac = 0xbb;
    *(uint8_t*)0x7fff001fedab = 0x96;
    *(uint8_t*)0x7fff001fedaa = 0x27;
    *(uint8_t*)0x7fff001feda9 = 0xe4;
    *(uint64_t*)0x7fff001feda8 = v6604;

    // 0x140e25af7: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xb0;
    *(uint8_t*)0x7fff001feda6 = 0x99;
    *(uint8_t*)0x7fff001feda5 = 0x7;
    *(uint8_t*)0x7fff001feda4 = 0x44;
    *(uint8_t*)0x7fff001feda3 = 0x35;
    *(uint8_t*)0x7fff001feda2 = 0x43;
    *(uint8_t*)0x7fff001feda1 = 0xf9;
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
    *(uint8_t*)0x7fff001fed9f = t471;
    *(uint8_t*)0x7fff001fed9e = t472;
    *(uint8_t*)0x7fff001fed9d = t473;
    *(uint8_t*)0x7fff001fed9c = t474;
    *(uint8_t*)0x7fff001fed9b = t475;
    *(uint8_t*)0x7fff001fed9a = t476;
    *(uint8_t*)0x7fff001fed99 = t477;
    *(uint64_t*)0x7fff001fed98 = v6774;

    // 0x140e25bc6: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t478;
    *(uint8_t*)0x7fff001fee46 = t479;
    *(uint8_t*)0x7fff001fee45 = t480;
    *(uint8_t*)0x7fff001fee44 = t481;
    *(uint8_t*)0x7fff001fee43 = t482;
    *(uint8_t*)0x7fff001fee42 = t483;
    *(uint8_t*)0x7fff001fee41 = t484;
    *(uint64_t*)0x7fff001fee40 = v6883;

    // 0x140e25bc9: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t485;
    *(uint8_t*)0x7fff001fee4e = t486;
    *(uint8_t*)0x7fff001fee4d = t487;
    *(uint8_t*)0x7fff001fee4c = t488;
    *(uint8_t*)0x7fff001fee4b = t489;
    *(uint8_t*)0x7fff001fee4a = t490;
    *(uint8_t*)0x7fff001fee49 = t491;
    *(uint64_t*)0x7fff001fee48 = v6873;

    // 0x140e25c0a: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t492;
    *(uint8_t*)0x7fff001fee76 = t493;
    *(uint8_t*)0x7fff001fee75 = t494;
    *(uint8_t*)0x7fff001fee74 = t495;
    *(uint8_t*)0x7fff001fee73 = t496;
    *(uint8_t*)0x7fff001fee72 = t497;
    *(uint8_t*)0x7fff001fee71 = t498;
    *(uint64_t*)0x7fff001fee70 = v6985;

    // 0x140e25c34: mov qword ptr [r9 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t499;
    *(uint8_t*)0x7fff001feeee = t500;
    *(uint8_t*)0x7fff001feeed = t501;
    *(uint8_t*)0x7fff001feeec = t502;
    *(uint8_t*)0x7fff001feeeb = t503;
    *(uint8_t*)0x7fff001feeea = t504;
    *(uint8_t*)0x7fff001feee9 = t505;
    *(uint64_t*)0x7fff001feee8 = v7022;

    // 0x140e25c9d: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t506;
    *(uint8_t*)0x7fff001fef2e = t507;
    *(uint8_t*)0x7fff001fef2d = t508;
    *(uint8_t*)0x7fff001fef2c = t509;
    *(uint8_t*)0x7fff001fef2b = t510;
    *(uint8_t*)0x7fff001fef2a = t511;
    *(uint8_t*)0x7fff001fef29 = t512;
    *(uint64_t*)0x7fff001fef28 = v7151;

    // 0x140e25cc2: mov qword ptr [r9 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t513;
    *(uint8_t*)0x7fff001fef3e = t514;
    *(uint8_t*)0x7fff001fef3d = t515;
    *(uint8_t*)0x7fff001fef3c = t516;
    *(uint8_t*)0x7fff001fef3b = t517;
    *(uint8_t*)0x7fff001fef3a = t518;
    *(uint8_t*)0x7fff001fef39 = t519;
    *(uint64_t*)0x7fff001fef38 = v7194;

    // 0x140e25d30: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t520;
    *(uint8_t*)0x7fff001fef46 = t521;
    *(uint8_t*)0x7fff001fef45 = t522;
    *(uint8_t*)0x7fff001fef44 = t523;
    *(uint8_t*)0x7fff001fef43 = t524;
    *(uint8_t*)0x7fff001fef42 = t525;
    *(uint8_t*)0x7fff001fef41 = t526;
    *(uint64_t*)0x7fff001fef40 = v7339;

    // 0x140e25d96: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t527;
    *(uint8_t*)0x7fff001fefb6 = t528;
    *(uint8_t*)0x7fff001fefb5 = t529;
    *(uint8_t*)0x7fff001fefb4 = t530;
    *(uint8_t*)0x7fff001fefb3 = t531;
    *(uint8_t*)0x7fff001fefb2 = t532;
    *(uint8_t*)0x7fff001fefb1 = t533;
    *(uint64_t*)0x7fff001fefb0 = v7464;

    // 0x140e25de8: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t534;
    *(uint8_t*)0x7fff001fefde = t535;
    *(uint8_t*)0x7fff001fefdd = t536;
    *(uint8_t*)0x7fff001fefdc = t537;
    *(uint8_t*)0x7fff001fefdb = t538;
    *(uint8_t*)0x7fff001fefda = t539;
    *(uint8_t*)0x7fff001fefd9 = t540;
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

    // 0x14043cf9e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xcf;
    *(uint64_t*)0x7fff001fee38 = 0x14043cfa3;

    // 0x14043cfab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xcf;
    *(uint64_t*)0x7fff001feff8 = 0x14043cfaf;

    // 0x16f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
