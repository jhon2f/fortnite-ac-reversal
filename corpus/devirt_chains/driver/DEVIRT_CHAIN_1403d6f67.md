# Devirtualized pseudocode — chain driver_1403d6f67

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d6f67` |
| seed | `0xde5700ad9efa8ed3` |
| insns_emulated | `2024` |
| expected_insns | `1963` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140393a10` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1783 |
| raw mem_writes | 2093 |
| stmts after lifting | 3876 |
| constant-only writes before fold | 2391 |
| constant-only writes after fold  | 2391 |
| byte-stores coalesced | 220 |
| stmts killed by DCE | 1744 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4901 ^ v4897)
    t2 = (v4903 * v4897)
    t3 = (v4914 >> 0x3c)
    t4 = (v4923 >> 0x20)
    t5 = (v4925 >> (zext<64>(extract<7:0>(v4916)) & 0x3f))
    t6 = (v4941 ^ v4939)
    t7 = (v4945 * v4939)
    t8 = (v4956 >> 0x3c)
    t9 = (v4965 >> 0x20)
   t10 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
   t11 = (v4932 ^ v4910)
   t12 = (v4981 * v4897)
   t13 = (v4974 ^ v4952)
   t14 = (v4992 * v4939)
   t15 = (v4988 ^ v4999)
   t16 = (v5010 ^ v5003)
   t17 = (v5021 ^ v5019)
   t18 = (v5023 * v5019)
   t19 = (v5034 >> 0x3c)
   t20 = (v5043 >> 0x20)
   t21 = (v5045 >> (zext<64>(extract<7:0>(v5036)) & 0x3f))
   t22 = (v5052 ^ v5030)
   t23 = (v5059 * v5019)
   t24 = (v5066 ^ v4999)
   t25 = (v5077 ^ v5070)
   t26 = (v5079 | v5012)
   t27 = concat(0x0, ((v5129 == 1) ? 0x1 : 0x0))
   t28 = (v5135 ^ v5133)
   t29 = (v5137 * v5133)
   t30 = (v5148 >> 0x3c)
   t31 = (v5157 >> 0x20)
   t32 = (v5159 >> (zext<64>(extract<7:0>(v5150)) & 0x3f))
   t33 = (v5166 ^ v5144)
   t34 = (v5173 * v5133)
   t35 = (v5180 ^ v4999)
   t36 = concat(0x0, ((v5206 == 1) ? 0x1 : 0x0))
   t37 = (v5236 ^ v5234)
   t38 = (v5238 * v5234)
   t39 = (v5249 >> 0x3c)
   t40 = (v5258 >> 0x20)
   t41 = (v5260 >> (zext<64>(extract<7:0>(v5251)) & 0x3f))
   t42 = (v5267 ^ v5245)
   t43 = (v5274 * v5234)
   t44 = (v5281 ^ v4999)
   t45 = (v5302 + v5294)
   t46 = (v5340 ^ v5336)
   t47 = (v5342 * v5336)
   t48 = (v5353 >> 0x3c)
   t49 = (v5362 >> 0x20)
   t50 = (v5364 >> (zext<64>(extract<7:0>(v5355)) & 0x3f))
   t51 = (v5380 ^ v5378)
   t52 = (v5384 * v5378)
   t53 = (v5395 >> 0x3c)
   t54 = (v5404 >> 0x20)
   t55 = (v5406 >> (zext<64>(extract<7:0>(v5397)) & 0x3f))
   t56 = (v5371 ^ v5349)
   t57 = (v5420 * v5336)
   t58 = (v5413 ^ v5391)
   t59 = (v5431 * v5378)
   t60 = (v5438 ^ v5427)
   t61 = (v5449 ^ v5442)
   t62 = (v5460 ^ v5458)
   t63 = (v5462 * v5458)
   t64 = (v5473 >> 0x3c)
   t65 = (v5482 >> 0x20)
   t66 = (v5484 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
   t67 = (v5491 ^ v5469)
   t68 = (v5498 * v5458)
   t69 = (v5505 ^ v5427)
   t70 = (v5516 ^ v5509)
   t71 = (v5527 ^ v5525)
   t72 = (v5529 * v5525)
   t73 = (v5540 >> 0x3c)
   t74 = (v5549 >> 0x20)
   t75 = (v5551 >> (zext<64>(extract<7:0>(v5542)) & 0x3f))
   t76 = (v5518 | v5451)
   t77 = (v5558 ^ v5536)
   t78 = (v5572 * v5525)
   t79 = (v5579 ^ v5427)
   t80 = (v5590 ^ v5583)
   t81 = (v5592 | v5565)
   t82 = concat(0x0, ((v5651 == 0) ? 0x1 : 0x0))
   t83 = (v5809 - v5811)
   t84 = (v5842 - v5844)
   t85 = (v5846 + v5835)
   t86 = (v5862 + v5854)
   t87 = (v5886 - v5893)
   t88 = (v5903 + v5895)
   t89 = (v5807 - v4336)
   t90 = (v6106 + v5285)
   t91 = (v6146 + v6138)
   t92 = (v6298 + v4336)
   t93 = (v6321 - v6323)
   t94 = (v8751 ^ v8747)
   t95 = (v8753 * v8747)
   t96 = (v8764 >> 0x3c)
   t97 = (v8773 >> 0x20)
   t98 = (v8775 >> (zext<64>(extract<7:0>(v8766)) & 0x3f))
   t99 = (v8791 ^ v8789)
  t100 = (v8795 * v8789)
  t101 = (v8806 >> 0x3c)
  t102 = (v8815 >> 0x20)
  t103 = (v8817 >> (zext<64>(extract<7:0>(v8808)) & 0x3f))
  t104 = (v8782 ^ v8760)
  t105 = (v8831 * v8747)
  t106 = (v8824 ^ v8802)
  t107 = (v8842 * v8789)
  t108 = (v8838 ^ v8849)
  t109 = (v8860 ^ v8853)
  t110 = (v8871 ^ v8869)
  t111 = (v8873 * v8869)
  t112 = (v8884 >> 0x3c)
  t113 = (v8893 >> 0x20)
  t114 = (v8895 >> (zext<64>(extract<7:0>(v8886)) & 0x3f))
  t115 = (v8902 ^ v8880)
  t116 = (v8909 * v8869)
  t117 = (v8916 ^ v8849)
  t118 = (v8927 ^ v8920)
  t119 = (v8929 | v8862)
  t120 = concat(0x0, ((v8979 == 1) ? 0x1 : 0x0))
  t121 = (v8985 ^ v8983)
  t122 = (v8987 * v8983)
  t123 = (v8998 >> 0x3c)
  t124 = (v9007 >> 0x20)
  t125 = (v9009 >> (zext<64>(extract<7:0>(v9000)) & 0x3f))
  t126 = (v9016 ^ v8994)
  t127 = (v9023 * v8983)
  t128 = (v9030 ^ v8849)
  t129 = concat(0x0, ((v9056 == 1) ? 0x1 : 0x0))
  t130 = (v9086 ^ v9084)
  t131 = (v9088 * v9084)
  t132 = (v9099 >> 0x3c)
  t133 = (v9108 >> 0x20)
  t134 = (v9110 >> (zext<64>(extract<7:0>(v9101)) & 0x3f))
  t135 = (v9117 ^ v9095)
  t136 = (v9124 * v9084)
  t137 = (v9131 ^ v8849)
  t138 = (v8739 + v9135)
  t139 = (v9152 + v9144)
  t140 = (v9190 ^ v9186)
  t141 = (v9192 * v9186)
  t142 = (v9203 >> 0x3c)
  t143 = (v9212 >> 0x20)
  t144 = (v9214 >> (zext<64>(extract<7:0>(v9205)) & 0x3f))
  t145 = (v9230 ^ v9228)
  t146 = (v9234 * v9228)
  t147 = (v9245 >> 0x3c)
  t148 = (v9254 >> 0x20)
  t149 = (v9256 >> (zext<64>(extract<7:0>(v9247)) & 0x3f))
  t150 = (v9221 ^ v9199)
  t151 = (v9270 * v9186)
  t152 = (v9263 ^ v9241)
  t153 = (v9281 * v9228)
  t154 = (v9288 ^ v9277)
  t155 = (v9299 ^ v9292)
  t156 = (v9310 ^ v9308)
  t157 = (v9312 * v9308)
  t158 = (v9323 >> 0x3c)
  t159 = (v9332 >> 0x20)
  t160 = (v9334 >> (zext<64>(extract<7:0>(v9325)) & 0x3f))
  t161 = (v9341 ^ v9319)
  t162 = (v9348 * v9308)
  t163 = (v9355 ^ v9277)
  t164 = (v9366 ^ v9359)
  t165 = (v9377 ^ v9375)
  t166 = (v9379 * v9375)
  t167 = (v9390 >> 0x3c)
  t168 = (v9399 >> 0x20)
  t169 = (v9401 >> (zext<64>(extract<7:0>(v9392)) & 0x3f))
  t170 = (v9368 | v9301)
  t171 = (v9408 ^ v9386)
  t172 = (v9422 * v9375)
  t173 = (v9429 ^ v9277)
  t174 = (v9440 ^ v9433)
  t175 = (v9442 | v9415)
  t176 = concat(0x0, ((v9501 == 0) ? 0x1 : 0x0))
  t177 = (v9659 - v9661)
  t178 = (v9692 - v9694)
  t179 = (v9696 + v9685)
  t180 = (v9712 + v9704)
  t181 = (v9736 - v9743)
  t182 = (v9753 + v9745)
  t183 = (v9956 + v9135)
  t184 = (v9996 + v9988)
  t185 = (v10171 - v10173)
  t186 = zext<?>(v10555)
  t187 = zext<?>(v10616)
  t188 = zext<?>(v10707)
  t189 = zext<?>(v10768)
  t190 = zext<?>(v10799)
  t191 = zext<?>(v10830)
  t192 = zext<?>(v11011)
  t193 = zext<?>(v11102)
  t194 = zext<?>(v11163)
  t195 = zext<?>(v11254)
  t196 = (v11770 ^ v11768)
  t197 = (v11772 * v11768)
  t198 = (v11783 >> 0x3c)
  t199 = (v11792 >> 0x20)
  t200 = (v11794 >> (zext<64>(extract<7:0>(v11785)) & 0x3f))
  t201 = (v11801 ^ v11779)
  t202 = (v11826 * v11768)
  t203 = (v11839 ^ v11837)
  t204 = (v11841 * v11837)
  t205 = (v11852 >> 0x3c)
  t206 = (v11861 >> 0x20)
  t207 = (v11863 >> (zext<64>(extract<7:0>(v11854)) & 0x3f))
  t208 = (v11870 ^ v11848)
  t209 = (v11877 * v11837)
  t210 = (v11833 ^ v11884)
  t211 = (v11897 ^ v11895)
  t212 = (v11899 * v11895)
  t213 = (v11910 >> 0x3c)
  t214 = (v11919 >> 0x20)
  t215 = (v11921 >> (zext<64>(extract<7:0>(v11912)) & 0x3f))
  t216 = (v11935 + v11888)
  t217 = (v11928 ^ v11906)
  t218 = (v11945 * v11895)
  t219 = (v11952 ^ v11884)
  t220 = (v11965 ^ v11963)
  t221 = (v11967 * v11963)
  t222 = (v11978 >> 0x3c)
  t223 = (v11987 >> 0x20)
  t224 = (v11989 >> (zext<64>(extract<7:0>(v11980)) & 0x3f))
  t225 = (v12003 ^ v11956)
  t226 = (v11996 ^ v11974)
  t227 = (v12012 * v11963)
  t228 = (v12019 ^ v11884)
  t229 = (v12030 ^ v12023)
  t230 = (v12032 | v12005)
  t231 = concat(0x0, ((v12059 == 1) ? 0x1 : 0x0))
  t232 = (v11417 ^ v12078)
  t233 = (v12080 * v12078)
  t234 = (v12091 >> 0x3c)
  t235 = (v12100 >> 0x20)
  t236 = (v12102 >> (zext<64>(extract<7:0>(v12093)) & 0x3f))
  t237 = (v12109 ^ v12087)
  t238 = (v12127 * v12078)
  t239 = (v12134 ^ v11884)
  t240 = concat(0x0, ((v12160 == 1) ? 0x1 : 0x0))
  t241 = (v12168 ^ v12164)
  t242 = (v12170 * v12164)
  t243 = (v12181 >> 0x3c)
  t244 = (v12190 >> 0x20)
  t245 = (v12192 >> (zext<64>(extract<7:0>(v12183)) & 0x3f))
  t246 = zext<?>(v12206)
  t247 = (v12207 * v11937)
  t248 = (v12199 ^ v12177)
  t249 = (v12218 * v12164)
  t250 = (v12231 ^ v12229)
  t251 = (v12235 * v12229)
  t252 = (v12246 >> 0x3c)
  t253 = (v12255 >> 0x20)
  t254 = (v12257 >> (zext<64>(extract<7:0>(v12248)) & 0x3f))
  t255 = (v12264 ^ v12242)
  t256 = (v12271 * v12229)
  t257 = (v12278 ^ v12225)
  t258 = (v12291 ^ v12289)
  t259 = (v12293 * v12289)
  t260 = (v12304 >> 0x3c)
  t261 = (v12313 >> 0x20)
  t262 = (v12315 >> (zext<64>(extract<7:0>(v12306)) & 0x3f))
  t263 = (v12329 ^ v12282)
  t264 = (v12322 ^ v12300)
  t265 = (v12338 * v12289)
  t266 = (v12345 ^ v12225)
  t267 = (v12356 ^ v12349)
  t268 = (v12376 - v12214)
  t269 = (v12378 + 0x8c339)
  t270 = (v12358 | v12331)
  t271 = concat(0x0, ((v12405 == 1) ? 0x1 : 0x0))
  t272 = (v12411 ^ v12409)
  t273 = (v12413 * v12409)
  t274 = (v12424 >> 0x3c)
  t275 = (v12433 >> 0x20)
  t276 = (v12435 >> (zext<64>(extract<7:0>(v12426)) & 0x3f))
  t277 = (v12442 ^ v12420)
  t278 = (v12456 * v12409)
  t279 = (v12463 ^ v12225)
  t280 = concat(0x0, ((v12489 == 1) ? 0x1 : 0x0))
  t281 = (v12495 ^ v12493)
  t282 = (v12497 * v12493)
  t283 = (v12508 >> 0x3c)
  t284 = (v12517 >> 0x20)
  t285 = (v12519 >> (zext<64>(extract<7:0>(v12510)) & 0x3f))
  t286 = (v12526 ^ v12504)
  t287 = (v12542 * v12493)
  t288 = (v12549 ^ v12225)
  t289 = (v12564 + v12553)
  t290 = (v12553 - v12214)
  t291 = (v12596 + v12588)
  t292 = (v12214 + v12562)
  t293 = (v12622 + v12614)
  t294 = (v12646 - v12653)
  t295 = (v12663 + v12655)
  t296 = -(v12653)
  t297 = (v12821 + v12653)
  t298 = (v12897 + v12636)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2050)
  t307 = extract<55:48>(v2050)
  t308 = extract<47:40>(v2050)
  t309 = extract<39:32>(v2050)
  t310 = extract<31:24>(v2050)
  t311 = extract<23:16>(v2050)
  t312 = extract<15:8>(v2050)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2058)
  t321 = extract<55:48>(v2058)
  t322 = extract<47:40>(v2058)
  t323 = extract<39:32>(v2058)
  t324 = extract<31:24>(v2058)
  t325 = extract<23:16>(v2058)
  t326 = extract<15:8>(v2058)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v2403)
  t363 = extract<55:48>(v2403)
  t364 = extract<47:40>(v2403)
  t365 = extract<39:32>(v2403)
  t366 = extract<31:24>(v2403)
  t367 = extract<23:16>(v2403)
  t368 = extract<15:8>(v2403)
  t369 = extract<63:56>(v2059)
  t370 = extract<55:48>(v2059)
  t371 = extract<47:40>(v2059)
  t372 = extract<39:32>(v2059)
  t373 = extract<31:24>(v2059)
  t374 = extract<23:16>(v2059)
  t375 = extract<15:8>(v2059)
  t376 = extract<63:56>(v2049)
  t377 = extract<55:48>(v2049)
  t378 = extract<47:40>(v2049)
  t379 = extract<39:32>(v2049)
  t380 = extract<31:24>(v2049)
  t381 = extract<23:16>(v2049)
  t382 = extract<15:8>(v2049)
  t383 = extract<63:56>(v3299)
  t384 = extract<55:48>(v3299)
  t385 = extract<47:40>(v3299)
  t386 = extract<39:32>(v3299)
  t387 = extract<31:24>(v3299)
  t388 = extract<23:16>(v3299)
  t389 = extract<15:8>(v3299)
  t390 = extract<63:56>(v3312)
  t391 = extract<55:48>(v3312)
  t392 = extract<47:40>(v3312)
  t393 = extract<39:32>(v3312)
  t394 = extract<31:24>(v3312)
  t395 = extract<23:16>(v3312)
  t396 = extract<15:8>(v3312)
  t397 = extract<63:56>(v3325)
  t398 = extract<55:48>(v3325)
  t399 = extract<47:40>(v3325)
  t400 = extract<39:32>(v3325)
  t401 = extract<31:24>(v3325)
  t402 = extract<23:16>(v3325)
  t403 = extract<15:8>(v3325)
  t404 = extract<63:56>(v3351)
  t405 = extract<55:48>(v3351)
  t406 = extract<47:40>(v3351)
  t407 = extract<39:32>(v3351)
  t408 = extract<31:24>(v3351)
  t409 = extract<23:16>(v3351)
  t410 = extract<15:8>(v3351)
  t411 = extract<63:56>(v3364)
  t412 = extract<55:48>(v3364)
  t413 = extract<47:40>(v3364)
  t414 = extract<39:32>(v3364)
  t415 = extract<31:24>(v3364)
  t416 = extract<23:16>(v3364)
  t417 = extract<15:8>(v3364)
  t418 = extract<63:56>(v3377)
  t419 = extract<55:48>(v3377)
  t420 = extract<47:40>(v3377)
  t421 = extract<39:32>(v3377)
  t422 = extract<31:24>(v3377)
  t423 = extract<23:16>(v3377)
  t424 = extract<15:8>(v3377)
  t425 = (v5191 - v5198)
  t426 = extract<63:56>(v5984)
  t427 = extract<55:48>(v5984)
  t428 = extract<47:40>(v5984)
  t429 = extract<39:32>(v5984)
  t430 = extract<31:24>(v5984)
  t431 = extract<23:16>(v5984)
  t432 = extract<15:8>(v5984)
  t433 = extract<63:56>(v5825)
  t434 = extract<55:48>(v5825)
  t435 = extract<47:40>(v5825)
  t436 = extract<39:32>(v5825)
  t437 = extract<31:24>(v5825)
  t438 = extract<23:16>(v5825)
  t439 = extract<15:8>(v5825)
  t440 = extract<63:56>(v5876)
  t441 = extract<55:48>(v5876)
  t442 = extract<47:40>(v5876)
  t443 = extract<39:32>(v5876)
  t444 = extract<31:24>(v5876)
  t445 = extract<23:16>(v5876)
  t446 = extract<15:8>(v5876)
  t447 = extract<63:56>(v5917)
  t448 = extract<55:48>(v5917)
  t449 = extract<47:40>(v5917)
  t450 = extract<39:32>(v5917)
  t451 = extract<31:24>(v5917)
  t452 = extract<23:16>(v5917)
  t453 = extract<15:8>(v5917)
  t454 = extract<63:56>(v6302)
  t455 = extract<55:48>(v6302)
  t456 = extract<47:40>(v6302)
  t457 = extract<39:32>(v6302)
  t458 = extract<31:24>(v6302)
  t459 = extract<23:16>(v6302)
  t460 = extract<15:8>(v6302)
  t461 = extract<63:56>(v6337)
  t462 = extract<55:48>(v6337)
  t463 = extract<47:40>(v6337)
  t464 = extract<39:32>(v6337)
  t465 = extract<31:24>(v6337)
  t466 = extract<23:16>(v6337)
  t467 = extract<15:8>(v6337)
  t468 = extract<63:56>(v6615)
  t469 = extract<55:48>(v6615)
  t470 = extract<47:40>(v6615)
  t471 = extract<39:32>(v6615)
  t472 = extract<31:24>(v6615)
  t473 = extract<23:16>(v6615)
  t474 = extract<15:8>(v6615)
  t475 = extract<63:56>(v7149)
  t476 = extract<55:48>(v7149)
  t477 = extract<47:40>(v7149)
  t478 = extract<39:32>(v7149)
  t479 = extract<31:24>(v7149)
  t480 = extract<23:16>(v7149)
  t481 = extract<15:8>(v7149)
  t482 = extract<63:56>(v7162)
  t483 = extract<55:48>(v7162)
  t484 = extract<47:40>(v7162)
  t485 = extract<39:32>(v7162)
  t486 = extract<31:24>(v7162)
  t487 = extract<23:16>(v7162)
  t488 = extract<15:8>(v7162)
  t489 = extract<63:56>(v7175)
  t490 = extract<55:48>(v7175)
  t491 = extract<47:40>(v7175)
  t492 = extract<39:32>(v7175)
  t493 = extract<31:24>(v7175)
  t494 = extract<23:16>(v7175)
  t495 = extract<15:8>(v7175)
  t496 = extract<63:56>(v7201)
  t497 = extract<55:48>(v7201)
  t498 = extract<47:40>(v7201)
  t499 = extract<39:32>(v7201)
  t500 = extract<31:24>(v7201)
  t501 = extract<23:16>(v7201)
  t502 = extract<15:8>(v7201)
  t503 = extract<63:56>(v7214)
  t504 = extract<55:48>(v7214)
  t505 = extract<47:40>(v7214)
  t506 = extract<39:32>(v7214)
  t507 = extract<31:24>(v7214)
  t508 = extract<23:16>(v7214)
  t509 = extract<15:8>(v7214)
  t510 = extract<63:56>(v7227)
  t511 = extract<55:48>(v7227)
  t512 = extract<47:40>(v7227)
  t513 = extract<39:32>(v7227)
  t514 = extract<31:24>(v7227)
  t515 = extract<23:16>(v7227)
  t516 = extract<15:8>(v7227)
  t517 = (v9041 - v9048)
  t518 = extract<63:56>(v9834)
  t519 = extract<55:48>(v9834)
  t520 = extract<47:40>(v9834)
  t521 = extract<39:32>(v9834)
  t522 = extract<31:24>(v9834)
  t523 = extract<23:16>(v9834)
  t524 = extract<15:8>(v9834)
  t525 = extract<63:56>(v9675)
  t526 = extract<55:48>(v9675)
  t527 = extract<47:40>(v9675)
  t528 = extract<39:32>(v9675)
  t529 = extract<31:24>(v9675)
  t530 = extract<23:16>(v9675)
  t531 = extract<15:8>(v9675)
  t532 = extract<63:56>(v9726)
  t533 = extract<55:48>(v9726)
  t534 = extract<47:40>(v9726)
  t535 = extract<39:32>(v9726)
  t536 = extract<31:24>(v9726)
  t537 = extract<23:16>(v9726)
  t538 = extract<15:8>(v9726)
  t539 = extract<63:56>(v9767)
  t540 = extract<55:48>(v9767)
  t541 = extract<47:40>(v9767)
  t542 = extract<39:32>(v9767)
  t543 = extract<31:24>(v9767)
  t544 = extract<23:16>(v9767)
  t545 = extract<15:8>(v9767)
  t546 = extract<63:56>(v10187)
  t547 = extract<55:48>(v10187)
  t548 = extract<47:40>(v10187)
  t549 = extract<39:32>(v10187)
  t550 = extract<31:24>(v10187)
  t551 = extract<23:16>(v10187)
  t552 = extract<15:8>(v10187)
  t553 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v10196, v10197, v10198, v10199, v10200, v10201, v10202, v10203)
  t554 = concat(v10161, v10162, v10163, v10164, v10165, v10166, v10167, v10168, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t555 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t556 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t557 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v9914, v9915, v9916, v9917, v9918, v9919, v9920, v9921)
  t558 = concat(v9903, v9904, v9905, v9906, v9907, v9908, v9909, v9910, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t559 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t560 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t561 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v9892, v9893, v9894, v9895, v9896, v9897, v9898, v9899)
  t562 = concat(v9881, v9882, v9883, v9884, v9885, v9886, v9887, v9888, v9870, v9871, v9872, v9873, v9874, v9875, v9876, v9877)
  t563 = extract<63:56>(v10465)
  t564 = extract<55:48>(v10465)
  t565 = extract<47:40>(v10465)
  t566 = extract<39:32>(v10465)
  t567 = extract<31:24>(v10465)
  t568 = extract<23:16>(v10465)
  t569 = extract<15:8>(v10465)
  t570 = extract<63:56>(v11404)
  t571 = extract<55:48>(v11404)
  t572 = extract<47:40>(v11404)
  t573 = extract<39:32>(v11404)
  t574 = extract<31:24>(v11404)
  t575 = extract<23:16>(v11404)
  t576 = extract<15:8>(v11404)
  t577 = extract<63:56>(v11527)
  t578 = extract<55:48>(v11527)
  t579 = extract<47:40>(v11527)
  t580 = extract<39:32>(v11527)
  t581 = extract<31:24>(v11527)
  t582 = extract<23:16>(v11527)
  t583 = extract<15:8>(v11527)
  t584 = extract<63:56>(v11417)
  t585 = extract<55:48>(v11417)
  t586 = extract<47:40>(v11417)
  t587 = extract<39:32>(v11417)
  t588 = extract<31:24>(v11417)
  t589 = extract<23:16>(v11417)
  t590 = extract<15:8>(v11417)
  t591 = (v12138 - v12145)
  t592 = (extract<31:0>(v12162) & extract<31:0>(v12076))
  t593 = (v12467 - v12474)
  t594 = extract<63:56>(v12636)
  t595 = extract<55:48>(v12636)
  t596 = extract<47:40>(v12636)
  t597 = extract<39:32>(v12636)
  t598 = extract<31:24>(v12636)
  t599 = extract<23:16>(v12636)
  t600 = extract<15:8>(v12636)
  t601 = extract<63:56>(v12697)
  t602 = extract<55:48>(v12697)
  t603 = extract<47:40>(v12697)
  t604 = extract<39:32>(v12697)
  t605 = extract<31:24>(v12697)
  t606 = extract<23:16>(v12697)
  t607 = extract<15:8>(v12697)
  t608 = extract<63:56>(v12825)
  t609 = extract<55:48>(v12825)
  t610 = extract<47:40>(v12825)
  t611 = extract<39:32>(v12825)
  t612 = extract<31:24>(v12825)
  t613 = extract<23:16>(v12825)
  t614 = extract<15:8>(v12825)
  t615 = extract<63:56>(v12572)
  t616 = extract<55:48>(v12572)
  t617 = extract<47:40>(v12572)
  t618 = extract<39:32>(v12572)
  t619 = extract<31:24>(v12572)
  t620 = extract<23:16>(v12572)
  t621 = extract<15:8>(v12572)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417f5c56: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14103fa7d: mov rbp, rsp
    rbp = v2770;

    // 0x14103fa87: mov rdi, r12
    rdi = v2673;

    // 0x14103fa8a: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14103fa96: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14103faa2: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14103faf1: mov rsi, rcx
    rsi = v2889;

    // 0x14103faf4: mov rbx, rcx
    rbx = v2889;

    // 0x14103faf7: xor rsi, rdx
    rsi = v2891;

    // 0x14103fafe: mov rcx, rsi
    rcx = v2904;

    // 0x14103fb05: mov r10, rsi
    r10 = v2904;

    // 0x14103fb1c: mov rsi, rbx
    rsi = v2895;

    // 0x14103fb1f: mov r14, rbx
    r14 = v2895;

    // 0x14103fb22: xor rsi, r11
    rsi = v2940;

    // 0x14103fb29: mov rcx, rsi
    rcx = v2953;

    // 0x14103fb30: mov rax, rsi
    rax = v2953;

    // 0x14103fb72: mov r11, r14
    r11 = v2944;

    // 0x14103fb75: mov rdx, r14
    rdx = v2944;

    // 0x14103fb7f: xor r11, r10
    r11 = v3035;

    // 0x14103fb86: mov rcx, r11
    rcx = v3059;

    // 0x14103fb8d: mov r14, r11
    r14 = v3059;

    // 0x14103fbcf: xor rdx, r10
    rdx = v3147;

    // 0x14103fbd6: mov rcx, rdx
    rcx = v3156;

    // 0x14103fbdd: mov rbx, rdx
    rbx = v3156;

    // 0x14103fc25: imul r9, rcx
    r9 = v2881;

    // 0x14103fc2c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2839;

    // 0x14103fc3b: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x14103fc42: mov rax, qword ptr [rdi + 8]
    rax = v2048;

    // 0x14103fc4d: mov rax, qword ptr [rdi + 0x30]
    rax = v2050;

    // 0x14103fc58: mov r11, qword ptr [rdi + 0x88]
    r11 = v2058;

    // 0x14103fc66: mov rbx, qword ptr [rdi + 0xc0]
    rbx = v2390;

    // 0x14103fc71: mov rax, qword ptr [rdi + 0xe8]
    rax = v2051;

    // 0x14103fc7c: mov rax, qword ptr [rdi + 0x158]
    rax = v2059;

    // 0x14103fc87: mov r11, qword ptr [rdi + 0x170]
    r11 = v2049;

    // 0x14103fcd0: imul r10, rcx
    r10 = v3420;

    // 0x14103fcd7: mov rdi, rdx
    rdi = v3269;

    // 0x14103fd06: imul r10, rcx
    r10 = v3506;

    // 0x14103fd32: imul r10, rcx
    r10 = v3560;

    // 0x14103fd5d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2794;

    // 0x14103fdc8: imul r8, rcx
    r8 = v3707;

    // 0x14103fddf: imul r11, rcx
    r11 = v3719;

    // 0x14103fdf2: mov rax, rdi
    rax = v3459;

    // 0x14103fdf9: add r9, r10
    r9 = v3778;

    // 0x14103fe3a: add r8, r10
    r8 = v3846;

    // 0x14103fe4a: mov r10, r12
    r10 = v3619;

    // 0x14103fe5d: imul r11, rcx
    r11 = v3887;

    // 0x14103fe84: imul r10, rcx
    r10 = v3934;

    // 0x14103fe9f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2807;

    // 0x14103fea3: mov r11, rsi
    r11 = v3975;

    // 0x14103fea6: xor r11, rax
    r11 = v3973;

    // 0x14103fead: mov rcx, r11
    rcx = v3986;

    // 0x14103feb4: mov r10, r11
    r10 = v3986;

    // 0x14103fec8: mov r14, rsi
    r14 = v3975;

    // 0x14103fecb: mov r13, rsi
    r13 = v3975;

    // 0x14103fece: xor r14, rbx
    r14 = v4015;

    // 0x14103fed5: mov rcx, r14
    rcx = v4028;

    // 0x14103fedc: mov rsi, r14
    rsi = v4028;

    // 0x14103ff0e: mov r11, r13
    r11 = v4019;

    // 0x14103ff11: xor r11, r10
    r11 = v4096;

    // 0x14103ff18: mov rcx, r11
    rcx = v4107;

    // 0x14103ff1f: mov rbx, r11
    rbx = v4107;

    // 0x14103ff4a: mov rbx, r13
    rbx = v4019;

    // 0x14103ff4d: xor rbx, r11
    rbx = v4163;

    // 0x14103ff54: mov rcx, rbx
    rcx = v4174;

    // 0x14103ff5b: mov r14, rbx
    r14 = v4174;

    // 0x14103ff8e: mov r11, r13
    r11 = v4019;

    // 0x14103ff91: xor r11, r10
    r11 = v4246;

    // 0x14103ff98: mov rcx, r11
    rcx = v4257;

    // 0x14103ff9f: mov r12, r11
    r12 = v4257;

    // 0x14103ffdb: mov r10, qword ptr [rcx + rdi]
    r10 = v3858;

    // 0x14103fff0: mov r8, r10
    r8 = v4336;

    // 0x14103fffa: mov rcx, r8
    rcx = v4358;

    // 0x141040001: mov rsi, r8
    rsi = v4358;

    // 0x141040020: mov r8, r10
    r8 = v4336;

    // 0x14104002a: mov rcx, r8
    rcx = v4413;

    // 0x141040031: mov rax, r8
    rax = v4413;

    // 0x141040052: mov rbx, rcx
    rbx = v4462;

    // 0x141040066: mov rdi, r10
    rdi = v4336;

    // 0x141040070: mov rcx, rdi
    rcx = v4493;

    // 0x141040077: mov r8, rdi
    r8 = v4493;

    // 0x14104007e: shr r8, cl
    r8 = v4508;

    // 0x141040098: mov r8, rcx
    r8 = v4542;

    // 0x1410400a5: mov r14, r15
    r14 = v2820;

    // 0x1410400bf: mov r15, r9
    r15 = v4387;

    // 0x1410400c2: sub rsi, r9
    rsi = v4595;

    // 0x1410400c5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3286;

    // 0x1410400c9: lea r11, [r9 + rcx]
    r11 = v4607;

    // 0x1410400df: mov rcx, rbx
    rcx = v4469;

    // 0x1410400f2: mov r8, r10
    r8 = v4336;

    // 0x141040100: mov rcx, r8
    rcx = v4678;

    // 0x141040107: mov r9, r8
    r9 = v4678;

    // 0x14104013c: mov r8, rdi
    r8 = v4758;

    // 0x14104014d: mov rdi, r10
    rdi = v4336;

    // 0x141040157: mov rcx, rdi
    rcx = v4789;

    // 0x14104015e: mov r9, rdi
    r9 = v4789;

    // 0x141040179: sub r15, rsi
    r15 = v4622;

    // 0x14104017c: lea rcx, [rsi + r11]
    rcx = v4609;

    // 0x14104018a: add rax, r15
    rax = v4857;

    // 0x141040194: add rcx, rax
    rcx = v4855;

    // 0x141040197: mov r13, rcx
    r13 = v4879;

    // 0x14104019a: sub r15, rax
    r15 = v4847;

    // 0x1410401a7: mov rax, qword ptr [rbp - 0x50]
    rax = v3351;

    // 0x1410401ab: mov rdi, rax
    rdi = v4899;

    // 0x1410401ae: xor rdi, rsi
    rdi = t1;

    // 0x1410401b1: imul rdi, rsi
    rdi = t2;

    // 0x1410401b5: mov rcx, rdi
    rcx = v4910;

    // 0x1410401b8: shr rcx, 0x3c
    rcx = t3;

    // 0x1410401bc: mov rdx, rdi
    rdx = v4910;

    // 0x1410401bf: shr rdx, 0x20
    rdx = t4;

    // 0x1410401c3: shr rdx, cl
    rdx = t5;

    // 0x1410401d0: mov r9, rax
    r9 = v4899;

    // 0x1410401d3: mov r10, rax
    r10 = v4899;

    // 0x1410401d6: xor r9, r8
    r9 = t6;

    // 0x1410401d9: imul r9, r8
    r9 = t7;

    // 0x1410401dd: mov rcx, r9
    rcx = v4952;

    // 0x1410401e0: shr rcx, 0x3c
    rcx = t8;

    // 0x1410401e4: mov rax, r9
    rax = v4952;

    // 0x1410401e7: shr rax, 0x20
    rax = t9;

    // 0x1410401eb: shr rax, cl
    rax = t10;

    // 0x1410401ee: xor rdx, rdi
    rdx = t11;

    // 0x1410401f1: imul rdx, rsi
    rdx = t12;

    // 0x1410401f5: xor rax, r9
    rax = t13;

    // 0x1410401f8: imul rax, r8
    rax = t14;

    // 0x1410401fc: xor rdx, rax
    rdx = t15;

    // 0x141040209: xor rsi, rdx
    rsi = t16;

    // 0x141040216: mov rdi, r10
    rdi = v4943;

    // 0x141040219: xor rdi, rdx
    rdi = t17;

    // 0x14104021c: imul rdi, rdx
    rdi = t18;

    // 0x141040220: mov rcx, rdi
    rcx = v5030;

    // 0x141040223: shr rcx, 0x3c
    rcx = t19;

    // 0x141040227: mov r8, rdi
    r8 = v5030;

    // 0x14104022a: shr r8, 0x20
    r8 = t20;

    // 0x14104022e: shr r8, cl
    r8 = t21;

    // 0x141040231: xor r8, rdi
    r8 = t22;

    // 0x141040234: imul r8, rdx
    r8 = t23;

    // 0x141040238: xor r8, rax
    r8 = t24;

    // 0x141040245: xor rcx, r8
    rcx = t25;

    // 0x14104025a: add r11, r15
    r11 = v5097;

    // 0x14104026b: or rcx, rsi
    rcx = t26;

    // 0x14104026e: sete dl
    rdx = t27;

    // 0x14104027b: mov rdi, r10
    rdi = v4943;

    // 0x14104027e: xor rdi, rsi
    rdi = t28;

    // 0x141040281: imul rdi, rsi
    rdi = t29;

    // 0x141040285: mov rcx, rdi
    rcx = v5144;

    // 0x141040288: shr rcx, 0x3c
    rcx = t30;

    // 0x14104028c: mov r8, rdi
    r8 = v5144;

    // 0x14104028f: shr r8, 0x20
    r8 = t31;

    // 0x141040293: shr r8, cl
    r8 = t32;

    // 0x141040296: xor r8, rdi
    r8 = t33;

    // 0x141040299: imul r8, rsi
    r8 = t34;

    // 0x14104029f: xor r8, rax
    r8 = t35;

    // 0x1410402b4: sete sil
    rsi = t36;

    // 0x1410402bd: mov r8, rsi
    r8 = v5214;

    // 0x1410402ce: mov rsi, r10
    rsi = v4943;

    // 0x1410402d1: xor rsi, rdx
    rsi = t37;

    // 0x1410402d4: imul rsi, rdx
    rsi = t38;

    // 0x1410402d8: mov rcx, rsi
    rcx = v5245;

    // 0x1410402db: shr rcx, 0x3c
    rcx = t39;

    // 0x1410402df: mov r14, rsi
    r14 = v5245;

    // 0x1410402e2: shr r14, 0x20
    r14 = t40;

    // 0x1410402e6: shr r14, cl
    r14 = t41;

    // 0x1410402e9: xor r14, rsi
    r14 = t42;

    // 0x1410402ec: imul r14, rdx
    r14 = t43;

    // 0x1410402f0: xor r14, rax
    r14 = t44;

    // 0x1410402f3: lea rax, [r15 + r14]
    rax = v5285;

    // 0x1410402f7: sub rax, r11
    rax = v5292;

    // 0x141040304: add rdi, rax
    rdi = t45;

    // 0x14104030f: add r13, rax
    r13 = v4887;

    // 0x141040312: mov r8, r15
    r8 = v4889;

    // 0x141040315: sub r8, rax
    r8 = v5326;

    // 0x141040322: mov rax, qword ptr [rbp - 0x20]
    rax = v3364;

    // 0x141040326: mov r10, rax
    r10 = v5338;

    // 0x141040329: xor r10, r9
    r10 = t46;

    // 0x14104032c: imul r10, r9
    r10 = t47;

    // 0x141040330: mov rcx, r10
    rcx = v5349;

    // 0x141040333: shr rcx, 0x3c
    rcx = t48;

    // 0x141040337: mov rsi, r10
    rsi = v5349;

    // 0x14104033a: shr rsi, 0x20
    rsi = t49;

    // 0x14104033e: shr rsi, cl
    rsi = t50;

    // 0x14104034b: mov rdx, rax
    rdx = v5338;

    // 0x14104034e: mov r12, rax
    r12 = v5338;

    // 0x141040351: xor rdx, rbx
    rdx = t51;

    // 0x141040354: imul rdx, rbx
    rdx = t52;

    // 0x141040358: mov rcx, rdx
    rcx = v5391;

    // 0x14104035b: shr rcx, 0x3c
    rcx = t53;

    // 0x14104035f: mov rax, rdx
    rax = v5391;

    // 0x141040362: shr rax, 0x20
    rax = t54;

    // 0x141040366: shr rax, cl
    rax = t55;

    // 0x141040369: xor rsi, r10
    rsi = t56;

    // 0x14104036c: imul rsi, r9
    rsi = t57;

    // 0x141040370: xor rax, rdx
    rax = t58;

    // 0x141040373: imul rax, rbx
    rax = t59;

    // 0x141040377: xor rax, rsi
    rax = t60;

    // 0x141040384: xor r10, rax
    r10 = t61;

    // 0x141040391: mov rdx, r12
    rdx = v5382;

    // 0x141040394: xor rdx, rax
    rdx = t62;

    // 0x141040397: imul rdx, rax
    rdx = t63;

    // 0x14104039b: mov rcx, rdx
    rcx = v5469;

    // 0x14104039e: shr rcx, 0x3c
    rcx = t64;

    // 0x1410403a2: mov r9, rdx
    r9 = v5469;

    // 0x1410403a5: shr r9, 0x20
    r9 = t65;

    // 0x1410403a9: shr r9, cl
    r9 = t66;

    // 0x1410403ac: xor r9, rdx
    r9 = t67;

    // 0x1410403af: imul r9, rax
    r9 = t68;

    // 0x1410403b3: xor r9, rsi
    r9 = t69;

    // 0x1410403c0: xor rax, r9
    rax = t70;

    // 0x1410403cd: mov r9, r12
    r9 = v5382;

    // 0x1410403d0: xor r9, rdx
    r9 = t71;

    // 0x1410403d3: imul r9, rdx
    r9 = t72;

    // 0x1410403d7: mov rcx, r9
    rcx = v5536;

    // 0x1410403da: shr rcx, 0x3c
    rcx = t73;

    // 0x1410403de: mov rbx, r9
    rbx = v5536;

    // 0x1410403e1: shr rbx, 0x20
    rbx = t74;

    // 0x1410403e5: shr rbx, cl
    rbx = t75;

    // 0x1410403e8: or rax, r10
    rax = t76;

    // 0x1410403eb: xor rbx, r9
    rbx = t77;

    // 0x1410403ee: imul rbx, rdx
    rbx = t78;

    // 0x1410403f2: xor rbx, rsi
    rbx = t79;

    // 0x1410403ff: xor rcx, rbx
    rcx = t80;

    // 0x141040402: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2839;

    // 0x141040408: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2820;

    // 0x141040419: mov rdx, r13
    rdx = v5318;

    // 0x14104041c: add rdx, r8
    rdx = v5629;

    // 0x141040422: or rcx, rax
    rcx = t81;

    // 0x141040425: setne r13b
    r13 = t82;

    // 0x141040429: mov rax, rsi
    rax = v5599;

    // 0x14104043f: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2944;

    // 0x141040446: xor r9, rax
    r9 = v5678;

    // 0x14104044d: mov rcx, r9
    rcx = v5689;

    // 0x141040454: mov rsi, r9
    rsi = v5689;

    // 0x14104046c: add rsi, r15
    rsi = v5729;

    // 0x14104046f: sub rsi, r11
    rsi = v5736;

    // 0x141040472: sub rsi, rdi
    rsi = v5744;

    // 0x141040475: sub rsi, r8
    rsi = v5752;

    // 0x141040489: add r12, rdx
    r12 = v5631;

    // 0x14104049a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3954;

    // 0x1410404a1: mov rdx, qword ptr [rax + rcx]
    rdx = v3858;

    // 0x1410404a5: mov r15, qword ptr [rbp - 0x20]
    r15 = v3364;

    // 0x1410404a9: mov rax, r15
    rax = v5807;

    // 0x1410404ac: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3299;

    // 0x1410404b3: sub rax, rcx
    rax = t83;

    // 0x1410404ba: add rax, rcx
    rax = v5811;

    // 0x1410404ca: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3338;

    // 0x1410404ce: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3312;

    // 0x1410404d5: sub rsi, rdi
    rsi = t84;

    // 0x1410404d8: add rsi, rcx
    rsi = t85;

    // 0x1410404e5: add rcx, rsi
    rcx = t86;

    // 0x1410404ec: add rcx, rdi
    rcx = v5844;

    // 0x1410404fc: mov r8, qword ptr [rbp - 0x50]
    r8 = v3351;

    // 0x141040500: sub rdi, r8
    rdi = t87;

    // 0x14104050d: add rsi, rdi
    rsi = t88;

    // 0x141040514: add rsi, r8
    rsi = v5893;

    // 0x141040517: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2807;

    // 0x14104051b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3439;

    // 0x141040522: sub r8, rdi
    r8 = v5927;

    // 0x141040529: add r8, rdi
    r8 = v5925;

    // 0x14104052c: mov r11, r8
    r11 = v5941;

    // 0x14104052f: mov r10, qword ptr [rbp - 0x80]
    r10 = v4734;

    // 0x141040540: mov r9, qword ptr [rbp - 0x58]
    r9 = v4622;

    // 0x141040544: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3286;

    // 0x14104054e: sub r15, qword ptr [rbp - 0x10]
    r15 = t89;

    // 0x141040561: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2792;

    // 0x141040592: mov rax, rdi
    rax = v5966;

    // 0x1410405ad: add rax, r14
    rax = t90;

    // 0x1410405b0: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5107;

    // 0x1410405bb: sub rax, rcx
    rax = v6124;

    // 0x1410405c8: add rsi, rax
    rsi = t91;

    // 0x1410405cb: mov rax, qword ptr [rbp - 0x30]
    rax = v5214;

    // 0x1410405d3: or rax, rdi
    rax = v6132;

    // 0x1410405f3: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4577;

    // 0x1410405fa: or rbx, qword ptr [rbp - 0x48]
    rbx = v4758;

    // 0x141040602: sub rdi, r12
    rdi = v6188;

    // 0x14104063c: add r8, r14
    r8 = v6259;

    // 0x141040643: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5612;

    // 0x141040647: or rax, rdx
    rax = v6273;

    // 0x14104064a: or rax, r13
    rax = v5671;

    // 0x141040651: or rax, rdi
    rax = v6289;

    // 0x141040654: imul rax, qword ptr [rbp - 0x20]
    rax = v5984;

    // 0x141040659: add rax, qword ptr [rbp - 0x10]
    rax = t92;

    // 0x141040664: mov rax, qword ptr [rbp - 0xf8]
    rax = v3325;

    // 0x14104066b: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3377;

    // 0x141040672: sub rax, rdi
    rax = t93;

    // 0x141040679: add rax, rdi
    rax = v6323;

    // 0x141040683: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4622;

    // 0x141040687: sub rdi, r12
    rdi = v6356;

    // 0x14104068a: add r12, qword ptr [rbp - 0xa0]
    r12 = v4609;

    // 0x141040691: sub rdi, r9
    rdi = v6358;

    // 0x141040694: add r12, r9
    r12 = v6366;

    // 0x1410406a8: add rax, rdi
    rax = v6392;

    // 0x1410406b2: add rcx, r11
    rcx = v6078;

    // 0x1410406c2: add rax, rsi
    rax = v6433;

    // 0x1410406ec: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6087;

    // 0x1410406f3: add rsi, rax
    rsi = v6478;

    // 0x14104070b: mov rsi, r14
    rsi = v6255;

    // 0x14104070e: sub rsi, r8
    rsi = v6511;

    // 0x141040715: sub rsi, rdx
    rsi = v6513;

    // 0x141040718: mov rdi, rsi
    rdi = v6525;

    // 0x141040725: add rsi, rdi
    rsi = v6535;

    // 0x14104072c: add rax, qword ptr [rbp - 0x38]
    rax = v3338;

    // 0x141040730: add rax, r8
    rax = v6549;

    // 0x141040733: add rax, rdx
    rax = v6557;

    // 0x141040736: add rax, rsi
    rax = v6565;

    // 0x141040746: mov r12, r15
    r12 = v6017;

    // 0x141040750: pop rbp
    rbp = v2057;

    // 0x14103fa7d: mov rbp, rsp
    rbp = v6620;

    // 0x14103fa87: mov rdi, r12
    rdi = v6605;

    // 0x14103fa8a: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14103fa96: mov rax, qword ptr [r12 + 0xf0]
    rax = v5949;

    // 0x14103faa2: mov r15, qword ptr [r12 + 0x198]
    r15 = v6404;

    // 0x14103faf1: mov rsi, rcx
    rsi = v6739;

    // 0x14103faf4: mov rbx, rcx
    rbx = v6739;

    // 0x14103faf7: xor rsi, rdx
    rsi = v6741;

    // 0x14103fafe: mov rcx, rsi
    rcx = v6754;

    // 0x14103fb05: mov r10, rsi
    r10 = v6754;

    // 0x14103fb1c: mov rsi, rbx
    rsi = v6745;

    // 0x14103fb1f: mov r14, rbx
    r14 = v6745;

    // 0x14103fb22: xor rsi, r11
    rsi = v6790;

    // 0x14103fb29: mov rcx, rsi
    rcx = v6803;

    // 0x14103fb30: mov rax, rsi
    rax = v6803;

    // 0x14103fb72: mov r11, r14
    r11 = v6794;

    // 0x14103fb75: mov rdx, r14
    rdx = v6794;

    // 0x14103fb7f: xor r11, r10
    r11 = v6885;

    // 0x14103fb86: mov rcx, r11
    rcx = v6909;

    // 0x14103fb8d: mov r14, r11
    r14 = v6909;

    // 0x14103fbcf: xor rdx, r10
    rdx = v6997;

    // 0x14103fbd6: mov rcx, rdx
    rcx = v7006;

    // 0x14103fbdd: mov rbx, rdx
    rbx = v7006;

    // 0x14103fc25: imul r9, rcx
    r9 = v6731;

    // 0x14103fc2c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6689;

    // 0x14103fc3b: mov rax, qword ptr [rdi]
    rax = v5782;

    // 0x14103fc42: mov rax, qword ptr [rdi + 8]
    rax = v5825;

    // 0x14103fc4d: mov rax, qword ptr [rdi + 0x30]
    rax = v5876;

    // 0x14103fc58: mov r11, qword ptr [rdi + 0x88]
    r11 = v2058;

    // 0x14103fc66: mov rbx, qword ptr [rdi + 0xc0]
    rbx = v2390;

    // 0x14103fc71: mov rax, qword ptr [rdi + 0xe8]
    rax = v5917;

    // 0x14103fc7c: mov rax, qword ptr [rdi + 0x158]
    rax = v6302;

    // 0x14103fc87: mov r11, qword ptr [rdi + 0x170]
    r11 = v6337;

    // 0x14103fcd0: imul r10, rcx
    r10 = v7270;

    // 0x14103fcd7: mov rdi, rdx
    rdi = v7119;

    // 0x14103fd06: imul r10, rcx
    r10 = v7356;

    // 0x14103fd32: imul r10, rcx
    r10 = v7410;

    // 0x14103fd5d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6644;

    // 0x14103fdc8: imul r8, rcx
    r8 = v7557;

    // 0x14103fde6: sub r10, r11
    r10 = v7596;

    // 0x14103fdef: add r9, r11
    r9 = v7620;

    // 0x14103fdf2: mov rax, rdi
    rax = v7309;

    // 0x14103fdf9: add r9, r10
    r9 = v7628;

    // 0x14103fe3a: add r8, r10
    r8 = v7704;

    // 0x14103fe4a: mov r10, r12
    r10 = v7469;

    // 0x14103fe64: add rdi, r11
    rdi = v7749;

    // 0x14103fe8b: add r11, r10
    r11 = v7796;

    // 0x14103fe9f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6657;

    // 0x14103fea3: mov r11, rsi
    r11 = v7825;

    // 0x14103fea6: xor r11, rax
    r11 = v7823;

    // 0x14103fead: mov rcx, r11
    rcx = v7836;

    // 0x14103feb4: mov r10, r11
    r10 = v7836;

    // 0x14103fec8: mov r14, rsi
    r14 = v7825;

    // 0x14103fecb: mov r13, rsi
    r13 = v7825;

    // 0x14103fece: xor r14, rbx
    r14 = v7865;

    // 0x14103fed5: mov rcx, r14
    rcx = v7878;

    // 0x14103fedc: mov rsi, r14
    rsi = v7878;

    // 0x14103ff0e: mov r11, r13
    r11 = v7869;

    // 0x14103ff11: xor r11, r10
    r11 = v7946;

    // 0x14103ff18: mov rcx, r11
    rcx = v7957;

    // 0x14103ff1f: mov rbx, r11
    rbx = v7957;

    // 0x14103ff4a: mov rbx, r13
    rbx = v7869;

    // 0x14103ff4d: xor rbx, r11
    rbx = v8013;

    // 0x14103ff54: mov rcx, rbx
    rcx = v8024;

    // 0x14103ff5b: mov r14, rbx
    r14 = v8024;

    // 0x14103ff8e: mov r11, r13
    r11 = v7869;

    // 0x14103ff91: xor r11, r10
    r11 = v8096;

    // 0x14103ff98: mov rcx, r11
    rcx = v8107;

    // 0x14103ff9f: mov r12, r11
    r12 = v8107;

    // 0x14103fff0: mov r8, r10
    r8 = v8186;

    // 0x14103fff3: xor r8, rdi
    r8 = v8197;

    // 0x14103fffa: mov rcx, r8
    rcx = v8208;

    // 0x141040001: mov rsi, r8
    rsi = v8208;

    // 0x141040020: mov r8, r10
    r8 = v8186;

    // 0x141040023: xor r8, rdi
    r8 = v8252;

    // 0x14104002a: mov rcx, r8
    rcx = v8263;

    // 0x141040031: mov rax, r8
    rax = v8263;

    // 0x141040052: mov rbx, rcx
    rbx = v8312;

    // 0x141040066: mov rdi, r10
    rdi = v8186;

    // 0x141040069: xor rdi, rsi
    rdi = v8332;

    // 0x141040070: mov rcx, rdi
    rcx = v8343;

    // 0x141040077: mov r8, rdi
    r8 = v8343;

    // 0x141040098: mov r8, rcx
    r8 = v8392;

    // 0x1410400a5: mov r14, r15
    r14 = v6670;

    // 0x1410400bf: mov r15, r9
    r15 = v8237;

    // 0x1410400c2: sub rsi, r9
    rsi = v8445;

    // 0x1410400c5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7136;

    // 0x1410400c9: lea r11, [r9 + rcx]
    r11 = v8457;

    // 0x1410400db: imul rsi, rdi
    rsi = v8449;

    // 0x1410400df: mov rcx, rbx
    rcx = v8319;

    // 0x1410400f2: mov r8, r10
    r8 = v8186;

    // 0x1410400f9: xor r8, rdi
    r8 = v8506;

    // 0x141040100: mov rcx, r8
    rcx = v8528;

    // 0x141040107: mov r9, r8
    r9 = v8528;

    // 0x14104013c: mov r8, rdi
    r8 = v8608;

    // 0x14104014d: mov rdi, r10
    rdi = v8186;

    // 0x141040150: xor rdi, rdx
    rdi = v8628;

    // 0x141040157: mov rcx, rdi
    rcx = v8639;

    // 0x14104015e: mov r9, rdi
    r9 = v8639;

    // 0x141040194: add rcx, rax
    rcx = v8705;

    // 0x141040197: mov r13, rcx
    r13 = v8729;

    // 0x14104019a: sub r15, rax
    r15 = v8697;

    // 0x1410401a7: mov rax, qword ptr [rbp - 0x50]
    rax = v7201;

    // 0x1410401ab: mov rdi, rax
    rdi = v8749;

    // 0x1410401ae: xor rdi, rsi
    rdi = t94;

    // 0x1410401b1: imul rdi, rsi
    rdi = t95;

    // 0x1410401b5: mov rcx, rdi
    rcx = v8760;

    // 0x1410401b8: shr rcx, 0x3c
    rcx = t96;

    // 0x1410401bc: mov rdx, rdi
    rdx = v8760;

    // 0x1410401bf: shr rdx, 0x20
    rdx = t97;

    // 0x1410401c3: shr rdx, cl
    rdx = t98;

    // 0x1410401d0: mov r9, rax
    r9 = v8749;

    // 0x1410401d3: mov r10, rax
    r10 = v8749;

    // 0x1410401d6: xor r9, r8
    r9 = t99;

    // 0x1410401d9: imul r9, r8
    r9 = t100;

    // 0x1410401dd: mov rcx, r9
    rcx = v8802;

    // 0x1410401e0: shr rcx, 0x3c
    rcx = t101;

    // 0x1410401e4: mov rax, r9
    rax = v8802;

    // 0x1410401e7: shr rax, 0x20
    rax = t102;

    // 0x1410401eb: shr rax, cl
    rax = t103;

    // 0x1410401ee: xor rdx, rdi
    rdx = t104;

    // 0x1410401f1: imul rdx, rsi
    rdx = t105;

    // 0x1410401f5: xor rax, r9
    rax = t106;

    // 0x1410401f8: imul rax, r8
    rax = t107;

    // 0x1410401fc: xor rdx, rax
    rdx = t108;

    // 0x141040209: xor rsi, rdx
    rsi = t109;

    // 0x141040216: mov rdi, r10
    rdi = v8793;

    // 0x141040219: xor rdi, rdx
    rdi = t110;

    // 0x14104021c: imul rdi, rdx
    rdi = t111;

    // 0x141040220: mov rcx, rdi
    rcx = v8880;

    // 0x141040223: shr rcx, 0x3c
    rcx = t112;

    // 0x141040227: mov r8, rdi
    r8 = v8880;

    // 0x14104022a: shr r8, 0x20
    r8 = t113;

    // 0x14104022e: shr r8, cl
    r8 = t114;

    // 0x141040231: xor r8, rdi
    r8 = t115;

    // 0x141040234: imul r8, rdx
    r8 = t116;

    // 0x141040238: xor r8, rax
    r8 = t117;

    // 0x141040245: xor rcx, r8
    rcx = t118;

    // 0x14104026b: or rcx, rsi
    rcx = t119;

    // 0x14104026e: sete dl
    rdx = t120;

    // 0x14104027b: mov rdi, r10
    rdi = v8793;

    // 0x14104027e: xor rdi, rsi
    rdi = t121;

    // 0x141040281: imul rdi, rsi
    rdi = t122;

    // 0x141040285: mov rcx, rdi
    rcx = v8994;

    // 0x141040288: shr rcx, 0x3c
    rcx = t123;

    // 0x14104028c: mov r8, rdi
    r8 = v8994;

    // 0x14104028f: shr r8, 0x20
    r8 = t124;

    // 0x141040293: shr r8, cl
    r8 = t125;

    // 0x141040296: xor r8, rdi
    r8 = t126;

    // 0x141040299: imul r8, rsi
    r8 = t127;

    // 0x14104029f: xor r8, rax
    r8 = t128;

    // 0x1410402b4: sete sil
    rsi = t129;

    // 0x1410402bd: mov r8, rsi
    r8 = v9064;

    // 0x1410402ce: mov rsi, r10
    rsi = v8793;

    // 0x1410402d1: xor rsi, rdx
    rsi = t130;

    // 0x1410402d4: imul rsi, rdx
    rsi = t131;

    // 0x1410402d8: mov rcx, rsi
    rcx = v9095;

    // 0x1410402db: shr rcx, 0x3c
    rcx = t132;

    // 0x1410402df: mov r14, rsi
    r14 = v9095;

    // 0x1410402e2: shr r14, 0x20
    r14 = t133;

    // 0x1410402e6: shr r14, cl
    r14 = t134;

    // 0x1410402e9: xor r14, rsi
    r14 = t135;

    // 0x1410402ec: imul r14, rdx
    r14 = t136;

    // 0x1410402f0: xor r14, rax
    r14 = t137;

    // 0x1410402f3: lea rax, [r15 + r14]
    rax = t138;

    // 0x1410402f7: sub rax, r11
    rax = v9142;

    // 0x141040304: add rdi, rax
    rdi = t139;

    // 0x14104030f: add r13, rax
    r13 = v8737;

    // 0x141040312: mov r8, r15
    r8 = v8739;

    // 0x141040315: sub r8, rax
    r8 = v9176;

    // 0x141040322: mov rax, qword ptr [rbp - 0x20]
    rax = v7214;

    // 0x141040326: mov r10, rax
    r10 = v9188;

    // 0x141040329: xor r10, r9
    r10 = t140;

    // 0x14104032c: imul r10, r9
    r10 = t141;

    // 0x141040330: mov rcx, r10
    rcx = v9199;

    // 0x141040333: shr rcx, 0x3c
    rcx = t142;

    // 0x141040337: mov rsi, r10
    rsi = v9199;

    // 0x14104033a: shr rsi, 0x20
    rsi = t143;

    // 0x14104033e: shr rsi, cl
    rsi = t144;

    // 0x14104034b: mov rdx, rax
    rdx = v9188;

    // 0x14104034e: mov r12, rax
    r12 = v9188;

    // 0x141040351: xor rdx, rbx
    rdx = t145;

    // 0x141040354: imul rdx, rbx
    rdx = t146;

    // 0x141040358: mov rcx, rdx
    rcx = v9241;

    // 0x14104035b: shr rcx, 0x3c
    rcx = t147;

    // 0x14104035f: mov rax, rdx
    rax = v9241;

    // 0x141040362: shr rax, 0x20
    rax = t148;

    // 0x141040366: shr rax, cl
    rax = t149;

    // 0x141040369: xor rsi, r10
    rsi = t150;

    // 0x14104036c: imul rsi, r9
    rsi = t151;

    // 0x141040370: xor rax, rdx
    rax = t152;

    // 0x141040373: imul rax, rbx
    rax = t153;

    // 0x141040377: xor rax, rsi
    rax = t154;

    // 0x141040384: xor r10, rax
    r10 = t155;

    // 0x141040391: mov rdx, r12
    rdx = v9232;

    // 0x141040394: xor rdx, rax
    rdx = t156;

    // 0x141040397: imul rdx, rax
    rdx = t157;

    // 0x14104039b: mov rcx, rdx
    rcx = v9319;

    // 0x14104039e: shr rcx, 0x3c
    rcx = t158;

    // 0x1410403a2: mov r9, rdx
    r9 = v9319;

    // 0x1410403a5: shr r9, 0x20
    r9 = t159;

    // 0x1410403a9: shr r9, cl
    r9 = t160;

    // 0x1410403ac: xor r9, rdx
    r9 = t161;

    // 0x1410403af: imul r9, rax
    r9 = t162;

    // 0x1410403b3: xor r9, rsi
    r9 = t163;

    // 0x1410403c0: xor rax, r9
    rax = t164;

    // 0x1410403cd: mov r9, r12
    r9 = v9232;

    // 0x1410403d0: xor r9, rdx
    r9 = t165;

    // 0x1410403d3: imul r9, rdx
    r9 = t166;

    // 0x1410403d7: mov rcx, r9
    rcx = v9386;

    // 0x1410403da: shr rcx, 0x3c
    rcx = t167;

    // 0x1410403de: mov rbx, r9
    rbx = v9386;

    // 0x1410403e1: shr rbx, 0x20
    rbx = t168;

    // 0x1410403e5: shr rbx, cl
    rbx = t169;

    // 0x1410403e8: or rax, r10
    rax = t170;

    // 0x1410403eb: xor rbx, r9
    rbx = t171;

    // 0x1410403ee: imul rbx, rdx
    rbx = t172;

    // 0x1410403f2: xor rbx, rsi
    rbx = t173;

    // 0x1410403ff: xor rcx, rbx
    rcx = t174;

    // 0x141040402: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6689;

    // 0x141040408: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6670;

    // 0x141040419: mov rdx, r13
    rdx = v9168;

    // 0x14104041c: add rdx, r8
    rdx = v9479;

    // 0x141040422: or rcx, rax
    rcx = t175;

    // 0x141040425: setne r13b
    r13 = t176;

    // 0x141040429: mov rax, rsi
    rax = v9449;

    // 0x14104043f: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6794;

    // 0x141040446: xor r9, rax
    r9 = v9528;

    // 0x14104044d: mov rcx, r9
    rcx = v9539;

    // 0x141040454: mov rsi, r9
    rsi = v9539;

    // 0x14104046f: sub rsi, r11
    rsi = v9586;

    // 0x141040472: sub rsi, rdi
    rsi = v9594;

    // 0x141040475: sub rsi, r8
    rsi = v9602;

    // 0x141040489: add r12, rdx
    r12 = v9481;

    // 0x14104049a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7804;

    // 0x1410404a5: mov r15, qword ptr [rbp - 0x20]
    r15 = v7214;

    // 0x1410404a9: mov rax, r15
    rax = v9657;

    // 0x1410404ac: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7149;

    // 0x1410404b3: sub rax, rcx
    rax = t177;

    // 0x1410404ba: add rax, rcx
    rax = v9661;

    // 0x1410404ca: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7188;

    // 0x1410404ce: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v7162;

    // 0x1410404d5: sub rsi, rdi
    rsi = t178;

    // 0x1410404d8: add rsi, rcx
    rsi = t179;

    // 0x1410404e5: add rcx, rsi
    rcx = t180;

    // 0x1410404ec: add rcx, rdi
    rcx = v9694;

    // 0x1410404fc: mov r8, qword ptr [rbp - 0x50]
    r8 = v7201;

    // 0x141040500: sub rdi, r8
    rdi = t181;

    // 0x14104050d: add rsi, rdi
    rsi = t182;

    // 0x141040514: add rsi, r8
    rsi = v9743;

    // 0x141040517: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6657;

    // 0x14104051b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v7289;

    // 0x141040522: sub r8, rdi
    r8 = v9777;

    // 0x141040529: add r8, rdi
    r8 = v9775;

    // 0x14104052c: mov r11, r8
    r11 = v9791;

    // 0x14104052f: mov r10, qword ptr [rbp - 0x80]
    r10 = v8584;

    // 0x141040540: mov r9, qword ptr [rbp - 0x58]
    r9 = v8472;

    // 0x141040544: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7136;

    // 0x14104054b: add rdx, r9
    rdx = v9818;

    // 0x14104054e: sub r15, qword ptr [rbp - 0x10]
    r15 = v9657;

    // 0x141040561: mov r15, qword ptr [rbp - 0xb8]
    r15 = v6642;

    // 0x141040592: mov rax, rdi
    rax = v9816;

    // 0x1410405ad: add rax, r14
    rax = t183;

    // 0x1410405b0: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8957;

    // 0x1410405bb: sub rax, rcx
    rax = v9974;

    // 0x1410405c8: add rsi, rax
    rsi = t184;

    // 0x1410405cb: mov rax, qword ptr [rbp - 0x30]
    rax = v9064;

    // 0x1410405d3: or rax, rdi
    rax = v9982;

    // 0x1410405f3: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v8427;

    // 0x1410405fa: or rbx, qword ptr [rbp - 0x48]
    rbx = v10046;

    // 0x1410405fe: imul r12, rbx
    r12 = v10021;

    // 0x14104062e: imul r14, rbx
    r14 = v10097;

    // 0x141040643: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9462;

    // 0x141040647: or rax, rdx
    rax = v10123;

    // 0x14104064a: or rax, r13
    rax = v9521;

    // 0x141040651: or rax, rdi
    rax = v10139;

    // 0x141040659: add rax, qword ptr [rbp - 0x10]
    rax = v8186;

    // 0x141040664: mov rax, qword ptr [rbp - 0xf8]
    rax = v7175;

    // 0x14104066b: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v7227;

    // 0x141040672: sub rax, rdi
    rax = t185;

    // 0x141040679: add rax, rdi
    rax = v10173;

    // 0x141040683: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8472;

    // 0x141040691: sub rdi, r9
    rdi = v10208;

    // 0x141040694: add r12, r9
    r12 = v10216;

    // 0x1410406a8: add rax, rdi
    rax = v10250;

    // 0x1410406b2: add rcx, r11
    rcx = v9928;

    // 0x1410406c2: add rax, rsi
    rax = v10283;

    // 0x1410406ec: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9937;

    // 0x1410406f3: add rsi, rax
    rsi = v10328;

    // 0x141040707: imul rax, rbx
    rax = v10355;

    // 0x14104070b: mov rsi, r14
    rsi = v10105;

    // 0x14104070e: sub rsi, r8
    rsi = v10361;

    // 0x141040715: sub rsi, rdx
    rsi = v10363;

    // 0x141040718: mov rdi, rsi
    rdi = v10375;

    // 0x141040730: add rax, r8
    rax = v10399;

    // 0x141040733: add rax, rdx
    rax = v10407;

    // 0x141040736: add rax, rsi
    rax = v10415;

    // 0x141040746: mov r12, r15
    r12 = v9867;

    // 0x141040750: pop rbp
    rbp = v6615;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10291;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v10336;

    // 0x14038d65a: mov rsp, r12
    rsp = v10455;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;
    zmm0 = t192;
    zmm0 = t193;
    zmm0 = t194;
    zmm0 = t195;

    // 0x14038d691: mov r12, rsp
    r12 = v11277;

    // 0x142af5996: mov rbp, rsp
    rbp = v11369;

    // 0x142af599d: mov rax, qword ptr [r12]
    rax = v11309;

    // 0x142af59a5: mov rax, qword ptr [r12 + 8]
    rax = v9675;

    // 0x142af59ae: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x142af59c6: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v11330;

    // 0x142af59f7: mov rcx, rax
    rcx = v11419;

    // 0x142af5a36: mov rdx, qword ptr [r12 + 0x170]
    rdx = v10187;

    // 0x142af5aaf: mov r10, r9
    r10 = v11617;

    // 0x142af5ac7: mov rsi, r8
    rsi = v11421;

    // 0x142af5aca: mov r9, r8
    r9 = v11421;

    // 0x142af5b1f: mov r10, rdi
    r10 = v11417;

    // 0x142af5b22: xor r10, rdx
    r10 = t196;

    // 0x142af5b25: imul r10, rdx
    r10 = t197;

    // 0x142af5b29: mov rcx, r10
    rcx = v11779;

    // 0x142af5b2c: shr rcx, 0x3c
    rcx = t198;

    // 0x142af5b30: mov rsi, r10
    rsi = v11779;

    // 0x142af5b33: shr rsi, 0x20
    rsi = t199;

    // 0x142af5b37: shr rsi, cl
    rsi = t200;

    // 0x142af5b4a: xor rsi, r10
    rsi = t201;

    // 0x142af5b4d: imul rsi, rdx
    rsi = t202;

    // 0x142af5b5b: mov r10, rdi
    r10 = v11417;

    // 0x142af5b5e: xor r10, rax
    r10 = t203;

    // 0x142af5b61: imul r10, rax
    r10 = t204;

    // 0x142af5b65: mov rcx, r10
    rcx = v11848;

    // 0x142af5b68: shr rcx, 0x3c
    rcx = t205;

    // 0x142af5b6c: mov rdx, r10
    rdx = v11848;

    // 0x142af5b6f: shr rdx, 0x20
    rdx = t206;

    // 0x142af5b73: shr rdx, cl
    rdx = t207;

    // 0x142af5b76: xor rdx, r10
    rdx = t208;

    // 0x142af5b79: imul rdx, rax
    rdx = t209;

    // 0x142af5b7d: xor rsi, rdx
    rsi = t210;

    // 0x142af5b8a: mov r13, rdi
    r13 = v11417;

    // 0x142af5b8d: xor r13, r9
    r13 = t211;

    // 0x142af5b90: imul r13, r9
    r13 = t212;

    // 0x142af5b94: mov rcx, r13
    rcx = v11906;

    // 0x142af5b97: shr rcx, 0x3c
    rcx = t213;

    // 0x142af5b9b: mov rax, r13
    rax = v11906;

    // 0x142af5b9e: shr rax, 0x20
    rax = t214;

    // 0x142af5ba2: shr rax, cl
    rax = t215;

    // 0x142af5baf: add r10, rsi
    r10 = t216;

    // 0x142af5bb2: xor rax, r13
    rax = t217;

    // 0x142af5bb5: imul rax, r9
    rax = t218;

    // 0x142af5bb9: xor rax, rdx
    rax = t219;

    // 0x142af5bc6: mov r9, rdi
    r9 = v11417;

    // 0x142af5bc9: xor r9, rsi
    r9 = t220;

    // 0x142af5bcc: imul r9, rsi
    r9 = t221;

    // 0x142af5bd0: mov rcx, r9
    rcx = v11974;

    // 0x142af5bd3: shr rcx, 0x3c
    rcx = t222;

    // 0x142af5bd7: mov r13, r9
    r13 = v11974;

    // 0x142af5bda: shr r13, 0x20
    r13 = t223;

    // 0x142af5bde: shr r13, cl
    r13 = t224;

    // 0x142af5beb: xor rcx, rax
    rcx = t225;

    // 0x142af5bee: xor r13, r9
    r13 = t226;

    // 0x142af5bf1: imul r13, rsi
    r13 = t227;

    // 0x142af5bf5: xor r13, rdx
    r13 = t228;

    // 0x142af5c02: xor rax, r13
    rax = t229;

    // 0x142af5c0f: or rax, rcx
    rax = t230;

    // 0x142af5c12: mov rax, qword ptr [rbp - 0x10]
    rax = v11713;

    // 0x142af5c1e: sete sil
    rsi = t231;

    // 0x142af5c2c: xor rdi, rax
    rdi = t232;

    // 0x142af5c2f: imul rdi, rax
    rdi = t233;

    // 0x142af5c33: mov rcx, rdi
    rcx = v12087;

    // 0x142af5c36: shr rcx, 0x3c
    rcx = t234;

    // 0x142af5c3a: mov r9, rdi
    r9 = v12087;

    // 0x142af5c3d: shr r9, 0x20
    r9 = t235;

    // 0x142af5c41: shr r9, cl
    r9 = t236;

    // 0x142af5c48: xor r9, rdi
    r9 = t237;

    // 0x142af5c4b: imul r9, rax
    r9 = t238;

    // 0x142af5c4f: xor r9, rdx
    r9 = t239;

    // 0x142af5c62: sete r13b
    r13 = t240;

    // 0x142af5c70: mov r8, qword ptr [rbp - 0x18]
    r8 = v11527;

    // 0x142af5c74: mov rdi, r8
    rdi = v12166;

    // 0x142af5c77: xor rdi, rdx
    rdi = t241;

    // 0x142af5c7a: imul rdi, rdx
    rdi = t242;

    // 0x142af5c7e: mov rcx, rdi
    rcx = v12177;

    // 0x142af5c81: shr rcx, 0x3c
    rcx = t243;

    // 0x142af5c85: mov rax, rdi
    rax = v12177;

    // 0x142af5c88: shr rax, 0x20
    rax = t244;

    // 0x142af5c8c: shr rax, cl
    rax = t245;

    // 0x142af5c8f: and r13d, esi
    r13 = t246;

    // 0x142af5c92: imul r13, r10
    r13 = t247;

    // 0x142af5c96: xor rax, rdi
    rax = t248;

    // 0x142af5c99: imul rax, rdx
    rax = t249;

    // 0x142af5ca7: mov rdi, r8
    rdi = v12166;

    // 0x142af5caa: mov r10, r8
    r10 = v12166;

    // 0x142af5cad: xor rdi, rsi
    rdi = t250;

    // 0x142af5cb0: imul rdi, rsi
    rdi = t251;

    // 0x142af5cb4: mov rcx, rdi
    rcx = v12242;

    // 0x142af5cb7: shr rcx, 0x3c
    rcx = t252;

    // 0x142af5cbb: mov rdx, rdi
    rdx = v12242;

    // 0x142af5cbe: shr rdx, 0x20
    rdx = t253;

    // 0x142af5cc2: shr rdx, cl
    rdx = t254;

    // 0x142af5cc5: xor rdx, rdi
    rdx = t255;

    // 0x142af5cc8: imul rdx, rsi
    rdx = t256;

    // 0x142af5ccc: xor rdx, rax
    rdx = t257;

    // 0x142af5cd9: mov rdi, r8
    rdi = v12166;

    // 0x142af5cdc: xor rdi, rsi
    rdi = t258;

    // 0x142af5cdf: imul rdi, rsi
    rdi = t259;

    // 0x142af5ce3: mov rcx, rdi
    rcx = v12300;

    // 0x142af5ce6: shr rcx, 0x3c
    rcx = t260;

    // 0x142af5cea: mov r8, rdi
    r8 = v12300;

    // 0x142af5ced: shr r8, 0x20
    r8 = t261;

    // 0x142af5cf1: shr r8, cl
    r8 = t262;

    // 0x142af5cfe: xor rcx, rdx
    rcx = t263;

    // 0x142af5d01: xor r8, rdi
    r8 = t264;

    // 0x142af5d04: imul r8, rsi
    r8 = t265;

    // 0x142af5d08: xor r8, rax
    r8 = t266;

    // 0x142af5d15: xor rsi, r8
    rsi = t267;

    // 0x142af5d28: mov r9, r11
    r9 = v12374;

    // 0x142af5d2b: sub r9, r13
    r9 = t268;

    // 0x142af5d2e: add r9, 0x8c339
    r9 = t269;

    // 0x142af5d3c: or rsi, rcx
    rsi = t270;

    // 0x142af5d3f: sete bl
    rbx = t271;

    // 0x142af5d4c: mov rdi, r10
    rdi = v12233;

    // 0x142af5d4f: xor rdi, rsi
    rdi = t272;

    // 0x142af5d52: imul rdi, rsi
    rdi = t273;

    // 0x142af5d56: mov rcx, rdi
    rcx = v12420;

    // 0x142af5d59: shr rcx, 0x3c
    rcx = t274;

    // 0x142af5d5d: mov r8, rdi
    r8 = v12420;

    // 0x142af5d60: shr r8, 0x20
    r8 = t275;

    // 0x142af5d64: shr r8, cl
    r8 = t276;

    // 0x142af5d6a: xor r8, rdi
    r8 = t277;

    // 0x142af5d6d: imul r8, rsi
    r8 = t278;

    // 0x142af5d71: xor r8, rax
    r8 = t279;

    // 0x142af5d84: sete r15b
    r15 = t280;

    // 0x142af5d92: mov r8, r10
    r8 = v12233;

    // 0x142af5d95: xor r8, rsi
    r8 = t281;

    // 0x142af5d98: imul r8, rsi
    r8 = t282;

    // 0x142af5d9c: mov rcx, r8
    rcx = v12504;

    // 0x142af5d9f: shr rcx, 0x3c
    rcx = t283;

    // 0x142af5da3: mov rdi, r8
    rdi = v12504;

    // 0x142af5da6: shr rdi, 0x20
    rdi = t284;

    // 0x142af5daa: shr rdi, cl
    rdi = t285;

    // 0x142af5db3: xor rdi, r8
    rdi = t286;

    // 0x142af5db6: imul rdi, rsi
    rdi = t287;

    // 0x142af5dba: xor rdi, rax
    rdi = t288;

    // 0x142af5dc7: mov rax, qword ptr [rbp - 0x40]
    rax = v11391;

    // 0x142af5dce: add rcx, rdi
    rcx = t289;

    // 0x142af5dd1: sub rdi, r13
    rdi = t290;

    // 0x142af5dd4: sub rdi, r9
    rdi = v12580;

    // 0x142af5de1: add rsi, rdi
    rsi = t291;

    // 0x142af5de4: add r13, rax
    r13 = t292;

    // 0x142af5de7: add r13, r9
    r13 = v12606;

    // 0x142af5df4: add rax, r13
    rax = t293;

    // 0x142af5dfb: add rax, rsi
    rax = v12624;

    // 0x142af5e0b: mov r8, qword ptr [rbp - 0x48]
    r8 = v11404;

    // 0x142af5e0f: sub rsi, r8
    rsi = t294;

    // 0x142af5e1c: add rdi, rsi
    rdi = t295;

    // 0x142af5e23: mov rsi, r15
    rsi = v12535;

    // 0x142af5e26: or rsi, rdx
    rsi = v12394;

    // 0x142af5e2d: add rdi, r8
    rdi = v12653;

    // 0x142af5e35: mov rdi, r10
    rdi = v12233;

    // 0x142af5e38: mov r9, qword ptr [rbp - 0x30]
    r9 = v11540;

    // 0x142af5e3c: sub rdi, r9
    rdi = v12716;

    // 0x142af5e43: add rdi, r9
    rdi = v12718;

    // 0x142af5e4e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11497;

    // 0x142af5e52: mov r9, qword ptr [rbp - 0x10]
    r9 = v11713;

    // 0x142af5e56: sub r9, rdi
    r9 = v12753;

    // 0x142af5e5d: add r9, rdi
    r9 = v12751;

    // 0x142af5e6f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11514;

    // 0x142af5e73: sub rdi, r8
    rdi = t296;

    // 0x142af5e7d: or rsi, r15
    rsi = v12807;

    // 0x142af5e80: imul rsi, rdi
    rsi = v12797;

    // 0x142af5e84: add rsi, r8
    rsi = t297;

    // 0x142af5eb3: add rsi, rdx
    rsi = v12865;

    // 0x142af5eba: add rcx, qword ptr [rbp - 0x20]
    rcx = v11421;

    // 0x142af5ebe: add rcx, rsi
    rcx = v12879;

    // 0x142af5ece: add rdx, rax
    rdx = t298;

    // 0x142af5ed5: pop rbp
    rbp = v10465;

    // 0x140393a00: mov rsp, r12
    rsp = v11286;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12697;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9726;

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
    rsi = v12732;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9767;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12767;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v12825;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10187;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140393a10: ret
    rsp = 0x7fff001ff080;

    // 0x1403d6f6f: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x6f;
    *(uint64_t*)0x7fff001fee38 = 0x1403d6f74;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t313;
    *(uint8_t*)0x7fff001fee96 = t314;
    *(uint8_t*)0x7fff001fee95 = t315;
    *(uint8_t*)0x7fff001fee94 = t316;
    *(uint8_t*)0x7fff001fee93 = t317;
    *(uint8_t*)0x7fff001fee92 = t318;
    *(uint8_t*)0x7fff001fee91 = t319;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t320;
    *(uint8_t*)0x7fff001feece = t321;
    *(uint8_t*)0x7fff001feecd = t322;
    *(uint8_t*)0x7fff001feecc = t323;
    *(uint8_t*)0x7fff001feecb = t324;
    *(uint8_t*)0x7fff001feeca = t325;
    *(uint8_t*)0x7fff001feec9 = t326;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t334;
    *(uint8_t*)0x7fff001fef2e = t335;
    *(uint8_t*)0x7fff001fef2d = t336;
    *(uint8_t*)0x7fff001fef2c = t337;
    *(uint8_t*)0x7fff001fef2b = t338;
    *(uint8_t*)0x7fff001fef2a = t339;
    *(uint8_t*)0x7fff001fef29 = t340;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t341;
    *(uint8_t*)0x7fff001fef3e = t342;
    *(uint8_t*)0x7fff001fef3d = t343;
    *(uint8_t*)0x7fff001fef3c = t344;
    *(uint8_t*)0x7fff001fef3b = t345;
    *(uint8_t*)0x7fff001fef3a = t346;
    *(uint8_t*)0x7fff001fef39 = t347;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t348;
    *(uint8_t*)0x7fff001fef46 = t349;
    *(uint8_t*)0x7fff001fef45 = t350;
    *(uint8_t*)0x7fff001fef44 = t351;
    *(uint8_t*)0x7fff001fef43 = t352;
    *(uint8_t*)0x7fff001fef42 = t353;
    *(uint8_t*)0x7fff001fef41 = t354;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t355;
    *(uint8_t*)0x7fff001fef66 = t356;
    *(uint8_t*)0x7fff001fef65 = t357;
    *(uint8_t*)0x7fff001fef64 = t358;
    *(uint8_t*)0x7fff001fef63 = t359;
    *(uint8_t*)0x7fff001fef62 = t360;
    *(uint8_t*)0x7fff001fef61 = t361;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t362;
    *(uint8_t*)0x7fff001fef96 = t363;
    *(uint8_t*)0x7fff001fef95 = t364;
    *(uint8_t*)0x7fff001fef94 = t365;
    *(uint8_t*)0x7fff001fef93 = t366;
    *(uint8_t*)0x7fff001fef92 = t367;
    *(uint8_t*)0x7fff001fef91 = t368;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t369;
    *(uint8_t*)0x7fff001fef9e = t370;
    *(uint8_t*)0x7fff001fef9d = t371;
    *(uint8_t*)0x7fff001fef9c = t372;
    *(uint8_t*)0x7fff001fef9b = t373;
    *(uint8_t*)0x7fff001fef9a = t374;
    *(uint8_t*)0x7fff001fef99 = t375;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t376;
    *(uint8_t*)0x7fff001fefb6 = t377;
    *(uint8_t*)0x7fff001fefb5 = t378;
    *(uint8_t*)0x7fff001fefb4 = t379;
    *(uint8_t*)0x7fff001fefb3 = t380;
    *(uint8_t*)0x7fff001fefb2 = t381;
    *(uint8_t*)0x7fff001fefb1 = t382;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403d6f7e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417f5c67: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417f5c78: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14103fa7c: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14103fa92: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x14103fa9e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x14103fab6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x825f5d599efdbe28;

    // 0x14103fabc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2839;

    // 0x14103fb62: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14103fb78: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v2944;

    // 0x14103fba1: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v2995;

    // 0x14103fbb2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14103fbfd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14103fc34: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14103fc3e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3286;

    // 0x14103fc46: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t383;
    *(uint8_t*)0x7fff001fed66 = t384;
    *(uint8_t*)0x7fff001fed65 = t385;
    *(uint8_t*)0x7fff001fed64 = t386;
    *(uint8_t*)0x7fff001fed63 = t387;
    *(uint8_t*)0x7fff001fed62 = t388;
    *(uint8_t*)0x7fff001fed61 = t389;
    *(uint64_t*)0x7fff001fed60 = v3299;

    // 0x14103fc51: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t390;
    *(uint8_t*)0x7fff001fed4e = t391;
    *(uint8_t*)0x7fff001fed4d = t392;
    *(uint8_t*)0x7fff001fed4c = t393;
    *(uint8_t*)0x7fff001fed4b = t394;
    *(uint8_t*)0x7fff001fed4a = t395;
    *(uint8_t*)0x7fff001fed49 = t396;
    *(uint64_t*)0x7fff001fed48 = v3312;

    // 0x14103fc5f: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t397;
    *(uint8_t*)0x7fff001fed3e = t398;
    *(uint8_t*)0x7fff001fed3d = t399;
    *(uint8_t*)0x7fff001fed3c = t400;
    *(uint8_t*)0x7fff001fed3b = t401;
    *(uint8_t*)0x7fff001fed3a = t402;
    *(uint8_t*)0x7fff001fed39 = t403;
    *(uint64_t*)0x7fff001fed38 = v3325;

    // 0x14103fc6d: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3338;

    // 0x14103fc78: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t404;
    *(uint8_t*)0x7fff001fede6 = t405;
    *(uint8_t*)0x7fff001fede5 = t406;
    *(uint8_t*)0x7fff001fede4 = t407;
    *(uint8_t*)0x7fff001fede3 = t408;
    *(uint8_t*)0x7fff001fede2 = t409;
    *(uint8_t*)0x7fff001fede1 = t410;
    *(uint64_t*)0x7fff001fede0 = v3351;

    // 0x14103fc83: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t411;
    *(uint8_t*)0x7fff001fee16 = t412;
    *(uint8_t*)0x7fff001fee15 = t413;
    *(uint8_t*)0x7fff001fee14 = t414;
    *(uint8_t*)0x7fff001fee13 = t415;
    *(uint8_t*)0x7fff001fee12 = t416;
    *(uint8_t*)0x7fff001fee11 = t417;
    *(uint64_t*)0x7fff001fee10 = v3364;

    // 0x14103fc8e: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t418;
    *(uint8_t*)0x7fff001fed46 = t419;
    *(uint8_t*)0x7fff001fed45 = t420;
    *(uint8_t*)0x7fff001fed44 = t421;
    *(uint8_t*)0x7fff001fed43 = t422;
    *(uint8_t*)0x7fff001fed42 = t423;
    *(uint8_t*)0x7fff001fed41 = t424;
    *(uint64_t*)0x7fff001fed40 = v3377;

    // 0x14103fc95: mov qword ptr [r9 + r12], r10
    *(uint64_t*)0x7fff001fed30 = v3240;

    // 0x14103fcde: mov qword ptr [r10 + r12], rax
    *(uint64_t*)0x7fff001fed30 = v3439;

    // 0x14103fce2: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3439;

    // 0x14103fd11: mov qword ptr [r10 + r12], rax
    *(uint64_t*)0x7fff001fed30 = v3439;

    // 0x14103fd7b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xa7d3d412686087d2;

    // 0x14103fd92: cmp r15, r11
    *(bytes<0>*)<sym> = 0xeb88e147463a14a8;

    // 0x14103fda2: cmp r15, r11
    *(bytes<0>*)<sym> = 0xeb88e147463a14a7;

    // 0x14103fe8e: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v3954;

    // 0x14103ffb3: mov qword ptr [rcx + r9], r8
    *(uint64_t*)0x7fff001fed30 = v3858;

    // 0x14103ffce: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x66563f65d5401c39;

    // 0x141040055: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4462;

    // 0x14104009b: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4542;

    // 0x1410400a8: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2820;

    // 0x1410400ae: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4577;

    // 0x1410400cd: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4609;

    // 0x1410400d7: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v4622;

    // 0x1410400f5: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4336;

    // 0x14104012a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4734;

    // 0x14104013f: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4758;

    // 0x141040172: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v4829;

    // 0x141040260: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5107;

    // 0x1410402ac: cmp r8, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x1410402c0: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5214;

    // 0x141040411: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5612;

    // 0x14104048c: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v5782;

    // 0x141040552: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t426;
    *(uint8_t*)0x7fff001fee16 = t427;
    *(uint8_t*)0x7fff001fee15 = t428;
    *(uint8_t*)0x7fff001fee14 = t429;
    *(uint8_t*)0x7fff001fee13 = t430;
    *(uint8_t*)0x7fff001fee12 = t431;
    *(uint8_t*)0x7fff001fee11 = t432;
    *(uint64_t*)0x7fff001fee10 = v5984;

    // 0x141040568: mov qword ptr [r15], r12
    *(uint64_t*)0x7fff001fee40 = v5782;

    // 0x14104056b: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t433;
    *(uint8_t*)0x7fff001fee4e = t434;
    *(uint8_t*)0x7fff001fee4d = t435;
    *(uint8_t*)0x7fff001fee4c = t436;
    *(uint8_t*)0x7fff001fee4b = t437;
    *(uint8_t*)0x7fff001fee4a = t438;
    *(uint8_t*)0x7fff001fee49 = t439;
    *(uint64_t*)0x7fff001fee48 = v5825;

    // 0x14104056f: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t440;
    *(uint8_t*)0x7fff001fee76 = t441;
    *(uint8_t*)0x7fff001fee75 = t442;
    *(uint8_t*)0x7fff001fee74 = t443;
    *(uint8_t*)0x7fff001fee73 = t444;
    *(uint8_t*)0x7fff001fee72 = t445;
    *(uint8_t*)0x7fff001fee71 = t446;
    *(uint64_t*)0x7fff001fee70 = v5876;

    // 0x141040573: mov qword ptr [r15 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t447;
    *(uint8_t*)0x7fff001fef2e = t448;
    *(uint8_t*)0x7fff001fef2d = t449;
    *(uint8_t*)0x7fff001fef2c = t450;
    *(uint8_t*)0x7fff001fef2b = t451;
    *(uint8_t*)0x7fff001fef2a = t452;
    *(uint8_t*)0x7fff001fef29 = t453;
    *(uint64_t*)0x7fff001fef28 = v5917;

    // 0x14104057a: mov qword ptr [r15 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v5949;

    // 0x141040599: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6087;

    // 0x14104065d: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t454;
    *(uint8_t*)0x7fff001fef9e = t455;
    *(uint8_t*)0x7fff001fef9d = t456;
    *(uint8_t*)0x7fff001fef9c = t457;
    *(uint8_t*)0x7fff001fef9b = t458;
    *(uint8_t*)0x7fff001fef9a = t459;
    *(uint8_t*)0x7fff001fef99 = t460;
    *(uint64_t*)0x7fff001fef98 = v6302;

    // 0x14104067c: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t461;
    *(uint8_t*)0x7fff001fefb6 = t462;
    *(uint8_t*)0x7fff001fefb5 = t463;
    *(uint8_t*)0x7fff001fefb4 = t464;
    *(uint8_t*)0x7fff001fefb3 = t465;
    *(uint8_t*)0x7fff001fefb2 = t466;
    *(uint8_t*)0x7fff001fefb1 = t467;
    *(uint64_t*)0x7fff001fefb0 = v6337;

    // 0x1410406ab: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6404;

    // 0x1410406c5: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6441;

    // 0x1410406f6: mov qword ptr [r15 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v6486;

    // 0x14103fa7c: push rbp
    *(uint8_t*)0x7fff001fee37 = t468;
    *(uint8_t*)0x7fff001fee36 = t469;
    *(uint8_t*)0x7fff001fee35 = t470;
    *(uint8_t*)0x7fff001fee34 = t471;
    *(uint8_t*)0x7fff001fee33 = t472;
    *(uint8_t*)0x7fff001fee32 = t473;
    *(uint8_t*)0x7fff001fee31 = t474;
    *(uint64_t*)0x7fff001fee30 = v6615;

    // 0x14103fa92: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v6644;

    // 0x14103fa9e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6657;

    // 0x14103fab6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbc2d6767a6c0500c;

    // 0x14103fabc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6689;

    // 0x14103fb62: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14103fb78: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6794;

    // 0x14103fba1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xc4;
    *(uint8_t*)0x7fff001fed5e = 0xa;
    *(uint8_t*)0x7fff001fed5d = 0x4d;
    *(uint8_t*)0x7fff001fed5c = 0xc6;
    *(uint8_t*)0x7fff001fed5b = 0x54;
    *(uint8_t*)0x7fff001fed5a = 0xd3;
    *(uint8_t*)0x7fff001fed59 = 0xbe;
    *(uint64_t*)0x7fff001fed58 = v6845;

    // 0x14103fbb2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14103fbc2: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x1;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x14103fbfd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14103fc03: mov dword ptr [rbp - 0x3c], eax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x14103fc34: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v6642;

    // 0x14103fc3e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7136;

    // 0x14103fc46: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t475;
    *(uint8_t*)0x7fff001fed66 = t476;
    *(uint8_t*)0x7fff001fed65 = t477;
    *(uint8_t*)0x7fff001fed64 = t478;
    *(uint8_t*)0x7fff001fed63 = t479;
    *(uint8_t*)0x7fff001fed62 = t480;
    *(uint8_t*)0x7fff001fed61 = t481;
    *(uint64_t*)0x7fff001fed60 = v7149;

    // 0x14103fc51: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t482;
    *(uint8_t*)0x7fff001fed4e = t483;
    *(uint8_t*)0x7fff001fed4d = t484;
    *(uint8_t*)0x7fff001fed4c = t485;
    *(uint8_t*)0x7fff001fed4b = t486;
    *(uint8_t*)0x7fff001fed4a = t487;
    *(uint8_t*)0x7fff001fed49 = t488;
    *(uint64_t*)0x7fff001fed48 = v7162;

    // 0x14103fc5f: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t489;
    *(uint8_t*)0x7fff001fed3e = t490;
    *(uint8_t*)0x7fff001fed3d = t491;
    *(uint8_t*)0x7fff001fed3c = t492;
    *(uint8_t*)0x7fff001fed3b = t493;
    *(uint8_t*)0x7fff001fed3a = t494;
    *(uint8_t*)0x7fff001fed39 = t495;
    *(uint64_t*)0x7fff001fed38 = v7175;

    // 0x14103fc6d: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v7188;

    // 0x14103fc78: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t496;
    *(uint8_t*)0x7fff001fede6 = t497;
    *(uint8_t*)0x7fff001fede5 = t498;
    *(uint8_t*)0x7fff001fede4 = t499;
    *(uint8_t*)0x7fff001fede3 = t500;
    *(uint8_t*)0x7fff001fede2 = t501;
    *(uint8_t*)0x7fff001fede1 = t502;
    *(uint64_t*)0x7fff001fede0 = v7201;

    // 0x14103fc83: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t503;
    *(uint8_t*)0x7fff001fee16 = t504;
    *(uint8_t*)0x7fff001fee15 = t505;
    *(uint8_t*)0x7fff001fee14 = t506;
    *(uint8_t*)0x7fff001fee13 = t507;
    *(uint8_t*)0x7fff001fee12 = t508;
    *(uint8_t*)0x7fff001fee11 = t509;
    *(uint64_t*)0x7fff001fee10 = v7214;

    // 0x14103fc8e: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t510;
    *(uint8_t*)0x7fff001fed46 = t511;
    *(uint8_t*)0x7fff001fed45 = t512;
    *(uint8_t*)0x7fff001fed44 = t513;
    *(uint8_t*)0x7fff001fed43 = t514;
    *(uint8_t*)0x7fff001fed42 = t515;
    *(uint8_t*)0x7fff001fed41 = t516;
    *(uint64_t*)0x7fff001fed40 = v7227;

    // 0x14103fc95: mov qword ptr [r9 + r12], r10
    *(uint64_t*)0x7fff001fed30 = v7090;

    // 0x14103fcde: mov qword ptr [r10 + r12], rax
    *(uint64_t*)0x7fff001fed30 = v7289;

    // 0x14103fce2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x6e;
    *(uint8_t*)0x7fff001fed6e = 0xe1;
    *(uint8_t*)0x7fff001fed6d = 0x4f;
    *(uint8_t*)0x7fff001fed6c = 0x57;
    *(uint8_t*)0x7fff001fed6b = 0xcc;
    *(uint8_t*)0x7fff001fed6a = 0x69;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7289;

    // 0x14103fd11: mov qword ptr [r10 + r12], rax
    *(uint8_t*)0x7fff001fed37 = 0x6e;
    *(uint8_t*)0x7fff001fed36 = 0xe1;
    *(uint8_t*)0x7fff001fed35 = 0x4f;
    *(uint8_t*)0x7fff001fed34 = 0x57;
    *(uint64_t*)0x7fff001fed30 = v7289;

    // 0x14103fd4c: mov dword ptr [r10 + r12], edx
    *(uint8_t*)0x7fff001fed33 = 0xbc;
    *(uint8_t*)0x7fff001fed32 = 0x9f;
    *(uint8_t*)0x7fff001fed31 = 0x93;
    *(uint32_t*)0x7fff001fed30 = 0xbc9f93e2;

    // 0x14103fd7b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe1a1de20702319b6;

    // 0x14103fd92: cmp r15, r11
    *(bytes<0>*)<sym> = 0x2556eb554dfca68c;

    // 0x14103fda2: cmp r15, r11
    *(bytes<0>*)<sym> = 0x2556eb554dfca68b;

    // 0x14103fda8: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14103fe8e: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0xb5;
    *(uint8_t*)0x7fff001fed76 = 0x56;
    *(uint8_t*)0x7fff001fed75 = 0x6b;
    *(uint8_t*)0x7fff001fed74 = 0x50;
    *(uint8_t*)0x7fff001fed73 = 0xcc;
    *(uint8_t*)0x7fff001fed72 = 0x34;
    *(uint8_t*)0x7fff001fed71 = 0xde;
    *(uint64_t*)0x7fff001fed70 = v7804;

    // 0x14103ffb3: mov qword ptr [rcx + r9], r8
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v7708;

    // 0x14103ffce: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x66563f65d5401c39;

    // 0x141040055: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x9a;
    *(uint8_t*)0x7fff001fed9e = 0x99;
    *(uint8_t*)0x7fff001fed9d = 0xc6;
    *(uint8_t*)0x7fff001fed9c = 0x53;
    *(uint8_t*)0x7fff001fed9b = 0x1c;
    *(uint8_t*)0x7fff001fed9a = 0x26;
    *(uint8_t*)0x7fff001fed99 = 0x2;
    *(uint64_t*)0x7fff001fed98 = v8312;

    // 0x14104009b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x82;
    *(uint8_t*)0x7fff001feda6 = 0x42;
    *(uint8_t*)0x7fff001feda5 = 0x5b;
    *(uint8_t*)0x7fff001feda4 = 0x60;
    *(uint8_t*)0x7fff001feda3 = 0x89;
    *(uint8_t*)0x7fff001feda2 = 0xf6;
    *(uint8_t*)0x7fff001feda1 = 0xb8;
    *(uint64_t*)0x7fff001feda0 = v8392;

    // 0x1410400a8: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x4e;
    *(uint8_t*)0x7fff001fedc6 = 0xcd;
    *(uint8_t*)0x7fff001fedc5 = 0xbe;
    *(uint8_t*)0x7fff001fedc4 = 0xed;
    *(uint8_t*)0x7fff001fedc3 = 0x52;
    *(uint8_t*)0x7fff001fedc2 = 0x11;
    *(uint8_t*)0x7fff001fedc1 = 0xb7;
    *(uint64_t*)0x7fff001fedc0 = v6670;

    // 0x1410400ae: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8427;

    // 0x1410400cd: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x8c;
    *(uint8_t*)0x7fff001fed96 = 0x50;
    *(uint8_t*)0x7fff001fed95 = 0x93;
    *(uint8_t*)0x7fff001fed94 = 0x64;
    *(uint8_t*)0x7fff001fed93 = 0x93;
    *(uint8_t*)0x7fff001fed92 = 0x7b;
    *(uint8_t*)0x7fff001fed91 = 0x29;
    *(uint64_t*)0x7fff001fed90 = v8459;

    // 0x1410400d7: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8472;

    // 0x1410400f5: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8186;

    // 0x14104012a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xb5;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0x72;
    *(uint8_t*)0x7fff001fedb4 = 0xf8;
    *(uint8_t*)0x7fff001fedb3 = 0x39;
    *(uint8_t*)0x7fff001fedb2 = 0x6b;
    *(uint8_t*)0x7fff001fedb1 = 0x69;
    *(uint64_t*)0x7fff001fedb0 = v8584;

    // 0x14104013f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8608;

    // 0x141040172: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xa9;
    *(uint8_t*)0x7fff001fed86 = 0x4f;
    *(uint8_t*)0x7fff001fed85 = 0xec;
    *(uint8_t*)0x7fff001fed84 = 0x4f;
    *(uint8_t*)0x7fff001fed83 = 0x89;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0xe8;
    *(uint64_t*)0x7fff001fed80 = v8679;

    // 0x141040260: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8957;

    // 0x1410402ac: cmp r8, rcx
    *(bytes<0>*)<sym> = t517;

    // 0x1410402c0: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9064;

    // 0x141040411: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9462;

    // 0x14104048c: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0xa3;
    *(uint8_t*)0x7fff001fee1e = 0xb5;
    *(uint8_t*)0x7fff001fee1d = 0xa0;
    *(uint8_t*)0x7fff001fee1c = 0xb2;
    *(uint8_t*)0x7fff001fee1b = 0xe3;
    *(uint8_t*)0x7fff001fee1a = 0x6b;
    *(uint8_t*)0x7fff001fee19 = 0xc6;
    *(uint64_t*)0x7fff001fee18 = v9632;

    // 0x141040552: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t518;
    *(uint8_t*)0x7fff001fee16 = t519;
    *(uint8_t*)0x7fff001fee15 = t520;
    *(uint8_t*)0x7fff001fee14 = t521;
    *(uint8_t*)0x7fff001fee13 = t522;
    *(uint8_t*)0x7fff001fee12 = t523;
    *(uint8_t*)0x7fff001fee11 = t524;
    *(uint64_t*)0x7fff001fee10 = v9834;

    // 0x141040568: mov qword ptr [r15], r12
    *(uint8_t*)0x7fff001fee47 = 0xa3;
    *(uint8_t*)0x7fff001fee46 = 0xb5;
    *(uint8_t*)0x7fff001fee45 = 0xa0;
    *(uint8_t*)0x7fff001fee44 = 0xb2;
    *(uint8_t*)0x7fff001fee43 = 0xe3;
    *(uint8_t*)0x7fff001fee42 = 0x6b;
    *(uint8_t*)0x7fff001fee41 = 0xc6;
    *(uint64_t*)0x7fff001fee40 = v9632;

    // 0x14104056b: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t525;
    *(uint8_t*)0x7fff001fee4e = t526;
    *(uint8_t*)0x7fff001fee4d = t527;
    *(uint8_t*)0x7fff001fee4c = t528;
    *(uint8_t*)0x7fff001fee4b = t529;
    *(uint8_t*)0x7fff001fee4a = t530;
    *(uint8_t*)0x7fff001fee49 = t531;
    *(uint64_t*)0x7fff001fee48 = v9675;

    // 0x14104056f: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t532;
    *(uint8_t*)0x7fff001fee76 = t533;
    *(uint8_t*)0x7fff001fee75 = t534;
    *(uint8_t*)0x7fff001fee74 = t535;
    *(uint8_t*)0x7fff001fee73 = t536;
    *(uint8_t*)0x7fff001fee72 = t537;
    *(uint8_t*)0x7fff001fee71 = t538;
    *(uint64_t*)0x7fff001fee70 = v9726;

    // 0x141040573: mov qword ptr [r15 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t539;
    *(uint8_t*)0x7fff001fef2e = t540;
    *(uint8_t*)0x7fff001fef2d = t541;
    *(uint8_t*)0x7fff001fef2c = t542;
    *(uint8_t*)0x7fff001fef2b = t543;
    *(uint8_t*)0x7fff001fef2a = t544;
    *(uint8_t*)0x7fff001fef29 = t545;
    *(uint64_t*)0x7fff001fef28 = v9767;

    // 0x14104057a: mov qword ptr [r15 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v9799;

    // 0x141040599: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x8c;
    *(uint8_t*)0x7fff001fee0e = 0x50;
    *(uint8_t*)0x7fff001fee0d = 0x93;
    *(uint8_t*)0x7fff001fee0c = 0x65;
    *(uint8_t*)0x7fff001fee0b = 0xd3;
    *(uint8_t*)0x7fff001fee0a = 0x7b;
    *(uint8_t*)0x7fff001fee09 = 0x66;
    *(uint64_t*)0x7fff001fee08 = v9937;

    // 0x14104065d: mov qword ptr [r15 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v10152;

    // 0x14104067c: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t546;
    *(uint8_t*)0x7fff001fefb6 = t547;
    *(uint8_t*)0x7fff001fefb5 = t548;
    *(uint8_t*)0x7fff001fefb4 = t549;
    *(uint8_t*)0x7fff001fefb3 = t550;
    *(uint8_t*)0x7fff001fefb2 = t551;
    *(uint8_t*)0x7fff001fefb1 = t552;
    *(uint64_t*)0x7fff001fefb0 = v10187;

    // 0x1410406ab: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10254;

    // 0x1410406c5: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10291;

    // 0x1410406f6: mov qword ptr [r15 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v10336;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v10469;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t553;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v10196;
    *(uint8_t*)0x7fff001ff02e = v10197;
    *(uint8_t*)0x7fff001ff02d = v10198;
    *(uint8_t*)0x7fff001ff02c = v10199;
    *(uint8_t*)0x7fff001ff02b = v10200;
    *(uint8_t*)0x7fff001ff02a = v10201;
    *(uint8_t*)0x7fff001ff029 = v10202;
    *(uint128_t*)0x7fff001ff028 = v10555;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t554;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v10161;
    *(uint8_t*)0x7fff001ff016 = v10162;
    *(uint8_t*)0x7fff001ff015 = v10163;
    *(uint8_t*)0x7fff001ff014 = v10164;
    *(uint8_t*)0x7fff001ff013 = v10165;
    *(uint8_t*)0x7fff001ff012 = v10166;
    *(uint8_t*)0x7fff001ff011 = v10167;
    *(uint8_t*)0x7fff001ff00f = v2584;
    *(uint8_t*)0x7fff001ff00e = v2585;
    *(uint8_t*)0x7fff001ff00d = v2586;
    *(uint8_t*)0x7fff001ff00c = v2587;
    *(uint8_t*)0x7fff001ff00b = v2588;
    *(uint8_t*)0x7fff001ff00a = v2589;
    *(uint8_t*)0x7fff001ff009 = v2590;
    *(uint128_t*)0x7fff001ff008 = v10616;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t555;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v10707;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t556;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v2483;
    *(uint8_t*)0x7fff001fefbe = v2484;
    *(uint8_t*)0x7fff001fefbd = v2485;
    *(uint8_t*)0x7fff001fefbc = v2486;
    *(uint8_t*)0x7fff001fefbb = v2487;
    *(uint8_t*)0x7fff001fefba = v2488;
    *(uint8_t*)0x7fff001fefb9 = v2489;
    *(uint128_t*)0x7fff001fefb8 = v10768;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t557;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v9914;
    *(uint8_t*)0x7fff001fefae = v9915;
    *(uint8_t*)0x7fff001fefad = v9916;
    *(uint8_t*)0x7fff001fefac = v9917;
    *(uint8_t*)0x7fff001fefab = v9918;
    *(uint8_t*)0x7fff001fefaa = v9919;
    *(uint8_t*)0x7fff001fefa9 = v9920;
    *(uint128_t*)0x7fff001fefa8 = v10799;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t558;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v9903;
    *(uint8_t*)0x7fff001fefa6 = v9904;
    *(uint8_t*)0x7fff001fefa5 = v9905;
    *(uint8_t*)0x7fff001fefa4 = v9906;
    *(uint8_t*)0x7fff001fefa3 = v9907;
    *(uint8_t*)0x7fff001fefa2 = v9908;
    *(uint8_t*)0x7fff001fefa1 = v9909;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v10830;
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
    *(uint128_t*)0x7fff001fef88 = 0x0;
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
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t559;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2233;
    *(uint8_t*)0x7fff001fef46 = v2234;
    *(uint8_t*)0x7fff001fef45 = v2235;
    *(uint8_t*)0x7fff001fef44 = v2236;
    *(uint8_t*)0x7fff001fef43 = v2237;
    *(uint8_t*)0x7fff001fef42 = v2238;
    *(uint8_t*)0x7fff001fef41 = v2239;
    *(uint8_t*)0x7fff001fef3f = v2214;
    *(uint8_t*)0x7fff001fef3e = v2215;
    *(uint8_t*)0x7fff001fef3d = v2216;
    *(uint8_t*)0x7fff001fef3c = v2217;
    *(uint8_t*)0x7fff001fef3b = v2218;
    *(uint8_t*)0x7fff001fef3a = v2219;
    *(uint8_t*)0x7fff001fef39 = v2220;
    *(uint128_t*)0x7fff001fef38 = v11011;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t560;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2184;
    *(uint8_t*)0x7fff001fef16 = v2185;
    *(uint8_t*)0x7fff001fef15 = v2186;
    *(uint8_t*)0x7fff001fef14 = v2187;
    *(uint8_t*)0x7fff001fef13 = v2188;
    *(uint8_t*)0x7fff001fef12 = v2189;
    *(uint8_t*)0x7fff001fef11 = v2190;
    *(uint8_t*)0x7fff001fef10 = v2191;
    *(uint8_t*)0x7fff001fef0f = v2165;
    *(uint8_t*)0x7fff001fef0e = v2166;
    *(uint8_t*)0x7fff001fef0d = v2167;
    *(uint8_t*)0x7fff001fef0c = v2168;
    *(uint8_t*)0x7fff001fef0b = v2169;
    *(uint8_t*)0x7fff001fef0a = v2170;
    *(uint8_t*)0x7fff001fef09 = v2171;
    *(uint128_t*)0x7fff001fef08 = v11102;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x60;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x4;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t561;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v9892;
    *(uint8_t*)0x7fff001feeee = v9893;
    *(uint8_t*)0x7fff001feeed = v9894;
    *(uint8_t*)0x7fff001feeec = v9895;
    *(uint8_t*)0x7fff001feeeb = v9896;
    *(uint8_t*)0x7fff001feeea = v9897;
    *(uint8_t*)0x7fff001feee9 = v9898;
    *(uint128_t*)0x7fff001feee8 = v11163;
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
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t562;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v9881;
    *(uint8_t*)0x7fff001feec6 = v9882;
    *(uint8_t*)0x7fff001feec5 = v9883;
    *(uint8_t*)0x7fff001feec4 = v9884;
    *(uint8_t*)0x7fff001feec3 = v9885;
    *(uint8_t*)0x7fff001feec2 = v9886;
    *(uint8_t*)0x7fff001feec1 = v9887;
    *(uint8_t*)0x7fff001feebf = v9870;
    *(uint8_t*)0x7fff001feebe = v9871;
    *(uint8_t*)0x7fff001feebd = v9872;
    *(uint8_t*)0x7fff001feebc = v9873;
    *(uint8_t*)0x7fff001feebb = v9874;
    *(uint8_t*)0x7fff001feeba = v9875;
    *(uint8_t*)0x7fff001feeb9 = v9876;
    *(uint128_t*)0x7fff001feeb8 = v11254;

    // 0x1401dcac4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feeb8 = v11309;

    // 0x1401dcad5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = 0x3c;
    *(uint8_t*)0x7fff001ff05e = 0x62;
    *(uint8_t*)0x7fff001ff05d = 0x59;
    *(uint8_t*)0x7fff001ff05c = 0x53;
    *(uint8_t*)0x7fff001ff05b = 0xda;
    *(uint8_t*)0x7fff001ff05a = 0x6d;
    *(uint8_t*)0x7fff001ff059 = 0x63;
    *(uint64_t*)0x7fff001ff058 = v11330;

    // 0x142af5995: push rbp
    *(uint8_t*)0x7fff001feea7 = t563;
    *(uint8_t*)0x7fff001feea6 = t564;
    *(uint8_t*)0x7fff001feea5 = t565;
    *(uint8_t*)0x7fff001feea4 = t566;
    *(uint8_t*)0x7fff001feea3 = t567;
    *(uint8_t*)0x7fff001feea2 = t568;
    *(uint8_t*)0x7fff001feea1 = t569;
    *(uint64_t*)0x7fff001feea0 = v10465;

    // 0x142af59a1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee67 = 0x48;
    *(uint8_t*)0x7fff001fee66 = 0x83;
    *(uint8_t*)0x7fff001fee65 = 0x8c;
    *(uint8_t*)0x7fff001fee64 = 0x5b;
    *(uint8_t*)0x7fff001fee63 = 0xc1;
    *(uint8_t*)0x7fff001fee62 = 0x25;
    *(uint8_t*)0x7fff001fee61 = 0xca;
    *(uint64_t*)0x7fff001fee60 = v11391;

    // 0x142af59aa: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee5f = t570;
    *(uint8_t*)0x7fff001fee5e = t571;
    *(uint8_t*)0x7fff001fee5d = t572;
    *(uint8_t*)0x7fff001fee5c = t573;
    *(uint8_t*)0x7fff001fee5b = t574;
    *(uint8_t*)0x7fff001fee5a = t575;
    *(uint8_t*)0x7fff001fee59 = t576;
    *(uint64_t*)0x7fff001fee58 = v11404;

    // 0x142af59d8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xce2460685bb27b85;

    // 0x142af59db: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee9f = 0x1;

    // 0x142af59ec: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xce2460685bb27b86;

    // 0x142af5a22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v11497;

    // 0x142af5a32: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v11514;

    // 0x142af5a3e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee8f = t577;
    *(uint8_t*)0x7fff001fee8e = t578;
    *(uint8_t*)0x7fff001fee8d = t579;
    *(uint8_t*)0x7fff001fee8c = t580;
    *(uint8_t*)0x7fff001fee8b = t581;
    *(uint8_t*)0x7fff001fee8a = t582;
    *(uint8_t*)0x7fff001fee89 = t583;
    *(uint64_t*)0x7fff001fee88 = v11527;

    // 0x142af5a4a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v11540;

    // 0x142af5a4e: mov qword ptr [rsi + r11], rdi
    *(uint8_t*)0x7fff001fee57 = t584;
    *(uint8_t*)0x7fff001fee56 = t585;
    *(uint8_t*)0x7fff001fee55 = t586;
    *(uint8_t*)0x7fff001fee54 = t587;
    *(uint8_t*)0x7fff001fee53 = t588;
    *(uint8_t*)0x7fff001fee52 = t589;
    *(uint8_t*)0x7fff001fee51 = t590;
    *(uint64_t*)0x7fff001fee50 = v11417;

    // 0x142af5a73: mov qword ptr [rsi + r11], r9
    *(uint64_t*)0x7fff001fee50 = v11514;

    // 0x142af5ab6: mov qword ptr [rdx + r11], rsi
    *(uint64_t*)0x7fff001fee50 = v11636;

    // 0x142af5acd: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x40;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x3d;
    *(uint64_t*)0x7fff001fee80 = v11421;

    // 0x142af5ae7: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee97 = 0xad;
    *(uint8_t*)0x7fff001fee96 = 0xa4;
    *(uint8_t*)0x7fff001fee95 = 0xa6;
    *(uint8_t*)0x7fff001fee94 = 0x7e;
    *(uint8_t*)0x7fff001fee93 = 0x2f;
    *(uint8_t*)0x7fff001fee92 = 0x5c;
    *(uint8_t*)0x7fff001fee91 = 0xec;
    *(uint64_t*)0x7fff001fee90 = v11713;

    // 0x142af5c1a: mov qword ptr [r11 + r13], rax
    *(uint64_t*)0x7fff001fee50 = v12061;

    // 0x142af5c44: mov qword ptr [rbx + r13], r8
    *(uint8_t*)0x7fff001fee57 = 0x51;
    *(uint8_t*)0x7fff001fee56 = 0x6c;
    *(uint8_t*)0x7fff001fee55 = 0x56;
    *(uint8_t*)0x7fff001fee54 = 0x80;
    *(uint8_t*)0x7fff001fee53 = 0x70;
    *(uint8_t*)0x7fff001fee52 = 0xcc;
    *(uint8_t*)0x7fff001fee51 = 0x10;
    *(uint64_t*)0x7fff001fee50 = v11818;

    // 0x142af5c5f: cmp r9, rax
    *(bytes<0>*)<sym> = t591;

    // 0x142af5c8f: and r13d, esi
    *(bytes<0>*)<sym> = t592;

    // 0x142af5d81: cmp r8, rcx
    *(bytes<0>*)<sym> = t593;

    // 0x142af5e1f: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001feebf = t594;
    *(uint8_t*)0x7fff001feebe = t595;
    *(uint8_t*)0x7fff001feebd = t596;
    *(uint8_t*)0x7fff001feebc = t597;
    *(uint8_t*)0x7fff001feebb = t598;
    *(uint8_t*)0x7fff001feeba = t599;
    *(uint8_t*)0x7fff001feeb9 = t600;
    *(uint64_t*)0x7fff001feeb8 = v12636;

    // 0x142af5e30: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001feec7 = t601;
    *(uint8_t*)0x7fff001feec6 = t602;
    *(uint8_t*)0x7fff001feec5 = t603;
    *(uint8_t*)0x7fff001feec4 = t604;
    *(uint8_t*)0x7fff001feec3 = t605;
    *(uint8_t*)0x7fff001feec2 = t606;
    *(uint8_t*)0x7fff001feec1 = t607;
    *(uint64_t*)0x7fff001feec0 = v12697;

    // 0x142af5e46: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v12732;

    // 0x142af5e60: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v12767;

    // 0x142af5e87: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001ff017 = t608;
    *(uint8_t*)0x7fff001ff016 = t609;
    *(uint8_t*)0x7fff001ff015 = t610;
    *(uint8_t*)0x7fff001ff014 = t611;
    *(uint8_t*)0x7fff001ff013 = t612;
    *(uint8_t*)0x7fff001ff012 = t613;
    *(uint8_t*)0x7fff001ff011 = t614;
    *(uint64_t*)0x7fff001ff010 = v12825;

    // 0x142af5e8f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff057 = t615;
    *(uint8_t*)0x7fff001ff056 = t616;
    *(uint8_t*)0x7fff001ff055 = t617;
    *(uint8_t*)0x7fff001ff054 = t618;
    *(uint8_t*)0x7fff001ff053 = t619;
    *(uint8_t*)0x7fff001ff052 = t620;
    *(uint8_t*)0x7fff001ff051 = t621;
    *(uint64_t*)0x7fff001ff050 = v12572;

    // 0x140393a03: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x39;
    *(uint8_t*)0x7fff001feeb1 = 0x3a;
    *(uint64_t*)0x7fff001feeb0 = 0x140393a08;
```
