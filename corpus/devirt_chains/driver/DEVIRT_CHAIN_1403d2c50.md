# Devirtualized pseudocode — chain driver_1403d2c50

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d2c50` |
| seed | `0xff7039db1220a275` |
| insns_emulated | `3825` |
| expected_insns | `1187` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18641a7b6c146c6b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1117 |
| raw mem_writes | 6651 |
| stmts after lifting | 2754 |
| constant-only writes before fold | 1471 |
| constant-only writes after fold  | 1471 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 806 |
| CSE duplicate RHS avoided | 99 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xadbc0fa3cdf2123f
   rdx = 0x18641a7b6c145881
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x18641a7b6c146c6d
```

## CSE common sub-expressions

```
    t1 = (v4687 ^ v4672)
    t2 = (v4689 * v4672)
    t3 = (v4700 >> 0x3c)
    t4 = (v4709 >> 0x20)
    t5 = (v4711 >> (zext<64>(extract<7:0>(v4702)) & 0x3f))
    t6 = (v4718 ^ v4696)
    t7 = (v4754 * v4672)
    t8 = (v4767 ^ v4765)
    t9 = (v4771 * v4765)
   t10 = (v4782 >> 0x3c)
   t11 = (v4791 >> 0x20)
   t12 = (v4793 >> (zext<64>(extract<7:0>(v4784)) & 0x3f))
   t13 = (v4800 ^ v4778)
   t14 = (v4807 * v4765)
   t15 = (v4814 ^ v4761)
   t16 = (v4827 ^ v4825)
   t17 = (v4829 * v4825)
   t18 = (v4840 >> 0x3c)
   t19 = (v4849 >> 0x20)
   t20 = (v4851 >> (zext<64>(extract<7:0>(v4842)) & 0x3f))
   t21 = (v4865 + v4818)
   t22 = (v4858 ^ v4836)
   t23 = (v4875 * v4825)
   t24 = (v4882 ^ v4761)
   t25 = (v4895 ^ v4893)
   t26 = (v4897 * v4893)
   t27 = (v4908 >> 0x3c)
   t28 = (v4917 >> 0x20)
   t29 = (v4919 >> (zext<64>(extract<7:0>(v4910)) & 0x3f))
   t30 = (v4933 ^ v4886)
   t31 = (v4926 ^ v4904)
   t32 = (v4942 * v4893)
   t33 = (v4949 ^ v4761)
   t34 = (v4960 ^ v4953)
   t35 = (v4962 | v4935)
   t36 = concat(0x0, ((v4998 == 1) ? 0x1 : 0x0))
   t37 = (v5004 ^ v5002)
   t38 = (v5006 * v5002)
   t39 = (v5017 >> 0x3c)
   t40 = (v5026 >> 0x20)
   t41 = (v5028 >> (zext<64>(extract<7:0>(v5019)) & 0x3f))
   t42 = (v5035 ^ v5013)
   t43 = (v5059 * v5002)
   t44 = (v5066 ^ v4761)
   t45 = concat(0x0, ((v5092 == 1) ? 0x1 : 0x0))
   t46 = (v5102 ^ v5098)
   t47 = (v5104 * v5098)
   t48 = (v5115 >> 0x3c)
   t49 = (v5124 >> 0x20)
   t50 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
   t51 = zext<?>(v5140)
   t52 = (v5133 ^ v5111)
   t53 = (v5161 * v5098)
   t54 = (v5174 ^ v5172)
   t55 = (v5176 * v5172)
   t56 = (v5187 >> 0x3c)
   t57 = (v5196 >> 0x20)
   t58 = (v5198 >> (zext<64>(extract<7:0>(v5189)) & 0x3f))
   t59 = (v5205 ^ v5183)
   t60 = (v5212 * v5172)
   t61 = (v5168 ^ v5219)
   t62 = (v5230 ^ v5223)
   t63 = (v5241 ^ v5239)
   t64 = (v5243 * v5239)
   t65 = (v5254 >> 0x3c)
   t66 = (v5263 >> 0x20)
   t67 = (v5265 >> (zext<64>(extract<7:0>(v5256)) & 0x3f))
   t68 = (v5272 ^ v5250)
   t69 = (v5279 * v5239)
   t70 = (v5286 ^ v5219)
   t71 = (v5299 ^ v5297)
   t72 = (v5301 * v5297)
   t73 = (v5312 >> 0x3c)
   t74 = (v5321 >> 0x20)
   t75 = (v5323 >> (zext<64>(extract<7:0>(v5314)) & 0x3f))
   t76 = (v5337 ^ v5290)
   t77 = (v5339 | v5232)
   t78 = (v5330 ^ v5308)
   t79 = (v5353 * v5297)
   t80 = (v5360 ^ v5219)
   t81 = (v5371 ^ v5364)
   t82 = (v4867 * v5148)
   t83 = (v5393 - v5380)
   t84 = (v5373 | v5346)
   t85 = concat(0x0, ((v5425 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5435)
   t87 = (v5458 ^ v5456)
   t88 = (v5460 * v5456)
   t89 = (v5471 >> 0x3c)
   t90 = (v5480 >> 0x20)
   t91 = (v5482 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
   t92 = (v5489 ^ v5467)
   t93 = (v5496 * v5456)
   t94 = (v5503 ^ v5219)
   t95 = (v5416 + v5380)
   t96 = (v5533 - v5525)
   t97 = (v5543 + v5535)
   t98 = (v5545 * v5443)
   t99 = (v5553 + v5525)
  t100 = -(v5765)
  t101 = (v5775 - v5599)
  t102 = (v6123 - v5798)
  t103 = (v6135 + v6125)
  t104 = (v5767 - v6155)
  t105 = (v6182 + v6174)
  t106 = (v6621 + v6603)
  t107 = (v6645 + v6637)
  t108 = (v5599 + v2792)
  t109 = (v6655 + v6155)
  t110 = (v6679 + v6671)
  t111 = zext<?>(v6714)
  t112 = zext<?>(v6717)
  t113 = zext<?>(v6725)
  t114 = zext<?>(v6736)
  t115 = zext<?>(v6741)
  t116 = zext<?>(v6749)
  t117 = zext<?>(v6758)
  t118 = zext<?>(v6761)
  t119 = zext<?>(v6770)
  t120 = (v6778 >> 0x15)
  t121 = (v6787 >> 0x14)
  t122 = zext<?>(v6798)
  t123 = concat(0x0, ((v6815 == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, (((~(v6832) & ~(v6836)) == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v6857)
  t126 = zext<?>(v6866)
  t127 = zext<?>(v6878)
  t128 = zext<?>(v6883)
  t129 = zext<?>(v6892)
  t130 = (v6893 << 0x15)
  t131 = (v6903 | v6771)
  t132 = zext<?>(v6919)
  t133 = zext<?>(v6927)
  t134 = (v6939 >> 0x2a)
  t135 = (v6937 >> 0x29)
  t136 = zext<?>(v6955)
  t137 = concat(0x0, ((v6975 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v6979)
  t139 = zext<?>(v6982)
  t140 = concat(0x0, ((v6999 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v7007)
  t142 = concat(0x0, (((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v7046)
  t144 = concat(0x0, ((v7053 == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v7057)
  t146 = zext<?>(v7066)
  t147 = zext<?>(v7069)
  t148 = zext<?>(v7077)
  t149 = zext<?>(v7087)
  t150 = zext<?>(v7098)
  t151 = zext<?>(v7106)
  t152 = zext<?>(v7115)
  t153 = zext<?>(v7126)
  t154 = (v7134 & v6910)
  t155 = (v7116 << 0x2a)
  t156 = (v7136 | v7143)
  t157 = (v7159 >> 0x3f)
  t158 = (v7168 >> 0x3e)
  t159 = zext<?>(v7177)
  t160 = concat(0x0, (((v6975 == 1) ? 0x1 : 0x0) & v6873))
  t161 = concat(0x0, (((v6999 == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6873)))
  t162 = concat(extract<63:8>(v7143), ((v7204 == 1) ? 0x1 : 0x0))
  t163 = concat(extract<63:8>(v7143), (((v7204 == 1) ? 0x1 : 0x0) & (((v6999 == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6873))))
  t164 = concat(0x0, ((v7219 == 1) ? 0x1 : 0x0))
  t165 = concat(0x0, (((v7219 == 1) ? 0x1 : 0x0) | (((v7204 == 1) ? 0x1 : 0x0) & (((v6999 == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6873)))))
  t166 = concat(0x0, ((((v7219 == 1) ? 0x1 : 0x0) | (((v7204 == 1) ? 0x1 : 0x0) & (((v6999 == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6873)))) ^ extract<7:0>(v7177)))
  t167 = concat(0x0, (((v7053 == 1) ? 0x1 : 0x0) & v7043))
  t168 = concat(0x0, ((((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0) | (((v7053 == 1) ? 0x1 : 0x0) & v7043)))
  t169 = zext<?>(v7255)
  t170 = concat(extract<63:8>(v7143), ((v7262 == 1) ? 0x1 : 0x0))
  t171 = concat(extract<63:8>(v7143), (((v7262 == 1) ? 0x1 : 0x0) & ((((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0) | (((v7053 == 1) ? 0x1 : 0x0) & v7043))))
  t172 = concat(0x12c3, (((~(v7275) & ~(v7279)) == 1) ? 0x1 : 0x0))
  t173 = concat(0x12c3, ((((~(v7275) & ~(v7279)) == 1) ? 0x1 : 0x0) | (((v7262 == 1) ? 0x1 : 0x0) & ((((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0) | (((v7053 == 1) ? 0x1 : 0x0) & v7043)))))
  t174 = concat(0x12c3, (((((~(v7275) & ~(v7279)) == 1) ? 0x1 : 0x0) | (((v7262 == 1) ? 0x1 : 0x0) & ((((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0) | (((v7053 == 1) ? 0x1 : 0x0) & v7043)))) ^ ((((v7219 == 1) ? 0x1 : 0x0) | (((v7204 == 1) ? 0x1 : 0x0) & (((v6999 == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6873)))) ^ extract<7:0>(v7177))))
  t175 = zext<?>(v7298)
  t176 = (v7299 << 0x3f)
  t177 = ((extract<0:0>((v7308 >> 0x3f)) == 0) ? v7308 : (v7308 & (v7308 - 0x8000000000000000)))
  t178 = (v7311 | v7301)
  t179 = (v7331 | v7333)
  t180 = (v7342 - v7313)
  t181 = (v7352 * v7335)
  t182 = (v7354 + v7313)
  t183 = (v7362 - v7360)
  t184 = (v7360 + v7374)
  t185 = (v7374 + v7354)
  t186 = (v7344 - v7386)
  t187 = (v7553 - v7408)
  t188 = (v7562 - v7408)
  t189 = (v7662 + v5507)
  t190 = (v7664 * v7333)
  t191 = (v7672 + v7680)
  t192 = (v7738 - v7731)
  t193 = (v7740 + v7761)
  t194 = (v7763 * v7358)
  t195 = (v7761 - v7767)
  t196 = (v7779 + v7771)
  t197 = (v7792 - v7748)
  t198 = (v7740 + v7771)
  t199 = (v7823 - v7808)
  t200 = (v7913 - v7688)
  t201 = (v7938 * v5141)
  t202 = (v7944 + v7940)
  t203 = (v7946 * v7358)
  t204 = (v7940 - v7954)
  t205 = (v7988 + v7980)
  t206 = (v7980 - v7998)
  t207 = (v8021 + v8013)
  t208 = concat(extract<63:8>(v7954), 0x0)
  t209 = concat(0x0, ((v5425 == 0) ? 0x1 : 0x0))
  t210 = concat(0x0, (((v5425 == 0) ? 0x1 : 0x0) & 0x34))
  t211 = zext<?>(v8113)
  t212 = (v8114 | v8105)
  t213 = (v8086 * v8116)
  t214 = (v8123 + v8084)
  t215 = (v8148 - v8150)
  t216 = (v8152 * v7765)
  t217 = (v8160 + v8150)
  t218 = (v8239 + v8231)
  t219 = (v8261 + v8253)
  t220 = (v8288 - v8164)
  t221 = (v8298 + v8164)
  t222 = (v8310 - v8302)
  t223 = (v8364 - v8366)
  t224 = (v8368 * v8116)
  t225 = (v8376 + v8366)
  t226 = (v8050 | v8419)
  t227 = (v8421 * v8411)
  t228 = (v8441 - v8428)
  t229 = (v8457 + v8449)
  t230 = (v8428 + v3588)
  t231 = (v7771 + v8498)
  t232 = (v8498 - v8508)
  t233 = (v8510 * v8116)
  t234 = (v8518 + v8508)
  t235 = (v8585 - v8587)
  t236 = (v8589 * v8116)
  t237 = (v8597 + v8587)
  t238 = (v8620 - v8622)
  t239 = (v8624 * v8419)
  t240 = (v8636 - v8622)
  t241 = (v8622 + v8632)
  t242 = (v8638 - v8632)
  t243 = (v8662 + v8646)
  t244 = (v8687 - v8685)
  t245 = (v8689 * v8116)
  t246 = (v8697 + v8685)
  t247 = (v8500 - v8720)
  t248 = (v8722 - v8730)
  t249 = (v7767 + v8720)
  t250 = (v8754 + v8730)
  t251 = (v8778 + v8770)
  t252 = (v8855 + v7688)
  t253 = (v8905 * v5141)
  t254 = (v8907 + v2953)
  t255 = (v8911 + v7954)
  t256 = (v8919 + v7998)
  t257 = (v8959 + v8951)
  t258 = (v8961 + v6693)
  t259 = (v9119 * v9117)
  t260 = (v9125 >> 0x20)
  t261 = (v9134 >> 0x3c)
  t262 = (v9127 >> (zext<64>(extract<7:0>(v9136)) & 0x3f))
  t263 = (v9143 ^ v9121)
  t264 = (v9150 * v9117)
  t265 = (v9157 ^ v9061)
  t266 = concat(extract<63:8>(v9055), 0x0)
  t267 = (v9172 * v9161)
  t268 = (v9178 ^ v9061)
  t269 = (v9180 ^ v9174)
  t270 = (v9194 * v9161)
  t271 = (v9200 - v9196)
  t272 = extract<63:56>(v2048)
  t273 = extract<55:48>(v2048)
  t274 = extract<47:40>(v2048)
  t275 = extract<39:32>(v2048)
  t276 = extract<31:24>(v2048)
  t277 = extract<23:16>(v2048)
  t278 = extract<15:8>(v2048)
  t279 = extract<63:56>(v2050)
  t280 = extract<55:48>(v2050)
  t281 = extract<47:40>(v2050)
  t282 = extract<39:32>(v2050)
  t283 = extract<31:24>(v2050)
  t284 = extract<23:16>(v2050)
  t285 = extract<15:8>(v2050)
  t286 = extract<63:56>(v2054)
  t287 = extract<55:48>(v2054)
  t288 = extract<47:40>(v2054)
  t289 = extract<39:32>(v2054)
  t290 = extract<31:24>(v2054)
  t291 = extract<23:16>(v2054)
  t292 = extract<15:8>(v2054)
  t293 = extract<63:56>(v2058)
  t294 = extract<55:48>(v2058)
  t295 = extract<47:40>(v2058)
  t296 = extract<39:32>(v2058)
  t297 = extract<31:24>(v2058)
  t298 = extract<23:16>(v2058)
  t299 = extract<15:8>(v2058)
  t300 = extract<63:56>(v2056)
  t301 = extract<55:48>(v2056)
  t302 = extract<47:40>(v2056)
  t303 = extract<39:32>(v2056)
  t304 = extract<31:24>(v2056)
  t305 = extract<23:16>(v2056)
  t306 = extract<15:8>(v2056)
  t307 = extract<63:56>(v2051)
  t308 = extract<55:48>(v2051)
  t309 = extract<47:40>(v2051)
  t310 = extract<39:32>(v2051)
  t311 = extract<31:24>(v2051)
  t312 = extract<23:16>(v2051)
  t313 = extract<15:8>(v2051)
  t314 = extract<63:56>(v2053)
  t315 = extract<55:48>(v2053)
  t316 = extract<47:40>(v2053)
  t317 = extract<39:32>(v2053)
  t318 = extract<31:24>(v2053)
  t319 = extract<23:16>(v2053)
  t320 = extract<15:8>(v2053)
  t321 = extract<63:56>(v2055)
  t322 = extract<55:48>(v2055)
  t323 = extract<47:40>(v2055)
  t324 = extract<39:32>(v2055)
  t325 = extract<31:24>(v2055)
  t326 = extract<23:16>(v2055)
  t327 = extract<15:8>(v2055)
  t328 = extract<63:56>(v2057)
  t329 = extract<55:48>(v2057)
  t330 = extract<47:40>(v2057)
  t331 = extract<39:32>(v2057)
  t332 = extract<31:24>(v2057)
  t333 = extract<23:16>(v2057)
  t334 = extract<15:8>(v2057)
  t335 = extract<63:56>(v2403)
  t336 = extract<55:48>(v2403)
  t337 = extract<47:40>(v2403)
  t338 = extract<39:32>(v2403)
  t339 = extract<31:24>(v2403)
  t340 = extract<23:16>(v2403)
  t341 = extract<15:8>(v2403)
  t342 = extract<63:56>(v2059)
  t343 = extract<55:48>(v2059)
  t344 = extract<47:40>(v2059)
  t345 = extract<39:32>(v2059)
  t346 = extract<31:24>(v2059)
  t347 = extract<23:16>(v2059)
  t348 = extract<15:8>(v2059)
  t349 = extract<63:56>(v2049)
  t350 = extract<55:48>(v2049)
  t351 = extract<47:40>(v2049)
  t352 = extract<39:32>(v2049)
  t353 = extract<31:24>(v2049)
  t354 = extract<23:16>(v2049)
  t355 = extract<15:8>(v2049)
  t356 = extract<63:56>(v2805)
  t357 = extract<55:48>(v2805)
  t358 = extract<47:40>(v2805)
  t359 = extract<39:32>(v2805)
  t360 = extract<31:24>(v2805)
  t361 = extract<23:16>(v2805)
  t362 = extract<15:8>(v2805)
  t363 = extract<63:56>(v2907)
  t364 = extract<55:48>(v2907)
  t365 = extract<47:40>(v2907)
  t366 = extract<39:32>(v2907)
  t367 = extract<31:24>(v2907)
  t368 = extract<23:16>(v2907)
  t369 = extract<15:8>(v2907)
  t370 = extract<63:56>(v2940)
  t371 = extract<55:48>(v2940)
  t372 = extract<47:40>(v2940)
  t373 = extract<39:32>(v2940)
  t374 = extract<31:24>(v2940)
  t375 = extract<23:16>(v2940)
  t376 = extract<15:8>(v2940)
  t377 = extract<63:56>(v2979)
  t378 = extract<55:48>(v2979)
  t379 = extract<47:40>(v2979)
  t380 = extract<39:32>(v2979)
  t381 = extract<31:24>(v2979)
  t382 = extract<23:16>(v2979)
  t383 = extract<15:8>(v2979)
  t384 = extract<63:56>(v2992)
  t385 = extract<55:48>(v2992)
  t386 = extract<47:40>(v2992)
  t387 = extract<39:32>(v2992)
  t388 = extract<31:24>(v2992)
  t389 = extract<23:16>(v2992)
  t390 = extract<15:8>(v2992)
  t391 = extract<63:56>(v3005)
  t392 = extract<55:48>(v3005)
  t393 = extract<47:40>(v3005)
  t394 = extract<39:32>(v3005)
  t395 = extract<31:24>(v3005)
  t396 = extract<23:16>(v3005)
  t397 = extract<15:8>(v3005)
  t398 = extract<63:56>(v3018)
  t399 = extract<55:48>(v3018)
  t400 = extract<47:40>(v3018)
  t401 = extract<39:32>(v3018)
  t402 = extract<31:24>(v3018)
  t403 = extract<23:16>(v3018)
  t404 = extract<15:8>(v3018)
  t405 = extract<63:56>(v3031)
  t406 = extract<55:48>(v3031)
  t407 = extract<47:40>(v3031)
  t408 = extract<39:32>(v3031)
  t409 = extract<31:24>(v3031)
  t410 = extract<23:16>(v3031)
  t411 = extract<15:8>(v3031)
  t412 = extract<63:56>(v3044)
  t413 = extract<55:48>(v3044)
  t414 = extract<47:40>(v3044)
  t415 = extract<39:32>(v3044)
  t416 = extract<31:24>(v3044)
  t417 = extract<23:16>(v3044)
  t418 = extract<15:8>(v3044)
  t419 = extract<63:56>(v3493)
  t420 = extract<55:48>(v3493)
  t421 = extract<47:40>(v3493)
  t422 = extract<39:32>(v3493)
  t423 = extract<31:24>(v3493)
  t424 = extract<23:16>(v3493)
  t425 = extract<15:8>(v3493)
  t426 = (v5070 - v5077)
  t427 = (extract<31:0>(v5096) & extract<31:0>(v5000))
  t428 = extract<63:56>(v5141)
  t429 = extract<55:48>(v5141)
  t430 = extract<47:40>(v5141)
  t431 = extract<39:32>(v5141)
  t432 = extract<31:24>(v5140)
  t433 = extract<23:16>(v5140)
  t434 = extract<15:8>(v5140)
  t435 = ((v5425 == 0) ? 0x1 : 0x0)
  t436 = (extract<31:0>(v5429) & 0x1)
  t437 = extract<63:56>(v5436)
  t438 = extract<55:48>(v5436)
  t439 = extract<47:40>(v5436)
  t440 = extract<39:32>(v5436)
  t441 = extract<31:24>(v5435)
  t442 = extract<23:16>(v5435)
  t443 = extract<15:8>(v5435)
  t444 = extract<63:56>(v5507)
  t445 = extract<55:48>(v5507)
  t446 = extract<47:40>(v5507)
  t447 = extract<39:32>(v5507)
  t448 = extract<31:24>(v5507)
  t449 = extract<23:16>(v5507)
  t450 = extract<15:8>(v5507)
  t451 = extract<63:56>(v6155)
  t452 = extract<55:48>(v6155)
  t453 = extract<47:40>(v6155)
  t454 = extract<39:32>(v6155)
  t455 = extract<31:24>(v6155)
  t456 = extract<23:16>(v6155)
  t457 = extract<15:8>(v6155)
  t458 = extract<63:56>(v6693)
  t459 = extract<55:48>(v6693)
  t460 = extract<47:40>(v6693)
  t461 = extract<39:32>(v6693)
  t462 = extract<31:24>(v6693)
  t463 = extract<23:16>(v6693)
  t464 = extract<15:8>(v6693)
  t465 = extract<31:0>(v6712)
  t466 = (v6714 & 0xf2163)
  t467 = (v6717 + v6717)
  t468 = extract<31:0>((v6712 + v6734))
  t469 = (v6736 & 0x1fffff)
  t470 = -(v6725)
  t471 = extract<31:0>((v6712 + v6750))
  t472 = (v6758 + 0x1f2163)
  t473 = (v6761 & 0x1fffff)
  t474 = (extract<31:0>(v6791) & 0x22abb)
  t475 = (v6741 - 0x1f2163)
  t476 = (v6770 - v6741)
  t477 = (extract<31:0>(v6780) + extract<31:0>(v6821))
  t478 = extract<31:0>(v6821)
  t479 = extract<31:0>((v6858 + v6876))
  t480 = (v6878 - v6798)
  t481 = (v6883 - extract<31:0>(v6838))
  t482 = (v6878 & 0x1fffff)
  t483 = (v6892 & 0x1fffff)
  t484 = (extract<31:0>(v6948) & 0x58611)
  t485 = (v6857 & 0x1fffff)
  t486 = extract<31:0>(v6977)
  t487 = (v6979 & v6866)
  t488 = (v6919 - 0x11155d)
  t489 = (v6982 | extract<31:0>(v7005))
  t490 = (v6927 - v6919)
  t491 = extract<31:0>(v6838)
  t492 = (v6798 + extract<31:0>(v6838))
  t493 = (v7007 + extract<31:0>(v6941))
  t494 = extract<31:0>(v7055)
  t495 = (v7066 & extract<31:0>(v6838))
  t496 = (v7069 | extract<31:0>(v7030))
  t497 = (0x12c308 + v7057)
  t498 = (v7087 & 0x1fffff)
  t499 = (v7087 - v6955)
  t500 = (v7106 - v7077)
  t501 = (v7115 & 0x1fffff)
  t502 = (extract<31:0>(v7170) ^ extract<31:0>(v7161))
  t503 = (v7057 & 0x1fffff)
  t504 = (v7098 - 0x12c308)
  t505 = (v7077 + v6955)
  t506 = (v7126 - v7098)
  t507 = (((((~(v7275) & ~(v7279)) == 1) ? 0x1 : 0x0) | (((v7262 == 1) ? 0x1 : 0x0) & ((((~(v7024) & ~(v7028)) == 1) ? 0x1 : 0x0) | (((v7053 == 1) ? 0x1 : 0x0) & v7043)))) ^ ((((v7219 == 1) ? 0x1 : 0x0) | (((v7204 == 1) ? 0x1 : 0x0) & (((v6999 == 1) ? 0x1 : 0x0) | (((v6975 == 1) ? 0x1 : 0x0) & v6873)))) ^ extract<7:0>(v7177)))
  t508 = zext<?>(v7297)
  t509 = extract<63:56>(v7313)
  t510 = extract<55:48>(v7313)
  t511 = extract<47:40>(v7313)
  t512 = extract<39:32>(v7313)
  t513 = extract<31:24>(v7313)
  t514 = extract<23:16>(v7313)
  t515 = extract<15:8>(v7313)
  t516 = extract<63:56>(v7618)
  t517 = extract<55:48>(v7618)
  t518 = extract<47:40>(v7618)
  t519 = extract<39:32>(v7618)
  t520 = extract<31:24>(v7618)
  t521 = extract<23:16>(v7618)
  t522 = extract<15:8>(v7618)
  t523 = extract<63:56>(v7608)
  t524 = extract<55:48>(v7608)
  t525 = extract<47:40>(v7608)
  t526 = extract<39:32>(v7608)
  t527 = extract<31:24>(v7608)
  t528 = extract<23:16>(v7608)
  t529 = extract<15:8>(v7608)
  t530 = extract<63:56>(v7688)
  t531 = extract<55:48>(v7688)
  t532 = extract<47:40>(v7688)
  t533 = extract<39:32>(v7688)
  t534 = extract<31:24>(v7688)
  t535 = extract<23:16>(v7688)
  t536 = extract<15:8>(v7688)
  t537 = extract<63:56>(v7779)
  t538 = extract<55:48>(v7779)
  t539 = extract<47:40>(v7779)
  t540 = extract<39:32>(v7779)
  t541 = extract<31:24>(v7779)
  t542 = extract<23:16>(v7779)
  t543 = extract<15:8>(v7779)
  t544 = extract<63:56>(v7808)
  t545 = extract<55:48>(v7808)
  t546 = extract<47:40>(v7808)
  t547 = extract<39:32>(v7808)
  t548 = extract<31:24>(v7808)
  t549 = extract<23:16>(v7808)
  t550 = extract<15:8>(v7808)
  t551 = extract<63:56>(v7954)
  t552 = extract<55:48>(v7954)
  t553 = extract<47:40>(v7954)
  t554 = extract<39:32>(v7954)
  t555 = extract<31:24>(v7954)
  t556 = extract<23:16>(v7954)
  t557 = extract<15:8>(v7954)
  t558 = extract<63:56>(v7358)
  t559 = extract<55:48>(v7358)
  t560 = extract<47:40>(v7358)
  t561 = extract<39:32>(v7358)
  t562 = extract<31:24>(v7358)
  t563 = extract<23:16>(v7358)
  t564 = extract<15:8>(v7358)
  t565 = extract<63:56>(v7998)
  t566 = extract<55:48>(v7998)
  t567 = extract<47:40>(v7998)
  t568 = extract<39:32>(v7998)
  t569 = extract<31:24>(v7998)
  t570 = extract<23:16>(v7998)
  t571 = extract<15:8>(v7998)
  t572 = (((v5425 == 0) ? 0x1 : 0x0) & 0x34)
  t573 = zext<?>(v8112)
  t574 = extract<63:56>(v8127)
  t575 = extract<55:48>(v8127)
  t576 = extract<47:40>(v8127)
  t577 = extract<39:32>(v8127)
  t578 = extract<31:24>(v8127)
  t579 = extract<23:16>(v8127)
  t580 = extract<15:8>(v8127)
  t581 = extract<63:56>(v8343)
  t582 = extract<55:48>(v8343)
  t583 = extract<47:40>(v8343)
  t584 = extract<39:32>(v8343)
  t585 = extract<31:24>(v8343)
  t586 = extract<23:16>(v8343)
  t587 = extract<15:8>(v8343)
  t588 = extract<63:56>(v8380)
  t589 = extract<55:48>(v8380)
  t590 = extract<47:40>(v8380)
  t591 = extract<39:32>(v8380)
  t592 = extract<31:24>(v8380)
  t593 = extract<23:16>(v8380)
  t594 = extract<15:8>(v8380)
  t595 = extract<63:56>(v8479)
  t596 = extract<55:48>(v8479)
  t597 = extract<47:40>(v8479)
  t598 = extract<39:32>(v8479)
  t599 = extract<31:24>(v8479)
  t600 = extract<23:16>(v8479)
  t601 = extract<15:8>(v8479)
  t602 = extract<63:56>(v8522)
  t603 = extract<55:48>(v8522)
  t604 = extract<47:40>(v8522)
  t605 = extract<39:32>(v8522)
  t606 = extract<31:24>(v8522)
  t607 = extract<23:16>(v8522)
  t608 = extract<15:8>(v8522)
  t609 = extract<63:56>(v8601)
  t610 = extract<55:48>(v8601)
  t611 = extract<47:40>(v8601)
  t612 = extract<39:32>(v8601)
  t613 = extract<31:24>(v8601)
  t614 = extract<23:16>(v8601)
  t615 = extract<15:8>(v8601)
  t616 = extract<63:56>(v8666)
  t617 = extract<55:48>(v8666)
  t618 = extract<47:40>(v8666)
  t619 = extract<39:32>(v8666)
  t620 = extract<31:24>(v8666)
  t621 = extract<23:16>(v8666)
  t622 = extract<15:8>(v8666)
  t623 = extract<63:56>(v8701)
  t624 = extract<55:48>(v8701)
  t625 = extract<47:40>(v8701)
  t626 = extract<39:32>(v8701)
  t627 = extract<31:24>(v8701)
  t628 = extract<23:16>(v8701)
  t629 = extract<15:8>(v8701)
  t630 = extract<63:56>(v8788)
  t631 = extract<55:48>(v8788)
  t632 = extract<47:40>(v8788)
  t633 = extract<39:32>(v8788)
  t634 = extract<31:24>(v8788)
  t635 = extract<23:16>(v8788)
  t636 = extract<15:8>(v8788)
  t637 = extract<63:56>(v8865)
  t638 = extract<55:48>(v8865)
  t639 = extract<47:40>(v8865)
  t640 = extract<39:32>(v8865)
  t641 = extract<31:24>(v8865)
  t642 = extract<23:16>(v8865)
  t643 = extract<15:8>(v8865)
  t644 = extract<63:56>(v9025)
  t645 = extract<55:48>(v9025)
  t646 = extract<47:40>(v9025)
  t647 = extract<39:32>(v9025)
  t648 = extract<31:24>(v9025)
  t649 = extract<23:16>(v9025)
  t650 = extract<15:8>(v9025)
  t651 = extract<63:56>(v9055)
  t652 = extract<55:48>(v9055)
  t653 = extract<47:40>(v9055)
  t654 = extract<39:32>(v9055)
  t655 = extract<31:24>(v9055)
  t656 = extract<23:16>(v9055)
  t657 = extract<15:8>(v9055)
  t658 = extract<7:0>(v9196)
  t659 = (0x2 * extract<7:0>(v9196))
  t660 = (0x3 * extract<7:0>(v9196))
  t661 = (0x4 * extract<7:0>(v9196))
  t662 = (0x5 * extract<7:0>(v9196))
  t663 = (0x6 * extract<7:0>(v9196))
  t664 = (0x7 * extract<7:0>(v9196))
  t665 = (0x8 * extract<7:0>(v9196))
  t666 = (0x9 * extract<7:0>(v9196))
  t667 = (0xa * extract<7:0>(v9196))
  t668 = (0xb * extract<7:0>(v9196))
  t669 = (0xc * extract<7:0>(v9196))
  t670 = (0xd * extract<7:0>(v9196))
  t671 = (0xe * extract<7:0>(v9196))
  t672 = (0xf * extract<7:0>(v9196))
  t673 = (0x10 * extract<7:0>(v9196))
  t674 = (0x11 * extract<7:0>(v9196))
  t675 = (0x12 * extract<7:0>(v9196))
  t676 = (0x13 * extract<7:0>(v9196))
  t677 = (0x14 * extract<7:0>(v9196))
  t678 = (0x15 * extract<7:0>(v9196))
  t679 = (0x16 * extract<7:0>(v9196))
  t680 = (0x17 * extract<7:0>(v9196))
  t681 = (0x18 * extract<7:0>(v9196))
  t682 = (0x19 * extract<7:0>(v9196))
  t683 = (0x1a * extract<7:0>(v9196))
  t684 = (0x1b * extract<7:0>(v9196))
  t685 = (0x1c * extract<7:0>(v9196))
  t686 = (0x1d * extract<7:0>(v9196))
  t687 = (0x1e * extract<7:0>(v9196))
  t688 = (0x1f * extract<7:0>(v9196))
  t689 = (0x20 * extract<7:0>(v9196))
  t690 = (0x21 * extract<7:0>(v9196))
  t691 = (0x22 * extract<7:0>(v9196))
  t692 = (0x23 * extract<7:0>(v9196))
  t693 = (0x24 * extract<7:0>(v9196))
  t694 = (0x25 * extract<7:0>(v9196))
  t695 = (0x26 * extract<7:0>(v9196))
  t696 = (0x27 * extract<7:0>(v9196))
  t697 = (0x28 * extract<7:0>(v9196))
  t698 = (0x29 * extract<7:0>(v9196))
  t699 = (0x2a * extract<7:0>(v9196))
  t700 = (0x2b * extract<7:0>(v9196))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419a6742: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142844331: mov rbp, rsp
    rbp = v2770;

    // 0x14284433b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142844343: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142844358: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x142844360: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1428443a4: mov rdx, rcx
    rdx = v2879;

    // 0x1428443b7: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1428443c3: imul rsi, r15
    rsi = v2899;

    // 0x1428443cd: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x1428443dc: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1428443eb: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1428443fa: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x142844409: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142844418: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x142844427: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142844436: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x142844445: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14284446c: mov rdx, rcx
    rdx = v2879;

    // 0x14284447f: imul rsi, r15
    rsi = v3091;

    // 0x1428444a4: mov rdx, rcx
    rdx = v2879;

    // 0x1428444b7: imul rsi, r15
    rsi = v3153;

    // 0x1428444dc: mov rdx, rcx
    rdx = v2879;

    // 0x1428444ef: imul rsi, r15
    rsi = v3215;

    // 0x142844514: mov rdx, rcx
    rdx = v2879;

    // 0x142844527: imul rsi, r15
    rsi = v3277;

    // 0x14284454c: mov rdx, rcx
    rdx = v2879;

    // 0x14284455f: imul rsi, r15
    rsi = v3339;

    // 0x142844584: mov rdx, rcx
    rdx = v2879;

    // 0x142844597: imul rsi, r15
    rsi = v3401;

    // 0x1428445bc: mov rdx, rcx
    rdx = v2879;

    // 0x1428445cf: imul rsi, r15
    rsi = v3463;

    // 0x1428445e3: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3018;

    // 0x142844636: imul rax, r15
    rax = v3574;

    // 0x142844666: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2953;

    // 0x142844680: imul rdx, r15
    rdx = v3649;

    // 0x1428446b8: imul r11, r15
    r11 = v3716;

    // 0x142844709: imul rdx, rsi
    rdx = v3804;

    // 0x142844720: mov r9, rdi
    r9 = v3833;

    // 0x142844723: mov rax, rcx
    rax = v2879;

    // 0x142844743: add r11, rdi
    r11 = v3873;

    // 0x142844767: mov r11, r8
    r11 = v3629;

    // 0x14284477d: imul rdi, r15
    rdi = v3942;

    // 0x1428447a4: mov r14, r11
    r14 = v3922;

    // 0x1428447be: imul r8, rsi
    r8 = v3981;

    // 0x1428447d6: mov rax, rcx
    rax = v2879;

    // 0x1428447f2: imul rdx, rax
    rdx = v4072;

    // 0x14284480d: mov rdx, rcx
    rdx = v2879;

    // 0x142844820: imul rdi, rax
    rdi = v4143;

    // 0x142844827: mov r8, r10
    r8 = v2831;

    // 0x14284483e: mov rdx, rcx
    rdx = v2879;

    // 0x142844851: imul rdi, rax
    rdi = v4205;

    // 0x14284486c: mov rdx, rcx
    rdx = v2879;

    // 0x14284487f: imul rdi, rax
    rdi = v4265;

    // 0x14284489d: mov rdx, rcx
    rdx = v2879;

    // 0x1428448b0: imul rdi, rax
    rdi = v4325;

    // 0x1428448ce: mov rdx, rcx
    rdx = v2879;

    // 0x1428448e1: imul rdi, rax
    rdi = v4385;

    // 0x1428448ff: mov rdx, rcx
    rdx = v2879;

    // 0x142844912: imul r10, rax
    r10 = v4445;

    // 0x142844944: imul r10, rax
    r10 = v4514;

    // 0x142844968: mov rax, rsi
    rax = v4497;

    // 0x142844979: add rax, rcx
    rax = v4571;

    // 0x14284498d: mov rcx, r8
    rcx = v4163;

    // 0x1428449cc: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3044;

    // 0x1428449d0: mov r12, rdx
    r12 = v4685;

    // 0x1428449d3: xor r12, r11
    r12 = t1;

    // 0x1428449d6: imul r12, r11
    r12 = t2;

    // 0x1428449da: mov rcx, r12
    rcx = v4696;

    // 0x1428449dd: shr rcx, 0x3c
    rcx = t3;

    // 0x1428449e1: mov r10, r12
    r10 = v4696;

    // 0x1428449e4: shr r10, 0x20
    r10 = t4;

    // 0x1428449e8: shr r10, cl
    r10 = t5;

    // 0x142844a02: xor r10, r12
    r10 = t6;

    // 0x142844a05: imul r10, r11
    r10 = t7;

    // 0x142844a13: mov r11, rdx
    r11 = v4685;

    // 0x142844a16: mov rdi, rdx
    rdi = v4685;

    // 0x142844a19: xor r11, rax
    r11 = t8;

    // 0x142844a1c: imul r11, rax
    r11 = t9;

    // 0x142844a20: mov rcx, r11
    rcx = v4778;

    // 0x142844a23: shr rcx, 0x3c
    rcx = t10;

    // 0x142844a27: mov r12, r11
    r12 = v4778;

    // 0x142844a2a: shr r12, 0x20
    r12 = t11;

    // 0x142844a2e: shr r12, cl
    r12 = t12;

    // 0x142844a31: xor r12, r11
    r12 = t13;

    // 0x142844a34: imul r12, rax
    r12 = t14;

    // 0x142844a38: xor r12, r10
    r12 = t15;

    // 0x142844a45: mov rax, rdi
    rax = v4769;

    // 0x142844a48: xor rax, rdx
    rax = t16;

    // 0x142844a4b: imul rax, rdx
    rax = t17;

    // 0x142844a4f: mov rcx, rax
    rcx = v4836;

    // 0x142844a52: shr rcx, 0x3c
    rcx = t18;

    // 0x142844a56: mov r11, rax
    r11 = v4836;

    // 0x142844a59: shr r11, 0x20
    r11 = t19;

    // 0x142844a5d: shr r11, cl
    r11 = t20;

    // 0x142844a6a: add r8, r12
    r8 = t21;

    // 0x142844a6d: xor r11, rax
    r11 = t22;

    // 0x142844a70: imul r11, rdx
    r11 = t23;

    // 0x142844a74: xor r11, r10
    r11 = t24;

    // 0x142844a81: mov rdx, rdi
    rdx = v4769;

    // 0x142844a84: xor rdx, rax
    rdx = t25;

    // 0x142844a87: imul rdx, rax
    rdx = t26;

    // 0x142844a8b: mov rcx, rdx
    rcx = v4904;

    // 0x142844a8e: shr rcx, 0x3c
    rcx = t27;

    // 0x142844a92: mov r12, rdx
    r12 = v4904;

    // 0x142844a95: shr r12, 0x20
    r12 = t28;

    // 0x142844a99: shr r12, cl
    r12 = t29;

    // 0x142844aa6: xor rcx, r11
    rcx = t30;

    // 0x142844aa9: xor r12, rdx
    r12 = t31;

    // 0x142844aac: imul r12, rax
    r12 = t32;

    // 0x142844ab0: xor r12, r10
    r12 = t33;

    // 0x142844abd: xor rax, r12
    rax = t34;

    // 0x142844ac0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4644;

    // 0x142844acf: or rax, rcx
    rax = t35;

    // 0x142844ad2: sete r11b
    r11 = t36;

    // 0x142844ae0: mov rdx, rdi
    rdx = v4769;

    // 0x142844ae3: xor rdx, rax
    rdx = t37;

    // 0x142844ae6: imul rdx, rax
    rdx = t38;

    // 0x142844aea: mov rcx, rdx
    rcx = v5013;

    // 0x142844aed: shr rcx, 0x3c
    rcx = t39;

    // 0x142844af1: mov r12, rdx
    r12 = v5013;

    // 0x142844af4: shr r12, 0x20
    r12 = t40;

    // 0x142844af8: shr r12, cl
    r12 = t41;

    // 0x142844b05: mov r14, qword ptr [rbp - 0x108]
    r14 = v3588;

    // 0x142844b0c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3669;

    // 0x142844b14: xor r12, rdx
    r12 = t42;

    // 0x142844b17: imul r12, rax
    r12 = t43;

    // 0x142844b1b: xor r12, r10
    r12 = t44;

    // 0x142844b2d: sete cl
    rcx = t45;

    // 0x142844b30: mov r10, rcx
    r10 = v5094;

    // 0x142844b3d: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2907;

    // 0x142844b44: mov rdx, rdi
    rdx = v5100;

    // 0x142844b47: xor rdx, rax
    rdx = t46;

    // 0x142844b4a: imul rdx, rax
    rdx = t47;

    // 0x142844b4e: mov rcx, rdx
    rcx = v5111;

    // 0x142844b51: shr rcx, 0x3c
    rcx = t48;

    // 0x142844b55: mov r12, rdx
    r12 = v5111;

    // 0x142844b58: shr r12, 0x20
    r12 = t49;

    // 0x142844b5c: shr r12, cl
    r12 = t50;

    // 0x142844b5f: and r10d, r11d
    r10 = t51;

    // 0x142844b62: mov r14, r10
    r14 = v5141;

    // 0x142844b6c: xor r12, rdx
    r12 = t52;

    // 0x142844b6f: imul r12, rax
    r12 = t53;

    // 0x142844b7d: mov rdx, rdi
    rdx = v5100;

    // 0x142844b80: xor rdx, rax
    rdx = t54;

    // 0x142844b83: imul rdx, rax
    rdx = t55;

    // 0x142844b87: mov rcx, rdx
    rcx = v5183;

    // 0x142844b8a: shr rcx, 0x3c
    rcx = t56;

    // 0x142844b8e: mov rsi, rdx
    rsi = v5183;

    // 0x142844b91: shr rsi, 0x20
    rsi = t57;

    // 0x142844b95: shr rsi, cl
    rsi = t58;

    // 0x142844b98: xor rsi, rdx
    rsi = t59;

    // 0x142844b9b: imul rsi, rax
    rsi = t60;

    // 0x142844b9f: xor r12, rsi
    r12 = t61;

    // 0x142844bac: xor r10, r12
    r10 = t62;

    // 0x142844bb9: mov rdx, rdi
    rdx = v5100;

    // 0x142844bbc: xor rdx, rax
    rdx = t63;

    // 0x142844bbf: imul rdx, rax
    rdx = t64;

    // 0x142844bc3: mov rcx, rdx
    rcx = v5250;

    // 0x142844bc6: shr rcx, 0x3c
    rcx = t65;

    // 0x142844bca: mov r11, rdx
    r11 = v5250;

    // 0x142844bcd: shr r11, 0x20
    r11 = t66;

    // 0x142844bd1: shr r11, cl
    r11 = t67;

    // 0x142844bd4: xor r11, rdx
    r11 = t68;

    // 0x142844bd7: imul r11, rax
    r11 = t69;

    // 0x142844bdb: xor r11, rsi
    r11 = t70;

    // 0x142844be8: mov rdx, rdi
    rdx = v5100;

    // 0x142844beb: xor rdx, rax
    rdx = t71;

    // 0x142844bee: imul rdx, rax
    rdx = t72;

    // 0x142844bf2: mov rcx, rdx
    rcx = v5308;

    // 0x142844bf5: shr rcx, 0x3c
    rcx = t73;

    // 0x142844bf9: mov r12, rdx
    r12 = v5308;

    // 0x142844bfc: shr r12, 0x20
    r12 = t74;

    // 0x142844c00: shr r12, cl
    r12 = t75;

    // 0x142844c0d: xor rcx, r11
    rcx = t76;

    // 0x142844c10: or rcx, r10
    rcx = t77;

    // 0x142844c13: xor r12, rdx
    r12 = t78;

    // 0x142844c16: imul r12, rax
    r12 = t79;

    // 0x142844c1a: xor r12, rsi
    r12 = t80;

    // 0x142844c27: xor rax, r12
    rax = t81;

    // 0x142844c2a: imul r8, r14
    r8 = t82;

    // 0x142844c3e: sub r11, r8
    r11 = t83;

    // 0x142844c48: imul r11, rdx
    r11 = v5395;

    // 0x142844c4c: or rax, rcx
    rax = t84;

    // 0x142844c54: sete al
    rax = t85;

    // 0x142844c5b: and eax, r15d
    rax = t86;

    // 0x142844c5e: mov r10, rax
    r10 = v5436;

    // 0x142844c6f: mov rdx, rdi
    rdx = v5100;

    // 0x142844c72: xor rdx, rax
    rdx = t87;

    // 0x142844c75: imul rdx, rax
    rdx = t88;

    // 0x142844c79: mov rcx, rdx
    rcx = v5467;

    // 0x142844c7c: shr rcx, 0x3c
    rcx = t89;

    // 0x142844c80: mov rdi, rdx
    rdi = v5467;

    // 0x142844c83: shr rdi, 0x20
    rdi = t90;

    // 0x142844c87: shr rdi, cl
    rdi = t91;

    // 0x142844c8a: xor rdi, rdx
    rdi = t92;

    // 0x142844c8d: imul rdi, rax
    rdi = t93;

    // 0x142844c91: xor rdi, rsi
    rdi = t94;

    // 0x142844c9b: add r11, r8
    r11 = t95;

    // 0x142844c9e: mov rax, rdi
    rax = v5507;

    // 0x142844ca1: sub rax, r11
    rax = t96;

    // 0x142844cae: add rsi, rax
    rsi = t97;

    // 0x142844cb1: imul rsi, r10
    rsi = t98;

    // 0x142844cbf: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2966;

    // 0x142844cc6: mov rdx, rdi
    rdx = v5559;

    // 0x142844cc9: xor rdx, rax
    rdx = v5557;

    // 0x142844cd0: mov rcx, rdx
    rcx = v5570;

    // 0x142844cd7: mov r10, rdx
    r10 = v5570;

    // 0x142844ce1: add rsi, r11
    rsi = t99;

    // 0x142844cf5: mov rdx, rdi
    rdx = v5559;

    // 0x142844cf8: mov r8, rdi
    r8 = v5559;

    // 0x142844cfb: xor rdx, rax
    rdx = v5618;

    // 0x142844d02: mov rcx, rdx
    rcx = v5631;

    // 0x142844d09: mov rdi, rdx
    rdi = v5631;

    // 0x142844d34: mov rdx, r8
    rdx = v5622;

    // 0x142844d37: xor rdx, rax
    rdx = v5687;

    // 0x142844d3e: mov rcx, rdx
    rcx = v5698;

    // 0x142844d45: mov rdi, rdx
    rdi = v5698;

    // 0x142844d66: mov rax, qword ptr [rbp - 0xb8]
    rax = v3775;

    // 0x142844d72: mov r11, rsi
    r11 = v5599;

    // 0x142844d75: neg r11
    r11 = t100;

    // 0x142844d82: sub rbx, rsi
    rbx = t101;

    // 0x142844d8f: imul rbx, rdx
    rbx = v5777;

    // 0x142844da4: mov rdi, r8
    rdi = v5622;

    // 0x142844da7: xor rdi, rdx
    rdi = v5811;

    // 0x142844dae: mov rcx, rdi
    rcx = v5822;

    // 0x142844db5: mov r12, rdi
    r12 = v5822;

    // 0x142844dbc: shr r12, cl
    r12 = v5837;

    // 0x142844dc9: mov r14, qword ptr [rbp - 0x10]
    r14 = v4032;

    // 0x142844dcd: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3885;

    // 0x142844dfc: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4103;

    // 0x142844e00: mov rcx, qword ptr [rcx + rdx]
    rcx = v5044;

    // 0x142844e15: mov rax, qword ptr [rbp - 0x48]
    rax = v4165;

    // 0x142844e19: mov rcx, qword ptr [rcx + rax]
    rcx = v5044;

    // 0x142844e2e: mov rax, qword ptr [rbp - 0x40]
    rax = v4225;

    // 0x142844e32: mov rcx, qword ptr [rcx + rax]
    rcx = v5044;

    // 0x142844e47: mov rax, qword ptr [rbp - 0xa8]
    rax = v4285;

    // 0x142844e4e: mov rcx, qword ptr [rcx + rax]
    rcx = v5044;

    // 0x142844e63: mov rax, qword ptr [rbp - 0xa0]
    rax = v4345;

    // 0x142844e6a: mov rcx, qword ptr [rcx + rax]
    rcx = v5044;

    // 0x142844e7f: mov rax, qword ptr [rbp - 0x90]
    rax = v4405;

    // 0x142844e86: mov rcx, qword ptr [rcx + rax]
    rcx = v5044;

    // 0x142844e9b: mov rax, qword ptr [rbp - 0x80]
    rax = v4476;

    // 0x142844e9f: mov rcx, qword ptr [rcx + rax]
    rcx = v5044;

    // 0x142844eb4: mov rax, qword ptr [rbp - 0x70]
    rax = v4594;

    // 0x142844eb8: mov rax, qword ptr [rcx + rax]
    rax = v5044;

    // 0x142844eca: mov r9, rdx
    r9 = v6034;

    // 0x142844edb: mov rdi, r8
    rdi = v5622;

    // 0x142844ede: xor rdi, rdx
    rdi = v6054;

    // 0x142844ee5: mov rcx, rdi
    rcx = v6065;

    // 0x142844eec: mov r8, rdi
    r8 = v6065;

    // 0x142844f07: mov rdx, r11
    rdx = v5767;

    // 0x142844f0a: sub rdx, rbx
    rdx = t102;

    // 0x142844f1a: add rdi, rdx
    rdi = t103;

    // 0x142844f21: add rbx, rdi
    rbx = v5798;

    // 0x142844f28: sub r11, rbx
    r11 = t104;

    // 0x142844f35: add r8, r11
    r8 = t105;

    // 0x142844f42: mov rbx, rax
    rbx = v6026;

    // 0x142844f4c: mov rcx, rbx
    rcx = v6203;

    // 0x142844f53: mov r10, rbx
    r10 = v6203;

    // 0x142844f67: mov r15, rax
    r15 = v6026;

    // 0x142844f6a: mov r12, rax
    r12 = v6026;

    // 0x142844f74: mov rcx, r15
    rcx = v6245;

    // 0x142844f7b: mov r9, r15
    r9 = v6245;

    // 0x142844fad: mov rbx, rax
    rbx = v6026;

    // 0x142844fb7: mov rcx, rbx
    rcx = v6323;

    // 0x142844fbe: mov r14, rbx
    r14 = v6323;

    // 0x142844ff1: mov r15, qword ptr [rbp - 0x18]
    r15 = v3835;

    // 0x142845017: mov r11, r12
    r11 = v6236;

    // 0x142845021: mov rcx, r11
    rcx = v6462;

    // 0x142845028: mov r14, r11
    r14 = v6462;

    // 0x14284505c: mov rbx, r10
    rbx = v6532;

    // 0x14284506d: mov r11, r12
    r11 = v6236;

    // 0x142845077: mov rcx, r11
    rcx = v6563;

    // 0x14284507e: mov r14, r11
    r14 = v6563;

    // 0x142845096: sub rdx, rdi
    rdx = v6125;

    // 0x142845099: add rdx, r14
    rdx = t106;

    // 0x14284509c: sub rdx, r8
    rdx = v6629;

    // 0x1428450a9: add rcx, rdx
    rcx = t107;

    // 0x1428450ac: add rsi, qword ptr [rbp - 0x38]
    rsi = t108;

    // 0x1428450b0: add rsi, qword ptr [rbp - 0x10]
    rsi = t109;

    // 0x1428450b4: add rsi, r8
    rsi = v6663;

    // 0x1428450c1: add rax, rsi
    rax = t110;

    // 0x1428450c8: add rax, rcx
    rax = v6681;

    // 0x1428450cf: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2805;

    // 0x1428450d3: mov eax, edi
    rax = t111;

    // 0x1428450d5: and eax, 0xf2163
    rax = t112;

    // 0x1428450da: add eax, eax
    rax = t113;

    // 0x1428450e1: lea esi, [rdi + rdx]
    rsi = t114;

    // 0x1428450e9: and esi, ebx
    rsi = t115;

    // 0x1428450eb: neg eax
    rax = t116;

    // 0x1428450ed: lea ecx, [rdi + rax]
    rcx = t117;

    // 0x1428450f0: add ecx, 0x1f2163
    rcx = t118;

    // 0x1428450f6: and ecx, ebx
    rcx = t119;

    // 0x1428450f8: mov rax, rdi
    rax = v6712;

    // 0x1428450fb: shr rax, 0x15
    rax = t120;

    // 0x1428450ff: mov r11, rdi
    r11 = v6712;

    // 0x142845102: mov r9, rdi
    r9 = v6712;

    // 0x142845105: shr r11, 0x14
    r11 = t121;

    // 0x142845109: and r11d, 0x22abb
    r11 = t122;

    // 0x142845114: setb bl
    rbx = t123;

    // 0x14284511c: seta r15b
    r15 = t124;

    // 0x142845127: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4971;

    // 0x14284512b: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4735;

    // 0x142845136: add eax, ebx
    rax = t125;

    // 0x142845138: mov esi, ebx
    rsi = t126;

    // 0x142845142: lea r8d, [rax + rdi]
    r8 = t127;

    // 0x142845146: mov r10d, r8d
    r10 = t127;

    // 0x142845149: sub r8d, r11d
    r8 = t128;

    // 0x14284514c: sub r8d, r15d
    r8 = t129;

    // 0x14284514f: mov r13d, r8d
    r13 = t129;

    // 0x142845152: shl r8, 0x15
    r8 = t130;

    // 0x142845156: or r8, rcx
    r8 = t131;

    // 0x14284515e: and r10d, ecx
    r10 = t132;

    // 0x142845161: and r13d, ecx
    r13 = t133;

    // 0x142845169: mov rbx, r9
    rbx = v6789;

    // 0x14284516c: mov rcx, r9
    rcx = v6789;

    // 0x14284516f: shr rcx, 0x2a
    rcx = t134;

    // 0x142845173: shr rbx, 0x29
    rbx = t135;

    // 0x142845177: and ebx, 0x58611
    rbx = t136;

    // 0x142845185: sete r9b
    r9 = t137;

    // 0x142845189: mov r12d, r9d
    r12 = t138;

    // 0x14284518c: and r12d, esi
    r12 = t139;

    // 0x142845195: setb r14b
    r14 = t140;

    // 0x142845199: or r12d, r14d
    r12 = t141;

    // 0x1428451a1: seta dil
    rdi = t142;

    // 0x1428451ac: add r11d, r15d
    r11 = t143;

    // 0x1428451af: sete r10b
    r10 = t144;

    // 0x1428451b3: add r12d, ecx
    r12 = t145;

    // 0x1428451b6: mov r11d, r10d
    r11 = t146;

    // 0x1428451b9: and r11d, r15d
    r11 = t147;

    // 0x1428451bc: or r11d, edi
    r11 = t148;

    // 0x1428451c4: add eax, r12d
    rax = t149;

    // 0x1428451c7: mov esi, eax
    rsi = t149;

    // 0x1428451c9: and esi, edx
    rsi = t150;

    // 0x1428451cb: sub eax, ebx
    rax = t151;

    // 0x1428451cd: sub eax, r11d
    rax = t152;

    // 0x1428451d0: mov r15d, eax
    r15 = t152;

    // 0x1428451d3: and r15d, edx
    r15 = t153;

    // 0x1428451e0: and rdx, r8
    rdx = t154;

    // 0x1428451e3: shl rax, 0x2a
    rax = t155;

    // 0x1428451e7: or rdx, rax
    rdx = t156;

    // 0x1428451ea: mov r13, qword ptr [rbp - 0x30]
    r13 = v2805;

    // 0x1428451ee: mov rcx, r13
    rcx = v7157;

    // 0x1428451f1: shr rcx, 0x3f
    rcx = t157;

    // 0x1428451f5: mov r8, r13
    r8 = v7157;

    // 0x1428451f8: shr r8, 0x3e
    r8 = t158;

    // 0x1428451fc: xor r8d, ecx
    r8 = t159;

    // 0x1428451ff: and r9b, byte ptr [rbp - 0x18]
    r9 = t160;

    // 0x142845203: or r14b, r9b
    r14 = t161;

    // 0x14284520d: sete al
    rax = t162;

    // 0x142845210: and al, r14b
    rax = t163;

    // 0x14284521a: setb r9b
    r9 = t164;

    // 0x14284521e: or r9b, al
    r9 = t165;

    // 0x142845221: xor r9b, r8b
    r9 = t166;

    // 0x142845224: and r10b, byte ptr [rbp - 0x60]
    r10 = t167;

    // 0x142845228: or dil, r10b
    rdi = t168;

    // 0x14284522b: add r11d, ebx
    r11 = t169;

    // 0x14284522e: sete al
    rax = t170;

    // 0x142845231: and al, dil
    rax = t171;

    // 0x142845237: seta cl
    rcx = t172;

    // 0x14284523a: or cl, al
    rcx = t173;

    // 0x14284523c: xor cl, r9b
    rcx = t174;

    // 0x14284523f: movzx eax, cl
    rax = t175;

    // 0x142845242: shl rax, 0x3f
    rax = t176;

    // 0x142845246: mov rsi, rdx
    rsi = v7150;

    // 0x142845249: btr rsi, 0x3f
    rsi = t177;

    // 0x14284524e: or rsi, rax
    rsi = t178;

    // 0x142845255: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5403;

    // 0x142845259: mov r10, qword ptr [rbp - 0x78]
    r10 = v5436;

    // 0x14284525d: or rdx, r10
    rdx = t179;

    // 0x142845260: mov rax, r13
    rax = v7157;

    // 0x142845263: sub rax, rsi
    rax = t180;

    // 0x142845266: mov rcx, rax
    rcx = v7344;

    // 0x142845269: imul rcx, rdx
    rcx = t181;

    // 0x14284526d: mov r13, rdx
    r13 = v7335;

    // 0x142845270: lea rdx, [rcx + rsi]
    rdx = t182;

    // 0x142845274: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2907;

    // 0x14284527b: sub rsi, rdx
    rsi = t183;

    // 0x14284527e: mov r11, qword ptr [rbp - 0x130]
    r11 = v5785;

    // 0x142845285: imul rsi, r11
    rsi = v7364;

    // 0x142845289: add rdx, rsi
    rdx = t184;

    // 0x14284528c: add rsi, rcx
    rsi = t185;

    // 0x14284528f: sub rax, rsi
    rax = t186;

    // 0x142845292: mov r14, qword ptr [rbp - 0x70]
    r14 = v6034;

    // 0x14284529a: add rax, rdx
    rax = v7378;

    // 0x1428452a7: mov r9, qword ptr [rbp - 0x40]
    r9 = v6236;

    // 0x1428452ab: mov rsi, r9
    rsi = v7418;

    // 0x1428452b8: mov rdi, rcx
    rdi = v7437;

    // 0x1428452ce: mov rsi, r9
    rsi = v7418;

    // 0x1428452d5: mov r8, r9
    r8 = v7418;

    // 0x142845311: sub rsi, rax
    rsi = t187;

    // 0x142845319: sub rcx, rax
    rcx = t188;

    // 0x14284531c: add rax, rsi
    rax = v7408;

    // 0x14284531f: sub rcx, rsi
    rcx = v7578;

    // 0x142845322: mov r12, qword ptr [rbp - 0x48]
    r12 = v6532;

    // 0x14284532a: add rcx, rax
    rcx = v7586;

    // 0x14284532d: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x142845334: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6693;

    // 0x14284534a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3745;

    // 0x142845351: or rcx, rax
    rcx = v7646;

    // 0x14284535e: add rdx, qword ptr [rbp - 0x98]
    rdx = t189;

    // 0x142845365: imul rdx, r10
    rdx = t190;

    // 0x142845369: mov rax, qword ptr [rbp - 0xd8]
    rax = v2953;

    // 0x142845370: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2792;

    // 0x142845377: add rdx, rax
    rdx = t191;

    // 0x142845381: mov rsi, r14
    rsi = v7402;

    // 0x142845384: or rcx, r14
    rcx = v7402;

    // 0x142845398: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2833;

    // 0x1428453a2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3044;

    // 0x1428453a6: sub rcx, rax
    rcx = t192;

    // 0x1428453a9: mov r14, rax
    r14 = v7731;

    // 0x1428453ba: lea r15, [rcx + rbx]
    r15 = t193;

    // 0x1428453be: mov r10, r13
    r10 = v7358;

    // 0x1428453c1: imul r15, r13
    r15 = t194;

    // 0x1428453c5: sub rbx, r15
    rbx = t195;

    // 0x1428453c8: mov rax, qword ptr [rbp - 0xe0]
    rax = v3031;

    // 0x1428453d3: add rax, rbx
    rax = t196;

    // 0x1428453d6: sub rax, r14
    rax = t197;

    // 0x1428453d9: imul rax, r11
    rax = v7800;

    // 0x1428453e4: add rcx, rbx
    rcx = t198;

    // 0x1428453e7: sub rcx, rax
    rcx = t199;

    // 0x142845436: sub rax, rdx
    rax = t200;

    // 0x14284544b: imul rcx, qword ptr [rbp - 0x100]
    rcx = t201;

    // 0x14284545d: add rax, rcx
    rax = t202;

    // 0x142845460: imul rax, r13
    rax = t203;

    // 0x14284546f: sub rcx, rax
    rcx = t204;

    // 0x14284547c: add rdx, rcx
    rdx = t205;

    // 0x14284547f: imul rdx, r11
    rdx = v7990;

    // 0x14284548a: sub rcx, rdx
    rcx = t206;

    // 0x142845497: add rdx, rcx
    rdx = t207;

    // 0x14284549e: mov r13, rdx
    r13 = v8031;

    // 0x1428454a8: mov rdx, rsi
    rdx = v7707;

    // 0x1428454ab: or rdx, r11
    rdx = v7372;

    // 0x1428454ae: mov al, byte ptr [rbp - 1]
    rax = t208;

    // 0x1428454b4: mov sil, byte ptr [rbp - 2]
    rsi = t209;

    // 0x1428454b8: or sil, al
    rsi = t209;

    // 0x1428454bb: and sil, r8b
    rsi = t210;

    // 0x1428454be: mov rax, qword ptr [rbp - 0x168]
    rax = v2818;

    // 0x1428454c5: mov r9, qword ptr [rbp - 0x138]
    r9 = v5975;

    // 0x1428454cf: mov r11, rdx
    r11 = v8050;

    // 0x1428454d2: mov r8, qword ptr [rbp - 0x50]
    r8 = v6414;

    // 0x1428454d6: or r11, r8
    r11 = v8094;

    // 0x1428454d9: or r11, r12
    r11 = v8098;

    // 0x1428454dc: movzx edi, sil
    rdi = t211;

    // 0x1428454e0: or rdi, r11
    rdi = t212;

    // 0x1428454e3: imul rax, rdi
    rax = t213;

    // 0x1428454e7: add rax, r9
    rax = t214;

    // 0x1428454ea: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2673;

    // 0x1428454f5: mov r12, qword ptr [rbp - 0x90]
    r12 = v6009;

    // 0x1428454fc: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2805;

    // 0x142845500: sub r12, rsi
    r12 = t215;

    // 0x142845503: imul r12, r10
    r12 = t216;

    // 0x142845507: add r12, rsi
    r12 = t217;

    // 0x142845514: mov r10, qword ptr [rbp - 0x38]
    r10 = v2792;

    // 0x14284551f: mov r9, qword ptr [rbp - 0x40]
    r9 = v6236;

    // 0x142845526: sub r10, r14
    r10 = v8197;

    // 0x14284553a: sub rcx, r13
    rcx = v8013;

    // 0x142845547: add r13, rcx
    r13 = t218;

    // 0x14284554e: sub rcx, r13
    rcx = v8231;

    // 0x14284555b: add r10, rcx
    r10 = t219;

    // 0x14284555e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6532;

    // 0x14284556a: or rcx, r8
    rcx = v8096;

    // 0x14284556d: mov rax, qword ptr [rbp - 0xc8]
    rax = v2907;

    // 0x142845574: sub rax, r12
    rax = t220;

    // 0x142845577: imul rax, rdx
    rax = v8290;

    // 0x14284557b: add rax, r12
    rax = t221;

    // 0x14284557e: mov r8, r9
    r8 = v8195;

    // 0x142845581: add r9, r14
    r9 = v8195;

    // 0x142845588: sub r8, rax
    r8 = t222;

    // 0x14284558f: add r8, rax
    r8 = v8302;

    // 0x142845592: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2673;

    // 0x14284559d: mov rax, qword ptr [rbp - 0x178]
    rax = v2940;

    // 0x1428455a4: mov r8, qword ptr [rbp - 0x140]
    r8 = v5958;

    // 0x1428455ab: sub rax, r8
    rax = t223;

    // 0x1428455ae: imul rax, rdi
    rax = t224;

    // 0x1428455b2: add rax, r8
    rax = t225;

    // 0x1428455bc: mov rax, qword ptr [rbp - 0x158]
    rax = v3536;

    // 0x1428455ca: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2966;

    // 0x1428455d1: add rax, r9
    rax = v8401;

    // 0x1428455d4: mov r12, qword ptr [rbp - 0x20]
    r12 = v7358;

    // 0x1428455d8: or rdx, r12
    rdx = t226;

    // 0x1428455db: imul rdx, rax
    rdx = t227;

    // 0x1428455f7: sub r8, rdx
    r8 = t228;

    // 0x142845604: add rax, r8
    rax = t229;

    // 0x142845607: add rdx, qword ptr [rbp - 0x108]
    rdx = t230;

    // 0x142845612: add rdx, rax
    rdx = v8467;

    // 0x14284561c: mov rax, qword ptr [rbp - 0x180]
    rax = v2979;

    // 0x142845623: add rbx, rax
    rbx = t231;

    // 0x142845626: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5992;

    // 0x14284562d: sub rax, rdx
    rax = t232;

    // 0x142845630: imul rax, rdi
    rax = t233;

    // 0x142845634: add rax, rdx
    rax = t234;

    // 0x142845641: mov rdx, qword ptr [rbp - 0x188]
    rdx = v2992;

    // 0x142845648: sub rdx, rax
    rdx = v8543;

    // 0x14284564b: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7709;

    // 0x142845652: or r8, rcx
    r8 = v8281;

    // 0x142845659: add r8, rax
    r8 = v8541;

    // 0x142845663: mov rax, qword ptr [rbp - 0x170]
    rax = v3005;

    // 0x14284566a: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5924;

    // 0x142845671: sub rax, rdx
    rax = t235;

    // 0x142845674: imul rax, rdi
    rax = t236;

    // 0x142845678: add rax, rdx
    rax = t237;

    // 0x142845682: mov rax, qword ptr [rbp - 0xb0]
    rax = v5907;

    // 0x142845689: mov r9, qword ptr [rbp - 0x28]
    r9 = v7313;

    // 0x14284568d: sub rax, r9
    rax = t238;

    // 0x142845690: imul rax, r12
    rax = t239;

    // 0x142845694: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3018;

    // 0x14284569b: sub rdx, r9
    rdx = t240;

    // 0x14284569e: add r9, rax
    r9 = t241;

    // 0x1428456a1: sub rdx, rax
    rdx = t242;

    // 0x1428456a4: imul rdx, r11
    rdx = v8654;

    // 0x1428456a8: add rdx, r9
    rdx = t243;

    // 0x1428456b2: mov rax, qword ptr [rbp - 0xb8]
    rax = v5941;

    // 0x1428456b9: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7779;

    // 0x1428456bd: sub rdx, rax
    rdx = t244;

    // 0x1428456c0: imul rdx, rdi
    rdx = t245;

    // 0x1428456c4: add rdx, rax
    rdx = t246;

    // 0x1428456ce: mov rax, qword ptr [rbp - 0x68]
    rax = v7731;

    // 0x1428456d2: sub rbx, rax
    rbx = t247;

    // 0x1428456d5: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7808;

    // 0x1428456dc: sub rbx, rdx
    rbx = t248;

    // 0x1428456df: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7839;

    // 0x1428456e3: sub rbx, rdi
    rbx = v8732;

    // 0x1428456ea: add r15, rax
    r15 = t249;

    // 0x1428456ed: add r15, rdx
    r15 = t250;

    // 0x1428456f0: add r15, rdi
    r15 = v8762;

    // 0x1428456fd: add rax, r15
    rax = t251;

    // 0x142845700: add rax, rbx
    rax = v8780;

    // 0x14284570a: add rsi, qword ptr [rbp - 0x38]
    rsi = v8312;

    // 0x142845726: add rax, qword ptr [rbp - 0x78]
    rax = v8828;

    // 0x14284573b: add rax, qword ptr [rbp - 0x98]
    rax = t252;

    // 0x142845742: add rax, qword ptr [rbp - 0x18]
    rax = v8857;

    // 0x14284574d: mov rax, qword ptr [rbp - 0x30]
    rax = v8176;

    // 0x142845769: imul rax, qword ptr [rbp - 0x100]
    rax = t253;

    // 0x142845771: add rax, qword ptr [rbp - 0xd8]
    rax = t254;

    // 0x142845778: add rax, qword ptr [rbp - 0x128]
    rax = t255;

    // 0x14284577f: add rax, qword ptr [rbp - 0x120]
    rax = t256;

    // 0x142845786: add rax, qword ptr [rbp - 0x118]
    rax = v8927;

    // 0x14284578d: add rax, r13
    rax = v8935;

    // 0x142845790: add rax, r10
    rax = v8943;

    // 0x14284579d: add rcx, rax
    rcx = t257;

    // 0x1428457a0: add rcx, qword ptr [rbp - 0x10]
    rcx = t258;

    // 0x1428457a4: mov r12, r14
    r12 = v8351;

    // 0x1428457ae: pop rbp
    rbp = v2057;

    // 0x140393b38: mov rsp, r12
    rsp = v8977;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7608;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8127;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8343;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8380;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8479;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8522;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8566;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8601;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8666;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8701;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8788;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003ef1c: mov rax, rcx
    rax = v9005;

    // 0x14003ef1f: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14003ef29: mov r9, rdx
    r9 = v9061;

    // 0x14003ef2c: imul r9, r8
    r9 = t259;

    // 0x14003ef30: mov r10, r9
    r10 = v9121;

    // 0x14003ef33: shr r10, 0x20
    r10 = t260;

    // 0x14003ef37: mov rcx, r9
    rcx = v9121;

    // 0x14003ef3a: shr rcx, 0x3c
    rcx = t261;

    // 0x14003ef3e: shr r10, cl
    r10 = t262;

    // 0x14003ef41: xor r10, r9
    r10 = t263;

    // 0x14003ef44: imul r10, r8
    r10 = t264;

    // 0x14003ef48: xor r10, rdx
    r10 = t265;

    // 0x14003ef4b: mov bl, byte ptr [rax + 8]
    rbx = t266;

    // 0x14003ef4e: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14003ef61: imul rax, r10
    rax = t267;

    // 0x14003ef6f: xor rcx, rdx
    rcx = t268;

    // 0x14003ef72: xor rcx, rax
    rcx = t269;

    // 0x14003ef7f: imul rax, r10
    rax = t270;

    // 0x14003ef8a: sub rdx, rax
    rdx = t271;

    // 0x14003ef8d: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t272;
    *(uint8_t*)0x7fff001fee4e = t273;
    *(uint8_t*)0x7fff001fee4d = t274;
    *(uint8_t*)0x7fff001fee4c = t275;
    *(uint8_t*)0x7fff001fee4b = t276;
    *(uint8_t*)0x7fff001fee4a = t277;
    *(uint8_t*)0x7fff001fee49 = t278;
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
    *(uint8_t*)0x7fff001fee77 = t279;
    *(uint8_t*)0x7fff001fee76 = t280;
    *(uint8_t*)0x7fff001fee75 = t281;
    *(uint8_t*)0x7fff001fee74 = t282;
    *(uint8_t*)0x7fff001fee73 = t283;
    *(uint8_t*)0x7fff001fee72 = t284;
    *(uint8_t*)0x7fff001fee71 = t285;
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
    *(uint8_t*)0x7fff001fee97 = t286;
    *(uint8_t*)0x7fff001fee96 = t287;
    *(uint8_t*)0x7fff001fee95 = t288;
    *(uint8_t*)0x7fff001fee94 = t289;
    *(uint8_t*)0x7fff001fee93 = t290;
    *(uint8_t*)0x7fff001fee92 = t291;
    *(uint8_t*)0x7fff001fee91 = t292;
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
    *(uint8_t*)0x7fff001feecf = t293;
    *(uint8_t*)0x7fff001feece = t294;
    *(uint8_t*)0x7fff001feecd = t295;
    *(uint8_t*)0x7fff001feecc = t296;
    *(uint8_t*)0x7fff001feecb = t297;
    *(uint8_t*)0x7fff001feeca = t298;
    *(uint8_t*)0x7fff001feec9 = t299;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t300;
    *(uint8_t*)0x7fff001fee26 = t301;
    *(uint8_t*)0x7fff001fee25 = t302;
    *(uint8_t*)0x7fff001fee24 = t303;
    *(uint8_t*)0x7fff001fee23 = t304;
    *(uint8_t*)0x7fff001fee22 = t305;
    *(uint8_t*)0x7fff001fee21 = t306;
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
    *(uint8_t*)0x7fff001fef2f = t307;
    *(uint8_t*)0x7fff001fef2e = t308;
    *(uint8_t*)0x7fff001fef2d = t309;
    *(uint8_t*)0x7fff001fef2c = t310;
    *(uint8_t*)0x7fff001fef2b = t311;
    *(uint8_t*)0x7fff001fef2a = t312;
    *(uint8_t*)0x7fff001fef29 = t313;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t314;
    *(uint8_t*)0x7fff001fef3e = t315;
    *(uint8_t*)0x7fff001fef3d = t316;
    *(uint8_t*)0x7fff001fef3c = t317;
    *(uint8_t*)0x7fff001fef3b = t318;
    *(uint8_t*)0x7fff001fef3a = t319;
    *(uint8_t*)0x7fff001fef39 = t320;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t321;
    *(uint8_t*)0x7fff001fef46 = t322;
    *(uint8_t*)0x7fff001fef45 = t323;
    *(uint8_t*)0x7fff001fef44 = t324;
    *(uint8_t*)0x7fff001fef43 = t325;
    *(uint8_t*)0x7fff001fef42 = t326;
    *(uint8_t*)0x7fff001fef41 = t327;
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
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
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
    *(uint8_t*)0x7fff001fef97 = t335;
    *(uint8_t*)0x7fff001fef96 = t336;
    *(uint8_t*)0x7fff001fef95 = t337;
    *(uint8_t*)0x7fff001fef94 = t338;
    *(uint8_t*)0x7fff001fef93 = t339;
    *(uint8_t*)0x7fff001fef92 = t340;
    *(uint8_t*)0x7fff001fef91 = t341;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t342;
    *(uint8_t*)0x7fff001fef9e = t343;
    *(uint8_t*)0x7fff001fef9d = t344;
    *(uint8_t*)0x7fff001fef9c = t345;
    *(uint8_t*)0x7fff001fef9b = t346;
    *(uint8_t*)0x7fff001fef9a = t347;
    *(uint8_t*)0x7fff001fef99 = t348;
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
    *(uint8_t*)0x7fff001fefb7 = t349;
    *(uint8_t*)0x7fff001fefb6 = t350;
    *(uint8_t*)0x7fff001fefb5 = t351;
    *(uint8_t*)0x7fff001fefb4 = t352;
    *(uint8_t*)0x7fff001fefb3 = t353;
    *(uint8_t*)0x7fff001fefb2 = t354;
    *(uint8_t*)0x7fff001fefb1 = t355;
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

    // 0x1403d2c67: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419a6753: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419a6764: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142844330: push rbp
    *(uint8_t*)0x7fff001fee37 = t328;
    *(uint8_t*)0x7fff001fee36 = t329;
    *(uint8_t*)0x7fff001fee35 = t330;
    *(uint8_t*)0x7fff001fee34 = t331;
    *(uint8_t*)0x7fff001fee33 = t332;
    *(uint8_t*)0x7fff001fee32 = t333;
    *(uint8_t*)0x7fff001fee31 = t334;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14284433f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x142844348: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t356;
    *(uint8_t*)0x7fff001fee06 = t357;
    *(uint8_t*)0x7fff001fee05 = t358;
    *(uint8_t*)0x7fff001fee04 = t359;
    *(uint8_t*)0x7fff001fee03 = t360;
    *(uint8_t*)0x7fff001fee02 = t361;
    *(uint8_t*)0x7fff001fee01 = t362;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x142844351: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v2818;

    // 0x14284437f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x63334f7fc7fbd765;

    // 0x142844382: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142844393: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x63334f7fc7fbd766;

    // 0x1428443bc: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t363;
    *(uint8_t*)0x7fff001fed6e = t364;
    *(uint8_t*)0x7fff001fed6d = t365;
    *(uint8_t*)0x7fff001fed6c = t366;
    *(uint8_t*)0x7fff001fed6b = t367;
    *(uint8_t*)0x7fff001fed6a = t368;
    *(uint8_t*)0x7fff001fed69 = t369;
    *(uint64_t*)0x7fff001fed68 = v2907;

    // 0x1428443d5: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = t370;
    *(uint8_t*)0x7fff001fecbe = t371;
    *(uint8_t*)0x7fff001fecbd = t372;
    *(uint8_t*)0x7fff001fecbc = t373;
    *(uint8_t*)0x7fff001fecbb = t374;
    *(uint8_t*)0x7fff001fecba = t375;
    *(uint8_t*)0x7fff001fecb9 = t376;
    *(uint64_t*)0x7fff001fecb8 = v2940;

    // 0x1428443e4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2953;

    // 0x1428443f3: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2966;

    // 0x142844402: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t377;
    *(uint8_t*)0x7fff001fecb6 = t378;
    *(uint8_t*)0x7fff001fecb5 = t379;
    *(uint8_t*)0x7fff001fecb4 = t380;
    *(uint8_t*)0x7fff001fecb3 = t381;
    *(uint8_t*)0x7fff001fecb2 = t382;
    *(uint8_t*)0x7fff001fecb1 = t383;
    *(uint64_t*)0x7fff001fecb0 = v2979;

    // 0x142844411: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t384;
    *(uint8_t*)0x7fff001fecae = t385;
    *(uint8_t*)0x7fff001fecad = t386;
    *(uint8_t*)0x7fff001fecac = t387;
    *(uint8_t*)0x7fff001fecab = t388;
    *(uint8_t*)0x7fff001fecaa = t389;
    *(uint8_t*)0x7fff001feca9 = t390;
    *(uint64_t*)0x7fff001feca8 = v2992;

    // 0x142844420: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t391;
    *(uint8_t*)0x7fff001fecc6 = t392;
    *(uint8_t*)0x7fff001fecc5 = t393;
    *(uint8_t*)0x7fff001fecc4 = t394;
    *(uint8_t*)0x7fff001fecc3 = t395;
    *(uint8_t*)0x7fff001fecc2 = t396;
    *(uint8_t*)0x7fff001fecc1 = t397;
    *(uint64_t*)0x7fff001fecc0 = v3005;

    // 0x14284442f: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t398;
    *(uint8_t*)0x7fff001fed26 = t399;
    *(uint8_t*)0x7fff001fed25 = t400;
    *(uint8_t*)0x7fff001fed24 = t401;
    *(uint8_t*)0x7fff001fed23 = t402;
    *(uint8_t*)0x7fff001fed22 = t403;
    *(uint8_t*)0x7fff001fed21 = t404;
    *(uint64_t*)0x7fff001fed20 = v3018;

    // 0x14284443e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t405;
    *(uint8_t*)0x7fff001fed56 = t406;
    *(uint8_t*)0x7fff001fed55 = t407;
    *(uint8_t*)0x7fff001fed54 = t408;
    *(uint8_t*)0x7fff001fed53 = t409;
    *(uint8_t*)0x7fff001fed52 = t410;
    *(uint8_t*)0x7fff001fed51 = t411;
    *(uint64_t*)0x7fff001fed50 = v3031;

    // 0x14284444d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t412;
    *(uint8_t*)0x7fff001fedde = t413;
    *(uint8_t*)0x7fff001feddd = t414;
    *(uint8_t*)0x7fff001feddc = t415;
    *(uint8_t*)0x7fff001feddb = t416;
    *(uint8_t*)0x7fff001fedda = t417;
    *(uint8_t*)0x7fff001fedd9 = t418;
    *(uint64_t*)0x7fff001fedd8 = v3044;

    // 0x14284445b: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed4f = t384;
    *(uint8_t*)0x7fff001fed4e = t385;
    *(uint8_t*)0x7fff001fed4d = t386;
    *(uint8_t*)0x7fff001fed4c = t387;
    *(uint8_t*)0x7fff001fed4b = t388;
    *(uint8_t*)0x7fff001fed4a = t389;
    *(uint8_t*)0x7fff001fed49 = t390;
    *(uint64_t*)0x7fff001fed48 = v2992;

    // 0x142844493: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001fed4f = t363;
    *(uint8_t*)0x7fff001fed4e = t364;
    *(uint8_t*)0x7fff001fed4d = t365;
    *(uint8_t*)0x7fff001fed4c = t366;
    *(uint8_t*)0x7fff001fed4b = t367;
    *(uint8_t*)0x7fff001fed4a = t368;
    *(uint8_t*)0x7fff001fed49 = t369;
    *(uint64_t*)0x7fff001fed48 = v2907;

    // 0x1428444cb: mov qword ptr [rdx + rax], r11
    *(uint8_t*)0x7fff001fed4f = t377;
    *(uint8_t*)0x7fff001fed4e = t378;
    *(uint8_t*)0x7fff001fed4d = t379;
    *(uint8_t*)0x7fff001fed4c = t380;
    *(uint8_t*)0x7fff001fed4b = t381;
    *(uint8_t*)0x7fff001fed4a = t382;
    *(uint8_t*)0x7fff001fed49 = t383;
    *(uint64_t*)0x7fff001fed48 = v2979;

    // 0x142844503: mov qword ptr [rdx + rax], r14
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x14284453b: mov qword ptr [rdx + rax], rbx
    *(uint8_t*)0x7fff001fed4f = t370;
    *(uint8_t*)0x7fff001fed4e = t371;
    *(uint8_t*)0x7fff001fed4d = t372;
    *(uint8_t*)0x7fff001fed4c = t373;
    *(uint8_t*)0x7fff001fed4b = t374;
    *(uint8_t*)0x7fff001fed4a = t375;
    *(uint8_t*)0x7fff001fed49 = t376;
    *(uint64_t*)0x7fff001fed48 = v2940;

    // 0x142844573: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001fed4f = t405;
    *(uint8_t*)0x7fff001fed4e = t406;
    *(uint8_t*)0x7fff001fed4d = t407;
    *(uint8_t*)0x7fff001fed4c = t408;
    *(uint8_t*)0x7fff001fed4b = t409;
    *(uint8_t*)0x7fff001fed4a = t410;
    *(uint8_t*)0x7fff001fed49 = t411;
    *(uint64_t*)0x7fff001fed48 = v3031;

    // 0x1428445ab: mov qword ptr [rdx + rax], r9
    *(uint8_t*)0x7fff001fed4f = t391;
    *(uint8_t*)0x7fff001fed4e = t392;
    *(uint8_t*)0x7fff001fed4d = t393;
    *(uint8_t*)0x7fff001fed4c = t394;
    *(uint8_t*)0x7fff001fed4b = t395;
    *(uint8_t*)0x7fff001fed4a = t396;
    *(uint8_t*)0x7fff001fed49 = t397;
    *(uint64_t*)0x7fff001fed48 = v3005;

    // 0x1428445ea: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed4f = t419;
    *(uint8_t*)0x7fff001fed4e = t420;
    *(uint8_t*)0x7fff001fed4d = t421;
    *(uint8_t*)0x7fff001fed4c = t422;
    *(uint8_t*)0x7fff001fed4b = t423;
    *(uint8_t*)0x7fff001fed4a = t424;
    *(uint8_t*)0x7fff001fed49 = t425;
    *(uint64_t*)0x7fff001fed48 = v3493;

    // 0x142844622: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x85;
    *(uint8_t*)0x7fff001fecde = 0xd6;
    *(uint8_t*)0x7fff001fecdd = 0xd5;
    *(uint8_t*)0x7fff001fecdc = 0x64;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0x3a;
    *(uint8_t*)0x7fff001fecd9 = 0xf;
    *(uint64_t*)0x7fff001fecd8 = v3536;

    // 0x14284462c: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x3c;
    *(uint8_t*)0x7fff001fecd6 = 0xf7;
    *(uint8_t*)0x7fff001fecd5 = 0x7c;
    *(uint8_t*)0x7fff001fecd4 = 0xfb;
    *(uint8_t*)0x7fff001fecd3 = 0xc2;
    *(uint8_t*)0x7fff001fecd2 = 0x10;
    *(uint8_t*)0x7fff001fecd1 = 0x8d;
    *(uint64_t*)0x7fff001fecd0 = v3555;

    // 0x142844647: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x7a;
    *(uint8_t*)0x7fff001fed2e = 0x29;
    *(uint8_t*)0x7fff001fed2d = 0xaa;
    *(uint8_t*)0x7fff001fed2c = 0x9a;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0xe5;
    *(uint8_t*)0x7fff001fed29 = 0xe0;
    *(uint64_t*)0x7fff001fed28 = v3588;

    // 0x14284464e: mov qword ptr [rax + rdi], rdx
    *(uint64_t*)0x7fff001fed48 = v3517;

    // 0x14284468a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3669;

    // 0x1428446c8: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x3f4944310be133d1;

    // 0x1428446cf: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v3745;

    // 0x1428446e2: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x3f4944310be133d2;

    // 0x142844719: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc3b61eb695082d00;

    // 0x142844746: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v3885;

    // 0x1428447b7: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3775;

    // 0x1428447c5: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4032;

    // 0x1428447fc: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4103;

    // 0x14284482d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4165;

    // 0x14284485b: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4225;

    // 0x142844889: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4285;

    // 0x1428448ba: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4345;

    // 0x1428448eb: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4405;

    // 0x142844916: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v4163;

    // 0x142844923: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4476;

    // 0x142844971: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3835;

    // 0x14284497c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4594;

    // 0x1428449aa: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4644;

    // 0x1428449c5: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1428449fb: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4735;

    // 0x142844ac8: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4971;

    // 0x142844b10: mov qword ptr [rcx + rsi], r14
    *(uint64_t*)0x7fff001fed48 = v5044;

    // 0x142844b2a: cmp r12, rax
    *(bytes<0>*)<sym> = t426;

    // 0x142844b5f: and r10d, r11d
    *(bytes<0>*)<sym> = t427;

    // 0x142844b65: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t428;
    *(uint8_t*)0x7fff001fed36 = t429;
    *(uint8_t*)0x7fff001fed35 = t430;
    *(uint8_t*)0x7fff001fed34 = t431;
    *(uint8_t*)0x7fff001fed33 = t432;
    *(uint8_t*)0x7fff001fed32 = t433;
    *(uint8_t*)0x7fff001fed31 = t434;
    *(uint64_t*)0x7fff001fed30 = v5141;

    // 0x142844c44: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5403;

    // 0x142844c57: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t435;
    *(uint8_t*)0x7fff001fee2e = t435;

    // 0x142844c5b: and eax, r15d
    *(bytes<0>*)<sym> = t436;

    // 0x142844c61: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t437;
    *(uint8_t*)0x7fff001fedbe = t438;
    *(uint8_t*)0x7fff001fedbd = t439;
    *(uint8_t*)0x7fff001fedbc = t440;
    *(uint8_t*)0x7fff001fedbb = t441;
    *(uint8_t*)0x7fff001fedba = t442;
    *(uint8_t*)0x7fff001fedb9 = t443;
    *(uint64_t*)0x7fff001fedb8 = v5436;

    // 0x142844c94: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t444;
    *(uint8_t*)0x7fff001fed9e = t445;
    *(uint8_t*)0x7fff001fed9d = t446;
    *(uint8_t*)0x7fff001fed9c = t447;
    *(uint8_t*)0x7fff001fed9b = t448;
    *(uint8_t*)0x7fff001fed9a = t449;
    *(uint8_t*)0x7fff001fed99 = t450;
    *(uint64_t*)0x7fff001fed98 = v5507;

    // 0x142844d88: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5785;

    // 0x142844dd4: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xef;
    *(uint64_t*)0x7fff001ff008 = v5853;

    // 0x142844def: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbb9212d32a62f016;

    // 0x142844e04: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7a;
    *(uint8_t*)0x7fff001fed86 = 0x29;
    *(uint8_t*)0x7fff001fed85 = 0xaa;
    *(uint8_t*)0x7fff001fed84 = 0x9a;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0xe5;
    *(uint8_t*)0x7fff001fed81 = 0xe0;
    *(uint64_t*)0x7fff001fed80 = v5907;

    // 0x142844e1d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x7a;
    *(uint8_t*)0x7fff001fecee = 0x29;
    *(uint8_t*)0x7fff001feced = 0xaa;
    *(uint8_t*)0x7fff001fecec = 0x9a;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0xe5;
    *(uint8_t*)0x7fff001fece9 = 0xe0;
    *(uint64_t*)0x7fff001fece8 = v5924;

    // 0x142844e36: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x7a;
    *(uint8_t*)0x7fff001fed7e = 0x29;
    *(uint8_t*)0x7fff001fed7d = 0xaa;
    *(uint8_t*)0x7fff001fed7c = 0x9a;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0xe5;
    *(uint8_t*)0x7fff001fed79 = 0xe0;
    *(uint64_t*)0x7fff001fed78 = v5941;

    // 0x142844e52: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x7a;
    *(uint8_t*)0x7fff001fecf6 = 0x29;
    *(uint8_t*)0x7fff001fecf5 = 0xaa;
    *(uint8_t*)0x7fff001fecf4 = 0x9a;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0xe5;
    *(uint8_t*)0x7fff001fecf1 = 0xe0;
    *(uint64_t*)0x7fff001fecf0 = v5958;

    // 0x142844e6e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x7a;
    *(uint8_t*)0x7fff001fecfe = 0x29;
    *(uint8_t*)0x7fff001fecfd = 0xaa;
    *(uint8_t*)0x7fff001fecfc = 0x9a;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0xe5;
    *(uint8_t*)0x7fff001fecf9 = 0xe0;
    *(uint64_t*)0x7fff001fecf8 = v5975;

    // 0x142844e8a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x7a;
    *(uint8_t*)0x7fff001fed96 = 0x29;
    *(uint8_t*)0x7fff001fed95 = 0xaa;
    *(uint8_t*)0x7fff001fed94 = 0x9a;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0xe5;
    *(uint8_t*)0x7fff001fed91 = 0xe0;
    *(uint64_t*)0x7fff001fed90 = v5992;

    // 0x142844ea3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x7a;
    *(uint8_t*)0x7fff001feda6 = 0x29;
    *(uint8_t*)0x7fff001feda5 = 0xaa;
    *(uint8_t*)0x7fff001feda4 = 0x9a;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0xe5;
    *(uint8_t*)0x7fff001feda1 = 0xe0;
    *(uint64_t*)0x7fff001feda0 = v6009;

    // 0x142844ecd: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6034;

    // 0x142844f00: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xf6;
    *(uint8_t*)0x7fff001fed8e = 0xc4;
    *(uint8_t*)0x7fff001fed8d = 0x72;
    *(uint8_t*)0x7fff001fed8c = 0xa8;
    *(uint8_t*)0x7fff001fed8b = 0x1d;
    *(uint8_t*)0x7fff001fed8a = 0x43;
    *(uint8_t*)0x7fff001fed89 = 0x23;
    *(uint64_t*)0x7fff001fed88 = v6105;

    // 0x142844f24: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t451;
    *(uint8_t*)0x7fff001fee26 = t452;
    *(uint8_t*)0x7fff001fee25 = t453;
    *(uint8_t*)0x7fff001fee24 = t454;
    *(uint8_t*)0x7fff001fee23 = t455;
    *(uint8_t*)0x7fff001fee22 = t456;
    *(uint8_t*)0x7fff001fee21 = t457;
    *(uint64_t*)0x7fff001fee20 = v6155;

    // 0x142844fdf: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0xb5;
    *(uint8_t*)0x7fff001fed46 = 0xc5;
    *(uint8_t*)0x7fff001fed45 = 0x3a;
    *(uint8_t*)0x7fff001fed44 = 0xf5;
    *(uint8_t*)0x7fff001fed43 = 0xe7;
    *(uint8_t*)0x7fff001fed42 = 0x15;
    *(uint8_t*)0x7fff001fed41 = 0x5;
    *(uint64_t*)0x7fff001fed40 = v2833;

    // 0x142844ffb: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6414;

    // 0x142845013: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x7a;
    *(uint8_t*)0x7fff001fedf6 = 0x29;
    *(uint8_t*)0x7fff001fedf5 = 0xaa;
    *(uint8_t*)0x7fff001fedf4 = 0x9a;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0xe5;
    *(uint8_t*)0x7fff001fedf1 = 0xe0;
    *(uint64_t*)0x7fff001fedf0 = v6236;

    // 0x142845049: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8196d432412ed84a;

    // 0x14284505f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6532;

    // 0x142845092: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0xa4;
    *(uint8_t*)0x7fff001fedb6 = 0xaa;
    *(uint8_t*)0x7fff001fedb5 = 0x50;
    *(uint8_t*)0x7fff001fedb4 = 0x3;
    *(uint8_t*)0x7fff001fedb3 = 0xb;
    *(uint8_t*)0x7fff001fedb2 = 0x99;
    *(uint8_t*)0x7fff001fedb1 = 0x98;
    *(uint64_t*)0x7fff001fedb0 = v6603;

    // 0x1428450cb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t458;
    *(uint8_t*)0x7fff001fee26 = t459;
    *(uint8_t*)0x7fff001fee25 = t460;
    *(uint8_t*)0x7fff001fee24 = t461;
    *(uint8_t*)0x7fff001fee23 = t462;
    *(uint8_t*)0x7fff001fee22 = t463;
    *(uint8_t*)0x7fff001fee21 = t464;
    *(uint64_t*)0x7fff001fee20 = v6693;

    // 0x1428450d3: mov eax, edi
    *(bytes<0>*)<sym> = t465;

    // 0x1428450d5: and eax, 0xf2163
    *(bytes<0>*)<sym> = t466;

    // 0x1428450da: add eax, eax
    *(bytes<0>*)<sym> = t467;

    // 0x1428450e1: lea esi, [rdi + rdx]
    *(bytes<0>*)<sym> = t468;

    // 0x1428450e9: and esi, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x1428450eb: neg eax
    *(bytes<0>*)<sym> = t470;

    // 0x1428450ed: lea ecx, [rdi + rax]
    *(bytes<0>*)<sym> = t471;

    // 0x1428450f0: add ecx, 0x1f2163
    *(bytes<0>*)<sym> = t472;

    // 0x1428450f6: and ecx, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x142845109: and r11d, 0x22abb
    *(bytes<0>*)<sym> = t474;

    // 0x142845112: cmp esi, edx
    *(bytes<0>*)<sym> = t475;

    // 0x14284511a: cmp ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x142845132: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fed4f = 0xc7;
    *(uint8_t*)0x7fff001fed4e = 0xc6;
    *(uint8_t*)0x7fff001fed4d = 0xd7;
    *(uint8_t*)0x7fff001fed4c = 0x5;
    *(uint8_t*)0x7fff001fed4b = 0x14;
    *(uint8_t*)0x7fff001fed4a = 0xcf;
    *(uint8_t*)0x7fff001fed49 = 0x60;
    *(uint64_t*)0x7fff001fed48 = v6844;

    // 0x142845136: add eax, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x142845138: mov esi, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x14284513a: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = t478;

    // 0x142845142: lea r8d, [rax + rdi]
    *(bytes<0>*)<sym> = t479;

    // 0x142845149: sub r8d, r11d
    *(bytes<0>*)<sym> = t480;

    // 0x14284514c: sub r8d, r15d
    *(bytes<0>*)<sym> = t481;

    // 0x14284515e: and r10d, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x142845161: and r13d, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x142845177: and ebx, 0x58611
    *(bytes<0>*)<sym> = t484;

    // 0x142845180: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t485;

    // 0x142845189: mov r12d, r9d
    *(bytes<0>*)<sym> = t486;

    // 0x14284518c: and r12d, esi
    *(bytes<0>*)<sym> = t487;

    // 0x142845192: cmp r10d, edi
    *(bytes<0>*)<sym> = t488;

    // 0x142845199: or r12d, r14d
    *(bytes<0>*)<sym> = t489;

    // 0x14284519e: cmp r13d, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x1428451a8: mov dword ptr [rbp - 0x60], r15d
    *(uint32_t*)0x7fff001fedd0 = t491;

    // 0x1428451ac: add r11d, r15d
    *(bytes<0>*)<sym> = t492;

    // 0x1428451b3: add r12d, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x1428451b6: mov r11d, r10d
    *(bytes<0>*)<sym> = t494;

    // 0x1428451b9: and r11d, r15d
    *(bytes<0>*)<sym> = t495;

    // 0x1428451bc: or r11d, edi
    *(bytes<0>*)<sym> = t496;

    // 0x1428451c4: add eax, r12d
    *(bytes<0>*)<sym> = t497;

    // 0x1428451c9: and esi, edx
    *(bytes<0>*)<sym> = t498;

    // 0x1428451cb: sub eax, ebx
    *(bytes<0>*)<sym> = t499;

    // 0x1428451cd: sub eax, r11d
    *(bytes<0>*)<sym> = t500;

    // 0x1428451d3: and r15d, edx
    *(bytes<0>*)<sym> = t501;

    // 0x1428451fc: xor r8d, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x142845206: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t503;

    // 0x142845218: cmp esi, ecx
    *(bytes<0>*)<sym> = t504;

    // 0x14284522b: add r11d, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x142845234: cmp r15d, esi
    *(bytes<0>*)<sym> = t506;

    // 0x14284523f: movzx eax, cl
    *(bytes<0>*)<sym> = t507;
    *(bytes<0>*)<sym> = t508;

    // 0x142845251: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t509;
    *(uint8_t*)0x7fff001fee0e = t510;
    *(uint8_t*)0x7fff001fee0d = t511;
    *(uint8_t*)0x7fff001fee0c = t512;
    *(uint8_t*)0x7fff001fee0b = t513;
    *(uint8_t*)0x7fff001fee0a = t514;
    *(uint8_t*)0x7fff001fee09 = t515;
    *(uint64_t*)0x7fff001fee08 = v7313;

    // 0x1428452e5: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xbffbcff80;

    // 0x1428452ee: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xfffffffa00e5e04a;

    // 0x142845338: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t516;
    *(uint8_t*)0x7fff001fee46 = t517;
    *(uint8_t*)0x7fff001fee45 = t518;
    *(uint8_t*)0x7fff001fee44 = t519;
    *(uint8_t*)0x7fff001fee43 = t520;
    *(uint8_t*)0x7fff001fee42 = t521;
    *(uint8_t*)0x7fff001fee41 = t522;
    *(uint64_t*)0x7fff001fee40 = v7618;

    // 0x14284533b: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t523;
    *(uint8_t*)0x7fff001fee4e = t524;
    *(uint8_t*)0x7fff001fee4d = t525;
    *(uint8_t*)0x7fff001fee4c = t526;
    *(uint8_t*)0x7fff001fee4b = t527;
    *(uint8_t*)0x7fff001fee4a = t528;
    *(uint8_t*)0x7fff001fee49 = t529;
    *(uint64_t*)0x7fff001fee48 = v7608;

    // 0x14284537a: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t530;
    *(uint8_t*)0x7fff001fed9e = t531;
    *(uint8_t*)0x7fff001fed9d = t532;
    *(uint8_t*)0x7fff001fed9c = t533;
    *(uint8_t*)0x7fff001fed9b = t534;
    *(uint8_t*)0x7fff001fed9a = t535;
    *(uint8_t*)0x7fff001fed99 = t536;
    *(uint64_t*)0x7fff001fed98 = v7688;

    // 0x142845387: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7709;

    // 0x1428453ac: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xda;
    *(uint8_t*)0x7fff001fedce = 0x27;
    *(uint8_t*)0x7fff001fedcd = 0x99;
    *(uint8_t*)0x7fff001fedcc = 0xe1;
    *(uint8_t*)0x7fff001fedcb = 0xcc;
    *(uint8_t*)0x7fff001fedca = 0x4e;
    *(uint8_t*)0x7fff001fedc9 = 0x50;
    *(uint64_t*)0x7fff001fedc8 = v7731;

    // 0x1428453cf: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t537;
    *(uint8_t*)0x7fff001fedd6 = t538;
    *(uint8_t*)0x7fff001fedd5 = t539;
    *(uint8_t*)0x7fff001fedd4 = t540;
    *(uint8_t*)0x7fff001fedd3 = t541;
    *(uint8_t*)0x7fff001fedd2 = t542;
    *(uint8_t*)0x7fff001fedd1 = t543;
    *(uint64_t*)0x7fff001fedd0 = v7779;

    // 0x1428453dd: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t544;
    *(uint8_t*)0x7fff001fed56 = t545;
    *(uint8_t*)0x7fff001fed55 = t546;
    *(uint8_t*)0x7fff001fed54 = t547;
    *(uint8_t*)0x7fff001fed53 = t548;
    *(uint8_t*)0x7fff001fed52 = t549;
    *(uint8_t*)0x7fff001fed51 = t550;
    *(uint64_t*)0x7fff001fed50 = v7808;

    // 0x1428453ee: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7839;

    // 0x142845410: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xd1;
    *(uint8_t*)0x7fff001fedae = 0x74;
    *(uint8_t*)0x7fff001fedad = 0xed;
    *(uint8_t*)0x7fff001fedac = 0x4d;
    *(uint8_t*)0x7fff001fedab = 0x16;
    *(uint8_t*)0x7fff001fedaa = 0xba;
    *(uint8_t*)0x7fff001feda9 = 0x5b;
    *(uint64_t*)0x7fff001feda8 = v7870;

    // 0x142845428: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7898;

    // 0x14284543d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7923;

    // 0x142845464: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t551;
    *(uint8_t*)0x7fff001fed0e = t552;
    *(uint8_t*)0x7fff001fed0d = t553;
    *(uint8_t*)0x7fff001fed0c = t554;
    *(uint8_t*)0x7fff001fed0b = t555;
    *(uint8_t*)0x7fff001fed0a = t556;
    *(uint8_t*)0x7fff001fed09 = t557;
    *(uint64_t*)0x7fff001fed08 = v7954;

    // 0x14284546b: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t558;
    *(uint8_t*)0x7fff001fee16 = t559;
    *(uint8_t*)0x7fff001fee15 = t560;
    *(uint8_t*)0x7fff001fee14 = t561;
    *(uint8_t*)0x7fff001fee13 = t562;
    *(uint8_t*)0x7fff001fee12 = t563;
    *(uint8_t*)0x7fff001fee11 = t564;
    *(uint64_t*)0x7fff001fee10 = v7358;

    // 0x142845483: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t565;
    *(uint8_t*)0x7fff001fed16 = t566;
    *(uint8_t*)0x7fff001fed15 = t567;
    *(uint8_t*)0x7fff001fed14 = t568;
    *(uint8_t*)0x7fff001fed13 = t569;
    *(uint8_t*)0x7fff001fed12 = t570;
    *(uint8_t*)0x7fff001fed11 = t571;
    *(uint64_t*)0x7fff001fed10 = v7998;

    // 0x1428454a1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8031;

    // 0x1428454dc: movzx edi, sil
    *(bytes<0>*)<sym> = t572;
    *(bytes<0>*)<sym> = t573;

    // 0x1428454f1: mov qword ptr [rsi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t574;
    *(uint8_t*)0x7fff001fee8e = t575;
    *(uint8_t*)0x7fff001fee8d = t576;
    *(uint8_t*)0x7fff001fee8c = t577;
    *(uint8_t*)0x7fff001fee8b = t578;
    *(uint8_t*)0x7fff001fee8a = t579;
    *(uint8_t*)0x7fff001fee89 = t580;
    *(uint64_t*)0x7fff001fee88 = v8127;

    // 0x14284551b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x17;
    *(uint8_t*)0x7fff001fee06 = 0x64;
    *(uint8_t*)0x7fff001fee05 = 0x9c;
    *(uint8_t*)0x7fff001fee04 = 0x87;
    *(uint8_t*)0x7fff001fee03 = 0xe0;
    *(uint8_t*)0x7fff001fee02 = 0x66;
    *(uint8_t*)0x7fff001fee01 = 0xd7;
    *(uint64_t*)0x7fff001fee00 = v8176;

    // 0x142845584: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x7a;
    *(uint8_t*)0x7fff001fedfe = 0x29;
    *(uint8_t*)0x7fff001fedfd = 0xaa;
    *(uint8_t*)0x7fff001fedfc = 0x9a;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0xe5;
    *(uint8_t*)0x7fff001fedf9 = 0xe0;
    *(uint64_t*)0x7fff001fedf8 = v8312;

    // 0x142845599: mov qword ptr [r14 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t581;
    *(uint8_t*)0x7fff001fee96 = t582;
    *(uint8_t*)0x7fff001fee95 = t583;
    *(uint8_t*)0x7fff001fee94 = t584;
    *(uint8_t*)0x7fff001fee93 = t585;
    *(uint8_t*)0x7fff001fee92 = t586;
    *(uint8_t*)0x7fff001fee91 = t587;
    *(uint64_t*)0x7fff001fee90 = v8343;

    // 0x1428455b5: mov qword ptr [r14 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t588;
    *(uint8_t*)0x7fff001feece = t589;
    *(uint8_t*)0x7fff001feecd = t590;
    *(uint8_t*)0x7fff001feecc = t591;
    *(uint8_t*)0x7fff001feecb = t592;
    *(uint8_t*)0x7fff001feeca = t593;
    *(uint8_t*)0x7fff001feec9 = t594;
    *(uint64_t*)0x7fff001feec8 = v8380;

    // 0x142845615: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t595;
    *(uint8_t*)0x7fff001fef36 = t596;
    *(uint8_t*)0x7fff001fef35 = t597;
    *(uint8_t*)0x7fff001fef34 = t598;
    *(uint8_t*)0x7fff001fef33 = t599;
    *(uint8_t*)0x7fff001fef32 = t600;
    *(uint8_t*)0x7fff001fef31 = t601;
    *(uint64_t*)0x7fff001fef30 = v8479;

    // 0x142845637: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t602;
    *(uint8_t*)0x7fff001fef3e = t603;
    *(uint8_t*)0x7fff001fef3d = t604;
    *(uint8_t*)0x7fff001fef3c = t605;
    *(uint8_t*)0x7fff001fef3b = t606;
    *(uint8_t*)0x7fff001fef3a = t607;
    *(uint8_t*)0x7fff001fef39 = t608;
    *(uint64_t*)0x7fff001fef38 = v8522;

    // 0x14284565c: mov qword ptr [r14 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v8566;

    // 0x14284567b: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t609;
    *(uint8_t*)0x7fff001fef66 = t610;
    *(uint8_t*)0x7fff001fef65 = t611;
    *(uint8_t*)0x7fff001fef64 = t612;
    *(uint8_t*)0x7fff001fef63 = t613;
    *(uint8_t*)0x7fff001fef62 = t614;
    *(uint8_t*)0x7fff001fef61 = t615;
    *(uint64_t*)0x7fff001fef60 = v8601;

    // 0x1428456ab: mov qword ptr [r14 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t616;
    *(uint8_t*)0x7fff001fef96 = t617;
    *(uint8_t*)0x7fff001fef95 = t618;
    *(uint8_t*)0x7fff001fef94 = t619;
    *(uint8_t*)0x7fff001fef93 = t620;
    *(uint8_t*)0x7fff001fef92 = t621;
    *(uint8_t*)0x7fff001fef91 = t622;
    *(uint64_t*)0x7fff001fef90 = v8666;

    // 0x1428456c7: mov qword ptr [r14 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t623;
    *(uint8_t*)0x7fff001fef9e = t624;
    *(uint8_t*)0x7fff001fef9d = t625;
    *(uint8_t*)0x7fff001fef9c = t626;
    *(uint8_t*)0x7fff001fef9b = t627;
    *(uint8_t*)0x7fff001fef9a = t628;
    *(uint8_t*)0x7fff001fef99 = t629;
    *(uint64_t*)0x7fff001fef98 = v8701;

    // 0x142845703: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t630;
    *(uint8_t*)0x7fff001fefb6 = t631;
    *(uint8_t*)0x7fff001fefb5 = t632;
    *(uint8_t*)0x7fff001fefb4 = t633;
    *(uint8_t*)0x7fff001fefb3 = t634;
    *(uint8_t*)0x7fff001fefb2 = t635;
    *(uint8_t*)0x7fff001fefb1 = t636;
    *(uint64_t*)0x7fff001fefb0 = v8788;

    // 0x14284570e: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x7a;
    *(uint8_t*)0x7fff001fefde = 0x29;
    *(uint8_t*)0x7fff001fefdd = 0xaa;
    *(uint8_t*)0x7fff001fefdc = 0x9a;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0xe5;
    *(uint8_t*)0x7fff001fefd9 = 0xe0;
    *(uint64_t*)0x7fff001fefd8 = v8807;

    // 0x14284572a: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x9d;
    *(uint8_t*)0x7fff001fefe6 = 0xe9;
    *(uint8_t*)0x7fff001fefe5 = 0xd4;
    *(uint8_t*)0x7fff001fefe4 = 0x55;
    *(uint8_t*)0x7fff001fefe3 = 0x4e;
    *(uint8_t*)0x7fff001fefe2 = 0x32;
    *(uint8_t*)0x7fff001fefe1 = 0xeb;
    *(uint64_t*)0x7fff001fefe0 = v8836;

    // 0x142845746: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t637;
    *(uint8_t*)0x7fff001fefee = t638;
    *(uint8_t*)0x7fff001fefed = t639;
    *(uint8_t*)0x7fff001fefec = t640;
    *(uint8_t*)0x7fff001fefeb = t641;
    *(uint8_t*)0x7fff001fefea = t642;
    *(uint8_t*)0x7fff001fefe9 = t643;
    *(uint64_t*)0x7fff001fefe8 = v8865;

    // 0x142845758: mov qword ptr [r14 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8886;

    // 0x140393b3b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x140393b40;

    // 0x140393b48: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x140393b4c;

    // 0x14003ef16: push rsi
    *(uint8_t*)0x7fff001feff7 = t644;
    *(uint8_t*)0x7fff001feff6 = t645;
    *(uint8_t*)0x7fff001feff5 = t646;
    *(uint8_t*)0x7fff001feff4 = t647;
    *(uint8_t*)0x7fff001feff3 = t648;
    *(uint8_t*)0x7fff001feff2 = t649;
    *(uint8_t*)0x7fff001feff1 = t650;
    *(uint64_t*)0x7fff001feff0 = v9025;

    // 0x14003ef17: push rbx
    *(uint8_t*)0x7fff001fefef = t651;
    *(uint8_t*)0x7fff001fefee = t652;
    *(uint8_t*)0x7fff001fefed = t653;
    *(uint8_t*)0x7fff001fefec = t654;
    *(uint8_t*)0x7fff001fefeb = t655;
    *(uint8_t*)0x7fff001fefea = t656;
    *(uint8_t*)0x7fff001fefe9 = t657;
    *(uint64_t*)0x7fff001fefe8 = v9055;

    // 0x14003ef8d: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x3;
    *(uint8_t*)0x7fff001fefb9 = 0xef;
    *(uint64_t*)0x7fff001fefb8 = 0x14003ef8f;

    // 0x18641a7b6c145881: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x18641a7b6c145883: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x18641a7b6c145885: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x18641a7b6c145887: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x18641a7b6c145889: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x18641a7b6c14588b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x18641a7b6c14588d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x18641a7b6c14588f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x18641a7b6c145891: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x18641a7b6c145893: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x18641a7b6c145895: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x18641a7b6c145897: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x18641a7b6c145899: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x18641a7b6c14589b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x18641a7b6c14589d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x18641a7b6c14589f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x18641a7b6c1458a1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x18641a7b6c1458a3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x18641a7b6c1458a5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x18641a7b6c1458a7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x18641a7b6c1458a9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x18641a7b6c1458ab: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x18641a7b6c1458ad: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x18641a7b6c1458af: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x18641a7b6c1458b1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x18641a7b6c1458b3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x18641a7b6c1458b5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x18641a7b6c1458b7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x18641a7b6c1458b9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x18641a7b6c1458bb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x18641a7b6c1458bd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x18641a7b6c1458bf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x18641a7b6c1458c1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x18641a7b6c1458c3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x18641a7b6c1458c5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x18641a7b6c1458c7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x18641a7b6c1458c9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x18641a7b6c1458cb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x18641a7b6c1458cd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x18641a7b6c1458cf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x18641a7b6c1458d1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x18641a7b6c1458d3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x18641a7b6c1458d5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;
```
