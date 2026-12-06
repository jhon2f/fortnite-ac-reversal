# Devirtualized pseudocode — chain bdll_180407fa3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180407fa3` |
| seed | `0x88c30030f01daa6b` |
| insns_emulated | `1099` |
| expected_insns | `852` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 967 |
| raw mem_writes | 1343 |
| stmts after lifting | 2310 |
| constant-only writes before fold | 1214 |
| constant-only writes after fold  | 1214 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 666 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xf
   r13 = 0xb124e3129031a0d4
   rsp = 0x7fff001fef00
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (0x28 + v2814)
    t2 = (v2818 >> 0x2a)
    t3 = (v2816 & v2827)
    t4 = zext<?>(v2844)
    t5 = (v2845 << 0x2a)
    t6 = (v2855 | v2829)
    t7 = (v3037 ^ v3035)
    t8 = (v3039 * v3035)
    t9 = (v3050 >> 0x3c)
   t10 = (v3059 >> 0x20)
   t11 = (v3061 >> (zext<64>(extract<7:0>(v3052)) & 0x3f))
   t12 = (v3077 ^ v3075)
   t13 = (v3079 * v3075)
   t14 = (v3090 >> 0x3c)
   t15 = (v3099 >> 0x20)
   t16 = (v3101 >> (zext<64>(extract<7:0>(v3092)) & 0x3f))
   t17 = (v3068 ^ v3046)
   t18 = (v3115 * v3035)
   t19 = (v3108 ^ v3086)
   t20 = (v3126 * v3075)
   t21 = (v3139 ^ v3137)
   t22 = (v3141 * v3137)
   t23 = (v3152 >> 0x3c)
   t24 = (v3161 >> 0x20)
   t25 = (v3163 >> (zext<64>(extract<7:0>(v3154)) & 0x3f))
   t26 = (v3170 ^ v3148)
   t27 = (v3177 * v3137)
   t28 = (v3184 ^ v3133)
   t29 = (v3197 ^ v3195)
   t30 = (v3199 * v3195)
   t31 = (v3210 >> 0x3c)
   t32 = (v3219 >> 0x20)
   t33 = (v3221 >> (zext<64>(extract<7:0>(v3212)) & 0x3f))
   t34 = (v3235 ^ v3188)
   t35 = (v3228 ^ v3206)
   t36 = (v3244 * v3195)
   t37 = (v3251 ^ v3133)
   t38 = (v3262 ^ v3255)
   t39 = (v2905 - v2869)
   t40 = (v3309 - v3296)
   t41 = (v3319 + v3311)
   t42 = (v3311 + v2051)
   t43 = (v3122 ^ v3133)
   t44 = (v3377 + v3359)
   t45 = (v3264 | v3237)
   t46 = concat(0x0, ((v3399 == 1) ? 0x1 : 0x0))
   t47 = (v2814 ^ v3403)
   t48 = (v3405 * v3403)
   t49 = (v3416 >> 0x3c)
   t50 = (v3425 >> 0x20)
   t51 = (v3427 >> (zext<64>(extract<7:0>(v3418)) & 0x3f))
   t52 = (v3434 ^ v3412)
   t53 = (v3441 * v3403)
   t54 = (v3448 ^ v3133)
   t55 = concat(0x0, ((v3474 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v3524)
   t57 = (v3379 * v3525)
   t58 = (v3609 - v3605)
   t59 = concat(extract<63:8>(v3359), 0x0)
   t60 = (v3650 + v3605)
   t61 = (v3953 - v3945)
   t62 = (v3963 + v3955)
   t63 = concat(extract<63:8>(v3359), 0x1)
   t64 = zext<?>(v4148)
   t65 = (v4155 - v4025)
   t66 = (v4613 - v4025)
   t67 = (v4615 - v4623)
   t68 = (v4633 + v4625)
   t69 = (v4705 ^ v4701)
   t70 = (v4707 * v4701)
   t71 = (v4718 >> 0x3c)
   t72 = (v4727 >> 0x20)
   t73 = (v4729 >> (zext<64>(extract<7:0>(v4720)) & 0x3f))
   t74 = (v4736 ^ v4714)
   t75 = (v4752 ^ v4750)
   t76 = (v4754 * v4750)
   t77 = (v4765 >> 0x3c)
   t78 = (v4774 >> 0x20)
   t79 = (v4776 >> (zext<64>(extract<7:0>(v4767)) & 0x3f))
   t80 = (v4743 * v4701)
   t81 = (v4783 ^ v4761)
   t82 = (v4794 * v4750)
   t83 = (v4801 ^ v4790)
   t84 = (v4814 ^ v4812)
   t85 = (v4816 * v4812)
   t86 = (v4827 >> 0x3c)
   t87 = (v4836 >> 0x20)
   t88 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
   t89 = (v4852 ^ v4805)
   t90 = (v4845 ^ v4823)
   t91 = (v4861 * v4812)
   t92 = (v4868 ^ v4790)
   t93 = (v4879 ^ v4872)
   t94 = (v4881 | v4854)
   t95 = (v4897 ^ v4895)
   t96 = (v4899 * v4895)
   t97 = (v4910 >> 0x3c)
   t98 = (v4919 >> 0x20)
   t99 = (v4921 >> (zext<64>(extract<7:0>(v4912)) & 0x3f))
  t100 = (v4928 ^ v4906)
  t101 = (v4935 * v4895)
  t102 = (v4942 ^ v4790)
  t103 = (v4953 ^ v4946)
  t104 = (v4989 + v4025)
  t105 = (v4999 - v4991)
  t106 = (v4955 | v4888)
  t107 = concat(0x0, ((v5038 == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v5042)
  t109 = (v4703 ^ v5052)
  t110 = (v5054 * v5052)
  t111 = (v5065 >> 0x3c)
  t112 = (v5074 >> 0x20)
  t113 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
  t114 = (v5083 ^ v5061)
  t115 = (v5090 * v5052)
  t116 = (v5097 ^ v4790)
  t117 = (v5119 - v4025)
  t118 = (v5121 - v4623)
  t119 = (v5153 + v5145)
  t120 = (v4991 + v4293)
  t121 = (v5179 + v5171)
  t122 = (v5236 * v5238)
  t123 = (v5244 * v5240)
  t124 = (v5246 + v5238)
  t125 = (v5258 - v5238)
  t126 = (v5268 * v5240)
  t127 = (v5260 + v5270)
  t128 = (v5250 + v5291)
  t129 = (v5270 - v5291)
  t130 = (v5364 + v5306)
  t131 = (v5387 - v5380)
  t132 = (v5397 + v5389)
  t133 = concat(extract<63:8>(v4623), 0x0)
  t134 = concat(extract<63:8>(v5368), 0x1)
  t135 = concat(extract<63:8>(v5368), 0x0)
  t136 = (v5559 - v5552)
  t137 = (v5569 + v5561)
  t138 = (v5579 | v5581)
  t139 = (v5590 * v5571)
  t140 = (v5607 - v5592)
  t141 = (v5623 + v5615)
  t142 = (v5571 - v5592)
  t143 = (v5592 + v5552)
  t144 = (v5633 - v5658)
  t145 = (v5641 + v5658)
  t146 = (v5678 + v5670)
  t147 = (v4345 - v5778)
  t148 = (v5583 * v5785)
  t149 = (v5814 - v5793)
  t150 = (v5830 + v5822)
  t151 = (v5793 + v5778)
  t152 = (v5785 - v5793)
  t153 = (v5844 + v5840)
  t154 = (v5846 - v5840)
  t155 = (v5895 | v5581)
  t156 = (v5911 | v5335)
  t157 = (v5925 + v5927)
  t158 = (v5937 + v5927)
  t159 = (v5958 * v5918)
  t160 = (v5998 - v5991)
  t161 = (v5929 + v5991)
  t162 = (v6041 - v5991)
  t163 = (v6113 + v3359)
  t164 = concat(0xfa7760, (0xaa - extract<7:0>(v6121)))
  t165 = concat(0xfa7760, ((0xaa - extract<7:0>(v6121)) + 0xdb))
  t166 = concat(0x0, zext<16>(((0xaa - extract<7:0>(v6121)) + 0xdb)))
  t167 = zext<?>(v6225)
  t168 = concat(extract<63:8>(v6226), (((0xaa - extract<7:0>(v6121)) + 0xdb) + extract<7:0>(v6121)))
  t169 = concat(0xe6f75c, (0x8f - (((0xaa - extract<7:0>(v6121)) + 0xdb) + extract<7:0>(v6121))))
  t170 = zext<?>(v6310)
  t171 = concat(extract<63:8>(v6311), 0x0)
  t172 = zext<?>(v6337)
  t173 = concat(extract<63:8>(v6338), 0x0)
  t174 = concat(0x9be000, (0x80 - (((0xaa - extract<7:0>(v6121)) + 0xdb) + extract<7:0>(v6121))))
  t175 = (v6373 + v6140)
  t176 = (v6121 >> 0x8)
  t177 = (v6412 - v6405)
  t178 = (v6431 + v6405)
  t179 = (v6454 - v6446)
  t180 = (v6485 + v5101)
  t181 = zext<?>(v6586)
  t182 = (v6493 >> 0x8)
  t183 = (v6589 - v6564)
  t184 = (v6625 - v6446)
  t185 = (v6690 >> 0x30)
  t186 = (v6660 >> 0x20)
  t187 = (v6722 >> 0x38)
  t188 = concat(0x8039eb, (0xa5 - extract<7:0>(v6724)))
  t189 = zext<?>(v6739)
  t190 = concat(extract<63:16>(v6740), 0x0)
  t191 = concat(extract<63:8>(v6587), (extract<7:0>(v6493) - extract<7:0>(v6724)))
  t192 = zext<?>(v6754)
  t193 = zext<?>(v6765)
  t194 = concat(extract<63:16>(v6766), 0x0)
  t195 = concat(extract<63:8>(v6768), extract<7:0>((v6742 + v6724)))
  t196 = (v6868 * v6870)
  t197 = (v6876 * v6870)
  t198 = (v6882 + v6878)
  t199 = (v6878 - v6892)
  t200 = (v6904 + v6896)
  t201 = (v6896 - v6914)
  t202 = (v6926 + v6918)
  t203 = (v6948 + v6940)
  t204 = (v6872 + v2801)
  t205 = (v6962 + v6892)
  t206 = (v6970 + v6914)
  t207 = (v7002 + v6994)
  t208 = (v7004 + v5215)
  t209 = (v7238 * v7236)
  t210 = (v7244 >> 0x20)
  t211 = (v7253 >> 0x3c)
  t212 = (v7246 >> (zext<64>(extract<7:0>(v7255)) & 0x3f))
  t213 = (v7262 ^ v7240)
  t214 = (v7269 * v7236)
  t215 = (v7276 ^ v7234)
  t216 = (v7289 * v7280)
  t217 = (v7295 ^ v7291)
  t218 = (v7337 * v7280)
  t219 = (v7343 ^ v7335)
  t220 = (v7352 * v7280)
  t221 = (v7358 ^ v7354)
  t222 = zext<?>(v7377)
  t223 = (v7339 ^ v7335)
  t224 = (v7410 | v7297)
  t225 = (((~(v7429) & ~(v7433)) == 1) ? v7412 : v7419)
  t226 = (v7437 + v7360)
  t227 = (v7441 * v7280)
  t228 = (v7447 ^ v7234)
  t229 = (v7449 ^ v7443)
  t230 = (v7463 * v7280)
  t231 = (v7469 - v7465)
  t232 = (v7527 * v7525)
  t233 = (v7533 >> 0x20)
  t234 = (v7542 >> 0x3c)
  t235 = (v7535 >> (zext<64>(extract<7:0>(v7544)) & 0x3f))
  t236 = (v7529 ^ v7551)
  t237 = (v7566 * v7525)
  t238 = (v7573 ^ v7523)
  t239 = (v7590 * v7577)
  t240 = (v7596 ^ v7592)
  t241 = (v7586 * v7577)
  t242 = (v7523 ^ v7584)
  t243 = (v7618 ^ v7614)
  t244 = (v7588 * v7577)
  t245 = (v7636 - v7632)
  t246 = (v7749 * v7747)
  t247 = (v7755 >> 0x20)
  t248 = (v7764 >> 0x3c)
  t249 = (v7757 >> (zext<64>(extract<7:0>(v7766)) & 0x3f))
  t250 = (v7773 ^ v7751)
  t251 = (v7780 * v7747)
  t252 = (v7787 ^ v7745)
  t253 = (v7798 * v7791)
  t254 = -(v7800)
  t255 = (v7816 * v7791)
  t256 = -(v7818)
  t257 = (v7834 * v7791)
  t258 = -(v7836)
  t259 = (v7852 * v7791)
  t260 = -(v7854)
  t261 = (v7870 * v7791)
  t262 = (v7876 ^ v7745)
  t263 = (v7878 ^ v7872)
  t264 = (v7892 * v7791)
  t265 = (v7898 - v7894)
  t266 = (v7962 * v7960)
  t267 = (v7968 >> 0x20)
  t268 = (v7977 >> 0x3c)
  t269 = (v7970 >> (zext<64>(extract<7:0>(v7979)) & 0x3f))
  t270 = (v7986 ^ v7964)
  t271 = (v7993 * v7960)
  t272 = (v8000 ^ v7885)
  t273 = (v8011 * v8004)
  t274 = (v8017 ^ v8013)
  t275 = (v8026 * v8004)
  t276 = (v8032 ^ v8028)
  t277 = (v8041 * v8004)
  t278 = (v8047 ^ v8043)
  t279 = extract<63:56>(v2059)
  t280 = extract<55:48>(v2059)
  t281 = extract<47:40>(v2059)
  t282 = extract<39:32>(v2059)
  t283 = extract<31:24>(v2059)
  t284 = extract<23:16>(v2059)
  t285 = extract<15:8>(v2059)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2056)
  t294 = extract<55:48>(v2056)
  t295 = extract<47:40>(v2056)
  t296 = extract<39:32>(v2056)
  t297 = extract<31:24>(v2056)
  t298 = extract<23:16>(v2056)
  t299 = extract<15:8>(v2056)
  t300 = extract<63:56>(v2048)
  t301 = extract<55:48>(v2048)
  t302 = extract<47:40>(v2048)
  t303 = extract<39:32>(v2048)
  t304 = extract<31:24>(v2048)
  t305 = extract<23:16>(v2048)
  t306 = extract<15:8>(v2048)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = extract<63:56>(v2055)
  t315 = extract<55:48>(v2055)
  t316 = extract<47:40>(v2055)
  t317 = extract<39:32>(v2055)
  t318 = extract<31:24>(v2055)
  t319 = extract<23:16>(v2055)
  t320 = extract<15:8>(v2055)
  t321 = extract<63:56>(v2054)
  t322 = extract<55:48>(v2054)
  t323 = extract<47:40>(v2054)
  t324 = extract<39:32>(v2054)
  t325 = extract<31:24>(v2054)
  t326 = extract<23:16>(v2054)
  t327 = extract<15:8>(v2054)
  t328 = extract<63:56>(v2051)
  t329 = extract<55:48>(v2051)
  t330 = extract<47:40>(v2051)
  t331 = extract<39:32>(v2051)
  t332 = extract<31:24>(v2051)
  t333 = extract<23:16>(v2051)
  t334 = extract<15:8>(v2051)
  t335 = extract<63:56>(v2247)
  t336 = extract<55:48>(v2247)
  t337 = extract<47:40>(v2247)
  t338 = extract<39:32>(v2247)
  t339 = extract<31:24>(v2247)
  t340 = extract<23:16>(v2247)
  t341 = extract<15:8>(v2247)
  t342 = extract<63:56>(v2058)
  t343 = extract<55:48>(v2058)
  t344 = extract<47:40>(v2058)
  t345 = extract<39:32>(v2058)
  t346 = extract<31:24>(v2058)
  t347 = extract<23:16>(v2058)
  t348 = extract<15:8>(v2058)
  t349 = extract<63:56>(v2053)
  t350 = extract<55:48>(v2053)
  t351 = extract<47:40>(v2053)
  t352 = extract<39:32>(v2053)
  t353 = extract<31:24>(v2053)
  t354 = extract<23:16>(v2053)
  t355 = extract<15:8>(v2053)
  t356 = extract<63:56>(v2057)
  t357 = extract<55:48>(v2057)
  t358 = extract<47:40>(v2057)
  t359 = extract<39:32>(v2057)
  t360 = extract<31:24>(v2057)
  t361 = extract<23:16>(v2057)
  t362 = extract<15:8>(v2057)
  t363 = (v2829 - 0x28)
  t364 = (extract<31:0>(v2820) + zext<?>(v2838))
  t365 = extract<63:56>(v2862)
  t366 = extract<55:48>(v2862)
  t367 = extract<47:40>(v2862)
  t368 = extract<39:32>(v2862)
  t369 = extract<31:24>(v2862)
  t370 = extract<23:16>(v2862)
  t371 = extract<15:8>(v2862)
  t372 = extract<63:56>(v3279)
  t373 = extract<55:48>(v3279)
  t374 = extract<47:40>(v3279)
  t375 = extract<39:32>(v3279)
  t376 = extract<31:24>(v3279)
  t377 = extract<23:16>(v3279)
  t378 = extract<15:8>(v3279)
  t379 = extract<63:56>(v3296)
  t380 = extract<55:48>(v3296)
  t381 = extract<47:40>(v3296)
  t382 = extract<39:32>(v3296)
  t383 = extract<31:24>(v3296)
  t384 = extract<23:16>(v3296)
  t385 = extract<15:8>(v3296)
  t386 = extract<63:56>(v3321)
  t387 = extract<55:48>(v3321)
  t388 = extract<47:40>(v3321)
  t389 = extract<39:32>(v3321)
  t390 = extract<31:24>(v3321)
  t391 = extract<23:16>(v3321)
  t392 = extract<15:8>(v3321)
  t393 = extract<63:56>(v3340)
  t394 = extract<55:48>(v3340)
  t395 = extract<47:40>(v3340)
  t396 = extract<39:32>(v3340)
  t397 = extract<31:24>(v3340)
  t398 = extract<23:16>(v3340)
  t399 = extract<15:8>(v3340)
  t400 = extract<63:56>(v3359)
  t401 = extract<55:48>(v3359)
  t402 = extract<47:40>(v3359)
  t403 = extract<39:32>(v3359)
  t404 = extract<31:24>(v3359)
  t405 = extract<23:16>(v3359)
  t406 = extract<15:8>(v3359)
  t407 = (v3452 - v3459)
  t408 = (extract<31:0>(v3478) & extract<31:0>(v3401))
  t409 = extract<63:56>(v3525)
  t410 = extract<55:48>(v3525)
  t411 = extract<47:40>(v3525)
  t412 = extract<39:32>(v3525)
  t413 = extract<31:24>(v3524)
  t414 = extract<23:16>(v3524)
  t415 = extract<15:8>(v3524)
  t416 = extract<31:0>(v4023)
  t417 = extract<63:56>(v4178)
  t418 = extract<55:48>(v4178)
  t419 = extract<47:40>(v4178)
  t420 = extract<39:32>(v4178)
  t421 = extract<31:24>(v4178)
  t422 = extract<23:16>(v4178)
  t423 = extract<15:8>(v4178)
  t424 = extract<63:56>(v4306)
  t425 = extract<55:48>(v4306)
  t426 = extract<47:40>(v4306)
  t427 = extract<39:32>(v4306)
  t428 = extract<31:24>(v4306)
  t429 = extract<23:16>(v4306)
  t430 = extract<15:8>(v4306)
  t431 = extract<63:56>(v4319)
  t432 = extract<55:48>(v4319)
  t433 = extract<47:40>(v4319)
  t434 = extract<39:32>(v4319)
  t435 = extract<31:24>(v4319)
  t436 = extract<23:16>(v4319)
  t437 = extract<15:8>(v4319)
  t438 = extract<63:56>(v4332)
  t439 = extract<55:48>(v4332)
  t440 = extract<47:40>(v4332)
  t441 = extract<39:32>(v4332)
  t442 = extract<31:24>(v4332)
  t443 = extract<23:16>(v4332)
  t444 = extract<15:8>(v4332)
  t445 = extract<31:0>(v5040)
  t446 = extract<63:56>(v5101)
  t447 = extract<55:48>(v5101)
  t448 = extract<47:40>(v5101)
  t449 = extract<39:32>(v5101)
  t450 = extract<31:24>(v5101)
  t451 = extract<23:16>(v5101)
  t452 = extract<15:8>(v5101)
  t453 = extract<63:56>(v5215)
  t454 = extract<55:48>(v5215)
  t455 = extract<47:40>(v5215)
  t456 = extract<39:32>(v5215)
  t457 = extract<31:24>(v5215)
  t458 = extract<23:16>(v5215)
  t459 = extract<15:8>(v5215)
  t460 = extract<63:56>(v5223)
  t461 = extract<55:48>(v5223)
  t462 = extract<47:40>(v5223)
  t463 = extract<39:32>(v5223)
  t464 = extract<31:24>(v5223)
  t465 = extract<23:16>(v5223)
  t466 = extract<15:8>(v5223)
  t467 = extract<63:56>(v5368)
  t468 = extract<55:48>(v5368)
  t469 = extract<47:40>(v5368)
  t470 = extract<39:32>(v5368)
  t471 = extract<31:24>(v5368)
  t472 = extract<23:16>(v5368)
  t473 = extract<15:8>(v5368)
  t474 = extract<63:56>(v5703)
  t475 = extract<55:48>(v5703)
  t476 = extract<47:40>(v5703)
  t477 = extract<39:32>(v5703)
  t478 = extract<31:24>(v5703)
  t479 = extract<23:16>(v5703)
  t480 = extract<15:8>(v5703)
  t481 = extract<63:56>(v5874)
  t482 = extract<55:48>(v5874)
  t483 = extract<47:40>(v5874)
  t484 = extract<39:32>(v5874)
  t485 = extract<31:24>(v5874)
  t486 = extract<23:16>(v5874)
  t487 = extract<15:8>(v5874)
  t488 = extract<63:56>(v5939)
  t489 = extract<55:48>(v5939)
  t490 = extract<47:40>(v5939)
  t491 = extract<39:32>(v5939)
  t492 = extract<31:24>(v5939)
  t493 = extract<23:16>(v5939)
  t494 = extract<15:8>(v5939)
  t495 = extract<63:56>(v5970)
  t496 = extract<55:48>(v5970)
  t497 = extract<47:40>(v5970)
  t498 = extract<39:32>(v5970)
  t499 = extract<31:24>(v5970)
  t500 = extract<23:16>(v5970)
  t501 = extract<15:8>(v5970)
  t502 = extract<63:56>(v6022)
  t503 = extract<55:48>(v6022)
  t504 = extract<47:40>(v6022)
  t505 = extract<39:32>(v6022)
  t506 = extract<31:24>(v6022)
  t507 = extract<23:16>(v6022)
  t508 = extract<15:8>(v6022)
  t509 = extract<63:56>(v6055)
  t510 = extract<55:48>(v6055)
  t511 = extract<47:40>(v6055)
  t512 = extract<39:32>(v6055)
  t513 = extract<31:24>(v6055)
  t514 = extract<23:16>(v6055)
  t515 = extract<15:8>(v6055)
  t516 = extract<31:0>(v6221)
  t517 = extract<31:0>(v6313)
  t518 = extract<63:56>(v6375)
  t519 = extract<55:48>(v6375)
  t520 = extract<47:40>(v6375)
  t521 = extract<39:32>(v6375)
  t522 = extract<31:24>(v6375)
  t523 = extract<23:16>(v6375)
  t524 = extract<15:8>(v6375)
  t525 = extract<31:0>(v6493)
  t526 = extract<7:0>(v6692)
  t527 = extract<23:16>(v6660)
  t528 = extract<15:8>(v6660)
  t529 = extract<7:0>(v6660)
  t530 = extract<31:0>(v6660)
  t531 = extract<15:8>(v6710)
  t532 = extract<7:0>(v6710)
  t533 = extract<15:0>(v6710)
  t534 = extract<31:0>(v6731)
  t535 = extract<31:0>((v6742 + v6724))
  t536 = extract<31:0>(v6757)
  t537 = extract<63:56>(v7072)
  t538 = extract<55:48>(v7072)
  t539 = extract<47:40>(v7072)
  t540 = extract<39:32>(v7072)
  t541 = extract<31:24>(v7072)
  t542 = extract<23:16>(v7072)
  t543 = extract<15:8>(v7072)
  t544 = extract<63:56>(v7076)
  t545 = extract<55:48>(v7076)
  t546 = extract<47:40>(v7076)
  t547 = extract<39:32>(v7076)
  t548 = extract<31:24>(v7076)
  t549 = extract<23:16>(v7076)
  t550 = extract<15:8>(v7076)
  t551 = extract<63:56>(v7096)
  t552 = extract<55:48>(v7096)
  t553 = extract<47:40>(v7096)
  t554 = extract<39:32>(v7096)
  t555 = extract<31:24>(v7096)
  t556 = extract<23:16>(v7096)
  t557 = extract<15:8>(v7096)
  t558 = extract<63:56>(v7092)
  t559 = extract<55:48>(v7092)
  t560 = extract<47:40>(v7092)
  t561 = extract<39:32>(v7092)
  t562 = extract<31:24>(v7092)
  t563 = extract<23:16>(v7092)
  t564 = extract<15:8>(v7092)
  t565 = extract<63:56>(v7050)
  t566 = extract<55:48>(v7050)
  t567 = extract<47:40>(v7050)
  t568 = extract<39:32>(v7050)
  t569 = extract<31:24>(v7050)
  t570 = extract<23:16>(v7050)
  t571 = extract<15:8>(v7050)
  t572 = extract<63:56>(v7106)
  t573 = extract<55:48>(v7106)
  t574 = extract<47:40>(v7106)
  t575 = extract<39:32>(v7106)
  t576 = extract<31:24>(v7106)
  t577 = extract<23:16>(v7106)
  t578 = extract<15:8>(v7106)
  t579 = extract<63:56>(v7084)
  t580 = extract<55:48>(v7084)
  t581 = extract<47:40>(v7084)
  t582 = extract<39:32>(v7084)
  t583 = extract<31:24>(v7084)
  t584 = extract<23:16>(v7084)
  t585 = extract<15:8>(v7084)
  t586 = extract<63:56>(v7078)
  t587 = extract<55:48>(v7078)
  t588 = extract<47:40>(v7078)
  t589 = extract<39:32>(v7078)
  t590 = extract<31:24>(v7078)
  t591 = extract<23:16>(v7078)
  t592 = extract<15:8>(v7078)
  t593 = extract<63:56>(v7066)
  t594 = extract<55:48>(v7066)
  t595 = extract<47:40>(v7066)
  t596 = extract<39:32>(v7066)
  t597 = extract<31:24>(v7066)
  t598 = extract<23:16>(v7066)
  t599 = extract<15:8>(v7066)
  t600 = extract<31:0>(v7360)
  t601 = -(v7394)
  t602 = extract<63:56>(v7234)
  t603 = extract<55:48>(v7234)
  t604 = extract<47:40>(v7234)
  t605 = extract<39:32>(v7234)
  t606 = extract<31:24>(v7234)
  t607 = extract<23:16>(v7234)
  t608 = extract<15:8>(v7234)
  t609 = (v7439 - v7598)
  t610 = extract<63:56>(v7297)
  t611 = extract<55:48>(v7297)
  t612 = extract<47:40>(v7297)
  t613 = extract<39:32>(v7297)
  t614 = extract<31:24>(v7297)
  t615 = extract<23:16>(v7297)
  t616 = extract<15:8>(v7297)
  t617 = extract<63:56>(v7360)
  t618 = extract<55:48>(v7360)
  t619 = extract<47:40>(v7360)
  t620 = extract<39:32>(v7360)
  t621 = extract<31:24>(v7360)
  t622 = extract<23:16>(v7360)
  t623 = extract<15:8>(v7360)
  t624 = extract<63:56>(v7437)
  t625 = extract<55:48>(v7437)
  t626 = extract<47:40>(v7437)
  t627 = extract<39:32>(v7437)
  t628 = extract<31:24>(v7437)
  t629 = extract<23:16>(v7437)
  t630 = extract<15:8>(v7437)
  t631 = extract<63:56>(v7659)
  t632 = extract<55:48>(v7659)
  t633 = extract<47:40>(v7659)
  t634 = extract<39:32>(v7659)
  t635 = extract<31:24>(v7659)
  t636 = extract<23:16>(v7659)
  t637 = extract<15:8>(v7659)
  t638 = extract<63:56>(v7656)
  t639 = extract<55:48>(v7656)
  t640 = extract<47:40>(v7656)
  t641 = extract<39:32>(v7656)
  t642 = extract<31:24>(v7656)
  t643 = extract<23:16>(v7656)
  t644 = extract<15:8>(v7656)
  t645 = extract<63:56>(v7743)
  t646 = extract<55:48>(v7743)
  t647 = extract<47:40>(v7743)
  t648 = extract<39:32>(v7743)
  t649 = extract<31:24>(v7743)
  t650 = extract<23:16>(v7743)
  t651 = extract<15:8>(v7743)
  t652 = extract<63:56>(v7745)
  t653 = extract<55:48>(v7745)
  t654 = extract<47:40>(v7745)
  t655 = extract<39:32>(v7745)
  t656 = extract<31:24>(v7745)
  t657 = extract<23:16>(v7745)
  t658 = extract<15:8>(v7745)
  t659 = (v8034 & v8019)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a6102f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180de1e79: mov rbp, rsp
    rbp = v2777;

    // 0x180de1e83: mov r15, r12
    r15 = v2673;

    // 0x180de1e86: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180de1e92: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180de1e9a: lea rcx, [rax + 0x28]
    rcx = t1;

    // 0x180de1e9e: mov rsi, rax
    rsi = v2814;

    // 0x180de1ea1: shr rsi, 0x2a
    rsi = t2;

    // 0x180de1eaf: and rcx, rdx
    rcx = t3;

    // 0x180de1eb6: adc esi, 0
    rsi = t4;

    // 0x180de1eb9: mov r12, qword ptr [r12 + 0x19c]
    r12 = v2738;

    // 0x180de1ec1: shl rsi, 0x2a
    rsi = t5;

    // 0x180de1ec5: or rsi, rcx
    rsi = t6;

    // 0x180de1ec8: mov r10, rsi
    r10 = v2862;

    // 0x180de1ee1: mov r8, rdx
    r8 = v2899;

    // 0x180de1eeb: mov r14, rcx
    r14 = v2903;

    // 0x180de1efe: mov rdx, rcx
    rdx = v2916;

    // 0x180de1f11: imul rsi, r8
    rsi = v2936;

    // 0x180de1f3c: imul rdx, r8
    rdx = v2994;

    // 0x180de1f40: mov r11, r8
    r11 = v2901;

    // 0x180de1f57: mov rdi, rax
    rdi = v2814;

    // 0x180de1f5a: xor rdi, rdx
    rdi = t7;

    // 0x180de1f5d: imul rdi, rdx
    rdi = t8;

    // 0x180de1f61: mov rcx, rdi
    rcx = v3046;

    // 0x180de1f64: shr rcx, 0x3c
    rcx = t9;

    // 0x180de1f68: mov rbx, rdi
    rbx = v3046;

    // 0x180de1f6b: shr rbx, 0x20
    rbx = t10;

    // 0x180de1f6f: shr rbx, cl
    rbx = t11;

    // 0x180de1f7c: mov r9, rax
    r9 = v2814;

    // 0x180de1f7f: xor r9, r8
    r9 = t12;

    // 0x180de1f82: imul r9, r8
    r9 = t13;

    // 0x180de1f86: mov rcx, r9
    rcx = v3086;

    // 0x180de1f89: shr rcx, 0x3c
    rcx = t14;

    // 0x180de1f8d: mov rsi, r9
    rsi = v3086;

    // 0x180de1f90: shr rsi, 0x20
    rsi = t15;

    // 0x180de1f94: shr rsi, cl
    rsi = t16;

    // 0x180de1f97: xor rbx, rdi
    rbx = t17;

    // 0x180de1f9a: imul rbx, rdx
    rbx = t18;

    // 0x180de1f9e: xor rsi, r9
    rsi = t19;

    // 0x180de1fa1: imul rsi, r8
    rsi = t20;

    // 0x180de1faf: mov r8, rax
    r8 = v2814;

    // 0x180de1fb2: xor r8, rdi
    r8 = t21;

    // 0x180de1fb5: imul r8, rdi
    r8 = t22;

    // 0x180de1fb9: mov rcx, r8
    rcx = v3148;

    // 0x180de1fbc: shr rcx, 0x3c
    rcx = t23;

    // 0x180de1fc0: mov rdx, r8
    rdx = v3148;

    // 0x180de1fc3: shr rdx, 0x20
    rdx = t24;

    // 0x180de1fc7: shr rdx, cl
    rdx = t25;

    // 0x180de1fca: xor rdx, r8
    rdx = t26;

    // 0x180de1fcd: imul rdx, rdi
    rdx = t27;

    // 0x180de1fd1: xor rdx, rsi
    rdx = t28;

    // 0x180de1fde: mov r8, rax
    r8 = v2814;

    // 0x180de1fe1: xor r8, rdi
    r8 = t29;

    // 0x180de1fe4: imul r8, rdi
    r8 = t30;

    // 0x180de1fe8: mov rcx, r8
    rcx = v3206;

    // 0x180de1feb: shr rcx, 0x3c
    rcx = t31;

    // 0x180de1fef: mov r9, r8
    r9 = v3206;

    // 0x180de1ff2: shr r9, 0x20
    r9 = t32;

    // 0x180de1ff6: shr r9, cl
    r9 = t33;

    // 0x180de2003: xor rcx, rdx
    rcx = t34;

    // 0x180de2006: xor r9, r8
    r9 = t35;

    // 0x180de2009: imul r9, rdi
    r9 = t36;

    // 0x180de200d: xor r9, rsi
    r9 = t37;

    // 0x180de201a: xor r8, r9
    r8 = t38;

    // 0x180de201d: sub r14, r10
    r14 = t39;

    // 0x180de2020: imul r14, r11
    r14 = v3271;

    // 0x180de2028: mov r14, r11
    r14 = v3006;

    // 0x180de202b: mov rdi, qword ptr [r15 + 0xa0]
    rdi = v2055;

    // 0x180de2043: sub rdx, rdi
    rdx = t40;

    // 0x180de2046: mov rdi, qword ptr [r15 + 0xb8]
    rdi = v2054;

    // 0x180de204d: add rdi, rdx
    rdi = t41;

    // 0x180de2057: add rdx, qword ptr [r15 + 0xc8]
    rdx = t42;

    // 0x180de2062: xor rbx, rsi
    rbx = t43;

    // 0x180de2073: add r10, rbx
    r10 = t44;

    // 0x180de2078: or r8, rcx
    r8 = t45;

    // 0x180de207b: sete dil
    rdi = t46;

    // 0x180de2089: xor rax, r8
    rax = t47;

    // 0x180de208c: imul rax, r8
    rax = t48;

    // 0x180de2090: mov rcx, rax
    rcx = v3412;

    // 0x180de2093: shr rcx, 0x3c
    rcx = t49;

    // 0x180de2097: mov r9, rax
    r9 = v3412;

    // 0x180de209a: shr r9, 0x20
    r9 = t50;

    // 0x180de209e: shr r9, cl
    r9 = t51;

    // 0x180de20a1: xor r9, rax
    r9 = t52;

    // 0x180de20a4: imul r9, r8
    r9 = t53;

    // 0x180de20a8: xor r9, rsi
    r9 = t54;

    // 0x180de20ba: sete cl
    rcx = t55;

    // 0x180de20bd: mov rdx, rcx
    rdx = v3476;

    // 0x180de20d1: mov rsi, rcx
    rsi = v3480;

    // 0x180de20d4: mov r9, rcx
    r9 = v3480;

    // 0x180de20de: mov rcx, rsi
    rcx = v3495;

    // 0x180de20e5: mov r8, rsi
    r8 = v3495;

    // 0x180de20ef: and edx, edi
    rdx = t56;

    // 0x180de2106: mov rdi, r9
    rdi = v3486;

    // 0x180de2110: mov rcx, rdi
    rcx = v3565;

    // 0x180de2117: mov rsi, rdi
    rsi = v3565;

    // 0x180de2128: imul r10, rdx
    r10 = t57;

    // 0x180de2136: sub rax, r10
    rax = t58;

    // 0x180de214a: imul rax, rcx
    rax = v3611;

    // 0x180de2174: mov r8, r9
    r8 = v3486;

    // 0x180de2177: mov r11, r9
    r11 = v3486;

    // 0x180de2181: mov rcx, r8
    rcx = v3704;

    // 0x180de2188: mov r9, r8
    r9 = v3704;

    // 0x180de21a9: sete bl
    rbx = t59;

    // 0x180de21b6: mov r8, r11
    r8 = v3695;

    // 0x180de21c4: mov rcx, r8
    rcx = v3785;

    // 0x180de21cb: mov r9, r8
    r9 = v3785;

    // 0x180de21dc: and bl, r14b
    rbx = t59;

    // 0x180de21e2: and bl, dl
    rbx = t59;

    // 0x180de2209: mov r8, r11
    r8 = v3695;

    // 0x180de2213: mov rcx, r8
    rcx = v3887;

    // 0x180de221a: mov r9, r8
    r9 = v3887;

    // 0x180de2235: add rax, r10
    rax = t60;

    // 0x180de2238: mov rcx, r9
    rcx = v3927;

    // 0x180de223b: sub rcx, rax
    rcx = t61;

    // 0x180de2248: add r14, rcx
    r14 = t62;

    // 0x180de2276: mov r8, r12
    r8 = v2853;

    // 0x180de2279: seta bl
    rbx = t63;

    // 0x180de227c: add r14, rax
    r14 = v3945;

    // 0x180de227f: mov r11, qword ptr [r15 + 0x170]
    r11 = v2411;

    // 0x180de2290: mov rdi, r11
    rdi = v4033;

    // 0x180de2293: xor rdi, rsi
    rdi = v4035;

    // 0x180de229a: mov rcx, rdi
    rcx = v4046;

    // 0x180de22a1: mov rdx, rdi
    rdx = v4046;

    // 0x180de22b5: mov r10, r11
    r10 = v4033;

    // 0x180de22b8: xor r10, r9
    r10 = v4075;

    // 0x180de22bf: mov rcx, r10
    rcx = v4086;

    // 0x180de22c6: mov rax, r10
    rax = v4086;

    // 0x180de22e1: mov r13, r12
    r13 = v2853;

    // 0x180de22e6: mov r9d, ebx
    r9 = t64;

    // 0x180de22f6: sub rsi, r14
    rsi = t65;

    // 0x180de2303: imul rsi, rcx
    rsi = v4157;

    // 0x180de2324: mov rbx, rcx
    rbx = v4227;

    // 0x180de2338: mov rsi, r11
    rsi = v4033;

    // 0x180de233b: xor rsi, r8
    rsi = v4242;

    // 0x180de2342: mov rcx, rsi
    rcx = v4253;

    // 0x180de2349: mov rdi, rsi
    rdi = v4253;

    // 0x180de2350: shr rdi, cl
    rdi = v4268;

    // 0x180de235a: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x180de2361: mov rcx, qword ptr [r15 + 8]
    rcx = v2059;

    // 0x180de2369: mov rcx, qword ptr [r15 + 0x38]
    rcx = v2050;

    // 0x180de2374: mov rcx, qword ptr [r15 + 0x78]
    rcx = v2048;

    // 0x180de237c: mov r12, qword ptr [r15 + 0x80]
    r12 = v2049;

    // 0x180de2383: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2862;

    // 0x180de2387: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3279;

    // 0x180de23cd: mov rsi, r11
    rsi = v4033;

    // 0x180de23d0: xor rsi, r10
    rsi = v4408;

    // 0x180de23d7: mov rcx, rsi
    rcx = v4430;

    // 0x180de23de: mov rdi, rsi
    rdi = v4430;

    // 0x180de23f2: mov r8, qword ptr [rbp - 0x20]
    r8 = v2956;

    // 0x180de2437: xor r11, rsi
    r11 = v4546;

    // 0x180de243e: mov rcx, r11
    rcx = v4555;

    // 0x180de2445: mov r8, r11
    r8 = v4555;

    // 0x180de2460: mov rax, r8
    rax = v4595;

    // 0x180de2463: sub rax, r14
    rax = t66;

    // 0x180de2466: mov r11, qword ptr [rbp - 0x50]
    r11 = v4178;

    // 0x180de246a: sub rax, r11
    rax = t67;

    // 0x180de2477: add r9, rax
    r9 = t68;

    // 0x180de2493: mov r10, r13
    r10 = v4139;

    // 0x180de24b0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4332;

    // 0x180de24b4: mov rdx, rdi
    rdx = v4703;

    // 0x180de24b7: xor rdx, rax
    rdx = t69;

    // 0x180de24ba: imul rdx, rax
    rdx = t70;

    // 0x180de24be: mov rcx, rdx
    rcx = v4714;

    // 0x180de24c1: shr rcx, 0x3c
    rcx = t71;

    // 0x180de24c5: mov rsi, rdx
    rsi = v4714;

    // 0x180de24c8: shr rsi, 0x20
    rsi = t72;

    // 0x180de24cc: shr rsi, cl
    rsi = t73;

    // 0x180de24cf: xor rsi, rdx
    rsi = t74;

    // 0x180de24dc: mov rbx, rdi
    rbx = v4703;

    // 0x180de24df: xor rbx, r15
    rbx = t75;

    // 0x180de24e2: imul rbx, r15
    rbx = t76;

    // 0x180de24e6: mov rcx, rbx
    rcx = v4761;

    // 0x180de24e9: shr rcx, 0x3c
    rcx = t77;

    // 0x180de24ed: mov rdx, rbx
    rdx = v4761;

    // 0x180de24f0: shr rdx, 0x20
    rdx = t78;

    // 0x180de24f4: shr rdx, cl
    rdx = t79;

    // 0x180de24f7: imul rsi, rax
    rsi = t80;

    // 0x180de24fb: xor rdx, rbx
    rdx = t81;

    // 0x180de24fe: imul rdx, r15
    rdx = t82;

    // 0x180de2502: xor rdx, rsi
    rdx = t83;

    // 0x180de250f: mov r15, rdi
    r15 = v4703;

    // 0x180de2512: xor r15, rax
    r15 = t84;

    // 0x180de2515: imul r15, rax
    r15 = t85;

    // 0x180de2519: mov rcx, r15
    rcx = v4823;

    // 0x180de251c: shr rcx, 0x3c
    rcx = t86;

    // 0x180de2520: mov rbx, r15
    rbx = v4823;

    // 0x180de2523: shr rbx, 0x20
    rbx = t87;

    // 0x180de2527: shr rbx, cl
    rbx = t88;

    // 0x180de2534: xor rcx, rdx
    rcx = t89;

    // 0x180de2537: xor rbx, r15
    rbx = t90;

    // 0x180de253a: imul rbx, rax
    rbx = t91;

    // 0x180de253e: xor rbx, rsi
    rbx = t92;

    // 0x180de254b: xor r15, rbx
    r15 = t93;

    // 0x180de254e: or r15, rcx
    r15 = t94;

    // 0x180de255b: mov rdx, rdi
    rdx = v4703;

    // 0x180de255e: xor rdx, rax
    rdx = t95;

    // 0x180de2561: imul rdx, rax
    rdx = t96;

    // 0x180de2565: mov rcx, rdx
    rcx = v4906;

    // 0x180de2568: shr rcx, 0x3c
    rcx = t97;

    // 0x180de256c: mov rbx, rdx
    rbx = v4906;

    // 0x180de256f: shr rbx, 0x20
    rbx = t98;

    // 0x180de2573: shr rbx, cl
    rbx = t99;

    // 0x180de2576: xor rbx, rdx
    rbx = t100;

    // 0x180de2579: imul rbx, rax
    rbx = t101;

    // 0x180de257d: xor rbx, rsi
    rbx = t102;

    // 0x180de258a: xor rcx, rbx
    rcx = t103;

    // 0x180de25a1: lea rax, [r11 + r9]
    rax = v4623;

    // 0x180de25a5: add rax, r14
    rax = t104;

    // 0x180de25b2: sub rdx, rax
    rdx = t105;

    // 0x180de25c3: or rcx, r15
    rcx = t106;

    // 0x180de25c6: sete bl
    rbx = t107;

    // 0x180de25c9: mov r10d, ebx
    r10 = t108;

    // 0x180de25d9: xor rdi, rbx
    rdi = t109;

    // 0x180de25dc: imul rdi, rbx
    rdi = t110;

    // 0x180de25e0: mov rcx, rdi
    rcx = v5061;

    // 0x180de25e3: shr rcx, 0x3c
    rcx = t111;

    // 0x180de25e7: mov r8, rdi
    r8 = v5061;

    // 0x180de25ea: shr r8, 0x20
    r8 = t112;

    // 0x180de25ee: shr r8, cl
    r8 = t113;

    // 0x180de25f1: xor r8, rdi
    r8 = t114;

    // 0x180de25f4: imul r8, rbx
    r8 = t115;

    // 0x180de25f8: xor r8, rsi
    r8 = t116;

    // 0x180de2602: mov rcx, r8
    rcx = v5101;

    // 0x180de2605: sub rcx, r14
    rcx = t117;

    // 0x180de2608: sub rcx, r11
    rcx = t118;

    // 0x180de260b: sub rcx, r9
    rcx = v5129;

    // 0x180de260e: sub rcx, rdx
    rcx = v5137;

    // 0x180de261b: add rsi, rcx
    rsi = t119;

    // 0x180de261e: add rax, qword ptr [rbp - 0x78]
    rax = t120;

    // 0x180de2622: add rax, rdx
    rax = v5163;

    // 0x180de262f: add rcx, rax
    rcx = t121;

    // 0x180de2632: mov eax, r10d
    rax = t108;

    // 0x180de263c: mov rdi, rax
    rdi = v5191;

    // 0x180de2646: add rcx, rsi
    rcx = v5181;

    // 0x180de2649: mov r10, rcx
    r10 = v5215;

    // 0x180de2650: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3525;

    // 0x180de2654: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4306;

    // 0x180de2658: imul rdx, rcx
    rdx = t122;

    // 0x180de2666: imul rax, rdx
    rax = t123;

    // 0x180de266a: add rax, rcx
    rax = t124;

    // 0x180de266d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3695;

    // 0x180de2671: sub rsi, rcx
    rsi = t125;

    // 0x180de267e: imul rcx, rdx
    rcx = t126;

    // 0x180de2682: add rsi, rcx
    rsi = t127;

    // 0x180de2685: mov r15, qword ptr [rbp - 0x10]
    r15 = v3975;

    // 0x180de2689: or r15, qword ptr [rbp - 0x80]
    r15 = v3632;

    // 0x180de268d: imul rsi, r15
    rsi = v5274;

    // 0x180de2695: add rax, rsi
    rax = t128;

    // 0x180de2698: sub rcx, rsi
    rcx = t129;

    // 0x180de269b: mov r9, qword ptr [rbp - 0x20]
    r9 = v5009;

    // 0x180de269f: or r9, rdi
    r9 = v5202;

    // 0x180de26a2: mov rdx, r9
    rdx = v5324;

    // 0x180de26a5: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4165;

    // 0x180de26ac: or rdx, r14
    rdx = v5333;

    // 0x180de26b3: mov rsi, rdx
    rsi = v5335;

    // 0x180de26b6: mov r13, qword ptr [rbp - 0x30]
    r13 = v4645;

    // 0x180de26ba: or rsi, r13
    rsi = v5353;

    // 0x180de26bd: imul rcx, rsi
    rcx = v5314;

    // 0x180de26c1: add rcx, rax
    rcx = t130;

    // 0x180de26ce: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4139;

    // 0x180de26d8: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4319;

    // 0x180de26df: sub r8, rdi
    r8 = t131;

    // 0x180de26ec: add rsi, r8
    rsi = t132;

    // 0x180de26ef: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4517;

    // 0x180de2701: mov r11b, byte ptr [rbp - 1]
    r11 = t133;

    // 0x180de2716: mov r8, qword ptr [rbp - 0x58]
    r8 = v3016;

    // 0x180de271a: mov rax, qword ptr [rax + r8]
    rax = v4351;

    // 0x180de2722: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2799;

    // 0x180de2730: mov r10, r8
    r10 = v5453;

    // 0x180de2733: setne cl
    rcx = t134;

    // 0x180de2743: or cl, r11b
    rcx = t134;

    // 0x180de2746: and cl, bl
    rcx = t135;

    // 0x180de274b: or rax, r9
    rax = v5324;

    // 0x180de2756: add r8, rsi
    r8 = v5483;

    // 0x180de275d: mov rax, r10
    rax = v5477;

    // 0x180de276d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4332;

    // 0x180de2771: sub rsi, rdi
    rsi = t136;

    // 0x180de277e: add r8, rsi
    r8 = t137;

    // 0x180de2781: mov rsi, r15
    rsi = v5284;

    // 0x180de2784: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3525;

    // 0x180de2788: or rsi, rcx
    rsi = t138;

    // 0x180de278b: mov r10, rsi
    r10 = v5583;

    // 0x180de278e: imul r10, r8
    r10 = t139;

    // 0x180de279f: mov r15, rdx
    r15 = v5378;

    // 0x180de27a5: sub r11, r10
    r11 = t140;

    // 0x180de27b2: add rbx, r11
    rbx = t141;

    // 0x180de27b5: sub r8, r10
    r8 = t142;

    // 0x180de27b8: add r10, rdi
    r10 = t143;

    // 0x180de27bb: mov rdi, r13
    rdi = v5355;

    // 0x180de27be: or rdi, r14
    rdi = v5333;

    // 0x180de27c1: imul rbx, rdi
    rbx = v5625;

    // 0x180de27c5: sub r8, rbx
    r8 = t144;

    // 0x180de27c8: add r10, rbx
    r10 = t145;

    // 0x180de27d5: add r11, r10
    r11 = t146;

    // 0x180de27e0: add r11, r8
    r11 = v5680;

    // 0x180de27e7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5440;

    // 0x180de27eb: mov r10, rdx
    r10 = v5722;

    // 0x180de2802: mov r8, rdx
    r8 = v5722;

    // 0x180de2805: mov rbx, rdx
    rbx = v5722;

    // 0x180de2817: or r8, r11
    r8 = v5737;

    // 0x180de281a: sub r12, r8
    r12 = t147;

    // 0x180de281d: imul rsi, r12
    rsi = t148;

    // 0x180de2838: sub r10, rsi
    r10 = t149;

    // 0x180de2845: add r11, r10
    r11 = t150;

    // 0x180de2848: imul r11, rdi
    r11 = v5832;

    // 0x180de284c: lea rdi, [rsi + r8]
    rdi = t151;

    // 0x180de2850: sub r12, rsi
    r12 = t152;

    // 0x180de2853: add rdi, r11
    rdi = t153;

    // 0x180de2856: sub r12, r11
    r12 = t154;

    // 0x180de285d: add r12, rdi
    r12 = v5854;

    // 0x180de2867: mov r8, rax
    r8 = v5548;

    // 0x180de286a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3632;

    // 0x180de286e: or rsi, rcx
    rsi = t155;

    // 0x180de2871: or rsi, r13
    rsi = v5897;

    // 0x180de2874: or rsi, qword ptr [rbp - 0x10]
    rsi = v5904;

    // 0x180de2878: or rsi, qword ptr [rbp - 0x38]
    rsi = t156;

    // 0x180de2886: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3296;

    // 0x180de288d: add rdx, rdi
    rdx = t157;

    // 0x180de289a: add rax, rdi
    rax = t158;

    // 0x180de28a1: sub rdi, rbx
    rdi = v5927;

    // 0x180de28a4: imul rdi, rsi
    rdi = t159;

    // 0x180de28a8: add rdi, rbx
    rdi = v5966;

    // 0x180de28bf: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3321;

    // 0x180de28c6: sub rdi, rax
    rdi = t160;

    // 0x180de28c9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5507;

    // 0x180de28d1: add rdx, rax
    rdx = t161;

    // 0x180de28d4: add rdi, rdx
    rdi = v6014;

    // 0x180de28de: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3340;

    // 0x180de28e2: sub rdi, rax
    rdi = t162;

    // 0x180de28e9: add rdi, rdx
    rdi = v6014;

    // 0x180de28f3: mov rax, qword ptr [rbp - 0xe0]
    rax = v4033;

    // 0x180de28fa: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4351;

    // 0x180de2901: sub rax, rcx
    rax = v6074;

    // 0x180de2908: add rax, rcx
    rax = v6076;

    // 0x180de291c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4293;

    // 0x180de2923: add rcx, qword ptr [rbp - 0x68]
    rcx = t163;

    // 0x180de2955: sub bl, cl
    rbx = t164;

    // 0x180de2957: add bl, 0xdb
    rbx = t165;

    // 0x180de295e: mov rax, qword ptr [rbp - 0x110]
    rax = v3006;

    // 0x180de296b: mov r13, qword ptr [rbp - 0x108]
    r13 = v3678;

    // 0x180de297c: mul bl
    rax = t166;

    // 0x180de297e: mov ebx, eax
    rbx = t167;

    // 0x180de29a6: mov r12, qword ptr [rbp - 0x100]
    r12 = v4227;

    // 0x180de29b0: add bl, cl
    rbx = t168;

    // 0x180de29b5: sub dil, bl
    rdi = t169;

    // 0x180de29c9: mov eax, dword ptr [rbp - 0x18]
    rax = t170;

    // 0x180de29cc: and al, dil
    rax = t171;

    // 0x180de29df: mov esi, eax
    rsi = t172;

    // 0x180de29e1: or sil, r10b
    rsi = t173;

    // 0x180de29e7: sub al, bl
    rax = t174;

    // 0x180de29e9: sub al, dl
    rax = t174;

    // 0x180de29f1: mov rax, qword ptr [rbp - 0x10]
    rax = v5939;

    // 0x180de29f5: add rax, r9
    rax = t175;

    // 0x180de2a00: mov rsi, r13
    rsi = v6201;

    // 0x180de2a05: shr rcx, 8
    rcx = t176;

    // 0x180de2a09: mov rdx, rax
    rdx = v6375;

    // 0x180de2a0c: sub rdx, rcx
    rdx = t177;

    // 0x180de2a0f: mov r9, qword ptr [rbp - 0x80]
    r9 = v3632;

    // 0x180de2a13: or r9, rsi
    r9 = v6422;

    // 0x180de2a16: imul r9, rdx
    r9 = v6414;

    // 0x180de2a1e: mov rdi, r12
    rdi = v6264;

    // 0x180de2a23: add r9, rcx
    r9 = t178;

    // 0x180de2a2a: sub r14, r9
    r14 = t179;

    // 0x180de2a31: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4293;

    // 0x180de2a49: add rcx, qword ptr [rbp - 0xd8]
    rcx = t180;

    // 0x180de2a65: mov rdi, rdx
    rdi = v6475;

    // 0x180de2a7f: mov r13, rdx
    r13 = v6533;

    // 0x180de2a90: add r13, r11
    r13 = v6515;

    // 0x180de2a96: mov rax, qword ptr [rbp - 0xf8]
    rax = v4964;

    // 0x180de2aa1: mov edi, ecx
    rdi = t181;

    // 0x180de2aa3: shr rcx, 8
    rcx = t182;

    // 0x180de2aa7: sub rcx, r13
    rcx = t183;

    // 0x180de2aaa: sub rcx, r15
    rcx = v6596;

    // 0x180de2aad: mov r12, qword ptr [rbp - 0xd0]
    r12 = v5191;

    // 0x180de2ab8: or r12, rax
    r12 = v6580;

    // 0x180de2abf: sub r8, r9
    r8 = t184;

    // 0x180de2ac2: sub r8, r14
    r8 = v6632;

    // 0x180de2ac9: add r14, r9
    r14 = v6446;

    // 0x180de2acc: add r14, r8
    r14 = v6652;

    // 0x180de2acf: add bl, byte ptr [rbp - 0x68]
    rbx = t168;

    // 0x180de2ad2: add bl, byte ptr [rbp - 0x60]
    rbx = t168;

    // 0x180de2ad5: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2799;

    // 0x180de2ae4: mov rax, r14
    rax = v6660;

    // 0x180de2ae7: shr rax, 0x30
    rax = t185;

    // 0x180de2afb: shr r14, 0x20
    r14 = t186;

    // 0x180de2b08: mov r8, qword ptr [rbp - 0x10]
    r8 = v6375;

    // 0x180de2b0c: shr r8, 0x38
    r8 = t187;

    // 0x180de2b10: sub sil, r8b
    rsi = t188;

    // 0x180de2b13: mov eax, esi
    rax = t189;

    // 0x180de2b15: mul r10b
    rax = t190;

    // 0x180de2b18: sub dil, r8b
    rdi = t191;

    // 0x180de2b1b: lea esi, [rax + r8]
    rsi = t192;

    // 0x180de2b1f: sub dil, al
    rdi = t191;

    // 0x180de2b22: mov eax, edi
    rax = t193;

    // 0x180de2b24: mul byte ptr [rbp - 0x18]
    rax = t194;

    // 0x180de2b27: add al, sil
    rax = t195;

    // 0x180de2b2a: add r15, r13
    r15 = v6564;

    // 0x180de2b35: add r15, rcx
    r15 = v6780;

    // 0x180de2b38: mov rax, r15
    rax = v6792;

    // 0x180de2b79: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3525;

    // 0x180de2b7d: imul rcx, rdx
    rcx = t196;

    // 0x180de2b8b: imul rsi, rdx
    rsi = t197;

    // 0x180de2b99: add rdx, rsi
    rdx = t198;

    // 0x180de2b9c: imul rdx, qword ptr [rbp - 0x48]
    rdx = v6884;

    // 0x180de2ba1: sub rsi, rdx
    rsi = t199;

    // 0x180de2bae: add rdi, rsi
    rdi = t200;

    // 0x180de2bb1: imul rdi, qword ptr [rbp - 0xa8]
    rdi = v6906;

    // 0x180de2bb9: sub rsi, rdi
    rsi = t201;

    // 0x180de2bc6: add r8, rsi
    r8 = t202;

    // 0x180de2bce: sub rsi, r8
    rsi = v6918;

    // 0x180de2bdb: add r9, rsi
    r9 = t203;

    // 0x180de2be3: add rcx, qword ptr [rbp - 0x88]
    rcx = t204;

    // 0x180de2bea: add rcx, rdx
    rcx = t205;

    // 0x180de2bed: add rcx, rdi
    rcx = t206;

    // 0x180de2bf0: add rcx, r8
    rcx = v6978;

    // 0x180de2bf3: add rcx, r9
    rcx = v6986;

    // 0x180de2c00: add rdx, rcx
    rdx = t207;

    // 0x180de2c03: add rdx, qword ptr [rbp - 0x50]
    rdx = t208;

    // 0x180de2c16: pop rbp
    rbp = v2057;

    // 0x18040338d: mov rsp, r12
    rsp = v6684;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5368;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5529;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5703;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5874;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5970;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6022;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6055;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v6090;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180002790: mov rbx, r8
    rbx = v7056;

    // 0x180002793: mov rdi, rcx
    rdi = v7064;

    // 0x1800027a0: mov r8, rcx
    r8 = v7064;

    // 0x1800027a3: imul r8, rax
    r8 = t209;

    // 0x1800027a7: mov r13, r8
    r13 = v7240;

    // 0x1800027aa: shr r13, 0x20
    r13 = t210;

    // 0x1800027ae: mov rcx, r8
    rcx = v7240;

    // 0x1800027b1: shr rcx, 0x3c
    rcx = t211;

    // 0x1800027b5: shr r13, cl
    r13 = t212;

    // 0x1800027b8: xor r13, r8
    r13 = t213;

    // 0x1800027bb: imul r13, rax
    r13 = t214;

    // 0x1800027bf: xor r13, rdi
    r13 = t215;

    // 0x1800027c2: mov rbp, qword ptr [r9 + 0x18]
    rbp = 0x0;

    // 0x1800027d0: imul rax, r13
    rax = t216;

    // 0x1800027de: xor r15, rax
    r15 = t217;

    // 0x180002808: imul rax, r13
    rax = t218;

    // 0x18000280c: mov r12, rax
    r12 = v7339;

    // 0x18000280f: xor r12, rdx
    r12 = t219;

    // 0x18000281c: imul rcx, r13
    rcx = t220;

    // 0x18000282a: xor r14, rcx
    r14 = t221;

    // 0x180002832: mov r8, rbp
    r8 = v7287;

    // 0x180002835: mov ecx, r14d
    rcx = t222;

    // 0x18000283b: xor rax, rdx
    rax = t223;

    // 0x18000283e: xor rax, r8
    rax = v7387;

    // 0x180002846: mov rax, rbx
    rax = v7232;

    // 0x180002849: or rax, r15
    rax = t224;

    // 0x18000284c: add r8, rbp
    r8 = v7287;

    // 0x180002852: cmova r8, rax
    r8 = t225;

    // 0x180002856: mov r12, r8
    r12 = v7435;

    // 0x180002859: lea rdx, [r12 + r14]
    rdx = t226;

    // 0x180002867: imul rax, r13
    rax = t227;

    // 0x180002875: xor rcx, rdi
    rcx = t228;

    // 0x180002878: xor rcx, rax
    rcx = t229;

    // 0x180002885: imul rax, r13
    rax = t230;

    // 0x180002890: sub r8, rax
    r8 = t231;

    // 0x180005711: mov rax, rcx
    rax = v7456;

    // 0x18000571e: mov rsi, rcx
    rsi = v7456;

    // 0x180005721: imul rsi, r8
    rsi = t232;

    // 0x180005725: mov r9, rsi
    r9 = v7529;

    // 0x180005728: shr r9, 0x20
    r9 = t233;

    // 0x18000572c: mov rcx, rsi
    rcx = v7529;

    // 0x18000572f: shr rcx, 0x3c
    rcx = t234;

    // 0x180005733: shr r9, cl
    r9 = t235;

    // 0x18000573f: xor rsi, r9
    rsi = t236;

    // 0x180005742: imul rsi, r8
    rsi = t237;

    // 0x180005746: xor rsi, rax
    rsi = t238;

    // 0x180005771: imul r10, rsi
    r10 = t239;

    // 0x18000577f: xor r11, r10
    r11 = t240;

    // 0x1800057f6: imul r8, rsi
    r8 = t241;

    // 0x1800057fa: xor rax, r9
    rax = t242;

    // 0x1800057fd: xor rax, r8
    rax = t243;

    // 0x180005800: imul rcx, rsi
    rcx = t244;

    // 0x18000580b: sub r8, rcx
    r8 = t245;

    // 0x18000580e: mov rcx, rax
    rcx = v7625;

    // 0x180005815: pop rdi
    rdi = v7234;

    // 0x180005816: pop rsi
    rsi = v7092;

    // 0x180185a9d: mov rsi, rdx
    rsi = v7439;

    // 0x180185aa0: mov rbx, rcx
    rbx = v7646;

    // 0x180185aad: mov rdx, rcx
    rdx = v7646;

    // 0x180185ab0: imul rdx, rax
    rdx = t246;

    // 0x180185ab4: mov r15, rdx
    r15 = v7751;

    // 0x180185ab7: shr r15, 0x20
    r15 = t247;

    // 0x180185abb: mov rcx, rdx
    rcx = v7751;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t248;

    // 0x180185ac2: shr r15, cl
    r15 = t249;

    // 0x180185ac5: xor r15, rdx
    r15 = t250;

    // 0x180185ac8: imul r15, rax
    r15 = t251;

    // 0x180185acc: xor r15, rbx
    r15 = t252;

    // 0x180185ad9: imul rax, r15
    rax = t253;

    // 0x180185ae4: neg rax
    rax = t254;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t255;

    // 0x180185b00: neg rax
    rax = t256;

    // 0x180185b11: imul rax, r15
    rax = t257;

    // 0x180185b1c: neg rax
    rax = t258;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t259;

    // 0x180185b38: neg rax
    rax = t260;

    // 0x180185b49: imul rax, r15
    rax = t261;

    // 0x180185b57: xor r8, rbx
    r8 = t262;

    // 0x180185b5a: xor r8, rax
    r8 = t263;

    // 0x180185b67: imul rax, r15
    rax = t264;

    // 0x180185b72: sub r9, rax
    r9 = t265;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef00;

    // 0x18000fb79: mov r11, rdx
    r11 = v7868;

    // 0x18000fb7c: mov r9, rcx
    r9 = v7832;

    // 0x18000fb89: mov rdx, r8
    rdx = v7885;

    // 0x18000fb8c: imul rdx, rax
    rdx = t266;

    // 0x18000fb90: mov r10, rdx
    r10 = v7964;

    // 0x18000fb93: shr r10, 0x20
    r10 = t267;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7964;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t268;

    // 0x18000fb9e: shr r10, cl
    r10 = t269;

    // 0x18000fba1: xor r10, rdx
    r10 = t270;

    // 0x18000fba4: imul r10, rax
    r10 = t271;

    // 0x18000fba8: xor r10, r8
    r10 = t272;

    // 0x18000fbb5: imul rax, r10
    rax = t273;

    // 0x18000fbc3: xor rcx, rax
    rcx = t274;

    // 0x18000fbd0: imul rax, r10
    rax = t275;

    // 0x18000fbde: xor r8, rax
    r8 = t276;

    // 0x18000fbeb: imul rax, r10
    rax = t277;

    // 0x18000fbf9: xor rsi, rax
    rsi = t278;

    // 0x18000fbfc: mov r10, rcx
    r10 = v8019;

    // 0x18000fc04: mov rax, r10
    rax = v8056;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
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
    *(uint8_t*)0x7fff001fee7f = t286;
    *(uint8_t*)0x7fff001fee7e = t287;
    *(uint8_t*)0x7fff001fee7d = t288;
    *(uint8_t*)0x7fff001fee7c = t289;
    *(uint8_t*)0x7fff001fee7b = t290;
    *(uint8_t*)0x7fff001fee7a = t291;
    *(uint8_t*)0x7fff001fee79 = t292;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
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
    *(uint8_t*)0x7fff001feebf = t300;
    *(uint8_t*)0x7fff001feebe = t301;
    *(uint8_t*)0x7fff001feebd = t302;
    *(uint8_t*)0x7fff001feebc = t303;
    *(uint8_t*)0x7fff001feebb = t304;
    *(uint8_t*)0x7fff001feeba = t305;
    *(uint8_t*)0x7fff001feeb9 = t306;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t307;
    *(uint8_t*)0x7fff001feec6 = t308;
    *(uint8_t*)0x7fff001feec5 = t309;
    *(uint8_t*)0x7fff001feec4 = t310;
    *(uint8_t*)0x7fff001feec3 = t311;
    *(uint8_t*)0x7fff001feec2 = t312;
    *(uint8_t*)0x7fff001feec1 = t313;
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
    *(uint8_t*)0x7fff001feee7 = t314;
    *(uint8_t*)0x7fff001feee6 = t315;
    *(uint8_t*)0x7fff001feee5 = t316;
    *(uint8_t*)0x7fff001feee4 = t317;
    *(uint8_t*)0x7fff001feee3 = t318;
    *(uint8_t*)0x7fff001feee2 = t319;
    *(uint8_t*)0x7fff001feee1 = t320;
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
    *(uint8_t*)0x7fff001feeff = t321;
    *(uint8_t*)0x7fff001feefe = t322;
    *(uint8_t*)0x7fff001feefd = t323;
    *(uint8_t*)0x7fff001feefc = t324;
    *(uint8_t*)0x7fff001feefb = t325;
    *(uint8_t*)0x7fff001feefa = t326;
    *(uint8_t*)0x7fff001feef9 = t327;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t328;
    *(uint8_t*)0x7fff001fef0e = t329;
    *(uint8_t*)0x7fff001fef0d = t330;
    *(uint8_t*)0x7fff001fef0c = t331;
    *(uint8_t*)0x7fff001fef0b = t332;
    *(uint8_t*)0x7fff001fef0a = t333;
    *(uint8_t*)0x7fff001fef09 = t334;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t335;
    *(uint8_t*)0x7fff001fef36 = t336;
    *(uint8_t*)0x7fff001fef35 = t337;
    *(uint8_t*)0x7fff001fef34 = t338;
    *(uint8_t*)0x7fff001fef33 = t339;
    *(uint8_t*)0x7fff001fef32 = t340;
    *(uint8_t*)0x7fff001fef31 = t341;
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
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t342;
    *(uint8_t*)0x7fff001fef66 = t343;
    *(uint8_t*)0x7fff001fef65 = t344;
    *(uint8_t*)0x7fff001fef64 = t345;
    *(uint8_t*)0x7fff001fef63 = t346;
    *(uint8_t*)0x7fff001fef62 = t347;
    *(uint8_t*)0x7fff001fef61 = t348;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t349;
    *(uint8_t*)0x7fff001fef7e = t350;
    *(uint8_t*)0x7fff001fef7d = t351;
    *(uint8_t*)0x7fff001fef7c = t352;
    *(uint8_t*)0x7fff001fef7b = t353;
    *(uint8_t*)0x7fff001fef7a = t354;
    *(uint8_t*)0x7fff001fef79 = t355;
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
    *(uint8_t*)0x7fff001fefbf = t356;
    *(uint8_t*)0x7fff001fefbe = t357;
    *(uint8_t*)0x7fff001fefbd = t358;
    *(uint8_t*)0x7fff001fefbc = t359;
    *(uint8_t*)0x7fff001fefbb = t360;
    *(uint8_t*)0x7fff001fefba = t361;
    *(uint8_t*)0x7fff001fefb9 = t362;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180407fba: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a61040: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a61044: mov dword ptr [r12 + 0x198], 0xee983091
    *(uint32_t*)0x7fff001fefd8 = 0xee983091;

    // 0x180a6105d: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2738;

    // 0x180de1e78: push rbp
    *(uint8_t*)0x7fff001fee37 = t356;
    *(uint8_t*)0x7fff001fee36 = t357;
    *(uint8_t*)0x7fff001fee35 = t358;
    *(uint8_t*)0x7fff001fee34 = t359;
    *(uint8_t*)0x7fff001fee33 = t360;
    *(uint8_t*)0x7fff001fee32 = t361;
    *(uint8_t*)0x7fff001fee31 = t362;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180de1e8b: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v2801;

    // 0x180de1eb2: cmp rcx, 0x28
    *(bytes<0>*)<sym> = t363;

    // 0x180de1eb6: adc esi, 0
    *(bytes<0>*)<sym> = t364;

    // 0x180de1ecb: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t365;
    *(uint8_t*)0x7fff001fee1e = t366;
    *(uint8_t*)0x7fff001fee1d = t367;
    *(uint8_t*)0x7fff001fee1c = t368;
    *(uint8_t*)0x7fff001fee1b = t369;
    *(uint8_t*)0x7fff001fee1a = t370;
    *(uint8_t*)0x7fff001fee19 = t371;
    *(uint64_t*)0x7fff001fee18 = v2862;

    // 0x180de1edb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7677bb8e4d56bbe2;

    // 0x180de1f1b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2956;

    // 0x180de1f49: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3016;

    // 0x180de2024: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t372;
    *(uint8_t*)0x7fff001fee06 = t373;
    *(uint8_t*)0x7fff001fee05 = t374;
    *(uint8_t*)0x7fff001fee04 = t375;
    *(uint8_t*)0x7fff001fee03 = t376;
    *(uint8_t*)0x7fff001fee02 = t377;
    *(uint8_t*)0x7fff001fee01 = t378;
    *(uint64_t*)0x7fff001fee00 = v3279;

    // 0x180de2032: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t379;
    *(uint8_t*)0x7fff001fed1e = t380;
    *(uint8_t*)0x7fff001fed1d = t381;
    *(uint8_t*)0x7fff001fed1c = t382;
    *(uint8_t*)0x7fff001fed1b = t383;
    *(uint8_t*)0x7fff001fed1a = t384;
    *(uint8_t*)0x7fff001fed19 = t385;
    *(uint64_t*)0x7fff001fed18 = v3296;

    // 0x180de2050: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t386;
    *(uint8_t*)0x7fff001fed0e = t387;
    *(uint8_t*)0x7fff001fed0d = t388;
    *(uint8_t*)0x7fff001fed0c = t389;
    *(uint8_t*)0x7fff001fed0b = t390;
    *(uint8_t*)0x7fff001fed0a = t391;
    *(uint8_t*)0x7fff001fed09 = t392;
    *(uint64_t*)0x7fff001fed08 = v3321;

    // 0x180de205e: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t393;
    *(uint8_t*)0x7fff001fedd6 = t394;
    *(uint8_t*)0x7fff001fedd5 = t395;
    *(uint8_t*)0x7fff001fedd4 = t396;
    *(uint8_t*)0x7fff001fedd3 = t397;
    *(uint8_t*)0x7fff001fedd2 = t398;
    *(uint8_t*)0x7fff001fedd1 = t399;
    *(uint64_t*)0x7fff001fedd0 = v3340;

    // 0x180de2065: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t400;
    *(uint8_t*)0x7fff001fedce = t401;
    *(uint8_t*)0x7fff001fedcd = t402;
    *(uint8_t*)0x7fff001fedcc = t403;
    *(uint8_t*)0x7fff001fedcb = t404;
    *(uint8_t*)0x7fff001fedca = t405;
    *(uint8_t*)0x7fff001fedc9 = t406;
    *(uint64_t*)0x7fff001fedc8 = v3359;

    // 0x180de20b7: cmp r9, rax
    *(bytes<0>*)<sym> = t407;

    // 0x180de20ef: and edx, edi
    *(bytes<0>*)<sym> = t408;

    // 0x180de20f1: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t409;
    *(uint8_t*)0x7fff001fedc6 = t410;
    *(uint8_t*)0x7fff001fedc5 = t411;
    *(uint8_t*)0x7fff001fedc4 = t412;
    *(uint8_t*)0x7fff001fedc3 = t413;
    *(uint8_t*)0x7fff001fedc2 = t414;
    *(uint8_t*)0x7fff001fedc1 = t415;
    *(uint64_t*)0x7fff001fedc0 = v3525;

    // 0x180de213c: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3006;

    // 0x180de2146: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3632;

    // 0x180de215d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcdeb29e1b5162a9c;

    // 0x180de2163: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3678;

    // 0x180de21a6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xeaa5e8aca84d3417;

    // 0x180de21b9: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3695;

    // 0x180de21df: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180de21f3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf58f8c5341e08bc;

    // 0x180de21f9: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x180de222e: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x83;
    *(uint8_t*)0x7fff001fed16 = 0xa1;
    *(uint8_t*)0x7fff001fed15 = 0x1f;
    *(uint8_t*)0x7fff001fed14 = 0x60;
    *(uint8_t*)0x7fff001fed13 = 0xfd;
    *(uint8_t*)0x7fff001fed12 = 0x34;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v3927;

    // 0x180de2250: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3975;

    // 0x180de2262: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6f90ecd0428e8da3;

    // 0x180de2265: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180de2273: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6f90ecd0428e8da4;

    // 0x180de22e6: mov r9d, ebx
    *(bytes<0>*)<sym> = t416;

    // 0x180de22e9: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180de22fc: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4165;

    // 0x180de2307: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t417;
    *(uint8_t*)0x7fff001fede6 = t418;
    *(uint8_t*)0x7fff001fede5 = t419;
    *(uint8_t*)0x7fff001fede4 = t420;
    *(uint8_t*)0x7fff001fede3 = t421;
    *(uint8_t*)0x7fff001fede2 = t422;
    *(uint8_t*)0x7fff001fede1 = t423;
    *(uint64_t*)0x7fff001fede0 = v4178;

    // 0x180de231d: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4209;

    // 0x180de2327: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4227;

    // 0x180de2353: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2799;

    // 0x180de235d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x85;
    *(uint8_t*)0x7fff001fedbe = 0xbe;
    *(uint8_t*)0x7fff001fedbd = 0x65;
    *(uint8_t*)0x7fff001fedbc = 0x8b;
    *(uint8_t*)0x7fff001fedbb = 0xe3;
    *(uint8_t*)0x7fff001fedba = 0xbc;
    *(uint8_t*)0x7fff001fedb9 = 0x1e;
    *(uint64_t*)0x7fff001fedb8 = v4293;

    // 0x180de2365: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t424;
    *(uint8_t*)0x7fff001fedee = t425;
    *(uint8_t*)0x7fff001feded = t426;
    *(uint8_t*)0x7fff001fedec = t427;
    *(uint8_t*)0x7fff001fedeb = t428;
    *(uint8_t*)0x7fff001fedea = t429;
    *(uint8_t*)0x7fff001fede9 = t430;
    *(uint64_t*)0x7fff001fede8 = v4306;

    // 0x180de236d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t431;
    *(uint8_t*)0x7fff001fed6e = t432;
    *(uint8_t*)0x7fff001fed6d = t433;
    *(uint8_t*)0x7fff001fed6c = t434;
    *(uint8_t*)0x7fff001fed6b = t435;
    *(uint8_t*)0x7fff001fed6a = t436;
    *(uint8_t*)0x7fff001fed69 = t437;
    *(uint64_t*)0x7fff001fed68 = v4319;

    // 0x180de2378: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t438;
    *(uint8_t*)0x7fff001fee0e = t439;
    *(uint8_t*)0x7fff001fee0d = t440;
    *(uint8_t*)0x7fff001fee0c = t441;
    *(uint8_t*)0x7fff001fee0b = t442;
    *(uint8_t*)0x7fff001fee0a = t443;
    *(uint8_t*)0x7fff001fee09 = t444;
    *(uint64_t*)0x7fff001fee08 = v4332;

    // 0x180de238f: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4351;

    // 0x180de23ad: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xd4;
    *(uint8_t*)0x7fff001fed76 = 0x48;
    *(uint8_t*)0x7fff001fed75 = 0x76;
    *(uint8_t*)0x7fff001fed74 = 0x68;
    *(uint8_t*)0x7fff001fed73 = 0x16;
    *(uint8_t*)0x7fff001fed72 = 0x88;
    *(uint8_t*)0x7fff001fed71 = 0x75;
    *(uint64_t*)0x7fff001fed70 = v4384;

    // 0x180de23b8: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180de23c6: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4033;

    // 0x180de23f6: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4351;

    // 0x180de241b: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x7b;
    *(uint8_t*)0x7fff001fed7e = 0x61;
    *(uint8_t*)0x7fff001fed7d = 0x6c;
    *(uint8_t*)0x7fff001fed7c = 0x6d;
    *(uint8_t*)0x7fff001fed7b = 0xf;
    *(uint8_t*)0x7fff001fed7a = 0x9;
    *(uint8_t*)0x7fff001fed79 = 0x44;
    *(uint64_t*)0x7fff001fed78 = v4517;

    // 0x180de2427: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180de2459: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x6f;
    *(uint8_t*)0x7fff001fed4e = 0x58;
    *(uint8_t*)0x7fff001fed4d = 0x29;
    *(uint8_t*)0x7fff001fed4c = 0xae;
    *(uint8_t*)0x7fff001fed4b = 0x57;
    *(uint8_t*)0x7fff001fed4a = 0x34;
    *(uint8_t*)0x7fff001fed49 = 0xd6;
    *(uint64_t*)0x7fff001fed48 = v4595;

    // 0x180de247f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4645;

    // 0x180de2496: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0xc9;
    *(uint8_t*)0x7fff001fed86 = 0x44;
    *(uint8_t*)0x7fff001fed85 = 0xb4;
    *(uint8_t*)0x7fff001fed84 = 0xfe;
    *(uint8_t*)0x7fff001fed83 = 0xfa;
    *(uint8_t*)0x7fff001fed82 = 0x77;
    *(uint8_t*)0x7fff001fed81 = 0x60;
    *(uint64_t*)0x7fff001fed80 = v4139;

    // 0x180de249d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf7a461fd204fab44;

    // 0x180de2593: mov dword ptr [rbp - 0x8c], r13d
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180de259a: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4964;

    // 0x180de25b9: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5009;

    // 0x180de25c9: mov r10d, ebx
    *(bytes<0>*)<sym> = t445;

    // 0x180de25cc: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = t445;

    // 0x180de25fb: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t446;
    *(uint8_t*)0x7fff001fed5e = t447;
    *(uint8_t*)0x7fff001fed5d = t448;
    *(uint8_t*)0x7fff001fed5c = t449;
    *(uint8_t*)0x7fff001fed5b = t450;
    *(uint8_t*)0x7fff001fed5a = t451;
    *(uint8_t*)0x7fff001fed59 = t452;
    *(uint64_t*)0x7fff001fed58 = v5101;

    // 0x180de263f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5191;

    // 0x180de264c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t453;
    *(uint8_t*)0x7fff001fede6 = t454;
    *(uint8_t*)0x7fff001fede5 = t455;
    *(uint8_t*)0x7fff001fede4 = t456;
    *(uint8_t*)0x7fff001fede3 = t457;
    *(uint8_t*)0x7fff001fede2 = t458;
    *(uint8_t*)0x7fff001fede1 = t459;
    *(uint64_t*)0x7fff001fede0 = v5215;

    // 0x180de2691: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5284;

    // 0x180de26af: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5335;

    // 0x180de271e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5440;

    // 0x180de2729: mov qword ptr [r8], r10
    *(uint8_t*)0x7fff001fee47 = t460;
    *(uint8_t*)0x7fff001fee46 = t461;
    *(uint8_t*)0x7fff001fee45 = t462;
    *(uint8_t*)0x7fff001fee44 = t463;
    *(uint8_t*)0x7fff001fee43 = t464;
    *(uint8_t*)0x7fff001fee42 = t465;
    *(uint8_t*)0x7fff001fee41 = t466;
    *(uint64_t*)0x7fff001fee40 = v5223;

    // 0x180de272c: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t467;
    *(uint8_t*)0x7fff001fee4e = t468;
    *(uint8_t*)0x7fff001fee4d = t469;
    *(uint8_t*)0x7fff001fee4c = t470;
    *(uint8_t*)0x7fff001fee4b = t471;
    *(uint8_t*)0x7fff001fee4a = t472;
    *(uint8_t*)0x7fff001fee49 = t473;
    *(uint64_t*)0x7fff001fee48 = v5368;

    // 0x180de274e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5507;

    // 0x180de2759: mov qword ptr [r10 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v5529;

    // 0x180de27d8: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5324;

    // 0x180de27e3: mov qword ptr [rax + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t474;
    *(uint8_t*)0x7fff001feebe = t475;
    *(uint8_t*)0x7fff001feebd = t476;
    *(uint8_t*)0x7fff001feebc = t477;
    *(uint8_t*)0x7fff001feebb = t478;
    *(uint8_t*)0x7fff001feeba = t479;
    *(uint8_t*)0x7fff001feeb9 = t480;
    *(uint64_t*)0x7fff001feeb8 = v5703;

    // 0x180de280c: cmp r11, r10
    *(bytes<0>*)<sym> = v5737;

    // 0x180de2860: mov qword ptr [rax + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t481;
    *(uint8_t*)0x7fff001feec6 = t482;
    *(uint8_t*)0x7fff001feec5 = t483;
    *(uint8_t*)0x7fff001feec4 = t484;
    *(uint8_t*)0x7fff001feec3 = t485;
    *(uint8_t*)0x7fff001feec2 = t486;
    *(uint8_t*)0x7fff001feec1 = t487;
    *(uint64_t*)0x7fff001feec0 = v5874;

    // 0x180de289d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t488;
    *(uint8_t*)0x7fff001fee26 = t489;
    *(uint8_t*)0x7fff001fee25 = t490;
    *(uint8_t*)0x7fff001fee24 = t491;
    *(uint8_t*)0x7fff001fee23 = t492;
    *(uint8_t*)0x7fff001fee22 = t493;
    *(uint8_t*)0x7fff001fee21 = t494;
    *(uint64_t*)0x7fff001fee20 = v5939;

    // 0x180de28ab: mov qword ptr [r8 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t495;
    *(uint8_t*)0x7fff001feee6 = t496;
    *(uint8_t*)0x7fff001feee5 = t497;
    *(uint8_t*)0x7fff001feee4 = t498;
    *(uint8_t*)0x7fff001feee3 = t499;
    *(uint8_t*)0x7fff001feee2 = t500;
    *(uint8_t*)0x7fff001feee1 = t501;
    *(uint64_t*)0x7fff001feee0 = v5970;

    // 0x180de28d7: mov qword ptr [r8 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t502;
    *(uint8_t*)0x7fff001feefe = t503;
    *(uint8_t*)0x7fff001feefd = t504;
    *(uint8_t*)0x7fff001feefc = t505;
    *(uint8_t*)0x7fff001feefb = t506;
    *(uint8_t*)0x7fff001feefa = t507;
    *(uint8_t*)0x7fff001feef9 = t508;
    *(uint64_t*)0x7fff001feef8 = v6022;

    // 0x180de28ec: mov qword ptr [r8 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t509;
    *(uint8_t*)0x7fff001fef0e = t510;
    *(uint8_t*)0x7fff001fef0d = t511;
    *(uint8_t*)0x7fff001fef0c = t512;
    *(uint8_t*)0x7fff001fef0b = t513;
    *(uint8_t*)0x7fff001fef0a = t514;
    *(uint8_t*)0x7fff001fef09 = t515;
    *(uint64_t*)0x7fff001fef08 = v6055;

    // 0x180de290b: mov qword ptr [r8 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6090;

    // 0x180de297e: mov ebx, eax
    *(bytes<0>*)<sym> = t516;

    // 0x180de29c9: mov eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t445;

    // 0x180de29cf: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = t517;

    // 0x180de29df: mov esi, eax
    *(bytes<0>*)<sym> = t517;

    // 0x180de29f8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t518;
    *(uint8_t*)0x7fff001fee26 = t519;
    *(uint8_t*)0x7fff001fee25 = t520;
    *(uint8_t*)0x7fff001fee24 = t521;
    *(uint8_t*)0x7fff001fee23 = t522;
    *(uint8_t*)0x7fff001fee22 = t523;
    *(uint8_t*)0x7fff001fee21 = t524;
    *(uint64_t*)0x7fff001fee20 = v6375;

    // 0x180de2aa1: mov edi, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x180de2aeb: mov byte ptr [r12 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t526;
    *(uint8_t*)0x7fff001fefdf = t526;

    // 0x180de2af3: mov dword ptr [r12 + 0x199], r14d
    *(uint8_t*)0x7fff001fefdb = t527;
    *(uint8_t*)0x7fff001fefda = t528;
    *(uint8_t*)0x7fff001fefd9 = t529;
    *(uint32_t*)0x7fff001fefd9 = t530;

    // 0x180de2aff: mov word ptr [r12 + 0x19d], r14w
    *(uint8_t*)0x7fff001fefde = t531;
    *(uint8_t*)0x7fff001fefdd = t532;
    *(uint16_t*)0x7fff001fefdd = t533;

    // 0x180de2b13: mov eax, esi
    *(bytes<0>*)<sym> = t534;

    // 0x180de2b1b: lea esi, [rax + r8]
    *(bytes<0>*)<sym> = t535;

    // 0x180de2b22: mov eax, edi
    *(bytes<0>*)<sym> = t536;

    // 0x180de2b47: mov dword ptr [r12 + 0x1a1], r15d
    *(uint32_t*)0x7fff001fefe1 = 0x8039a943;

    // 0x180de2b53: mov word ptr [r12 + 0x1a5], r15w
    *(uint16_t*)0x7fff001fefe5 = 0x1;

    // 0x180403390: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x180403395;

    // 0x18040339d: call 0x180002780
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x33;
    *(uint64_t*)0x7fff001feff8 = 0x1804033a2;

    // 0x180002780: push r15
    *(uint8_t*)0x7fff001feff7 = t537;
    *(uint8_t*)0x7fff001feff6 = t538;
    *(uint8_t*)0x7fff001feff5 = t539;
    *(uint8_t*)0x7fff001feff4 = t540;
    *(uint8_t*)0x7fff001feff3 = t541;
    *(uint8_t*)0x7fff001feff2 = t542;
    *(uint8_t*)0x7fff001feff1 = t543;
    *(uint64_t*)0x7fff001feff0 = v7072;

    // 0x180002782: push r14
    *(uint8_t*)0x7fff001fefef = t544;
    *(uint8_t*)0x7fff001fefee = t545;
    *(uint8_t*)0x7fff001fefed = t546;
    *(uint8_t*)0x7fff001fefec = t547;
    *(uint8_t*)0x7fff001fefeb = t548;
    *(uint8_t*)0x7fff001fefea = t549;
    *(uint8_t*)0x7fff001fefe9 = t550;
    *(uint64_t*)0x7fff001fefe8 = v7076;

    // 0x180002784: push r13
    *(uint8_t*)0x7fff001fefe7 = t551;
    *(uint8_t*)0x7fff001fefe6 = t552;
    *(uint8_t*)0x7fff001fefe5 = t553;
    *(uint8_t*)0x7fff001fefe4 = t554;
    *(uint8_t*)0x7fff001fefe3 = t555;
    *(uint8_t*)0x7fff001fefe2 = t556;
    *(uint8_t*)0x7fff001fefe1 = t557;
    *(uint64_t*)0x7fff001fefe0 = v7096;

    // 0x180002786: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7086;

    // 0x180002788: push rsi
    *(uint8_t*)0x7fff001fefd7 = t558;
    *(uint8_t*)0x7fff001fefd6 = t559;
    *(uint8_t*)0x7fff001fefd5 = t560;
    *(uint8_t*)0x7fff001fefd4 = t561;
    *(uint8_t*)0x7fff001fefd3 = t562;
    *(uint8_t*)0x7fff001fefd2 = t563;
    *(uint8_t*)0x7fff001fefd1 = t564;
    *(uint64_t*)0x7fff001fefd0 = v7092;

    // 0x180002789: push rdi
    *(uint8_t*)0x7fff001fefcf = t565;
    *(uint8_t*)0x7fff001fefce = t566;
    *(uint8_t*)0x7fff001fefcd = t567;
    *(uint8_t*)0x7fff001fefcc = t568;
    *(uint8_t*)0x7fff001fefcb = t569;
    *(uint8_t*)0x7fff001fefca = t570;
    *(uint8_t*)0x7fff001fefc9 = t571;
    *(uint64_t*)0x7fff001fefc8 = v7050;

    // 0x18000278a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t572;
    *(uint8_t*)0x7fff001fefc6 = t573;
    *(uint8_t*)0x7fff001fefc5 = t574;
    *(uint8_t*)0x7fff001fefc4 = t575;
    *(uint8_t*)0x7fff001fefc3 = t576;
    *(uint8_t*)0x7fff001fefc2 = t577;
    *(uint8_t*)0x7fff001fefc1 = t578;
    *(uint64_t*)0x7fff001fefc0 = v7106;

    // 0x18000278b: push rbx
    *(uint8_t*)0x7fff001fefbf = t579;
    *(uint8_t*)0x7fff001fefbe = t580;
    *(uint8_t*)0x7fff001fefbd = t581;
    *(uint8_t*)0x7fff001fefbc = t582;
    *(uint8_t*)0x7fff001fefbb = t583;
    *(uint8_t*)0x7fff001fefba = t584;
    *(uint8_t*)0x7fff001fefb9 = t585;
    *(uint64_t*)0x7fff001fefb8 = v7084;

    // 0x1800027e1: cmp rbx, rbp
    *(bytes<0>*)<sym> = v7232;

    // 0x1800027ea: mov qword ptr [rsp + 0x28], r9
    *(uint8_t*)0x7fff001fefaf = t586;
    *(uint8_t*)0x7fff001fefae = t587;
    *(uint8_t*)0x7fff001fefad = t588;
    *(uint8_t*)0x7fff001fefac = t589;
    *(uint8_t*)0x7fff001fefab = t590;
    *(uint8_t*)0x7fff001fefaa = t591;
    *(uint8_t*)0x7fff001fefa9 = t592;
    *(uint64_t*)0x7fff001fefa8 = v7078;

    // 0x1800027ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fefb7 = t593;
    *(uint8_t*)0x7fff001fefb6 = t594;
    *(uint8_t*)0x7fff001fefb5 = t595;
    *(uint8_t*)0x7fff001fefb4 = t596;
    *(uint8_t*)0x7fff001fefb3 = t597;
    *(uint8_t*)0x7fff001fefb2 = t598;
    *(uint8_t*)0x7fff001fefb1 = t599;
    *(uint64_t*)0x7fff001fefb0 = v7066;

    // 0x18000282d: test rbx, rbx
    *(bytes<0>*)<sym> = v7232;

    // 0x180002835: mov ecx, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x180002841: cmp rbp, rax
    *(bytes<0>*)<sym> = t601;

    // 0x18000284f: cmp rax, r8
    *(bytes<0>*)<sym> = v7412;

    // 0x180002893: call r8
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x28;
    *(uint64_t*)0x7fff001fef78 = 0x180002896;

    // 0x18000570b: push rsi
    *(uint8_t*)0x7fff001fef77 = t558;
    *(uint8_t*)0x7fff001fef76 = t559;
    *(uint8_t*)0x7fff001fef75 = t560;
    *(uint8_t*)0x7fff001fef74 = t561;
    *(uint8_t*)0x7fff001fef73 = t562;
    *(uint8_t*)0x7fff001fef72 = t563;
    *(uint8_t*)0x7fff001fef71 = t564;
    *(uint64_t*)0x7fff001fef70 = v7092;

    // 0x18000570c: push rdi
    *(uint8_t*)0x7fff001fef6f = t602;
    *(uint8_t*)0x7fff001fef6e = t603;
    *(uint8_t*)0x7fff001fef6d = t604;
    *(uint8_t*)0x7fff001fef6c = t605;
    *(uint8_t*)0x7fff001fef6b = t606;
    *(uint8_t*)0x7fff001fef6a = t607;
    *(uint8_t*)0x7fff001fef69 = t608;
    *(uint64_t*)0x7fff001fef68 = v7234;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v7439;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = t609;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fef77 = t610;
    *(uint8_t*)0x7fff001fef76 = t611;
    *(uint8_t*)0x7fff001fef75 = t612;
    *(uint8_t*)0x7fff001fef74 = t613;
    *(uint8_t*)0x7fff001fef73 = t614;
    *(uint8_t*)0x7fff001fef72 = t615;
    *(uint8_t*)0x7fff001fef71 = t616;
    *(uint64_t*)0x7fff001fef70 = v7297;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fef6f = t617;
    *(uint8_t*)0x7fff001fef6e = t618;
    *(uint8_t*)0x7fff001fef6d = t619;
    *(uint8_t*)0x7fff001fef6c = t620;
    *(uint8_t*)0x7fff001fef6b = t621;
    *(uint8_t*)0x7fff001fef6a = t622;
    *(uint8_t*)0x7fff001fef69 = t623;
    *(uint64_t*)0x7fff001fef68 = v7360;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fef67 = t624;
    *(uint8_t*)0x7fff001fef66 = t625;
    *(uint8_t*)0x7fff001fef65 = t626;
    *(uint8_t*)0x7fff001fef64 = t627;
    *(uint8_t*)0x7fff001fef63 = t628;
    *(uint8_t*)0x7fff001fef62 = t629;
    *(uint8_t*)0x7fff001fef61 = t630;
    *(uint64_t*)0x7fff001fef60 = v7437;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef5f = t631;
    *(uint8_t*)0x7fff001fef5e = t632;
    *(uint8_t*)0x7fff001fef5d = t633;
    *(uint8_t*)0x7fff001fef5c = t634;
    *(uint8_t*)0x7fff001fef5b = t635;
    *(uint8_t*)0x7fff001fef5a = t636;
    *(uint8_t*)0x7fff001fef59 = t637;
    *(uint64_t*)0x7fff001fef58 = v7659;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fef57 = t638;
    *(uint8_t*)0x7fff001fef56 = t639;
    *(uint8_t*)0x7fff001fef55 = t640;
    *(uint8_t*)0x7fff001fef54 = t641;
    *(uint8_t*)0x7fff001fef53 = t642;
    *(uint8_t*)0x7fff001fef52 = t643;
    *(uint8_t*)0x7fff001fef51 = t644;
    *(uint64_t*)0x7fff001fef50 = v7656;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7232;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x18;
    *(uint8_t*)0x7fff001fef19 = 0x5b;
    *(uint64_t*)0x7fff001fef18 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef17 = t645;
    *(uint8_t*)0x7fff001fef16 = t646;
    *(uint8_t*)0x7fff001fef15 = t647;
    *(uint8_t*)0x7fff001fef14 = t648;
    *(uint8_t*)0x7fff001fef13 = t649;
    *(uint8_t*)0x7fff001fef12 = t650;
    *(uint8_t*)0x7fff001fef11 = t651;
    *(uint64_t*)0x7fff001fef10 = v7743;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v7814;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef07 = t652;
    *(uint8_t*)0x7fff001fef06 = t653;
    *(uint8_t*)0x7fff001fef05 = t654;
    *(uint8_t*)0x7fff001fef04 = t655;
    *(uint8_t*)0x7fff001fef03 = t656;
    *(uint8_t*)0x7fff001fef02 = t657;
    *(uint8_t*)0x7fff001fef01 = t658;
    *(uint64_t*)0x7fff001fef00 = v7745;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t659;
```
