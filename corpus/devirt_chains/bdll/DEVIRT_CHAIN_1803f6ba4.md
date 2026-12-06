# Devirtualized pseudocode — chain bdll_1803f6ba4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f6ba4` |
| seed | `0xd1722c81e4fe6f8a` |
| insns_emulated | `3695` |
| expected_insns | `941` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b55` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 952 |
| raw mem_writes | 6460 |
| stmts after lifting | 2254 |
| constant-only writes before fold | 1030 |
| constant-only writes after fold  | 1030 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 562 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b57
```

## CSE common sub-expressions

```
    t1 = (v2955 + v2923)
    t2 = (v2978 >> 0x28)
    t3 = (0x8 + v2976)
    t4 = (v2987 & v2989)
    t5 = zext<?>(v3006)
    t6 = (v3007 << 0x28)
    t7 = (v3173 | v2991)
    t8 = (v3187 - v3180)
    t9 = zext<?>(v3201)
   t10 = (v2870 - v2976)
   t11 = zext<?>(v3227)
   t12 = zext<?>(v3303)
   t13 = zext<?>(v3314)
   t14 = (v3366 & v3368)
   t15 = (0x8 + v3093)
   t16 = (v3377 & v3368)
   t17 = (v3353 >> 0x28)
   t18 = zext<?>(v3401)
   t19 = (v3402 << 0x28)
   t20 = (v3410 | v3379)
   t21 = (v3426 + v3433)
   t22 = (v3435 - v3417)
   t23 = (v3451 + v3443)
   t24 = (v3514 - v3417)
   t25 = (v3507 + v3516)
   t26 = (v3524 - v3461)
   t27 = (v3540 + v3532)
   t28 = (v3417 + v3461)
   t29 = (v3550 + v3558)
   t30 = (v3516 + v3609)
   t31 = (v3627 - v3461)
   t32 = (v3635 - v3558)
   t33 = (v3651 + v3643)
   t34 = (v3889 + v3433)
   t35 = (v3896 - v3880)
   t36 = (v3914 + v3906)
   t37 = (v3924 + v3880)
   t38 = (v3938 - v3928)
   t39 = (v3953 + v3945)
   t40 = (v3969 - v3928)
   t41 = (v3976 - v3963)
   t42 = (v3992 + v3984)
   t43 = (v3963 + v3928)
   t44 = (v4010 + v4002)
   t45 = (v4032 - v3898)
   t46 = (v4042 + v4034)
   t47 = concat(extract<63:8>(v4034), 0x0)
   t48 = concat(extract<63:8>(v4034), 0x1)
   t49 = (v4063 + v3898)
   t50 = (v4462 ^ v4458)
   t51 = (v4464 * v4458)
   t52 = (v4475 >> 0x3c)
   t53 = (v4484 >> 0x20)
   t54 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t55 = (v4493 ^ v4471)
   t56 = (v4509 ^ v4507)
   t57 = (v4511 * v4507)
   t58 = (v4522 >> 0x3c)
   t59 = (v4531 >> 0x20)
   t60 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t61 = (v4500 * v4458)
   t62 = (v4540 ^ v4518)
   t63 = (v4551 * v4507)
   t64 = (v4547 ^ v4558)
   t65 = (v4571 ^ v4569)
   t66 = (v4573 * v4569)
   t67 = (v4584 >> 0x3c)
   t68 = (v4593 >> 0x20)
   t69 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t70 = (v4609 ^ v4562)
   t71 = (v4602 ^ v4580)
   t72 = (v4629 * v4569)
   t73 = (v4636 ^ v4558)
   t74 = (v4647 ^ v4640)
   t75 = (v4671 ^ v4669)
   t76 = (v4673 * v4669)
   t77 = (v4684 >> 0x3c)
   t78 = (v4693 >> 0x20)
   t79 = (v4695 >> (zext<64>(extract<7:0>(v4686)) & 0x3f))
   t80 = (v4702 ^ v4680)
   t81 = (v4709 * v4669)
   t82 = (v4716 ^ v4558)
   t83 = (v4727 ^ v4720)
   t84 = (v4789 | v4611)
   t85 = (v4791 | v4736)
   t86 = concat(0x0, ((v4810 == 1) ? 0x1 : 0x0))
   t87 = (v4818 ^ v4816)
   t88 = (v4820 * v4816)
   t89 = (v4831 >> 0x3c)
   t90 = (v4840 >> 0x20)
   t91 = (v4842 >> (zext<64>(extract<7:0>(v4833)) & 0x3f))
   t92 = zext<?>(v4869)
   t93 = (v4849 ^ v4827)
   t94 = (v4888 * v4816)
   t95 = (v4895 ^ v4558)
   t96 = (v4925 - v4917)
   t97 = (v4935 + v4927)
   t98 = (v4937 * v4870)
   t99 = (v4945 + v4917)
  t100 = (v5159 - v4949)
  t101 = (v5354 - v4949)
  t102 = (v5361 - v5182)
  t103 = (v5379 ^ v5377)
  t104 = (v5381 * v5377)
  t105 = (v5392 >> 0x3c)
  t106 = (v5401 >> 0x20)
  t107 = (v5403 >> (zext<64>(extract<7:0>(v5394)) & 0x3f))
  t108 = (v5417 + v5369)
  t109 = (v5410 ^ v5388)
  t110 = (v5427 * v5377)
  t111 = (v5440 ^ v5438)
  t112 = (v5442 * v5438)
  t113 = (v5453 >> 0x3c)
  t114 = (v5462 >> 0x20)
  t115 = (v5464 >> (zext<64>(extract<7:0>(v5455)) & 0x3f))
  t116 = (v5471 ^ v5449)
  t117 = (v5478 * v5438)
  t118 = (v5434 ^ v5485)
  t119 = (v5496 ^ v5489)
  t120 = (v5507 ^ v5505)
  t121 = (v5509 * v5505)
  t122 = (v5520 >> 0x3c)
  t123 = (v5529 >> 0x20)
  t124 = (v5531 >> (zext<64>(extract<7:0>(v5522)) & 0x3f))
  t125 = (v5538 ^ v5516)
  t126 = (v5545 * v5505)
  t127 = (v5552 ^ v5485)
  t128 = (v5565 ^ v5563)
  t129 = (v5567 * v5563)
  t130 = (v5578 >> 0x3c)
  t131 = (v5587 >> 0x20)
  t132 = (v5589 >> (zext<64>(extract<7:0>(v5580)) & 0x3f))
  t133 = (v5603 ^ v5556)
  t134 = (v5605 | v5498)
  t135 = (v5596 ^ v5574)
  t136 = (v5619 * v5563)
  t137 = (v5626 ^ v5485)
  t138 = (v5637 ^ v5630)
  t139 = (v5674 + v4949)
  t140 = (v5684 - v5676)
  t141 = (v5639 | v5612)
  t142 = concat(0x0, ((v5723 == 1) ? 0x1 : 0x0))
  t143 = (v5729 ^ v5727)
  t144 = (v5731 * v5727)
  t145 = (v5742 >> 0x3c)
  t146 = (v5751 >> 0x20)
  t147 = (v5753 >> (zext<64>(extract<7:0>(v5744)) & 0x3f))
  t148 = concat(v3163, v3164, v3165, v3166, v3167, v3168, v3501, v3502)
  t149 = (v5760 ^ v5738)
  t150 = (v5780 * v5727)
  t151 = (v5787 ^ v5485)
  t152 = (v5791 - v4949)
  t153 = (v5809 - v5182)
  t154 = (v5841 + v5833)
  t155 = (v5676 + v3015)
  t156 = (v5867 + v5859)
  t157 = (v5902 | v4611)
  t158 = (v5913 - v5771)
  t159 = (v5904 | v4649)
  t160 = concat(extract<63:8>(v5956), ((v5961 == 0) ? 0x1 : 0x0))
  t161 = concat(extract<63:8>(v5956), (((v5961 == 0) ? 0x1 : 0x0) & 0x90))
  t162 = zext<?>(v5980)
  t163 = (v5981 | v5929)
  t164 = (v5992 * v5915)
  t165 = (v6003 * v5911)
  t166 = (v6005 - v5771)
  t167 = (v5771 + v5999)
  t168 = (v6009 - v5999)
  t169 = (v6071 - v6069)
  t170 = (v6081 | v4757)
  t171 = (v6097 * v6073)
  t172 = (v6103 - v6069)
  t173 = (v6105 - v6099)
  t174 = (v6073 - v6099)
  t175 = (v6099 + v6069)
  t176 = (v6129 + v6139)
  t177 = (v6121 - v6139)
  t178 = (v6113 - v6139)
  t179 = zext<?>(v6260)
  t180 = zext<?>(v6277)
  t181 = zext<?>(v6297)
  t182 = (v6305 * v6289)
  t183 = (0x20 + v5911)
  t184 = (v6318 & v6316)
  t185 = (v6335 + v6337)
  t186 = (v6347 * v6339)
  t187 = (v5911 >> 0x25)
  t188 = zext<?>(v6368)
  t189 = (v6369 << 0x25)
  t190 = (v6320 + v6395)
  t191 = (v6397 + v6388)
  t192 = (v6405 - v6349)
  t193 = (v6413 + v6337)
  t194 = (v6441 - v6349)
  t195 = (v6349 + v6449)
  t196 = (v6453 - v6449)
  t197 = (v6471 - v6461)
  t198 = (v6499 + v6491)
  t199 = (v6509 + v6461)
  t200 = -(v6586)
  t201 = (v6602 - v6598)
  t202 = (v6610 * v6618)
  t203 = (v6620 + v6598)
  t204 = (v6586 + v6624)
  t205 = -(v6624)
  t206 = (v6668 + v6640)
  t207 = (v6680 | v6618)
  t208 = (v6701 * v6694)
  t209 = (v6703 + v2800)
  t210 = (v6871 - v6864)
  t211 = (v6090 * v6873)
  t212 = (v6885 - v6864)
  t213 = (v6895 - v6881)
  t214 = (v6873 - v6881)
  t215 = (v6881 + v6864)
  t216 = (v6915 + v6927)
  t217 = (v6907 - v6927)
  t218 = (v6899 - v6927)
  t219 = (v6897 * v7023)
  t220 = (v7030 + v6864)
  t221 = zext<?>(v7061)
  t222 = zext<?>(v7071)
  t223 = concat(extract<63:16>(v7072), (extract<15:0>(v7071) - (0xffff + zext<?>(v7083))))
  t224 = concat(extract<63:16>(v7062), (extract<15:0>(v7061) + zext<?>(v7110)))
  t225 = zext<?>(v7137)
  t226 = zext<?>(v7146)
  t227 = zext<?>(v7163)
  t228 = -(v7164)
  t229 = (v7195 * v7023)
  t230 = (v7203 + v7164)
  t231 = (v7230 * v7238)
  t232 = (v7244 - v7240)
  t233 = (v7254 + v7246)
  t234 = (v7240 + v7228)
  t235 = (v7274 + v7264)
  t236 = (v7309 + v4899)
  t237 = (v7380 * v7238)
  t238 = (v7370 - v7388)
  t239 = (v7400 + v7392)
  t240 = (v7392 - v7410)
  t241 = (v7422 + v7414)
  t242 = (v7444 + v7436)
  t243 = (v7466 + v7458)
  t244 = (v7480 + v7388)
  t245 = (v7488 + v7410)
  t246 = (v7528 + v7520)
  t247 = (v7530 + v5881)
  t248 = (v7764 * v7762)
  t249 = (v7770 >> 0x20)
  t250 = (v7779 >> 0x3c)
  t251 = (v7772 >> (zext<64>(extract<7:0>(v7781)) & 0x3f))
  t252 = (v7766 ^ v7788)
  t253 = (v7826 * v7762)
  t254 = (v7833 ^ v7600)
  t255 = (v7888 * v7837)
  t256 = (v7894 ^ v7890)
  t257 = zext<?>(v7916)
  t258 = (v7926 * v7837)
  t259 = (v7932 ^ v7928)
  t260 = (((v7960 | v7964) == 1) ? v7878 : v7950)
  t261 = (((~(v7981) & ~(v7985)) == 1) ? v7934 : v7977)
  t262 = (v7989 * v7837)
  t263 = (v7995 ^ v7600)
  t264 = (v8008 ^ v7991)
  t265 = (v8022 * v7837)
  t266 = (v8028 - v8024)
  t267 = extract<63:56>(v2059)
  t268 = extract<55:48>(v2059)
  t269 = extract<47:40>(v2059)
  t270 = extract<39:32>(v2059)
  t271 = extract<31:24>(v2059)
  t272 = extract<23:16>(v2059)
  t273 = extract<15:8>(v2059)
  t274 = extract<63:56>(v2050)
  t275 = extract<55:48>(v2050)
  t276 = extract<47:40>(v2050)
  t277 = extract<39:32>(v2050)
  t278 = extract<31:24>(v2050)
  t279 = extract<23:16>(v2050)
  t280 = extract<15:8>(v2050)
  t281 = extract<63:56>(v2056)
  t282 = extract<55:48>(v2056)
  t283 = extract<47:40>(v2056)
  t284 = extract<39:32>(v2056)
  t285 = extract<31:24>(v2056)
  t286 = extract<23:16>(v2056)
  t287 = extract<15:8>(v2056)
  t288 = extract<63:56>(v2048)
  t289 = extract<55:48>(v2048)
  t290 = extract<47:40>(v2048)
  t291 = extract<39:32>(v2048)
  t292 = extract<31:24>(v2048)
  t293 = extract<23:16>(v2048)
  t294 = extract<15:8>(v2048)
  t295 = extract<63:56>(v2049)
  t296 = extract<55:48>(v2049)
  t297 = extract<47:40>(v2049)
  t298 = extract<39:32>(v2049)
  t299 = extract<31:24>(v2049)
  t300 = extract<23:16>(v2049)
  t301 = extract<15:8>(v2049)
  t302 = extract<63:56>(v2055)
  t303 = extract<55:48>(v2055)
  t304 = extract<47:40>(v2055)
  t305 = extract<39:32>(v2055)
  t306 = extract<31:24>(v2055)
  t307 = extract<23:16>(v2055)
  t308 = extract<15:8>(v2055)
  t309 = extract<63:56>(v2054)
  t310 = extract<55:48>(v2054)
  t311 = extract<47:40>(v2054)
  t312 = extract<39:32>(v2054)
  t313 = extract<31:24>(v2054)
  t314 = extract<23:16>(v2054)
  t315 = extract<15:8>(v2054)
  t316 = extract<63:56>(v2051)
  t317 = extract<55:48>(v2051)
  t318 = extract<47:40>(v2051)
  t319 = extract<39:32>(v2051)
  t320 = extract<31:24>(v2051)
  t321 = extract<23:16>(v2051)
  t322 = extract<15:8>(v2051)
  t323 = extract<63:56>(v2247)
  t324 = extract<55:48>(v2247)
  t325 = extract<47:40>(v2247)
  t326 = extract<39:32>(v2247)
  t327 = extract<31:24>(v2247)
  t328 = extract<23:16>(v2247)
  t329 = extract<15:8>(v2247)
  t330 = extract<63:56>(v2058)
  t331 = extract<55:48>(v2058)
  t332 = extract<47:40>(v2058)
  t333 = extract<39:32>(v2058)
  t334 = extract<31:24>(v2058)
  t335 = extract<23:16>(v2058)
  t336 = extract<15:8>(v2058)
  t337 = extract<63:56>(v2053)
  t338 = extract<55:48>(v2053)
  t339 = extract<47:40>(v2053)
  t340 = extract<39:32>(v2053)
  t341 = extract<31:24>(v2053)
  t342 = extract<23:16>(v2053)
  t343 = extract<15:8>(v2053)
  t344 = extract<63:56>(v2057)
  t345 = extract<55:48>(v2057)
  t346 = extract<47:40>(v2057)
  t347 = extract<39:32>(v2057)
  t348 = extract<31:24>(v2057)
  t349 = extract<23:16>(v2057)
  t350 = extract<15:8>(v2057)
  t351 = extract<63:56>(v2957)
  t352 = extract<55:48>(v2957)
  t353 = extract<47:40>(v2957)
  t354 = extract<39:32>(v2957)
  t355 = extract<31:24>(v2957)
  t356 = extract<23:16>(v2957)
  t357 = extract<15:8>(v2957)
  t358 = (v2991 - 0x8)
  t359 = (extract<31:0>(v2980) + zext<?>(v3000))
  t360 = extract<63:56>(v3028)
  t361 = extract<55:48>(v3028)
  t362 = extract<47:40>(v3028)
  t363 = extract<39:32>(v3028)
  t364 = extract<31:24>(v3028)
  t365 = extract<23:16>(v3028)
  t366 = extract<15:8>(v3028)
  t367 = extract<63:56>(v3041)
  t368 = extract<55:48>(v3041)
  t369 = extract<47:40>(v3041)
  t370 = extract<39:32>(v3041)
  t371 = extract<31:24>(v3041)
  t372 = extract<23:16>(v3041)
  t373 = extract<15:8>(v3041)
  t374 = extract<63:56>(v3067)
  t375 = extract<55:48>(v3067)
  t376 = extract<47:40>(v3067)
  t377 = extract<39:32>(v3067)
  t378 = extract<31:24>(v3067)
  t379 = extract<23:16>(v3067)
  t380 = extract<15:8>(v3067)
  t381 = extract<63:56>(v3080)
  t382 = extract<55:48>(v3080)
  t383 = extract<47:40>(v3080)
  t384 = extract<39:32>(v3080)
  t385 = extract<31:24>(v3080)
  t386 = extract<23:16>(v3080)
  t387 = extract<15:8>(v3080)
  t388 = extract<63:56>(v3095)
  t389 = extract<55:48>(v3095)
  t390 = extract<47:40>(v3095)
  t391 = extract<39:32>(v3095)
  t392 = extract<31:24>(v3095)
  t393 = extract<23:16>(v3095)
  t394 = extract<15:8>(v3095)
  t395 = extract<63:56>(v3121)
  t396 = extract<55:48>(v3121)
  t397 = extract<47:40>(v3121)
  t398 = extract<39:32>(v3121)
  t399 = extract<31:24>(v3121)
  t400 = extract<23:16>(v3121)
  t401 = extract<15:8>(v3121)
  t402 = extract<63:56>(v3147)
  t403 = extract<55:48>(v3147)
  t404 = extract<47:40>(v3147)
  t405 = extract<39:32>(v3147)
  t406 = extract<31:24>(v3147)
  t407 = extract<23:16>(v3147)
  t408 = extract<15:8>(v3147)
  t409 = extract<63:56>(v3093)
  t410 = extract<55:48>(v3093)
  t411 = extract<47:40>(v3093)
  t412 = extract<39:32>(v3093)
  t413 = extract<31:24>(v3093)
  t414 = extract<23:16>(v3093)
  t415 = extract<15:8>(v3093)
  t416 = extract<31:0>(v3093)
  t417 = extract<63:56>(v3202)
  t418 = extract<55:48>(v3202)
  t419 = extract<47:40>(v3202)
  t420 = extract<39:32>(v3202)
  t421 = extract<7:0>(v3093)
  t422 = -(v3227)
  t423 = (v3303 & 0x1fffff)
  t424 = extract<31:24>(v3314)
  t425 = extract<23:16>(v3314)
  t426 = extract<15:8>(v3314)
  t427 = extract<7:0>(v3314)
  t428 = (v3379 - v3370)
  t429 = (extract<31:0>(v3386) + zext<?>(v3395))
  t430 = extract<63:56>(v4067)
  t431 = extract<55:48>(v4067)
  t432 = extract<47:40>(v4067)
  t433 = extract<39:32>(v4067)
  t434 = extract<31:24>(v4067)
  t435 = extract<23:16>(v4067)
  t436 = extract<15:8>(v4067)
  t437 = extract<63:56>(v4611)
  t438 = extract<55:48>(v4611)
  t439 = extract<47:40>(v4611)
  t440 = extract<39:32>(v4611)
  t441 = extract<31:24>(v4611)
  t442 = extract<23:16>(v4611)
  t443 = extract<15:8>(v4611)
  t444 = extract<63:56>(v4649)
  t445 = extract<55:48>(v4649)
  t446 = extract<47:40>(v4649)
  t447 = extract<39:32>(v4649)
  t448 = extract<31:24>(v4649)
  t449 = extract<23:16>(v4649)
  t450 = extract<15:8>(v4649)
  t451 = extract<63:56>(v4729)
  t452 = extract<55:48>(v4729)
  t453 = extract<47:40>(v4729)
  t454 = extract<39:32>(v4729)
  t455 = extract<31:24>(v4729)
  t456 = extract<23:16>(v4729)
  t457 = extract<15:8>(v4729)
  t458 = extract<63:56>(v4024)
  t459 = extract<55:48>(v4024)
  t460 = extract<47:40>(v4024)
  t461 = extract<39:32>(v4024)
  t462 = extract<31:24>(v4024)
  t463 = extract<23:16>(v4024)
  t464 = extract<15:8>(v4024)
  t465 = (extract<31:0>(v4814) & 0x1)
  t466 = extract<63:56>(v4870)
  t467 = extract<55:48>(v4870)
  t468 = extract<47:40>(v4870)
  t469 = extract<39:32>(v4870)
  t470 = extract<31:24>(v4869)
  t471 = extract<23:16>(v4869)
  t472 = extract<15:8>(v4869)
  t473 = extract<63:56>(v4899)
  t474 = extract<55:48>(v4899)
  t475 = extract<47:40>(v4899)
  t476 = extract<39:32>(v4899)
  t477 = extract<31:24>(v4899)
  t478 = extract<23:16>(v4899)
  t479 = extract<15:8>(v4899)
  t480 = extract<63:56>(v5791)
  t481 = extract<55:48>(v5791)
  t482 = extract<47:40>(v5791)
  t483 = extract<39:32>(v5791)
  t484 = extract<31:24>(v5791)
  t485 = extract<23:16>(v5791)
  t486 = extract<15:8>(v5791)
  t487 = extract<63:56>(v5881)
  t488 = extract<55:48>(v5881)
  t489 = extract<47:40>(v5881)
  t490 = extract<39:32>(v5881)
  t491 = extract<31:24>(v5881)
  t492 = extract<23:16>(v5881)
  t493 = extract<15:8>(v5881)
  t494 = (((v5961 == 0) ? 0x1 : 0x0) & 0x90)
  t495 = zext<?>(v5979)
  t496 = extract<63:56>(v5889)
  t497 = extract<55:48>(v5889)
  t498 = extract<47:40>(v5889)
  t499 = extract<39:32>(v5889)
  t500 = extract<31:24>(v5889)
  t501 = extract<23:16>(v5889)
  t502 = extract<15:8>(v5889)
  t503 = extract<63:56>(v6037)
  t504 = extract<55:48>(v6037)
  t505 = extract<47:40>(v6037)
  t506 = extract<39:32>(v6037)
  t507 = extract<31:24>(v6037)
  t508 = extract<23:16>(v6037)
  t509 = extract<15:8>(v6037)
  t510 = extract<63:56>(v6223)
  t511 = extract<55:48>(v6223)
  t512 = extract<47:40>(v6223)
  t513 = extract<39:32>(v6223)
  t514 = extract<31:24>(v6223)
  t515 = extract<23:16>(v6223)
  t516 = extract<15:8>(v6223)
  t517 = (0x90 & extract<31:0>(v6090))
  t518 = (0x91 & v6260)
  t519 = (v6277 & 0x1)
  t520 = (v6320 - 0x20)
  t521 = (extract<31:0>(v6353) + zext<?>(v6362))
  t522 = extract<63:56>(v6327)
  t523 = extract<55:48>(v6327)
  t524 = extract<47:40>(v6327)
  t525 = extract<39:32>(v6327)
  t526 = extract<31:24>(v6327)
  t527 = extract<23:16>(v6327)
  t528 = extract<15:8>(v6327)
  t529 = extract<63:56>(v6561)
  t530 = extract<55:48>(v6561)
  t531 = extract<47:40>(v6561)
  t532 = extract<39:32>(v6561)
  t533 = extract<31:24>(v6561)
  t534 = extract<23:16>(v6561)
  t535 = extract<15:8>(v6561)
  t536 = extract<63:56>(v6707)
  t537 = extract<55:48>(v6707)
  t538 = extract<47:40>(v6707)
  t539 = extract<39:32>(v6707)
  t540 = extract<31:24>(v6707)
  t541 = extract<23:16>(v6707)
  t542 = extract<15:8>(v6707)
  t543 = extract<63:56>(v6672)
  t544 = extract<55:48>(v6672)
  t545 = extract<47:40>(v6672)
  t546 = extract<39:32>(v6672)
  t547 = extract<31:24>(v6672)
  t548 = extract<23:16>(v6672)
  t549 = extract<15:8>(v6672)
  t550 = (v3201 >> 0x15)
  t551 = (v3227 >> 0x15)
  t552 = (v3314 - 0x1)
  t553 = -(v3314)
  t554 = extract<63:56>(v7124)
  t555 = extract<55:48>(v7124)
  t556 = extract<47:40>(v7124)
  t557 = extract<39:32>(v7124)
  t558 = extract<31:24>(v7124)
  t559 = extract<23:16>(v7124)
  t560 = extract<15:8>(v7124)
  t561 = (extract<31:0>(v7116) - extract<31:0>(v7089))
  t562 = (v7137 << 0x15)
  t563 = (v7146 >> 0x1b)
  t564 = extract<63:56>(v7019)
  t565 = extract<55:48>(v7019)
  t566 = extract<47:40>(v7019)
  t567 = extract<39:32>(v7019)
  t568 = extract<31:24>(v7019)
  t569 = extract<23:16>(v7019)
  t570 = extract<15:8>(v7019)
  t571 = extract<63:56>(v7034)
  t572 = extract<55:48>(v7034)
  t573 = extract<47:40>(v7034)
  t574 = extract<39:32>(v7034)
  t575 = extract<31:24>(v7034)
  t576 = extract<23:16>(v7034)
  t577 = extract<15:8>(v7034)
  t578 = extract<63:56>(v7207)
  t579 = extract<55:48>(v7207)
  t580 = extract<47:40>(v7207)
  t581 = extract<39:32>(v7207)
  t582 = extract<31:24>(v7207)
  t583 = extract<23:16>(v7207)
  t584 = extract<15:8>(v7207)
  t585 = extract<63:56>(v7288)
  t586 = extract<55:48>(v7288)
  t587 = extract<47:40>(v7288)
  t588 = extract<39:32>(v7288)
  t589 = extract<31:24>(v7288)
  t590 = extract<23:16>(v7288)
  t591 = extract<15:8>(v7288)
  t592 = extract<63:56>(v7317)
  t593 = extract<55:48>(v7317)
  t594 = extract<47:40>(v7317)
  t595 = extract<39:32>(v7317)
  t596 = extract<31:24>(v7317)
  t597 = extract<23:16>(v7317)
  t598 = extract<15:8>(v7317)
  t599 = extract<63:56>(v7594)
  t600 = extract<55:48>(v7594)
  t601 = extract<47:40>(v7594)
  t602 = extract<39:32>(v7594)
  t603 = extract<31:24>(v7594)
  t604 = extract<23:16>(v7594)
  t605 = extract<15:8>(v7594)
  t606 = extract<63:56>(v7598)
  t607 = extract<55:48>(v7598)
  t608 = extract<47:40>(v7598)
  t609 = extract<39:32>(v7598)
  t610 = extract<31:24>(v7598)
  t611 = extract<23:16>(v7598)
  t612 = extract<15:8>(v7598)
  t613 = extract<63:56>(v7618)
  t614 = extract<55:48>(v7618)
  t615 = extract<47:40>(v7618)
  t616 = extract<39:32>(v7618)
  t617 = extract<31:24>(v7618)
  t618 = extract<23:16>(v7618)
  t619 = extract<15:8>(v7618)
  t620 = extract<63:56>(v7614)
  t621 = extract<55:48>(v7614)
  t622 = extract<47:40>(v7614)
  t623 = extract<39:32>(v7614)
  t624 = extract<31:24>(v7614)
  t625 = extract<23:16>(v7614)
  t626 = extract<15:8>(v7614)
  t627 = extract<63:56>(v7572)
  t628 = extract<55:48>(v7572)
  t629 = extract<47:40>(v7572)
  t630 = extract<39:32>(v7572)
  t631 = extract<31:24>(v7572)
  t632 = extract<23:16>(v7572)
  t633 = extract<15:8>(v7572)
  t634 = extract<63:56>(v7628)
  t635 = extract<55:48>(v7628)
  t636 = extract<47:40>(v7628)
  t637 = extract<39:32>(v7628)
  t638 = extract<31:24>(v7628)
  t639 = extract<23:16>(v7628)
  t640 = extract<15:8>(v7628)
  t641 = extract<63:56>(v7606)
  t642 = extract<55:48>(v7606)
  t643 = extract<47:40>(v7606)
  t644 = extract<39:32>(v7606)
  t645 = extract<31:24>(v7606)
  t646 = extract<23:16>(v7606)
  t647 = extract<15:8>(v7606)
  t648 = extract<63:56>(v7754)
  t649 = extract<55:48>(v7754)
  t650 = extract<47:40>(v7754)
  t651 = extract<39:32>(v7754)
  t652 = extract<31:24>(v7754)
  t653 = extract<23:16>(v7754)
  t654 = extract<15:8>(v7754)
  t655 = extract<63:56>(v7756)
  t656 = extract<55:48>(v7756)
  t657 = extract<47:40>(v7756)
  t658 = extract<39:32>(v7756)
  t659 = extract<31:24>(v7756)
  t660 = extract<23:16>(v7756)
  t661 = extract<15:8>(v7756)
  t662 = extract<31:0>(v7896)
  t663 = -(v7878)
  t664 = extract<63:56>(v7878)
  t665 = extract<55:48>(v7878)
  t666 = extract<47:40>(v7878)
  t667 = extract<39:32>(v7878)
  t668 = extract<31:24>(v7878)
  t669 = extract<23:16>(v7878)
  t670 = extract<15:8>(v7878)
  t671 = -(v7943)
  t672 = extract<63:56>(v7600)
  t673 = extract<55:48>(v7600)
  t674 = extract<47:40>(v7600)
  t675 = extract<39:32>(v7600)
  t676 = extract<31:24>(v7600)
  t677 = extract<23:16>(v7600)
  t678 = extract<15:8>(v7600)
  t679 = extract<7:0>(v8024)
  t680 = (0x2 * extract<7:0>(v8024))
  t681 = (0x3 * extract<7:0>(v8024))
  t682 = (0x4 * extract<7:0>(v8024))
  t683 = (0x5 * extract<7:0>(v8024))
  t684 = (0x6 * extract<7:0>(v8024))
  t685 = (0x7 * extract<7:0>(v8024))
  t686 = (0x8 * extract<7:0>(v8024))
  t687 = (0x9 * extract<7:0>(v8024))
  t688 = (0xa * extract<7:0>(v8024))
  t689 = (0xb * extract<7:0>(v8024))
  t690 = (0xc * extract<7:0>(v8024))
  t691 = (0xd * extract<7:0>(v8024))
  t692 = (0xe * extract<7:0>(v8024))
  t693 = (0xf * extract<7:0>(v8024))
  t694 = (0x10 * extract<7:0>(v8024))
  t695 = (0x11 * extract<7:0>(v8024))
  t696 = (0x12 * extract<7:0>(v8024))
  t697 = (0x13 * extract<7:0>(v8024))
  t698 = (0x14 * extract<7:0>(v8024))
  t699 = (0x15 * extract<7:0>(v8024))
  t700 = (0x16 * extract<7:0>(v8024))
  t701 = (0x17 * extract<7:0>(v8024))
  t702 = (0x18 * extract<7:0>(v8024))
  t703 = (0x19 * extract<7:0>(v8024))
  t704 = (0x1a * extract<7:0>(v8024))
  t705 = (0x1b * extract<7:0>(v8024))
  t706 = (0x1c * extract<7:0>(v8024))
  t707 = (0x1d * extract<7:0>(v8024))
  t708 = (0x1e * extract<7:0>(v8024))
  t709 = (0x1f * extract<7:0>(v8024))
  t710 = (0x20 * extract<7:0>(v8024))
  t711 = (0x21 * extract<7:0>(v8024))
  t712 = (0x22 * extract<7:0>(v8024))
  t713 = (0x23 * extract<7:0>(v8024))
  t714 = (0x24 * extract<7:0>(v8024))
  t715 = (0x25 * extract<7:0>(v8024))
  t716 = (0x26 * extract<7:0>(v8024))
  t717 = (0x27 * extract<7:0>(v8024))
  t718 = (0x28 * extract<7:0>(v8024))
  t719 = (0x29 * extract<7:0>(v8024))
  t720 = (0x2a * extract<7:0>(v8024))
  t721 = (0x2b * extract<7:0>(v8024))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180170ed3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18133964b: mov rbp, rsp
    rbp = v2770;

    // 0x181339655: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18133965d: mov r10, r12
    r10 = v2673;

    // 0x181339660: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1813396c6: mov rdx, rdi
    rdx = v2872;

    // 0x1813396d9: imul r9, rcx
    r9 = v2886;

    // 0x1813396fa: mov rsi, r10
    rsi = v2794;

    // 0x181339704: mov rdx, qword ptr [r10 + 0x80]
    rdx = v2049;

    // 0x18133970b: add rdx, rax
    rdx = t1;

    // 0x181339715: mov r10, qword ptr [r10 + 0xb8]
    r10 = v2054;

    // 0x18133971c: mov r11, r10
    r11 = v2976;

    // 0x18133971f: shr r11, 0x28
    r11 = t2;

    // 0x181339723: lea r14, [r10 + 8]
    r14 = t3;

    // 0x181339731: and r14, rax
    r14 = t4;

    // 0x181339738: adc r11d, 0
    r11 = t5;

    // 0x18133973c: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x181339743: mov rax, qword ptr [rsi + 8]
    rax = v2059;

    // 0x18133974b: mov rax, qword ptr [rsi + 0x38]
    rax = v2050;

    // 0x181339756: mov rax, qword ptr [rsi + 0x50]
    rax = v2234;

    // 0x181339761: mov rax, qword ptr [rsi + 0x78]
    rax = v2048;

    // 0x18133976c: mov rax, qword ptr [rsi + 0xa0]
    rax = v2055;

    // 0x18133977a: mov rbx, qword ptr [rsi + 0xc8]
    rbx = v2051;

    // 0x181339781: mov rax, qword ptr [rsi + 0xf0]
    rax = v2247;

    // 0x18133979d: mov rdx, qword ptr [rsi + 0x120]
    rdx = v2058;

    // 0x1813397ab: mov rax, qword ptr [rsi + 0x170]
    rax = v2411;

    // 0x1813397b9: mov rax, qword ptr [rsi + 0x178]
    rax = v2057;

    // 0x1813397d2: shl r11, 0x28
    r11 = t6;

    // 0x1813397d6: or r11, r14
    r11 = t7;

    // 0x1813397d9: mov rsi, r15
    rsi = v2870;

    // 0x1813397dc: sub rsi, r11
    rsi = t8;

    // 0x1813397df: imul rsi, rcx
    rsi = v3189;

    // 0x1813397e3: mov eax, dword ptr [rsi + r11]
    rax = t9;

    // 0x1813397ee: sub r15, r10
    r15 = t10;

    // 0x1813397f1: imul r15, rcx
    r15 = v3215;

    // 0x1813397f5: mov esi, dword ptr [r15 + r10]
    rsi = t11;

    // 0x181339816: imul rdi, rcx
    rdi = v3250;

    // 0x181339824: mov r11, r8
    r11 = v3273;

    // 0x181339831: mov r8d, esi
    r8 = t11;

    // 0x181339834: neg r8d
    r8 = t12;

    // 0x18133983d: and r8d, r9d
    r8 = t13;

    // 0x181339844: mov r10d, eax
    r10 = t9;

    // 0x181339852: mov r9, rbx
    r9 = v3093;

    // 0x181339859: mov rsi, rbx
    rsi = v3093;

    // 0x181339866: and rsi, r15
    rsi = t14;

    // 0x181339869: lea r8, [rbx + 8]
    r8 = t15;

    // 0x18133986d: and r8, r15
    r8 = t16;

    // 0x181339870: shr r9, 0x28
    r9 = t17;

    // 0x181339877: adc r9d, 0
    r9 = t18;

    // 0x18133987b: shl r9, 0x28
    r9 = t19;

    // 0x18133987f: or r9, r8
    r9 = t20;

    // 0x18133988f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3147;

    // 0x181339893: add rsi, rbx
    rsi = t21;

    // 0x181339896: sub rsi, r9
    rsi = t22;

    // 0x1813398a3: add r8, rsi
    r8 = t23;

    // 0x1813398a6: imul r8, rcx
    r8 = v3453;

    // 0x1813398aa: mov r15, rcx
    r15 = v2855;

    // 0x1813398e2: mov rdi, rdx
    rdi = v3121;

    // 0x1813398e5: sub rdi, r9
    rdi = t24;

    // 0x1813398e8: add rsi, rdi
    rsi = t25;

    // 0x1813398eb: sub rsi, r8
    rsi = t26;

    // 0x1813398f8: add r10, rsi
    r10 = t27;

    // 0x1813398fb: add r9, r8
    r9 = t28;

    // 0x1813398fe: imul r10, rax
    r10 = v3542;

    // 0x181339902: mov rdx, rax
    rdx = v3498;

    // 0x181339905: add r9, r10
    r9 = t29;

    // 0x18133992b: mov rcx, rax
    rcx = v3603;

    // 0x181339942: add rdi, rax
    rdi = t30;

    // 0x181339945: sub rdi, r8
    rdi = t31;

    // 0x181339948: sub rdi, r10
    rdi = t32;

    // 0x181339955: add rsi, rdi
    rsi = t33;

    // 0x181339960: mov rax, qword ptr [rbp - 0x20]
    rax = v2792;

    // 0x18133999d: mov rdi, rax
    rdi = v3671;

    // 0x1813399a6: imul rsi, r15
    rsi = v3724;

    // 0x1813399da: mov rax, rdx
    rax = v3562;

    // 0x1813399e1: imul r10, rdx
    r10 = v3763;

    // 0x181339a09: add r8, rdi
    r8 = v3847;

    // 0x181339a26: mov rdx, rbx
    rdx = v3433;

    // 0x181339a29: add rdi, rbx
    rdi = t34;

    // 0x181339a2c: sub rdx, rsi
    rdx = t35;

    // 0x181339a39: add r9, rdx
    r9 = t36;

    // 0x181339a3c: imul r9, r15
    r9 = v3916;

    // 0x181339a40: add r9, rsi
    r9 = t37;

    // 0x181339a50: sub rdx, r9
    rdx = t38;

    // 0x181339a5d: add rsi, rdx
    rsi = t39;

    // 0x181339a60: imul rsi, rax
    rsi = v3955;

    // 0x181339a71: sub rdx, r9
    rdx = t40;

    // 0x181339a74: sub rdx, rsi
    rdx = t41;

    // 0x181339a81: add r10, rdx
    r10 = t42;

    // 0x181339a84: add rsi, r9
    rsi = t43;

    // 0x181339a91: add r14, rsi
    r14 = t44;

    // 0x181339a98: add r14, r10
    r14 = v4012;

    // 0x181339aa2: sub rcx, rdi
    rcx = t45;

    // 0x181339aaf: add rsi, rcx
    rsi = t46;

    // 0x181339ab2: mov cl, byte ptr [rbp - 1]
    rcx = t47;

    // 0x181339ab5: or cl, al
    rcx = t48;

    // 0x181339aba: imul rax, rsi
    rax = v4044;

    // 0x181339abe: add rax, rdi
    rax = t49;

    // 0x181339acf: mov rdi, r11
    rdi = v3665;

    // 0x181339ad2: xor rdi, rsi
    rdi = v4086;

    // 0x181339ad9: mov rcx, rdi
    rcx = v4097;

    // 0x181339ae0: mov r9, rdi
    r9 = v4097;

    // 0x181339af7: mov rdi, r11
    rdi = v3665;

    // 0x181339afa: mov rdx, r11
    rdx = v3665;

    // 0x181339afd: xor rdi, r10
    rdi = v4133;

    // 0x181339b04: mov rcx, rdi
    rcx = v4146;

    // 0x181339b0b: mov rax, rdi
    rax = v4146;

    // 0x181339b2d: xor r11, rdi
    r11 = v4197;

    // 0x181339b34: mov rcx, r11
    rcx = v4206;

    // 0x181339b3b: mov r10, r11
    r10 = v4206;

    // 0x181339b73: mov r10, rdx
    r10 = v4137;

    // 0x181339b7a: xor r10, r9
    r10 = v4272;

    // 0x181339b81: mov rcx, r10
    rcx = v4294;

    // 0x181339b88: mov r11, r10
    r11 = v4294;

    // 0x181339bbd: mov r10, rdx
    r10 = v4137;

    // 0x181339bc0: xor r10, rdi
    r10 = v4366;

    // 0x181339bc7: mov rcx, r10
    rcx = v4377;

    // 0x181339bce: mov r11, r10
    r11 = v4377;

    // 0x181339bfa: mov rdx, rax
    rdx = v4438;

    // 0x181339c0b: mov r13, qword ptr [rbp - 0x68]
    r13 = v3028;

    // 0x181339c0f: mov rax, r13
    rax = v4460;

    // 0x181339c12: xor rax, r10
    rax = t50;

    // 0x181339c15: imul rax, r10
    rax = t51;

    // 0x181339c19: mov rcx, rax
    rcx = v4471;

    // 0x181339c1c: shr rcx, 0x3c
    rcx = t52;

    // 0x181339c20: mov r9, rax
    r9 = v4471;

    // 0x181339c23: shr r9, 0x20
    r9 = t53;

    // 0x181339c27: shr r9, cl
    r9 = t54;

    // 0x181339c2a: xor r9, rax
    r9 = t55;

    // 0x181339c37: mov r11, r13
    r11 = v4460;

    // 0x181339c3a: xor r11, rax
    r11 = t56;

    // 0x181339c3d: imul r11, rax
    r11 = t57;

    // 0x181339c41: mov rcx, r11
    rcx = v4518;

    // 0x181339c44: shr rcx, 0x3c
    rcx = t58;

    // 0x181339c48: mov rdi, r11
    rdi = v4518;

    // 0x181339c4b: shr rdi, 0x20
    rdi = t59;

    // 0x181339c4f: shr rdi, cl
    rdi = t60;

    // 0x181339c52: imul r9, r10
    r9 = t61;

    // 0x181339c56: xor rdi, r11
    rdi = t62;

    // 0x181339c59: imul rdi, rax
    rdi = t63;

    // 0x181339c5d: xor r9, rdi
    r9 = t64;

    // 0x181339c6a: mov r10, r13
    r10 = v4460;

    // 0x181339c6d: xor r10, rax
    r10 = t65;

    // 0x181339c70: imul r10, rax
    r10 = t66;

    // 0x181339c74: mov rcx, r10
    rcx = v4580;

    // 0x181339c77: shr rcx, 0x3c
    rcx = t67;

    // 0x181339c7b: mov r11, r10
    r11 = v4580;

    // 0x181339c7e: shr r11, 0x20
    r11 = t68;

    // 0x181339c82: shr r11, cl
    r11 = t69;

    // 0x181339c8f: xor rbx, r9
    rbx = t70;

    // 0x181339c99: xor r11, r10
    r11 = t71;

    // 0x181339c9c: imul r11, rax
    r11 = t72;

    // 0x181339ca0: xor r11, rdi
    r11 = t73;

    // 0x181339cad: xor rax, r11
    rax = t74;

    // 0x181339cb0: mov r11, rax
    r11 = v4649;

    // 0x181339cc4: mov r9, r13
    r9 = v4460;

    // 0x181339cc7: xor r9, rax
    r9 = t75;

    // 0x181339cca: imul r9, rax
    r9 = t76;

    // 0x181339cce: mov rcx, r9
    rcx = v4680;

    // 0x181339cd1: shr rcx, 0x3c
    rcx = t77;

    // 0x181339cd5: mov r10, r9
    r10 = v4680;

    // 0x181339cd8: shr r10, 0x20
    r10 = t78;

    // 0x181339cdc: shr r10, cl
    r10 = t79;

    // 0x181339cdf: xor r10, r9
    r10 = t80;

    // 0x181339ce2: imul r10, rax
    r10 = t81;

    // 0x181339ce6: xor r10, rdi
    r10 = t82;

    // 0x181339cf3: xor rax, r10
    rax = t83;

    // 0x181339cf6: mov r10, rax
    r10 = v4729;

    // 0x181339d07: mov rdx, r15
    rdx = v3465;

    // 0x181339d1a: sub r9, rsi
    r9 = v4775;

    // 0x181339d1d: imul r9, rax
    r9 = v4777;

    // 0x181339d21: mov rax, r11
    rax = v4656;

    // 0x181339d24: or rax, rbx
    rax = t84;

    // 0x181339d29: or rax, r10
    rax = t85;

    // 0x181339d2c: sete cl
    rcx = t86;

    // 0x181339d2f: mov r11, rcx
    r11 = v4812;

    // 0x181339d3c: mov r10, r13
    r10 = v4460;

    // 0x181339d3f: xor r10, rax
    r10 = t87;

    // 0x181339d42: imul r10, rax
    r10 = t88;

    // 0x181339d46: mov rcx, r10
    rcx = v4827;

    // 0x181339d49: shr rcx, 0x3c
    rcx = t89;

    // 0x181339d4d: mov rbx, r10
    rbx = v4827;

    // 0x181339d50: shr rbx, 0x20
    rbx = t90;

    // 0x181339d54: shr rbx, cl
    rbx = t91;

    // 0x181339d65: and r11d, edx
    r11 = t92;

    // 0x181339d6c: xor rbx, r10
    rbx = t93;

    // 0x181339d6f: imul rbx, rax
    rbx = t94;

    // 0x181339d73: xor rbx, rdi
    rbx = t95;

    // 0x181339d7d: add r9, rsi
    r9 = v4785;

    // 0x181339d80: mov rax, rbx
    rax = v4899;

    // 0x181339d83: sub rax, r9
    rax = t96;

    // 0x181339d90: add r15, rax
    r15 = t97;

    // 0x181339d93: imul r15, r11
    r15 = t98;

    // 0x181339d97: add r15, r9
    r15 = t99;

    // 0x181339da4: mov r8, qword ptr [rbp - 0x60]
    r8 = v4137;

    // 0x181339da8: mov rsi, r8
    rsi = v4959;

    // 0x181339dab: xor rsi, rdx
    rsi = v4957;

    // 0x181339db2: mov rcx, rsi
    rcx = v4970;

    // 0x181339db9: mov rax, rsi
    rax = v4970;

    // 0x181339dcd: mov r9, r8
    r9 = v4959;

    // 0x181339dd0: xor r9, rdi
    r9 = v4999;

    // 0x181339dd7: mov rcx, r9
    rcx = v5010;

    // 0x181339dde: mov r10, r9
    r10 = v5010;

    // 0x181339e10: mov rdi, r8
    rdi = v4959;

    // 0x181339e13: mov rbx, r8
    rbx = v4959;

    // 0x181339e16: xor rdi, rsi
    rdi = v5077;

    // 0x181339e1d: mov rcx, rdi
    rcx = v5090;

    // 0x181339e24: mov r9, rdi
    r9 = v5090;

    // 0x181339e48: mov r8, r12
    r8 = v2796;

    // 0x181339e4b: mov r11, qword ptr [rbp - 0x10]
    r11 = v3562;

    // 0x181339e5c: sub r10, r15
    r10 = t100;

    // 0x181339e67: imul r10, rsi
    r10 = v5161;

    // 0x181339e7c: mov rdi, rbx
    rdi = v5081;

    // 0x181339e7f: xor rdi, rdx
    rdi = v5195;

    // 0x181339e86: mov rcx, rdi
    rcx = v5206;

    // 0x181339e8d: mov r9, rdi
    r9 = v5206;

    // 0x181339eb6: mov r11, rdx
    r11 = v5277;

    // 0x181339ec3: mov r9, rbx
    r9 = v5081;

    // 0x181339ec6: xor r9, rdi
    r9 = v5281;

    // 0x181339ecd: mov rcx, r9
    rcx = v5292;

    // 0x181339ed4: mov rdx, r9
    rdx = v5292;

    // 0x181339ee5: mov rbx, r11
    rbx = v5323;

    // 0x181339ef6: sub rdx, r15
    rdx = t101;

    // 0x181339ef9: sub rdx, r10
    rdx = t102;

    // 0x181339f06: mov r9, r13
    r9 = v4460;

    // 0x181339f09: xor r9, rax
    r9 = t103;

    // 0x181339f0c: imul r9, rax
    r9 = t104;

    // 0x181339f10: mov rcx, r9
    rcx = v5388;

    // 0x181339f13: shr rcx, 0x3c
    rcx = t105;

    // 0x181339f17: mov rsi, r9
    rsi = v5388;

    // 0x181339f1a: shr rsi, 0x20
    rsi = t106;

    // 0x181339f1e: shr rsi, cl
    rsi = t107;

    // 0x181339f2b: add rdi, rdx
    rdi = t108;

    // 0x181339f2e: xor rsi, r9
    rsi = t109;

    // 0x181339f31: imul rsi, rax
    rsi = t110;

    // 0x181339f3f: mov r9, r13
    r9 = v4460;

    // 0x181339f42: xor r9, rax
    r9 = t111;

    // 0x181339f45: imul r9, rax
    r9 = t112;

    // 0x181339f49: mov rcx, r9
    rcx = v5449;

    // 0x181339f4c: shr rcx, 0x3c
    rcx = t113;

    // 0x181339f50: mov rdx, r9
    rdx = v5449;

    // 0x181339f53: shr rdx, 0x20
    rdx = t114;

    // 0x181339f57: shr rdx, cl
    rdx = t115;

    // 0x181339f5a: xor rdx, r9
    rdx = t116;

    // 0x181339f5d: imul rdx, rax
    rdx = t117;

    // 0x181339f61: xor rsi, rdx
    rsi = t118;

    // 0x181339f6e: xor rax, rsi
    rax = t119;

    // 0x181339f7b: mov r11, r13
    r11 = v4460;

    // 0x181339f7e: xor r11, r9
    r11 = t120;

    // 0x181339f81: imul r11, r9
    r11 = t121;

    // 0x181339f85: mov rcx, r11
    rcx = v5516;

    // 0x181339f88: shr rcx, 0x3c
    rcx = t122;

    // 0x181339f8c: mov rsi, r11
    rsi = v5516;

    // 0x181339f8f: shr rsi, 0x20
    rsi = t123;

    // 0x181339f93: shr rsi, cl
    rsi = t124;

    // 0x181339f96: xor rsi, r11
    rsi = t125;

    // 0x181339f99: imul rsi, r9
    rsi = t126;

    // 0x181339f9d: xor rsi, rdx
    rsi = t127;

    // 0x181339faa: mov r11, r13
    r11 = v4460;

    // 0x181339fad: xor r11, r9
    r11 = t128;

    // 0x181339fb0: imul r11, r9
    r11 = t129;

    // 0x181339fb4: mov rcx, r11
    rcx = v5574;

    // 0x181339fb7: shr rcx, 0x3c
    rcx = t130;

    // 0x181339fbb: mov r14, r11
    r14 = v5574;

    // 0x181339fbe: shr r14, 0x20
    r14 = t131;

    // 0x181339fc2: shr r14, cl
    r14 = t132;

    // 0x181339fcf: xor rcx, rsi
    rcx = t133;

    // 0x181339fd2: or rcx, rax
    rcx = t134;

    // 0x181339fd5: xor r14, r11
    r14 = t135;

    // 0x181339fd8: imul r14, r9
    r14 = t136;

    // 0x181339fdc: xor r14, rdx
    r14 = t137;

    // 0x181339fe9: xor r9, r14
    r9 = t138;

    // 0x181339ff0: mov r12, qword ptr [rbp - 0x28]
    r12 = v3605;

    // 0x181339ff7: mov rbx, r8
    rbx = v5148;

    // 0x18133a004: lea rsi, [r10 + rdi]
    rsi = v5182;

    // 0x18133a008: add rsi, r15
    rsi = t139;

    // 0x18133a015: sub r8, rsi
    r8 = t140;

    // 0x18133a027: or r9, rcx
    r9 = t141;

    // 0x18133a02a: sete r14b
    r14 = t142;

    // 0x18133a038: mov r9, r13
    r9 = v4460;

    // 0x18133a03b: xor r9, r11
    r9 = t143;

    // 0x18133a03e: imul r9, r11
    r9 = t144;

    // 0x18133a042: mov rcx, r9
    rcx = v5738;

    // 0x18133a045: shr rcx, 0x3c
    rcx = t145;

    // 0x18133a049: mov rax, r9
    rax = v5738;

    // 0x18133a04c: shr rax, 0x20
    rax = t146;

    // 0x18133a050: shr rax, cl
    rax = t147;

    // 0x18133a05d: mov r13, qword ptr [rbp - 0x30]
    r13 = v4067;

    // 0x18133a061: mov rcx, qword ptr [rcx + r13]
    rcx = t148;

    // 0x18133a068: xor rax, r9
    rax = t149;

    // 0x18133a06b: imul rax, r11
    rax = t150;

    // 0x18133a06f: xor rax, rdx
    rax = t151;

    // 0x18133a076: sub rax, r15
    rax = t152;

    // 0x18133a079: sub rax, r10
    rax = t153;

    // 0x18133a07c: sub rax, rdi
    rax = v5817;

    // 0x18133a07f: sub rax, r8
    rax = v5825;

    // 0x18133a08c: add rdi, rax
    rdi = t154;

    // 0x18133a08f: add rsi, qword ptr [rbp - 0x80]
    rsi = t155;

    // 0x18133a093: add rsi, r8
    rsi = v5851;

    // 0x18133a0a0: add rdx, rsi
    rdx = t156;

    // 0x18133a0a7: add rdx, rdi
    rdx = v5869;

    // 0x18133a0aa: mov r9, rdx
    r9 = v5881;

    // 0x18133a0b1: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4729;

    // 0x18133a0b8: or rdi, qword ptr [rbp - 0x98]
    rdi = t157;

    // 0x18133a0bf: mov r13, qword ptr [rbp - 0x68]
    r13 = v3028;

    // 0x18133a0c3: mov rsi, r13
    rsi = v5911;

    // 0x18133a0c6: sub rsi, rcx
    rsi = t158;

    // 0x18133a0c9: mov r15, qword ptr [rbp - 0x10]
    r15 = v5694;

    // 0x18133a0cd: mov r10, r15
    r10 = v5923;

    // 0x18133a0d0: mov r11, qword ptr [rbp - 0x58]
    r11 = v5169;

    // 0x18133a0d4: or r10, r11
    r10 = v5927;

    // 0x18133a0e5: or rdi, qword ptr [rbp - 0xa0]
    rdi = t159;

    // 0x18133a0ec: setne dil
    rdi = t160;

    // 0x18133a0f0: or dil, r8b
    rdi = t160;

    // 0x18133a0f3: and dil, bl
    rdi = t161;

    // 0x18133a0f6: movzx edi, dil
    rdi = t162;

    // 0x18133a0fa: or rdi, r10
    rdi = t163;

    // 0x18133a0fd: mov rax, qword ptr [rbp - 0x50]
    rax = v5323;

    // 0x18133a101: or rdi, rax
    rdi = v5983;

    // 0x18133a104: imul rdi, rsi
    rdi = t164;

    // 0x18133a112: imul rsi, r13
    rsi = t165;

    // 0x18133a116: sub rsi, rcx
    rsi = t166;

    // 0x18133a119: add rcx, rdi
    rcx = t167;

    // 0x18133a11c: sub rsi, rdi
    rsi = t168;

    // 0x18133a123: add rsi, rcx
    rsi = v6017;

    // 0x18133a126: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2794;

    // 0x18133a136: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3093;

    // 0x18133a13a: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3041;

    // 0x18133a141: sub r8, rdi
    r8 = t169;

    // 0x18133a144: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4870;

    // 0x18133a148: or rcx, qword ptr [rbp - 0x18]
    rcx = t170;

    // 0x18133a14c: or rcx, qword ptr [rbp - 0x70]
    rcx = v6083;

    // 0x18133a150: mov rsi, rcx
    rsi = v6090;

    // 0x18133a153: imul rsi, r8
    rsi = t171;

    // 0x18133a157: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3121;

    // 0x18133a15e: sub r9, rdi
    r9 = t172;

    // 0x18133a161: sub r9, rsi
    r9 = t173;

    // 0x18133a164: sub r8, rsi
    r8 = t174;

    // 0x18133a167: add rsi, rdi
    rsi = t175;

    // 0x18133a16a: mov rdi, r9
    rdi = v6113;

    // 0x18133a16d: imul rdi, r11
    rdi = v6137;

    // 0x18133a171: add rsi, rdi
    rsi = t176;

    // 0x18133a174: sub r8, rdi
    r8 = t177;

    // 0x18133a177: sub r9, rdi
    r9 = t178;

    // 0x18133a17a: mov rdi, r8
    rdi = v6151;

    // 0x18133a181: add rsi, rdi
    rsi = v6143;

    // 0x18133a184: sub r9, rdi
    r9 = v6159;

    // 0x18133a187: sub r8, rdi
    r8 = v6151;

    // 0x18133a18e: add rsi, r9
    rsi = v6173;

    // 0x18133a191: mov rdi, r8
    rdi = v6189;

    // 0x18133a194: sub rdi, r9
    rdi = v6209;

    // 0x18133a19b: add rdi, rsi
    rdi = v6201;

    // 0x18133a1ae: and edx, ecx
    rdx = t179;

    // 0x18133a1b0: or edx, eax
    rdx = t179;

    // 0x18133a1b5: and esi, edx
    rsi = t180;

    // 0x18133a1b7: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3067;

    // 0x18133a1be: mov r15, qword ptr [rbp - 0x60]
    r15 = v4137;

    // 0x18133a1c2: sub rdx, r15
    rdx = v6285;

    // 0x18133a1c5: and esi, 1
    rsi = t181;

    // 0x18133a1c8: or esi, r14d
    rsi = t181;

    // 0x18133a1cb: imul rsi, rdx
    rsi = t182;

    // 0x18133a1cf: lea rdi, [r13 + 0x20]
    rdi = t183;

    // 0x18133a1dd: and rdx, rdi
    rdx = t184;

    // 0x18133a1e0: add rsi, r15
    rsi = v6312;

    // 0x18133a1e3: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2957;

    // 0x18133a1f4: add r9, rbx
    r9 = t185;

    // 0x18133a1f7: mov rdi, rcx
    rdi = v6090;

    // 0x18133a1fa: imul rdi, r9
    rdi = t186;

    // 0x18133a1fe: shr r13, 0x25
    r13 = t187;

    // 0x18133a206: adc r13d, 0
    r13 = t188;

    // 0x18133a20f: shl r13, 0x25
    r13 = t189;

    // 0x18133a213: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2923;

    // 0x18133a21a: add rdx, rsi
    rdx = t190;

    // 0x18133a21d: add rdx, r13
    rdx = t191;

    // 0x18133a220: sub rdx, rdi
    rdx = t192;

    // 0x18133a223: add rdx, rbx
    rdx = t193;

    // 0x18133a226: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3108;

    // 0x18133a22d: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3609;

    // 0x18133a23a: imul rdx, r11
    rdx = v6421;

    // 0x18133a23e: sub rbx, rdi
    rbx = t194;

    // 0x18133a241: lea rsi, [rdi + rdx]
    rsi = t195;

    // 0x18133a245: sub rbx, rdx
    rbx = t196;

    // 0x18133a248: mov rdi, r9
    rdi = v6339;

    // 0x18133a24b: sub rdi, rsi
    rdi = t197;

    // 0x18133a24e: mov rdx, rdi
    rdx = v6473;

    // 0x18133a251: mov r9, rdi
    r9 = v6473;

    // 0x18133a254: mov r11, rax
    r11 = v5990;

    // 0x18133a25b: sub rbx, rdx
    rbx = v6463;

    // 0x18133a268: add rdi, rbx
    rdi = t198;

    // 0x18133a26b: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3273;

    // 0x18133a272: add rbx, rsi
    rbx = t199;

    // 0x18133a275: sub r9, rdx
    r9 = v6483;

    // 0x18133a278: add rbx, rdx
    rbx = v6511;

    // 0x18133a27b: mov rax, qword ptr [rbp - 0x10]
    rax = v5694;

    // 0x18133a283: sub r9, rdi
    r9 = v6519;

    // 0x18133a286: add rbx, rdi
    rbx = v6527;

    // 0x18133a28d: add rbx, r9
    rbx = v6549;

    // 0x18133a2a6: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3080;

    // 0x18133a2ad: sub rdx, rsi
    rdx = t200;

    // 0x18133a2b0: mov r9, qword ptr [rbp - 0x18]
    r9 = v4757;

    // 0x18133a2b4: imul rdx, r9
    rdx = v6588;

    // 0x18133a2b8: sub r15, rsi
    r15 = t200;

    // 0x18133a2bb: sub r15, rdx
    r15 = t201;

    // 0x18133a2be: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4870;

    // 0x18133a2c2: imul r15, rbx
    r15 = t202;

    // 0x18133a2c6: add r15, rdx
    r15 = t203;

    // 0x18133a2c9: add rsi, r15
    rsi = t204;

    // 0x18133a2cc: mov rdi, rsi
    rdi = v6632;

    // 0x18133a2cf: mov rdx, r11
    rdx = v6485;

    // 0x18133a2d2: or rdx, r14
    rdx = v5773;

    // 0x18133a2d5: mov rsi, rdx
    rsi = v6644;

    // 0x18133a2d8: or rsi, r10
    rsi = v5929;

    // 0x18133a2db: neg r15
    r15 = t205;

    // 0x18133a2de: imul r15, rsi
    r15 = v6660;

    // 0x18133a2e2: add r15, rdi
    r15 = t206;

    // 0x18133a2e8: or r10, rbx
    r10 = t207;

    // 0x18133a2eb: or r10, rdx
    r10 = v6687;

    // 0x18133a2ee: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3671;

    // 0x18133a2f2: imul rdx, r10
    rdx = t208;

    // 0x18133a2f6: add rdx, qword ptr [rbp - 0xd0]
    rdx = t209;

    // 0x18133a30e: add rdx, rdx
    rdx = v6728;

    // 0x18133a31e: mov rdi, rsi
    rdi = v6745;

    // 0x18133a321: sub rsi, rdx
    rsi = v6745;

    // 0x18133a331: mov rdx, r8
    rdx = v6429;

    // 0x18133a343: mov rbx, r8
    rbx = v6788;

    // 0x18133a373: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3093;

    // 0x18133a377: sub rbx, rdx
    rbx = t210;

    // 0x18133a37a: imul rcx, rbx
    rcx = t211;

    // 0x18133a37e: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3095;

    // 0x18133a385: sub rdi, rdx
    rdi = t212;

    // 0x18133a388: mov rsi, rdi
    rsi = v6887;

    // 0x18133a38b: mov r8, rdi
    r8 = v6887;

    // 0x18133a38e: sub rsi, rcx
    rsi = t213;

    // 0x18133a391: sub rbx, rcx
    rbx = t214;

    // 0x18133a394: add rcx, rdx
    rcx = t215;

    // 0x18133a397: mov rdi, rsi
    rdi = v6899;

    // 0x18133a39a: mov r9, qword ptr [rbp - 0x58]
    r9 = v5169;

    // 0x18133a39e: imul rdi, r9
    rdi = v6923;

    // 0x18133a3a2: add rcx, rdi
    rcx = t216;

    // 0x18133a3a5: sub rbx, rdi
    rbx = t217;

    // 0x18133a3a8: sub rsi, rdi
    rsi = t218;

    // 0x18133a3ab: mov rdi, rbx
    rdi = v6939;

    // 0x18133a3b2: add rcx, rdi
    rcx = v6931;

    // 0x18133a3b5: sub rsi, rdi
    rsi = v6947;

    // 0x18133a3b8: sub rbx, rdi
    rbx = v6939;

    // 0x18133a3bf: add rcx, rsi
    rcx = v6961;

    // 0x18133a3c2: mov rdi, rbx
    rdi = v6977;

    // 0x18133a3c5: sub rdi, rsi
    rdi = v6997;

    // 0x18133a3cc: add rdi, rcx
    rdi = v6989;

    // 0x18133a3cf: mov rsi, rdi
    rsi = v7011;

    // 0x18133a3d2: mov r11, qword ptr [rbp - 0x70]
    r11 = v4438;

    // 0x18133a3d6: or r10, r11
    r10 = v6694;

    // 0x18133a3d9: imul r8, r10
    r8 = t219;

    // 0x18133a3dd: add r8, rdx
    r8 = t220;

    // 0x18133a3e0: mov r13, qword ptr [rbp - 0x88]
    r13 = v5148;

    // 0x18133a3ef: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3202;

    // 0x18133a3f6: shr edx, 0x15
    rdx = t221;

    // 0x18133a3f9: mov ecx, dword ptr [rbp - 0x3c]
    rcx = t11;

    // 0x18133a3fc: shr ecx, 0x15
    rcx = t222;

    // 0x18133a3ff: mov ebx, dword ptr [rbp - 0x40]
    rbx = t13;

    // 0x18133a405: sbb cx, -1
    rcx = t223;

    // 0x18133a417: adc dx, 0
    rdx = t224;

    // 0x18133a41b: mov rax, qword ptr [rbp - 0x20]
    rax = v6707;

    // 0x18133a427: sub edx, ecx
    rdx = t225;

    // 0x18133a429: shl edx, 0x15
    rdx = t226;

    // 0x18133a42c: or edx, edi
    rdx = t226;

    // 0x18133a431: shr edx, cl
    rdx = t227;

    // 0x18133a443: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3134;

    // 0x18133a44a: sub rcx, rdx
    rcx = t228;

    // 0x18133a44d: imul rcx, r10
    rcx = t229;

    // 0x18133a451: add rcx, rdx
    rcx = t230;

    // 0x18133a466: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3015;

    // 0x18133a46d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4870;

    // 0x18133a471: imul rax, rdi
    rax = t231;

    // 0x18133a475: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5791;

    // 0x18133a479: sub rsi, rax
    rsi = t232;

    // 0x18133a486: add rcx, rsi
    rcx = t233;

    // 0x18133a489: add rax, rdx
    rax = t234;

    // 0x18133a48c: mov rsi, rdx
    rsi = v7228;

    // 0x18133a499: add rdx, rax
    rdx = t235;

    // 0x18133a4a0: add rdx, rcx
    rdx = v7276;

    // 0x18133a4b8: add rax, qword ptr [rbp - 0xa8]
    rax = t236;

    // 0x18133a4d5: add rcx, qword ptr [rbp - 0x120]
    rcx = v3054;

    // 0x18133a4f4: add rax, rdx
    rax = v7356;

    // 0x18133a4f7: imul rax, qword ptr [rbp - 0x18]
    rax = v7358;

    // 0x18133a50c: imul rsi, rdi
    rsi = t237;

    // 0x18133a510: sub rdx, rsi
    rdx = t238;

    // 0x18133a51d: add rdi, rdx
    rdi = t239;

    // 0x18133a520: imul rdi, r9
    rdi = v7402;

    // 0x18133a524: sub rdx, rdi
    rdx = t240;

    // 0x18133a531: add r8, rdx
    r8 = t241;

    // 0x18133a539: sub rdx, r8
    rdx = v7414;

    // 0x18133a546: add r9, rdx
    r9 = t242;

    // 0x18133a54e: sub rdx, r9
    rdx = v7436;

    // 0x18133a55b: add r10, rdx
    r10 = t243;

    // 0x18133a565: add rax, rsi
    rax = t244;

    // 0x18133a568: add rax, rdi
    rax = t245;

    // 0x18133a56b: add rax, r8
    rax = v7496;

    // 0x18133a56e: add rax, r9
    rax = v7504;

    // 0x18133a571: add rax, r10
    rax = v7512;

    // 0x18133a57e: add rcx, rax
    rcx = t246;

    // 0x18133a581: add rcx, qword ptr [rbp - 0x30]
    rcx = t247;

    // 0x18133a58c: pop rbp
    rbp = v2057;

    // 0x180390b01: mov rsp, r12
    rsp = v6045;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6037;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6223;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6327;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6561;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6672;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7019;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7034;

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
    rax = v7207;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7578;

    // 0x180019c53: mov rbp, rdx
    rbp = v7588;

    // 0x180019c56: mov rsi, rcx
    rsi = v7586;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4024;

    // 0x180019c6b: mov rdi, r9
    rdi = v7600;

    // 0x180019c6e: imul rdi, rdx
    rdi = t248;

    // 0x180019c72: mov r8, rdi
    r8 = v7766;

    // 0x180019c75: shr r8, 0x20
    r8 = t249;

    // 0x180019c79: mov rcx, rdi
    rcx = v7766;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t250;

    // 0x180019c80: shr r8, cl
    r8 = t251;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7805;

    // 0x180019c97: sub rcx, r12
    rcx = v7807;

    // 0x180019ca3: xor rdi, r8
    rdi = t252;

    // 0x180019ca6: imul rdi, rdx
    rdi = t253;

    // 0x180019caa: xor rdi, r9
    rdi = t254;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7803;

    // 0x180019cb8: sub rcx, r13
    rcx = v7857;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7760;

    // 0x180019cc4: sub rax, r13
    rax = v7805;

    // 0x180019cd1: imul rcx, rdi
    rcx = t255;

    // 0x180019cdf: xor r15, rcx
    r15 = t256;

    // 0x180019ce7: mov rbp, rax
    rbp = v7880;

    // 0x180019cea: mov ecx, r15d
    rcx = t257;

    // 0x180019cfa: imul rcx, rdi
    rcx = t258;

    // 0x180019d08: xor rdx, rcx
    rdx = t259;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7934;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7941;

    // 0x180019d11: add rbp, rax
    rbp = v7880;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t260;

    // 0x180019d23: cmova rbp, rdx
    rbp = t261;

    // 0x180019d31: imul rax, rdi
    rax = t262;

    // 0x180019d44: xor rcx, r9
    rcx = t263;

    // 0x180019d47: xor rcx, rax
    rcx = t264;

    // 0x180019d54: imul rax, rdi
    rax = t265;

    // 0x180019d5f: sub r8, rax
    r8 = t266;

    // 0x180019d62: mov rdx, rbp
    rdx = v7987;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t267;
    *(uint8_t*)0x7fff001fee4e = t268;
    *(uint8_t*)0x7fff001fee4d = t269;
    *(uint8_t*)0x7fff001fee4c = t270;
    *(uint8_t*)0x7fff001fee4b = t271;
    *(uint8_t*)0x7fff001fee4a = t272;
    *(uint8_t*)0x7fff001fee49 = t273;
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
    *(uint8_t*)0x7fff001fee7f = t274;
    *(uint8_t*)0x7fff001fee7e = t275;
    *(uint8_t*)0x7fff001fee7d = t276;
    *(uint8_t*)0x7fff001fee7c = t277;
    *(uint8_t*)0x7fff001fee7b = t278;
    *(uint8_t*)0x7fff001fee7a = t279;
    *(uint8_t*)0x7fff001fee79 = t280;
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
    *(uint8_t*)0x7fff001fee27 = t281;
    *(uint8_t*)0x7fff001fee26 = t282;
    *(uint8_t*)0x7fff001fee25 = t283;
    *(uint8_t*)0x7fff001fee24 = t284;
    *(uint8_t*)0x7fff001fee23 = t285;
    *(uint8_t*)0x7fff001fee22 = t286;
    *(uint8_t*)0x7fff001fee21 = t287;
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
    *(uint8_t*)0x7fff001feebf = t288;
    *(uint8_t*)0x7fff001feebe = t289;
    *(uint8_t*)0x7fff001feebd = t290;
    *(uint8_t*)0x7fff001feebc = t291;
    *(uint8_t*)0x7fff001feebb = t292;
    *(uint8_t*)0x7fff001feeba = t293;
    *(uint8_t*)0x7fff001feeb9 = t294;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t295;
    *(uint8_t*)0x7fff001feec6 = t296;
    *(uint8_t*)0x7fff001feec5 = t297;
    *(uint8_t*)0x7fff001feec4 = t298;
    *(uint8_t*)0x7fff001feec3 = t299;
    *(uint8_t*)0x7fff001feec2 = t300;
    *(uint8_t*)0x7fff001feec1 = t301;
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
    *(uint8_t*)0x7fff001feee7 = t302;
    *(uint8_t*)0x7fff001feee6 = t303;
    *(uint8_t*)0x7fff001feee5 = t304;
    *(uint8_t*)0x7fff001feee4 = t305;
    *(uint8_t*)0x7fff001feee3 = t306;
    *(uint8_t*)0x7fff001feee2 = t307;
    *(uint8_t*)0x7fff001feee1 = t308;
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
    *(uint8_t*)0x7fff001feeff = t309;
    *(uint8_t*)0x7fff001feefe = t310;
    *(uint8_t*)0x7fff001feefd = t311;
    *(uint8_t*)0x7fff001feefc = t312;
    *(uint8_t*)0x7fff001feefb = t313;
    *(uint8_t*)0x7fff001feefa = t314;
    *(uint8_t*)0x7fff001feef9 = t315;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t316;
    *(uint8_t*)0x7fff001fef0e = t317;
    *(uint8_t*)0x7fff001fef0d = t318;
    *(uint8_t*)0x7fff001fef0c = t319;
    *(uint8_t*)0x7fff001fef0b = t320;
    *(uint8_t*)0x7fff001fef0a = t321;
    *(uint8_t*)0x7fff001fef09 = t322;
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
    *(uint8_t*)0x7fff001fef37 = t323;
    *(uint8_t*)0x7fff001fef36 = t324;
    *(uint8_t*)0x7fff001fef35 = t325;
    *(uint8_t*)0x7fff001fef34 = t326;
    *(uint8_t*)0x7fff001fef33 = t327;
    *(uint8_t*)0x7fff001fef32 = t328;
    *(uint8_t*)0x7fff001fef31 = t329;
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
    *(uint8_t*)0x7fff001fef67 = t330;
    *(uint8_t*)0x7fff001fef66 = t331;
    *(uint8_t*)0x7fff001fef65 = t332;
    *(uint8_t*)0x7fff001fef64 = t333;
    *(uint8_t*)0x7fff001fef63 = t334;
    *(uint8_t*)0x7fff001fef62 = t335;
    *(uint8_t*)0x7fff001fef61 = t336;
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
    *(uint8_t*)0x7fff001fef7f = t337;
    *(uint8_t*)0x7fff001fef7e = t338;
    *(uint8_t*)0x7fff001fef7d = t339;
    *(uint8_t*)0x7fff001fef7c = t340;
    *(uint8_t*)0x7fff001fef7b = t341;
    *(uint8_t*)0x7fff001fef7a = t342;
    *(uint8_t*)0x7fff001fef79 = t343;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t344;
    *(uint8_t*)0x7fff001fefbe = t345;
    *(uint8_t*)0x7fff001fefbd = t346;
    *(uint8_t*)0x7fff001fefbc = t347;
    *(uint8_t*)0x7fff001fefbb = t348;
    *(uint8_t*)0x7fff001fefba = t349;
    *(uint8_t*)0x7fff001fefb9 = t350;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f6bbb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180170ee4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180170ef5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18133964a: push rbp
    *(uint8_t*)0x7fff001fee37 = t344;
    *(uint8_t*)0x7fff001fee36 = t345;
    *(uint8_t*)0x7fff001fee35 = t346;
    *(uint8_t*)0x7fff001fee34 = t347;
    *(uint8_t*)0x7fff001fee33 = t348;
    *(uint8_t*)0x7fff001fee32 = t349;
    *(uint8_t*)0x7fff001fee31 = t350;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181339676: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x181339691: cmp r12, rax
    *(bytes<0>*)<sym> = 0x297d7c83c0744051;

    // 0x181339694: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1813396a4: cmp r12, rax
    *(bytes<0>*)<sym> = 0x297d7c83c0744052;

    // 0x1813396f3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x52;
    *(uint8_t*)0x7fff001fed3e = 0x5d;
    *(uint8_t*)0x7fff001fed3d = 0x33;
    *(uint8_t*)0x7fff001fed3c = 0xe8;
    *(uint8_t*)0x7fff001fed3b = 0xea;
    *(uint8_t*)0x7fff001fed3a = 0x86;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v2923;

    // 0x1813396fd: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x18133970e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t351;
    *(uint8_t*)0x7fff001fed4e = t352;
    *(uint8_t*)0x7fff001fed4d = t353;
    *(uint8_t*)0x7fff001fed4c = t354;
    *(uint8_t*)0x7fff001fed4b = t355;
    *(uint8_t*)0x7fff001fed4a = t356;
    *(uint8_t*)0x7fff001fed49 = t357;
    *(uint64_t*)0x7fff001fed48 = v2957;

    // 0x181339734: cmp r14, 8
    *(bytes<0>*)<sym> = t358;

    // 0x181339738: adc r11d, 0
    *(bytes<0>*)<sym> = t359;

    // 0x18133973f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xd8;
    *(uint8_t*)0x7fff001fedb5 = 0xcf;
    *(uint8_t*)0x7fff001fedb4 = 0x69;
    *(uint8_t*)0x7fff001fedb3 = 0x47;
    *(uint8_t*)0x7fff001fedb2 = 0x33;
    *(uint8_t*)0x7fff001fedb1 = 0x83;
    *(uint64_t*)0x7fff001fedb0 = v3015;

    // 0x181339747: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t360;
    *(uint8_t*)0x7fff001fedce = t361;
    *(uint8_t*)0x7fff001fedcd = t362;
    *(uint8_t*)0x7fff001fedcc = t363;
    *(uint8_t*)0x7fff001fedcb = t364;
    *(uint8_t*)0x7fff001fedca = t365;
    *(uint8_t*)0x7fff001fedc9 = t366;
    *(uint64_t*)0x7fff001fedc8 = v3028;

    // 0x18133974f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t367;
    *(uint8_t*)0x7fff001fed6e = t368;
    *(uint8_t*)0x7fff001fed6d = t369;
    *(uint8_t*)0x7fff001fed6c = t370;
    *(uint8_t*)0x7fff001fed6b = t371;
    *(uint8_t*)0x7fff001fed6a = t372;
    *(uint8_t*)0x7fff001fed69 = t373;
    *(uint64_t*)0x7fff001fed68 = v3041;

    // 0x18133975a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v3054;

    // 0x181339765: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t374;
    *(uint8_t*)0x7fff001fed56 = t375;
    *(uint8_t*)0x7fff001fed55 = t376;
    *(uint8_t*)0x7fff001fed54 = t377;
    *(uint8_t*)0x7fff001fed53 = t378;
    *(uint8_t*)0x7fff001fed52 = t379;
    *(uint8_t*)0x7fff001fed51 = t380;
    *(uint64_t*)0x7fff001fed50 = v3067;

    // 0x181339773: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t381;
    *(uint8_t*)0x7fff001fed36 = t382;
    *(uint8_t*)0x7fff001fed35 = t383;
    *(uint8_t*)0x7fff001fed34 = t384;
    *(uint8_t*)0x7fff001fed33 = t385;
    *(uint8_t*)0x7fff001fed32 = t386;
    *(uint8_t*)0x7fff001fed31 = t387;
    *(uint64_t*)0x7fff001fed30 = v3080;

    // 0x181339788: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t388;
    *(uint8_t*)0x7fff001fed2e = t389;
    *(uint8_t*)0x7fff001fed2d = t390;
    *(uint8_t*)0x7fff001fed2c = t391;
    *(uint8_t*)0x7fff001fed2b = t392;
    *(uint8_t*)0x7fff001fed2a = t393;
    *(uint8_t*)0x7fff001fed29 = t394;
    *(uint64_t*)0x7fff001fed28 = v3095;

    // 0x181339796: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v3108;

    // 0x1813397a4: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t395;
    *(uint8_t*)0x7fff001fed86 = t396;
    *(uint8_t*)0x7fff001fed85 = t397;
    *(uint8_t*)0x7fff001fed84 = t398;
    *(uint8_t*)0x7fff001fed83 = t399;
    *(uint8_t*)0x7fff001fed82 = t400;
    *(uint8_t*)0x7fff001fed81 = t401;
    *(uint64_t*)0x7fff001fed80 = v3121;

    // 0x1813397b2: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3134;

    // 0x1813397c0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t402;
    *(uint8_t*)0x7fff001fee1e = t403;
    *(uint8_t*)0x7fff001fee1d = t404;
    *(uint8_t*)0x7fff001fee1c = t405;
    *(uint8_t*)0x7fff001fee1b = t406;
    *(uint8_t*)0x7fff001fee1a = t407;
    *(uint8_t*)0x7fff001fee19 = t408;
    *(uint64_t*)0x7fff001fee18 = v3147;

    // 0x1813397ce: mov qword ptr [rsi + r8], rbx
    *(uint8_t*)0x7fff001fed0f = t409;
    *(uint8_t*)0x7fff001fed0e = t410;
    *(uint8_t*)0x7fff001fed0d = t411;
    *(uint8_t*)0x7fff001fed0c = t412;
    *(uint8_t*)0x7fff001fed0b = t413;
    *(uint8_t*)0x7fff001fed0a = t414;
    *(uint8_t*)0x7fff001fed09 = t415;
    *(uint64_t*)0x7fff001fed08 = v3093;

    // 0x1813397e3: mov eax, dword ptr [rsi + r11]
    *(bytes<0>*)<sym> = t416;

    // 0x1813397e7: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t417;
    *(uint8_t*)0x7fff001fed26 = t418;
    *(uint8_t*)0x7fff001fed25 = t419;
    *(uint8_t*)0x7fff001fed24 = t420;
    *(uint8_t*)0x7fff001fed23 = t413;
    *(uint8_t*)0x7fff001fed22 = t414;
    *(uint8_t*)0x7fff001fed21 = t415;
    *(uint64_t*)0x7fff001fed20 = v3202;

    // 0x1813397f5: mov esi, dword ptr [r15 + r10]
    *(bytes<0>*)<sym> = t416;

    // 0x18133981a: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x87;
    *(uint8_t*)0x7fff001fed66 = 0x5f;
    *(uint8_t*)0x7fff001fed65 = 0xd3;
    *(uint8_t*)0x7fff001fed64 = 0x96;
    *(uint8_t*)0x7fff001fed63 = 0xc3;
    *(uint8_t*)0x7fff001fed62 = 0x9a;
    *(uint8_t*)0x7fff001fed61 = 0x10;
    *(uint64_t*)0x7fff001fed60 = v2800;

    // 0x181339827: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xf3;
    *(uint8_t*)0x7fff001fed5e = 0xf6;
    *(uint8_t*)0x7fff001fed5d = 0x94;
    *(uint8_t*)0x7fff001fed5c = 0x4d;
    *(uint8_t*)0x7fff001fed5b = 0x29;
    *(uint8_t*)0x7fff001fed5a = 0x26;
    *(uint8_t*)0x7fff001fed59 = 0x8e;
    *(uint64_t*)0x7fff001fed58 = v3273;

    // 0x18133982e: mov dword ptr [rbp - 0x3c], esi
    *(uint8_t*)0x7fff001fedf7 = t413;
    *(uint8_t*)0x7fff001fedf6 = t414;
    *(uint8_t*)0x7fff001fedf5 = t415;
    *(uint8_t*)0x7fff001fedf4 = t421;
    *(uint32_t*)0x7fff001fedf4 = v3227;

    // 0x181339834: neg r8d
    *(bytes<0>*)<sym> = t422;

    // 0x18133983d: and r8d, r9d
    *(bytes<0>*)<sym> = t423;

    // 0x181339840: mov dword ptr [rbp - 0x40], r8d
    *(uint8_t*)0x7fff001fedf3 = t424;
    *(uint8_t*)0x7fff001fedf2 = t425;
    *(uint8_t*)0x7fff001fedf1 = t426;
    *(uint8_t*)0x7fff001fedf0 = t427;
    *(uint32_t*)0x7fff001fedf0 = v3314;

    // 0x18133984a: mov dword ptr [rbp - 0x44], r10d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x181339855: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t409;
    *(uint8_t*)0x7fff001fedbe = t410;
    *(uint8_t*)0x7fff001fedbd = t411;
    *(uint8_t*)0x7fff001fedbc = t412;
    *(uint8_t*)0x7fff001fedbb = t413;
    *(uint8_t*)0x7fff001fedba = t414;
    *(uint8_t*)0x7fff001fedb9 = t415;
    *(uint64_t*)0x7fff001fedb8 = v3093;

    // 0x181339874: cmp r8, rsi
    *(bytes<0>*)<sym> = t428;

    // 0x181339877: adc r9d, 0
    *(bytes<0>*)<sym> = t429;

    // 0x1813398b7: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x5787d3d23b7ba83;

    // 0x1813398ba: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1813398ca: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x5787d3d23b7ba84;

    // 0x1813398d0: mov word ptr [rdi + r11], r10w
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint16_t*)0x7fff001fed08 = 0x0;

    // 0x181339912: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xe401edfe020b9fe3;

    // 0x181339915: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x181339925: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xe401edfe020b9fe4;

    // 0x18133993b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x99;
    *(uint8_t*)0x7fff001fed76 = 0x4c;
    *(uint8_t*)0x7fff001fed75 = 0x95;
    *(uint8_t*)0x7fff001fed74 = 0xf2;
    *(uint8_t*)0x7fff001fed73 = 0x76;
    *(uint8_t*)0x7fff001fed72 = 0x12;
    *(uint8_t*)0x7fff001fed71 = 0x35;
    *(uint64_t*)0x7fff001fed70 = v3609;

    // 0x181339972: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3671;

    // 0x1813399dd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3562;

    // 0x181339a01: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3605;

    // 0x181339ac1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t430;
    *(uint8_t*)0x7fff001fee06 = t431;
    *(uint8_t*)0x7fff001fee05 = t432;
    *(uint8_t*)0x7fff001fee04 = t433;
    *(uint8_t*)0x7fff001fee03 = t434;
    *(uint8_t*)0x7fff001fee02 = t435;
    *(uint8_t*)0x7fff001fee01 = t436;
    *(uint64_t*)0x7fff001fee00 = v4067;

    // 0x181339b76: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4137;

    // 0x181339bec: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8a3f241d5fc919c3;

    // 0x181339bfd: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4438;

    // 0x181339c92: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t437;
    *(uint8_t*)0x7fff001fed9e = t438;
    *(uint8_t*)0x7fff001fed9d = t439;
    *(uint8_t*)0x7fff001fed9c = t440;
    *(uint8_t*)0x7fff001fed9b = t441;
    *(uint8_t*)0x7fff001fed9a = t442;
    *(uint8_t*)0x7fff001fed99 = t443;
    *(uint64_t*)0x7fff001fed98 = v4611;

    // 0x181339cb3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t444;
    *(uint8_t*)0x7fff001fed96 = t445;
    *(uint8_t*)0x7fff001fed95 = t446;
    *(uint8_t*)0x7fff001fed94 = t447;
    *(uint8_t*)0x7fff001fed93 = t448;
    *(uint8_t*)0x7fff001fed92 = t449;
    *(uint8_t*)0x7fff001fed91 = t450;
    *(uint64_t*)0x7fff001fed90 = v4649;

    // 0x181339cf9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t451;
    *(uint8_t*)0x7fff001feda6 = t452;
    *(uint8_t*)0x7fff001feda5 = t453;
    *(uint8_t*)0x7fff001feda4 = t454;
    *(uint8_t*)0x7fff001feda3 = t455;
    *(uint8_t*)0x7fff001feda2 = t456;
    *(uint8_t*)0x7fff001feda1 = t457;
    *(uint64_t*)0x7fff001feda0 = v4729;

    // 0x181339d0c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4757;

    // 0x181339d61: mov qword ptr [rcx + r8], r14
    *(uint8_t*)0x7fff001ff027 = t458;
    *(uint8_t*)0x7fff001ff026 = t459;
    *(uint8_t*)0x7fff001ff025 = t460;
    *(uint8_t*)0x7fff001ff024 = t461;
    *(uint8_t*)0x7fff001ff023 = t462;
    *(uint8_t*)0x7fff001ff022 = t463;
    *(uint8_t*)0x7fff001ff021 = t464;
    *(uint64_t*)0x7fff001ff020 = v4024;

    // 0x181339d65: and r11d, edx
    *(bytes<0>*)<sym> = t465;

    // 0x181339d68: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t466;
    *(uint8_t*)0x7fff001fedfe = t467;
    *(uint8_t*)0x7fff001fedfd = t468;
    *(uint8_t*)0x7fff001fedfc = t469;
    *(uint8_t*)0x7fff001fedfb = t470;
    *(uint8_t*)0x7fff001fedfa = t471;
    *(uint8_t*)0x7fff001fedf9 = t472;
    *(uint64_t*)0x7fff001fedf8 = v4870;

    // 0x181339d76: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t473;
    *(uint8_t*)0x7fff001fed8e = t474;
    *(uint8_t*)0x7fff001fed8d = t475;
    *(uint8_t*)0x7fff001fed8c = t476;
    *(uint8_t*)0x7fff001fed8b = t477;
    *(uint8_t*)0x7fff001fed8a = t478;
    *(uint8_t*)0x7fff001fed89 = t479;
    *(uint64_t*)0x7fff001fed88 = v4899;

    // 0x181339e63: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5169;

    // 0x181339eb0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa6879cd1791e11d2;

    // 0x181339ee8: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5323;

    // 0x181339ffa: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x8a;
    *(uint8_t*)0x7fff001fedae = 0x84;
    *(uint8_t*)0x7fff001fedad = 0x1c;
    *(uint8_t*)0x7fff001fedac = 0x7b;
    *(uint8_t*)0x7fff001fedab = 0x7;
    *(uint8_t*)0x7fff001fedaa = 0xe;
    *(uint8_t*)0x7fff001feda9 = 0x32;
    *(uint64_t*)0x7fff001feda8 = v5148;

    // 0x18133a01c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5694;

    // 0x18133a072: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t480;
    *(uint8_t*)0x7fff001fee0e = t481;
    *(uint8_t*)0x7fff001fee0d = t482;
    *(uint8_t*)0x7fff001fee0c = t483;
    *(uint8_t*)0x7fff001fee0b = t484;
    *(uint8_t*)0x7fff001fee0a = t485;
    *(uint8_t*)0x7fff001fee09 = t486;
    *(uint64_t*)0x7fff001fee08 = v5791;

    // 0x18133a0ad: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t487;
    *(uint8_t*)0x7fff001fee06 = t488;
    *(uint8_t*)0x7fff001fee05 = t489;
    *(uint8_t*)0x7fff001fee04 = t490;
    *(uint8_t*)0x7fff001fee03 = t491;
    *(uint8_t*)0x7fff001fee02 = t492;
    *(uint8_t*)0x7fff001fee01 = t493;
    *(uint64_t*)0x7fff001fee00 = v5881;

    // 0x18133a0f6: movzx edi, dil
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x18133a12d: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t496;
    *(uint8_t*)0x7fff001fee46 = t497;
    *(uint8_t*)0x7fff001fee45 = t498;
    *(uint8_t*)0x7fff001fee44 = t499;
    *(uint8_t*)0x7fff001fee43 = t500;
    *(uint8_t*)0x7fff001fee42 = t501;
    *(uint8_t*)0x7fff001fee41 = t502;
    *(uint64_t*)0x7fff001fee40 = v5889;

    // 0x18133a131: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t503;
    *(uint8_t*)0x7fff001fee4e = t504;
    *(uint8_t*)0x7fff001fee4d = t505;
    *(uint8_t*)0x7fff001fee4c = t506;
    *(uint8_t*)0x7fff001fee4b = t507;
    *(uint8_t*)0x7fff001fee4a = t508;
    *(uint8_t*)0x7fff001fee49 = t509;
    *(uint64_t*)0x7fff001fee48 = v6037;

    // 0x18133a19e: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t510;
    *(uint8_t*)0x7fff001fee7e = t511;
    *(uint8_t*)0x7fff001fee7d = t512;
    *(uint8_t*)0x7fff001fee7c = t513;
    *(uint8_t*)0x7fff001fee7b = t514;
    *(uint8_t*)0x7fff001fee7a = t515;
    *(uint8_t*)0x7fff001fee79 = t516;
    *(uint64_t*)0x7fff001fee78 = v6223;

    // 0x18133a1ae: and edx, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x18133a1b5: and esi, edx
    *(bytes<0>*)<sym> = t518;

    // 0x18133a1c5: and esi, 1
    *(bytes<0>*)<sym> = t519;

    // 0x18133a202: cmp rdx, 0x20
    *(bytes<0>*)<sym> = t520;

    // 0x18133a206: adc r13d, 0
    *(bytes<0>*)<sym> = t521;

    // 0x18133a20a: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t522;
    *(uint8_t*)0x7fff001feebe = t523;
    *(uint8_t*)0x7fff001feebd = t524;
    *(uint8_t*)0x7fff001feebc = t525;
    *(uint8_t*)0x7fff001feebb = t526;
    *(uint8_t*)0x7fff001feeba = t527;
    *(uint8_t*)0x7fff001feeb9 = t528;
    *(uint64_t*)0x7fff001feeb8 = v6327;

    // 0x18133a290: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t529;
    *(uint8_t*)0x7fff001feec6 = t530;
    *(uint8_t*)0x7fff001feec5 = t531;
    *(uint8_t*)0x7fff001feec4 = t532;
    *(uint8_t*)0x7fff001feec3 = t533;
    *(uint8_t*)0x7fff001feec2 = t534;
    *(uint8_t*)0x7fff001feec1 = t535;
    *(uint64_t*)0x7fff001feec0 = v6561;

    // 0x18133a2fd: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t536;
    *(uint8_t*)0x7fff001fee16 = t537;
    *(uint8_t*)0x7fff001fee15 = t538;
    *(uint8_t*)0x7fff001fee14 = t539;
    *(uint8_t*)0x7fff001fee13 = t540;
    *(uint8_t*)0x7fff001fee12 = t541;
    *(uint8_t*)0x7fff001fee11 = t542;
    *(uint64_t*)0x7fff001fee10 = v6707;

    // 0x18133a350: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x400;

    // 0x18133a359: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18133a35e: mov qword ptr [r12 + 0xa0], r15
    *(uint8_t*)0x7fff001feee7 = t543;
    *(uint8_t*)0x7fff001feee6 = t544;
    *(uint8_t*)0x7fff001feee5 = t545;
    *(uint8_t*)0x7fff001feee4 = t546;
    *(uint8_t*)0x7fff001feee3 = t547;
    *(uint8_t*)0x7fff001feee2 = t548;
    *(uint8_t*)0x7fff001feee1 = t549;
    *(uint64_t*)0x7fff001feee0 = v6672;

    // 0x18133a3f6: shr edx, 0x15
    *(bytes<0>*)<sym> = t550;

    // 0x18133a3fc: shr ecx, 0x15
    *(bytes<0>*)<sym> = t551;

    // 0x18133a402: cmp ebx, 1
    *(bytes<0>*)<sym> = t552;

    // 0x18133a415: cmp edi, ebx
    *(bytes<0>*)<sym> = t553;

    // 0x18133a41f: mov qword ptr [r12 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t554;
    *(uint8_t*)0x7fff001fef06 = t555;
    *(uint8_t*)0x7fff001fef05 = t556;
    *(uint8_t*)0x7fff001fef04 = t557;
    *(uint8_t*)0x7fff001fef03 = t558;
    *(uint8_t*)0x7fff001fef02 = t559;
    *(uint8_t*)0x7fff001fef01 = t560;
    *(uint64_t*)0x7fff001fef00 = v7124;

    // 0x18133a427: sub edx, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x18133a429: shl edx, 0x15
    *(bytes<0>*)<sym> = t562;

    // 0x18133a431: shr edx, cl
    *(bytes<0>*)<sym> = t563;

    // 0x18133a433: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t564;
    *(uint8_t*)0x7fff001fef0e = t565;
    *(uint8_t*)0x7fff001fef0d = t566;
    *(uint8_t*)0x7fff001fef0c = t567;
    *(uint8_t*)0x7fff001fef0b = t568;
    *(uint8_t*)0x7fff001fef0a = t569;
    *(uint8_t*)0x7fff001fef09 = t570;
    *(uint64_t*)0x7fff001fef08 = v7019;

    // 0x18133a43b: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t571;
    *(uint8_t*)0x7fff001fef36 = t572;
    *(uint8_t*)0x7fff001fef35 = t573;
    *(uint8_t*)0x7fff001fef34 = t574;
    *(uint8_t*)0x7fff001fef33 = t575;
    *(uint8_t*)0x7fff001fef32 = t576;
    *(uint8_t*)0x7fff001fef31 = t577;
    *(uint64_t*)0x7fff001fef30 = v7034;

    // 0x18133a454: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t578;
    *(uint8_t*)0x7fff001fefb6 = t579;
    *(uint8_t*)0x7fff001fefb5 = t580;
    *(uint8_t*)0x7fff001fefb4 = t581;
    *(uint8_t*)0x7fff001fefb3 = t582;
    *(uint8_t*)0x7fff001fefb2 = t583;
    *(uint8_t*)0x7fff001fefb1 = t584;
    *(uint64_t*)0x7fff001fefb0 = v7207;

    // 0x18133a4a3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t585;
    *(uint8_t*)0x7fff001fefde = t586;
    *(uint8_t*)0x7fff001fefdd = t587;
    *(uint8_t*)0x7fff001fefdc = t588;
    *(uint8_t*)0x7fff001fefdb = t589;
    *(uint8_t*)0x7fff001fefda = t590;
    *(uint8_t*)0x7fff001fefd9 = t591;
    *(uint64_t*)0x7fff001fefd8 = v7288;

    // 0x18133a4bf: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t592;
    *(uint8_t*)0x7fff001fefe6 = t593;
    *(uint8_t*)0x7fff001fefe5 = t594;
    *(uint8_t*)0x7fff001fefe4 = t595;
    *(uint8_t*)0x7fff001fefe3 = t596;
    *(uint8_t*)0x7fff001fefe2 = t597;
    *(uint8_t*)0x7fff001fefe1 = t598;
    *(uint64_t*)0x7fff001fefe0 = v7317;

    // 0x180390b04: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xb;
    *(uint64_t*)0x7fff001fee38 = 0x180390b09;

    // 0x180390b11: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xb;
    *(uint64_t*)0x7fff001feff8 = 0x180390b16;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t599;
    *(uint8_t*)0x7fff001feff6 = t600;
    *(uint8_t*)0x7fff001feff5 = t601;
    *(uint8_t*)0x7fff001feff4 = t602;
    *(uint8_t*)0x7fff001feff3 = t603;
    *(uint8_t*)0x7fff001feff2 = t604;
    *(uint8_t*)0x7fff001feff1 = t605;
    *(uint64_t*)0x7fff001feff0 = v7594;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t606;
    *(uint8_t*)0x7fff001fefee = t607;
    *(uint8_t*)0x7fff001fefed = t608;
    *(uint8_t*)0x7fff001fefec = t609;
    *(uint8_t*)0x7fff001fefeb = t610;
    *(uint8_t*)0x7fff001fefea = t611;
    *(uint8_t*)0x7fff001fefe9 = t612;
    *(uint64_t*)0x7fff001fefe8 = v7598;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t613;
    *(uint8_t*)0x7fff001fefe6 = t614;
    *(uint8_t*)0x7fff001fefe5 = t615;
    *(uint8_t*)0x7fff001fefe4 = t616;
    *(uint8_t*)0x7fff001fefe3 = t617;
    *(uint8_t*)0x7fff001fefe2 = t618;
    *(uint8_t*)0x7fff001fefe1 = t619;
    *(uint64_t*)0x7fff001fefe0 = v7618;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7608;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t620;
    *(uint8_t*)0x7fff001fefd6 = t621;
    *(uint8_t*)0x7fff001fefd5 = t622;
    *(uint8_t*)0x7fff001fefd4 = t623;
    *(uint8_t*)0x7fff001fefd3 = t624;
    *(uint8_t*)0x7fff001fefd2 = t625;
    *(uint8_t*)0x7fff001fefd1 = t626;
    *(uint64_t*)0x7fff001fefd0 = v7614;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t627;
    *(uint8_t*)0x7fff001fefce = t628;
    *(uint8_t*)0x7fff001fefcd = t629;
    *(uint8_t*)0x7fff001fefcc = t630;
    *(uint8_t*)0x7fff001fefcb = t631;
    *(uint8_t*)0x7fff001fefca = t632;
    *(uint8_t*)0x7fff001fefc9 = t633;
    *(uint64_t*)0x7fff001fefc8 = v7572;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t634;
    *(uint8_t*)0x7fff001fefc6 = t635;
    *(uint8_t*)0x7fff001fefc5 = t636;
    *(uint8_t*)0x7fff001fefc4 = t637;
    *(uint8_t*)0x7fff001fefc3 = t638;
    *(uint8_t*)0x7fff001fefc2 = t639;
    *(uint8_t*)0x7fff001fefc1 = t640;
    *(uint64_t*)0x7fff001fefc0 = v7628;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t641;
    *(uint8_t*)0x7fff001fefbe = t642;
    *(uint8_t*)0x7fff001fefbd = t643;
    *(uint8_t*)0x7fff001fefbc = t644;
    *(uint8_t*)0x7fff001fefbb = t645;
    *(uint8_t*)0x7fff001fefba = t646;
    *(uint8_t*)0x7fff001fefb9 = t647;
    *(uint64_t*)0x7fff001fefb8 = v7606;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7760;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7760;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t648;
    *(uint8_t*)0x7fff001fefb6 = t649;
    *(uint8_t*)0x7fff001fefb5 = t650;
    *(uint8_t*)0x7fff001fefb4 = t651;
    *(uint8_t*)0x7fff001fefb3 = t652;
    *(uint8_t*)0x7fff001fefb2 = t653;
    *(uint8_t*)0x7fff001fefb1 = t654;
    *(uint64_t*)0x7fff001fefb0 = v7754;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7859;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t655;
    *(uint8_t*)0x7fff001fef86 = t656;
    *(uint8_t*)0x7fff001fef85 = t657;
    *(uint8_t*)0x7fff001fef84 = t658;
    *(uint8_t*)0x7fff001fef83 = t659;
    *(uint8_t*)0x7fff001fef82 = t660;
    *(uint8_t*)0x7fff001fef81 = t661;
    *(uint64_t*)0x7fff001fef80 = v7756;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t662;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t663;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t664;
    *(uint8_t*)0x7fff001fefae = t665;
    *(uint8_t*)0x7fff001fefad = t666;
    *(uint8_t*)0x7fff001fefac = t667;
    *(uint8_t*)0x7fff001fefab = t668;
    *(uint8_t*)0x7fff001fefaa = t669;
    *(uint8_t*)0x7fff001fefa9 = t670;
    *(uint64_t*)0x7fff001fefa8 = v7878;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t671;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t672;
    *(uint8_t*)0x7fff001fefa6 = t673;
    *(uint8_t*)0x7fff001fefa5 = t674;
    *(uint8_t*)0x7fff001fefa4 = t675;
    *(uint8_t*)0x7fff001fefa3 = t676;
    *(uint8_t*)0x7fff001fefa2 = t677;
    *(uint8_t*)0x7fff001fefa1 = t678;
    *(uint64_t*)0x7fff001fefa0 = v7600;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;
```
