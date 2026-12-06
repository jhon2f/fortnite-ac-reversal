# Devirtualized pseudocode — chain driver_14044bf3f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044bf3f` |
| seed | `0x532bc5a88adfc5f8` |
| insns_emulated | `4000` |
| expected_insns | `1202` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb7bddf26a8ac901d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1151 |
| raw mem_writes | 6810 |
| stmts after lifting | 7961 |
| constant-only writes before fold | 6926 |
| constant-only writes after fold  | 6926 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 6252 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xb7bddf26a8ac7afb
   rcx = 0x2b5ee2bbc6d7a2df
   rdx = 0x93b0a61b68edc169
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb7bddf26a8ac901f
```

## CSE common sub-expressions

```
    t1 = (v3926 - v3089)
    t2 = (v4965 ^ v4961)
    t3 = (v4967 * v4961)
    t4 = (v4978 >> 0x3c)
    t5 = (v4987 >> 0x20)
    t6 = (v4989 >> (zext<64>(extract<7:0>(v4980)) & 0x3f))
    t7 = (v4996 ^ v4974)
    t8 = (v5034 * v4961)
    t9 = (v5047 ^ v5045)
   t10 = (v5049 * v5045)
   t11 = (v5060 >> 0x3c)
   t12 = (v5069 >> 0x20)
   t13 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
   t14 = (v5078 ^ v5056)
   t15 = (v5085 * v5045)
   t16 = (v5092 ^ v5041)
   t17 = (v5105 ^ v5103)
   t18 = (v5107 * v5103)
   t19 = (v5118 >> 0x3c)
   t20 = (v5127 >> 0x20)
   t21 = (v5129 >> (zext<64>(extract<7:0>(v5120)) & 0x3f))
   t22 = (v5143 ^ v5096)
   t23 = (v5136 ^ v5114)
   t24 = (v5152 * v5103)
   t25 = (v5159 ^ v5041)
   t26 = (v5170 ^ v5163)
   t27 = (v5172 | v5145)
   t28 = (v5188 ^ v5186)
   t29 = (v5192 * v5186)
   t30 = (v5203 >> 0x3c)
   t31 = (v5212 >> 0x20)
   t32 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t33 = (v5221 ^ v5199)
   t34 = (v5228 * v5186)
   t35 = (v5235 ^ v5041)
   t36 = (v5246 ^ v5239)
   t37 = (v5248 | v5179)
   t38 = concat(0x0, ((v5302 == 1) ? 0x1 : 0x0))
   t39 = (v5330 ^ v5328)
   t40 = (v5332 * v5328)
   t41 = (v5343 >> 0x3c)
   t42 = (v5352 >> 0x20)
   t43 = (v5354 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
   t44 = (v5361 ^ v5339)
   t45 = (v5368 * v5328)
   t46 = (v5375 ^ v5041)
   t47 = (v5415 + v5407)
   t48 = (v5901 ^ v5897)
   t49 = (v5903 * v5897)
   t50 = (v5914 >> 0x3c)
   t51 = (v5923 >> 0x20)
   t52 = (v5925 >> (zext<64>(extract<7:0>(v5916)) & 0x3f))
   t53 = (v5932 ^ v5910)
   t54 = (v5948 ^ v5946)
   t55 = (v5950 * v5946)
   t56 = (v5961 >> 0x3c)
   t57 = (v5970 >> 0x20)
   t58 = (v5972 >> (zext<64>(extract<7:0>(v5963)) & 0x3f))
   t59 = (v5939 * v5897)
   t60 = (v5979 ^ v5957)
   t61 = (v5990 * v5946)
   t62 = (v5986 ^ v5997)
   t63 = (v6010 ^ v6008)
   t64 = (v6014 * v6008)
   t65 = (v6025 >> 0x3c)
   t66 = (v6034 >> 0x20)
   t67 = (v6036 >> (zext<64>(extract<7:0>(v6027)) & 0x3f))
   t68 = (v6050 ^ v6001)
   t69 = (v6043 ^ v6021)
   t70 = (v6059 * v6008)
   t71 = (v6066 ^ v5997)
   t72 = (v6077 ^ v6070)
   t73 = (v6079 | v6052)
   t74 = concat(extract<63:8>(v6138), ((v6143 == 1) ? 0x1 : 0x0))
   t75 = concat(extract<63:8>(v6138), 0x0)
   t76 = (v6156 ^ v6154)
   t77 = (v6160 * v6154)
   t78 = (v6171 >> 0x3c)
   t79 = (v6180 >> 0x20)
   t80 = (v6182 >> (zext<64>(extract<7:0>(v6173)) & 0x3f))
   t81 = (v6189 ^ v6167)
   t82 = (v6196 * v6154)
   t83 = (v6203 ^ v5997)
   t84 = concat(0x0, ((v6222 == 1) ? 0x1 : 0x0))
   t85 = (v6252 ^ v6250)
   t86 = (v6254 * v6250)
   t87 = (v6265 >> 0x3c)
   t88 = (v6274 >> 0x20)
   t89 = (v6276 >> (zext<64>(extract<7:0>(v6267)) & 0x3f))
   t90 = (v6283 ^ v6261)
   t91 = (v6290 * v6250)
   t92 = (v6297 ^ v5997)
   t93 = (v6353 + v6345)
   t94 = (v6440 & v6412)
   t95 = (v6438 >> 0x1c)
   t96 = (v6463 & v6412)
   t97 = zext<?>(v6572)
   t98 = (v6570 >> 0x1b)
   t99 = zext<?>(v6661)
  t100 = zext<?>(v6669)
  t101 = (v6677 >> 0x1c)
  t102 = concat(0x0, (((~(v6706) & ~(v6710)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v6731)
  t104 = zext<?>(v6734)
  t105 = (v6753 << 0x1c)
  t106 = (v6670 | v6763)
  t107 = zext<?>(v6790)
  t108 = zext<?>(v6805)
  t109 = (v6820 >> 0x38)
  t110 = concat(0x0, (((~(v6831) & ~(v6835)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v6839)
  t112 = concat(extract<63:8>(v6806), ((v6853 == 1) ? 0x1 : 0x0))
  t113 = (v6861 >> 0x38)
  t114 = concat(0x0, ((((~(v6706) & ~(v6710)) == 1) ? 0x1 : 0x0) & ((v6853 == 1) ? 0x1 : 0x0)))
  t115 = concat(0x0, (((((~(v6706) & ~(v6710)) == 1) ? 0x1 : 0x0) & ((v6853 == 1) ? 0x1 : 0x0)) | (((~(v6831) & ~(v6835)) == 1) ? 0x1 : 0x0)))
  t116 = (v7041 >> 0x37)
  t117 = concat(extract<63:8>(v7057), 0x0)
  t118 = concat(extract<63:8>(v7145), (extract<7:0>(v7145) + (((((~(v6706) & ~(v6710)) == 1) ? 0x1 : 0x0) & ((v6853 == 1) ? 0x1 : 0x0)) | (((~(v6831) & ~(v6835)) == 1) ? 0x1 : 0x0))))
  t119 = zext<?>(v7170)
  t120 = (v7171 << 0x38)
  t121 = (v7182 & v7180)
  t122 = (v7184 | v7173)
  t123 = (v7209 - v7191)
  t124 = (v7253 - v7191)
  t125 = (v7277 + v7269)
  t126 = (v7419 - v7421)
  t127 = (v7483 + v7421)
  t128 = (v7421 - v7411)
  t129 = (v7506 + v7514)
  t130 = (v7616 - v7411)
  t131 = (v7618 + v7514)
  t132 = (v7640 - v7191)
  t133 = (v7652 + v7644)
  t134 = -(v7191)
  t135 = (v7806 - v7753)
  t136 = (v7808 - v7799)
  t137 = (v7824 + v7816)
  t138 = (v7853 + v7886)
  t139 = (v8375 - v8368)
  t140 = (v8410 - v8408)
  t141 = (v8420 + v8412)
  t142 = (v8436 + v8430)
  t143 = (v8501 - v8493)
  t144 = (v8519 - v8493)
  t145 = (v8598 + v5379)
  t146 = (v8734 + v6301)
  t147 = extract<63:56>(v2048)
  t148 = extract<55:48>(v2048)
  t149 = extract<47:40>(v2048)
  t150 = extract<39:32>(v2048)
  t151 = extract<31:24>(v2048)
  t152 = extract<23:16>(v2048)
  t153 = extract<15:8>(v2048)
  t154 = extract<63:56>(v2050)
  t155 = extract<55:48>(v2050)
  t156 = extract<47:40>(v2050)
  t157 = extract<39:32>(v2050)
  t158 = extract<31:24>(v2050)
  t159 = extract<23:16>(v2050)
  t160 = extract<15:8>(v2050)
  t161 = extract<63:56>(v2054)
  t162 = extract<55:48>(v2054)
  t163 = extract<47:40>(v2054)
  t164 = extract<39:32>(v2054)
  t165 = extract<31:24>(v2054)
  t166 = extract<23:16>(v2054)
  t167 = extract<15:8>(v2054)
  t168 = extract<63:56>(v2058)
  t169 = extract<55:48>(v2058)
  t170 = extract<47:40>(v2058)
  t171 = extract<39:32>(v2058)
  t172 = extract<31:24>(v2058)
  t173 = extract<23:16>(v2058)
  t174 = extract<15:8>(v2058)
  t175 = extract<63:56>(v2056)
  t176 = extract<55:48>(v2056)
  t177 = extract<47:40>(v2056)
  t178 = extract<39:32>(v2056)
  t179 = extract<31:24>(v2056)
  t180 = extract<23:16>(v2056)
  t181 = extract<15:8>(v2056)
  t182 = extract<63:56>(v2051)
  t183 = extract<55:48>(v2051)
  t184 = extract<47:40>(v2051)
  t185 = extract<39:32>(v2051)
  t186 = extract<31:24>(v2051)
  t187 = extract<23:16>(v2051)
  t188 = extract<15:8>(v2051)
  t189 = extract<63:56>(v2053)
  t190 = extract<55:48>(v2053)
  t191 = extract<47:40>(v2053)
  t192 = extract<39:32>(v2053)
  t193 = extract<31:24>(v2053)
  t194 = extract<23:16>(v2053)
  t195 = extract<15:8>(v2053)
  t196 = extract<63:56>(v2055)
  t197 = extract<55:48>(v2055)
  t198 = extract<47:40>(v2055)
  t199 = extract<39:32>(v2055)
  t200 = extract<31:24>(v2055)
  t201 = extract<23:16>(v2055)
  t202 = extract<15:8>(v2055)
  t203 = extract<63:56>(v2057)
  t204 = extract<55:48>(v2057)
  t205 = extract<47:40>(v2057)
  t206 = extract<39:32>(v2057)
  t207 = extract<31:24>(v2057)
  t208 = extract<23:16>(v2057)
  t209 = extract<15:8>(v2057)
  t210 = extract<63:56>(v2403)
  t211 = extract<55:48>(v2403)
  t212 = extract<47:40>(v2403)
  t213 = extract<39:32>(v2403)
  t214 = extract<31:24>(v2403)
  t215 = extract<23:16>(v2403)
  t216 = extract<15:8>(v2403)
  t217 = extract<63:56>(v2059)
  t218 = extract<55:48>(v2059)
  t219 = extract<47:40>(v2059)
  t220 = extract<39:32>(v2059)
  t221 = extract<31:24>(v2059)
  t222 = extract<23:16>(v2059)
  t223 = extract<15:8>(v2059)
  t224 = extract<63:56>(v2049)
  t225 = extract<55:48>(v2049)
  t226 = extract<47:40>(v2049)
  t227 = extract<39:32>(v2049)
  t228 = extract<31:24>(v2049)
  t229 = extract<23:16>(v2049)
  t230 = extract<15:8>(v2049)
  t231 = extract<63:56>(v3050)
  t232 = extract<55:48>(v3050)
  t233 = extract<47:40>(v3050)
  t234 = extract<39:32>(v3050)
  t235 = extract<31:24>(v3050)
  t236 = extract<23:16>(v3050)
  t237 = extract<15:8>(v3050)
  t238 = extract<63:56>(v3063)
  t239 = extract<55:48>(v3063)
  t240 = extract<47:40>(v3063)
  t241 = extract<39:32>(v3063)
  t242 = extract<31:24>(v3063)
  t243 = extract<23:16>(v3063)
  t244 = extract<15:8>(v3063)
  t245 = extract<63:56>(v3089)
  t246 = extract<55:48>(v3089)
  t247 = extract<47:40>(v3089)
  t248 = extract<39:32>(v3089)
  t249 = extract<31:24>(v3089)
  t250 = extract<23:16>(v3089)
  t251 = extract<15:8>(v3089)
  t252 = extract<63:56>(v3102)
  t253 = extract<55:48>(v3102)
  t254 = extract<47:40>(v3102)
  t255 = extract<39:32>(v3102)
  t256 = extract<31:24>(v3102)
  t257 = extract<23:16>(v3102)
  t258 = extract<15:8>(v3102)
  t259 = extract<63:56>(v3128)
  t260 = extract<55:48>(v3128)
  t261 = extract<47:40>(v3128)
  t262 = extract<39:32>(v3128)
  t263 = extract<31:24>(v3128)
  t264 = extract<23:16>(v3128)
  t265 = extract<15:8>(v3128)
  t266 = extract<63:56>(v3156)
  t267 = extract<55:48>(v3156)
  t268 = extract<47:40>(v3156)
  t269 = extract<39:32>(v3156)
  t270 = extract<31:24>(v3156)
  t271 = extract<23:16>(v3156)
  t272 = extract<15:8>(v3156)
  t273 = extract<63:56>(v3169)
  t274 = extract<55:48>(v3169)
  t275 = extract<47:40>(v3169)
  t276 = extract<39:32>(v3169)
  t277 = extract<31:24>(v3169)
  t278 = extract<23:16>(v3169)
  t279 = extract<15:8>(v3169)
  t280 = extract<63:56>(v3182)
  t281 = extract<55:48>(v3182)
  t282 = extract<47:40>(v3182)
  t283 = extract<39:32>(v3182)
  t284 = extract<31:24>(v3182)
  t285 = extract<23:16>(v3182)
  t286 = extract<15:8>(v3182)
  t287 = extract<63:56>(v3195)
  t288 = extract<55:48>(v3195)
  t289 = extract<47:40>(v3195)
  t290 = extract<39:32>(v3195)
  t291 = extract<31:24>(v3195)
  t292 = extract<23:16>(v3195)
  t293 = extract<15:8>(v3195)
  t294 = extract<63:56>(v3208)
  t295 = extract<55:48>(v3208)
  t296 = extract<47:40>(v3208)
  t297 = extract<39:32>(v3208)
  t298 = extract<31:24>(v3208)
  t299 = extract<23:16>(v3208)
  t300 = extract<15:8>(v3208)
  t301 = extract<63:56>(v3154)
  t302 = extract<55:48>(v3154)
  t303 = extract<47:40>(v3154)
  t304 = extract<39:32>(v3154)
  t305 = extract<31:24>(v3154)
  t306 = extract<23:16>(v3154)
  t307 = extract<15:8>(v3154)
  t308 = extract<63:56>(v3471)
  t309 = extract<55:48>(v3471)
  t310 = extract<47:40>(v3471)
  t311 = extract<39:32>(v3471)
  t312 = extract<31:24>(v3471)
  t313 = extract<23:16>(v3471)
  t314 = extract<15:8>(v3471)
  t315 = extract<63:56>(v3793)
  t316 = extract<55:48>(v3793)
  t317 = extract<47:40>(v3793)
  t318 = extract<39:32>(v3793)
  t319 = extract<31:24>(v3793)
  t320 = extract<23:16>(v3793)
  t321 = extract<15:8>(v3793)
  t322 = extract<63:56>(v3857)
  t323 = extract<55:48>(v3857)
  t324 = extract<47:40>(v3857)
  t325 = extract<39:32>(v3857)
  t326 = extract<31:24>(v3857)
  t327 = extract<23:16>(v3857)
  t328 = extract<15:8>(v3857)
  t329 = extract<63:56>(v5379)
  t330 = extract<55:48>(v5379)
  t331 = extract<47:40>(v5379)
  t332 = extract<39:32>(v5379)
  t333 = extract<31:24>(v5379)
  t334 = extract<23:16>(v5379)
  t335 = extract<15:8>(v5379)
  t336 = (v6207 - v6214)
  t337 = extract<63:56>(v6301)
  t338 = extract<55:48>(v6301)
  t339 = extract<47:40>(v6301)
  t340 = extract<39:32>(v6301)
  t341 = extract<31:24>(v6301)
  t342 = extract<23:16>(v6301)
  t343 = extract<15:8>(v6301)
  t344 = extract<63:56>(v6442)
  t345 = extract<55:48>(v6442)
  t346 = extract<47:40>(v6442)
  t347 = extract<39:32>(v6442)
  t348 = extract<31:24>(v6442)
  t349 = extract<23:16>(v6442)
  t350 = extract<15:8>(v6442)
  t351 = extract<31:0>(v6570)
  t352 = (v6572 & 0xfffffff)
  t353 = -(v6661)
  t354 = extract<31:0>(v6681)
  t355 = (v6731 + extract<31:0>(v6712))
  t356 = extract<63:56>(v6770)
  t357 = extract<55:48>(v6770)
  t358 = extract<47:40>(v6770)
  t359 = extract<39:32>(v6770)
  t360 = extract<31:24>(v6770)
  t361 = extract<23:16>(v6770)
  t362 = extract<15:8>(v6770)
  t363 = (v6734 & 0xfffffff)
  t364 = extract<31:24>(v6790)
  t365 = extract<23:16>(v6790)
  t366 = extract<15:8>(v6790)
  t367 = extract<7:0>(v6790)
  t368 = extract<31:24>(v6805)
  t369 = extract<23:16>(v6805)
  t370 = extract<15:8>(v6805)
  t371 = extract<7:0>(v6805)
  t372 = -(v6790)
  t373 = (extract<31:0>(v6681) + extract<31:0>(v6712))
  t374 = (v6839 & 0xfffffff)
  t375 = (extract<7:0>(v7145) + (((((~(v6706) & ~(v6710)) == 1) ? 0x1 : 0x0) & ((v6853 == 1) ? 0x1 : 0x0)) | (((~(v6831) & ~(v6835)) == 1) ? 0x1 : 0x0)))
  t376 = zext<?>(v7169)
  t377 = extract<63:56>(v7377)
  t378 = extract<55:48>(v7377)
  t379 = extract<47:40>(v7377)
  t380 = extract<39:32>(v7377)
  t381 = extract<31:24>(v7377)
  t382 = extract<23:16>(v7377)
  t383 = extract<15:8>(v7377)
  t384 = extract<63:56>(v7487)
  t385 = extract<55:48>(v7487)
  t386 = extract<47:40>(v7487)
  t387 = extract<39:32>(v7487)
  t388 = extract<31:24>(v7487)
  t389 = extract<23:16>(v7487)
  t390 = extract<15:8>(v7487)
  t391 = extract<63:56>(v7906)
  t392 = extract<55:48>(v7906)
  t393 = extract<47:40>(v7906)
  t394 = extract<39:32>(v7906)
  t395 = extract<31:24>(v7906)
  t396 = extract<23:16>(v7906)
  t397 = extract<15:8>(v7906)
  t398 = extract<63:56>(v8192)
  t399 = extract<55:48>(v8192)
  t400 = extract<47:40>(v8192)
  t401 = extract<39:32>(v8192)
  t402 = extract<31:24>(v8192)
  t403 = extract<23:16>(v8192)
  t404 = extract<15:8>(v8192)
  t405 = extract<63:56>(v8216)
  t406 = extract<55:48>(v8216)
  t407 = extract<47:40>(v8216)
  t408 = extract<39:32>(v8216)
  t409 = extract<31:24>(v8216)
  t410 = extract<23:16>(v8216)
  t411 = extract<15:8>(v8216)
  t412 = extract<63:56>(v7890)
  t413 = extract<55:48>(v7890)
  t414 = extract<47:40>(v7890)
  t415 = extract<39:32>(v7890)
  t416 = extract<31:24>(v7890)
  t417 = extract<23:16>(v7890)
  t418 = extract<15:8>(v7890)
  t419 = extract<63:56>(v8264)
  t420 = extract<55:48>(v8264)
  t421 = extract<47:40>(v8264)
  t422 = extract<39:32>(v8264)
  t423 = extract<31:24>(v8264)
  t424 = extract<23:16>(v8264)
  t425 = extract<15:8>(v8264)
  t426 = extract<63:56>(v8444)
  t427 = extract<55:48>(v8444)
  t428 = extract<47:40>(v8444)
  t429 = extract<39:32>(v8444)
  t430 = extract<31:24>(v8444)
  t431 = extract<23:16>(v8444)
  t432 = extract<15:8>(v8444)
  t433 = extract<63:56>(v8985)
  t434 = extract<55:48>(v8985)
  t435 = extract<47:40>(v8985)
  t436 = extract<39:32>(v8985)
  t437 = extract<31:24>(v8985)
  t438 = extract<23:16>(v8985)
  t439 = extract<15:8>(v8985)
  t440 = extract<63:56>(v9017)
  t441 = extract<55:48>(v9017)
  t442 = extract<47:40>(v9017)
  t443 = extract<39:32>(v9017)
  t444 = extract<31:24>(v9017)
  t445 = extract<23:16>(v9017)
  t446 = extract<15:8>(v9017)
  t447 = extract<63:56>(v9015)
  t448 = extract<55:48>(v9015)
  t449 = extract<47:40>(v9015)
  t450 = extract<39:32>(v9015)
  t451 = extract<31:24>(v9015)
  t452 = extract<23:16>(v9015)
  t453 = extract<15:8>(v9015)
  t454 = extract<63:56>(v9101)
  t455 = extract<55:48>(v9101)
  t456 = extract<47:40>(v9101)
  t457 = extract<39:32>(v9101)
  t458 = extract<31:24>(v9101)
  t459 = extract<23:16>(v9101)
  t460 = extract<15:8>(v9101)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a2e593: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422a22be: mov rbp, rsp
    rbp = v2770;

    // 0x1422a22c8: mov r8, r12
    r8 = v2673;

    // 0x1422a22cb: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1422a2327: mov r9, rcx
    r9 = v2903;

    // 0x1422a2340: mov r11, rax
    r11 = v2935;

    // 0x1422a2347: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1422a2363: mov rdx, rax
    rdx = v2961;

    // 0x1422a2366: mov r12, rax
    r12 = v2961;

    // 0x1422a236c: mov rsi, rdx
    rsi = v2967;

    // 0x1422a237f: or r9, r11
    r9 = v2905;

    // 0x1422a2382: imul r10, r9
    r10 = v2987;

    // 0x1422a238c: mov r11, r8
    r11 = v2792;

    // 0x1422a2396: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x1422a23a8: mov rax, qword ptr [r8 + 8]
    rax = v2048;

    // 0x1422a23b0: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x1422a23c6: mov rax, qword ptr [r8 + 0x50]
    rax = v2054;

    // 0x1422a23ce: mov r8, qword ptr [r8 + 0x88]
    r8 = v2058;

    // 0x1422a23d9: mov r8, qword ptr [r11 + 0xc0]
    r8 = v2390;

    // 0x1422a23e7: mov r8, qword ptr [r11 + 0xe8]
    r8 = v2051;

    // 0x1422a23f5: mov r8, qword ptr [r11 + 0xf0]
    r8 = v2406;

    // 0x1422a2400: mov r10, qword ptr [r11 + 0xf8]
    r10 = v2053;

    // 0x1422a2407: mov rbx, qword ptr [r11 + 0x100]
    rbx = v2055;

    // 0x1422a2412: mov r14, qword ptr [r11 + 0x120]
    r14 = v2057;

    // 0x1422a2420: mov r13, qword ptr [r11 + 0x150]
    r13 = v2403;

    // 0x1422a242b: mov r8, qword ptr [r11 + 0x158]
    r8 = v2059;

    // 0x1422a2439: mov r11, qword ptr [r11 + 0x170]
    r11 = v2049;

    // 0x1422a245f: mov r11, rdx
    r11 = v2967;

    // 0x1422a2472: imul rbx, r9
    rbx = v3255;

    // 0x1422a2497: mov r11, rdx
    r11 = v2967;

    // 0x1422a24aa: imul rbx, r9
    rbx = v3317;

    // 0x1422a24cf: mov r10, rdx
    r10 = v2967;

    // 0x1422a24e2: imul r11, r9
    r11 = v3379;

    // 0x1422a2507: mov r10, rdx
    r10 = v2967;

    // 0x1422a251a: imul r11, r9
    r11 = v3441;

    // 0x1422a252e: mov rax, qword ptr [rbp - 0x28]
    rax = v3102;

    // 0x1422a2543: mov rdi, rdx
    rdi = v2967;

    // 0x1422a2556: imul r10, r9
    r10 = v3505;

    // 0x1422a255a: mov rax, rcx
    rax = v2950;

    // 0x1422a257e: mov rdi, rdx
    rdi = v2967;

    // 0x1422a2591: imul r10, r9
    r10 = v3569;

    // 0x1422a25b6: mov rdi, rdx
    rdi = v2967;

    // 0x1422a25c9: imul r10, r9
    r10 = v3631;

    // 0x1422a25ee: mov rdi, rdx
    rdi = v2967;

    // 0x1422a2601: imul r10, r9
    r10 = v3693;

    // 0x1422a2626: mov rdi, rdx
    rdi = v2967;

    // 0x1422a2639: imul r10, r9
    r10 = v3763;

    // 0x1422a264d: mov r8, qword ptr [rbp - 0x68]
    r8 = v3208;

    // 0x1422a2662: mov rdi, rdx
    rdi = v2967;

    // 0x1422a2675: imul r10, r9
    r10 = v3827;

    // 0x1422a2689: mov r8, qword ptr [rbp - 0x48]
    r8 = v3050;

    // 0x1422a26a1: mov rdi, rsi
    rdi = v3879;

    // 0x1422a26c1: mov r11, rcx
    r11 = v2950;

    // 0x1422a26c7: mov r14, r12
    r14 = v2965;

    // 0x1422a26cd: mov r12, qword ptr [rbp - 0x18]
    r12 = v2873;

    // 0x1422a26d5: sub r11, r10
    r11 = v3928;

    // 0x1422a26e5: mov rcx, qword ptr [rbp - 8]
    rcx = v2935;

    // 0x1422a26ed: add rdi, r10
    rdi = v3938;

    // 0x1422a2732: add r11, rbx
    r11 = v4023;

    // 0x1422a2735: lea r10, [rdi + rbp]
    r10 = v2782;

    // 0x1422a2743: mov r13, qword ptr [rbp - 0x20]
    r13 = v2843;

    // 0x1422a274f: sub r14, qword ptr [rbp - 0x38]
    r14 = t1;

    // 0x1422a2753: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2813;

    // 0x1422a2757: or rdi, r13
    rdi = v4086;

    // 0x1422a275a: imul rdi, r14
    rdi = v4078;

    // 0x1422a276b: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3115;

    // 0x1422a2772: mov r11, r14
    r11 = v4108;

    // 0x1422a2778: mov rcx, rax
    rcx = v3517;

    // 0x1422a27a3: add r10, r8
    r10 = v4143;

    // 0x1422a27c3: mov rax, qword ptr [rbp - 8]
    rax = v2935;

    // 0x1422a27cb: mov r8, rdx
    r8 = v2967;

    // 0x1422a27d1: sub r8, r11
    r8 = v4215;

    // 0x1422a27e4: add r10, r11
    r10 = v4241;

    // 0x1422a27eb: add r10, rbx
    r10 = v4249;

    // 0x1422a2812: add r11, r8
    r11 = v4278;

    // 0x1422a2815: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3089;

    // 0x1422a2819: mov rsi, qword ptr [rdi + rcx]
    rsi = v4035;

    // 0x1422a283e: add rbx, rdi
    rbx = v4340;

    // 0x1422a284e: mov rsi, rdx
    rsi = v2967;

    // 0x1422a2861: imul rdi, r9
    rdi = v4381;

    // 0x1422a2865: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3517;

    // 0x1422a287c: mov rsi, rdx
    rsi = v2967;

    // 0x1422a288f: imul rdi, r9
    rdi = v4432;

    // 0x1422a28bd: imul rsi, r9
    rsi = v4490;

    // 0x1422a28ce: mov r13, r15
    r13 = v2794;

    // 0x1422a2919: mov r12, qword ptr [rbp - 0x30]
    r12 = v3141;

    // 0x1422a291d: mov r9, r12
    r9 = v4613;

    // 0x1422a2920: xor r9, rdi
    r9 = v4611;

    // 0x1422a2927: mov rcx, r9
    rcx = v4624;

    // 0x1422a292e: mov rsi, r9
    rsi = v4624;

    // 0x1422a2942: mov r14, r12
    r14 = v4613;

    // 0x1422a2945: xor r14, r11
    r14 = v4653;

    // 0x1422a294c: mov rcx, r14
    rcx = v4664;

    // 0x1422a2953: mov r15, r14
    r15 = v4664;

    // 0x1422a2985: mov r11, r12
    r11 = v4613;

    // 0x1422a2988: xor r11, rdi
    r11 = v4732;

    // 0x1422a298f: mov rcx, r11
    rcx = v4743;

    // 0x1422a2996: mov r14, r11
    r14 = v4743;

    // 0x1422a29c1: mov r14, r12
    r14 = v4613;

    // 0x1422a29c4: xor r14, rdi
    r14 = v4799;

    // 0x1422a29cb: mov rcx, r14
    rcx = v4810;

    // 0x1422a29d2: mov r15, r14
    r15 = v4810;

    // 0x1422a2a06: mov r14, r12
    r14 = v4613;

    // 0x1422a2a09: xor r14, r11
    r14 = v4882;

    // 0x1422a2a10: mov rcx, r14
    rcx = v4893;

    // 0x1422a2a17: mov r15, r14
    r15 = v4893;

    // 0x1422a2a3d: mov rdx, rax
    rdx = v4957;

    // 0x1422a2a4a: mov rax, qword ptr [rbp - 0x98]
    rax = v3128;

    // 0x1422a2a51: mov r14, rax
    r14 = v4963;

    // 0x1422a2a54: xor r14, r11
    r14 = t2;

    // 0x1422a2a57: imul r14, r11
    r14 = t3;

    // 0x1422a2a5b: mov rcx, r14
    rcx = v4974;

    // 0x1422a2a5e: shr rcx, 0x3c
    rcx = t4;

    // 0x1422a2a62: mov rsi, r14
    rsi = v4974;

    // 0x1422a2a65: shr rsi, 0x20
    rsi = t5;

    // 0x1422a2a69: shr rsi, cl
    rsi = t6;

    // 0x1422a2a83: xor rsi, r14
    rsi = t7;

    // 0x1422a2a86: imul rsi, r11
    rsi = t8;

    // 0x1422a2a94: mov r11, rax
    r11 = v4963;

    // 0x1422a2a97: xor r11, r10
    r11 = t9;

    // 0x1422a2a9a: imul r11, r10
    r11 = t10;

    // 0x1422a2a9e: mov rcx, r11
    rcx = v5056;

    // 0x1422a2aa1: shr rcx, 0x3c
    rcx = t11;

    // 0x1422a2aa5: mov rdi, r11
    rdi = v5056;

    // 0x1422a2aa8: shr rdi, 0x20
    rdi = t12;

    // 0x1422a2aac: shr rdi, cl
    rdi = t13;

    // 0x1422a2aaf: xor rdi, r11
    rdi = t14;

    // 0x1422a2ab2: imul rdi, r10
    rdi = t15;

    // 0x1422a2ab6: xor rdi, rsi
    rdi = t16;

    // 0x1422a2ac3: mov r11, rax
    r11 = v4963;

    // 0x1422a2ac6: xor r11, r10
    r11 = t17;

    // 0x1422a2ac9: imul r11, r10
    r11 = t18;

    // 0x1422a2acd: mov rcx, r11
    rcx = v5114;

    // 0x1422a2ad0: shr rcx, 0x3c
    rcx = t19;

    // 0x1422a2ad4: mov rbx, r11
    rbx = v5114;

    // 0x1422a2ad7: shr rbx, 0x20
    rbx = t20;

    // 0x1422a2adb: shr rbx, cl
    rbx = t21;

    // 0x1422a2ae8: xor rcx, rdi
    rcx = t22;

    // 0x1422a2aeb: xor rbx, r11
    rbx = t23;

    // 0x1422a2aee: imul rbx, r10
    rbx = t24;

    // 0x1422a2af2: xor rbx, rsi
    rbx = t25;

    // 0x1422a2aff: xor r10, rbx
    r10 = t26;

    // 0x1422a2b02: or r10, rcx
    r10 = t27;

    // 0x1422a2b0f: mov r11, rax
    r11 = v4963;

    // 0x1422a2b12: mov r14, rax
    r14 = v4963;

    // 0x1422a2b15: xor r11, rdi
    r11 = t28;

    // 0x1422a2b18: imul r11, rdi
    r11 = t29;

    // 0x1422a2b1c: mov rcx, r11
    rcx = v5199;

    // 0x1422a2b1f: shr rcx, 0x3c
    rcx = t30;

    // 0x1422a2b23: mov rbx, r11
    rbx = v5199;

    // 0x1422a2b26: shr rbx, 0x20
    rbx = t31;

    // 0x1422a2b2a: shr rbx, cl
    rbx = t32;

    // 0x1422a2b2d: xor rbx, r11
    rbx = t33;

    // 0x1422a2b30: imul rbx, rdi
    rbx = t34;

    // 0x1422a2b34: xor rbx, rsi
    rbx = t35;

    // 0x1422a2b41: xor rcx, rbx
    rcx = t36;

    // 0x1422a2b48: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2873;

    // 0x1422a2b5b: sub rdi, r9
    rdi = v5270;

    // 0x1422a2b69: or rcx, r10
    rcx = t37;

    // 0x1422a2b71: sete al
    rax = t38;

    // 0x1422a2b76: mov r11, rax
    r11 = v5308;

    // 0x1422a2b87: mov r10, r14
    r10 = v5190;

    // 0x1422a2b8a: xor r10, rdx
    r10 = t39;

    // 0x1422a2b8d: imul r10, rdx
    r10 = t40;

    // 0x1422a2b91: mov rcx, r10
    rcx = v5339;

    // 0x1422a2b94: shr rcx, 0x3c
    rcx = t41;

    // 0x1422a2b98: mov rax, r10
    rax = v5339;

    // 0x1422a2b9b: shr rax, 0x20
    rax = t42;

    // 0x1422a2b9f: shr rax, cl
    rax = t43;

    // 0x1422a2ba2: xor rax, r10
    rax = t44;

    // 0x1422a2ba5: imul rax, rdx
    rax = t45;

    // 0x1422a2ba9: xor rax, rsi
    rax = t46;

    // 0x1422a2bb3: add rdi, r9
    rdi = v5255;

    // 0x1422a2bb6: mov rcx, rax
    rcx = v5379;

    // 0x1422a2bb9: sub rcx, rdi
    rcx = v5405;

    // 0x1422a2bc6: add rbx, rcx
    rbx = t47;

    // 0x1422a2bd7: mov r9, r12
    r9 = v4613;

    // 0x1422a2bda: xor r9, rdx
    r9 = v5429;

    // 0x1422a2be1: mov rcx, r9
    rcx = v5440;

    // 0x1422a2be8: mov rsi, r9
    rsi = v5440;

    // 0x1422a2bf2: add rbx, rdi
    rbx = v5397;

    // 0x1422a2c06: mov rdi, r12
    rdi = v4613;

    // 0x1422a2c09: xor rdi, rdx
    rdi = v5488;

    // 0x1422a2c10: mov rcx, rdi
    rcx = v5499;

    // 0x1422a2c17: mov r9, rdi
    r9 = v5499;

    // 0x1422a2c42: mov r9, r12
    r9 = v4613;

    // 0x1422a2c45: xor r9, rdx
    r9 = v5555;

    // 0x1422a2c4c: mov rcx, r9
    rcx = v5566;

    // 0x1422a2c53: mov r10, r9
    r10 = v5566;

    // 0x1422a2c7b: mov r14, qword ptr [rbp - 8]
    r14 = v2935;

    // 0x1422a2c8c: sub rdx, rbx
    rdx = v5644;

    // 0x1422a2cb6: mov r10, r12
    r10 = v4613;

    // 0x1422a2cb9: xor r10, r9
    r10 = v5688;

    // 0x1422a2cc0: mov rcx, r10
    rcx = v5699;

    // 0x1422a2cc7: mov r11, r10
    r11 = v5699;

    // 0x1422a2d0a: mov r15, rcx
    r15 = v5780;

    // 0x1422a2d1e: mov rdi, r12
    rdi = v4613;

    // 0x1422a2d21: xor rdi, rax
    rdi = v5800;

    // 0x1422a2d28: mov rcx, rdi
    rcx = v5811;

    // 0x1422a2d2f: mov r8, rdi
    r8 = v5811;

    // 0x1422a2d4a: mov rcx, r8
    rcx = v5851;

    // 0x1422a2d4d: sub rcx, rbx
    rcx = v5869;

    // 0x1422a2d50: sub rcx, rdx
    rcx = v5871;

    // 0x1422a2d6a: mov r11, qword ptr [rbp - 0x68]
    r11 = v3208;

    // 0x1422a2d6e: mov rsi, r11
    rsi = v5899;

    // 0x1422a2d71: xor rsi, r8
    rsi = t48;

    // 0x1422a2d74: imul rsi, r8
    rsi = t49;

    // 0x1422a2d78: mov rcx, rsi
    rcx = v5910;

    // 0x1422a2d7b: shr rcx, 0x3c
    rcx = t50;

    // 0x1422a2d7f: mov rdi, rsi
    rdi = v5910;

    // 0x1422a2d82: shr rdi, 0x20
    rdi = t51;

    // 0x1422a2d86: shr rdi, cl
    rdi = t52;

    // 0x1422a2d89: xor rdi, rsi
    rdi = t53;

    // 0x1422a2d96: mov r10, r11
    r10 = v5899;

    // 0x1422a2d99: xor r10, r9
    r10 = t54;

    // 0x1422a2d9c: imul r10, r9
    r10 = t55;

    // 0x1422a2da0: mov rcx, r10
    rcx = v5957;

    // 0x1422a2da3: shr rcx, 0x3c
    rcx = t56;

    // 0x1422a2da7: mov rsi, r10
    rsi = v5957;

    // 0x1422a2daa: shr rsi, 0x20
    rsi = t57;

    // 0x1422a2dae: shr rsi, cl
    rsi = t58;

    // 0x1422a2db1: imul rdi, r8
    rdi = t59;

    // 0x1422a2db5: xor rsi, r10
    rsi = t60;

    // 0x1422a2db8: imul rsi, r9
    rsi = t61;

    // 0x1422a2dbc: xor rdi, rsi
    rdi = t62;

    // 0x1422a2dc9: mov r9, r11
    r9 = v5899;

    // 0x1422a2dcc: mov r14, r11
    r14 = v5899;

    // 0x1422a2dcf: xor r9, r8
    r9 = t63;

    // 0x1422a2dd2: imul r9, r8
    r9 = t64;

    // 0x1422a2dd6: mov rcx, r9
    rcx = v6021;

    // 0x1422a2dd9: shr rcx, 0x3c
    rcx = t65;

    // 0x1422a2ddd: mov r10, r9
    r10 = v6021;

    // 0x1422a2de0: shr r10, 0x20
    r10 = t66;

    // 0x1422a2de4: shr r10, cl
    r10 = t67;

    // 0x1422a2df1: xor rcx, rdi
    rcx = t68;

    // 0x1422a2df4: xor r10, r9
    r10 = t69;

    // 0x1422a2df7: imul r10, r8
    r10 = t70;

    // 0x1422a2dfb: xor r10, rsi
    r10 = t71;

    // 0x1422a2e08: xor r9, r10
    r9 = t72;

    // 0x1422a2e12: mov r11, qword ptr [rbp - 0x20]
    r11 = v2843;

    // 0x1422a2e1d: add rdi, rbx
    rdi = v5469;

    // 0x1422a2e2a: sub r8, rdi
    r8 = v6111;

    // 0x1422a2e39: or r9, rcx
    r9 = t73;

    // 0x1422a2e3c: sete r9b
    r9 = t74;

    // 0x1422a2e40: and r9b, r11b
    r9 = t75;

    // 0x1422a2e4d: mov r11, r14
    r11 = v6012;

    // 0x1422a2e50: mov r15, r14
    r15 = v6012;

    // 0x1422a2e53: xor r11, r10
    r11 = t76;

    // 0x1422a2e56: imul r11, r10
    r11 = t77;

    // 0x1422a2e5a: mov rcx, r11
    rcx = v6167;

    // 0x1422a2e5d: shr rcx, 0x3c
    rcx = t78;

    // 0x1422a2e61: mov r14, r11
    r14 = v6167;

    // 0x1422a2e64: shr r14, 0x20
    r14 = t79;

    // 0x1422a2e68: shr r14, cl
    r14 = t80;

    // 0x1422a2e6b: xor r14, r11
    r14 = t81;

    // 0x1422a2e6e: imul r14, r10
    r14 = t82;

    // 0x1422a2e72: xor r14, rsi
    r14 = t83;

    // 0x1422a2e88: sete r10b
    r10 = t84;

    // 0x1422a2e93: mov r11, r10
    r11 = v6230;

    // 0x1422a2ea4: mov r10, r15
    r10 = v6158;

    // 0x1422a2ea7: xor r10, r9
    r10 = t85;

    // 0x1422a2eaa: imul r10, r9
    r10 = t86;

    // 0x1422a2eae: mov rcx, r10
    rcx = v6261;

    // 0x1422a2eb1: shr rcx, 0x3c
    rcx = t87;

    // 0x1422a2eb5: mov r14, r10
    r14 = v6261;

    // 0x1422a2eb8: shr r14, 0x20
    r14 = t88;

    // 0x1422a2ebc: shr r14, cl
    r14 = t89;

    // 0x1422a2ebf: xor r14, r10
    r14 = t90;

    // 0x1422a2ec2: imul r14, r9
    r14 = t91;

    // 0x1422a2ec6: xor r14, rsi
    r14 = t92;

    // 0x1422a2ed0: mov rcx, r14
    rcx = v6301;

    // 0x1422a2ed3: sub rcx, rbx
    rcx = v6319;

    // 0x1422a2ed6: sub rcx, rdx
    rcx = v6321;

    // 0x1422a2ed9: sub rcx, rax
    rcx = v6329;

    // 0x1422a2edc: sub rcx, r8
    rcx = v6337;

    // 0x1422a2ee9: add rax, rcx
    rax = t93;

    // 0x1422a2eec: add rdi, qword ptr [rbp - 0xb8]
    rdi = v3035;

    // 0x1422a2ef3: add rdi, r8
    rdi = v6363;

    // 0x1422a2f07: add rcx, rax
    rcx = v6381;

    // 0x1422a2f16: mov r13, r12
    r13 = v4613;

    // 0x1422a2f19: mov rcx, r12
    rcx = v4613;

    // 0x1422a2f1f: mov rdx, rcx
    rdx = v6418;

    // 0x1422a2f29: mov r15, qword ptr [rbp - 0x10]
    r15 = v3156;

    // 0x1422a2f2d: mov rcx, r15
    rcx = v6438;

    // 0x1422a2f30: and rcx, rax
    rcx = t94;

    // 0x1422a2f3a: shr r15, 0x1c
    r15 = t95;

    // 0x1422a2f3e: and r15, rax
    r15 = t96;

    // 0x1422a2f41: mov r14, rcx
    r14 = v6442;

    // 0x1422a2f4b: mov rax, rcx
    rax = v6442;

    // 0x1422a2f52: mov rcx, rax
    rcx = v6492;

    // 0x1422a2f5c: mov rax, r14
    rax = v6477;

    // 0x1422a2f6e: mov rbx, r15
    rbx = v6470;

    // 0x1422a2f75: mov rsi, rbx
    rsi = v6535;

    // 0x1422a2f7c: add rsi, rcx
    rsi = v6496;

    // 0x1422a2f7f: mov r11, rsi
    r11 = v6548;

    // 0x1422a2f82: add rsi, rax
    rsi = v6526;

    // 0x1422a2f85: mov r9, rsi
    r9 = v6558;

    // 0x1422a2f8b: mov rax, qword ptr [rbp - 0x78]
    rax = v3182;

    // 0x1422a2f8f: lea r10d, [rsi + rax]
    r10 = t97;

    // 0x1422a2f95: mov rdi, rax
    rdi = v6570;

    // 0x1422a2f9a: mov edx, r10d
    rdx = t97;

    // 0x1422a2f9d: sub r10d, esi
    r10 = t97;

    // 0x1422a2fad: shr rax, 0x1b
    rax = t98;

    // 0x1422a2fb1: mov r8, r9
    r8 = v6604;

    // 0x1422a2fcd: and edx, eax
    rdx = t99;

    // 0x1422a2fcf: and r10d, eax
    r10 = t100;

    // 0x1422a2fd2: mov rcx, rdi
    rcx = v6582;

    // 0x1422a2fd5: mov r11, rdi
    r11 = v6582;

    // 0x1422a2fd8: shr rcx, 0x1c
    rcx = t101;

    // 0x1422a2fdc: mov rdi, r9
    rdi = v6604;

    // 0x1422a2fe9: seta r14b
    r14 = t102;

    // 0x1422a2ff6: lea edx, [rdi + rcx]
    rdx = t103;

    // 0x1422a2ff9: add edx, r14d
    rdx = t104;

    // 0x1422a2ffc: mov r12d, edx
    r12 = t104;

    // 0x1422a2fff: sub edx, r8d
    rdx = t104;

    // 0x1422a3002: sub edx, esi
    rdx = t104;

    // 0x1422a3004: mov eax, edx
    rax = t104;

    // 0x1422a3006: shl rdx, 0x1c
    rdx = t105;

    // 0x1422a300a: or r10, rdx
    r10 = t106;

    // 0x1422a3019: and r12d, edx
    r12 = t107;

    // 0x1422a3020: and eax, edx
    rax = t108;

    // 0x1422a3025: mov rdx, r11
    rdx = v6679;

    // 0x1422a3028: shr rdx, 0x38
    rdx = t109;

    // 0x1422a302f: seta dil
    rdi = t110;

    // 0x1422a3033: add ecx, r14d
    rcx = t111;

    // 0x1422a303c: sete al
    rax = t112;

    // 0x1422a3043: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3156;

    // 0x1422a3047: shr rcx, 0x38
    rcx = t113;

    // 0x1422a3056: mov r13, qword ptr [rbp - 0x30]
    r13 = v3141;

    // 0x1422a3066: and r14b, al
    r14 = t114;

    // 0x1422a3069: or r14b, dil
    r14 = t115;

    // 0x1422a306c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6511;

    // 0x1422a307d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6634;

    // 0x1422a30a2: mov r12, qword ptr [rbp - 0x100]
    r12 = v4452;

    // 0x1422a30cc: mov rax, qword ptr [rbp - 0x78]
    rax = v3182;

    // 0x1422a30d0: shr rax, 0x37
    rax = t116;

    // 0x1422a30d7: mov eax, dword ptr [rbp - 0x7c]
    rax = t107;

    // 0x1422a30f0: seta al
    rax = t117;

    // 0x1422a30fd: mov rbx, qword ptr [rbp - 0x118]
    rbx = v4510;

    // 0x1422a3121: add dl, r11b
    rdx = v6822;

    // 0x1422a3124: add dl, r14b
    rdx = t118;

    // 0x1422a3127: sub dl, sil
    rdx = t118;

    // 0x1422a312a: movzx eax, dl
    rax = t119;

    // 0x1422a312d: shl rax, 0x38
    rax = t120;

    // 0x1422a313b: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v6770;

    // 0x1422a3142: and rbx, rcx
    rbx = t121;

    // 0x1422a3145: or rbx, rax
    rbx = t122;

    // 0x1422a3148: mov r8, qword ptr [rbp - 0x18]
    r8 = v5308;

    // 0x1422a314c: mov rdx, r8
    rdx = v7198;

    // 0x1422a314f: or rdx, qword ptr [rbp - 0x28]
    rdx = v5280;

    // 0x1422a3153: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3050;

    // 0x1422a3157: sub rcx, rbx
    rcx = t123;

    // 0x1422a315a: mov rax, rcx
    rax = v7211;

    // 0x1422a315d: mov rsi, rcx
    rsi = v7211;

    // 0x1422a3164: mov r10, rdx
    r10 = v7202;

    // 0x1422a3175: mov r9, qword ptr [rbp - 0x60]
    r9 = v4529;

    // 0x1422a317c: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3517;

    // 0x1422a3183: sub rcx, rbx
    rcx = t124;

    // 0x1422a3186: sub rcx, rax
    rcx = v7261;

    // 0x1422a3193: add rdx, rcx
    rdx = t125;

    // 0x1422a3196: mov rcx, rsi
    rcx = v7221;

    // 0x1422a3199: sub rcx, rax
    rcx = v7287;

    // 0x1422a319c: add rax, rbx
    rax = v7191;

    // 0x1422a319f: mov r14, qword ptr [rbp - 0x90]
    r14 = v5662;

    // 0x1422a31aa: add rax, rdx
    rax = v7297;

    // 0x1422a31ad: sub rcx, rdx
    rcx = v7289;

    // 0x1422a31b0: mov rdx, qword ptr [rbp - 8]
    rdx = v6121;

    // 0x1422a31b4: or rdx, qword ptr [rbp - 0x20]
    rdx = v6230;

    // 0x1422a31b8: mov r11, rdx
    r11 = v7329;

    // 0x1422a31bb: mov r15, rdx
    r15 = v7329;

    // 0x1422a31c2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5780;

    // 0x1422a31c9: or r11, rsi
    r11 = v7351;

    // 0x1422a31d0: mov r13, r11
    r13 = v7353;

    // 0x1422a31d7: add rcx, rax
    rcx = v7311;

    // 0x1422a31de: mov rcx, r9
    rcx = v7242;

    // 0x1422a31f5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3076;

    // 0x1422a31fc: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3063;

    // 0x1422a3203: sub rcx, rdi
    rcx = t126;

    // 0x1422a3206: mov r9, rcx
    r9 = v7423;

    // 0x1422a3211: mov r11, qword ptr [rbp - 0x58]
    r11 = v2903;

    // 0x1422a3215: or r11, r12
    r11 = v7442;

    // 0x1422a3218: or r11, r14
    r11 = v7444;

    // 0x1422a321b: or r11, r8
    r11 = v7451;

    // 0x1422a321e: mov rax, r8
    rax = v7198;

    // 0x1422a3221: or r11, r15
    r11 = v7458;

    // 0x1422a3224: or r11, rsi
    r11 = v7467;

    // 0x1422a3227: mov rcx, rsi
    rcx = v7351;

    // 0x1422a322a: imul r9, r11
    r9 = v7431;

    // 0x1422a322e: add r9, rdi
    r9 = t127;

    // 0x1422a3235: sub rdi, rdx
    rdi = t128;

    // 0x1422a3242: add rdi, r8
    rdi = t129;

    // 0x1422a3245: mov r15, r10
    r15 = v7227;

    // 0x1422a324c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3985;

    // 0x1422a3256: sub rsi, r15
    rsi = v7532;

    // 0x1422a326a: sub rdi, r15
    rdi = v7516;

    // 0x1422a326d: sub rdi, r9
    rdi = v7562;

    // 0x1422a327d: add r15, rsi
    r15 = v7580;

    // 0x1422a3280: add r15, r9
    r15 = v7588;

    // 0x1422a3287: add r15, rdi
    r15 = v7596;

    // 0x1422a328a: mov r13, qword ptr [rbp - 0x38]
    r13 = v3089;

    // 0x1422a328e: sub r13, rdx
    r13 = t130;

    // 0x1422a3291: add r13, r8
    r13 = t131;

    // 0x1422a3294: mov r9, r13
    r9 = v7626;

    // 0x1422a32a1: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3517;

    // 0x1422a32a9: sub rdx, rbx
    rdx = t132;

    // 0x1422a32b6: add r8, rdx
    r8 = t133;

    // 0x1422a32b9: mov rdx, r14
    rdx = v7305;

    // 0x1422a32bc: or rdx, rax
    rdx = v7465;

    // 0x1422a32bf: mov rax, qword ptr [rbp - 8]
    rax = v7329;

    // 0x1422a32c3: or rdx, rax
    rdx = v7671;

    // 0x1422a32c6: mov r10, rcx
    r10 = v7481;

    // 0x1422a32c9: or rdx, rcx
    rdx = v7481;

    // 0x1422a32cc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5280;

    // 0x1422a32d4: mov r13, qword ptr [rbp - 0x30]
    r13 = v3141;

    // 0x1422a32d8: sub r13, rbx
    r13 = t134;

    // 0x1422a32db: sub r13, r8
    r13 = v7697;

    // 0x1422a32e2: mov r14, r13
    r14 = v7713;

    // 0x1422a32e5: mov r13, rdx
    r13 = v7682;

    // 0x1422a32e8: or r13, rcx
    r13 = v7689;

    // 0x1422a32ef: add r9, rsi
    r9 = v7580;

    // 0x1422a3300: mov rcx, rdi
    rcx = v7638;

    // 0x1422a3314: imul rdi, r11
    rdi = v7761;

    // 0x1422a3344: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3128;

    // 0x1422a334b: sub rdi, rcx
    rdi = t135;

    // 0x1422a334e: sub rdi, r9
    rdi = t136;

    // 0x1422a335b: add r11, rdi
    r11 = t137;

    // 0x1422a335e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2813;

    // 0x1422a3362: or rdx, r12
    rdx = v7834;

    // 0x1422a3375: or rdx, r10
    rdx = v7836;

    // 0x1422a3378: or rdx, rax
    rdx = v7861;

    // 0x1422a337f: imul r11, rdx
    r11 = v7826;

    // 0x1422a3383: add rdi, r11
    rdi = t138;

    // 0x1422a3386: add r14, r8
    r14 = v7691;

    // 0x1422a3389: add r14, rbx
    r14 = v7191;

    // 0x1422a3390: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3076;

    // 0x1422a33bd: mov r11, rcx
    r11 = v7925;

    // 0x1422a33c4: mov r9, rcx
    r9 = v7925;

    // 0x1422a340d: mov r14, rcx
    r14 = v7925;

    // 0x1422a3436: mov r10, qword ptr [rbp - 0xf0]
    r10 = v6393;

    // 0x1422a343d: mov r12, qword ptr [rbp - 0x138]
    r12 = v2792;

    // 0x1422a3448: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7377;

    // 0x1422a3456: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7487;

    // 0x1422a345f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7732;

    // 0x1422a3478: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7906;

    // 0x1422a34c3: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3169;

    // 0x1422a34ca: sub rcx, rax
    rcx = t139;

    // 0x1422a34d1: add rcx, rax
    rcx = v8368;

    // 0x1422a34dc: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3985;

    // 0x1422a34e3: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3182;

    // 0x1422a34e7: sub rdx, rsi
    rdx = t140;

    // 0x1422a34f4: add rcx, rdx
    rcx = t141;

    // 0x1422a34f7: imul rcx, qword ptr [rbp - 0x50]
    rcx = v8422;

    // 0x1422a3509: add rdx, rcx
    rdx = t142;

    // 0x1422a351e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3115;

    // 0x1422a353e: add rcx, rax
    rcx = v8368;

    // 0x1422a3541: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3208;

    // 0x1422a3545: sub rdx, rcx
    rdx = t143;

    // 0x1422a3548: mov rax, rdx
    rax = v8503;

    // 0x1422a354b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5308;

    // 0x1422a3553: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3195;

    // 0x1422a355a: sub rsi, rcx
    rsi = t144;

    // 0x1422a355d: add rcx, rax
    rcx = v8493;

    // 0x1422a3560: sub rsi, rax
    rsi = v8521;

    // 0x1422a3563: sub rdx, rax
    rdx = v8503;

    // 0x1422a3566: mov r9, qword ptr [rbp - 0x90]
    r9 = v5662;

    // 0x1422a3571: add rcx, rsi
    rcx = v8529;

    // 0x1422a3574: sub rdx, rsi
    rdx = v8545;

    // 0x1422a357c: add rdx, rcx
    rdx = v8559;

    // 0x1422a3591: add rax, qword ptr [rbp - 0x128]
    rax = t145;

    // 0x1422a359c: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5851;

    // 0x1422a35a3: sub rdx, rax
    rdx = v8612;

    // 0x1422a35c1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5780;

    // 0x1422a35cc: sub rdx, rax
    rdx = v8634;

    // 0x1422a35cf: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3035;

    // 0x1422a35d6: sub rdx, rcx
    rdx = v8647;

    // 0x1422a35e9: add rax, rdi
    rax = v8655;

    // 0x1422a35ec: add rax, rcx
    rax = v8683;

    // 0x1422a35fc: mov r11, qword ptr [rbp - 8]
    r11 = v7329;

    // 0x1422a3604: add rcx, rsi
    rcx = v8701;

    // 0x1422a3619: add rax, qword ptr [rbp - 0xf8]
    rax = t146;

    // 0x1422a3635: add rcx, rax
    rcx = v8758;

    // 0x1422a3640: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5016;

    // 0x1422a3647: mov rax, rdi
    rax = v8785;

    // 0x1422a3662: add rcx, rdi
    rcx = v8795;

    // 0x1422a3678: sub rdi, rcx
    rdi = v8791;

    // 0x1422a367b: add rdx, rdi
    rdx = v8809;

    // 0x1422a3682: sub rdi, rdx
    rdi = v8815;

    // 0x1422a368f: add rsi, rdi
    rsi = v8843;

    // 0x1422a3696: sub rdi, rsi
    rdi = v8835;

    // 0x1422a3699: mov r9, rdi
    r9 = v8857;

    // 0x1422a36a6: add rdi, r9
    rdi = v8867;

    // 0x1422a36ad: add rax, r8
    rax = v8465;

    // 0x1422a36b0: add rax, rcx
    rax = v8881;

    // 0x1422a36b3: add rax, rdx
    rax = v8889;

    // 0x1422a36b6: add rax, rsi
    rax = v8897;

    // 0x1422a36b9: add rax, rdi
    rax = v8905;

    // 0x1422a36d3: pop rbp
    rbp = v2057;

    // 0x140390136: mov rsp, r12
    rsp = v8179;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8192;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7608;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8216;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8229;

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
    r9 = v7890;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8264;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8389;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8444;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8579;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14010e4f9: mov rsi, r8
    rsi = v8971;

    // 0x14010e4fc: mov rax, rcx
    rax = v8965;

    // 0x14010e4ff: movabs r8, 0xa54ed725191fd339
    r8 = 0xa54ed725191fd339;

    // 0x14010e509: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14010e513: mov r10, rdx
    r10 = v9021;

    // 0x14010e516: imul r10, r9
    r10 = 0xd6a72a8379064d15;

    // 0x14010e51a: mov rbx, r10
    rbx = v9109;

    // 0x14010e521: mov rcx, r10
    rcx = v9109;

    // 0x14010e538: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14010e55c: xor rdi, rax
    rdi = 0x2b5ee2bbc6d7a2df;

    // 0x14010e55f: imul rbx, r8
    rbx = 0xad42f50099d05bed;

    // 0x14010e56a: sub rax, rbx
    rax = 0xb7bddf26a8ac7afb;

    // 0x14010e56d: mov rcx, rdi
    rcx = v9184;

    // 0x14010e570: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t147;
    *(uint8_t*)0x7fff001fee4e = t148;
    *(uint8_t*)0x7fff001fee4d = t149;
    *(uint8_t*)0x7fff001fee4c = t150;
    *(uint8_t*)0x7fff001fee4b = t151;
    *(uint8_t*)0x7fff001fee4a = t152;
    *(uint8_t*)0x7fff001fee49 = t153;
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
    *(uint8_t*)0x7fff001fee77 = t154;
    *(uint8_t*)0x7fff001fee76 = t155;
    *(uint8_t*)0x7fff001fee75 = t156;
    *(uint8_t*)0x7fff001fee74 = t157;
    *(uint8_t*)0x7fff001fee73 = t158;
    *(uint8_t*)0x7fff001fee72 = t159;
    *(uint8_t*)0x7fff001fee71 = t160;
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
    *(uint8_t*)0x7fff001fee97 = t161;
    *(uint8_t*)0x7fff001fee96 = t162;
    *(uint8_t*)0x7fff001fee95 = t163;
    *(uint8_t*)0x7fff001fee94 = t164;
    *(uint8_t*)0x7fff001fee93 = t165;
    *(uint8_t*)0x7fff001fee92 = t166;
    *(uint8_t*)0x7fff001fee91 = t167;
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
    *(uint8_t*)0x7fff001feecf = t168;
    *(uint8_t*)0x7fff001feece = t169;
    *(uint8_t*)0x7fff001feecd = t170;
    *(uint8_t*)0x7fff001feecc = t171;
    *(uint8_t*)0x7fff001feecb = t172;
    *(uint8_t*)0x7fff001feeca = t173;
    *(uint8_t*)0x7fff001feec9 = t174;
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
    *(uint8_t*)0x7fff001fee27 = t175;
    *(uint8_t*)0x7fff001fee26 = t176;
    *(uint8_t*)0x7fff001fee25 = t177;
    *(uint8_t*)0x7fff001fee24 = t178;
    *(uint8_t*)0x7fff001fee23 = t179;
    *(uint8_t*)0x7fff001fee22 = t180;
    *(uint8_t*)0x7fff001fee21 = t181;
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
    *(uint8_t*)0x7fff001fef2f = t182;
    *(uint8_t*)0x7fff001fef2e = t183;
    *(uint8_t*)0x7fff001fef2d = t184;
    *(uint8_t*)0x7fff001fef2c = t185;
    *(uint8_t*)0x7fff001fef2b = t186;
    *(uint8_t*)0x7fff001fef2a = t187;
    *(uint8_t*)0x7fff001fef29 = t188;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t189;
    *(uint8_t*)0x7fff001fef3e = t190;
    *(uint8_t*)0x7fff001fef3d = t191;
    *(uint8_t*)0x7fff001fef3c = t192;
    *(uint8_t*)0x7fff001fef3b = t193;
    *(uint8_t*)0x7fff001fef3a = t194;
    *(uint8_t*)0x7fff001fef39 = t195;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t196;
    *(uint8_t*)0x7fff001fef46 = t197;
    *(uint8_t*)0x7fff001fef45 = t198;
    *(uint8_t*)0x7fff001fef44 = t199;
    *(uint8_t*)0x7fff001fef43 = t200;
    *(uint8_t*)0x7fff001fef42 = t201;
    *(uint8_t*)0x7fff001fef41 = t202;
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
    *(uint8_t*)0x7fff001fef67 = t203;
    *(uint8_t*)0x7fff001fef66 = t204;
    *(uint8_t*)0x7fff001fef65 = t205;
    *(uint8_t*)0x7fff001fef64 = t206;
    *(uint8_t*)0x7fff001fef63 = t207;
    *(uint8_t*)0x7fff001fef62 = t208;
    *(uint8_t*)0x7fff001fef61 = t209;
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
    *(uint8_t*)0x7fff001fef97 = t210;
    *(uint8_t*)0x7fff001fef96 = t211;
    *(uint8_t*)0x7fff001fef95 = t212;
    *(uint8_t*)0x7fff001fef94 = t213;
    *(uint8_t*)0x7fff001fef93 = t214;
    *(uint8_t*)0x7fff001fef92 = t215;
    *(uint8_t*)0x7fff001fef91 = t216;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t217;
    *(uint8_t*)0x7fff001fef9e = t218;
    *(uint8_t*)0x7fff001fef9d = t219;
    *(uint8_t*)0x7fff001fef9c = t220;
    *(uint8_t*)0x7fff001fef9b = t221;
    *(uint8_t*)0x7fff001fef9a = t222;
    *(uint8_t*)0x7fff001fef99 = t223;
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
    *(uint8_t*)0x7fff001fefb7 = t224;
    *(uint8_t*)0x7fff001fefb6 = t225;
    *(uint8_t*)0x7fff001fefb5 = t226;
    *(uint8_t*)0x7fff001fefb4 = t227;
    *(uint8_t*)0x7fff001fefb3 = t228;
    *(uint8_t*)0x7fff001fefb2 = t229;
    *(uint8_t*)0x7fff001fefb1 = t230;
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

    // 0x14044bf56: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a2e5a4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a2e5b5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422a22bd: push rbp
    *(uint8_t*)0x7fff001fee37 = t203;
    *(uint8_t*)0x7fff001fee36 = t204;
    *(uint8_t*)0x7fff001fee35 = t205;
    *(uint8_t*)0x7fff001fee34 = t206;
    *(uint8_t*)0x7fff001fee33 = t207;
    *(uint8_t*)0x7fff001fee32 = t208;
    *(uint8_t*)0x7fff001fee31 = t209;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422a22df: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd2fc84b1220174e7;

    // 0x1422a22e5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2813;

    // 0x1422a22f5: cmp r15, rax
    *(bytes<0>*)<sym> = 0x85d3dbf72743708e;

    // 0x1422a22fb: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2843;

    // 0x1422a230b: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdfb57e7ed852ab38;

    // 0x1422a2311: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2873;

    // 0x1422a2321: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdfb57e7ed852ab37;

    // 0x1422a232a: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2903;

    // 0x1422a233a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd2fc84b1220174e8;

    // 0x1422a2343: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2935;

    // 0x1422a238f: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x1422a2399: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xb5;
    *(uint8_t*)0x7fff001fed7e = 0x50;
    *(uint8_t*)0x7fff001fed7d = 0x44;
    *(uint8_t*)0x7fff001fed7c = 0xb3;
    *(uint8_t*)0x7fff001fed7b = 0x68;
    *(uint8_t*)0x7fff001fed7a = 0xfa;
    *(uint8_t*)0x7fff001fed79 = 0x95;
    *(uint64_t*)0x7fff001fed78 = v3035;

    // 0x1422a23ac: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t231;
    *(uint8_t*)0x7fff001fedee = t232;
    *(uint8_t*)0x7fff001feded = t233;
    *(uint8_t*)0x7fff001fedec = t234;
    *(uint8_t*)0x7fff001fedeb = t235;
    *(uint8_t*)0x7fff001fedea = t236;
    *(uint8_t*)0x7fff001fede9 = t237;
    *(uint64_t*)0x7fff001fede8 = v3050;

    // 0x1422a23b4: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t238;
    *(uint8_t*)0x7fff001fecf6 = t239;
    *(uint8_t*)0x7fff001fecf5 = t240;
    *(uint8_t*)0x7fff001fecf4 = t241;
    *(uint8_t*)0x7fff001fecf3 = t242;
    *(uint8_t*)0x7fff001fecf2 = t243;
    *(uint8_t*)0x7fff001fecf1 = t244;
    *(uint64_t*)0x7fff001fecf0 = v3063;

    // 0x1422a23bf: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3076;

    // 0x1422a23ca: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t245;
    *(uint8_t*)0x7fff001fedfe = t246;
    *(uint8_t*)0x7fff001fedfd = t247;
    *(uint8_t*)0x7fff001fedfc = t248;
    *(uint8_t*)0x7fff001fedfb = t249;
    *(uint8_t*)0x7fff001fedfa = t250;
    *(uint8_t*)0x7fff001fedf9 = t251;
    *(uint64_t*)0x7fff001fedf8 = v3089;

    // 0x1422a23d5: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t252;
    *(uint8_t*)0x7fff001fee0e = t253;
    *(uint8_t*)0x7fff001fee0d = t254;
    *(uint8_t*)0x7fff001fee0c = t255;
    *(uint8_t*)0x7fff001fee0b = t256;
    *(uint8_t*)0x7fff001fee0a = t257;
    *(uint8_t*)0x7fff001fee09 = t258;
    *(uint64_t*)0x7fff001fee08 = v3102;

    // 0x1422a23e0: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3115;

    // 0x1422a23ee: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t259;
    *(uint8_t*)0x7fff001fed9e = t260;
    *(uint8_t*)0x7fff001fed9d = t261;
    *(uint8_t*)0x7fff001fed9c = t262;
    *(uint8_t*)0x7fff001fed9b = t263;
    *(uint8_t*)0x7fff001fed9a = t264;
    *(uint8_t*)0x7fff001fed99 = t265;
    *(uint64_t*)0x7fff001fed98 = v3128;

    // 0x1422a23fc: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3141;

    // 0x1422a240e: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
    *(uint64_t*)0x7fff001fee20 = v3156;

    // 0x1422a2419: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t273;
    *(uint8_t*)0x7fff001fecee = t274;
    *(uint8_t*)0x7fff001feced = t275;
    *(uint8_t*)0x7fff001fecec = t276;
    *(uint8_t*)0x7fff001feceb = t277;
    *(uint8_t*)0x7fff001fecea = t278;
    *(uint8_t*)0x7fff001fece9 = t279;
    *(uint64_t*)0x7fff001fece8 = v3169;

    // 0x1422a2427: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t280;
    *(uint8_t*)0x7fff001fedbe = t281;
    *(uint8_t*)0x7fff001fedbd = t282;
    *(uint8_t*)0x7fff001fedbc = t283;
    *(uint8_t*)0x7fff001fedbb = t284;
    *(uint8_t*)0x7fff001fedba = t285;
    *(uint8_t*)0x7fff001fedb9 = t286;
    *(uint64_t*)0x7fff001fedb8 = v3182;

    // 0x1422a2432: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t287;
    *(uint8_t*)0x7fff001fece6 = t288;
    *(uint8_t*)0x7fff001fece5 = t289;
    *(uint8_t*)0x7fff001fece4 = t290;
    *(uint8_t*)0x7fff001fece3 = t291;
    *(uint8_t*)0x7fff001fece2 = t292;
    *(uint8_t*)0x7fff001fece1 = t293;
    *(uint64_t*)0x7fff001fece0 = v3195;

    // 0x1422a2440: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t294;
    *(uint8_t*)0x7fff001fedce = t295;
    *(uint8_t*)0x7fff001fedcd = t296;
    *(uint8_t*)0x7fff001fedcc = t297;
    *(uint8_t*)0x7fff001fedcb = t298;
    *(uint8_t*)0x7fff001fedca = t299;
    *(uint8_t*)0x7fff001fedc9 = t300;
    *(uint64_t*)0x7fff001fedc8 = v3208;

    // 0x1422a244e: mov qword ptr [r11 + rdi], rbx
    *(uint8_t*)0x7fff001fecd7 = t266;
    *(uint8_t*)0x7fff001fecd6 = t267;
    *(uint8_t*)0x7fff001fecd5 = t268;
    *(uint8_t*)0x7fff001fecd4 = t269;
    *(uint8_t*)0x7fff001fecd3 = t270;
    *(uint8_t*)0x7fff001fecd2 = t271;
    *(uint8_t*)0x7fff001fecd1 = t272;
    *(uint64_t*)0x7fff001fecd0 = v3156;

    // 0x1422a2486: mov qword ptr [r11 + rdi], rax
    *(uint8_t*)0x7fff001fecd7 = t245;
    *(uint8_t*)0x7fff001fecd6 = t246;
    *(uint8_t*)0x7fff001fecd5 = t247;
    *(uint8_t*)0x7fff001fecd4 = t248;
    *(uint8_t*)0x7fff001fecd3 = t249;
    *(uint8_t*)0x7fff001fecd2 = t250;
    *(uint8_t*)0x7fff001fecd1 = t251;
    *(uint64_t*)0x7fff001fecd0 = v3089;

    // 0x1422a24be: mov qword ptr [r11 + rdi], r10
    *(uint8_t*)0x7fff001fecd7 = t301;
    *(uint8_t*)0x7fff001fecd6 = t302;
    *(uint8_t*)0x7fff001fecd5 = t303;
    *(uint8_t*)0x7fff001fecd4 = t304;
    *(uint8_t*)0x7fff001fecd3 = t305;
    *(uint8_t*)0x7fff001fecd2 = t306;
    *(uint8_t*)0x7fff001fecd1 = t307;
    *(uint64_t*)0x7fff001fecd0 = v3154;

    // 0x1422a24f6: mov qword ptr [r10 + rdi], rsi
    *(uint64_t*)0x7fff001fecd0 = v3076;

    // 0x1422a2532: mov qword ptr [r10 + rdi], rax
    *(uint8_t*)0x7fff001fecd7 = t308;
    *(uint8_t*)0x7fff001fecd6 = t309;
    *(uint8_t*)0x7fff001fecd5 = t310;
    *(uint8_t*)0x7fff001fecd4 = t311;
    *(uint8_t*)0x7fff001fecd3 = t312;
    *(uint8_t*)0x7fff001fecd2 = t313;
    *(uint8_t*)0x7fff001fecd1 = t314;
    *(uint64_t*)0x7fff001fecd0 = v3471;

    // 0x1422a256d: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecd7 = t287;
    *(uint8_t*)0x7fff001fecd6 = t288;
    *(uint8_t*)0x7fff001fecd5 = t289;
    *(uint8_t*)0x7fff001fecd4 = t290;
    *(uint8_t*)0x7fff001fecd3 = t291;
    *(uint8_t*)0x7fff001fecd2 = t292;
    *(uint8_t*)0x7fff001fecd1 = t293;
    *(uint64_t*)0x7fff001fecd0 = v3195;

    // 0x1422a25a5: mov qword ptr [rdi + rsi], r14
    *(uint8_t*)0x7fff001fecd7 = t273;
    *(uint8_t*)0x7fff001fecd6 = t274;
    *(uint8_t*)0x7fff001fecd5 = t275;
    *(uint8_t*)0x7fff001fecd4 = t276;
    *(uint8_t*)0x7fff001fecd3 = t277;
    *(uint8_t*)0x7fff001fecd2 = t278;
    *(uint8_t*)0x7fff001fecd1 = t279;
    *(uint64_t*)0x7fff001fecd0 = v3169;

    // 0x1422a25dd: mov qword ptr [rdi + rsi], r13
    *(uint8_t*)0x7fff001fecd7 = t280;
    *(uint8_t*)0x7fff001fecd6 = t281;
    *(uint8_t*)0x7fff001fecd5 = t282;
    *(uint8_t*)0x7fff001fecd4 = t283;
    *(uint8_t*)0x7fff001fecd3 = t284;
    *(uint8_t*)0x7fff001fecd2 = t285;
    *(uint8_t*)0x7fff001fecd1 = t286;
    *(uint64_t*)0x7fff001fecd0 = v3182;

    // 0x1422a2651: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecd7 = t315;
    *(uint8_t*)0x7fff001fecd6 = t316;
    *(uint8_t*)0x7fff001fecd5 = t317;
    *(uint8_t*)0x7fff001fecd4 = t318;
    *(uint8_t*)0x7fff001fecd3 = t319;
    *(uint8_t*)0x7fff001fecd2 = t320;
    *(uint8_t*)0x7fff001fecd1 = t321;
    *(uint64_t*)0x7fff001fecd0 = v3793;

    // 0x1422a268d: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fecd7 = t322;
    *(uint8_t*)0x7fff001fecd6 = t323;
    *(uint8_t*)0x7fff001fecd5 = t324;
    *(uint8_t*)0x7fff001fecd4 = t325;
    *(uint8_t*)0x7fff001fecd3 = t326;
    *(uint8_t*)0x7fff001fecd2 = t327;
    *(uint8_t*)0x7fff001fecd1 = t328;
    *(uint64_t*)0x7fff001fecd0 = v3857;

    // 0x1422a270a: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x75;
    *(uint8_t*)0x7fff001fed86 = 0xb;
    *(uint8_t*)0x7fff001fed85 = 0xfe;
    *(uint8_t*)0x7fff001fed84 = 0xf7;
    *(uint8_t*)0x7fff001fed83 = 0x37;
    *(uint8_t*)0x7fff001fed82 = 0xb1;
    *(uint8_t*)0x7fff001fed81 = 0xa7;
    *(uint64_t*)0x7fff001fed80 = v3985;

    // 0x1422a274b: mov qword ptr [rdi + r10], r11
    *(uint64_t*)0x7fff001fecd0 = v4035;

    // 0x1422a277b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3517;

    // 0x1422a2899: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x3e;
    *(uint8_t*)0x7fff001fed36 = 0x30;
    *(uint8_t*)0x7fff001fed35 = 0xb6;
    *(uint8_t*)0x7fff001fed34 = 0x28;
    *(uint8_t*)0x7fff001fed33 = 0x95;
    *(uint8_t*)0x7fff001fed32 = 0x9a;
    *(uint8_t*)0x7fff001fed31 = 0x68;
    *(uint64_t*)0x7fff001fed30 = v4452;

    // 0x1422a28c7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x58;
    *(uint8_t*)0x7fff001fed1e = 0x68;
    *(uint8_t*)0x7fff001fed1d = 0xb0;
    *(uint8_t*)0x7fff001fed1c = 0xa7;
    *(uint8_t*)0x7fff001fed1b = 0xe5;
    *(uint8_t*)0x7fff001fed1a = 0x62;
    *(uint8_t*)0x7fff001fed19 = 0xb;
    *(uint64_t*)0x7fff001fed18 = v4510;

    // 0x1422a28de: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0xd6b82028;

    // 0x1422a28fd: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x21;
    *(uint8_t*)0x7fff001fed26 = 0xa8;
    *(uint8_t*)0x7fff001fed25 = 0x5;
    *(uint8_t*)0x7fff001fed24 = 0xf0;
    *(uint8_t*)0x7fff001fed23 = 0xb9;
    *(uint8_t*)0x7fff001fed22 = 0x47;
    *(uint8_t*)0x7fff001fed21 = 0xdf;
    *(uint64_t*)0x7fff001fed20 = v4573;

    // 0x1422a2908: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4592;

    // 0x1422a2a37: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4966f2a89f1c78fb;

    // 0x1422a2a76: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0xe4;
    *(uint64_t*)0x7fff001ff008 = v4352;

    // 0x1422a2a7c: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5016;

    // 0x1422a2b61: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5280;

    // 0x1422a2b79: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5308;

    // 0x1422a2bac: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t329;
    *(uint8_t*)0x7fff001fed0e = t330;
    *(uint8_t*)0x7fff001fed0d = t331;
    *(uint8_t*)0x7fff001fed0c = t332;
    *(uint8_t*)0x7fff001fed0b = t333;
    *(uint8_t*)0x7fff001fed0a = t334;
    *(uint8_t*)0x7fff001fed09 = t335;
    *(uint64_t*)0x7fff001fed08 = v5379;

    // 0x1422a2c77: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x60;
    *(uint8_t*)0x7fff001fedd6 = 0x43;
    *(uint8_t*)0x7fff001fedd5 = 0x84;
    *(uint8_t*)0x7fff001fedd4 = 0x18;
    *(uint8_t*)0x7fff001fedd3 = 0x41;
    *(uint8_t*)0x7fff001fedd2 = 0xe;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v4529;

    // 0x1422a2c9a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5662;

    // 0x1422a2cf9: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd13061858acdfc95;

    // 0x1422a2d0d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5780;

    // 0x1422a2d43: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x4d;
    *(uint8_t*)0x7fff001fed16 = 0x2a;
    *(uint8_t*)0x7fff001fed15 = 0x89;
    *(uint8_t*)0x7fff001fed14 = 0xe9;
    *(uint8_t*)0x7fff001fed13 = 0xa3;
    *(uint8_t*)0x7fff001fed12 = 0x26;
    *(uint8_t*)0x7fff001fed11 = 0xc8;
    *(uint64_t*)0x7fff001fed10 = v5851;

    // 0x1422a2e31: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v6121;

    // 0x1422a2e7f: cmp r14, rcx
    *(bytes<0>*)<sym> = t336;

    // 0x1422a2e96: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6230;

    // 0x1422a2ec9: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t337;
    *(uint8_t*)0x7fff001fed3e = t338;
    *(uint8_t*)0x7fff001fed3d = t339;
    *(uint8_t*)0x7fff001fed3c = t340;
    *(uint8_t*)0x7fff001fed3b = t341;
    *(uint8_t*)0x7fff001fed3a = t342;
    *(uint8_t*)0x7fff001fed39 = t343;
    *(uint64_t*)0x7fff001fed38 = v6301;

    // 0x1422a2f0a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xf7;
    *(uint8_t*)0x7fff001fed46 = 0x94;
    *(uint8_t*)0x7fff001fed45 = 0x81;
    *(uint8_t*)0x7fff001fed44 = 0x44;
    *(uint8_t*)0x7fff001fed43 = 0x3b;
    *(uint8_t*)0x7fff001fed42 = 0xc9;
    *(uint8_t*)0x7fff001fed41 = 0x78;
    *(uint64_t*)0x7fff001fed40 = v6393;

    // 0x1422a2f22: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6418;

    // 0x1422a2f44: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t344;
    *(uint8_t*)0x7fff001fed4e = t345;
    *(uint8_t*)0x7fff001fed4d = t346;
    *(uint8_t*)0x7fff001fed4c = t347;
    *(uint8_t*)0x7fff001fed4b = t348;
    *(uint8_t*)0x7fff001fed4a = t349;
    *(uint8_t*)0x7fff001fed49 = t350;
    *(uint64_t*)0x7fff001fed48 = v6442;

    // 0x1422a2f55: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6492;

    // 0x1422a2f63: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6511;

    // 0x1422a2f8f: lea r10d, [rsi + rax]
    *(bytes<0>*)<sym> = t351;

    // 0x1422a2fbe: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6634;

    // 0x1422a2fcd: and edx, eax
    *(bytes<0>*)<sym> = t352;

    // 0x1422a2fcf: and r10d, eax
    *(bytes<0>*)<sym> = t352;

    // 0x1422a2fe6: cmp r12d, edx
    *(bytes<0>*)<sym> = t353;

    // 0x1422a2fef: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a2ff6: lea edx, [rdi + rcx]
    *(bytes<0>*)<sym> = t354;

    // 0x1422a2ff9: add edx, r14d
    *(bytes<0>*)<sym> = t355;

    // 0x1422a300d: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t356;
    *(uint8_t*)0x7fff001fed5e = t357;
    *(uint8_t*)0x7fff001fed5d = t358;
    *(uint8_t*)0x7fff001fed5c = t359;
    *(uint8_t*)0x7fff001fed5b = t360;
    *(uint8_t*)0x7fff001fed5a = t361;
    *(uint8_t*)0x7fff001fed59 = t362;
    *(uint64_t*)0x7fff001fed58 = v6770;

    // 0x1422a3019: and r12d, edx
    *(bytes<0>*)<sym> = t363;

    // 0x1422a301c: mov dword ptr [rbp - 0x7c], r12d
    *(uint8_t*)0x7fff001fedb7 = t364;
    *(uint8_t*)0x7fff001fedb6 = t365;
    *(uint8_t*)0x7fff001fedb5 = t366;
    *(uint8_t*)0x7fff001fedb4 = t367;
    *(uint32_t*)0x7fff001fedb4 = v6790;

    // 0x1422a3020: and eax, edx
    *(bytes<0>*)<sym> = t363;

    // 0x1422a3022: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = t368;
    *(uint8_t*)0x7fff001fedb2 = t369;
    *(uint8_t*)0x7fff001fedb1 = t370;
    *(uint8_t*)0x7fff001fedb0 = t371;
    *(uint32_t*)0x7fff001fedb0 = v6805;

    // 0x1422a302c: cmp edi, r12d
    *(bytes<0>*)<sym> = t372;

    // 0x1422a3033: add ecx, r14d
    *(bytes<0>*)<sym> = t373;

    // 0x1422a3036: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t374;

    // 0x1422a3052: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6870;

    // 0x1422a3084: cmp qword ptr [rbp - 0xe0], rdi
    *(bytes<0>*)<sym> = v6492;

    // 0x1422a3091: cmp rdi, r9
    *(bytes<0>*)<sym> = v6935;

    // 0x1422a30ad: mov dword ptr [rdi + r12], r10d
    *(uint32_t*)0x7fff001fecd0 = 0xd6b82028;

    // 0x1422a30da: cmp dword ptr [rbp - 0x80], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a3104: movups xmmword ptr [rdi + rbx], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x21;
    *(uint8_t*)0x7fff001fecd6 = 0xa8;
    *(uint8_t*)0x7fff001fecd5 = 0x5;
    *(uint8_t*)0x7fff001fecd4 = 0xf0;
    *(uint8_t*)0x7fff001fecd3 = 0xb9;
    *(uint8_t*)0x7fff001fecd2 = 0x47;
    *(uint8_t*)0x7fff001fecd1 = 0xdf;
    *(uint128_t*)0x7fff001fecd0 = 0x21a805f0b947dfe8;

    // 0x1422a310e: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a312a: movzx eax, dl
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x1422a3167: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7202;

    // 0x1422a31be: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7329;

    // 0x1422a31d3: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7353;

    // 0x1422a31da: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t377;
    *(uint8_t*)0x7fff001fedee = t378;
    *(uint8_t*)0x7fff001feded = t379;
    *(uint8_t*)0x7fff001fedec = t380;
    *(uint8_t*)0x7fff001fedeb = t381;
    *(uint8_t*)0x7fff001fedea = t382;
    *(uint8_t*)0x7fff001fede9 = t383;
    *(uint64_t*)0x7fff001fede8 = v7377;

    // 0x1422a3231: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t384;
    *(uint8_t*)0x7fff001fedde = t385;
    *(uint8_t*)0x7fff001feddd = t386;
    *(uint8_t*)0x7fff001feddc = t387;
    *(uint8_t*)0x7fff001feddb = t388;
    *(uint8_t*)0x7fff001fedda = t389;
    *(uint8_t*)0x7fff001fedd9 = t390;
    *(uint64_t*)0x7fff001fedd8 = v7487;

    // 0x1422a32f2: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v7732;

    // 0x1422a337b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7868;

    // 0x1422a338c: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t391;
    *(uint8_t*)0x7fff001fee06 = t392;
    *(uint8_t*)0x7fff001fee05 = t393;
    *(uint8_t*)0x7fff001fee04 = t394;
    *(uint8_t*)0x7fff001fee03 = t395;
    *(uint8_t*)0x7fff001fee02 = t396;
    *(uint8_t*)0x7fff001fee01 = t397;
    *(uint64_t*)0x7fff001fee00 = v7906;

    // 0x1422a33d5: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x400;

    // 0x1422a33df: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x1422a341b: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x60000;

    // 0x1422a3429: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x60000;

    // 0x1422a3433: cmp edx, r12d
    *(bytes<0>*)<sym> = 0xfff80000;

    // 0x1422a3444: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0xf7;
    *(uint8_t*)0x7fff001fee46 = 0x94;
    *(uint8_t*)0x7fff001fee45 = 0x81;
    *(uint8_t*)0x7fff001fee44 = 0x44;
    *(uint8_t*)0x7fff001fee43 = 0x3b;
    *(uint8_t*)0x7fff001fee42 = 0xc9;
    *(uint8_t*)0x7fff001fee41 = 0x78;
    *(uint64_t*)0x7fff001fee40 = v8177;

    // 0x1422a344c: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
    *(uint64_t*)0x7fff001fee48 = v8192;

    // 0x1422a3451: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v7608;

    // 0x1422a345a: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t405;
    *(uint8_t*)0x7fff001fee8e = t406;
    *(uint8_t*)0x7fff001fee8d = t407;
    *(uint8_t*)0x7fff001fee8c = t408;
    *(uint8_t*)0x7fff001fee8b = t409;
    *(uint8_t*)0x7fff001fee8a = t410;
    *(uint8_t*)0x7fff001fee89 = t411;
    *(uint64_t*)0x7fff001fee88 = v8216;

    // 0x1422a3463: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v8229;

    // 0x1422a3468: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7789;

    // 0x1422a3470: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t412;
    *(uint8_t*)0x7fff001fef2e = t413;
    *(uint8_t*)0x7fff001fef2d = t414;
    *(uint8_t*)0x7fff001fef2c = t415;
    *(uint8_t*)0x7fff001fef2b = t416;
    *(uint8_t*)0x7fff001fef2a = t417;
    *(uint8_t*)0x7fff001fef29 = t418;
    *(uint64_t*)0x7fff001fef28 = v7890;

    // 0x1422a347c: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t419;
    *(uint8_t*)0x7fff001fef36 = t420;
    *(uint8_t*)0x7fff001fef35 = t421;
    *(uint8_t*)0x7fff001fef34 = t422;
    *(uint8_t*)0x7fff001fef33 = t423;
    *(uint8_t*)0x7fff001fef32 = t424;
    *(uint8_t*)0x7fff001fef31 = t425;
    *(uint64_t*)0x7fff001fef30 = v8264;

    // 0x1422a348d: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0xff80000;

    // 0x1422a34d4: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x93;
    *(uint8_t*)0x7fff001fef66 = 0xb0;
    *(uint8_t*)0x7fff001fef65 = 0xa6;
    *(uint8_t*)0x7fff001fef64 = 0x1b;
    *(uint8_t*)0x7fff001fef63 = 0x68;
    *(uint8_t*)0x7fff001fef62 = 0xed;
    *(uint8_t*)0x7fff001fef61 = 0xc1;
    *(uint64_t*)0x7fff001fef60 = v8389;

    // 0x1422a350c: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t426;
    *(uint8_t*)0x7fff001fef96 = t427;
    *(uint8_t*)0x7fff001fef95 = t428;
    *(uint8_t*)0x7fff001fef94 = t429;
    *(uint8_t*)0x7fff001fef93 = t430;
    *(uint8_t*)0x7fff001fef92 = t431;
    *(uint8_t*)0x7fff001fef91 = t432;
    *(uint64_t*)0x7fff001fef90 = v8444;

    // 0x1422a357f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x93;
    *(uint8_t*)0x7fff001fefb6 = 0xb0;
    *(uint8_t*)0x7fff001fefb5 = 0xa6;
    *(uint8_t*)0x7fff001fefb4 = 0x1b;
    *(uint8_t*)0x7fff001fefb3 = 0x68;
    *(uint8_t*)0x7fff001fefb2 = 0xed;
    *(uint8_t*)0x7fff001fefb1 = 0xc1;
    *(uint64_t*)0x7fff001fefb0 = v8579;

    // 0x1422a3607: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8715;

    // 0x1422a3638: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8766;

    // 0x140390139: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x1;
    *(uint64_t*)0x7fff001fee38 = 0x14039013e;

    // 0x140390146: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x1;
    *(uint64_t*)0x7fff001feff8 = 0x14039014a;

    // 0x14010e4f0: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v8977;

    // 0x14010e4f2: push rsi
    *(uint8_t*)0x7fff001fefef = t433;
    *(uint8_t*)0x7fff001fefee = t434;
    *(uint8_t*)0x7fff001fefed = t435;
    *(uint8_t*)0x7fff001fefec = t436;
    *(uint8_t*)0x7fff001fefeb = t437;
    *(uint8_t*)0x7fff001fefea = t438;
    *(uint8_t*)0x7fff001fefe9 = t439;
    *(uint64_t*)0x7fff001fefe8 = v8985;

    // 0x14010e4f3: push rdi
    *(uint8_t*)0x7fff001fefe7 = t440;
    *(uint8_t*)0x7fff001fefe6 = t441;
    *(uint8_t*)0x7fff001fefe5 = t442;
    *(uint8_t*)0x7fff001fefe4 = t443;
    *(uint8_t*)0x7fff001fefe3 = t444;
    *(uint8_t*)0x7fff001fefe2 = t445;
    *(uint8_t*)0x7fff001fefe1 = t446;
    *(uint64_t*)0x7fff001fefe0 = v9017;

    // 0x14010e4f4: push rbx
    *(uint8_t*)0x7fff001fefdf = t447;
    *(uint8_t*)0x7fff001fefde = t448;
    *(uint8_t*)0x7fff001fefdd = t449;
    *(uint8_t*)0x7fff001fefdc = t450;
    *(uint8_t*)0x7fff001fefdb = t451;
    *(uint8_t*)0x7fff001fefda = t452;
    *(uint8_t*)0x7fff001fefd9 = t453;
    *(uint64_t*)0x7fff001fefd8 = v9015;

    // 0x14010e535: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff04f = t454;
    *(uint8_t*)0x7fff001ff04e = t455;
    *(uint8_t*)0x7fff001ff04d = t456;
    *(uint8_t*)0x7fff001ff04c = t457;
    *(uint8_t*)0x7fff001ff04b = t458;
    *(uint8_t*)0x7fff001ff04a = t459;
    *(uint8_t*)0x7fff001ff049 = t460;
    *(uint64_t*)0x7fff001ff048 = v9101;

    // 0x14010e570: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x10;
    *(uint8_t*)0x7fff001fefa9 = 0xe5;
    *(uint64_t*)0x7fff001fefa8 = 0x14010e572;

    // 0xb7bddf26a8ac901d: add byte ptr [rax], al
    *(uint8_t*)0xb7bddf26a8ac7afb = 0x26;
```
