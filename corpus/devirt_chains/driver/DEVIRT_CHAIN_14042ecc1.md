# Devirtualized pseudocode — chain driver_14042ecc1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042ecc1` |
| seed | `0x63ce7f4845c78701` |
| insns_emulated | `3763` |
| expected_insns | `1163` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x58166298ff653f6e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1119 |
| raw mem_writes | 6349 |
| stmts after lifting | 2538 |
| constant-only writes before fold | 1191 |
| constant-only writes after fold  | 1191 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 615 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x58166298ff652bd8
   rcx = 0x1f52bbe0ffd75ee9
   rdx = 0xc9d87022f00c6780
   r12 = 0x7fff001ff038
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x58166298ff653f70
```

## CSE common sub-expressions

```
    t1 = (v2938 * v2818)
    t2 = (v3265 * v3063)
    t3 = (v3271 & v2940)
    t4 = (v3273 + v3273)
    t5 = (v3267 + v2940)
    t6 = (v3288 - v3280)
    t7 = (v2940 >> 0x22)
    t8 = (v3267 >> 0x22)
    t9 = zext<?>(v3331)
   t10 = (v3320 & v3339)
   t11 = (v3290 & v3339)
   t12 = (v3322 >> 0x23)
   t13 = (v3311 >> 0x23)
   t14 = zext<?>(v3377)
   t15 = (v3292 & v3339)
   t16 = zext<?>(v3412)
   t17 = (v3432 << 0x23)
   t18 = (v3434 | v3386)
   t19 = (v3448 - v2983)
   t20 = (v3594 - v3596)
   t21 = (v3960 & v3925)
   t22 = (v3995 >> 0x22)
   t23 = concat(extract<63:8>(v3341), 0x0)
   t24 = zext<?>(v4214)
   t25 = (v4489 & v4097)
   t26 = zext<?>(v4521)
   t27 = zext<?>(v4538)
   t28 = (v4547 << 0x23)
   t29 = (v4555 | v4504)
   t30 = (v4571 ^ v4569)
   t31 = (v4573 * v4569)
   t32 = (v4584 >> 0x3c)
   t33 = (v4593 >> 0x20)
   t34 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t35 = (v4602 ^ v4580)
   t36 = (v4618 ^ v4616)
   t37 = (v4620 * v4616)
   t38 = (v4631 >> 0x3c)
   t39 = (v4640 >> 0x20)
   t40 = (v4642 >> (zext<64>(extract<7:0>(v4633)) & 0x3f))
   t41 = (v4609 * v4569)
   t42 = (v4649 ^ v4627)
   t43 = (v4660 * v4616)
   t44 = (v4656 ^ v4667)
   t45 = concat(0x0, ((v4693 == 1) ? 0x1 : 0x0))
   t46 = (v4699 ^ v4697)
   t47 = (v4701 * v4697)
   t48 = (v4712 >> 0x3c)
   t49 = (v4721 >> 0x20)
   t50 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
   t51 = (v4730 ^ v4708)
   t52 = (v4737 * v4697)
   t53 = zext<?>(v4748)
   t54 = (v4744 ^ v4667)
   t55 = concat(0x0, ((v4778 == 1) ? 0x1 : 0x0))
   t56 = (v4784 ^ v4782)
   t57 = (v4797 * v4782)
   t58 = (v4808 >> 0x3c)
   t59 = (v4817 >> 0x20)
   t60 = (v4819 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
   t61 = (v4826 ^ v4804)
   t62 = (v4833 * v4782)
   t63 = (v4840 ^ v4667)
   t64 = concat(0x0, ((v4859 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4865)
   t66 = zext<?>(v4873)
   t67 = (v3894 * v4874)
   t68 = (v4912 + v4920)
   t69 = (v4994 - v4996)
   t70 = (v4986 + v4998)
   t71 = (v4996 + v5014)
   t72 = (v4998 - v5014)
   t73 = (v5045 + v5026)
   t74 = (v5063 + v5026)
   t75 = (v5098 + v5090)
   t76 = (v5135 ^ v5131)
   t77 = (v5137 * v5131)
   t78 = (v5148 >> 0x3c)
   t79 = (v5157 >> 0x20)
   t80 = (v5159 >> (zext<64>(extract<7:0>(v5150)) & 0x3f))
   t81 = (v5175 ^ v5173)
   t82 = (v5179 * v5173)
   t83 = (v5190 >> 0x3c)
   t84 = (v5199 >> 0x20)
   t85 = (v5201 >> (zext<64>(extract<7:0>(v5192)) & 0x3f))
   t86 = (v5166 ^ v5144)
   t87 = (v5215 * v5131)
   t88 = (v5208 ^ v5186)
   t89 = (v5226 * v5173)
   t90 = (v5222 ^ v5233)
   t91 = (v5244 + v5237)
   t92 = (v5256 ^ v5254)
   t93 = (v5258 * v5254)
   t94 = (v5269 >> 0x3c)
   t95 = (v5278 >> 0x20)
   t96 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t97 = (v5287 ^ v5265)
   t98 = (v5294 * v5254)
   t99 = (v5301 ^ v5233)
  t100 = (v5312 ^ v5305)
  t101 = (v5323 ^ v5321)
  t102 = (v5325 * v5321)
  t103 = (v5336 >> 0x3c)
  t104 = (v5345 >> 0x20)
  t105 = (v5347 >> (zext<64>(extract<7:0>(v5338)) & 0x3f))
  t106 = (v5354 ^ v5332)
  t107 = (v5361 * v5321)
  t108 = (v5368 ^ v5233)
  t109 = (v5379 ^ v5372)
  t110 = (v5381 | v5314)
  t111 = concat(0x0, ((v5400 == 1) ? 0x1 : 0x0))
  t112 = (v5406 ^ v5404)
  t113 = (v5408 * v5404)
  t114 = (v5419 >> 0x3c)
  t115 = (v5428 >> 0x20)
  t116 = (v5430 >> (zext<64>(extract<7:0>(v5421)) & 0x3f))
  t117 = (v5437 ^ v5415)
  t118 = (v5444 * v5404)
  t119 = (v5451 ^ v5233)
  t120 = concat(0x0, ((v5477 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v5481)
  t122 = (v5482 * v5246)
  t123 = (v5497 ^ v5493)
  t124 = (v5499 * v5493)
  t125 = (v5510 >> 0x3c)
  t126 = (v5519 >> 0x20)
  t127 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
  t128 = (v5528 ^ v5506)
  t129 = (v5544 ^ v5542)
  t130 = (v5546 * v5542)
  t131 = (v5557 >> 0x3c)
  t132 = (v5566 >> 0x20)
  t133 = (v5568 >> (zext<64>(extract<7:0>(v5559)) & 0x3f))
  t134 = (v5535 * v5493)
  t135 = (v5575 ^ v5553)
  t136 = (v5586 * v5542)
  t137 = (v5593 ^ v5582)
  t138 = (v5606 ^ v5604)
  t139 = (v5608 * v5604)
  t140 = (v5619 >> 0x3c)
  t141 = (v5628 >> 0x20)
  t142 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
  t143 = (v5644 ^ v5597)
  t144 = (v5637 ^ v5615)
  t145 = (v5653 * v5604)
  t146 = (v5660 ^ v5582)
  t147 = (v5671 ^ v5664)
  t148 = (v5673 | v5646)
  t149 = (v5689 ^ v5687)
  t150 = (v5693 * v5687)
  t151 = (v5704 >> 0x3c)
  t152 = (v5713 >> 0x20)
  t153 = (v5715 >> (zext<64>(extract<7:0>(v5706)) & 0x3f))
  t154 = (v5722 ^ v5700)
  t155 = (v5729 * v5687)
  t156 = (v5736 ^ v5582)
  t157 = (v5747 ^ v5740)
  t158 = (v5791 - v5489)
  t159 = (v5793 + 0xbbf2d)
  t160 = (v5749 | v5680)
  t161 = concat(0x0, ((v5818 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v5828)
  t163 = (v5851 ^ v5849)
  t164 = (v5853 * v5849)
  t165 = (v5864 >> 0x3c)
  t166 = (v5873 >> 0x20)
  t167 = (v5875 >> (zext<64>(extract<7:0>(v5866)) & 0x3f))
  t168 = (v5882 ^ v5860)
  t169 = (v5889 * v5849)
  t170 = (v5896 ^ v5582)
  t171 = (v5809 + v5489)
  t172 = (v5900 - v5907)
  t173 = (v5923 + v5915)
  t174 = (v5925 * v5836)
  t175 = (v5933 + v5907)
  t176 = (v5947 ^ v5945)
  t177 = (v5949 * v5945)
  t178 = (v5960 >> 0x3c)
  t179 = (v5969 >> 0x20)
  t180 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
  t181 = (v5987 ^ v5985)
  t182 = (v5989 * v5985)
  t183 = (v6000 >> 0x3c)
  t184 = (v6009 >> 0x20)
  t185 = (v6011 >> (zext<64>(extract<7:0>(v6002)) & 0x3f))
  t186 = (v5978 ^ v5956)
  t187 = (v6025 * v5945)
  t188 = (v6018 ^ v5996)
  t189 = (v6036 * v5985)
  t190 = (v6043 ^ v6032)
  t191 = (v6054 ^ v6047)
  t192 = (v6065 ^ v6063)
  t193 = (v6067 * v6063)
  t194 = (v6078 >> 0x3c)
  t195 = (v6087 >> 0x20)
  t196 = (v6089 >> (zext<64>(extract<7:0>(v6080)) & 0x3f))
  t197 = (v6096 ^ v6074)
  t198 = (v6103 * v6063)
  t199 = (v6110 ^ v6032)
  t200 = (v6121 ^ v6114)
  t201 = (v6132 ^ v6130)
  t202 = (v6134 * v6130)
  t203 = (v6145 >> 0x3c)
  t204 = (v6154 >> 0x20)
  t205 = (v6156 >> (zext<64>(extract<7:0>(v6147)) & 0x3f))
  t206 = (v6123 | v6056)
  t207 = (v6163 ^ v6141)
  t208 = (v6177 * v6130)
  t209 = (v6184 ^ v6032)
  t210 = (v6195 ^ v6188)
  t211 = (v6215 - v5937)
  t212 = (v6197 | v6170)
  t213 = concat(0x0, ((v6247 == 1) ? 0x1 : 0x0))
  t214 = (v6275 ^ v6273)
  t215 = (v6277 * v6273)
  t216 = (v6288 >> 0x3c)
  t217 = (v6297 >> 0x20)
  t218 = (v6299 >> (zext<64>(extract<7:0>(v6290)) & 0x3f))
  t219 = (v6306 ^ v6284)
  t220 = (v6313 * v6273)
  t221 = (v6320 ^ v6032)
  t222 = (v6342 - v5937)
  t223 = (v6360 + v6352)
  t224 = (v6372 ^ v6370)
  t225 = (v6374 * v6370)
  t226 = (v6385 >> 0x3c)
  t227 = (v6394 >> 0x20)
  t228 = (v6396 >> (zext<64>(extract<7:0>(v6387)) & 0x3f))
  t229 = (v6403 ^ v6381)
  t230 = (v6410 * v6370)
  t231 = (v6417 ^ v4667)
  t232 = (v6484 - v6476)
  t233 = (v6519 - v6511)
  t234 = (v6529 + v6521)
  t235 = (v5937 + v2792)
  t236 = (v6571 + v6563)
  t237 = (v6757 | v5829)
  t238 = (v6750 - v6973)
  t239 = (v6975 + v6966)
  t240 = (v6983 * v6759)
  t241 = (v7025 + v6973)
  t242 = (v7004 ^ v7037)
  t243 = (v7039 - v7029)
  t244 = (v7060 - v7029)
  t245 = (v7097 - v7029)
  t246 = (v7131 + v7155)
  t247 = (v7210 ^ v7037)
  t248 = zext<?>(v7225)
  t249 = (v7218 - v7226)
  t250 = (v7228 * v7012)
  t251 = (v7236 + v7226)
  t252 = (v7303 - v7240)
  t253 = (v7314 + v7310)
  t254 = (v7339 - v7240)
  t255 = (v7374 + v7366)
  t256 = (v7392 ^ v7388)
  t257 = (v7394 * v7388)
  t258 = (v7405 >> 0x3c)
  t259 = (v7414 >> 0x20)
  t260 = (v7416 >> (zext<64>(extract<7:0>(v7407)) & 0x3f))
  t261 = (v7390 ^ v7438)
  t262 = (v7440 * v7438)
  t263 = (v7451 >> 0x3c)
  t264 = (v7460 >> 0x20)
  t265 = (v7462 >> (zext<64>(extract<7:0>(v7453)) & 0x3f))
  t266 = zext<?>(v7476)
  t267 = zext<?>(v7484)
  t268 = zext<?>(v7491)
  t269 = zext<?>(v7499)
  t270 = zext<?>(v7504)
  t271 = concat(extract<63:8>(v7512), (extract<7:0>(v7504) ^ 0x14))
  t272 = concat(extract<63:8>(v7512), ((extract<7:0>(v7504) ^ 0x14) + 0x5))
  t273 = zext<?>(v7529)
  t274 = zext<?>(v7534)
  t275 = concat(extract<63:8>(v7535), 0x0)
  t276 = concat(extract<63:8>(v7530), (((extract<7:0>(v7504) ^ 0x14) + 0x5) & 0x1f))
  t277 = concat(extract<63:8>(v7544), (((extract<7:0>(v7504) ^ 0x14) + 0x5) & 0x1f))
  t278 = concat(0x0, -(zext<?>(v7587)))
  t279 = concat(0x0, (-(zext<?>(v7587)) << 0x5))
  t280 = concat(extract<63:8>(v7505), (extract<7:0>(v7504) ^ 0x33))
  t281 = concat(extract<63:8>(v7505), ((extract<7:0>(v7504) ^ 0x33) + 0xc3))
  t282 = zext<?>(v7641)
  t283 = -(v7430)
  t284 = concat(0x0, ((v5818 == 0) ? 0x1 : 0x0))
  t285 = concat(0x0, (0x44 & ((v5818 == 0) ? 0x1 : 0x0)))
  t286 = zext<?>(v7972)
  t287 = (v7975 * v7963)
  t288 = (v8004 - v7982)
  t289 = (v7982 + v8012)
  t290 = (v8012 - v8053)
  t291 = (v8055 * v6759)
  t292 = (v8063 + v8053)
  t293 = (v8075 - v8067)
  t294 = (v8097 - v8089)
  t295 = (v8132 - v6324)
  t296 = (v8142 + v8134)
  t297 = (v8177 * v8159)
  t298 = (v8183 + v8179)
  t299 = (v8205 + v8197)
  t300 = (v8227 + v8219)
  t301 = (v8251 + v8243)
  t302 = (v8310 * v8312)
  t303 = (v8312 - v8318)
  t304 = (v8314 - v8318)
  t305 = (v8394 * v8396)
  t306 = (v8434 * v8436)
  t307 = (v8436 - v8442)
  t308 = (v8427 * v8444)
  t309 = (v8438 - v8442)
  t310 = (v8456 - v8452)
  t311 = (v8452 + v8442)
  t312 = (v8588 * v8590)
  t313 = (v8711 + v2792)
  t314 = (v8721 + v8713)
  t315 = (v8750 * v8159)
  t316 = (v8752 + v2944)
  t317 = (v8788 + v6585)
  t318 = (v8806 + v8804)
  t319 = (v8986 * v8984)
  t320 = (v8992 >> 0x20)
  t321 = (v9001 >> 0x3c)
  t322 = (v8994 >> (zext<64>(extract<7:0>(v9003)) & 0x3f))
  t323 = (v9010 ^ v8988)
  t324 = (v9017 * v8984)
  t325 = (v9024 ^ v8850)
  t326 = (v9048 * v9028)
  t327 = (v9054 ^ v8850)
  t328 = (v9056 ^ v9050)
  t329 = (v9028 * v8982)
  t330 = (v9074 - v9070)
  t331 = extract<63:56>(v2048)
  t332 = extract<55:48>(v2048)
  t333 = extract<47:40>(v2048)
  t334 = extract<39:32>(v2048)
  t335 = extract<31:24>(v2048)
  t336 = extract<23:16>(v2048)
  t337 = extract<15:8>(v2048)
  t338 = extract<63:56>(v2050)
  t339 = extract<55:48>(v2050)
  t340 = extract<47:40>(v2050)
  t341 = extract<39:32>(v2050)
  t342 = extract<31:24>(v2050)
  t343 = extract<23:16>(v2050)
  t344 = extract<15:8>(v2050)
  t345 = extract<63:56>(v2054)
  t346 = extract<55:48>(v2054)
  t347 = extract<47:40>(v2054)
  t348 = extract<39:32>(v2054)
  t349 = extract<31:24>(v2054)
  t350 = extract<23:16>(v2054)
  t351 = extract<15:8>(v2054)
  t352 = extract<63:56>(v2058)
  t353 = extract<55:48>(v2058)
  t354 = extract<47:40>(v2058)
  t355 = extract<39:32>(v2058)
  t356 = extract<31:24>(v2058)
  t357 = extract<23:16>(v2058)
  t358 = extract<15:8>(v2058)
  t359 = extract<63:56>(v2056)
  t360 = extract<55:48>(v2056)
  t361 = extract<47:40>(v2056)
  t362 = extract<39:32>(v2056)
  t363 = extract<31:24>(v2056)
  t364 = extract<23:16>(v2056)
  t365 = extract<15:8>(v2056)
  t366 = extract<63:56>(v2051)
  t367 = extract<55:48>(v2051)
  t368 = extract<47:40>(v2051)
  t369 = extract<39:32>(v2051)
  t370 = extract<31:24>(v2051)
  t371 = extract<23:16>(v2051)
  t372 = extract<15:8>(v2051)
  t373 = extract<63:56>(v2053)
  t374 = extract<55:48>(v2053)
  t375 = extract<47:40>(v2053)
  t376 = extract<39:32>(v2053)
  t377 = extract<31:24>(v2053)
  t378 = extract<23:16>(v2053)
  t379 = extract<15:8>(v2053)
  t380 = extract<63:56>(v2055)
  t381 = extract<55:48>(v2055)
  t382 = extract<47:40>(v2055)
  t383 = extract<39:32>(v2055)
  t384 = extract<31:24>(v2055)
  t385 = extract<23:16>(v2055)
  t386 = extract<15:8>(v2055)
  t387 = extract<63:56>(v2057)
  t388 = extract<55:48>(v2057)
  t389 = extract<47:40>(v2057)
  t390 = extract<39:32>(v2057)
  t391 = extract<31:24>(v2057)
  t392 = extract<23:16>(v2057)
  t393 = extract<15:8>(v2057)
  t394 = extract<63:56>(v2403)
  t395 = extract<55:48>(v2403)
  t396 = extract<47:40>(v2403)
  t397 = extract<39:32>(v2403)
  t398 = extract<31:24>(v2403)
  t399 = extract<23:16>(v2403)
  t400 = extract<15:8>(v2403)
  t401 = extract<63:56>(v2059)
  t402 = extract<55:48>(v2059)
  t403 = extract<47:40>(v2059)
  t404 = extract<39:32>(v2059)
  t405 = extract<31:24>(v2059)
  t406 = extract<23:16>(v2059)
  t407 = extract<15:8>(v2059)
  t408 = extract<63:56>(v2049)
  t409 = extract<55:48>(v2049)
  t410 = extract<47:40>(v2049)
  t411 = extract<39:32>(v2049)
  t412 = extract<31:24>(v2049)
  t413 = extract<23:16>(v2049)
  t414 = extract<15:8>(v2049)
  t415 = extract<63:56>(v2805)
  t416 = extract<55:48>(v2805)
  t417 = extract<47:40>(v2805)
  t418 = extract<39:32>(v2805)
  t419 = extract<31:24>(v2805)
  t420 = extract<23:16>(v2805)
  t421 = extract<15:8>(v2805)
  t422 = extract<63:56>(v2818)
  t423 = extract<55:48>(v2818)
  t424 = extract<47:40>(v2818)
  t425 = extract<39:32>(v2818)
  t426 = extract<31:24>(v2818)
  t427 = extract<23:16>(v2818)
  t428 = extract<15:8>(v2818)
  t429 = extract<63:56>(v2844)
  t430 = extract<55:48>(v2844)
  t431 = extract<47:40>(v2844)
  t432 = extract<39:32>(v2844)
  t433 = extract<31:24>(v2844)
  t434 = extract<23:16>(v2844)
  t435 = extract<15:8>(v2844)
  t436 = extract<63:56>(v2857)
  t437 = extract<55:48>(v2857)
  t438 = extract<47:40>(v2857)
  t439 = extract<39:32>(v2857)
  t440 = extract<31:24>(v2857)
  t441 = extract<23:16>(v2857)
  t442 = extract<15:8>(v2857)
  t443 = extract<63:56>(v2957)
  t444 = extract<55:48>(v2957)
  t445 = extract<47:40>(v2957)
  t446 = extract<39:32>(v2957)
  t447 = extract<31:24>(v2957)
  t448 = extract<23:16>(v2957)
  t449 = extract<15:8>(v2957)
  t450 = extract<63:56>(v2985)
  t451 = extract<55:48>(v2985)
  t452 = extract<47:40>(v2985)
  t453 = extract<39:32>(v2985)
  t454 = extract<31:24>(v2985)
  t455 = extract<23:16>(v2985)
  t456 = extract<15:8>(v2985)
  t457 = extract<63:56>(v3011)
  t458 = extract<55:48>(v3011)
  t459 = extract<47:40>(v3011)
  t460 = extract<39:32>(v3011)
  t461 = extract<31:24>(v3011)
  t462 = extract<23:16>(v3011)
  t463 = extract<15:8>(v3011)
  t464 = extract<63:56>(v3037)
  t465 = extract<55:48>(v3037)
  t466 = extract<47:40>(v3037)
  t467 = extract<39:32>(v3037)
  t468 = extract<31:24>(v3037)
  t469 = extract<23:16>(v3037)
  t470 = extract<15:8>(v3037)
  t471 = extract<63:56>(v3050)
  t472 = extract<55:48>(v3050)
  t473 = extract<47:40>(v3050)
  t474 = extract<39:32>(v3050)
  t475 = extract<31:24>(v3050)
  t476 = extract<23:16>(v3050)
  t477 = extract<15:8>(v3050)
  t478 = extract<63:56>(v3063)
  t479 = extract<55:48>(v3063)
  t480 = extract<47:40>(v3063)
  t481 = extract<39:32>(v3063)
  t482 = extract<31:24>(v3063)
  t483 = extract<23:16>(v3063)
  t484 = extract<15:8>(v3063)
  t485 = extract<63:56>(v2940)
  t486 = extract<55:48>(v2940)
  t487 = extract<47:40>(v2940)
  t488 = extract<39:32>(v2940)
  t489 = extract<31:24>(v2940)
  t490 = extract<23:16>(v2940)
  t491 = extract<15:8>(v2940)
  t492 = extract<63:56>(v3292)
  t493 = extract<55:48>(v3292)
  t494 = extract<47:40>(v3292)
  t495 = extract<39:32>(v3292)
  t496 = extract<31:24>(v3292)
  t497 = extract<23:16>(v3292)
  t498 = extract<15:8>(v3292)
  t499 = (extract<31:0>(v3324) & extract<31:0>(v3313))
  t500 = (v3348 - v3341)
  t501 = ((extract<31:0>(v3362) + extract<31:0>(v3355)) + zext<?>(v3371))
  t502 = extract<63:56>(v3386)
  t503 = extract<55:48>(v3386)
  t504 = extract<47:40>(v3386)
  t505 = extract<39:32>(v3386)
  t506 = extract<31:24>(v3386)
  t507 = extract<23:16>(v3386)
  t508 = extract<15:8>(v3386)
  t509 = (v3348 - v3386)
  t510 = (v3377 - (v3331 + zext<?>(v3406)))
  t511 = extract<63:56>(v3413)
  t512 = extract<55:48>(v3413)
  t513 = extract<47:40>(v3413)
  t514 = extract<39:32>(v3413)
  t515 = extract<31:24>(v3412)
  t516 = extract<23:16>(v3412)
  t517 = extract<15:8>(v3412)
  t518 = extract<63:56>(v3441)
  t519 = extract<55:48>(v3441)
  t520 = extract<47:40>(v3441)
  t521 = extract<39:32>(v3441)
  t522 = extract<31:24>(v3441)
  t523 = extract<23:16>(v3441)
  t524 = extract<15:8>(v3441)
  t525 = extract<63:56>(v3473)
  t526 = extract<55:48>(v3473)
  t527 = extract<47:40>(v3473)
  t528 = extract<39:32>(v3473)
  t529 = extract<31:24>(v3473)
  t530 = extract<23:16>(v3473)
  t531 = extract<15:8>(v3473)
  t532 = extract<63:56>(v3621)
  t533 = extract<55:48>(v3621)
  t534 = extract<47:40>(v3621)
  t535 = extract<39:32>(v3621)
  t536 = extract<31:24>(v3621)
  t537 = extract<23:16>(v3621)
  t538 = extract<15:8>(v3621)
  t539 = extract<63:56>(v3958)
  t540 = extract<55:48>(v3958)
  t541 = extract<47:40>(v3958)
  t542 = extract<39:32>(v3958)
  t543 = extract<31:24>(v3958)
  t544 = extract<23:16>(v3958)
  t545 = extract<15:8>(v3958)
  t546 = extract<31:0>(v4181)
  t547 = (v4504 - v3386)
  t548 = (v3412 + zext<?>(v4513))
  t549 = ((v4521 + 0xffffffff) + 0x1)
  t550 = (v4671 - v4678)
  t551 = (extract<31:0>(v4695) & 0xa559fc00)
  t552 = (v4756 - v4763)
  t553 = extract<63:56>(v4562)
  t554 = extract<55:48>(v4562)
  t555 = extract<47:40>(v4562)
  t556 = extract<39:32>(v4562)
  t557 = extract<31:24>(v4562)
  t558 = extract<23:16>(v4562)
  t559 = extract<15:8>(v4562)
  t560 = (v4844 - v4851)
  t561 = (extract<31:0>(v4863) & extract<31:0>(v4780))
  t562 = (v4865 & v4748)
  t563 = extract<63:56>(v4874)
  t564 = extract<55:48>(v4874)
  t565 = extract<47:40>(v4874)
  t566 = extract<39:32>(v4874)
  t567 = extract<31:24>(v4873)
  t568 = extract<23:16>(v4873)
  t569 = extract<15:8>(v4873)
  t570 = extract<63:56>(v5112)
  t571 = extract<55:48>(v5112)
  t572 = extract<47:40>(v5112)
  t573 = extract<39:32>(v5112)
  t574 = extract<31:24>(v5112)
  t575 = extract<23:16>(v5112)
  t576 = extract<15:8>(v5112)
  t577 = (v5455 - v5462)
  t578 = (extract<31:0>(v5479) & extract<31:0>(v5402))
  t579 = ((v5818 == 0) ? 0x1 : 0x0)
  t580 = (extract<31:0>(v5822) & 0x1)
  t581 = extract<63:56>(v5829)
  t582 = extract<55:48>(v5829)
  t583 = extract<47:40>(v5829)
  t584 = extract<39:32>(v5829)
  t585 = extract<31:24>(v5828)
  t586 = extract<23:16>(v5828)
  t587 = extract<15:8>(v5828)
  t588 = extract<63:56>(v6324)
  t589 = extract<55:48>(v6324)
  t590 = extract<47:40>(v6324)
  t591 = extract<39:32>(v6324)
  t592 = extract<31:24>(v6324)
  t593 = extract<23:16>(v6324)
  t594 = extract<15:8>(v6324)
  t595 = extract<63:56>(v6421)
  t596 = extract<55:48>(v6421)
  t597 = extract<47:40>(v6421)
  t598 = extract<39:32>(v6421)
  t599 = extract<31:24>(v6421)
  t600 = extract<23:16>(v6421)
  t601 = extract<15:8>(v6421)
  t602 = extract<63:56>(v6585)
  t603 = extract<55:48>(v6585)
  t604 = extract<47:40>(v6585)
  t605 = extract<39:32>(v6585)
  t606 = extract<31:24>(v6585)
  t607 = extract<23:16>(v6585)
  t608 = extract<15:8>(v6585)
  t609 = extract<63:56>(v6759)
  t610 = extract<55:48>(v6759)
  t611 = extract<47:40>(v6759)
  t612 = extract<39:32>(v6759)
  t613 = extract<31:24>(v6759)
  t614 = extract<23:16>(v6759)
  t615 = extract<15:8>(v6759)
  t616 = extract<31:0>(v3037)
  t617 = (extract<31:0>(v7401) ^ extract<31:0>(v7423))
  t618 = (v7476 * 0x96756b6b)
  t619 = (extract<31:0>(v7489) ^ extract<31:0>(v7469))
  t620 = (v7491 * 0x2d6e499b)
  t621 = (v7499 ^ v7484)
  t622 = extract<31:0>(v7521)
  t623 = (((extract<7:0>(v7504) ^ 0x14) + 0x5) & 0x1f)
  t624 = extract<31:0>(v7608)
  t625 = extract<63:56>(v7655)
  t626 = extract<55:48>(v7655)
  t627 = extract<47:40>(v7655)
  t628 = extract<39:32>(v7655)
  t629 = extract<31:24>(v7655)
  t630 = extract<23:16>(v7655)
  t631 = extract<15:8>(v7655)
  t632 = extract<63:56>(v7770)
  t633 = extract<55:48>(v7770)
  t634 = extract<47:40>(v7770)
  t635 = extract<39:32>(v7770)
  t636 = extract<31:24>(v7770)
  t637 = extract<23:16>(v7770)
  t638 = extract<15:8>(v7770)
  t639 = extract<63:56>(v7191)
  t640 = extract<55:48>(v7191)
  t641 = extract<47:40>(v7191)
  t642 = extract<39:32>(v7191)
  t643 = extract<31:24>(v7191)
  t644 = extract<23:16>(v7191)
  t645 = extract<15:8>(v7191)
  t646 = extract<63:56>(v7877)
  t647 = extract<55:48>(v7877)
  t648 = extract<47:40>(v7877)
  t649 = extract<39:32>(v7877)
  t650 = extract<31:24>(v7877)
  t651 = extract<23:16>(v7877)
  t652 = extract<15:8>(v7877)
  t653 = (0x44 & ((v5818 == 0) ? 0x1 : 0x0))
  t654 = zext<?>(v7971)
  t655 = extract<63:56>(v8113)
  t656 = extract<55:48>(v8113)
  t657 = extract<47:40>(v8113)
  t658 = extract<39:32>(v8113)
  t659 = extract<31:24>(v8113)
  t660 = extract<23:16>(v8113)
  t661 = extract<15:8>(v8113)
  t662 = extract<63:56>(v8159)
  t663 = extract<55:48>(v8159)
  t664 = extract<47:40>(v8159)
  t665 = extract<39:32>(v8159)
  t666 = extract<63:56>(v8373)
  t667 = extract<55:48>(v8373)
  t668 = extract<47:40>(v8373)
  t669 = extract<39:32>(v8373)
  t670 = extract<31:24>(v8373)
  t671 = extract<23:16>(v8373)
  t672 = extract<15:8>(v8373)
  t673 = extract<63:56>(v8406)
  t674 = extract<55:48>(v8406)
  t675 = extract<47:40>(v8406)
  t676 = extract<39:32>(v8406)
  t677 = extract<31:24>(v8406)
  t678 = extract<23:16>(v8406)
  t679 = extract<15:8>(v8406)
  t680 = extract<63:56>(v8486)
  t681 = extract<55:48>(v8486)
  t682 = extract<47:40>(v8486)
  t683 = extract<39:32>(v8486)
  t684 = extract<31:24>(v8486)
  t685 = extract<23:16>(v8486)
  t686 = extract<15:8>(v8486)
  t687 = extract<63:56>(v8600)
  t688 = extract<55:48>(v8600)
  t689 = extract<47:40>(v8600)
  t690 = extract<39:32>(v8600)
  t691 = extract<31:24>(v8600)
  t692 = extract<23:16>(v8600)
  t693 = extract<15:8>(v8600)
  t694 = extract<63:56>(v8665)
  t695 = extract<55:48>(v8665)
  t696 = extract<47:40>(v8665)
  t697 = extract<39:32>(v8665)
  t698 = extract<31:24>(v8665)
  t699 = extract<23:16>(v8665)
  t700 = extract<15:8>(v8665)
  t701 = extract<63:56>(v8692)
  t702 = extract<55:48>(v8692)
  t703 = extract<47:40>(v8692)
  t704 = extract<39:32>(v8692)
  t705 = extract<31:24>(v8692)
  t706 = extract<23:16>(v8692)
  t707 = extract<15:8>(v8692)
  t708 = extract<63:56>(v8731)
  t709 = extract<55:48>(v8731)
  t710 = extract<47:40>(v8731)
  t711 = extract<39:32>(v8731)
  t712 = extract<31:24>(v8731)
  t713 = extract<23:16>(v8731)
  t714 = extract<15:8>(v8731)
  t715 = extract<63:56>(v8856)
  t716 = extract<55:48>(v8856)
  t717 = extract<47:40>(v8856)
  t718 = extract<39:32>(v8856)
  t719 = extract<31:24>(v8856)
  t720 = extract<23:16>(v8856)
  t721 = extract<15:8>(v8856)
  t722 = extract<63:56>(v8864)
  t723 = extract<55:48>(v8864)
  t724 = extract<47:40>(v8864)
  t725 = extract<39:32>(v8864)
  t726 = extract<31:24>(v8864)
  t727 = extract<23:16>(v8864)
  t728 = extract<15:8>(v8864)
  t729 = extract<63:56>(v8896)
  t730 = extract<55:48>(v8896)
  t731 = extract<47:40>(v8896)
  t732 = extract<39:32>(v8896)
  t733 = extract<31:24>(v8896)
  t734 = extract<23:16>(v8896)
  t735 = extract<15:8>(v8896)
  t736 = extract<63:56>(v8894)
  t737 = extract<55:48>(v8894)
  t738 = extract<47:40>(v8894)
  t739 = extract<39:32>(v8894)
  t740 = extract<31:24>(v8894)
  t741 = extract<23:16>(v8894)
  t742 = extract<15:8>(v8894)
  t743 = extract<63:56>(v8980)
  t744 = extract<55:48>(v8980)
  t745 = extract<47:40>(v8980)
  t746 = extract<39:32>(v8980)
  t747 = extract<31:24>(v8980)
  t748 = extract<23:16>(v8980)
  t749 = extract<15:8>(v8980)
  t750 = extract<7:0>(v9076)
  t751 = (0x2 * extract<7:0>(v9076))
  t752 = (0x3 * extract<7:0>(v9076))
  t753 = (0x4 * extract<7:0>(v9076))
  t754 = (0x5 * extract<7:0>(v9076))
  t755 = (0x6 * extract<7:0>(v9076))
  t756 = (0x7 * extract<7:0>(v9076))
  t757 = (0x8 * extract<7:0>(v9076))
  t758 = (0x9 * extract<7:0>(v9076))
  t759 = (0xa * extract<7:0>(v9076))
  t760 = (0xb * extract<7:0>(v9076))
  t761 = (0xc * extract<7:0>(v9076))
  t762 = (0xd * extract<7:0>(v9076))
  t763 = (0xe * extract<7:0>(v9076))
  t764 = (0xf * extract<7:0>(v9076))
  t765 = (0x10 * extract<7:0>(v9076))
  t766 = (0x11 * extract<7:0>(v9076))
  t767 = (0x12 * extract<7:0>(v9076))
  t768 = (0x13 * extract<7:0>(v9076))
  t769 = (0x14 * extract<7:0>(v9076))
  t770 = (0x15 * extract<7:0>(v9076))
  t771 = (0x16 * extract<7:0>(v9076))
  t772 = (0x17 * extract<7:0>(v9076))
  t773 = (0x18 * extract<7:0>(v9076))
  t774 = (0x19 * extract<7:0>(v9076))
  t775 = (0x1a * extract<7:0>(v9076))
  t776 = (0x1b * extract<7:0>(v9076))
  t777 = (0x1c * extract<7:0>(v9076))
  t778 = (0x1d * extract<7:0>(v9076))
  t779 = (0x1e * extract<7:0>(v9076))
  t780 = (0x1f * extract<7:0>(v9076))
  t781 = (0x20 * extract<7:0>(v9076))
  t782 = (0x21 * extract<7:0>(v9076))
  t783 = (0x22 * extract<7:0>(v9076))
  t784 = (0x23 * extract<7:0>(v9076))
  t785 = (0x24 * extract<7:0>(v9076))
  t786 = (0x25 * extract<7:0>(v9076))
  t787 = (0x26 * extract<7:0>(v9076))
  t788 = (0x27 * extract<7:0>(v9076))
  t789 = (0x28 * extract<7:0>(v9076))
  t790 = (0x29 * extract<7:0>(v9076))
  t791 = (0x2a * extract<7:0>(v9076))
  t792 = (0x2b * extract<7:0>(v9076))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14257273e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ff2d60: mov rbp, rsp
    rbp = v2770;

    // 0x141ff2d6a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141ff2d75: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141ff2d7e: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x141ff2d93: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141ff2d9f: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141ff2dab: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141ff2db3: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141ff2de3: mov rdx, rsi
    rdx = v2870;

    // 0x141ff2de6: mov rdi, rsi
    rdi = v2870;

    // 0x141ff2e0a: imul r9, r8
    r9 = t1;

    // 0x141ff2e0e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141ff2e1d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141ff2e2c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141ff2e38: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141ff2e40: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141ff2e5e: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141ff2e7c: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141ff2e8b: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141ff2e9a: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x141ff2ed8: mov rax, r10
    rax = v2872;

    // 0x141ff2ee3: mov r10, r8
    r10 = v3140;

    // 0x141ff2eea: mov r8, r13
    r8 = v2902;

    // 0x141ff2eed: mov rbx, rdi
    rbx = v2906;

    // 0x141ff2ef7: mov rsi, r8
    rsi = v3170;

    // 0x141ff2f0a: imul rdi, r10
    rdi = v3190;

    // 0x141ff2f38: add rdx, r10
    rdx = v3245;

    // 0x141ff2f45: imul r10, r11
    r10 = t2;

    // 0x141ff2f49: mov rsi, r10
    rsi = v3267;

    // 0x141ff2f4c: and rsi, r9
    rsi = t3;

    // 0x141ff2f4f: add rsi, rsi
    rsi = t4;

    // 0x141ff2f52: lea rax, [r10 + r9]
    rax = t5;

    // 0x141ff2f56: mov r11, rax
    r11 = v3288;

    // 0x141ff2f59: sub rax, rsi
    rax = t6;

    // 0x141ff2f60: mov rdi, r9
    rdi = v2940;

    // 0x141ff2f63: shr r9, 0x22
    r9 = t7;

    // 0x141ff2f67: mov rbx, r10
    rbx = v3267;

    // 0x141ff2f6a: mov r14, r10
    r14 = v3267;

    // 0x141ff2f6d: shr r10, 0x22
    r10 = t8;

    // 0x141ff2f71: and r10d, r9d
    r10 = t9;

    // 0x141ff2f7e: and rbx, rsi
    rbx = t10;

    // 0x141ff2f81: and r11, rsi
    r11 = t11;

    // 0x141ff2f84: shr r14, 0x23
    r14 = t12;

    // 0x141ff2f88: shr rdi, 0x23
    rdi = t13;

    // 0x141ff2f8f: adc edi, r14d
    rdi = t14;

    // 0x141ff2f92: and rax, rsi
    rax = t15;

    // 0x141ff2f9c: sbb edi, r10d
    rdi = t16;

    // 0x141ff2fa3: mov rsi, rdi
    rsi = v3413;

    // 0x141ff2fa6: shl rsi, 0x23
    rsi = t17;

    // 0x141ff2faa: or rsi, rax
    rsi = t18;

    // 0x141ff2fad: mov r9, rsi
    r9 = v3441;

    // 0x141ff2fb7: sub r9, rcx
    r9 = t19;

    // 0x141ff2fbe: add r9, rcx
    r9 = v2983;

    // 0x141ff2fd9: mov r10, qword ptr [rbp - 0x20]
    r10 = v2872;

    // 0x141ff2ff0: mov rax, qword ptr [rbp - 0x10]
    rax = v3140;

    // 0x141ff2ff4: imul rdx, rax
    rdx = v3515;

    // 0x141ff3018: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2906;

    // 0x141ff3026: add rcx, r9
    rcx = v3574;

    // 0x141ff3029: mov rdx, rsi
    rdx = v3441;

    // 0x141ff302c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2857;

    // 0x141ff3030: sub rdx, rsi
    rdx = t20;

    // 0x141ff303b: add rdx, rsi
    rdx = v3596;

    // 0x141ff3059: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2944;

    // 0x141ff3060: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2831;

    // 0x141ff306d: mov r9, rax
    r9 = v3523;

    // 0x141ff3070: imul r13, rax
    r13 = v3671;

    // 0x141ff308b: mov r8, qword ptr [rcx + r13]
    r8 = v3621;

    // 0x141ff30b9: imul r14, r9
    r14 = v3745;

    // 0x141ff3120: mov r15, r10
    r15 = v3496;

    // 0x141ff3165: mov rcx, r12
    rcx = v3921;

    // 0x141ff3179: mov rdi, r8
    rdi = v3715;

    // 0x141ff317c: mov rax, r8
    rax = v3715;

    // 0x141ff317f: and rax, rdx
    rax = t21;

    // 0x141ff3185: mov r8, rax
    r8 = v3969;

    // 0x141ff3188: mov rcx, rdx
    rcx = v3970;

    // 0x141ff31a0: mov rax, rdi
    rax = v3958;

    // 0x141ff31a7: shr rax, 0x22
    rax = t22;

    // 0x141ff31ae: mov r9, rax
    r9 = v4015;

    // 0x141ff31b1: mov r10, rdx
    r10 = v4016;

    // 0x141ff31b8: mov rax, rdi
    rax = v3958;

    // 0x141ff31c5: add rax, r9
    rax = v4020;

    // 0x141ff31d4: add rax, r8
    rax = v3974;

    // 0x141ff31da: mov rdi, rax
    rdi = v4079;

    // 0x141ff31f1: mov rcx, rax
    rcx = v4079;

    // 0x141ff31f4: mov r10, rax
    r10 = v4079;

    // 0x141ff3209: setne bl
    rbx = t23;

    // 0x141ff320e: sbb bl, 0
    rbx = t23;

    // 0x141ff3211: shl bl, 5
    rbx = t23;

    // 0x141ff3214: or bl, cl
    rbx = t23;

    // 0x141ff321f: mov r8, r10
    r8 = v4119;

    // 0x141ff3225: mov ecx, ebx
    rcx = t24;

    // 0x141ff322a: mov rax, r8
    rax = v4217;

    // 0x141ff3230: add rax, rax
    rax = v4226;

    // 0x141ff3237: mov r9, rcx
    r9 = v4241;

    // 0x141ff323a: sub rcx, rax
    rcx = v4241;

    // 0x141ff3242: mov rbx, r10
    rbx = v4119;

    // 0x141ff326d: mov rax, r8
    rax = v4217;

    // 0x141ff3280: mov rdx, rcx
    rdx = v4245;

    // 0x141ff3290: or rax, rdx
    rax = v4380;

    // 0x141ff3297: mov rdx, rax
    rdx = v4410;

    // 0x141ff32c0: add rax, rdx
    rax = v4451;

    // 0x141ff32c3: mov rcx, rax
    rcx = v4462;

    // 0x141ff32cc: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3292;

    // 0x141ff32d0: sub rdi, rax
    rdi = v4487;

    // 0x141ff32d7: and rdi, rsi
    rdi = t25;

    // 0x141ff32de: mov r15, qword ptr [rbp - 0x38]
    r15 = v3413;

    // 0x141ff32e2: adc r15d, 0
    r15 = t26;

    // 0x141ff32ea: adc r15d, -1
    r15 = t27;

    // 0x141ff32ee: sub r15d, eax
    r15 = t27;

    // 0x141ff32f1: shl r15, 0x23
    r15 = t28;

    // 0x141ff32f5: or r15, rdi
    r15 = t29;

    // 0x141ff3302: mov rdx, r15
    rdx = v4562;

    // 0x141ff3305: xor rdx, rax
    rdx = t30;

    // 0x141ff3308: imul rdx, rax
    rdx = t31;

    // 0x141ff330c: mov rcx, rdx
    rcx = v4580;

    // 0x141ff330f: shr rcx, 0x3c
    rcx = t32;

    // 0x141ff3313: mov rdi, rdx
    rdi = v4580;

    // 0x141ff3316: shr rdi, 0x20
    rdi = t33;

    // 0x141ff331a: shr rdi, cl
    rdi = t34;

    // 0x141ff331d: xor rdi, rdx
    rdi = t35;

    // 0x141ff332a: mov r9, r15
    r9 = v4562;

    // 0x141ff332d: xor r9, r8
    r9 = t36;

    // 0x141ff3330: imul r9, r8
    r9 = t37;

    // 0x141ff3334: mov rcx, r9
    rcx = v4627;

    // 0x141ff3337: shr rcx, 0x3c
    rcx = t38;

    // 0x141ff333b: mov rdx, r9
    rdx = v4627;

    // 0x141ff333e: shr rdx, 0x20
    rdx = t39;

    // 0x141ff3342: shr rdx, cl
    rdx = t40;

    // 0x141ff3345: imul rdi, rax
    rdi = t41;

    // 0x141ff3349: xor rdx, r9
    rdx = t42;

    // 0x141ff334c: imul rdx, r8
    rdx = t43;

    // 0x141ff3350: xor rdi, rdx
    rdi = t44;

    // 0x141ff3362: sete al
    rax = t45;

    // 0x141ff336f: mov r8, r15
    r8 = v4562;

    // 0x141ff3372: xor r8, rdi
    r8 = t46;

    // 0x141ff3375: imul r8, rdi
    r8 = t47;

    // 0x141ff3379: mov rcx, r8
    rcx = v4708;

    // 0x141ff337c: shr rcx, 0x3c
    rcx = t48;

    // 0x141ff3380: mov r9, r8
    r9 = v4708;

    // 0x141ff3383: shr r9, 0x20
    r9 = t49;

    // 0x141ff3387: shr r9, cl
    r9 = t50;

    // 0x141ff338a: xor r9, r8
    r9 = t51;

    // 0x141ff338d: imul r9, rdi
    r9 = t52;

    // 0x141ff3391: and eax, dword ptr [rbp - 0xa0]
    rax = t53;

    // 0x141ff3397: xor r9, rdx
    r9 = t54;

    // 0x141ff33a9: sete dil
    rdi = t55;

    // 0x141ff33b7: mov r9, r15
    r9 = v4562;

    // 0x141ff33be: xor r9, r8
    r9 = t56;

    // 0x141ff33c1: imul r9, r8
    r9 = t57;

    // 0x141ff33c5: mov rcx, r9
    rcx = v4804;

    // 0x141ff33c8: shr rcx, 0x3c
    rcx = t58;

    // 0x141ff33cc: mov r10, r9
    r10 = v4804;

    // 0x141ff33cf: shr r10, 0x20
    r10 = t59;

    // 0x141ff33d3: shr r10, cl
    r10 = t60;

    // 0x141ff33d6: xor r10, r9
    r10 = t61;

    // 0x141ff33d9: imul r10, r8
    r10 = t62;

    // 0x141ff33dd: xor r10, rdx
    r10 = t63;

    // 0x141ff33f2: sete cl
    rcx = t64;

    // 0x141ff33f5: and ecx, edi
    rcx = t65;

    // 0x141ff33f7: and ecx, eax
    rcx = t66;

    // 0x141ff3400: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3902;

    // 0x141ff3404: sub r11, rdi
    r11 = v4892;

    // 0x141ff3414: imul r13, rcx
    r13 = t67;

    // 0x141ff3418: add rax, r13
    rax = t68;

    // 0x141ff341f: add r14, rdi
    r14 = v4932;

    // 0x141ff3422: mov r12, qword ptr [rbp - 0x50]
    r12 = v2891;

    // 0x141ff342a: add r14, rax
    r14 = v4940;

    // 0x141ff343e: mov r13, qword ptr [rbp - 0x20]
    r13 = v2872;

    // 0x141ff3452: mov rax, qword ptr [rbp - 0x88]
    rax = v2944;

    // 0x141ff3459: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3958;

    // 0x141ff345d: sub rax, rsi
    rax = t69;

    // 0x141ff3460: add rcx, rax
    rcx = t70;

    // 0x141ff3463: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5006;

    // 0x141ff3468: add rsi, rcx
    rsi = t71;

    // 0x141ff346b: sub rax, rcx
    rax = t72;

    // 0x141ff3488: add rdi, rax
    rdi = t73;

    // 0x141ff3498: add rcx, rax
    rcx = t74;

    // 0x141ff34a0: add rsi, rdi
    rsi = v5018;

    // 0x141ff34a3: sub rcx, rdi
    rcx = v5070;

    // 0x141ff34b0: add rax, rcx
    rax = t75;

    // 0x141ff34b7: add rax, rsi
    rax = v5082;

    // 0x141ff34cb: mov rax, qword ptr [rbp - 0x78]
    rax = v2857;

    // 0x141ff34cf: mov r9, rax
    r9 = v5133;

    // 0x141ff34d2: xor r9, rdi
    r9 = t76;

    // 0x141ff34d5: imul r9, rdi
    r9 = t77;

    // 0x141ff34d9: mov rcx, r9
    rcx = v5144;

    // 0x141ff34dc: shr rcx, 0x3c
    rcx = t78;

    // 0x141ff34e0: mov r8, r9
    r8 = v5144;

    // 0x141ff34e3: shr r8, 0x20
    r8 = t79;

    // 0x141ff34e7: shr r8, cl
    r8 = t80;

    // 0x141ff34f4: mov r11, rax
    r11 = v5133;

    // 0x141ff34f7: mov r14, rax
    r14 = v5133;

    // 0x141ff34fa: xor r11, r10
    r11 = t81;

    // 0x141ff34fd: imul r11, r10
    r11 = t82;

    // 0x141ff3501: mov rcx, r11
    rcx = v5186;

    // 0x141ff3504: shr rcx, 0x3c
    rcx = t83;

    // 0x141ff3508: mov rax, r11
    rax = v5186;

    // 0x141ff350b: shr rax, 0x20
    rax = t84;

    // 0x141ff350f: shr rax, cl
    rax = t85;

    // 0x141ff3512: xor r8, r9
    r8 = t86;

    // 0x141ff3515: imul r8, rdi
    r8 = t87;

    // 0x141ff3519: xor rax, r11
    rax = t88;

    // 0x141ff351c: imul rax, r10
    rax = t89;

    // 0x141ff3520: xor r8, rax
    r8 = t90;

    // 0x141ff352d: add rdi, r8
    rdi = t91;

    // 0x141ff353a: mov r9, r14
    r9 = v5177;

    // 0x141ff353d: xor r9, r8
    r9 = t92;

    // 0x141ff3540: imul r9, r8
    r9 = t93;

    // 0x141ff3544: mov rcx, r9
    rcx = v5265;

    // 0x141ff3547: shr rcx, 0x3c
    rcx = t94;

    // 0x141ff354b: mov r10, r9
    r10 = v5265;

    // 0x141ff354e: shr r10, 0x20
    r10 = t95;

    // 0x141ff3552: shr r10, cl
    r10 = t96;

    // 0x141ff3555: xor r10, r9
    r10 = t97;

    // 0x141ff3558: imul r10, r8
    r10 = t98;

    // 0x141ff355c: xor r10, rax
    r10 = t99;

    // 0x141ff3569: xor r8, r10
    r8 = t100;

    // 0x141ff3576: mov r10, r14
    r10 = v5177;

    // 0x141ff3579: xor r10, r9
    r10 = t101;

    // 0x141ff357c: imul r10, r9
    r10 = t102;

    // 0x141ff3580: mov rcx, r10
    rcx = v5332;

    // 0x141ff3583: shr rcx, 0x3c
    rcx = t103;

    // 0x141ff3587: mov r11, r10
    r11 = v5332;

    // 0x141ff358a: shr r11, 0x20
    r11 = t104;

    // 0x141ff358e: shr r11, cl
    r11 = t105;

    // 0x141ff3591: xor r11, r10
    r11 = t106;

    // 0x141ff3594: imul r11, r9
    r11 = t107;

    // 0x141ff3598: xor r11, rax
    r11 = t108;

    // 0x141ff35a5: xor rcx, r11
    rcx = t109;

    // 0x141ff35aa: or rcx, r8
    rcx = t110;

    // 0x141ff35ad: sete bl
    rbx = t111;

    // 0x141ff35ba: mov r9, r14
    r9 = v5177;

    // 0x141ff35bd: xor r9, r8
    r9 = t112;

    // 0x141ff35c0: imul r9, r8
    r9 = t113;

    // 0x141ff35c4: mov rcx, r9
    rcx = v5415;

    // 0x141ff35c7: shr rcx, 0x3c
    rcx = t114;

    // 0x141ff35cb: mov r10, r9
    r10 = v5415;

    // 0x141ff35ce: shr r10, 0x20
    r10 = t115;

    // 0x141ff35d2: shr r10, cl
    r10 = t116;

    // 0x141ff35d5: xor r10, r9
    r10 = t117;

    // 0x141ff35d8: imul r10, r8
    r10 = t118;

    // 0x141ff35dc: xor r10, rax
    r10 = t119;

    // 0x141ff35ee: sete al
    rax = t120;

    // 0x141ff35f1: and eax, ebx
    rax = t121;

    // 0x141ff35f3: imul rax, rdi
    rax = t122;

    // 0x141ff3601: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2844;

    // 0x141ff3608: mov r9, rsi
    r9 = v5495;

    // 0x141ff360b: xor r9, r8
    r9 = t123;

    // 0x141ff360e: imul r9, r8
    r9 = t124;

    // 0x141ff3612: mov rcx, r9
    rcx = v5506;

    // 0x141ff3615: shr rcx, 0x3c
    rcx = t125;

    // 0x141ff3619: mov rdi, r9
    rdi = v5506;

    // 0x141ff361c: shr rdi, 0x20
    rdi = t126;

    // 0x141ff3620: shr rdi, cl
    rdi = t127;

    // 0x141ff3623: xor rdi, r9
    rdi = t128;

    // 0x141ff3630: mov r11, rsi
    r11 = v5495;

    // 0x141ff3633: xor r11, r10
    r11 = t129;

    // 0x141ff3636: imul r11, r10
    r11 = t130;

    // 0x141ff363a: mov rcx, r11
    rcx = v5553;

    // 0x141ff363d: shr rcx, 0x3c
    rcx = t131;

    // 0x141ff3641: mov r9, r11
    r9 = v5553;

    // 0x141ff3644: shr r9, 0x20
    r9 = t132;

    // 0x141ff3648: shr r9, cl
    r9 = t133;

    // 0x141ff364b: imul rdi, r8
    rdi = t134;

    // 0x141ff364f: xor r9, r11
    r9 = t135;

    // 0x141ff3652: imul r9, r10
    r9 = t136;

    // 0x141ff3656: xor r9, rdi
    r9 = t137;

    // 0x141ff3663: mov r10, rsi
    r10 = v5495;

    // 0x141ff3666: xor r10, r8
    r10 = t138;

    // 0x141ff3669: imul r10, r8
    r10 = t139;

    // 0x141ff366d: mov rcx, r10
    rcx = v5615;

    // 0x141ff3670: shr rcx, 0x3c
    rcx = t140;

    // 0x141ff3674: mov r11, r10
    r11 = v5615;

    // 0x141ff3677: shr r11, 0x20
    r11 = t141;

    // 0x141ff367b: shr r11, cl
    r11 = t142;

    // 0x141ff3688: xor rcx, r9
    rcx = t143;

    // 0x141ff368b: xor r11, r10
    r11 = t144;

    // 0x141ff368e: imul r11, r8
    r11 = t145;

    // 0x141ff3692: xor r11, rdi
    r11 = t146;

    // 0x141ff369f: xor r9, r11
    r9 = t147;

    // 0x141ff36a2: or r9, rcx
    r9 = t148;

    // 0x141ff36af: mov r10, rsi
    r10 = v5495;

    // 0x141ff36b2: mov rbx, rsi
    rbx = v5495;

    // 0x141ff36b5: xor r10, r8
    r10 = t149;

    // 0x141ff36b8: imul r10, r8
    r10 = t150;

    // 0x141ff36bc: mov rcx, r10
    rcx = v5700;

    // 0x141ff36bf: shr rcx, 0x3c
    rcx = t151;

    // 0x141ff36c3: mov r11, r10
    r11 = v5700;

    // 0x141ff36c6: shr r11, 0x20
    r11 = t152;

    // 0x141ff36ca: shr r11, cl
    r11 = t153;

    // 0x141ff36cd: xor r11, r10
    r11 = t154;

    // 0x141ff36d0: imul r11, r8
    r11 = t155;

    // 0x141ff36d4: xor r11, rdi
    r11 = t156;

    // 0x141ff36e1: xor rcx, r11
    rcx = t157;

    // 0x141ff36f2: mov r10, qword ptr [rbp - 0x10]
    r10 = v3140;

    // 0x141ff3707: sub r8, rax
    r8 = t158;

    // 0x141ff370a: add r8, 0xbbf2d
    r8 = t159;

    // 0x141ff3711: imul r8, rsi
    r8 = v5801;

    // 0x141ff3715: or rcx, r9
    rcx = t160;

    // 0x141ff371d: sete cl
    rcx = t161;

    // 0x141ff3724: and ecx, r10d
    rcx = t162;

    // 0x141ff3727: mov rsi, rcx
    rsi = v5829;

    // 0x141ff3738: mov r10, rbx
    r10 = v5691;

    // 0x141ff373b: xor r10, r9
    r10 = t163;

    // 0x141ff373e: imul r10, r9
    r10 = t164;

    // 0x141ff3742: mov rcx, r10
    rcx = v5860;

    // 0x141ff3745: shr rcx, 0x3c
    rcx = t165;

    // 0x141ff3749: mov r11, r10
    r11 = v5860;

    // 0x141ff374c: shr r11, 0x20
    r11 = t166;

    // 0x141ff3750: shr r11, cl
    r11 = t167;

    // 0x141ff3753: xor r11, r10
    r11 = t168;

    // 0x141ff3756: imul r11, r9
    r11 = t169;

    // 0x141ff375a: xor r11, rdi
    r11 = t170;

    // 0x141ff375d: add r8, rax
    r8 = t171;

    // 0x141ff3760: sub r11, r8
    r11 = t172;

    // 0x141ff376d: add rax, r11
    rax = t173;

    // 0x141ff3770: imul rax, rsi
    rax = t174;

    // 0x141ff3774: add rax, r8
    rax = t175;

    // 0x141ff3781: mov r9, r14
    r9 = v5177;

    // 0x141ff3784: xor r9, r8
    r9 = t176;

    // 0x141ff3787: imul r9, r8
    r9 = t177;

    // 0x141ff378b: mov rcx, r9
    rcx = v5956;

    // 0x141ff378e: shr rcx, 0x3c
    rcx = t178;

    // 0x141ff3792: mov rdi, r9
    rdi = v5956;

    // 0x141ff3795: shr rdi, 0x20
    rdi = t179;

    // 0x141ff3799: shr rdi, cl
    rdi = t180;

    // 0x141ff37a6: mov r11, r14
    r11 = v5177;

    // 0x141ff37a9: xor r11, r10
    r11 = t181;

    // 0x141ff37ac: imul r11, r10
    r11 = t182;

    // 0x141ff37b0: mov rcx, r11
    rcx = v5996;

    // 0x141ff37b3: shr rcx, 0x3c
    rcx = t183;

    // 0x141ff37b7: mov rbx, r11
    rbx = v5996;

    // 0x141ff37ba: shr rbx, 0x20
    rbx = t184;

    // 0x141ff37be: shr rbx, cl
    rbx = t185;

    // 0x141ff37c1: xor rdi, r9
    rdi = t186;

    // 0x141ff37c4: imul rdi, r8
    rdi = t187;

    // 0x141ff37c8: xor rbx, r11
    rbx = t188;

    // 0x141ff37cb: imul rbx, r10
    rbx = t189;

    // 0x141ff37cf: xor rbx, rdi
    rbx = t190;

    // 0x141ff37dc: xor r8, rbx
    r8 = t191;

    // 0x141ff37e9: mov r10, r14
    r10 = v5177;

    // 0x141ff37ec: xor r10, r9
    r10 = t192;

    // 0x141ff37ef: imul r10, r9
    r10 = t193;

    // 0x141ff37f3: mov rcx, r10
    rcx = v6074;

    // 0x141ff37f6: shr rcx, 0x3c
    rcx = t194;

    // 0x141ff37fa: mov r11, r10
    r11 = v6074;

    // 0x141ff37fd: shr r11, 0x20
    r11 = t195;

    // 0x141ff3801: shr r11, cl
    r11 = t196;

    // 0x141ff3804: xor r11, r10
    r11 = t197;

    // 0x141ff3807: imul r11, r9
    r11 = t198;

    // 0x141ff380b: xor r11, rdi
    r11 = t199;

    // 0x141ff3818: xor r9, r11
    r9 = t200;

    // 0x141ff3825: mov r11, r14
    r11 = v5177;

    // 0x141ff3828: xor r11, r10
    r11 = t201;

    // 0x141ff382b: imul r11, r10
    r11 = t202;

    // 0x141ff382f: mov rcx, r11
    rcx = v6141;

    // 0x141ff3832: shr rcx, 0x3c
    rcx = t203;

    // 0x141ff3836: mov rbx, r11
    rbx = v6141;

    // 0x141ff3839: shr rbx, 0x20
    rbx = t204;

    // 0x141ff383d: shr rbx, cl
    rbx = t205;

    // 0x141ff3840: or r9, r8
    r9 = t206;

    // 0x141ff3843: xor rbx, r11
    rbx = t207;

    // 0x141ff3846: imul rbx, r10
    rbx = t208;

    // 0x141ff384a: xor rbx, rdi
    rbx = t209;

    // 0x141ff3857: xor rcx, rbx
    rcx = t210;

    // 0x141ff385a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3804;

    // 0x141ff386e: sub rbx, rax
    rbx = t211;

    // 0x141ff3880: or rcx, r9
    rcx = t212;

    // 0x141ff3888: sete cl
    rcx = t213;

    // 0x141ff388d: mov r11, rcx
    r11 = v6253;

    // 0x141ff389e: mov r9, r14
    r9 = v5177;

    // 0x141ff38a1: xor r9, r8
    r9 = t214;

    // 0x141ff38a4: imul r9, r8
    r9 = t215;

    // 0x141ff38a8: mov rcx, r9
    rcx = v6284;

    // 0x141ff38ab: shr rcx, 0x3c
    rcx = t216;

    // 0x141ff38af: mov rsi, r9
    rsi = v6284;

    // 0x141ff38b2: shr rsi, 0x20
    rsi = t217;

    // 0x141ff38b6: shr rsi, cl
    rsi = t218;

    // 0x141ff38b9: xor rsi, r9
    rsi = t219;

    // 0x141ff38bc: imul rsi, r8
    rsi = t220;

    // 0x141ff38c0: xor rsi, rdi
    rsi = t221;

    // 0x141ff38c7: mov rcx, rsi
    rcx = v6324;

    // 0x141ff38ca: sub rcx, rax
    rcx = t222;

    // 0x141ff38cd: sub rcx, rbx
    rcx = v6344;

    // 0x141ff38da: add r8, rcx
    r8 = t223;

    // 0x141ff38e7: mov r10, r15
    r10 = v4562;

    // 0x141ff38ea: xor r10, r9
    r10 = t224;

    // 0x141ff38ed: imul r10, r9
    r10 = t225;

    // 0x141ff38f1: mov rcx, r10
    rcx = v6381;

    // 0x141ff38f4: shr rcx, 0x3c
    rcx = t226;

    // 0x141ff38f8: mov rsi, r10
    rsi = v6381;

    // 0x141ff38fb: shr rsi, 0x20
    rsi = t227;

    // 0x141ff38ff: shr rsi, cl
    rsi = t228;

    // 0x141ff3902: xor rsi, r10
    rsi = t229;

    // 0x141ff3905: imul rsi, r9
    rsi = t230;

    // 0x141ff3909: xor rsi, rdx
    rsi = t231;

    // 0x141ff390c: mov rdi, rsi
    rdi = v6421;

    // 0x141ff3916: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4874;

    // 0x141ff391a: mov rcx, r12
    rcx = v4948;

    // 0x141ff392a: lea rdx, [rax + rbx]
    rdx = v5937;

    // 0x141ff392e: add rdx, r8
    rdx = v6474;

    // 0x141ff393b: sub r9, rdx
    r9 = t232;

    // 0x141ff3949: add rdx, r9
    rdx = v6476;

    // 0x141ff394c: mov rcx, rdi
    rcx = v6428;

    // 0x141ff394f: sub rcx, rdx
    rcx = t233;

    // 0x141ff395c: add rdx, rcx
    rdx = t234;

    // 0x141ff395f: add rax, qword ptr [rbp - 0xc8]
    rax = t235;

    // 0x141ff3966: add rax, rbx
    rax = v6539;

    // 0x141ff3969: add rax, r8
    rax = v6547;

    // 0x141ff396c: add rax, r9
    rax = v6555;

    // 0x141ff3979: add rcx, rax
    rcx = t236;

    // 0x141ff3980: add rcx, rdx
    rcx = v6573;

    // 0x141ff398c: mov r8, qword ptr [rbp - 0x80]
    r8 = v2970;

    // 0x141ff3990: mov r9, r8
    r9 = v6606;

    // 0x141ff3996: mov r12, r8
    r12 = v6606;

    // 0x141ff39a7: mov r14, rcx
    r14 = v6633;

    // 0x141ff39b5: add r14, r15
    r14 = v6646;

    // 0x141ff39bf: mov r11, r13
    r11 = v6658;

    // 0x141ff39c6: add r11, r14
    r11 = v6650;

    // 0x141ff39e3: mov rax, r11
    rax = v6671;

    // 0x141ff39e9: mov rsi, r11
    rsi = v6671;

    // 0x141ff39ec: add r11, r10
    r11 = v6695;

    // 0x141ff39ef: add rax, rax
    rax = v6699;

    // 0x141ff39f2: mov rbx, r11
    rbx = v6708;

    // 0x141ff39f5: sub r11, rax
    r11 = v6708;

    // 0x141ff3a0b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5773;

    // 0x141ff3a0f: or rdi, qword ptr [rbp - 0x58]
    rdi = t237;

    // 0x141ff3a4a: mov r9, rdx
    r9 = v6688;

    // 0x141ff3a88: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2985;

    // 0x141ff3a8f: sub r11, rcx
    r11 = t238;

    // 0x141ff3a92: add r11, r9
    r11 = t239;

    // 0x141ff3a9f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2872;

    // 0x141ff3ab3: mov r9, rdi
    r9 = v6759;

    // 0x141ff3aba: imul r11, rdi
    r11 = t240;

    // 0x141ff3abe: add r11, rcx
    r11 = t241;

    // 0x141ff3ac1: mov r8, qword ptr [rbp - 0x128]
    r8 = v3011;

    // 0x141ff3ac8: xor r14, r8
    r14 = t242;

    // 0x141ff3acb: sub r14, r11
    r14 = t243;

    // 0x141ff3ace: mov r13, qword ptr [rbp - 0xd0]
    r13 = v6225;

    // 0x141ff3ad9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2805;

    // 0x141ff3add: sub rsi, r11
    rsi = t244;

    // 0x141ff3ae0: sub rsi, r14
    rsi = v7062;

    // 0x141ff3af0: mov r15, qword ptr [rbp - 0x40]
    r15 = v2906;

    // 0x141ff3af7: mov rdx, rcx
    rdx = v7089;

    // 0x141ff3afa: sub rdx, r11
    rdx = t245;

    // 0x141ff3afd: sub rdx, r14
    rdx = v7099;

    // 0x141ff3b00: add r14, r11
    r14 = v7029;

    // 0x141ff3b03: mov rax, rsi
    rax = v7070;

    // 0x141ff3b06: mov r11, qword ptr [rbp - 0x10]
    r11 = v6253;

    // 0x141ff3b0e: sub rdx, rax
    rdx = v7107;

    // 0x141ff3b11: sub rsi, rax
    rsi = v7070;

    // 0x141ff3b14: add r14, rax
    r14 = v7115;

    // 0x141ff3b21: add rdx, r10
    rdx = t246;

    // 0x141ff3b24: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6494;

    // 0x141ff3b2c: sub rsi, rdx
    rsi = v7139;

    // 0x141ff3b2f: add r14, rdx
    r14 = v7147;

    // 0x141ff3b37: add r14, rsi
    r14 = v7179;

    // 0x141ff3b54: xor rax, r8
    rax = t247;

    // 0x141ff3b57: mov edx, dword ptr [rbp - 0xc0]
    rdx = t248;

    // 0x141ff3b5d: sub rax, rdx
    rax = t249;

    // 0x141ff3b60: imul rax, r9
    rax = t250;

    // 0x141ff3b64: add rax, rdx
    rax = t251;

    // 0x141ff3b84: mov rdx, rbx
    rdx = v6993;

    // 0x141ff3ba9: sub rcx, rax
    rcx = t252;

    // 0x141ff3bac: add rcx, rsi
    rcx = t253;

    // 0x141ff3baf: mov rbx, r11
    rbx = v7125;

    // 0x141ff3bb2: or rbx, r13
    rbx = v7054;

    // 0x141ff3bb5: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2818;

    // 0x141ff3bbc: sub rdx, rax
    rdx = t254;

    // 0x141ff3bc7: lea rsi, [rax + rdx]
    rsi = v7240;

    // 0x141ff3bcb: sub rcx, rdx
    rcx = v7322;

    // 0x141ff3bd8: add r12, rcx
    r12 = t255;

    // 0x141ff3be9: mov r11, qword ptr [rbp - 0x38]
    r11 = v4562;

    // 0x141ff3bed: mov rax, r11
    rax = v7390;

    // 0x141ff3bf0: xor rax, rdx
    rax = t256;

    // 0x141ff3bf3: imul rax, rdx
    rax = t257;

    // 0x141ff3bf7: mov rcx, rax
    rcx = v7401;

    // 0x141ff3bfa: shr rcx, 0x3c
    rcx = t258;

    // 0x141ff3bfe: mov r8, rax
    r8 = v7401;

    // 0x141ff3c01: shr r8, 0x20
    r8 = t259;

    // 0x141ff3c05: shr r8, cl
    r8 = t260;

    // 0x141ff3c08: add r12, rsi
    r12 = v7364;

    // 0x141ff3c15: xor r11, rsi
    r11 = t261;

    // 0x141ff3c18: imul r11, rsi
    r11 = t262;

    // 0x141ff3c1c: mov rcx, r11
    rcx = v7447;

    // 0x141ff3c1f: shr rcx, 0x3c
    rcx = t263;

    // 0x141ff3c23: mov r9, r11
    r9 = v7447;

    // 0x141ff3c26: shr r9, 0x20
    r9 = t264;

    // 0x141ff3c2a: shr r9, cl
    r9 = t265;

    // 0x141ff3c2d: xor eax, r8d
    rax = t266;

    // 0x141ff3c30: imul eax, edx
    rax = t267;

    // 0x141ff3c33: mov rcx, r11
    rcx = v7447;

    // 0x141ff3c36: xor ecx, r9d
    rcx = t268;

    // 0x141ff3c39: imul ecx, esi
    rcx = t269;

    // 0x141ff3c3c: xor ecx, eax
    rcx = t270;

    // 0x141ff3c3e: mov eax, ecx
    rax = t270;

    // 0x141ff3c40: xor al, 0x14
    rax = t271;

    // 0x141ff3c42: add al, 5
    rax = t272;

    // 0x141ff3c44: mov r9d, eax
    r9 = t273;

    // 0x141ff3c47: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4121;

    // 0x141ff3c4e: lea esi, [rax + rdx]
    rsi = t274;

    // 0x141ff3c51: or al, dl
    rax = t272;

    // 0x141ff3c53: mov r8d, esi
    r8 = t274;

    // 0x141ff3c56: sub sil, al
    rsi = t275;

    // 0x141ff3c59: and r9b, 0x1f
    r9 = t276;

    // 0x141ff3c5d: and r8b, 0x1f
    r8 = t277;

    // 0x141ff3c67: and sil, 0x1f
    rsi = t275;

    // 0x141ff3c6e: sbb dl, 0
    rdx = t278;

    // 0x141ff3c71: shl dl, 5
    rdx = t279;

    // 0x141ff3c74: or dl, sil
    rdx = t279;

    // 0x141ff3c77: xor cl, 0x33
    rcx = t280;

    // 0x141ff3c7a: add cl, 0xc3
    rcx = t281;

    // 0x141ff3c7d: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4119;

    // 0x141ff3c84: mov r8, r11
    r8 = v7630;

    // 0x141ff3c8a: mov ecx, edx
    rcx = t282;

    // 0x141ff3c99: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4954;

    // 0x141ff3ca0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5112;

    // 0x141ff3cab: mov rax, r8
    rax = v7644;

    // 0x141ff3cb1: add rax, rax
    rax = v7670;

    // 0x141ff3cb8: mov rdx, rcx
    rdx = v7685;

    // 0x141ff3cbb: sub rcx, rax
    rcx = v7685;

    // 0x141ff3cbe: mov rax, r8
    rax = v7644;

    // 0x141ff3cf3: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x141ff3cfa: mov r8, qword ptr [rbp - 0x50]
    r8 = v6585;

    // 0x141ff3d09: or rax, rsi
    rax = v7745;

    // 0x141ff3d39: add rax, rdx
    rax = v7817;

    // 0x141ff3d4a: sub rcx, r12
    rcx = t283;

    // 0x141ff3d52: add rcx, r12
    rcx = v7430;

    // 0x141ff3d76: mov sil, byte ptr [rbp - 2]
    rsi = t284;

    // 0x141ff3d7a: or sil, dl
    rsi = t284;

    // 0x141ff3d82: and cl, sil
    rcx = t285;

    // 0x141ff3d92: mov r8, qword ptr [rbp - 0x60]
    r8 = v2831;

    // 0x141ff3d9d: movzx r14d, cl
    r14 = t286;

    // 0x141ff3da1: or r14, rbx
    r14 = v7973;

    // 0x141ff3da4: imul r14, rdx
    r14 = t287;

    // 0x141ff3dd4: sub r9, r14
    r9 = t288;

    // 0x141ff3dd7: add r14, r12
    r14 = t289;

    // 0x141ff3dda: mov rax, qword ptr [rbp - 0x90]
    rax = v2844;

    // 0x141ff3de1: sub r12, rax
    r12 = t290;

    // 0x141ff3de4: imul r12, qword ptr [rbp - 0x28]
    r12 = t291;

    // 0x141ff3de9: add r12, rax
    r12 = t292;

    // 0x141ff3dec: mov rcx, r8
    rcx = v7959;

    // 0x141ff3def: sub rcx, r12
    rcx = t293;

    // 0x141ff3df6: add rcx, r12
    rcx = v8067;

    // 0x141ff3df9: mov rax, qword ptr [rbp - 0x68]
    rax = v3063;

    // 0x141ff3dfd: sub rax, rcx
    rax = t294;

    // 0x141ff3e00: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6253;

    // 0x141ff3e08: add rax, rcx
    rax = v8089;

    // 0x141ff3e0f: mov rax, qword ptr [rbp - 0xd8]
    rax = v6421;

    // 0x141ff3e16: sub rax, qword ptr [rbp - 0x30]
    rax = t295;

    // 0x141ff3e24: add r11, rax
    r11 = t296;

    // 0x141ff3e2a: or rdi, qword ptr [rbp - 0x58]
    rdi = v5829;

    // 0x141ff3e3c: imul rax, rdi
    rax = t297;

    // 0x141ff3e4a: add r15, rax
    r15 = t298;

    // 0x141ff3e51: sub rax, r15
    rax = v8179;

    // 0x141ff3e5e: add r13, rax
    r13 = t299;

    // 0x141ff3e65: sub rax, r13
    rax = v8197;

    // 0x141ff3e72: add rbx, rax
    rbx = t300;

    // 0x141ff3e75: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6494;

    // 0x141ff3e7d: sub rax, rbx
    rax = v8219;

    // 0x141ff3e8a: add r12, rax
    r12 = t301;

    // 0x141ff3e8d: mov rax, qword ptr [rbp - 0x80]
    rax = v2970;

    // 0x141ff3e91: sub r10, rax
    r10 = v7294;

    // 0x141ff3e98: add r10, rax
    r10 = v8261;

    // 0x141ff3e9f: mov r8, qword ptr [rbp - 0x40]
    r8 = v8022;

    // 0x141ff3ea3: sub r8, r10
    r8 = v8294;

    // 0x141ff3ea6: mov rax, qword ptr [rbp - 0x18]
    rax = v6445;

    // 0x141ff3eb8: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3441;

    // 0x141ff3ebf: imul rdi, rdx
    rdi = t302;

    // 0x141ff3ec3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8113;

    // 0x141ff3ec7: sub rdx, rcx
    rdx = t303;

    // 0x141ff3ece: sub rdi, rcx
    rdi = t304;

    // 0x141ff3ed1: sub rdi, rdx
    rdi = v8332;

    // 0x141ff3ee0: mov rcx, rax
    rcx = v8304;

    // 0x141ff3ee3: or rcx, rsi
    rcx = v8237;

    // 0x141ff3eea: add r14, r9
    r14 = v8045;

    // 0x141ff3eed: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2673;

    // 0x141ff3f02: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2857;

    // 0x141ff3f06: imul r9, rsi
    r9 = t305;

    // 0x141ff3f0e: add r9, rsi
    r9 = v8396;

    // 0x141ff3f18: mov rax, qword ptr [rbp - 0x70]
    rax = v7332;

    // 0x141ff3f1c: or rax, qword ptr [rbp - 0x28]
    rax = v6759;

    // 0x141ff3f2a: mov r14, qword ptr [rbp - 0x150]
    r14 = v2957;

    // 0x141ff3f31: imul r9, r14
    r9 = t306;

    // 0x141ff3f35: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3050;

    // 0x141ff3f3c: sub r14, rsi
    r14 = t307;

    // 0x141ff3f3f: imul rax, r14
    rax = t308;

    // 0x141ff3f43: sub r9, rsi
    r9 = t309;

    // 0x141ff3f46: sub r9, rax
    r9 = t310;

    // 0x141ff3f49: add rax, rsi
    rax = t311;

    // 0x141ff3f4c: mov r14, rsi
    r14 = v8442;

    // 0x141ff3f53: add r9, rax
    r9 = v8472;

    // 0x141ff3f56: mov rsi, r10
    rsi = v8381;

    // 0x141ff3f60: add r8, qword ptr [rbp - 0x60]
    r8 = v8275;

    // 0x141ff3f6b: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2998;

    // 0x141ff3f84: add r10, r9
    r10 = v8526;

    // 0x141ff3f98: mov r10, qword ptr [rbp - 0x158]
    r10 = v3024;

    // 0x141ff3fa7: add r9, r10
    r9 = v8559;

    // 0x141ff3fbb: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3037;

    // 0x141ff3fc2: imul r9, r10
    r9 = t312;

    // 0x141ff3fca: add r9, r10
    r9 = v8590;

    // 0x141ff3fd4: mov rax, qword ptr [rbp - 0x20]
    rax = v7907;

    // 0x141ff3fdb: mov r9, qword ptr [rbp - 0x140]
    r9 = v3774;

    // 0x141ff3fe2: or r9, rax
    r9 = v8628;

    // 0x141ff3fe5: or r9, qword ptr [rbp - 0x10]
    r9 = v8630;

    // 0x141ff3fe9: or r9, rcx
    r9 = v8637;

    // 0x141ff3fef: sub r14, rax
    r14 = v8480;

    // 0x141ff3ff2: imul r9, r14
    r9 = v8653;

    // 0x141ff3ff6: add r9, rax
    r9 = v8661;

    // 0x141ff4000: add rdx, qword ptr [rbp - 0x68]
    rdx = v8113;

    // 0x141ff4004: add rdx, rdi
    rdx = v8684;

    // 0x141ff400e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6324;

    // 0x141ff4012: add rcx, qword ptr [rbp - 0xc8]
    rcx = t313;

    // 0x141ff4023: add rax, rcx
    rax = t314;

    // 0x141ff4026: add rax, r11
    rax = v8723;

    // 0x141ff403a: imul rax, qword ptr [rbp - 0x38]
    rax = t315;

    // 0x141ff403f: add rax, qword ptr [rbp - 0x88]
    rax = t316;

    // 0x141ff4046: add rax, r15
    rax = v8756;

    // 0x141ff4049: add rax, r13
    rax = v8764;

    // 0x141ff404c: add rax, rbx
    rax = v8772;

    // 0x141ff404f: add rax, r12
    rax = v8780;

    // 0x141ff4052: add rax, qword ptr [rbp - 0x50]
    rax = t317;

    // 0x141ff4056: mov rcx, rax
    rcx = v8796;

    // 0x141ff4063: add rax, rcx
    rax = t318;

    // 0x141ff4066: mov r12, rsi
    r12 = v8494;

    // 0x141ff4070: pop rbp
    rbp = v2057;

    // 0x140498d42: mov rsp, r12
    rsp = v8816;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7191;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7877;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8373;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8406;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8486;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8507;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8538;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8569;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8600;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8665;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8692;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14005582b: mov rsi, rdx
    rsi = v8900;

    // 0x14005582e: mov rax, rcx
    rax = v8844;

    // 0x140055831: movabs rdx, 0xc9d87022f00c6780
    rdx = 0xc9d87022f00c6780;

    // 0x14005583b: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140055845: mov r10, r8
    r10 = v8850;

    // 0x140055848: imul r10, r9
    r10 = t319;

    // 0x14005584c: mov rbx, r10
    rbx = v8988;

    // 0x14005584f: shr rbx, 0x20
    rbx = t320;

    // 0x140055853: mov rcx, r10
    rcx = v8988;

    // 0x140055856: shr rcx, 0x3c
    rcx = t321;

    // 0x14005585a: shr rbx, cl
    rbx = t322;

    // 0x14005585d: xor rbx, r10
    rbx = t323;

    // 0x140055860: imul rbx, r9
    rbx = t324;

    // 0x140055864: xor rbx, r8
    rbx = t325;

    // 0x14005586a: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14005587d: imul rax, rbx
    rax = t326;

    // 0x14005588b: xor rdi, r8
    rdi = t327;

    // 0x14005588e: xor rdi, rax
    rdi = t328;

    // 0x140055891: imul rbx, rdx
    rbx = t329;

    // 0x14005589c: sub rax, rbx
    rax = t330;

    // 0x14005589f: mov rcx, rdi
    rcx = v9063;

    // 0x1400558a2: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t331;
    *(uint8_t*)0x7fff001fee4e = t332;
    *(uint8_t*)0x7fff001fee4d = t333;
    *(uint8_t*)0x7fff001fee4c = t334;
    *(uint8_t*)0x7fff001fee4b = t335;
    *(uint8_t*)0x7fff001fee4a = t336;
    *(uint8_t*)0x7fff001fee49 = t337;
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
    *(uint8_t*)0x7fff001fee77 = t338;
    *(uint8_t*)0x7fff001fee76 = t339;
    *(uint8_t*)0x7fff001fee75 = t340;
    *(uint8_t*)0x7fff001fee74 = t341;
    *(uint8_t*)0x7fff001fee73 = t342;
    *(uint8_t*)0x7fff001fee72 = t343;
    *(uint8_t*)0x7fff001fee71 = t344;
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
    *(uint8_t*)0x7fff001fee97 = t345;
    *(uint8_t*)0x7fff001fee96 = t346;
    *(uint8_t*)0x7fff001fee95 = t347;
    *(uint8_t*)0x7fff001fee94 = t348;
    *(uint8_t*)0x7fff001fee93 = t349;
    *(uint8_t*)0x7fff001fee92 = t350;
    *(uint8_t*)0x7fff001fee91 = t351;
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
    *(uint8_t*)0x7fff001feecf = t352;
    *(uint8_t*)0x7fff001feece = t353;
    *(uint8_t*)0x7fff001feecd = t354;
    *(uint8_t*)0x7fff001feecc = t355;
    *(uint8_t*)0x7fff001feecb = t356;
    *(uint8_t*)0x7fff001feeca = t357;
    *(uint8_t*)0x7fff001feec9 = t358;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t359;
    *(uint8_t*)0x7fff001fee26 = t360;
    *(uint8_t*)0x7fff001fee25 = t361;
    *(uint8_t*)0x7fff001fee24 = t362;
    *(uint8_t*)0x7fff001fee23 = t363;
    *(uint8_t*)0x7fff001fee22 = t364;
    *(uint8_t*)0x7fff001fee21 = t365;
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
    *(uint8_t*)0x7fff001fef2f = t366;
    *(uint8_t*)0x7fff001fef2e = t367;
    *(uint8_t*)0x7fff001fef2d = t368;
    *(uint8_t*)0x7fff001fef2c = t369;
    *(uint8_t*)0x7fff001fef2b = t370;
    *(uint8_t*)0x7fff001fef2a = t371;
    *(uint8_t*)0x7fff001fef29 = t372;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t373;
    *(uint8_t*)0x7fff001fef3e = t374;
    *(uint8_t*)0x7fff001fef3d = t375;
    *(uint8_t*)0x7fff001fef3c = t376;
    *(uint8_t*)0x7fff001fef3b = t377;
    *(uint8_t*)0x7fff001fef3a = t378;
    *(uint8_t*)0x7fff001fef39 = t379;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t380;
    *(uint8_t*)0x7fff001fef46 = t381;
    *(uint8_t*)0x7fff001fef45 = t382;
    *(uint8_t*)0x7fff001fef44 = t383;
    *(uint8_t*)0x7fff001fef43 = t384;
    *(uint8_t*)0x7fff001fef42 = t385;
    *(uint8_t*)0x7fff001fef41 = t386;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t387;
    *(uint8_t*)0x7fff001fef66 = t388;
    *(uint8_t*)0x7fff001fef65 = t389;
    *(uint8_t*)0x7fff001fef64 = t390;
    *(uint8_t*)0x7fff001fef63 = t391;
    *(uint8_t*)0x7fff001fef62 = t392;
    *(uint8_t*)0x7fff001fef61 = t393;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t394;
    *(uint8_t*)0x7fff001fef96 = t395;
    *(uint8_t*)0x7fff001fef95 = t396;
    *(uint8_t*)0x7fff001fef94 = t397;
    *(uint8_t*)0x7fff001fef93 = t398;
    *(uint8_t*)0x7fff001fef92 = t399;
    *(uint8_t*)0x7fff001fef91 = t400;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t401;
    *(uint8_t*)0x7fff001fef9e = t402;
    *(uint8_t*)0x7fff001fef9d = t403;
    *(uint8_t*)0x7fff001fef9c = t404;
    *(uint8_t*)0x7fff001fef9b = t405;
    *(uint8_t*)0x7fff001fef9a = t406;
    *(uint8_t*)0x7fff001fef99 = t407;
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
    *(uint8_t*)0x7fff001fefb7 = t408;
    *(uint8_t*)0x7fff001fefb6 = t409;
    *(uint8_t*)0x7fff001fefb5 = t410;
    *(uint8_t*)0x7fff001fefb4 = t411;
    *(uint8_t*)0x7fff001fefb3 = t412;
    *(uint8_t*)0x7fff001fefb2 = t413;
    *(uint8_t*)0x7fff001fefb1 = t414;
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

    // 0x14042ecd8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14257274f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142572760: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ff2d5f: push rbp
    *(uint8_t*)0x7fff001fee37 = t387;
    *(uint8_t*)0x7fff001fee36 = t388;
    *(uint8_t*)0x7fff001fee35 = t389;
    *(uint8_t*)0x7fff001fee34 = t390;
    *(uint8_t*)0x7fff001fee33 = t391;
    *(uint8_t*)0x7fff001fee32 = t392;
    *(uint8_t*)0x7fff001fee31 = t393;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ff2d6e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x83;
    *(uint8_t*)0x7fff001fed6e = 0x21;
    *(uint8_t*)0x7fff001fed6d = 0xf5;
    *(uint8_t*)0x7fff001fed6c = 0xf0;
    *(uint8_t*)0x7fff001fed6b = 0xa3;
    *(uint8_t*)0x7fff001fed6a = 0xcc;
    *(uint8_t*)0x7fff001fed69 = 0x42;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141ff2d7a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t415;
    *(uint8_t*)0x7fff001fedc6 = t416;
    *(uint8_t*)0x7fff001fedc5 = t417;
    *(uint8_t*)0x7fff001fedc4 = t418;
    *(uint8_t*)0x7fff001fedc3 = t419;
    *(uint8_t*)0x7fff001fedc2 = t420;
    *(uint8_t*)0x7fff001fedc1 = t421;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x141ff2d83: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t422;
    *(uint8_t*)0x7fff001fed06 = t423;
    *(uint8_t*)0x7fff001fed05 = t424;
    *(uint8_t*)0x7fff001fed04 = t425;
    *(uint8_t*)0x7fff001fed03 = t426;
    *(uint8_t*)0x7fff001fed02 = t427;
    *(uint8_t*)0x7fff001fed01 = t428;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x141ff2d8f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x141ff2d98: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t429;
    *(uint8_t*)0x7fff001feda6 = t430;
    *(uint8_t*)0x7fff001feda5 = t431;
    *(uint8_t*)0x7fff001feda4 = t432;
    *(uint8_t*)0x7fff001feda3 = t433;
    *(uint8_t*)0x7fff001feda2 = t434;
    *(uint8_t*)0x7fff001feda1 = t435;
    *(uint64_t*)0x7fff001feda0 = v2844;

    // 0x141ff2da7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t436;
    *(uint8_t*)0x7fff001fedbe = t437;
    *(uint8_t*)0x7fff001fedbd = t438;
    *(uint8_t*)0x7fff001fedbc = t439;
    *(uint8_t*)0x7fff001fedbb = t440;
    *(uint8_t*)0x7fff001fedba = t441;
    *(uint8_t*)0x7fff001fedb9 = t442;
    *(uint64_t*)0x7fff001fedb8 = v2857;

    // 0x141ff2dc8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc2c892197c04cd6e;

    // 0x141ff2e16: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2944;

    // 0x141ff2e25: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t443;
    *(uint8_t*)0x7fff001fece6 = t444;
    *(uint8_t*)0x7fff001fece5 = t445;
    *(uint8_t*)0x7fff001fece4 = t446;
    *(uint8_t*)0x7fff001fece3 = t447;
    *(uint8_t*)0x7fff001fece2 = t448;
    *(uint8_t*)0x7fff001fece1 = t449;
    *(uint64_t*)0x7fff001fece0 = v2957;

    // 0x141ff2e34: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2970;

    // 0x141ff2e48: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t450;
    *(uint8_t*)0x7fff001fed16 = t451;
    *(uint8_t*)0x7fff001fed15 = t452;
    *(uint8_t*)0x7fff001fed14 = t453;
    *(uint8_t*)0x7fff001fed13 = t454;
    *(uint8_t*)0x7fff001fed12 = t455;
    *(uint8_t*)0x7fff001fed11 = t456;
    *(uint64_t*)0x7fff001fed10 = v2985;

    // 0x141ff2e57: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2998;

    // 0x141ff2e66: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t457;
    *(uint8_t*)0x7fff001fed0e = t458;
    *(uint8_t*)0x7fff001fed0d = t459;
    *(uint8_t*)0x7fff001fed0c = t460;
    *(uint8_t*)0x7fff001fed0b = t461;
    *(uint8_t*)0x7fff001fed0a = t462;
    *(uint8_t*)0x7fff001fed09 = t463;
    *(uint64_t*)0x7fff001fed08 = v3011;

    // 0x141ff2e75: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3024;

    // 0x141ff2e84: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t464;
    *(uint8_t*)0x7fff001fed76 = t465;
    *(uint8_t*)0x7fff001fed75 = t466;
    *(uint8_t*)0x7fff001fed74 = t467;
    *(uint8_t*)0x7fff001fed73 = t468;
    *(uint8_t*)0x7fff001fed72 = t469;
    *(uint8_t*)0x7fff001fed71 = t470;
    *(uint64_t*)0x7fff001fed70 = v3037;

    // 0x141ff2e93: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t471;
    *(uint8_t*)0x7fff001fecee = t472;
    *(uint8_t*)0x7fff001feced = t473;
    *(uint8_t*)0x7fff001fecec = t474;
    *(uint8_t*)0x7fff001feceb = t475;
    *(uint8_t*)0x7fff001fecea = t476;
    *(uint8_t*)0x7fff001fece9 = t477;
    *(uint64_t*)0x7fff001fece8 = v3050;

    // 0x141ff2ea2: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t478;
    *(uint8_t*)0x7fff001fedce = t479;
    *(uint8_t*)0x7fff001fedcd = t480;
    *(uint8_t*)0x7fff001fedcc = t481;
    *(uint8_t*)0x7fff001fedcb = t482;
    *(uint8_t*)0x7fff001fedca = t483;
    *(uint8_t*)0x7fff001fedc9 = t484;
    *(uint64_t*)0x7fff001fedc8 = v3063;

    // 0x141ff2ea6: mov qword ptr [rsi + r13], r9
    *(uint8_t*)0x7fff001feccf = t485;
    *(uint8_t*)0x7fff001fecce = t486;
    *(uint8_t*)0x7fff001feccd = t487;
    *(uint8_t*)0x7fff001feccc = t488;
    *(uint8_t*)0x7fff001feccb = t489;
    *(uint8_t*)0x7fff001fecca = t490;
    *(uint8_t*)0x7fff001fecc9 = t491;
    *(uint64_t*)0x7fff001fecc8 = v2940;

    // 0x141ff2ec1: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xdd9d7878bf368c5;

    // 0x141ff2ec4: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141ff2ed5: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xdd9d7878bf368c6;

    // 0x141ff2edb: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2872;

    // 0x141ff2ee6: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3140;

    // 0x141ff2ef0: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2906;

    // 0x141ff2f5c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t492;
    *(uint8_t*)0x7fff001fee1e = t493;
    *(uint8_t*)0x7fff001fee1d = t494;
    *(uint8_t*)0x7fff001fee1c = t495;
    *(uint8_t*)0x7fff001fee1b = t496;
    *(uint8_t*)0x7fff001fee1a = t497;
    *(uint8_t*)0x7fff001fee19 = t498;
    *(uint64_t*)0x7fff001fee18 = v3292;

    // 0x141ff2f71: and r10d, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x141ff2f8c: cmp r11, rbx
    *(bytes<0>*)<sym> = t500;

    // 0x141ff2f8f: adc edi, r14d
    *(bytes<0>*)<sym> = t501;

    // 0x141ff2f95: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t502;
    *(uint8_t*)0x7fff001fedde = t503;
    *(uint8_t*)0x7fff001feddd = t504;
    *(uint8_t*)0x7fff001feddc = t505;
    *(uint8_t*)0x7fff001feddb = t506;
    *(uint8_t*)0x7fff001fedda = t507;
    *(uint8_t*)0x7fff001fedd9 = t508;
    *(uint64_t*)0x7fff001fedd8 = v3386;

    // 0x141ff2f99: cmp r11, rax
    *(bytes<0>*)<sym> = t509;

    // 0x141ff2f9c: sbb edi, r10d
    *(bytes<0>*)<sym> = t510;

    // 0x141ff2f9f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t511;
    *(uint8_t*)0x7fff001fedfe = t512;
    *(uint8_t*)0x7fff001fedfd = t513;
    *(uint8_t*)0x7fff001fedfc = t514;
    *(uint8_t*)0x7fff001fedfb = t515;
    *(uint8_t*)0x7fff001fedfa = t516;
    *(uint8_t*)0x7fff001fedf9 = t517;
    *(uint64_t*)0x7fff001fedf8 = v3413;

    // 0x141ff2fb0: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t518;
    *(uint8_t*)0x7fff001fecfe = t519;
    *(uint8_t*)0x7fff001fecfd = t520;
    *(uint8_t*)0x7fff001fecfc = t521;
    *(uint8_t*)0x7fff001fecfb = t522;
    *(uint8_t*)0x7fff001fecfa = t523;
    *(uint8_t*)0x7fff001fecf9 = t524;
    *(uint64_t*)0x7fff001fecf8 = v3441;

    // 0x141ff2fcb: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x7fff001feccf = t525;
    *(uint8_t*)0x7fff001fecce = t526;
    *(uint8_t*)0x7fff001feccd = t527;
    *(uint8_t*)0x7fff001feccc = t528;
    *(uint8_t*)0x7fff001feccb = t529;
    *(uint8_t*)0x7fff001fecca = t530;
    *(uint8_t*)0x7fff001fecc9 = t531;
    *(uint64_t*)0x7fff001fecc8 = v3473;

    // 0x141ff3037: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2891;

    // 0x141ff3048: mov qword ptr [r8 + rcx], rdx
    *(uint8_t*)0x7fff001feccf = t532;
    *(uint8_t*)0x7fff001fecce = t533;
    *(uint8_t*)0x7fff001feccd = t534;
    *(uint8_t*)0x7fff001feccc = t535;
    *(uint8_t*)0x7fff001feccb = t536;
    *(uint8_t*)0x7fff001fecca = t537;
    *(uint8_t*)0x7fff001fecc9 = t538;
    *(uint64_t*)0x7fff001fecc8 = v3621;

    // 0x141ff30c9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfa01ee0f9c1337ef;

    // 0x141ff30cf: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3774;

    // 0x141ff30e2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfa01ee0f9c1337f0;

    // 0x141ff30e8: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3804;

    // 0x141ff30ff: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x141ff3141: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3902;

    // 0x141ff3168: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3921;

    // 0x141ff3172: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3940;

    // 0x141ff3199: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x84;
    *(uint8_t*)0x7fff001fed96 = 0x7;
    *(uint8_t*)0x7fff001fed95 = 0x11;
    *(uint8_t*)0x7fff001fed94 = 0x7d;
    *(uint8_t*)0x7fff001fed93 = 0xa5;
    *(uint8_t*)0x7fff001fed92 = 0x59;
    *(uint8_t*)0x7fff001fed91 = 0xfc;
    *(uint64_t*)0x7fff001fed90 = v3980;

    // 0x141ff31a3: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t539;
    *(uint8_t*)0x7fff001fedee = t540;
    *(uint8_t*)0x7fff001feded = t541;
    *(uint8_t*)0x7fff001fedec = t542;
    *(uint8_t*)0x7fff001fedeb = t543;
    *(uint8_t*)0x7fff001fedea = t544;
    *(uint8_t*)0x7fff001fede9 = t545;
    *(uint64_t*)0x7fff001fede8 = v3958;

    // 0x141ff31be: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4024;

    // 0x141ff31ea: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4099;

    // 0x141ff31fb: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4121;

    // 0x141ff3207: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff320c: cmp al, cl
    *(bytes<0>*)<sym> = 0x1f;

    // 0x141ff3225: mov ecx, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x141ff3245: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4119;

    // 0x141ff3252: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4282;

    // 0x141ff3263: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4314;

    // 0x141ff327b: cmp r9, rdi
    *(bytes<0>*)<sym> = v4332;

    // 0x141ff3286: cmp r9, rdx
    *(bytes<0>*)<sym> = v4332;

    // 0x141ff32da: cmp rdi, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t547;

    // 0x141ff32e2: adc r15d, 0
    *(bytes<0>*)<sym> = t548;

    // 0x141ff32e6: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141ff32ea: adc r15d, -1
    *(bytes<0>*)<sym> = t549;

    // 0x141ff335f: cmp rdi, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x141ff3391: and eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t551;

    // 0x141ff33a6: cmp r9, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x141ff33ba: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t553;
    *(uint8_t*)0x7fff001fedfe = t554;
    *(uint8_t*)0x7fff001fedfd = t555;
    *(uint8_t*)0x7fff001fedfc = t556;
    *(uint8_t*)0x7fff001fedfb = t557;
    *(uint8_t*)0x7fff001fedfa = t558;
    *(uint8_t*)0x7fff001fedf9 = t559;
    *(uint64_t*)0x7fff001fedf8 = v4562;

    // 0x141ff33ea: cmp r10, rcx
    *(bytes<0>*)<sym> = t560;

    // 0x141ff33f5: and ecx, edi
    *(bytes<0>*)<sym> = t561;

    // 0x141ff33f7: and ecx, eax
    *(bytes<0>*)<sym> = t562;

    // 0x141ff33f9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t563;
    *(uint8_t*)0x7fff001fee1e = t564;
    *(uint8_t*)0x7fff001fee1d = t565;
    *(uint8_t*)0x7fff001fee1c = t566;
    *(uint8_t*)0x7fff001fee1b = t567;
    *(uint8_t*)0x7fff001fee1a = t568;
    *(uint8_t*)0x7fff001fee19 = t569;
    *(uint64_t*)0x7fff001fee18 = v4874;

    // 0x141ff342d: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x8;
    *(uint8_t*)0x7fff001fed4e = 0x9e;
    *(uint8_t*)0x7fff001fed4d = 0x38;
    *(uint8_t*)0x7fff001fed4c = 0xf3;
    *(uint8_t*)0x7fff001fed4b = 0x84;
    *(uint8_t*)0x7fff001fed4a = 0x13;
    *(uint8_t*)0x7fff001fed49 = 0x46;
    *(uint64_t*)0x7fff001fed48 = v4954;

    // 0x141ff34ba: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t570;
    *(uint8_t*)0x7fff001fed56 = t571;
    *(uint8_t*)0x7fff001fed55 = t572;
    *(uint8_t*)0x7fff001fed54 = t573;
    *(uint8_t*)0x7fff001fed53 = t574;
    *(uint8_t*)0x7fff001fed52 = t575;
    *(uint8_t*)0x7fff001fed51 = t576;
    *(uint64_t*)0x7fff001fed50 = v5112;

    // 0x141ff35eb: cmp r10, rcx
    *(bytes<0>*)<sym> = t577;

    // 0x141ff35f1: and eax, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x141ff36eb: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x44;

    // 0x141ff36f9: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5773;

    // 0x141ff3720: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t579;
    *(uint8_t*)0x7fff001fee2e = t579;

    // 0x141ff3724: and ecx, r10d
    *(bytes<0>*)<sym> = t580;

    // 0x141ff372a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t581;
    *(uint8_t*)0x7fff001fedde = t582;
    *(uint8_t*)0x7fff001feddd = t583;
    *(uint8_t*)0x7fff001feddc = t584;
    *(uint8_t*)0x7fff001feddb = t585;
    *(uint8_t*)0x7fff001fedda = t586;
    *(uint8_t*)0x7fff001fedd9 = t587;
    *(uint64_t*)0x7fff001fedd8 = v5829;

    // 0x141ff3875: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6225;

    // 0x141ff3890: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6253;

    // 0x141ff38c3: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t588;
    *(uint8_t*)0x7fff001fee06 = t589;
    *(uint8_t*)0x7fff001fee05 = t590;
    *(uint8_t*)0x7fff001fee04 = t591;
    *(uint8_t*)0x7fff001fee03 = t592;
    *(uint8_t*)0x7fff001fee02 = t593;
    *(uint8_t*)0x7fff001fee01 = t594;
    *(uint64_t*)0x7fff001fee00 = v6324;

    // 0x141ff390f: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t595;
    *(uint8_t*)0x7fff001fed5e = t596;
    *(uint8_t*)0x7fff001fed5d = t597;
    *(uint8_t*)0x7fff001fed5c = t598;
    *(uint8_t*)0x7fff001fed5b = t599;
    *(uint8_t*)0x7fff001fed5a = t600;
    *(uint8_t*)0x7fff001fed59 = t601;
    *(uint64_t*)0x7fff001fed58 = v6421;

    // 0x141ff391f: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6445;

    // 0x141ff3941: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6494;

    // 0x141ff3983: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t602;
    *(uint8_t*)0x7fff001fede6 = t603;
    *(uint8_t*)0x7fff001fede5 = t604;
    *(uint8_t*)0x7fff001fede4 = t605;
    *(uint8_t*)0x7fff001fede3 = t606;
    *(uint8_t*)0x7fff001fede2 = t607;
    *(uint8_t*)0x7fff001fede1 = t608;
    *(uint64_t*)0x7fff001fede0 = v6585;

    // 0x141ff3a16: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff3a53: cmp r15, r14
    *(bytes<0>*)<sym> = v6646;

    // 0x141ff3a59: cmp rdx, r14
    *(bytes<0>*)<sym> = v6688;

    // 0x141ff3a74: cmp rbx, rsi
    *(bytes<0>*)<sym> = v6743;

    // 0x141ff3ab6: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t609;
    *(uint8_t*)0x7fff001fee0e = t610;
    *(uint8_t*)0x7fff001fee0d = t611;
    *(uint8_t*)0x7fff001fee0c = t612;
    *(uint8_t*)0x7fff001fee0b = t613;
    *(uint8_t*)0x7fff001fee0a = t614;
    *(uint8_t*)0x7fff001fee09 = t615;
    *(uint64_t*)0x7fff001fee08 = v6759;

    // 0x141ff3b57: mov edx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t616;

    // 0x141ff3bc3: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7332;

    // 0x141ff3c2d: xor eax, r8d
    *(bytes<0>*)<sym> = t617;

    // 0x141ff3c30: imul eax, edx
    *(bytes<0>*)<sym> = t618;

    // 0x141ff3c36: xor ecx, r9d
    *(bytes<0>*)<sym> = t619;

    // 0x141ff3c39: imul ecx, esi
    *(bytes<0>*)<sym> = t620;

    // 0x141ff3c3c: xor ecx, eax
    *(bytes<0>*)<sym> = t621;

    // 0x141ff3c44: mov r9d, eax
    *(bytes<0>*)<sym> = t622;

    // 0x141ff3c4e: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t622;

    // 0x141ff3c61: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ff3c6b: cmp r8b, sil
    *(bytes<0>*)<sym> = t623;

    // 0x141ff3c8a: mov ecx, edx
    *(bytes<0>*)<sym> = t624;

    // 0x141ff3ca7: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = t625;
    *(uint8_t*)0x7fff001ff00e = t626;
    *(uint8_t*)0x7fff001ff00d = t627;
    *(uint8_t*)0x7fff001ff00c = t628;
    *(uint8_t*)0x7fff001ff00b = t629;
    *(uint8_t*)0x7fff001ff00a = t630;
    *(uint8_t*)0x7fff001ff009 = t631;
    *(uint64_t*)0x7fff001ff008 = v7655;

    // 0x141ff3cdd: cmp rdx, qword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = v7715;

    // 0x141ff3ced: cmp rdx, rsi
    *(bytes<0>*)<sym> = v7715;

    // 0x141ff3cfe: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t632;
    *(uint8_t*)0x7fff001fee46 = t633;
    *(uint8_t*)0x7fff001fee45 = t634;
    *(uint8_t*)0x7fff001fee44 = t635;
    *(uint8_t*)0x7fff001fee43 = t636;
    *(uint8_t*)0x7fff001fee42 = t637;
    *(uint8_t*)0x7fff001fee41 = t638;
    *(uint64_t*)0x7fff001fee40 = v7770;

    // 0x141ff3d01: mov qword ptr [rdi + 8], r14
    *(uint8_t*)0x7fff001fee4f = t639;
    *(uint8_t*)0x7fff001fee4e = t640;
    *(uint8_t*)0x7fff001fee4d = t641;
    *(uint8_t*)0x7fff001fee4c = t642;
    *(uint8_t*)0x7fff001fee4b = t643;
    *(uint8_t*)0x7fff001fee4a = t644;
    *(uint8_t*)0x7fff001fee49 = t645;
    *(uint64_t*)0x7fff001fee48 = v7191;

    // 0x141ff3d55: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t646;
    *(uint8_t*)0x7fff001fee76 = t647;
    *(uint8_t*)0x7fff001fee75 = t648;
    *(uint8_t*)0x7fff001fee74 = t649;
    *(uint8_t*)0x7fff001fee73 = t650;
    *(uint8_t*)0x7fff001fee72 = t651;
    *(uint8_t*)0x7fff001fee71 = t652;
    *(uint64_t*)0x7fff001fee70 = v7877;

    // 0x141ff3d6d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7907;

    // 0x141ff3d9d: movzx r14d, cl
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x141ff3dd0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8022;

    // 0x141ff3e0b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t655;
    *(uint8_t*)0x7fff001fedce = t656;
    *(uint8_t*)0x7fff001fedcd = t657;
    *(uint8_t*)0x7fff001fedcc = t658;
    *(uint8_t*)0x7fff001fedcb = t659;
    *(uint8_t*)0x7fff001fedca = t660;
    *(uint8_t*)0x7fff001fedc9 = t661;
    *(uint64_t*)0x7fff001fedc8 = v8113;

    // 0x141ff3e2e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t662;
    *(uint8_t*)0x7fff001fedfe = t663;
    *(uint8_t*)0x7fff001fedfd = t664;
    *(uint8_t*)0x7fff001fedfc = t665;
    *(uint8_t*)0x7fff001fedfb = t585;
    *(uint8_t*)0x7fff001fedfa = t586;
    *(uint8_t*)0x7fff001fedf9 = t587;
    *(uint64_t*)0x7fff001fedf8 = v8159;

    // 0x141ff3e9b: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8275;

    // 0x141ff3ef4: mov qword ptr [r10 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = t666;
    *(uint8_t*)0x7fff001fee8e = t667;
    *(uint8_t*)0x7fff001fee8d = t668;
    *(uint8_t*)0x7fff001fee8c = t669;
    *(uint8_t*)0x7fff001fee8b = t670;
    *(uint8_t*)0x7fff001fee8a = t671;
    *(uint8_t*)0x7fff001fee89 = t672;
    *(uint64_t*)0x7fff001fee88 = v8373;

    // 0x141ff3f11: mov qword ptr [r10 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t673;
    *(uint8_t*)0x7fff001feece = t674;
    *(uint8_t*)0x7fff001feecd = t675;
    *(uint8_t*)0x7fff001feecc = t676;
    *(uint8_t*)0x7fff001feecb = t677;
    *(uint8_t*)0x7fff001feeca = t678;
    *(uint8_t*)0x7fff001feec9 = t679;
    *(uint64_t*)0x7fff001feec8 = v8406;

    // 0x141ff3f59: mov qword ptr [r10 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t680;
    *(uint8_t*)0x7fff001fef2e = t681;
    *(uint8_t*)0x7fff001fef2d = t682;
    *(uint8_t*)0x7fff001fef2c = t683;
    *(uint8_t*)0x7fff001fef2b = t684;
    *(uint8_t*)0x7fff001fef2a = t685;
    *(uint8_t*)0x7fff001fef29 = t686;
    *(uint64_t*)0x7fff001fef28 = v8486;

    // 0x141ff3f64: mov qword ptr [r10 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8507;

    // 0x141ff3f87: mov qword ptr [rsi + 0x108], r10
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8538;

    // 0x141ff3faa: mov qword ptr [rsi + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8569;

    // 0x141ff3fcd: mov qword ptr [rsi + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t687;
    *(uint8_t*)0x7fff001fef96 = t688;
    *(uint8_t*)0x7fff001fef95 = t689;
    *(uint8_t*)0x7fff001fef94 = t690;
    *(uint8_t*)0x7fff001fef93 = t691;
    *(uint8_t*)0x7fff001fef92 = t692;
    *(uint8_t*)0x7fff001fef91 = t693;
    *(uint64_t*)0x7fff001fef90 = v8600;

    // 0x141ff3ff9: mov qword ptr [rsi + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t694;
    *(uint8_t*)0x7fff001fef9e = t695;
    *(uint8_t*)0x7fff001fef9d = t696;
    *(uint8_t*)0x7fff001fef9c = t697;
    *(uint8_t*)0x7fff001fef9b = t698;
    *(uint8_t*)0x7fff001fef9a = t699;
    *(uint8_t*)0x7fff001fef99 = t700;
    *(uint64_t*)0x7fff001fef98 = v8665;

    // 0x141ff4007: mov qword ptr [rsi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t701;
    *(uint8_t*)0x7fff001fefb6 = t702;
    *(uint8_t*)0x7fff001fefb5 = t703;
    *(uint8_t*)0x7fff001fefb4 = t704;
    *(uint8_t*)0x7fff001fefb3 = t705;
    *(uint8_t*)0x7fff001fefb2 = t706;
    *(uint8_t*)0x7fff001fefb1 = t707;
    *(uint64_t*)0x7fff001fefb0 = v8692;

    // 0x141ff4029: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t708;
    *(uint8_t*)0x7fff001fefde = t709;
    *(uint8_t*)0x7fff001fefdd = t710;
    *(uint8_t*)0x7fff001fefdc = t711;
    *(uint8_t*)0x7fff001fefdb = t712;
    *(uint8_t*)0x7fff001fefda = t713;
    *(uint8_t*)0x7fff001fefd9 = t714;
    *(uint64_t*)0x7fff001fefd8 = v8731;

    // 0x140498d45: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x8d;
    *(uint64_t*)0x7fff001fee38 = 0x140498d4a;

    // 0x140498d52: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x8d;
    *(uint64_t*)0x7fff001feff8 = 0x140498d56;

    // 0x140055822: push r14
    *(uint8_t*)0x7fff001feff7 = t715;
    *(uint8_t*)0x7fff001feff6 = t716;
    *(uint8_t*)0x7fff001feff5 = t717;
    *(uint8_t*)0x7fff001feff4 = t718;
    *(uint8_t*)0x7fff001feff3 = t719;
    *(uint8_t*)0x7fff001feff2 = t720;
    *(uint8_t*)0x7fff001feff1 = t721;
    *(uint64_t*)0x7fff001feff0 = v8856;

    // 0x140055824: push rsi
    *(uint8_t*)0x7fff001fefef = t722;
    *(uint8_t*)0x7fff001fefee = t723;
    *(uint8_t*)0x7fff001fefed = t724;
    *(uint8_t*)0x7fff001fefec = t725;
    *(uint8_t*)0x7fff001fefeb = t726;
    *(uint8_t*)0x7fff001fefea = t727;
    *(uint8_t*)0x7fff001fefe9 = t728;
    *(uint64_t*)0x7fff001fefe8 = v8864;

    // 0x140055825: push rdi
    *(uint8_t*)0x7fff001fefe7 = t729;
    *(uint8_t*)0x7fff001fefe6 = t730;
    *(uint8_t*)0x7fff001fefe5 = t731;
    *(uint8_t*)0x7fff001fefe4 = t732;
    *(uint8_t*)0x7fff001fefe3 = t733;
    *(uint8_t*)0x7fff001fefe2 = t734;
    *(uint8_t*)0x7fff001fefe1 = t735;
    *(uint64_t*)0x7fff001fefe0 = v8896;

    // 0x140055826: push rbx
    *(uint8_t*)0x7fff001fefdf = t736;
    *(uint8_t*)0x7fff001fefde = t737;
    *(uint8_t*)0x7fff001fefdd = t738;
    *(uint8_t*)0x7fff001fefdc = t739;
    *(uint8_t*)0x7fff001fefdb = t740;
    *(uint8_t*)0x7fff001fefda = t741;
    *(uint8_t*)0x7fff001fefd9 = t742;
    *(uint64_t*)0x7fff001fefd8 = v8894;

    // 0x140055867: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff03f = t743;
    *(uint8_t*)0x7fff001ff03e = t744;
    *(uint8_t*)0x7fff001ff03d = t745;
    *(uint8_t*)0x7fff001ff03c = t746;
    *(uint8_t*)0x7fff001ff03b = t747;
    *(uint8_t*)0x7fff001ff03a = t748;
    *(uint8_t*)0x7fff001ff039 = t749;
    *(uint64_t*)0x7fff001ff038 = v8980;

    // 0x1400558a2: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x5;
    *(uint8_t*)0x7fff001fefa9 = 0x58;
    *(uint64_t*)0x7fff001fefa8 = 0x1400558a4;

    // 0x58166298ff652bd8: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t750;
    *(uint8_t*)0x58166298ff652bd8 = t750;

    // 0x58166298ff652bda: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t751;
    *(uint8_t*)0x58166298ff652bd8 = t751;

    // 0x58166298ff652bdc: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t752;
    *(uint8_t*)0x58166298ff652bd8 = t752;

    // 0x58166298ff652bde: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t753;
    *(uint8_t*)0x58166298ff652bd8 = t753;

    // 0x58166298ff652be0: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t754;
    *(uint8_t*)0x58166298ff652bd8 = t754;

    // 0x58166298ff652be2: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t755;
    *(uint8_t*)0x58166298ff652bd8 = t755;

    // 0x58166298ff652be4: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t756;
    *(uint8_t*)0x58166298ff652bd8 = t756;

    // 0x58166298ff652be6: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t757;
    *(uint8_t*)0x58166298ff652bd8 = t757;

    // 0x58166298ff652be8: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t758;
    *(uint8_t*)0x58166298ff652bd8 = t758;

    // 0x58166298ff652bea: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t759;
    *(uint8_t*)0x58166298ff652bd8 = t759;

    // 0x58166298ff652bec: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t760;
    *(uint8_t*)0x58166298ff652bd8 = t760;

    // 0x58166298ff652bee: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t761;
    *(uint8_t*)0x58166298ff652bd8 = t761;

    // 0x58166298ff652bf0: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t762;
    *(uint8_t*)0x58166298ff652bd8 = t762;

    // 0x58166298ff652bf2: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t763;
    *(uint8_t*)0x58166298ff652bd8 = t763;

    // 0x58166298ff652bf4: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t764;
    *(uint8_t*)0x58166298ff652bd8 = t764;

    // 0x58166298ff652bf6: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t765;
    *(uint8_t*)0x58166298ff652bd8 = t765;

    // 0x58166298ff652bf8: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t766;
    *(uint8_t*)0x58166298ff652bd8 = t766;

    // 0x58166298ff652bfa: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t767;
    *(uint8_t*)0x58166298ff652bd8 = t767;

    // 0x58166298ff652bfc: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t768;
    *(uint8_t*)0x58166298ff652bd8 = t768;

    // 0x58166298ff652bfe: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t769;
    *(uint8_t*)0x58166298ff652bd8 = t769;

    // 0x58166298ff652c00: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t770;
    *(uint8_t*)0x58166298ff652bd8 = t770;

    // 0x58166298ff652c02: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t771;
    *(uint8_t*)0x58166298ff652bd8 = t771;

    // 0x58166298ff652c04: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t772;
    *(uint8_t*)0x58166298ff652bd8 = t772;

    // 0x58166298ff652c06: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t773;
    *(uint8_t*)0x58166298ff652bd8 = t773;

    // 0x58166298ff652c08: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t774;
    *(uint8_t*)0x58166298ff652bd8 = t774;

    // 0x58166298ff652c0a: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t775;
    *(uint8_t*)0x58166298ff652bd8 = t775;

    // 0x58166298ff652c0c: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t776;
    *(uint8_t*)0x58166298ff652bd8 = t776;

    // 0x58166298ff652c0e: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t777;
    *(uint8_t*)0x58166298ff652bd8 = t777;

    // 0x58166298ff652c10: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t778;
    *(uint8_t*)0x58166298ff652bd8 = t778;

    // 0x58166298ff652c12: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t779;
    *(uint8_t*)0x58166298ff652bd8 = t779;

    // 0x58166298ff652c14: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t780;
    *(uint8_t*)0x58166298ff652bd8 = t780;

    // 0x58166298ff652c16: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t781;
    *(uint8_t*)0x58166298ff652bd8 = t781;

    // 0x58166298ff652c18: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t782;
    *(uint8_t*)0x58166298ff652bd8 = t782;

    // 0x58166298ff652c1a: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t783;
    *(uint8_t*)0x58166298ff652bd8 = t783;

    // 0x58166298ff652c1c: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t784;
    *(uint8_t*)0x58166298ff652bd8 = t784;

    // 0x58166298ff652c1e: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t785;
    *(uint8_t*)0x58166298ff652bd8 = t785;

    // 0x58166298ff652c20: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t786;
    *(uint8_t*)0x58166298ff652bd8 = t786;

    // 0x58166298ff652c22: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t787;
    *(uint8_t*)0x58166298ff652bd8 = t787;

    // 0x58166298ff652c24: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t788;
    *(uint8_t*)0x58166298ff652bd8 = t788;

    // 0x58166298ff652c26: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t789;
    *(uint8_t*)0x58166298ff652bd8 = t789;

    // 0x58166298ff652c28: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t790;
    *(uint8_t*)0x58166298ff652bd8 = t790;

    // 0x58166298ff652c2a: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t791;
    *(uint8_t*)0x58166298ff652bd8 = t791;

    // 0x58166298ff652c2c: add byte ptr [rax], al
    *(uint8_t*)0x58166298ff652bd8 = t792;
    *(uint8_t*)0x58166298ff652bd8 = t792;
```
