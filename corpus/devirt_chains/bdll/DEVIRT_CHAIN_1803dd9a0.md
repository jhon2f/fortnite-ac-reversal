# Devirtualized pseudocode — chain bdll_1803dd9a0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dd9a0` |
| seed | `0xfd54a91afffd0ca` |
| insns_emulated | `4000` |
| expected_insns | `2244` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681389` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2125 |
| raw mem_writes | 5251 |
| stmts after lifting | 4210 |
| constant-only writes before fold | 2576 |
| constant-only writes after fold  | 2576 |
| byte-stores coalesced | 207 |
| stmts killed by DCE | 1816 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.33 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db68138b
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v3004), 0x0)
    t2 = (v3404 - v3019)
    t3 = (v3414 - v3330)
    t4 = (v3424 + v3416)
    t5 = zext<?>(v3434)
    t6 = concat(extract<63:8>(v3435), 0x0)
    t7 = (v3450 - v3019)
    t8 = (v3473 + v3452)
    t9 = (v3480 - v3330)
   t10 = (v3504 + v3496)
   t11 = (v3330 + v3019)
   t12 = (v3406 - v3548)
   t13 = (v3563 + v3555)
   t14 = (v3579 + v3452)
   t15 = (v3586 - v3548)
   t16 = (v3610 + v3602)
   t17 = (v3548 + v3019)
   t18 = (v3967 ^ v3965)
   t19 = (v3969 * v3965)
   t20 = (v3980 >> 0x3c)
   t21 = (v3989 >> 0x20)
   t22 = (v3991 >> (zext<64>(extract<7:0>(v3982)) & 0x3f))
   t23 = (v4007 ^ v4005)
   t24 = (v4009 * v4005)
   t25 = (v4020 >> 0x3c)
   t26 = (v4029 >> 0x20)
   t27 = (v4031 >> (zext<64>(extract<7:0>(v4022)) & 0x3f))
   t28 = (v3998 ^ v3976)
   t29 = (v4045 * v3965)
   t30 = (v4038 ^ v4016)
   t31 = (v4056 * v4005)
   t32 = (v4052 ^ v4063)
   t33 = (v4074 + v4067)
   t34 = (v4086 ^ v4084)
   t35 = (v4088 * v4084)
   t36 = (v4099 >> 0x3c)
   t37 = (v4108 >> 0x20)
   t38 = (v4110 >> (zext<64>(extract<7:0>(v4101)) & 0x3f))
   t39 = (v4117 ^ v4095)
   t40 = (v4124 * v4084)
   t41 = (v4131 ^ v4063)
   t42 = (v4142 ^ v4135)
   t43 = (v4153 ^ v4151)
   t44 = (v4155 * v4151)
   t45 = (v4166 >> 0x3c)
   t46 = (v4175 >> 0x20)
   t47 = (v4177 >> (zext<64>(extract<7:0>(v4168)) & 0x3f))
   t48 = (v4184 ^ v4162)
   t49 = (v4191 * v4151)
   t50 = (v4198 ^ v4063)
   t51 = (v4209 ^ v4202)
   t52 = (v4211 | v4144)
   t53 = concat(0x0, ((v4230 == 1) ? 0x1 : 0x0))
   t54 = (v4236 ^ v4234)
   t55 = (v4238 * v4234)
   t56 = (v4249 >> 0x3c)
   t57 = (v4258 >> 0x20)
   t58 = (v4260 >> (zext<64>(extract<7:0>(v4251)) & 0x3f))
   t59 = (v4267 ^ v4245)
   t60 = (v4274 * v4234)
   t61 = (v4281 ^ v4063)
   t62 = concat(0x0, ((v4307 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4311)
   t64 = (v4312 * v4076)
   t65 = (v4541 - v4359)
   t66 = (v4543 + 0x2d996)
   t67 = (v4738 + v4359)
   t68 = (v4359 + v4559)
   t69 = (v4731 - v4759)
   t70 = (v4779 ^ v4775)
   t71 = (v4781 * v4775)
   t72 = (v4792 >> 0x3c)
   t73 = (v4801 >> 0x20)
   t74 = (v4803 >> (zext<64>(extract<7:0>(v4794)) & 0x3f))
   t75 = (v4817 + v4767)
   t76 = (v4810 ^ v4788)
   t77 = (v4827 * v4775)
   t78 = (v4840 ^ v4838)
   t79 = (v4842 * v4838)
   t80 = (v4853 >> 0x3c)
   t81 = (v4862 >> 0x20)
   t82 = (v4864 >> (zext<64>(extract<7:0>(v4855)) & 0x3f))
   t83 = (v4871 ^ v4849)
   t84 = (v4878 * v4838)
   t85 = (v4834 ^ v4885)
   t86 = (v4898 ^ v4896)
   t87 = (v4900 * v4896)
   t88 = (v4911 >> 0x3c)
   t89 = (v4920 >> 0x20)
   t90 = (v4922 >> (zext<64>(extract<7:0>(v4913)) & 0x3f))
   t91 = (v4936 ^ v4889)
   t92 = (v4929 ^ v4907)
   t93 = (v4945 * v4896)
   t94 = (v4952 ^ v4885)
   t95 = (v4963 ^ v4956)
   t96 = (v4965 | v4938)
   t97 = (v4981 ^ v4979)
   t98 = (v4983 * v4979)
   t99 = (v4994 >> 0x3c)
  t100 = (v5003 >> 0x20)
  t101 = (v5005 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
  t102 = (v5012 ^ v4990)
  t103 = (v5019 * v4979)
  t104 = (v5026 ^ v4885)
  t105 = (v5037 ^ v5030)
  t106 = (v5080 - v5072)
  t107 = (v5039 | v4972)
  t108 = concat(0x0, ((v5121 == 1) ? 0x1 : 0x0))
  t109 = (v4777 ^ v5134)
  t110 = (v5136 * v5134)
  t111 = (v5147 >> 0x3c)
  t112 = (v5156 >> 0x20)
  t113 = (v5158 >> (zext<64>(extract<7:0>(v5149)) & 0x3f))
  t114 = (v5165 ^ v5143)
  t115 = (v5172 * v5134)
  t116 = (v5179 ^ v4885)
  t117 = (v5190 - v5072)
  t118 = (v5232 + v5213)
  t119 = (v5316 - v5314)
  t120 = (v5721 + v5183)
  t121 = (v5723 + v5781)
  t122 = (v5692 - v5072)
  t123 = (v5925 + v5917)
  t124 = (v4559 + v4740)
  t125 = (v5967 + v5959)
  t126 = concat(extract<63:8>(v5983), 0x0)
  t127 = concat(extract<63:8>(v5983), 0x1c)
  t128 = (v6139 * v6141)
  t129 = (v6170 * v6172)
  t130 = (v6215 + v6207)
  t131 = (v6381 - v6379)
  t132 = (v6407 + v6379)
  t133 = (v6487 - v6489)
  t134 = (v6499 + v6489)
  t135 = (v6524 - v6522)
  t136 = (v6534 + v6522)
  t137 = (v6618 + v4740)
  t138 = (v6739 + v5983)
  t139 = (v8708 - v9565)
  t140 = (v9888 + v9895)
  t141 = (v9911 + v9903)
  t142 = (v9923 + v9895)
  t143 = (v9938 + v9930)
  t144 = (v9954 - v9950)
  t145 = (v9950 + v9565)
  t146 = (v9982 + v9895)
  t147 = (v9997 + v9989)
  t148 = (v10009 + v9895)
  t149 = (v10024 + v10016)
  t150 = (v10038 - v10034)
  t151 = (v10034 + v9565)
  t152 = -(v10957)
  t153 = (v11099 - v10948)
  t154 = (v11101 + v11092)
  t155 = (v11117 + v11109)
  t156 = (v10959 - v11156)
  t157 = (v11304 + v11297)
  t158 = (v11320 + v11312)
  t159 = (v11359 + v11355)
  t160 = (v11367 - v11150)
  t161 = (v11383 + v11375)
  t162 = (v10948 + v10955)
  t163 = (v11393 + v11150)
  t164 = (v12350 + v8539)
  t165 = (v12986 + v12978)
  t166 = (v13021 - v13023)
  t167 = -(v13023)
  t168 = (v13023 + v13067)
  t169 = (v13025 - v13067)
  t170 = -(v13067)
  t171 = (v13156 - v13148)
  t172 = -(v13278)
  t173 = (v13406 + v13278)
  t174 = (v13481 - v13535)
  t175 = (v13795 - v13793)
  t176 = (v13805 + v13793)
  t177 = (v14267 + v8539)
  t178 = (v14299 + v14297)
  t179 = (v14474 + v13002)
  t180 = (v14492 + v14482)
  t181 = (v14728 * v14726)
  t182 = (v14734 >> 0x20)
  t183 = (v14743 >> 0x3c)
  t184 = (v14736 >> (zext<64>(extract<7:0>(v14745)) & 0x3f))
  t185 = (v14730 ^ v14752)
  t186 = (v14790 * v14726)
  t187 = (v14797 ^ v14564)
  t188 = (v14852 * v14801)
  t189 = (v14858 ^ v14854)
  t190 = zext<?>(v14880)
  t191 = (v14890 * v14801)
  t192 = (v14896 ^ v14892)
  t193 = (((~(v14945) & ~(v14949)) == 1) ? v14898 : v14941)
  t194 = (v14953 * v14801)
  t195 = (v14959 ^ v14564)
  t196 = (v14972 ^ v14955)
  t197 = (v14986 * v14801)
  t198 = (v14992 - v14988)
  t199 = extract<63:56>(v2059)
  t200 = extract<55:48>(v2059)
  t201 = extract<47:40>(v2059)
  t202 = extract<39:32>(v2059)
  t203 = extract<31:24>(v2059)
  t204 = extract<23:16>(v2059)
  t205 = extract<15:8>(v2059)
  t206 = extract<63:56>(v2050)
  t207 = extract<55:48>(v2050)
  t208 = extract<47:40>(v2050)
  t209 = extract<39:32>(v2050)
  t210 = extract<31:24>(v2050)
  t211 = extract<23:16>(v2050)
  t212 = extract<15:8>(v2050)
  t213 = extract<63:56>(v2056)
  t214 = extract<55:48>(v2056)
  t215 = extract<47:40>(v2056)
  t216 = extract<39:32>(v2056)
  t217 = extract<31:24>(v2056)
  t218 = extract<23:16>(v2056)
  t219 = extract<15:8>(v2056)
  t220 = extract<63:56>(v2048)
  t221 = extract<55:48>(v2048)
  t222 = extract<47:40>(v2048)
  t223 = extract<39:32>(v2048)
  t224 = extract<31:24>(v2048)
  t225 = extract<23:16>(v2048)
  t226 = extract<15:8>(v2048)
  t227 = extract<63:56>(v2049)
  t228 = extract<55:48>(v2049)
  t229 = extract<47:40>(v2049)
  t230 = extract<39:32>(v2049)
  t231 = extract<31:24>(v2049)
  t232 = extract<23:16>(v2049)
  t233 = extract<15:8>(v2049)
  t234 = extract<63:56>(v2055)
  t235 = extract<55:48>(v2055)
  t236 = extract<47:40>(v2055)
  t237 = extract<39:32>(v2055)
  t238 = extract<31:24>(v2055)
  t239 = extract<23:16>(v2055)
  t240 = extract<15:8>(v2055)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2247)
  t256 = extract<55:48>(v2247)
  t257 = extract<47:40>(v2247)
  t258 = extract<39:32>(v2247)
  t259 = extract<31:24>(v2247)
  t260 = extract<23:16>(v2247)
  t261 = extract<15:8>(v2247)
  t262 = extract<63:56>(v2058)
  t263 = extract<55:48>(v2058)
  t264 = extract<47:40>(v2058)
  t265 = extract<39:32>(v2058)
  t266 = extract<31:24>(v2058)
  t267 = extract<23:16>(v2058)
  t268 = extract<15:8>(v2058)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2057)
  t277 = extract<55:48>(v2057)
  t278 = extract<47:40>(v2057)
  t279 = extract<39:32>(v2057)
  t280 = extract<31:24>(v2057)
  t281 = extract<23:16>(v2057)
  t282 = extract<15:8>(v2057)
  t283 = extract<63:56>(v2805)
  t284 = extract<55:48>(v2805)
  t285 = extract<47:40>(v2805)
  t286 = extract<39:32>(v2805)
  t287 = extract<31:24>(v2805)
  t288 = extract<23:16>(v2805)
  t289 = extract<15:8>(v2805)
  t290 = extract<63:56>(v2818)
  t291 = extract<55:48>(v2818)
  t292 = extract<47:40>(v2818)
  t293 = extract<39:32>(v2818)
  t294 = extract<31:24>(v2818)
  t295 = extract<23:16>(v2818)
  t296 = extract<15:8>(v2818)
  t297 = extract<63:56>(v2920)
  t298 = extract<55:48>(v2920)
  t299 = extract<47:40>(v2920)
  t300 = extract<39:32>(v2920)
  t301 = extract<31:24>(v2920)
  t302 = extract<23:16>(v2920)
  t303 = extract<15:8>(v2920)
  t304 = extract<63:56>(v2937)
  t305 = extract<55:48>(v2937)
  t306 = extract<47:40>(v2937)
  t307 = extract<39:32>(v2937)
  t308 = extract<31:24>(v2937)
  t309 = extract<23:16>(v2937)
  t310 = extract<15:8>(v2937)
  t311 = extract<63:56>(v2950)
  t312 = extract<55:48>(v2950)
  t313 = extract<47:40>(v2950)
  t314 = extract<39:32>(v2950)
  t315 = extract<31:24>(v2950)
  t316 = extract<23:16>(v2950)
  t317 = extract<15:8>(v2950)
  t318 = extract<63:56>(v2963)
  t319 = extract<55:48>(v2963)
  t320 = extract<47:40>(v2963)
  t321 = extract<39:32>(v2963)
  t322 = extract<31:24>(v2963)
  t323 = extract<23:16>(v2963)
  t324 = extract<15:8>(v2963)
  t325 = extract<63:56>(v2976)
  t326 = extract<55:48>(v2976)
  t327 = extract<47:40>(v2976)
  t328 = extract<39:32>(v2976)
  t329 = extract<31:24>(v2976)
  t330 = extract<23:16>(v2976)
  t331 = extract<15:8>(v2976)
  t332 = extract<63:56>(v3004)
  t333 = extract<55:48>(v3004)
  t334 = extract<47:40>(v3004)
  t335 = extract<39:32>(v3004)
  t336 = extract<31:24>(v3004)
  t337 = extract<23:16>(v3004)
  t338 = extract<15:8>(v3004)
  t339 = extract<63:56>(v3017)
  t340 = extract<55:48>(v3017)
  t341 = extract<47:40>(v3017)
  t342 = extract<39:32>(v3017)
  t343 = extract<31:24>(v3017)
  t344 = extract<23:16>(v3017)
  t345 = extract<15:8>(v3017)
  t346 = extract<63:56>(v3231)
  t347 = extract<55:48>(v3231)
  t348 = extract<47:40>(v3231)
  t349 = extract<39:32>(v3231)
  t350 = extract<31:24>(v3231)
  t351 = extract<23:16>(v3231)
  t352 = extract<15:8>(v3231)
  t353 = extract<63:56>(v3019)
  t354 = extract<55:48>(v3019)
  t355 = extract<47:40>(v3019)
  t356 = extract<39:32>(v3019)
  t357 = extract<31:24>(v3019)
  t358 = extract<23:16>(v3019)
  t359 = extract<15:8>(v3019)
  t360 = extract<63:56>(v2989)
  t361 = extract<55:48>(v2989)
  t362 = extract<47:40>(v2989)
  t363 = extract<39:32>(v2989)
  t364 = extract<31:24>(v2989)
  t365 = extract<23:16>(v2989)
  t366 = extract<15:8>(v2989)
  t367 = extract<31:0>(v3398)
  t368 = extract<63:56>(v3816)
  t369 = extract<55:48>(v3816)
  t370 = extract<47:40>(v3816)
  t371 = extract<39:32>(v3816)
  t372 = extract<31:24>(v3816)
  t373 = extract<23:16>(v3816)
  t374 = extract<15:8>(v3816)
  t375 = extract<63:56>(v3860)
  t376 = extract<55:48>(v3860)
  t377 = extract<47:40>(v3860)
  t378 = extract<39:32>(v3860)
  t379 = extract<31:24>(v3860)
  t380 = extract<23:16>(v3860)
  t381 = extract<15:8>(v3860)
  t382 = (v4285 - v4292)
  t383 = (extract<31:0>(v4309) & extract<31:0>(v4232))
  t384 = extract<63:56>(v4740)
  t385 = extract<55:48>(v4740)
  t386 = extract<47:40>(v4740)
  t387 = extract<39:32>(v4740)
  t388 = extract<31:24>(v4740)
  t389 = extract<23:16>(v4740)
  t390 = extract<15:8>(v4740)
  t391 = extract<63:56>(v5072)
  t392 = extract<55:48>(v5072)
  t393 = extract<47:40>(v5072)
  t394 = extract<39:32>(v5072)
  t395 = extract<31:24>(v5072)
  t396 = extract<23:16>(v5072)
  t397 = extract<15:8>(v5072)
  t398 = extract<63:56>(v5983)
  t399 = extract<55:48>(v5983)
  t400 = extract<47:40>(v5983)
  t401 = extract<39:32>(v5983)
  t402 = extract<31:24>(v5983)
  t403 = extract<23:16>(v5983)
  t404 = extract<15:8>(v5983)
  t405 = extract<63:56>(v5991)
  t406 = extract<55:48>(v5991)
  t407 = extract<47:40>(v5991)
  t408 = extract<39:32>(v5991)
  t409 = extract<31:24>(v5991)
  t410 = extract<23:16>(v5991)
  t411 = extract<15:8>(v5991)
  t412 = extract<63:56>(v6151)
  t413 = extract<55:48>(v6151)
  t414 = extract<47:40>(v6151)
  t415 = extract<39:32>(v6151)
  t416 = extract<31:24>(v6151)
  t417 = extract<23:16>(v6151)
  t418 = extract<15:8>(v6151)
  t419 = extract<63:56>(v6411)
  t420 = extract<55:48>(v6411)
  t421 = extract<47:40>(v6411)
  t422 = extract<39:32>(v6411)
  t423 = extract<31:24>(v6411)
  t424 = extract<23:16>(v6411)
  t425 = extract<15:8>(v6411)
  t426 = extract<63:56>(v6503)
  t427 = extract<55:48>(v6503)
  t428 = extract<47:40>(v6503)
  t429 = extract<39:32>(v6503)
  t430 = extract<31:24>(v6503)
  t431 = extract<23:16>(v6503)
  t432 = extract<15:8>(v6503)
  t433 = extract<63:56>(v6538)
  t434 = extract<55:48>(v6538)
  t435 = extract<47:40>(v6538)
  t436 = extract<39:32>(v6538)
  t437 = extract<31:24>(v6538)
  t438 = extract<23:16>(v6538)
  t439 = extract<15:8>(v6538)
  t440 = extract<63:56>(v6626)
  t441 = extract<55:48>(v6626)
  t442 = extract<47:40>(v6626)
  t443 = extract<39:32>(v6626)
  t444 = extract<31:24>(v6626)
  t445 = extract<23:16>(v6626)
  t446 = extract<15:8>(v6626)
  t447 = extract<63:56>(v6765)
  t448 = extract<55:48>(v6765)
  t449 = extract<47:40>(v6765)
  t450 = extract<39:32>(v6765)
  t451 = extract<31:24>(v6765)
  t452 = extract<23:16>(v6765)
  t453 = extract<15:8>(v6765)
  t454 = extract<63:56>(v8539)
  t455 = extract<55:48>(v8539)
  t456 = extract<47:40>(v8539)
  t457 = extract<39:32>(v8539)
  t458 = extract<31:24>(v8539)
  t459 = extract<23:16>(v8539)
  t460 = extract<15:8>(v8539)
  t461 = extract<63:56>(v8552)
  t462 = extract<55:48>(v8552)
  t463 = extract<47:40>(v8552)
  t464 = extract<39:32>(v8552)
  t465 = extract<31:24>(v8552)
  t466 = extract<23:16>(v8552)
  t467 = extract<15:8>(v8552)
  t468 = extract<63:56>(v8578)
  t469 = extract<55:48>(v8578)
  t470 = extract<47:40>(v8578)
  t471 = extract<39:32>(v8578)
  t472 = extract<31:24>(v8578)
  t473 = extract<23:16>(v8578)
  t474 = extract<15:8>(v8578)
  t475 = extract<63:56>(v8591)
  t476 = extract<55:48>(v8591)
  t477 = extract<47:40>(v8591)
  t478 = extract<39:32>(v8591)
  t479 = extract<31:24>(v8591)
  t480 = extract<23:16>(v8591)
  t481 = extract<15:8>(v8591)
  t482 = extract<63:56>(v8604)
  t483 = extract<55:48>(v8604)
  t484 = extract<47:40>(v8604)
  t485 = extract<39:32>(v8604)
  t486 = extract<31:24>(v8604)
  t487 = extract<23:16>(v8604)
  t488 = extract<15:8>(v8604)
  t489 = extract<63:56>(v8630)
  t490 = extract<55:48>(v8630)
  t491 = extract<47:40>(v8630)
  t492 = extract<39:32>(v8630)
  t493 = extract<31:24>(v8630)
  t494 = extract<23:16>(v8630)
  t495 = extract<15:8>(v8630)
  t496 = extract<63:56>(v8643)
  t497 = extract<55:48>(v8643)
  t498 = extract<47:40>(v8643)
  t499 = extract<39:32>(v8643)
  t500 = extract<31:24>(v8643)
  t501 = extract<23:16>(v8643)
  t502 = extract<15:8>(v8643)
  t503 = extract<63:56>(v8656)
  t504 = extract<55:48>(v8656)
  t505 = extract<47:40>(v8656)
  t506 = extract<39:32>(v8656)
  t507 = extract<31:24>(v8656)
  t508 = extract<23:16>(v8656)
  t509 = extract<15:8>(v8656)
  t510 = extract<63:56>(v8669)
  t511 = extract<55:48>(v8669)
  t512 = extract<47:40>(v8669)
  t513 = extract<39:32>(v8669)
  t514 = extract<31:24>(v8669)
  t515 = extract<23:16>(v8669)
  t516 = extract<15:8>(v8669)
  t517 = extract<63:56>(v8682)
  t518 = extract<55:48>(v8682)
  t519 = extract<47:40>(v8682)
  t520 = extract<39:32>(v8682)
  t521 = extract<31:24>(v8682)
  t522 = extract<23:16>(v8682)
  t523 = extract<15:8>(v8682)
  t524 = extract<63:56>(v11415)
  t525 = extract<55:48>(v11415)
  t526 = extract<47:40>(v11415)
  t527 = extract<39:32>(v11415)
  t528 = extract<31:24>(v11415)
  t529 = extract<23:16>(v11415)
  t530 = extract<15:8>(v11415)
  t531 = extract<63:56>(v13002)
  t532 = extract<55:48>(v13002)
  t533 = extract<47:40>(v13002)
  t534 = extract<39:32>(v13002)
  t535 = extract<31:24>(v13002)
  t536 = extract<23:16>(v13002)
  t537 = extract<15:8>(v13002)
  t538 = extract<63:56>(v13228)
  t539 = extract<55:48>(v13228)
  t540 = extract<47:40>(v13228)
  t541 = extract<39:32>(v13228)
  t542 = extract<31:24>(v13228)
  t543 = extract<23:16>(v13228)
  t544 = extract<15:8>(v13228)
  t545 = extract<63:56>(v13410)
  t546 = extract<55:48>(v13410)
  t547 = extract<47:40>(v13410)
  t548 = extract<39:32>(v13410)
  t549 = extract<31:24>(v13410)
  t550 = extract<23:16>(v13410)
  t551 = extract<15:8>(v13410)
  t552 = extract<63:56>(v13778)
  t553 = extract<55:48>(v13778)
  t554 = extract<47:40>(v13778)
  t555 = extract<39:32>(v13778)
  t556 = extract<31:24>(v13778)
  t557 = extract<23:16>(v13778)
  t558 = extract<15:8>(v13778)
  t559 = extract<63:56>(v13809)
  t560 = extract<55:48>(v13809)
  t561 = extract<47:40>(v13809)
  t562 = extract<39:32>(v13809)
  t563 = extract<31:24>(v13809)
  t564 = extract<23:16>(v13809)
  t565 = extract<15:8>(v13809)
  t566 = extract<63:56>(v13844)
  t567 = extract<55:48>(v13844)
  t568 = extract<47:40>(v13844)
  t569 = extract<39:32>(v13844)
  t570 = extract<31:24>(v13844)
  t571 = extract<23:16>(v13844)
  t572 = extract<15:8>(v13844)
  t573 = extract<63:56>(v13864)
  t574 = extract<55:48>(v13864)
  t575 = extract<47:40>(v13864)
  t576 = extract<39:32>(v13864)
  t577 = extract<31:24>(v13864)
  t578 = extract<23:16>(v13864)
  t579 = extract<15:8>(v13864)
  t580 = extract<63:56>(v14315)
  t581 = extract<55:48>(v14315)
  t582 = extract<47:40>(v14315)
  t583 = extract<39:32>(v14315)
  t584 = extract<31:24>(v14315)
  t585 = extract<23:16>(v14315)
  t586 = extract<15:8>(v14315)
  t587 = extract<63:56>(v14562)
  t588 = extract<55:48>(v14562)
  t589 = extract<47:40>(v14562)
  t590 = extract<39:32>(v14562)
  t591 = extract<31:24>(v14562)
  t592 = extract<23:16>(v14562)
  t593 = extract<15:8>(v14562)
  t594 = extract<63:56>(v14582)
  t595 = extract<55:48>(v14582)
  t596 = extract<47:40>(v14582)
  t597 = extract<39:32>(v14582)
  t598 = extract<31:24>(v14582)
  t599 = extract<23:16>(v14582)
  t600 = extract<15:8>(v14582)
  t601 = extract<63:56>(v14572)
  t602 = extract<55:48>(v14572)
  t603 = extract<47:40>(v14572)
  t604 = extract<39:32>(v14572)
  t605 = extract<31:24>(v14572)
  t606 = extract<23:16>(v14572)
  t607 = extract<15:8>(v14572)
  t608 = extract<63:56>(v14578)
  t609 = extract<55:48>(v14578)
  t610 = extract<47:40>(v14578)
  t611 = extract<39:32>(v14578)
  t612 = extract<31:24>(v14578)
  t613 = extract<23:16>(v14578)
  t614 = extract<15:8>(v14578)
  t615 = extract<63:56>(v14592)
  t616 = extract<55:48>(v14592)
  t617 = extract<47:40>(v14592)
  t618 = extract<39:32>(v14592)
  t619 = extract<31:24>(v14592)
  t620 = extract<23:16>(v14592)
  t621 = extract<15:8>(v14592)
  t622 = extract<63:56>(v14570)
  t623 = extract<55:48>(v14570)
  t624 = extract<47:40>(v14570)
  t625 = extract<39:32>(v14570)
  t626 = extract<31:24>(v14570)
  t627 = extract<23:16>(v14570)
  t628 = extract<15:8>(v14570)
  t629 = extract<63:56>(v14718)
  t630 = extract<55:48>(v14718)
  t631 = extract<47:40>(v14718)
  t632 = extract<39:32>(v14718)
  t633 = extract<31:24>(v14718)
  t634 = extract<23:16>(v14718)
  t635 = extract<15:8>(v14718)
  t636 = extract<31:0>(v14860)
  t637 = -(v14907)
  t638 = extract<63:56>(v14564)
  t639 = extract<55:48>(v14564)
  t640 = extract<47:40>(v14564)
  t641 = extract<39:32>(v14564)
  t642 = extract<31:24>(v14564)
  t643 = extract<23:16>(v14564)
  t644 = extract<15:8>(v14564)
  t645 = extract<7:0>(v14988)
  t646 = (0x2 * extract<7:0>(v14988))
  t647 = (0x3 * extract<7:0>(v14988))
  t648 = (0x4 * extract<7:0>(v14988))
  t649 = (0x5 * extract<7:0>(v14988))
  t650 = (0x6 * extract<7:0>(v14988))
  t651 = (0x7 * extract<7:0>(v14988))
  t652 = (0x8 * extract<7:0>(v14988))
  t653 = (0x9 * extract<7:0>(v14988))
  t654 = (0xa * extract<7:0>(v14988))
  t655 = (0xb * extract<7:0>(v14988))
  t656 = (0xc * extract<7:0>(v14988))
  t657 = (0xd * extract<7:0>(v14988))
  t658 = (0xe * extract<7:0>(v14988))
  t659 = (0xf * extract<7:0>(v14988))
  t660 = (0x10 * extract<7:0>(v14988))
  t661 = (0x11 * extract<7:0>(v14988))
  t662 = (0x12 * extract<7:0>(v14988))
  t663 = (0x13 * extract<7:0>(v14988))
  t664 = (0x14 * extract<7:0>(v14988))
  t665 = (0x15 * extract<7:0>(v14988))
  t666 = (0x16 * extract<7:0>(v14988))
  t667 = (0x17 * extract<7:0>(v14988))
  t668 = (0x18 * extract<7:0>(v14988))
  t669 = (0x19 * extract<7:0>(v14988))
  t670 = (0x1a * extract<7:0>(v14988))
  t671 = (0x1b * extract<7:0>(v14988))
  t672 = (0x1c * extract<7:0>(v14988))
  t673 = (0x1d * extract<7:0>(v14988))
  t674 = (0x1e * extract<7:0>(v14988))
  t675 = (0x1f * extract<7:0>(v14988))
  t676 = (0x20 * extract<7:0>(v14988))
  t677 = (0x21 * extract<7:0>(v14988))
  t678 = (0x22 * extract<7:0>(v14988))
  t679 = (0x23 * extract<7:0>(v14988))
  t680 = (0x24 * extract<7:0>(v14988))
  t681 = (0x25 * extract<7:0>(v14988))
  t682 = (0x26 * extract<7:0>(v14988))
  t683 = (0x27 * extract<7:0>(v14988))
  t684 = (0x28 * extract<7:0>(v14988))
  t685 = (0x29 * extract<7:0>(v14988))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18005f269: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805b7652: mov rbp, rsp
    rbp = v2770;

    // 0x1805b765c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1805b7664: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1805b766d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1805b7676: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1805b767f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1805b7687: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1805b76c6: mov rsi, rax
    rsi = v2844;

    // 0x1805b76dc: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1805b76ec: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1805b76f8: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x1805b7707: mov r13, qword ptr [r12 + 0xb8]
    r13 = v2054;

    // 0x1805b7716: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1805b7722: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1805b7739: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x1805b7748: mov r10, qword ptr [r12 + 0x138]
    r10 = v2053;

    // 0x1805b7750: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1805b7811: mov r9, qword ptr [rbp - 0x28]
    r9 = v2805;

    // 0x1805b7884: mov r13, r10
    r13 = v3354;

    // 0x1805b78aa: setb r14b
    r14 = t1;

    // 0x1805b78b2: mov r10, rcx
    r10 = v2890;

    // 0x1805b78b5: sub r10, rdi
    r10 = t2;

    // 0x1805b78b8: mov r11, r10
    r11 = v3406;

    // 0x1805b78bb: sub r11, r9
    r11 = t3;

    // 0x1805b78c8: add r15, r11
    r15 = t4;

    // 0x1805b78cb: mov r11d, r14d
    r11 = t5;

    // 0x1805b78ce: or r11b, r13b
    r11 = t6;

    // 0x1805b78d9: mov r11, rax
    r11 = v2844;

    // 0x1805b78dc: sub r11, rdi
    r11 = t7;

    // 0x1805b78f3: add r12, r11
    r12 = t8;

    // 0x1805b78f6: sub r12, r9
    r12 = t9;

    // 0x1805b78f9: sub r12, r15
    r12 = v3488;

    // 0x1805b7906: add r13, r12
    r13 = t10;

    // 0x1805b7909: add r9, rdi
    r9 = t11;

    // 0x1805b790c: add r9, r15
    r9 = v3514;

    // 0x1805b7913: add r9, r13
    r9 = v3522;

    // 0x1805b7931: sub r10, r9
    r10 = t12;

    // 0x1805b793e: add r12, r10
    r12 = t13;

    // 0x1805b7952: add r10, r11
    r10 = t14;

    // 0x1805b7955: sub r10, r9
    r10 = t15;

    // 0x1805b7958: sub r10, r12
    r10 = v3594;

    // 0x1805b7965: add r11, r10
    r11 = t16;

    // 0x1805b7968: add r9, rdi
    r9 = t17;

    // 0x1805b796b: add r9, r12
    r9 = v3620;

    // 0x1805b7972: add r9, r11
    r9 = v3628;

    // 0x1805b79d7: mov r10, qword ptr [rbp - 0x60]
    r10 = v2831;

    // 0x1805b79f2: mov r11, rax
    r11 = v2844;

    // 0x1805b7a25: mov r12, qword ptr [rbp - 0x50]
    r12 = v2976;

    // 0x1805b7a4e: mov rax, qword ptr [rbp - 0x10]
    rax = v2818;

    // 0x1805b7aad: mov r9, r12
    r9 = v3816;

    // 0x1805b7ab0: xor r9, rsi
    r9 = t18;

    // 0x1805b7ab3: imul r9, rsi
    r9 = t19;

    // 0x1805b7ab7: mov rcx, r9
    rcx = v3976;

    // 0x1805b7aba: shr rcx, 0x3c
    rcx = t20;

    // 0x1805b7abe: mov rdi, r9
    rdi = v3976;

    // 0x1805b7ac1: shr rdi, 0x20
    rdi = t21;

    // 0x1805b7ac5: shr rdi, cl
    rdi = t22;

    // 0x1805b7ad2: mov r11, r12
    r11 = v3816;

    // 0x1805b7ad5: xor r11, r10
    r11 = t23;

    // 0x1805b7ad8: imul r11, r10
    r11 = t24;

    // 0x1805b7adc: mov rcx, r11
    rcx = v4016;

    // 0x1805b7adf: shr rcx, 0x3c
    rcx = t25;

    // 0x1805b7ae3: mov rax, r11
    rax = v4016;

    // 0x1805b7ae6: shr rax, 0x20
    rax = t26;

    // 0x1805b7aea: shr rax, cl
    rax = t27;

    // 0x1805b7aed: xor rdi, r9
    rdi = t28;

    // 0x1805b7af0: imul rdi, rsi
    rdi = t29;

    // 0x1805b7af4: xor rax, r11
    rax = t30;

    // 0x1805b7af7: imul rax, r10
    rax = t31;

    // 0x1805b7afb: xor rdi, rax
    rdi = t32;

    // 0x1805b7b08: add rsi, rdi
    rsi = t33;

    // 0x1805b7b15: mov r9, r12
    r9 = v3816;

    // 0x1805b7b18: xor r9, rdi
    r9 = t34;

    // 0x1805b7b1b: imul r9, rdi
    r9 = t35;

    // 0x1805b7b1f: mov rcx, r9
    rcx = v4095;

    // 0x1805b7b22: shr rcx, 0x3c
    rcx = t36;

    // 0x1805b7b26: mov r10, r9
    r10 = v4095;

    // 0x1805b7b29: shr r10, 0x20
    r10 = t37;

    // 0x1805b7b2d: shr r10, cl
    r10 = t38;

    // 0x1805b7b30: xor r10, r9
    r10 = t39;

    // 0x1805b7b33: imul r10, rdi
    r10 = t40;

    // 0x1805b7b37: xor r10, rax
    r10 = t41;

    // 0x1805b7b44: xor r9, r10
    r9 = t42;

    // 0x1805b7b51: mov r10, r12
    r10 = v3816;

    // 0x1805b7b54: xor r10, rdi
    r10 = t43;

    // 0x1805b7b57: imul r10, rdi
    r10 = t44;

    // 0x1805b7b5b: mov rcx, r10
    rcx = v4162;

    // 0x1805b7b5e: shr rcx, 0x3c
    rcx = t45;

    // 0x1805b7b62: mov r11, r10
    r11 = v4162;

    // 0x1805b7b65: shr r11, 0x20
    r11 = t46;

    // 0x1805b7b69: shr r11, cl
    r11 = t47;

    // 0x1805b7b6c: xor r11, r10
    r11 = t48;

    // 0x1805b7b6f: imul r11, rdi
    r11 = t49;

    // 0x1805b7b73: xor r11, rax
    r11 = t50;

    // 0x1805b7b80: xor rcx, r11
    rcx = t51;

    // 0x1805b7b85: or rcx, r9
    rcx = t52;

    // 0x1805b7b88: sete dil
    rdi = t53;

    // 0x1805b7b96: mov r10, r12
    r10 = v3816;

    // 0x1805b7b99: xor r10, r9
    r10 = t54;

    // 0x1805b7b9c: imul r10, r9
    r10 = t55;

    // 0x1805b7ba0: mov rcx, r10
    rcx = v4245;

    // 0x1805b7ba3: shr rcx, 0x3c
    rcx = t56;

    // 0x1805b7ba7: mov r11, r10
    r11 = v4245;

    // 0x1805b7baa: shr r11, 0x20
    r11 = t57;

    // 0x1805b7bae: shr r11, cl
    r11 = t58;

    // 0x1805b7bb1: xor r11, r10
    r11 = t59;

    // 0x1805b7bb4: imul r11, r9
    r11 = t60;

    // 0x1805b7bb8: xor r11, rax
    r11 = t61;

    // 0x1805b7bcb: sete r14b
    r14 = t62;

    // 0x1805b7bcf: and r14d, edi
    r14 = t63;

    // 0x1805b7bdc: mov r9, r15
    r9 = v3544;

    // 0x1805b7bdf: xor r9, rdi
    r9 = v4319;

    // 0x1805b7be6: mov rcx, r9
    rcx = v4330;

    // 0x1805b7bed: mov rax, r9
    rax = v4330;

    // 0x1805b7bf7: imul r14, rsi
    r14 = t64;

    // 0x1805b7c0c: mov rdi, r15
    rdi = v3544;

    // 0x1805b7c0f: xor rdi, rsi
    rdi = v4374;

    // 0x1805b7c16: mov rcx, rdi
    rcx = v4385;

    // 0x1805b7c1d: mov r9, rdi
    r9 = v4385;

    // 0x1805b7c48: mov r9, r15
    r9 = v3544;

    // 0x1805b7c4b: xor r9, rdi
    r9 = v4441;

    // 0x1805b7c52: mov rcx, r9
    rcx = v4452;

    // 0x1805b7c59: mov r10, r9
    r10 = v4452;

    // 0x1805b7c98: sub r10, r14
    r10 = t65;

    // 0x1805b7c9b: add r10, 0x2d996
    r10 = t66;

    // 0x1805b7ca2: imul r10, rdi
    r10 = v4551;

    // 0x1805b7cb7: mov r11, r15
    r11 = v3544;

    // 0x1805b7cba: xor r11, rdi
    r11 = v4572;

    // 0x1805b7cc1: mov rcx, r11
    rcx = v4583;

    // 0x1805b7cc8: mov r12, r11
    r12 = v4583;

    // 0x1805b7cf2: mov r9, rsi
    r9 = v4654;

    // 0x1805b7cff: mov r11, r15
    r11 = v3544;

    // 0x1805b7d02: xor r11, rdi
    r11 = v4658;

    // 0x1805b7d09: mov rcx, r11
    rcx = v4669;

    // 0x1805b7d10: mov rsi, r11
    rsi = v4669;

    // 0x1805b7d20: mov r12, r9
    r12 = v4700;

    // 0x1805b7d34: mov rax, qword ptr [rbp - 0x18]
    rax = v2792;

    // 0x1805b7d38: add rax, r14
    rax = t67;

    // 0x1805b7d3f: add r14, r10
    r14 = t68;

    // 0x1805b7d42: sub rsi, r14
    rsi = t69;

    // 0x1805b7d4f: mov r9, qword ptr [rbp - 0x28]
    r9 = v2805;

    // 0x1805b7d53: mov rdi, r9
    rdi = v4777;

    // 0x1805b7d56: xor rdi, rax
    rdi = t70;

    // 0x1805b7d59: imul rdi, rax
    rdi = t71;

    // 0x1805b7d5d: mov rcx, rdi
    rcx = v4788;

    // 0x1805b7d60: shr rcx, 0x3c
    rcx = t72;

    // 0x1805b7d64: mov rdx, rdi
    rdx = v4788;

    // 0x1805b7d67: shr rdx, 0x20
    rdx = t73;

    // 0x1805b7d6b: shr rdx, cl
    rdx = t74;

    // 0x1805b7d78: add r13, rsi
    r13 = t75;

    // 0x1805b7d7b: xor rdx, rdi
    rdx = t76;

    // 0x1805b7d7e: imul rdx, rax
    rdx = t77;

    // 0x1805b7d8c: mov rdi, r9
    rdi = v4777;

    // 0x1805b7d8f: xor rdi, rsi
    rdi = t78;

    // 0x1805b7d92: imul rdi, rsi
    rdi = t79;

    // 0x1805b7d96: mov rcx, rdi
    rcx = v4849;

    // 0x1805b7d99: shr rcx, 0x3c
    rcx = t80;

    // 0x1805b7d9d: mov rax, rdi
    rax = v4849;

    // 0x1805b7da0: shr rax, 0x20
    rax = t81;

    // 0x1805b7da4: shr rax, cl
    rax = t82;

    // 0x1805b7da7: xor rax, rdi
    rax = t83;

    // 0x1805b7daa: imul rax, rsi
    rax = t84;

    // 0x1805b7dae: xor rdx, rax
    rdx = t85;

    // 0x1805b7dbb: mov rdi, r9
    rdi = v4777;

    // 0x1805b7dbe: xor rdi, rsi
    rdi = t86;

    // 0x1805b7dc1: imul rdi, rsi
    rdi = t87;

    // 0x1805b7dc5: mov rcx, rdi
    rcx = v4907;

    // 0x1805b7dc8: shr rcx, 0x3c
    rcx = t88;

    // 0x1805b7dcc: mov r11, rdi
    r11 = v4907;

    // 0x1805b7dcf: shr r11, 0x20
    r11 = t89;

    // 0x1805b7dd3: shr r11, cl
    r11 = t90;

    // 0x1805b7de0: xor rcx, rdx
    rcx = t91;

    // 0x1805b7de3: xor r11, rdi
    r11 = t92;

    // 0x1805b7de6: imul r11, rsi
    r11 = t93;

    // 0x1805b7dea: xor r11, rax
    r11 = t94;

    // 0x1805b7df7: xor rdx, r11
    rdx = t95;

    // 0x1805b7dfa: or rdx, rcx
    rdx = t96;

    // 0x1805b7e07: mov rdi, r9
    rdi = v4777;

    // 0x1805b7e0a: xor rdi, rsi
    rdi = t97;

    // 0x1805b7e0d: imul rdi, rsi
    rdi = t98;

    // 0x1805b7e11: mov rcx, rdi
    rcx = v4990;

    // 0x1805b7e14: shr rcx, 0x3c
    rcx = t99;

    // 0x1805b7e18: mov r11, rdi
    r11 = v4990;

    // 0x1805b7e1b: shr r11, 0x20
    r11 = t100;

    // 0x1805b7e1f: shr r11, cl
    r11 = t101;

    // 0x1805b7e22: xor r11, rdi
    r11 = t102;

    // 0x1805b7e25: imul r11, rsi
    r11 = t103;

    // 0x1805b7e29: xor r11, rax
    r11 = t104;

    // 0x1805b7e36: xor rcx, r11
    rcx = t105;

    // 0x1805b7e47: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3354;

    // 0x1805b7e4e: add r14, r13
    r14 = v4759;

    // 0x1805b7e5b: sub r11, r14
    r11 = t106;

    // 0x1805b7e6a: mov r12, r11
    r12 = v5103;

    // 0x1805b7e6f: or rcx, rdx
    rcx = t107;

    // 0x1805b7e72: sete sil
    rsi = t108;

    // 0x1805b7e78: mov r11, rdi
    r11 = v5125;

    // 0x1805b7e85: xor r9, rsi
    r9 = t109;

    // 0x1805b7e88: imul r9, rsi
    r9 = t110;

    // 0x1805b7e8c: mov rcx, r9
    rcx = v5143;

    // 0x1805b7e8f: shr rcx, 0x3c
    rcx = t111;

    // 0x1805b7e93: mov rdx, r9
    rdx = v5143;

    // 0x1805b7e96: shr rdx, 0x20
    rdx = t112;

    // 0x1805b7e9a: shr rdx, cl
    rdx = t113;

    // 0x1805b7e9d: xor rdx, r9
    rdx = t114;

    // 0x1805b7ea0: imul rdx, rsi
    rdx = t115;

    // 0x1805b7ea4: xor rdx, rax
    rdx = t116;

    // 0x1805b7ea7: mov rax, rdx
    rax = v5183;

    // 0x1805b7eaa: mov r9, r14
    r9 = v5072;

    // 0x1805b7eb1: sub rax, r14
    rax = t117;

    // 0x1805b7eb4: sub rax, r12
    rax = v5205;

    // 0x1805b7ec8: add r14, rax
    r14 = t118;

    // 0x1805b7ed5: mov rdi, r15
    rdi = v3544;

    // 0x1805b7ed8: xor rdi, rax
    rdi = v5242;

    // 0x1805b7edf: mov rcx, rdi
    rcx = v5253;

    // 0x1805b7ee6: mov rsi, rdi
    rsi = v5253;

    // 0x1805b7ef0: mov rcx, r14
    rcx = v5234;

    // 0x1805b7efe: mov r14, r11
    r14 = v5132;

    // 0x1805b7f0c: lea rcx, [r9 + r11]
    rcx = v5192;

    // 0x1805b7f1a: sub r9, rcx
    r9 = t119;

    // 0x1805b7f2e: mov r11, r15
    r11 = v3544;

    // 0x1805b7f31: xor r11, rdi
    r11 = v5337;

    // 0x1805b7f38: mov rcx, r11
    rcx = v5348;

    // 0x1805b7f3f: mov rax, r11
    rax = v5348;

    // 0x1805b7f6a: mov r11, r15
    r11 = v3544;

    // 0x1805b7f6d: xor r11, rsi
    r11 = v5404;

    // 0x1805b7f74: mov rcx, r11
    rcx = v5415;

    // 0x1805b7f7b: mov r12, r11
    r12 = v5415;

    // 0x1805b7fc6: mov r11, r15
    r11 = v3544;

    // 0x1805b7fc9: xor r11, rdi
    r11 = v5524;

    // 0x1805b7fd0: mov rcx, r11
    rcx = v5535;

    // 0x1805b7fd7: mov rbx, r11
    rbx = v5535;

    // 0x1805b8023: mov rbx, r15
    rbx = v3544;

    // 0x1805b8031: mov r12, r15
    r12 = v3544;

    // 0x1805b803e: xor r12, r13
    r12 = v5643;

    // 0x1805b8045: mov rcx, r12
    rcx = v5652;

    // 0x1805b804c: mov r15, r12
    r15 = v5652;

    // 0x1805b806d: mov rcx, rax
    rcx = v5701;

    // 0x1805b807e: add rax, rdx
    rax = t120;

    // 0x1805b8081: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x1805b8095: imul rcx, qword ptr [rbp - 0x40]
    rcx = v5743;

    // 0x1805b80aa: mov r12, qword ptr [rbp - 0x38]
    r12 = v5090;

    // 0x1805b80b2: mov r13, r8
    r13 = v5755;

    // 0x1805b80b5: sub r13, r9
    r13 = v5779;

    // 0x1805b80b8: add rax, r13
    rax = t121;

    // 0x1805b80bb: mov rdx, r14
    rdx = v5299;

    // 0x1805b80c6: add r9, rax
    r9 = v5810;

    // 0x1805b80c9: sub r8, r9
    r8 = v5755;

    // 0x1805b80d9: sub r13, rax
    r13 = v5781;

    // 0x1805b80dc: mov r8, qword ptr [rbp - 0x10]
    r8 = v5480;

    // 0x1805b80e8: sub r13, r11
    r13 = v5840;

    // 0x1805b80fb: sub r15, qword ptr [rbp - 0x80]
    r15 = t122;

    // 0x1805b80ff: sub r15, qword ptr [rbp - 0x88]
    r15 = v5891;

    // 0x1805b8106: sub r15, qword ptr [rbp - 0x90]
    r15 = v5899;

    // 0x1805b810d: mov rax, qword ptr [rbp - 0x78]
    rax = v5493;

    // 0x1805b8111: sub r15, rax
    r15 = v5907;

    // 0x1805b811e: add r13, r15
    r13 = t123;

    // 0x1805b8121: add r10, qword ptr [rbp - 0x48]
    r10 = t124;

    // 0x1805b8125: add r10, qword ptr [rbp - 0xa0]
    r10 = v5935;

    // 0x1805b812c: add r10, qword ptr [rbp - 0x98]
    r10 = v5943;

    // 0x1805b8133: add r10, rax
    r10 = v5951;

    // 0x1805b8140: add rax, r10
    rax = t125;

    // 0x1805b8143: mov r14, qword ptr [rbp - 0x30]
    r14 = v5598;

    // 0x1805b814b: add rax, r13
    rax = v5969;

    // 0x1805b814e: mov r13, rax
    r13 = v5983;

    // 0x1805b8155: add rbx, qword ptr [rbp - 0x28]
    rbx = v2805;

    // 0x1805b8159: mov al, byte ptr [rbp - 2]
    rax = t126;

    // 0x1805b815c: or al, byte ptr [rbp - 1]
    rax = t127;

    // 0x1805b8167: mov r15, r10
    r15 = v6023;

    // 0x1805b816a: or r15, r12
    r15 = v5773;

    // 0x1805b816d: or r15, rdx
    r15 = v5797;

    // 0x1805b8170: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4700;

    // 0x1805b8177: or r15, r12
    r15 = v6046;

    // 0x1805b817e: add rdi, r15
    rdi = v6055;

    // 0x1805b8181: sub rsi, r15
    rsi = v5637;

    // 0x1805b8184: sub rbx, r15
    rbx = v6004;

    // 0x1805b818b: add rdi, rsi
    rdi = v6083;

    // 0x1805b818e: sub rbx, rsi
    rbx = v6075;

    // 0x1805b8195: add rbx, rdi
    rbx = v6087;

    // 0x1805b8198: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2673;

    // 0x1805b81b0: mov rax, qword ptr [rbp - 0x58]
    rax = v2937;

    // 0x1805b81b4: imul rsi, rax
    rsi = t128;

    // 0x1805b81bc: add rsi, rax
    rsi = v6141;

    // 0x1805b81d0: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2950;

    // 0x1805b81d7: imul rsi, r15
    rsi = t129;

    // 0x1805b81db: mov rax, qword ptr [rbp - 0xb0]
    rax = v3650;

    // 0x1805b81e2: sub r15, rax
    r15 = v6172;

    // 0x1805b81e5: or r10, r12
    r10 = v6046;

    // 0x1805b81ec: sub rsi, rax
    rsi = v6174;

    // 0x1805b81ef: sub rsi, r10
    rsi = v6199;

    // 0x1805b81fc: add rdi, rsi
    rdi = t130;

    // 0x1805b8203: sub r15, r10
    r15 = v6180;

    // 0x1805b8206: mov r14, qword ptr [rbp - 0x38]
    r14 = v5090;

    // 0x1805b820e: add r13, rdi
    r13 = v6237;

    // 0x1805b8211: sub r15, rdi
    r15 = v6227;

    // 0x1805b821e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4523;

    // 0x1805b8222: imul rsi, rdx
    rsi = v6257;

    // 0x1805b8230: imul rdx, rax
    rdx = v6265;

    // 0x1805b8245: sub rdx, rdi
    rdx = v6267;

    // 0x1805b8259: sub rdx, r10
    rdx = v6285;

    // 0x1805b8269: mov r12, qword ptr [rbp - 0x20]
    r12 = v5299;

    // 0x1805b8271: or r12, qword ptr [rbp - 0x10]
    r12 = v5480;

    // 0x1805b8275: mov r14, qword ptr [rbp - 0x30]
    r14 = v5598;

    // 0x1805b8279: or r12, r14
    r12 = v6338;

    // 0x1805b8280: add r15, r13
    r15 = v6241;

    // 0x1805b8292: mov rax, qword ptr [rbp - 0xe8]
    rax = v2920;

    // 0x1805b8299: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2963;

    // 0x1805b82a0: sub r12, rax
    r12 = t131;

    // 0x1805b82ab: or r15, r14
    r15 = v6393;

    // 0x1805b82ae: imul r12, r15
    r12 = v6383;

    // 0x1805b82b2: add r12, rax
    r12 = t132;

    // 0x1805b82c6: mov rax, qword ptr [rbp - 0xb8]
    rax = v2844;

    // 0x1805b82f9: imul rax, r15
    rax = v6446;

    // 0x1805b8307: mov rax, qword ptr [rbp - 0xd8]
    rax = v2991;

    // 0x1805b830e: mov r12, qword ptr [rbp - 0x58]
    r12 = v2937;

    // 0x1805b8312: sub rax, r12
    rax = t133;

    // 0x1805b8315: imul rax, r15
    rax = v6491;

    // 0x1805b8319: add rax, r12
    rax = t134;

    // 0x1805b8323: mov rax, qword ptr [rbp - 0x50]
    rax = v2976;

    // 0x1805b8327: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3004;

    // 0x1805b832e: sub r12, rax
    r12 = t135;

    // 0x1805b8331: imul r12, r15
    r12 = v6526;

    // 0x1805b8335: add r12, rax
    r12 = t136;

    // 0x1805b8343: add rcx, r9
    rcx = v6557;

    // 0x1805b8346: add rcx, qword ptr [rbp - 0x68]
    rcx = v6565;

    // 0x1805b835b: add rax, r11
    rax = v6583;

    // 0x1805b836f: mov r9, qword ptr [rbp - 0x60]
    r9 = v2831;

    // 0x1805b8376: add rax, qword ptr [rbp - 0x48]
    rax = t137;

    // 0x1805b8381: sub rdx, rbx
    rdx = v6307;

    // 0x1805b8396: sub rdx, rax
    rdx = v6645;

    // 0x1805b83ad: add rsi, rdi
    rsi = v6689;

    // 0x1805b83b0: add rsi, r10
    rsi = v6697;

    // 0x1805b83b3: add rsi, rbx
    rsi = v6705;

    // 0x1805b83b6: add rsi, rax
    rsi = v6713;

    // 0x1805b83b9: add rsi, rcx
    rsi = v6721;

    // 0x1805b83c9: add rax, qword ptr [rbp - 0x18]
    rax = t138;

    // 0x1805b83cd: mov r12, r8
    r12 = v6115;

    // 0x1805b83d7: pop rbp
    rbp = v2057;

    // 0x180b13cfc: mov rbp, rsp
    rbp = v6770;

    // 0x180b13d06: mov rax, qword ptr [r12 + 8]
    rax = v6107;

    // 0x180b13d36: mov rax, rcx
    rax = v6818;

    // 0x180b13d39: mov rdi, rcx
    rdi = v6818;

    // 0x180b13d51: mov r10, rax
    r10 = v6848;

    // 0x180b13d63: or r11, rcx
    r11 = v6837;

    // 0x180b13d66: mov r15, rdi
    r15 = v6846;

    // 0x180b13d69: mov rax, rdi
    rax = v6846;

    // 0x180b13d88: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v6351;

    // 0x180b13da1: or r11, rcx
    r11 = v7000;

    // 0x180b13db5: mov rcx, rdi
    rcx = v6989;

    // 0x180b13dc5: mov r8, rcx
    r8 = v7037;

    // 0x180b13dc8: mov rax, rcx
    rax = v7037;

    // 0x180b13dfc: or r13, r9
    r13 = v7141;

    // 0x180b13e05: mov r9, rax
    r9 = v7066;

    // 0x180b13e5c: or r13, r8
    r13 = v7289;

    // 0x180b13e69: mov r9, r13
    r9 = v7305;

    // 0x180b13e6c: xor r9, r8
    r9 = v7312;

    // 0x180b13e73: mov rcx, r9
    rcx = v7323;

    // 0x180b13e7a: mov rdi, r9
    rdi = v7323;

    // 0x180b13e95: mov r9, r13
    r9 = v7305;

    // 0x180b13e98: xor r9, r8
    r9 = v7363;

    // 0x180b13e9f: mov rcx, r9
    rcx = v7374;

    // 0x180b13ea6: mov rax, r9
    rax = v7374;

    // 0x180b13ed1: mov r9, r13
    r9 = v7305;

    // 0x180b13ed8: xor r9, rdi
    r9 = v7430;

    // 0x180b13edf: mov rcx, r9
    rcx = v7452;

    // 0x180b13ee6: mov r10, r9
    r10 = v7452;

    // 0x180b13f0d: or rcx, r8
    rcx = v7423;

    // 0x180b13f1e: mov r9, r13
    r9 = v7305;

    // 0x180b13f21: xor r9, r8
    r9 = v7535;

    // 0x180b13f28: mov rcx, r9
    rcx = v7546;

    // 0x180b13f2f: mov r10, r9
    r10 = v7546;

    // 0x180b13f5e: imul r12, rax
    r12 = v7027;

    // 0x180b13f66: mov rax, qword ptr [rbp - 0xa8]
    rax = v6755;

    // 0x180b13f6d: mov rdx, qword ptr [rax + 0x198]
    rdx = v6595;

    // 0x180b13fc8: mov rdx, rax
    rdx = v7701;

    // 0x180b13fe3: mov r13, rdx
    r13 = v7736;

    // 0x180b13fed: mov r9, r8
    r9 = v7776;

    // 0x180b13ff4: or rdi, r9
    rdi = v7727;

    // 0x180b13ff7: mov rdx, rax
    rdx = v7701;

    // 0x180b13ffa: mov r11, rax
    r11 = v7701;

    // 0x180b14034: or rdi, r9
    rdi = v7880;

    // 0x180b14065: mov r14, rcx
    r14 = v7916;

    // 0x180b14094: or r11, r15
    r11 = v8009;

    // 0x180b140e5: mov rcx, r11
    rcx = v8016;

    // 0x180b140f5: or rcx, r14
    rcx = v8155;

    // 0x180b14102: mov rbx, rcx
    rbx = v8173;

    // 0x180b14105: mov rax, rcx
    rax = v8173;

    // 0x180b14108: xor rbx, r11
    rbx = v8180;

    // 0x180b1410f: mov rcx, rbx
    rcx = v8193;

    // 0x180b14116: mov r8, rbx
    r8 = v8193;

    // 0x180b14131: mov rbx, rax
    rbx = v8184;

    // 0x180b14134: mov r14, rax
    r14 = v8184;

    // 0x180b14137: xor rbx, r11
    rbx = v8233;

    // 0x180b1413e: mov rcx, rbx
    rcx = v8246;

    // 0x180b14145: mov rax, rbx
    rax = v8246;

    // 0x180b14159: mov r15, rax
    r15 = v8282;

    // 0x180b14173: mov rax, r14
    rax = v8237;

    // 0x180b1417d: mov rbx, r14
    rbx = v8237;

    // 0x180b14180: xor rbx, r8
    rbx = v8304;

    // 0x180b14187: mov rcx, rbx
    rcx = v8328;

    // 0x180b1418e: mov r14, rbx
    r14 = v8328;

    // 0x180b141b8: or rcx, r11
    rcx = v8297;

    // 0x180b141c8: mov r11, rax
    r11 = v8306;

    // 0x180b141cb: xor r11, r8
    r11 = v8411;

    // 0x180b141d2: mov rcx, r11
    rcx = v8422;

    // 0x180b141d9: mov r14, r11
    r14 = v8422;

    // 0x180b14208: imul r9, rax
    r9 = v7896;

    // 0x180b1420c: add r9, rdi
    r9 = v8501;

    // 0x180b1420f: mov rax, qword ptr [rbp - 0x68]
    rax = v7625;

    // 0x180b14213: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7007;

    // 0x180b14222: mov rax, qword ptr [rbp - 0xa8]
    rax = v6755;

    // 0x180b14229: mov rdx, qword ptr [rax]
    rdx = v5991;

    // 0x180b14233: mov rdx, qword ptr [rax + 0x38]
    rdx = v2050;

    // 0x180b1423e: mov rdx, qword ptr [rax + 0x50]
    rdx = v2234;

    // 0x180b14249: mov rdx, qword ptr [rax + 0x78]
    rdx = v2048;

    // 0x180b14254: mov rdx, qword ptr [rax + 0x80]
    rdx = v6151;

    // 0x180b14262: mov rdx, qword ptr [rax + 0xb8]
    rdx = v6411;

    // 0x180b14270: mov rdx, qword ptr [rax + 0xc0]
    rdx = v6468;

    // 0x180b1427b: mov rdx, qword ptr [rax + 0xc8]
    rdx = v2051;

    // 0x180b14289: mov rdx, qword ptr [rax + 0xf0]
    rdx = v2247;

    // 0x180b14297: mov rdx, qword ptr [rax + 0xf8]
    rdx = v6503;

    // 0x180b142a5: mov rdx, qword ptr [rax + 0x120]
    rdx = v6538;

    // 0x180b142b3: mov rdx, qword ptr [rax + 0x138]
    rdx = v2053;

    // 0x180b142c1: mov rdx, qword ptr [rax + 0x170]
    rdx = v2411;

    // 0x180b142cc: mov rsi, qword ptr [rax + 0x178]
    rsi = v2057;

    // 0x180b142d3: mov rdx, qword ptr [r9 + rcx]
    rdx = v3650;

    // 0x180b142e1: mov r9, rdx
    r9 = v8710;

    // 0x180b142e4: xor r9, r8
    r9 = v8712;

    // 0x180b142eb: mov rcx, r9
    rcx = v8723;

    // 0x180b142f2: mov rdi, r9
    rdi = v8723;

    // 0x180b1430d: mov r11, rdx
    r11 = v8710;

    // 0x180b14310: xor r11, r9
    r11 = v8763;

    // 0x180b14317: mov rcx, r11
    rcx = v8774;

    // 0x180b1431e: mov r8, r11
    r8 = v8774;

    // 0x180b1433c: mov r11, rdx
    r11 = v8710;

    // 0x180b1433f: xor r11, r9
    r11 = v8821;

    // 0x180b14346: mov rcx, r11
    rcx = v8832;

    // 0x180b1434d: mov rbx, r11
    rbx = v8832;

    // 0x180b14388: mov r11, rdx
    r11 = v8710;

    // 0x180b1438b: xor r11, r9
    r11 = v8904;

    // 0x180b14392: mov rcx, r11
    rcx = v8915;

    // 0x180b14399: mov rbx, r11
    rbx = v8915;

    // 0x180b143c4: mov r10, qword ptr [rbp - 0x10]
    r10 = v6792;

    // 0x180b143d3: add rcx, rax
    rcx = v8979;

    // 0x180b143dc: mov r8, rdx
    r8 = v8710;

    // 0x180b143e3: mov r9, rdx
    r9 = v8710;

    // 0x180b14463: mov r9, rdx
    r9 = v8710;

    // 0x180b1448e: or r11, qword ptr [rbp - 0x38]
    r11 = v9255;

    // 0x180b14492: imul r11, rcx
    r11 = v8981;

    // 0x180b144a0: mov rcx, r10
    rcx = v8973;

    // 0x180b144a7: mov r10, rax
    r10 = v9283;

    // 0x180b144c9: mov rax, rdx
    rax = v8710;

    // 0x180b144cc: xor rax, rbx
    rax = v9306;

    // 0x180b144d3: mov rcx, rax
    rcx = v9317;

    // 0x180b144da: mov r8, rax
    r8 = v9317;

    // 0x180b144f1: mov r13, rdx
    r13 = v8710;

    // 0x180b144f4: xor r13, r15
    r13 = v9353;

    // 0x180b144fb: mov rcx, r13
    rcx = v9364;

    // 0x180b14502: mov rax, r13
    rax = v9364;

    // 0x180b14524: mov r15, rdx
    r15 = v8710;

    // 0x180b14527: xor r15, rbx
    r15 = v9415;

    // 0x180b1452e: mov rcx, r15
    rcx = v9426;

    // 0x180b14535: mov r13, r15
    r13 = v9426;

    // 0x180b14570: mov r15, rdx
    r15 = v8710;

    // 0x180b14573: xor r15, rbx
    r15 = v9498;

    // 0x180b1457a: mov rcx, r15
    rcx = v9509;

    // 0x180b14581: mov r13, r15
    r13 = v9509;

    // 0x180b145a9: add r12, r15
    r12 = v9565;

    // 0x180b145b2: mov rcx, rdx
    rcx = v8710;

    // 0x180b14634: mov r8, qword ptr [rbp - 0x30]
    r8 = v8483;

    // 0x180b1463b: imul rax, r12
    rax = v9567;

    // 0x180b1463f: add rax, r10
    rax = v9841;

    // 0x180b14645: mov r13, qword ptr [rbp - 0xe8]
    r13 = v6846;

    // 0x180b1464c: lea rcx, [r11 + r13]
    rcx = v9275;

    // 0x180b14650: mov r9, qword ptr [rbp - 0x20]
    r9 = v7686;

    // 0x180b14658: mov rax, qword ptr [rax + rcx]
    rax = v3650;

    // 0x180b1466d: mov r12, qword ptr [rbp - 0xa0]
    r12 = v7642;

    // 0x180b14677: sub rsi, r15
    rsi = t139;

    // 0x180b1467a: add rax, rsi
    rax = t140;

    // 0x180b14687: add rcx, rax
    rcx = t141;

    // 0x180b14697: add rax, rsi
    rax = t142;

    // 0x180b146a4: add rdx, rax
    rdx = t143;

    // 0x180b146a7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7607;

    // 0x180b146ab: imul rcx, rdi
    rcx = v9913;

    // 0x180b146af: imul rdx, r8
    rdx = v9940;

    // 0x180b146b3: sub rdx, rcx
    rdx = t144;

    // 0x180b146b6: add rcx, r15
    rcx = t145;

    // 0x180b146ce: add rax, rsi
    rax = t146;

    // 0x180b146db: add rcx, rax
    rcx = t147;

    // 0x180b146eb: add rax, rsi
    rax = t148;

    // 0x180b146f8: add rdx, rax
    rdx = t149;

    // 0x180b146fb: imul rcx, rdi
    rcx = v9999;

    // 0x180b146ff: imul rdx, r8
    rdx = v10026;

    // 0x180b14703: sub rdx, rcx
    rdx = t150;

    // 0x180b14706: mov r10, r15
    r10 = v9565;

    // 0x180b14709: add rcx, r15
    rcx = t151;

    // 0x180b1470c: mov r15, r9
    r15 = v9865;

    // 0x180b14758: mov rax, qword ptr [rbp - 0x28]
    rax = v8617;

    // 0x180b14762: imul rdx, rdi
    rdx = v10138;

    // 0x180b14770: imul rax, r8
    rax = v10169;

    // 0x180b1489b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6848;

    // 0x180b148a2: mov r8, qword ptr [rbp - 0x80]
    r8 = v10150;

    // 0x180b148b1: or rcx, rdx
    rcx = v10621;

    // 0x180b148b9: mov rax, qword ptr [rbp - 0x58]
    rax = v6944;

    // 0x180b148d1: or rcx, rax
    rcx = v10705;

    // 0x180b148ee: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8617;

    // 0x180b148f2: mov rax, rdi
    rax = v10738;

    // 0x180b148fb: imul rdx, qword ptr [rbp - 0x38]
    rdx = v10750;

    // 0x180b14900: mov rax, qword ptr [rbp - 0xf0]
    rax = v7701;

    // 0x180b14914: mov r8, qword ptr [rbp - 0x90]
    r8 = v7736;

    // 0x180b14926: or rax, r8
    rax = v10774;

    // 0x180b1492e: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7822;

    // 0x180b1493c: mov r8, rsi
    r8 = v10840;

    // 0x180b1494c: or rax, r8
    rax = v10851;

    // 0x180b1494f: mov rsi, rdi
    rsi = v10738;

    // 0x180b14968: mov r11, r12
    r11 = v9886;

    // 0x180b1497e: imul rdi, qword ptr [rbp - 0x30]
    rdi = v10920;

    // 0x180b1499b: mov r14, qword ptr [rbp - 0xe0]
    r14 = v8669;

    // 0x180b149a2: mov r9, r14
    r9 = v10955;

    // 0x180b149a5: neg r9
    r9 = t152;

    // 0x180b149bb: mov r8, rcx
    r8 = v10944;

    // 0x180b149be: mov r13, rcx
    r13 = v10944;

    // 0x180b149d9: mov rbx, rsi
    rbx = v11040;

    // 0x180b149e0: or rax, rbx
    rax = v10989;

    // 0x180b149e3: mov r12, r13
    r12 = v10998;

    // 0x180b14a04: mov rdx, r9
    rdx = v10959;

    // 0x180b14a07: sub rdx, r10
    rdx = t153;

    // 0x180b14a0a: add rdx, rax
    rdx = t154;

    // 0x180b14a17: add r15, rdx
    r15 = t155;

    // 0x180b14a21: add r15, rbx
    r15 = v11119;

    // 0x180b14a24: imul r15, qword ptr [rbp - 0x38]
    r15 = v11142;

    // 0x180b14a45: mov r11, r13
    r11 = v10998;

    // 0x180b14a48: mov rax, r13
    rax = v10998;

    // 0x180b14a6c: mov r13, rsi
    r13 = v11245;

    // 0x180b14a73: or rdi, r13
    rdi = v11181;

    // 0x180b14a76: mov r13, rax
    r13 = v11190;

    // 0x180b14a97: sub r9, rcx
    r9 = t156;

    // 0x180b14a9a: add r9, rdi
    r9 = t157;

    // 0x180b14aa7: add rdx, r9
    rdx = t158;

    // 0x180b14ab1: add rdx, rax
    rdx = v11322;

    // 0x180b14ab4: mov r9, qword ptr [rbp - 0x30]
    r9 = v8483;

    // 0x180b14ab8: imul rdx, r9
    rdx = v11345;

    // 0x180b14abf: add rcx, rdx
    rcx = t159;

    // 0x180b14ac2: sub rcx, r15
    rcx = t160;

    // 0x180b14acf: add rax, rcx
    rax = t161;

    // 0x180b14ad2: add r10, r14
    r10 = t162;

    // 0x180b14ad5: add r10, r15
    r10 = t163;

    // 0x180b14ad8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7686;

    // 0x180b14ae0: add r10, rax
    r10 = v11401;

    // 0x180b14af1: mov r15, qword ptr [rbp - 0xa0]
    r15 = v7642;

    // 0x180b14b1c: mov r10, rdx
    r10 = v11409;

    // 0x180b14b23: add rdi, rcx
    rdi = v11478;

    // 0x180b14b26: mov rax, qword ptr [rbp - 0x78]
    rax = v10998;

    // 0x180b14b46: or rax, r8
    rax = v11502;

    // 0x180b14b61: or rax, r12
    rax = v11564;

    // 0x180b14b6e: mov r8, r15
    r8 = v11436;

    // 0x180b14b77: mov rdx, rax
    rdx = v11578;

    // 0x180b14b87: mov r15, qword ptr [rbp - 0x38]
    r15 = v7607;

    // 0x180b14b8b: imul rax, r15
    rax = v11616;

    // 0x180b14ba1: or r14, r11
    r14 = v11622;

    // 0x180b14bb2: or r14, r13
    r14 = v11682;

    // 0x180b14bb5: mov rsi, r14
    rsi = v11696;

    // 0x180b14bc5: mov r11, r8
    r11 = v11587;

    // 0x180b14be3: imul r14, r9
    r14 = v11726;

    // 0x180b14be7: add r14, rsi
    r14 = v11764;

    // 0x180b14bf4: mov r13, r10
    r13 = v11476;

    // 0x180b14c01: mov rbx, qword ptr [rbp - 0x10]
    rbx = v9978;

    // 0x180b14c05: mov r8, rbx
    r8 = v11800;

    // 0x180b14c08: xor r8, rdx
    r8 = v11798;

    // 0x180b14c0f: mov rcx, r8
    rcx = v11811;

    // 0x180b14c16: mov rsi, r8
    rsi = v11811;

    // 0x180b14c20: add r14, rax
    r14 = v11784;

    // 0x180b14c34: mov rdx, rbx
    rdx = v11800;

    // 0x180b14c37: xor rdx, rax
    rdx = v11859;

    // 0x180b14c3e: mov rcx, rdx
    rcx = v11870;

    // 0x180b14c45: mov r8, rdx
    r8 = v11870;

    // 0x180b14c52: mov r10, r8
    r10 = v11899;

    // 0x180b14c5f: mov r8, rbx
    r8 = v11800;

    // 0x180b14c62: xor r8, rdx
    r8 = v11908;

    // 0x180b14c69: mov rcx, r8
    rcx = v11919;

    // 0x180b14c70: mov r9, r8
    r9 = v11919;

    // 0x180b14c7a: mov rcx, r10
    rcx = v11906;

    // 0x180b14cc2: mov r8, rbx
    r8 = v11800;

    // 0x180b14cc5: xor r8, rax
    r8 = v12029;

    // 0x180b14ccc: mov rcx, r8
    rcx = v12040;

    // 0x180b14cd3: mov r9, r8
    r9 = v12040;

    // 0x180b14d0f: mov r9, rbx
    r9 = v11800;

    // 0x180b14d12: xor r9, rdx
    r9 = v12132;

    // 0x180b14d19: mov rcx, r9
    rcx = v12143;

    // 0x180b14d20: mov r8, r9
    r8 = v12143;

    // 0x180b14d4f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v11415;

    // 0x180b14d6e: mov r8, qword ptr [rbp - 0x70]
    r8 = v7305;

    // 0x180b14d72: xor r8, rdx
    r8 = v12235;

    // 0x180b14d79: mov rcx, r8
    rcx = v12246;

    // 0x180b14d80: mov rsi, r8
    rsi = v12246;

    // 0x180b14dad: sub rsi, r10
    rsi = v12317;

    // 0x180b14dbd: imul rdx, r15
    rdx = v12338;

    // 0x180b14dc1: add rdx, r10
    rdx = v12346;

    // 0x180b14dce: mov rax, r9
    rax = v12218;

    // 0x180b14dd1: xor rax, rdi
    rax = v12358;

    // 0x180b14dd8: mov rcx, rax
    rcx = v12369;

    // 0x180b14ddf: mov rsi, rax
    rsi = v12369;

    // 0x180b14df6: mov r10, r9
    r10 = v12218;

    // 0x180b14df9: xor r10, r8
    r10 = v12405;

    // 0x180b14e00: mov rcx, r10
    rcx = v12416;

    // 0x180b14e07: mov rax, r10
    rax = v12416;

    // 0x180b14e29: mov r8, r9
    r8 = v12218;

    // 0x180b14e2c: xor r8, rdi
    r8 = v12467;

    // 0x180b14e33: mov rcx, r8
    rcx = v12478;

    // 0x180b14e3a: mov r10, r8
    r10 = v12478;

    // 0x180b14e87: mov rdi, rsi
    rdi = v12585;

    // 0x180b14ea5: mov r10, r9
    r10 = v12218;

    // 0x180b14ea8: xor r10, r8
    r10 = v12608;

    // 0x180b14eaf: mov rcx, r10
    rcx = v12630;

    // 0x180b14eb6: mov r11, r10
    r11 = v12630;

    // 0x180b14eeb: mov r10, r9
    r10 = v12218;

    // 0x180b14eee: xor r10, r11
    r10 = v12702;

    // 0x180b14ef5: mov rcx, r10
    rcx = v12713;

    // 0x180b14efc: mov r14, r10
    r14 = v12713;

    // 0x180b14f1a: mov rcx, r14
    rcx = v12762;

    // 0x180b14f20: sub rcx, rdi
    rcx = v12782;

    // 0x180b14f30: mov r14, qword ptr [rbp - 0x118]
    r14 = v9819;

    // 0x180b14f37: mov rcx, r13
    rcx = v11796;

    // 0x180b14f3d: mov r13, qword ptr [rbp - 0x30]
    r13 = v8483;

    // 0x180b14f4e: mov rbx, qword ptr [rbp - 0x98]
    rbx = v8237;

    // 0x180b14f55: xor rbx, r10
    rbx = v12828;

    // 0x180b14f5c: mov rcx, rbx
    rcx = v12839;

    // 0x180b14f63: mov r11, rbx
    r11 = v12839;

    // 0x180b14f83: sub rsi, rdi
    rsi = v12585;

    // 0x180b14f86: sub rsi, rax
    rsi = v12892;

    // 0x180b14f90: sub r11, rdi
    r11 = v12912;

    // 0x180b14f93: sub r11, rax
    r11 = v12920;

    // 0x180b14f96: sub r11, rsi
    r11 = v12928;

    // 0x180b14fa6: add rdx, qword ptr [rbp - 0xf8]
    rdx = t164;

    // 0x180b14fad: add rdx, rdi
    rdx = v12954;

    // 0x180b14fb0: add rdx, rax
    rdx = v12962;

    // 0x180b14fb3: add rdx, rsi
    rdx = v12970;

    // 0x180b14fc0: add r15, rdx
    r15 = t165;

    // 0x180b14fc3: mov r10, r13
    r10 = v12821;

    // 0x180b14fca: add r15, rcx
    r15 = v12988;

    // 0x180b14fd4: mov rdi, qword ptr [rbp - 0x158]
    rdi = v8552;

    // 0x180b14fdb: mov r11, qword ptr [rbp - 0xe0]
    r11 = v8669;

    // 0x180b14fe2: sub rdi, r11
    rdi = t166;

    // 0x180b14fe5: mov rax, qword ptr [rbp - 0x10]
    rax = v12288;

    // 0x180b14fed: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10998;

    // 0x180b14ff1: sub rdx, r11
    rdx = t167;

    // 0x180b14ff4: sub rdx, rax
    rdx = v13041;

    // 0x180b14ff7: mov rcx, rdx
    rcx = v13049;

    // 0x180b14ffa: mov rbx, rdx
    rbx = v13049;

    // 0x180b14ffd: mov r13, qword ptr [rbp - 0x38]
    r13 = v7607;

    // 0x180b15001: imul rcx, r13
    rcx = v13057;

    // 0x180b15005: add rax, rcx
    rax = v13063;

    // 0x180b15008: add r11, rax
    r11 = t168;

    // 0x180b1500b: sub rdi, rax
    rdi = t169;

    // 0x180b1500e: neg rax
    rax = t170;

    // 0x180b15011: mov rdx, rax
    rdx = v13091;

    // 0x180b15014: mov r9, qword ptr [rbp - 0x60]
    r9 = v12565;

    // 0x180b1501c: sub rdi, rdx
    rdi = v13083;

    // 0x180b1502b: add r11, rsi
    r11 = v13075;

    // 0x180b1502e: sub rax, rsi
    rax = v13091;

    // 0x180b15031: add rdx, rcx
    rdx = v13063;

    // 0x180b15034: mov rcx, rbx
    rcx = v13059;

    // 0x180b15037: sub rcx, rdx
    rcx = t171;

    // 0x180b1503a: sub rcx, rdi
    rcx = v13158;

    // 0x180b15045: add r11, rax
    r11 = v13132;

    // 0x180b15048: sub rcx, rax
    rcx = v13166;

    // 0x180b15053: add rcx, r11
    rcx = v13189;

    // 0x180b15056: mov rax, rcx
    rax = v13220;

    // 0x180b15060: or r14, r10
    r14 = v12996;

    // 0x180b15063: mov rcx, r14
    rcx = v13237;

    // 0x180b15066: mov rsi, r9
    rsi = v13101;

    // 0x180b15069: or rcx, r9
    rcx = v13101;

    // 0x180b1506c: or rcx, r8
    rcx = v12744;

    // 0x180b1506f: mov rdx, qword ptr [rbp - 0x130]
    rdx = v9283;

    // 0x180b1507a: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6846;

    // 0x180b15081: add rdx, rdi
    rdx = v13268;

    // 0x180b15084: mov rbx, qword ptr [rbp - 0x160]
    rbx = v8578;

    // 0x180b1508b: mov r9, qword ptr [rbp - 0x108]
    r9 = v12218;

    // 0x180b15092: sub r9, rbx
    r9 = t172;

    // 0x180b15099: mov r11, qword ptr [rbp - 0xa8]
    r11 = v6755;

    // 0x180b150ab: mov r15, r11
    r15 = v13297;

    // 0x180b150b1: mov r8, qword ptr [rbp - 0x18]
    r8 = v12103;

    // 0x180b150bc: mov rax, qword ptr [rbp - 0x90]
    rax = v12016;

    // 0x180b150c3: or rax, rsi
    rax = v13345;

    // 0x180b150db: or rdx, r14
    rdx = v13390;

    // 0x180b150de: mov rax, r9
    rax = v13282;

    // 0x180b150e1: imul rax, rdx
    rax = v13404;

    // 0x180b150e5: add rax, rbx
    rax = t173;

    // 0x180b150ec: mov rax, qword ptr [rbp - 0x138]
    rax = v9871;

    // 0x180b150f3: sub rdi, rax
    rdi = v13268;

    // 0x180b150fe: add rax, rdi
    rax = v13439;

    // 0x180b15101: mov r9, qword ptr [rbp - 0x28]
    r9 = v8617;

    // 0x180b15105: sub r9, rax
    r9 = v13451;

    // 0x180b15108: mov r11, qword ptr [rbp - 0x120]
    r11 = v10079;

    // 0x180b15119: mov rbx, qword ptr [rbp - 0x168]
    rbx = v8591;

    // 0x180b15120: sub rbx, rax
    rbx = v13479;

    // 0x180b15123: mov r12, qword ptr [rbp - 0x10]
    r12 = v12288;

    // 0x180b15127: mov rsi, r12
    rsi = v13489;

    // 0x180b1512e: sub r11, rsi
    r11 = v13463;

    // 0x180b15131: imul r11, r13
    r11 = v13497;

    // 0x180b15135: mov r8, qword ptr [rbp - 0xf0]
    r8 = v7701;

    // 0x180b1513c: sub r8, rax
    r8 = v13509;

    // 0x180b1513f: sub r8, rsi
    r8 = v13511;

    // 0x180b15142: sub r9, rsi
    r9 = v13471;

    // 0x180b15145: add rsi, r11
    rsi = v13505;

    // 0x180b1514e: add rdi, rsi
    rdi = v13535;

    // 0x180b15151: sub rbx, rsi
    rbx = t174;

    // 0x180b15154: add rax, rsi
    rax = v13535;

    // 0x180b1515a: mov r10, qword ptr [rbp - 0x60]
    r10 = v12565;

    // 0x180b15162: sub rbx, rdi
    rbx = v13567;

    // 0x180b15165: mov rsi, r8
    rsi = v13543;

    // 0x180b15168: sub rsi, rdi
    rsi = v13605;

    // 0x180b1516b: sub r9, rdi
    r9 = v13551;

    // 0x180b1516e: add rax, rdi
    rax = v13575;

    // 0x180b15171: mov r8, qword ptr [rbp - 0x70]
    r8 = v12744;

    // 0x180b15179: sub rsi, rbx
    rsi = v13607;

    // 0x180b1517c: sub r9, rbx
    r9 = v13615;

    // 0x180b1517f: add rax, rbx
    rax = v13623;

    // 0x180b15187: sub r9, rsi
    r9 = v13645;

    // 0x180b1518a: add rax, rsi
    rax = v13653;

    // 0x180b15192: add rax, r9
    rax = v13673;

    // 0x180b1519c: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7037;

    // 0x180b151b5: add rdi, rsi
    rdi = v13704;

    // 0x180b151bf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13354;

    // 0x180b151c3: or rcx, r13
    rcx = v13735;

    // 0x180b151c6: or rcx, r14
    rcx = v13737;

    // 0x180b151c9: or rcx, r8
    rcx = v13744;

    // 0x180b151cc: mov r9, r8
    r9 = v13631;

    // 0x180b151d9: imul rax, rcx
    rax = v13760;

    // 0x180b151dd: mov rsi, rcx
    rsi = v13751;

    // 0x180b151ed: imul rcx, qword ptr [rbp - 0x178]
    rcx = v8604;

    // 0x180b151fc: mov rax, qword ptr [rbp - 0x180]
    rax = v8630;

    // 0x180b15203: mov rcx, qword ptr [rbp - 0x170]
    rcx = v8643;

    // 0x180b1520a: sub rcx, rax
    rcx = t175;

    // 0x180b1520d: imul rcx, rdx
    rcx = v13797;

    // 0x180b15211: add rcx, rax
    rcx = t176;

    // 0x180b15225: imul rax, rsi
    rax = v13828;

    // 0x180b15236: imul rdx, qword ptr [rbp - 0x188]
    rdx = v8656;

    // 0x180b15248: imul rcx, rsi
    rcx = v13848;

    // 0x180b15259: imul r14, qword ptr [rbp - 0x190]
    r14 = v8682;

    // 0x180b15261: mov rax, qword ptr [rbp - 0x140]
    rax = v10308;

    // 0x180b15271: mov r8, qword ptr [rbp - 0x68]
    r8 = v8695;

    // 0x180b15275: mov rdi, qword ptr [rbp - 0x40]
    rdi = v11604;

    // 0x180b1527c: mov rsi, r8
    rsi = v13889;

    // 0x180b15283: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7642;

    // 0x180b15299: imul rax, r13
    rax = v13929;

    // 0x180b152a0: add rax, rsi
    rax = v13937;

    // 0x180b152a3: mov r13, qword ptr [rbp - 0x50]
    r13 = v11745;

    // 0x180b152aa: mov r11, r13
    r11 = v13959;

    // 0x180b152b4: mov r10, rax
    r10 = v13949;

    // 0x180b152b7: sub r8, r11
    r8 = v13973;

    // 0x180b152c6: add rcx, rdi
    rcx = v14006;

    // 0x180b152c9: sub r13, rdi
    r13 = v13959;

    // 0x180b152de: add rcx, r13
    rcx = v14043;

    // 0x180b15351: add r10, r11
    r10 = v13969;

    // 0x180b15354: sub rdi, r10
    rdi = v14195;

    // 0x180b15357: sub rdi, qword ptr [rbp - 0x68]
    rdi = v14218;

    // 0x180b1535b: sub rdi, r13
    rdi = v14226;

    // 0x180b1535e: mov r10, qword ptr [rbp - 0x30]
    r10 = v12996;

    // 0x180b15366: add rdi, rcx
    rdi = v14047;

    // 0x180b15370: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11965;

    // 0x180b15374: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12762;

    // 0x180b15388: add rcx, qword ptr [rbp - 0xf8]
    rcx = t177;

    // 0x180b1538f: mov rdx, rcx
    rdx = v14289;

    // 0x180b1539c: add rcx, rdx
    rcx = t178;

    // 0x180b1539f: mov r9, qword ptr [rbp - 0x70]
    r9 = v12744;

    // 0x180b153a7: add rcx, rax
    rcx = v14301;

    // 0x180b153bb: mov rax, qword ptr [rbp - 0x10]
    rax = v12288;

    // 0x180b153c3: add rcx, qword ptr [rbp - 0x198]
    rcx = v8565;

    // 0x180b153e2: add rax, rdx
    rax = v14356;

    // 0x180b153e5: imul rax, qword ptr [rbp - 0x38]
    rax = v14358;

    // 0x180b15400: sub rdx, rdi
    rdx = v14370;

    // 0x180b15414: sub rdx, r8
    rdx = v14386;

    // 0x180b1541f: sub rdx, rsi
    rdx = v14408;

    // 0x180b15436: add rax, rdi
    rax = v14450;

    // 0x180b15439: add rax, r8
    rax = v14458;

    // 0x180b1543c: add rax, rsi
    rax = v14466;

    // 0x180b1543f: add rax, qword ptr [rbp - 0x98]
    rax = t179;

    // 0x180b15450: add rcx, r9
    rcx = v14490;

    // 0x180b15453: add rcx, rax
    rcx = t180;

    // 0x180b15456: mov r12, r15
    r12 = v13332;

    // 0x180b15460: pop rbp
    rbp = v6765;

    // 0x1803dcf43: mov rsp, r12
    rsp = v14508;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13270;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13228;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13410;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13685;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13716;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13778;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13809;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13844;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6538;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13864;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14248;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v14542;

    // 0x180019c53: mov rbp, rdx
    rbp = v14552;

    // 0x180019c56: mov rsi, rcx
    rsi = v14550;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v11840;

    // 0x180019c6b: mov rdi, r9
    rdi = v14564;

    // 0x180019c6e: imul rdi, rdx
    rdi = t181;

    // 0x180019c72: mov r8, rdi
    r8 = v14730;

    // 0x180019c75: shr r8, 0x20
    r8 = t182;

    // 0x180019c79: mov rcx, rdi
    rcx = v14730;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t183;

    // 0x180019c80: shr r8, cl
    r8 = t184;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v14769;

    // 0x180019c97: sub rcx, r12
    rcx = v14771;

    // 0x180019ca3: xor rdi, r8
    rdi = t185;

    // 0x180019ca6: imul rdi, rdx
    rdi = t186;

    // 0x180019caa: xor rdi, r9
    rdi = t187;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v14767;

    // 0x180019cb8: sub rcx, r13
    rcx = v14821;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v14724;

    // 0x180019cc4: sub rax, r13
    rax = v14769;

    // 0x180019cd1: imul rcx, rdi
    rcx = t188;

    // 0x180019cdf: xor r15, rcx
    r15 = t189;

    // 0x180019ce7: mov rbp, rax
    rbp = v14844;

    // 0x180019cea: mov ecx, r15d
    rcx = t190;

    // 0x180019cfa: imul rcx, rdi
    rcx = t191;

    // 0x180019d08: xor rdx, rcx
    rdx = t192;

    // 0x180019d0b: mov rcx, rdx
    rcx = v14898;

    // 0x180019d0e: xor rcx, rbp
    rcx = v14905;

    // 0x180019d11: add rbp, rax
    rbp = v14844;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v14842;

    // 0x180019d23: cmova rbp, rdx
    rbp = t193;

    // 0x180019d31: imul rax, rdi
    rax = t194;

    // 0x180019d44: xor rcx, r9
    rcx = t195;

    // 0x180019d47: xor rcx, rax
    rcx = t196;

    // 0x180019d54: imul rax, rdi
    rax = t197;

    // 0x180019d5f: sub r8, rax
    r8 = t198;

    // 0x180019d62: mov rdx, rbp
    rdx = v14951;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t199;
    *(uint8_t*)0x7fff001fee4e = t200;
    *(uint8_t*)0x7fff001fee4d = t201;
    *(uint8_t*)0x7fff001fee4c = t202;
    *(uint8_t*)0x7fff001fee4b = t203;
    *(uint8_t*)0x7fff001fee4a = t204;
    *(uint8_t*)0x7fff001fee49 = t205;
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
    *(uint8_t*)0x7fff001fee7f = t206;
    *(uint8_t*)0x7fff001fee7e = t207;
    *(uint8_t*)0x7fff001fee7d = t208;
    *(uint8_t*)0x7fff001fee7c = t209;
    *(uint8_t*)0x7fff001fee7b = t210;
    *(uint8_t*)0x7fff001fee7a = t211;
    *(uint8_t*)0x7fff001fee79 = t212;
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
    *(uint8_t*)0x7fff001fee27 = t213;
    *(uint8_t*)0x7fff001fee26 = t214;
    *(uint8_t*)0x7fff001fee25 = t215;
    *(uint8_t*)0x7fff001fee24 = t216;
    *(uint8_t*)0x7fff001fee23 = t217;
    *(uint8_t*)0x7fff001fee22 = t218;
    *(uint8_t*)0x7fff001fee21 = t219;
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
    *(uint8_t*)0x7fff001feebf = t220;
    *(uint8_t*)0x7fff001feebe = t221;
    *(uint8_t*)0x7fff001feebd = t222;
    *(uint8_t*)0x7fff001feebc = t223;
    *(uint8_t*)0x7fff001feebb = t224;
    *(uint8_t*)0x7fff001feeba = t225;
    *(uint8_t*)0x7fff001feeb9 = t226;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t227;
    *(uint8_t*)0x7fff001feec6 = t228;
    *(uint8_t*)0x7fff001feec5 = t229;
    *(uint8_t*)0x7fff001feec4 = t230;
    *(uint8_t*)0x7fff001feec3 = t231;
    *(uint8_t*)0x7fff001feec2 = t232;
    *(uint8_t*)0x7fff001feec1 = t233;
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
    *(uint8_t*)0x7fff001feee7 = t234;
    *(uint8_t*)0x7fff001feee6 = t235;
    *(uint8_t*)0x7fff001feee5 = t236;
    *(uint8_t*)0x7fff001feee4 = t237;
    *(uint8_t*)0x7fff001feee3 = t238;
    *(uint8_t*)0x7fff001feee2 = t239;
    *(uint8_t*)0x7fff001feee1 = t240;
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
    *(uint8_t*)0x7fff001feeff = t241;
    *(uint8_t*)0x7fff001feefe = t242;
    *(uint8_t*)0x7fff001feefd = t243;
    *(uint8_t*)0x7fff001feefc = t244;
    *(uint8_t*)0x7fff001feefb = t245;
    *(uint8_t*)0x7fff001feefa = t246;
    *(uint8_t*)0x7fff001feef9 = t247;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t248;
    *(uint8_t*)0x7fff001fef0e = t249;
    *(uint8_t*)0x7fff001fef0d = t250;
    *(uint8_t*)0x7fff001fef0c = t251;
    *(uint8_t*)0x7fff001fef0b = t252;
    *(uint8_t*)0x7fff001fef0a = t253;
    *(uint8_t*)0x7fff001fef09 = t254;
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
    *(uint8_t*)0x7fff001fef37 = t255;
    *(uint8_t*)0x7fff001fef36 = t256;
    *(uint8_t*)0x7fff001fef35 = t257;
    *(uint8_t*)0x7fff001fef34 = t258;
    *(uint8_t*)0x7fff001fef33 = t259;
    *(uint8_t*)0x7fff001fef32 = t260;
    *(uint8_t*)0x7fff001fef31 = t261;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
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
    *(uint8_t*)0x7fff001fef7f = t269;
    *(uint8_t*)0x7fff001fef7e = t270;
    *(uint8_t*)0x7fff001fef7d = t271;
    *(uint8_t*)0x7fff001fef7c = t272;
    *(uint8_t*)0x7fff001fef7b = t273;
    *(uint8_t*)0x7fff001fef7a = t274;
    *(uint8_t*)0x7fff001fef79 = t275;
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
    *(uint8_t*)0x7fff001fefbf = t276;
    *(uint8_t*)0x7fff001fefbe = t277;
    *(uint8_t*)0x7fff001fefbd = t278;
    *(uint8_t*)0x7fff001fefbc = t279;
    *(uint8_t*)0x7fff001fefbb = t280;
    *(uint8_t*)0x7fff001fefba = t281;
    *(uint8_t*)0x7fff001fefb9 = t282;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803dd9b7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18005f27a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18005f28b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805b7651: push rbp
    *(uint8_t*)0x7fff001fee37 = t276;
    *(uint8_t*)0x7fff001fee36 = t277;
    *(uint8_t*)0x7fff001fee35 = t278;
    *(uint8_t*)0x7fff001fee34 = t279;
    *(uint8_t*)0x7fff001fee33 = t280;
    *(uint8_t*)0x7fff001fee32 = t281;
    *(uint8_t*)0x7fff001fee31 = t282;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805b7660: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1805b7669: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t283;
    *(uint8_t*)0x7fff001fee0e = t284;
    *(uint8_t*)0x7fff001fee0d = t285;
    *(uint8_t*)0x7fff001fee0c = t286;
    *(uint8_t*)0x7fff001fee0b = t287;
    *(uint8_t*)0x7fff001fee0a = t288;
    *(uint8_t*)0x7fff001fee09 = t289;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x1805b7672: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t290;
    *(uint8_t*)0x7fff001fee26 = t291;
    *(uint8_t*)0x7fff001fee25 = t292;
    *(uint8_t*)0x7fff001fee24 = t293;
    *(uint8_t*)0x7fff001fee23 = t294;
    *(uint8_t*)0x7fff001fee22 = t295;
    *(uint8_t*)0x7fff001fee21 = t296;
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x1805b767b: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x1805b7699: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd6a293e100e47e47;

    // 0x1805b769c: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1805b76ac: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd6a293e100e47e48;

    // 0x1805b76e1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t297;
    *(uint8_t*)0x7fff001fed4e = t298;
    *(uint8_t*)0x7fff001fed4d = t299;
    *(uint8_t*)0x7fff001fed4c = t300;
    *(uint8_t*)0x7fff001fed4b = t301;
    *(uint8_t*)0x7fff001fed4a = t302;
    *(uint8_t*)0x7fff001fed49 = t303;
    *(uint64_t*)0x7fff001fed48 = v2920;

    // 0x1805b76f4: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t304;
    *(uint8_t*)0x7fff001fedde = t305;
    *(uint8_t*)0x7fff001feddd = t306;
    *(uint8_t*)0x7fff001feddc = t307;
    *(uint8_t*)0x7fff001feddb = t308;
    *(uint8_t*)0x7fff001fedda = t309;
    *(uint8_t*)0x7fff001fedd9 = t310;
    *(uint64_t*)0x7fff001fedd8 = v2937;

    // 0x1805b7700: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t311;
    *(uint8_t*)0x7fff001fed6e = t312;
    *(uint8_t*)0x7fff001fed6d = t313;
    *(uint8_t*)0x7fff001fed6c = t314;
    *(uint8_t*)0x7fff001fed6b = t315;
    *(uint8_t*)0x7fff001fed6a = t316;
    *(uint8_t*)0x7fff001fed69 = t317;
    *(uint64_t*)0x7fff001fed68 = v2950;

    // 0x1805b770f: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t318;
    *(uint8_t*)0x7fff001fed56 = t319;
    *(uint8_t*)0x7fff001fed55 = t320;
    *(uint8_t*)0x7fff001fed54 = t321;
    *(uint8_t*)0x7fff001fed53 = t322;
    *(uint8_t*)0x7fff001fed52 = t323;
    *(uint8_t*)0x7fff001fed51 = t324;
    *(uint64_t*)0x7fff001fed50 = v2963;

    // 0x1805b771e: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t325;
    *(uint8_t*)0x7fff001fede6 = t326;
    *(uint8_t*)0x7fff001fede5 = t327;
    *(uint8_t*)0x7fff001fede4 = t328;
    *(uint8_t*)0x7fff001fede3 = t329;
    *(uint8_t*)0x7fff001fede2 = t330;
    *(uint8_t*)0x7fff001fede1 = t331;
    *(uint64_t*)0x7fff001fede0 = v2976;

    // 0x1805b7732: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v2991;

    // 0x1805b7741: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t332;
    *(uint8_t*)0x7fff001fed66 = t333;
    *(uint8_t*)0x7fff001fed65 = t334;
    *(uint8_t*)0x7fff001fed64 = t335;
    *(uint8_t*)0x7fff001fed63 = t336;
    *(uint8_t*)0x7fff001fed62 = t337;
    *(uint8_t*)0x7fff001fed61 = t338;
    *(uint64_t*)0x7fff001fed60 = v3004;

    // 0x1805b7758: mov qword ptr [r9 + rcx], r11
    *(uint8_t*)0x7fff001fed47 = t311;
    *(uint8_t*)0x7fff001fed46 = t312;
    *(uint8_t*)0x7fff001fed45 = t313;
    *(uint8_t*)0x7fff001fed44 = t314;
    *(uint8_t*)0x7fff001fed43 = t315;
    *(uint8_t*)0x7fff001fed42 = t316;
    *(uint8_t*)0x7fff001fed41 = t317;
    *(uint64_t*)0x7fff001fed40 = v2950;

    // 0x1805b777d: mov qword ptr [r11 + rcx], r13
    *(uint8_t*)0x7fff001fed47 = t318;
    *(uint8_t*)0x7fff001fed46 = t319;
    *(uint8_t*)0x7fff001fed45 = t320;
    *(uint8_t*)0x7fff001fed44 = t321;
    *(uint8_t*)0x7fff001fed43 = t322;
    *(uint8_t*)0x7fff001fed42 = t323;
    *(uint8_t*)0x7fff001fed41 = t324;
    *(uint64_t*)0x7fff001fed40 = v2963;

    // 0x1805b77a2: mov qword ptr [r11 + rcx], r10
    *(uint8_t*)0x7fff001fed47 = t339;
    *(uint8_t*)0x7fff001fed46 = t340;
    *(uint8_t*)0x7fff001fed45 = t341;
    *(uint8_t*)0x7fff001fed44 = t342;
    *(uint8_t*)0x7fff001fed43 = t343;
    *(uint8_t*)0x7fff001fed42 = t344;
    *(uint8_t*)0x7fff001fed41 = t345;
    *(uint64_t*)0x7fff001fed40 = v3017;

    // 0x1805b77c7: mov qword ptr [r10 + rcx], r15
    *(uint64_t*)0x7fff001fed40 = v2991;

    // 0x1805b77ec: mov qword ptr [r10 + rcx], r14
    *(uint8_t*)0x7fff001fed47 = t332;
    *(uint8_t*)0x7fff001fed46 = t333;
    *(uint8_t*)0x7fff001fed45 = t334;
    *(uint8_t*)0x7fff001fed44 = t335;
    *(uint8_t*)0x7fff001fed43 = t336;
    *(uint8_t*)0x7fff001fed42 = t337;
    *(uint8_t*)0x7fff001fed41 = t338;
    *(uint64_t*)0x7fff001fed40 = v3004;

    // 0x1805b7815: mov qword ptr [r10 + rcx], r9
    *(uint8_t*)0x7fff001fed47 = t346;
    *(uint8_t*)0x7fff001fed46 = t347;
    *(uint8_t*)0x7fff001fed45 = t348;
    *(uint8_t*)0x7fff001fed44 = t349;
    *(uint8_t*)0x7fff001fed43 = t350;
    *(uint8_t*)0x7fff001fed42 = t351;
    *(uint8_t*)0x7fff001fed41 = t352;
    *(uint64_t*)0x7fff001fed40 = v3231;

    // 0x1805b783a: mov qword ptr [r10 + rcx], rdi
    *(uint8_t*)0x7fff001fed47 = t353;
    *(uint8_t*)0x7fff001fed46 = t354;
    *(uint8_t*)0x7fff001fed45 = t355;
    *(uint8_t*)0x7fff001fed44 = t356;
    *(uint8_t*)0x7fff001fed43 = t357;
    *(uint8_t*)0x7fff001fed42 = t358;
    *(uint8_t*)0x7fff001fed41 = t359;
    *(uint64_t*)0x7fff001fed40 = v3019;

    // 0x1805b785f: mov qword ptr [r10 + rcx], rdx
    *(uint8_t*)0x7fff001fed47 = t360;
    *(uint8_t*)0x7fff001fed46 = t361;
    *(uint8_t*)0x7fff001fed45 = t362;
    *(uint8_t*)0x7fff001fed44 = t363;
    *(uint8_t*)0x7fff001fed43 = t364;
    *(uint8_t*)0x7fff001fed42 = t365;
    *(uint8_t*)0x7fff001fed41 = t366;
    *(uint64_t*)0x7fff001fed40 = v2989;

    // 0x1805b787d: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xe1678b15b76f3844;

    // 0x1805b7887: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3354;

    // 0x1805b7897: cmp r8, r10
    *(bytes<0>*)<sym> = 0x1a50426f8217da58;

    // 0x1805b78a7: cmp r8, r10
    *(bytes<0>*)<sym> = 0x1a50426f8217da57;

    // 0x1805b78ae: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1805b78cb: mov r11d, r14d
    *(bytes<0>*)<sym> = t367;

    // 0x1805b78df: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1805b7983: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3650;

    // 0x1805b79c6: mov qword ptr [r9 + rcx], r10
    *(uint64_t*)0x7fff001fed40 = v3693;

    // 0x1805b79f5: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2844;

    // 0x1805b79ff: mov qword ptr [r9 + rcx], rdi
    *(uint64_t*)0x7fff001fed40 = v3772;

    // 0x1805b7a29: mov qword ptr [r9 + rcx], r12
    *(uint8_t*)0x7fff001fed47 = t368;
    *(uint8_t*)0x7fff001fed46 = t369;
    *(uint8_t*)0x7fff001fed45 = t370;
    *(uint8_t*)0x7fff001fed44 = t371;
    *(uint8_t*)0x7fff001fed43 = t372;
    *(uint8_t*)0x7fff001fed42 = t373;
    *(uint8_t*)0x7fff001fed41 = t374;
    *(uint64_t*)0x7fff001fed40 = v3816;

    // 0x1805b7a52: mov qword ptr [r10 + rcx], rax
    *(uint8_t*)0x7fff001fed47 = t375;
    *(uint8_t*)0x7fff001fed46 = t376;
    *(uint8_t*)0x7fff001fed45 = t377;
    *(uint8_t*)0x7fff001fed44 = t378;
    *(uint8_t*)0x7fff001fed43 = t379;
    *(uint8_t*)0x7fff001fed42 = t380;
    *(uint8_t*)0x7fff001fed41 = t381;
    *(uint64_t*)0x7fff001fed40 = v3860;

    // 0x1805b7a77: mov qword ptr [r9 + rcx], r14
    *(uint64_t*)0x7fff001fed40 = v3650;

    // 0x1805b7a9f: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001fed40 = v3946;

    // 0x1805b7bc8: cmp r11, rax
    *(bytes<0>*)<sym> = t382;

    // 0x1805b7bcf: and r14d, edi
    *(bytes<0>*)<sym> = t383;

    // 0x1805b7c8a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4523;

    // 0x1805b7ceb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb7ad97b71a67b634;

    // 0x1805b7d23: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v4700;

    // 0x1805b7d3b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t384;
    *(uint8_t*)0x7fff001fedee = t385;
    *(uint8_t*)0x7fff001feded = t386;
    *(uint8_t*)0x7fff001fedec = t387;
    *(uint8_t*)0x7fff001fedeb = t388;
    *(uint8_t*)0x7fff001fedea = t389;
    *(uint8_t*)0x7fff001fede9 = t390;
    *(uint64_t*)0x7fff001fede8 = v4740;

    // 0x1805b7e3d: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v5046;

    // 0x1805b7e62: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5090;

    // 0x1805b7ead: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t391;
    *(uint8_t*)0x7fff001fedb6 = t392;
    *(uint8_t*)0x7fff001fedb5 = t393;
    *(uint8_t*)0x7fff001fedb4 = t394;
    *(uint8_t*)0x7fff001fedb3 = t395;
    *(uint8_t*)0x7fff001fedb2 = t396;
    *(uint8_t*)0x7fff001fedb1 = t397;
    *(uint64_t*)0x7fff001fedb0 = v5072;

    // 0x1805b7eb7: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v5107;

    // 0x1805b7ef7: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5284;

    // 0x1805b7f05: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5301;

    // 0x1805b7fa6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5480;

    // 0x1805b7fae: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v5493;

    // 0x1805b7ff5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7384c36641286654;

    // 0x1805b8007: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5598;

    // 0x1805b8070: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5701;

    // 0x1805b80be: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v5299;

    // 0x1805b80e4: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v5850;

    // 0x1805b8151: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t398;
    *(uint8_t*)0x7fff001fee1e = t399;
    *(uint8_t*)0x7fff001fee1d = t400;
    *(uint8_t*)0x7fff001fee1c = t401;
    *(uint8_t*)0x7fff001fee1b = t402;
    *(uint8_t*)0x7fff001fee1a = t403;
    *(uint8_t*)0x7fff001fee19 = t404;
    *(uint64_t*)0x7fff001fee18 = v5983;

    // 0x1805b819f: mov qword ptr [r8], r13
    *(uint8_t*)0x7fff001fee47 = t405;
    *(uint8_t*)0x7fff001fee46 = t406;
    *(uint8_t*)0x7fff001fee45 = t407;
    *(uint8_t*)0x7fff001fee44 = t408;
    *(uint8_t*)0x7fff001fee43 = t409;
    *(uint8_t*)0x7fff001fee42 = t410;
    *(uint8_t*)0x7fff001fee41 = t411;
    *(uint64_t*)0x7fff001fee40 = v5991;

    // 0x1805b81a2: mov qword ptr [r8 + 8], rbx
    *(uint64_t*)0x7fff001fee48 = v6107;

    // 0x1805b81bf: mov qword ptr [r8 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t412;
    *(uint8_t*)0x7fff001feec6 = t413;
    *(uint8_t*)0x7fff001feec5 = t414;
    *(uint8_t*)0x7fff001feec4 = t415;
    *(uint8_t*)0x7fff001feec3 = t416;
    *(uint8_t*)0x7fff001feec2 = t417;
    *(uint8_t*)0x7fff001feec1 = t418;
    *(uint64_t*)0x7fff001feec0 = v6151;

    // 0x1805b8283: mov qword ptr [r8 + 0xa0], r15
    *(uint64_t*)0x7fff001feee0 = v6351;

    // 0x1805b82b5: mov qword ptr [r8 + 0xb8], r12
    *(uint8_t*)0x7fff001feeff = t419;
    *(uint8_t*)0x7fff001feefe = t420;
    *(uint8_t*)0x7fff001feefd = t421;
    *(uint8_t*)0x7fff001feefc = t422;
    *(uint8_t*)0x7fff001feefb = t423;
    *(uint8_t*)0x7fff001feefa = t424;
    *(uint8_t*)0x7fff001feef9 = t425;
    *(uint64_t*)0x7fff001feef8 = v6411;

    // 0x1805b8300: mov qword ptr [r8 + 0xc0], r13
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6468;

    // 0x1805b831c: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t426;
    *(uint8_t*)0x7fff001fef3e = t427;
    *(uint8_t*)0x7fff001fef3d = t428;
    *(uint8_t*)0x7fff001fef3c = t429;
    *(uint8_t*)0x7fff001fef3b = t430;
    *(uint8_t*)0x7fff001fef3a = t431;
    *(uint8_t*)0x7fff001fef39 = t432;
    *(uint64_t*)0x7fff001fef38 = v6503;

    // 0x1805b8338: mov qword ptr [r8 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t433;
    *(uint8_t*)0x7fff001fef66 = t434;
    *(uint8_t*)0x7fff001fef65 = t435;
    *(uint8_t*)0x7fff001fef64 = t436;
    *(uint8_t*)0x7fff001fef63 = t437;
    *(uint8_t*)0x7fff001fef62 = t438;
    *(uint8_t*)0x7fff001fef61 = t439;
    *(uint64_t*)0x7fff001fef60 = v6538;

    // 0x1805b835e: mov qword ptr [r8 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6595;

    // 0x1805b837a: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t440;
    *(uint8_t*)0x7fff001fefe6 = t441;
    *(uint8_t*)0x7fff001fefe5 = t442;
    *(uint8_t*)0x7fff001fefe4 = t443;
    *(uint8_t*)0x7fff001fefe3 = t444;
    *(uint8_t*)0x7fff001fefe2 = t445;
    *(uint8_t*)0x7fff001fefe1 = t446;
    *(uint64_t*)0x7fff001fefe0 = v6626;

    // 0x180b13cfb: push rbp
    *(uint8_t*)0x7fff001fee37 = t447;
    *(uint8_t*)0x7fff001fee36 = t448;
    *(uint8_t*)0x7fff001fee35 = t449;
    *(uint8_t*)0x7fff001fee34 = t450;
    *(uint8_t*)0x7fff001fee33 = t451;
    *(uint8_t*)0x7fff001fee32 = t452;
    *(uint8_t*)0x7fff001fee31 = t453;
    *(uint64_t*)0x7fff001fee30 = v6765;

    // 0x180b13d0b: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v6755;

    // 0x180b13d12: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6792;

    // 0x180b13d46: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x18;

    // 0x180b13d54: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6848;

    // 0x180b13d6c: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6846;

    // 0x180b13d77: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b13d7b: mov dword ptr [rbp - 0x78], ebx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180b13d81: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v6944;

    // 0x180b13da4: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v7007;

    // 0x180b13dcb: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7037;

    // 0x180b13dd8: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b13de0: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b13e12: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b13e29: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b13e32: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b13ed4: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v7305;

    // 0x180b13efa: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7410;

    // 0x180b13f4d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b13f5a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7607;

    // 0x180b13f62: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v7625;

    // 0x180b13f74: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x4e;
    *(uint8_t*)0x7fff001fed96 = 0x2c;
    *(uint8_t*)0x7fff001fed95 = 0xa7;
    *(uint8_t*)0x7fff001fed94 = 0x12;
    *(uint8_t*)0x7fff001fed93 = 0xce;
    *(uint8_t*)0x7fff001fed92 = 0x1c;
    *(uint8_t*)0x7fff001fed91 = 0xec;
    *(uint64_t*)0x7fff001fed90 = v7642;

    // 0x180b13f85: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf08324ba87113291;

    // 0x180b13f88: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180b13f98: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf08324ba87113292;

    // 0x180b13f9e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7686;

    // 0x180b13fd4: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180b13fd9: cmp edi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b13fe6: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v7736;

    // 0x180b13ffd: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7701;

    // 0x180b1400b: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1401c: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v7822;

    // 0x180b1406f: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1407b: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b140a7: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b140bf: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b140c9: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b14176: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v8237;

    // 0x180b141a2: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0xe8;
    *(uint8_t*)0x7fff001fece6 = 0xa8;
    *(uint8_t*)0x7fff001fece5 = 0x35;
    *(uint8_t*)0x7fff001fece4 = 0xc4;
    *(uint8_t*)0x7fff001fece3 = 0x38;
    *(uint8_t*)0x7fff001fece2 = 0x32;
    *(uint8_t*)0x7fff001fece1 = 0x38;
    *(uint64_t*)0x7fff001fece0 = v8293;

    // 0x180b141f7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b14204: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8483;

    // 0x180b1422c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t454;
    *(uint8_t*)0x7fff001fed3e = t455;
    *(uint8_t*)0x7fff001fed3d = t456;
    *(uint8_t*)0x7fff001fed3c = t457;
    *(uint8_t*)0x7fff001fed3b = t458;
    *(uint8_t*)0x7fff001fed3a = t459;
    *(uint8_t*)0x7fff001fed39 = t460;
    *(uint64_t*)0x7fff001fed38 = v8539;

    // 0x180b14237: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t461;
    *(uint8_t*)0x7fff001fecde = t462;
    *(uint8_t*)0x7fff001fecdd = t463;
    *(uint8_t*)0x7fff001fecdc = t464;
    *(uint8_t*)0x7fff001fecdb = t465;
    *(uint8_t*)0x7fff001fecda = t466;
    *(uint8_t*)0x7fff001fecd9 = t467;
    *(uint64_t*)0x7fff001fecd8 = v8552;

    // 0x180b14242: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v8565;

    // 0x180b1424d: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t468;
    *(uint8_t*)0x7fff001fecd6 = t469;
    *(uint8_t*)0x7fff001fecd5 = t470;
    *(uint8_t*)0x7fff001fecd4 = t471;
    *(uint8_t*)0x7fff001fecd3 = t472;
    *(uint8_t*)0x7fff001fecd2 = t473;
    *(uint8_t*)0x7fff001fecd1 = t474;
    *(uint64_t*)0x7fff001fecd0 = v8578;

    // 0x180b1425b: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t475;
    *(uint8_t*)0x7fff001fecce = t476;
    *(uint8_t*)0x7fff001feccd = t477;
    *(uint8_t*)0x7fff001feccc = t478;
    *(uint8_t*)0x7fff001feccb = t479;
    *(uint8_t*)0x7fff001fecca = t480;
    *(uint8_t*)0x7fff001fecc9 = t481;
    *(uint64_t*)0x7fff001fecc8 = v8591;

    // 0x180b14269: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t482;
    *(uint8_t*)0x7fff001fecbe = t483;
    *(uint8_t*)0x7fff001fecbd = t484;
    *(uint8_t*)0x7fff001fecbc = t485;
    *(uint8_t*)0x7fff001fecbb = t486;
    *(uint8_t*)0x7fff001fecba = t487;
    *(uint8_t*)0x7fff001fecb9 = t488;
    *(uint64_t*)0x7fff001fecb8 = v8604;

    // 0x180b14277: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v8617;

    // 0x180b14282: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t489;
    *(uint8_t*)0x7fff001fecb6 = t490;
    *(uint8_t*)0x7fff001fecb5 = t491;
    *(uint8_t*)0x7fff001fecb4 = t492;
    *(uint8_t*)0x7fff001fecb3 = t493;
    *(uint8_t*)0x7fff001fecb2 = t494;
    *(uint8_t*)0x7fff001fecb1 = t495;
    *(uint64_t*)0x7fff001fecb0 = v8630;

    // 0x180b14290: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t496;
    *(uint8_t*)0x7fff001fecc6 = t497;
    *(uint8_t*)0x7fff001fecc5 = t498;
    *(uint8_t*)0x7fff001fecc4 = t499;
    *(uint8_t*)0x7fff001fecc3 = t500;
    *(uint8_t*)0x7fff001fecc2 = t501;
    *(uint8_t*)0x7fff001fecc1 = t502;
    *(uint64_t*)0x7fff001fecc0 = v8643;

    // 0x180b1429e: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t503;
    *(uint8_t*)0x7fff001fecae = t504;
    *(uint8_t*)0x7fff001fecad = t505;
    *(uint8_t*)0x7fff001fecac = t506;
    *(uint8_t*)0x7fff001fecab = t507;
    *(uint8_t*)0x7fff001fecaa = t508;
    *(uint8_t*)0x7fff001feca9 = t509;
    *(uint64_t*)0x7fff001feca8 = v8656;

    // 0x180b142ac: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t510;
    *(uint8_t*)0x7fff001fed56 = t511;
    *(uint8_t*)0x7fff001fed55 = t512;
    *(uint8_t*)0x7fff001fed54 = t513;
    *(uint8_t*)0x7fff001fed53 = t514;
    *(uint8_t*)0x7fff001fed52 = t515;
    *(uint8_t*)0x7fff001fed51 = t516;
    *(uint64_t*)0x7fff001fed50 = v8669;

    // 0x180b142ba: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t517;
    *(uint8_t*)0x7fff001feca6 = t518;
    *(uint8_t*)0x7fff001feca5 = t519;
    *(uint8_t*)0x7fff001feca4 = t520;
    *(uint8_t*)0x7fff001feca3 = t521;
    *(uint8_t*)0x7fff001feca2 = t522;
    *(uint8_t*)0x7fff001feca1 = t523;
    *(uint64_t*)0x7fff001feca0 = v8682;

    // 0x180b142c8: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v8695;

    // 0x180b143f1: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1440a: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b14436: cmp r15d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b14447: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b14487: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9255;

    // 0x180b144aa: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9283;

    // 0x180b145cf: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b145df: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x10;

    // 0x180b145ef: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b14603: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1462d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9819;

    // 0x180b1465c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9871;

    // 0x180b14730: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10079;

    // 0x180b14751: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x4f;
    *(uint8_t*)0x7fff001fed0e = 0x3;
    *(uint8_t*)0x7fff001fed0d = 0xa9;
    *(uint8_t*)0x7fff001fed0c = 0x25;
    *(uint8_t*)0x7fff001fed0b = 0xa0;
    *(uint8_t*)0x7fff001fed0a = 0x43;
    *(uint8_t*)0x7fff001fed09 = 0x65;
    *(uint64_t*)0x7fff001fed08 = v10109;

    // 0x180b14769: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v10150;

    // 0x180b1479e: mov dword ptr [rbp - 0xd0], r9d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x180b147b7: cmp ebx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180b147bf: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b147ca: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10308;

    // 0x180b147df: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v9978;

    // 0x180b147fc: cmp esi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180b14803: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1480e: mov dword ptr [rbp - 0xd4], r9d
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x180b1482c: mov dword ptr [rbp - 0xb4], r9d
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x180b14836: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180b14842: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180b14852: mov dword ptr [rbp - 0xbc], esi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x180b14862: mov dword ptr [rbp - 0xcc], edi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x180b1487f: mov dword ptr [rbp - 0xb8], edi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180b14887: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x180b14898: cmp ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180b148a6: mov word ptr [rax + r8], si
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint16_t*)0x7fff001ff036 = 0x0;

    // 0x180b148b6: cmp eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b14911: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180b1492b: cmp esi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b149b1: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180b149ca: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180b149cf: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b149ec: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b14a40: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180b14a4b: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10998;

    // 0x180b14a58: mov dword ptr [rbp - 0x58], esi
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180b14a62: cmp edi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b14a7f: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b14ae3: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t524;
    *(uint8_t*)0x7fff001fedee = t525;
    *(uint8_t*)0x7fff001feded = t526;
    *(uint8_t*)0x7fff001fedec = t527;
    *(uint8_t*)0x7fff001fedeb = t528;
    *(uint8_t*)0x7fff001fedea = t529;
    *(uint8_t*)0x7fff001fede9 = t530;
    *(uint64_t*)0x7fff001fede8 = v11415;

    // 0x180b14b38: cmp eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x1;

    // 0x180b14b49: cmp ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b14b92: cmp r14d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x1;

    // 0x180b14ba4: cmp ebx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b14bd8: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11604;

    // 0x180b14bdf: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11745;

    // 0x180b14c8b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x83;
    *(uint8_t*)0x7fff001fedde = 0xcb;
    *(uint8_t*)0x7fff001feddd = 0xf8;
    *(uint8_t*)0x7fff001feddc = 0xd8;
    *(uint8_t*)0x7fff001feddb = 0x27;
    *(uint8_t*)0x7fff001fedda = 0xd4;
    *(uint8_t*)0x7fff001fedd9 = 0xdc;
    *(uint64_t*)0x7fff001fedd8 = v11965;

    // 0x180b14cb1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12016;

    // 0x180b14cf9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v12103;

    // 0x180b14d42: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x76d23fd5996bd058;

    // 0x180b14d5a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12220;

    // 0x180b14d94: mov qword ptr [rcx + rdi], r14
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v11840;

    // 0x180b14d9a: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12288;

    // 0x180b14e51: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xeb;
    *(uint8_t*)0x7fff001fedb6 = 0xf;
    *(uint8_t*)0x7fff001fedb5 = 0x95;
    *(uint8_t*)0x7fff001fedb4 = 0x12;
    *(uint8_t*)0x7fff001fedb3 = 0x4e;
    *(uint8_t*)0x7fff001fedb2 = 0xd8;
    *(uint8_t*)0x7fff001fedb1 = 0xf;
    *(uint64_t*)0x7fff001fedb0 = v12509;

    // 0x180b14e6c: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xef;
    *(uint8_t*)0x7fff001fed26 = 0x98;
    *(uint8_t*)0x7fff001fed25 = 0x4e;
    *(uint8_t*)0x7fff001fed24 = 0x44;
    *(uint8_t*)0x7fff001fed23 = 0x25;
    *(uint8_t*)0x7fff001fed22 = 0x69;
    *(uint8_t*)0x7fff001fed21 = 0x4f;
    *(uint64_t*)0x7fff001fed20 = v12547;

    // 0x180b14e76: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12565;

    // 0x180b14e9e: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12218;

    // 0x180b14f16: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x17;
    *(uint8_t*)0x7fff001fedee = 0xe0;
    *(uint8_t*)0x7fff001feded = 0xc9;
    *(uint8_t*)0x7fff001fedec = 0x4a;
    *(uint8_t*)0x7fff001fedeb = 0x41;
    *(uint8_t*)0x7fff001fedea = 0xc2;
    *(uint8_t*)0x7fff001fede9 = 0x18;
    *(uint64_t*)0x7fff001fede8 = v12762;

    // 0x180b14fcd: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t531;
    *(uint8_t*)0x7fff001fed9e = t532;
    *(uint8_t*)0x7fff001fed9d = t533;
    *(uint8_t*)0x7fff001fed9c = t534;
    *(uint8_t*)0x7fff001fed9b = t535;
    *(uint8_t*)0x7fff001fed9a = t536;
    *(uint8_t*)0x7fff001fed99 = t537;
    *(uint64_t*)0x7fff001fed98 = v13002;

    // 0x180b1501f: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12744;

    // 0x180b1503d: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12890;

    // 0x180b1504b: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12996;

    // 0x180b150a0: mov qword ptr [r11], r15
    *(uint8_t*)0x7fff001fee47 = t531;
    *(uint8_t*)0x7fff001fee46 = t532;
    *(uint8_t*)0x7fff001fee45 = t533;
    *(uint8_t*)0x7fff001fee44 = t534;
    *(uint8_t*)0x7fff001fee43 = t535;
    *(uint8_t*)0x7fff001fee42 = t536;
    *(uint8_t*)0x7fff001fee41 = t537;
    *(uint64_t*)0x7fff001fee40 = v13002;

    // 0x180b150a3: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v13270;

    // 0x180b150a7: mov qword ptr [r11 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t538;
    *(uint8_t*)0x7fff001fee7e = t539;
    *(uint8_t*)0x7fff001fee7d = t540;
    *(uint8_t*)0x7fff001fee7c = t541;
    *(uint8_t*)0x7fff001fee7b = t542;
    *(uint8_t*)0x7fff001fee7a = t543;
    *(uint8_t*)0x7fff001fee79 = t544;
    *(uint64_t*)0x7fff001fee78 = v13228;

    // 0x180b150c9: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13354;

    // 0x180b150e8: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t545;
    *(uint8_t*)0x7fff001feebe = t546;
    *(uint8_t*)0x7fff001feebd = t547;
    *(uint8_t*)0x7fff001feebc = t548;
    *(uint8_t*)0x7fff001feebb = t549;
    *(uint8_t*)0x7fff001feeba = t550;
    *(uint8_t*)0x7fff001feeb9 = t551;
    *(uint64_t*)0x7fff001feeb8 = v13410;

    // 0x180b15195: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v13685;

    // 0x180b151b8: mov qword ptr [r15 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v13716;

    // 0x180b151f5: mov qword ptr [r15 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t552;
    *(uint8_t*)0x7fff001feefe = t553;
    *(uint8_t*)0x7fff001feefd = t554;
    *(uint8_t*)0x7fff001feefc = t555;
    *(uint8_t*)0x7fff001feefb = t556;
    *(uint8_t*)0x7fff001feefa = t557;
    *(uint8_t*)0x7fff001feef9 = t558;
    *(uint64_t*)0x7fff001feef8 = v13778;

    // 0x180b15214: mov qword ptr [r15 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t559;
    *(uint8_t*)0x7fff001fef0e = t560;
    *(uint8_t*)0x7fff001fef0d = t561;
    *(uint8_t*)0x7fff001fef0c = t562;
    *(uint8_t*)0x7fff001fef0b = t563;
    *(uint8_t*)0x7fff001fef0a = t564;
    *(uint8_t*)0x7fff001fef09 = t565;
    *(uint64_t*)0x7fff001fef08 = v13809;

    // 0x180b152be: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13991;

    // 0x180b1531b: cmp dword ptr [rbp - 0xcc], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b15325: mov qword ptr [r15 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t566;
    *(uint8_t*)0x7fff001fef3e = t567;
    *(uint8_t*)0x7fff001fef3d = t568;
    *(uint8_t*)0x7fff001fef3c = t569;
    *(uint8_t*)0x7fff001fef3b = t570;
    *(uint8_t*)0x7fff001fef3a = t571;
    *(uint8_t*)0x7fff001fef39 = t572;
    *(uint64_t*)0x7fff001fef38 = v13844;

    // 0x180b1533c: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b15341: mov qword ptr [r15 + 0x138], r14
    *(uint8_t*)0x7fff001fef7f = t573;
    *(uint8_t*)0x7fff001fef7e = t574;
    *(uint8_t*)0x7fff001fef7d = t575;
    *(uint8_t*)0x7fff001fef7c = t576;
    *(uint8_t*)0x7fff001fef7b = t577;
    *(uint8_t*)0x7fff001fef7a = t578;
    *(uint8_t*)0x7fff001fef79 = t579;
    *(uint64_t*)0x7fff001fef78 = v13864;

    // 0x180b15369: mov qword ptr [r15 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v14248;

    // 0x180b153aa: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t580;
    *(uint8_t*)0x7fff001fefde = t581;
    *(uint8_t*)0x7fff001fefdd = t582;
    *(uint8_t*)0x7fff001fefdc = t583;
    *(uint8_t*)0x7fff001fefdb = t584;
    *(uint8_t*)0x7fff001fefda = t585;
    *(uint8_t*)0x7fff001fefd9 = t586;
    *(uint64_t*)0x7fff001fefd8 = v14315;

    // 0x1803dcf46: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xcf;
    *(uint64_t*)0x7fff001fee38 = 0x1803dcf4b;

    // 0x1803dcf53: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xcf;
    *(uint64_t*)0x7fff001feff8 = 0x1803dcf58;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v14558;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t587;
    *(uint8_t*)0x7fff001fefee = t588;
    *(uint8_t*)0x7fff001fefed = t589;
    *(uint8_t*)0x7fff001fefec = t590;
    *(uint8_t*)0x7fff001fefeb = t591;
    *(uint8_t*)0x7fff001fefea = t592;
    *(uint8_t*)0x7fff001fefe9 = t593;
    *(uint64_t*)0x7fff001fefe8 = v14562;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t594;
    *(uint8_t*)0x7fff001fefe6 = t595;
    *(uint8_t*)0x7fff001fefe5 = t596;
    *(uint8_t*)0x7fff001fefe4 = t597;
    *(uint8_t*)0x7fff001fefe3 = t598;
    *(uint8_t*)0x7fff001fefe2 = t599;
    *(uint8_t*)0x7fff001fefe1 = t600;
    *(uint64_t*)0x7fff001fefe0 = v14582;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = t601;
    *(uint8_t*)0x7fff001fefde = t602;
    *(uint8_t*)0x7fff001fefdd = t603;
    *(uint8_t*)0x7fff001fefdc = t604;
    *(uint8_t*)0x7fff001fefdb = t605;
    *(uint8_t*)0x7fff001fefda = t606;
    *(uint8_t*)0x7fff001fefd9 = t607;
    *(uint64_t*)0x7fff001fefd8 = v14572;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t608;
    *(uint8_t*)0x7fff001fefd6 = t609;
    *(uint8_t*)0x7fff001fefd5 = t610;
    *(uint8_t*)0x7fff001fefd4 = t611;
    *(uint8_t*)0x7fff001fefd3 = t612;
    *(uint8_t*)0x7fff001fefd2 = t613;
    *(uint8_t*)0x7fff001fefd1 = t614;
    *(uint64_t*)0x7fff001fefd0 = v14578;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v14536;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t615;
    *(uint8_t*)0x7fff001fefc6 = t616;
    *(uint8_t*)0x7fff001fefc5 = t617;
    *(uint8_t*)0x7fff001fefc4 = t618;
    *(uint8_t*)0x7fff001fefc3 = t619;
    *(uint8_t*)0x7fff001fefc2 = t620;
    *(uint8_t*)0x7fff001fefc1 = t621;
    *(uint64_t*)0x7fff001fefc0 = v14592;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t622;
    *(uint8_t*)0x7fff001fefbe = t623;
    *(uint8_t*)0x7fff001fefbd = t624;
    *(uint8_t*)0x7fff001fefbc = t625;
    *(uint8_t*)0x7fff001fefbb = t626;
    *(uint8_t*)0x7fff001fefba = t627;
    *(uint8_t*)0x7fff001fefb9 = t628;
    *(uint64_t*)0x7fff001fefb8 = v14570;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v14724;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v14724;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t629;
    *(uint8_t*)0x7fff001fefb6 = t630;
    *(uint8_t*)0x7fff001fefb5 = t631;
    *(uint8_t*)0x7fff001fefb4 = t632;
    *(uint8_t*)0x7fff001fefb3 = t633;
    *(uint8_t*)0x7fff001fefb2 = t634;
    *(uint8_t*)0x7fff001fefb1 = t635;
    *(uint64_t*)0x7fff001fefb0 = v14718;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v14823;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v14720;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t636;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v14842;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t637;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t638;
    *(uint8_t*)0x7fff001fefa6 = t639;
    *(uint8_t*)0x7fff001fefa5 = t640;
    *(uint8_t*)0x7fff001fefa4 = t641;
    *(uint8_t*)0x7fff001fefa3 = t642;
    *(uint8_t*)0x7fff001fefa2 = t643;
    *(uint8_t*)0x7fff001fefa1 = t644;
    *(uint64_t*)0x7fff001fefa0 = v14564;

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
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;
```
