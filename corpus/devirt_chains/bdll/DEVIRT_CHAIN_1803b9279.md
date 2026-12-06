# Devirtualized pseudocode — chain bdll_1803b9279

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b9279` |
| seed | `0x16bd5f9edd6130da` |
| insns_emulated | `1375` |
| expected_insns | `1314` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1804003c1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1187 |
| raw mem_writes | 1719 |
| stmts after lifting | 2906 |
| constant-only writes before fold | 1758 |
| constant-only writes after fold  | 1758 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 1046 |
| CSE duplicate RHS avoided | 39 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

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
    t1 = concat(extract<63:8>(v2059), 0x1)
    t2 = (v3370 - v3078)
    t3 = (v3383 + v3363)
    t4 = (v3401 + v3393)
    t5 = (v3455 - v3391)
    t6 = (v3738 >> 0x23)
    t7 = (0xc + v3736)
    t8 = (v3747 & v3749)
    t9 = zext<?>(v3766)
   t10 = (v3767 << 0x23)
   t11 = (v3775 | v3751)
   t12 = (v2905 - v3782)
   t13 = (v4754 ^ v4750)
   t14 = (v4756 * v4750)
   t15 = (v4767 >> 0x3c)
   t16 = (v4776 >> 0x20)
   t17 = (v4778 >> (zext<64>(extract<7:0>(v4769)) & 0x3f))
   t18 = (v4785 ^ v4763)
   t19 = (v4796 * v4750)
   t20 = (v4809 ^ v4807)
   t21 = (v4811 * v4807)
   t22 = (v4822 >> 0x3c)
   t23 = (v4831 >> 0x20)
   t24 = (v4833 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t25 = (v4840 ^ v4818)
   t26 = (v4847 * v4807)
   t27 = (v4803 ^ v4854)
   t28 = (v4865 ^ v4858)
   t29 = (v4889 ^ v4887)
   t30 = (v4891 * v4887)
   t31 = (v4902 >> 0x3c)
   t32 = (v4911 >> 0x20)
   t33 = (v4913 >> (zext<64>(extract<7:0>(v4904)) & 0x3f))
   t34 = (v4920 ^ v4898)
   t35 = (v4927 * v4887)
   t36 = (v4934 ^ v4854)
   t37 = (v4947 ^ v4945)
   t38 = (v4949 * v4945)
   t39 = (v4960 >> 0x3c)
   t40 = (v4969 >> 0x20)
   t41 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t42 = (v4985 ^ v4938)
   t43 = (v4978 ^ v4956)
   t44 = (v5007 * v4945)
   t45 = (v5014 ^ v4854)
   t46 = (v5025 ^ v5018)
   t47 = (v5102 | v4874)
   t48 = (v5104 | v5034)
   t49 = concat(0x0, ((v5116 == 1) ? 0x1 : 0x0))
   t50 = (v5144 ^ v5142)
   t51 = (v5146 * v5142)
   t52 = (v5157 >> 0x3c)
   t53 = (v5166 >> 0x20)
   t54 = (v5168 >> (zext<64>(extract<7:0>(v5159)) & 0x3f))
   t55 = (v5175 ^ v5153)
   t56 = (v5182 * v5142)
   t57 = (v5189 ^ v4854)
   t58 = (v5250 + v5242)
   t59 = (v5264 ^ v5260)
   t60 = (v5266 * v5260)
   t61 = (v5277 >> 0x3c)
   t62 = (v5286 >> 0x20)
   t63 = (v5288 >> (zext<64>(extract<7:0>(v5279)) & 0x3f))
   t64 = (v5304 ^ v5302)
   t65 = (v5306 * v5302)
   t66 = (v5317 >> 0x3c)
   t67 = (v5326 >> 0x20)
   t68 = (v5328 >> (zext<64>(extract<7:0>(v5319)) & 0x3f))
   t69 = (v5295 ^ v5273)
   t70 = (v5342 * v5260)
   t71 = (v5335 ^ v5313)
   t72 = (v5353 * v5302)
   t73 = (v5360 ^ v5349)
   t74 = (v5371 ^ v5364)
   t75 = (v5382 ^ v5380)
   t76 = (v5384 * v5380)
   t77 = (v5395 >> 0x3c)
   t78 = (v5404 >> 0x20)
   t79 = (v5406 >> (zext<64>(extract<7:0>(v5397)) & 0x3f))
   t80 = (v5413 ^ v5391)
   t81 = (v5420 * v5380)
   t82 = (v5427 ^ v5349)
   t83 = (v5438 ^ v5431)
   t84 = (v5440 | v5373)
   t85 = concat(extract<63:8>(v5373), ((v5513 == 1) ? 0x1 : 0x0))
   t86 = concat(extract<63:8>(v5373), 0x0)
   t87 = (v5526 ^ v5524)
   t88 = (v5528 * v5524)
   t89 = (v5539 >> 0x3c)
   t90 = (v5548 >> 0x20)
   t91 = (v5550 >> (zext<64>(extract<7:0>(v5541)) & 0x3f))
   t92 = (v5557 ^ v5535)
   t93 = (v5564 * v5524)
   t94 = (v5571 ^ v5349)
   t95 = concat(0x0, ((v5597 == 1) ? 0x1 : 0x0))
   t96 = (v5612 ^ v5610)
   t97 = (v5614 * v5610)
   t98 = (v5625 >> 0x3c)
   t99 = (v5634 >> 0x20)
  t100 = (v5636 >> (zext<64>(extract<7:0>(v5627)) & 0x3f))
  t101 = (v5643 ^ v5621)
  t102 = (v5650 * v5610)
  t103 = (v5657 ^ v5349)
  t104 = (v5684 + v5676)
  t105 = zext<?>(v6326)
  t106 = zext<?>(v6334)
  t107 = zext<?>(v6369)
  t108 = zext<?>(v6372)
  t109 = zext<?>(v6380)
  t110 = (v6406 >> 0x1c)
  t111 = zext<?>(v6415)
  t112 = zext<?>(v6418)
  t113 = zext<?>(v6426)
  t114 = zext<?>(v6429)
  t115 = concat(0x0, (((~(v6463) & ~(v6467)) == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v6481)
  t117 = zext<?>(v6497)
  t118 = zext<?>(v6506)
  t119 = (v6498 << 0x1c)
  t120 = (v6300 >> 0x38)
  t121 = concat(0x0, extract<7:0>(v6537))
  t122 = concat(extract<63:8>(v6507), (((~(v6596) & ~(v6600)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v6604)
  t124 = zext<?>(v6613)
  t125 = concat(extract<63:8>(v6482), ((v6627 == 1) ? 0x1 : 0x0))
  t126 = concat(0x0, ((((~(v6463) & ~(v6467)) == 1) ? 0x1 : 0x0) & ((v6627 == 1) ? 0x1 : 0x0)))
  t127 = concat(0x0, (((((~(v6463) & ~(v6467)) == 1) ? 0x1 : 0x0) & ((v6627 == 1) ? 0x1 : 0x0)) | (((~(v6596) & ~(v6600)) == 1) ? 0x1 : 0x0)))
  t128 = concat(0x0, ((((((~(v6463) & ~(v6467)) == 1) ? 0x1 : 0x0) & ((v6627 == 1) ? 0x1 : 0x0)) | (((~(v6596) & ~(v6600)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6537)))
  t129 = concat(0x0, (extract<7:0>(v6537) - ((((((~(v6463) & ~(v6467)) == 1) ? 0x1 : 0x0) & ((v6627 == 1) ? 0x1 : 0x0)) | (((~(v6596) & ~(v6600)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6537))))
  t130 = (v6677 & v6521)
  t131 = zext<?>(v6687)
  t132 = (v6688 << 0x38)
  t133 = (v6679 | v6690)
  t134 = (v6726 | v4867)
  t135 = (v6728 | v4987)
  t136 = concat(0x0, ((v6809 == 0) ? 0x1 : 0x0))
  t137 = (v6860 + v2794)
  t138 = (v6880 + v6872)
  t139 = (v7005 - v6995)
  t140 = (v7020 + v7012)
  t141 = concat(0x0, (((v6809 == 0) ? 0x1 : 0x0) | 0x1))
  t142 = concat(0x0, (0x3b & (((v6809 == 0) ? 0x1 : 0x0) | 0x1)))
  t143 = zext<?>(v7104)
  t144 = (v2970 + v6748)
  t145 = (v7209 * v7202)
  t146 = (v6748 + v3026)
  t147 = (v7215 - v7211)
  t148 = (v7211 + v6841)
  t149 = (v6697 - v7266)
  t150 = (v7316 - v7309)
  t151 = (v7326 + v7318)
  t152 = (v7328 * v7202)
  t153 = (v7349 - v7336)
  t154 = (v7365 + v7357)
  t155 = (v7336 + v7309)
  t156 = (v7383 + v7375)
  t157 = (v7416 + v3391)
  t158 = (v7418 - v2880)
  t159 = (v7441 * v7426)
  t160 = (v7450 + v3331)
  t161 = (v7473 - v7475)
  t162 = (v7477 * v7202)
  t163 = zext<?>(v7491)
  t164 = (v7492 - v7475)
  t165 = (v7494 - v7485)
  t166 = (v7485 + v7475)
  t167 = zext<?>(v7982)
  t168 = zext<?>(v8103)
  t169 = zext<?>(v8314)
  t170 = zext<?>(v8345)
  t171 = zext<?>(v8376)
  t172 = zext<?>(v8437)
  t173 = zext<?>(v8468)
  t174 = zext<?>(v8589)
  t175 = (v8814 ^ v8812)
  t176 = (v8816 * v8812)
  t177 = (v8827 >> 0x3c)
  t178 = (v8836 >> 0x20)
  t179 = (v8838 >> (zext<64>(extract<7:0>(v8829)) & 0x3f))
  t180 = (v8854 ^ v8852)
  t181 = (v8856 * v8852)
  t182 = (v8867 >> 0x3c)
  t183 = (v8876 >> 0x20)
  t184 = (v8878 >> (zext<64>(extract<7:0>(v8869)) & 0x3f))
  t185 = (v8845 ^ v8823)
  t186 = (v8892 * v8812)
  t187 = (v8885 ^ v8863)
  t188 = (v8903 * v8852)
  t189 = (v8899 ^ v8910)
  t190 = (v8921 + v8914)
  t191 = (v8933 ^ v8931)
  t192 = (v8935 * v8931)
  t193 = (v8946 >> 0x3c)
  t194 = (v8955 >> 0x20)
  t195 = (v8957 >> (zext<64>(extract<7:0>(v8948)) & 0x3f))
  t196 = (v8964 ^ v8942)
  t197 = (v8971 * v8931)
  t198 = (v8978 ^ v8910)
  t199 = (v8989 ^ v8982)
  t200 = (v9000 ^ v8998)
  t201 = (v9002 * v8998)
  t202 = (v9013 >> 0x3c)
  t203 = (v9022 >> 0x20)
  t204 = (v9024 >> (zext<64>(extract<7:0>(v9015)) & 0x3f))
  t205 = (v9031 ^ v9009)
  t206 = (v9038 * v8998)
  t207 = (v9045 ^ v8910)
  t208 = (v9056 ^ v9049)
  t209 = (v9058 | v8991)
  t210 = concat(0x0, ((v9077 == 1) ? 0x1 : 0x0))
  t211 = (v8806 ^ v9081)
  t212 = (v9083 * v9081)
  t213 = (v9094 >> 0x3c)
  t214 = (v9103 >> 0x20)
  t215 = (v9105 >> (zext<64>(extract<7:0>(v9096)) & 0x3f))
  t216 = (v9112 ^ v9090)
  t217 = (v9119 * v9081)
  t218 = (v9126 ^ v8910)
  t219 = concat(0x0, ((v9152 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v9156)
  t221 = (v9157 * v8923)
  t222 = (v9168 + v9164)
  t223 = (v9206 - v9164)
  t224 = (v9556 - v9164)
  t225 = (v9563 - v9216)
  t226 = (v9579 + v9571)
  t227 = (v9216 + v9170)
  t228 = (v9597 + v9589)
  t229 = -(v9619)
  t230 = (v9638 + v9619)
  t231 = (v9706 + v9170)
  t232 = (v9749 + v9611)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2050)
  t241 = extract<55:48>(v2050)
  t242 = extract<47:40>(v2050)
  t243 = extract<39:32>(v2050)
  t244 = extract<31:24>(v2050)
  t245 = extract<23:16>(v2050)
  t246 = extract<15:8>(v2050)
  t247 = extract<63:56>(v2056)
  t248 = extract<55:48>(v2056)
  t249 = extract<47:40>(v2056)
  t250 = extract<39:32>(v2056)
  t251 = extract<31:24>(v2056)
  t252 = extract<23:16>(v2056)
  t253 = extract<15:8>(v2056)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2049)
  t262 = extract<55:48>(v2049)
  t263 = extract<47:40>(v2049)
  t264 = extract<39:32>(v2049)
  t265 = extract<31:24>(v2049)
  t266 = extract<23:16>(v2049)
  t267 = extract<15:8>(v2049)
  t268 = extract<63:56>(v2055)
  t269 = extract<55:48>(v2055)
  t270 = extract<47:40>(v2055)
  t271 = extract<39:32>(v2055)
  t272 = extract<31:24>(v2055)
  t273 = extract<23:16>(v2055)
  t274 = extract<15:8>(v2055)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2051)
  t283 = extract<55:48>(v2051)
  t284 = extract<47:40>(v2051)
  t285 = extract<39:32>(v2051)
  t286 = extract<31:24>(v2051)
  t287 = extract<23:16>(v2051)
  t288 = extract<15:8>(v2051)
  t289 = extract<63:56>(v2247)
  t290 = extract<55:48>(v2247)
  t291 = extract<47:40>(v2247)
  t292 = extract<39:32>(v2247)
  t293 = extract<31:24>(v2247)
  t294 = extract<23:16>(v2247)
  t295 = extract<15:8>(v2247)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = extract<63:56>(v2807)
  t318 = extract<55:48>(v2807)
  t319 = extract<47:40>(v2807)
  t320 = extract<39:32>(v2807)
  t321 = extract<31:24>(v2807)
  t322 = extract<23:16>(v2807)
  t323 = extract<15:8>(v2807)
  t324 = extract<63:56>(v2970)
  t325 = extract<55:48>(v2970)
  t326 = extract<47:40>(v2970)
  t327 = extract<39:32>(v2970)
  t328 = extract<31:24>(v2970)
  t329 = extract<23:16>(v2970)
  t330 = extract<15:8>(v2970)
  t331 = extract<63:56>(v2985)
  t332 = extract<55:48>(v2985)
  t333 = extract<47:40>(v2985)
  t334 = extract<39:32>(v2985)
  t335 = extract<31:24>(v2985)
  t336 = extract<23:16>(v2985)
  t337 = extract<15:8>(v2985)
  t338 = extract<63:56>(v2998)
  t339 = extract<55:48>(v2998)
  t340 = extract<47:40>(v2998)
  t341 = extract<39:32>(v2998)
  t342 = extract<31:24>(v2998)
  t343 = extract<23:16>(v2998)
  t344 = extract<15:8>(v2998)
  t345 = extract<63:56>(v3013)
  t346 = extract<55:48>(v3013)
  t347 = extract<47:40>(v3013)
  t348 = extract<39:32>(v3013)
  t349 = extract<31:24>(v3013)
  t350 = extract<23:16>(v3013)
  t351 = extract<15:8>(v3013)
  t352 = extract<63:56>(v3026)
  t353 = extract<55:48>(v3026)
  t354 = extract<47:40>(v3026)
  t355 = extract<39:32>(v3026)
  t356 = extract<31:24>(v3026)
  t357 = extract<23:16>(v3026)
  t358 = extract<15:8>(v3026)
  t359 = extract<63:56>(v3039)
  t360 = extract<55:48>(v3039)
  t361 = extract<47:40>(v3039)
  t362 = extract<39:32>(v3039)
  t363 = extract<31:24>(v3039)
  t364 = extract<23:16>(v3039)
  t365 = extract<15:8>(v3039)
  t366 = extract<63:56>(v3011)
  t367 = extract<55:48>(v3011)
  t368 = extract<47:40>(v3011)
  t369 = extract<39:32>(v3011)
  t370 = extract<31:24>(v3011)
  t371 = extract<23:16>(v3011)
  t372 = extract<15:8>(v3011)
  t373 = extract<63:56>(v3391)
  t374 = extract<55:48>(v3391)
  t375 = extract<47:40>(v3391)
  t376 = extract<39:32>(v3391)
  t377 = extract<31:24>(v3391)
  t378 = extract<23:16>(v3391)
  t379 = extract<15:8>(v3391)
  t380 = (v3751 - 0xc)
  t381 = (extract<31:0>(v3740) + zext<?>(v3760))
  t382 = extract<63:56>(v4867)
  t383 = extract<55:48>(v4867)
  t384 = extract<47:40>(v4867)
  t385 = extract<39:32>(v4867)
  t386 = extract<31:24>(v4867)
  t387 = extract<23:16>(v4867)
  t388 = extract<15:8>(v4867)
  t389 = extract<63:56>(v4987)
  t390 = extract<55:48>(v4987)
  t391 = extract<47:40>(v4987)
  t392 = extract<39:32>(v4987)
  t393 = extract<31:24>(v4987)
  t394 = extract<23:16>(v4987)
  t395 = extract<15:8>(v4987)
  t396 = extract<63:56>(v5027)
  t397 = extract<55:48>(v5027)
  t398 = extract<47:40>(v5027)
  t399 = extract<39:32>(v5027)
  t400 = extract<31:24>(v5027)
  t401 = extract<23:16>(v5027)
  t402 = extract<15:8>(v5027)
  t403 = extract<63:56>(v5193)
  t404 = extract<55:48>(v5193)
  t405 = extract<47:40>(v5193)
  t406 = extract<39:32>(v5193)
  t407 = extract<31:24>(v5193)
  t408 = extract<23:16>(v5193)
  t409 = extract<15:8>(v5193)
  t410 = (v5575 - v5582)
  t411 = extract<31:0>(v6300)
  t412 = (v6369 & 0xfffffff)
  t413 = (v6334 & 0xfffffff)
  t414 = extract<31:0>(v6408)
  t415 = (v6415 & 0xfffffff)
  t416 = -(v6380)
  t417 = (v6426 & 0xfffffff)
  t418 = -(extract<31:0>(v6469))
  t419 = (0xfffffff & v6497)
  t420 = (v6506 - v6481)
  t421 = (v6429 + extract<31:0>(v6469))
  t422 = -(v6604)
  t423 = (v6613 & 0xfffffff)
  t424 = (extract<7:0>(v6537) - ((((((~(v6463) & ~(v6467)) == 1) ? 0x1 : 0x0) & ((v6627 == 1) ? 0x1 : 0x0)) | (((~(v6596) & ~(v6600)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6537)))
  t425 = zext<?>(v6686)
  t426 = extract<63:56>((v2970 + v6748))
  t427 = extract<55:48>((v2970 + v6748))
  t428 = extract<47:40>((v2970 + v6748))
  t429 = extract<39:32>((v2970 + v6748))
  t430 = extract<31:24>((v2970 + v6748))
  t431 = extract<23:16>((v2970 + v6748))
  t432 = extract<15:8>((v2970 + v6748))
  t433 = (0x3b & (((v6809 == 0) ? 0x1 : 0x0) | 0x1))
  t434 = zext<?>(v7103)
  t435 = extract<63:56>(v7245)
  t436 = extract<55:48>(v7245)
  t437 = extract<47:40>(v7245)
  t438 = extract<39:32>(v7245)
  t439 = extract<31:24>(v7245)
  t440 = extract<23:16>(v7245)
  t441 = extract<15:8>(v7245)
  t442 = extract<63:56>(v7286)
  t443 = extract<55:48>(v7286)
  t444 = extract<47:40>(v7286)
  t445 = extract<39:32>(v7286)
  t446 = extract<31:24>(v7286)
  t447 = extract<23:16>(v7286)
  t448 = extract<15:8>(v7286)
  t449 = extract<63:56>(v7397)
  t450 = extract<55:48>(v7397)
  t451 = extract<47:40>(v7397)
  t452 = extract<39:32>(v7397)
  t453 = extract<31:24>(v7397)
  t454 = extract<23:16>(v7397)
  t455 = extract<15:8>(v7397)
  t456 = extract<63:56>(v7454)
  t457 = extract<55:48>(v7454)
  t458 = extract<47:40>(v7454)
  t459 = extract<39:32>(v7454)
  t460 = extract<31:24>(v7454)
  t461 = extract<23:16>(v7454)
  t462 = extract<15:8>(v7454)
  t463 = extract<31:0>(v7489)
  t464 = extract<63:56>(v7522)
  t465 = extract<55:48>(v7522)
  t466 = extract<47:40>(v7522)
  t467 = extract<39:32>(v7522)
  t468 = extract<31:24>(v7522)
  t469 = extract<23:16>(v7522)
  t470 = extract<15:8>(v7522)
  t471 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v7726, v7727, v7728, v7729, v7730, v7731, v7732, v7733)
  t472 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t473 = concat(v7531, v7532, v7533, v7534, v7535, v7536, v7537, v7538, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t474 = concat(v7463, v7464, v7465, v7466, v7467, v7468, v7469, v7470, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t475 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t476 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v7406, v7407, v7408, v7409, v7410, v7411, v7412, v7413)
  t477 = concat(v7295, v7296, v7297, v7298, v7299, v7300, v7301, v7302, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t478 = concat(v7256, v7257, v7258, v7259, v7260, v7261, v7262, v7263, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t479 = extract<63:56>(v7892)
  t480 = extract<55:48>(v7892)
  t481 = extract<47:40>(v7892)
  t482 = extract<39:32>(v7892)
  t483 = extract<31:24>(v7892)
  t484 = extract<23:16>(v7892)
  t485 = extract<15:8>(v7892)
  t486 = (v9130 - v9137)
  t487 = (extract<31:0>(v9154) & extract<31:0>(v9079))
  t488 = extract<63:56>(v9611)
  t489 = extract<55:48>(v9611)
  t490 = extract<47:40>(v9611)
  t491 = extract<39:32>(v9611)
  t492 = extract<31:24>(v9611)
  t493 = extract<23:16>(v9611)
  t494 = extract<15:8>(v9611)
  t495 = extract<63:56>(v9642)
  t496 = extract<55:48>(v9642)
  t497 = extract<47:40>(v9642)
  t498 = extract<39:32>(v9642)
  t499 = extract<31:24>(v9642)
  t500 = extract<23:16>(v9642)
  t501 = extract<15:8>(v9642)
  t502 = extract<63:56>(v9714)
  t503 = extract<55:48>(v9714)
  t504 = extract<47:40>(v9714)
  t505 = extract<39:32>(v9714)
  t506 = extract<31:24>(v9714)
  t507 = extract<23:16>(v9714)
  t508 = extract<15:8>(v9714)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b5dbd6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18089b6cd: mov rbp, rsp
    rbp = v2770;

    // 0x18089b6d7: mov r14, r12
    r14 = v2673;

    // 0x18089b6da: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18089b6e2: mov r12, qword ptr [r12 + 8]
    r12 = v2059;

    // 0x18089b6eb: mov rbx, qword ptr [r14 + 0x198]
    rbx = v2731;

    // 0x18089b729: mov r15, qword ptr [r14 + 0xc0]
    r15 = v2398;

    // 0x18089b73d: setb dil
    rdi = t1;

    // 0x18089b745: or dil, dl
    rdi = t1;

    // 0x18089b74f: mov r10, rdx
    r10 = v2905;

    // 0x18089b755: mov r8, r10
    r8 = v2909;

    // 0x18089b76c: imul r9, rdi
    r9 = v2929;

    // 0x18089b77a: mov rax, qword ptr [r14 + 0x38]
    rax = v2050;

    // 0x18089b782: mov r11, qword ptr [r14 + 0x50]
    r11 = v2234;

    // 0x18089b786: mov rax, qword ptr [r14 + 0x78]
    rax = v2048;

    // 0x18089b78e: mov r8, qword ptr [r14 + 0x80]
    r8 = v2049;

    // 0x18089b79c: mov r9, qword ptr [r14 + 0xb8]
    r9 = v2054;

    // 0x18089b7a3: mov r8, qword ptr [r14 + 0xc8]
    r8 = v2051;

    // 0x18089b7b1: mov rcx, qword ptr [r14 + 0xf0]
    rcx = v2247;

    // 0x18089b7bf: mov rax, qword ptr [r14 + 0x120]
    rax = v2058;

    // 0x18089b7cd: mov r8, qword ptr [r14 + 0x170]
    r8 = v2411;

    // 0x18089b7e6: mov r14, r9
    r14 = v3011;

    // 0x18089b7f6: mov r8, r10
    r8 = v2909;

    // 0x18089b809: imul r9, rdi
    r9 = v3101;

    // 0x18089b82e: mov r8, r10
    r8 = v2909;

    // 0x18089b841: imul r9, rdi
    r9 = v3163;

    // 0x18089b866: mov r8, r10
    r8 = v2909;

    // 0x18089b879: imul r9, rdi
    r9 = v3225;

    // 0x18089b8d3: imul r9, rdi
    r9 = v3323;

    // 0x18089b8fc: mov r9, r11
    r9 = v2983;

    // 0x18089b906: sub r9, r14
    r9 = t2;

    // 0x18089b909: mov r12, r14
    r12 = v3078;

    // 0x18089b90c: add r9, r8
    r9 = t3;

    // 0x18089b919: add r8, r9
    r8 = t4;

    // 0x18089b92c: mov r14, rcx
    r14 = v3413;

    // 0x18089b947: mov rsi, rdx
    rsi = v2905;

    // 0x18089b951: sub rsi, r12
    rsi = t5;

    // 0x18089b954: sub rsi, r8
    rsi = v3468;

    // 0x18089b957: add r8, r12
    r8 = v3391;

    // 0x18089b95a: mov r12, qword ptr [rbp - 0x10]
    r12 = v2848;

    // 0x18089b97a: add r9, rcx
    r9 = v3504;

    // 0x18089b98e: mov r8, r10
    r8 = v2909;

    // 0x18089b9a8: add rsi, r9
    rsi = v3575;

    // 0x18089b9cd: mov r8, r10
    r8 = v2909;

    // 0x18089b9e7: add rsi, r9
    rsi = v3639;

    // 0x18089ba09: mov r8, r10
    r8 = v2909;

    // 0x18089ba20: mov rax, r13
    rax = v2878;

    // 0x18089ba26: add rsi, r9
    rsi = v3705;

    // 0x18089ba3e: mov r13, qword ptr [rbp - 0x30]
    r13 = v2985;

    // 0x18089ba42: mov rsi, r13
    rsi = v3736;

    // 0x18089ba45: shr rsi, 0x23
    rsi = t6;

    // 0x18089ba49: lea r8, [r13 + 0xc]
    r8 = t7;

    // 0x18089ba57: and r8, rcx
    r8 = t8;

    // 0x18089ba5e: adc esi, 0
    rsi = t9;

    // 0x18089ba61: shl rsi, 0x23
    rsi = t10;

    // 0x18089ba65: or rsi, r8
    rsi = t11;

    // 0x18089ba68: sub rdx, rsi
    rdx = t12;

    // 0x18089ba6b: imul rdx, rdi
    rdx = v3789;

    // 0x18089ba86: mov r8, r11
    r8 = v2983;

    // 0x18089bab0: mov r13, rax
    r13 = v3703;

    // 0x18089bab3: lea rcx, [rsi + r11]
    rcx = v3816;

    // 0x18089bab7: mov r14, r10
    r14 = v2909;

    // 0x18089bae0: mov r12, rax
    r12 = v3917;

    // 0x18089baf6: sub r14, r11
    r14 = v3938;

    // 0x18089baf9: sub r14, r9
    r14 = v3946;

    // 0x18089bb0c: add rcx, r9
    rcx = v3972;

    // 0x18089bb13: add rcx, rsi
    rcx = v3980;

    // 0x18089bb31: mov rcx, r10
    rcx = v2909;

    // 0x18089bb44: imul r9, rdi
    r9 = v4025;

    // 0x18089bb85: mov r9, rdx
    r9 = v4002;

    // 0x18089bb9d: add rsi, r8
    rsi = v4091;

    // 0x18089bba0: mov rcx, rdx
    rcx = v4157;

    // 0x18089bba7: sub rcx, r9
    rcx = v4183;

    // 0x18089bbae: add rcx, r9
    rcx = v4133;

    // 0x18089bbdc: imul rsi, rdi
    rsi = v4248;

    // 0x18089bc0e: add rcx, rdi
    rcx = v4303;

    // 0x18089bc19: mov r10, rbx
    r10 = v2820;

    // 0x18089bc42: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3052;

    // 0x18089bc46: mov rdi, rdx
    rdi = v4397;

    // 0x18089bc49: xor rdi, rax
    rdi = v4395;

    // 0x18089bc50: mov rcx, rdi
    rcx = v4408;

    // 0x18089bc57: mov rsi, rdi
    rsi = v4408;

    // 0x18089bc6b: mov r9, rdx
    r9 = v4397;

    // 0x18089bc6e: xor r9, r8
    r9 = v4437;

    // 0x18089bc75: mov rcx, r9
    rcx = v4448;

    // 0x18089bc7c: mov r11, r9
    r11 = v4448;

    // 0x18089bcae: mov r8, rdx
    r8 = v4397;

    // 0x18089bcb1: xor r8, rdi
    r8 = v4516;

    // 0x18089bcb8: mov rcx, r8
    rcx = v4527;

    // 0x18089bcbf: mov r9, r8
    r9 = v4527;

    // 0x18089bcea: mov r9, rdx
    r9 = v4397;

    // 0x18089bced: xor r9, rdi
    r9 = v4583;

    // 0x18089bcf4: mov rcx, r9
    rcx = v4594;

    // 0x18089bcfb: mov r11, r9
    r11 = v4594;

    // 0x18089bd2f: mov r9, rdx
    r9 = v4397;

    // 0x18089bd32: xor r9, r8
    r9 = v4666;

    // 0x18089bd39: mov rcx, r9
    rcx = v4677;

    // 0x18089bd40: mov r11, r9
    r11 = v4677;

    // 0x18089bd72: mov r9, qword ptr [rbp - 0x60]
    r9 = v2970;

    // 0x18089bd76: mov r8, r9
    r8 = v4752;

    // 0x18089bd79: xor r8, rdi
    r8 = t13;

    // 0x18089bd7c: imul r8, rdi
    r8 = t14;

    // 0x18089bd80: mov rcx, r8
    rcx = v4763;

    // 0x18089bd83: shr rcx, 0x3c
    rcx = t15;

    // 0x18089bd87: mov rsi, r8
    rsi = v4763;

    // 0x18089bd8a: shr rsi, 0x20
    rsi = t16;

    // 0x18089bd8e: shr rsi, cl
    rsi = t17;

    // 0x18089bd95: xor rsi, r8
    rsi = t18;

    // 0x18089bd98: imul rsi, rdi
    rsi = t19;

    // 0x18089bda6: mov r8, r9
    r8 = v4752;

    // 0x18089bda9: xor r8, rdi
    r8 = t20;

    // 0x18089bdac: imul r8, rdi
    r8 = t21;

    // 0x18089bdb0: mov rcx, r8
    rcx = v4818;

    // 0x18089bdb3: shr rcx, 0x3c
    rcx = t22;

    // 0x18089bdb7: mov rax, r8
    rax = v4818;

    // 0x18089bdba: shr rax, 0x20
    rax = t23;

    // 0x18089bdbe: shr rax, cl
    rax = t24;

    // 0x18089bdc1: xor rax, r8
    rax = t25;

    // 0x18089bdc4: imul rax, rdi
    rax = t26;

    // 0x18089bdc8: xor rsi, rax
    rsi = t27;

    // 0x18089bdd5: xor rcx, rsi
    rcx = t28;

    // 0x18089bdd8: mov rdx, rcx
    rdx = v4867;

    // 0x18089bdec: mov r8, r9
    r8 = v4752;

    // 0x18089bdef: xor r8, rdi
    r8 = t29;

    // 0x18089bdf2: imul r8, rdi
    r8 = t30;

    // 0x18089bdf6: mov rcx, r8
    rcx = v4898;

    // 0x18089bdf9: shr rcx, 0x3c
    rcx = t31;

    // 0x18089bdfd: mov rsi, r8
    rsi = v4898;

    // 0x18089be00: shr rsi, 0x20
    rsi = t32;

    // 0x18089be04: shr rsi, cl
    rsi = t33;

    // 0x18089be07: xor rsi, r8
    rsi = t34;

    // 0x18089be0a: imul rsi, rdi
    rsi = t35;

    // 0x18089be0e: xor rsi, rax
    rsi = t36;

    // 0x18089be1b: mov r8, r9
    r8 = v4752;

    // 0x18089be1e: xor r8, rdi
    r8 = t37;

    // 0x18089be21: imul r8, rdi
    r8 = t38;

    // 0x18089be25: mov rcx, r8
    rcx = v4956;

    // 0x18089be28: shr rcx, 0x3c
    rcx = t39;

    // 0x18089be2c: mov r11, r8
    r11 = v4956;

    // 0x18089be2f: shr r11, 0x20
    r11 = t40;

    // 0x18089be33: shr r11, cl
    r11 = t41;

    // 0x18089be40: xor rcx, rsi
    rcx = t42;

    // 0x18089be43: mov rsi, rcx
    rsi = v4987;

    // 0x18089be4d: xor r11, r8
    r11 = t43;

    // 0x18089be50: imul r11, rdi
    r11 = t44;

    // 0x18089be54: xor r11, rax
    r11 = t45;

    // 0x18089be61: xor rcx, r11
    rcx = t46;

    // 0x18089be64: mov rdi, rcx
    rdi = v5027;

    // 0x18089be6e: mov r11, r10
    r11 = v4345;

    // 0x18089be8c: sub r12, rbx
    r12 = v5080;

    // 0x18089be9a: mov rcx, rsi
    rcx = v4994;

    // 0x18089be9d: or rcx, rdx
    rcx = t47;

    // 0x18089bea0: or rcx, rdi
    rcx = t48;

    // 0x18089bea8: sete cl
    rcx = t49;

    // 0x18089beae: mov rdx, rcx
    rdx = v5122;

    // 0x18089bebf: mov rdi, r9
    rdi = v4752;

    // 0x18089bec2: xor rdi, rsi
    rdi = t50;

    // 0x18089bec5: imul rdi, rsi
    rdi = t51;

    // 0x18089bec9: mov rcx, rdi
    rcx = v5153;

    // 0x18089becc: shr rcx, 0x3c
    rcx = t52;

    // 0x18089bed0: mov r8, rdi
    r8 = v5153;

    // 0x18089bed3: shr r8, 0x20
    r8 = t53;

    // 0x18089bed7: shr r8, cl
    r8 = t54;

    // 0x18089beda: xor r8, rdi
    r8 = t55;

    // 0x18089bedd: imul r8, rsi
    r8 = t56;

    // 0x18089bee1: xor r8, rax
    r8 = t57;

    // 0x18089beeb: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x18089beef: add rax, rbx
    rax = v5211;

    // 0x18089bef9: add rbx, r12
    rbx = v5098;

    // 0x18089befc: mov rax, r8
    rax = v5193;

    // 0x18089beff: sub rax, rbx
    rax = v5240;

    // 0x18089bf0c: add r14, rax
    r14 = t58;

    // 0x18089bf19: mov r9, qword ptr [rbp - 0x88]
    r9 = v3391;

    // 0x18089bf20: mov rdi, r9
    rdi = v5262;

    // 0x18089bf23: xor rdi, rsi
    rdi = t59;

    // 0x18089bf26: imul rdi, rsi
    rdi = t60;

    // 0x18089bf2a: mov rcx, rdi
    rcx = v5273;

    // 0x18089bf2d: shr rcx, 0x3c
    rcx = t61;

    // 0x18089bf31: mov rax, rdi
    rax = v5273;

    // 0x18089bf34: shr rax, 0x20
    rax = t62;

    // 0x18089bf38: shr rax, cl
    rax = t63;

    // 0x18089bf45: mov r10, r9
    r10 = v5262;

    // 0x18089bf48: xor r10, r8
    r10 = t64;

    // 0x18089bf4b: imul r10, r8
    r10 = t65;

    // 0x18089bf4f: mov rcx, r10
    rcx = v5313;

    // 0x18089bf52: shr rcx, 0x3c
    rcx = t66;

    // 0x18089bf56: mov r15, r10
    r15 = v5313;

    // 0x18089bf59: shr r15, 0x20
    r15 = t67;

    // 0x18089bf5d: shr r15, cl
    r15 = t68;

    // 0x18089bf60: xor rax, rdi
    rax = t69;

    // 0x18089bf63: imul rax, rsi
    rax = t70;

    // 0x18089bf67: xor r15, r10
    r15 = t71;

    // 0x18089bf6a: imul r15, r8
    r15 = t72;

    // 0x18089bf6e: xor r15, rax
    r15 = t73;

    // 0x18089bf7b: xor rsi, r15
    rsi = t74;

    // 0x18089bf88: mov r8, r9
    r8 = v5262;

    // 0x18089bf8b: xor r8, rdi
    r8 = t75;

    // 0x18089bf8e: imul r8, rdi
    r8 = t76;

    // 0x18089bf92: mov rcx, r8
    rcx = v5391;

    // 0x18089bf95: shr rcx, 0x3c
    rcx = t77;

    // 0x18089bf99: mov r10, r8
    r10 = v5391;

    // 0x18089bf9c: shr r10, 0x20
    r10 = t78;

    // 0x18089bfa0: shr r10, cl
    r10 = t79;

    // 0x18089bfa3: xor r10, r8
    r10 = t80;

    // 0x18089bfa6: imul r10, rdi
    r10 = t81;

    // 0x18089bfaa: xor r10, rax
    r10 = t82;

    // 0x18089bfb7: xor rcx, r10
    rcx = t83;

    // 0x18089bfc2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2848;

    // 0x18089bfcc: add rbx, r14
    rbx = v5447;

    // 0x18089bfd9: sub r14, rbx
    r14 = v5481;

    // 0x18089bfe8: or rcx, rsi
    rcx = t84;

    // 0x18089bfeb: sete sil
    rsi = t85;

    // 0x18089bfef: and sil, dl
    rsi = t86;

    // 0x18089bffc: mov r8, r9
    r8 = v5262;

    // 0x18089bfff: xor r8, rdx
    r8 = t87;

    // 0x18089c002: imul r8, rdx
    r8 = t88;

    // 0x18089c006: mov rcx, r8
    rcx = v5535;

    // 0x18089c009: shr rcx, 0x3c
    rcx = t89;

    // 0x18089c00d: mov r10, r8
    r10 = v5535;

    // 0x18089c010: shr r10, 0x20
    r10 = t90;

    // 0x18089c014: shr r10, cl
    r10 = t91;

    // 0x18089c017: xor r10, r8
    r10 = t92;

    // 0x18089c01a: imul r10, rdx
    r10 = t93;

    // 0x18089c01e: xor r10, rax
    r10 = t94;

    // 0x18089c031: sete r13b
    r13 = t95;

    // 0x18089c046: mov rsi, r9
    rsi = v5262;

    // 0x18089c049: xor rsi, rdx
    rsi = t96;

    // 0x18089c04c: imul rsi, rdx
    rsi = t97;

    // 0x18089c050: mov rcx, rsi
    rcx = v5621;

    // 0x18089c053: shr rcx, 0x3c
    rcx = t98;

    // 0x18089c057: mov r8, rsi
    r8 = v5621;

    // 0x18089c05a: shr r8, 0x20
    r8 = t99;

    // 0x18089c05e: shr r8, cl
    r8 = t100;

    // 0x18089c061: xor r8, rsi
    r8 = t101;

    // 0x18089c064: imul r8, rdx
    r8 = t102;

    // 0x18089c068: xor r8, rax
    r8 = t103;

    // 0x18089c06b: sub r8, rbx
    r8 = v5661;

    // 0x18089c06e: sub r8, r14
    r8 = v5668;

    // 0x18089c07b: add r9, r8
    r9 = t104;

    // 0x18089c08d: add rax, rbx
    rax = v5473;

    // 0x18089c09a: sub r11, rax
    r11 = v5719;

    // 0x18089c0a7: mov r15, qword ptr [rbp - 0x70]
    r15 = v4002;

    // 0x18089c0ab: mov r10, r15
    r10 = v5731;

    // 0x18089c0ae: xor r10, r8
    r10 = v5729;

    // 0x18089c0b5: mov rcx, r10
    rcx = v5742;

    // 0x18089c0bc: mov rsi, r10
    rsi = v5742;

    // 0x18089c0d0: mov rdx, r15
    rdx = v5731;

    // 0x18089c0d3: xor rdx, rdi
    rdx = v5771;

    // 0x18089c0da: mov rcx, rdx
    rcx = v5782;

    // 0x18089c0e1: mov rax, rdx
    rax = v5782;

    // 0x18089c113: mov rdx, r15
    rdx = v5731;

    // 0x18089c116: xor rdx, rax
    rdx = v5849;

    // 0x18089c11d: mov rcx, rdx
    rcx = v5860;

    // 0x18089c124: mov rdi, rdx
    rdi = v5860;

    // 0x18089c145: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3919;

    // 0x18089c14b: mov r10, qword ptr [rbp - 0x40]
    r10 = v4345;

    // 0x18089c16f: mov rdi, r15
    rdi = v5731;

    // 0x18089c172: xor rdi, rdx
    rdi = v5962;

    // 0x18089c179: mov rcx, rdi
    rcx = v5973;

    // 0x18089c180: mov r8, rdi
    r8 = v5973;

    // 0x18089c1ae: mov r8, rcx
    r8 = v6036;

    // 0x18089c1bb: mov rdx, r15
    rdx = v5731;

    // 0x18089c1be: xor rdx, rax
    rdx = v6045;

    // 0x18089c1c5: mov rcx, rdx
    rcx = v6056;

    // 0x18089c1cc: mov rdi, rdx
    rdi = v6056;

    // 0x18089c1e0: sub rdi, rbx
    rdi = v6096;

    // 0x18089c1e3: sub rdi, r14
    rdi = v6103;

    // 0x18089c1e6: sub rdi, r9
    rdi = v6111;

    // 0x18089c1e9: sub rdi, r11
    rdi = v6119;

    // 0x18089c1f9: add r12, qword ptr [rbp - 0x98]
    r12 = v5213;

    // 0x18089c200: add r12, qword ptr [rbp - 0x20]
    r12 = v6145;

    // 0x18089c204: add r12, qword ptr [rbp - 0xa8]
    r12 = v6153;

    // 0x18089c20b: add r12, r11
    r12 = v6161;

    // 0x18089c226: add r12, rax
    r12 = v6194;

    // 0x18089c23a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3657;

    // 0x18089c23e: sub rax, rdx
    rax = v6223;

    // 0x18089c24e: mov rax, qword ptr [rbp - 0x80]
    rax = v5122;

    // 0x18089c252: or rax, qword ptr [rbp - 0x90]
    rax = v5062;

    // 0x18089c261: add rcx, rdx
    rcx = v6230;

    // 0x18089c264: or r13, qword ptr [rbp - 0x50]
    r13 = v5491;

    // 0x18089c26c: mov r14, qword ptr [rbp - 0x18]
    r14 = v2807;

    // 0x18089c270: mov r10, r14
    r10 = v6300;

    // 0x18089c273: sub r10, rcx
    r10 = v6302;

    // 0x18089c27a: add r10, rcx
    r10 = v6274;

    // 0x18089c280: or eax, r14d
    rax = t105;

    // 0x18089c283: lea edx, [r15 + r14]
    rdx = t106;

    // 0x18089c287: mov ecx, edx
    rcx = t106;

    // 0x18089c28b: mov r12, r8
    r12 = v6043;

    // 0x18089c28e: or r12, qword ptr [rbp - 0x10]
    r12 = v5929;

    // 0x18089c29b: mov edi, r14d
    rdi = t107;

    // 0x18089c29e: and edi, eax
    rdi = t108;

    // 0x18089c2a0: and ecx, eax
    rcx = t109;

    // 0x18089c2a4: mov r8, r15
    r8 = v5731;

    // 0x18089c2a7: mov rbx, r15
    rbx = v5731;

    // 0x18089c2ae: mov r11, r14
    r11 = v6300;

    // 0x18089c2b1: shr r11, 0x1c
    r11 = t110;

    // 0x18089c2b5: mov r15d, r11d
    r15 = t111;

    // 0x18089c2b8: and r15d, eax
    r15 = t112;

    // 0x18089c2bb: lea r9d, [r8 + r11]
    r9 = t113;

    // 0x18089c2bf: or r11d, r8d
    r11 = t114;

    // 0x18089c2ce: seta dil
    rdi = t115;

    // 0x18089c2d2: add r9d, esi
    r9 = t113;

    // 0x18089c2d5: mov ecx, r9d
    rcx = t113;

    // 0x18089c2d8: and ecx, eax
    rcx = t116;

    // 0x18089c2dd: sub r9d, edi
    r9 = t117;

    // 0x18089c2e0: and eax, r9d
    rax = t118;

    // 0x18089c2e3: shl r9, 0x1c
    r9 = t119;

    // 0x18089c2e7: or rdx, r9
    rdx = v6514;

    // 0x18089c2ea: mov r9, rbx
    r9 = v6397;

    // 0x18089c2f1: shr r14, 0x38
    r14 = t120;

    // 0x18089c2f8: or r13b, r14b
    r13 = t121;

    // 0x18089c317: seta al
    rax = t122;

    // 0x18089c31a: add r11d, edi
    r11 = t123;

    // 0x18089c31d: neg r11d
    r11 = t124;

    // 0x18089c327: sete cl
    rcx = t125;

    // 0x18089c32a: add r9b, r14b
    r9 = t121;

    // 0x18089c32d: add r9b, sil
    r9 = t121;

    // 0x18089c330: and dil, cl
    rdi = t126;

    // 0x18089c333: or dil, al
    rdi = t127;

    // 0x18089c336: add dil, r13b
    rdi = t128;

    // 0x18089c339: sub r9b, dil
    r9 = t129;

    // 0x18089c346: and rdi, rdx
    rdi = t130;

    // 0x18089c349: movzx eax, r9b
    rax = t131;

    // 0x18089c34d: shl rax, 0x38
    rax = t132;

    // 0x18089c351: or rdi, rax
    rdi = t133;

    // 0x18089c354: mov rax, rdi
    rax = v6697;

    // 0x18089c357: sub rax, r10
    rax = v6704;

    // 0x18089c35e: add rax, r10
    rax = v6316;

    // 0x18089c361: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5027;

    // 0x18089c368: or r10, qword ptr [rbp - 0xc0]
    r10 = t134;

    // 0x18089c379: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4345;

    // 0x18089c393: mov r14, rsi
    r14 = v6737;

    // 0x18089c3a8: or r10, qword ptr [rbp - 0xc8]
    r10 = t135;

    // 0x18089c3af: mov r10, qword ptr [rbp - 0x78]
    r10 = v2792;

    // 0x18089c3b3: mov r11, qword ptr [rbp - 0x20]
    r11 = v6202;

    // 0x18089c3be: setne r12b
    r12 = t136;

    // 0x18089c3d3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5193;

    // 0x18089c3da: add rcx, qword ptr [rbp - 0x38]
    rcx = t137;

    // 0x18089c3de: mov rax, qword ptr [rbp - 0x70]
    rax = v4002;

    // 0x18089c3e2: sub rcx, rax
    rcx = v6862;

    // 0x18089c3ef: add rbx, rcx
    rbx = t138;

    // 0x18089c3ff: mov r11, qword ptr [rbp - 0x80]
    r11 = v5122;

    // 0x18089c407: add rbx, rax
    rbx = v6870;

    // 0x18089c423: mov rcx, r10
    rcx = v6892;

    // 0x18089c426: or rcx, rax
    rcx = v6958;

    // 0x18089c429: mov rax, qword ptr [rbp - 0x30]
    rax = v2985;

    // 0x18089c42d: sub rax, rcx
    rax = v6974;

    // 0x18089c430: or rdx, r11
    rdx = v6797;

    // 0x18089c433: imul rdx, rax
    rdx = v6976;

    // 0x18089c437: add rdx, rcx
    rdx = v6991;

    // 0x18089c447: sub rax, rdx
    rax = t139;

    // 0x18089c454: add rcx, rax
    rcx = t140;

    // 0x18089c472: mov r13, qword ptr [rbp - 0x90]
    r13 = v5062;

    // 0x18089c495: add rax, r13
    rax = v7054;

    // 0x18089c4a2: mov r11, rax
    r11 = v7072;

    // 0x18089c4a9: or r12b, r8b
    r12 = t141;

    // 0x18089c4ac: and sil, r12b
    rsi = t142;

    // 0x18089c4af: movzx esi, sil
    rsi = t143;

    // 0x18089c4b3: mov r12, qword ptr [rbp - 0x58]
    r12 = v6282;

    // 0x18089c4bb: mov r14, qword ptr [rbp - 0x10]
    r14 = v5929;

    // 0x18089c4bf: or r14, r12
    r14 = v7107;

    // 0x18089c4c2: mov rax, qword ptr [rbp - 0x68]
    rax = v4133;

    // 0x18089c4c6: add rax, r15
    rax = v7032;

    // 0x18089c4d2: mov r8, qword ptr [rbp - 0x48]
    r8 = v3052;

    // 0x18089c4d6: add r8, r15
    r8 = v7032;

    // 0x18089c4d9: sub r8, rax
    r8 = v7149;

    // 0x18089c4e4: sub r13, r11
    r13 = v7050;

    // 0x18089c4f1: add r11, r13
    r11 = v7188;

    // 0x18089c4f8: or r12, rsi
    r12 = v7105;

    // 0x18089c4fb: mov rax, qword ptr [rbp - 0x60]
    rax = t144;

    // 0x18089c4ff: imul rax, r12
    rax = t145;

    // 0x18089c503: add r9, qword ptr [rbp - 0xa0]
    r9 = t146;

    // 0x18089c50a: sub r9, rax
    r9 = t147;

    // 0x18089c50d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6349;

    // 0x18089c515: add rax, qword ptr [rbp - 0x18]
    rax = t148;

    // 0x18089c519: add rax, r9
    rax = v7237;

    // 0x18089c51c: mov r8, qword ptr [rbp - 0x78]
    r8 = v2792;

    // 0x18089c524: add rcx, rdx
    rcx = v6995;

    // 0x18089c527: sub rdi, rcx
    rdi = t149;

    // 0x18089c52e: add rdi, rcx
    rdi = v7266;

    // 0x18089c53f: mov rax, qword ptr [rbp - 0x40]
    rax = v4345;

    // 0x18089c546: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2998;

    // 0x18089c54d: sub rdi, rcx
    rdi = t150;

    // 0x18089c55a: add rdx, rdi
    rdx = t151;

    // 0x18089c55d: imul rdx, r12
    rdx = t152;

    // 0x18089c571: sub rdi, rdx
    rdi = t153;

    // 0x18089c57e: add r9, rdi
    r9 = t154;

    // 0x18089c581: add rdx, rcx
    rdx = t155;

    // 0x18089c58e: add rcx, rdx
    rcx = t156;

    // 0x18089c595: add rcx, r9
    rcx = v7385;

    // 0x18089c59f: mov rax, qword ptr [rbp - 0x118]
    rax = v3296;

    // 0x18089c5a6: add rax, qword ptr [rbp - 0x88]
    rax = t157;

    // 0x18089c5ad: sub rax, qword ptr [rbp - 0xd8]
    rax = t158;

    // 0x18089c5b4: or r14, qword ptr [rbp - 0xb0]
    r14 = v6043;

    // 0x18089c5bb: or rsi, r14
    rsi = v7105;

    // 0x18089c5be: mov rdi, r14
    rdi = v7434;

    // 0x18089c5c1: imul rsi, rax
    rsi = t159;

    // 0x18089c5c5: add rsi, qword ptr [rbp - 0x120]
    rsi = t160;

    // 0x18089c5d3: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3013;

    // 0x18089c5da: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3801;

    // 0x18089c5e1: sub rdx, rsi
    rdx = t161;

    // 0x18089c5e4: imul rdx, r12
    rdx = t162;

    // 0x18089c5e8: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3039;

    // 0x18089c5ef: mov eax, ecx
    rax = t163;

    // 0x18089c5f1: sub rax, rsi
    rax = t164;

    // 0x18089c5f4: sub rax, rdx
    rax = t165;

    // 0x18089c5f7: add rdx, rsi
    rdx = t166;

    // 0x18089c5fe: add rax, rdx
    rax = v7510;

    // 0x18089c608: mov rax, qword ptr [rbp - 0x108]
    rax = v3593;

    // 0x18089c60f: mov r14, qword ptr [rbp - 0x18]
    r14 = v6841;

    // 0x18089c613: sub r14, rax
    r14 = v7543;

    // 0x18089c616: mov r9, qword ptr [rbp - 0x28]
    r9 = v6252;

    // 0x18089c61e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3026;

    // 0x18089c625: sub rdx, rax
    rdx = v7559;

    // 0x18089c628: add rax, r14
    rax = v7555;

    // 0x18089c62b: sub rdx, r14
    rdx = v7561;

    // 0x18089c632: add rdx, rax
    rdx = v7569;

    // 0x18089c63c: mov rax, qword ptr [rbp - 0x100]
    rax = v3723;

    // 0x18089c643: sub rsi, rax
    rsi = v7475;

    // 0x18089c64a: sub rcx, rax
    rcx = v7489;

    // 0x18089c64d: add rax, rsi
    rax = v7618;

    // 0x18089c650: sub rcx, rsi
    rcx = v7622;

    // 0x18089c657: add rcx, rax
    rcx = v7630;

    // 0x18089c661: add r15, qword ptr [rbp - 0xe0]
    r15 = v4157;

    // 0x18089c668: mov rax, qword ptr [rbp - 0x68]
    rax = v7132;

    // 0x18089c66c: sub r15, rax
    r15 = v7669;

    // 0x18089c66f: add rax, qword ptr [rbp - 0x110]
    rax = v3504;

    // 0x18089c676: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7165;

    // 0x18089c67a: sub r15, rcx
    r15 = v7679;

    // 0x18089c67d: add rax, rcx
    rax = v7695;

    // 0x18089c684: add rax, r15
    rax = v7713;

    // 0x18089c68e: mov rax, qword ptr [rbp - 0x38]
    rax = v6905;

    // 0x18089c6c5: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2983;

    // 0x18089c6dd: sub r13, r11
    r13 = v7180;

    // 0x18089c6ea: add rax, r13
    rax = v7818;

    // 0x18089c6f1: add r10, rcx
    r10 = v7781;

    // 0x18089c6f4: add r10, qword ptr [rbp - 0x30]
    r10 = v7832;

    // 0x18089c6f8: add r10, r11
    r10 = v7840;

    // 0x18089c6fb: add r10, rax
    r10 = v7848;

    // 0x18089c70f: mov r12, r8
    r12 = v7253;

    // 0x18089c719: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v7760;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7791;

    // 0x180390c4e: mov rsp, r12
    rsp = v7882;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;

    // 0x180390c85: mov r12, rsp
    r12 = v8702;

    // 0x1801d9f26: mov rsi, qword ptr [r12 + 0x80]
    rsi = v7397;

    // 0x1801d9f36: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8755;

    // 0x1801d9f48: mov r10, rsi
    r10 = v8806;

    // 0x1801d9f4b: xor r10, r8
    r10 = t175;

    // 0x1801d9f4e: imul r10, r8
    r10 = t176;

    // 0x1801d9f52: mov rcx, r10
    rcx = v8823;

    // 0x1801d9f55: shr rcx, 0x3c
    rcx = t177;

    // 0x1801d9f59: mov r9, r10
    r9 = v8823;

    // 0x1801d9f5c: shr r9, 0x20
    r9 = t178;

    // 0x1801d9f60: shr r9, cl
    r9 = t179;

    // 0x1801d9f6d: mov rbx, rsi
    rbx = v8806;

    // 0x1801d9f70: xor rbx, r11
    rbx = t180;

    // 0x1801d9f73: imul rbx, r11
    rbx = t181;

    // 0x1801d9f77: mov rcx, rbx
    rcx = v8863;

    // 0x1801d9f7a: shr rcx, 0x3c
    rcx = t182;

    // 0x1801d9f7e: mov rdi, rbx
    rdi = v8863;

    // 0x1801d9f81: shr rdi, 0x20
    rdi = t183;

    // 0x1801d9f85: shr rdi, cl
    rdi = t184;

    // 0x1801d9f88: xor r9, r10
    r9 = t185;

    // 0x1801d9f8b: imul r9, r8
    r9 = t186;

    // 0x1801d9f8f: xor rdi, rbx
    rdi = t187;

    // 0x1801d9f92: imul rdi, r11
    rdi = t188;

    // 0x1801d9f96: xor r9, rdi
    r9 = t189;

    // 0x1801d9fa3: add r8, r9
    r8 = t190;

    // 0x1801d9fb0: mov r10, rsi
    r10 = v8806;

    // 0x1801d9fb3: xor r10, r9
    r10 = t191;

    // 0x1801d9fb6: imul r10, r9
    r10 = t192;

    // 0x1801d9fba: mov rcx, r10
    rcx = v8942;

    // 0x1801d9fbd: shr rcx, 0x3c
    rcx = t193;

    // 0x1801d9fc1: mov r11, r10
    r11 = v8942;

    // 0x1801d9fc4: shr r11, 0x20
    r11 = t194;

    // 0x1801d9fc8: shr r11, cl
    r11 = t195;

    // 0x1801d9fcb: xor r11, r10
    r11 = t196;

    // 0x1801d9fce: imul r11, r9
    r11 = t197;

    // 0x1801d9fd2: xor r11, rdi
    r11 = t198;

    // 0x1801d9fdf: xor r9, r11
    r9 = t199;

    // 0x1801d9fec: mov r11, rsi
    r11 = v8806;

    // 0x1801d9fef: xor r11, r10
    r11 = t200;

    // 0x1801d9ff2: imul r11, r10
    r11 = t201;

    // 0x1801d9ff6: mov rcx, r11
    rcx = v9009;

    // 0x1801d9ff9: shr rcx, 0x3c
    rcx = t202;

    // 0x1801d9ffd: mov rbx, r11
    rbx = v9009;

    // 0x1801da000: shr rbx, 0x20
    rbx = t203;

    // 0x1801da004: shr rbx, cl
    rbx = t204;

    // 0x1801da007: xor rbx, r11
    rbx = t205;

    // 0x1801da00a: imul rbx, r10
    rbx = t206;

    // 0x1801da00e: xor rbx, rdi
    rbx = t207;

    // 0x1801da01b: xor rcx, rbx
    rcx = t208;

    // 0x1801da020: or rcx, r9
    rcx = t209;

    // 0x1801da023: sete bl
    rbx = t210;

    // 0x1801da030: xor rsi, r9
    rsi = t211;

    // 0x1801da033: imul rsi, r9
    rsi = t212;

    // 0x1801da037: mov rcx, rsi
    rcx = v9090;

    // 0x1801da03a: shr rcx, 0x3c
    rcx = t213;

    // 0x1801da03e: mov r10, rsi
    r10 = v9090;

    // 0x1801da041: shr r10, 0x20
    r10 = t214;

    // 0x1801da045: shr r10, cl
    r10 = t215;

    // 0x1801da048: xor r10, rsi
    r10 = t216;

    // 0x1801da04b: imul r10, r9
    r10 = t217;

    // 0x1801da04f: xor r10, rdi
    r10 = t218;

    // 0x1801da061: sete dil
    rdi = t219;

    // 0x1801da065: and edi, ebx
    rdi = t220;

    // 0x1801da067: imul rdi, r8
    rdi = t221;

    // 0x1801da06b: mov rsi, qword ptr [r12]
    rsi = v8734;

    // 0x1801da06f: add rsi, rdi
    rsi = t222;

    // 0x1801da094: sub r9, rdi
    r9 = t223;

    // 0x1801da097: imul r9, r8
    r9 = v9208;

    // 0x1801da0a5: mov r15, rdx
    r15 = v8808;

    // 0x1801da0a8: xor r15, r14
    r15 = v9220;

    // 0x1801da0af: mov rcx, r15
    rcx = v9231;

    // 0x1801da0b6: mov r11, r15
    r11 = v9231;

    // 0x1801da0ca: mov rbp, rdx
    rbp = v8808;

    // 0x1801da0cd: xor rbp, r13
    rbp = v9260;

    // 0x1801da0d4: mov rcx, rbp
    rcx = v9271;

    // 0x1801da0db: mov r10, rbp
    r10 = v9271;

    // 0x1801da10d: mov r15, rdx
    r15 = v8808;

    // 0x1801da110: xor r15, r11
    r15 = v9338;

    // 0x1801da117: mov rcx, r15
    rcx = v9349;

    // 0x1801da11e: mov r13, r15
    r13 = v9349;

    // 0x1801da151: mov r14, rdx
    r14 = v8808;

    // 0x1801da154: xor r14, r11
    r14 = v9421;

    // 0x1801da15b: mov rcx, r14
    rcx = v9432;

    // 0x1801da162: mov r15, r14
    r15 = v9432;

    // 0x1801da19a: xor rdx, rbx
    rdx = v9507;

    // 0x1801da1a1: mov rcx, rdx
    rcx = v9516;

    // 0x1801da1a8: mov r14, rdx
    r14 = v9516;

    // 0x1801da1bc: sub r14, rdi
    r14 = t224;

    // 0x1801da1bf: sub r14, r9
    r14 = t225;

    // 0x1801da1cc: add rdx, r14
    rdx = t226;

    // 0x1801da1cf: add r9, rsi
    r9 = t227;

    // 0x1801da1dc: add rcx, r9
    rcx = t228;

    // 0x1801da1e3: add rcx, rdx
    rcx = v9599;

    // 0x1801da1e6: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v7454;

    // 0x1801da1ee: or r11, r8
    r11 = v9199;

    // 0x1801da1f9: sub rdi, rdx
    rdi = t229;

    // 0x1801da1fc: imul rdi, r11
    rdi = v9630;

    // 0x1801da200: add rdi, rdx
    rdi = t230;

    // 0x1801da243: add rax, rsi
    rax = t231;

    // 0x1801da258: imul rax, r11
    rax = v9733;

    // 0x1801da26c: add rdx, rcx
    rdx = t232;

    // 0x1801da26f: pop rbp
    rbp = v7892;

    // 0x1804003b1: mov rsp, r12
    rsp = v8711;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7245;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7286;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7397;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9642;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7522;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = 0x0;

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
    rax = 0x0;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1804003c1: ret
    rsp = 0x7fff001ff080;

    // 0x1803b9281: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x92;
    *(uint64_t*)0x7fff001fee38 = 0x1803b9286;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t233;
    *(uint8_t*)0x7fff001fee4e = t234;
    *(uint8_t*)0x7fff001fee4d = t235;
    *(uint8_t*)0x7fff001fee4c = t236;
    *(uint8_t*)0x7fff001fee4b = t237;
    *(uint8_t*)0x7fff001fee4a = t238;
    *(uint8_t*)0x7fff001fee49 = t239;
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
    *(uint8_t*)0x7fff001fee7f = t240;
    *(uint8_t*)0x7fff001fee7e = t241;
    *(uint8_t*)0x7fff001fee7d = t242;
    *(uint8_t*)0x7fff001fee7c = t243;
    *(uint8_t*)0x7fff001fee7b = t244;
    *(uint8_t*)0x7fff001fee7a = t245;
    *(uint8_t*)0x7fff001fee79 = t246;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t247;
    *(uint8_t*)0x7fff001fee26 = t248;
    *(uint8_t*)0x7fff001fee25 = t249;
    *(uint8_t*)0x7fff001fee24 = t250;
    *(uint8_t*)0x7fff001fee23 = t251;
    *(uint8_t*)0x7fff001fee22 = t252;
    *(uint8_t*)0x7fff001fee21 = t253;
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
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t254;
    *(uint8_t*)0x7fff001feebe = t255;
    *(uint8_t*)0x7fff001feebd = t256;
    *(uint8_t*)0x7fff001feebc = t257;
    *(uint8_t*)0x7fff001feebb = t258;
    *(uint8_t*)0x7fff001feeba = t259;
    *(uint8_t*)0x7fff001feeb9 = t260;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t261;
    *(uint8_t*)0x7fff001feec6 = t262;
    *(uint8_t*)0x7fff001feec5 = t263;
    *(uint8_t*)0x7fff001feec4 = t264;
    *(uint8_t*)0x7fff001feec3 = t265;
    *(uint8_t*)0x7fff001feec2 = t266;
    *(uint8_t*)0x7fff001feec1 = t267;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t268;
    *(uint8_t*)0x7fff001feee6 = t269;
    *(uint8_t*)0x7fff001feee5 = t270;
    *(uint8_t*)0x7fff001feee4 = t271;
    *(uint8_t*)0x7fff001feee3 = t272;
    *(uint8_t*)0x7fff001feee2 = t273;
    *(uint8_t*)0x7fff001feee1 = t274;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t275;
    *(uint8_t*)0x7fff001feefe = t276;
    *(uint8_t*)0x7fff001feefd = t277;
    *(uint8_t*)0x7fff001feefc = t278;
    *(uint8_t*)0x7fff001feefb = t279;
    *(uint8_t*)0x7fff001feefa = t280;
    *(uint8_t*)0x7fff001feef9 = t281;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t282;
    *(uint8_t*)0x7fff001fef0e = t283;
    *(uint8_t*)0x7fff001fef0d = t284;
    *(uint8_t*)0x7fff001fef0c = t285;
    *(uint8_t*)0x7fff001fef0b = t286;
    *(uint8_t*)0x7fff001fef0a = t287;
    *(uint8_t*)0x7fff001fef09 = t288;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t289;
    *(uint8_t*)0x7fff001fef36 = t290;
    *(uint8_t*)0x7fff001fef35 = t291;
    *(uint8_t*)0x7fff001fef34 = t292;
    *(uint8_t*)0x7fff001fef33 = t293;
    *(uint8_t*)0x7fff001fef32 = t294;
    *(uint8_t*)0x7fff001fef31 = t295;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t303;
    *(uint8_t*)0x7fff001fef7e = t304;
    *(uint8_t*)0x7fff001fef7d = t305;
    *(uint8_t*)0x7fff001fef7c = t306;
    *(uint8_t*)0x7fff001fef7b = t307;
    *(uint8_t*)0x7fff001fef7a = t308;
    *(uint8_t*)0x7fff001fef79 = t309;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t310;
    *(uint8_t*)0x7fff001fefbe = t311;
    *(uint8_t*)0x7fff001fefbd = t312;
    *(uint8_t*)0x7fff001fefbc = t313;
    *(uint8_t*)0x7fff001fefbb = t314;
    *(uint8_t*)0x7fff001fefba = t315;
    *(uint8_t*)0x7fff001fefb9 = t316;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b9290: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b5dbe7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b5dbf8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18089b6cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18089b6de: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x18089b6e7: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t317;
    *(uint8_t*)0x7fff001fee1e = t318;
    *(uint8_t*)0x7fff001fee1d = t319;
    *(uint8_t*)0x7fff001fee1c = t320;
    *(uint8_t*)0x7fff001fee1b = t321;
    *(uint8_t*)0x7fff001fee1a = t322;
    *(uint8_t*)0x7fff001fee19 = t323;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x18089b70b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9e2261152bdc4e74;

    // 0x18089b711: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2848;

    // 0x18089b722: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe835d457846de106;

    // 0x18089b73a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe835d457846de105;

    // 0x18089b741: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18089b776: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x18089b77e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t324;
    *(uint8_t*)0x7fff001fedd6 = t325;
    *(uint8_t*)0x7fff001fedd5 = t326;
    *(uint8_t*)0x7fff001fedd4 = t327;
    *(uint8_t*)0x7fff001fedd3 = t328;
    *(uint8_t*)0x7fff001fedd2 = t329;
    *(uint8_t*)0x7fff001fedd1 = t330;
    *(uint64_t*)0x7fff001fedd0 = v2970;

    // 0x18089b78a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t331;
    *(uint8_t*)0x7fff001fee06 = t332;
    *(uint8_t*)0x7fff001fee05 = t333;
    *(uint8_t*)0x7fff001fee04 = t334;
    *(uint8_t*)0x7fff001fee03 = t335;
    *(uint8_t*)0x7fff001fee02 = t336;
    *(uint8_t*)0x7fff001fee01 = t337;
    *(uint64_t*)0x7fff001fee00 = v2985;

    // 0x18089b795: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t338;
    *(uint8_t*)0x7fff001fed0e = t339;
    *(uint8_t*)0x7fff001fed0d = t340;
    *(uint8_t*)0x7fff001fed0c = t341;
    *(uint8_t*)0x7fff001fed0b = t342;
    *(uint8_t*)0x7fff001fed0a = t343;
    *(uint8_t*)0x7fff001fed09 = t344;
    *(uint64_t*)0x7fff001fed08 = v2998;

    // 0x18089b7aa: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t345;
    *(uint8_t*)0x7fff001fecfe = t346;
    *(uint8_t*)0x7fff001fecfd = t347;
    *(uint8_t*)0x7fff001fecfc = t348;
    *(uint8_t*)0x7fff001fecfb = t349;
    *(uint8_t*)0x7fff001fecfa = t350;
    *(uint8_t*)0x7fff001fecf9 = t351;
    *(uint64_t*)0x7fff001fecf8 = v3013;

    // 0x18089b7b8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t352;
    *(uint8_t*)0x7fff001fed96 = t353;
    *(uint8_t*)0x7fff001fed95 = t354;
    *(uint8_t*)0x7fff001fed94 = t355;
    *(uint8_t*)0x7fff001fed93 = t356;
    *(uint8_t*)0x7fff001fed92 = t357;
    *(uint8_t*)0x7fff001fed91 = t358;
    *(uint64_t*)0x7fff001fed90 = v3026;

    // 0x18089b7c6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t359;
    *(uint8_t*)0x7fff001fed06 = t360;
    *(uint8_t*)0x7fff001fed05 = t361;
    *(uint8_t*)0x7fff001fed04 = t362;
    *(uint8_t*)0x7fff001fed03 = t363;
    *(uint8_t*)0x7fff001fed02 = t364;
    *(uint8_t*)0x7fff001fed01 = t365;
    *(uint64_t*)0x7fff001fed00 = v3039;

    // 0x18089b7d4: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3052;

    // 0x18089b7e2: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x7fff001fecf7 = t366;
    *(uint8_t*)0x7fff001fecf6 = t367;
    *(uint8_t*)0x7fff001fecf5 = t368;
    *(uint8_t*)0x7fff001fecf4 = t369;
    *(uint8_t*)0x7fff001fecf3 = t370;
    *(uint8_t*)0x7fff001fecf2 = t371;
    *(uint8_t*)0x7fff001fecf1 = t372;
    *(uint64_t*)0x7fff001fecf0 = v3011;

    // 0x18089b81d: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fecf7 = t359;
    *(uint8_t*)0x7fff001fecf6 = t360;
    *(uint8_t*)0x7fff001fecf5 = t361;
    *(uint8_t*)0x7fff001fecf4 = t362;
    *(uint8_t*)0x7fff001fecf3 = t363;
    *(uint8_t*)0x7fff001fecf2 = t364;
    *(uint8_t*)0x7fff001fecf1 = t365;
    *(uint64_t*)0x7fff001fecf0 = v3039;

    // 0x18089b855: mov qword ptr [r8 + rsi], r12
    *(uint8_t*)0x7fff001fecf7 = t317;
    *(uint8_t*)0x7fff001fecf6 = t318;
    *(uint8_t*)0x7fff001fecf5 = t319;
    *(uint8_t*)0x7fff001fecf4 = t320;
    *(uint8_t*)0x7fff001fecf3 = t321;
    *(uint8_t*)0x7fff001fecf2 = t322;
    *(uint8_t*)0x7fff001fecf1 = t323;
    *(uint64_t*)0x7fff001fecf0 = v2807;

    // 0x18089b88d: mov qword ptr [r8 + rsi], rcx
    *(uint8_t*)0x7fff001fecf7 = t352;
    *(uint8_t*)0x7fff001fecf6 = t353;
    *(uint8_t*)0x7fff001fecf5 = t354;
    *(uint8_t*)0x7fff001fecf4 = t355;
    *(uint8_t*)0x7fff001fecf3 = t356;
    *(uint8_t*)0x7fff001fecf2 = t357;
    *(uint8_t*)0x7fff001fecf1 = t358;
    *(uint64_t*)0x7fff001fecf0 = v3026;

    // 0x18089b8c5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x24;
    *(uint8_t*)0x7fff001fed1e = 0xed;
    *(uint8_t*)0x7fff001fed1d = 0xc6;
    *(uint8_t*)0x7fff001fed1c = 0x11;
    *(uint8_t*)0x7fff001fed1b = 0x25;
    *(uint8_t*)0x7fff001fed1a = 0x2;
    *(uint8_t*)0x7fff001fed19 = 0x37;
    *(uint64_t*)0x7fff001fed18 = v3296;

    // 0x18089b8e4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xdb;
    *(uint8_t*)0x7fff001fed16 = 0x12;
    *(uint8_t*)0x7fff001fed15 = 0xb9;
    *(uint8_t*)0x7fff001fed14 = 0xed;
    *(uint8_t*)0x7fff001fed13 = 0xdb;
    *(uint8_t*)0x7fff001fed12 = 0x1d;
    *(uint8_t*)0x7fff001fed11 = 0xb8;
    *(uint64_t*)0x7fff001fed10 = v3331;

    // 0x18089b8eb: mov qword ptr [r9 + rcx], r8
    *(uint64_t*)0x7fff001fecf0 = v3277;

    // 0x18089b8ff: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v2983;

    // 0x18089b92f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x15;
    *(uint8_t*)0x7fff001fed4e = 0x7d;
    *(uint8_t*)0x7fff001fed4d = 0x39;
    *(uint8_t*)0x7fff001fed4c = 0x5a;
    *(uint8_t*)0x7fff001fed4b = 0x49;
    *(uint8_t*)0x7fff001fed4a = 0x2c;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3413;

    // 0x18089b94a: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t373;
    *(uint8_t*)0x7fff001fedae = t374;
    *(uint8_t*)0x7fff001fedad = t375;
    *(uint8_t*)0x7fff001fedac = t376;
    *(uint8_t*)0x7fff001fedab = t377;
    *(uint8_t*)0x7fff001fedaa = t378;
    *(uint8_t*)0x7fff001feda9 = t379;
    *(uint64_t*)0x7fff001feda8 = v3391;

    // 0x18089b973: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3504;

    // 0x18089b97d: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3523;

    // 0x18089b9b9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3593;

    // 0x18089b9f8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3657;

    // 0x18089ba37: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3723;

    // 0x18089ba5a: cmp r8, 0xc
    *(bytes<0>*)<sym> = t380;

    // 0x18089ba5e: adc esi, 0
    *(bytes<0>*)<sym> = t381;

    // 0x18089ba72: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x23;
    *(uint8_t*)0x7fff001fed42 = 0xb2;
    *(uint8_t*)0x7fff001fed41 = 0xe8;
    *(uint64_t*)0x7fff001fed40 = v3801;

    // 0x18089bada: cmp rbx, r14
    *(bytes<0>*)<sym> = 0x6e2fa14ceccebf76;

    // 0x18089bb6b: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2880;

    // 0x18089bb81: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4002;

    // 0x18089bb96: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4157;

    // 0x18089bba3: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4133;

    // 0x18089bbbb: mov qword ptr [r8 + rsi], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4208;

    // 0x18089bc06: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v3919;

    // 0x18089bd60: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2d9aac85dafe7bc4;

    // 0x18089bddb: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t382;
    *(uint8_t*)0x7fff001fed76 = t383;
    *(uint8_t*)0x7fff001fed75 = t384;
    *(uint8_t*)0x7fff001fed74 = t385;
    *(uint8_t*)0x7fff001fed73 = t386;
    *(uint8_t*)0x7fff001fed72 = t387;
    *(uint8_t*)0x7fff001fed71 = t388;
    *(uint64_t*)0x7fff001fed70 = v4867;

    // 0x18089be46: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t389;
    *(uint8_t*)0x7fff001fed6e = t390;
    *(uint8_t*)0x7fff001fed6d = t391;
    *(uint8_t*)0x7fff001fed6c = t392;
    *(uint8_t*)0x7fff001fed6b = t393;
    *(uint8_t*)0x7fff001fed6a = t394;
    *(uint8_t*)0x7fff001fed69 = t395;
    *(uint64_t*)0x7fff001fed68 = v4987;

    // 0x18089be67: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t396;
    *(uint8_t*)0x7fff001fed7e = t397;
    *(uint8_t*)0x7fff001fed7d = t398;
    *(uint8_t*)0x7fff001fed7c = t399;
    *(uint8_t*)0x7fff001fed7b = t400;
    *(uint8_t*)0x7fff001fed7a = t401;
    *(uint8_t*)0x7fff001fed79 = t402;
    *(uint64_t*)0x7fff001fed78 = v5027;

    // 0x18089be71: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x40;
    *(uint8_t*)0x7fff001fedf6 = 0x2c;
    *(uint8_t*)0x7fff001fedf5 = 0x6d;
    *(uint8_t*)0x7fff001fedf4 = 0x39;
    *(uint8_t*)0x7fff001fedf3 = 0x86;
    *(uint8_t*)0x7fff001fedf2 = 0x53;
    *(uint8_t*)0x7fff001fedf1 = 0x94;
    *(uint64_t*)0x7fff001fedf0 = v4345;

    // 0x18089be7b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5062;

    // 0x18089beb1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5122;

    // 0x18089bee4: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t403;
    *(uint8_t*)0x7fff001fed66 = t404;
    *(uint8_t*)0x7fff001fed65 = t405;
    *(uint8_t*)0x7fff001fed64 = t406;
    *(uint8_t*)0x7fff001fed63 = t407;
    *(uint8_t*)0x7fff001fed62 = t408;
    *(uint8_t*)0x7fff001fed61 = t409;
    *(uint64_t*)0x7fff001fed60 = v5193;

    // 0x18089bef2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xf0;
    *(uint8_t*)0x7fff001fed9e = 0x53;
    *(uint8_t*)0x7fff001fed9d = 0x97;
    *(uint8_t*)0x7fff001fed9c = 0x11;
    *(uint8_t*)0x7fff001fed9b = 0x30;
    *(uint8_t*)0x7fff001fed9a = 0x71;
    *(uint8_t*)0x7fff001fed99 = 0x17;
    *(uint64_t*)0x7fff001fed98 = v5213;

    // 0x18089bfbe: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v5447;

    // 0x18089bfe0: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5491;

    // 0x18089c02e: cmp r10, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x18089c086: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5698;

    // 0x18089c155: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5929;

    // 0x18089c19e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x64f8ab99db58049e;

    // 0x18089c20e: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6043;

    // 0x18089c229: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x38;
    *(uint8_t*)0x7fff001fee16 = 0xe3;
    *(uint8_t*)0x7fff001fee15 = 0x67;
    *(uint8_t*)0x7fff001fee14 = 0x9e;
    *(uint8_t*)0x7fff001fee13 = 0x24;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xaa;
    *(uint64_t*)0x7fff001fee10 = v6202;

    // 0x18089c259: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6252;

    // 0x18089c268: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6282;

    // 0x18089c280: or eax, r14d
    *(bytes<0>*)<sym> = t411;

    // 0x18089c283: lea edx, [r15 + r14]
    *(bytes<0>*)<sym> = t411;

    // 0x18089c292: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6349;

    // 0x18089c29b: mov edi, r14d
    *(bytes<0>*)<sym> = t411;

    // 0x18089c29e: and edi, eax
    *(bytes<0>*)<sym> = t412;

    // 0x18089c2a0: and ecx, eax
    *(bytes<0>*)<sym> = t413;

    // 0x18089c2b5: mov r15d, r11d
    *(bytes<0>*)<sym> = t414;

    // 0x18089c2b8: and r15d, eax
    *(bytes<0>*)<sym> = t415;

    // 0x18089c2bb: lea r9d, [r8 + r11]
    *(bytes<0>*)<sym> = t414;

    // 0x18089c2bf: or r11d, r8d
    *(bytes<0>*)<sym> = t414;

    // 0x18089c2c4: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089c2cc: cmp edx, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x18089c2d8: and ecx, eax
    *(bytes<0>*)<sym> = t417;

    // 0x18089c2dd: sub r9d, edi
    *(bytes<0>*)<sym> = t418;

    // 0x18089c2e0: and eax, r9d
    *(bytes<0>*)<sym> = t419;

    // 0x18089c2fb: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089c304: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089c315: cmp eax, ecx
    *(bytes<0>*)<sym> = t420;

    // 0x18089c31a: add r11d, edi
    *(bytes<0>*)<sym> = t421;

    // 0x18089c31d: neg r11d
    *(bytes<0>*)<sym> = t422;

    // 0x18089c320: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = t423;

    // 0x18089c349: movzx eax, r9b
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x18089c38d: add qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t426;
    *(uint8_t*)0x7fff001fedd6 = t427;
    *(uint8_t*)0x7fff001fedd5 = t428;
    *(uint8_t*)0x7fff001fedd4 = t429;
    *(uint8_t*)0x7fff001fedd3 = t430;
    *(uint8_t*)0x7fff001fedd2 = t431;
    *(uint8_t*)0x7fff001fedd1 = t432;
    *(uint64_t*)0x7fff001fedd0 = t144;

    // 0x18089c3b7: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee47 = 0x38;
    *(uint8_t*)0x7fff001fee46 = 0xe3;
    *(uint8_t*)0x7fff001fee45 = 0x67;
    *(uint8_t*)0x7fff001fee44 = 0x9e;
    *(uint8_t*)0x7fff001fee43 = 0x24;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xaa;
    *(uint64_t*)0x7fff001fee40 = v6813;

    // 0x18089c3ba: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6718;

    // 0x18089c3cf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x7e;
    *(uint8_t*)0x7fff001fee1e = 0x17;
    *(uint8_t*)0x7fff001fee1d = 0xb6;
    *(uint8_t*)0x7fff001fee1c = 0xde;
    *(uint8_t*)0x7fff001fee1b = 0xc;
    *(uint8_t*)0x7fff001fee1a = 0x81;
    *(uint8_t*)0x7fff001fee19 = 0x19;
    *(uint64_t*)0x7fff001fee18 = v6841;

    // 0x18089c40a: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6905;

    // 0x18089c4a5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7072;

    // 0x18089c4af: movzx esi, sil
    *(bytes<0>*)<sym> = t433;
    *(bytes<0>*)<sym> = t434;

    // 0x18089c4ce: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7132;

    // 0x18089c4e0: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7165;

    // 0x18089c520: mov qword ptr [r8 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t435;
    *(uint8_t*)0x7fff001fee7e = t436;
    *(uint8_t*)0x7fff001fee7d = t437;
    *(uint8_t*)0x7fff001fee7c = t438;
    *(uint8_t*)0x7fff001fee7b = t439;
    *(uint8_t*)0x7fff001fee7a = t440;
    *(uint8_t*)0x7fff001fee79 = t441;
    *(uint64_t*)0x7fff001fee78 = v7245;

    // 0x18089c531: mov qword ptr [r8 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t442;
    *(uint8_t*)0x7fff001feebe = t443;
    *(uint8_t*)0x7fff001feebd = t444;
    *(uint8_t*)0x7fff001feebc = t445;
    *(uint8_t*)0x7fff001feebb = t446;
    *(uint8_t*)0x7fff001feeba = t447;
    *(uint8_t*)0x7fff001feeb9 = t448;
    *(uint64_t*)0x7fff001feeb8 = v7286;

    // 0x18089c598: mov qword ptr [r8 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t449;
    *(uint8_t*)0x7fff001feec6 = t450;
    *(uint8_t*)0x7fff001feec5 = t451;
    *(uint8_t*)0x7fff001feec4 = t452;
    *(uint8_t*)0x7fff001feec3 = t453;
    *(uint8_t*)0x7fff001feec2 = t454;
    *(uint8_t*)0x7fff001feec1 = t455;
    *(uint64_t*)0x7fff001feec0 = v7397;

    // 0x18089c5cc: mov qword ptr [r8 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t456;
    *(uint8_t*)0x7fff001feefe = t457;
    *(uint8_t*)0x7fff001feefd = t458;
    *(uint8_t*)0x7fff001feefc = t459;
    *(uint8_t*)0x7fff001feefb = t460;
    *(uint8_t*)0x7fff001feefa = t461;
    *(uint8_t*)0x7fff001feef9 = t462;
    *(uint64_t*)0x7fff001feef8 = v7454;

    // 0x18089c5ef: mov eax, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x18089c601: mov qword ptr [r8 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t464;
    *(uint8_t*)0x7fff001fef0e = t465;
    *(uint8_t*)0x7fff001fef0d = t466;
    *(uint8_t*)0x7fff001fef0c = t467;
    *(uint8_t*)0x7fff001fef0b = t468;
    *(uint8_t*)0x7fff001fef0a = t469;
    *(uint8_t*)0x7fff001fef09 = t470;
    *(uint64_t*)0x7fff001fef08 = v7522;

    // 0x18089c635: mov qword ptr [r8 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7589;

    // 0x18089c65a: mov qword ptr [r8 + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v7650;

    // 0x18089c687: mov qword ptr [r8 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7717;

    // 0x18089c692: mov qword ptr [r8 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7736;

    // 0x18089c6b4: mov qword ptr [r8 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7760;

    // 0x18089c6d6: mov qword ptr [r8 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7791;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v7896;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t471;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2633;
    *(uint8_t*)0x7fff001ff036 = v2634;
    *(uint8_t*)0x7fff001ff035 = v2635;
    *(uint8_t*)0x7fff001ff034 = v2636;
    *(uint8_t*)0x7fff001ff033 = v2637;
    *(uint8_t*)0x7fff001ff032 = v2638;
    *(uint8_t*)0x7fff001ff031 = v2639;
    *(uint8_t*)0x7fff001ff030 = v2640;
    *(uint8_t*)0x7fff001ff02f = v7726;
    *(uint8_t*)0x7fff001ff02e = v7727;
    *(uint8_t*)0x7fff001ff02d = v7728;
    *(uint8_t*)0x7fff001ff02c = v7729;
    *(uint8_t*)0x7fff001ff02b = v7730;
    *(uint8_t*)0x7fff001ff02a = v7731;
    *(uint8_t*)0x7fff001ff029 = v7732;
    *(uint128_t*)0x7fff001ff028 = v7982;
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
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t472;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2554;
    *(uint8_t*)0x7fff001feff6 = v2555;
    *(uint8_t*)0x7fff001feff5 = v2556;
    *(uint8_t*)0x7fff001feff4 = v2557;
    *(uint8_t*)0x7fff001feff3 = v2558;
    *(uint8_t*)0x7fff001feff2 = v2559;
    *(uint8_t*)0x7fff001feff1 = v2560;
    *(uint8_t*)0x7fff001feff0 = v2561;
    *(uint8_t*)0x7fff001fefef = v2535;
    *(uint8_t*)0x7fff001fefee = v2536;
    *(uint8_t*)0x7fff001fefed = v2537;
    *(uint8_t*)0x7fff001fefec = v2538;
    *(uint8_t*)0x7fff001fefeb = v2539;
    *(uint8_t*)0x7fff001fefea = v2540;
    *(uint8_t*)0x7fff001fefe9 = v2541;
    *(uint128_t*)0x7fff001fefe8 = v8103;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x6000000004000000000000000000;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t473;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v7531;
    *(uint8_t*)0x7fff001fef86 = v7532;
    *(uint8_t*)0x7fff001fef85 = v7533;
    *(uint8_t*)0x7fff001fef84 = v7534;
    *(uint8_t*)0x7fff001fef83 = v7535;
    *(uint8_t*)0x7fff001fef82 = v7536;
    *(uint8_t*)0x7fff001fef81 = v7537;
    *(uint8_t*)0x7fff001fef7f = v2401;
    *(uint8_t*)0x7fff001fef7e = v2402;
    *(uint8_t*)0x7fff001fef7d = v2403;
    *(uint8_t*)0x7fff001fef7c = v2404;
    *(uint8_t*)0x7fff001fef7b = v2405;
    *(uint8_t*)0x7fff001fef7a = v2406;
    *(uint8_t*)0x7fff001fef79 = v2407;
    *(uint128_t*)0x7fff001fef78 = v8314;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t474;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v7463;
    *(uint8_t*)0x7fff001fef76 = v7464;
    *(uint8_t*)0x7fff001fef75 = v7465;
    *(uint8_t*)0x7fff001fef74 = v7466;
    *(uint8_t*)0x7fff001fef73 = v7467;
    *(uint8_t*)0x7fff001fef72 = v7468;
    *(uint8_t*)0x7fff001fef71 = v7469;
    *(uint8_t*)0x7fff001fef6f = v2357;
    *(uint8_t*)0x7fff001fef6e = v2358;
    *(uint8_t*)0x7fff001fef6d = v2359;
    *(uint8_t*)0x7fff001fef6c = v2360;
    *(uint8_t*)0x7fff001fef6b = v2361;
    *(uint8_t*)0x7fff001fef6a = v2362;
    *(uint8_t*)0x7fff001fef69 = v2363;
    *(uint128_t*)0x7fff001fef68 = v8345;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t475;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2365;
    *(uint8_t*)0x7fff001fef66 = v2366;
    *(uint8_t*)0x7fff001fef65 = v2367;
    *(uint8_t*)0x7fff001fef64 = v2368;
    *(uint8_t*)0x7fff001fef63 = v2369;
    *(uint8_t*)0x7fff001fef62 = v2370;
    *(uint8_t*)0x7fff001fef61 = v2371;
    *(uint8_t*)0x7fff001fef5f = v2346;
    *(uint8_t*)0x7fff001fef5e = v2347;
    *(uint8_t*)0x7fff001fef5d = v2348;
    *(uint8_t*)0x7fff001fef5c = v2349;
    *(uint8_t*)0x7fff001fef5b = v2350;
    *(uint8_t*)0x7fff001fef5a = v2351;
    *(uint8_t*)0x7fff001fef59 = v2352;
    *(uint128_t*)0x7fff001fef58 = v8376;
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
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t476;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2316;
    *(uint8_t*)0x7fff001fef46 = v2317;
    *(uint8_t*)0x7fff001fef45 = v2318;
    *(uint8_t*)0x7fff001fef44 = v2319;
    *(uint8_t*)0x7fff001fef43 = v2320;
    *(uint8_t*)0x7fff001fef42 = v2321;
    *(uint8_t*)0x7fff001fef41 = v2322;
    *(uint8_t*)0x7fff001fef3f = v7406;
    *(uint8_t*)0x7fff001fef3e = v7407;
    *(uint8_t*)0x7fff001fef3d = v7408;
    *(uint8_t*)0x7fff001fef3c = v7409;
    *(uint8_t*)0x7fff001fef3b = v7410;
    *(uint8_t*)0x7fff001fef3a = v7411;
    *(uint8_t*)0x7fff001fef39 = v7412;
    *(uint128_t*)0x7fff001fef38 = v8437;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t477;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v7295;
    *(uint8_t*)0x7fff001fef36 = v7296;
    *(uint8_t*)0x7fff001fef35 = v7297;
    *(uint8_t*)0x7fff001fef34 = v7298;
    *(uint8_t*)0x7fff001fef33 = v7299;
    *(uint8_t*)0x7fff001fef32 = v7300;
    *(uint8_t*)0x7fff001fef31 = v7301;
    *(uint8_t*)0x7fff001fef2f = v2275;
    *(uint8_t*)0x7fff001fef2e = v2276;
    *(uint8_t*)0x7fff001fef2d = v2277;
    *(uint8_t*)0x7fff001fef2c = v2278;
    *(uint8_t*)0x7fff001fef2b = v2279;
    *(uint8_t*)0x7fff001fef2a = v2280;
    *(uint8_t*)0x7fff001fef29 = v2281;
    *(uint128_t*)0x7fff001fef28 = v8468;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x7f;
    *(uint8_t*)0x7fff001fef0a = 0xff;
    *(uint8_t*)0x7fff001fef09 = 0xb6;
    *(uint128_t*)0x7fff001fef08 = 0x17fffb669;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t478;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v7256;
    *(uint8_t*)0x7fff001feef6 = v7257;
    *(uint8_t*)0x7fff001feef5 = v7258;
    *(uint8_t*)0x7fff001feef4 = v7259;
    *(uint8_t*)0x7fff001feef3 = v7260;
    *(uint8_t*)0x7fff001feef2 = v7261;
    *(uint8_t*)0x7fff001feef1 = v7262;
    *(uint8_t*)0x7fff001feef0 = v7263;
    *(uint8_t*)0x7fff001feeef = v2146;
    *(uint8_t*)0x7fff001feeee = v2147;
    *(uint8_t*)0x7fff001feeed = v2148;
    *(uint8_t*)0x7fff001feeec = v2149;
    *(uint8_t*)0x7fff001feeeb = v2150;
    *(uint8_t*)0x7fff001feeea = v2151;
    *(uint8_t*)0x7fff001feee9 = v2152;
    *(uint128_t*)0x7fff001feee8 = v8589;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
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
    *(uint128_t*)0x7fff001feec8 = 0x2;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x38e3679e241faad1;

    // 0x180151d19: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feeb8 = v8734;

    // 0x180151d2a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff058 = v8755;

    // 0x1801d9f25: push rbp
    *(uint8_t*)0x7fff001feea7 = t479;
    *(uint8_t*)0x7fff001feea6 = t480;
    *(uint8_t*)0x7fff001feea5 = t481;
    *(uint8_t*)0x7fff001feea4 = t482;
    *(uint8_t*)0x7fff001feea3 = t483;
    *(uint8_t*)0x7fff001feea2 = t484;
    *(uint8_t*)0x7fff001feea1 = t485;
    *(uint64_t*)0x7fff001feea0 = v7892;

    // 0x1801da05e: cmp r10, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x1801da065: and edi, ebx
    *(bytes<0>*)<sym> = t487;

    // 0x1801da07e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x3859ac38c3d3fd30;

    // 0x1801da183: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x99b607cb1dd91e28;

    // 0x1801da208: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feebf = t488;
    *(uint8_t*)0x7fff001feebe = t489;
    *(uint8_t*)0x7fff001feebd = t490;
    *(uint8_t*)0x7fff001feebc = t491;
    *(uint8_t*)0x7fff001feebb = t492;
    *(uint8_t*)0x7fff001feeba = t493;
    *(uint8_t*)0x7fff001feeb9 = t494;
    *(uint64_t*)0x7fff001feeb8 = v9611;

    // 0x1801da20c: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001fef77 = t495;
    *(uint8_t*)0x7fff001fef76 = t496;
    *(uint8_t*)0x7fff001fef75 = t497;
    *(uint8_t*)0x7fff001fef74 = t498;
    *(uint8_t*)0x7fff001fef73 = t499;
    *(uint8_t*)0x7fff001fef72 = t500;
    *(uint8_t*)0x7fff001fef71 = t501;
    *(uint64_t*)0x7fff001fef70 = v9642;

    // 0x1801da22e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff057 = 0x8c;
    *(uint8_t*)0x7fff001ff056 = 0xee;
    *(uint8_t*)0x7fff001ff055 = 0x9c;
    *(uint8_t*)0x7fff001ff054 = 0xab;
    *(uint8_t*)0x7fff001ff053 = 0x90;
    *(uint8_t*)0x7fff001ff052 = 0xda;
    *(uint8_t*)0x7fff001ff051 = 0x11;
    *(uint64_t*)0x7fff001ff050 = v9685;

    // 0x1801da246: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff05f = t502;
    *(uint8_t*)0x7fff001ff05e = t503;
    *(uint8_t*)0x7fff001ff05d = t504;
    *(uint8_t*)0x7fff001ff05c = t505;
    *(uint8_t*)0x7fff001ff05b = t506;
    *(uint8_t*)0x7fff001ff05a = t507;
    *(uint8_t*)0x7fff001ff059 = t508;
    *(uint64_t*)0x7fff001ff058 = v9714;

    // 0x1804003b4: call 0x180390039
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x80;
    *(uint8_t*)0x7fff001feeb2 = 0x40;
    *(uint8_t*)0x7fff001feeb1 = 0x3;
    *(uint64_t*)0x7fff001feeb0 = 0x1804003b9;
```
