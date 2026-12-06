# Devirtualized pseudocode — chain driver_1403c58f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c58f3` |
| seed | `0x86ed892c80966b8b` |
| insns_emulated | `3623` |
| expected_insns | `1087` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2591c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1051 |
| raw mem_writes | 6154 |
| stmts after lifting | 2415 |
| constant-only writes before fold | 1280 |
| constant-only writes after fold  | 1280 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 716 |
| CSE duplicate RHS avoided | 80 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.94 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0xb4
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2591e
```

## CSE common sub-expressions

```
    t1 = (v3711 & v3696)
    t2 = (v3698 >> 0x19)
    t3 = (v3756 & v3696)
    t4 = zext<?>(v3864)
    t5 = zext<?>(v3939)
    t6 = zext<?>(v3942)
    t7 = zext<?>(v3950)
    t8 = zext<?>(v3958)
    t9 = (v3862 >> 0x1e)
   t10 = zext<?>(v3973)
   t11 = zext<?>(v3976)
   t12 = zext<?>(v4008)
   t13 = (v4038 >> 0x32)
   t14 = (v4193 >> 0x1d)
   t15 = (v4238 << 0x1e)
   t16 = (v3959 | v4248)
   t17 = (v4262 >> 0x3b)
   t18 = zext<?>(v4289)
   t19 = zext<?>(v4305)
   t20 = (v4191 >> 0x3c)
   t21 = concat(extract<63:8>(v4290), 0x0)
   t22 = concat(0x0, extract<7:0>(v4313))
   t23 = (v4433 & v4255)
   t24 = zext<?>(v4443)
   t25 = (v4444 << 0x3c)
   t26 = (v4435 | v4446)
   t27 = (v4481 - v4453)
   t28 = (v4473 + v4483)
   t29 = (v4520 + v4483)
   t30 = (v4527 - v4514)
   t31 = (v4543 + v4535)
   t32 = (v4555 + v4483)
   t33 = (v4562 - v4514)
   t34 = (v4514 + v4491)
   t35 = (v4578 + v4586)
   t36 = (v4570 - v4586)
   t37 = (v4606 + v4598)
   t38 = (v5074 ^ v5070)
   t39 = (v5076 * v5070)
   t40 = (v5087 >> 0x3c)
   t41 = (v5096 >> 0x20)
   t42 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
   t43 = (v5114 ^ v5112)
   t44 = (v5116 * v5112)
   t45 = (v5127 >> 0x3c)
   t46 = (v5136 >> 0x20)
   t47 = (v5138 >> (zext<64>(extract<7:0>(v5129)) & 0x3f))
   t48 = (v5105 ^ v5083)
   t49 = (v5152 * v5070)
   t50 = (v5145 ^ v5123)
   t51 = (v5163 * v5112)
   t52 = (v5159 ^ v5170)
   t53 = (v5181 ^ v5174)
   t54 = (v5203 ^ v5201)
   t55 = (v5205 * v5201)
   t56 = (v5216 >> 0x3c)
   t57 = (v5225 >> 0x20)
   t58 = (v5227 >> (zext<64>(extract<7:0>(v5218)) & 0x3f))
   t59 = (v5234 ^ v5212)
   t60 = (v5241 * v5201)
   t61 = (v5248 ^ v5170)
   t62 = (v5259 ^ v5252)
   t63 = (v5283 ^ v5281)
   t64 = (v5285 * v5281)
   t65 = (v5296 >> 0x3c)
   t66 = (v5305 >> 0x20)
   t67 = (v5307 >> (zext<64>(extract<7:0>(v5298)) & 0x3f))
   t68 = (v5314 ^ v5292)
   t69 = (v5321 * v5281)
   t70 = (v5328 ^ v5170)
   t71 = (v5339 ^ v5332)
   t72 = (v5416 | v5183)
   t73 = (v5418 | v5348)
   t74 = concat(0x0, ((v5430 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v5436)
   t76 = (v5072 ^ v5457)
   t77 = (v5459 * v5457)
   t78 = (v5470 >> 0x3c)
   t79 = (v5479 >> 0x20)
   t80 = (v5481 >> (zext<64>(extract<7:0>(v5472)) & 0x3f))
   t81 = (v5488 ^ v5466)
   t82 = (v5495 * v5457)
   t83 = (v5502 ^ v5170)
   t84 = (v5506 - v5513)
   t85 = (v5529 + v5521)
   t86 = (v5531 * v5444)
   t87 = (v5539 + v5513)
   t88 = (v5749 - v5543)
   t89 = (v5965 - v5543)
   t90 = (v5972 - v5772)
   t91 = (v6030 + v5980)
   t92 = (v6276 + v5543)
   t93 = (v6286 - v6278)
   t94 = (v6387 - v5543)
   t95 = (v6394 - v5772)
   t96 = (v6426 + v6418)
   t97 = (v6278 + v2792)
   t98 = (v6452 + v6444)
   t99 = (v6498 - v6500)
  t100 = -(v6544)
  t101 = (v6502 - v6566)
  t102 = (v6544 + v6562)
  t103 = (v6634 - v6562)
  t104 = (v6642 - v6562)
  t105 = (v6668 * v5437)
  t106 = (v6650 + v6670)
  t107 = (v6652 - v6670)
  t108 = (v6660 - v6670)
  t109 = (v6674 + v6722)
  t110 = (v6690 - v6722)
  t111 = (v6772 | v5183)
  t112 = (v6783 - v6781)
  t113 = (v6774 | v5261)
  t114 = concat(extract<63:8>(v6793), ((v6798 == 0) ? 0x1 : 0x0))
  t115 = zext<?>(v6810)
  t116 = zext<?>(v6813)
  t117 = (v6834 | v6814)
  t118 = (v6866 * v6848)
  t119 = (v6868 + v6781)
  t120 = zext<?>(v7032)
  t121 = zext<?>(v7040)
  t122 = zext<?>(v7064)
  t123 = (v7097 >> 0x1a)
  t124 = zext<?>(v7106)
  t125 = zext<?>(v7109)
  t126 = concat(0x0, (((~(v7126) & ~(v7130)) == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, (((~(v7143) & ~(v7147)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v7151)
  t129 = zext<?>(v7162)
  t130 = zext<?>(v7170)
  t131 = zext<?>(v7179)
  t132 = zext<?>(v7188)
  t133 = (v7180 << 0x1a)
  t134 = (v7030 >> 0x34)
  t135 = zext<?>(v7228)
  t136 = concat(0x0, (((~(v7245) & ~(v7249)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v7253)
  t138 = concat(0x0, ((v7274 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v7278)
  t140 = zext<?>(v7286)
  t141 = concat(0x0, (((~(v7303) & ~(v7307)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v7328)
  t143 = zext<?>(v7337)
  t144 = concat(0x0, ((v7358 == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v7362)
  t146 = zext<?>(v7370)
  t147 = zext<?>(v7378)
  t148 = zext<?>(v7387)
  t149 = zext<?>(v7396)
  t150 = zext<?>(v7405)
  t151 = (v7414 & v7203)
  t152 = (v7406 << 0x34)
  t153 = (v7416 | v7423)
  t154 = concat(extract<63:8>(v7379), 0xbc)
  t155 = (v7462 - v7430)
  t156 = (v7464 * v7455)
  t157 = (v7472 + v7430)
  t158 = (v7507 & v7509)
  t159 = (v7497 & v7509)
  t160 = (v7486 >> 0x24)
  t161 = zext<?>(v7543)
  t162 = zext<?>(v7559)
  t163 = zext<?>(v7583)
  t164 = (v7584 << 0x24)
  t165 = -(v7476)
  t166 = (v7599 + v7592)
  t167 = zext<?>(v7619)
  t168 = zext<?>(v7627)
  t169 = zext<?>(v7655)
  t170 = zext<?>(v7690)
  t171 = zext<?>(v7693)
  t172 = concat(0x0, (((~(v7710) & ~(v7714)) == 1) ? 0x1 : 0x0))
  t173 = concat(0x0, (((~(v7727) & ~(v7731)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v7735)
  t175 = zext<?>(v7746)
  t176 = zext<?>(v7754)
  t177 = zext<?>(v7763)
  t178 = zext<?>(v7772)
  t179 = (v7764 << 0x1d)
  t180 = (v7617 >> 0x3a)
  t181 = concat(0x0, extract<7:0>(v7801))
  t182 = concat(0x0, (((~(v7819) & ~(v7823)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v7827)
  t184 = concat(extract<63:8>(v7780), ((v7841 == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, ((((~(v7710) & ~(v7714)) == 1) ? 0x1 : 0x0) & ((v7841 == 1) ? 0x1 : 0x0)))
  t186 = concat(0x0, (((((~(v7710) & ~(v7714)) == 1) ? 0x1 : 0x0) & ((v7841 == 1) ? 0x1 : 0x0)) | (((~(v7819) & ~(v7823)) == 1) ? 0x1 : 0x0)))
  t187 = concat(0x0, (((~(v7861) & ~(v7865)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v7923)
  t189 = zext<?>(v7932)
  t190 = concat(extract<63:8>(v7747), ((v7946 == 1) ? 0x1 : 0x0))
  t191 = concat(0x0, (extract<7:0>(v7801) + (((((~(v7710) & ~(v7714)) == 1) ? 0x1 : 0x0) & ((v7841 == 1) ? 0x1 : 0x0)) | (((~(v7819) & ~(v7823)) == 1) ? 0x1 : 0x0))))
  t192 = concat(0x0, ((((~(v7727) & ~(v7731)) == 1) ? 0x1 : 0x0) & ((v7946 == 1) ? 0x1 : 0x0)))
  t193 = concat(0x0, (((((~(v7727) & ~(v7731)) == 1) ? 0x1 : 0x0) & ((v7946 == 1) ? 0x1 : 0x0)) | (((~(v7861) & ~(v7865)) == 1) ? 0x1 : 0x0)))
  t194 = concat(0x0, ((((((~(v7727) & ~(v7731)) == 1) ? 0x1 : 0x0) & ((v7946 == 1) ? 0x1 : 0x0)) | (((~(v7861) & ~(v7865)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7801)))
  t195 = concat(0x0, ((extract<7:0>(v7801) + (((((~(v7710) & ~(v7714)) == 1) ? 0x1 : 0x0) & ((v7841 == 1) ? 0x1 : 0x0)) | (((~(v7819) & ~(v7823)) == 1) ? 0x1 : 0x0))) - ((((((~(v7727) & ~(v7731)) == 1) ? 0x1 : 0x0) & ((v7946 == 1) ? 0x1 : 0x0)) | (((~(v7861) & ~(v7865)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7801))))
  t196 = (v7996 & v7787)
  t197 = zext<?>(v8006)
  t198 = (v8007 << 0x3a)
  t199 = (v7998 - v7476)
  t200 = (v8016 + v8009)
  t201 = (v8024 - v7640)
  t202 = (v8046 + v7640)
  t203 = (v8097 | v8104)
  t204 = -(v8115)
  t205 = (v8106 * v8117)
  t206 = (v8131 - v8125)
  t207 = (v8115 + v8125)
  t208 = (v8117 - v8125)
  t209 = (v8151 + v8147)
  t210 = (v8159 - v8147)
  t211 = -(v8206)
  t212 = (v8210 * v6848)
  t213 = (v8218 + v8206)
  t214 = (v8286 * v8104)
  t215 = (v8276 - v8294)
  t216 = (v8306 + v8298)
  t217 = (v8298 - v8316)
  t218 = (v8328 + v8320)
  t219 = (v8350 + v8342)
  t220 = (v8372 + v8364)
  t221 = (v8394 + v8294)
  t222 = (v8402 + v8316)
  t223 = (v8442 + v8434)
  t224 = (v8444 + v6479)
  t225 = (v8628 * v8626)
  t226 = (v8634 >> 0x20)
  t227 = (v8643 >> 0x3c)
  t228 = (v8636 >> (zext<64>(extract<7:0>(v8645)) & 0x3f))
  t229 = (v8652 ^ v8630)
  t230 = (v8661 * v8626)
  t231 = (v8668 ^ v8622)
  t232 = (v8624 << 0x30)
  t233 = (v8679 | v8518)
  t234 = (v8693 * v8672)
  t235 = -(v8695)
  t236 = (v8711 * v8672)
  t237 = (v8717 ^ v8622)
  t238 = (v8719 ^ v8713)
  t239 = (v8733 * v8672)
  t240 = (v8739 - v8735)
  t241 = extract<63:56>(v2048)
  t242 = extract<55:48>(v2048)
  t243 = extract<47:40>(v2048)
  t244 = extract<39:32>(v2048)
  t245 = extract<31:24>(v2048)
  t246 = extract<23:16>(v2048)
  t247 = extract<15:8>(v2048)
  t248 = extract<63:56>(v2050)
  t249 = extract<55:48>(v2050)
  t250 = extract<47:40>(v2050)
  t251 = extract<39:32>(v2050)
  t252 = extract<31:24>(v2050)
  t253 = extract<23:16>(v2050)
  t254 = extract<15:8>(v2050)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2058)
  t263 = extract<55:48>(v2058)
  t264 = extract<47:40>(v2058)
  t265 = extract<39:32>(v2058)
  t266 = extract<31:24>(v2058)
  t267 = extract<23:16>(v2058)
  t268 = extract<15:8>(v2058)
  t269 = extract<63:56>(v2056)
  t270 = extract<55:48>(v2056)
  t271 = extract<47:40>(v2056)
  t272 = extract<39:32>(v2056)
  t273 = extract<31:24>(v2056)
  t274 = extract<23:16>(v2056)
  t275 = extract<15:8>(v2056)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2055)
  t291 = extract<55:48>(v2055)
  t292 = extract<47:40>(v2055)
  t293 = extract<39:32>(v2055)
  t294 = extract<31:24>(v2055)
  t295 = extract<23:16>(v2055)
  t296 = extract<15:8>(v2055)
  t297 = extract<63:56>(v2057)
  t298 = extract<55:48>(v2057)
  t299 = extract<47:40>(v2057)
  t300 = extract<39:32>(v2057)
  t301 = extract<31:24>(v2057)
  t302 = extract<23:16>(v2057)
  t303 = extract<15:8>(v2057)
  t304 = extract<63:56>(v2403)
  t305 = extract<55:48>(v2403)
  t306 = extract<47:40>(v2403)
  t307 = extract<39:32>(v2403)
  t308 = extract<31:24>(v2403)
  t309 = extract<23:16>(v2403)
  t310 = extract<15:8>(v2403)
  t311 = extract<63:56>(v2059)
  t312 = extract<55:48>(v2059)
  t313 = extract<47:40>(v2059)
  t314 = extract<39:32>(v2059)
  t315 = extract<31:24>(v2059)
  t316 = extract<23:16>(v2059)
  t317 = extract<15:8>(v2059)
  t318 = extract<63:56>(v2049)
  t319 = extract<55:48>(v2049)
  t320 = extract<47:40>(v2049)
  t321 = extract<39:32>(v2049)
  t322 = extract<31:24>(v2049)
  t323 = extract<23:16>(v2049)
  t324 = extract<15:8>(v2049)
  t325 = extract<63:56>(v2805)
  t326 = extract<55:48>(v2805)
  t327 = extract<47:40>(v2805)
  t328 = extract<39:32>(v2805)
  t329 = extract<31:24>(v2805)
  t330 = extract<23:16>(v2805)
  t331 = extract<15:8>(v2805)
  t332 = extract<63:56>(v2880)
  t333 = extract<55:48>(v2880)
  t334 = extract<47:40>(v2880)
  t335 = extract<39:32>(v2880)
  t336 = extract<31:24>(v2880)
  t337 = extract<23:16>(v2880)
  t338 = extract<15:8>(v2880)
  t339 = extract<63:56>(v2977)
  t340 = extract<55:48>(v2977)
  t341 = extract<47:40>(v2977)
  t342 = extract<39:32>(v2977)
  t343 = extract<31:24>(v2977)
  t344 = extract<23:16>(v2977)
  t345 = extract<15:8>(v2977)
  t346 = extract<63:56>(v2990)
  t347 = extract<55:48>(v2990)
  t348 = extract<47:40>(v2990)
  t349 = extract<39:32>(v2990)
  t350 = extract<31:24>(v2990)
  t351 = extract<23:16>(v2990)
  t352 = extract<15:8>(v2990)
  t353 = extract<63:56>(v3016)
  t354 = extract<55:48>(v3016)
  t355 = extract<47:40>(v3016)
  t356 = extract<39:32>(v3016)
  t357 = extract<31:24>(v3016)
  t358 = extract<23:16>(v3016)
  t359 = extract<15:8>(v3016)
  t360 = extract<63:56>(v3033)
  t361 = extract<55:48>(v3033)
  t362 = extract<47:40>(v3033)
  t363 = extract<39:32>(v3033)
  t364 = extract<31:24>(v3033)
  t365 = extract<23:16>(v3033)
  t366 = extract<15:8>(v3033)
  t367 = extract<63:56>(v3046)
  t368 = extract<55:48>(v3046)
  t369 = extract<47:40>(v3046)
  t370 = extract<39:32>(v3046)
  t371 = extract<31:24>(v3046)
  t372 = extract<23:16>(v3046)
  t373 = extract<15:8>(v3046)
  t374 = extract<63:56>(v3059)
  t375 = extract<55:48>(v3059)
  t376 = extract<47:40>(v3059)
  t377 = extract<39:32>(v3059)
  t378 = extract<31:24>(v3059)
  t379 = extract<23:16>(v3059)
  t380 = extract<15:8>(v3059)
  t381 = extract<63:56>(v3031)
  t382 = extract<55:48>(v3031)
  t383 = extract<47:40>(v3031)
  t384 = extract<39:32>(v3031)
  t385 = extract<31:24>(v3031)
  t386 = extract<23:16>(v3031)
  t387 = extract<15:8>(v3031)
  t388 = extract<31:0>(v3862)
  t389 = (v3939 & 0x3fffffff)
  t390 = (v3864 & 0x3fffffff)
  t391 = extract<31:0>(v3966)
  t392 = (v3973 & 0x3fffffff)
  t393 = extract<31:24>(v3976)
  t394 = extract<23:16>(v3976)
  t395 = extract<15:8>(v3976)
  t396 = extract<63:56>(v4195)
  t397 = extract<55:48>(v4195)
  t398 = extract<47:40>(v4195)
  t399 = extract<39:32>(v4195)
  t400 = extract<31:24>(v4195)
  t401 = extract<23:16>(v4195)
  t402 = extract<15:8>(v4195)
  t403 = (v4008 & 0x3fffffff)
  t404 = extract<7:0>(v4313)
  t405 = zext<?>(v4442)
  t406 = extract<63:56>(v4453)
  t407 = extract<55:48>(v4453)
  t408 = extract<47:40>(v4453)
  t409 = extract<39:32>(v4453)
  t410 = extract<31:24>(v4453)
  t411 = extract<23:16>(v4453)
  t412 = extract<15:8>(v4453)
  t413 = extract<63:56>(v4620)
  t414 = extract<55:48>(v4620)
  t415 = extract<47:40>(v4620)
  t416 = extract<39:32>(v4620)
  t417 = extract<31:24>(v4620)
  t418 = extract<23:16>(v4620)
  t419 = extract<15:8>(v4620)
  t420 = extract<63:56>(v5183)
  t421 = extract<55:48>(v5183)
  t422 = extract<47:40>(v5183)
  t423 = extract<39:32>(v5183)
  t424 = extract<31:24>(v5183)
  t425 = extract<23:16>(v5183)
  t426 = extract<15:8>(v5183)
  t427 = extract<63:56>(v5261)
  t428 = extract<55:48>(v5261)
  t429 = extract<47:40>(v5261)
  t430 = extract<39:32>(v5261)
  t431 = extract<31:24>(v5261)
  t432 = extract<23:16>(v5261)
  t433 = extract<15:8>(v5261)
  t434 = extract<63:56>(v5341)
  t435 = extract<55:48>(v5341)
  t436 = extract<47:40>(v5341)
  t437 = extract<39:32>(v5341)
  t438 = extract<31:24>(v5341)
  t439 = extract<23:16>(v5341)
  t440 = extract<15:8>(v5341)
  t441 = (extract<31:0>(v5434) & 0x1)
  t442 = extract<63:56>(v5437)
  t443 = extract<55:48>(v5437)
  t444 = extract<47:40>(v5437)
  t445 = extract<39:32>(v5437)
  t446 = extract<31:24>(v5436)
  t447 = extract<23:16>(v5436)
  t448 = extract<15:8>(v5436)
  t449 = extract<63:56>(v6479)
  t450 = extract<55:48>(v6479)
  t451 = extract<47:40>(v6479)
  t452 = extract<39:32>(v6479)
  t453 = extract<31:24>(v6479)
  t454 = extract<23:16>(v6479)
  t455 = extract<15:8>(v6479)
  t456 = extract<63:56>(v6753)
  t457 = extract<55:48>(v6753)
  t458 = extract<47:40>(v6753)
  t459 = extract<39:32>(v6753)
  t460 = extract<31:24>(v6753)
  t461 = extract<23:16>(v6753)
  t462 = extract<15:8>(v6753)
  t463 = ((v6798 == 0) ? 0x1 : 0x0)
  t464 = zext<?>(v6809)
  t465 = (v6810 & 0x1)
  t466 = extract<63:56>(v6848)
  t467 = extract<55:48>(v6848)
  t468 = extract<47:40>(v6848)
  t469 = extract<39:32>(v6848)
  t470 = extract<31:24>(v6848)
  t471 = extract<23:16>(v6848)
  t472 = extract<15:8>(v6848)
  t473 = extract<63:56>(v6872)
  t474 = extract<55:48>(v6872)
  t475 = extract<47:40>(v6872)
  t476 = extract<39:32>(v6872)
  t477 = extract<31:24>(v6872)
  t478 = extract<23:16>(v6872)
  t479 = extract<15:8>(v6872)
  t480 = extract<31:0>(v7030)
  t481 = (v7040 & 0x3ffffff)
  t482 = extract<31:0>(v7099)
  t483 = -(v7064)
  t484 = (v7106 + extract<31:0>(v7132))
  t485 = (v7151 & 0x3ffffff)
  t486 = (v7151 - v7109)
  t487 = (v7170 - extract<31:0>(v7149))
  t488 = (0x3ffffff & v7179)
  t489 = extract<31:0>(v7210)
  t490 = -(v7162)
  t491 = (extract<31:0>(v7099) + extract<31:0>(v7132))
  t492 = (v7253 & 0x3ffffff)
  t493 = (extract<31:0>(v7276) & extract<31:0>(v7132))
  t494 = (v7278 | extract<31:0>(v7251))
  t495 = (v7188 - v7162)
  t496 = extract<63:56>(v7315)
  t497 = extract<55:48>(v7315)
  t498 = extract<47:40>(v7315)
  t499 = extract<39:32>(v7315)
  t500 = extract<31:24>(v7315)
  t501 = extract<23:16>(v7315)
  t502 = extract<15:8>(v7315)
  t503 = (v7109 + extract<31:0>(v7149))
  t504 = -(v7328)
  t505 = (v7337 & 0x3ffffff)
  t506 = (extract<31:0>(v7360) & extract<31:0>(v7149))
  t507 = (v7362 | extract<31:0>(v7309))
  t508 = (v7370 + v7228)
  t509 = (v7387 + v7286)
  t510 = (v7396 - v7378)
  t511 = extract<31:0>(v7534)
  t512 = (v7518 - v7511)
  t513 = (extract<31:0>(v7534) + zext<?>(v7553))
  t514 = (v7559 - (v7543 + zext<?>(v7577)))
  t515 = extract<31:0>(v7617)
  t516 = (v7627 & 0x1fffffff)
  t517 = extract<31:0>(v7688)
  t518 = -(v7655)
  t519 = (v7690 + extract<31:0>(v7716))
  t520 = (v7735 & 0x1fffffff)
  t521 = (v7735 - v7693)
  t522 = (v7754 - extract<31:0>(v7733))
  t523 = (0x1fffffff & v7763)
  t524 = -(v7746)
  t525 = (extract<31:0>(v7688) + extract<31:0>(v7716))
  t526 = (v7827 & 0x1fffffff)
  t527 = (v7772 - v7746)
  t528 = extract<63:56>(v7869)
  t529 = extract<55:48>(v7869)
  t530 = extract<47:40>(v7869)
  t531 = extract<39:32>(v7869)
  t532 = extract<31:24>(v7869)
  t533 = extract<23:16>(v7869)
  t534 = extract<15:8>(v7869)
  t535 = extract<63:56>(v7882)
  t536 = extract<55:48>(v7882)
  t537 = extract<47:40>(v7882)
  t538 = extract<39:32>(v7882)
  t539 = extract<31:24>(v7882)
  t540 = extract<23:16>(v7882)
  t541 = extract<15:8>(v7882)
  t542 = extract<63:56>(v7895)
  t543 = extract<55:48>(v7895)
  t544 = extract<47:40>(v7895)
  t545 = extract<39:32>(v7895)
  t546 = extract<31:24>(v7895)
  t547 = extract<23:16>(v7895)
  t548 = extract<15:8>(v7895)
  t549 = (v7693 + extract<31:0>(v7733))
  t550 = -(v7923)
  t551 = (v7932 & 0x1fffffff)
  t552 = ((extract<7:0>(v7801) + (((((~(v7710) & ~(v7714)) == 1) ? 0x1 : 0x0) & ((v7841 == 1) ? 0x1 : 0x0)) | (((~(v7819) & ~(v7823)) == 1) ? 0x1 : 0x0))) - ((((((~(v7727) & ~(v7731)) == 1) ? 0x1 : 0x0) & ((v7946 == 1) ? 0x1 : 0x0)) | (((~(v7861) & ~(v7865)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7801)))
  t553 = zext<?>(v8005)
  t554 = extract<63:56>(v8054)
  t555 = extract<55:48>(v8054)
  t556 = extract<47:40>(v8054)
  t557 = extract<39:32>(v8054)
  t558 = extract<31:24>(v8054)
  t559 = extract<23:16>(v8054)
  t560 = extract<15:8>(v8054)
  t561 = extract<63:56>(v8187)
  t562 = extract<55:48>(v8187)
  t563 = extract<47:40>(v8187)
  t564 = extract<39:32>(v8187)
  t565 = extract<31:24>(v8187)
  t566 = extract<23:16>(v8187)
  t567 = extract<15:8>(v8187)
  t568 = extract<63:56>(v8222)
  t569 = extract<55:48>(v8222)
  t570 = extract<47:40>(v8222)
  t571 = extract<39:32>(v8222)
  t572 = extract<31:24>(v8222)
  t573 = extract<23:16>(v8222)
  t574 = extract<15:8>(v8222)
  t575 = extract<63:56>(v8500)
  t576 = extract<55:48>(v8500)
  t577 = extract<47:40>(v8500)
  t578 = extract<39:32>(v8500)
  t579 = extract<31:24>(v8500)
  t580 = extract<23:16>(v8500)
  t581 = extract<15:8>(v8500)
  t582 = extract<63:56>(v8508)
  t583 = extract<55:48>(v8508)
  t584 = extract<47:40>(v8508)
  t585 = extract<39:32>(v8508)
  t586 = extract<31:24>(v8508)
  t587 = extract<23:16>(v8508)
  t588 = extract<15:8>(v8508)
  t589 = extract<63:56>(v8540)
  t590 = extract<55:48>(v8540)
  t591 = extract<47:40>(v8540)
  t592 = extract<39:32>(v8540)
  t593 = extract<31:24>(v8540)
  t594 = extract<23:16>(v8540)
  t595 = extract<15:8>(v8540)
  t596 = extract<63:56>(v8538)
  t597 = extract<55:48>(v8538)
  t598 = extract<47:40>(v8538)
  t599 = extract<39:32>(v8538)
  t600 = extract<31:24>(v8538)
  t601 = extract<23:16>(v8538)
  t602 = extract<15:8>(v8538)
  t603 = extract<7:0>(v8686)
  t604 = (0x2 * extract<7:0>(v8686))
  t605 = (0x3 * extract<7:0>(v8686))
  t606 = (0x4 * extract<7:0>(v8686))
  t607 = (0x5 * extract<7:0>(v8686))
  t608 = (0x6 * extract<7:0>(v8686))
  t609 = (0x7 * extract<7:0>(v8686))
  t610 = (0x8 * extract<7:0>(v8686))
  t611 = (0x9 * extract<7:0>(v8686))
  t612 = (0xa * extract<7:0>(v8686))
  t613 = (0xb * extract<7:0>(v8686))
  t614 = (0xc * extract<7:0>(v8686))
  t615 = (0xd * extract<7:0>(v8686))
  t616 = (0xe * extract<7:0>(v8686))
  t617 = (0xf * extract<7:0>(v8686))
  t618 = (0x10 * extract<7:0>(v8686))
  t619 = (0x11 * extract<7:0>(v8686))
  t620 = (0x12 * extract<7:0>(v8686))
  t621 = (0x13 * extract<7:0>(v8686))
  t622 = (0x14 * extract<7:0>(v8686))
  t623 = (0x15 * extract<7:0>(v8686))
  t624 = (0x16 * extract<7:0>(v8686))
  t625 = (0x17 * extract<7:0>(v8686))
  t626 = (0x18 * extract<7:0>(v8686))
  t627 = (0x19 * extract<7:0>(v8686))
  t628 = (0x1a * extract<7:0>(v8686))
  t629 = (0x1b * extract<7:0>(v8686))
  t630 = (0x1c * extract<7:0>(v8686))
  t631 = (0x1d * extract<7:0>(v8686))
  t632 = (0x1e * extract<7:0>(v8686))
  t633 = (0x1f * extract<7:0>(v8686))
  t634 = (0x20 * extract<7:0>(v8686))
  t635 = (0x21 * extract<7:0>(v8686))
  t636 = (0x22 * extract<7:0>(v8686))
  t637 = (0x23 * extract<7:0>(v8686))
  t638 = (0x24 * extract<7:0>(v8686))
  t639 = (0x25 * extract<7:0>(v8686))
  t640 = (0x26 * extract<7:0>(v8686))
  t641 = (0x27 * extract<7:0>(v8686))
  t642 = (0x28 * extract<7:0>(v8686))
  t643 = (0x29 * extract<7:0>(v8686))
  t644 = (0x2a * extract<7:0>(v8686))
  t645 = (0x2b * extract<7:0>(v8686))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b9e32a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142551c61: mov rbp, rsp
    rbp = v2770;

    // 0x142551c6b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142551c76: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142551c7f: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142551c87: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142551ca6: mov rax, r13
    rax = v2839;

    // 0x142551ccb: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142551cea: mov r11, rsi
    r11 = v2910;

    // 0x142551d0c: add rdi, rdx
    rdi = v2831;

    // 0x142551d0f: mov rsi, rdi
    rsi = v2943;

    // 0x142551d22: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142551d2e: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142551d3a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142551d49: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142551d58: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142551d60: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x142551d68: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142551d77: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142551d86: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142551dad: mov rax, rdx
    rax = v3074;

    // 0x142551dc8: or rdx, rsi
    rdx = v3089;

    // 0x142551dcf: mov rax, r13
    rax = v2839;

    // 0x142551e00: mov r10, rdx
    r10 = v3200;

    // 0x142551e10: mov rax, rdi
    rax = v3003;

    // 0x142551e26: imul rdx, r10
    rdx = v3233;

    // 0x142551e61: imul rdi, r11
    rdi = v3272;

    // 0x142551e9d: imul rsi, r10
    rsi = v3378;

    // 0x142551edf: imul rdi, r11
    rdi = v3428;

    // 0x142551f2c: imul rdi, r10
    rdi = v3571;

    // 0x142551f50: imul rdx, r11
    rdx = v3610;

    // 0x142551f7e: add rdi, rsi
    rdi = v3665;

    // 0x142551f8d: mov rdi, r9
    rdi = v3031;

    // 0x142551f97: mov r13, r9
    r13 = v3031;

    // 0x142551f9a: and r13, rax
    r13 = t1;

    // 0x142551fa4: mov r10, r15
    r10 = v3029;

    // 0x142551faa: mov r8, r15
    r8 = v3029;

    // 0x142551fb4: shr rdi, 0x19
    rdi = t2;

    // 0x142551fb8: and rdi, rax
    rdi = t3;

    // 0x142551fbb: mov rax, r13
    rax = v3713;

    // 0x142551fc6: mov r9, r13
    r9 = v3713;

    // 0x142551fcd: mov r14, r9
    r14 = v3789;

    // 0x142551fd4: add r14, rax
    r14 = v3772;

    // 0x142551fd7: mov r11, rdi
    r11 = v3763;

    // 0x142551fde: mov rax, r11
    rax = v3812;

    // 0x142551fe5: add rax, r14
    rax = v3802;

    // 0x142551fef: mov r12, r14
    r12 = v3802;

    // 0x142552002: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3046;

    // 0x142552009: lea r15d, [rax + rsi]
    r15 = t4;

    // 0x142552011: mov ecx, r15d
    rcx = t4;

    // 0x142552014: sub r15d, eax
    r15 = t4;

    // 0x14255201b: mov rax, qword ptr [rbp - 0x10]
    rax = v3340;

    // 0x142552027: mov rax, qword ptr [rbp - 0x18]
    rax = v3513;

    // 0x142552038: mov ebx, esi
    rbx = t5;

    // 0x14255203a: and ebx, eax
    rbx = t6;

    // 0x14255203c: and ecx, eax
    rcx = t7;

    // 0x14255203e: and r15d, eax
    r15 = t8;

    // 0x142552041: shr rsi, 0x1e
    rsi = t9;

    // 0x142552045: mov r14d, esi
    r14 = t10;

    // 0x142552048: and r14d, eax
    r14 = t11;

    // 0x142552058: add esi, r14d
    rsi = t12;

    // 0x142552067: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3031;

    // 0x14255206e: shr rcx, 0x32
    rcx = t13;

    // 0x142552076: mov rax, qword ptr [rbp - 0x90]
    rax = v3029;

    // 0x142552085: mov r8, rdx
    r8 = v3855;

    // 0x1425520c4: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3046;

    // 0x1425520cb: mov rax, rdi
    rax = v4191;

    // 0x1425520ce: shr rax, 0x1d
    rax = t14;

    // 0x1425520da: mov ecx, esi
    rcx = t12;

    // 0x1425520dc: sub ecx, edx
    rcx = t12;

    // 0x1425520de: add ecx, r8d
    rcx = t12;

    // 0x1425520e1: mov eax, ecx
    rax = t12;

    // 0x1425520e3: shl rcx, 0x1e
    rcx = t15;

    // 0x1425520e7: or r15, rcx
    r15 = t16;

    // 0x1425520ea: mov r9, rdi
    r9 = v4191;

    // 0x1425520ed: shr r9, 0x3b
    r9 = t17;

    // 0x142552101: and eax, r10d
    rax = t18;

    // 0x142552104: add esi, r8d
    rsi = t12;

    // 0x142552107: and esi, r10d
    rsi = t19;

    // 0x14255210a: shr rdi, 0x3c
    rdi = t20;

    // 0x14255212e: seta al
    rax = t21;

    // 0x142552141: add cl, dil
    rcx = t22;

    // 0x142552144: add cl, r14b
    rcx = t22;

    // 0x142552147: sub cl, bl
    rcx = t22;

    // 0x142552153: and rdx, r15
    rdx = t23;

    // 0x142552156: movzx eax, cl
    rax = t24;

    // 0x142552159: shl rax, 0x3c
    rax = t25;

    // 0x14255215d: or rdx, rax
    rdx = t26;

    // 0x14255216a: mov r13, qword ptr [rbp - 0x60]
    r13 = v2820;

    // 0x14255217e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3003;

    // 0x142552185: sub rcx, rdx
    rcx = t27;

    // 0x142552188: mov rdi, rdx
    rdi = v4453;

    // 0x14255218f: add rax, rcx
    rax = t28;

    // 0x142552192: mov r12, qword ptr [rbp - 0x68]
    r12 = v3202;

    // 0x142552196: imul rax, r12
    rax = v4504;

    // 0x1425521a7: add rdx, rcx
    rdx = t29;

    // 0x1425521aa: sub rdx, rax
    rdx = t30;

    // 0x1425521b7: add rsi, rdx
    rsi = t31;

    // 0x1425521c7: add rdx, rcx
    rdx = t32;

    // 0x1425521ca: sub rdx, rax
    rdx = t33;

    // 0x1425521cd: add rax, rdi
    rax = t34;

    // 0x1425521d0: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4545;

    // 0x1425521d5: add rax, rsi
    rax = t35;

    // 0x1425521d8: sub rdx, rsi
    rdx = t36;

    // 0x1425521e5: add rcx, rdx
    rcx = t37;

    // 0x1425521ed: add rcx, rax
    rcx = v4590;

    // 0x142552201: mov r9, qword ptr [rbp - 0x90]
    r9 = v3029;

    // 0x142552208: mov rsi, r9
    rsi = v4641;

    // 0x14255220b: xor rsi, rdx
    rsi = v4639;

    // 0x142552212: mov rcx, rsi
    rcx = v4652;

    // 0x142552219: mov rax, rsi
    rax = v4652;

    // 0x14255222d: mov r8, r9
    r8 = v4641;

    // 0x142552230: mov r10, r9
    r10 = v4641;

    // 0x142552233: xor r8, rdi
    r8 = v4681;

    // 0x14255223a: mov rcx, r8
    rcx = v4694;

    // 0x142552241: mov r9, r8
    r9 = v4694;

    // 0x142552263: mov rdi, r10
    rdi = v4685;

    // 0x142552266: xor rdi, rsi
    rdi = v4745;

    // 0x14255226d: mov rcx, rdi
    rcx = v4756;

    // 0x142552274: mov rdx, rdi
    rdx = v4756;

    // 0x142552292: mov rdi, r10
    rdi = v4685;

    // 0x142552295: xor rdi, rsi
    rdi = v4803;

    // 0x14255229c: mov rcx, rdi
    rcx = v4814;

    // 0x1425522a3: mov r8, rdi
    r8 = v4814;

    // 0x1425522fb: mov r8, r10
    r8 = v4685;

    // 0x1425522fe: xor r8, rdi
    r8 = v4923;

    // 0x142552305: mov rcx, r8
    rcx = v4934;

    // 0x14255230c: mov r9, r8
    r9 = v4934;

    // 0x142552316: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3126;

    // 0x14255231a: mov r11, qword ptr [rbp - 0x48]
    r11 = v3154;

    // 0x142552343: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2943;

    // 0x14255234f: mov rax, qword ptr [rbp - 0x40]
    rax = v3311;

    // 0x142552353: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3905;

    // 0x142552362: mov rax, qword ptr [rbp - 0x38]
    rax = v3484;

    // 0x142552366: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3922;

    // 0x142552378: mov r14, rax
    r14 = v5050;

    // 0x142552389: mov r10, qword ptr [rbp - 0x30]
    r10 = v2990;

    // 0x14255238d: mov r8, r10
    r8 = v5072;

    // 0x142552390: xor r8, rdi
    r8 = t38;

    // 0x142552393: imul r8, rdi
    r8 = t39;

    // 0x142552397: mov rcx, r8
    rcx = v5083;

    // 0x14255239a: shr rcx, 0x3c
    rcx = t40;

    // 0x14255239e: mov rsi, r8
    rsi = v5083;

    // 0x1425523a1: shr rsi, 0x20
    rsi = t41;

    // 0x1425523a5: shr rsi, cl
    rsi = t42;

    // 0x1425523b2: mov r11, r10
    r11 = v5072;

    // 0x1425523b5: xor r11, r9
    r11 = t43;

    // 0x1425523b8: imul r11, r9
    r11 = t44;

    // 0x1425523bc: mov rcx, r11
    rcx = v5123;

    // 0x1425523bf: shr rcx, 0x3c
    rcx = t45;

    // 0x1425523c3: mov rax, r11
    rax = v5123;

    // 0x1425523c6: shr rax, 0x20
    rax = t46;

    // 0x1425523ca: shr rax, cl
    rax = t47;

    // 0x1425523cd: xor rsi, r8
    rsi = t48;

    // 0x1425523d0: imul rsi, rdi
    rsi = t49;

    // 0x1425523d4: xor rax, r11
    rax = t50;

    // 0x1425523d7: imul rax, r9
    rax = t51;

    // 0x1425523db: xor rsi, rax
    rsi = t52;

    // 0x1425523e8: xor rdx, rsi
    rdx = t53;

    // 0x1425523fc: mov rdi, r10
    rdi = v5072;

    // 0x1425523ff: xor rdi, rsi
    rdi = t54;

    // 0x142552402: imul rdi, rsi
    rdi = t55;

    // 0x142552406: mov rcx, rdi
    rcx = v5212;

    // 0x142552409: shr rcx, 0x3c
    rcx = t56;

    // 0x14255240d: mov r8, rdi
    r8 = v5212;

    // 0x142552410: shr r8, 0x20
    r8 = t57;

    // 0x142552414: shr r8, cl
    r8 = t58;

    // 0x142552417: xor r8, rdi
    r8 = t59;

    // 0x14255241a: imul r8, rsi
    r8 = t60;

    // 0x14255241e: xor r8, rax
    r8 = t61;

    // 0x14255242b: xor rcx, r8
    rcx = t62;

    // 0x14255242e: mov r11, rcx
    r11 = v5261;

    // 0x142552442: mov rdi, r10
    rdi = v5072;

    // 0x142552445: xor rdi, rsi
    rdi = t63;

    // 0x142552448: imul rdi, rsi
    rdi = t64;

    // 0x14255244c: mov rcx, rdi
    rcx = v5292;

    // 0x14255244f: shr rcx, 0x3c
    rcx = t65;

    // 0x142552453: mov r9, rdi
    r9 = v5292;

    // 0x142552456: shr r9, 0x20
    r9 = t66;

    // 0x14255245a: shr r9, cl
    r9 = t67;

    // 0x14255245d: xor r9, rdi
    r9 = t68;

    // 0x142552460: imul r9, rsi
    r9 = t69;

    // 0x142552464: xor r9, rax
    r9 = t70;

    // 0x142552471: xor rcx, r9
    rcx = t71;

    // 0x142552474: mov r9, rcx
    r9 = v5341;

    // 0x142552482: mov rcx, r13
    rcx = v4462;

    // 0x142552491: mov r14, r13
    r14 = v4462;

    // 0x1425524a5: sub rsi, rbx
    rsi = v5402;

    // 0x1425524a8: imul rsi, rdi
    rsi = v5404;

    // 0x1425524ac: mov rcx, r11
    rcx = v5268;

    // 0x1425524af: or rcx, rdx
    rcx = t72;

    // 0x1425524b2: or rcx, r9
    rcx = t73;

    // 0x1425524ba: sete cl
    rcx = t74;

    // 0x1425524bd: and ecx, r12d
    rcx = t75;

    // 0x1425524c0: mov r8, rcx
    r8 = v5437;

    // 0x1425524d1: xor r10, rdi
    r10 = t76;

    // 0x1425524d4: imul r10, rdi
    r10 = t77;

    // 0x1425524d8: mov rcx, r10
    rcx = v5466;

    // 0x1425524db: shr rcx, 0x3c
    rcx = t78;

    // 0x1425524df: mov r11, r10
    r11 = v5466;

    // 0x1425524e2: shr r11, 0x20
    r11 = t79;

    // 0x1425524e6: shr r11, cl
    r11 = t80;

    // 0x1425524e9: xor r11, r10
    r11 = t81;

    // 0x1425524ec: imul r11, rdi
    r11 = t82;

    // 0x1425524f0: xor r11, rax
    r11 = t83;

    // 0x1425524f3: add rsi, rbx
    rsi = v5412;

    // 0x1425524f6: sub r11, rsi
    r11 = t84;

    // 0x142552503: add r10, r11
    r10 = t85;

    // 0x142552506: imul r10, r8
    r10 = t86;

    // 0x14255250a: add r10, rsi
    r10 = t87;

    // 0x142552517: mov r9, r15
    r9 = v5044;

    // 0x14255251a: xor r9, rdi
    r9 = v5551;

    // 0x142552521: mov rcx, r9
    rcx = v5562;

    // 0x142552528: mov rsi, r9
    rsi = v5562;

    // 0x14255253c: mov rbx, r15
    rbx = v5044;

    // 0x14255253f: xor rbx, r11
    rbx = v5591;

    // 0x142552546: mov rcx, rbx
    rcx = v5602;

    // 0x14255254d: mov rax, rbx
    rax = v5602;

    // 0x14255257f: mov r9, r15
    r9 = v5044;

    // 0x142552582: xor r9, rsi
    r9 = v5669;

    // 0x142552589: mov rcx, r9
    rcx = v5680;

    // 0x142552590: mov r11, r9
    r11 = v5680;

    // 0x1425525b4: mov r12, r13
    r12 = v4462;

    // 0x1425525b7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2912;

    // 0x1425525c7: sub r9, r10
    r9 = t88;

    // 0x1425525d1: imul r9, rcx
    r9 = v5751;

    // 0x1425525f4: mov rbx, r15
    rbx = v5044;

    // 0x1425525f7: xor rbx, r11
    rbx = v5796;

    // 0x1425525fe: mov rcx, rbx
    rcx = v5818;

    // 0x142552605: mov r14, rbx
    r14 = v5818;

    // 0x14255260c: shr r14, cl
    r14 = v5833;

    // 0x14255264c: xor r15, rdi
    r15 = v5916;

    // 0x142552653: mov rcx, r15
    rcx = v5925;

    // 0x14255265a: mov r11, r15
    r11 = v5925;

    // 0x14255266e: sub r11, r10
    r11 = t89;

    // 0x142552671: sub r11, r9
    r11 = t90;

    // 0x14255267e: mov r8, qword ptr [rbp - 0x108]
    r8 = v2964;

    // 0x142552685: mov r14, r8
    r14 = v5990;

    // 0x14255268f: mov rcx, r14
    rcx = v6001;

    // 0x142552696: mov rax, r14
    rax = v6001;

    // 0x1425526aa: add r13, r11
    r13 = t91;

    // 0x1425526be: mov r14, r8
    r14 = v5990;

    // 0x1425526c8: mov rcx, r14
    rcx = v6062;

    // 0x1425526cf: mov rdi, r14
    rdi = v6062;

    // 0x1425526ed: mov r14, r8
    r14 = v5990;

    // 0x1425526f7: mov rcx, r14
    rcx = v6120;

    // 0x1425526fe: mov r15, r14
    r15 = v6120;

    // 0x142552739: mov r14, r8
    r14 = v5990;

    // 0x142552743: mov rcx, r14
    rcx = v6203;

    // 0x14255274a: mov r15, r14
    r15 = v6203;

    // 0x14255276f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2878;

    // 0x142552779: mov rbx, r12
    rbx = v5738;

    // 0x14255277c: lea r11, [r9 + r13]
    r11 = v5772;

    // 0x142552780: add r11, r10
    r11 = t92;

    // 0x14255278d: sub r14, r11
    r14 = t93;

    // 0x1425527af: mov r15, r8
    r15 = v5990;

    // 0x1425527b9: mov rcx, r15
    rcx = v6340;

    // 0x1425527c0: mov r12, r15
    r12 = v6340;

    // 0x1425527d6: sub r12, r10
    r12 = t94;

    // 0x1425527d9: sub r12, r9
    r12 = t95;

    // 0x1425527dc: sub r12, r13
    r12 = v6402;

    // 0x1425527df: sub r12, r14
    r12 = v6410;

    // 0x1425527ec: add rax, r12
    rax = t96;

    // 0x1425527ef: add r11, qword ptr [rbp - 0xb8]
    r11 = t97;

    // 0x1425527f6: add r11, r14
    r11 = v6436;

    // 0x142552803: add rcx, r11
    rcx = t98;

    // 0x14255280a: mov r9, rsi
    r9 = v6369;

    // 0x142552811: add rcx, rax
    rcx = v6454;

    // 0x142552818: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2805;

    // 0x14255281c: mov r10, qword ptr [rbp - 0x30]
    r10 = v2990;

    // 0x142552820: sub rdi, r10
    rdi = t99;

    // 0x142552823: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5050;

    // 0x142552833: mov r13, qword ptr [rbp - 0xf0]
    r13 = v5027;

    // 0x14255283a: mov rdx, r13
    rdx = v6533;

    // 0x142552840: add r10, rsi
    r10 = v6500;

    // 0x142552843: sub rdx, r10
    rdx = t100;

    // 0x142552846: mov r11, qword ptr [rbp - 0x38]
    r11 = v5384;

    // 0x14255284a: imul rdx, r11
    rdx = v6552;

    // 0x14255284e: add rsi, rdx
    rsi = v6562;

    // 0x142552859: mov rax, r13
    rax = v6533;

    // 0x14255285f: sub rdi, rsi
    rdi = t101;

    // 0x142552868: mov r14, r13
    r14 = v6533;

    // 0x142552870: sub rax, r10
    rax = t100;

    // 0x142552873: sub r14, r10
    r14 = t100;

    // 0x142552876: lea rcx, [r10 + rdx]
    rcx = t102;

    // 0x14255287a: sub rax, rdx
    rax = t103;

    // 0x14255287d: sub r14, rdx
    r14 = t104;

    // 0x142552880: mov rdx, rdi
    rdx = v6600;

    // 0x142552883: imul rdx, qword ptr [rbp - 0x10]
    rdx = t105;

    // 0x142552888: add rcx, rdx
    rcx = t106;

    // 0x14255288b: sub rax, rdx
    rax = t107;

    // 0x14255288e: sub r14, rdx
    r14 = t108;

    // 0x142552891: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5898;

    // 0x142552895: mov rdx, rdi
    rdx = v6698;

    // 0x142552898: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5759;

    // 0x14255289c: or rdx, rsi
    rdx = v6702;

    // 0x1425528a3: imul rax, rdx
    rax = v6682;

    // 0x1425528a7: add rcx, rax
    rcx = t109;

    // 0x1425528aa: sub r14, rax
    r14 = t110;

    // 0x1425528ad: or r9, qword ptr [rbp - 0x20]
    r9 = v6296;

    // 0x1425528b5: add r14, rcx
    r14 = v6726;

    // 0x1425528bc: mov rax, qword ptr [rbp - 0xd8]
    rax = v5341;

    // 0x1425528c3: or rax, qword ptr [rbp - 0xe0]
    rax = t111;

    // 0x1425528ca: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2880;

    // 0x1425528d1: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3033;

    // 0x1425528d8: sub rdx, rcx
    rdx = t112;

    // 0x1425528db: or rax, qword ptr [rbp - 0xe8]
    rax = t113;

    // 0x1425528e2: setne al
    rax = t114;

    // 0x1425528e5: or al, byte ptr [rbp - 1]
    rax = t114;

    // 0x1425528e8: movzx eax, al
    rax = t115;

    // 0x1425528eb: and eax, r11d
    rax = t116;

    // 0x1425528ee: mov r10, r9
    r10 = v6742;

    // 0x1425528f8: or r10, rsi
    r10 = v6702;

    // 0x1425528fb: or r10, rax
    r10 = t117;

    // 0x1425528fe: or r10, rdi
    r10 = v6841;

    // 0x142552905: mov rax, rdx
    rax = v6785;

    // 0x142552908: imul rax, r10
    rax = t118;

    // 0x14255290c: add rax, rcx
    rax = t119;

    // 0x142552916: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5010;

    // 0x14255291a: mov rcx, rsi
    rcx = v6891;

    // 0x142552934: mov rax, rsi
    rax = v6891;

    // 0x142552945: or rax, rdx
    rax = v6906;

    // 0x142552958: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5874;

    // 0x142552971: or rcx, r9
    rcx = v6742;

    // 0x142552978: add rcx, rax
    rcx = v6945;

    // 0x142552985: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2977;

    // 0x14255298c: or eax, edi
    rax = t120;

    // 0x14255298e: lea r8d, [rdi + r13]
    r8 = t121;

    // 0x142552992: mov ecx, r8d
    rcx = t121;

    // 0x1425529a2: and ecx, ebx
    rcx = t122;

    // 0x1425529a7: mov r9, r13
    r9 = v6533;

    // 0x1425529b3: mov r15, rdi
    r15 = v7030;

    // 0x1425529b6: shr r15, 0x1a
    r15 = t123;

    // 0x1425529ba: lea r14d, [r9 + r15]
    r14 = t124;

    // 0x1425529be: or r9d, r15d
    r9 = t125;

    // 0x1425529c6: seta r12b
    r12 = t126;

    // 0x1425529d0: seta r11b
    r11 = t127;

    // 0x1425529d4: add r14d, r12d
    r14 = t128;

    // 0x1425529d7: mov ecx, r14d
    rcx = t128;

    // 0x1425529da: and ecx, ebx
    rcx = t129;

    // 0x1425529dc: sub r14d, r9d
    r14 = t130;

    // 0x1425529df: sub r14d, r11d
    r14 = t131;

    // 0x1425529e2: and ebx, r14d
    rbx = t132;

    // 0x1425529e5: shl r14, 0x1a
    r14 = t133;

    // 0x1425529e9: or r8, r14
    r8 = v7196;

    // 0x1425529ec: shr rdi, 0x34
    rdi = t134;

    // 0x1425529f0: mov r14, r13
    r14 = v6533;

    // 0x1425529fa: or esi, edi
    rsi = t135;

    // 0x142552a00: seta al
    rax = t136;

    // 0x142552a03: add r15d, r12d
    r15 = t137;

    // 0x142552a0f: sete dl
    rdx = t138;

    // 0x142552a12: and edx, r12d
    rdx = t139;

    // 0x142552a15: or edx, eax
    rdx = t140;

    // 0x142552a1b: seta al
    rax = t141;

    // 0x142552a28: mov r10, qword ptr [rbp - 0x118]
    r10 = v3677;

    // 0x142552a2f: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4620;

    // 0x142552a3a: add r9d, r11d
    r9 = t142;

    // 0x142552a3d: neg r9d
    r9 = t143;

    // 0x142552a49: sete cl
    rcx = t144;

    // 0x142552a4c: and ecx, r11d
    rcx = t145;

    // 0x142552a4f: or ecx, eax
    rcx = t146;

    // 0x142552a51: add ecx, esi
    rcx = t147;

    // 0x142552a53: add r14d, edi
    r14 = t148;

    // 0x142552a56: add r14d, edx
    r14 = t149;

    // 0x142552a59: sub r14d, ecx
    r14 = t150;

    // 0x142552a66: and rax, r8
    rax = t151;

    // 0x142552a69: shl r14, 0x34
    r14 = t152;

    // 0x142552a6d: or rax, r14
    rax = t153;

    // 0x142552a70: mov cl, byte ptr [rbp - 0x58]
    rcx = t154;

    // 0x142552a73: or cl, byte ptr [rbp - 1]
    rcx = t154;

    // 0x142552a7c: or rcx, qword ptr [rbp - 0x10]
    rcx = v5437;

    // 0x142552a80: mov r12, qword ptr [rbp - 0x138]
    r12 = v3016;

    // 0x142552a87: sub r12, rax
    r12 = t155;

    // 0x142552a8a: imul r12, rcx
    r12 = t156;

    // 0x142552a8e: add r12, rax
    r12 = t157;

    // 0x142552a91: mov rax, r13
    rax = v6533;

    // 0x142552a94: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3031;

    // 0x142552a9b: or rax, rdi
    rax = v7486;

    // 0x142552a9e: lea r8, [rdi + r13]
    r8 = v7486;

    // 0x142552aa2: mov rcx, r8
    rcx = v7495;

    // 0x142552aa8: mov rax, rdi
    rax = v7486;

    // 0x142552ab5: and rax, r9
    rax = t158;

    // 0x142552ab8: and rcx, r9
    rcx = t159;

    // 0x142552abb: mov rdx, r13
    rdx = v6533;

    // 0x142552ac2: shr rdi, 0x24
    rdi = t160;

    // 0x142552ac8: or esi, edi
    rsi = t161;

    // 0x142552acd: adc edx, edi
    rdx = t162;

    // 0x142552ad5: sbb edx, esi
    rdx = t163;

    // 0x142552ad7: shl rdx, 0x24
    rdx = t164;

    // 0x142552adb: sub r8, r12
    r8 = t165;

    // 0x142552ade: add r8, rdx
    r8 = t166;

    // 0x142552ae4: mov r10, qword ptr [rbp - 0x98]
    r10 = v3046;

    // 0x142552aeb: or eax, r10d
    rax = t167;

    // 0x142552aee: lea r9d, [r10 + r13]
    r9 = t168;

    // 0x142552af2: mov ecx, r9d
    rcx = t168;

    // 0x142552af8: imul r8, qword ptr [rbp - 0x30]
    r8 = v7607;

    // 0x142552b09: and ecx, r15d
    rcx = t169;

    // 0x142552b0f: mov r14, r13
    r14 = v6533;

    // 0x142552b1c: mov rax, qword ptr [rbp - 0x70]
    rax = v4195;

    // 0x142552b20: lea esi, [r14 + rax]
    rsi = t170;

    // 0x142552b24: or r14d, eax
    r14 = t171;

    // 0x142552b2b: seta bl
    rbx = t172;

    // 0x142552b34: seta r11b
    r11 = t173;

    // 0x142552b38: add esi, ebx
    rsi = t174;

    // 0x142552b3a: mov edx, esi
    rdx = t174;

    // 0x142552b3c: and edx, r15d
    rdx = t175;

    // 0x142552b3f: sub esi, r14d
    rsi = t176;

    // 0x142552b42: sub esi, r11d
    rsi = t177;

    // 0x142552b45: and r15d, esi
    r15 = t178;

    // 0x142552b48: shl rsi, 0x1d
    rsi = t179;

    // 0x142552b4c: or r9, rsi
    r9 = v7780;

    // 0x142552b53: shr r10, 0x3a
    r10 = t180;

    // 0x142552b5a: or cl, r10b
    rcx = t181;

    // 0x142552b5f: seta dil
    rdi = t182;

    // 0x142552b63: add eax, ebx
    rax = t183;

    // 0x142552b6a: sete sil
    rsi = t184;

    // 0x142552b6e: and bl, sil
    rbx = t185;

    // 0x142552b71: or bl, dil
    rbx = t186;

    // 0x142552b77: mov r15, qword ptr [rbp - 0x130]
    r15 = v2673;

    // 0x142552b7e: mov rax, qword ptr [rbp - 0x28]
    rax = v6479;

    // 0x142552b85: mov rax, qword ptr [rbp - 0x60]
    rax = v6753;

    // 0x142552b8d: mov rax, qword ptr [rbp - 0xa0]
    rax = v6872;

    // 0x142552b98: mov rax, qword ptr [rbp - 0x88]
    rax = v7009;

    // 0x142552ba3: seta al
    rax = t187;

    // 0x142552ba6: add r14d, r11d
    r14 = t188;

    // 0x142552ba9: neg r14d
    r14 = t189;

    // 0x142552bb3: sete dl
    rdx = t190;

    // 0x142552bb6: add r13b, r10b
    r13 = t181;

    // 0x142552bb9: add r13b, bl
    r13 = t191;

    // 0x142552bbc: and r11b, dl
    r11 = t192;

    // 0x142552bbf: or r11b, al
    r11 = t193;

    // 0x142552bc2: add r11b, cl
    r11 = t194;

    // 0x142552bc5: sub r13b, r11b
    r13 = t195;

    // 0x142552bd2: and rax, r9
    rax = t196;

    // 0x142552bd5: movzx ecx, r13b
    rcx = t197;

    // 0x142552bd9: shl rcx, 0x3a
    rcx = t198;

    // 0x142552bdd: sub rax, r12
    rax = t199;

    // 0x142552be0: add rax, rcx
    rax = t200;

    // 0x142552be3: sub rax, r8
    rax = t201;

    // 0x142552be6: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6742;

    // 0x142552bf1: add rax, r12
    rax = v7476;

    // 0x142552bf4: add rax, r8
    rax = t202;

    // 0x142552c08: mov r8, qword ptr [rbp - 0x18]
    r8 = v5050;

    // 0x142552c1a: add rax, rsi
    rax = v8081;

    // 0x142552c1d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5384;

    // 0x142552c21: imul rax, rcx
    rax = v8083;

    // 0x142552c25: or rcx, r8
    rcx = v8091;

    // 0x142552c28: mov r10, qword ptr [rbp - 0x10]
    r10 = v5437;

    // 0x142552c2c: or rcx, r10
    rcx = t203;

    // 0x142552c2f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3029;

    // 0x142552c36: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4453;

    // 0x142552c3a: sub rdi, rdx
    rdi = t204;

    // 0x142552c3d: imul rcx, rdi
    rcx = t205;

    // 0x142552c41: mov r9, qword ptr [rbp - 0x50]
    r9 = v5010;

    // 0x142552c45: sub r9, rdx
    r9 = t204;

    // 0x142552c48: sub r9, rcx
    r9 = t206;

    // 0x142552c4b: imul r9, qword ptr [rbp - 0x30]
    r9 = v8139;

    // 0x142552c50: add rdx, rcx
    rdx = t207;

    // 0x142552c53: sub rdi, rcx
    rdi = t208;

    // 0x142552c56: add rdx, r9
    rdx = t209;

    // 0x142552c59: sub rdi, r9
    rdi = t210;

    // 0x142552c60: add rdi, rdx
    rdi = v8167;

    // 0x142552c6a: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3059;

    // 0x142552c71: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5044;

    // 0x142552c78: sub rdx, rcx
    rdx = t211;

    // 0x142552c7b: imul rdx, qword ptr [rbp - 0x78]
    rdx = t212;

    // 0x142552c80: add rdx, rcx
    rdx = t213;

    // 0x142552cc7: imul rdx, r10
    rdx = t214;

    // 0x142552ccb: sub rsi, rdx
    rsi = t215;

    // 0x142552cd8: add rdi, rsi
    rdi = t216;

    // 0x142552cdb: imul rdi, qword ptr [rbp - 0x40]
    rdi = v8308;

    // 0x142552ce0: sub rsi, rdi
    rsi = t217;

    // 0x142552ced: add r8, rsi
    r8 = t218;

    // 0x142552cf5: sub rsi, r8
    rsi = v8320;

    // 0x142552d02: add r9, rsi
    r9 = t219;

    // 0x142552d0a: sub rsi, r9
    rsi = v8342;

    // 0x142552d17: add r10, rsi
    r10 = t220;

    // 0x142552d1f: add rcx, qword ptr [rbp - 0xb0]
    rcx = v3003;

    // 0x142552d29: add rcx, rdx
    rcx = t221;

    // 0x142552d2c: add rcx, rdi
    rcx = t222;

    // 0x142552d2f: add rcx, r8
    rcx = v8410;

    // 0x142552d32: add rcx, r9
    rcx = v8418;

    // 0x142552d35: add rcx, r10
    rcx = v8426;

    // 0x142552d42: add rax, rcx
    rax = t223;

    // 0x142552d45: add rax, qword ptr [rbp - 0x28]
    rax = t224;

    // 0x142552d49: mov r12, r15
    r12 = v7867;

    // 0x142552d53: pop rbp
    rbp = v2057;

    // 0x140428f4a: mov rsp, r12
    rsp = v8460;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7882;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7895;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7908;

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
    r9 = v8054;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8187;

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
    rdx = v8222;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8494;

    // 0x14014ff7b: mov rax, rcx
    rax = v8488;

    // 0x14014ff88: mov r10, rsi
    r10 = v8622;

    // 0x14014ff8b: imul r10, r8
    r10 = t225;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8630;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t226;

    // 0x14014ff96: mov rcx, r10
    rcx = v8630;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t227;

    // 0x14014ff9d: shr rbx, cl
    rbx = t228;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8544;

    // 0x14014ffa3: xor rbx, r10
    rbx = t229;

    // 0x14014ffa6: imul rbx, r8
    rbx = t230;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t231;

    // 0x14014ffad: shl rax, 0x30
    rax = t232;

    // 0x14014ffb1: or rax, r9
    rax = t233;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t234;

    // 0x14014ffc9: neg rcx
    rcx = t235;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t236;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t237;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t238;

    // 0x14014fff8: imul rdx, rbx
    rdx = t239;

    // 0x140150003: sub r9, rdx
    r9 = t240;

    // 0x140150006: mov rdx, rax
    rdx = v8686;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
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
    *(uint8_t*)0x7fff001fee77 = t248;
    *(uint8_t*)0x7fff001fee76 = t249;
    *(uint8_t*)0x7fff001fee75 = t250;
    *(uint8_t*)0x7fff001fee74 = t251;
    *(uint8_t*)0x7fff001fee73 = t252;
    *(uint8_t*)0x7fff001fee72 = t253;
    *(uint8_t*)0x7fff001fee71 = t254;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t255;
    *(uint8_t*)0x7fff001fee96 = t256;
    *(uint8_t*)0x7fff001fee95 = t257;
    *(uint8_t*)0x7fff001fee94 = t258;
    *(uint8_t*)0x7fff001fee93 = t259;
    *(uint8_t*)0x7fff001fee92 = t260;
    *(uint8_t*)0x7fff001fee91 = t261;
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
    *(uint8_t*)0x7fff001feecf = t262;
    *(uint8_t*)0x7fff001feece = t263;
    *(uint8_t*)0x7fff001feecd = t264;
    *(uint8_t*)0x7fff001feecc = t265;
    *(uint8_t*)0x7fff001feecb = t266;
    *(uint8_t*)0x7fff001feeca = t267;
    *(uint8_t*)0x7fff001feec9 = t268;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t269;
    *(uint8_t*)0x7fff001fee26 = t270;
    *(uint8_t*)0x7fff001fee25 = t271;
    *(uint8_t*)0x7fff001fee24 = t272;
    *(uint8_t*)0x7fff001fee23 = t273;
    *(uint8_t*)0x7fff001fee22 = t274;
    *(uint8_t*)0x7fff001fee21 = t275;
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
    *(uint8_t*)0x7fff001fef2f = t276;
    *(uint8_t*)0x7fff001fef2e = t277;
    *(uint8_t*)0x7fff001fef2d = t278;
    *(uint8_t*)0x7fff001fef2c = t279;
    *(uint8_t*)0x7fff001fef2b = t280;
    *(uint8_t*)0x7fff001fef2a = t281;
    *(uint8_t*)0x7fff001fef29 = t282;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t283;
    *(uint8_t*)0x7fff001fef3e = t284;
    *(uint8_t*)0x7fff001fef3d = t285;
    *(uint8_t*)0x7fff001fef3c = t286;
    *(uint8_t*)0x7fff001fef3b = t287;
    *(uint8_t*)0x7fff001fef3a = t288;
    *(uint8_t*)0x7fff001fef39 = t289;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t290;
    *(uint8_t*)0x7fff001fef46 = t291;
    *(uint8_t*)0x7fff001fef45 = t292;
    *(uint8_t*)0x7fff001fef44 = t293;
    *(uint8_t*)0x7fff001fef43 = t294;
    *(uint8_t*)0x7fff001fef42 = t295;
    *(uint8_t*)0x7fff001fef41 = t296;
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
    *(uint8_t*)0x7fff001fef67 = t297;
    *(uint8_t*)0x7fff001fef66 = t298;
    *(uint8_t*)0x7fff001fef65 = t299;
    *(uint8_t*)0x7fff001fef64 = t300;
    *(uint8_t*)0x7fff001fef63 = t301;
    *(uint8_t*)0x7fff001fef62 = t302;
    *(uint8_t*)0x7fff001fef61 = t303;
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
    *(uint8_t*)0x7fff001fef97 = t304;
    *(uint8_t*)0x7fff001fef96 = t305;
    *(uint8_t*)0x7fff001fef95 = t306;
    *(uint8_t*)0x7fff001fef94 = t307;
    *(uint8_t*)0x7fff001fef93 = t308;
    *(uint8_t*)0x7fff001fef92 = t309;
    *(uint8_t*)0x7fff001fef91 = t310;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t311;
    *(uint8_t*)0x7fff001fef9e = t312;
    *(uint8_t*)0x7fff001fef9d = t313;
    *(uint8_t*)0x7fff001fef9c = t314;
    *(uint8_t*)0x7fff001fef9b = t315;
    *(uint8_t*)0x7fff001fef9a = t316;
    *(uint8_t*)0x7fff001fef99 = t317;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t318;
    *(uint8_t*)0x7fff001fefb6 = t319;
    *(uint8_t*)0x7fff001fefb5 = t320;
    *(uint8_t*)0x7fff001fefb4 = t321;
    *(uint8_t*)0x7fff001fefb3 = t322;
    *(uint8_t*)0x7fff001fefb2 = t323;
    *(uint8_t*)0x7fff001fefb1 = t324;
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

    // 0x1403c590a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b9e33b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b9e34c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142551c60: push rbp
    *(uint8_t*)0x7fff001fee37 = t297;
    *(uint8_t*)0x7fff001fee36 = t298;
    *(uint8_t*)0x7fff001fee35 = t299;
    *(uint8_t*)0x7fff001fee34 = t300;
    *(uint8_t*)0x7fff001fee33 = t301;
    *(uint8_t*)0x7fff001fee32 = t302;
    *(uint8_t*)0x7fff001fee31 = t303;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142551c6f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xf1;
    *(uint8_t*)0x7fff001fed7e = 0xf0;
    *(uint8_t*)0x7fff001fed7d = 0xd4;
    *(uint8_t*)0x7fff001fed7c = 0xd1;
    *(uint8_t*)0x7fff001fed7b = 0xd5;
    *(uint8_t*)0x7fff001fed7a = 0xcb;
    *(uint8_t*)0x7fff001fed79 = 0x2;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x142551c7b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t325;
    *(uint8_t*)0x7fff001fedbe = t326;
    *(uint8_t*)0x7fff001fedbd = t327;
    *(uint8_t*)0x7fff001fedbc = t328;
    *(uint8_t*)0x7fff001fedbb = t329;
    *(uint8_t*)0x7fff001fedba = t330;
    *(uint8_t*)0x7fff001fedb9 = t331;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x142551cc5: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe7cb65cedf93ca04;

    // 0x142551cd0: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t332;
    *(uint8_t*)0x7fff001fed16 = t333;
    *(uint8_t*)0x7fff001fed15 = t334;
    *(uint8_t*)0x7fff001fed14 = t335;
    *(uint8_t*)0x7fff001fed13 = t336;
    *(uint8_t*)0x7fff001fed12 = t337;
    *(uint8_t*)0x7fff001fed11 = t338;
    *(uint64_t*)0x7fff001fed10 = v2880;

    // 0x142551ce3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x12e77c0a821c86da;

    // 0x142551cf7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x12e77c0a821c86d9;

    // 0x142551d12: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x7b;
    *(uint8_t*)0x7fff001fedde = 0x64;
    *(uint8_t*)0x7fff001feddd = 0x4e;
    *(uint8_t*)0x7fff001feddc = 0xf6;
    *(uint8_t*)0x7fff001feddb = 0x9a;
    *(uint8_t*)0x7fff001fedda = 0xcc;
    *(uint8_t*)0x7fff001fedd9 = 0xa7;
    *(uint64_t*)0x7fff001fedd8 = v2943;

    // 0x142551d1b: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v2964;

    // 0x142551d27: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t339;
    *(uint8_t*)0x7fff001fed0e = t340;
    *(uint8_t*)0x7fff001fed0d = t341;
    *(uint8_t*)0x7fff001fed0c = t342;
    *(uint8_t*)0x7fff001fed0b = t343;
    *(uint8_t*)0x7fff001fed0a = t344;
    *(uint8_t*)0x7fff001fed09 = t345;
    *(uint64_t*)0x7fff001fed08 = v2977;

    // 0x142551d36: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t346;
    *(uint8_t*)0x7fff001fee06 = t347;
    *(uint8_t*)0x7fff001fee05 = t348;
    *(uint8_t*)0x7fff001fee04 = t349;
    *(uint8_t*)0x7fff001fee03 = t350;
    *(uint8_t*)0x7fff001fee02 = t351;
    *(uint8_t*)0x7fff001fee01 = t352;
    *(uint64_t*)0x7fff001fee00 = v2990;

    // 0x142551d42: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3003;

    // 0x142551d51: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t353;
    *(uint8_t*)0x7fff001fecfe = t354;
    *(uint8_t*)0x7fff001fecfd = t355;
    *(uint8_t*)0x7fff001fecfc = t356;
    *(uint8_t*)0x7fff001fecfb = t357;
    *(uint8_t*)0x7fff001fecfa = t358;
    *(uint8_t*)0x7fff001fecf9 = t359;
    *(uint64_t*)0x7fff001fecf8 = v3016;

    // 0x142551d70: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t360;
    *(uint8_t*)0x7fff001fed96 = t361;
    *(uint8_t*)0x7fff001fed95 = t362;
    *(uint8_t*)0x7fff001fed94 = t363;
    *(uint8_t*)0x7fff001fed93 = t364;
    *(uint8_t*)0x7fff001fed92 = t365;
    *(uint8_t*)0x7fff001fed91 = t366;
    *(uint64_t*)0x7fff001fed90 = v3033;

    // 0x142551d7f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t367;
    *(uint8_t*)0x7fff001fed9e = t368;
    *(uint8_t*)0x7fff001fed9d = t369;
    *(uint8_t*)0x7fff001fed9c = t370;
    *(uint8_t*)0x7fff001fed9b = t371;
    *(uint8_t*)0x7fff001fed9a = t372;
    *(uint8_t*)0x7fff001fed99 = t373;
    *(uint64_t*)0x7fff001fed98 = v3046;

    // 0x142551d8e: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t374;
    *(uint8_t*)0x7fff001fecf6 = t375;
    *(uint8_t*)0x7fff001fecf5 = t376;
    *(uint8_t*)0x7fff001fecf4 = t377;
    *(uint8_t*)0x7fff001fecf3 = t378;
    *(uint8_t*)0x7fff001fecf2 = t379;
    *(uint8_t*)0x7fff001fecf1 = t380;
    *(uint64_t*)0x7fff001fecf0 = v3059;

    // 0x142551dbe: cmp rsi, rax
    *(bytes<0>*)<sym> = v3089;

    // 0x142551dcb: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3126;

    // 0x142551dd9: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3154;

    // 0x142551de7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6a4ea3d7112704ab;

    // 0x142551dea: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142551dfa: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6a4ea3d7112704ac;

    // 0x142551e68: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3311;

    // 0x142551e7c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3340;

    // 0x142551ea1: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3202;

    // 0x142551edb: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2912;

    // 0x142551ee6: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3484;

    // 0x142551efa: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3513;

    // 0x142551f18: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x142551f81: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x63;
    *(uint8_t*)0x7fff001fed1e = 0xca;
    *(uint8_t*)0x7fff001fed1d = 0xf5;
    *(uint8_t*)0x7fff001fed1c = 0x61;
    *(uint8_t*)0x7fff001fed1b = 0xc5;
    *(uint8_t*)0x7fff001fed1a = 0x72;
    *(uint8_t*)0x7fff001fed19 = 0xe5;
    *(uint64_t*)0x7fff001fed18 = v3677;

    // 0x142551f90: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t381;
    *(uint8_t*)0x7fff001fed8e = t382;
    *(uint8_t*)0x7fff001fed8d = t383;
    *(uint8_t*)0x7fff001fed8c = t384;
    *(uint8_t*)0x7fff001fed8b = t385;
    *(uint8_t*)0x7fff001fed8a = t386;
    *(uint8_t*)0x7fff001fed89 = t387;
    *(uint64_t*)0x7fff001fed88 = v3031;

    // 0x142551f9d: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3029;

    // 0x142551fc2: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3772;

    // 0x142551fe8: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x142552009: lea r15d, [rax + rsi]
    *(bytes<0>*)<sym> = t388;

    // 0x142552017: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2878;

    // 0x142552023: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3905;

    // 0x14255202f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3922;

    // 0x142552038: mov ebx, esi
    *(bytes<0>*)<sym> = t388;

    // 0x14255203a: and ebx, eax
    *(bytes<0>*)<sym> = t389;

    // 0x14255203c: and ecx, eax
    *(bytes<0>*)<sym> = t390;

    // 0x14255203e: and r15d, eax
    *(bytes<0>*)<sym> = t390;

    // 0x142552045: mov r14d, esi
    *(bytes<0>*)<sym> = t391;

    // 0x142552048: and r14d, eax
    *(bytes<0>*)<sym> = t392;

    // 0x14255204b: mov dword ptr [rbp - 0x80], r14d
    *(uint8_t*)0x7fff001fedb3 = t393;
    *(uint8_t*)0x7fff001fedb2 = t394;
    *(uint8_t*)0x7fff001fedb1 = t395;
    *(uint32_t*)0x7fff001fedb0 = v3976;

    // 0x142552052: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142552058: add esi, r14d
    *(bytes<0>*)<sym> = t391;

    // 0x14255205d: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142552097: cmp qword ptr [rbp - 0x70], r12
    *(bytes<0>*)<sym> = v3772;

    // 0x1425520a9: cmp rdx, r12
    *(bytes<0>*)<sym> = v3855;

    // 0x1425520d2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t396;
    *(uint8_t*)0x7fff001fedc6 = t397;
    *(uint8_t*)0x7fff001fedc5 = t398;
    *(uint8_t*)0x7fff001fedc4 = t399;
    *(uint8_t*)0x7fff001fedc3 = t400;
    *(uint8_t*)0x7fff001fedc2 = t401;
    *(uint8_t*)0x7fff001fedc1 = t402;
    *(uint64_t*)0x7fff001fedc0 = v4195;

    // 0x142552101: and eax, r10d
    *(bytes<0>*)<sym> = t403;

    // 0x142552107: and esi, r10d
    *(bytes<0>*)<sym> = t403;

    // 0x142552111: cmp dword ptr [rbp - 0x80], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255211b: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255212c: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142552131: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142552156: movzx eax, cl
    *(bytes<0>*)<sym> = t404;
    *(bytes<0>*)<sym> = t405;

    // 0x14255218b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t406;
    *(uint8_t*)0x7fff001fedb6 = t407;
    *(uint8_t*)0x7fff001fedb5 = t408;
    *(uint8_t*)0x7fff001fedb4 = t409;
    *(uint8_t*)0x7fff001fedb3 = t410;
    *(uint8_t*)0x7fff001fedb2 = t411;
    *(uint8_t*)0x7fff001fedb1 = t412;
    *(uint64_t*)0x7fff001fedb0 = v4453;

    // 0x1425521f0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t413;
    *(uint8_t*)0x7fff001fed36 = t414;
    *(uint8_t*)0x7fff001fed35 = t415;
    *(uint8_t*)0x7fff001fed34 = t416;
    *(uint8_t*)0x7fff001fed33 = t417;
    *(uint8_t*)0x7fff001fed32 = t418;
    *(uint8_t*)0x7fff001fed31 = t419;
    *(uint64_t*)0x7fff001fed30 = v4620;

    // 0x1425522d4: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xbc;
    *(uint8_t*)0x7fff001fed26 = 0xc7;
    *(uint8_t*)0x7fff001fed25 = 0xed;
    *(uint8_t*)0x7fff001fed24 = 0x8d;
    *(uint8_t*)0x7fff001fed23 = 0xa0;
    *(uint8_t*)0x7fff001fed22 = 0xa3;
    *(uint8_t*)0x7fff001fed21 = 0x67;
    *(uint64_t*)0x7fff001fed20 = v4879;

    // 0x14255231e: mov qword ptr [r11 + rcx], r10
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v4685;

    // 0x142552336: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6a308ef8a0deb468;

    // 0x14255234b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5010;

    // 0x14255235b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5027;

    // 0x14255237b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5050;

    // 0x1425523eb: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t420;
    *(uint8_t*)0x7fff001fed56 = t421;
    *(uint8_t*)0x7fff001fed55 = t422;
    *(uint8_t*)0x7fff001fed54 = t423;
    *(uint8_t*)0x7fff001fed53 = t424;
    *(uint8_t*)0x7fff001fed52 = t425;
    *(uint8_t*)0x7fff001fed51 = t426;
    *(uint64_t*)0x7fff001fed50 = v5183;

    // 0x142552431: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t427;
    *(uint8_t*)0x7fff001fed4e = t428;
    *(uint8_t*)0x7fff001fed4d = t429;
    *(uint8_t*)0x7fff001fed4c = t430;
    *(uint8_t*)0x7fff001fed4b = t431;
    *(uint8_t*)0x7fff001fed4a = t432;
    *(uint8_t*)0x7fff001fed49 = t433;
    *(uint64_t*)0x7fff001fed48 = v5261;

    // 0x142552477: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t434;
    *(uint8_t*)0x7fff001fed5e = t435;
    *(uint8_t*)0x7fff001fed5d = t436;
    *(uint8_t*)0x7fff001fed5c = t437;
    *(uint8_t*)0x7fff001fed5b = t438;
    *(uint8_t*)0x7fff001fed5a = t439;
    *(uint8_t*)0x7fff001fed59 = t440;
    *(uint64_t*)0x7fff001fed58 = v5341;

    // 0x142552497: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5384;

    // 0x1425524bd: and ecx, r12d
    *(bytes<0>*)<sym> = t441;

    // 0x1425524c3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t442;
    *(uint8_t*)0x7fff001fee26 = t443;
    *(uint8_t*)0x7fff001fee25 = t444;
    *(uint8_t*)0x7fff001fee24 = t445;
    *(uint8_t*)0x7fff001fee23 = t446;
    *(uint8_t*)0x7fff001fee22 = t447;
    *(uint8_t*)0x7fff001fee21 = t448;
    *(uint64_t*)0x7fff001fee20 = v5437;

    // 0x1425525cd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5759;

    // 0x1425525d8: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0xed;
    *(uint8_t*)0x7fff001fed66 = 0xef;
    *(uint8_t*)0x7fff001fed65 = 0xdf;
    *(uint8_t*)0x7fff001fed64 = 0xcc;
    *(uint8_t*)0x7fff001fed63 = 0xef;
    *(uint8_t*)0x7fff001fed62 = 0xf7;
    *(uint8_t*)0x7fff001fed61 = 0xf5;
    *(uint64_t*)0x7fff001fed60 = v5776;

    // 0x1425525ed: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5044;

    // 0x142552629: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xbf;
    *(uint8_t*)0x7fff001fed6e = 0xf5;
    *(uint8_t*)0x7fff001fed6d = 0xdf;
    *(uint8_t*)0x7fff001fed6c = 0x8f;
    *(uint8_t*)0x7fff001fed6b = 0x7e;
    *(uint8_t*)0x7fff001fed6a = 0x3c;
    *(uint8_t*)0x7fff001fed69 = 0x9a;
    *(uint64_t*)0x7fff001fed68 = v5874;

    // 0x14255263e: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5898;

    // 0x142552794: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6296;

    // 0x14255280d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6369;

    // 0x142552814: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t449;
    *(uint8_t*)0x7fff001fee0e = t450;
    *(uint8_t*)0x7fff001fee0d = t451;
    *(uint8_t*)0x7fff001fee0c = t452;
    *(uint8_t*)0x7fff001fee0b = t453;
    *(uint8_t*)0x7fff001fee0a = t454;
    *(uint8_t*)0x7fff001fee09 = t455;
    *(uint64_t*)0x7fff001fee08 = v6479;

    // 0x14255289f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6704;

    // 0x1425528b8: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t456;
    *(uint8_t*)0x7fff001fedd6 = t457;
    *(uint8_t*)0x7fff001fedd5 = t458;
    *(uint8_t*)0x7fff001fedd4 = t459;
    *(uint8_t*)0x7fff001fedd3 = t460;
    *(uint8_t*)0x7fff001fedd2 = t461;
    *(uint8_t*)0x7fff001fedd1 = t462;
    *(uint64_t*)0x7fff001fedd0 = v6753;

    // 0x1425528e8: movzx eax, al
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x1425528eb: and eax, r11d
    *(bytes<0>*)<sym> = t465;

    // 0x1425528f1: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6742;

    // 0x142552901: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t466;
    *(uint8_t*)0x7fff001fedbe = t467;
    *(uint8_t*)0x7fff001fedbd = t468;
    *(uint8_t*)0x7fff001fedbc = t469;
    *(uint8_t*)0x7fff001fedbb = t470;
    *(uint8_t*)0x7fff001fedba = t471;
    *(uint8_t*)0x7fff001fedb9 = t472;
    *(uint64_t*)0x7fff001fedb8 = v6848;

    // 0x14255290f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t473;
    *(uint8_t*)0x7fff001fed96 = t474;
    *(uint8_t*)0x7fff001fed95 = t475;
    *(uint8_t*)0x7fff001fed94 = t476;
    *(uint8_t*)0x7fff001fed93 = t477;
    *(uint8_t*)0x7fff001fed92 = t478;
    *(uint8_t*)0x7fff001fed91 = t479;
    *(uint64_t*)0x7fff001fed90 = v6872;

    // 0x14255293b: cmp rdx, rcx
    *(bytes<0>*)<sym> = v6906;

    // 0x14255297b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7009;

    // 0x14255298c: or eax, edi
    *(bytes<0>*)<sym> = t480;

    // 0x14255298e: lea r8d, [rdi + r13]
    *(bytes<0>*)<sym> = t480;

    // 0x1425529a2: and ecx, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x1425529ba: lea r14d, [r9 + r15]
    *(bytes<0>*)<sym> = t482;

    // 0x1425529be: or r9d, r15d
    *(bytes<0>*)<sym> = t482;

    // 0x1425529c4: cmp eax, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x1425529cd: cmp r8d, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x1425529d4: add r14d, r12d
    *(bytes<0>*)<sym> = t484;

    // 0x1425529da: and ecx, ebx
    *(bytes<0>*)<sym> = t485;

    // 0x1425529dc: sub r14d, r9d
    *(bytes<0>*)<sym> = t486;

    // 0x1425529df: sub r14d, r11d
    *(bytes<0>*)<sym> = t487;

    // 0x1425529e2: and ebx, r14d
    *(bytes<0>*)<sym> = t488;

    // 0x1425529fa: or esi, edi
    *(bytes<0>*)<sym> = t489;

    // 0x1425529fe: cmp edx, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x142552a03: add r15d, r12d
    *(bytes<0>*)<sym> = t491;

    // 0x142552a08: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = t492;

    // 0x142552a12: and edx, r12d
    *(bytes<0>*)<sym> = t493;

    // 0x142552a15: or edx, eax
    *(bytes<0>*)<sym> = t494;

    // 0x142552a19: cmp ebx, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x142552a36: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001ff00f = t496;
    *(uint8_t*)0x7fff001ff00e = t497;
    *(uint8_t*)0x7fff001ff00d = t498;
    *(uint8_t*)0x7fff001ff00c = t499;
    *(uint8_t*)0x7fff001ff00b = t500;
    *(uint8_t*)0x7fff001ff00a = t501;
    *(uint8_t*)0x7fff001ff009 = t502;
    *(uint64_t*)0x7fff001ff008 = v7315;

    // 0x142552a3a: add r9d, r11d
    *(bytes<0>*)<sym> = t503;

    // 0x142552a3d: neg r9d
    *(bytes<0>*)<sym> = t504;

    // 0x142552a42: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t505;

    // 0x142552a4c: and ecx, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x142552a4f: or ecx, eax
    *(bytes<0>*)<sym> = t507;

    // 0x142552a51: add ecx, esi
    *(bytes<0>*)<sym> = t508;

    // 0x142552a53: add r14d, edi
    *(bytes<0>*)<sym> = t489;

    // 0x142552a56: add r14d, edx
    *(bytes<0>*)<sym> = t509;

    // 0x142552a59: sub r14d, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x142552ac8: or esi, edi
    *(bytes<0>*)<sym> = t511;

    // 0x142552aca: cmp rcx, rax
    *(bytes<0>*)<sym> = t512;

    // 0x142552acd: adc edx, edi
    *(bytes<0>*)<sym> = t513;

    // 0x142552ad2: cmp rcx, r8
    *(bytes<0>*)<sym> = v7518;

    // 0x142552ad5: sbb edx, esi
    *(bytes<0>*)<sym> = t514;

    // 0x142552aeb: or eax, r10d
    *(bytes<0>*)<sym> = t515;

    // 0x142552aee: lea r9d, [r10 + r13]
    *(bytes<0>*)<sym> = t515;

    // 0x142552b09: and ecx, r15d
    *(bytes<0>*)<sym> = t516;

    // 0x142552b20: lea esi, [r14 + rax]
    *(bytes<0>*)<sym> = t517;

    // 0x142552b24: or r14d, eax
    *(bytes<0>*)<sym> = t517;

    // 0x142552b29: cmp edx, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x142552b31: cmp r9d, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x142552b38: add esi, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x142552b3c: and edx, r15d
    *(bytes<0>*)<sym> = t520;

    // 0x142552b3f: sub esi, r14d
    *(bytes<0>*)<sym> = t521;

    // 0x142552b42: sub esi, r11d
    *(bytes<0>*)<sym> = t522;

    // 0x142552b45: and r15d, esi
    *(bytes<0>*)<sym> = t523;

    // 0x142552b5d: cmp edi, edx
    *(bytes<0>*)<sym> = t524;

    // 0x142552b63: add eax, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x142552b65: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t526;

    // 0x142552b74: cmp r15d, edx
    *(bytes<0>*)<sym> = t527;

    // 0x142552b82: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t528;
    *(uint8_t*)0x7fff001fee46 = t529;
    *(uint8_t*)0x7fff001fee45 = t530;
    *(uint8_t*)0x7fff001fee44 = t531;
    *(uint8_t*)0x7fff001fee43 = t532;
    *(uint8_t*)0x7fff001fee42 = t533;
    *(uint8_t*)0x7fff001fee41 = t534;
    *(uint64_t*)0x7fff001fee40 = v7869;

    // 0x142552b89: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t535;
    *(uint8_t*)0x7fff001fee4e = t536;
    *(uint8_t*)0x7fff001fee4d = t537;
    *(uint8_t*)0x7fff001fee4c = t538;
    *(uint8_t*)0x7fff001fee4b = t539;
    *(uint8_t*)0x7fff001fee4a = t540;
    *(uint8_t*)0x7fff001fee49 = t541;
    *(uint64_t*)0x7fff001fee48 = v7882;

    // 0x142552b94: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t542;
    *(uint8_t*)0x7fff001fee76 = t543;
    *(uint8_t*)0x7fff001fee75 = t544;
    *(uint8_t*)0x7fff001fee74 = t545;
    *(uint8_t*)0x7fff001fee73 = t546;
    *(uint8_t*)0x7fff001fee72 = t547;
    *(uint8_t*)0x7fff001fee71 = t548;
    *(uint64_t*)0x7fff001fee70 = v7895;

    // 0x142552b9f: mov qword ptr [r15 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v7908;

    // 0x142552ba6: add r14d, r11d
    *(bytes<0>*)<sym> = t549;

    // 0x142552ba9: neg r14d
    *(bytes<0>*)<sym> = t550;

    // 0x142552bac: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = t551;

    // 0x142552bd5: movzx ecx, r13b
    *(bytes<0>*)<sym> = t552;
    *(bytes<0>*)<sym> = t553;

    // 0x142552bf7: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t554;
    *(uint8_t*)0x7fff001fef2e = t555;
    *(uint8_t*)0x7fff001fef2d = t556;
    *(uint8_t*)0x7fff001fef2c = t557;
    *(uint8_t*)0x7fff001fef2b = t558;
    *(uint8_t*)0x7fff001fef2a = t559;
    *(uint8_t*)0x7fff001fef29 = t560;
    *(uint64_t*)0x7fff001fef28 = v8054;

    // 0x142552c63: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t561;
    *(uint8_t*)0x7fff001fef36 = t562;
    *(uint8_t*)0x7fff001fef35 = t563;
    *(uint8_t*)0x7fff001fef34 = t564;
    *(uint8_t*)0x7fff001fef33 = t565;
    *(uint8_t*)0x7fff001fef32 = t566;
    *(uint8_t*)0x7fff001fef31 = t567;
    *(uint64_t*)0x7fff001fef30 = v8187;

    // 0x142552c83: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t568;
    *(uint8_t*)0x7fff001fefb6 = t569;
    *(uint8_t*)0x7fff001fefb5 = t570;
    *(uint8_t*)0x7fff001fefb4 = t571;
    *(uint8_t*)0x7fff001fefb3 = t572;
    *(uint8_t*)0x7fff001fefb2 = t573;
    *(uint8_t*)0x7fff001fefb1 = t574;
    *(uint64_t*)0x7fff001fefb0 = v8222;

    // 0x142552ca2: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8251;

    // 0x140428f4d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x8f;
    *(uint64_t*)0x7fff001fee38 = 0x140428f52;

    // 0x140428f5a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x8f;
    *(uint64_t*)0x7fff001feff8 = 0x140428f5e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t575;
    *(uint8_t*)0x7fff001feff6 = t576;
    *(uint8_t*)0x7fff001feff5 = t577;
    *(uint8_t*)0x7fff001feff4 = t578;
    *(uint8_t*)0x7fff001feff3 = t579;
    *(uint8_t*)0x7fff001feff2 = t580;
    *(uint8_t*)0x7fff001feff1 = t581;
    *(uint64_t*)0x7fff001feff0 = v8500;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t582;
    *(uint8_t*)0x7fff001fefee = t583;
    *(uint8_t*)0x7fff001fefed = t584;
    *(uint8_t*)0x7fff001fefec = t585;
    *(uint8_t*)0x7fff001fefeb = t586;
    *(uint8_t*)0x7fff001fefea = t587;
    *(uint8_t*)0x7fff001fefe9 = t588;
    *(uint64_t*)0x7fff001fefe8 = v8508;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t589;
    *(uint8_t*)0x7fff001fefe6 = t590;
    *(uint8_t*)0x7fff001fefe5 = t591;
    *(uint8_t*)0x7fff001fefe4 = t592;
    *(uint8_t*)0x7fff001fefe3 = t593;
    *(uint8_t*)0x7fff001fefe2 = t594;
    *(uint8_t*)0x7fff001fefe1 = t595;
    *(uint64_t*)0x7fff001fefe0 = v8540;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t596;
    *(uint8_t*)0x7fff001fefde = t597;
    *(uint8_t*)0x7fff001fefdd = t598;
    *(uint8_t*)0x7fff001fefdc = t599;
    *(uint8_t*)0x7fff001fefdb = t600;
    *(uint8_t*)0x7fff001fefda = t601;
    *(uint8_t*)0x7fff001fefd9 = t602;
    *(uint64_t*)0x7fff001fefd8 = v8538;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;
```
