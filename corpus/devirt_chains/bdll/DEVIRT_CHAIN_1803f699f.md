# Devirtualized pseudocode — chain bdll_1803f699f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f699f` |
| seed | `0x56b91023e9d827fc` |
| insns_emulated | `3704` |
| expected_insns | `956` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd019f262c5cd9ee7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 960 |
| raw mem_writes | 6528 |
| stmts after lifting | 2330 |
| constant-only writes before fold | 1261 |
| constant-only writes after fold  | 1261 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 720 |
| CSE duplicate RHS avoided | 94 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0xd019f262c5cd8a6d
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0xd34dfc384ff81fc3
   rsp = 0x7fff001fef68
   rip = 0xd019f262c5cd9ee9
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3599)
    t2 = zext<?>(v3771)
    t3 = zext<?>(v3774)
    t4 = zext<?>(v3782)
    t5 = zext<?>(v3785)
    t6 = (v3793 >> 0x1d)
    t7 = zext<?>(v3804)
    t8 = zext<?>(v3807)
    t9 = zext<?>(v3823)
   t10 = zext<?>(v3826)
   t11 = (v3827 << 0x1d)
   t12 = (v3786 | v3837)
   t13 = zext<?>(v3851)
   t14 = (v3859 >> 0x3a)
   t15 = zext<?>(v3878)
   t16 = concat(extract<63:8>(v3879), (extract<7:0>(v3863) + zext<?>(v3872)))
   t17 = zext<?>(v3890)
   t18 = (v3891 << 0x3a)
   t19 = (v3844 & v3900)
   t20 = (v3902 | v3893)
   t21 = (v3935 - v3909)
   t22 = zext<?>(v3960)
   t23 = zext<?>(v3965)
   t24 = zext<?>(v3981)
   t25 = (v3982 << 0x1d)
   t26 = (v3966 | v3992)
   t27 = zext<?>(v4006)
   t28 = concat(extract<63:8>(v3863), (extract<7:0>(v3863) + zext<?>(v4016)))
   t29 = zext<?>(v4031)
   t30 = (v4032 << 0x3a)
   t31 = (v3999 & v3900)
   t32 = (v4041 | v4034)
   t33 = (v4055 - v4048)
   t34 = (v4330 - v3861)
   t35 = (v4845 - v3963)
   t36 = (v6026 - v6019)
   t37 = (v6036 + v6028)
   t38 = (v6150 + v6144)
   t39 = (v6179 ^ v6187)
   t40 = (v6198 - v6189)
   t41 = (v6221 - v6189)
   t42 = (v6231 + v6266)
   t43 = (v6247 - v6266)
   t44 = (v6313 - v6315)
   t45 = (v6331 ^ v6187)
   t46 = (v6333 - v6315)
   t47 = (v6375 + v6377)
   t48 = (v6367 - v6377)
   t49 = zext<?>(v6411)
   t50 = zext<?>(v6414)
   t51 = zext<?>(v6424)
   t52 = zext<?>(v6434)
   t53 = zext<?>(v6442)
   t54 = zext<?>(v6450)
   t55 = zext<?>(v6458)
   t56 = zext<?>(v6461)
   t57 = zext<?>(v6471)
   t58 = (v6315 - v6196)
   t59 = (v6535 + v6196)
   t60 = zext<?>(v6547)
   t61 = zext<?>(v6552)
   t62 = (v6432 >> 0x1c)
   t63 = zext<?>(v6567)
   t64 = zext<?>(v6570)
   t65 = zext<?>(v6580)
   t66 = zext<?>(v6588)
   t67 = zext<?>(v6596)
   t68 = zext<?>(v6604)
   t69 = zext<?>(v6612)
   t70 = zext<?>(v6620)
   t71 = (v6628 >> 0x1d)
   t72 = zext<?>(v6637)
   t73 = zext<?>(v6640)
   t74 = concat(0x0, (((~(v6666) & ~(v6670)) == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v6674)
   t76 = zext<?>(v6684)
   t77 = zext<?>(v6694)
   t78 = zext<?>(v6710)
   t79 = zext<?>(v6721)
   t80 = zext<?>(v6729)
   t81 = zext<?>(v6737)
   t82 = zext<?>(v6740)
   t83 = zext<?>(v6751)
   t84 = concat(0x0, (((~(v6768) & ~(v6772)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v6776)
   t86 = zext<?>(v6784)
   t87 = zext<?>(v6793)
   t88 = zext<?>(v6802)
   t89 = (v6794 << 0x1d)
   t90 = (v6621 | v6810)
   t91 = (v6311 >> 0x3a)
   t92 = zext<?>(v6831)
   t93 = concat(extract<63:8>(v6839), (extract<7:0>(v6831) & extract<7:0>(v6824)))
   t94 = concat(extract<63:8>(v6613), (((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v6858)
   t96 = concat(extract<63:8>(v6859), ((v6872 == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, ((((~(v6666) & ~(v6670)) == 1) ? 0x1 : 0x0) & ((v6872 == 1) ? 0x1 : 0x0)))
   t98 = concat(0x0, (((((~(v6666) & ~(v6670)) == 1) ? 0x1 : 0x0) & ((v6872 == 1) ? 0x1 : 0x0)) | (((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0)))
   t99 = concat(extract<63:8>(v6401), (((~(v6892) & ~(v6896)) == 1) ? 0x1 : 0x0))
  t100 = concat(extract<63:8>(v6785), ((v6976 == 1) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v6832), (extract<7:0>(v6831) + extract<7:0>(v6824)))
  t102 = concat(extract<63:8>(v6832), ((extract<7:0>(v6831) + extract<7:0>(v6824)) + (((((~(v6666) & ~(v6670)) == 1) ? 0x1 : 0x0) & ((v6872 == 1) ? 0x1 : 0x0)) | (((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0))))
  t103 = concat(0x0, ((((~(v6768) & ~(v6772)) == 1) ? 0x1 : 0x0) & ((v6976 == 1) ? 0x1 : 0x0)))
  t104 = concat(0x0, (((((~(v6768) & ~(v6772)) == 1) ? 0x1 : 0x0) & ((v6976 == 1) ? 0x1 : 0x0)) | (((~(v6892) & ~(v6896)) == 1) ? 0x1 : 0x0)))
  t105 = concat(0x0, ((((((~(v6768) & ~(v6772)) == 1) ? 0x1 : 0x0) & ((v6976 == 1) ? 0x1 : 0x0)) | (((~(v6892) & ~(v6896)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6831) & extract<7:0>(v6824))))
  t106 = concat(extract<63:8>(v6832), (((extract<7:0>(v6831) + extract<7:0>(v6824)) + (((((~(v6666) & ~(v6670)) == 1) ? 0x1 : 0x0) & ((v6872 == 1) ? 0x1 : 0x0)) | (((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0))) - ((((((~(v6768) & ~(v6772)) == 1) ? 0x1 : 0x0) & ((v6976 == 1) ? 0x1 : 0x0)) | (((~(v6892) & ~(v6896)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6831) & extract<7:0>(v6824)))))
  t107 = (v6817 & v7026)
  t108 = zext<?>(v7036)
  t109 = (v7037 << 0x3a)
  t110 = (v7028 | v7039)
  t111 = (v7053 * v7046)
  t112 = (v7059 * v7046)
  t113 = (v7061 + v2997)
  t114 = (v7075 + v7055)
  t115 = (v7215 - v7213)
  t116 = (v7240 - v7213)
  t117 = (v7213 + v7236)
  t118 = (v7242 - v7236)
  t119 = (v7217 - v7236)
  t120 = (v7250 + v7276)
  t121 = (v7266 - v7276)
  t122 = (v7321 - v6902)
  t123 = (v7384 * v7386)
  t124 = (v7392 * v7386)
  t125 = (v7394 + v3077)
  t126 = (v7406 + v7388)
  t127 = (v7914 * v7912)
  t128 = (v7920 >> 0x20)
  t129 = (v7929 >> 0x3c)
  t130 = (v7922 >> (zext<64>(extract<7:0>(v7931)) & 0x3f))
  t131 = (v7938 ^ v7916)
  t132 = (v7949 * v7912)
  t133 = (v7958 ^ v7896)
  t134 = (v7956 * v7962)
  t135 = (v7947 ^ v7896)
  t136 = (v7992 ^ v7988)
  t137 = (v7945 * v7962)
  t138 = (v7904 ^ v7896)
  t139 = (v8010 ^ v8006)
  t140 = (v7902 * v7962)
  t141 = (v8024 ^ v7900)
  t142 = (v7910 * v7962)
  t143 = -(v8035)
  t144 = (v8051 * v7962)
  t145 = -(v8053)
  t146 = (v8069 * v7962)
  t147 = -(v8071)
  t148 = (v7908 * v7962)
  t149 = -(v8087)
  t150 = (v7906 * v7962)
  t151 = (v8107 - v8103)
  t152 = extract<63:56>(v2059)
  t153 = extract<55:48>(v2059)
  t154 = extract<47:40>(v2059)
  t155 = extract<39:32>(v2059)
  t156 = extract<31:24>(v2059)
  t157 = extract<23:16>(v2059)
  t158 = extract<15:8>(v2059)
  t159 = extract<63:56>(v2050)
  t160 = extract<55:48>(v2050)
  t161 = extract<47:40>(v2050)
  t162 = extract<39:32>(v2050)
  t163 = extract<31:24>(v2050)
  t164 = extract<23:16>(v2050)
  t165 = extract<15:8>(v2050)
  t166 = extract<63:56>(v2056)
  t167 = extract<55:48>(v2056)
  t168 = extract<47:40>(v2056)
  t169 = extract<39:32>(v2056)
  t170 = extract<31:24>(v2056)
  t171 = extract<23:16>(v2056)
  t172 = extract<15:8>(v2056)
  t173 = extract<63:56>(v2048)
  t174 = extract<55:48>(v2048)
  t175 = extract<47:40>(v2048)
  t176 = extract<39:32>(v2048)
  t177 = extract<31:24>(v2048)
  t178 = extract<23:16>(v2048)
  t179 = extract<15:8>(v2048)
  t180 = extract<63:56>(v2049)
  t181 = extract<55:48>(v2049)
  t182 = extract<47:40>(v2049)
  t183 = extract<39:32>(v2049)
  t184 = extract<31:24>(v2049)
  t185 = extract<23:16>(v2049)
  t186 = extract<15:8>(v2049)
  t187 = extract<63:56>(v2055)
  t188 = extract<55:48>(v2055)
  t189 = extract<47:40>(v2055)
  t190 = extract<39:32>(v2055)
  t191 = extract<31:24>(v2055)
  t192 = extract<23:16>(v2055)
  t193 = extract<15:8>(v2055)
  t194 = extract<63:56>(v2054)
  t195 = extract<55:48>(v2054)
  t196 = extract<47:40>(v2054)
  t197 = extract<39:32>(v2054)
  t198 = extract<31:24>(v2054)
  t199 = extract<23:16>(v2054)
  t200 = extract<15:8>(v2054)
  t201 = extract<63:56>(v2051)
  t202 = extract<55:48>(v2051)
  t203 = extract<47:40>(v2051)
  t204 = extract<39:32>(v2051)
  t205 = extract<31:24>(v2051)
  t206 = extract<23:16>(v2051)
  t207 = extract<15:8>(v2051)
  t208 = extract<63:56>(v2247)
  t209 = extract<55:48>(v2247)
  t210 = extract<47:40>(v2247)
  t211 = extract<39:32>(v2247)
  t212 = extract<31:24>(v2247)
  t213 = extract<23:16>(v2247)
  t214 = extract<15:8>(v2247)
  t215 = extract<63:56>(v2058)
  t216 = extract<55:48>(v2058)
  t217 = extract<47:40>(v2058)
  t218 = extract<39:32>(v2058)
  t219 = extract<31:24>(v2058)
  t220 = extract<23:16>(v2058)
  t221 = extract<15:8>(v2058)
  t222 = extract<63:56>(v2053)
  t223 = extract<55:48>(v2053)
  t224 = extract<47:40>(v2053)
  t225 = extract<39:32>(v2053)
  t226 = extract<31:24>(v2053)
  t227 = extract<23:16>(v2053)
  t228 = extract<15:8>(v2053)
  t229 = extract<63:56>(v2057)
  t230 = extract<55:48>(v2057)
  t231 = extract<47:40>(v2057)
  t232 = extract<39:32>(v2057)
  t233 = extract<31:24>(v2057)
  t234 = extract<23:16>(v2057)
  t235 = extract<15:8>(v2057)
  t236 = extract<63:56>(v2807)
  t237 = extract<55:48>(v2807)
  t238 = extract<47:40>(v2807)
  t239 = extract<39:32>(v2807)
  t240 = extract<31:24>(v2807)
  t241 = extract<23:16>(v2807)
  t242 = extract<15:8>(v2807)
  t243 = extract<63:56>(v2820)
  t244 = extract<55:48>(v2820)
  t245 = extract<47:40>(v2820)
  t246 = extract<39:32>(v2820)
  t247 = extract<31:24>(v2820)
  t248 = extract<23:16>(v2820)
  t249 = extract<15:8>(v2820)
  t250 = extract<63:56>(v2969)
  t251 = extract<55:48>(v2969)
  t252 = extract<47:40>(v2969)
  t253 = extract<39:32>(v2969)
  t254 = extract<31:24>(v2969)
  t255 = extract<23:16>(v2969)
  t256 = extract<15:8>(v2969)
  t257 = extract<63:56>(v2982)
  t258 = extract<55:48>(v2982)
  t259 = extract<47:40>(v2982)
  t260 = extract<39:32>(v2982)
  t261 = extract<31:24>(v2982)
  t262 = extract<23:16>(v2982)
  t263 = extract<15:8>(v2982)
  t264 = extract<63:56>(v2997)
  t265 = extract<55:48>(v2997)
  t266 = extract<47:40>(v2997)
  t267 = extract<39:32>(v2997)
  t268 = extract<31:24>(v2997)
  t269 = extract<23:16>(v2997)
  t270 = extract<15:8>(v2997)
  t271 = extract<63:56>(v3010)
  t272 = extract<55:48>(v3010)
  t273 = extract<47:40>(v3010)
  t274 = extract<39:32>(v3010)
  t275 = extract<31:24>(v3010)
  t276 = extract<23:16>(v3010)
  t277 = extract<15:8>(v3010)
  t278 = extract<63:56>(v3023)
  t279 = extract<55:48>(v3023)
  t280 = extract<47:40>(v3023)
  t281 = extract<39:32>(v3023)
  t282 = extract<31:24>(v3023)
  t283 = extract<23:16>(v3023)
  t284 = extract<15:8>(v3023)
  t285 = extract<63:56>(v3049)
  t286 = extract<55:48>(v3049)
  t287 = extract<47:40>(v3049)
  t288 = extract<39:32>(v3049)
  t289 = extract<31:24>(v3049)
  t290 = extract<23:16>(v3049)
  t291 = extract<15:8>(v3049)
  t292 = extract<63:56>(v3077)
  t293 = extract<55:48>(v3077)
  t294 = extract<47:40>(v3077)
  t295 = extract<39:32>(v3077)
  t296 = extract<31:24>(v3077)
  t297 = extract<23:16>(v3077)
  t298 = extract<15:8>(v3077)
  t299 = extract<63:56>(v2995)
  t300 = extract<55:48>(v2995)
  t301 = extract<47:40>(v2995)
  t302 = extract<39:32>(v2995)
  t303 = extract<31:24>(v2995)
  t304 = extract<23:16>(v2995)
  t305 = extract<15:8>(v2995)
  t306 = extract<63:56>(v3062)
  t307 = extract<55:48>(v3062)
  t308 = extract<47:40>(v3062)
  t309 = extract<39:32>(v3062)
  t310 = extract<31:24>(v3062)
  t311 = extract<23:16>(v3062)
  t312 = extract<15:8>(v3062)
  t313 = zext<?>(v3534)
  t314 = extract<63:56>(v3600)
  t315 = extract<55:48>(v3600)
  t316 = extract<47:40>(v3600)
  t317 = extract<39:32>(v3600)
  t318 = extract<31:24>(v3599)
  t319 = extract<23:16>(v3599)
  t320 = extract<15:8>(v3599)
  t321 = extract<31:0>(v3769)
  t322 = (v3771 & 0x1fffffff)
  t323 = extract<31:0>((0x10 + v3769))
  t324 = (v3782 & 0x1fffffff)
  t325 = extract<31:0>(v3797)
  t326 = (v3804 & 0x1fffffff)
  t327 = (v3785 - v3774)
  t328 = (v3823 + zext<?>(v3817))
  t329 = (v3826 & 0x1fffffff)
  t330 = (v3851 - v3807)
  t331 = extract<31:0>(v3863)
  t332 = (extract<7:0>(v3863) + zext<?>(v3872))
  t333 = zext<?>(v3889)
  t334 = extract<31:0>((0x18 + v3861))
  t335 = (v3960 & 0x1fffffff)
  t336 = (v3965 - v3774)
  t337 = (extract<31:0>(v3797) + zext<?>(v3975))
  t338 = (v3981 & 0x1fffffff)
  t339 = (v4006 - v3807)
  t340 = (extract<7:0>(v3863) + zext<?>(v4016))
  t341 = zext<?>(v4030)
  t342 = extract<63:56>(v4863)
  t343 = extract<55:48>(v4863)
  t344 = extract<47:40>(v4863)
  t345 = extract<39:32>(v4863)
  t346 = extract<31:24>(v4863)
  t347 = extract<23:16>(v4863)
  t348 = extract<15:8>(v4863)
  t349 = extract<63:56>(v4882)
  t350 = extract<55:48>(v4882)
  t351 = extract<47:40>(v4882)
  t352 = extract<39:32>(v4882)
  t353 = extract<31:24>(v4882)
  t354 = extract<23:16>(v4882)
  t355 = extract<15:8>(v4882)
  t356 = extract<63:56>(v6158)
  t357 = extract<55:48>(v6158)
  t358 = extract<47:40>(v6158)
  t359 = extract<39:32>(v6158)
  t360 = extract<31:24>(v6158)
  t361 = extract<23:16>(v6158)
  t362 = extract<15:8>(v6158)
  t363 = extract<63:56>(v6333)
  t364 = extract<55:48>(v6333)
  t365 = extract<47:40>(v6333)
  t366 = extract<39:32>(v6333)
  t367 = extract<31:24>(v6333)
  t368 = extract<23:16>(v6333)
  t369 = extract<15:8>(v6333)
  t370 = extract<31:0>(v6409)
  t371 = (v6411 >> 0x3)
  t372 = (v6414 << 0x1c)
  t373 = (extract<31:0>(v6409) & 0x7)
  t374 = (v6434 << 0x19)
  t375 = (v6442 | v6424)
  t376 = extract<31:0>((v6451 + v6311))
  t377 = (v6450 & extract<31:0>(v6311))
  t378 = (v6458 - v6461)
  t379 = extract<31:0>(v6311)
  t380 = (v6547 & 0x1fffffff)
  t381 = extract<31:0>(v6560)
  t382 = (v6567 << 0x19)
  t383 = (v6414 & 0x1ffffff)
  t384 = (v6580 | v6570)
  t385 = (v6570 & 0xe000000)
  t386 = (v6588 & 0xfffffff)
  t387 = (v6458 & 0x1fffffff)
  t388 = (v6471 & 0x1fffffff)
  t389 = extract<31:0>(v6630)
  t390 = (v6637 & 0x1fffffff)
  t391 = extract<31:24>(v6640)
  t392 = extract<23:16>(v6640)
  t393 = extract<15:8>(v6640)
  t394 = (v6552 - v6612)
  t395 = (extract<31:0>(v6560) >> 0x3)
  t396 = (v6674 & 0x1ffffff)
  t397 = (v6604 >> 0x1)
  t398 = (v6604 - v6596)
  t399 = (v6684 + zext<?>(v6704))
  t400 = (v6710 << 0x1b)
  t401 = (v6721 | v6694)
  t402 = extract<31:0>((v6672 + v6630))
  t403 = (v6737 + v6729)
  t404 = (v6740 & 0x1fffffff)
  t405 = (v6620 - v6612)
  t406 = (extract<31:0>(v6630) & v6729)
  t407 = (v6776 + extract<31:0>(v6774))
  t408 = (v6740 - v6784)
  t409 = (0x1fffffff & v6793)
  t410 = (v6710 >> 0x2)
  t411 = (v6640 - v6751)
  t412 = (v6729 + extract<31:0>(v6672))
  t413 = (v6858 & 0x1fffffff)
  t414 = (v6802 - v6751)
  t415 = extract<63:56>(v6539)
  t416 = extract<55:48>(v6539)
  t417 = extract<47:40>(v6539)
  t418 = extract<39:32>(v6539)
  t419 = extract<31:24>(v6539)
  t420 = extract<23:16>(v6539)
  t421 = extract<15:8>(v6539)
  t422 = extract<63:56>(v6934)
  t423 = extract<55:48>(v6934)
  t424 = extract<47:40>(v6934)
  t425 = extract<39:32>(v6934)
  t426 = extract<31:24>(v6934)
  t427 = extract<23:16>(v6934)
  t428 = extract<15:8>(v6934)
  t429 = extract<63:56>(v6303)
  t430 = extract<55:48>(v6303)
  t431 = extract<47:40>(v6303)
  t432 = extract<39:32>(v6303)
  t433 = extract<31:24>(v6303)
  t434 = extract<23:16>(v6303)
  t435 = extract<15:8>(v6303)
  t436 = extract<63:56>(v6401)
  t437 = extract<55:48>(v6401)
  t438 = extract<47:40>(v6401)
  t439 = extract<39:32>(v6401)
  t440 = extract<31:24>(v6401)
  t441 = extract<23:16>(v6401)
  t442 = extract<15:8>(v6401)
  t443 = (v6784 & 0x1fffffff)
  t444 = (((extract<7:0>(v6831) + extract<7:0>(v6824)) + (((((~(v6666) & ~(v6670)) == 1) ? 0x1 : 0x0) & ((v6872 == 1) ? 0x1 : 0x0)) | (((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0))) - ((((((~(v6768) & ~(v6772)) == 1) ? 0x1 : 0x0) & ((v6976 == 1) ? 0x1 : 0x0)) | (((~(v6892) & ~(v6896)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6831) & extract<7:0>(v6824))))
  t445 = zext<?>(v7035)
  t446 = extract<63:56>(v7079)
  t447 = extract<55:48>(v7079)
  t448 = extract<47:40>(v7079)
  t449 = extract<39:32>(v7079)
  t450 = extract<31:24>(v7079)
  t451 = extract<23:16>(v7079)
  t452 = extract<15:8>(v7079)
  t453 = extract<63:56>(v7198)
  t454 = extract<55:48>(v7198)
  t455 = extract<47:40>(v7198)
  t456 = extract<39:32>(v7198)
  t457 = extract<31:24>(v7198)
  t458 = extract<23:16>(v7198)
  t459 = extract<15:8>(v7198)
  t460 = extract<63:56>(v7302)
  t461 = extract<55:48>(v7302)
  t462 = extract<47:40>(v7302)
  t463 = extract<39:32>(v7302)
  t464 = extract<31:24>(v7302)
  t465 = extract<23:16>(v7302)
  t466 = extract<15:8>(v7302)
  t467 = extract<63:56>(v7410)
  t468 = extract<55:48>(v7410)
  t469 = extract<47:40>(v7410)
  t470 = extract<39:32>(v7410)
  t471 = extract<31:24>(v7410)
  t472 = extract<23:16>(v7410)
  t473 = extract<15:8>(v7410)
  t474 = extract<63:56>(v7736)
  t475 = extract<55:48>(v7736)
  t476 = extract<47:40>(v7736)
  t477 = extract<39:32>(v7736)
  t478 = extract<31:24>(v7736)
  t479 = extract<23:16>(v7736)
  t480 = extract<15:8>(v7736)
  t481 = extract<63:56>(v7740)
  t482 = extract<55:48>(v7740)
  t483 = extract<47:40>(v7740)
  t484 = extract<39:32>(v7740)
  t485 = extract<31:24>(v7740)
  t486 = extract<23:16>(v7740)
  t487 = extract<15:8>(v7740)
  t488 = extract<63:56>(v7760)
  t489 = extract<55:48>(v7760)
  t490 = extract<47:40>(v7760)
  t491 = extract<39:32>(v7760)
  t492 = extract<31:24>(v7760)
  t493 = extract<23:16>(v7760)
  t494 = extract<15:8>(v7760)
  t495 = extract<63:56>(v7756)
  t496 = extract<55:48>(v7756)
  t497 = extract<47:40>(v7756)
  t498 = extract<39:32>(v7756)
  t499 = extract<31:24>(v7756)
  t500 = extract<23:16>(v7756)
  t501 = extract<15:8>(v7756)
  t502 = extract<63:56>(v7714)
  t503 = extract<55:48>(v7714)
  t504 = extract<47:40>(v7714)
  t505 = extract<39:32>(v7714)
  t506 = extract<31:24>(v7714)
  t507 = extract<23:16>(v7714)
  t508 = extract<15:8>(v7714)
  t509 = extract<63:56>(v7770)
  t510 = extract<55:48>(v7770)
  t511 = extract<47:40>(v7770)
  t512 = extract<39:32>(v7770)
  t513 = extract<31:24>(v7770)
  t514 = extract<23:16>(v7770)
  t515 = extract<15:8>(v7770)
  t516 = extract<63:56>(v7748)
  t517 = extract<55:48>(v7748)
  t518 = extract<47:40>(v7748)
  t519 = extract<39:32>(v7748)
  t520 = extract<31:24>(v7748)
  t521 = extract<23:16>(v7748)
  t522 = extract<15:8>(v7748)
  t523 = extract<63:56>(v7898)
  t524 = extract<55:48>(v7898)
  t525 = extract<47:40>(v7898)
  t526 = extract<39:32>(v7898)
  t527 = extract<31:24>(v7898)
  t528 = extract<23:16>(v7898)
  t529 = extract<15:8>(v7898)
  t530 = extract<7:0>(v8109)
  t531 = (0x2 * extract<7:0>(v8109))
  t532 = (0x3 * extract<7:0>(v8109))
  t533 = (0x4 * extract<7:0>(v8109))
  t534 = (0x5 * extract<7:0>(v8109))
  t535 = (0x6 * extract<7:0>(v8109))
  t536 = (0x7 * extract<7:0>(v8109))
  t537 = (0x8 * extract<7:0>(v8109))
  t538 = (0x9 * extract<7:0>(v8109))
  t539 = (0xa * extract<7:0>(v8109))
  t540 = (0xb * extract<7:0>(v8109))
  t541 = (0xc * extract<7:0>(v8109))
  t542 = (0xd * extract<7:0>(v8109))
  t543 = (0xe * extract<7:0>(v8109))
  t544 = (0xf * extract<7:0>(v8109))
  t545 = (0x10 * extract<7:0>(v8109))
  t546 = (0x11 * extract<7:0>(v8109))
  t547 = (0x12 * extract<7:0>(v8109))
  t548 = (0x13 * extract<7:0>(v8109))
  t549 = (0x14 * extract<7:0>(v8109))
  t550 = (0x15 * extract<7:0>(v8109))
  t551 = (0x16 * extract<7:0>(v8109))
  t552 = (0x17 * extract<7:0>(v8109))
  t553 = (0x18 * extract<7:0>(v8109))
  t554 = (0x19 * extract<7:0>(v8109))
  t555 = (0x1a * extract<7:0>(v8109))
  t556 = (0x1b * extract<7:0>(v8109))
  t557 = (0x1c * extract<7:0>(v8109))
  t558 = (0x1d * extract<7:0>(v8109))
  t559 = (0x1e * extract<7:0>(v8109))
  t560 = (0x1f * extract<7:0>(v8109))
  t561 = (0x20 * extract<7:0>(v8109))
  t562 = (0x21 * extract<7:0>(v8109))
  t563 = (0x22 * extract<7:0>(v8109))
  t564 = (0x23 * extract<7:0>(v8109))
  t565 = (0x24 * extract<7:0>(v8109))
  t566 = (0x25 * extract<7:0>(v8109))
  t567 = (0x26 * extract<7:0>(v8109))
  t568 = (0x27 * extract<7:0>(v8109))
  t569 = (0x28 * extract<7:0>(v8109))
  t570 = (0x29 * extract<7:0>(v8109))
  t571 = (0x2a * extract<7:0>(v8109))
  t572 = (0x2b * extract<7:0>(v8109))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18177b78e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c62ac6: mov rbp, rsp
    rbp = v2770;

    // 0x180c62ad0: mov r8, r12
    r8 = v2673;

    // 0x180c62ad3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c62adb: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x180c62ae4: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180c62aed: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x180c62af5: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180c62b3b: mov rsi, rcx
    rsi = v2897;

    // 0x180c62b4e: mov rax, qword ptr [r8 + 0x50]
    rax = v2234;

    // 0x180c62b56: imul rdi, r12
    rdi = v2917;

    // 0x180c62b67: mov rax, qword ptr [r8 + 0x78]
    rax = v2048;

    // 0x180c62b6f: mov rax, qword ptr [r8 + 0x80]
    rax = v2049;

    // 0x180c62b7d: mov rdi, qword ptr [r8 + 0xa0]
    rdi = v2055;

    // 0x180c62b84: mov rax, qword ptr [r8 + 0xb8]
    rax = v2054;

    // 0x180c62b92: mov rsi, qword ptr [r8 + 0xc8]
    rsi = v2051;

    // 0x180c62b9d: mov r15, qword ptr [r8 + 0xf0]
    r15 = v2247;

    // 0x180c62bb3: mov r10, qword ptr [r8 + 0x120]
    r10 = v2058;

    // 0x180c62bbe: mov rsi, qword ptr [r8 + 0x138]
    rsi = v2053;

    // 0x180c62bc5: mov r11, qword ptr [r8 + 0x170]
    r11 = v2411;

    // 0x180c62bd0: mov r11, qword ptr [r8 + 0x178]
    r11 = v2057;

    // 0x180c62bf9: mov rdi, rcx
    rdi = v2897;

    // 0x180c62c0c: imul r8, r12
    r8 = v3124;

    // 0x180c62c31: mov rdi, rcx
    rdi = v2897;

    // 0x180c62c44: imul r8, r12
    r8 = v3186;

    // 0x180c62c69: mov rsi, rcx
    rsi = v2897;

    // 0x180c62c7c: imul rdi, r12
    rdi = v3248;

    // 0x180c62ca1: mov rsi, rcx
    rsi = v2897;

    // 0x180c62cb4: imul rdi, r12
    rdi = v3310;

    // 0x180c62cd9: mov rsi, rcx
    rsi = v2897;

    // 0x180c62cec: imul rdi, r12
    rdi = v3372;

    // 0x180c62d11: mov rsi, rcx
    rsi = v2897;

    // 0x180c62d24: imul rdi, r12
    rdi = v3434;

    // 0x180c62d49: mov rsi, rcx
    rsi = v2897;

    // 0x180c62d5c: imul rdi, r12
    rdi = v3496;

    // 0x180c62d81: mov rsi, rcx
    rsi = v2897;

    // 0x180c62d94: imul rdi, r12
    rdi = v3558;

    // 0x180c62daf: movzx eax, byte ptr [rsi + rdx]
    rax = t1;

    // 0x180c62e01: imul rsi, r12
    rsi = v3632;

    // 0x180c62e22: mov rsi, r13
    rsi = v3720;

    // 0x180c62e35: imul rdi, r12
    rdi = v3734;

    // 0x180c62e4f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2969;

    // 0x180c62e53: mov esi, edx
    rsi = t2;

    // 0x180c62e55: and esi, eax
    rsi = t3;

    // 0x180c62e57: lea edi, [rdx + 0x10]
    rdi = t4;

    // 0x180c62e5a: and edi, eax
    rdi = t5;

    // 0x180c62e5c: mov rcx, rdx
    rcx = v3769;

    // 0x180c62e5f: mov r9, rdx
    r9 = v3769;

    // 0x180c62e62: shr rcx, 0x1d
    rcx = t6;

    // 0x180c62e66: mov edx, ecx
    rdx = t7;

    // 0x180c62e68: and edx, eax
    rdx = t8;

    // 0x180c62e6c: mov r8d, ecx
    r8 = t9;

    // 0x180c62e6f: adc r8d, 0
    r8 = t10;

    // 0x180c62e73: mov ebx, r8d
    rbx = t10;

    // 0x180c62e76: shl r8, 0x1d
    r8 = t11;

    // 0x180c62e7a: or rdi, r8
    rdi = t12;

    // 0x180c62e7d: and ebx, eax
    rbx = t13;

    // 0x180c62e7f: mov r8, r9
    r8 = v3795;

    // 0x180c62e82: mov r15, r9
    r15 = v3795;

    // 0x180c62e85: shr r8, 0x3a
    r8 = t14;

    // 0x180c62e8b: mov ebx, r8d
    rbx = t15;

    // 0x180c62e8e: adc bl, 0
    rbx = t16;

    // 0x180c62e91: movzx r9d, bl
    r9 = t17;

    // 0x180c62e95: shl r9, 0x3a
    r9 = t18;

    // 0x180c62ea3: and rdi, r11
    rdi = t19;

    // 0x180c62ea6: or rdi, r9
    rdi = t20;

    // 0x180c62ec3: mov r9, r13
    r9 = v3720;

    // 0x180c62ec6: sub r9, rdi
    r9 = t21;

    // 0x180c62ec9: imul r9, r12
    r9 = v3937;

    // 0x180c62ed1: lea edi, [r15 + 0x18]
    rdi = t22;

    // 0x180c62ed5: mov r14, r15
    r14 = v3861;

    // 0x180c62ed8: and edi, eax
    rdi = t23;

    // 0x180c62edc: adc ecx, 0
    rcx = t24;

    // 0x180c62edf: mov esi, ecx
    rsi = t24;

    // 0x180c62ee1: shl rcx, 0x1d
    rcx = t25;

    // 0x180c62ee5: or rdi, rcx
    rdi = t26;

    // 0x180c62ee8: and esi, eax
    rsi = t27;

    // 0x180c62eec: adc r8b, 0
    r8 = t28;

    // 0x180c62ef0: movzx ecx, r8b
    rcx = t29;

    // 0x180c62ef4: shl rcx, 0x3a
    rcx = t30;

    // 0x180c62ef8: and rdi, r11
    rdi = t31;

    // 0x180c62efb: or rdi, rcx
    rdi = t32;

    // 0x180c62efe: mov rcx, r13
    rcx = v3720;

    // 0x180c62f01: sub rcx, rdi
    rcx = t33;

    // 0x180c62f04: imul rcx, r12
    rcx = v4057;

    // 0x180c62f08: mov rdx, qword ptr [rcx + rdi]
    rdx = v3927;

    // 0x180c62f16: mov rsi, rdx
    rsi = v4069;

    // 0x180c62f20: mov rcx, rsi
    rcx = v4082;

    // 0x180c62f27: mov rdi, rsi
    rdi = v4082;

    // 0x180c62f3e: mov r10, rdx
    r10 = v4069;

    // 0x180c62f48: mov rcx, r10
    rcx = v4129;

    // 0x180c62f4f: mov rsi, r10
    rsi = v4129;

    // 0x180c62f71: mov r9, rdx
    r9 = v4069;

    // 0x180c62f7b: mov rcx, r9
    rcx = v4191;

    // 0x180c62f82: mov r10, r9
    r10 = v4191;

    // 0x180c62fbd: mov r9, rdx
    r9 = v4069;

    // 0x180c62fc7: mov rcx, r9
    rcx = v4274;

    // 0x180c62fce: mov r10, r9
    r10 = v4274;

    // 0x180c62ff6: sub r13, r15
    r13 = t34;

    // 0x180c63000: mov rdi, rdx
    rdi = v4069;

    // 0x180c63007: mov r8, rdx
    r8 = v4069;

    // 0x180c6305e: mov rdi, rdx
    rdi = v4069;

    // 0x180c63078: mov r9, rdx
    r9 = v4069;

    // 0x180c63082: mov rcx, r9
    rcx = v4575;

    // 0x180c63089: mov rsi, r9
    rsi = v4575;

    // 0x180c630a0: mov rbx, rdx
    rbx = v4069;

    // 0x180c630aa: mov rcx, rbx
    rcx = v4622;

    // 0x180c630b1: mov r9, rbx
    r9 = v4622;

    // 0x180c630d0: mov r11, rdx
    r11 = v4069;

    // 0x180c630da: mov rcx, r11
    rcx = v4677;

    // 0x180c630e1: mov rbx, r11
    rbx = v4677;

    // 0x180c6310c: mov rbx, rdx
    rbx = v4069;

    // 0x180c63116: mov rcx, rbx
    rcx = v4744;

    // 0x180c6311d: mov r15, rbx
    r15 = v4744;

    // 0x180c6315f: sub rax, r14
    rax = t35;

    // 0x180c63162: sub rax, r13
    rax = v4847;

    // 0x180c63165: add r13, r14
    r13 = v3963;

    // 0x180c6316f: imul rax, r12
    rax = v4855;

    // 0x180c631ab: mov rcx, rdx
    rcx = v4950;

    // 0x180c631b2: mov r10, rdx
    r10 = v4950;

    // 0x180c631eb: mov r11, qword ptr [rbp - 0x48]
    r11 = v3064;

    // 0x180c631ef: mov rdi, r11
    rdi = v5031;

    // 0x180c631f2: xor rdi, rsi
    rdi = v5029;

    // 0x180c631f9: mov rcx, rdi
    rcx = v5042;

    // 0x180c63200: mov rdx, rdi
    rdx = v5042;

    // 0x180c63214: mov r10, r11
    r10 = v5031;

    // 0x180c63217: mov rbx, r11
    rbx = v5031;

    // 0x180c6321a: xor r10, r9
    r10 = v5071;

    // 0x180c63221: mov rcx, r10
    rcx = v5084;

    // 0x180c63228: mov r11, r10
    r11 = v5084;

    // 0x180c63244: mov rax, qword ptr [rbp - 8]
    rax = v2835;

    // 0x180c63259: sub r14, r8
    r14 = v5159;

    // 0x180c6325c: imul r14, rax
    r14 = v5161;

    // 0x180c63286: mov rax, rbx
    rax = v5075;

    // 0x180c63289: mov r9, rbx
    r9 = v5075;

    // 0x180c6328c: xor r9, rdi
    r9 = v5209;

    // 0x180c63293: mov rcx, r9
    rcx = v5222;

    // 0x180c6329a: mov r10, r9
    r10 = v5222;

    // 0x180c632d8: mov rdi, rax
    rdi = v5211;

    // 0x180c632db: mov r13, rax
    r13 = v5211;

    // 0x180c632de: xor rdi, rsi
    rdi = v5307;

    // 0x180c632e5: mov rcx, rdi
    rcx = v5320;

    // 0x180c632ec: mov r9, rdi
    r9 = v5320;

    // 0x180c63322: mov r15, rax
    r15 = v5411;

    // 0x180c6332f: mov rdi, r13
    rdi = v5311;

    // 0x180c63332: xor rdi, rsi
    rdi = v5415;

    // 0x180c63339: mov rcx, rdi
    rcx = v5426;

    // 0x180c63340: mov r9, rdi
    r9 = v5426;

    // 0x180c63362: add r14, r8
    r14 = v5169;

    // 0x180c63365: mov rcx, r9
    rcx = v5475;

    // 0x180c63386: mov r12, qword ptr [rbp - 8]
    r12 = v2835;

    // 0x180c6339b: mov r9, r13
    r9 = v5311;

    // 0x180c6339e: xor r9, rdi
    r9 = v5539;

    // 0x180c633a5: mov rcx, r9
    rcx = v5550;

    // 0x180c633ac: mov r8, r9
    r8 = v5550;

    // 0x180c633c3: sub rdx, rax
    rdx = v5581;

    // 0x180c633d7: mov r10, r13
    r10 = v5311;

    // 0x180c633da: xor r10, r9
    r10 = v5608;

    // 0x180c633e1: mov rcx, r10
    rcx = v5619;

    // 0x180c633e8: mov rdi, r10
    rdi = v5619;

    // 0x180c63406: mov r10, r13
    r10 = v5311;

    // 0x180c63409: xor r10, r9
    r10 = v5666;

    // 0x180c63410: mov rcx, r10
    rcx = v5677;

    // 0x180c63417: mov r11, r10
    r11 = v5677;

    // 0x180c6344f: imul rdx, r9
    rdx = v5589;

    // 0x180c63453: mov r11, r9
    r11 = v5751;

    // 0x180c63466: mov r9, r13
    r9 = v5311;

    // 0x180c63469: xor r9, rdi
    r9 = v5768;

    // 0x180c63470: mov rcx, r9
    rcx = v5779;

    // 0x180c63477: mov r10, r9
    r10 = v5779;

    // 0x180c634a1: mov r9, rsi
    r9 = v5850;

    // 0x180c634ae: mov rdi, r13
    rdi = v5311;

    // 0x180c634b1: xor rdi, rsi
    rdi = v5854;

    // 0x180c634b8: mov rcx, rdi
    rcx = v5865;

    // 0x180c634bf: mov r10, rdi
    r10 = v5865;

    // 0x180c634e0: mov rcx, r10
    rcx = v5914;

    // 0x180c634e6: sub rcx, rax
    rcx = v5934;

    // 0x180c634fd: add r14, rax
    r14 = v5968;

    // 0x180c63507: add r14, rsi
    r14 = v5984;

    // 0x180c6351b: mov rsi, r12
    rsi = v5527;

    // 0x180c63521: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2820;

    // 0x180c63525: sub rdx, rax
    rdx = t36;

    // 0x180c63532: add rcx, rdx
    rcx = t37;

    // 0x180c63544: mov r8, r9
    r8 = v5896;

    // 0x180c63547: or r8, r11
    r8 = v5757;

    // 0x180c63556: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2863;

    // 0x180c6355a: or r8, rdi
    r8 = v6059;

    // 0x180c6355d: mov r10, r8
    r10 = v6090;

    // 0x180c63567: or rdi, rsi
    rdi = v6070;

    // 0x180c6356a: mov r8, r15
    r8 = v5457;

    // 0x180c63571: or rsi, r15
    rsi = v5457;

    // 0x180c63574: or rsi, r10
    rsi = v6097;

    // 0x180c63577: imul rsi, rcx
    rsi = v6038;

    // 0x180c63588: add rcx, rsi
    rcx = t38;

    // 0x180c6359c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3049;

    // 0x180c635a0: xor rax, rsi
    rax = t39;

    // 0x180c635a3: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2969;

    // 0x180c635a7: mov r15, rbx
    r15 = v6196;

    // 0x180c635aa: sub r15, rax
    r15 = t40;

    // 0x180c635ad: or rdi, r8
    rdi = v6117;

    // 0x180c635b0: mov rcx, rdi
    rcx = v6208;

    // 0x180c635b7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3023;

    // 0x180c635bb: sub rdx, rax
    rdx = t41;

    // 0x180c635be: add rax, rcx
    rax = v6189;

    // 0x180c635c1: sub rdx, rcx
    rdx = v6223;

    // 0x180c635c4: sub r15, rcx
    r15 = v6200;

    // 0x180c635ce: imul rdx, r11
    rdx = v6239;

    // 0x180c635d2: add rax, rdx
    rax = t42;

    // 0x180c635d5: sub r15, rdx
    r15 = t43;

    // 0x180c635d8: mov r8, r9
    r8 = v5896;

    // 0x180c635e6: add r15, rax
    r15 = v6270;

    // 0x180c635e9: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2982;

    // 0x180c635f0: mov r9, r13
    r9 = v6311;

    // 0x180c635f3: mov r10, qword ptr [rbp - 0x18]
    r10 = v2807;

    // 0x180c635f7: sub r9, r10
    r9 = t44;

    // 0x180c635fa: mov rdx, rdi
    rdx = v6208;

    // 0x180c63601: mov rax, qword ptr [rbp - 0x38]
    rax = v3036;

    // 0x180c63605: xor rax, rsi
    rax = t45;

    // 0x180c6360c: sub rax, r10
    rax = t46;

    // 0x180c6360f: sub rax, rdx
    rax = v6351;

    // 0x180c63612: sub r9, rdx
    r9 = v6317;

    // 0x180c63615: lea rcx, [rdx + r10]
    rcx = v6315;

    // 0x180c63619: imul rax, r11
    rax = v6359;

    // 0x180c6361d: add rcx, rax
    rcx = t47;

    // 0x180c63620: sub r9, rax
    r9 = t48;

    // 0x180c63627: add r9, rcx
    r9 = v6381;

    // 0x180c6362a: mov rax, qword ptr [rbp - 0x28]
    rax = v3010;

    // 0x180c6362e: mov ecx, eax
    rcx = t49;

    // 0x180c63630: shr ecx, 3
    rcx = t50;

    // 0x180c63633: mov r14d, ecx
    r14 = t50;

    // 0x180c63636: shl ecx, 0x1c
    rcx = t51;

    // 0x180c63639: mov rdx, rax
    rdx = v6409;

    // 0x180c6363c: and eax, 7
    rax = t52;

    // 0x180c6363f: shl eax, 0x19
    rax = t53;

    // 0x180c63642: or eax, ecx
    rax = t54;

    // 0x180c63644: lea edi, [rax + r13]
    rdi = t55;

    // 0x180c63648: and eax, r13d
    rax = t56;

    // 0x180c6364b: mov r11d, edi
    r11 = t55;

    // 0x180c6364e: sub edi, eax
    rdi = t57;

    // 0x180c63650: sub r10, rbx
    r10 = t58;

    // 0x180c63653: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5141;

    // 0x180c63657: or rsi, qword ptr [rbp - 0x40]
    rsi = v6488;

    // 0x180c6365f: mov rcx, qword ptr [rbp - 8]
    rcx = v6059;

    // 0x180c63666: or rcx, qword ptr [rbp - 0x50]
    rcx = v6510;

    // 0x180c6366e: imul r10, rcx
    r10 = v6480;

    // 0x180c63672: add r10, rbx
    r10 = t59;

    // 0x180c63675: mov ebx, r13d
    rbx = t60;

    // 0x180c6367d: and ebx, eax
    rbx = t61;

    // 0x180c6367f: shr rdx, 0x1c
    rdx = t62;

    // 0x180c63683: mov ecx, edx
    rcx = t63;

    // 0x180c63685: shl ecx, 0x19
    rcx = t64;

    // 0x180c6368d: and r14d, esi
    r14 = t65;

    // 0x180c63690: or r14d, ecx
    r14 = t66;

    // 0x180c63693: and ecx, 0xe000000
    rcx = t67;

    // 0x180c63699: and r14d, 0xfffffff
    r14 = t68;

    // 0x180c636a0: and r11d, eax
    r11 = t69;

    // 0x180c636a3: and edi, eax
    rdi = t70;

    // 0x180c636a5: mov rsi, r13
    rsi = v6311;

    // 0x180c636a8: shr rsi, 0x1d
    rsi = t71;

    // 0x180c636ac: mov r8d, esi
    r8 = t72;

    // 0x180c636af: and r8d, eax
    r8 = t73;

    // 0x180c636c2: seta r8b
    r8 = t74;

    // 0x180c636c6: shr edx, 3
    rdx = t75;

    // 0x180c636ce: and edx, eax
    rdx = t76;

    // 0x180c636d0: mov ebx, r14d
    rbx = t68;

    // 0x180c636d3: shr ebx, 1
    rbx = t77;

    // 0x180c636d8: adc edx, 0
    rdx = t78;

    // 0x180c636db: mov r14d, edx
    r14 = t78;

    // 0x180c636de: shl r14d, 0x1b
    r14 = t79;

    // 0x180c636e2: or r14d, ebx
    r14 = t80;

    // 0x180c636e5: lea eax, [r8 + rsi]
    rax = t81;

    // 0x180c636e9: add eax, r14d
    rax = t82;

    // 0x180c636ec: mov ebx, eax
    rbx = t82;

    // 0x180c636ee: and ebx, r12d
    rbx = t83;

    // 0x180c636f6: seta cl
    rcx = t84;

    // 0x180c636f9: and esi, r14d
    rsi = t85;

    // 0x180c636fc: add esi, ecx
    rsi = t86;

    // 0x180c636fe: sub eax, esi
    rax = t87;

    // 0x180c63700: and r12d, eax
    r12 = t88;

    // 0x180c63703: shl rax, 0x1d
    rax = t89;

    // 0x180c63707: or rdi, rax
    rdi = t90;

    // 0x180c6370a: shr r13, 0x3a
    r13 = t91;

    // 0x180c6370e: shr edx, 2
    rdx = t92;

    // 0x180c63711: mov eax, edx
    rax = t92;

    // 0x180c63713: and al, r13b
    rax = t93;

    // 0x180c63719: seta r11b
    r11 = t94;

    // 0x180c6371d: add r14d, r8d
    r14 = t95;

    // 0x180c63727: sete r14b
    r14 = t96;

    // 0x180c6372b: and r8b, r14b
    r8 = t97;

    // 0x180c6372e: or r8b, r11b
    r8 = t98;

    // 0x180c63734: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4863;

    // 0x180c6373b: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4882;

    // 0x180c63742: mov r14, qword ptr [rbx + r11]
    r14 = v3927;

    // 0x180c63750: mov r11, qword ptr [rbp - 0x98]
    r11 = v5996;

    // 0x180c6375f: mov r12, qword ptr [rbp - 0x100]
    r12 = v2792;

    // 0x180c6376f: mov r10, qword ptr [rbp - 0x20]
    r10 = v6158;

    // 0x180c63785: seta r9b
    r9 = t99;

    // 0x180c6378f: sete sil
    rsi = t100;

    // 0x180c63793: add dl, r13b
    rdx = t101;

    // 0x180c63796: add dl, r8b
    rdx = t102;

    // 0x180c63799: and cl, sil
    rcx = t103;

    // 0x180c6379c: or cl, r9b
    rcx = t104;

    // 0x180c6379f: add cl, al
    rcx = t105;

    // 0x180c637a1: sub dl, cl
    rdx = t106;

    // 0x180c637ad: and rdi, rax
    rdi = t107;

    // 0x180c637b0: movzx eax, dl
    rax = t108;

    // 0x180c637b3: shl rax, 0x3a
    rax = t109;

    // 0x180c637b7: or rdi, rax
    rdi = t110;

    // 0x180c637c4: imul rax, rdi
    rax = t111;

    // 0x180c637d2: imul rcx, rdi
    rcx = t112;

    // 0x180c637d6: add rcx, qword ptr [rbp - 0x110]
    rcx = t113;

    // 0x180c637dd: mov rdi, qword ptr [rbp - 8]
    rdi = v6517;

    // 0x180c637e1: imul rcx, rdi
    rcx = v7065;

    // 0x180c637e5: add rcx, rax
    rcx = t114;

    // 0x180c637fa: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2833;

    // 0x180c6382d: imul rdx, rdi
    rdx = v7114;

    // 0x180c6383c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5398;

    // 0x180c6384a: mov rax, qword ptr [rbp - 0xb8]
    rax = v5285;

    // 0x180c6385b: mov rcx, rax
    rcx = v7173;

    // 0x180c63868: imul rax, rcx
    rax = v7182;

    // 0x180c63879: imul rcx, qword ptr [rbp - 0x60]
    rcx = v3023;

    // 0x180c63886: mov rax, qword ptr [rbp - 0x70]
    rax = v2820;

    // 0x180c6388a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3049;

    // 0x180c6388e: sub rcx, rax
    rcx = t115;

    // 0x180c63891: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5011;

    // 0x180c63895: mov r8, qword ptr [rbp - 0x28]
    r8 = v6490;

    // 0x180c63899: or r8, rsi
    r8 = v7227;

    // 0x180c6389c: imul r8, rcx
    r8 = v7217;

    // 0x180c638a0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6333;

    // 0x180c638a4: sub rdx, rax
    rdx = t116;

    // 0x180c638a7: add rax, r8
    rax = t117;

    // 0x180c638aa: sub rdx, r8
    rdx = t118;

    // 0x180c638ad: sub rcx, r8
    rcx = t119;

    // 0x180c638b0: mov r10, qword ptr [rbp - 0x88]
    r10 = v5757;

    // 0x180c638b7: imul rdx, r10
    rdx = v7258;

    // 0x180c638bb: add rax, rdx
    rax = t120;

    // 0x180c638be: sub rcx, rdx
    rcx = t121;

    // 0x180c638c1: mov r9, qword ptr [rbp - 0x90]
    r9 = v5896;

    // 0x180c638cc: add rcx, rax
    rcx = v7280;

    // 0x180c638d7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2969;

    // 0x180c638db: sub rcx, r14
    rcx = t122;

    // 0x180c638e6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3064;

    // 0x180c638ed: sub rdx, rcx
    rdx = v7337;

    // 0x180c638f0: imul rdx, rdi
    rdx = v7345;

    // 0x180c638f4: add rdx, rcx
    rdx = v7353;

    // 0x180c6390c: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3600;

    // 0x180c63913: imul rax, rdx
    rax = t123;

    // 0x180c63921: imul rcx, rdx
    rcx = t124;

    // 0x180c63925: add rcx, qword ptr [rbp - 0x118]
    rcx = t125;

    // 0x180c6392c: imul rcx, rdi
    rcx = v7398;

    // 0x180c63930: add rcx, rax
    rcx = t126;

    // 0x180c63950: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5475;

    // 0x180c63957: sub rdx, rax
    rdx = v7443;

    // 0x180c63967: mov r8, qword ptr [rbp - 0x40]
    r8 = v5457;

    // 0x180c6396f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5914;

    // 0x180c63976: sub rdx, rax
    rdx = v7469;

    // 0x180c63979: sub rdx, rcx
    rdx = v7471;

    // 0x180c6397c: mov rdi, rdx
    rdi = v7479;

    // 0x180c6398c: add rax, qword ptr [rbp - 0x78]
    rax = v2794;

    // 0x180c63990: add rax, rcx
    rax = v7499;

    // 0x180c639a4: add rcx, rdx
    rcx = v7517;

    // 0x180c639cb: add rcx, rax
    rcx = v7558;

    // 0x180c639ce: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7560;

    // 0x180c639e8: sub rax, rsi
    rax = v7572;

    // 0x180c639f8: imul rdi, r10
    rdi = v7598;

    // 0x180c63a06: add rbx, qword ptr [rbp - 0x68]
    rbx = v2925;

    // 0x180c63a0d: add rbx, rsi
    rbx = v7638;

    // 0x180c63a13: add rbx, rax
    rbx = v7654;

    // 0x180c63a2d: pop rbp
    rbp = v2057;

    // 0x1803c002d: mov rsp, r12
    rsp = v6910;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6539;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6934;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6303;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6401;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7079;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7198;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7302;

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
    rax = v7365;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7410;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v7730;

    // 0x180185c2c: mov r8, rcx
    r8 = v7728;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v7896;

    // 0x180185c78: imul rax, rdx
    rax = t127;

    // 0x180185c7c: mov rbp, rax
    rbp = v7916;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t128;

    // 0x180185c83: mov rcx, rax
    rcx = v7916;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t129;

    // 0x180185c8a: shr rbp, cl
    rbp = t130;

    // 0x180185ca1: xor rbp, rax
    rbp = t131;

    // 0x180185cae: imul rbp, rdx
    rbp = t132;

    // 0x180185cb2: xor rbp, r15
    rbp = t133;

    // 0x180185e2a: imul rax, rbp
    rax = t134;

    // 0x180185e2e: xor r14, r15
    r14 = t135;

    // 0x180185e31: xor r14, rax
    r14 = t136;

    // 0x180185e34: imul rsi, rbp
    rsi = t137;

    // 0x180185e38: xor rbx, r15
    rbx = t138;

    // 0x180185e3b: xor rbx, rsi
    rbx = t139;

    // 0x180185e3e: imul rdi, rbp
    rdi = t140;

    // 0x180185e42: xor rdi, r10
    rdi = t141;

    // 0x180185e45: imul r12, rbp
    r12 = t142;

    // 0x180185e50: neg r12
    r12 = t143;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t144;

    // 0x180185e6c: neg rax
    rax = t145;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t146;

    // 0x180185e88: neg rax
    rax = t147;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t148;

    // 0x180185e9a: neg r13
    r13 = t149;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t150;

    // 0x180185eac: sub rax, r9
    rax = t151;

    // 0x180185eaf: mov r8, r14
    r8 = v7999;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t152;
    *(uint8_t*)0x7fff001fee4e = t153;
    *(uint8_t*)0x7fff001fee4d = t154;
    *(uint8_t*)0x7fff001fee4c = t155;
    *(uint8_t*)0x7fff001fee4b = t156;
    *(uint8_t*)0x7fff001fee4a = t157;
    *(uint8_t*)0x7fff001fee49 = t158;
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
    *(uint8_t*)0x7fff001fee7f = t159;
    *(uint8_t*)0x7fff001fee7e = t160;
    *(uint8_t*)0x7fff001fee7d = t161;
    *(uint8_t*)0x7fff001fee7c = t162;
    *(uint8_t*)0x7fff001fee7b = t163;
    *(uint8_t*)0x7fff001fee7a = t164;
    *(uint8_t*)0x7fff001fee79 = t165;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t166;
    *(uint8_t*)0x7fff001fee26 = t167;
    *(uint8_t*)0x7fff001fee25 = t168;
    *(uint8_t*)0x7fff001fee24 = t169;
    *(uint8_t*)0x7fff001fee23 = t170;
    *(uint8_t*)0x7fff001fee22 = t171;
    *(uint8_t*)0x7fff001fee21 = t172;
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
    *(uint8_t*)0x7fff001feebf = t173;
    *(uint8_t*)0x7fff001feebe = t174;
    *(uint8_t*)0x7fff001feebd = t175;
    *(uint8_t*)0x7fff001feebc = t176;
    *(uint8_t*)0x7fff001feebb = t177;
    *(uint8_t*)0x7fff001feeba = t178;
    *(uint8_t*)0x7fff001feeb9 = t179;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t180;
    *(uint8_t*)0x7fff001feec6 = t181;
    *(uint8_t*)0x7fff001feec5 = t182;
    *(uint8_t*)0x7fff001feec4 = t183;
    *(uint8_t*)0x7fff001feec3 = t184;
    *(uint8_t*)0x7fff001feec2 = t185;
    *(uint8_t*)0x7fff001feec1 = t186;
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
    *(uint8_t*)0x7fff001feee7 = t187;
    *(uint8_t*)0x7fff001feee6 = t188;
    *(uint8_t*)0x7fff001feee5 = t189;
    *(uint8_t*)0x7fff001feee4 = t190;
    *(uint8_t*)0x7fff001feee3 = t191;
    *(uint8_t*)0x7fff001feee2 = t192;
    *(uint8_t*)0x7fff001feee1 = t193;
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
    *(uint8_t*)0x7fff001feeff = t194;
    *(uint8_t*)0x7fff001feefe = t195;
    *(uint8_t*)0x7fff001feefd = t196;
    *(uint8_t*)0x7fff001feefc = t197;
    *(uint8_t*)0x7fff001feefb = t198;
    *(uint8_t*)0x7fff001feefa = t199;
    *(uint8_t*)0x7fff001feef9 = t200;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t201;
    *(uint8_t*)0x7fff001fef0e = t202;
    *(uint8_t*)0x7fff001fef0d = t203;
    *(uint8_t*)0x7fff001fef0c = t204;
    *(uint8_t*)0x7fff001fef0b = t205;
    *(uint8_t*)0x7fff001fef0a = t206;
    *(uint8_t*)0x7fff001fef09 = t207;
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
    *(uint8_t*)0x7fff001fef37 = t208;
    *(uint8_t*)0x7fff001fef36 = t209;
    *(uint8_t*)0x7fff001fef35 = t210;
    *(uint8_t*)0x7fff001fef34 = t211;
    *(uint8_t*)0x7fff001fef33 = t212;
    *(uint8_t*)0x7fff001fef32 = t213;
    *(uint8_t*)0x7fff001fef31 = t214;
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
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t215;
    *(uint8_t*)0x7fff001fef66 = t216;
    *(uint8_t*)0x7fff001fef65 = t217;
    *(uint8_t*)0x7fff001fef64 = t218;
    *(uint8_t*)0x7fff001fef63 = t219;
    *(uint8_t*)0x7fff001fef62 = t220;
    *(uint8_t*)0x7fff001fef61 = t221;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t222;
    *(uint8_t*)0x7fff001fef7e = t223;
    *(uint8_t*)0x7fff001fef7d = t224;
    *(uint8_t*)0x7fff001fef7c = t225;
    *(uint8_t*)0x7fff001fef7b = t226;
    *(uint8_t*)0x7fff001fef7a = t227;
    *(uint8_t*)0x7fff001fef79 = t228;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t229;
    *(uint8_t*)0x7fff001fefbe = t230;
    *(uint8_t*)0x7fff001fefbd = t231;
    *(uint8_t*)0x7fff001fefbc = t232;
    *(uint8_t*)0x7fff001fefbb = t233;
    *(uint8_t*)0x7fff001fefba = t234;
    *(uint8_t*)0x7fff001fefb9 = t235;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f69b6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18177b79f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18177b7b0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c62ac5: push rbp
    *(uint8_t*)0x7fff001fee37 = t229;
    *(uint8_t*)0x7fff001fee36 = t230;
    *(uint8_t*)0x7fff001fee35 = t231;
    *(uint8_t*)0x7fff001fee34 = t232;
    *(uint8_t*)0x7fff001fee33 = t233;
    *(uint8_t*)0x7fff001fee32 = t234;
    *(uint8_t*)0x7fff001fee31 = t235;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c62ad7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xec;
    *(uint8_t*)0x7fff001fedbe = 0x74;
    *(uint8_t*)0x7fff001fedbd = 0x83;
    *(uint8_t*)0x7fff001fedbc = 0x7a;
    *(uint8_t*)0x7fff001fedbb = 0xc2;
    *(uint8_t*)0x7fff001fedba = 0xf4;
    *(uint8_t*)0x7fff001fedb9 = 0xfa;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x180c62ae0: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t236;
    *(uint8_t*)0x7fff001fee1e = t237;
    *(uint8_t*)0x7fff001fee1d = t238;
    *(uint8_t*)0x7fff001fee1c = t239;
    *(uint8_t*)0x7fff001fee1b = t240;
    *(uint8_t*)0x7fff001fee1a = t241;
    *(uint8_t*)0x7fff001fee19 = t242;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x180c62ae9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t243;
    *(uint8_t*)0x7fff001fedc6 = t244;
    *(uint8_t*)0x7fff001fedc5 = t245;
    *(uint8_t*)0x7fff001fedc4 = t246;
    *(uint8_t*)0x7fff001fedc3 = t247;
    *(uint8_t*)0x7fff001fedc2 = t248;
    *(uint8_t*)0x7fff001fedc1 = t249;
    *(uint64_t*)0x7fff001fedc0 = v2820;

    // 0x180c62b16: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6af909a66fb13015;

    // 0x180c62b1c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2863;

    // 0x180c62b2d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6af909a66fb13016;

    // 0x180c62b52: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v2925;

    // 0x180c62b60: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x180c62b6b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t250;
    *(uint8_t*)0x7fff001fee06 = t251;
    *(uint8_t*)0x7fff001fee05 = t252;
    *(uint8_t*)0x7fff001fee04 = t253;
    *(uint8_t*)0x7fff001fee03 = t254;
    *(uint8_t*)0x7fff001fee02 = t255;
    *(uint8_t*)0x7fff001fee01 = t256;
    *(uint64_t*)0x7fff001fee00 = v2969;

    // 0x180c62b76: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t257;
    *(uint8_t*)0x7fff001fed46 = t258;
    *(uint8_t*)0x7fff001fed45 = t259;
    *(uint8_t*)0x7fff001fed44 = t260;
    *(uint8_t*)0x7fff001fed43 = t261;
    *(uint8_t*)0x7fff001fed42 = t262;
    *(uint8_t*)0x7fff001fed41 = t263;
    *(uint64_t*)0x7fff001fed40 = v2982;

    // 0x180c62b8b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t264;
    *(uint8_t*)0x7fff001fed26 = t265;
    *(uint8_t*)0x7fff001fed25 = t266;
    *(uint8_t*)0x7fff001fed24 = t267;
    *(uint8_t*)0x7fff001fed23 = t268;
    *(uint8_t*)0x7fff001fed22 = t269;
    *(uint8_t*)0x7fff001fed21 = t270;
    *(uint64_t*)0x7fff001fed20 = v2997;

    // 0x180c62b99: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t271;
    *(uint8_t*)0x7fff001fee0e = t272;
    *(uint8_t*)0x7fff001fee0d = t273;
    *(uint8_t*)0x7fff001fee0c = t274;
    *(uint8_t*)0x7fff001fee0b = t275;
    *(uint8_t*)0x7fff001fee0a = t276;
    *(uint8_t*)0x7fff001fee09 = t277;
    *(uint64_t*)0x7fff001fee08 = v3010;

    // 0x180c62ba4: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t278;
    *(uint8_t*)0x7fff001fedd6 = t279;
    *(uint8_t*)0x7fff001fedd5 = t280;
    *(uint8_t*)0x7fff001fedd4 = t281;
    *(uint8_t*)0x7fff001fedd3 = t282;
    *(uint8_t*)0x7fff001fedd2 = t283;
    *(uint8_t*)0x7fff001fedd1 = t284;
    *(uint64_t*)0x7fff001fedd0 = v3023;

    // 0x180c62baf: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3036;

    // 0x180c62bba: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t285;
    *(uint8_t*)0x7fff001fedde = t286;
    *(uint8_t*)0x7fff001feddd = t287;
    *(uint8_t*)0x7fff001feddc = t288;
    *(uint8_t*)0x7fff001feddb = t289;
    *(uint8_t*)0x7fff001fedda = t290;
    *(uint8_t*)0x7fff001fedd9 = t291;
    *(uint64_t*)0x7fff001fedd8 = v3049;

    // 0x180c62bcc: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3064;

    // 0x180c62bd7: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t292;
    *(uint8_t*)0x7fff001fed1e = t293;
    *(uint8_t*)0x7fff001fed1d = t294;
    *(uint8_t*)0x7fff001fed1c = t295;
    *(uint8_t*)0x7fff001fed1b = t296;
    *(uint8_t*)0x7fff001fed1a = t297;
    *(uint8_t*)0x7fff001fed19 = t298;
    *(uint64_t*)0x7fff001fed18 = v3077;

    // 0x180c62be8: mov qword ptr [r8 + rdx], rdi
    *(uint8_t*)0x7fff001fedb7 = t299;
    *(uint8_t*)0x7fff001fedb6 = t300;
    *(uint8_t*)0x7fff001fedb5 = t301;
    *(uint8_t*)0x7fff001fedb4 = t302;
    *(uint8_t*)0x7fff001fedb3 = t303;
    *(uint8_t*)0x7fff001fedb2 = t304;
    *(uint8_t*)0x7fff001fedb1 = t305;
    *(uint64_t*)0x7fff001fedb0 = v2995;

    // 0x180c62c20: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001fedb7 = t264;
    *(uint8_t*)0x7fff001fedb6 = t265;
    *(uint8_t*)0x7fff001fedb5 = t266;
    *(uint8_t*)0x7fff001fedb4 = t267;
    *(uint8_t*)0x7fff001fedb3 = t268;
    *(uint8_t*)0x7fff001fedb2 = t269;
    *(uint8_t*)0x7fff001fedb1 = t270;
    *(uint64_t*)0x7fff001fedb0 = v2997;

    // 0x180c62c58: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001fedb7 = t306;
    *(uint8_t*)0x7fff001fedb6 = t307;
    *(uint8_t*)0x7fff001fedb5 = t308;
    *(uint8_t*)0x7fff001fedb4 = t309;
    *(uint8_t*)0x7fff001fedb3 = t310;
    *(uint8_t*)0x7fff001fedb2 = t311;
    *(uint8_t*)0x7fff001fedb1 = t312;
    *(uint64_t*)0x7fff001fedb0 = v3062;

    // 0x180c62c90: mov qword ptr [rsi + rdx], r9
    *(uint64_t*)0x7fff001fedb0 = v3036;

    // 0x180c62cc8: mov qword ptr [rsi + rdx], r10
    *(uint8_t*)0x7fff001fedb7 = t285;
    *(uint8_t*)0x7fff001fedb6 = t286;
    *(uint8_t*)0x7fff001fedb5 = t287;
    *(uint8_t*)0x7fff001fedb4 = t288;
    *(uint8_t*)0x7fff001fedb3 = t289;
    *(uint8_t*)0x7fff001fedb2 = t290;
    *(uint8_t*)0x7fff001fedb1 = t291;
    *(uint64_t*)0x7fff001fedb0 = v3049;

    // 0x180c62d00: mov qword ptr [rsi + rdx], r13
    *(uint8_t*)0x7fff001fedb7 = t236;
    *(uint8_t*)0x7fff001fedb6 = t237;
    *(uint8_t*)0x7fff001fedb5 = t238;
    *(uint8_t*)0x7fff001fedb4 = t239;
    *(uint8_t*)0x7fff001fedb3 = t240;
    *(uint8_t*)0x7fff001fedb2 = t241;
    *(uint8_t*)0x7fff001fedb1 = t242;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x180c62d38: mov qword ptr [rsi + rdx], r11
    *(uint8_t*)0x7fff001fedb7 = t292;
    *(uint8_t*)0x7fff001fedb6 = t293;
    *(uint8_t*)0x7fff001fedb5 = t294;
    *(uint8_t*)0x7fff001fedb4 = t295;
    *(uint8_t*)0x7fff001fedb3 = t296;
    *(uint8_t*)0x7fff001fedb2 = t297;
    *(uint8_t*)0x7fff001fedb1 = t298;
    *(uint64_t*)0x7fff001fedb0 = v3077;

    // 0x180c62d70: mov qword ptr [rsi + rdx], r15
    *(uint8_t*)0x7fff001fedb7 = t278;
    *(uint8_t*)0x7fff001fedb6 = t279;
    *(uint8_t*)0x7fff001fedb5 = t280;
    *(uint8_t*)0x7fff001fedb4 = t281;
    *(uint8_t*)0x7fff001fedb3 = t282;
    *(uint8_t*)0x7fff001fedb2 = t283;
    *(uint8_t*)0x7fff001fedb1 = t284;
    *(uint64_t*)0x7fff001fedb0 = v3023;

    // 0x180c62d9b: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2833;

    // 0x180c62daf: movzx eax, byte ptr [rsi + rdx]
    *(bytes<0>*)<sym> = t313;

    // 0x180c62db3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t314;
    *(uint8_t*)0x7fff001fed2e = t315;
    *(uint8_t*)0x7fff001fed2d = t316;
    *(uint8_t*)0x7fff001fed2c = t317;
    *(uint8_t*)0x7fff001fed2b = t318;
    *(uint8_t*)0x7fff001fed2a = t319;
    *(uint8_t*)0x7fff001fed29 = t320;
    *(uint64_t*)0x7fff001fed28 = v3600;

    // 0x180c62e05: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001fedb0 = v3669;

    // 0x180c62e16: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2835;

    // 0x180c62e46: mov qword ptr [rdx + rdi], rcx
    *(uint64_t*)0x7fff001fedb0 = v3650;

    // 0x180c62e53: mov esi, edx
    *(bytes<0>*)<sym> = t321;

    // 0x180c62e55: and esi, eax
    *(bytes<0>*)<sym> = t322;

    // 0x180c62e57: lea edi, [rdx + 0x10]
    *(bytes<0>*)<sym> = t323;

    // 0x180c62e5a: and edi, eax
    *(bytes<0>*)<sym> = t324;

    // 0x180c62e66: mov edx, ecx
    *(bytes<0>*)<sym> = t325;

    // 0x180c62e68: and edx, eax
    *(bytes<0>*)<sym> = t326;

    // 0x180c62e6a: cmp edi, esi
    *(bytes<0>*)<sym> = t327;

    // 0x180c62e6c: mov r8d, ecx
    *(bytes<0>*)<sym> = t325;

    // 0x180c62e6f: adc r8d, 0
    *(bytes<0>*)<sym> = t328;

    // 0x180c62e7d: and ebx, eax
    *(bytes<0>*)<sym> = t329;

    // 0x180c62e89: cmp ebx, edx
    *(bytes<0>*)<sym> = t330;

    // 0x180c62e8b: mov ebx, r8d
    *(bytes<0>*)<sym> = t331;

    // 0x180c62e91: movzx r9d, bl
    *(bytes<0>*)<sym> = t332;
    *(bytes<0>*)<sym> = t333;

    // 0x180c62ecd: mov qword ptr [r9 + rdi], r10
    *(uint8_t*)0x7fff001fedb7 = 0x6b;
    *(uint8_t*)0x7fff001fedb6 = 0xd9;
    *(uint8_t*)0x7fff001fedb5 = 0x74;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x4c;
    *(uint8_t*)0x7fff001fedb2 = 0x72;
    *(uint8_t*)0x7fff001fedb1 = 0xfd;
    *(uint64_t*)0x7fff001fedb0 = v3927;

    // 0x180c62ed1: lea edi, [r15 + 0x18]
    *(bytes<0>*)<sym> = t334;

    // 0x180c62ed8: and edi, eax
    *(bytes<0>*)<sym> = t335;

    // 0x180c62eda: cmp edi, esi
    *(bytes<0>*)<sym> = t336;

    // 0x180c62edc: adc ecx, 0
    *(bytes<0>*)<sym> = t337;

    // 0x180c62ee8: and esi, eax
    *(bytes<0>*)<sym> = t338;

    // 0x180c62eea: cmp esi, edx
    *(bytes<0>*)<sym> = t339;

    // 0x180c62ef0: movzx ecx, r8b
    *(bytes<0>*)<sym> = t340;
    *(bytes<0>*)<sym> = t341;

    // 0x180c63031: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180c6303e: test r9d, r9d
    *(bytes<0>*)<sym> = 0x1345ffd;

    // 0x180c63050: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c63150: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4828;

    // 0x180c63168: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t342;
    *(uint8_t*)0x7fff001fed5e = t343;
    *(uint8_t*)0x7fff001fed5d = t344;
    *(uint8_t*)0x7fff001fed5c = t345;
    *(uint8_t*)0x7fff001fed5b = t346;
    *(uint8_t*)0x7fff001fed5a = t347;
    *(uint8_t*)0x7fff001fed59 = t348;
    *(uint64_t*)0x7fff001fed58 = v4863;

    // 0x180c63173: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t349;
    *(uint8_t*)0x7fff001fed66 = t350;
    *(uint8_t*)0x7fff001fed65 = t351;
    *(uint8_t*)0x7fff001fed64 = t352;
    *(uint8_t*)0x7fff001fed63 = t353;
    *(uint8_t*)0x7fff001fed62 = t354;
    *(uint8_t*)0x7fff001fed61 = t355;
    *(uint64_t*)0x7fff001fed60 = v4882;

    // 0x180c6317d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x4e;
    *(uint8_t*)0x7fff001fed4e = 0x73;
    *(uint8_t*)0x7fff001fed4d = 0x2b;
    *(uint8_t*)0x7fff001fed4c = 0x76;
    *(uint8_t*)0x7fff001fed4b = 0xf;
    *(uint8_t*)0x7fff001fed4a = 0xd0;
    *(uint8_t*)0x7fff001fed49 = 0xc7;
    *(uint64_t*)0x7fff001fed48 = v4897;

    // 0x180c631d0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9f71bc3ddbba4e5f;

    // 0x180c631dd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5011;

    // 0x180c6324b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5141;

    // 0x180c63275: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5196;

    // 0x180c632c1: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5285;

    // 0x180c63311: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x74cd0d01ea67d545;

    // 0x180c63318: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5398;

    // 0x180c6335b: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xa7;
    *(uint8_t*)0x7fff001fed76 = 0x63;
    *(uint8_t*)0x7fff001fed75 = 0x62;
    *(uint8_t*)0x7fff001fed74 = 0x64;
    *(uint8_t*)0x7fff001fed73 = 0x1f;
    *(uint8_t*)0x7fff001fed72 = 0xfc;
    *(uint8_t*)0x7fff001fed71 = 0x46;
    *(uint64_t*)0x7fff001fed70 = v5475;

    // 0x180c6338a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x13e73b53069a170a;

    // 0x180c6349a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x14c321efd9f0a220;

    // 0x180c634d9: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0xce;
    *(uint8_t*)0x7fff001fed8e = 0xeb;
    *(uint8_t*)0x7fff001fed8d = 0x65;
    *(uint8_t*)0x7fff001fed8c = 0xd3;
    *(uint8_t*)0x7fff001fed8b = 0x57;
    *(uint8_t*)0x7fff001fed8a = 0x51;
    *(uint8_t*)0x7fff001fed89 = 0xa2;
    *(uint64_t*)0x7fff001fed88 = v5914;

    // 0x180c6350a: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x60;
    *(uint8_t*)0x7fff001fed9e = 0x58;
    *(uint8_t*)0x7fff001fed9d = 0x8;
    *(uint8_t*)0x7fff001fed9c = 0x83;
    *(uint8_t*)0x7fff001fed9b = 0xd3;
    *(uint8_t*)0x7fff001fed9a = 0xbc;
    *(uint8_t*)0x7fff001fed99 = 0x15;
    *(uint64_t*)0x7fff001fed98 = v5996;

    // 0x180c63552: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v6059;

    // 0x180c63560: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6090;

    // 0x180c6356d: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5457;

    // 0x180c6358b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t356;
    *(uint8_t*)0x7fff001fee16 = t357;
    *(uint8_t*)0x7fff001fee15 = t358;
    *(uint8_t*)0x7fff001fee14 = t359;
    *(uint8_t*)0x7fff001fee13 = t360;
    *(uint8_t*)0x7fff001fee12 = t361;
    *(uint8_t*)0x7fff001fee11 = t362;
    *(uint64_t*)0x7fff001fee10 = v6158;

    // 0x180c635c7: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5757;

    // 0x180c635db: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5896;

    // 0x180c63608: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t363;
    *(uint8_t*)0x7fff001fedfe = t364;
    *(uint8_t*)0x7fff001fedfd = t365;
    *(uint8_t*)0x7fff001fedfc = t366;
    *(uint8_t*)0x7fff001fedfb = t367;
    *(uint8_t*)0x7fff001fedfa = t368;
    *(uint8_t*)0x7fff001fedf9 = t369;
    *(uint64_t*)0x7fff001fedf8 = v6333;

    // 0x180c6362e: mov ecx, eax
    *(bytes<0>*)<sym> = t370;

    // 0x180c63630: shr ecx, 3
    *(bytes<0>*)<sym> = t371;

    // 0x180c63636: shl ecx, 0x1c
    *(bytes<0>*)<sym> = t372;

    // 0x180c6363c: and eax, 7
    *(bytes<0>*)<sym> = t373;

    // 0x180c6363f: shl eax, 0x19
    *(bytes<0>*)<sym> = t374;

    // 0x180c63642: or eax, ecx
    *(bytes<0>*)<sym> = t375;

    // 0x180c63644: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t376;

    // 0x180c63648: and eax, r13d
    *(bytes<0>*)<sym> = t377;

    // 0x180c6364e: sub edi, eax
    *(bytes<0>*)<sym> = t378;

    // 0x180c6365b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6490;

    // 0x180c6366a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6517;

    // 0x180c63675: mov ebx, r13d
    *(bytes<0>*)<sym> = t379;

    // 0x180c6367d: and ebx, eax
    *(bytes<0>*)<sym> = t380;

    // 0x180c63683: mov ecx, edx
    *(bytes<0>*)<sym> = t381;

    // 0x180c63685: shl ecx, 0x19
    *(bytes<0>*)<sym> = t382;

    // 0x180c6368d: and r14d, esi
    *(bytes<0>*)<sym> = t383;

    // 0x180c63690: or r14d, ecx
    *(bytes<0>*)<sym> = t384;

    // 0x180c63693: and ecx, 0xe000000
    *(bytes<0>*)<sym> = t385;

    // 0x180c63699: and r14d, 0xfffffff
    *(bytes<0>*)<sym> = t386;

    // 0x180c636a0: and r11d, eax
    *(bytes<0>*)<sym> = t387;

    // 0x180c636a3: and edi, eax
    *(bytes<0>*)<sym> = t388;

    // 0x180c636ac: mov r8d, esi
    *(bytes<0>*)<sym> = t389;

    // 0x180c636af: and r8d, eax
    *(bytes<0>*)<sym> = t390;

    // 0x180c636b2: mov dword ptr [rbp - 0x18], r8d
    *(uint8_t*)0x7fff001fee1b = t391;
    *(uint8_t*)0x7fff001fee1a = t392;
    *(uint8_t*)0x7fff001fee19 = t393;
    *(uint32_t*)0x7fff001fee18 = v6640;

    // 0x180c636bf: cmp ebx, r11d
    *(bytes<0>*)<sym> = t394;

    // 0x180c636c6: shr edx, 3
    *(bytes<0>*)<sym> = t395;

    // 0x180c636ce: and edx, eax
    *(bytes<0>*)<sym> = t396;

    // 0x180c636d3: shr ebx, 1
    *(bytes<0>*)<sym> = t397;

    // 0x180c636d5: cmp r14d, ecx
    *(bytes<0>*)<sym> = t398;

    // 0x180c636d8: adc edx, 0
    *(bytes<0>*)<sym> = t399;

    // 0x180c636de: shl r14d, 0x1b
    *(bytes<0>*)<sym> = t400;

    // 0x180c636e2: or r14d, ebx
    *(bytes<0>*)<sym> = t401;

    // 0x180c636e5: lea eax, [r8 + rsi]
    *(bytes<0>*)<sym> = t402;

    // 0x180c636e9: add eax, r14d
    *(bytes<0>*)<sym> = t403;

    // 0x180c636ee: and ebx, r12d
    *(bytes<0>*)<sym> = t404;

    // 0x180c636f3: cmp edi, r11d
    *(bytes<0>*)<sym> = t405;

    // 0x180c636f9: and esi, r14d
    *(bytes<0>*)<sym> = t406;

    // 0x180c636fc: add esi, ecx
    *(bytes<0>*)<sym> = t407;

    // 0x180c636fe: sub eax, esi
    *(bytes<0>*)<sym> = t408;

    // 0x180c63700: and r12d, eax
    *(bytes<0>*)<sym> = t409;

    // 0x180c6370e: shr edx, 2
    *(bytes<0>*)<sym> = t410;

    // 0x180c63716: cmp dword ptr [rbp - 0x18], ebx
    *(bytes<0>*)<sym> = t411;

    // 0x180c6371d: add r14d, r8d
    *(bytes<0>*)<sym> = t412;

    // 0x180c63720: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = t413;

    // 0x180c63731: cmp r12d, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x180c63766: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x3f;
    *(uint8_t*)0x7fff001fee46 = 0xce;
    *(uint8_t*)0x7fff001fee45 = 0x60;
    *(uint8_t*)0x7fff001fee44 = 0xd8;
    *(uint8_t*)0x7fff001fee43 = 0x32;
    *(uint8_t*)0x7fff001fee42 = 0xe7;
    *(uint8_t*)0x7fff001fee41 = 0xbc;
    *(uint64_t*)0x7fff001fee40 = v6908;

    // 0x180c6376a: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t415;
    *(uint8_t*)0x7fff001fee4e = t416;
    *(uint8_t*)0x7fff001fee4d = t417;
    *(uint8_t*)0x7fff001fee4c = t418;
    *(uint8_t*)0x7fff001fee4b = t419;
    *(uint8_t*)0x7fff001fee4a = t420;
    *(uint8_t*)0x7fff001fee49 = t421;
    *(uint64_t*)0x7fff001fee48 = v6539;

    // 0x180c63773: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t422;
    *(uint8_t*)0x7fff001fee7e = t423;
    *(uint8_t*)0x7fff001fee7d = t424;
    *(uint8_t*)0x7fff001fee7c = t425;
    *(uint8_t*)0x7fff001fee7b = t426;
    *(uint8_t*)0x7fff001fee7a = t427;
    *(uint8_t*)0x7fff001fee79 = t428;
    *(uint64_t*)0x7fff001fee78 = v6934;

    // 0x180c63778: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t429;
    *(uint8_t*)0x7fff001feebe = t430;
    *(uint8_t*)0x7fff001feebd = t431;
    *(uint8_t*)0x7fff001feebc = t432;
    *(uint8_t*)0x7fff001feebb = t433;
    *(uint8_t*)0x7fff001feeba = t434;
    *(uint8_t*)0x7fff001feeb9 = t435;
    *(uint64_t*)0x7fff001feeb8 = v6303;

    // 0x180c6377d: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t436;
    *(uint8_t*)0x7fff001feec6 = t437;
    *(uint8_t*)0x7fff001feec5 = t438;
    *(uint8_t*)0x7fff001feec4 = t439;
    *(uint8_t*)0x7fff001feec3 = t440;
    *(uint8_t*)0x7fff001feec2 = t441;
    *(uint8_t*)0x7fff001feec1 = t442;
    *(uint64_t*)0x7fff001feec0 = v6401;

    // 0x180c63789: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t443;

    // 0x180c637b0: movzx eax, dl
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x180c637e8: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t446;
    *(uint8_t*)0x7fff001feefe = t447;
    *(uint8_t*)0x7fff001feefd = t448;
    *(uint8_t*)0x7fff001feefc = t449;
    *(uint8_t*)0x7fff001feefb = t450;
    *(uint8_t*)0x7fff001feefa = t451;
    *(uint8_t*)0x7fff001feef9 = t452;
    *(uint64_t*)0x7fff001feef8 = v7079;

    // 0x180c63834: mov qword ptr [r12 + 0xc0], rcx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7136;

    // 0x180c6387e: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t453;
    *(uint8_t*)0x7fff001fef36 = t454;
    *(uint8_t*)0x7fff001fef35 = t455;
    *(uint8_t*)0x7fff001fef34 = t456;
    *(uint8_t*)0x7fff001fef33 = t457;
    *(uint8_t*)0x7fff001fef32 = t458;
    *(uint8_t*)0x7fff001fef31 = t459;
    *(uint64_t*)0x7fff001fef30 = v7198;

    // 0x180c638cf: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t460;
    *(uint8_t*)0x7fff001fef66 = t461;
    *(uint8_t*)0x7fff001fef65 = t462;
    *(uint8_t*)0x7fff001fef64 = t463;
    *(uint8_t*)0x7fff001fef63 = t464;
    *(uint8_t*)0x7fff001fef62 = t465;
    *(uint8_t*)0x7fff001fef61 = t466;
    *(uint64_t*)0x7fff001fef60 = v7302;

    // 0x180c638fa: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7365;

    // 0x180c63933: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t467;
    *(uint8_t*)0x7fff001fefbe = t468;
    *(uint8_t*)0x7fff001fefbd = t469;
    *(uint8_t*)0x7fff001fefbc = t470;
    *(uint8_t*)0x7fff001fefbb = t471;
    *(uint8_t*)0x7fff001fefba = t472;
    *(uint8_t*)0x7fff001fefb9 = t473;
    *(uint64_t*)0x7fff001fefb8 = v7410;

    // 0x180c639a7: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7529;

    // 0x1803c0030: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = 0x1803c0035;

    // 0x1803c003d: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = 0x1803c0042;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t474;
    *(uint8_t*)0x7fff001feff6 = t475;
    *(uint8_t*)0x7fff001feff5 = t476;
    *(uint8_t*)0x7fff001feff4 = t477;
    *(uint8_t*)0x7fff001feff3 = t478;
    *(uint8_t*)0x7fff001feff2 = t479;
    *(uint8_t*)0x7fff001feff1 = t480;
    *(uint64_t*)0x7fff001feff0 = v7736;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t481;
    *(uint8_t*)0x7fff001fefee = t482;
    *(uint8_t*)0x7fff001fefed = t483;
    *(uint8_t*)0x7fff001fefec = t484;
    *(uint8_t*)0x7fff001fefeb = t485;
    *(uint8_t*)0x7fff001fefea = t486;
    *(uint8_t*)0x7fff001fefe9 = t487;
    *(uint64_t*)0x7fff001fefe8 = v7740;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t488;
    *(uint8_t*)0x7fff001fefe6 = t489;
    *(uint8_t*)0x7fff001fefe5 = t490;
    *(uint8_t*)0x7fff001fefe4 = t491;
    *(uint8_t*)0x7fff001fefe3 = t492;
    *(uint8_t*)0x7fff001fefe2 = t493;
    *(uint8_t*)0x7fff001fefe1 = t494;
    *(uint64_t*)0x7fff001fefe0 = v7760;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7750;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t495;
    *(uint8_t*)0x7fff001fefd6 = t496;
    *(uint8_t*)0x7fff001fefd5 = t497;
    *(uint8_t*)0x7fff001fefd4 = t498;
    *(uint8_t*)0x7fff001fefd3 = t499;
    *(uint8_t*)0x7fff001fefd2 = t500;
    *(uint8_t*)0x7fff001fefd1 = t501;
    *(uint64_t*)0x7fff001fefd0 = v7756;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t502;
    *(uint8_t*)0x7fff001fefce = t503;
    *(uint8_t*)0x7fff001fefcd = t504;
    *(uint8_t*)0x7fff001fefcc = t505;
    *(uint8_t*)0x7fff001fefcb = t506;
    *(uint8_t*)0x7fff001fefca = t507;
    *(uint8_t*)0x7fff001fefc9 = t508;
    *(uint64_t*)0x7fff001fefc8 = v7714;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t509;
    *(uint8_t*)0x7fff001fefc6 = t510;
    *(uint8_t*)0x7fff001fefc5 = t511;
    *(uint8_t*)0x7fff001fefc4 = t512;
    *(uint8_t*)0x7fff001fefc3 = t513;
    *(uint8_t*)0x7fff001fefc2 = t514;
    *(uint8_t*)0x7fff001fefc1 = t515;
    *(uint64_t*)0x7fff001fefc0 = v7770;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t516;
    *(uint8_t*)0x7fff001fefbe = t517;
    *(uint8_t*)0x7fff001fefbd = t518;
    *(uint8_t*)0x7fff001fefbc = t519;
    *(uint8_t*)0x7fff001fefbb = t520;
    *(uint8_t*)0x7fff001fefba = t521;
    *(uint8_t*)0x7fff001fefb9 = t522;
    *(uint64_t*)0x7fff001fefb8 = v7748;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v7898;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t523;
    *(uint8_t*)0x7fff001fef9e = t524;
    *(uint8_t*)0x7fff001fef9d = t525;
    *(uint8_t*)0x7fff001fef9c = t526;
    *(uint8_t*)0x7fff001fef9b = t527;
    *(uint8_t*)0x7fff001fef9a = t528;
    *(uint8_t*)0x7fff001fef99 = t529;
    *(uint64_t*)0x7fff001fef98 = v7898;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xd019f262c5cd8a6d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t530;
    *(uint8_t*)0xd019f262c5cd8a6d = t530;

    // 0xd019f262c5cd8a6f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t531;
    *(uint8_t*)0xd019f262c5cd8a6d = t531;

    // 0xd019f262c5cd8a71: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t532;
    *(uint8_t*)0xd019f262c5cd8a6d = t532;

    // 0xd019f262c5cd8a73: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t533;
    *(uint8_t*)0xd019f262c5cd8a6d = t533;

    // 0xd019f262c5cd8a75: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t534;
    *(uint8_t*)0xd019f262c5cd8a6d = t534;

    // 0xd019f262c5cd8a77: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t535;
    *(uint8_t*)0xd019f262c5cd8a6d = t535;

    // 0xd019f262c5cd8a79: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t536;
    *(uint8_t*)0xd019f262c5cd8a6d = t536;

    // 0xd019f262c5cd8a7b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t537;
    *(uint8_t*)0xd019f262c5cd8a6d = t537;

    // 0xd019f262c5cd8a7d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t538;
    *(uint8_t*)0xd019f262c5cd8a6d = t538;

    // 0xd019f262c5cd8a7f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t539;
    *(uint8_t*)0xd019f262c5cd8a6d = t539;

    // 0xd019f262c5cd8a81: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t540;
    *(uint8_t*)0xd019f262c5cd8a6d = t540;

    // 0xd019f262c5cd8a83: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t541;
    *(uint8_t*)0xd019f262c5cd8a6d = t541;

    // 0xd019f262c5cd8a85: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t542;
    *(uint8_t*)0xd019f262c5cd8a6d = t542;

    // 0xd019f262c5cd8a87: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t543;
    *(uint8_t*)0xd019f262c5cd8a6d = t543;

    // 0xd019f262c5cd8a89: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t544;
    *(uint8_t*)0xd019f262c5cd8a6d = t544;

    // 0xd019f262c5cd8a8b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t545;
    *(uint8_t*)0xd019f262c5cd8a6d = t545;

    // 0xd019f262c5cd8a8d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t546;
    *(uint8_t*)0xd019f262c5cd8a6d = t546;

    // 0xd019f262c5cd8a8f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t547;
    *(uint8_t*)0xd019f262c5cd8a6d = t547;

    // 0xd019f262c5cd8a91: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t548;
    *(uint8_t*)0xd019f262c5cd8a6d = t548;

    // 0xd019f262c5cd8a93: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t549;
    *(uint8_t*)0xd019f262c5cd8a6d = t549;

    // 0xd019f262c5cd8a95: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t550;
    *(uint8_t*)0xd019f262c5cd8a6d = t550;

    // 0xd019f262c5cd8a97: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t551;
    *(uint8_t*)0xd019f262c5cd8a6d = t551;

    // 0xd019f262c5cd8a99: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t552;
    *(uint8_t*)0xd019f262c5cd8a6d = t552;

    // 0xd019f262c5cd8a9b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t553;
    *(uint8_t*)0xd019f262c5cd8a6d = t553;

    // 0xd019f262c5cd8a9d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t554;
    *(uint8_t*)0xd019f262c5cd8a6d = t554;

    // 0xd019f262c5cd8a9f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t555;
    *(uint8_t*)0xd019f262c5cd8a6d = t555;

    // 0xd019f262c5cd8aa1: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t556;
    *(uint8_t*)0xd019f262c5cd8a6d = t556;

    // 0xd019f262c5cd8aa3: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t557;
    *(uint8_t*)0xd019f262c5cd8a6d = t557;

    // 0xd019f262c5cd8aa5: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t558;
    *(uint8_t*)0xd019f262c5cd8a6d = t558;

    // 0xd019f262c5cd8aa7: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t559;
    *(uint8_t*)0xd019f262c5cd8a6d = t559;

    // 0xd019f262c5cd8aa9: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t560;
    *(uint8_t*)0xd019f262c5cd8a6d = t560;

    // 0xd019f262c5cd8aab: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t561;
    *(uint8_t*)0xd019f262c5cd8a6d = t561;

    // 0xd019f262c5cd8aad: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t562;
    *(uint8_t*)0xd019f262c5cd8a6d = t562;

    // 0xd019f262c5cd8aaf: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t563;
    *(uint8_t*)0xd019f262c5cd8a6d = t563;

    // 0xd019f262c5cd8ab1: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t564;
    *(uint8_t*)0xd019f262c5cd8a6d = t564;

    // 0xd019f262c5cd8ab3: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t565;
    *(uint8_t*)0xd019f262c5cd8a6d = t565;

    // 0xd019f262c5cd8ab5: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t566;
    *(uint8_t*)0xd019f262c5cd8a6d = t566;

    // 0xd019f262c5cd8ab7: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t567;
    *(uint8_t*)0xd019f262c5cd8a6d = t567;

    // 0xd019f262c5cd8ab9: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t568;
    *(uint8_t*)0xd019f262c5cd8a6d = t568;

    // 0xd019f262c5cd8abb: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t569;
    *(uint8_t*)0xd019f262c5cd8a6d = t569;

    // 0xd019f262c5cd8abd: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t570;
    *(uint8_t*)0xd019f262c5cd8a6d = t570;

    // 0xd019f262c5cd8abf: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t571;
    *(uint8_t*)0xd019f262c5cd8a6d = t571;

    // 0xd019f262c5cd8ac1: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t572;
    *(uint8_t*)0xd019f262c5cd8a6d = t572;
```
