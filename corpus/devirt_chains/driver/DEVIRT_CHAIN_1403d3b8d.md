# Devirtualized pseudocode — chain driver_1403d3b8d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d3b8d` |
| seed | `0xfe87676943158ac6` |
| insns_emulated | `4000` |
| expected_insns | `6728` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142a51631` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3615 |
| raw mem_writes | 2708 |
| stmts after lifting | 6323 |
| constant-only writes before fold | 4496 |
| constant-only writes after fold  | 4496 |
| byte-stores coalesced | 282 |
| stmts killed by DCE | 3127 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x16538b272cd05607
   rdx = 0xe019bdc7f254fd79
   r12 = 0x76
   r13 = 0x0
   rsp = 0x7fff001fe9a0
   rip = 0x142a5163b
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2811)
    t2 = zext<?>(v2814)
    t3 = zext<?>(v2835)
    t4 = zext<?>(v2838)
    t5 = (v2846 >> 0x1b)
    t6 = zext<?>(v2868)
    t7 = zext<?>(v2871)
    t8 = (v2848 >> 0x36)
    t9 = zext<?>(v2940)
   t10 = zext<?>(v2949)
   t11 = zext<?>(v2954)
   t12 = (v2950 << 0x1b)
   t13 = (v2839 + v2962)
   t14 = (v3020 << 0x36)
   t15 = (v3016 & v3035)
   t16 = (v3037 | v3028)
   t17 = (v3134 - v3051)
   t18 = (v3171 + v3163)
   t19 = (v3163 + v2058)
   t20 = zext<?>(v3215)
   t21 = zext<?>(v3218)
   t22 = zext<?>(v3227)
   t23 = zext<?>(v3243)
   t24 = zext<?>(v3252)
   t25 = (v3244 << 0x1b)
   t26 = (v3228 | v3260)
   t27 = concat(0x0, (extract<15:0>(v2924) + zext<?>(v3276)))
   t28 = (v3267 & v3035)
   t29 = zext<?>(v3298)
   t30 = (v3299 << 0x36)
   t31 = (v3290 | v3301)
   t32 = (v3527 - v3308)
   t33 = zext<?>(v4913)
   t34 = (v4918 >> 0x22)
   t35 = -(v4940)
   t36 = (v4950 & v4952)
   t37 = (v4980 - v4961)
   t38 = (v4992 & v4952)
   t39 = concat(0x0, (((~(v5010) & ~(v5014)) == 1) ? 0x1 : 0x0))
   t40 = (v4984 - v4914)
   t41 = (v5026 & v4952)
   t42 = zext<?>(v5043)
   t43 = zext<?>(v5060)
   t44 = zext<?>(v5077)
   t45 = (v5086 + v5018)
   t46 = zext<?>(v5098)
   t47 = (v5088 >> 0x3)
   t48 = zext<?>(v5114)
   t49 = zext<?>(v5132)
   t50 = zext<?>(v5141)
   t51 = zext<?>(v5149)
   t52 = (v5157 >> 0x3f)
   t53 = (v4914 + v4961)
   t54 = (v5177 & v4952)
   t55 = concat(0x0, (((~(v5188) & ~(v5192)) == 1) ? 0x1 : 0x0))
   t56 = (v5198 + 0x18)
   t57 = (v5200 & v4952)
   t58 = zext<?>(v5234)
   t59 = (v5099 << 0x22)
   t60 = (v5254 | v5028)
   t61 = zext<?>(v5270)
   t62 = zext<?>(v5278)
   t63 = concat(extract<63:8>(v5279), (extract<7:0>(v5278) ^ extract<7:0>(v5159)))
   t64 = zext<?>(v5293)
   t65 = concat(extract<63:8>(v5294), (extract<7:0>(v5159) ^ extract<7:0>(v5149)))
   t66 = (v5305 ^ v5303)
   t67 = (v5307 * v5303)
   t68 = (v5318 >> 0x3c)
   t69 = (v5327 >> 0x20)
   t70 = zext<?>(v5340)
   t71 = (v5333 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t72 = concat(extract<63:8>(v5294), ((extract<7:0>(v5159) ^ extract<7:0>(v5149)) & (extract<7:0>(v5278) ^ extract<7:0>(v5159))))
   t73 = concat(extract<63:8>(v5294), (((extract<7:0>(v5159) ^ extract<7:0>(v5149)) & (extract<7:0>(v5278) ^ extract<7:0>(v5159))) ^ extract<7:0>(v5149)))
   t74 = (v5343 ^ v5314)
   t75 = (v5364 * v5303)
   t76 = (v5377 ^ v5375)
   t77 = (v5379 * v5375)
   t78 = (v5390 >> 0x3c)
   t79 = (v5399 >> 0x20)
   t80 = zext<?>(v5410)
   t81 = (v5403 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t82 = (v5413 ^ v5386)
   t83 = (v5420 * v5375)
   t84 = (v5371 ^ v5427)
   t85 = (v5438 ^ v5431)
   t86 = (v5449 ^ v5447)
   t87 = (v5451 * v5447)
   t88 = (v5462 >> 0x3c)
   t89 = (v5471 >> 0x20)
   t90 = zext<?>(v5482)
   t91 = (v5475 >> (zext<64>(extract<7:0>(v5464)) & 0x3f))
   t92 = (v5485 ^ v5458)
   t93 = (v5492 * v5447)
   t94 = (v5499 ^ v5427)
   t95 = (v5510 ^ v5503)
   t96 = (v5512 | v5440)
   t97 = (v5261 ^ v5526)
   t98 = (v5528 * v5526)
   t99 = (v5539 >> 0x3c)
  t100 = (v5548 >> 0x20)
  t101 = zext<?>(v5559)
  t102 = (v5552 >> (zext<64>(extract<7:0>(v5541)) & 0x3f))
  t103 = (v5562 ^ v5535)
  t104 = (v5569 * v5526)
  t105 = (v5576 ^ v5427)
  t106 = (v5587 ^ v5580)
  t107 = (v5589 | v5519)
  t108 = concat(extract<63:8>(v5294), ~((((extract<7:0>(v5159) ^ extract<7:0>(v5149)) & (extract<7:0>(v5278) ^ extract<7:0>(v5159))) ^ extract<7:0>(v5149))))
  t109 = concat(extract<63:8>(v5596), ((v5601 == 0) ? 0x1 : 0x0))
  t110 = concat(extract<63:8>(v5596), (((v5601 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5159) ^ extract<7:0>(v5149)) & (extract<7:0>(v5278) ^ extract<7:0>(v5159))) ^ extract<7:0>(v5149)))))
  t111 = concat(extract<63:8>(v5159), (extract<7:0>(v5159) ^ (((v5601 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5159) ^ extract<7:0>(v5149)) & (extract<7:0>(v5278) ^ extract<7:0>(v5159))) ^ extract<7:0>(v5149))))))
  t112 = concat(extract<63:8>(v5159), ((extract<7:0>(v5159) ^ (((v5601 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5159) ^ extract<7:0>(v5149)) & (extract<7:0>(v5278) ^ extract<7:0>(v5159))) ^ extract<7:0>(v5149))))) & (extract<7:0>(v5278) ^ extract<7:0>(v5159))))
  t113 = concat(extract<63:8>(v5159), (((extract<7:0>(v5159) ^ (((v5601 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5159) ^ extract<7:0>(v5149)) & (extract<7:0>(v5278) ^ extract<7:0>(v5159))) ^ extract<7:0>(v5149))))) & (extract<7:0>(v5278) ^ extract<7:0>(v5159))) ^ (((v5601 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5159) ^ extract<7:0>(v5149)) & (extract<7:0>(v5278) ^ extract<7:0>(v5159))) ^ extract<7:0>(v5149))))))
  t114 = zext<?>(v5656)
  t115 = (v5670 | v5657)
  t116 = (v4900 * v5672)
  t117 = (v5640 + v5679)
  t118 = (v5720 * v5683)
  t119 = (v5738 + v5746)
  t120 = (v5781 * v5683)
  t121 = (v5799 + v5807)
  t122 = (v5842 * v5683)
  t123 = (v5860 + v5868)
  t124 = (v5944 & v5946)
  t125 = (v5955 + v5942)
  t126 = (v5957 & v5946)
  t127 = (v5972 >> 0x22)
  t128 = zext<?>(v5989)
  t129 = (v5990 << 0x22)
  t130 = (v5998 | v5965)
  t131 = (v6046 * v5683)
  t132 = (v6064 + v6085)
  t133 = (v6120 * v6072)
  t134 = (v6138 + v6146)
  t135 = (v6496 ^ v3924)
  t136 = (v12439 * v5683)
  t137 = (v12453 + v12447)
  t138 = (v12461 - v12412)
  t139 = (v12477 + v12469)
  t140 = (v12495 + v12505)
  t141 = (v12545 - v12537)
  t142 = (v12555 + v12547)
  t143 = (v12567 + v12575)
  t144 = concat(extract<63:8>(v12579), 0x0)
  t145 = (v16168 ^ v16164)
  t146 = (v16170 * v16164)
  t147 = (v16181 >> 0x20)
  t148 = (v16192 >> 0x3c)
  t149 = (v16185 >> (zext<64>(extract<7:0>(v16194)) & 0x3f))
  t150 = (v16166 ^ v16208)
  t151 = (v16210 * v16208)
  t152 = (v16221 >> 0x20)
  t153 = (v16232 >> 0x3c)
  t154 = (v16225 >> (zext<64>(extract<7:0>(v16234)) & 0x3f))
  t155 = concat(extract<63:8>(v16248), (v5655 & 0x1))
  t156 = zext<?>(v16260)
  t157 = (v16570 * v16261)
  t158 = (v16621 - v16609)
  t159 = (v16650 + v16629)
  t160 = (v16201 ^ v16177)
  t161 = (v16660 * v16667)
  t162 = (v16241 ^ v16217)
  t163 = (v16673 * v16680)
  t164 = (v16690 + v16637)
  t165 = (v16669 ^ v16682)
  t166 = concat(extract<63:8>(v16760), ((v16775 == 0) ? 0x1 : 0x0))
  t167 = (v16781 ^ v16777)
  t168 = (v16789 * v16777)
  t169 = (v16800 >> 0x20)
  t170 = (v16813 >> 0x3c)
  t171 = (v16806 >> (zext<64>(extract<7:0>(v16815)) & 0x3f))
  t172 = (v16822 ^ v16796)
  t173 = (v16829 * v16777)
  t174 = (v16836 ^ v16682)
  t175 = concat(0x5a99870a4a2cb8, ((v16855 == 0) ? 0x1 : 0x0))
  t176 = (v16865 ^ v16857)
  t177 = (v16867 * v16857)
  t178 = (v16878 >> 0x20)
  t179 = (v16889 >> 0x3c)
  t180 = (v16882 >> (zext<64>(extract<7:0>(v16891)) & 0x3f))
  t181 = (v16898 ^ v16874)
  t182 = (v16905 * v16857)
  t183 = (v16912 ^ v16682)
  t184 = concat(0x5a99870a4a2cb8, (((v16855 == 0) ? 0x1 : 0x0) | ((v16775 == 0) ? 0x1 : 0x0)))
  t185 = concat(extract<63:8>(v16779), ((v16938 == 0) ? 0x1 : 0x0))
  t186 = concat(0x5a99870a4a2cb8, ((((v16855 == 0) ? 0x1 : 0x0) | ((v16775 == 0) ? 0x1 : 0x0)) | ((v16938 == 0) ? 0x1 : 0x0)))
  t187 = zext<?>(v17210)
  t188 = zext<?>(v17246)
  t189 = (v17295 - v16609)
  t190 = (v17319 + v17311)
  t191 = (v17321 * v17247)
  t192 = (v17329 + v16741)
  t193 = (v17365 - v17367)
  t194 = -(v17502)
  t195 = (v17369 - v17502)
  t196 = (v17502 + v17367)
  t197 = (v17530 + v17538)
  t198 = (v17522 - v17538)
  t199 = (v17560 | v17333)
  t200 = (v17550 * v17578)
  t201 = (v17585 + v17542)
  t202 = extract<63:56>(v2048)
  t203 = extract<55:48>(v2048)
  t204 = extract<47:40>(v2048)
  t205 = extract<39:32>(v2048)
  t206 = extract<31:24>(v2048)
  t207 = extract<23:16>(v2048)
  t208 = extract<15:8>(v2048)
  t209 = extract<63:56>(v2050)
  t210 = extract<55:48>(v2050)
  t211 = extract<47:40>(v2050)
  t212 = extract<39:32>(v2050)
  t213 = extract<31:24>(v2050)
  t214 = extract<23:16>(v2050)
  t215 = extract<15:8>(v2050)
  t216 = extract<63:56>(v2054)
  t217 = extract<55:48>(v2054)
  t218 = extract<47:40>(v2054)
  t219 = extract<39:32>(v2054)
  t220 = extract<31:24>(v2054)
  t221 = extract<23:16>(v2054)
  t222 = extract<15:8>(v2054)
  t223 = extract<63:56>(v2058)
  t224 = extract<55:48>(v2058)
  t225 = extract<47:40>(v2058)
  t226 = extract<39:32>(v2058)
  t227 = extract<31:24>(v2058)
  t228 = extract<23:16>(v2058)
  t229 = extract<15:8>(v2058)
  t230 = extract<63:56>(v2056)
  t231 = extract<55:48>(v2056)
  t232 = extract<47:40>(v2056)
  t233 = extract<39:32>(v2056)
  t234 = extract<31:24>(v2056)
  t235 = extract<23:16>(v2056)
  t236 = extract<15:8>(v2056)
  t237 = extract<63:56>(v2051)
  t238 = extract<55:48>(v2051)
  t239 = extract<47:40>(v2051)
  t240 = extract<39:32>(v2051)
  t241 = extract<31:24>(v2051)
  t242 = extract<23:16>(v2051)
  t243 = extract<15:8>(v2051)
  t244 = extract<63:56>(v2053)
  t245 = extract<55:48>(v2053)
  t246 = extract<47:40>(v2053)
  t247 = extract<39:32>(v2053)
  t248 = extract<31:24>(v2053)
  t249 = extract<23:16>(v2053)
  t250 = extract<15:8>(v2053)
  t251 = extract<63:56>(v2055)
  t252 = extract<55:48>(v2055)
  t253 = extract<47:40>(v2055)
  t254 = extract<39:32>(v2055)
  t255 = extract<31:24>(v2055)
  t256 = extract<23:16>(v2055)
  t257 = extract<15:8>(v2055)
  t258 = extract<63:56>(v2057)
  t259 = extract<55:48>(v2057)
  t260 = extract<47:40>(v2057)
  t261 = extract<39:32>(v2057)
  t262 = extract<31:24>(v2057)
  t263 = extract<23:16>(v2057)
  t264 = extract<15:8>(v2057)
  t265 = extract<63:56>(v2403)
  t266 = extract<55:48>(v2403)
  t267 = extract<47:40>(v2403)
  t268 = extract<39:32>(v2403)
  t269 = extract<31:24>(v2403)
  t270 = extract<23:16>(v2403)
  t271 = extract<15:8>(v2403)
  t272 = extract<63:56>(v2059)
  t273 = extract<55:48>(v2059)
  t274 = extract<47:40>(v2059)
  t275 = extract<39:32>(v2059)
  t276 = extract<31:24>(v2059)
  t277 = extract<23:16>(v2059)
  t278 = extract<15:8>(v2059)
  t279 = extract<63:56>(v2049)
  t280 = extract<55:48>(v2049)
  t281 = extract<47:40>(v2049)
  t282 = extract<39:32>(v2049)
  t283 = extract<31:24>(v2049)
  t284 = extract<23:16>(v2049)
  t285 = extract<15:8>(v2049)
  t286 = extract<31:0>(v2807)
  t287 = (v2811 & 0x7ffffff)
  t288 = (v2835 & 0x7ffffff)
  t289 = extract<63:56>(v2807)
  t290 = extract<55:48>(v2807)
  t291 = extract<47:40>(v2807)
  t292 = extract<39:32>(v2807)
  t293 = extract<31:24>(v2807)
  t294 = extract<23:16>(v2807)
  t295 = extract<15:8>(v2807)
  t296 = extract<31:0>(v2861)
  t297 = (v2868 & 0x7ffffff)
  t298 = extract<31:0>(v2924)
  t299 = (v2949 & 0x7ffffff)
  t300 = extract<63:56>(v3044)
  t301 = extract<55:48>(v3044)
  t302 = extract<47:40>(v3044)
  t303 = extract<39:32>(v3044)
  t304 = extract<31:24>(v3044)
  t305 = extract<23:16>(v3044)
  t306 = extract<15:8>(v3044)
  t307 = extract<63:56>(v3144)
  t308 = extract<55:48>(v3144)
  t309 = extract<47:40>(v3144)
  t310 = extract<39:32>(v3144)
  t311 = extract<31:24>(v3144)
  t312 = extract<23:16>(v3144)
  t313 = extract<15:8>(v3144)
  t314 = extract<63:56>(v3173)
  t315 = extract<55:48>(v3173)
  t316 = extract<47:40>(v3173)
  t317 = extract<39:32>(v3173)
  t318 = extract<31:24>(v3173)
  t319 = extract<23:16>(v3173)
  t320 = extract<15:8>(v3173)
  t321 = extract<63:56>(v3192)
  t322 = extract<55:48>(v3192)
  t323 = extract<47:40>(v3192)
  t324 = extract<39:32>(v3192)
  t325 = extract<31:24>(v3192)
  t326 = extract<23:16>(v3192)
  t327 = extract<15:8>(v3192)
  t328 = extract<31:0>(v3213)
  t329 = (v3215 + 0x10)
  t330 = (v3218 & 0x7ffffff)
  t331 = (v3227 - v2838)
  t332 = (extract<31:0>(v2861) + zext<?>(v3237))
  t333 = (0x7ffffff & v3243)
  t334 = (v3252 - v2954)
  t335 = (extract<15:0>(v2924) + zext<?>(v3276))
  t336 = zext<?>(v3297)
  t337 = extract<63:56>(v3768)
  t338 = extract<55:48>(v3768)
  t339 = extract<47:40>(v3768)
  t340 = extract<39:32>(v3768)
  t341 = extract<31:24>(v3768)
  t342 = extract<23:16>(v3768)
  t343 = extract<15:8>(v3768)
  t344 = extract<63:56>(v3820)
  t345 = extract<55:48>(v3820)
  t346 = extract<47:40>(v3820)
  t347 = extract<39:32>(v3820)
  t348 = extract<31:24>(v3820)
  t349 = extract<23:16>(v3820)
  t350 = extract<15:8>(v3820)
  t351 = extract<63:56>(v3898)
  t352 = extract<55:48>(v3898)
  t353 = extract<47:40>(v3898)
  t354 = extract<39:32>(v3898)
  t355 = extract<31:24>(v3898)
  t356 = extract<23:16>(v3898)
  t357 = extract<15:8>(v3898)
  t358 = extract<63:56>(v3911)
  t359 = extract<55:48>(v3911)
  t360 = extract<47:40>(v3911)
  t361 = extract<39:32>(v3911)
  t362 = extract<31:24>(v3911)
  t363 = extract<23:16>(v3911)
  t364 = extract<15:8>(v3911)
  t365 = extract<63:56>(v3924)
  t366 = extract<55:48>(v3924)
  t367 = extract<47:40>(v3924)
  t368 = extract<39:32>(v3924)
  t369 = extract<31:24>(v3924)
  t370 = extract<23:16>(v3924)
  t371 = extract<15:8>(v3924)
  t372 = extract<63:56>(v3937)
  t373 = extract<55:48>(v3937)
  t374 = extract<47:40>(v3937)
  t375 = extract<39:32>(v3937)
  t376 = extract<31:24>(v3937)
  t377 = extract<23:16>(v3937)
  t378 = extract<15:8>(v3937)
  t379 = extract<63:56>(v3950)
  t380 = extract<55:48>(v3950)
  t381 = extract<47:40>(v3950)
  t382 = extract<39:32>(v3950)
  t383 = extract<31:24>(v3950)
  t384 = extract<23:16>(v3950)
  t385 = extract<15:8>(v3950)
  t386 = extract<63:56>(v3989)
  t387 = extract<55:48>(v3989)
  t388 = extract<47:40>(v3989)
  t389 = extract<39:32>(v3989)
  t390 = extract<31:24>(v3989)
  t391 = extract<23:16>(v3989)
  t392 = extract<15:8>(v3989)
  t393 = extract<63:56>(v4801)
  t394 = extract<55:48>(v4801)
  t395 = extract<47:40>(v4801)
  t396 = extract<39:32>(v4801)
  t397 = extract<31:24>(v4801)
  t398 = extract<23:16>(v4801)
  t399 = extract<15:8>(v4801)
  t400 = extract<15:0>(v4801)
  t401 = zext<?>(v4912)
  t402 = extract<63:56>(v4920)
  t403 = extract<55:48>(v4920)
  t404 = extract<47:40>(v4920)
  t405 = extract<39:32>(v4920)
  t406 = extract<31:24>(v4920)
  t407 = extract<23:16>(v4920)
  t408 = extract<15:8>(v4920)
  t409 = (v4973 - v4994)
  t410 = (v5028 - v4954)
  t411 = ((extract<31:0>(v5016) + extract<31:0>(v4927)) + zext<?>(v5037))
  t412 = (v4942 - 0x1)
  t413 = ((v5043 + 0xffffffff) + zext<?>(v5054))
  t414 = (v5060 + 0xffffffff)
  t415 = (v5077 - 0x1800)
  t416 = (extract<31:0>(v5107) & 0x7fffffff)
  t417 = (v5114 - 0x7ffffffd)
  t418 = ((v5098 + 0xffffffff) + zext<?>(v5124))
  t419 = (v5132 >> 0x1d)
  t420 = (v5141 & 0x1)
  t421 = extract<63:56>(v4914)
  t422 = extract<55:48>(v4914)
  t423 = extract<47:40>(v4914)
  t424 = extract<39:32>(v4914)
  t425 = extract<31:24>(v4913)
  t426 = extract<23:16>(v4913)
  t427 = (v4914 - v5179)
  t428 = extract<63:56>(v5208)
  t429 = extract<55:48>(v5208)
  t430 = extract<47:40>(v5208)
  t431 = extract<39:32>(v5208)
  t432 = extract<31:24>(v5208)
  t433 = extract<23:16>(v5208)
  t434 = extract<15:8>(v5208)
  t435 = (v5208 - 0x18)
  t436 = ((extract<31:0>(v5196) + 0x1800) + zext<?>(v5228))
  t437 = extract<63:56>(v5235)
  t438 = extract<55:48>(v5235)
  t439 = extract<47:40>(v5235)
  t440 = extract<39:32>(v5235)
  t441 = extract<31:24>(v5234)
  t442 = extract<23:16>(v5234)
  t443 = extract<15:8>(v5234)
  t444 = (v5234 >> 0x1d)
  t445 = (v5270 & 0x1)
  t446 = extract<31:0>(v5159)
  t447 = extract<31:0>(v5320)
  t448 = extract<31:0>(v5392)
  t449 = extract<31:0>(v5464)
  t450 = extract<31:0>(v5541)
  t451 = (((extract<7:0>(v5159) ^ (((v5601 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5159) ^ extract<7:0>(v5149)) & (extract<7:0>(v5278) ^ extract<7:0>(v5159))) ^ extract<7:0>(v5149))))) & (extract<7:0>(v5278) ^ extract<7:0>(v5159))) ^ (((v5601 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5159) ^ extract<7:0>(v5149)) & (extract<7:0>(v5278) ^ extract<7:0>(v5159))) ^ extract<7:0>(v5149)))))
  t452 = zext<?>(v5655)
  t453 = extract<63:56>(v5657)
  t454 = extract<55:48>(v5657)
  t455 = extract<47:40>(v5657)
  t456 = extract<39:32>(v5657)
  t457 = extract<31:24>(v5656)
  t458 = extract<23:16>(v5656)
  t459 = extract<15:8>(v5656)
  t460 = extract<63:56>(v5882)
  t461 = extract<55:48>(v5882)
  t462 = extract<47:40>(v5882)
  t463 = extract<39:32>(v5882)
  t464 = extract<31:24>(v5882)
  t465 = extract<23:16>(v5882)
  t466 = extract<15:8>(v5882)
  t467 = extract<63:56>(v5897)
  t468 = extract<55:48>(v5897)
  t469 = extract<47:40>(v5897)
  t470 = extract<39:32>(v5897)
  t471 = extract<31:24>(v5897)
  t472 = extract<23:16>(v5897)
  t473 = extract<15:8>(v5897)
  t474 = extract<63:56>(v5912)
  t475 = extract<55:48>(v5912)
  t476 = extract<47:40>(v5912)
  t477 = extract<39:32>(v5912)
  t478 = extract<31:24>(v5912)
  t479 = extract<23:16>(v5912)
  t480 = extract<15:8>(v5912)
  t481 = extract<63:56>(v5927)
  t482 = extract<55:48>(v5927)
  t483 = extract<47:40>(v5927)
  t484 = extract<39:32>(v5927)
  t485 = extract<31:24>(v5927)
  t486 = extract<23:16>(v5927)
  t487 = extract<15:8>(v5927)
  t488 = (v5965 - v5948)
  t489 = ((extract<31:0>(v5974) + extract<31:0>(v4920)) + zext<?>(v5983))
  t490 = extract<63:56>(v6005)
  t491 = extract<55:48>(v6005)
  t492 = extract<47:40>(v6005)
  t493 = extract<39:32>(v6005)
  t494 = extract<31:24>(v6005)
  t495 = extract<23:16>(v6005)
  t496 = extract<15:8>(v6005)
  t497 = extract<63:56>(v5683)
  t498 = extract<55:48>(v5683)
  t499 = extract<47:40>(v5683)
  t500 = extract<39:32>(v5683)
  t501 = extract<31:24>(v5683)
  t502 = extract<23:16>(v5683)
  t503 = extract<15:8>(v5683)
  t504 = extract<63:56>(v6444)
  t505 = extract<55:48>(v6444)
  t506 = extract<47:40>(v6444)
  t507 = extract<39:32>(v6444)
  t508 = extract<31:24>(v6444)
  t509 = extract<23:16>(v6444)
  t510 = extract<15:8>(v6444)
  t511 = extract<63:56>(v6459)
  t512 = extract<55:48>(v6459)
  t513 = extract<47:40>(v6459)
  t514 = extract<39:32>(v6459)
  t515 = extract<31:24>(v6459)
  t516 = extract<23:16>(v6459)
  t517 = extract<15:8>(v6459)
  t518 = extract<63:56>(v6504)
  t519 = extract<55:48>(v6504)
  t520 = extract<47:40>(v6504)
  t521 = extract<39:32>(v6504)
  t522 = extract<31:24>(v6504)
  t523 = extract<23:16>(v6504)
  t524 = extract<15:8>(v6504)
  t525 = extract<63:56>(v12509)
  t526 = extract<55:48>(v12509)
  t527 = extract<47:40>(v12509)
  t528 = extract<39:32>(v12509)
  t529 = extract<31:24>(v12509)
  t530 = extract<23:16>(v12509)
  t531 = extract<15:8>(v12509)
  t532 = extract<63:56>(v12579)
  t533 = extract<55:48>(v12579)
  t534 = extract<47:40>(v12579)
  t535 = extract<39:32>(v12579)
  t536 = extract<31:24>(v12579)
  t537 = extract<23:16>(v12579)
  t538 = extract<15:8>(v12579)
  t539 = (v5655 & 0x1)
  t540 = zext<?>(v16259)
  t541 = extract<63:56>(v16261)
  t542 = extract<55:48>(v16261)
  t543 = extract<47:40>(v16261)
  t544 = extract<39:32>(v16261)
  t545 = extract<31:24>(v16260)
  t546 = extract<23:16>(v16260)
  t547 = extract<15:8>(v16260)
  t548 = extract<63:56>(v16609)
  t549 = extract<55:48>(v16609)
  t550 = extract<47:40>(v16609)
  t551 = extract<39:32>(v16609)
  t552 = extract<31:24>(v16609)
  t553 = extract<23:16>(v16609)
  t554 = extract<15:8>(v16609)
  t555 = extract<63:56>(v16741)
  t556 = extract<55:48>(v16741)
  t557 = extract<47:40>(v16741)
  t558 = extract<39:32>(v16741)
  t559 = extract<31:24>(v16741)
  t560 = extract<23:16>(v16741)
  t561 = extract<15:8>(v16741)
  t562 = (v16760 - v16767)
  t563 = ((v16775 == 0) ? 0x1 : 0x0)
  t564 = (v16840 - v16847)
  t565 = (v16916 - v16930)
  t566 = ((v16938 == 0) ? 0x1 : 0x0)
  t567 = ((((v16855 == 0) ? 0x1 : 0x0) | ((v16775 == 0) ? 0x1 : 0x0)) | ((v16938 == 0) ? 0x1 : 0x0))
  t568 = zext<?>(v17209)
  t569 = (v17210 & 0x1)
  t570 = extract<63:56>(v17247)
  t571 = extract<55:48>(v17247)
  t572 = extract<47:40>(v17247)
  t573 = extract<39:32>(v17247)
  t574 = extract<31:24>(v17246)
  t575 = extract<23:16>(v17246)
  t576 = extract<15:8>(v17246)
  t577 = extract<63:56>(v17346)
  t578 = extract<55:48>(v17346)
  t579 = extract<47:40>(v17346)
  t580 = extract<39:32>(v17346)
  t581 = extract<31:24>(v17346)
  t582 = extract<23:16>(v17346)
  t583 = extract<15:8>(v17346)
  t584 = extract<63:56>(v17560)
  t585 = extract<55:48>(v17560)
  t586 = extract<47:40>(v17560)
  t587 = extract<39:32>(v17560)
  t588 = extract<63:56>(v17589)
  t589 = extract<55:48>(v17589)
  t590 = extract<47:40>(v17589)
  t591 = extract<39:32>(v17589)
  t592 = extract<31:24>(v17589)
  t593 = extract<23:16>(v17589)
  t594 = extract<15:8>(v17589)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419a3bd9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a4d713: mov rbp, rsp
    rbp = v2770;

    // 0x142a4d716: sub rsp, 0x490
    rsp = 0x7fff001fe9a0;

    // 0x142a4d71d: mov r13, r12
    r13 = v2673;

    // 0x142a4d720: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142a4d72f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142a4d73c: mov ebx, ecx
    rbx = t1;

    // 0x142a4d73e: and ebx, esi
    rbx = t2;

    // 0x142a4d751: lea r12d, [rax + rcx]
    r12 = t3;

    // 0x142a4d755: and r12d, esi
    r12 = t4;

    // 0x142a4d758: mov r15, rcx
    r15 = v2807;

    // 0x142a4d75b: mov r9, rcx
    r9 = v2807;

    // 0x142a4d765: shr r15, 0x1b
    r15 = t5;

    // 0x142a4d769: mov r8d, r15d
    r8 = t6;

    // 0x142a4d76c: and r8d, esi
    r8 = t7;

    // 0x142a4d76f: mov rcx, rax
    rcx = v2831;

    // 0x142a4d785: shr r9, 0x36
    r9 = t8;

    // 0x142a4d789: mov r10, rax
    r10 = v2831;

    // 0x142a4d790: add r10d, r9d
    r10 = t9;

    // 0x142a4d793: lea r9d, [rcx + r15]
    r9 = t10;

    // 0x142a4d797: mov ebx, r9d
    rbx = t10;

    // 0x142a4d79a: and ebx, esi
    rbx = t11;

    // 0x142a4d79c: shl r9, 0x1b
    r9 = t12;

    // 0x142a4d7bd: lea rax, [r12 + r9]
    rax = t13;

    // 0x142a4d7c4: add r8d, r10d
    r8 = t9;

    // 0x142a4d7c7: shl r8, 0x36
    r8 = t14;

    // 0x142a4d7d5: and rax, r14
    rax = t15;

    // 0x142a4d7d8: or rax, r8
    rax = t16;

    // 0x142a4d7db: mov r8, rax
    r8 = v3044;

    // 0x142a4d7e9: mov r9, qword ptr [r13 + 0x198]
    r9 = v2731;

    // 0x142a4d816: mov rdi, r9
    rdi = v3075;

    // 0x142a4d82c: sub r9, r8
    r9 = t17;

    // 0x142a4d82f: imul r9, rax
    r9 = v3136;

    // 0x142a4d837: mov r8, qword ptr [r13 + 0xa8]
    r8 = v2315;

    // 0x142a4d84b: mov r9, qword ptr [r13 + 0x30]
    r9 = v2050;

    // 0x142a4d84f: add r9, rax
    r9 = t18;

    // 0x142a4d859: add rax, qword ptr [r13 + 0x88]
    rax = t19;

    // 0x142a4d867: mov rax, qword ptr [rbp - 8]
    rax = v2831;

    // 0x142a4d86b: mov rdx, qword ptr [rbp - 0x350]
    rdx = v2807;

    // 0x142a4d872: lea r9d, [rdx + rax]
    r9 = t20;

    // 0x142a4d876: add r9d, 0x10
    r9 = t21;

    // 0x142a4d87a: and r9d, esi
    r9 = t22;

    // 0x142a4d880: adc ecx, r15d
    rcx = t23;

    // 0x142a4d883: and esi, ecx
    rsi = t24;

    // 0x142a4d885: shl rcx, 0x1b
    rcx = t25;

    // 0x142a4d889: or r9, rcx
    r9 = t26;

    // 0x142a4d88e: adc r11w, r10w
    r11 = t27;

    // 0x142a4d892: and r9, r14
    r9 = t28;

    // 0x142a4d895: movzx eax, r11w
    rax = t29;

    // 0x142a4d899: shl rax, 0x36
    rax = t30;

    // 0x142a4d89d: or r9, rax
    r9 = t31;

    // 0x142a4d8bf: mov r13, r8
    r13 = v3159;

    // 0x142a4d8de: mov rdx, qword ptr [rbp - 0x348]
    rdx = v2794;

    // 0x142a4d8f2: mov rbx, rdx
    rbx = v3391;

    // 0x142a4d8f5: xor rbx, rsi
    rbx = v3398;

    // 0x142a4d8fc: mov rax, rbx
    rax = v3409;

    // 0x142a4d90e: mov r14, rbx
    r14 = v3409;

    // 0x142a4d929: mov r15, rdx
    r15 = v3391;

    // 0x142a4d92c: xor r15, rbx
    r15 = v3466;

    // 0x142a4d933: mov rax, r15
    rax = v3477;

    // 0x142a4d93a: mov rdi, r15
    rdi = v3477;

    // 0x142a4d95a: mov rbx, rax
    rbx = v3525;

    // 0x142a4d95d: sub rbx, r9
    rbx = t32;

    // 0x142a4d960: imul rbx, qword ptr [rbp - 0x28]
    rbx = v3529;

    // 0x142a4d991: mov r15, rdx
    r15 = v3391;

    // 0x142a4d99b: xor r15, r14
    r15 = v3593;

    // 0x142a4d9a2: mov rax, r15
    rax = v3615;

    // 0x142a4d9a9: mov r12, r15
    r12 = v3615;

    // 0x142a4d9c8: mov r14, rdi
    r14 = v3521;

    // 0x142a4d9f5: mov r12, rdx
    r12 = v3391;

    // 0x142a4d9f8: xor r12, r13
    r12 = v3709;

    // 0x142a4d9ff: mov rax, r12
    rax = v3720;

    // 0x142a4da06: mov r15, r12
    r15 = v3720;

    // 0x142a4da11: shr r15, cl
    r15 = v3737;

    // 0x142a4da14: mov rdx, qword ptr [rbp - 0x358]
    rdx = v2792;

    // 0x142a4da1b: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x142a4da25: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x142a4da51: mov rax, qword ptr [rdx + 0x50]
    rax = v2054;

    // 0x142a4da8e: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x142a4da9c: mov rax, qword ptr [rdx + 0xe8]
    rax = v2051;

    // 0x142a4daaa: mov rax, qword ptr [rdx + 0xf8]
    rax = v2053;

    // 0x142a4dab8: mov rax, qword ptr [rdx + 0x100]
    rax = v2055;

    // 0x142a4dac6: mov rax, qword ptr [rdx + 0x120]
    rax = v2057;

    // 0x142a4dad4: mov rax, qword ptr [rdx + 0x150]
    rax = v2403;

    // 0x142a4daf8: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x142a4db22: mov rax, qword ptr [rbp - 0x78]
    rax = v3044;

    // 0x142a4db26: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3144;

    // 0x142a4db67: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3541;

    // 0x142a4db81: imul r11, r15
    r11 = v3379;

    // 0x142a4db88: mov r9, qword ptr [rbp - 0x28]
    r9 = v3121;

    // 0x142a4db8c: imul rax, r9
    rax = v4134;

    // 0x142a4dba5: mov r8, qword ptr [rbp - 0x50]
    r8 = v3117;

    // 0x142a4dbac: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3337;

    // 0x142a4dbb0: mov rcx, rsi
    rcx = v4172;

    // 0x142a4dbd3: imul rdi, r15
    rdi = v4186;

    // 0x142a4dbda: imul rcx, r9
    rcx = v4216;

    // 0x142a4dbde: mov rdi, r9
    rdi = v4142;

    // 0x142a4dbe1: mov rcx, qword ptr [rcx + r13]
    rcx = v3807;

    // 0x142a4dbe5: mov r9, rcx
    r9 = v4230;

    // 0x142a4dbf0: mov r11, rcx
    r11 = v4230;

    // 0x142a4dc0e: mov r10, r9
    r10 = v4234;

    // 0x142a4dc26: mov rax, r14
    rax = v4310;

    // 0x142a4dc2f: imul rax, r15
    rax = v4314;

    // 0x142a4dc43: mov r8, rsi
    r8 = v4172;

    // 0x142a4dc66: imul r9, r15
    r9 = v4363;

    // 0x142a4dc6d: imul rax, rdi
    rax = v4334;

    // 0x142a4dc71: imul r8, rdi
    r8 = v4393;

    // 0x142a4dc9d: mov rbx, rdi
    rbx = v4450;

    // 0x142a4dca7: mov rax, rbx
    rax = v4463;

    // 0x142a4dcae: mov r10, rbx
    r10 = v4463;

    // 0x142a4dcd2: mov rbx, rdi
    rbx = v4450;

    // 0x142a4dcdc: mov rax, rbx
    rax = v4520;

    // 0x142a4dce3: mov r12, rbx
    r12 = v4520;

    // 0x142a4dd27: mov r11, rdi
    r11 = v4450;

    // 0x142a4dd31: mov rax, r11
    rax = v4639;

    // 0x142a4dd38: mov r14, r11
    r14 = v4639;

    // 0x142a4dd42: shr r14, cl
    r14 = v4656;

    // 0x142a4dd87: mov rax, rdi
    rax = v4740;

    // 0x142a4dd8e: mov rbx, rdi
    rbx = v4740;

    // 0x142a4ddb2: mov rax, qword ptr [rbp - 0x150]
    rax = v3820;

    // 0x142a4dddb: mov rax, qword ptr [rbp - 0x38]
    rax = v4564;

    // 0x142a4dddf: imul rax, r15
    rax = v4863;

    // 0x142a4dde6: mov rcx, rax
    rcx = v4869;

    // 0x142a4ddf7: mov rax, qword ptr [rbp - 0x48]
    rax = v3337;

    // 0x142a4de0b: imul rcx, qword ptr [rbp - 0x28]
    rcx = v4877;

    // 0x142a4de10: movzx r12d, word ptr [rcx + r13]
    r12 = t33;

    // 0x142a4de15: mov rax, qword ptr [rbp - 0x240]
    rax = v3911;

    // 0x142a4de1c: mov rcx, rax
    rcx = v4916;

    // 0x142a4de1f: shr rcx, 0x22
    rcx = t34;

    // 0x142a4de23: mov rsi, rcx
    rsi = v4920;

    // 0x142a4de2a: mov rcx, r12
    rcx = v4914;

    // 0x142a4de2d: neg rcx
    rcx = t35;

    // 0x142a4de30: mov r11, rcx
    r11 = v4942;

    // 0x142a4de3d: and r11, rdi
    r11 = t36;

    // 0x142a4de40: mov r15, qword ptr [rbp - 0x108]
    r15 = v4230;

    // 0x142a4de47: mov rbx, r15
    rbx = v4961;

    // 0x142a4de50: mov r14, rax
    r14 = v4916;

    // 0x142a4de53: mov r10, rax
    r10 = v4916;

    // 0x142a4de56: sub r14, r15
    r14 = t37;

    // 0x142a4de59: mov rax, r14
    rax = v4984;

    // 0x142a4de5c: and rax, rdi
    rax = t38;

    // 0x142a4de64: seta dl
    rdx = t39;

    // 0x142a4de67: sub r14, r12
    r14 = t40;

    // 0x142a4de6a: mov rax, r14
    rax = v5018;

    // 0x142a4de6d: and rax, rdi
    rax = t41;

    // 0x142a4de73: adc edx, esi
    rdx = t42;

    // 0x142a4de79: adc edx, -1
    rdx = t43;

    // 0x142a4de80: adc edx, -1
    rdx = t44;

    // 0x142a4de8d: add rcx, r14
    rcx = t45;

    // 0x142a4de90: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4234;

    // 0x142a4de94: sub edx, esi
    rdx = t46;

    // 0x142a4de96: shr rcx, 3
    rcx = t47;

    // 0x142a4de9a: and ecx, 0x7fffffff
    rcx = t48;

    // 0x142a4dea6: mov r14d, edx
    r14 = t46;

    // 0x142a4dea9: adc r14d, -1
    r14 = t49;

    // 0x142a4dead: shr r14d, 0x1d
    r14 = t50;

    // 0x142a4deb1: and r14d, 1
    r14 = t51;

    // 0x142a4deb5: mov r11, r10
    r11 = v4982;

    // 0x142a4deb8: shr r11, 0x3f
    r11 = t52;

    // 0x142a4dec3: lea rcx, [r12 + r15]
    rcx = t53;

    // 0x142a4dec7: and rcx, rdi
    rcx = t54;

    // 0x142a4ded2: seta cl
    rcx = t55;

    // 0x142a4ded5: lea r10, [r12 + r15]
    r10 = t53;

    // 0x142a4ded9: add r10, 0x18
    r10 = t56;

    // 0x142a4dedd: and r10, rdi
    r10 = t57;

    // 0x142a4deeb: adc ecx, esi
    rcx = t58;

    // 0x142a4def4: shl rdx, 0x22
    rdx = t59;

    // 0x142a4def8: or rdx, rax
    rdx = t60;

    // 0x142a4defb: mov edi, ecx
    rdi = t58;

    // 0x142a4defd: shr edi, 0x1d
    rdi = t61;

    // 0x142a4df00: and edi, 1
    rdi = t62;

    // 0x142a4df03: xor dil, r11b
    rdi = t63;

    // 0x142a4df06: mov ebx, r11d
    rbx = t64;

    // 0x142a4df09: xor bl, r14b
    rbx = t65;

    // 0x142a4df16: mov r13, rdx
    r13 = v5261;

    // 0x142a4df19: xor r13, r12
    r13 = t66;

    // 0x142a4df1c: imul r13, r12
    r13 = t67;

    // 0x142a4df20: mov rax, r13
    rax = v5314;

    // 0x142a4df23: shr rax, 0x3c
    rax = t68;

    // 0x142a4df27: mov r15, r13
    r15 = v5314;

    // 0x142a4df33: shr r15, cl
    r15 = t69;

    // 0x142a4df36: mov ecx, eax
    rcx = t70;

    // 0x142a4df38: shr r15, cl
    r15 = t71;

    // 0x142a4df3b: and bl, dil
    rbx = t72;

    // 0x142a4df3e: xor bl, r14b
    rbx = t73;

    // 0x142a4df41: xor r15, r13
    r15 = t74;

    // 0x142a4df44: imul r15, r12
    r15 = t75;

    // 0x142a4df52: mov r13, rdx
    r13 = v5261;

    // 0x142a4df55: xor r13, r12
    r13 = t76;

    // 0x142a4df58: imul r13, r12
    r13 = t77;

    // 0x142a4df5c: mov rax, r13
    rax = v5386;

    // 0x142a4df5f: shr rax, 0x3c
    rax = t78;

    // 0x142a4df63: mov r14, r13
    r14 = v5386;

    // 0x142a4df68: shr r14, cl
    r14 = t79;

    // 0x142a4df6b: mov ecx, eax
    rcx = t80;

    // 0x142a4df6d: shr r14, cl
    r14 = t81;

    // 0x142a4df70: xor r14, r13
    r14 = t82;

    // 0x142a4df73: imul r14, r12
    r14 = t83;

    // 0x142a4df77: xor r15, r14
    r15 = t84;

    // 0x142a4df84: xor r12, r15
    r12 = t85;

    // 0x142a4df91: mov r10, rdx
    r10 = v5261;

    // 0x142a4df94: xor r10, r15
    r10 = t86;

    // 0x142a4df97: imul r10, r15
    r10 = t87;

    // 0x142a4df9b: mov rax, r10
    rax = v5458;

    // 0x142a4df9e: shr rax, 0x3c
    rax = t88;

    // 0x142a4dfa2: mov r13, r10
    r13 = v5458;

    // 0x142a4dfa7: shr r13, cl
    r13 = t89;

    // 0x142a4dfaa: mov ecx, eax
    rcx = t90;

    // 0x142a4dfac: shr r13, cl
    r13 = t91;

    // 0x142a4dfaf: xor r13, r10
    r13 = t92;

    // 0x142a4dfb2: imul r13, r15
    r13 = t93;

    // 0x142a4dfb6: xor r13, r14
    r13 = t94;

    // 0x142a4dfc3: xor r15, r13
    r15 = t95;

    // 0x142a4dfc6: or r15, r12
    r15 = t96;

    // 0x142a4dfd3: xor rdx, r10
    rdx = t97;

    // 0x142a4dfd6: imul rdx, r10
    rdx = t98;

    // 0x142a4dfda: mov rax, rdx
    rax = v5535;

    // 0x142a4dfdd: shr rax, 0x3c
    rax = t99;

    // 0x142a4dfe1: mov r12, rdx
    r12 = v5535;

    // 0x142a4dfe6: shr r12, cl
    r12 = t100;

    // 0x142a4dfe9: mov ecx, eax
    rcx = t101;

    // 0x142a4dfeb: shr r12, cl
    r12 = t102;

    // 0x142a4dfee: xor r12, rdx
    r12 = t103;

    // 0x142a4dff1: imul r12, r10
    r12 = t104;

    // 0x142a4dff5: xor r12, r14
    r12 = t105;

    // 0x142a4e002: xor rax, r12
    rax = t106;

    // 0x142a4e005: or rax, r15
    rax = t107;

    // 0x142a4e008: not bl
    rbx = t108;

    // 0x142a4e00a: setne al
    rax = t109;

    // 0x142a4e00d: and al, bl
    rax = t110;

    // 0x142a4e00f: xor r11b, al
    r11 = t111;

    // 0x142a4e012: and r11b, dil
    r11 = t112;

    // 0x142a4e015: mov r14, qword ptr [rbp - 0x60]
    r14 = v3541;

    // 0x142a4e029: xor r11b, al
    r11 = t113;

    // 0x142a4e02c: movzx eax, r11b
    rax = t114;

    // 0x142a4e037: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4845;

    // 0x142a4e03b: or rdx, rax
    rdx = t115;

    // 0x142a4e03e: imul r8, rdx
    r8 = t116;

    // 0x142a4e042: mov r10, rdx
    r10 = v5672;

    // 0x142a4e045: add rcx, r8
    rcx = t117;

    // 0x142a4e048: mov r9, rcx
    r9 = v5685;

    // 0x142a4e055: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3117;

    // 0x142a4e05c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3337;

    // 0x142a4e060: mov rcx, rsi
    rcx = v5706;

    // 0x142a4e083: imul rdx, r10
    rdx = t118;

    // 0x142a4e087: add rcx, rdx
    rcx = t119;

    // 0x142a4e08a: mov r8, rcx
    r8 = v5750;

    // 0x142a4e09a: mov rcx, rsi
    rcx = v5706;

    // 0x142a4e0bd: imul rdx, r10
    rdx = t120;

    // 0x142a4e0c1: add rcx, rdx
    rcx = t121;

    // 0x142a4e0c4: mov rdi, rcx
    rdi = v5811;

    // 0x142a4e0d4: mov rcx, rsi
    rcx = v5706;

    // 0x142a4e0f7: imul rdx, r10
    rdx = t122;

    // 0x142a4e0fb: add rcx, rdx
    rcx = t123;

    // 0x142a4e0fe: mov r11, qword ptr [rbp - 0x28]
    r11 = v3121;

    // 0x142a4e102: imul r9, r11
    r9 = v5693;

    // 0x142a4e10d: imul r8, r11
    r8 = v5758;

    // 0x142a4e118: imul rdi, r11
    rdi = v5819;

    // 0x142a4e123: imul rcx, r11
    rcx = v5872;

    // 0x142a4e12e: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3820;

    // 0x142a4e135: mov rax, rdi
    rax = v5942;

    // 0x142a4e142: and rax, rdx
    rax = t124;

    // 0x142a4e145: mov rcx, qword ptr [rbp - 0x240]
    rcx = v3911;

    // 0x142a4e14c: add rcx, rdi
    rcx = t125;

    // 0x142a4e14f: and rcx, rdx
    rcx = t126;

    // 0x142a4e152: mov rdx, rdi
    rdx = v5942;

    // 0x142a4e155: shr rdx, 0x22
    rdx = t127;

    // 0x142a4e15c: adc edx, dword ptr [rbp - 0x38]
    rdx = t128;

    // 0x142a4e15f: shl rdx, 0x22
    rdx = t129;

    // 0x142a4e163: or rdx, rcx
    rdx = t130;

    // 0x142a4e17a: mov rdi, rsi
    rdi = v5706;

    // 0x142a4e17d: mov rcx, rsi
    rcx = v5706;

    // 0x142a4e1a0: mov rsi, r10
    rsi = v5683;

    // 0x142a4e1a7: imul rdx, r10
    rdx = t131;

    // 0x142a4e1ab: add rcx, rdx
    rcx = t132;

    // 0x142a4e1ae: mov r10, rcx
    r10 = v6089;

    // 0x142a4e1be: mov rcx, rdi
    rcx = v6032;

    // 0x142a4e1e1: imul rdx, rsi
    rdx = t133;

    // 0x142a4e1e5: add rcx, rdx
    rcx = t134;

    // 0x142a4e1e8: mov r9, rcx
    r9 = v6150;

    // 0x142a4e1f5: mov rdx, rbx
    rdx = v5697;

    // 0x142a4e202: mov rax, rdi
    rax = v6032;

    // 0x142a4e226: mov rbx, qword ptr [rbp - 8]
    rbx = v2831;

    // 0x142a4e22a: mov rdi, rbx
    rdi = v6215;

    // 0x142a4e22d: xor rdi, rsi
    rdi = v6213;

    // 0x142a4e234: mov rax, rdi
    rax = v6226;

    // 0x142a4e23e: mov r14, rdx
    r14 = v6162;

    // 0x142a4e249: mov rdx, rdi
    rdx = v6226;

    // 0x142a4e264: mov r8, rbx
    r8 = v6215;

    // 0x142a4e267: mov r15, rbx
    r15 = v6215;

    // 0x142a4e26a: xor r8, rdi
    r8 = v6285;

    // 0x142a4e271: mov rax, r8
    rax = v6298;

    // 0x142a4e278: mov rbx, r8
    rbx = v6298;

    // 0x142a4e28a: xor rbx, r8
    rbx = v6298;

    // 0x142a4e29e: mov rdi, r15
    rdi = v6289;

    // 0x142a4e2a1: xor rdi, rsi
    rdi = v6353;

    // 0x142a4e2a8: mov rax, rdi
    rax = v6364;

    // 0x142a4e2af: mov r8, rdi
    r8 = v6364;

    // 0x142a4e2e8: imul r10, r11
    r10 = v6097;

    // 0x142a4e2f3: imul r9, r11
    r9 = v6158;

    // 0x142a4e31f: xor rdx, qword ptr [rbp - 0x2b8]
    rdx = t135;

    // 0x142a4e34c: mov rdx, r15
    rdx = v6289;

    // 0x142a4e34f: xor rdx, rdi
    rdx = v6556;

    // 0x142a4e356: mov rax, rdx
    rax = v6567;

    // 0x142a4e35d: mov rsi, rdx
    rsi = v6567;

    // 0x142a4e36b: xor rsi, rdx
    rsi = v6567;

    // 0x142a4e3a1: mov rax, qword ptr [rbp - 0x328]
    rax = v4015;

    // 0x142a4e3b9: mov r14, rax
    r14 = v6666;

    // 0x142a4e3bc: add rdx, rcx
    rdx = v6660;

    // 0x142a4e3c7: add rsi, rdx
    rsi = v6673;

    // 0x142a4e3ca: mov rdi, rsi
    rdi = v6685;

    // 0x142a4e3d8: mov rax, rsi
    rax = v6685;

    // 0x142a4e3f6: mov rcx, rsi
    rcx = v6685;

    // 0x142a4e41e: mov rcx, r14
    rcx = v6671;

    // 0x142a4e430: or rax, rcx
    rax = v6848;

    // 0x142a4e433: mov rcx, rsi
    rcx = v6685;

    // 0x142a4e445: or rcx, rax
    rcx = v6855;

    // 0x142a4e448: mov rdx, rsi
    rdx = v6685;

    // 0x142a4e45a: or rdx, rcx
    rdx = v6889;

    // 0x142a4e45d: mov rdi, rsi
    rdi = v6685;

    // 0x142a4e460: mov r15, rsi
    r15 = v6685;

    // 0x142a4e467: mov rax, rdi
    rax = v6934;

    // 0x142a4e482: or rdx, rax
    rdx = v6954;

    // 0x142a4e48f: mov r9, rdx
    r9 = v6970;

    // 0x142a4e492: xor r9, rbx
    r9 = v6977;

    // 0x142a4e499: mov rax, r9
    rax = v6988;

    // 0x142a4e4a0: mov r8, r9
    r8 = v6988;

    // 0x142a4e4b8: mov r11, rdx
    r11 = v6970;

    // 0x142a4e4bb: xor r11, r10
    r11 = v7021;

    // 0x142a4e4c2: mov rax, r11
    rax = v7032;

    // 0x142a4e4c9: mov rsi, r11
    rsi = v7032;

    // 0x142a4e4d7: xor r8, r9
    r8 = v6988;

    // 0x142a4e4ee: mov r11, rax
    r11 = v7089;

    // 0x142a4e524: mov r9, rdx
    r9 = v6970;

    // 0x142a4e527: xor r9, r8
    r9 = v7155;

    // 0x142a4e52e: mov rax, r9
    rax = v7166;

    // 0x142a4e535: mov r10, r9
    r10 = v7166;

    // 0x142a4e54d: or rdi, r11
    rdi = v7153;

    // 0x142a4e571: xor rdx, r9
    rdx = v7245;

    // 0x142a4e578: mov rax, rdx
    rax = v7254;

    // 0x142a4e57f: mov r10, rdx
    r10 = v7254;

    // 0x142a4e5a9: or rdx, r8
    rdx = v7322;

    // 0x142a4e5ac: or rdx, rdi
    rdx = v7324;

    // 0x142a4e5af: mov rax, r14
    rax = v6671;

    // 0x142a4e5bd: mov rsi, r14
    rsi = v6671;

    // 0x142a4e5d6: mov rax, r15
    rax = v6932;

    // 0x142a4e5f6: mov rax, r15
    rax = v6932;

    // 0x142a4e5f9: mov rcx, r15
    rcx = v6932;

    // 0x142a4e620: mov rax, r15
    rax = v7503;

    // 0x142a4e627: mov r12, qword ptr [rbp - 0x58]
    r12 = v3976;

    // 0x142a4e62b: mov r8, r12
    r8 = v7514;

    // 0x142a4e63b: mov rax, r11
    rax = v7535;

    // 0x142a4e642: or rsi, rax
    rsi = v7539;

    // 0x142a4e645: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x142a4e66a: mov rcx, r13
    rcx = v7602;

    // 0x142a4e67c: mov rax, r13
    rax = v7602;

    // 0x142a4e683: mov r9, r15
    r9 = v7503;

    // 0x142a4e68a: mov r10, r12
    r10 = v7514;

    // 0x142a4e68d: mov r14, r12
    r14 = v7514;

    // 0x142a4e6cd: or rsi, rdi
    rsi = v7735;

    // 0x142a4e6d0: mov r12, qword ptr [rbp - 0x70]
    r12 = v3963;

    // 0x142a4e6d4: mov rdi, r12
    rdi = v7758;

    // 0x142a4e6e2: mov rcx, r8
    rcx = v7777;

    // 0x142a4e6e5: mov r9, r8
    r9 = v7777;

    // 0x142a4e6fd: or rsi, rcx
    rsi = v7794;

    // 0x142a4e707: mov rcx, r12
    rcx = v7758;

    // 0x142a4e73f: or rsi, rax
    rsi = v7907;

    // 0x142a4e753: mov rcx, rdi
    rcx = v7956;

    // 0x142a4e756: mov r8, rdi
    r8 = v7956;

    // 0x142a4e771: or rsi, rcx
    rsi = v7973;

    // 0x142a4e7b8: or rsi, rax
    rsi = v8095;

    // 0x142a4e7bb: mov rcx, r12
    rcx = v7758;

    // 0x142a4e7c2: mov rax, r13
    rax = v7602;

    // 0x142a4e7d1: mov rcx, r8
    rcx = v8146;

    // 0x142a4e7d4: mov r9, r8
    r9 = v8146;

    // 0x142a4e7ef: or rsi, rcx
    rsi = v8163;

    // 0x142a4e7fa: mov rcx, r12
    rcx = v7758;

    // 0x142a4e801: mov r8, r13
    r8 = v7602;

    // 0x142a4e839: or rsi, rax
    rsi = v8290;

    // 0x142a4e846: mov r9, rsi
    r9 = v8306;

    // 0x142a4e849: xor r9, rdi
    r9 = v8313;

    // 0x142a4e850: mov rax, r9
    rax = v8324;

    // 0x142a4e857: mov r8, r9
    r8 = v8324;

    // 0x142a4e864: xor r8, r9
    r8 = v8324;

    // 0x142a4e875: mov rdi, rsi
    rdi = v8306;

    // 0x142a4e878: xor rdi, r10
    rdi = v8368;

    // 0x142a4e87f: mov rax, rdi
    rax = v8379;

    // 0x142a4e886: mov r9, rdi
    r9 = v8379;

    // 0x142a4e893: xor r9, rdi
    r9 = v8379;

    // 0x142a4e8bd: mov rdx, rsi
    rdx = v8306;

    // 0x142a4e8c0: xor rdx, r10
    rdx = v8456;

    // 0x142a4e8c7: mov rax, rdx
    rax = v8467;

    // 0x142a4e8ce: mov r9, rdx
    r9 = v8467;

    // 0x142a4e8e1: xor r9, rdx
    r9 = v8467;

    // 0x142a4e907: xor rsi, r9
    rsi = v8541;

    // 0x142a4e90e: mov rax, rsi
    rax = v8550;

    // 0x142a4e915: mov r10, rsi
    r10 = v8550;

    // 0x142a4e922: xor r10, rsi
    r10 = v8550;

    // 0x142a4e941: or rax, rdx
    rax = v8613;

    // 0x142a4e94e: mov rax, r13
    rax = v7602;

    // 0x142a4e95c: mov rcx, r15
    rcx = v7503;

    // 0x142a4e963: mov rdx, r14
    rdx = v7655;

    // 0x142a4e971: mov rax, r13
    rax = v7602;

    // 0x142a4e97c: mov rax, r15
    rax = v7503;

    // 0x142a4e983: mov rdi, r14
    rdi = v7655;

    // 0x142a4e9a2: mov rcx, r12
    rcx = v7758;

    // 0x142a4e9ae: mov rdi, r13
    rdi = v7602;

    // 0x142a4e9c5: mov r8, rcx
    r8 = v8852;

    // 0x142a4e9e0: mov rax, r12
    rax = v7758;

    // 0x142a4e9e7: mov rcx, r13
    rcx = v7602;

    // 0x142a4ea1b: mov r11, qword ptr [rbp - 0x2a8]
    r11 = v6671;

    // 0x142a4ea3c: mov r8, rdi
    r8 = v9033;

    // 0x142a4eacf: mov rcx, r13
    rcx = v7602;

    // 0x142a4eadd: mov rcx, r15
    rcx = v7503;

    // 0x142a4eae4: mov rdi, r14
    rdi = v7655;

    // 0x142a4eb1e: mov rsi, r12
    rsi = v7758;

    // 0x142a4eb27: mov rax, rcx
    rax = v9434;

    // 0x142a4eb2a: mov rdx, rcx
    rdx = v9434;

    // 0x142a4eb38: or r10, rax
    r10 = v9451;

    // 0x142a4eb88: or r10, rax
    r10 = v9575;

    // 0x142a4eb8b: mov r12, r14
    r12 = v7655;

    // 0x142a4eba7: mov rcx, r9
    rcx = v9636;

    // 0x142a4ebc2: or r10, rcx
    r10 = v9640;

    // 0x142a4ec0f: or r10, rax
    r10 = v9763;

    // 0x142a4ec2c: mov rdx, r9
    rdx = v9835;

    // 0x142a4ec47: or r10, rdx
    r10 = v9839;

    // 0x142a4ec94: or r10, rax
    r10 = v9962;

    // 0x142a4eca8: mov rcx, rdi
    rcx = v10022;

    // 0x142a4ecab: mov r8, rdi
    r8 = v10022;

    // 0x142a4ecc6: or r10, rcx
    r10 = v10039;

    // 0x142a4ed17: or r10, rax
    r10 = v10177;

    // 0x142a4ed24: mov r9, r10
    r9 = v10193;

    // 0x142a4ed27: xor r9, rdx
    r9 = v10200;

    // 0x142a4ed2e: mov rax, r9
    rax = v10211;

    // 0x142a4ed35: mov rdi, r9
    rdi = v10211;

    // 0x142a4ed4a: xor rdi, r9
    rdi = v10211;

    // 0x142a4ed5b: mov r9, r10
    r9 = v10193;

    // 0x142a4ed5e: xor r9, rsi
    r9 = v10257;

    // 0x142a4ed65: mov rax, r9
    rax = v10268;

    // 0x142a4ed6c: mov r11, r9
    r11 = v10268;

    // 0x142a4ed9c: or rax, qword ptr [rbp - 0x1d8]
    rax = v10333;

    // 0x142a4edb4: mov r8, r10
    r8 = v10193;

    // 0x142a4edb7: xor r8, rsi
    r8 = v10353;

    // 0x142a4edbe: mov rax, r8
    rax = v10364;

    // 0x142a4edc5: mov r9, r8
    r9 = v10364;

    // 0x142a4edf9: mov r11, qword ptr [rbp - 0x70]
    r11 = v3963;

    // 0x142a4ee39: mov rax, r15
    rax = v7503;

    // 0x142a4ee40: mov rcx, r12
    rcx = v9598;

    // 0x142a4ee6a: mov rsi, r15
    rsi = v7503;

    // 0x142a4ee71: mov r8, r12
    r8 = v9598;

    // 0x142a4ee74: mov r13, r12
    r13 = v9598;

    // 0x142a4eeb4: mov rbx, qword ptr [rbp - 0x2a8]
    rbx = v6671;

    // 0x142a4eec9: mov r9, rdx
    r9 = v10800;

    // 0x142a4eee4: mov rsi, rbx
    rsi = v10781;

    // 0x142a4efaa: mov rcx, r9
    rcx = v11194;

    // 0x142a4efb8: or rax, rcx
    rax = v11198;

    // 0x142a4efed: mov rdx, rcx
    rdx = v11299;

    // 0x142a4f008: or rax, rdx
    rax = v11314;

    // 0x142a4f00b: mov rcx, r11
    rcx = v10454;

    // 0x142a4f012: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v8642;

    // 0x142a4f020: mov rcx, r12
    rcx = v11367;

    // 0x142a4f034: or rax, rcx
    rax = v11371;

    // 0x142a4f037: mov rcx, rsi
    rcx = v11357;

    // 0x142a4f03f: mov rdx, rcx
    rdx = v11404;

    // 0x142a4f042: mov rcx, r11
    rcx = v10454;

    // 0x142a4f07b: or rax, rcx
    rax = v11488;

    // 0x142a4f092: mov r8, rdx
    r8 = v11532;

    // 0x142a4f095: mov r9, rdx
    r9 = v11532;

    // 0x142a4f0b0: or rax, r8
    rax = v11549;

    // 0x142a4f0c5: mov rdx, qword ptr [rbp - 0x100]
    rdx = v9297;

    // 0x142a4f0fb: or rax, rcx
    rax = v11669;

    // 0x142a4f0fe: mov rdx, r15
    rdx = v7503;

    // 0x142a4f105: mov rcx, r13
    rcx = v10674;

    // 0x142a4f111: mov rdx, rsi
    rdx = v11718;

    // 0x142a4f114: mov r8, rsi
    r8 = v11718;

    // 0x142a4f12c: or rax, rdx
    rax = v11735;

    // 0x142a4f138: mov rdx, r13
    rdx = v10674;

    // 0x142a4f174: or rax, rcx
    rax = v11855;

    // 0x142a4f181: mov r9, rax
    r9 = v11871;

    // 0x142a4f184: xor r9, rsi
    r9 = v11878;

    // 0x142a4f18b: mov rdx, r9
    rdx = v11889;

    // 0x142a4f199: mov rcx, r9
    rcx = v11889;

    // 0x142a4f1ad: mov r15, rax
    r15 = v11871;

    // 0x142a4f1b0: xor r15, r8
    r15 = v11922;

    // 0x142a4f1b7: mov r14, r15
    r14 = v11933;

    // 0x142a4f1bf: mov rcx, r15
    rcx = v11933;

    // 0x142a4f1d0: xor r14, r15
    r14 = v11933;

    // 0x142a4f1f8: xor r10, rdx
    r10 = v12012;

    // 0x142a4f1ff: mov rsi, r10
    rsi = v12021;

    // 0x142a4f207: mov rcx, r10
    rcx = v12021;

    // 0x142a4f239: mov rsi, rax
    rsi = v11871;

    // 0x142a4f23c: xor rsi, rdx
    rsi = v12089;

    // 0x142a4f243: mov rdi, rsi
    rdi = v12100;

    // 0x142a4f24b: mov rcx, rsi
    rcx = v12100;

    // 0x142a4f255: xor rdi, rsi
    rdi = v12100;

    // 0x142a4f27d: xor rax, rdx
    rax = v12168;

    // 0x142a4f284: mov rsi, rax
    rsi = v12177;

    // 0x142a4f28c: mov rcx, rax
    rcx = v12177;

    // 0x142a4f296: xor rsi, rax
    rsi = v12177;

    // 0x142a4f2be: mov rax, qword ptr [rbp - 8]
    rax = v2831;

    // 0x142a4f2c2: mov rdi, rax
    rdi = v12247;

    // 0x142a4f2c5: xor rdi, rcx
    rdi = v12245;

    // 0x142a4f2cc: mov r13, rdi
    r13 = v12258;

    // 0x142a4f2d7: mov rcx, rdi
    rcx = v12258;

    // 0x142a4f2eb: mov rsi, rax
    rsi = v12247;

    // 0x142a4f2ee: mov rbx, rax
    rbx = v12247;

    // 0x142a4f2f1: xor rsi, rcx
    rsi = v12291;

    // 0x142a4f2f8: mov r11, rsi
    r11 = v12304;

    // 0x142a4f301: mov rcx, rsi
    rcx = v12304;

    // 0x142a4f315: mov rdx, rbx
    rdx = v12295;

    // 0x142a4f318: xor rdx, rax
    rdx = v12335;

    // 0x142a4f31f: mov rax, rdx
    rax = v12346;

    // 0x142a4f328: mov rcx, rdx
    rcx = v12346;

    // 0x142a4f332: or r9, qword ptr [rbp - 0x278]
    r9 = v12087;

    // 0x142a4f339: or r9, qword ptr [rbp - 0x280]
    r9 = v12377;

    // 0x142a4f340: or r10, r8
    r10 = v12166;

    // 0x142a4f349: imul r10, qword ptr [rbp - 0xa8]
    r10 = v6194;

    // 0x142a4f35b: mov r14, qword ptr [rbp - 0x50]
    r14 = v3117;

    // 0x142a4f362: mov r9, qword ptr [rbp - 0x48]
    r9 = v3337;

    // 0x142a4f376: imul r8, qword ptr [rbp - 0x40]
    r8 = t136;

    // 0x142a4f37b: mov r9, qword ptr [rbp - 0x290]
    r9 = v6164;

    // 0x142a4f385: add rcx, r8
    rcx = t137;

    // 0x142a4f388: sub rcx, r10
    rcx = t138;

    // 0x142a4f395: add r8, rcx
    r8 = t139;

    // 0x142a4f3a2: mov r10, qword ptr [rbp - 0x28]
    r10 = v3121;

    // 0x142a4f3a6: imul r8, r10
    r8 = v12479;

    // 0x142a4f3aa: add r9, r8
    r9 = t140;

    // 0x142a4f3c8: mov r8, qword ptr [rbp - 0x240]
    r8 = v3911;

    // 0x142a4f3cf: sub r8, rcx
    r8 = t141;

    // 0x142a4f3dc: add r9, r8
    r9 = t142;

    // 0x142a4f3ec: imul r9, r10
    r9 = v12557;

    // 0x142a4f3f0: add r8, r9
    r8 = t143;

    // 0x142a4f40b: xor r11, rsi
    r11 = v12304;

    // 0x142a4f469: mov rdx, rbx
    rdx = v12295;

    // 0x142a4f46c: sete r8b
    r8 = t144;

    // 0x142a4f474: xor rdx, rax
    rdx = v12703;

    // 0x142a4f47b: mov rsi, rdx
    rsi = v12720;

    // 0x142a4f484: mov rcx, rdx
    rcx = v12720;

    // 0x142a4f48e: xor rsi, rdx
    rsi = v12720;

    // 0x142a4f4b1: mov rdi, rcx
    rdi = v12796;

    // 0x142a4f4c5: mov rdx, rbx
    rdx = v12295;

    // 0x142a4f4c8: xor rdx, rax
    rdx = v12811;

    // 0x142a4f4cf: mov rsi, rdx
    rsi = v12822;

    // 0x142a4f4d8: mov rcx, rdx
    rcx = v12822;

    // 0x142a4f510: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6934;

    // 0x142a4f52f: mov rax, qword ptr [rbp - 0x230]
    rax = v6898;

    // 0x142a4f542: mov rax, qword ptr [rbp - 0x228]
    rax = v6715;

    // 0x142a4f54d: or rcx, rax
    rcx = v12981;

    // 0x142a4f550: mov rax, qword ptr [rbp - 0x218]
    rax = v6695;

    // 0x142a4f568: or rcx, rax
    rcx = v12997;

    // 0x142a4f56b: mov rax, qword ptr [rbp - 0x210]
    rax = v6830;

    // 0x142a4f583: or rcx, rax
    rcx = v13022;

    // 0x142a4f586: mov rax, qword ptr [rbp - 0xb0]
    rax = v7566;

    // 0x142a4f598: or rax, rcx
    rax = v13038;

    // 0x142a4f5a5: mov r9, rax
    r9 = v13065;

    // 0x142a4f5af: xor r9, rcx
    r9 = v13072;

    // 0x142a4f5ba: mov r10, r9
    r10 = v13094;

    // 0x142a4f5c3: mov rcx, r9
    rcx = v13094;

    // 0x142a4f5de: mov r9, rax
    r9 = v13065;

    // 0x142a4f5e1: xor r9, rcx
    r9 = v13147;

    // 0x142a4f5ef: mov rax, r9
    rax = v13158;

    // 0x142a4f5fb: mov rcx, r9
    rcx = v13158;

    // 0x142a4f60c: mov rax, qword ptr [rbp - 0x220]
    rax = v6762;

    // 0x142a4f61b: mov r11, qword ptr [rbp - 0x30]
    r11 = v7584;

    // 0x142a4f625: mov rax, qword ptr [rbp - 0x2b0]
    rax = v6932;

    // 0x142a4f635: mov rax, qword ptr [rbp - 0x320]
    rax = v6864;

    // 0x142a4f645: mov rax, qword ptr [rbp - 0x88]
    rax = v9226;

    // 0x142a4f650: or r11, rax
    r11 = v13288;

    // 0x142a4f653: mov rax, qword ptr [rbp - 0x180]
    rax = v9386;

    // 0x142a4f66b: or r11, rax
    r11 = v13304;

    // 0x142a4f66e: mov rax, qword ptr [rbp - 0xd0]
    rax = v7956;

    // 0x142a4f67c: mov r9, rsi
    r9 = v13004;

    // 0x142a4f67f: or r11, rax
    r11 = v13329;

    // 0x142a4f682: mov rax, qword ptr [rbp - 0x1b8]
    rax = v8082;

    // 0x142a4f69a: or r11, rax
    r11 = v13354;

    // 0x142a4f6a0: add r11, qword ptr [rbp - 0xf8]
    r11 = v9839;

    // 0x142a4f6b4: add r11, qword ptr [rbp - 0x188]
    r11 = v9962;

    // 0x142a4f6bb: mov rax, qword ptr [rbp - 0x250]
    rax = v10800;

    // 0x142a4f6d3: or r11, rax
    r11 = v13411;

    // 0x142a4f6d6: mov rax, qword ptr [rbp - 0x1d8]
    rax = v10924;

    // 0x142a4f6ee: or r11, rax
    r11 = v13436;

    // 0x142a4f6fb: mov r13, r11
    r13 = v13452;

    // 0x142a4f702: xor r11, rax
    r11 = v13459;

    // 0x142a4f710: mov rax, r11
    rax = v13481;

    // 0x142a4f719: mov rcx, r11
    rcx = v13481;

    // 0x142a4f734: xor r13, rax
    r13 = v13534;

    // 0x142a4f742: mov r14, r13
    r14 = v13543;

    // 0x142a4f74b: mov rcx, r13
    rcx = v13543;

    // 0x142a4f755: mov r15, qword ptr [rbp - 0x38]
    r15 = v7777;

    // 0x142a4f764: mov rax, qword ptr [rbp - 0x1c8]
    rax = v7894;

    // 0x142a4f77b: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v9434;

    // 0x142a4f791: mov rcx, qword ptr [rbp - 0x190]
    rcx = v9562;

    // 0x142a4f7a7: mov rcx, qword ptr [rbp - 0x138]
    rcx = v11532;

    // 0x142a4f7bd: mov rcx, qword ptr [rbp - 0x100]
    rcx = v11656;

    // 0x142a4f7d3: add r15, qword ptr [rbp - 0x140]
    r15 = v11198;

    // 0x142a4f7dd: add r15, qword ptr [rbp - 0x248]
    r15 = v11314;

    // 0x142a4f7e4: mov rcx, qword ptr [rbp - 0x168]
    rcx = v10621;

    // 0x142a4f7f2: or r15, rcx
    r15 = v13754;

    // 0x142a4f7f5: mov rcx, qword ptr [rbp - 0x160]
    rcx = v10736;

    // 0x142a4f803: mov r11, rsi
    r11 = v13361;

    // 0x142a4f806: or r15, rcx
    r15 = v13777;

    // 0x142a4f81e: or r15, rcx
    r15 = v13802;

    // 0x142a4f82f: or r15, rcx
    r15 = v13827;

    // 0x142a4f832: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9033;

    // 0x142a4f840: or r15, rcx
    r15 = v13850;

    // 0x142a4f843: mov rcx, qword ptr [rbp - 0x318]
    rcx = v9164;

    // 0x142a4f851: or r15, rcx
    r15 = v13873;

    // 0x142a4f85e: mov rdi, r15
    rdi = v13887;

    // 0x142a4f861: mov rsi, r15
    rsi = v13887;

    // 0x142a4f868: xor rdi, rcx
    rdi = v13894;

    // 0x142a4f86f: mov r15, rdi
    r15 = v13918;

    // 0x142a4f87a: mov rcx, rdi
    rcx = v13918;

    // 0x142a4f88e: xor rsi, rcx
    rsi = v13951;

    // 0x142a4f895: mov rdx, rsi
    rdx = v13960;

    // 0x142a4f89d: mov rcx, rsi
    rcx = v13960;

    // 0x142a4f8a7: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7722;

    // 0x142a4f8c8: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v11475;

    // 0x142a4f8d8: mov rax, qword ptr [rbp - 0xa0]
    rax = v8146;

    // 0x142a4f8ed: mov rax, qword ptr [rbp - 0x1d0]
    rax = v8277;

    // 0x142a4f904: mov rax, qword ptr [rbp - 0xb8]
    rax = v10022;

    // 0x142a4f919: mov rax, qword ptr [rbp - 0x308]
    rax = v10164;

    // 0x142a4f930: mov rax, qword ptr [rbp - 0x70]
    rax = v11718;

    // 0x142a4f938: or r12, rax
    r12 = v14164;

    // 0x142a4f93b: mov rcx, qword ptr [rbp - 0x158]
    rcx = v11842;

    // 0x142a4f953: or r12, rcx
    r12 = v14180;

    // 0x142a4f963: add r12, qword ptr [rbp - 0xc8]
    r12 = v9640;

    // 0x142a4f96d: add r12, qword ptr [rbp - 0xc0]
    r12 = v9763;

    // 0x142a4f974: mov rax, qword ptr [rbp - 0x178]
    rax = v10988;

    // 0x142a4f982: or r12, rax
    r12 = v14237;

    // 0x142a4f992: mov rcx, qword ptr [rbp - 0x310]
    rcx = v11117;

    // 0x142a4f99d: or r12, rcx
    r12 = v14269;

    // 0x142a4f9a0: mov rax, qword ptr [rbp - 0x148]
    rax = v8852;

    // 0x142a4f9ae: or r12, rax
    r12 = v14285;

    // 0x142a4f9b4: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v8965;

    // 0x142a4f9bf: or r12, rcx
    r12 = v14315;

    // 0x142a4f9cc: mov rbx, r12
    rbx = v14322;

    // 0x142a4f9cf: xor rbx, r10
    rbx = v14329;

    // 0x142a4f9d6: mov r8, rbx
    r8 = v14340;

    // 0x142a4f9df: mov rcx, rbx
    rcx = v14340;

    // 0x142a4f9f3: mov r11, r12
    r11 = v14322;

    // 0x142a4f9f6: xor r11, rax
    r11 = v14371;

    // 0x142a4f9fd: mov r13, r11
    r13 = v14382;

    // 0x142a4fa06: mov rcx, r11
    rcx = v14382;

    // 0x142a4fa10: xor r8, rbx
    r8 = v14340;

    // 0x142a4fa1e: mov rax, qword ptr [rbp - 0x50]
    rax = v3117;

    // 0x142a4fa35: xor r15, rdi
    r15 = v13918;

    // 0x142a4fa6f: mov r11, qword ptr [rbp - 0xd0]
    r11 = v13516;

    // 0x142a4fa76: xor r11, qword ptr [rbp - 0xd8]
    r11 = v13481;

    // 0x142a4fab3: mov r15, qword ptr [rbp - 0xb0]
    r15 = v13065;

    // 0x142a4faba: mov rdi, r15
    rdi = v14581;

    // 0x142a4fabd: xor rdi, rdx
    rdi = v14579;

    // 0x142a4fac4: mov rsi, rdi
    rsi = v14592;

    // 0x142a4facd: mov rcx, rdi
    rcx = v14592;

    // 0x142a4fadb: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13129;

    // 0x142a4fae2: xor rcx, qword ptr [rbp - 0x40]
    rcx = v13094;

    // 0x142a4faf4: mov r14, qword ptr [rbp - 0xe0]
    r14 = v13195;

    // 0x142a4fafb: xor r14, qword ptr [rbp - 0x98]
    r14 = v13158;

    // 0x142a4fb27: mov r10, qword ptr [rbp - 0x58]
    r10 = v12657;

    // 0x142a4fb33: sub r8, r10
    r8 = v14662;

    // 0x142a4fb8d: mov rsi, r15
    rsi = v14581;

    // 0x142a4fb90: xor rsi, rdx
    rsi = v14829;

    // 0x142a4fb97: mov rdi, rsi
    rdi = v14840;

    // 0x142a4fba0: mov rcx, rsi
    rcx = v14840;

    // 0x142a4fbe4: mov rdi, r15
    rdi = v14581;

    // 0x142a4fbe7: xor rdi, rdx
    rdi = v14937;

    // 0x142a4fbee: mov rsi, rdi
    rsi = v14948;

    // 0x142a4fbf7: mov rcx, rdi
    rcx = v14948;

    // 0x142a4fc3e: mov r10, qword ptr [rbp - 0x30]
    r10 = v13452;

    // 0x142a4fc42: mov rsi, r10
    rsi = v15054;

    // 0x142a4fc45: xor rsi, rdx
    rsi = v15052;

    // 0x142a4fc4c: mov rdi, rsi
    rdi = v15065;

    // 0x142a4fc55: mov rcx, rsi
    rcx = v15065;

    // 0x142a4fc5f: xor rdi, rsi
    rdi = v15065;

    // 0x142a4fc9c: mov rsi, r10
    rsi = v15054;

    // 0x142a4fc9f: xor rsi, rdx
    rsi = v15169;

    // 0x142a4fca6: mov rdi, rsi
    rdi = v15180;

    // 0x142a4fcaf: mov rcx, rsi
    rcx = v15180;

    // 0x142a4fcb9: xor rdi, rsi
    rdi = v15180;

    // 0x142a4fcf7: mov rdi, r10
    rdi = v15054;

    // 0x142a4fcfa: xor rdi, rdx
    rdi = v15284;

    // 0x142a4fd01: mov rsi, rdi
    rsi = v15295;

    // 0x142a4fd0a: mov rcx, rdi
    rcx = v15295;

    // 0x142a4fd14: xor rsi, rdi
    rsi = v15295;

    // 0x142a4fd4a: mov rsi, r12
    rsi = v14322;

    // 0x142a4fd4d: xor rsi, rdx
    rsi = v15392;

    // 0x142a4fd54: mov rdi, rsi
    rdi = v15403;

    // 0x142a4fd5d: mov rcx, rsi
    rcx = v15403;

    // 0x142a4fd67: xor rdi, rsi
    rdi = v15403;

    // 0x142a4fdaa: mov rsi, r12
    rsi = v14322;

    // 0x142a4fdad: xor rsi, rdx
    rsi = v15519;

    // 0x142a4fdb4: mov rdi, rsi
    rdi = v15530;

    // 0x142a4fdbd: mov rcx, rsi
    rcx = v15530;

    // 0x142a4fdc7: xor rdi, rsi
    rdi = v15530;

    // 0x142a4fe00: xor r12, rdx
    r12 = v15625;

    // 0x142a4fe07: mov rsi, r12
    rsi = v15634;

    // 0x142a4fe13: mov rcx, r12
    rcx = v15634;

    // 0x142a4fe56: mov r9, qword ptr [rbp - 0x38]
    r9 = v13887;

    // 0x142a4fe5a: mov rsi, r9
    rsi = v15733;

    // 0x142a4fe5d: xor rsi, rdx
    rsi = v15731;

    // 0x142a4fe64: mov rdi, rsi
    rdi = v15744;

    // 0x142a4fe70: mov rcx, rsi
    rcx = v15744;

    // 0x142a4fe81: mov r8, qword ptr [rbp - 0xa0]
    r8 = v14476;

    // 0x142a4feb2: mov rsi, r9
    rsi = v15733;

    // 0x142a4feb5: xor rsi, rdx
    rsi = v15836;

    // 0x142a4febc: mov rdi, rsi
    rdi = v15847;

    // 0x142a4fec4: mov rcx, rsi
    rcx = v15847;

    // 0x142a4fece: xor rdi, rsi
    rdi = v15847;

    // 0x142a4ff07: mov rdi, r9
    rdi = v15733;

    // 0x142a4ff0a: xor rdi, rdx
    rdi = v15942;

    // 0x142a4ff11: mov rsi, rdi
    rsi = v15953;

    // 0x142a4ff19: mov rcx, rdi
    rcx = v15953;

    // 0x142a4ff20: shr rsi, cl
    rsi = v15961;

    // 0x142a4ff5c: mov rdx, qword ptr [rbp - 8]
    rdx = v2831;

    // 0x142a4ff60: xor rdx, rcx
    rdx = v16048;

    // 0x142a4ff6b: mov rsi, rdx
    rsi = v16059;

    // 0x142a4ff73: mov rcx, rdx
    rcx = v16059;

    // 0x142a4ff83: mov rdx, qword ptr [rbp - 0x98]
    rdx = v14662;

    // 0x142a4ff9e: mov r11, qword ptr [rbp - 0x330]
    r11 = v4450;

    // 0x142a4ffac: mov r14, r11
    r14 = v16131;

    // 0x142a4ffba: mov rcx, r11
    rcx = v16131;

    // 0x142a4ffce: mov r9, qword ptr [rbp - 0x110]
    r9 = v4914;

    // 0x142a4ffd5: mov r12, r9
    r12 = v16166;

    // 0x142a4ffd8: xor r12, rcx
    r12 = t145;

    // 0x142a4ffdb: imul r12, rcx
    r12 = t146;

    // 0x142a4ffdf: mov r8, r12
    r8 = v16177;

    // 0x142a4ffe4: shr r8, cl
    r8 = t147;

    // 0x142a4ffe7: mov rcx, r12
    rcx = v16177;

    // 0x142a4ffea: shr rcx, 0x3c
    rcx = t148;

    // 0x142a4ffee: shr r8, cl
    r8 = t149;

    // 0x142a4fffb: xor r9, rcx
    r9 = t150;

    // 0x142a4fffe: imul r9, rcx
    r9 = t151;

    // 0x142a50002: mov r10, r9
    r10 = v16217;

    // 0x142a50007: shr r10, cl
    r10 = t152;

    // 0x142a5000a: mov rcx, r9
    rcx = v16217;

    // 0x142a5000d: shr rcx, 0x3c
    rcx = t153;

    // 0x142a50011: shr r10, cl
    r10 = t154;

    // 0x142a50014: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5657;

    // 0x142a5001b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3121;

    // 0x142a5001f: and cl, bl
    rcx = t155;

    // 0x142a50021: movzx r13d, cl
    r13 = t156;

    // 0x142a50029: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7089;

    // 0x142a50086: mov rcx, rsi
    rcx = v16377;

    // 0x142a500b3: mov r15, qword ptr [rbp - 0x138]
    r15 = v14726;

    // 0x142a500be: add r15, qword ptr [rbp - 0x58]
    r15 = v14701;

    // 0x142a500c2: sub rcx, r15
    rcx = v16384;

    // 0x142a500c5: mov rax, r15
    rax = v16446;

    // 0x142a500e8: add r15, rax
    r15 = v16462;

    // 0x142a500eb: mov rax, qword ptr [rbp - 0x50]
    rax = v3117;

    // 0x142a500ff: sub rdx, r15
    rdx = v16539;

    // 0x142a50102: imul rdx, rax
    rdx = v16541;

    // 0x142a50106: lea rax, [r15 + rdx]
    rax = v16549;

    // 0x142a5010a: mov rsi, rdx
    rsi = v16549;

    // 0x142a50140: imul rdx, r13
    rdx = t157;

    // 0x142a50144: sub r14, r15
    r14 = v16591;

    // 0x142a5014a: sub r14, rdx
    r14 = t158;

    // 0x142a5014d: mov rdi, rdx
    rdi = v16609;

    // 0x142a50161: add rdx, r14
    rdx = t159;

    // 0x142a50164: xor r8, r12
    r8 = t160;

    // 0x142a50171: imul r8, rax
    r8 = t161;

    // 0x142a50175: xor r10, r9
    r10 = t162;

    // 0x142a50182: imul r10, rax
    r10 = t163;

    // 0x142a50186: mov rax, qword ptr [rbp - 0x368]
    rax = v3755;

    // 0x142a5018d: lea r9, [r15 + rax]
    r9 = v16686;

    // 0x142a50194: add r9, rdi
    r9 = t164;

    // 0x142a50197: mov rax, qword ptr [rbp - 0x78]
    rax = v4827;

    // 0x142a501ac: add r9, rdx
    r9 = v16698;

    // 0x142a501b3: xor r8, r10
    r8 = t165;

    // 0x142a501cd: mov r9, qword ptr [rbp - 0x110]
    r9 = v4914;

    // 0x142a501d4: mov rsi, r9
    rsi = v16779;

    // 0x142a501d7: setne r8b
    r8 = t166;

    // 0x142a501df: xor rsi, rax
    rsi = t167;

    // 0x142a501e2: imul rsi, rax
    rsi = t168;

    // 0x142a501e6: mov rdi, rsi
    rdi = v16796;

    // 0x142a501f1: shr rdi, cl
    rdi = t169;

    // 0x142a501f4: mov rcx, rsi
    rcx = v16796;

    // 0x142a501f7: shr rcx, 0x3c
    rcx = t170;

    // 0x142a501fb: shr rdi, cl
    rdi = t171;

    // 0x142a501fe: xor rdi, rsi
    rdi = t172;

    // 0x142a50201: imul rdi, rax
    rdi = t173;

    // 0x142a50205: xor rdi, r10
    rdi = t174;

    // 0x142a5021f: setne r11b
    r11 = t175;

    // 0x142a5022a: mov rdi, r9
    rdi = v16779;

    // 0x142a5022d: xor rdi, rax
    rdi = t176;

    // 0x142a50230: imul rdi, rax
    rdi = t177;

    // 0x142a50234: mov rsi, rdi
    rsi = v16874;

    // 0x142a50239: shr rsi, cl
    rsi = t178;

    // 0x142a5023c: mov rcx, rdi
    rcx = v16874;

    // 0x142a5023f: shr rcx, 0x3c
    rcx = t179;

    // 0x142a50243: shr rsi, cl
    rsi = t180;

    // 0x142a50246: xor rsi, rdi
    rsi = t181;

    // 0x142a50249: imul rsi, rax
    rsi = t182;

    // 0x142a5024d: xor rsi, r10
    rsi = t183;

    // 0x142a50250: or r11b, r8b
    r11 = t184;

    // 0x142a5026a: mov r10, qword ptr [rbp - 0x338]
    r10 = v3391;

    // 0x142a50271: setne r9b
    r9 = t185;

    // 0x142a50279: xor r10, rax
    r10 = v16940;

    // 0x142a50280: mov rax, r10
    rax = v16957;

    // 0x142a50288: mov rcx, r10
    rcx = v16957;

    // 0x142a50299: mov rax, qword ptr [rbp - 0x3a0]
    rax = v9750;

    // 0x142a502b7: mov r14, r8
    r14 = v17016;

    // 0x142a502ba: xor r14, rax
    r14 = v17018;

    // 0x142a502c1: mov r13, r14
    r13 = v17029;

    // 0x142a502cf: mov rcx, r14
    rcx = v17029;

    // 0x142a502e3: mov rdx, r8
    rdx = v17016;

    // 0x142a502e6: xor rdx, rax
    rdx = v17062;

    // 0x142a502ed: mov rax, rdx
    rax = v17073;

    // 0x142a502f5: mov rcx, rdx
    rcx = v17073;

    // 0x142a50309: mov rsi, r8
    rsi = v17016;

    // 0x142a5030c: xor rsi, rcx
    rsi = v17104;

    // 0x142a50313: mov r12, rsi
    r12 = v17115;

    // 0x142a5031b: mov rcx, rsi
    rcx = v17115;

    // 0x142a5032f: xor r8, rcx
    r8 = v17146;

    // 0x142a50336: mov rdi, r8
    rdi = v17155;

    // 0x142a50347: mov rcx, r8
    rcx = v17155;

    // 0x142a50351: or r11b, r9b
    r11 = t186;

    // 0x142a50354: movzx ebx, r11b
    rbx = t187;

    // 0x142a5035f: mov r9, qword ptr [rbp - 0x108]
    r9 = v4230;

    // 0x142a50366: mov r11, qword ptr [rbp - 0x260]
    r11 = v5882;

    // 0x142a50371: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3121;

    // 0x142a50381: and ebx, ecx
    rbx = t188;

    // 0x142a50383: mov rcx, qword ptr [rbp - 0x110]
    rcx = v16981;

    // 0x142a503a9: sub rcx, r15
    rcx = v17269;

    // 0x142a503b3: sub rcx, qword ptr [rbp - 0x380]
    rcx = t189;

    // 0x142a503ba: sub rcx, qword ptr [rbp - 0x370]
    rcx = v17303;

    // 0x142a503cb: add r10, rcx
    r10 = t190;

    // 0x142a503ce: imul r10, rbx
    r10 = t191;

    // 0x142a503d2: mov r15, rbx
    r15 = v17247;

    // 0x142a503d9: add r10, qword ptr [rbp - 8]
    r10 = t192;

    // 0x142a503e4: mov r11, qword ptr [rbp - 0x288]
    r11 = v3768;

    // 0x142a503eb: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v3807;

    // 0x142a503f2: sub r11, r10
    r11 = t193;

    // 0x142a503f5: mov rcx, qword ptr [rbp - 0x130]
    rcx = v14913;

    // 0x142a50400: or rcx, qword ptr [rbp - 0xb0]
    rcx = v17379;

    // 0x142a5040e: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v15260;

    // 0x142a50420: or rcx, rbx
    rcx = v17393;

    // 0x142a5042a: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v15920;

    // 0x142a5043c: or rcx, rbx
    rcx = v17427;

    // 0x142a5043f: mov rbx, qword ptr [rbp - 0x148]
    rbx = v15709;

    // 0x142a50457: or rcx, qword ptr [rbp - 0xa8]
    rcx = v17481;

    // 0x142a5045e: or rcx, qword ptr [rbp - 0x60]
    rcx = v17488;

    // 0x142a50462: imul rcx, r11
    rcx = v17369;

    // 0x142a50469: sub r9, rcx
    r9 = t194;

    // 0x142a5046c: sub r11, rcx
    r11 = t195;

    // 0x142a5046f: add rcx, r10
    rcx = t196;

    // 0x142a50472: imul r9, qword ptr [rbp - 0x30]
    r9 = v17514;

    // 0x142a50477: add rcx, r9
    rcx = t197;

    // 0x142a5047a: sub r11, r9
    r11 = t198;

    // 0x142a5047d: mov r10, qword ptr [rbp - 0x38]
    r10 = v16261;

    // 0x142a50481: or r10, qword ptr [rbp - 0x78]
    r10 = v17558;

    // 0x142a5048c: or r10, r15
    r10 = t199;

    // 0x142a5048f: imul r11, r10
    r11 = t200;

    // 0x142a50493: add r11, rcx
    r11 = t201;

    // 0x142a504a1: mov r9, qword ptr [rbp - 0x118]
    r9 = v12796;

    // 0x142a50530: mov rax, qword ptr [rbp - 0x308]
    rax = v10164;

    // 0x142a5054a: mov r8, rdx
    r8 = v17765;

    // 0x142a5054d: xor r8, rdi
    r8 = v17767;

    // 0x142a50554: mov rsi, r8
    rsi = v17778;

    // 0x142a50562: mov rcx, r8
    rcx = v17778;

    // 0x142a50576: mov r10, rdx
    r10 = v17765;

    // 0x142a50579: xor r10, r9
    r10 = v17811;

    // 0x142a50580: mov r11, r10
    r11 = v17822;

    // 0x142a50588: mov rcx, r10
    rcx = v17822;

    // 0x142a5059c: mov r14, rdx
    r14 = v17765;

    // 0x142a5059f: xor r14, r13
    r14 = v17853;

    // 0x142a505a6: mov r15, r14
    r15 = v17864;

    // 0x142a505ae: mov rcx, r14
    rcx = v17864;

    // 0x142a505c2: xor rdx, rax
    rdx = v17895;

    // 0x142a505c9: mov r12, rdx
    r12 = v17904;

    // 0x142a505d1: mov rcx, rdx
    rcx = v17904;

    // 0x142a505f9: xor r15, r14
    r15 = v17864;

    // 0x142a50613: xor r12, rdx
    r12 = v17904;

    // 0x142a50639: mov rax, qword ptr [rbp - 0x390]
    rax = v11299;

    // 0x142a50657: mov rax, r9
    rax = v18077;

    // 0x142a5065a: xor rax, rcx
    rax = v18079;

    // 0x142a50661: mov r10, rax
    r10 = v18090;

    // 0x142a50669: mov rcx, rax
    rcx = v18090;

    // 0x142a5067d: mov r15, r9
    r15 = v18077;

    // 0x142a50680: xor r15, rcx
    r15 = v18121;

    // 0x142a50687: mov r11, r15
    r11 = v18132;

    // 0x142a5068f: mov rcx, r15
    rcx = v18132;

    // 0x142a506a3: mov r12, r9
    r12 = v18077;

    // 0x142a506a6: xor r12, r14
    r12 = v18163;

    // 0x142a506ad: mov r13, r12
    r13 = v18174;

    // 0x142a506b5: mov rcx, r12
    rcx = v18174;

    // 0x142a506c9: xor r9, rdi
    r9 = v18205;

    // 0x142a506d0: mov rsi, r9
    rsi = v18214;

    // 0x142a506d8: mov rcx, r9
    rcx = v18214;

    // 0x142a5073b: xor rsi, r9
    rsi = v18214;

    // 0x142a5075c: mov rcx, qword ptr [rbp - 0x180]
    rcx = v9386;

    // 0x142a50776: mov r10, rsi
    r10 = v18409;

    // 0x142a50779: xor r10, rax
    r10 = v18411;

    // 0x142a50780: mov r8, r10
    r8 = v18422;

    // 0x142a50788: mov rcx, r10
    rcx = v18422;

    // 0x142a5079c: mov r14, rsi
    r14 = v18409;

    // 0x142a5079f: xor r14, rax
    r14 = v18453;

    // 0x142a507a6: mov r15, r14
    r15 = v18464;

    // 0x142a507b0: mov rcx, r14
    rcx = v18464;

    // 0x142a507c4: mov rbx, rsi
    rbx = v18409;

    // 0x142a507c7: xor rbx, r11
    rbx = v18497;

    // 0x142a507ce: mov r12, rbx
    r12 = v18508;

    // 0x142a507d6: mov rcx, rbx
    rcx = v18508;

    // 0x142a507ea: xor rsi, r13
    rsi = v18539;

    // 0x142a507f1: mov rdx, rsi
    rdx = v18548;

    // 0x142a507f9: mov rcx, rsi
    rcx = v18548;

    // 0x142a50808: mov rax, qword ptr [rbp - 8]
    rax = v18254;

    // 0x142a5082a: xor r15, r14
    r15 = v18464;

    // 0x142a5084b: xor r12, rbx
    r12 = v18508;

    // 0x142a50884: mov rcx, qword ptr [rbp - 0x160]
    rcx = v10736;

    // 0x142a5089e: mov r10, rsi
    r10 = v18752;

    // 0x142a508a1: xor r10, rax
    r10 = v18754;

    // 0x142a508a8: mov r8, r10
    r8 = v18765;

    // 0x142a508b0: mov rcx, r10
    rcx = v18765;

    // 0x142a508c4: mov r14, rsi
    r14 = v18752;

    // 0x142a508c7: xor r14, rax
    r14 = v18796;

    // 0x142a508ce: mov r15, r14
    r15 = v18807;

    // 0x142a508d8: mov rcx, r14
    rcx = v18807;

    // 0x142a508ec: mov r12, rsi
    r12 = v18752;

    // 0x142a508ef: xor r12, r11
    r12 = v18840;

    // 0x142a508f6: mov r13, r12
    r13 = v18851;

    // 0x142a508fe: mov rcx, r12
    rcx = v18851;

    // 0x142a50912: xor rsi, r9
    rsi = v18882;

    // 0x142a50919: mov rdi, rsi
    rdi = v18891;

    // 0x142a50921: mov rcx, rsi
    rcx = v18891;

    // 0x142a50930: mov rax, qword ptr [rbp - 8]
    rax = v18597;

    // 0x142a5098b: xor rdi, rsi
    rdi = v18891;

    // 0x142a509b4: mov rdx, qword ptr [rbp - 0x388]
    rdx = v14015;

    // 0x142a509bb: mov r9, rdx
    r9 = v19080;

    // 0x142a509be: xor r9, rcx
    r9 = v19078;

    // 0x142a509c5: mov rsi, r9
    rsi = v19091;

    // 0x142a509cd: mov rcx, r9
    rcx = v19091;

    // 0x142a509e1: mov r11, rdx
    r11 = v19080;

    // 0x142a509e4: xor r11, rcx
    r11 = v19122;

    // 0x142a509eb: mov r14, r11
    r14 = v19133;

    // 0x142a509f6: mov rcx, r11
    rcx = v19133;

    // 0x142a50a0a: mov r15, rdx
    r15 = v19080;

    // 0x142a50a0d: xor r15, rbx
    r15 = v19166;

    // 0x142a50a14: mov r12, r15
    r12 = v19177;

    // 0x142a50a1d: mov rcx, r15
    rcx = v19177;

    // 0x142a50a31: xor rdx, r10
    rdx = v19208;

    // 0x142a50a38: mov rdi, rdx
    rdi = v19217;

    // 0x142a50a41: mov rcx, rdx
    rcx = v19217;

    // 0x142a50a51: mov r8, qword ptr [rbp - 8]
    r8 = v18940;

    // 0x142a50a55: or r8, rax
    r8 = v19256;

    // 0x142a50ad6: or r8, rdx
    r8 = v19399;

    // 0x142a50ad9: mov r14, r8
    r14 = v19415;

    // 0x142a50adc: mov rax, qword ptr [rbp - 0x158]
    rax = v11842;

    // 0x142a50af6: mov rdi, rsi
    rdi = v19441;

    // 0x142a50af9: xor rdi, rdx
    rdi = v19443;

    // 0x142a50b00: mov rax, rdi
    rax = v19454;

    // 0x142a50b07: mov r8, rdi
    r8 = v19454;

    // 0x142a50b0a: mov r12d, r13d
    r12 = 0x76;

    // 0x142a50b25: mov r10, rsi
    r10 = v19441;

    // 0x142a50b28: xor r10, r9
    r10 = v19496;

    // 0x142a50b2f: mov rax, r10
    rax = v19507;

    // 0x142a50b36: mov rdi, r10
    rdi = v19507;

    // 0x142a50b5c: mov r9, rsi
    r9 = v19441;

    // 0x142a50b5f: xor r9, rdx
    r9 = v19562;

    // 0x142a50b66: mov rax, r9
    rax = v19573;

    // 0x142a50b6d: mov r10, r9
    r10 = v19573;

    // 0x142a50b78: shr r10, cl
    r10 = v19590;

    // 0x142a50ba9: xor rsi, rdi
    rsi = v19642;

    // 0x142a50bb0: mov rax, rsi
    rax = v19651;

    // 0x142a50bb7: mov r9, rsi
    r9 = v19651;

    // 0x142a50bf9: mov r10, qword ptr [rbp - 0x198]
    r10 = v8876;

    // 0x142a50c00: mov rdi, r10
    rdi = v19745;

    // 0x142a50c03: xor rdi, rsi
    rdi = v19743;

    // 0x142a50c0a: mov rax, rdi
    rax = v19756;

    // 0x142a50c11: mov rdx, rdi
    rdx = v19756;

    // 0x142a50c1f: xor rdx, rdi
    rdx = v19756;

    // 0x142a50c30: mov r8, r10
    r8 = v19745;

    // 0x142a50c33: xor r8, rdi
    r8 = v19800;

    // 0x142a50c3a: mov rax, r8
    rax = v19811;

    // 0x142a50c41: mov rsi, r8
    rsi = v19811;

    // 0x142a50c4c: shr rsi, cl
    rsi = v19828;

    // 0x142a50c70: mov r8, r10
    r8 = v19745;

    // 0x142a50c73: xor r8, rdx
    r8 = v19871;

    // 0x142a50c7a: mov rax, r8
    rax = v19882;

    // 0x142a50c81: mov r9, r8
    r9 = v19882;

    // 0x142a50cb3: mov rcx, r10
    rcx = v19745;

    // 0x142a50cb6: xor rcx, rdi
    rcx = v19949;

    // 0x142a50cbd: mov rax, rcx
    rax = v19960;

    // 0x142a50cc4: mov r8, rcx
    r8 = v19960;

    // 0x142a50cc7: mov r9, rcx
    r9 = v19960;

    // 0x142a50d03: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x142a50d0d: mov rdx, r14
    rdx = v19422;

    // 0x142a50d13: or rdx, rcx
    rdx = v20032;

    // 0x142a50d2f: or rdx, rax
    rdx = v20101;

    // 0x142a50d32: mov r13, rdx
    r13 = v20117;

    // 0x142a50d35: mov rax, qword ptr [rbp - 0x190]
    rax = v9562;

    // 0x142a50d4f: mov rdi, rsi
    rdi = v20143;

    // 0x142a50d52: xor rdi, rdx
    rdi = v20145;

    // 0x142a50d59: mov rax, rdi
    rax = v20156;

    // 0x142a50d60: mov r9, rdi
    r9 = v20156;

    // 0x142a50d6e: xor r9, rdi
    r9 = v20156;

    // 0x142a50d7b: mov r11, rsi
    r11 = v20143;

    // 0x142a50d7e: xor r11, rdi
    r11 = v20196;

    // 0x142a50d85: mov rax, r11
    rax = v20207;

    // 0x142a50d8c: mov r8, r11
    r8 = v20207;

    // 0x142a50d9e: xor r8, r11
    r8 = v20207;

    // 0x142a50db2: mov rdi, rsi
    rdi = v20143;

    // 0x142a50db5: xor rdi, rdx
    rdi = v20262;

    // 0x142a50dbc: mov rax, rdi
    rax = v20273;

    // 0x142a50dc3: mov r11, rdi
    r11 = v20273;

    // 0x142a50dde: xor r11, rdi
    r11 = v20273;

    // 0x142a50dff: xor rsi, rdi
    rsi = v20342;

    // 0x142a50e06: mov rax, rsi
    rax = v20351;

    // 0x142a50e0d: mov r9, rsi
    r9 = v20351;

    // 0x142a50e1e: xor r9, rsi
    r9 = v20351;

    // 0x142a50e50: mov r14, qword ptr [rbp - 0x3a8]
    r14 = v10643;

    // 0x142a50e57: mov rdi, r14
    rdi = v20445;

    // 0x142a50e5a: xor rdi, rdx
    rdi = v20443;

    // 0x142a50e61: mov rax, rdi
    rax = v20456;

    // 0x142a50e68: mov r8, rdi
    r8 = v20456;

    // 0x142a50e80: mov r11, r14
    r11 = v20445;

    // 0x142a50e83: xor r11, r9
    r11 = v20489;

    // 0x142a50e8a: mov rax, r11
    rax = v20500;

    // 0x142a50e91: mov rsi, r11
    rsi = v20500;

    // 0x142a50e9f: xor r8, rdi
    r8 = v20456;

    // 0x142a50eba: mov r11, r14
    r11 = v20445;

    // 0x142a50ebd: xor r11, r9
    r11 = v20562;

    // 0x142a50ec4: mov rax, r11
    rax = v20573;

    // 0x142a50ecb: mov rbx, r11
    rbx = v20573;

    // 0x142a50ef0: mov rcx, r14
    rcx = v20445;

    // 0x142a50ef3: xor rcx, rdi
    rcx = v20615;

    // 0x142a50efa: mov rax, rcx
    rax = v20626;

    // 0x142a50f01: mov r8, rcx
    r8 = v20626;

    // 0x142a50f04: mov r14, rcx
    r14 = v20626;

    // 0x142a50f12: xor rbx, r11
    rbx = v20573;

    // 0x142a50f2c: xor r8, r14
    r8 = v20641;

    // 0x142a50f6a: mov rax, qword ptr [rbp - 0x1b8]
    rax = v8082;

    // 0x142a50f84: mov r8, rsi
    r8 = v20798;

    // 0x142a50f87: xor r8, rdi
    r8 = v20800;

    // 0x142a50f8e: mov rax, r8
    rax = v20811;

    // 0x142a50f95: mov rdx, r8
    rdx = v20811;

    // 0x142a50fa3: xor rdx, r8
    rdx = v20811;

    // 0x142a50fb4: mov r9, rsi
    r9 = v20798;

    // 0x142a50fb7: xor r9, rdi
    r9 = v20855;

    // 0x142a50fbe: mov rax, r9
    rax = v20866;

    // 0x142a50fc5: mov r8, r9
    r8 = v20866;

    // 0x142a50ff4: mov rdx, rsi
    rdx = v20798;

    // 0x142a50ff7: xor rdx, r11
    rdx = v20926;

    // 0x142a50ffe: mov rax, rdx
    rax = v20937;

    // 0x142a51005: mov r9, rdx
    r9 = v20937;

    // 0x142a51013: xor r9, rdx
    r9 = v20937;

    // 0x142a51037: xor rsi, rdi
    rsi = v21004;

    // 0x142a5103e: mov rax, rsi
    rax = v21013;

    // 0x142a51045: mov r9, rsi
    r9 = v21013;

    // 0x142a51079: mov rax, qword ptr [rbp - 0x100]
    rax = v11656;

    // 0x142a51090: mov r8, rsi
    r8 = v21134;

    // 0x142a5109d: xor r8, r9
    r8 = v21138;

    // 0x142a510a4: mov rax, r8
    rax = v21147;

    // 0x142a510ab: mov rdx, r8
    rdx = v21147;

    // 0x142a510c4: xor rdx, r8
    rdx = v21147;

    // 0x142a510d5: mov r9, rsi
    r9 = v21134;

    // 0x142a510d8: xor r9, rdi
    r9 = v21207;

    // 0x142a510df: mov rax, r9
    rax = v21218;

    // 0x142a510e6: mov r8, r9
    r8 = v21218;

    // 0x142a51115: mov r9, rsi
    r9 = v21134;

    // 0x142a51118: xor r9, rdx
    r9 = v21278;

    // 0x142a5111f: mov rax, r9
    rax = v21289;

    // 0x142a51126: mov rbx, r9
    rbx = v21289;

    // 0x142a51134: xor rbx, r9
    rbx = v21289;

    // 0x142a51158: xor rsi, rdi
    rsi = v21356;

    // 0x142a5115f: mov rax, rsi
    rax = v21365;

    // 0x142a51166: mov r9, rsi
    r9 = v21365;

    // 0x142a51174: xor r9, rsi
    r9 = v21365;

    // 0x142a5119a: mov rax, qword ptr [rbp - 0x1b0]
    rax = v8965;

    // 0x142a511bb: mov r9, rsi
    r9 = v21486;

    // 0x142a511be: xor r9, rdi
    r9 = v21488;

    // 0x142a511c5: mov rax, r9
    rax = v21499;

    // 0x142a511cc: mov r8, r9
    r8 = v21499;

    // 0x142a511e5: xor r8, r9
    r8 = v21499;

    // 0x142a511f6: mov rdi, rsi
    rdi = v21486;

    // 0x142a511f9: xor rdi, rdx
    rdi = v21559;

    // 0x142a51200: mov rax, rdi
    rax = v21570;

    // 0x142a51207: mov r9, rdi
    r9 = v21570;

    // 0x142a51215: xor r9, rdi
    r9 = v21570;

    // 0x142a51236: mov r9, rsi
    r9 = v21486;

    // 0x142a51239: xor r9, rdx
    r9 = v21630;

    // 0x142a51240: mov rax, r9
    rax = v21641;

    // 0x142a51247: mov rbx, r9
    rbx = v21641;

    // 0x142a51255: xor rbx, r9
    rbx = v21641;

    // 0x142a51279: xor rsi, rdi
    rsi = v21708;

    // 0x142a51280: mov rax, rsi
    rax = v21717;

    // 0x142a51287: mov r9, rsi
    r9 = v21717;

    // 0x142a51295: xor r9, rsi
    r9 = v21717;

    // 0x142a512b4: mov rdi, rcx
    rdi = v21791;

    // 0x142a512bb: mov rax, qword ptr [rbp - 0x1c8]
    rax = v7894;

    // 0x142a512db: mov r9, rsi
    r9 = v21838;

    // 0x142a512de: xor r9, rdx
    r9 = v21840;

    // 0x142a512e5: mov rax, r9
    rax = v21851;

    // 0x142a512ec: mov r8, r9
    r8 = v21851;

    // 0x142a512fa: or r14, rdi
    r14 = v21831;

    // 0x142a51307: mov r15, rsi
    r15 = v21838;

    // 0x142a5130a: xor r15, rdi
    r15 = v21891;

    // 0x142a51311: mov rax, r15
    rax = v21902;

    // 0x142a51318: mov rbx, r15
    rbx = v21902;

    // 0x142a5132d: xor rbx, r15
    rbx = v21902;

    // 0x142a51341: mov r15, rsi
    r15 = v21838;

    // 0x142a51344: xor r15, r9
    r15 = v21964;

    // 0x142a5134b: mov rax, r15
    rax = v21975;

    // 0x142a51352: mov rdx, r15
    rdx = v21975;

    // 0x142a51381: xor rsi, r9
    rsi = v22035;

    // 0x142a51388: mov rax, rsi
    rax = v22044;

    // 0x142a5138f: mov rbx, rsi
    rbx = v22044;

    // 0x142a5139a: shr rbx, cl
    rbx = v22061;

    // 0x142a513e8: or r14, rax
    r14 = v22146;

    // 0x142a513eb: mov rax, qword ptr [rbp - 0x1d0]
    rax = v8277;

    // 0x142a513fb: mov rdx, rsi
    rdx = v22186;

    // 0x142a513fe: movabs r11, 0xb926d6a915596e4d
    r11 = 0xb926d6a915596e4d;

    // 0x142a51408: xor rdx, r11
    rdx = v22190;

    // 0x142a5140f: mov rax, rdx
    rax = v22199;

    // 0x142a51416: mov r8, rdx
    r8 = v22199;

    // 0x142a51424: xor r8, rdx
    r8 = v22199;

    // 0x142a51431: mov r9, rsi
    r9 = v22186;

    // 0x142a51434: xor r9, rdi
    r9 = v22239;

    // 0x142a5143b: mov rax, r9
    rax = v22250;

    // 0x142a51442: mov rdx, r9
    rdx = v22250;

    // 0x142a51454: xor rdx, r9
    rdx = v22250;

    // 0x142a51468: mov r9, rsi
    r9 = v22186;

    // 0x142a5146b: xor r9, rdi
    r9 = v22305;

    // 0x142a51472: mov rax, r9
    rax = v22316;

    // 0x142a51479: mov rbx, r9
    rbx = v22316;

    // 0x142a51491: xor r15, rdx
    r15 = 0x7c783033ec2d6f4d;

    // 0x142a514b5: xor rsi, rdi
    rsi = v22385;

    // 0x142a514bc: mov rax, rsi
    rax = v22394;

    // 0x142a514c3: mov r9, rsi
    r9 = v22394;

    // 0x142a51505: or r14, rax
    r14 = v22487;

    // 0x142a51508: mov rax, qword ptr [rbp - 0x1a0]
    rax = v11475;

    // 0x142a51522: mov rdi, rdx
    rdi = v22525;

    // 0x142a51525: xor rdi, r8
    rdi = v22527;

    // 0x142a5152c: mov rax, rdi
    rax = v22538;

    // 0x142a51533: mov rsi, rdi
    rsi = v22538;

    // 0x142a5154e: mov rbx, rdx
    rbx = v22525;

    // 0x142a51551: xor rbx, r9
    rbx = v22578;

    // 0x142a51558: mov rax, rbx
    rax = v22589;

    // 0x142a5155f: mov rdi, rbx
    rdi = v22589;

    // 0x142a5156d: imul rsi, r8
    rsi = 0x15e33a3fbffa7523;

    // 0x142a51571: xor rdi, rbx
    rdi = v22589;

    // 0x142a51585: mov r9, rdx
    r9 = v22525;

    // 0x142a51588: xor r9, r8
    r9 = v22644;

    // 0x142a5158f: mov rax, r9
    rax = v22655;

    // 0x142a51596: mov rbx, r9
    rbx = v22655;

    // 0x142a515b1: xor rbx, r9
    rbx = v22655;

    // 0x142a515b8: xor rbx, rsi
    rbx = 0xf9f4673678cea856;

    // 0x142a515c8: or rdi, rax
    rdi = 0xcfff3b6f7ffff6eb;

    // 0x142a515cb: movabs r9, 0xe444e9559933ab8b
    r9 = 0xe444e9559933ab8b;

    // 0x142a515d5: xor rdx, r9
    rdx = v22731;

    // 0x142a515d8: imul rdx, r9
    rdx = 0xe019bdc7f254fd79;

    // 0x142a515dc: mov rax, rdx
    rax = v22740;

    // 0x142a515e3: mov r8, rdx
    r8 = v22740;

    // 0x142a515f1: xor r8, rdx
    r8 = v22740;

    // 0x142a515f8: xor r8, rsi
    r8 = 0x294cd37966a0690;

    // 0x142a5162a: shl rax, 0x38
    rax = 0x0;

    // 0x142a5162e: or r14, rax
    r14 = v22837;

    // 0x142a51631: movabs rcx, 0x16538b272cd05607
    rcx = 0x16538b272cd05607;

    // 0x1403d3b95: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x1403d3b9a;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t202;
    *(uint8_t*)0x7fff001fee4e = t203;
    *(uint8_t*)0x7fff001fee4d = t204;
    *(uint8_t*)0x7fff001fee4c = t205;
    *(uint8_t*)0x7fff001fee4b = t206;
    *(uint8_t*)0x7fff001fee4a = t207;
    *(uint8_t*)0x7fff001fee49 = t208;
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
    *(uint8_t*)0x7fff001fee77 = t209;
    *(uint8_t*)0x7fff001fee76 = t210;
    *(uint8_t*)0x7fff001fee75 = t211;
    *(uint8_t*)0x7fff001fee74 = t212;
    *(uint8_t*)0x7fff001fee73 = t213;
    *(uint8_t*)0x7fff001fee72 = t214;
    *(uint8_t*)0x7fff001fee71 = t215;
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
    *(uint8_t*)0x7fff001fee97 = t216;
    *(uint8_t*)0x7fff001fee96 = t217;
    *(uint8_t*)0x7fff001fee95 = t218;
    *(uint8_t*)0x7fff001fee94 = t219;
    *(uint8_t*)0x7fff001fee93 = t220;
    *(uint8_t*)0x7fff001fee92 = t221;
    *(uint8_t*)0x7fff001fee91 = t222;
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
    *(uint8_t*)0x7fff001feecf = t223;
    *(uint8_t*)0x7fff001feece = t224;
    *(uint8_t*)0x7fff001feecd = t225;
    *(uint8_t*)0x7fff001feecc = t226;
    *(uint8_t*)0x7fff001feecb = t227;
    *(uint8_t*)0x7fff001feeca = t228;
    *(uint8_t*)0x7fff001feec9 = t229;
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
    *(uint8_t*)0x7fff001fee27 = t230;
    *(uint8_t*)0x7fff001fee26 = t231;
    *(uint8_t*)0x7fff001fee25 = t232;
    *(uint8_t*)0x7fff001fee24 = t233;
    *(uint8_t*)0x7fff001fee23 = t234;
    *(uint8_t*)0x7fff001fee22 = t235;
    *(uint8_t*)0x7fff001fee21 = t236;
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
    *(uint8_t*)0x7fff001fef2f = t237;
    *(uint8_t*)0x7fff001fef2e = t238;
    *(uint8_t*)0x7fff001fef2d = t239;
    *(uint8_t*)0x7fff001fef2c = t240;
    *(uint8_t*)0x7fff001fef2b = t241;
    *(uint8_t*)0x7fff001fef2a = t242;
    *(uint8_t*)0x7fff001fef29 = t243;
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
    *(uint8_t*)0x7fff001fef3f = t244;
    *(uint8_t*)0x7fff001fef3e = t245;
    *(uint8_t*)0x7fff001fef3d = t246;
    *(uint8_t*)0x7fff001fef3c = t247;
    *(uint8_t*)0x7fff001fef3b = t248;
    *(uint8_t*)0x7fff001fef3a = t249;
    *(uint8_t*)0x7fff001fef39 = t250;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t251;
    *(uint8_t*)0x7fff001fef46 = t252;
    *(uint8_t*)0x7fff001fef45 = t253;
    *(uint8_t*)0x7fff001fef44 = t254;
    *(uint8_t*)0x7fff001fef43 = t255;
    *(uint8_t*)0x7fff001fef42 = t256;
    *(uint8_t*)0x7fff001fef41 = t257;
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
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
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
    *(uint8_t*)0x7fff001fef97 = t265;
    *(uint8_t*)0x7fff001fef96 = t266;
    *(uint8_t*)0x7fff001fef95 = t267;
    *(uint8_t*)0x7fff001fef94 = t268;
    *(uint8_t*)0x7fff001fef93 = t269;
    *(uint8_t*)0x7fff001fef92 = t270;
    *(uint8_t*)0x7fff001fef91 = t271;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t272;
    *(uint8_t*)0x7fff001fef9e = t273;
    *(uint8_t*)0x7fff001fef9d = t274;
    *(uint8_t*)0x7fff001fef9c = t275;
    *(uint8_t*)0x7fff001fef9b = t276;
    *(uint8_t*)0x7fff001fef9a = t277;
    *(uint8_t*)0x7fff001fef99 = t278;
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
    *(uint8_t*)0x7fff001fefb7 = t279;
    *(uint8_t*)0x7fff001fefb6 = t280;
    *(uint8_t*)0x7fff001fefb5 = t281;
    *(uint8_t*)0x7fff001fefb4 = t282;
    *(uint8_t*)0x7fff001fefb3 = t283;
    *(uint8_t*)0x7fff001fefb2 = t284;
    *(uint8_t*)0x7fff001fefb1 = t285;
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

    // 0x1403d3ba4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419a3bea: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x4b;
    *(uint8_t*)0x7fff001fee46 = 0x51;
    *(uint8_t*)0x7fff001fee45 = 0x49;
    *(uint8_t*)0x7fff001fee44 = 0xc0;
    *(uint8_t*)0x7fff001fee43 = 0x80;
    *(uint8_t*)0x7fff001fee42 = 0xef;
    *(uint8_t*)0x7fff001fee41 = 0x49;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419a3bfb: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x54;
    *(uint8_t*)0x7fff001fefde = 0x73;
    *(uint8_t*)0x7fff001fefdd = 0x57;
    *(uint8_t*)0x7fff001fefdc = 0x32;
    *(uint8_t*)0x7fff001fefdb = 0x86;
    *(uint8_t*)0x7fff001fefda = 0x7c;
    *(uint8_t*)0x7fff001fefd9 = 0xcd;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a4d712: push rbp
    *(uint8_t*)0x7fff001fee37 = t258;
    *(uint8_t*)0x7fff001fee36 = t259;
    *(uint8_t*)0x7fff001fee35 = t260;
    *(uint8_t*)0x7fff001fee34 = t261;
    *(uint8_t*)0x7fff001fee33 = t262;
    *(uint8_t*)0x7fff001fee32 = t263;
    *(uint8_t*)0x7fff001fee31 = t264;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a4d728: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v2794;

    // 0x142a4d73c: mov ebx, ecx
    *(bytes<0>*)<sym> = t286;

    // 0x142a4d73e: and ebx, esi
    *(bytes<0>*)<sym> = t287;

    // 0x142a4d751: lea r12d, [rax + rcx]
    *(bytes<0>*)<sym> = t286;

    // 0x142a4d755: and r12d, esi
    *(bytes<0>*)<sym> = t288;

    // 0x142a4d75e: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = t289;
    *(uint8_t*)0x7fff001feae6 = t290;
    *(uint8_t*)0x7fff001feae5 = t291;
    *(uint8_t*)0x7fff001feae4 = t292;
    *(uint8_t*)0x7fff001feae3 = t293;
    *(uint8_t*)0x7fff001feae2 = t294;
    *(uint8_t*)0x7fff001feae1 = t295;
    *(uint64_t*)0x7fff001feae0 = v2807;

    // 0x142a4d769: mov r8d, r15d
    *(bytes<0>*)<sym> = t296;

    // 0x142a4d76c: and r8d, esi
    *(bytes<0>*)<sym> = t297;

    // 0x142a4d772: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2831;

    // 0x142a4d77c: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4d790: add r10d, r9d
    *(bytes<0>*)<sym> = t298;

    // 0x142a4d793: lea r9d, [rcx + r15]
    *(bytes<0>*)<sym> = t296;

    // 0x142a4d79a: and ebx, esi
    *(bytes<0>*)<sym> = t299;

    // 0x142a4d7a3: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4d7ad: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4d7de: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t300;
    *(uint8_t*)0x7fff001fedbe = t301;
    *(uint8_t*)0x7fff001fedbd = t302;
    *(uint8_t*)0x7fff001fedbc = t303;
    *(uint8_t*)0x7fff001fedbb = t304;
    *(uint8_t*)0x7fff001fedba = t305;
    *(uint8_t*)0x7fff001fedb9 = t306;
    *(uint64_t*)0x7fff001fedb8 = v3044;

    // 0x142a4d7e2: mov qword ptr [rbp - 0x358], r13
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x7f;
    *(uint8_t*)0x7fff001feadc = 0xff;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x1f;
    *(uint8_t*)0x7fff001fead9 = 0xee;
    *(uint64_t*)0x7fff001fead8 = v2792;

    // 0x142a4d7fc: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x2a1a225bf4456537;

    // 0x142a4d802: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v3094;

    // 0x142a4d813: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2a1a225bf4456538;

    // 0x142a4d821: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3121;

    // 0x142a4d833: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t307;
    *(uint8_t*)0x7fff001fedf6 = t308;
    *(uint8_t*)0x7fff001fedf5 = t309;
    *(uint8_t*)0x7fff001fedf4 = t310;
    *(uint8_t*)0x7fff001fedf3 = t311;
    *(uint8_t*)0x7fff001fedf2 = t312;
    *(uint8_t*)0x7fff001fedf1 = t313;
    *(uint64_t*)0x7fff001fedf0 = v3144;

    // 0x142a4d852: mov qword ptr [rbp - 0x2a0], r9
    *(uint8_t*)0x7fff001feb97 = t314;
    *(uint8_t*)0x7fff001feb96 = t315;
    *(uint8_t*)0x7fff001feb95 = t316;
    *(uint8_t*)0x7fff001feb94 = t317;
    *(uint8_t*)0x7fff001feb93 = t318;
    *(uint8_t*)0x7fff001feb92 = t319;
    *(uint8_t*)0x7fff001feb91 = t320;
    *(uint64_t*)0x7fff001feb90 = v3173;

    // 0x142a4d860: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = t321;
    *(uint8_t*)0x7fff001feb6e = t322;
    *(uint8_t*)0x7fff001feb6d = t323;
    *(uint8_t*)0x7fff001feb6c = t324;
    *(uint8_t*)0x7fff001feb6b = t325;
    *(uint8_t*)0x7fff001feb6a = t326;
    *(uint8_t*)0x7fff001feb69 = t327;
    *(uint64_t*)0x7fff001feb68 = v3192;

    // 0x142a4d872: lea r9d, [rdx + rax]
    *(bytes<0>*)<sym> = t328;

    // 0x142a4d876: add r9d, 0x10
    *(bytes<0>*)<sym> = t329;

    // 0x142a4d87a: and r9d, esi
    *(bytes<0>*)<sym> = t330;

    // 0x142a4d87d: cmp r9d, r12d
    *(bytes<0>*)<sym> = t331;

    // 0x142a4d880: adc ecx, r15d
    *(bytes<0>*)<sym> = t332;

    // 0x142a4d883: and esi, ecx
    *(bytes<0>*)<sym> = t333;

    // 0x142a4d88c: cmp esi, ebx
    *(bytes<0>*)<sym> = t334;

    // 0x142a4d895: movzx eax, r11w
    *(bytes<0>*)<sym> = t335;
    *(bytes<0>*)<sym> = t336;

    // 0x142a4d8aa: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x54;
    *(uint8_t*)0x7fff001fede6 = 0x73;
    *(uint8_t*)0x7fff001fede5 = 0x57;
    *(uint8_t*)0x7fff001fede4 = 0x32;
    *(uint8_t*)0x7fff001fede3 = 0x86;
    *(uint8_t*)0x7fff001fede2 = 0x7c;
    *(uint8_t*)0x7fff001fede1 = 0xcd;
    *(uint64_t*)0x7fff001fede0 = v3117;

    // 0x142a4d8bb: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3337;

    // 0x142a4d8c2: mov qword ptr [rbp - 0x2d8], r8
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x7f;
    *(uint8_t*)0x7fff001feb5c = 0xff;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x1f;
    *(uint8_t*)0x7fff001feb59 = 0xf0;
    *(uint64_t*)0x7fff001feb58 = v3159;

    // 0x142a4d968: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v3541;

    // 0x142a4d97b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4d981: mov dword ptr [rbp - 0x208], ecx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x1;
    *(uint32_t*)0x7fff001fec28 = 0x1;

    // 0x142a4d994: mov qword ptr [rbp - 0x338], rdx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v3391;

    // 0x142a4d9af: mov byte ptr [rbp - 0xf0], r8b
    *(uint8_t*)0x7fff001fed40 = 0x20;

    // 0x142a4d9cb: mov qword ptr [rbp - 0x1e0], rdi
    *(uint64_t*)0x7fff001fec50 = v3521;

    // 0x142a4d9de: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4d9e5: mov dword ptr [rbp - 0x2ec], edi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x1;
    *(uint32_t*)0x7fff001feb44 = 0x1;

    // 0x142a4da1e: mov qword ptr [rbp - 0x368], rax
    *(uint8_t*)0x7fff001feacf = 0x4b;
    *(uint8_t*)0x7fff001feace = 0x51;
    *(uint8_t*)0x7fff001feacd = 0x49;
    *(uint8_t*)0x7fff001feacc = 0xc0;
    *(uint8_t*)0x7fff001feacb = 0x80;
    *(uint8_t*)0x7fff001feaca = 0xef;
    *(uint8_t*)0x7fff001feac9 = 0x49;
    *(uint64_t*)0x7fff001feac8 = v3755;

    // 0x142a4da29: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = t337;
    *(uint8_t*)0x7fff001febae = t338;
    *(uint8_t*)0x7fff001febad = t339;
    *(uint8_t*)0x7fff001febac = t340;
    *(uint8_t*)0x7fff001febab = t341;
    *(uint8_t*)0x7fff001febaa = t342;
    *(uint8_t*)0x7fff001feba9 = t343;
    *(uint64_t*)0x7fff001feba8 = v3768;

    // 0x142a4da34: mov qword ptr [rbp - 0x3f0], rax
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v3781;

    // 0x142a4da3f: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v3794;

    // 0x142a4da4a: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x60;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x4;
    *(uint64_t*)0x7fff001fec88 = v3807;

    // 0x142a4da55: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t344;
    *(uint8_t*)0x7fff001fece6 = t345;
    *(uint8_t*)0x7fff001fece5 = t346;
    *(uint8_t*)0x7fff001fece4 = t347;
    *(uint8_t*)0x7fff001fece3 = t348;
    *(uint8_t*)0x7fff001fece2 = t349;
    *(uint8_t*)0x7fff001fece1 = t350;
    *(uint64_t*)0x7fff001fece0 = v3820;

    // 0x142a4da60: mov qword ptr [rbp - 0x470], rax
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v3833;

    // 0x142a4da6b: mov qword ptr [rbp - 0x468], rax
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v3846;

    // 0x142a4da79: mov qword ptr [rbp - 0x480], rax
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v3859;

    // 0x142a4da87: mov qword ptr [rbp - 0x478], rax
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v3872;

    // 0x142a4da95: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x1;
    *(uint8_t*)0x7fff001feb63 = 0x40;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x3d;
    *(uint64_t*)0x7fff001feb60 = v3885;

    // 0x142a4daa3: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = t351;
    *(uint8_t*)0x7fff001feb76 = t352;
    *(uint8_t*)0x7fff001feb75 = t353;
    *(uint8_t*)0x7fff001feb74 = t354;
    *(uint8_t*)0x7fff001feb73 = t355;
    *(uint8_t*)0x7fff001feb72 = t356;
    *(uint8_t*)0x7fff001feb71 = t357;
    *(uint64_t*)0x7fff001feb70 = v3898;

    // 0x142a4dab1: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = t358;
    *(uint8_t*)0x7fff001febf6 = t359;
    *(uint8_t*)0x7fff001febf5 = t360;
    *(uint8_t*)0x7fff001febf4 = t361;
    *(uint8_t*)0x7fff001febf3 = t362;
    *(uint8_t*)0x7fff001febf2 = t363;
    *(uint8_t*)0x7fff001febf1 = t364;
    *(uint64_t*)0x7fff001febf0 = v3911;

    // 0x142a4dabf: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = t365;
    *(uint8_t*)0x7fff001feb7e = t366;
    *(uint8_t*)0x7fff001feb7d = t367;
    *(uint8_t*)0x7fff001feb7c = t368;
    *(uint8_t*)0x7fff001feb7b = t369;
    *(uint8_t*)0x7fff001feb7a = t370;
    *(uint8_t*)0x7fff001feb79 = t371;
    *(uint64_t*)0x7fff001feb78 = v3924;

    // 0x142a4dacd: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = t372;
    *(uint8_t*)0x7fff001feaf6 = t373;
    *(uint8_t*)0x7fff001feaf5 = t374;
    *(uint8_t*)0x7fff001feaf4 = t375;
    *(uint8_t*)0x7fff001feaf3 = t376;
    *(uint8_t*)0x7fff001feaf2 = t377;
    *(uint8_t*)0x7fff001feaf1 = t378;
    *(uint64_t*)0x7fff001feaf0 = v3937;

    // 0x142a4dadb: mov qword ptr [rbp - 0x410], rax
    *(uint8_t*)0x7fff001fea27 = t379;
    *(uint8_t*)0x7fff001fea26 = t380;
    *(uint8_t*)0x7fff001fea25 = t381;
    *(uint8_t*)0x7fff001fea24 = t382;
    *(uint8_t*)0x7fff001fea23 = t383;
    *(uint8_t*)0x7fff001fea22 = t384;
    *(uint8_t*)0x7fff001fea21 = t385;
    *(uint64_t*)0x7fff001fea20 = v3950;

    // 0x142a4dae9: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3963;

    // 0x142a4daf4: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3976;

    // 0x142a4daff: mov qword ptr [rbp - 0x488], rax
    *(uint8_t*)0x7fff001fe9af = t386;
    *(uint8_t*)0x7fff001fe9ae = t387;
    *(uint8_t*)0x7fff001fe9ad = t388;
    *(uint8_t*)0x7fff001fe9ac = t389;
    *(uint8_t*)0x7fff001fe9ab = t390;
    *(uint8_t*)0x7fff001fe9aa = t391;
    *(uint8_t*)0x7fff001fe9a9 = t392;
    *(uint64_t*)0x7fff001fe9a8 = v3989;

    // 0x142a4db0d: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v4002;

    // 0x142a4db1b: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v4015;

    // 0x142a4db3c: mov dword ptr [rbp - 0x268], edi
    *(uint32_t*)0x7fff001febc8 = 0x1;

    // 0x142a4db51: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4db58: mov dword ptr [rbp - 0x118], eax
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x142a4db61: mov dword ptr [rbp - 0x200], ecx
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x1;
    *(uint32_t*)0x7fff001fec30 = 0x1;

    // 0x142a4db97: mov qword ptr [rax + r13], rsi
    *(uint64_t*)0x7fff001fe9a0 = v3807;

    // 0x142a4dbf3: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v4230;

    // 0x142a4dc07: cmp rax, 6
    *(bytes<0>*)<sym> = 0x400;

    // 0x142a4dc11: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4234;

    // 0x142a4dc7c: cmp rcx, 0x14
    *(bytes<0>*)<sym> = 0x400;

    // 0x142a4dcfa: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v4564;

    // 0x142a4dd10: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf090ac845cb46c18;

    // 0x142a4dd20: mov qword ptr [rbp - 0x330], rdi
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x4;
    *(uint64_t*)0x7fff001feb00 = v4450;

    // 0x142a4dd4f: mov qword ptr [rbp - 0x270], r12
    *(uint64_t*)0x7fff001febc0 = v4560;

    // 0x142a4dd60: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf165517700662d49;

    // 0x142a4dd70: mov dword ptr [rbp - 0x2e8], eax
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x142a4ddaf: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbbceb475c3c548a8;

    // 0x142a4ddb9: mov qword ptr [r8 + r13], rax
    *(uint8_t*)0x7fff001fe9a7 = t393;
    *(uint8_t*)0x7fff001fe9a6 = t394;
    *(uint8_t*)0x7fff001fe9a5 = t395;
    *(uint8_t*)0x7fff001fe9a4 = t396;
    *(uint8_t*)0x7fff001fe9a3 = t397;
    *(uint8_t*)0x7fff001fe9a2 = t398;
    *(uint8_t*)0x7fff001fe9a1 = t399;
    *(uint64_t*)0x7fff001fe9a0 = v4801;

    // 0x142a4ddc5: mov dword ptr [rbp - 0x2e4], eax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint32_t*)0x7fff001feb4c = 0x0;

    // 0x142a4ddd0: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4827;

    // 0x142a4ddd7: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v4845;

    // 0x142a4de10: movzx r12d, word ptr [rcx + r13]
    *(bytes<0>*)<sym> = t400;
    *(bytes<0>*)<sym> = t401;

    // 0x142a4de26: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t402;
    *(uint8_t*)0x7fff001fedfe = t403;
    *(uint8_t*)0x7fff001fedfd = t404;
    *(uint8_t*)0x7fff001fedfc = t405;
    *(uint8_t*)0x7fff001fedfb = t406;
    *(uint8_t*)0x7fff001fedfa = t407;
    *(uint8_t*)0x7fff001fedf9 = t408;
    *(uint64_t*)0x7fff001fedf8 = v4920;

    // 0x142a4de61: cmp rbx, rax
    *(bytes<0>*)<sym> = t409;

    // 0x142a4de70: cmp rax, r11
    *(bytes<0>*)<sym> = t410;

    // 0x142a4de73: adc edx, esi
    *(bytes<0>*)<sym> = t411;

    // 0x142a4de75: cmp rcx, 1
    *(bytes<0>*)<sym> = t412;

    // 0x142a4de79: adc edx, -1
    *(bytes<0>*)<sym> = t413;

    // 0x142a4de7c: cmp rbx, 1
    *(bytes<0>*)<sym> = 0x3fffffbff;

    // 0x142a4de80: adc edx, -1
    *(bytes<0>*)<sym> = t414;

    // 0x142a4de94: sub edx, esi
    *(bytes<0>*)<sym> = t415;

    // 0x142a4de9a: and ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t416;

    // 0x142a4dea0: cmp ecx, 0x7ffffffd
    *(bytes<0>*)<sym> = t417;

    // 0x142a4dea9: adc r14d, -1
    *(bytes<0>*)<sym> = t418;

    // 0x142a4dead: shr r14d, 0x1d
    *(bytes<0>*)<sym> = t419;

    // 0x142a4deb1: and r14d, 1
    *(bytes<0>*)<sym> = t420;

    // 0x142a4debc: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t421;
    *(uint8_t*)0x7fff001fed26 = t422;
    *(uint8_t*)0x7fff001fed25 = t423;
    *(uint8_t*)0x7fff001fed24 = t424;
    *(uint8_t*)0x7fff001fed23 = t425;
    *(uint8_t*)0x7fff001fed22 = t426;
    *(uint8_t*)0x7fff001fed21 = t399;
    *(uint64_t*)0x7fff001fed20 = v4914;

    // 0x142a4deca: cmp r12, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x142a4dee0: mov qword ptr [rbp - 0x3d0], r10
    *(uint8_t*)0x7fff001fea67 = t428;
    *(uint8_t*)0x7fff001fea66 = t429;
    *(uint8_t*)0x7fff001fea65 = t430;
    *(uint8_t*)0x7fff001fea64 = t431;
    *(uint8_t*)0x7fff001fea63 = t432;
    *(uint8_t*)0x7fff001fea62 = t433;
    *(uint8_t*)0x7fff001fea61 = t434;
    *(uint64_t*)0x7fff001fea60 = v5208;

    // 0x142a4dee7: cmp r10, 0x18
    *(bytes<0>*)<sym> = t435;

    // 0x142a4deeb: adc ecx, esi
    *(bytes<0>*)<sym> = t436;

    // 0x142a4deed: mov qword ptr [rbp - 0x3c8], rcx
    *(uint8_t*)0x7fff001fea6f = t437;
    *(uint8_t*)0x7fff001fea6e = t438;
    *(uint8_t*)0x7fff001fea6d = t439;
    *(uint8_t*)0x7fff001fea6c = t440;
    *(uint8_t*)0x7fff001fea6b = t441;
    *(uint8_t*)0x7fff001fea6a = t442;
    *(uint8_t*)0x7fff001fea69 = t443;
    *(uint64_t*)0x7fff001fea68 = v5235;

    // 0x142a4defd: shr edi, 0x1d
    *(bytes<0>*)<sym> = t444;

    // 0x142a4df00: and edi, 1
    *(bytes<0>*)<sym> = t445;

    // 0x142a4df06: mov ebx, r11d
    *(bytes<0>*)<sym> = t446;

    // 0x142a4df36: mov ecx, eax
    *(bytes<0>*)<sym> = t447;

    // 0x142a4df6b: mov ecx, eax
    *(bytes<0>*)<sym> = t448;

    // 0x142a4dfaa: mov ecx, eax
    *(bytes<0>*)<sym> = t449;

    // 0x142a4dfe9: mov ecx, eax
    *(bytes<0>*)<sym> = t450;

    // 0x142a4e02c: movzx eax, r11b
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x142a4e030: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t453;
    *(uint8_t*)0x7fff001fed16 = t454;
    *(uint8_t*)0x7fff001fed15 = t455;
    *(uint8_t*)0x7fff001fed14 = t456;
    *(uint8_t*)0x7fff001fed13 = t457;
    *(uint8_t*)0x7fff001fed12 = t458;
    *(uint8_t*)0x7fff001fed11 = t459;
    *(uint64_t*)0x7fff001fed10 = v5657;

    // 0x142a4e106: mov qword ptr [rbp - 0x260], r9
    *(uint8_t*)0x7fff001febd7 = t460;
    *(uint8_t*)0x7fff001febd6 = t461;
    *(uint8_t*)0x7fff001febd5 = t462;
    *(uint8_t*)0x7fff001febd4 = t463;
    *(uint8_t*)0x7fff001febd3 = t464;
    *(uint8_t*)0x7fff001febd2 = t465;
    *(uint8_t*)0x7fff001febd1 = t466;
    *(uint64_t*)0x7fff001febd0 = v5882;

    // 0x142a4e111: mov qword ptr [rbp - 0x3d8], r8
    *(uint8_t*)0x7fff001fea5f = t467;
    *(uint8_t*)0x7fff001fea5e = t468;
    *(uint8_t*)0x7fff001fea5d = t469;
    *(uint8_t*)0x7fff001fea5c = t470;
    *(uint8_t*)0x7fff001fea5b = t471;
    *(uint8_t*)0x7fff001fea5a = t472;
    *(uint8_t*)0x7fff001fea59 = t473;
    *(uint64_t*)0x7fff001fea58 = v5897;

    // 0x142a4e11c: mov qword ptr [rbp - 0x448], rdi
    *(uint8_t*)0x7fff001fe9ef = t474;
    *(uint8_t*)0x7fff001fe9ee = t475;
    *(uint8_t*)0x7fff001fe9ed = t476;
    *(uint8_t*)0x7fff001fe9ec = t477;
    *(uint8_t*)0x7fff001fe9eb = t478;
    *(uint8_t*)0x7fff001fe9ea = t479;
    *(uint8_t*)0x7fff001fe9e9 = t480;
    *(uint64_t*)0x7fff001fe9e8 = v5912;

    // 0x142a4e127: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fe9f7 = t481;
    *(uint8_t*)0x7fff001fe9f6 = t482;
    *(uint8_t*)0x7fff001fe9f5 = t483;
    *(uint8_t*)0x7fff001fe9f4 = t484;
    *(uint8_t*)0x7fff001fe9f3 = t485;
    *(uint8_t*)0x7fff001fe9f2 = t486;
    *(uint8_t*)0x7fff001fe9f1 = t487;
    *(uint64_t*)0x7fff001fe9f0 = v5927;

    // 0x142a4e159: cmp rcx, rax
    *(bytes<0>*)<sym> = t488;

    // 0x142a4e15c: adc edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t489;

    // 0x142a4e166: mov qword ptr [rbp - 0x438], rdx
    *(uint8_t*)0x7fff001fe9ff = t490;
    *(uint8_t*)0x7fff001fe9fe = t491;
    *(uint8_t*)0x7fff001fe9fd = t492;
    *(uint8_t*)0x7fff001fe9fc = t493;
    *(uint8_t*)0x7fff001fe9fb = t494;
    *(uint8_t*)0x7fff001fe9fa = t495;
    *(uint8_t*)0x7fff001fe9f9 = t496;
    *(uint64_t*)0x7fff001fe9f8 = v6005;

    // 0x142a4e1a3: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t497;
    *(uint8_t*)0x7fff001fedf6 = t498;
    *(uint8_t*)0x7fff001fedf5 = t499;
    *(uint8_t*)0x7fff001fedf4 = t500;
    *(uint8_t*)0x7fff001fedf3 = t501;
    *(uint8_t*)0x7fff001fedf2 = t502;
    *(uint8_t*)0x7fff001fedf1 = t503;
    *(uint64_t*)0x7fff001fedf0 = v5683;

    // 0x142a4e1fb: mov qword ptr [rbp - 0x290], rcx
    *(uint64_t*)0x7fff001feba0 = v6164;

    // 0x142a4e215: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v6194;

    // 0x142a4e2d4: mov qword ptr [rbp - 0x1f0], rbx
    *(uint64_t*)0x7fff001fec40 = v6342;

    // 0x142a4e2ec: mov qword ptr [rbp - 0x428], r10
    *(uint8_t*)0x7fff001fea0f = t504;
    *(uint8_t*)0x7fff001fea0e = t505;
    *(uint8_t*)0x7fff001fea0d = t506;
    *(uint8_t*)0x7fff001fea0c = t507;
    *(uint8_t*)0x7fff001fea0b = t508;
    *(uint8_t*)0x7fff001fea0a = t509;
    *(uint8_t*)0x7fff001fea09 = t510;
    *(uint64_t*)0x7fff001fea08 = v6444;

    // 0x142a4e2f7: mov qword ptr [rbp - 0x430], r9
    *(uint8_t*)0x7fff001fea07 = t511;
    *(uint8_t*)0x7fff001fea06 = t512;
    *(uint8_t*)0x7fff001fea05 = t513;
    *(uint8_t*)0x7fff001fea04 = t514;
    *(uint8_t*)0x7fff001fea03 = t515;
    *(uint8_t*)0x7fff001fea02 = t516;
    *(uint8_t*)0x7fff001fea01 = t517;
    *(uint64_t*)0x7fff001fea00 = v6459;

    // 0x142a4e30b: mov qword ptr [rbp - 0x450], rsi
    *(uint8_t*)0x7fff001fe9e7 = 0xa6;
    *(uint8_t*)0x7fff001fe9e6 = 0xa9;
    *(uint8_t*)0x7fff001fe9e5 = 0xce;
    *(uint8_t*)0x7fff001fe9e4 = 0xc;
    *(uint8_t*)0x7fff001fe9e3 = 0xbb;
    *(uint8_t*)0x7fff001fe9e2 = 0xff;
    *(uint8_t*)0x7fff001fe9e1 = 0xfd;
    *(uint64_t*)0x7fff001fe9e0 = v6476;

    // 0x142a4e326: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = t518;
    *(uint8_t*)0x7fff001febfe = t519;
    *(uint8_t*)0x7fff001febfd = t520;
    *(uint8_t*)0x7fff001febfc = t521;
    *(uint8_t*)0x7fff001febfb = t522;
    *(uint8_t*)0x7fff001febfa = t523;
    *(uint8_t*)0x7fff001febf9 = t524;
    *(uint64_t*)0x7fff001febf8 = v6504;

    // 0x142a4e332: mov qword ptr [rbp - 0x460], rcx
    *(uint8_t*)0x7fff001fe9d7 = 0xbf;
    *(uint8_t*)0x7fff001fe9d6 = 0x27;
    *(uint8_t*)0x7fff001fe9d5 = 0xf5;
    *(uint8_t*)0x7fff001fe9d4 = 0xfd;
    *(uint8_t*)0x7fff001fe9d3 = 0xff;
    *(uint8_t*)0x7fff001fe9d2 = 0xfb;
    *(uint8_t*)0x7fff001fe9d1 = 0x3f;
    *(uint64_t*)0x7fff001fe9d0 = v6529;

    // 0x142a4e33c: mov dword ptr [rbp - 0x1e8], edx
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x142a4e384: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = 0xf;
    *(uint8_t*)0x7fff001fe9de = 0x71;
    *(uint8_t*)0x7fff001fe9dd = 0x2e;
    *(uint8_t*)0x7fff001fe9dc = 0x6f;
    *(uint8_t*)0x7fff001fe9db = 0x6b;
    *(uint8_t*)0x7fff001fe9da = 0x5c;
    *(uint8_t*)0x7fff001fe9d9 = 0xf2;
    *(uint64_t*)0x7fff001fe9d8 = v6627;

    // 0x142a4e391: mov dword ptr [rbp - 0x2e0], ecx
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint8_t*)0x7fff001feb50 = 0x0;
    *(uint32_t*)0x7fff001feb50 = 0x0;

    // 0x142a4e3d1: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v6695;

    // 0x142a4e3df: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v6715;

    // 0x142a4e3fd: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v6762;

    // 0x142a4e425: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v6830;

    // 0x142a4e43a: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v6864;

    // 0x142a4e44f: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v6898;

    // 0x142a4e46a: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v6934;

    // 0x142a4e4f1: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7089;

    // 0x142a4e4fd: mov qword ptr [rbp - 0x420], rdi
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v7111;

    // 0x142a4e513: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1991b77db0a44b99;

    // 0x142a4e560: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2ae69f92d29983e1;

    // 0x142a4e5a3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5915918c3ad17d75;

    // 0x142a4e5b6: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v7340;

    // 0x142a4e5ce: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x142a4e5dd: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v7399;

    // 0x142a4e5e7: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x142a4e5fc: mov qword ptr [rbp - 0x2b0], r15
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v6932;

    // 0x142a4e608: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v7462;

    // 0x142a4e64a: mov qword ptr [rbp - 0x2a8], r14
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v6671;

    // 0x142a4e656: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v7566;

    // 0x142a4e661: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v7584;

    // 0x142a4e694: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4e6a3: mov qword ptr [rbp - 0x130], r11
    *(uint64_t*)0x7fff001fed00 = v7688;

    // 0x142a4e6aa: cmp r11b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4e6b5: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v7722;

    // 0x142a4e6e8: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v7777;

    // 0x142a4e70e: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4e71c: mov byte ptr [rbp - 0x16], cl
    *(uint8_t*)0x7fff001fee1a = 0x0;

    // 0x142a4e71f: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4e727: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7894;

    // 0x142a4e759: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v7956;

    // 0x142a4e784: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4e793: mov byte ptr [rbp - 0x14], dil
    *(uint8_t*)0x7fff001fee1c = 0x0;

    // 0x142a4e797: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4e7a0: mov qword ptr [rbp - 0x1b8], rax
    *(uint64_t*)0x7fff001fec78 = v8082;

    // 0x142a4e7d7: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v8146;

    // 0x142a4e80c: mov byte ptr [rbp - 0x17], r9b
    *(uint8_t*)0x7fff001fee19 = 0x0;

    // 0x142a4e810: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4e816: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4e821: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v8277;

    // 0x142a4e8a9: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe6a706dd5b41a107;

    // 0x142a4e8d3: mov byte ptr [rbp - 0xe8], bl
    *(uint8_t*)0x7fff001fed48 = 0x76;

    // 0x142a4e8f7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6c511474f459f6a9;

    // 0x142a4e936: cmp r10, rax
    *(bytes<0>*)<sym> = 0x762c69a2a0bb338b;

    // 0x142a4e947: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v8622;

    // 0x142a4e955: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v8642;

    // 0x142a4e978: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v8703;

    // 0x142a4e98a: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4e999: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4e9c8: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v8852;

    // 0x142a4e9d6: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8876;

    // 0x142a4e9f2: mov byte ptr [rbp - 0x13], r8b
    *(uint8_t*)0x7fff001fee1d = 0x0;

    // 0x142a4e9f6: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4e9fb: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4ea06: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8965;

    // 0x142a4ea3f: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9033;

    // 0x142a4ea6a: mov byte ptr [rbp - 0x19], r8b
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x142a4ea6e: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4ea75: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4ea82: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v9164;

    // 0x142a4eaaa: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v9226;

    // 0x142a4eac5: mov dword ptr [rbp - 0x158], ecx
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x142a4ead6: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v9297;

    // 0x142a4eaeb: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4eaf9: mov byte ptr [rbp - 0xf], dil
    *(uint8_t*)0x7fff001fee21 = 0x0;

    // 0x142a4eafd: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4eb06: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9386;

    // 0x142a4eb2d: mov qword ptr [rbp - 0x1f8], rcx
    *(uint64_t*)0x7fff001fec38 = v9434;

    // 0x142a4eb54: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4eb63: mov byte ptr [rbp - 0x11], cl
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x142a4eb66: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4eb70: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9562;

    // 0x142a4ebae: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9640;

    // 0x142a4ebd6: mov qword ptr [rbp - 0x258], r9
    *(uint64_t*)0x7fff001febd8 = v9692;

    // 0x142a4ebdd: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4ebe3: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4ebf0: mov qword ptr [rbp - 0x3a0], rax
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v9750;

    // 0x142a4ebfb: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9763;

    // 0x142a4ec33: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9839;

    // 0x142a4ec5a: mov qword ptr [rbp - 0x3b8], r9
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v9891;

    // 0x142a4ec61: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4ec68: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4ec75: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v9949;

    // 0x142a4ec80: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v9962;

    // 0x142a4ecae: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10022;

    // 0x142a4ece3: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4ecf2: mov byte ptr [rbp - 0xc], dil
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x142a4ecf6: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4ecff: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v10164;

    // 0x142a4ed91: cmp r11, rax
    *(bytes<0>*)<sym> = 0x59b5472d97a5f3d4;

    // 0x142a4eda3: mov qword ptr [rbp - 0x280], rax
    *(uint64_t*)0x7fff001febb0 = v10335;

    // 0x142a4ede8: cmp r9, rax
    *(bytes<0>*)<sym> = 0x783f88090c5dda14;

    // 0x142a4edee: mov qword ptr [rbp - 0x278], rcx
    *(uint64_t*)0x7fff001febb8 = v10432;

    // 0x142a4ee13: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4ee22: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4ee28: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v10545;

    // 0x142a4ee53: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v10621;

    // 0x142a4ee61: mov qword ptr [rbp - 0x3a8], rsi
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v10643;

    // 0x142a4ee7b: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4ee8c: mov byte ptr [rbp - 0xe], r8b
    *(uint8_t*)0x7fff001fee22 = 0x0;

    // 0x142a4ee90: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4ee9b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v10736;

    // 0x142a4eecc: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10800;

    // 0x142a4eef6: mov byte ptr [rbp - 0x18], r9b
    *(uint8_t*)0x7fff001fee18 = 0x0;

    // 0x142a4eefa: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4ef01: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4ef0f: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v10924;

    // 0x142a4ef39: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10988;

    // 0x142a4ef65: mov byte ptr [rbp - 0x15], bl
    *(uint8_t*)0x7fff001fee1b = 0x0;

    // 0x142a4ef68: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4ef6f: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4ef7d: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v11117;

    // 0x142a4efb1: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v11198;

    // 0x142a4efcc: mov qword ptr [rbp - 0x398], r9
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v11241;

    // 0x142a4efd3: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4efd9: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4efe6: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v11299;

    // 0x142a4eff4: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint64_t*)0x7fff001febe8 = v11314;

    // 0x142a4f04f: mov byte ptr [rbp - 0x12], bl
    *(uint8_t*)0x7fff001fee1e = 0x0;

    // 0x142a4f052: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4f057: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4f063: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v11475;

    // 0x142a4f098: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v11532;

    // 0x142a4f0c1: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4f0db: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4f0e3: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v11656;

    // 0x142a4f117: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v11718;

    // 0x142a4f13f: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142a4f14f: mov byte ptr [rbp - 0xd], dl
    *(uint8_t*)0x7fff001fee23 = 0x0;

    // 0x142a4f152: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4f15c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v11842;

    // 0x142a4f1e7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa0e0f5c49cb4ded9;

    // 0x142a4f228: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x4d29edaa9d1f4665;

    // 0x142a4f26c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x41b026dd030af9a9;

    // 0x142a4f2ad: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd6efb950326bc425;

    // 0x142a4f3ad: mov qword ptr [rbp - 0x290], r9
    *(uint8_t*)0x7fff001feba7 = t525;
    *(uint8_t*)0x7fff001feba6 = t526;
    *(uint8_t*)0x7fff001feba5 = t527;
    *(uint8_t*)0x7fff001feba4 = t528;
    *(uint8_t*)0x7fff001feba3 = t529;
    *(uint8_t*)0x7fff001feba2 = t530;
    *(uint8_t*)0x7fff001feba1 = t531;
    *(uint64_t*)0x7fff001feba0 = v12509;

    // 0x142a4f3f3: mov qword ptr [rbp - 0x3f8], r8
    *(uint8_t*)0x7fff001fea3f = t532;
    *(uint8_t*)0x7fff001fea3e = t533;
    *(uint8_t*)0x7fff001fea3d = t534;
    *(uint8_t*)0x7fff001fea3c = t535;
    *(uint8_t*)0x7fff001fea3b = t536;
    *(uint8_t*)0x7fff001fea3a = t537;
    *(uint8_t*)0x7fff001fea39 = t538;
    *(uint64_t*)0x7fff001fea38 = v12579;

    // 0x142a4f430: mov qword ptr [rbp - 0x280], r11
    *(uint8_t*)0x7fff001febb7 = 0xfd;
    *(uint8_t*)0x7fff001febb6 = 0x3d;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0xa3;
    *(uint8_t*)0x7fff001febb3 = 0x6c;
    *(uint8_t*)0x7fff001febb2 = 0x50;
    *(uint8_t*)0x7fff001febb1 = 0xd1;
    *(uint64_t*)0x7fff001febb0 = v12637;

    // 0x142a4f444: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v12657;

    // 0x142a4f458: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0xad;
    *(uint8_t*)0x7fff001febbe = 0x3a;
    *(uint8_t*)0x7fff001febbd = 0x98;
    *(uint8_t*)0x7fff001febbc = 0xfc;
    *(uint8_t*)0x7fff001febbb = 0xb3;
    *(uint8_t*)0x7fff001febba = 0xac;
    *(uint8_t*)0x7fff001febb9 = 0x2;
    *(uint64_t*)0x7fff001febb8 = v12685;

    // 0x142a4f470: mov byte ptr [rbp - 9], r8b
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x142a4f4a7: mov qword ptr [rbp - 0x408], rax
    *(uint8_t*)0x7fff001fea2f = 0xf4;
    *(uint8_t*)0x7fff001fea2e = 0xed;
    *(uint8_t*)0x7fff001fea2d = 0xdb;
    *(uint8_t*)0x7fff001fea2c = 0xb4;
    *(uint8_t*)0x7fff001fea2b = 0x95;
    *(uint8_t*)0x7fff001fea2a = 0x3a;
    *(uint8_t*)0x7fff001fea29 = 0x99;
    *(uint64_t*)0x7fff001fea28 = v12778;

    // 0x142a4f4b4: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v12796;

    // 0x142a4f503: mov qword ptr [rbp - 0x400], rax
    *(uint8_t*)0x7fff001fea37 = 0xcf;
    *(uint8_t*)0x7fff001fea36 = 0xb3;
    *(uint8_t*)0x7fff001fea35 = 0x1e;
    *(uint8_t*)0x7fff001fea34 = 0x52;
    *(uint8_t*)0x7fff001fea33 = 0x78;
    *(uint8_t*)0x7fff001fea32 = 0xce;
    *(uint8_t*)0x7fff001fea31 = 0x8c;
    *(uint64_t*)0x7fff001fea30 = v12893;

    // 0x142a4f58d: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v13045;

    // 0x142a4f5a8: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v13065;

    // 0x142a4f5b6: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v13094;

    // 0x142a4f5cd: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v13129;

    // 0x142a4f5e8: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v13158;

    // 0x142a4f605: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v13195;

    // 0x142a4f6fe: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v13452;

    // 0x142a4f709: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v13481;

    // 0x142a4f723: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v13516;

    // 0x142a4f73b: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x56;
    *(uint8_t*)0x7fff001fedae = 0x73;
    *(uint8_t*)0x7fff001fedad = 0x95;
    *(uint8_t*)0x7fff001fedac = 0xa5;
    *(uint64_t*)0x7fff001feda8 = v13543;

    // 0x142a4f864: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v13887;

    // 0x142a4f8be: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v14015;

    // 0x142a4fa46: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v14476;

    // 0x142a4fa66: mov dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001fecf0 = 0xf8aa7cab;

    // 0x142a4fb16: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v14662;

    // 0x142a4fb20: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v14681;

    // 0x142a4fb2f: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v14701;

    // 0x142a4fb43: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xe3;
    *(uint8_t*)0x7fff001fecfe = 0xf5;
    *(uint8_t*)0x7fff001fecfd = 0xf1;
    *(uint8_t*)0x7fff001fecfc = 0x4f;
    *(uint8_t*)0x7fff001fecfb = 0xa4;
    *(uint8_t*)0x7fff001fecfa = 0xe4;
    *(uint8_t*)0x7fff001fecf9 = 0x50;
    *(uint64_t*)0x7fff001fecf8 = v14726;

    // 0x142a4fb56: and qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = 0x0;

    // 0x142a4fb6e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf5361e046de65bf5;

    // 0x142a4fb74: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14805;

    // 0x142a4fb7d: mov dword ptr [rbp - 0x188], edx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x142a4fbc2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x12e2fe0cb784f076;

    // 0x142a4fbc8: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v14913;

    // 0x142a4fbd4: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142a4fc1b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x492564bfd842bffa;

    // 0x142a4fc21: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v15028;

    // 0x142a4fc2e: mov dword ptr [rbp - 0xf8], edi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x142a4fc79: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc218153ead3be067;

    // 0x142a4fc7f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v15145;

    // 0x142a4fc8c: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x142a4fcd3: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x80559c757fe7b5fb;

    // 0x142a4fcd9: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v15260;

    // 0x142a4fce7: mov dword ptr [rbp - 0x168], esi
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x142a4fd2c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x8517095b477c1c6a;

    // 0x142a4fd32: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15368;

    // 0x142a4fd3d: mov dword ptr [rbp - 0x7c], edi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x142a4fd71: mov dword ptr [rbp - 0x30], r15d
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x142a4fd89: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9932c03d71bdfa13;

    // 0x142a4fd8f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v15497;

    // 0x142a4fd9a: mov dword ptr [rbp - 0x178], esi
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x142a4fddf: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb03e6aefc2595bf3;

    // 0x142a4fde5: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v15603;

    // 0x142a4fdf0: mov dword ptr [rbp - 0x170], esi
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x142a4fe35: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xdcbafe6b8fe20a6b;

    // 0x142a4fe3b: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v15709;

    // 0x142a4fe46: mov dword ptr [rbp - 0xb8], edi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x142a4fe9a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb4fdefb4866241b;

    // 0x142a4fea0: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15821;

    // 0x142a4fee6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfc33ad33901f84a5;

    // 0x142a4feec: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v15920;

    // 0x142a4fef7: mov dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142a4ff3b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x8d32516c48066641;

    // 0x142a4ff41: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v16026;

    // 0x142a4ff4c: mov dword ptr [rbp - 0xc0], edi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x142a4ff67: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v16059;

    // 0x142a4ff8d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xa2;
    *(uint8_t*)0x7fff001fed9e = 0x1b;
    *(uint8_t*)0x7fff001fed9d = 0xe3;
    *(uint8_t*)0x7fff001fed9c = 0x66;
    *(uint8_t*)0x7fff001fed9b = 0x67;
    *(uint8_t*)0x7fff001fed9a = 0xd8;
    *(uint8_t*)0x7fff001fed99 = 0x6c;
    *(uint64_t*)0x7fff001fed98 = v16105;

    // 0x142a50021: movzx r13d, cl
    *(bytes<0>*)<sym> = t539;
    *(bytes<0>*)<sym> = t540;

    // 0x142a50025: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t541;
    *(uint8_t*)0x7fff001fedfe = t542;
    *(uint8_t*)0x7fff001fedfd = t543;
    *(uint8_t*)0x7fff001fedfc = t544;
    *(uint8_t*)0x7fff001fedfb = t545;
    *(uint8_t*)0x7fff001fedfa = t546;
    *(uint8_t*)0x7fff001fedf9 = t547;
    *(uint64_t*)0x7fff001fedf8 = v16261;

    // 0x142a5003f: mov dword ptr [rbp - 0x248], ecx
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x142a50050: mov dword ptr [rbp - 0x250], r15d
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x142a50089: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xe1;
    *(uint8_t*)0x7fff001fecf6 = 0x23;
    *(uint8_t*)0x7fff001fecf5 = 0x14;
    *(uint8_t*)0x7fff001fecf4 = 0x7c;
    *(uint8_t*)0x7fff001fecf3 = 0x8a;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x29;
    *(uint64_t*)0x7fff001fecf0 = v16377;

    // 0x142a5009e: mov dword ptr [rbp - 0x2dc], edx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint32_t*)0x7fff001feb54 = 0x0;

    // 0x142a500ac: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v16422;

    // 0x142a500e0: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v16489;

    // 0x142a500f1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v16521;

    // 0x142a5010d: mov qword ptr [rbp - 0x378], rdx
    *(uint8_t*)0x7fff001feabf = 0x79;
    *(uint8_t*)0x7fff001feabe = 0x80;
    *(uint8_t*)0x7fff001feabd = 0x74;
    *(uint8_t*)0x7fff001feabc = 0x18;
    *(uint8_t*)0x7fff001feabb = 0x50;
    *(uint8_t*)0x7fff001feaba = 0xbb;
    *(uint8_t*)0x7fff001feab9 = 0x57;
    *(uint64_t*)0x7fff001feab8 = v16549;

    // 0x142a50139: mov qword ptr [rbp - 0x270], r14
    *(uint8_t*)0x7fff001febc7 = 0xd6;
    *(uint8_t*)0x7fff001febc6 = 0x76;
    *(uint8_t*)0x7fff001febc5 = 0x99;
    *(uint8_t*)0x7fff001febc4 = 0x96;
    *(uint8_t*)0x7fff001febc3 = 0x30;
    *(uint8_t*)0x7fff001febc2 = 0x30;
    *(uint8_t*)0x7fff001febc1 = 0x60;
    *(uint64_t*)0x7fff001febc0 = v16591;

    // 0x142a50150: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = t548;
    *(uint8_t*)0x7fff001feab6 = t549;
    *(uint8_t*)0x7fff001feab5 = t550;
    *(uint8_t*)0x7fff001feab4 = t551;
    *(uint8_t*)0x7fff001feab3 = t552;
    *(uint8_t*)0x7fff001feab2 = t553;
    *(uint8_t*)0x7fff001feab1 = t554;
    *(uint64_t*)0x7fff001feab0 = v16609;

    // 0x142a5019d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v16708;

    // 0x142a501a5: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v16726;

    // 0x142a501af: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t555;
    *(uint8_t*)0x7fff001fee2e = t556;
    *(uint8_t*)0x7fff001fee2d = t557;
    *(uint8_t*)0x7fff001fee2c = t558;
    *(uint8_t*)0x7fff001fee2b = t559;
    *(uint8_t*)0x7fff001fee2a = t560;
    *(uint8_t*)0x7fff001fee29 = t561;
    *(uint64_t*)0x7fff001fee28 = v16741;

    // 0x142a501c0: cmp r8, rax
    *(bytes<0>*)<sym> = t562;

    // 0x142a501db: mov byte ptr [rbp - 0xb], r8b
    *(uint8_t*)0x7fff001fee25 = t563;
    *(uint8_t*)0x7fff001fee25 = t563;

    // 0x142a50212: cmp rdi, rax
    *(bytes<0>*)<sym> = t564;

    // 0x142a5025d: cmp rsi, rax
    *(bytes<0>*)<sym> = t565;

    // 0x142a50275: mov byte ptr [rbp - 0xa], r9b
    *(uint8_t*)0x7fff001fee26 = t566;
    *(uint8_t*)0x7fff001fee26 = t566;

    // 0x142a50292: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v16981;

    // 0x142a50344: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x142a50354: movzx ebx, r11b
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x142a5036d: mov qword ptr [r11 + rcx], r9
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x60;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x4;
    *(uint64_t*)0x7fff001fe9a0 = v17215;

    // 0x142a50381: and ebx, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x142a503a2: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x88;
    *(uint8_t*)0x7fff001fed26 = 0xdc;
    *(uint8_t*)0x7fff001fed25 = 0xb2;
    *(uint8_t*)0x7fff001fed24 = 0xab;
    *(uint8_t*)0x7fff001fed23 = 0xc7;
    *(uint8_t*)0x7fff001fed22 = 0x5b;
    *(uint8_t*)0x7fff001fed21 = 0xbd;
    *(uint64_t*)0x7fff001fed20 = v17269;

    // 0x142a503d5: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t570;
    *(uint8_t*)0x7fff001fedde = t571;
    *(uint8_t*)0x7fff001feddd = t572;
    *(uint8_t*)0x7fff001feddc = t573;
    *(uint8_t*)0x7fff001feddb = t574;
    *(uint8_t*)0x7fff001fedda = t575;
    *(uint8_t*)0x7fff001fedd9 = t576;
    *(uint64_t*)0x7fff001fedd8 = v17247;

    // 0x142a503dd: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec57 = t577;
    *(uint8_t*)0x7fff001fec56 = t578;
    *(uint8_t*)0x7fff001fec55 = t579;
    *(uint8_t*)0x7fff001fec54 = t580;
    *(uint8_t*)0x7fff001fec53 = t581;
    *(uint8_t*)0x7fff001fec52 = t582;
    *(uint8_t*)0x7fff001fec51 = t583;
    *(uint64_t*)0x7fff001fec50 = v17346;

    // 0x142a50419: mov qword ptr [rbp - 0x268], rbx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v17402;

    // 0x142a50435: mov qword ptr [rbp - 0x260], rbx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v17436;

    // 0x142a5044d: mov qword ptr [rbp - 0x258], rbx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v17463;

    // 0x142a50485: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t584;
    *(uint8_t*)0x7fff001fed2e = t585;
    *(uint8_t*)0x7fff001fed2d = t586;
    *(uint8_t*)0x7fff001fed2c = t587;
    *(uint8_t*)0x7fff001fed2b = t545;
    *(uint8_t*)0x7fff001fed2a = t546;
    *(uint8_t*)0x7fff001fed29 = t547;
    *(uint64_t*)0x7fff001fed28 = v17560;

    // 0x142a50496: mov qword ptr [rbp - 0x288], r11
    *(uint8_t*)0x7fff001febaf = t588;
    *(uint8_t*)0x7fff001febae = t589;
    *(uint8_t*)0x7fff001febad = t590;
    *(uint8_t*)0x7fff001febac = t591;
    *(uint8_t*)0x7fff001febab = t592;
    *(uint8_t*)0x7fff001febaa = t593;
    *(uint8_t*)0x7fff001feba9 = t594;
    *(uint64_t*)0x7fff001feba8 = v17589;

    // 0x142a504ab: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v17612;

    // 0x142a506eb: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v18254;

    // 0x142a50815: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v18597;

    // 0x142a5093b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v18940;

    // 0x142a50be9: mov dword ptr [rbp - 0x180], ecx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x142a50cfd: mov dword ptr [rbp - 0x198], esi
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x142a50d16: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v20073;

    // 0x142a50e40: mov dword ptr [rbp - 0x190], ecx
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x142a50f54: mov dword ptr [rbp - 0x160], eax
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x142a51072: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v21087;

    // 0x142a51193: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v21439;

    // 0x142a512b7: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v21791;

    // 0x142a513cf: mov dword ptr [rbp - 0x1c8], eax
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x142a514f6: mov dword ptr [rbp - 0x1d0], eax
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x142a51613: mov dword ptr [rbp - 0x1a0], ecx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;
```
